<h1>Starting Current dan Sizing Kabel untuk Motor</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> DOL starting current; kabel sizing sesuai arus motor (IEC 60364-5-52); voltage drop &lt;5%; coordination dengan proteksi. TIDAK membahas kabel tegangan menengah (dibahas di Buku 40 Kubikel 20 kV dan Buku 44 Kabel XLPE, rumpun Transmisi dan Distribusi).</p>

<p><strong>Sumber Utama:</strong> <a href="https://webstore.iec.ch/en/publication/78133">IEC 60034-12:2024 — Rotating electrical machines Part 12: Starting performance of single-speed three-phase cage induction motors</a>; <a href="https://download.se.com/doc/Elektrik_Kurulum_Kilavuzu_G_H/Electrical%20Installation%20Guide%202018%20G-H.pdf">Schneider Electric — Electrical Installation Guide 2018 (Chapters G &amp; H)</a>; <a href="https://search.abb.com/library/Download.aspx?DocumentID=1SBC100195C0202&amp;LanguageCode=en&amp;DocumentPartId=&amp;Action=Launch">ABB — Manual motor starters, contactors and overload relays (1SBC100195C0202)</a>; <a href="https://asean.prysmian.com/sites/asean.prysmian.com/files/media/documents/241218%20-%20Prysmian%20Electrical%20Information%20for%20Low%20Voltage%20Cables.pdf">Prysmian Group — Electrical Information for Low Voltage Cables</a>; <a href="https://cache.industry.siemens.com/dl/files/135/109804135/att_1099942/v1/S220_Dimensioning_protective_conductor_Line_Modules_Booksize_prod_info_0122_en_US.pdf">Siemens — Dimensioning the protective conductor (IEC 60364-5-54 Table A.54.2)</a>; IEC 60364-5-52 (Tabel B.52.1–B.52.21 &amp; Annex G Tabel G.52.1); IEC 60364-4-43 (Protection against overcurrent).</p>

<details>
<summary><h2>Bab 1: Arus Beban Penuh (IB) dan Karakteristik Plat Nama Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prosedur penentuan arus desain rangkaian motor dari parameter plat nama sebelum menghitung arus starting dan ukuran konduktor.</p>
  <details>
  <summary><h3>A. Konversi daya poros mekanis (kW) ke daya input listrik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan daya keluaran mekanis pada plat nama dari daya listrik yang diserap stator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya input listrik dan arus beban penuh tiga fasa motor induksi dari nilai kW, efisiensi, faktor daya, dan tegangan saluran.</p>
  <h4>Poin bahasan</h4><p>Membahas hubungan daya poros terhadap efisiensi IE1–IE4, penurunan arus desain sesuai IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1), dan verifikasi nilai plat nama terhadap tabel referensi ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>P_out</code>: daya mekanis poros (W); <code>P_in</code>: daya aktif input listrik (W); <code>&eta;</code>: efisiensi motor (desimal 0–1); <code>cos &phi;</code>: faktor daya; <code>U_L</code>: tegangan antarfasa (V); <code>I_B</code>: arus desain beban penuh (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>P_in = P_out / &eta;</code> lalu hitung <code>I_B = P_in / (&radic;3 &times; U_L &times; cos &phi;)</code>. Pastikan semua besaran daya dikonversi ke watt dan tegangan ke volt sebelum substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 15 kW, 400 V, 3-fasa, <code>&eta; = 0,90</code>, <code>cos &phi; = 0,85</code> memiliki <code>P_in = 15.000 / 0,90 = 16.666,7 W</code> dan <code>I_B = 15.000 / (&radic;3 &times; 400 &times; 0,85 &times; 0,90) = 28,30 A</code>. <strong>Latihan:</strong> Hitung <code>I_B</code> untuk motor 18,5 kW, 400 V, <code>&eta; = 0,91</code>, <code>cos &phi; = 0,86</code>; bandingkan dengan hasil jika efisiensi diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk motor induksi tiga fasa keadaan tunak pada tegangan nominal dan frekuensi dasar 50/60 Hz. Perhitungan komponen harmonisa VFD dan kabel tegangan menengah berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh perhitungan kapasitas hantar arus (Bab 6), jatuh tegangan (Bab 11), dan koordinasi proteksi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <code>P_out</code> langsung sebagai <code>P_in</code> tanpa membagi efisiensi menyebabkan arus desain lebih kecil 8–15% dari arus aktual.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan tegangan sistem 380 V, 400 V, dan 415 V terhadap IB</h3></summary>
  <p><strong>Catatan:</strong> Menilai sensitivitas arus beban penuh terhadap standar tegangan jaringan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan perubahan arus nominal motor ketika beroperasi pada tegangan jaringan 380 V, 400 V, dan 415 V.</p>
  <h4>Poin bahasan</h4><p>Membahas tabel arus nominal standar Annex G IEC 60947-4-1 dalam ABB Manual motor starters, contactors and overload relays (1SBC100195C0202) dan koreksi arus terhadap variasi tegangan nominal saluran dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_L1</code>, <code>U_L2</code>: tegangan saluran pembanding (V); <code>I_B1</code>, <code>I_B2</code>: arus desain pada masing-masing tegangan (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daya mekanis dan parameter rugi konstan, gunakan pendekatan <code>I_B2 = I_B1 &times; (U_L1 / U_L2)</code> lalu validasi terhadap kurva torsi dan arus magnetisasi pabrikan bila deviasi melebihi &plusmn;5%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 22 kW, <code>&eta; = 0,91</code>, <code>cos &phi; = 0,86</code> pada 400 V menyerap <code>I_B = 40,58 A</code>. Pada 380 V arusnya naik menjadi <code>42,71 A</code> (+5,26%). <strong>Latihan:</strong> Tentukan <code>I_B</code> motor 30 kW (<code>&eta; = 0,92</code>, <code>cos &phi; = 0,85</code>) saat dipindahkan dari panel 415 V ke jaringan 380 V.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan proporsional terbalik mengabaikan perubahan kecil efisiensi dan faktor daya akibat saturasi fluks pada &plusmn;10% tegangan nominal.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemilihan titik tegangan terendah saat verifikasi arus desain di Subbab 1C dan perhitungan jatuh tegangan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai arus 400 V untuk jaringan 380 V sehingga ukuran kabel dan relai beban lebih menjadi kurang aman.</p>
  </details>
  <details>
  <summary><h3>C. Kelas efisiensi IE1–IE4 dan implikasinya pada arus beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan arus desain ketika motor lama diganti motor efisiensi premium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan arus beban penuh dan rugi daya stator saat melakukan retrofit motor IE1/IE2 ke IE3/IE4.</p>
  <h4>Poin bahasan</h4><p>Membahas profil efisiensi dan faktor daya lintas kelas IE sesuai referensi IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) serta dampaknya terhadap desain feeder dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60034-12:2024; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&eta;_IE2</code>, <code>&eta;_IE4</code>: efisiensi nominal motor lama dan baru; <code>&Delta;P_loss</code>: pengurangan daya input (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing <code>I_B</code> dari nilai <code>&eta;</code> dan <code>cos &phi;</code> pabrikan. Evaluasi selisih arus <code>&Delta;I = I_B,lama - I_B,baru</code> serta cek apakah rasio arus rotor terkunci meningkat pada desain IE3/IE4.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 37 kW, 380 V, <code>&eta; = 0,92</code>, <code>cos &phi; = 0,87</code> menarik <code>70,23 A</code>. Jika motor lama memiliki <code>&eta; = 0,88</code> dan <code>cos &phi; = 0,85</code>, arusnya adalah <code>75,15 A</code> (selisih 4,92 A). <strong>Latihan:</strong> Hitung selisih <code>P_in</code> dan <code>I_B</code> untuk retrofit motor 55 kW, 400 V dari <code>&eta; = 0,90</code> (<code>cos &phi; = 0,84</code>) ke <code>&eta; = 0,94</code> (<code>cos &phi; = 0,86</code>).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arus tunak; kenaikan arus starting relatif pada motor IE3/IE4 dibahas lebih lanjut pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis daya input pada Subbab 1A dan menjadi masukan saat audit kabel eksisting pada Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan motor IE3/IE4 otomatis memiliki arus starting lebih kecil padahal impedansi rotornya cenderung lebih rendah.</p>
  </details>
  <details>
  <summary><h3>D. Service factor (SF) dan faktor beban kontinu untuk sizing kabel</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan service factor 1,0 hingga 1,25 menjadi arus desain aman tanpa pemborosan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan service factor harus dikalikan pada arus beban penuh untuk penentuan kapasitas hantar arus kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas definisi service factor, kelas tugas S1–S3, serta praktik penentuan arus desain <code>I_B</code> dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>SF</code>: service factor plat nama (tanpa satuan, umumnya 1,00–1,15); <code>I_FLA</code>: arus beban penuh nominal (A); <code>I_B,SF</code>: arus desain dengan SF (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Apabila motor dioperasikan kontinu pada batas kapasitas service factor, hitung <code>I_B,SF = SF &times; I_FLA</code> dan gunakan <code>I_B,SF</code> sebagai arus minimum pada pertidaksamaan <code>I_B &le; I_n &le; I_z</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 30 kW, 400 V, <code>&eta; = 0,915</code>, <code>cos &phi; = 0,86</code> memiliki <code>I_FLA = 55,03 A</code>. Dengan <code>SF = 1,15</code>, arus desain menjadi <code>I_B,SF = 63,28 A</code>. <strong>Latihan:</strong> Tentukan <code>I_B,SF</code> untuk motor 11 kW, 400 V, <code>I_FLA = 21,5 A</code>, <code>SF = 1,20</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas setelan termal internal relai overload (dibahas pada Buku 04 rumpun ini).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam pemilihan rating gawai proteksi pada Bab 14 dan kapasitas kabel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan SF pada motor pompa/kompresor yang sengaja dibebani kontinu di atas 100% daya poros nominal.</p>
  </details>
  <details>
  <summary><h3>E. Arus desain motor satu fasa dibandingkan tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus saluran beban motor satu fasa 230 V untuk utilitas bantu pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arus desain motor satu fasa menggunakan rumus fasa tunggal dan membandingkannya dengan motor tiga fasa berdaya sama.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan faktor <code>&radic;3</code>, jumlah konduktor berbeban (2 vs 3 inti), dan acuan Tabel B.52.2 vs B.52.4 dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_N</code>: tegangan fasa-netral (V); <code>n_c</code>: jumlah konduktor berbeban aktif (2 untuk satu fasa, 3 untuk tiga fasa seimbang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk motor satu fasa gunakan <code>I_B = P_out / (&eta; &times; U_N &times; cos &phi;)</code>. Untuk pemilihan kabel, rujuk tabel dua konduktor berbeban (misalnya Tabel B.52.2/B.52.3).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor satu fasa 2,2 kW, 230 V, <code>&eta; = 0,78</code>, <code>cos &phi; = 0,82</code> menarik <code>I_B = 14,95 A</code>. <strong>Latihan:</strong> Hitung <code>I_B</code> motor satu fasa 1,5 kW, 230 V, <code>&eta; = 0,75</code>, <code>cos &phi; = 0,80</code> dan bandingkan dengan motor tiga fasa 1,5 kW, 400 V (<code>&eta; = 0,83</code>, <code>cos &phi; = 0,81</code>).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada motor satu fasa tegangan rendah &le;240 V untuk peralatan bantu industri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dasar daya fasa tunggal ke pemilihan tabel KHA dua konduktor berbeban di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel KHA tiga konduktor berbeban untuk sirkuit satu fasa atau lupa faktor <code>&radic;3</code> pada tiga fasa.</p>
  </details>
  <details>
  <summary><h3>F. Arus desain motor tegangan rendah 500 V–690 V</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan perhitungan kabel untuk jaringan industri berat bertegangan 500 V hingga 690 V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus beban penuh motor industri 690 V dan memahami keuntungan pengurangan luas penampang kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas aplikasi jaringan LV 500–690 V pada tambang/kilang, batas isolasi 0,6/1 kV pada Prysmian Electrical Information for Low Voltage Cables, dan tabel arus nominal ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202; Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_0/U</code>: tegangan pengenal isolasi kabel (misalnya 0,6/1 kV); <code>U_L = 690 V</code>: tegangan saluran tiga fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi <code>U_L = 690 V</code> ke <code>I_B = P_out / (&eta; &times; &radic;3 &times; U_L &times; cos &phi;)</code>. Pastikan tegangan isolasi kabel memenuhi <code>U_L &le; U</code> (690 V &le; 1.000 V untuk kabel LV 0,6/1 kV).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 45 kW, 690 V, <code>&eta; = 0,93</code>, <code>cos &phi; = 0,87</code> menarik <code>I_B = 46,54 A</code>, jauh lebih kecil dibanding 400 V (~80,28 A). <strong>Latihan:</strong> Hitung <code>I_B</code> motor 110 kW, 500 V, <code>&eta; = 0,94</code>, <code>cos &phi; = 0,88</code>.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas kabel tegangan menengah (>1 kV), yang dibahas di Buku 40 Kubikel 20 kV dan Buku 44 Kabel XLPE, rumpun Transmisi dan Distribusi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Bab 7 saat memverifikasi kelas isolasi PVC/XLPE terhadap tegangan kerja 690 V.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas sistem tegangan rendah (&le;1.000 V AC) dengan kabel tegangan menengah 3,3–20 kV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Arus Starting DOL (Direct-On-Line) dan Transien Inrush</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen arus rotor terkunci simetris dan puncak asimetris sesaat ketika motor dihubungkan langsung ke jala-jala.</p>
  <details>
  <summary><h3>A. Arus rotor terkunci simetris (IL) dan rasio IL/IN</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus starting tunak awal dari rasio katalog motor induksi sangkar tupai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus rotor terkunci simetris <code>I_L</code> dari arus nominal <code>I_N</code> dan rasio <code>I_L/I_N</code> serta menafsirkan maknanya pada slip s = 1.</p>
  <h4>Poin bahasan</h4><p>Membahas rangkaian ekuivalen motor pada kondisi slip <code>s = 1</code>, definisi <code>I_L</code> menurut IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors), dan rentang tipikal 5–8 kali arus nominal. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_L</code>: arus rotor terkunci RMS simetris (A); <code>I_N</code>: arus nominal motor (A); <code>s</code>: slip rotor (1 saat diam); <code>Z_LR</code>: impedansi rotor terkunci (&Omega;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>I_L = k_L &times; I_N</code> dengan <code>k_L = I_L / I_N</code> dari lembar data motor, atau hitung dari impedansi <code>I_L = U_L / (&radic;3 &times; Z_LR)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor dengan <code>I_N = 28,5 A</code> dan rasio <code>I_L/I_N = 6,8</code> memiliki arus rotor terkunci simetris <code>I_L = 193,8 A</code>. <strong>Latihan:</strong> Sebuah motor 37 kW memiliki <code>I_N = 68,2 A</code> dan <code>Z_LR = 0,49 &Omega;/fasa</code> pada 400 V; hitung <code>I_L</code> dan rasio <code>I_L/I_N</code>.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tegangan terminal tetap nominal 100%; koreksi penurunan tegangan sumber dihitung pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama perhitungan jatuh tegangan starting (Bab 12) dan penyetelan proteksi magnetis (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira arus starting DOL tetap konstan sepanjang proses akselerasi, padahal turun tajam setelah rotor mendekati kecepatan sinkron.</p>
  </details>
  <details>
  <summary><h3>B. Arus puncak asimetris inrush (1,8–2,8× IL)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan setengah siklus pertama akibat komponen DC transien saat penutupan kontaktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi arus puncak sesaat inrush berdasarkan faktor asimetri IEC 60034-12 untuk verifikasi gawai magnetis.</p>
  <h4>Poin bahasan</h4><p>Membahas Catatan 4 Klausul 1 pada IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) mengenai rentang faktor puncak asimetris 1,8–2,8 kali arus rotor terkunci RMS simetris. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_pk,inrush</code>: arus puncak asimetris sesaat (A); <code>k_asy</code>: faktor asimetri puncak terhadap nilai RMS simetris (1,8–2,8 pada sudut penyambungan terburuk).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas konservatif <code>I_pk,inrush = k_asy &times; I_L</code> (untuk komponen RMS ke puncak terburuk gunakan <code>k_asy</code> antara 1,8 hingga 2,8). Bandingkan dengan ambang trip sesaat CB/MCB.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika <code>I_L = 193,8 A</code> RMS dan motor ditutup pada sudut nol tegangan dengan faktor puncak <code>k_asy = 2,2</code>, puncak asimetris mencapai <code>2,2 &times; 193,8 = 426,4 A</code> (setara puncak simetris <code>&radic;2 &times; 193,8 = 274,1 A</code>; nilai maksimum bila dibandingkan basis puncak: 603,0 A). <strong>Latihan:</strong> Hitung batas atas arus puncak asimetris bila <code>I_L = 120 A</code> dengan <code>k_asy = 2,5</code>.</p>
  <h4>Batas Cakupan</h4><p>Analisis transien elektromagnetik frekuensi tinggi menggunakan perangkat lunak EMTP tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan kurva trip magnetis gawai hubung singkat (Bab 14) agar tidak terjadi nuisance tripping saat start.</p>
  <h4>Kesalahan umum</h4><p>Menyetel trip magnetis pemutus sirkuit hanya di atas <code>I_L</code> RMS tanpa memperhitungkan puncak asimetris setengah siklus pertama.</p>
  </details>
  <details>
  <summary><h3>C. Energi termal I²t selama satu kali siklus starting</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi beban panas kumulatif yang diterima konduktor kabel selama akselerasi DOL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi spesifik <code>I^2t</code> kabel selama periode starting motor dan membandingkannya dengan kondisi operasi kontinu.</p>
  <h4>Poin bahasan</h4><p>Membahas integral energi Joule <code>&int; i^2 dt</code> selama durasi starting <code>t_s</code> dan keterkaitannya dengan ketahanan termal isolasi dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I^2t_start</code>: energi termal spesifik starting (A&sup2;s); <code>t_s</code>: durasi akselerasi DOL (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan persegi konservatif, hitung <code>I^2t_start &approx; I_L^2 &times; t_s</code>. Untuk profil arus menurun bertahap, gunakan rata-rata RMS kuadrat terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>I_L = 210 A</code> dan waktu start <code>t_s = 4,5 s</code>, energi termal spesifik mencapai <code>210^2 &times; 4,5 = 198.450 A^2s</code>. <strong>Latihan:</strong> Hitung rasio <code>I^2t_start</code> terhadap energi operasi nominal <code>I_N^2 &times; t_s</code> jika <code>I_N = 32 A</code> dan <code>t_s = 6,0 s</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran suhu titik panas pada ujung terminasi secara termografi dibahas pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar verifikasi kemampuan adiabatik kabel pada Bab 15 dan pembatasan jumlah start berurutan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan durasi starting berat (kipas inersia besar 15 detik) dengan starting ringan (pompa 2 detik) saat memeriksa panas kabel.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh sudut penyambungan kontaktor dan komponen DC peluruh</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa besarnya puncak inrush berubah-ubah setiap kali tombol start ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pengaruh sudut fasa tegangan saat kontak menutup terhadap amplitudo komponen arus searah peluruh.</p>
  <h4>Poin bahasan</h4><p>Membahas konstanta waktu <code>&tau; = L/R</code> rangkaian stator-kabel dan periode setengah siklus pada 50 Hz sesuai teori IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors). Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&tau;</code>: konstanta waktu listrik (s); <code>L</code>: induktansi ekuivalen (H); <code>R</code>: resistansi ekuivalen (&Omega;); <code>T_half</code>: durasi setengah siklus (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi setengah siklus <code>T_half = 1 / (2f)</code>. Komponen DC maksimum timbul saat tegangan melintasi nol dan meluruh mengikuti <code>exp(-t/&tau;)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada frekuensi 50 Hz, durasi setengah siklus pertama adalah <code>1 / (2 &times; 50) = 10,0 ms</code>. Dengan <code>R = 0,25 &Omega;</code> dan <code>L = 0,012 H</code>, konstanta waktu <code>&tau; = 0,012 / 0,25 = 48,0 ms</code>. <strong>Latihan:</strong> Hitung <code>T_half</code> dan <code>&tau;</code> untuk jaringan 60 Hz dengan <code>R = 0,18 &Omega;</code> dan <code>L = 0,009 H</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sakelar sinkron titik-nol elektronik (point-on-wave controller).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyebab ketidakpastian nilai puncak terukur pada uji komisioning di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil satu kali pengukuran tang ampere puncak mewakili seluruh skenario sudut penyambungan terburuk.</p>
  </details>
  <details>
  <summary><h3>E. Peluruhan arus transien dan estimasi arus puncak pada 2–3 siklus awal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa komponen arus searah setelah beberapa puluh milidetik pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai arus transien DC pada waktu <code>t</code> menggunakan fungsi peluruhan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Membahas faktor peluruhan <code>exp(-t/&tau;)</code> dan rasio <code>X/R</code> feeder motor tegangan rendah dalam Prysmian Electrical Information for Low Voltage Cables dan IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors). Sumber: IEC 60034-12:2024; Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_DC(t)</code>: arus komponen searah pada saat <code>t</code> (A); <code>I_DC0</code>: komponen DC awal (A); <code>t</code>: waktu sejak penutupan kontak (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>I_DC(t) = I_DC0 &times; exp(-t/&tau;)</code> dengan <code>&tau; = X / (2&pi;fR)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila <code>I_DC0 = 160 A</code> dan <code>&tau; = 0,03 s</code>, pada <code>t = 0,04 s</code> (2 siklus 50 Hz) sisa arus DC adalah <code>42,18 A</code>. <strong>Latihan:</strong> Hitung <code>I_DC</code> pada <code>t = 0,06 s</code> bila <code>I_DC0 = 240 A</code> dan <code>X/R = 6,28</code> pada frekuensi 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Model linier mengabaikan saturasi inti stator selama puncak fluks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta waktu rangkaian ke evaluasi waktu trip relai magnetis (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <code>X/R</code> trafo sumber secara langsung tanpa menambahkan resistansi kabel feeder yang justru mempercepat peluruhan DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Klasifikasi Performa Starting Motor Menurut IEC 60034-12</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan parameter daya semu rotor terkunci dan huruf kode desain IEC 60034-12:2024 untuk mengestimasi arus starting bila katalog belum lengkap.</p>
  <details>
  <summary><h3>A. Pengertian delapan desain starting IEC 60034-12:2024</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kelompok desain N, H, NE, HE, serta varian star-delta NY, HY, NEY, HEY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan desain starting motor sangkar tupai berdasarkan huruf kode IEC 60034-12:2024.</p>
  <h4>Poin bahasan</h4><p>Membahas ruang lingkup edisi ke-4 IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) untuk motor 50/60 Hz hingga 1.000 V tugas S1. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>N / H</code>: desain torsi starting normal / tinggi; <code>E</code>: efisiensi diperpanjang (extended efficiency); <code>Y</code>: dirancang untuk starting star-delta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kode desain pada lembar spesifikasi atau plat nama, lalu cocokkan dengan batas daya semu rotor terkunci <code>S_L/P_N</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 15 kW, 400 V dengan estimasi batas daya semu rotor terkunci <code>S_L/P_N = 7,5 kVA/kW</code> menghasilkan <code>I_L = (15 &times; 7,5 &times; 1.000) / (&radic;3 &times; 400) = 162,4 A</code>. <strong>Latihan:</strong> Tentukan <code>I_L</code> motor desain NE 18,5 kW, 400 V dengan asumsi <code>S_L/P_N = 8,4 kVA/kW</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup motor sangkar tupai kecepatan tunggal; motor rotor belitan (slip-ring) berada di luar cakupan standar ini.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan batas konservatif <code>I_L</code> pada perhitungan Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kode desain NEMA (A, B, C, D) dengan kode huruf IEC 60034-12 tanpa memeriksa tabel konversi torsi dan arus.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung daya semu rotor terkunci (SL) dari rasio SL/PN</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan spesifikasi kVA/kW rotor terkunci menjadi daya semu total starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya semu rotor terkunci <code>S_L</code> untuk beban motor tunggal dan mengevaluasinya terhadap kapasitas trafo.</p>
  <h4>Poin bahasan</h4><p>Membahas konversi daya poros nominal ke daya semu starting <code>S_L</code> sesuai IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) (Tabel 1–3). Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>S_L</code>: daya semu rotor terkunci (kVA); <code>P_N</code>: daya output nominal poros (kW); <code>S_L/P_N</code>: rasio spesifik rotor terkunci (kVA/kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>S_L = (S_L/P_N) &times; P_N</code>. Bandingkan <code>S_L</code> terhadap daya semu nominal trafo suplai <code>S_T</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 22 kW dengan <code>S_L/P_N = 9,2 kVA/kW</code> memiliki <code>S_L = 202,4 kVA</code>. Jika disuplai trafo 400 kVA, rasio starting mencapai 50,6% kapasitas trafo. <strong>Latihan:</strong> Hitung <code>S_L</code> dan persentase terhadap trafo 630 kVA untuk motor 45 kW dengan <code>S_L/P_N = 8,5 kVA/kW</code>.</p>
  <h4>Batas Cakupan</h4><p>Data katalog resmi pabrikan dapat memiliki toleransi sesuai IEC 60034-1.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat mengecek dip tegangan pada busbar utama di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung daya kW motor dengan kVA trafo tanpa mengalikannya dengan rasio <code>S_L/P_N</code>.</p>
  </details>
  <details>
  <summary><h3>C. Konversi SL ke arus rotor terkunci tiga fasa (IL)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus starting simetris dari nilai kVA rotor terkunci pada tegangan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan nilai <code>I_L</code> dari <code>S_L</code> untuk tegangan saluran standar industri.</p>
  <h4>Poin bahasan</h4><p>Membahas rumus langsung konversi <code>S_L</code> ke <code>I_L</code> dalam IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan validasi silang dengan data arus nominal ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60034-12:2024; ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>S_L</code>: daya semu rotor terkunci (kVA); <code>U_L</code>: tegangan saluran (V); <code>I_L</code>: arus rotor terkunci (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>I_L = (S_L &times; 1.000) / (&radic;3 &times; U_L)</code>. Pastikan <code>S_L</code> dalam kVA dan <code>U_L</code> dalam volt.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 30 kW dengan <code>S_L/P_N = 8,1 kVA/kW</code> pada 400 V menghasilkan <code>S_L = 243,0 kVA</code> dan <code>I_L = 350,7 A</code>. <strong>Latihan:</strong> Konversi <code>S_L = 310 kVA</code> menjadi <code>I_L</code> pada sistem 380 V dan 415 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan penurunan tegangan busbar selama starting (dibahas pada Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi verifikasi jatuh tegangan transien Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor <code>1.000</code> saat mengonversi kVA ke VA sehingga arus terhitung meleset tiga orde besaran.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan desain N/H dengan varian NY/HY untuk star-delta</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan rasio arus starting pada koneksi langsung DOL versus star-delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan arus saluran saat starting DOL dan starting bintang (Y) pada motor yang kompatibel.</p>
  <h4>Poin bahasan</h4><p>Membahas penurunan arus saluran sebesar 1/3 pada koneksi bintang sesuai prinsip IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors). Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_L,DOL</code>: arus starting hubungan delta/DOL (A); <code>I_L,Y</code>: arus saluran starting hubungan bintang (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara teoretis pada tegangan terminal sama, <code>I_L,Y = I_L,DOL / 3</code> dan torsi starting juga turun menjadi sepertiga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 45 kW, 400 V dengan <code>S_L/P_N = 8,0 kVA/kW</code> memiliki <code>I_L,DOL = 519,6 A</code>; saat start bintang arus saluran turun menjadi <code>173,2 A</code>. <strong>Latihan:</strong> Hitung <code>I_L,DOL</code> dan <code>I_L,Y</code> untuk motor 55 kW, 400 V dengan <code>I_L/I_N = 7,0</code> dan <code>I_N = 98 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Rincian pengawatan enam kabel pada starter star-delta dibahas terpisah di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Membantu menentukan apakah ukuran kabel harus mengikuti skenario DOL atau transisi star-delta.</p>
  <h4>Kesalahan umum</h4><p>Memilih starter star-delta pada motor beban torsi tinggi (crusher/konveyor penuh) sehingga rotor gagal berakselerasi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak motor efisiensi tinggi (NE/HE) terhadap arus starting</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa motor efisiensi tinggi dapat memicu kenaikan rasio IL/IN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengantisipasi kenaikan arus starting dan menyesuaikan pemilihan kabel serta CB magnetis pada motor IE3/IE4.</p>
  <h4>Poin bahasan</h4><p>Membahas pembaruan kelas NE/HE pada edisi terbaru IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan implikasi resistansi rotor yang lebih rendah. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>k_L,IE2</code>, <code>k_L,IE3</code>: rasio arus rotor terkunci pada motor efisiensi standar dan premium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai katalog <code>I_L</code> motor lama dan baru secara langsung. Jika rasio naik dari 6,5 ke 7,8, verifikasi ulang jatuh tegangan starting dan koordinasi magnetis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 55 kW, 400 V kelas NE dengan <code>S_L/P_N = 7,2 kVA/kW</code> menghasilkan <code>I_L = 571,6 A</code>. <strong>Latihan:</strong> Jika motor lama memiliki <code>I_L = 580 A</code> dan motor IE4 memiliki <code>I_L = 710 A</code> pada panjang kabel sama, hitung persentase kenaikan jatuh tegangan starting.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak rasio <code>S_L/P_N</code> wajib merujuk data pabrikan motor yang dipasang.</p>
  <h4>Keterkaitan</h4><p>Menyambung pembahasan kelas efisiensi Subbab 1C ke evaluasi proteksi magnetis Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengganti motor IE2 dengan IE3/IE4 tanpa mengecek ulang ambang trip magnetis pemutus sirkuit yang sering trip sesaat saat start.</p>
  </details>
  <details>
  <summary><h3>F. Motor Ex eb (increased safety) dan batas arus starting</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan arus rotor terkunci pada area berbahaya sesuai rujukan silang IEC 60079-7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa hubungan antara arus rotor terkunci <code>I_A/I_N</code>, waktu aman <code>t_E</code>, dan pemilihan kabel di area berpotensi ledakan.</p>
  <h4>Poin bahasan</h4><p>Membahas rujukan IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) klausul 6.2 &amp; 9.2 yang mengarahkan batas <code>S_L</code> motor Ex eb ke IEC 60079-7. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_E</code>: waktu pemanasan maksimum yang diizinkan pada rotor terkunci (s); <code>I_A/I_N</code>: rasio arus starting motor Ex eb.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan waktu trip relai proteksi pada arus <code>I_A</code> lebih kecil daripada <code>t_E</code> (mempertimbangkan jatuh tegangan kabel).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor Ex eb 75 kW, 690 V dengan <code>S_L/P_N = 6,5 kVA/kW</code> menarik <code>I_L = 407,9 A</code>. <strong>Latihan:</strong> Jika <code>t_E = 9,5 s</code> dan jatuh tegangan starting memperpanjang waktu akselerasi menjadi 7,8 s, tentukan margin waktu terhadap <code>t_E</code>.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi instalasi zona berbahaya (ATEX/IECEx) memerlukan verifikasi menyeluruh di luar ruang lingkup buku sizing kabel ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan verifikasi jatuh tegangan dinamis pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan ukuran kabel di area Ex eb sehingga jatuh tegangan berlebih menaikkan waktu start melampaui batas <code>t_E</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengaruh Torsi Beban, Inersia (J), dan Waktu Akselerasi terhadap Arus Starting</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan dinamika mekanis beban dengan lamanya arus starting mengalir melalui kabel.</p>
  <details>
  <summary><h3>A. Persamaan waktu akselerasi dari torsi percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung durasi starting motor dari momen inersia total dan torsi bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu akselerasi <code>t_s</code> motor induksi berdasarkan inersia beban dan selisih torsi motor terhadap beban.</p>
  <h4>Poin bahasan</h4><p>Membahas parameter <code>J_M</code> dan <code>J</code> eksternal dalam IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) serta implikasi durasi arus tinggi pada kabel. Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>J_tot</code>: momen inersia total motor dan beban (kg&middot;m&sup2;); <code>&omega;</code>: kecepatan sudut nominal (rad/s); <code>T_acc</code>: torsi percepatan rata-rata (N&middot;m); <code>t_s</code>: waktu akselerasi (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>&omega; = 2&pi;n / 60</code> dan <code>t_s = (J_tot &times; &omega;) / (T_m - T_load)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 1.470 rpm dengan <code>J_tot = 12,5 kg&middot;m&sup2;</code>, torsi motor rata-rata <code>280 N&middot;m</code>, dan torsi beban <code>150 N&middot;m</code> membutuhkan <code>t_s = 14,80 s</code>. <strong>Latihan:</strong> Hitung <code>t_s</code> jika <code>J_tot = 18 kg&middot;m&sup2;</code>, <code>n = 1.480 rpm</code>, <code>T_m = 340 N&middot;m</code>, dan <code>T_load = 190 N&middot;m</code>.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan torsi percepatan rata-rata; integrasi kurva torsi-kecepatan diskrit diperlukan bila kurva memiliki cekungan pull-up curam.</p>
  <h4>Keterkaitan</h4><p>Menjadi input durasi <code>t_s</code> bagi perhitungan energi <code>I^2t</code> di Subbab 2C dan verifikasi kabel di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh motor mulai dalam 2 detik tanpa memeriksa inersia kipas sentrifugal atau flywheel.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik beban inersia tinggi (kipas, blower, crusher)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan profil starting beban ringan, menengah, dan berat bagi beban termal kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gabungan momen inersia motor dan beban yang ditransmisikan melalui kotak roda gigi atau sabuk.</p>
  <h4>Poin bahasan</h4><p>Membahas penjumlahan inersia <code>J_tot = J_M + J_ext</code> sesuai rujukan IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan implikasi pada kelas trip proteksi dalam ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60034-12:2024; ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>J_M</code>: inersia rotor motor (kg&middot;m&sup2;); <code>J_ext</code>: inersia beban terefleksi ke poros motor (kg&middot;m&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika melalui rasio transmisi <code>i = n_motor / n_beban</code>, gunakan <code>J_ext = J_beban / i^2</code>, lalu jumlahkan <code>J_tot = J_M + J_ext</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan <code>J_M = 3,2 kg&middot;m&sup2;</code>, <code>J_ext = 8,0 kg&middot;m&sup2;</code>, <code>n = 1.480 rpm</code>, dan torsi percepatan bersih <code>145 N&middot;m</code>, waktu start adalah <code>t_s = 11,97 s</code>. <strong>Latihan:</strong> Sebuah blower berinersia <code>48 kg&middot;m&sup2;</code> diputar melalui rasio puli <code>i = 2,0</code>; hitung <code>J_ext</code> pada poros motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kelelahan mekanis poros maupun desain kopling.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan Bab 14 untuk memastikan gawai proteksi tidak trip saat akselerasi normal.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan inersia beban secara langsung tanpa membagi kuadrat rasio reduksi kecepatan.</p>
  </details>
  <details>
  <summary><h3>C. Dampak penurunan tegangan terhadap waktu akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan kuadrat antara tegangan terminal motor dan torsi starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi pertambahan waktu akselerasi akibat jatuh tegangan kabel yang berlebihan saat starting.</p>
  <h4>Poin bahasan</h4><p>Membahas hukum <code>T &prop; U^2</code> dan risiko kegagalan start sesuai panduan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_start/U_N</code>: rasio tegangan terminal saat starting; <code>T_start,red</code>: torsi starting tereduksi (N&middot;m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan <code>T_start,red = T_start,N &times; (U_start / U_N)^2</code>. Untuk beban torsi rendah konstan, waktu akselerasi meningkat kira-kira berbanding terbalik terhadap <code>(U_start / U_N)^2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika jatuh tegangan 15% (<code>U_start/U_N = 0,85</code>), torsi turun menjadi <code>0,85^2 = 72,2%</code>. Waktu start ideal 4,0 s berpotensi memanjang menjadi <code>5,54 s</code>. <strong>Latihan:</strong> Hitung sisa torsi starting (dalam persen) apabila tegangan terminal jatuh hingga 78%.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan mengabaikan komponen torsi beban yang berubah terhadap kuadrat kecepatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen utama pembatasan jatuh tegangan starting pada Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa jatuh tegangan operasi normal 5% tanpa menyadari torsi starting anjlok menjadi 50–64% saat start pada kabel terlalu panjang.</p>
  </details>
  <details>
  <summary><h3>D. Energi kinetik akselerasi dan batas panas berulang</h3></summary>
  <p><strong>Catatan:</strong> Menilai efek kumulatif start-stop berulang terhadap temperatur kabel dan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi kinetik poros pada kecepatan nominal dan menghubungkannya dengan batas frekuensi start per jam.</p>
  <h4>Poin bahasan</h4><p>Membahas energi rotasi <code>E_k = 0,5 J &omega;^2</code> dan batas pemanasan kumulatif kabel menurut Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>E_k</code>: energi kinetik rotasi (J); <code>n_start</code>: jumlah start per jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>E_k = 0,5 &times; J_tot &times; &omega;^2</code>. Semakin besar <code>E_k</code> dan frekuensi start, semakin tinggi energi panas <code>I^2t</code> yang harus diserap kabel dan lilitan rotor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>J_tot = 14 kg&middot;m&sup2;</code> dan <code>n = 1.475 rpm</code> (<code>&omega; = 154,46 rad/s</code>), energi kinetik mencapai <code>167,01 kJ</code>. <strong>Latihan:</strong> Hitung energi kinetik (dalam kJ) jika motor 2-kutub <code>n = 2.950 rpm</code> memiliki <code>J_tot = 3,5 kg&middot;m&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Konduktivitas termal insulasi lilitan rotor tidak dihitung secara detail di sini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pertimbangan frekuensi start pada motor beban angkat/hoist dan pemilihan ukuran kabel di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan siklus tugas intermiten (sering start-stop) saat menentukan kapasitas hantar arus kabel feeder.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi batas waktu start aman terhadap kondisi kabel panjang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah ukuran kabel perlu dinaikkan untuk mencegah gagal akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan waktu start hasil koreksi tegangan dengan batas aman termal sistem starter.</p>
  <h4>Poin bahasan</h4><p>Membahas evaluasi terpadu arus starting, tegangan terminal, dan durasi akselerasi sesuai IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_s,kor</code>: waktu akselerasi terkoreksi tegangan (s); <code>t_trip,max</code>: batas waktu trip proteksi pada arus starting (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kondisi <code>t_s,kor &lt; t_trip,max</code> terpenuhi dengan margin minimal 20% agar motor tidak gagal start.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Waktu start nominal 6,5 s dengan tegangan terminal 88% menjadi <code>6,5 / 0,88^2 = 8,39 s</code>. Jika proteksi trip pada 10 s, marginnya <code>1,61 s</code> (16,1%). <strong>Latihan:</strong> Tentukan batas tegangan minimum agar waktu start 5,0 s tidak melampaui 7,5 s.</p>
  <h4>Batas Cakupan</h4><p>Validasi kurva TCC aktual gawai proteksi dibahas pada Bab 14 dan Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian dinamika starting sebelum masuk ke standar sistem kabel IEC 60364-5-52 di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kelas trip relai untuk mengatasi start lambat akibat kabel terlalu kecil alih-alih memperbesar penampang kabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Instalasi Referensi IEC 60364-5-52 (A1–G)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan kondisi peletakan fisik kabel motor industri ke dalam metode referensi resmi Tabel B.52.1 IEC 60364-5-52.</p>
  <details>
  <summary><h3>A. Metode A1 dan A2: kabel dalam dinding berinsulasi termal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi disipasi panas terburuk ketika kabel ditanam dalam dinding terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode referensi A1 (inti tunggal dalam konduit) dan A2 (multikore dalam konduit) serta implikasi penurunannya pada KHA.</p>
  <h4>Poin bahasan</h4><p>Membahas definisi Tabel B.52.1 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan perbandingan KHA tembaga 4 mm&sup2; (A1 vs C). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>A1</code>: konduktor berisolasi dalam konduit di dinding terisolasi termal; <code>A2</code>: kabel multikore dalam konduit di dinding terisolasi termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan jalur rute aktual; jika bahkan sebagian kecil (&gt;0,5 m) menembus dinding terisolasi termal, terapkan metode paling konservatif A1/A2 untuk segmen tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel XLPE tembaga 3-inti berbeban 4 mm&sup2; memiliki KHA <code>31 A</code> pada metode A1 dibanding <code>40 A</code> pada metode C (selisih <code>9 A</code> atau <code>22,5%</code> lebih rendah). <strong>Latihan:</strong> Jika motor membutuhkan <code>I_B = 26 A</code> dengan faktor koreksi gabungan <code>0,87</code>, tentukan apakah XLPE 4 mm&sup2; metode A1 mencukupi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup sistem tegangan rendah &le;1 kV menurut IEC 60364-5-52.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah wajib sebelum membaca tabel KHA di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai kolom metode C untuk kabel yang melewati partisi berinsulasi panas sehingga isolasi cepat rusak.</p>
  </details>
  <details>
  <summary><h3>B. Metode B1 dan B2: kabel dalam konduit atau trunking pada permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan kabel motor yang dilindungi pipa PVC/EMT atau trunking di dinding pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan metode B1 atau B2 berdasarkan konstruksi kabel (tunggal vs multikore) di dalam konduit.</p>
  <h4>Poin bahasan</h4><p>Membahas penerapan metode B1/B2 pada Tabel B.52.1 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) serta pengaruh sirkulasi udara di dalam pipa. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>B1</code>: konduktor berisolasi dalam konduit/trunking di dinding; <code>B2</code>: kabel multikore dalam konduit/trunking di dinding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio pengisian konduit (maksimal sekitar 40% luas dalam untuk 3 kabel atau lebih) dan cocokkan kolom B1/B2 dengan tabel isolasi yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pipa berdiameter dalam 25 mm memiliki luas penampang <code>&pi; &times; 12,5^2 = 490,9 mm&sup2;</code>; batas isi 40% adalah <code>196,3 mm&sup2;</code>. Jika satu kabel multikore berdiameter luar 13 mm (luas <code>132,7 mm&sup2;</code>), rasio isi adalah <code>27,0%</code> (aman). <strong>Latihan:</strong> Hitung rasio pengisian pipa diameter dalam 32 mm untuk tiga kabel berdiameter luar masing-masing 11 mm.</p>
  <h4>Batas Cakupan</h4><p>Ketentuan ketahanan mekanis konduit baja/EMT merujuk standar produk terpisah (IEC 61386).</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan faktor pengelompokan konduit di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran konduit terlalu sempit sehingga kabel terjepit dan mengalami pemanasan berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Metode C: kabel diklem langsung pada dinding atau langit-langit</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi jalur kabel terbuka yang diklem rapi di permukaan padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode C untuk kabel multikore atau inti tunggal yang dipasang langsung pada dinding beton atau struktur baja.</p>
  <h4>Poin bahasan</h4><p>Membahas efisiensi pelepasan panas metode C menurut IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan penggunaan klem tahan hubung singkat. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C</code>: kabel inti tunggal atau multikore dipasang langsung (clipped direct) pada permukaan kayu/beton/baja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jarak antar-klem memenuhi rekomendasi pabrikan kabel dan tidak ada lapisan insulasi termal yang menutup permukaan kabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk kabel XLPE 3-inti berbeban 2,5 mm&sup2;, metode C menyediakan <code>30 A</code> dibanding <code>23 A</code> pada metode A1 (kenaikan <code>30,4%</code>). <strong>Latihan:</strong> Hitung persentase kenaikan KHA metode C dibanding A1 untuk kabel XLPE 1,5 mm&sup2; (<code>22 A</code> vs <code>17 A</code>).</p>
  <h4>Batas Cakupan</h4><p>Pemasangan langsung di bawah sinar matahari penuh wajib diberi koreksi tambahan suhu permukaan.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai acuan perbandingan terhadap metode E/F di rak kabel (Subbab 5E).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel metode C untuk kabel yang sebenarnya dibundel rapat dalam saluran lantai tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Metode D1 dan D2: kabel dalam pipa tanam dan tanam langsung di tanah</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rute feeder motor antar-gedung yang melintasi bawah tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode D1 (dalam saluran/duct bawah tanah) dan D2 (tanam langsung di tanah) serta faktor lingkungan tanah.</p>
  <h4>Poin bahasan</h4><p>Membahas suhu tanah acuan 20 &deg;C, resistivitas termal tanah 2,5 K&middot;m/W, dan kedalaman acuan 0,7 m dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>D1</code>: kabel dalam pipa/saluran bawah tanah; <code>D2</code>: kabel tanam langsung tanpa pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah kabel memakai pipa pelindung (D1) atau pasir urug langsung (D2), lalu siapkan faktor koreksi suhu tanah, resistivitas, dan kedalaman (Bab 10).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Feeder pompa luar ruangan sepanjang 80 m diletakkan 65 m pada tray terbuka (metode E) dan 15 m di dalam pipa HDPE bawah jalan (metode D1). Kapasitas kabel dibatasi oleh segmen terlemah (D1). Jika <code>I_z(E) = 95 A</code> dan <code>I_z(D1) = 78 A</code>, arus desain maksimum aman adalah <code>78 A</code>. <strong>Latihan:</strong> Jika suatu rute memiliki 3 segmen dengan <code>I_z</code> masing-masing 110 A, 86 A, dan 94 A, tentukan batas KHA efektif rute tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kabel tanah tegangan menengah (&gt;1 kV) dibahas pada Buku 44 Kabel XLPE rumpun Transmisi dan Distribusi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 10 (koreksi tanah).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas udara 30 &deg;C untuk kabel bawah tanah yang terbungkus pipa beton kering.</p>
  </details>
  <details>
  <summary><h3>E. Metode E, F, dan G: kabel pada rak berlubang, ladder, dan udara bebas</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode referensi paling umum untuk panel MCC dan jalur feeder pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode E (multikore), F (inti tunggal bersentuhan), dan G (inti tunggal berjarak) pada rak berlubang atau ladder.</p>
  <h4>Poin bahasan</h4><p>Membahas Tabel B.52.10 hingga B.52.13 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan penggunaan metode E/F untuk kabel motor industri. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>E</code>: kabel multikore di udara bebas/rak berlubang/ladder; <code>F</code>: kabel inti tunggal bersentuhan (trefoil atau datar); <code>G</code>: kabel inti tunggal berjarak minimal 1 diameter kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan jarak celah minimal dari dinding (&ge;20 mm) dan lubang ventilasi tray (&ge;30%) agar metode E/F sah digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga kabel inti tunggal berdiameter luar <code>D = 18 mm</code> yang dipasang berjarak 1D membutuhkan lebar jalur minimal <code>3&times;18 + 2&times;18 = 90 mm</code> (belum termasuk margin tepi 20 mm kiri-kanan sehingga total <code>130 mm</code>). <strong>Latihan:</strong> Hitung lebar minimum ladder untuk empat buah kabel multikore berdiameter <code>26 mm</code> yang dipasang berjarak 1D antarkabel dengan margin tepi 25 mm di kedua sisi.</p>
  <h4>Batas Cakupan</h4><p>Susunan trefoil vs datar dan arus eddy pada pelat baja dibahas terpisah pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pemilihan faktor pengelompokan tray Tabel B.52.20/B.52.21 di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kabel 3 lapis di tray solid tanpa lubang lalu tetap mengklaim metode E satu lapis.</p>
  </details>
  <details>
  <summary><h3>F. Segmentasi rute campuran dan penentuan segmen pembatas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus rute kabel motor yang melewati beberapa kondisi lingkungan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rute kabel bertingkat dan memilih penampang berdasarkan segmen dengan kapasitas terendah.</p>
  <h4>Poin bahasan</h4><p>Membahas prinsip titik lemah termal rute sesuai praktik Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_z,min</code>: kapasitas hantar arus terendah sepanjang seluruh rute kabel (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi rute menjadi segmen homogen (panel MCC, tray panas, dinding, bawah tanah), hitung <code>I_z,i</code> setiap segmen, lalu tetapkan <code>I_z = min(I_z,1, I_z,2, ..., I_z,n)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rute motor 55 kW terdiri atas: (1) tray berlubang 40 &deg;C (<code>I_z = 128 A</code>), (2) bundel konduit di dekat oven 50 &deg;C (<code>I_z = 92 A</code>), (3) klem dinding 35 &deg;C (<code>I_z = 115 A</code>). Nilai pembatas rute adalah <code>92 A</code>. <strong>Latihan:</strong> Tentukan apakah motor dengan <code>I_B = 96 A</code> boleh memakai rute tersebut tanpa menaikkan penampang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen termal ruang mesin secara struktural.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman metode instalasi Bab 5 sebelum masuk ke tabel numerik KHA di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan suhu atau faktor koreksi sepanjang rute, padahal kegagalan isolasi selalu dimulai di segmen terpanas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kapasitas Hantar Arus (Iz) Dasar Kabel Tembaga dan Aluminium</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pembacaan tabel KHA IEC 60364-5-52 untuk konduktor tembaga dan aluminium serta pemilihan penampang awal berdasarkan arus beban.</p>
  <details>
  <summary><h3>A. Pembacaan Tabel B.52.4 (Cu/PVC 3 inti berbeban)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penampang kabel PVC tembaga pada kondisi referensi udara 30 &deg;C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih luas penampang kabel PVC tembaga 3-inti berbeban berdasarkan Tabel B.52.4 IEC 60364-5-52.</p>
  <h4>Poin bahasan</h4><p>Membahas suhu konduktor maksimum 70 &deg;C, suhu referensi udara 30 &deg;C, dan konduktor tiga fasa pada IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_t</code>: kapasitas hantar arus tabel sebelum faktor koreksi (A); <code>S</code>: luas penampang nominal konduktor (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ukuran terkecil <code>S</code> yang memenuhi <code>I_t &ge; I_n / C_tot</code> pada kolom metode instalasi yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan arus desain <code>I_B = 28 A</code> dan <code>C_tot = 0,87</code>, dibutuhkan <code>I_t &ge; 28 / 0,87 = 32,18 A</code>. Bila satu ukuran memberikan <code>I_t = 32 A</code> dan ukuran di atasnya <code>41 A</code>, pilih ukuran <code>41 A</code> karena <code>32 &lt; 32,18</code>. <strong>Latihan:</strong> Hitung <code>I_t</code> minimum jika <code>I_n = 50 A</code> dan faktor koreksi gabungan <code>C_tot = 0,74</code>.</p>
  <h4>Batas Cakupan</h4><p>Angka tabel selalu wajib diverifikasi terhadap lembar data pabrikan aktual (misalnya standar NYY/N2XY lokal).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap isolasi XLPE di Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah kebutuhan <code>I_t</code> (misalnya 32,18 A dianggap cukup dengan kabel 32 A).</p>
  </details>
  <details>
  <summary><h3>B. Pembacaan Tabel B.52.5 (Cu/XLPE 3 inti berbeban)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan batas suhu 90 &deg;C isolasi XLPE untuk efisiensi penampang kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kabel tembaga berisolasi XLPE/EPR dari Tabel B.52.5 dan menghitung rasio kenaikan KHA dibanding PVC.</p>
  <h4>Poin bahasan</h4><p>Membahas data Tabel B.52.5 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) (1,5 mm&sup2;: 17/22 A; 2,5 mm&sup2;: 23/30 A; 4 mm&sup2;: 31/40 A pada metode A1/C). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>XLPE</code>: Cross-Linked Polyethylene (suhu konduktor 90 &deg;C); <code>EPR</code>: Ethylene Propylene Rubber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kolom A1–D2 sesuai metode instalasi dan pastikan terminal MCC/motor mampu menahan kenaikan suhu konduktor atau batasi arus pada tingkat PVC 70 &deg;C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada metode C, XLPE 4 mm&sup2; mampu menghantarkan <code>40 A</code>. Untuk beban <code>I_B = 34 A</code> dengan <code>C_tot = 0,91</code>, dibutuhkan <code>I_t &ge; 37,36 A</code> sehingga XLPE 4 mm&sup2; masih mencukupi (40 &ge; 37,36 A). <strong>Latihan:</strong> Periksa apakah XLPE 2,5 mm&sup2; metode A1 (<code>23 A</code>) cukup untuk motor <code>I_B = 19,5 A</code> pada <code>C_tot = 0,82</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat tahan api/LSZH khusus pada jalur evakuasi.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan evaluasi batas suhu terminal di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan beban kabel XLPE hingga suhu 90 &deg;C padahal terminal kontaktor hanya dirating untuk 70 &deg;C.</p>
  </details>
  <details>
  <summary><h3>C. Konduktor aluminium vs tembaga dan rasio luas penampang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran setara aluminium untuk feeder motor berdaya besar yang panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rasio konversi luas penampang tembaga ke aluminium berdasarkan konduktivitas listriknya.</p>
  <h4>Poin bahasan</h4><p>Membahas perbandingan resistivitas tembaga (&approx;0,0175 &Omega;&middot;mm&sup2;/m) vs aluminium (&approx;0,0283 &Omega;&middot;mm&sup2;/m) pada suhu 20 &deg;C serta tabel Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&rho;_Cu</code>, <code>&rho;_Al</code>: resistivitas konduktor (&Omega;&middot;mm&sup2;/m); <code>S_Al</code>, <code>S_Cu</code>: luas penampang aluminium dan tembaga (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk resistansi DC yang sama, hitung <code>S_Al = S_Cu &times; (&rho;_Al / &rho;_Cu) &approx; 1,62 &times; S_Cu</code>, lalu pilih ukuran standar terdekat di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Mengganti kabel tembaga <code>95 mm&sup2;</code> dengan aluminium untuk resistansi setara membutuhkan <code>95 &times; (0,0283 / 0,0175) = 153,6 mm&sup2;</code>, sehingga dipilih ukuran standar <code>185 mm&sup2;</code> Al. <strong>Latihan:</strong> Hitung ukuran standar aluminium setara (pilihan: 50, 70, 95, 120, 150 mm&sup2;) untuk kabel tembaga <code>70 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan konduktor aluminium wajib menggunakan sepatu kabel bimetalik dan torsi pengencangan khusus (Bab 20).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perbandingan jatuh tegangan (Bab 11) dan ketahanan hubung singkat (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lug tembaga langsung pada kabel aluminium tanpa pasta antioksidan atau transisi bimetal sehingga timbul korosi galvanik.</p>
  </details>
  <details>
  <summary><h3>D. Tabel B.52.10–B.52.13 untuk metode E, F, dan G</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel KHA khusus rak kabel berlubang dan instalasi udara bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan harus berpindah dari Tabel B.52.4/B.52.5 ke Tabel B.52.10–B.52.13.</p>
  <h4>Poin bahasan</h4><p>Membahas pembagian tabel KHA IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1): B.52.10 (Cu/PVC), B.52.11 (Al/PVC), B.52.12 (Cu/XLPE), dan B.52.13 (Al/XLPE). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>K_E/F/G</code>: pemilihan tabel udara bebas sesuai material konduktor dan isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan material dan isolasi terlebih dahulu, pastikan metode adalah E, F, atau G, baru baca nilai arus nominal pada suhu udara acuan 30 &deg;C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika beban <code>I_n = 160 A</code> dengan <code>C_a = 0,91</code> (40 &deg;C XLPE) dan <code>C_g = 0,85</code> (tray berdekatan), dibutuhkan <code>I_t &ge; 160 / (0,91 &times; 0,85) = 206,9 A</code>. <strong>Latihan:</strong> Hitung kebutuhan <code>I_t</code> untuk beban <code>I_n = 250 A</code> dengan <code>C_a = 0,87</code> dan <code>C_g = 0,77</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk susunan kabel satu lapis atau berjarak sesuai syarat Tabel B.52.20/B.52.21.</p>
  <h4>Keterkaitan</h4><p>Mendukung perhitungan konduktor paralel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai dari tabel kabel inti tunggal bersentuhan untuk kabel yang sebenarnya diletakkan terpisah.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan ukuran standar IEC 60228 dari nilai hitung</h3></summary>
  <p><strong>Catatan:</strong> Membulatkan kebutuhan penampang teoretis ke seri ukuran kabel pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan hasil kebutuhan penampang minimum ke seri standar IEC 60228 (1,5 hingga 630 mm&sup2;).</p>
  <h4>Poin bahasan</h4><p>Membahas deret ukuran standar 1,5; 2,5; 4; 6; 10; 16; 25; 35; 50; 70; 95; 120; 150; 185; 240; 300; 400; 500; 630 mm&sup2; pada Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>S_min</code>: luas penampang minimum hasil perhitungan (mm&sup2;); <code>S_std</code>: ukuran standar terpilih (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bulatkan ke atas (ceiling) ke ukuran standar berikutnya. Pertimbangkan cadangan pertumbuhan beban 10–20% bila panel direncanakan untuk ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika hasil perhitungan memberikan kebutuhan minimum <code>12,4 mm&sup2;</code>, ukuran standar yang dipilih adalah <code>16 mm&sup2;</code> (selisih margin <code>+29,0%</code>). <strong>Latihan:</strong> Tentukan ukuran standar yang tepat dan margin luasnya apabila perhitungan membutuhkan <code>42,8 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Penampang di atas 240 mm&sup2; umumnya sulit ditekuk di panel MCC dan sebaiknya dievaluasi sebagai kabel paralel (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Dipakai di setiap akhir prosedur sizing pada Bab 11–18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel ukuran non-standar yang tidak tersedia di pasar lokal sehingga memperlambat pengadaan.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh faktor beban dan derating siklik motor</h3></summary>
  <p><strong>Catatan:</strong> Membedakan beban S1 kontinu dari tugas S2/S3 jangka pendek pada suhu kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah ukuran kabel motor tugas S2/S3 dapat memanfaatkan konstanta waktu termal kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas konsep kapasitas termal kontinu dibanding beban intermiten menurut prinsip Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>DF</code>: duty factor atau faktor durasi siklik (%); <code>I_eq</code>: arus termal ekuivalen RMS (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk konservatif industri, gunakan arus nominal penuh <code>I_B</code>. Bila dilakukan evaluasi siklik khusus, hitung <code>I_eq = &radic;(&Sigma; I_i^2 t_i / &Sigma; t_i)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor menjalankan siklus 30 A selama 10 menit dan berhenti 5 menit. Arus RMS ekuivalennya adalah <code>&radic;((30^2 &times; 10 + 0) / 15) = 24,49 A</code>. <strong>Latihan:</strong> Hitung <code>I_eq</code> untuk motor 45 A selama 6 menit, 18 A selama 6 menit, dan 0 A selama 8 menit.</p>
  <h4>Batas Cakupan</h4><p>Wajib memastikan suhu konduktor puncak selama pulsa beban tidak melampaui suhu isolasi maksimum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis tugas intermiten yang diperkenalkan di Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arus rata-rata aritmetika alih-alih arus RMS kuadrat saat menghitung pemanasan kabel.</p>
  </details>
  <details>
  <summary><h3>G. Verifikasi silang KHA kabel terhadap kapasitas pemutus sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan parameter kabel awal sebelum masuk ke koreksi lingkungan dan proteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfirmasi apakah ukuran kabel yang dipilih menyediakan ruang untuk rating standar pemutus sirkuit.</p>
  <h4>Poin bahasan</h4><p>Membahas prinsip <code>I_B &le; I_n &le; I_z</code> awal dari Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_z</code>: KHA efektif setelah koreksi (A); <code>I_n</code>: arus nominal atau setelan proteksi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek awal: pilih <code>I_n</code> standar di atas <code>I_B</code>, hitung <code>I_t,min = I_n / C_tot</code>, lalu pilih <code>S</code> yang menghasilkan <code>I_z &ge; I_n</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor dengan <code>I_B = 28,3 A</code> diproteksi CB berating standar <code>I_n = 32 A</code>. Bila <code>C_tot = 0,80</code>, dibutuhkan <code>I_t &ge; 32 / 0,80 = 40 A</code>. <strong>Latihan:</strong> Tentukan <code>I_n</code> standar (pilihan: 40, 50, 63 A) dan <code>I_t,min</code> bila <code>I_B = 46 A</code> dan <code>C_tot = 0,76</code>.</p>
  <h4>Batas Cakupan</h4><p>Aturan tripping konvensional <code>I_2 &le; 1,45 I_z</code> dibahas mendalam pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju koreksi isolasi (Bab 7) dan suhu ambien (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengecek <code>I_B &le; I_z</code> saja dan melupakan bahwa <code>I_n</code> pemutus sirkuit sering berada satu tingkat lebih tinggi dari <code>I_B</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Isolasi PVC vs XLPE/EPR dan Batas Suhu Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan sifat termal dan dielektrik isolasi PVC dan XLPE/EPR beserta batas suhu terminal switchgear.</p>
  <details>
  <summary><h3>A. Batas suhu kontinu 70 °C (PVC) vs 90 °C (XLPE/EPR)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dampak kenaikan temperatur kerja terhadap usia pakai isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung selisih kenaikan suhu izin <code>&Delta;&theta;</code> antara kabel PVC dan XLPE pada suhu ambien tertentu.</p>
  <h4>Poin bahasan</h4><p>Membahas batas suhu operasi kontinu 70 &deg;C untuk PVC dan 90 &deg;C untuk XLPE/EPR sesuai IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan Prysmian Electrical Information for Low Voltage Cables. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&theta;_max</code>: suhu konduktor maksimum izin (&deg;C); <code>&theta;_a</code>: suhu lingkungan (&deg;C); <code>&Delta;&theta; = &theta;_max - &theta;_a</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan margin termal kedua isolasi menggunakan <code>&Delta;&theta; = &theta;_max - &theta;_a</code>; rasio arus izin kira-kira sebanding dengan <code>&radic;(&Delta;&theta;_XLPE / &Delta;&theta;_PVC)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada suhu ambien 40 &deg;C, PVC memiliki <code>&Delta;&theta; = 70 - 40 = 30 K</code> sedangkan XLPE memiliki <code>&Delta;&theta; = 90 - 40 = 50 K</code>; rasio arus idealnya sekitar <code>&radic;(50/30) = 1,29</code>. <strong>Latihan:</strong> Hitung rasio <code>&radic;(&Delta;&theta;_XLPE / &Delta;&theta;_PVC)</code> pada suhu ambien 45 &deg;C dan 50 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kondisi tunak; batas suhu hubung singkat dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar faktor koreksi suhu pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PVC di ruang kompresor bersuhu 55 &deg;C dengan asumsi margin suhu masih aman.</p>
  </details>
  <details>
  <summary><h3>B. Batas suhu hubung singkat (160 °C PVC vs 250 °C XLPE)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan XLPE saat terjadi gangguan hubung singkat energi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan konstanta material <code>k</code> untuk isolasi PVC dan XLPE pada analisis adiabatik.</p>
  <h4>Poin bahasan</h4><p>Membahas nilai suhu awal/akhir dan rujukan <code>k = 143</code> (Cu/PVC) serta <code>k = 115</code> (penampang besar) dan <code>k = 143</code>/176 (XLPE) dalam Siemens Dimensioning the protective conductor (IEC 60364-5-54 Tabel A.54.2) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Siemens, Dimensioning the protective conductor — IEC 60364-5-54 Tabel A.54.2 (2022).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&theta;_f</code>: suhu maksimum konduktor saat hubung singkat (&deg;C); <code>k</code>: faktor material adiabatik (A&middot;&radic;s/mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai <code>k</code> resmi dari IEC 60364-4-43 / 5-54 sesuai suhu awal dan akhir aktual isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan <code>S = 16 mm&sup2;</code> tembaga, energi tahan hubung singkat kabel PVC (<code>k = 115</code>) adalah <code>(115 &times; 16)^2 = 3.385.600 A^2s</code>, sedangkan XLPE (<code>k = 143</code>) mencapai <code>(143 &times; 16)^2 = 5.234.944 A^2s</code> (+54,6%). <strong>Latihan:</strong> Hitung persentase kenaikan ketahanan <code>I^2t</code> dari PVC (<code>k = 115</code>) ke XLPE (<code>k = 143</code>) pada penampang <code>25 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk durasi gangguan &le;5 detik (kondisi adiabatik).</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara penuh pada perhitungan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai <code>k = 143</code> untuk PVC berinti besar di atas 300 mm&sup2; yang seharusnya lebih rendah (<code>k = 103</code>).</p>
  </details>
  <details>
  <summary><h3>C. Kesesuaian suhu terminal kontaktor dan MCB (70 °C limit)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan terminal switchgear saat menggunakan kabel XLPE 90 &deg;C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arus maksimum aman kabel XLPE yang disambungkan ke terminal berating 70 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Membahas batasan suhu terminal perangkat menurut Schneider Electric Electrical Installation Guide (Chapter G & H) dan praktik pembatasan arus ke kapasitas PVC. Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_z,term</code>: batas arus kabel agar suhu terminal tidak melebihi rating perangkat (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terminal kontaktor/CB hanya tersertifikasi 70 &deg;C, gunakan nilai KHA PVC sebagai batas operasi meskipun kabel fisiknya berisolasi XLPE.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel XLPE 4 mm&sup2; metode C memiliki KHA <code>40 A</code> pada 90 &deg;C, tetapi jika dibatasi rating terminal 70 &deg;C maka desain beban disarankan mengikuti batas PVC 4 mm&sup2; (sekitar <code>32 A</code>). <strong>Latihan:</strong> Jelaskan apakah arus beban 37 A boleh dihubungkan langsung ke kontaktor berterminal 70 &deg;C memakai kabel XLPE 4 mm&sup2; tanpa jumper tambahan.</p>
  <h4>Batas Cakupan</h4><p>Tipe konektor khusus berating 90 &deg;C/105 &deg;C memungkinkan pemanfaatan penuh kapasitas XLPE.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan praktik terminasi pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kabel XLPE pada arus 90 &deg;C langsung ke terminal plastik kontaktor sehingga rumah terminal meleleh.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Arrhenius dan penuaan termal isolasi akibat kelebihan beban</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi percepatan kerusakan isolasi bila suhu operasi melampaui batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi penyusutan umur pakai isolasi menggunakan aturan pendekatan kenaikan 8–10 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Membahas prinsip penuaan kimia isolasi polimer dan hubungan langsung terhadap pembatasan suhu kontinu IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>L_0</code>: umur desain isolasi (tahun); <code>&Delta;T_over</code>: kelebihan suhu di atas rating maksimum (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis: setiap kelebihan suhu kontinu sekitar 10 K memangkas umur pakai isolasi menjadi setengahnya, <code>L = L_0 &times; 0,5^(&Delta;T_over/10)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel dengan umur desain <code>20 tahun</code> yang dipaksa bekerja 10 K di atas batas maksimumnya diperkirakan bertahan <code>20 &times; 0,5^1 = 10 tahun</code>; pada +20 K turun menjadi <code>5 tahun</code>. <strong>Latihan:</strong> Hitung perkiraan umur pakai jika umur desain 25 tahun dan suhu kontinu berlebih 15 K.</p>
  <h4>Batas Cakupan</h4><p>Rumus merupakan pendekatan ilustratif termal; degradasi UV, kelembapan, dan minyak tidak diperhitungkan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan keamanan di balik faktor koreksi suhu Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap beban lebih 10% yang berlangsung terus-menerus tidak berbahaya asalkan kabel belum terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan PVC vs XLPE pada lingkungan industri</h3></summary>
  <p><strong>Catatan:</strong> Membuat keputusan pemilihan isolasi berdasarkan suhu, biaya, dan risiko hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks pemilihan isolasi PVC versus XLPE/EPR untuk proyek motor pabrik.</p>
  <h4>Poin bahasan</h4><p>Membahas perbandingan sifat mekanis, fleksibilitas tekuk, ketahanan kimia ringan, dan efisiensi KHA dari Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_bend</code>: radius tekuk minimum kabel (kelipatan diameter luar <code>D</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan XLPE untuk lingkungan panas (&ge;40 &deg;C), arus hubung singkat tinggi, atau ruang tray sempit. Gunakan PVC untuk instalasi dalam ruang sejuk berbiaya rendah dengan radius tekuk lebih longgar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel multikore XLPE berdiameter <code>22 mm</code> dengan rasio tekuk <code>12D</code> membutuhkan radius belokan minimal <code>12 &times; 22 = 264 mm</code>. <strong>Latihan:</strong> Hitung selisih radius tekuk minimum antara kabel PVC <code>10D</code> dan XLPE <code>12D</code> berdiameter luar <code>28 mm</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kabel tahan api (fire-resistant) berbasis mika atau isolasi mineral.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke penerapan faktor suhu di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih kabel XLPE kaku untuk motor bergerak (crane/hoist) yang seharusnya memakai kabel fleksibel EPR/karet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Faktor Koreksi Suhu Ambien Udara dan Tanah (Ca / Ct)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan Tabel B.52.14 dan B.52.15 IEC 60364-5-52 serta rumus interpolasi suhu non-standar.</p>
  <details>
  <summary><h3>A. Faktor koreksi suhu udara Tabel B.52.14</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan KHA kabel terhadap suhu ruang pabrik tropis di atas 30 &deg;C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca faktor koreksi <code>C_a</code> untuk isolasi PVC dan XLPE pada suhu udara 35–55 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Membahas nilai standar Tabel B.52.14 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) (misalnya pada 40 &deg;C: PVC 0,87 dan XLPE 0,91). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_a</code>: faktor koreksi suhu udara ambien (tanpa satuan); <code>&theta;_a</code>: suhu udara sekitar kabel (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan KHA tabel dengan <code>C_a</code>, atau bagi kebutuhan arus proteksi: <code>I_t &ge; I_n / C_a</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada suhu 40 &deg;C di udara, kabel PVC berating tabel <code>50 A</code> memiliki KHA terkoreksi <code>50 &times; 0,87 = 43,5 A</code>, sedangkan XLPE berating <code>50 A</code> menjadi <code>50 &times; 0,91 = 45,5 A</code>. <strong>Latihan:</strong> Tentukan <code>I_t</code> minimum pada suhu 40 &deg;C untuk beban <code>I_n = 63 A</code> bila memakai isolasi PVC dan bila memakai XLPE.</p>
  <h4>Batas Cakupan</h4><p>Suhu acuan udara IEC adalah 30 &deg;C; beberapa standar nasional menggunakan 35–40 &deg;C sebagai acuan.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan termal Bab 7 dan dipadukan dengan faktor pengelompokan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu ruangan ber-AC 25 &deg;C untuk kabel yang sebenarnya berjalan di atas plafon pabrik bersuhu 42 &deg;C.</p>
  </details>
  <details>
  <summary><h3>B. Rumus umum perhitungan Ca untuk suhu udara sembarang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor koreksi secara analitis saat suhu tidak tercantum persis di tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai <code>C_a</code> menggunakan rumus akar rasio selisih suhu izin terhadap suhu acuan 30 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Membahas dasar fisika disipasi panas Tabel B.52.14 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan verifikasi terhadap nilai tabel. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&theta;_max</code>: suhu konduktor maksimum (&deg;C); <code>&theta;_ref</code>: suhu acuan udara (30 &deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>C_a = &radic;((&theta;_max - &theta;_a) / (&theta;_max - &theta;_ref))</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk XLPE (<code>&theta;_max = 90 &deg;C</code>) pada <code>&theta;_a = 45 &deg;C</code>, <code>C_a = &radic;((90-45)/(90-30)) = &radic;(45/60) = 0,866</code>. <strong>Latihan:</strong> Hitung <code>C_a</code> analitis untuk PVC (<code>&theta;_max = 70 &deg;C</code>) pada <code>&theta;_a = 45 &deg;C</code> dan <code>50 &deg;C</code>.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku dengan asumsi koefisien perpindahan panas konveksi dan radiasi konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi cepat untuk desain di ruang boiler atau kiln.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier kasar pada rentang suhu ekstrem dekat <code>&theta;_max</code> yang seharusnya mengikuti kurva akar kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Faktor koreksi suhu tanah Tabel B.52.15 (acuan 20 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan KHA kabel motor bawah tanah terhadap suhu tanah tropis Indonesia (25–30 &deg;C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi suhu tanah <code>C_t,g</code> dari suhu referensi 20 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Membahas acuan 20 &deg;C pada Tabel B.52.15 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan penyesuaian pada iklim tropis (25–30 &deg;C). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_t,g</code>: faktor koreksi suhu tanah; <code>&theta;_g</code>: suhu tanah pada kedalaman tanam (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>C_t,g = &radic;((&theta;_max - &theta;_g) / (&theta;_max - 20))</code> lalu cocokkan dengan Tabel B.52.15.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk kabel bawah tanah PVC (<code>&theta;_max = 70 &deg;C</code>) pada suhu tanah tropis <code>30 &deg;C</code>, <code>C_t,g = &radic;((70-30)/(70-20)) = &radic;0,80 = 0,894</code>. <strong>Latihan:</strong> Hitung <code>C_t,g</code> untuk kabel XLPE (<code>&theta;_max = 90 &deg;C</code>) pada suhu tanah <code>30 &deg;C</code> dan <code>35 &deg;C</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan koreksi resistivitas termal tanah yang dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan metode D1/D2 (Bab 5) dan faktor tanah (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi suhu tanah tropis 30 &deg;C karena mengira suhu tanah selalu sama dengan acuan Eropa 20 &deg;C.</p>
  </details>
  <details>
  <summary><h3>D. Kenaikan suhu akibat radiasi matahari langsung pada tray luar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan temperatur ambien efektif untuk kabel terbuka di bawah terik matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi suhu efektif udara pada tray luar ruangan tanpa atap peneduh.</p>
  <h4>Poin bahasan</h4><p>Membahas praktik penambahan margin suhu 10–15 K akibat radiasi surya sesuai panduan Schneider Electric Electrical Installation Guide (Chapter G & H) dan Prysmian Electrical Information for Low Voltage Cables. Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;&theta;_sun</code>: tambahan kenaikan suhu akibat radiasi matahari (K); <code>&theta;_eff</code>: suhu efektif ambien (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>&theta;_eff = &theta;_a,max + &Delta;&theta;_sun</code> (umumnya +10 K hingga +15 K untuk kabel hitam tanpa pelindung), kemudian hitung <code>C_a</code> pada <code>&theta;_eff</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika suhu udara luar maksimum <code>35 &deg;C</code> dan kabel hitam terekspos matahari langsung (<code>+15 K</code>), suhu efektif adalah <code>50 &deg;C</code>; untuk XLPE diperoleh <code>C_a = &radic;((90-50)/(90-30)) = 0,816</code>. <strong>Latihan:</strong> Hitung <code>C_a</code> bila dipasang peneduh surya sehingga <code>&Delta;&theta;_sun</code> turun menjadi <code>+5 K</code> pada udara <code>35 &deg;C</code>.</p>
  <h4>Batas Cakupan</h4><p>Warna selubung dan kecepatan angin lokal tidak dimodelkan secara CFD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan metode E/F di Bab 5 untuk pompa pengolahan air luar ruangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu udara teduh untuk kabel berjaket hitam di atas atap pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Suhu di dalam panel MCC dan ruang boiler</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai ambien desain di dekat sumber panas internal industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan suhu ambien desain konservatif untuk segmen kabel yang keluar dari panel MCC padat.</p>
  <h4>Poin bahasan</h4><p>Membahas gradien suhu internal panel dan area utilitas pabrik sesuai acuan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&theta;_panel</code>: suhu udara di dalam selubung panel MCC (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur atau estimasi suhu teratas di dalam panel (sering 10–15 K di atas suhu ruang), lalu gunakan suhu itu untuk segmen kabel di dalam saluran panel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ruang MCC bersuhu <code>32 &deg;C</code> dengan suhu bagian dalam kompartemen <code>45 &deg;C</code>. Untuk kabel PVC (<code>70 &deg;C</code>), <code>C_a = &radic;((70-45)/(70-30)) = 0,791</code>. <strong>Latihan:</strong> Bandingkan nilai <code>I_z</code> kabel PVC berating <code>80 A</code> pada suhu ruang <code>32 &deg;C</code> vs suhu dalam panel <code>45 &deg;C</code>.</p>
  <h4>Batas Cakupan</h4><p>Tata letak ventilasi dan pendingin panel MCC dibahas di Buku 01 rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain MCC (Buku 01) ke pemilihan kabel feeder (Buku 05).</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran kabel berdasarkan suhu ruang MCC ber-AC tetapi melupakan pemanasan lokal di dalam selubung tertutup.</p>
  </details>
  <details>
  <summary><h3>F. Menggabungkan faktor suhu dengan margin desain termal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur perhitungan faktor koreksi suhu gabungan sebelum faktor pengelompokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan KHA ketika beberapa segmen memiliki suhu berbeda.</p>
  <h4>Poin bahasan</h4><p>Membahas urutan aplikasi faktor koreksi <code>C_a</code> dan aturan perkalian dengan faktor lain dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_tot = C_a &times; C_g &times; C_r &times; C_d</code>: faktor koreksi total gabungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan <code>C_a</code> untuk titik terpanas sepanjang rute, kemudian kalikan dengan faktor pengelompokan <code>C_g</code> yang diperoleh di Bab 9.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika <code>C_a = 0,87</code> (suhu 40 &deg;C PVC) dan faktor pengelompokan <code>C_g = 0,70</code>, maka <code>C_tot = 0,87 &times; 0,70 = 0,609</code>. Beban <code>I_n = 40 A</code> membutuhkan <code>I_t &ge; 40 / 0,609 = 65,68 A</code>. <strong>Latihan:</strong> Hitung <code>I_t</code> minimum bila <code>I_n = 80 A</code>, <code>C_a = 0,91</code>, dan <code>C_g = 0,77</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat pendinginan aktif kabel (forced cooling).</p>
  <h4>Keterkaitan</h4><p>Langsung dilanjutkan oleh faktor pengelompokan <code>C_g</code> pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pengurangan persentase suhu dan pengelompokan alih-alih mengalikannya secara berurutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Faktor Koreksi Pengelompokan Sirkuit (Cg)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penurunan kapasitas hantar arus akibat pemanasan timbal balik (mutual heating) antar-kabel yang berdekatan.</p>
  <details>
  <summary><h3>A. Pengelompokan dalam bundel atau konduit (Tabel B.52.17)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derating kabel ketika beberapa sirkuit motor berbagi satu konduit atau trunking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor pengelompokan Tabel B.52.17 untuk 2 hingga 9 sirkuit yang dibundel rapat.</p>
  <h4>Poin bahasan</h4><p>Membahas nilai acuan Tabel B.52.17 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1): 3 sirkuit dibundel memberikan <code>C_g = 0,70</code>. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_c</code>: jumlah sirkuit tiga fasa aktif dalam satu kelompok; <code>C_g</code>: faktor koreksi pengelompokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah sirkuit berbeban kontinu (abaikan kabel kontrol berarus kecil &lt;30% beban), baca <code>C_g</code>, dan hitung <code>I_t &ge; I_n / (C_a &times; C_g)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga sirkuit motor identik masing-masing <code>I_n = 25 A</code> dibundel rapat dalam satu konduit (<code>C_g = 0,70</code>, <code>C_a = 1,0</code>) membutuhkan <code>I_t &ge; 25 / 0,70 = 35,71 A</code> per sirkuit. <strong>Latihan:</strong> Hitung kebutuhan <code>I_t</code> jika <code>I_n = 32 A</code>, <code>C_g = 0,70</code> (3 sirkuit), dan <code>C_a = 0,91</code>.</p>
  <h4>Batas Cakupan</h4><p>Sirkuit yang dibebani kurang dari 30% KHA kelompoknya dapat dikecualikan sesuai catatan IEC 60364-5-52.</p>
  <h4>Keterkaitan</h4><p>Melengkapi faktor suhu Bab 8 dan berhubungan dengan pengisian konduit Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu sirkuit tiga fasa sebagai tiga sirkuit terpisah sehingga <code>C_g</code> terlalu kecil dan tidak ekonomis.</p>
  </details>
  <details>
  <summary><h3>B. Kabel multikore satu lapis pada tray (Tabel B.52.20)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jarak antar-kabel di atas tray berlubang agar faktor koreksi tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih faktor pengelompokan kabel multikore bersentuhan versus berjarak pada rak kabel berlubang.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan pemanasan timbal balik kabel bersentuhan vs berjarak 1D pada Tabel B.52.20 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>s_gap</code>: jarak celah permukaan antarkabel pada tray (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya tray lebih lebar (jarak 1D, <code>C_g</code> mendekati 1,0) terhadap biaya penaikan penampang kabel jika dipasang rapat bersentuhan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Enam kabel multikore berjarak 1D menghasilkan <code>C_g = 1,00</code> (tanpa penalti), sedangkan bila bersentuhan turun menjadi sekitar <code>C_g = 0,72</code>. Untuk <code>I_n = 100 A</code>, kebutuhan <code>I_t</code> naik dari <code>100 A</code> menjadi <code>138,9 A</code> (+38,9%). <strong>Latihan:</strong> Hitung selisih <code>I_t</code> antara <code>C_g = 0,72</code> dan <code>C_g = 0,88</code> untuk feeder motor <code>I_n = 125 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Panjang celah minimal ke dinding harus &ge;20 mm agar konveksi sisi bawah tidak terhalang.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan perhitungan lebar ladder di Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kabel baru di atas tray lama tanpa mengecek ulang penurunan <code>C_g</code> kabel eksisting.</p>
  </details>
  <details>
  <summary><h3>C. Kabel inti tunggal pada tray/ladder (Tabel B.52.21)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor koreksi untuk feeder motor besar yang menggunakan kabel inti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor pengelompokan untuk susunan trefoil dan datar bersentuhan.</p>
  <h4>Poin bahasan</h4><p>Membahas acuan Tabel B.52.21 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) untuk kelompok sirkuit kabel inti tunggal. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Trefoil</code>: susunan tiga fasa membentuk segitiga sama sisi rapat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan perhitungan kabel trefoil berjarak 2D antar-sirkuit (<code>C_g</code> optimal) versus rapat bersentuhan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga sirkuit trefoil motor 132 kW (<code>I_n = 250 A</code>) dengan <code>C_g = 0,80</code> membutuhkan <code>I_t &ge; 250 / 0,80 = 312,5 A</code> per kabel fasa. <strong>Latihan:</strong> Hitung kebutuhan <code>I_t</code> jika <code>C_g</code> ditingkatkan menjadi <code>0,95</code> melalui pemisahan jarak 2D.</p>
  <h4>Batas Cakupan</h4><p>Efek induksi arus eddy pada pelat baja feromagnetik dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke penataan kabel paralel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan klem baja magnetik tertutup mengelilingi satu fasa saja yang memicu panas induksi lokal.</p>
  </details>
  <details>
  <summary><h3>D. Penumpukan beberapa lapis (multi-layer) di rak kabel</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penalti ekstrem hingga Cg = 0,38 akibat kabel ditumpuk empat lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kerugian ekonomi dan risiko termal akibat penumpukan vertikal multi-lapis.</p>
  <h4>Poin bahasan</h4><p>Membahas contoh ekstrem penumpukan 4 lapis dengan <code>C_g</code> hingga <code>0,38</code> dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>L_layer</code>: jumlah lapisan tumpukan kabel di dalam satu tray.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika <code>L_layer &ge; 2</code>, bandingkan penambahan satu tingkat tray terpisah (jarak vertikal &ge;300 mm) terhadap penaikan luas penampang kabel sebesar 1,5–2,6 kali.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada <code>C_g = 0,38</code> (4 lapis), sirkuit <code>I_n = 40 A</code> membutuhkan <code>I_t &ge; 40 / 0,38 = 105,3 A</code>. Dengan memisah ke tray satu lapis berjarak (<code>C_g = 0,85</code>), kebutuhan turun menjadi <code>47,1 A</code>. <strong>Latihan:</strong> Hitung rasio penaikan arus tabel <code>I_t</code> saat <code>C_g</code> turun dari <code>0,80</code> ke <code>0,45</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis struktural beban mekanis penyangga tray (beban kg/m).</p>
  <h4>Keterkaitan</h4><p>Membantu optimasi desain tata letak tray industri pada studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menambah kabel proyek baru di atas tumpukan lama di pabrik tanpa menambah tray baru.</p>
  </details>
  <details>
  <summary><h3>E. Pengecualian beban ringan dan faktor keserempakan kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menghindari over-sizing kabel akibat memasukkan motor cadangan (standby) ke hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sirkuit standby (duty/standby) yang tidak beroperasi bersamaan.</p>
  <h4>Poin bahasan</h4><p>Membahas pengurangan jumlah sirkuit aktif efektif untuk sistem pompa 1 duty + 1 standby sesuai Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>N_aktif</code>: jumlah sirkuit yang berpotensi berbeban penuh secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pasangan pompa 1 duty + 1 standby dengan interlock elektrik, hitung hanya 1 sirkuit aktif pada penentuan <code>C_g</code> (pastikan kabel standby tetap berukuran sama untuk kesiapan tukar fungsi).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Enam kabel motor pada tray terdiri atas tiga pasang duty-standby (maksimal 3 aktif bersamaan). Menggunakan <code>N_aktif = 3</code> (<code>C_g = 0,79</code>) dibanding <code>N = 6</code> (<code>C_g = 0,72</code>) menghemat kebutuhan arus tabel dari <code>138,9 A</code> ke <code>126,6 A</code> untuk <code>I_n = 100 A</code>. <strong>Latihan:</strong> Tentukan <code>N_aktif</code> pada konfigurasi empat pompa 2 duty + 2 standby.</p>
  <h4>Batas Cakupan</h4><p>Jika tidak ada interlock dan semua pompa dapat dijalankan serentak saat puncak, wajib pakai jumlah total.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan perhitungan utilitas feeder pada Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan interlock dan tetap meng-oversize kabel, atau sebaliknya mengabaikan sirkuit yang ternyata bisa jalan bersamaan saat maintenance.</p>
  </details>
  <details>
  <summary><h3>F. Pengelompokan dalam parit kabel bawah tanah (Tabel B.52.18–B.52.19)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan faktor koreksi jarak horizontal antar-sirkuit kabel motor di dalam tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pengelompokan kabel tanam langsung (D2) dan dalam pipa tanam (D1).</p>
  <h4>Poin bahasan</h4><p>Membahas jarak antar-pusat kabel bawah tanah (bersentuhan, 0,25 m, 0,5 m) menurut Tabel B.52.18 dan B.52.19 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>d_cc</code>: jarak pusat ke pusat (center-to-center) antarkabel bawah tanah (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbesar jarak <code>d_cc</code> di dalam parit jika ruang memungkinkan sebelum menaikkan penampang kabel atau menambah pipa cadangan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua sirkuit motor bawah tanah yang diletakkan bersentuhan (<code>C_g = 0,75</code>) dibanding berjarak <code>0,25 m</code> (<code>C_g = 0,85</code>) berbeda <code>13,3%</code> pada kapasitas efektif; untuk <code>I_n = 150 A</code>, <code>I_t</code> turun dari <code>200 A</code> ke <code>176,5 A</code>. <strong>Latihan:</strong> Hitung selisih kebutuhan <code>I_t</code> untuk <code>I_n = 200 A</code> antara <code>C_g = 0,70</code> dan <code>C_g = 0,82</code>.</p>
  <h4>Batas Cakupan</h4><p>Rincian resistivitas termal dan kedalaman tanah dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Langsung dilanjutkan dengan koreksi properti tanah di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor pengelompokan udara bebas untuk parit kabel beton tertutup di lantai pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Faktor Koreksi Resistivitas Termal Tanah dan Kedalaman Tanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas parameter tanah (Cr dan Cd) yang krusial bagi feeder pompa air limbah, chiller luar ruangan, dan gardu bantu.</p>
  <details>
  <summary><h3>A. Resistivitas termal tanah dan Tabel B.52.16</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dampak tanah kering berpasir terhadap pembuangan panas kabel bawah tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor koreksi <code>C_r</code> dari acuan 2,5 K&middot;m/W menurut Tabel B.52.16.</p>
  <h4>Poin bahasan</h4><p>Membahas acuan IEC 60364-5-52 <code>2,5 K&middot;m/W</code> dan contoh tanah kering berpasir <code>3,0 K&middot;m/W</code> (<code>C_r = 0,93</code>) pada IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan Prysmian Electrical Information for Low Voltage Cables. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&rho;_th</code>: resistivitas termal tanah (K&middot;m/W); <code>C_r</code>: faktor koreksi resistivitas termal tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kelembapan dan jenis tanah sepanjang rute; pilih <code>C_r</code> konservatif untuk musim kemarau panjang dan kalikan pada KHA tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Feeder pompa 160 A dengan metode D2 melewati pasir kering (<code>3,0 K&middot;m/W</code>, <code>C_r = 0,93</code>). Tanpa faktor lain, dibutuhkan <code>I_t &ge; 160 / 0,93 = 172,0 A</code>. <strong>Latihan:</strong> Hitung <code>I_t</code> minimum jika ditambah koreksi suhu tanah tropis <code>C_t,g = 0,894</code>.</p>
  <h4>Batas Cakupan</h4><p>Nilai resistivitas tanah berbatu atau beton kering ekstrem memerlukan uji geoteknik termal lapangan.</p>
  <h4>Keterkaitan</h4><p>Menyambung pembahasan suhu tanah pada Subbab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor <code>C_r = 1,0</code> pada tanah urug kering padahal kabel akan cepat memanas saat musim kemarau.</p>
  </details>
  <details>
  <summary><h3>B. Faktor kedalaman tanam kabel (Cd) dari acuan 0,7 m</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penurunan KHA ketika kabel harus ditanam lebih dalam di bawah jalan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan penurunan KHA apabila kedalaman tanam melebihi 0,7 m.</p>
  <h4>Poin bahasan</h4><p>Membahas ketentuan Klausul B.52.2 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) mengenai kedalaman acuan <code>0,7 m</code>. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>h_lay</code>: kedalaman pusat kabel di bawah permukaan tanah (m); <code>C_d</code>: faktor koreksi kedalaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan <code>C_d</code> sesuai praktik pabrikan (umumnya turun sekitar 0,95–0,97 pada kedalaman 1,0–1,2 m) atau evaluasi analitis dengan IEC 60287.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel yang ditanam sedalam <code>1,2 m</code> di bawah jalur truk dengan <code>C_d = 0,95</code> dan <code>C_r = 0,93</code> memiliki faktor tanah gabungan <code>0,95 &times; 0,93 = 0,884</code>. Untuk <code>I_n = 125 A</code>, <code>I_t &ge; 141,5 A</code>. <strong>Latihan:</strong> Hitung <code>I_z</code> efektif kabel berating tabel <code>210 A</code> bila <code>C_t,g = 0,91</code>, <code>C_r = 0,93</code>, dan <code>C_d = 0,96</code>.</p>
  <h4>Batas Cakupan</h4><p>Perlindungan mekanis beban gandar truk menggunakan pelat beton/pipa baja diatur terpisah.</p>
  <h4>Keterkaitan</h4><p>Mendukung perencanaan saluran bawah jalan menuju stasiun pompa.</p>
  <h4>Kesalahan umum</h4><p>Menanam kabel lebih dalam untuk keamanan mekanis tanpa menyadari penurunan kapasitas pendinginan termalnya.</p>
  </details>
  <details>
  <summary><h3>C. Urug pasir termal dan perbaikan disipasi panas parit</h3></summary>
  <p><strong>Catatan:</strong> Menilai keuntungan penggantian tanah urug asli yang buruk dengan pasir lembap atau beton termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan penampang kabel saat menggunakan pasir urug terkendali.</p>
  <h4>Poin bahasan</h4><p>Membahas penggunaan lapisan pasir saring di sekitar kabel D1/D2 untuk menjaga resistivitas termal tetap rendah sesuai Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&rho;_backfill</code>: resistivitas termal material urug (K&middot;m/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya galian dan material pasir/fluidized thermal backfill terhadap penghematan biaya tembaga pada jalur &gt;100 m.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Memperbaiki tanah dari <code>3,0 K&middot;m/W</code> (<code>C_r = 0,93</code>) menjadi urug terkendali <code>1,5 K&middot;m/W</code> (<code>C_r = 1,10</code>) meningkatkan KHA efektif sebesar <code>1,10 / 0,93 = 1,183</code> (+18,3%). <strong>Latihan:</strong> Jika beban <code>I_n = 200 A</code>, hitung penurunan <code>I_t</code> minimum akibat perbaikan <code>C_r</code> dari <code>0,93</code> ke <code>1,10</code>.</p>
  <h4>Batas Cakupan</h4><p>Kestabilan kelembapan pasir saat beban tinggi kontinu (moisture migration) memerlukan tinjauan khusus IEC 60287.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode tanam langsung ke optimasi biaya Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menimbun kabel dengan puing batu/kerikil kasar yang merusak selubung luar sekaligus menjebak kantong udara isolator panas.</p>
  </details>
  <details>
  <summary><h3>D. Kabel dalam pipa terisi udara vs pipa berisi air/lumpur</h3></summary>
  <p><strong>Catatan:</strong> Memahami pengaruh konduktivitas media di dalam duct bawah tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan faktor penurunan KHA antara kabel dalam duct kering (D1) dan tanam langsung (D2).</p>
  <h4>Poin bahasan</h4><p>Membahas efek isolasi lapisan udara diam di dalam pipa PVC/HDPE dibanding kontak langsung tanah lembap dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>D1 / D2</code>: konfigurasi pipa duct versus tanam langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada rongga udara mati tertutup panjang yang tidak diperhitungkan; tutup ujung pipa (duct sealing) terhadap masuknya gas dan hewan pengerat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada penampang tertentu, kabel dalam pipa D1 memiliki KHA <code>82%</code> dari tanam langsung D2. Bila KHA D2 adalah <code>185 A</code>, kapasitas D1 diperkirakan <code>151,7 A</code>. <strong>Latihan:</strong> Hitung rasio beban maksimum aman D1 terhadap beban <code>140 A</code> bila <code>I_z(D2) = 190 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban hidraulik maupun metode horizontal directional drilling (HDD).</p>
  <h4>Keterkaitan</h4><p>Memperjelas pilihan antara segmen D1 dan D2 dari Subbab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan ukuran pipa terlalu besar tanpa menyadari ruang udara diam di dalamnya bertindak sebagai insulator termal.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis perhitungan faktor koreksi total (Ctot)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh faktor suhu, pengelompokan, resistivitas, dan kedalaman dalam satu alur cek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel rekapitulasi faktor koreksi lengkap untuk feeder motor bawah tanah.</p>
  <h4>Poin bahasan</h4><p>Membahas perkalian berurutan seluruh faktor dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan verifikasi ulang batas <code>I_z &ge; I_n</code>. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_tot = C_t,g &times; C_g &times; C_r &times; C_d</code> (untuk bawah tanah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis semua faktor dengan 2–3 desimal, hitung <code>C_tot</code>, lalu peroleh <code>I_t,min = I_n / C_tot</code> dan pilih penampang standar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk feeder pompa <code>I_n = 100 A</code> bawah tanah dengan <code>C_t,g = 0,894</code> (PVC 30 &deg;C), <code>C_g = 0,80</code>, <code>C_r = 0,93</code>, dan <code>C_d = 0,96</code>: <code>C_tot = 0,639</code> sehingga dibutuhkan <code>I_t &ge; 156,6 A</code>. <strong>Latihan:</strong> Hitung <code>C_tot</code> dan <code>I_t,min</code> jika isolasi diganti XLPE (<code>C_t,g = 0,926</code>) dengan faktor lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Faktor tambahan untuk kabel paralel (harmonik/ketidaksimetrisan) ditangani di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup blok penentuan KHA (Bab 5–10) sebelum masuk ke jatuh tegangan (Bab 11–13).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan hanya satu faktor terkecil dan mengabaikan faktor lainnya sehingga kabel mengalami derating kurang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perhitungan Jatuh Tegangan Operasi Normal Menurut Annex G IEC 60364-5-52</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perhitungan jatuh tegangan tunak menggunakan impedansi kabel R-X dan batas 3%/5% (publik) serta 6%/8% (privat).</p>
  <details>
  <summary><h3>A. Rumus jatuh tegangan tiga fasa berbasis impedansi R dan X</h3></summary>
  <p><strong>Catatan:</strong> Menghitung drop tegangan presisi dari resistansi AC dan reaktansi kabel per kilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jatuh tegangan dalam volt dan persen menggunakan parameter <code>R</code> dan <code>X</code> kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas rumus resmi Annex G IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan data resistansi/reaktansi kabel Prysmian Electrical Information for Low Voltage Cables. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U</code>: jatuh tegangan antarfasa (V); <code>L</code>: panjang rute satu arah (km); <code>R</code>: resistansi konduktor pada suhu operasi (&Omega;/km); <code>X</code>: reaktansi induktif (&Omega;/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>&Delta;U = &radic;3 &times; I_B &times; L &times; (R cos &phi; + X sin &phi;)</code> dan <code>&Delta;U% = (&Delta;U / U_L) &times; 100%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_B = 28,3 A</code>, <code>cos &phi; = 0,85</code> (<code>sin &phi; = 0,527</code>), panjang <code>50 m</code> (<code>0,05 km</code>), kabel Cu 6 mm&sup2; (<code>R = 3,08 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>) menghasilkan <code>&Delta;U = 6,52 V</code> (1,63%). <strong>Latihan:</strong> Hitung <code>&Delta;U</code> (V dan %) untuk panjang rute <code>120 m</code> dengan kabel 10 mm&sup2; (<code>R = 1,83 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban tiga fasa seimbang pada frekuensi 50 Hz.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode tabel mV/A/m di Subbab 11B dan jatuh tegangan starting di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan panjang kabel pulang-pergi (<code>2L</code>) ke dalam rumus tiga fasa yang sudah mengandung faktor <code>&radic;3</code>.</p>
  </details>
  <details>
  <summary><h3>B. Metode cepat tabel mV/A/m (Tabel G.52.1)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan koefisien tegangan jatuh satuan untuk verifikasi cepat di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jatuh tegangan dari angka mV/A/m katalog pabrikan.</p>
  <h4>Poin bahasan</h4><p>Membahas Tabel G.52.1 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) serta konversi praktis untuk penampang kecil hingga menengah. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>k_v</code>: koefisien jatuh tegangan satuan (mV/A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>&Delta;U = (k_v &times; I_B &times; L_m) / 1.000</code> dengan <code>L_m</code> dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tabel memberikan <code>k_v = 6,4 mV/A/m</code> untuk kabel 6 mm&sup2; tiga fasa pada <code>I_B = 28,3 A</code> dan <code>L_m = 50 m</code>, maka <code>&Delta;U = 9,06 V</code> (2,26%). <strong>Latihan:</strong> Hitung jatuh tegangan untuk <code>I_B = 62 A</code>, <code>L_m = 85 m</code>, dan <code>k_v = 1,65 mV/A/m</code>.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat untuk kabel besar (&ge;95 mm&sup2;) dengan faktor daya rendah karena koefisien tabel mengasumsikan nilai <code>cos &phi;</code> tetap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan impedansi presisi Subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka mV/A/m satu fasa untuk motor tiga fasa sehingga hasil lebih besar 15,5%.</p>
  </details>
  <details>
  <summary><h3>C. Rumus jatuh tegangan motor satu fasa (faktor 2)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung drop tegangan sirkuit utilitas motor satu fasa dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor pengali 2 (fasa + netral) untuk motor satu fasa 230 V.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan lintasan balik arus satu fasa terhadap tiga fasa seimbang dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_N</code>: tegangan fasa-netral (230 V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>&Delta;U = 2 &times; I_B &times; L &times; (R cos &phi; + X sin &phi;)</code> lalu bagi dengan <code>U_N = 230 V</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor satu fasa <code>12 A</code>, <code>cos &phi; = 0,82</code>, <code>L = 35 m</code>, kabel 4 mm&sup2; (<code>R = 4,61 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>) menghasilkan <code>&Delta;U = 3,21 V</code> (1,40%). <strong>Latihan:</strong> Hitung <code>&Delta;U</code> untuk motor satu fasa <code>10 A</code>, <code>cos &phi; = 0,80</code>, <code>L = 45 m</code> memakai kabel 2,5 mm&sup2; (<code>R = 7,41 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sistem dua kawat (fasa-netral) bertegangan rendah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dasar arus motor satu fasa Subbab 1E ke batas tegangan Annex G.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor <code>&radic;3</code> pada sirkuit satu fasa sehingga jatuh tegangan terhitung lebih kecil dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan panjang maksimum kabel untuk batas jatuh tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak terjauh motor dari panel MCC sebelum ukuran penampang wajib dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik rumus jatuh tegangan untuk memperoleh panjang rute maksimum izin <code>L_max</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas batas Annex G IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan alokasi 3% untuk feeder cabang motor (menyisakan 2% untuk feeder utama). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U_max</code>: batas jatuh tegangan izin segmen (V); <code>L_max</code>: panjang rute maksimum satu arah (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>L_max = (&Delta;U_max / (&radic;3 &times; I_B &times; (R cos &phi; + X sin &phi;))) &times; 1.000</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk batas 3% (<code>12 V</code> pada 400 V), motor <code>45 A</code> (<code>cos &phi; = 0,86</code>), kabel 25 mm&sup2; (<code>R = 0,727 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>), diperoleh <code>L_max = 231,2 m</code>. <strong>Latihan:</strong> Hitung <code>L_max</code> untuk motor <code>80 A</code> (<code>cos &phi; = 0,85</code>) dengan batas 3% memakai kabel 35 mm&sup2; (<code>R = 0,524 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan jatuh tegangan transien saat starting (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur cepat saat merencanakan lokasi pompa atau blower jarak jauh.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan batas penuh 5% hanya pada kabel motor tanpa menyisakan ruang untuk drop di trafo dan kabel feeder utama.</p>
  </details>
  <details>
  <summary><h3>E. Batas jaringan publik (3%/5%) vs jaringan privat (6%/8%)</h3></summary>
  <p><strong>Catatan:</strong> Memilih ambang jatuh tegangan yang sesuai dengan sumber listrik pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan batas jatuh tegangan instalasi dari jaringan PLN versus trafo distribusi pribadi.</p>
  <h4>Poin bahasan</h4><p>Membahas Tabel G.52.1 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan interpretasi dalam Schneider Electric Electrical Installation Guide (Chapter G & H): publik (3% penerangan, 5% beban lain) dan privat (6% penerangan, 8% beban lain). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U_pub</code>: batas instalasi publik (5% motor); <code>&Delta;U_priv</code>: batas instalasi privat dari trafo LV sendiri (8% motor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan titik asal pengukuran: untuk pasokan PLN dihitung dari meter/panel utama, sedangkan untuk pabrik dengan trafo sendiri dihitung dari terminal sekunder trafo LV.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada sistem 400 V, batas 5% adalah <code>20 V</code> (tegangan motor minimal <code>380 V</code>), sedangkan batas 8% privat adalah <code>32 V</code> (minimal <code>368 V</code>). Jika feeder hulu memakan <code>10 V</code>, segmen motor publik hanya tersisa <code>10 V</code> (<code>2,5%</code>). <strong>Latihan:</strong> Hitung sisa anggaran voltase motor bila feeder hulu dari trafo privat menyerap <code>3,2%</code> pada 400 V.</p>
  <h4>Batas Cakupan</h4><p>Batas 5%/8% berlaku untuk operasi tunak, bukan kondisi starting sesaat.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penetapan anggaran drop tegangan total di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim batas 8% privat untuk fasilitas yang langsung disuplai jaringan publik tegangan rendah.</p>
  </details>
  <details>
  <summary><h3>F. Koreksi resistansi konduktor terhadap suhu kerja (70 °C/90 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan nilai R dari katalog 20 &deg;C menjadi resistansi aktual saat kabel berbeban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi konduktor tembaga dan aluminium pada suhu kerja tinggi.</p>
  <h4>Poin bahasan</h4><p>Membahas koefisien temperatur resistansi tembaga (<code>0,00393 /K</code>) dan aluminium (<code>0,00403 /K</code>) dalam Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_20</code>: resistansi DC pada 20 &deg;C (&Omega;/km); <code>R_&theta;</code>: resistansi terkoreksi pada suhu operasi (&Omega;/km); <code>&alpha;_20</code>: koefisien temperatur (/K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>R_&theta; = R_20 &times; [1 + &alpha;_20 &times; (&theta; - 20)]</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel tembaga 16 mm&sup2; (<code>R_20 = 1,15 &Omega;/km</code>) yang bekerja pada <code>70 &deg;C</code> naik menjadi <code>1,15 &times; [1 + 0,00393 &times; 50] = 1,376 &Omega;/km</code> (+19,65%). <strong>Latihan:</strong> Hitung <code>R_90</code> untuk kabel tembaga 50 mm&sup2; dengan <code>R_20 = 0,387 &Omega;/km</code>.</p>
  <h4>Batas Cakupan</h4><p>Efek kulit (skin effect) dan kedekatan (proximity effect) pada kabel sangat besar (&ge;240 mm&sup2;) dihitung terpisah pada standar IEC 60287.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketelitian perhitungan jatuh tegangan pada Bab 12 dan loop gangguan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan <code>R_20</code> langsung pada suhu operasi kabel 70–90 &deg;C sehingga jatuh tegangan terhitung lebih kecil ~20%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perhitungan Jatuh Tegangan Dinamis Saat Starting Motor DOL</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan evaluasi penurunan tegangan sementara di terminal motor dan busbar MCC selama kondisi starting rotor terkunci.</p>
  <details>
  <summary><h3>A. Faktor daya starting (cos φ_start) yang rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran faktor daya motor dari 0,85 saat jalan menuju 0,25–0,40 saat rotor terkunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung komponen <code>sin &phi;_start</code> dan memahami dominasi reaktansi kabel pada kondisi starting.</p>
  <h4>Poin bahasan</h4><p>Membahas karakteristik impedansi rotor terkunci dalam IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan dampaknya terhadap jatuh tegangan pada Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60034-12:2024; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>cos &phi;_start</code>: faktor daya motor saat starting (umumnya 0,25–0,40); <code>sin &phi;_start = &radic;(1 - cos&sup2;&phi;_start)</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor daya starting pabrikan (jika tidak tersedia, asumsikan <code>0,30–0,35</code> untuk evaluasi konservatif) lalu substitusi ke rumus <code>&Delta;U_start = &radic;3 &times; I_L &times; L &times; (R cos &phi;_start + X sin &phi;_start)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor dengan <code>I_L = 195 A</code>, <code>cos &phi;_start = 0,35</code> (<code>sin &phi;_start = 0,937</code>), <code>L = 80 m</code>, kabel 16 mm&sup2; (<code>R = 1,15 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>) menghasilkan <code>&Delta;U_start = 12,90 V</code> (3,23%). <strong>Latihan:</strong> Hitung ulang <code>&Delta;U_start</code> bila memakai <code>cos &phi;_start = 0,85</code> dan jelaskan mengapa hasil tersebut menyesatkan untuk kabel besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi dinamis <code>cos &phi;</code> detik demi detik selama akselerasi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rumus Bab 11 ke skenario arus starting dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor daya operasi normal <code>0,85</code> pada perhitungan jatuh tegangan starting sehingga pengaruh reaktansi <code>X</code> diremehkan.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi batas jatuh tegangan starting kabel (maks. 10–15%)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang penurunan tegangan yang dapat diterima pada ujung motor saat DOL start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan persentase drop starting terhadap batas desain 10% (ketat) atau 15% (standar).</p>
  <h4>Poin bahasan</h4><p>Membahas konsekuensi drop 40% bila hanya mengecek drop normal 8% sesuai peringatan praktis Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U_start%</code>: persentase jatuh tegangan terminal motor saat start terhadap <code>U_L</code> nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>&Delta;U_start% = (&Delta;U_start / U_L) &times; 100%</code>. Jika melampaui batas (misalnya &gt;15% di terminal motor atau &gt;10% di busbar bersama), naikkan penampang kabel atau pilih metode reduced-voltage starting.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Feeder motor <code>I_L = 310 A</code>, <code>L = 100 m</code>, kabel 35 mm&sup2; (<code>R = 0,524 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>), <code>cos &phi;_start = 0,32</code> menghasilkan <code>&Delta;U_start = 13,07 V</code> (3,27%). <strong>Latihan:</strong> Jika kabel dinaikkan ke 50 mm&sup2; (<code>R = 0,387 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>), hitung penurunan <code>&Delta;U_start%</code>.</p>
  <h4>Batas Cakupan</h4><p>Batas eksak di busbar dapat lebih ketat bila terdapat beban sensitif (PLC/VFD/lampu).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis torsi starting dan kontaktor di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas 5% IEC 60364-5-52 berlaku saat start, atau sebaliknya tidak memeriksa drop starting sama sekali.</p>
  </details>
  <details>
  <summary><h3>C. Kontribusi jatuh tegangan transformator suplai saat start</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan penurunan tegangan internal trafo sebelum kabel feeder MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan dip tegangan busbar utama menggunakan impedansi persen trafo <code>u_k%</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas rumus cepat dip tegangan busbar terhadap daya semu starting <code>S_L</code> dan kapasitas trafo <code>S_T</code> sesuai Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>u_k%</code>: impedansi hubung singkat transformator (%); <code>S_L</code>: daya semu starting motor (kVA); <code>S_T</code>: kapasitas nominal trafo (kVA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan konservatif <code>&Delta;U_tr% &approx; u_k% &times; (S_L / S_T)</code> atau lebih akurat <code>&Delta;U_tr = (u_k% &times; U_L) &times; (S_L / S_T) / 100</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Trafo 1.000 kVA dengan <code>u_k = 4%</code> menyuplai motor dengan <code>S_L = 240 kVA</code> mengalami dip tegangan sekitar <code>4% &times; (240 / 1.000) = 0,96%</code> (3,84 V pada 400 V). <strong>Latihan:</strong> Hitung dip tegangan busbar apabila trafo 630 kVA (<code>u_k = 5%</code>) menyuplai motor <code>S_L = 315 kVA</code>.</p>
  <h4>Batas Cakupan</h4><p>Model sederhana mengabaikan sudut impedansi trafo dan kontribusi jaringan hulu.</p>
  <h4>Keterkaitan</h4><p>Diintegrasikan dengan drop kabel feeder pada Subbab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung drop hanya di kabel motor sambil menganggap tegangan busbar MCC selalu kaku 400 V.</p>
  </details>
  <details>
  <summary><h3>D. Penjumlahan drop tegangan total: trafo + feeder utama + kabel motor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran drop tegangan kumulatif dari sumber hingga terminal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan penurunan tegangan berurutan dari trafo hingga terminal motor selama starting DOL.</p>
  <h4>Poin bahasan</h4><p>Membahas superposisi drop impedansi seri dalam IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U_tot,start</code>: total jatuh tegangan starting dari sekunder trafo hingga kotak terminal motor (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing segmen (trafo, feeder utama panel, kabel cabang motor) lalu jumlahkan <code>&Delta;U_tot% = &Delta;U_tr% + &Delta;U_main% + &Delta;U_motor%</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika dip trafo <code>2,1%</code>, drop feeder utama <code>1,8%</code>, dan drop kabel cabang motor <code>7,6%</code>, total dip di terminal motor mencapai <code>11,5%</code> (tegangan tersisa <code>354 V</code> pada 400 V). <strong>Latihan:</strong> Tentukan sisa tegangan (volt) pada terminal motor 400 V bila <code>&Delta;U_tr = 3,0%</code>, <code>&Delta;U_main = 2,4%</code>, dan <code>&Delta;U_motor = 8,2%</code>.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan skalar bersifat konservatif karena mengabaikan perbedaan kecil sudut impedansi antar-segmen.</p>
  <h4>Keterkaitan</h4><p>Dipakai saat menentukan apakah diperlukan soft starter atau star-delta di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan ukuran kabel motor tetapi membiarkan feeder utama ke MCC terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi koreksi arus starting akibat tegangan terminal turun</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi umpan balik alami antara penurunan tegangan dan penurunan arus starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan satu langkah iterasi koreksi <code>I_L,akt</code> dan tegangan terminal <code>U_term</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas hubungan linier <code>I_L,akt = I_L &times; (U_term / U_L)</code> sesuai model impedansi konstan IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors). Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_L,akt</code>: arus starting aktual terkoreksi tegangan (A); <code>U_term</code>: tegangan aktual di terminal motor (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari estimasi awal <code>U_term1 = U_L - &Delta;U_start1</code>, hitung <code>I_L2 = I_L &times; (U_term1 / U_L)</code>, lalu perbarui <code>&Delta;U_start2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Estimasi awal <code>I_L = 300 A</code> menyebabkan <code>&Delta;U_start1 = 56 V</code> (<code>14%</code>), sehingga <code>U_term1 = 344 V</code>. Koreksi arus: <code>I_L2 = 300 &times; (344 / 400) = 258 A</code>; drop terkoreksi menjadi <code>56 &times; (344 / 400) = 48,16 V</code> (<code>12,04%</code>). <strong>Latihan:</strong> Lakukan 1 iterasi koreksi untuk <code>I_L = 420 A</code> dengan <code>&Delta;U_start1 = 68 V</code> pada 400 V.</p>
  <h4>Batas Cakupan</h4><p>Impedansi magnetisasi non-linier saat saturasi dapat sedikit mengurangi akurasi koreksi proporsional.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketepatan estimasi torsi tereduksi pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perhitungan awal konservatif selalu sama dengan arus terukur aktual saat komisioning.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan kabel tunggal besar vs kabel paralel untuk menekan X</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa memperbesar satu kabel tunggal sering gagal menurunkan drop starting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan efektivitas penaikan penampang tunggal versus dua kabel paralel dalam menurunkan reaktansi total.</p>
  <h4>Poin bahasan</h4><p>Membahas fakta bahwa reaktansi kabel LV nyaris konstan (&approx;0,08 &Omega;/km) sehingga paralelisasi membagi dua <code>X</code> sesuai data Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>X_par = X / n_par</code>: reaktansi ekuivalen <code>n_par</code> kabel identik paralel (&Omega;/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat <code>R cos &phi;_start &lt; X sin &phi;_start</code>, pilih dua kabel paralel (misal 2&times;50 mm&sup2;) alih-alih satu kabel 120 mm&sup2; untuk memangkas reaktansi hingga 50%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Satu kabel 120 mm&sup2; (<code>R = 0,153 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>) pada <code>cos &phi;_start = 0,30</code> (<code>sin = 0,954</code>) memberi impedansi efektif <code>0,122 &Omega;/km</code>. Dua kabel 50 mm&sup2; paralel (<code>R = 0,194</code>, <code>X = 0,04 &Omega;/km</code>) memberi <code>0,096 &Omega;/km</code> (21% lebih rendah). <strong>Latihan:</strong> Bandingkan impedansi efektif <code>R cos &phi; + X sin &phi;</code> pada <code>cos &phi; = 0,30</code> antara 1&times;150 mm&sup2; (<code>R = 0,124, X = 0,08</code>) dan 2&times;70 mm&sup2; (<code>R = 0,134, X = 0,04</code>).</p>
  <h4>Batas Cakupan</h4><p>Ketentuan simetri pemasangan kabel paralel dijelaskan tuntas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan analisis langsung menuju Bab 18 (konduktor paralel).</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan satu kabel dari 95 ke 240 mm&sup2; saat starting dengan faktor daya rendah padahal <code>X</code> hampir tidak berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Dampak Jatuh Tegangan terhadap Torsi Starting, Kontaktor, dan Busbar Bersama</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji konsekuensi operasional ketika tegangan jaringan turun selama starting motor DOL pada fasilitas industri.</p>
  <details>
  <summary><h3>A. Margin torsi starting terhadap torsi beban minimum</h3></summary>
  <p><strong>Catatan:</strong> Memastikan motor tetap sanggup memutar beban saat tegangan terminal turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah torsi starting tereduksi masih melampaui torsi statis beban.</p>
  <h4>Poin bahasan</h4><p>Membahas hukum kuadrat torsi <code>T &prop; U^2</code> dan risiko motor macet (stalling) sesuai IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60034-12:2024; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>T_L,min</code>: torsi rotor terkunci minimum (N&middot;m); <code>T_load,0</code>: torsi breakaway beban saat diam (N&middot;m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>T_start,akt = T_L,min &times; (U_term / U_N)^2</code> dan pastikan <code>T_start,akt &ge; 1,20 &times; T_load,0</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor dengan <code>T_L,min = 240 N&middot;m</code> memutar beban breakaway <code>150 N&middot;m</code>. Pada tegangan 85%, torsi menjadi <code>240 &times; 0,85^2 = 173,4 N&middot;m</code> (margin hanya <code>15,6%</code>, di bawah 20%). <strong>Latihan:</strong> Hitung tegangan terminal minimum agar torsi motor <code>300 N&middot;m</code> tetap &ge; <code>1,2 &times; 160 = 192 N&middot;m</code>.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi torsi cekung (pull-up torque) memerlukan kurva kecepatan penuh pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis waktu akselerasi Bab 4 dan jatuh tegangan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menilai keamanan starting hanya dari arus tanpa memeriksa apakah torsi tereduksi sanggup mengangkat beban awal.</p>
  </details>
  <details>
  <summary><h3>B. Batas drop-out koil kontaktor AC (70–75% UN)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kontaktor lain di panel MCC terbuka sendiri saat motor besar dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah dip tegangan busbar MCC berisiko melepas koil kontaktor pengunci (seal-in).</p>
  <h4>Poin bahasan</h4><p>Membahas ambang hold-in koil AC IEC 60947-4-1 dalam ABB Manual motor starters, contactors and overload relays (1SBC100195C0202) dan rekomendasi catu daya kontrol dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>U_drop</code>: ambang tegangan pelepasan kontaktor (umumnya 0,65–0,75 <code>U_c</code>); <code>U_c</code>: tegangan koil kontrol (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tegangan busbar minimum saat start dengan ambang pelepasan kontaktor. Bila mendekati 75–80%, gunakan koil elektronik rentang lebar (wide-range AC/DC) atau trafo kontrol terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tegangan busbar turun 22% (tersisa <code>78% U_N</code> atau <code>179,4 V</code> pada koil 230 V AC), kontaktor dengan batas drop-out <code>75%</code> (<code>172,5 V</code>) hanya menyisakan margin <code>6,9 V</code>. <strong>Latihan:</strong> Hitung tegangan tersisa (V) pada koil 230 V AC bila dip busbar mencapai <code>26%</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian kontrol interlock atau PLC.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan gejala klasik 'panel chattering' akibat ukuran feeder utama terlalu kecil.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan koil kontaktor langsung ke busbar daya yang mengalami dip berat tanpa UPS kontrol atau koil wide-range.</p>
  </details>
  <details>
  <summary><h3>C. Dampak dip tegangan terhadap VFD, PLC, dan pencahayaan</h3></summary>
  <p><strong>Catatan:</strong> Melindungi beban elektronik sensitif yang berbagi panel distribusi dengan motor DOL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa ambang kedip cahaya dan trip undervoltage peralatan bantu pada busbar bersama.</p>
  <h4>Poin bahasan</h4><p>Membahas toleransi tegangan jaringan publik/privat dalam Schneider Electric Electrical Installation Guide (Chapter G & H) serta implikasi batas dip busbar &le;10%. Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>UV_trip</code>: ambang trip tegangan rendah VFD/ups (umumnya 85% <code>U_N</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan feeder motor besar langsung dari busbar MDB utama atau batasi dip busbar bersama maksimal 10% (di atas ambang UV trip 85%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> VFD di panel sama memiliki trip UV pada <code>85% U_N</code> (<code>340 V</code>). Bila starting motor besar menyebabkan dip busbar <code>16%</code>, tegangan turun ke <code>336 V</code> sehingga VFD trip. <strong>Latihan:</strong> Berapa daya semu starting maksimum <code>S_L</code> yang boleh dipasang pada trafo 800 kVA (<code>u_k = 5%</code>) agar dip busbar &le;10%?</p>
  <h4>Batas Cakupan</h4><p>Rincian filter harmonisa dan operasi VFD dibahas terpisah pada Buku 03 rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 05 dengan skenario pabrik terpadu pada Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyambung motor besar DOL satu sub-panel dengan PLC atau lini pengemasan otomatis.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena starting bertahap (staggered starting) untuk motor majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menghindari penjumlahan lonjakan arus ketika banyak motor menyala bersamaan setelah pemadaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dip tegangan busbar untuk skenario start serentak versus start berurutan dengan timer.</p>
  <h4>Poin bahasan</h4><p>Membahas pengelolaan puncak arus starting dalam Schneider Electric Electrical Installation Guide (Chapter G & H) agar tidak memaksa pembesaran kabel feeder utama. Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;t_stagger</code>: jeda waktu penyalaan antar-motor (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan start dari motor berdaya terbesar (saat beban dasar kecil) atau gunakan jeda timer <code>&Delta;t_stagger &ge; t_s</code> motor sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tiga pompa masing-masing <code>S_L = 180 kVA</code> pada trafo 1.000 kVA (<code>u_k = 5%</code>): start serentak menghasilkan dip <code>5% &times; 540 / 1.000 = 2,7%</code> per trafo (belum termasuk drop feeder). Dengan start berurutan, dip turun menjadi <code>0,9%</code> per kejadian. <strong>Latihan:</strong> Hitung rasio reduksi dip tegangan jika empat kompresor identik dinyalakan satu per satu dibanding berpasangan.</p>
  <h4>Batas Cakupan</h4><p>Logika pemrograman timer urutan PLC berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Alternatif operasional murah dibanding memperbesar penampang kabel feeder utama.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan seluruh motor auto-restart bersamaan segera setelah genset atau PLN pulih.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi batas jatuh tegangan untuk kabel suplai lampu darurat dan utilitas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan motor starting tidak melanggar batas kualitas daya pada cabang penerangan 3%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan desain jalur motor besar dari cabang penerangan kritis.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan batas 3% (penerangan) vs 5% (motor) pada IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>&Delta;U_light</code>: batas jatuh tegangan sirkuit penerangan (3% publik / 6% privat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan busbar/feeder terpisah sejak panel distribusi utama (MDB) jika motor DOL memiliki <code>S_L &gt; 10%</code> kapasitas trafo.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika motor menyebabkan drop <code>2,8%</code> di feeder utama, sisa margin untuk jalur penerangan publik <code>3%</code> hanya tinggal <code>0,2%</code> (<code>0,46 V</code> pada 230 V), tidak realistis secara ekonomis. <strong>Latihan:</strong> Tentukan apakah jalur penerangan dengan drop cabang <code>1,5%</code> masih memenuhi batas 3% jika dip feeder utama saat motor jalan normal adalah <code>1,8%</code>.</p>
  <h4>Batas Cakupan</h4><p>Instalasi penerangan gedung secara rinci dibahas pada rumpun Instalasi Listrik Rumah dan Gedung.</p>
  <h4>Keterkaitan</h4><p>Menutup blok analisis tegangan (Bab 11–13) sebelum masuk ke koordinasi proteksi kabel (Bab 14–16).</p>
  <h4>Kesalahan umum</h4><p>Mencampur beban penerangan presisi di ujung feeder motor yang panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aturan Koordinasi Beban Lebih Kabel (IB ≤ In ≤ Iz dan I2 ≤ 1,45 Iz)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan dua syarat proteksi beban lebih wajib menurut IEC 60364-4-43 untuk mencegah isolasi terbakar akibat arus lebih lambat.</p>
  <details>
  <summary><h3>A. Pertidaksamaan pertama: IB ≤ In ≤ Iz</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gawai proteksi mampu menyalurkan beban normal sekaligus melindungi kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keseimbangan antara arus beban desain, rating pemutus sirkuit, dan KHA efektif kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas syarat <code>I_B &le; I_n &le; I_z</code> dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan Klausul 433.1 IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_B</code>: arus desain beban (A); <code>I_n</code>: arus pengenal/setelan gawai proteksi (A); <code>I_z</code>: KHA efektif kabel terkoreksi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan wajib: hitung <code>I_B</code>, pilih <code>I_n &ge; I_B</code>, lalu pilih penampang kabel sehingga <code>I_z &ge; I_n</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor dengan <code>I_B = 34 A</code>, CB <code>I_n = 40 A</code>, dan kabel 10 mm&sup2; setelah koreksi memiliki <code>I_z = 46 A</code>. Cek: <code>34 &le; 40 &le; 46</code> (memenuhi). <strong>Latihan:</strong> Tentukan apakah <code>I_B = 51 A</code>, <code>I_n = 63 A</code>, dan <code>I_z = 58 A</code> sah secara standar; jika tidak, berapa <code>I_z</code> minimum yang wajib dipenuhi?</p>
  <h4>Batas Cakupan</h4><p>Khusus rangkaian motor yang diproteksi relai overload terpisah, koordinasi beban lebih dapat dibagi antara relai dan SCPD (Subbab 14F).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar verifikasi syarat kedua <code>I_2 &le; 1,45 I_z</code> di Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengecek <code>I_B &le; I_z</code> namun membiarkan <code>I_n &gt; I_z</code> (kabel lebih lemah dari rating CB).</p>
  </details>
  <details>
  <summary><h3>B. Pertidaksamaan kedua: I2 ≤ 1,45 Iz (trip konvensional)</h3></summary>
  <p><strong>Catatan:</strong> Menjamin gawai proteksi benar-benar trip sebelum kabel mengalami panas merusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa rasio arus tripping konvensional <code>I_2</code> terhadap <code>1,45 I_z</code> untuk CB dan sekering.</p>
  <h4>Poin bahasan</h4><p>Membahas syarat <code>I_2 &le; 1,45 I_z</code> dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_2</code>: arus trip konvensional pasti dalam waktu 1–2 jam (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk MCB/MCCB IEC umumnya <code>I_2 &le; 1,45 I_n</code> sehingga syarat otomatis terpenuhi bila <code>I_n &le; I_z</code>. Untuk sekering gG, hitung <code>I_2 = k_2 &times; I_n</code> (1,6–1,9).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel dengan <code>I_z = 40 A</code> memiliki batas <code>1,45 &times; 40 = 58 A</code>. CB <code>I_n = 40 A</code> (<code>I_2 = 1,45 &times; 40 = 58 A</code>) memenuhi syarat. Bila dipakai sekering <code>I_n = 40 A</code> dengan <code>I_2 = 1,6 &times; 40 = 64 A</code>, syarat gagal (<code>64 &gt; 58</code>). <strong>Latihan:</strong> Hitung <code>I_z</code> minimum jika sebuah sekering <code>I_n = 50 A</code> memiliki <code>I_2 = 1,6 &times; I_n</code>.</p>
  <h4>Batas Cakupan</h4><p>Waktu konvensional umumnya 1 jam (<code>I_n &le; 63 A</code>) atau 2 jam (<code>I_n &gt; 63 A</code>).</p>
  <h4>Keterkaitan</h4><p>Membedakan perilaku CB vs sekering gG pada Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sekering gG memiliki pengali 1,45 sama seperti MCB.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi ukuran kabel untuk proteksi sekering gG</h3></summary>
  <p><strong>Catatan:</strong> Menentukan faktor k3 agar kabel tetap aman saat dilindungi sekering tipe gG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor <code>1,10</code> (<code>I_n &ge; 16 A</code>) atau <code>1,31</code> (<code>I_n &lt; 16 A</code>) pada pemilihan KHA kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas contoh numerik faktor <code>k_3</code> sekering gG dalam Schneider Electric Electrical Installation Guide (Chapter G & H) (<code>I_n &lt; 16 A &rarr; k_3 = 1,31</code>; <code>I_n &ge; 16 A &rarr; k_3 = 1,10</code>). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>k_3</code>: faktor pengali keamanan kabel terhadap arus lebur sekering gG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan <code>I_n</code> dengan <code>k_3</code> sehingga syarat berubah menjadi <code>I_z &ge; k_3 &times; I_n</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sirkuit yang diproteksi sekering gG <code>I_n = 32 A</code> membutuhkan <code>I_z &ge; 1,10 &times; 32 = 35,2 A</code>. Untuk sekering gG <code>10 A</code>, dibutuhkan <code>I_z &ge; 1,31 &times; 10 = 13,1 A</code>. <strong>Latihan:</strong> Hitung <code>I_z</code> minimum untuk sekering gG <code>125 A</code> dan <code>12 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Sekering tipe aM (khusus motor) tidak memberikan proteksi beban lebih sehingga wajib dipasangkan relai overload.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan koordinasi starter tipe sekering aM pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menukar spesifikasi sekering aM dengan gG tanpa menyesuaikan relai beban lebih.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari trip sesaat saat start pada CB/MCCB magnetis</h3></summary>
  <p><strong>Catatan:</strong> Menyetel ambang tripping magnetis (I_m / I_i) di atas puncak inrush asimetris motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rating trip magnetis sesaat agar pemutus sirkuit tidak trip palsu saat DOL start.</p>
  <h4>Poin bahasan</h4><p>Membahas relasi <code>I_m &ge; 1,2 &times; I_pk,inrush</code> (atau sekitar 10–14 <code>I_N</code>) sesuai karakteristik motor IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors) dan ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60034-12:2024; ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_m</code>: ambang trip magnetis sesaat gawai proteksi (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ambang trip magnetis minimal 20% di atas arus puncak starting asimetris yang dihitung di Subbab 2B, sambil tetap lebih kecil dari arus hubung singkat minimum ujung kabel (Bab 17).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_N = 40 A</code> memiliki <code>I_L = 7 &times; 40 = 280 A</code> RMS dan faktor puncak <code>1,8</code> (<code>I_pk = 504 A</code>; nilai RMS setara <code>356 A</code>). Pilih CB magnetis &ge; <code>12 &times; 40 = 480 A</code> RMS (bahkan <code>14 &times; I_N = 560 A</code> bila diperlukan). <strong>Latihan:</strong> Hitung batas bawah <code>I_m</code> untuk motor <code>I_N = 65 A</code> dengan <code>I_L = 480 A</code> dan margin <code>1,25</code>.</p>
  <h4>Batas Cakupan</h4><p>Kurva B pada MCB residensial (3–5 <code>I_n</code>) tidak sesuai untuk motor DOL industri.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Bab 2 (puncak inrush) dan Bab 17 (proteksi hubung singkat ujung kabel).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MCB kurva C pada motor ber-inersia tinggi yang memiliki rasio inrush di atas 10&times; <code>I_n</code>.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan relai overload termal/elektronik terpisah dari SCPD</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan fungsi proteksi beban lebih lambat (relai) dari proteksi hubung singkat (MCCB/sekering).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi penempatan dan koordinasi <code>I_r</code> relai overload terhadap KHA kabel <code>I_z</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas peran relai beban lebih dalam melindungi kabel selama kondisi macet (locked rotor) dan arus lebih moderat menurut ABB Manual motor starters, contactors and overload relays (1SBC100195C0202) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_r</code>: arus setelan relai beban lebih (A); <code>SCPD</code>: Short-Circuit Protective Device.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel <code>I_r = I_FLA</code> motor. Verifikasi bahwa kabel memenuhi <code>I_z &ge; I_r</code> dan <code>1,2 &times; I_r &le; 1,45 &times; I_z</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_FLA = 48 A</code> memakai MCCB magnetis-saja (<code>I_m = 600 A</code>) plus relai overload disetel <code>48 A</code>. Bila kabel memiliki <code>I_z = 54 A</code>, syarat terpenuhi (<code>48 &le; 54</code>). <strong>Latihan:</strong> Jika motor <code>I_FLA = 72 A</code> dengan kabel <code>I_z = 78 A</code> dan relai overload kelas 20, jelaskan mengapa <code>I_r = 72 A</code> melindungi kabel dari beban lebih.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme bimetal dan elektronik relai dibahas penuh di Buku 04 rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke koordinasi Tipe 1 dan Tipe 2 pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan <code>I_r</code> relai di atas KHA kabel untuk menghindari trip akibat ventilasi motor buruk.</p>
  </details>
  <details>
  <summary><h3>F. Batas pelepasan kabel dari beban lebih (klausul pengecualian motor khusus)</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat khusus bila proteksi beban lebih ditempatkan di sisi beban kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi pemasangan relai overload yang sah secara IEC 60364-4-43.</p>
  <h4>Poin bahasan</h4><p>Membahas aturan lokasi proteksi beban lebih dan perlindungan hubung singkat hulu dalam IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43.</p>
  <h4>Definisi &amp; notasi</h4><p><code>SCPD_hulu</code>: pemutus sirkuit di panel MCC yang melindungi kabel dari hubung singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relai overload boleh dipasang di sisi motor (akhir kabel), tetapi kabel dari MCC menuju motor wajib tetap dilindungi terhadap hubung singkat oleh SCPD di sisi hulu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 30 kW dipasang 60 m dari MCC dengan kontaktor dan relai di dekat motor (<code>I_r = 55 A</code>). MCCB hulu di panel MCC (<code>I_n = 80 A</code>) wajib memiliki kapasitas pemutus <code>I_cu &ge; I_sc</code> dan membatasi energi <code>I^2t</code> kabel 16 mm&sup2;. <strong>Latihan:</strong> Hitung rasio arus rating MCCB hulu <code>80 A</code> terhadap KHA kabel <code>68 A</code> dan jelaskan mengapa beban lebih tetap aman selama relai <code>55 A</code> berfungsi.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk area rawan kebakaran tanpa izin otoritas setempat.</p>
  <h4>Keterkaitan</h4><p>Langsung terhubung ke verifikasi hubung singkat adiabatik Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan SCPD hulu pada feeder cabang dengan alasan sudah ada relai overload di kotak starter motor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Ketahanan Termal Hubung Singkat Adiabatik (I²t ≤ k²S²) dan Energi Let-Through</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas verifikasi keselamatan kabel terhadap arus hubung singkat energi tinggi agar isolasi tidak meleleh sebelum gawai memutus.</p>
  <details>
  <summary><h3>A. Persamaan adiabatik I²t ≤ k²S² dan asumsi durasi ≤ 5 detik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penampang minimum tahan hubung singkat untuk kabel tembaga dan aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan adiabatik untuk menentukan <code>S_min,sc</code> berdasarkan arus gangguan dan waktu putus.</p>
  <h4>Poin bahasan</h4><p>Membahas rumus <code>I^2t &le; k^2 S^2</code> dari Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I</code>: arus hubung singkat RMS simetris (A); <code>t</code>: waktu pemutusan gangguan (s); <code>k</code>: faktor material (A&middot;&radic;s/mm&sup2;); <code>S</code>: penampang konduktor (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>S_min,sc = &radic;(I^2 &times; t) / k</code> dan bulatkan ke ukuran standar IEC 60228 di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Gangguan <code>I = 12 kA</code> diputus dalam <code>t = 0,02 s</code> pada kabel Cu/XLPE (<code>k = 143</code>) membutuhkan <code>S_min,sc = 11,87 mm&sup2;</code> (pilih standar <code>16 mm&sup2;</code>). <strong>Latihan:</strong> Hitung <code>S_min,sc</code> bila gangguan <code>I = 18 kA</code> diputus dalam <code>t = 0,05 s</code> pada Cu/PVC (<code>k = 115</code>).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk durasi gangguan &gt;5 detik (perlu memperhitungkan disipasi panas non-adiabatik).</p>
  <h4>Keterkaitan</h4><p>Menggunakan nilai <code>k</code> yang telah diperkenalkan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji hubung singkat pada motor berdaya kecil (2–4 mm&sup2;) yang dipasang dekat trafo utama ber-<code>I_sc</code> tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan energi let-through gawai (I²t_CB) terhadap kabel</h3></summary>
  <p><strong>Catatan:</strong> Membaca kurva pembatasan energi pemutus sirkuit current-limiting dan sekering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah energi let-through pabrikan lebih kecil daripada kapasitas adiabatik kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas pencocokan nilai <code>I^2t</code> dari kurva pembatasan energi CB/sekering dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I^2t_let</code>: energi spesifik maksimum yang dilewatkan SCPD saat gangguan (A&sup2;s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek langsung <code>I^2t_let &le; k^2 &times; S^2</code> tanpa perlu menebak waktu pemutusan konstan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel Cu/PVC <code>10 mm&sup2;</code> (<code>k = 115</code>) memiliki ketahanan energi <code>k^2 S^2 = 1.322.500 A^2s</code>. Jika MCCB current-limiting pada 15 kA hanya melewatkan <code>8,5 &times; 10^5 A^2s</code>, kabel dinyatakan aman. <strong>Latihan:</strong> Tentukan apakah kabel Cu/PVC <code>6 mm&sup2;</code> (<code>k = 115</code>) aman terhadap energi let-through <code>6,2 &times; 10^5 A^2s</code>.</p>
  <h4>Batas Cakupan</h4><p>Data <code>I^2t_let</code> spesifik harus diambil dari katalog resmi merek SCPD yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bagaimana MCCB pembatas arus menghemat ukuran kabel motor kecil.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu trip nominal 0,1 s tanpa memeriksa kurva let-through pembatas arus sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Waktu pemutusan maksimum izin (t_max) kabel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa lama kabel sanggup bertahan pada suatu arus gangguan tanpa rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik rumus adiabatik untuk menghitung <code>t_max</code> kabel yang sudah terpasang.</p>
  <h4>Poin bahasan</h4><p>Membahas audit kabel eksisting terhadap waktu trip gawai proteksi berdasarkan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43.</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_max</code>: waktu maksimum izin sebelum suhu konduktor mencapai batas hubung singkat (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>t_max = (k &times; S / I)^2</code> dan pastikan waktu trip gawai <code>t_trip &le; t_max</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel Cu/XLPE <code>25 mm&sup2;</code> (<code>k = 143</code>) menghadapi arus gangguan <code>10 kA</code> memiliki waktu tahan maksimum <code>t_max = 0,128 s</code> (127,8 ms). <strong>Latihan:</strong> Hitung <code>t_max</code> kabel Cu/PVC <code>35 mm&sup2;</code> (<code>k = 115</code>) saat dilalui gangguan <code>8 kA</code>.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid jika suhu awal konduktor tidak melebihi batas kontinu (70 &deg;C PVC / 90 &deg;C XLPE).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk verifikasi selektivitas waktu tunda (short-time delay) pada MCCB elektronik.</p>
  <h4>Kesalahan umum</h4><p>Memasang waktu tunda 0,3 s pada pemutus sirkuit cabang tanpa memeriksa apakah <code>t_max</code> kabel hanya 0,1 s.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan konstanta k antara tembaga dan aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ukuran kabel hubung singkat saat memakai konduktor aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ukuran minimum hubung singkat konduktor aluminium terhadap tembaga.</p>
  <h4>Poin bahasan</h4><p>Membahas perbedaan <code>k = 94</code> (Al/XLPE) vs <code>k = 143</code> (Cu/XLPE) menurut standar IEC dalam Siemens Dimensioning the protective conductor (IEC 60364-5-54 Tabel A.54.2) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Siemens, Dimensioning the protective conductor — IEC 60364-5-54 Tabel A.54.2 (2022).</p>
  <h4>Definisi &amp; notasi</h4><p><code>k_Al = 94</code> (Al/XLPE); <code>k_Al = 76</code> (Al/PVC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>S_min,Al = &radic;(I^2t_let) / k_Al</code>. Perhatikan bahwa ukuran hubung singkat aluminium kira-kira 52% lebih besar dibanding tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk energi let-through <code>450.000 A^2s</code>, kabel Al/XLPE (<code>k = 94</code>) memerlukan minimal <code>7,14 mm&sup2;</code> (pilih <code>10 mm&sup2;</code> atau <code>16 mm&sup2;</code> standar). <strong>Latihan:</strong> Bandingkan <code>S_min,sc</code> untuk <code>I^2t = 1,2 &times; 10^6 A^2s</code> antara Cu/XLPE (<code>k = 143</code>) dan Al/XLPE (<code>k = 94</code>).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan suhu sambungan lug bimetal saat hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis konversi tembaga-aluminium Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta <code>k = 143</code> tembaga untuk kabel aluminium.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitas pemutusan (Icu/Ics) SCPD terhadap arus hubung singkat prospektif</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gawai pemutus sanggup memadamkan busur listrik sebelum kabel terlindungi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat <code>I_cu &ge; I_k3max</code> pada lokasi pemasangan panel MCC.</p>
  <h4>Poin bahasan</h4><p>Membahas keharusan <code>I_cu &ge; I_SC</code> menurut Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_cu</code>: kapasitas pemutusan hubung singkat ultimit (kA); <code>I_k3max</code>: arus hubung singkat tiga fasa prospektif (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>I_k3max</code> di busbar MCC (berdasarkan trafo dan kabel feeder), lalu pilih SCPD dengan <code>I_cu &ge; I_k3max</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Trafo 1.000 kVA, 400 V, <code>u_k = 5%</code> memiliki arus hubung singkat sekunder <code>I_k3 = (1.000 / (&radic;3 &times; 0,4)) / 0,05 = 28,87 kA</code>. Maka CB di MCC utama wajib minimal berating <code>I_cu = 36 kA</code>. <strong>Latihan:</strong> Hitung <code>I_k3max</code> pada sekunder trafo 630 kVA, 400 V, <code>u_k = 4%</code> dan pilih rating standar (25, 36, atau 50 kA).</p>
  <h4>Batas Cakupan</h4><p>Kontribusi arus hubung singkat balik dari motor induksi yang sedang berputar perlu ditambahkan bila motor berdaya besar mendominasi beban.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat verifikasi tabel koordinasi Tipe 1/2 di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih MCB berating 6 kA di panel dekat trafo 1.000 kVA.</p>
  </details>
  <details>
  <summary><h3>F. Hubung singkat minimum di ujung kabel (I_k,min) untuk trip magnetis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gangguan di ujung motor terjauh masih memicu pemutus sirkuit dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung <code>I_k,min</code> pada ujung rute panjang dan memeriksa syarat <code>I_k,min &ge; I_m</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas penurunan arus gangguan akibat resistansi kabel panjang pada suhu tinggi dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_k,min</code>: arus hubung singkat fasa-fasa/fasa-netral terkecil di ujung kabel (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan impedansi kabel pada suhu hubung singkat maksimum (faktor 1,5 terhadap <code>R_20</code>), lalu pastikan <code>I_k,min &ge; 1,2 &times; I_m</code> (margin 20%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika <code>U_L = 400 V</code> dan impedansi total satu fasa hingga ujung kabel adalah <code>0,38 &Omega;</code>, arus gangguan fasa-fasa minimum adalah <code>I_k2 = 400 / (2 &times; 0,38) = 526,3 A</code>. <strong>Latihan:</strong> Periksa apakah CB dengan trip magnetis <code>I_m = 450 A</code> memenuhi margin 20% terhadap <code>I_k2 = 526,3 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Impedansi loop gangguan bumi dibahas spesifik pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 17 (PE dan loop gangguan bumi).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hubung singkat hanya di pangkal panel MCC dan melupakan kabel cabang sepanjang 150 meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Koordinasi Tipe 1 dan Tipe 2 (IEC 60947-4-1) antara Starter, SCPD, dan Kabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan klasifikasi kontinuitas layanan setelah terjadi gangguan hubung singkat pada rangkaian starter motor industri.</p>
  <details>
  <summary><h3>A. Definisi dan perbedaan praktis Koordinasi Tipe 1 vs Tipe 2</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat kerusakan yang diizinkan pada kontaktor dan relai setelah gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih koordinasi Tipe 1 atau Tipe 2 sesuai kebutuhan keandalan proses produksi.</p>
  <h4>Poin bahasan</h4><p>Membahas definisi resmi IEC 60947-4-1 dalam katalog ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Tipe 1</code>: tidak membahayakan orang/instalasi, tetapi kontaktor/relai boleh rusak dan perlu diganti setelah gangguan; <code>Tipe 2</code>: perangkat tetap dapat beroperasi (risiko las ringan kontak diizinkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Tipe 2 untuk proses kontinu kritis (pabrik semen, petrokimia, pompa pendingin) dan Tipe 1 untuk mesin bantu non-kritis yang mudah diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pompa air pendingin reaktor dengan waktu henti bernilai $5.000/jam membutuhkan Tipe 2 (selisih biaya starter lebih tinggi sekitar $120 langsung impas bila menghindari satu kali penggantian). <strong>Latihan:</strong> Tentukan tipe koordinasi yang paling sesuai untuk (a) blower ventilasi gudang dan (b) kompresor utama pabrik farmasi, lengkap dengan alasan.</p>
  <h4>Batas Cakupan</h4><p>Keduanya wajib memenuhi standar keselamatan personel (tanpa percikan keluar panel atau kebakaran kabel).</p>
  <h4>Keterkaitan</h4><p>Menggunakan data arus hubung singkat dari Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur merek/seri MCCB dan kontaktor yang tidak pernah diuji bersama lalu tetap mengklaim koordinasi Tipe 2.</p>
  </details>
  <details>
  <summary><h3>B. Cara membaca tabel koordinasi IEC 60947-4-1 pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kombinasi daya kW motor, MMS/MCCB, kontaktor, dan relai overload dari katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu set komponen starter terverifikasi pada tegangan 400 V dan arus hubung singkat <code>I_q</code> tertentu.</p>
  <h4>Poin bahasan</h4><p>Membahas kolom tegangan 400/690 V, arus hubung singkat uji <code>I_q</code> (kA), serta ukuran frame dalam ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_q</code>: arus hubung singkat pengenal teruji untuk kombinasi starter (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan <code>I_q &ge; I_k3max</code> aktual panel MCC, cocokkan tegangan operasi, dan ikuti exact part number kombinasi yang diuji pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada motor 15 kW, 400 V (<code>I_N &approx; 28 A</code>) dengan <code>I_k3max = 35 kA</code>, kombinasi Tipe 2 mensyaratkan <code>I_q = 50 kA</code> dengan ukuran frame kontaktor yang sering satu tingkat lebih besar dibanding Tipe 1. <strong>Latihan:</strong> Evaluasi apakah kombinasi Tipe 2 berating <code>I_q = 25 kA</code> sah dipasang pada busbar dengan <code>I_k3max = 28 kA</code>.</p>
  <h4>Batas Cakupan</h4><p>Jangan menukar komponen internal tanpa merujuk tabel substitusi resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi penyusunan BOM studi kasus di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengambil koordinasi Tipe 2 pada 400 V lalu mengasumsikan nilainya tetap berlaku pada jaringan 690 V.</p>
  </details>
  <details>
  <summary><h3>C. Koordinasi sekering aM dengan kontaktor dan kabel</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kemampuan pembatasan arus tinggi sekering aM untuk Tipe 2 ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek syarat arus let-through sekering aM terhadap ketahanan kontak kontaktor dan kabel.</p>
  <h4>Poin bahasan</h4><p>Membahas penggunaan sekering aM pada starter bertegangan 400–690 V dalam ABB Manual motor starters, contactors and overload relays (1SBC100195C0202) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Sekering aM</code>: gawai pemutus khusus hubung singkat motor (tanpa proteksi beban lebih).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran sekering aM cukup besar menahan arus starting <code>I_L</code> berulang, namun cukup kecil menjaga <code>I^2t_let</code> di bawah batas kabel dan kontaktor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_N = 52 A</code> dengan <code>I_L = 364 A</code> selama 5 s membutuhkan sekering aM minimal <code>63 A</code> atau <code>80 A</code> (sesuai kurva pabrikan) disertai relai overload <code>52 A</code>. <strong>Latihan:</strong> Jelaskan risiko jika sekering aM <code>80 A</code> dipasang tanpa relai overload pada motor <code>52 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Penanganan limbah sekering dan risiko operasi satu fasa (single phasing) memerlukan deteksi hilang fasa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sekering gG pada Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekering aM satu tingkat lebih kecil untuk 'lebih aman' padahal langsung putus saat motor baru start.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kabel penghubung terhadap arus hubung singkat teredam</h3></summary>
  <p><strong>Catatan:</strong> Menilai penurunan arus gangguan di sisi kontaktor akibat impedansi kabel pendek dalam panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kapan impedansi kabel antar-MCCB dan motor mulai menurunkan <code>I_sc</code> aktual.</p>
  <h4>Poin bahasan</h4><p>Membahas konservatisme menggunakan <code>I_k3max</code> busbar untuk pemilihan koordinasi dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_sc,motor</code>: arus hubung singkat di terminal motor (kA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Walaupun impedansi kabel panjang meredam gangguan di sisi motor, gangguan pada terminal bawah kontaktor tetap menerima hampir penuh <code>I_k3max</code> busbar MCC.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 22 kW dihubungkan kabel 10 mm&sup2; sepanjang 60 m. Di terminal motor <code>I_sc</code> turun dari <code>25 kA</code> menjadi <code>3,8 kA</code>, tetapi gangguan internal di dalam laci MCC tepat di bawah kontaktor tetap <code>25 kA</code>. <strong>Latihan:</strong> Tentukan <code>I_q</code> minimum kombinasi starter yang harus dipilih untuk contoh di atas.</p>
  <h4>Batas Cakupan</h4><p>Analisis arc-flash energi insiden memerlukan studi IEEE 1584 terpisah.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi pengujian Tipe 2 pada Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Memilih starter berating <code>I_q = 6 kA</code> karena hanya melihat arus gangguan di ujung motor yang jauh.</p>
  </details>
  <details>
  <summary><h3>E. Dampak pilihan Tipe 1 vs Tipe 2 pada ukuran kabel dan penampang terminal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran frame kontaktor Tipe 2 dengan kapasitas jepit terminal kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah luas penampang kabel hasil sizing jatuh tegangan cocok masuk ke terminal starter.</p>
  <h4>Poin bahasan</h4><p>Membahas kesesuaian ukuran konduktor maksimum/minimum terminal starter pada katalog ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>S_term,max</code>: kapasitas penampang kabel maksimum pada blok terminal (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan <code>S</code> final kabel (dari KHA/jatuh tegangan/hubung singkat) dengan rentang jepit terminal kontaktor/relai. Bila <code>S &gt; S_term,max</code>, gunakan terminal spreader/kotak sambung transisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 15 kW jarak 180 m memerlukan kabel <code>25 mm&sup2;</code> demi jatuh tegangan, tetapi terminal kontaktor 15 kW hanya menerima maks. <code>16 mm&sup2;</code>. Diperlukan terminal blok DIN-rail transisi dari <code>10 mm&sup2;</code> (dalam panel) ke <code>25 mm&sup2;</code> (keluar panel). <strong>Latihan:</strong> Sebutkan solusi aman bila kabel lapangan <code>35 mm&sup2;</code> harus masuk ke starter yang kapasitas jepitnya hanya <code>25 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Jangan memangkas helai kawat tembaga (strand cutting) agar muat ke terminal.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke praktik terminasi di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memotong sebagian serabut tembaga kabel 25 mm&sup2; agar bisa masuk ke lubang terminal 16 mm&sup2;, yang memicu hotspot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penentuan Ukuran Konduktor Proteksi (PE) dan Impedansi Loop Gangguan (Zs)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan konduktor pembumian pengaman (PE) mampu mengalirkan arus gangguan tanah secara aman hingga gawai proteksi memutus.</p>
  <details>
  <summary><h3>A. Tabel pemilihan cepat ukuran PE menurut IEC 60364-5-54</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran minimum kabel ground pengaman berdasarkan luas penampang fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan tabel <code>S_PE</code> untuk penampang fasa &le;16 mm&sup2;, 16–35 mm&sup2;, dan &gt;35 mm&sup2;.</p>
  <h4>Poin bahasan</h4><p>Membahas aturan praktis IEC 60364-5-54 yang dirujuk dalam Siemens Dimensioning the protective conductor (IEC 60364-5-54 Tabel A.54.2) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Siemens, Dimensioning the protective conductor — IEC 60364-5-54 Tabel A.54.2 (2022); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>S_phase</code>: luas penampang konduktor fasa (mm&sup2;); <code>S_PE</code>: luas penampang konduktor proteksi (mm&sup2;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan standar: jika <code>S &le; 16 mm&sup2;</code> maka <code>S_PE = S</code>; jika <code>16 &lt; S &le; 35 mm&sup2;</code> maka <code>S_PE = 16 mm&sup2;</code>; jika <code>S &gt; 35 mm&sup2;</code> maka <code>S_PE = S / 2</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Feeder motor <code>S = 25 mm&sup2;</code> memerlukan <code>S_PE = 16 mm&sup2;</code>, sedangkan <code>S = 120 mm&sup2;</code> memerlukan <code>S_PE = 60 mm&sup2;</code> (pilih ukuran standar <code>70 mm&sup2;</code>). <strong>Latihan:</strong> Tentukan ukuran standar <code>S_PE</code> menurut tabel untuk kabel fasa <code>10 mm&sup2;</code>, <code>35 mm&sup2;</code>, dan <code>95 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi adiabatik apabila nilai <code>k</code> berbeda antara fasa dan PE.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai acuan awal sebelum uji impedansi loop gangguan di Subbab 17B.</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel PE 2,5 mm&sup2; untuk seluruh motor tanpa memedulikan ukuran konduktor fasa.</p>
  </details>
  <details>
  <summary><h3>B. Impedansi loop gangguan bumi (Zs) pada sistem TN</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gangguan fasa-ke-bodi motor memicu pemutusan otomatis dalam waktu &le;0,4 s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas maksimum impedansi loop gangguan <code>Z_s,max</code> untuk sistem TN 230/400 V.</p>
  <h4>Poin bahasan</h4><p>Membahas syarat <code>Z_s &le; U_0 / I_a</code> untuk pemutusan otomatis suplai dalam Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>Z_s</code>: impedansi loop gangguan bumi total (&Omega;); <code>U_0</code>: tegangan fasa-netral (230 V); <code>I_a</code>: arus pemutusan pasti gawai dalam waktu izin (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>Z_s,max = U_0 / I_a</code> dan pastikan impedansi terukur/terhitung <code>Z_s &le; Z_s,max</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> MCB 32 A tipe B memiliki <code>I_a = 5 &times; 32 = 160 A</code> sehingga <code>Z_s,max = 230 / 160 = 1,44 &Omega;</code>. <strong>Latihan:</strong> Hitung <code>Z_s,max</code> untuk CB 40 A tipe C (<code>I_a = 10 &times; 40 = 400 A</code>) pada jaringan 230/400 V.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem TT diperlukan RCD/ELCB karena impedansi elektrode tanah terlalu tinggi untuk memicu CB arus lebih.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan perhitungan panjang maksimum kabel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan 400 V alih-alih 230 V pada rumus <code>Z_s,max</code> gangguan satu fasa ke tanah.</p>
  </details>
  <details>
  <summary><h3>C. Panjang maksimum kabel akibat syarat pemutusan gangguan bumi</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kasus di mana kabel harus diperbesar bukan karena panas, tetapi karena loop gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak maksimum motor yang masih memenuhi syarat proteksi sentuh tidak langsung.</p>
  <h4>Poin bahasan</h4><p>Membahas penambahan resistansi fasa dan PE pada loop gangguan <code>Z_loop</code> menurut Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_ph + R_PE</code>: jumlah resistansi satu arah konduktor fasa dan PE (&Omega;/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>L_max,earth = ((Z_s,max - Z_e) / (1,2 &times; (R_ph + R_PE))) &times; 1.000</code> (faktor 1,2–1,5 untuk suhu tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila <code>Z_s,max = 0,575 &Omega;</code>, impedansi sumber <code>Z_e = 0,15 &Omega;</code>, kabel fasa+PE 10 mm&sup2; (<code>R_ph + R_PE = 3,66 &Omega;/km</code>), maka <code>L_max,earth = ((0,575 - 0,15) / (1,2 &times; 3,66)) &times; 1.000 = 96,8 m</code>. <strong>Latihan:</strong> Hitung <code>L_max,earth</code> jika <code>S = 16 mm&sup2;</code> (<code>R_ph + R_PE = 2,30 &Omega;/km</code>) dengan nilai lain sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan reaktansi kecil kabel untuk penampang &le;35 mm&sup2;.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembatasan panjang maksimum jatuh tegangan di Subbab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak kabel tak terbatas selama jatuh tegangan masih 4% tanpa menguji <code>Z_s</code>.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan adiabatik PE untuk gangguan tanah besar</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi ukuran PE menggunakan konstanta k = 143 (Cu/PVC) dari IEC 60364-5-54.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan penampang minimum PE dengan persamaan adiabatik apabila nilai lebih kecil atau lebih besar dari tabel dibutuhkan.</p>
  <h4>Poin bahasan</h4><p>Membahas contoh perhitungan <code>S_PE = &radic;(I^2t) / k</code> dengan <code>k = 143</code> untuk Cu/PVC menurut Siemens Dimensioning the protective conductor (IEC 60364-5-54 Tabel A.54.2). Sumber: Siemens, Dimensioning the protective conductor — IEC 60364-5-54 Tabel A.54.2 (2022).</p>
  <h4>Definisi &amp; notasi</h4><p><code>k = 143</code>: konstanta konduktor PE tembaga berisolasi PVC menurut Tabel A.54.2 IEC 60364-5-54 (lebih tinggi dari <code>k = 115</code> pada konduktor fasa Cu/PVC karena PE tidak dialiri arus beban kontinu sehingga suhu awalnya 30 &deg;C menuju 160 &deg;C, bukan 70 &deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus <code>S_PE,min = &radic;(I_f^2 &times; t) / k</code> dan pilih ukuran standar di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arus gangguan tanah <code>16 kA</code> diputus dalam <code>0,04 s</code> melalui PE tembaga PVC (<code>k = 143</code>) memerlukan <code>S_PE,min = 22,38 mm&sup2;</code> (pilih <code>25 mm&sup2;</code> standar). <strong>Latihan:</strong> Hitung <code>S_PE,min</code> jika gangguan tanah <code>12 kA</code> diputus dalam <code>0,08 s</code> dengan <code>k = 143</code>.</p>
  <h4>Batas Cakupan</h4><p>Jika PE berada di luar kabel multikore tanpa pelindung mekanis, IEC mensyaratkan minimal <code>4 mm&sup2;</code> (atau <code>2,5 mm&sup2;</code> bila terlindung).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan verifikasi adiabatik fasa di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <code>S_PE = S/2</code> begitu saja saat arus gangguan tanah berdurasi panjang sehingga PE terbakar.</p>
  </details>
  <details>
  <summary><h3>E. Ikatan ekuipotensial dan pengardean perisai kabel (armour/screen)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran pelindung baja SWA sebagai konduktor proteksi tambahan atau pendamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah selubung baja kabel (SWA) memenuhi persyaratan konduktor PE atau perlu inti PE terpisah.</p>
  <h4>Poin bahasan</h4><p>Membahas panduan terminasi perisai kabel baja dan pengardean kedua ujung atau satu ujung pada Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>SWA</code>: Steel Wire Armour; <code>R_armour</code>: resistansi kawat baja perisai (&Omega;/km).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena resistivitas baja sekitar 8–10 kali tembaga, selalu periksa ekuivalensi konduktansi SWA sebelum menggunakannya sebagai PE tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika luas penampang baja SWA adalah <code>70 mm&sup2;</code> dengan rasio konduktivitas 1/9 terhadap tembaga, ekuivalensi tembaganya hanya sekitar <code>7,8 mm&sup2;</code>. Untuk kabel fasa <code>50 mm&sup2;</code> (butuh PE <code>25 mm&sup2;</code> Cu), wajib ditambahkan inti PE tembaga terpisah. <strong>Latihan:</strong> Hitung ekuivalensi tembaga dari SWA <code>100 mm&sup2;</code> dengan rasio 1/8.</p>
  <h4>Batas Cakupan</h4><p>Kabel berfrekuensi tinggi (VFD) memerlukan pengardean perisai 360&deg; EMC khusus (Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perlindungan mekanis ke praktik terminasi gland kabel Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan baut gland longgar pada boks cat tanpa jumper tembaga sebagai satu-satunya jalur PE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Konduktor Paralel untuk Motor Daya Besar dan Pembagian Arus Simetris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan teknis pemasangan dua atau lebih kabel paralel agar arus beban terbagi merata tanpa pemanasan lokal.</p>
  <details>
  <summary><h3>A. Syarat identik: material, penampang, panjang, dan rute</h3></summary>
  <p><strong>Catatan:</strong> Memastikan impedansi seluruh cabang paralel seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan empat syarat dasar konduktor paralel menurut IEC 60364-5-52.</p>
  <h4>Poin bahasan</h4><p>Membahas ketentuan paralelisasi identik dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>n_p</code>: jumlah konduktor paralel per fasa; <code>I_branch</code>: arus per cabang paralel (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap cabang memiliki material sama (Cu semua atau Al semua), penampang sama, panjang rute identik (selisih &lt;2–3%), dan tanpa percabangan terpisah di tengah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua kabel paralel berpanjang berbeda (<code>40 m</code> dan <code>50 m</code>, rasio impedansi <code>4:5</code>) mengalirkan beban total <code>360 A</code>. Cabang pendek memikul <code>(5/9)&times;360 = 200 A</code> (+11,1% lebih berat) dan cabang panjang hanya <code>160 A</code>. <strong>Latihan:</strong> Hitung arus masing-masing cabang jika dua kabel paralel berpanjang <code>30 m</code> dan <code>45 m</code> memikul beban total <code>300 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Bila panjang terpaksa tidak sama (&gt;5%), wajib dilakukan evaluasi impedansi arus kompleks per cabang.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan temuan efektivitas kabel paralel terhadap reaktansi di Subbab 12F.</p>
  <h4>Kesalahan umum</h4><p>Memparalelkan satu kabel 70 mm&sup2; dengan satu kabel 50 mm&sup2; yang menyebabkan kabel kecil kelebihan beban.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas total kabel paralel dengan faktor pengelompokan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung KHA efektif gabungan ketika beberapa kabel paralel berbagi satu tray.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung <code>I_z,tot = n_p &times; I_t &times; C_a &times; C_g</code>.</p>
  <h4>Poin bahasan</h4><p>Membahas pemanasan timbal balik antarcabang paralel dalam Schneider Electric Electrical Installation Guide (Chapter G & H) dan Tabel B.52.20/B.52.21 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_z,tot</code>: KHA efektif gabungan semua cabang paralel (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan sekadar mengalikan KHA satu kabel dengan <code>n_p</code>; terapkan <code>C_g</code> sesuai jumlah total sirkuit paralel yang berdekatan di tray.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua kabel 3-inti <code>95 mm&sup2;</code> paralel (masing-masing <code>I_t = 240 A</code>) di udara 40 &deg;C (<code>C_a = 0,91</code>) dan berdekatan (<code>C_g = 0,88</code>) menghasilkan <code>I_z,tot = 2 &times; 240 &times; 0,91 &times; 0,88 = 384,4 A</code> (bukan <code>480 A</code>). <strong>Latihan:</strong> Hitung <code>I_z,tot</code> untuk tiga kabel paralel masing-masing <code>I_t = 275 A</code> dengan <code>C_a = 0,87</code> dan <code>C_g = 0,80</code>.</p>
  <h4>Batas Cakupan</h4><p>Jarak antar-kelompok trefoil minimal 2D sangat disarankan untuk menaikkan <code>C_g</code>.</p>
  <h4>Keterkaitan</h4><p>Menggunakan faktor koreksi dari Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <code>C_g</code> pada kabel paralel yang diikat rapat bersama.</p>
  </details>
  <details>
  <summary><h3>C. Susunan trefoil vs datar untuk kabel inti tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memilih konfigurasi fisik terbaik untuk menyeimbangkan induktansi antar-fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan fasa simetris (R-S-T / T-S-R) untuk dua set kabel paralel inti tunggal.</p>
  <h4>Poin bahasan</h4><p>Membahas pengurangan ketidakseimbangan reaktansi bersama pada susunan trefoil dan datar simetris menurut Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Trefoil</code>: segitiga rapat R-S-T; <code>Flat simetris</code>: susunan datar berurutan R-S-T-T-S-R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan susunan trefoil berjarak antar-set atau pola datar berbalik (R-S-T-T-S-R) agar setiap fasa mengalami lingkungan medan magnet yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada dua set inti tunggal paralel 185 mm&sup2; dengan panjang 120 m, menyusun datar searah (R-R-S-S-T-T) dapat menimbulkan selisih arus hingga 15–25% antara kabel dalam dan luar. Pola trefoil terpisah menjaga selisih arus &lt;5%. <strong>Latihan:</strong> Urutkan tiga set kabel paralel inti tunggal secara simetris agar posisi fasa rata-rata seimbang.</p>
  <h4>Batas Cakupan</h4><p>Untuk arus sangat besar (&gt;1.600 A), pertimbangkan busbar trunking alih-alih puluhan kabel paralel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan metode F/G pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang tiga kabel fasa R berdampingan lalu tiga kabel S lalu tiga kabel T yang menimbulkan pemanasan ekstrem akibat arus eddy.</p>
  </details>
  <details>
  <summary><h3>D. Arus eddy dan penggunaan klem non-magnetik pada inti tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemanasan berbahaya pada gland plate baja akibat fluks medan magnet tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan bahan gland plate dan klem untuk kabel inti tunggal berarus besar.</p>
  <h4>Poin bahasan</h4><p>Membahas kewajiban penggunaan pelat non-magnetik (aluminium/kuningan/FRP) dan klem non-feromagnetik sesuai Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>P_eddy</code>: rugi daya arus eddy pada pelat baja di sekitar satu konduktor fasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lewatkan ketiga fasa (R+S+T) melalui satu lubang yang sama bila memakai pelat baja, atau gunakan pelat aluminium/non-magnetik jika tiap fasa melalui lubang terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arus motor <code>450 A</code> melewati lubang terpisah pada pelat baja dapat memanaskan permukaan pelat di atas <code>90 &deg;C</code> hanya akibat arus eddy. Penggantian pelat menjadi aluminium non-magnetik memangkas panas lokal hingga lebih dari 80%. <strong>Latihan:</strong> Jelaskan mengapa kabel multikore (R+S+T dalam satu jaket) aman melewati gland plate baja biasa.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan elektromagnetik elemen hingga tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan prosedur pemasangan gland di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai klem pipa baja berbentuk U melingkari satu kabel inti tunggal fasa R.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi hubung singkat pada konduktor paralel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah gangguan pada satu cabang paralel masih aman terhadap energi SCPD utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah satu buah SCPD hulu mencukupi atau diperlukan proteksi per cabang.</p>
  <h4>Poin bahasan</h4><p>Membahas syarat <code>I_sc,min</code> dan pembagian gangguan pada cabang paralel sesuai Schneider Electric Electrical Installation Guide (Chapter G & H) dan IEC 60364-4-43 (Protection against overcurrent). Sumber: IEC 60364-4-43; Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_k,branch</code>: porsi arus gangguan yang mungkin melewati salah satu cabang paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila hanya memakai satu SCPD utama di pangkal, pastikan satu kabel cabang tetap sanggup menahan gangguan paling buruk sampai SCPD utama memutus, atau pasang proteksi individual tiap cabang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dua kabel Cu/XLPE <code>50 mm&sup2;</code> paralel (<code>k = 143</code>) dilindungi satu MCCB. Ketahanan adiabatik 1 cabang adalah <code>(143 &times; 50)^2 = 5,11 &times; 10^7 A^2s</code>. Pastikan energi let-through MCCB tidak melampaui batas satu cabang jika terjadi gangguan satu titik dekat terminal. <strong>Latihan:</strong> Hitung ketahanan adiabatik satu cabang untuk kabel paralel <code>2&times;70 mm&sup2;</code> Cu/XLPE.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi proteksi diferensial jalur paralel berada di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis hubung singkat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ketahanan hubung singkat dengan <code>n_p^2</code> padahal gangguan titik tunggal dapat menumpu ke satu kabel.</p>
  </details>
  <details>
  <summary><h3>F. Batas kepraktisan paralelisasi dan kapan beralih ke busbar atau 690 V</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang ekonomis jumlah kabel paralel sebelum desain berubah tidak rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jumlah kabel paralel pada 400 V terhadap alternatif tegangan 690 V.</p>
  <h4>Poin bahasan</h4><p>Membahas batas praktis ukuran penampang kabel LV (&le;240 mm&sup2;) dan optimasi biaya material Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>n_p,max</code>: batas praktis kabel paralel (umumnya 3–4 per fasa untuk feeder motor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dibutuhkan lebih dari 3&times;240 mm&sup2; per fasa, tinjau ulang alternatif busbar trunking atau pemindahan motor besar ke jaringan 690 V.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 500 kW pada 400 V menarik ~<code>875 A</code> (memerlukan sekitar 4&times;185 mm&sup2; paralel), sedangkan pada 690 V arusnya turun menjadi ~<code>507 A</code> (cukup 2&times;185 mm&sup2; paralel, hemat 50% jumlah kabel). <strong>Latihan:</strong> Hitung rasio pengurangan arus beban bila motor 315 kW dipindah dari 400 V ke 690 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformator step-up maupun motor tegangan menengah 3,3–6,6 kV.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali pembahasan tegangan tinggi rendah Subbab 1F.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan 6 kabel 240 mm&sup2; paralel ke dalam satu laci MCC sempit sehingga melanggar radius tekuk minimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pertimbangan Kabel pada Starter Star-Delta (6-Kabel) dan Soft Starter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perbedaan sizing arus fasa pada enam kabel starter star-delta serta faktor pengurangan arus pada soft starter.</p>
  <details>
  <summary><h3>A. Arus kabel utama (feeder) vs 6 kabel cabang ke motor star-delta</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan faktor 1/√3 = 0,577 untuk menghemat penampang enam kabel menuju terminal motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus desain kabel suplai utama (<code>I_N</code>) dan enam kabel cabang (<code>0,577 I_N</code>).</p>
  <h4>Poin bahasan</h4><p>Membahas pembagian arus lilitan hubungan delta sesuai buku pedoman ABB Manual motor starters, contactors and overload relays (1SBC100195C0202) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>I_line</code>: arus saluran utama menuju starter (A); <code>I_phase = I_line / &radic;3 &approx; 0,577 I_line</code>: arus masing-masing kabel cabang (U1-V1-W1 dan U2-V2-W2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>I_line</code> untuk sizing kabel dari MCC ke starter, dan gunakan <code>0,577 &times; I_line</code> (termasuk koreksi pengelompokan 2 kabel paralel) untuk enam kabel dari kontaktor ke kotak terminal motor.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 55 kW, 400 V memiliki <code>I_line = 98 A</code>. Kabel feeder MCC ke starter dirancang untuk <code>98 A</code>, sedangkan enam kabel menuju motor masing-masing hanya memikul <code>98 / &radic;3 = 56,58 A</code>. <strong>Latihan:</strong> Hitung arus desain kabel cabang star-delta untuk motor 75 kW, 400 V dengan <code>I_line = 132 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian diagram kontrol dan timer transisi star-delta dibahas tuntas pada Buku 02 rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 02 (starter) dengan perhitungan sizing kabel Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Memakai arus <code>I_line</code> penuh pada keenam kabel sehingga biaya kabel melonjak, atau lupa koreksi pengelompokan karena 6 inti berdampingan.</p>
  </details>
  <details>
  <summary><h3>B. Lonjakan transien saat peralihan bintang ke delta</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi arus puncak singkat ketika kontaktor delta menutup setelah jeda terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh jeda perpindahan open-transition terhadap puncak arus dan koordinasi magnetis.</p>
  <h4>Poin bahasan</h4><p>Membahas catatan puncak transien peralihan star-delta dalam IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors). Sumber: IEC 60034-12:2024.</p>
  <h4>Definisi &amp; notasi</h4><p><code>t_pause</code>: jeda waktu peralihan kontaktor bintang ke delta (umumnya 30–60 ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Walaupun arus kontinu kabel cabang adalah <code>0,577 I_N</code>, pastikan proteksi magnetis CB mampu menahan puncak transien peralihan agar tidak terjadi trip palsu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 45 kW (<code>I_N = 80 A</code>) pada peralihan open-transition yang salah sudut dapat memicu lonjakan singkat hingga <code>1,5–2,0&times; I_L</code> (~<code>960–1.280 A</code> puncak). <strong>Latihan:</strong> Hitung perkiraan arus transien RMS bila <code>I_N = 110 A</code>, <code>I_L/I_N = 6,5</code>, dan faktor lonjakan peralihan <code>1,4</code>.</p>
  <h4>Batas Cakupan</h4><p>Topologi closed-transition dengan resistor transisi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis puncak transien inrush Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengatur timer bintang ke delta terlalu singkat (3 detik) sebelum rotor mencapai &gt;80% kecepatan sinkron.</p>
  </details>
  <details>
  <summary><h3>C. Faktor pengelompokan dua kabel multikore berdampingan pada star-delta</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan derating tepat karena enam inti berbeban diikat dalam satu rute.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung <code>I_t</code> minimum dua kabel 3-inti paralel untuk star-delta.</p>
  <h4>Poin bahasan</h4><p>Membahas kombinasi pengurangan arus <code>0,577 I_N</code> dengan faktor pengelompokan <code>C_g</code> Tabel B.52.17/B.52.20 IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1).</p>
  <h4>Definisi &amp; notasi</h4><p><code>C_g,2</code>: faktor koreksi untuk dua sirkuit kabel 3-inti berdampingan (sekitar 0,80–0,88 tergantung metode).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>I_t &ge; (0,577 &times; I_N) / (C_a &times; C_g,2)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_N = 100 A</code> dengan 2 kabel 3-inti berdampingan (<code>C_g,2 = 0,80</code>, <code>C_a = 0,91</code>): tiap kabel memikul <code>57,7 A</code> dan membutuhkan <code>I_t &ge; 57,7 / (0,91 &times; 0,80) = 79,3 A</code>. <strong>Latihan:</strong> Hitung <code>I_t</code> minimum untuk motor <code>I_N = 150 A</code> dengan <code>C_a = 0,87</code> dan <code>C_g,2 = 0,80</code>.</p>
  <h4>Batas Cakupan</h4><p>Pastikan penandaan kode kabel (U1-V1-W1 vs U2-V2-W2) jelas di kedua ujung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode pengelompokan Bab 9 pada topologi starter khusus.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua kabel ukuran berbeda antara sisi U1-V1-W1 dan U2-V2-W2.</p>
  </details>
  <details>
  <summary><h3>D. Sizing kabel pada soft starter (arus starting terbatas 2,5–4× IN)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penghematan penampang kabel saat arus starting dibatasi secara elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jatuh tegangan starting kabel antara DOL (7&times;) dan soft starter (3,5&times;).</p>
  <h4>Poin bahasan</h4><p>Membahas pengurangan jatuh tegangan sebanding rasio arus starting pada jalur panjang sesuai Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>k_soft</code>: faktor pembatasan arus soft starter (umumnya 2,5–4,0 <code>I_N</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <code>I_start,soft = k_soft &times; I_N</code> untuk evaluasi jatuh tegangan starting Bab 12, tetapi tetap gunakan <code>I_N</code> penuh untuk KHA kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor <code>I_N = 90 A</code> pada rute panjang <code>150 m</code> memiliki drop DOL (<code>630 A</code>) sebesar <code>18,5%</code>. Dengan soft starter dibatasi <code>3,0&times; I_N = 270 A</code>, drop turun menjadi <code>7,9%</code> (penghematan 57%). <strong>Latihan:</strong> Hitung penurunan jatuh tegangan (persentase poin) bila drop DOL <code>22%</code> dibatasi dari <code>7,0&times;</code> ke <code>3,2&times; I_N</code>.</p>
  <h4>Batas Cakupan</h4><p>Efek harmonisa sesaat selama fase ramp-up dan penggunaan bypass contactor tidak dimodelkan mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi alternatif pengurangan tegangan di Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Mengecilkan penampang kabel di bawah kebutuhan KHA kontinu <code>I_N</code> hanya karena memakai soft starter.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan biaya kabel: DOL panjang vs Star-Delta vs Soft Starter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik impas ekonomi antara menaikkan ukuran kabel dan memasang soft starter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan biaya total kabel + starter untuk proyek motor jarak jauh.</p>
  <h4>Poin bahasan</h4><p>Membahas evaluasi tekno-ekonomi lintas topologi starter berdasarkan perhitungan KHA dan jatuh tegangan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>LCC</code>: estimasi biaya investasi awal kabel dan perangkat starter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya kabel DOL ukuran besar (demi batas drop starting), lalu bandingkan dengan biaya kabel normal + selisih harga soft starter.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Motor 45 kW berjarak 200 m membutuhkan kabel <code>95 mm&sup2;</code> ($12.000) untuk DOL, tetapi hanya <code>35 mm&sup2;</code> ($5.200) jika memakai soft starter (tambahan starter $2.800). Solusi soft starter menghemat <code>$4.000</code>. <strong>Latihan:</strong> Hitung selisih biaya jika kabel DOL berharga $9.500 vs kabel normal $4.100 ditambah soft starter $3.200.</p>
  <h4>Batas Cakupan</h4><p>Biaya instalasi galian/tray tambahan dan perawatan jangka panjang dihitung terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode optimasi desain untuk studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga perangkat starter di panel tanpa memasukkan selisih biaya ratusan meter kabel tembaga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Terminasi, Gland Kabel, Derating Lokal, dan Inspeksi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas detail fisik pemasangan ujung kabel yang sering menjadi titik kegagalan panas meskipun perhitungan penampang sudah benar.</p>
  <details>
  <summary><h3>A. Pemilihan sepatu kabel (lug) tembaga, aluminium, dan bimetal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah oksidasi dan kenaikan resistansi kontak di terminal motor dan MCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis lug dan metode crimping sesuai material konduktor.</p>
  <h4>Poin bahasan</h4><p>Membahas pencegahan korosi galvanik antara kabel aluminium dan busbar tembaga menurut Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Bimetal lug</code>: sepatu kabel gabungan batang aluminium (friction-welded) dan palm tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lug tembaga timah untuk kabel Cu, lug bimetal dengan pasta kontak untuk kabel Al ke busbar Cu, dan sesuaikan cetakan dies crimping.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sambungan kabel yang memiliki resistansi kontak abnormal <code>2 m&Omega;</code> pada arus <code>150 A</code> menghasilkan panas lokal <code>I^2 R = 150^2 &times; 0,002 = 45 W</code> di satu baut. <strong>Latihan:</strong> Hitung daya panas lokal (W) pada sambungan kendor <code>5 m&Omega;</code> yang dilalui arus motor <code>85 A</code>.</p>
  <h4>Batas Cakupan</h4><p>Pengujian tarik mekanis lug (pull-out test) mengikuti standar IEC 61238-1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan konduktor aluminium Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kabel aluminium langsung ke lug tembaga tanpa sambungan bimetal.</p>
  </details>
  <details>
  <summary><h3>B. Torsi pengencangan baut terminal dan verifikasi pasca-beban</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kontrol mekanis sambungan listrik agar tidak kendur akibat getaran motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaplikasikan prosedur pengencangan kunci torsi bertahap dan penandaan cat (torque seal).</p>
  <h4>Poin bahasan</h4><p>Membahas standar torsi baut metrik M6–M12 dan efek getaran motor pada sambungan terminal ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p><code>&tau;_bolt</code>: torsi pengencangan baut (N&middot;m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kencangkan baut sesuai spesifikasi torsi pabrikan kontaktor/busbar, beri tanda cat inspeksi, lalu periksa ulang setelah beban panas pertama (retorque).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Nilai torsi tipikal baut M8 pada busbar tembaga sekitar <code>18–22 N&middot;m</code>; kurang dari <code>10 N&middot;m</code> memicu lonjakan resistansi kontak, sementara di atas <code>30 N&middot;m</code> berisiko mematahkan ulir atau meretakkan isolator. <strong>Latihan:</strong> Jelaskan mengapa ring pegas (Belleville/conical washer) penting pada sambungan busbar aluminium yang mengalami siklus panas-dingin.</p>
  <h4>Batas Cakupan</h4><p>Selalu ikuti angka torsi spesifik yang tertera pada bodi perangkat/katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan hasil desain pada studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan terminal sembarangan dengan kunci pas biasa tanpa kunci torsi.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan cable gland, IP rating, dan penyegelan kotak terminal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga proteksi debu/air (IP55–IP66) sekaligus menahan gaya tarik kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan rentang diameter luar kabel dengan ukuran ulir gland metrik M20–M63.</p>
  <h4>Poin bahasan</h4><p>Membahas kesesuaian IP rating kotak terminal motor dengan seal karet gland pada Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>OD</code>: diameter luar kabel (mm); <code>IP65/IP66</code>: tingkat proteksi debu dan semprotan air.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan <code>OD</code> kabel berada di tengah rentang jepit gland (seal clamping range) dan gunakan gland tahan getaran/armour untuk kabel SWA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel multikore berdiameter luar <code>OD = 19,5 mm</code> tidak cocok dengan gland M25 berentang <code>12–18 mm</code> (seal tertekan rusak) dan sebaiknya memakai gland M32 berentang <code>18–25 mm</code>. <strong>Latihan:</strong> Pilih ukuran gland yang tepat untuk kabel berdiameter luar <code>27,5 mm</code> dari opsi: M32 (18–25 mm), M40 (24–32 mm), M50 (32–38 mm).</p>
  <h4>Batas Cakupan</h4><p>Gland area ledakan (Ex d/Ex e) memerlukan sertifikasi khusus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan ikatan ekuipotensial SWA pada Subbab 17E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lubang gland cadangan terbuka atau mengisi celah kabel kecil memakai lakban listrik.</p>
  </details>
  <details>
  <summary><h3>D. Radius tekuk minimum dan jarak pemisahan dari kabel sinyal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan dielektrik isolasi serta interferensi elektromagnetik pada sinyal kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa radius tekuk minimum saat keluar dari tray menuju kotak terminal motor.</p>
  <h4>Poin bahasan</h4><p>Membahas kelipatan diameter luar (<code>8D–12D</code>) dan jarak pemisahan kabel daya motor dari kabel kontrol/instrumentasi Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>R_min</code>: radius tekuk minimum bagian dalam belokan kabel (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur jari-jari belokan minimum menggunakan rumus <code>R_min = k_bend &times; OD</code> (misalnya <code>12 &times; OD</code> untuk kabel armored multicore). Pisahkan kabel daya dari sinyal analog minimal 200–300 mm atau gunakan sekat logam.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kabel motor berdiameter <code>OD = 30 mm</code> dengan syarat tekuk <code>12D</code> memerlukan radius belokan minimal <code>360 mm</code> sebelum masuk ke bagian bawah panel MCC. <strong>Latihan:</strong> Hitung radius tekuk minimum kabel inti tunggal <code>OD = 18 mm</code> dengan faktor <code>15D</code>.</p>
  <h4>Batas Cakupan</h4><p>Teknik perisai kabel VFD terhadap emisi frekuensi tinggi dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat fisik kabel saat penarikan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menekuk kabel tebal secara patah 90&deg; di bibir kotak terminal yang membuat isolasi XLPE retak mikro.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian komisioning: resistansi isolasi (Megger) dan termografi</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kelayakan kabel secara listrik dan termal sebelum maupun sesudah serah terima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan uji tahanan isolasi (IR test) dan menginterpretasi anomali suhu termografi.</p>
  <h4>Poin bahasan</h4><p>Membahas protokol uji pra-start (tegangan uji 1.000 V DC untuk kabel LV) dan kriteria selisih suhu <code>&Delta;T</code> antar-fasa. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>IR</code>: resistansi isolasi (M&Omega;); <code>&Delta;T_phase</code>: selisih suhu antar-fasa pada beban seimbang (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji IR (fasa-fasa dan fasa-tanah) dengan motor dan perangkat elektronik dilepas terlebih dahulu; pastikan hasil &ge;100 M&Omega; untuk kabel baru (atau minimal &ge;1 M&Omega; per kV + 1 M&Omega;). Setelah beroperasi beban penuh, periksa selisih suhu terminasi via kamera inframerah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada inspeksi termografi motor 75 kW, fasa R = <code>48 &deg;C</code>, fasa S = <code>49 &deg;C</code>, dan fasa T = <code>74 &deg;C</code> (<code>&Delta;T = 25 K</code>). Anomali 25 K mengindikasikan sambungan kendor serius yang wajib segera dijadwalkan perbaikan. <strong>Latihan:</strong> Tentukan urutan langkah aman (termasuk LOTO dan pelepasan muatan kabel) sebelum menguji IR kabel sepanjang 150 m.</p>
  <h4>Batas Cakupan</h4><p>Prosedur lengkap LOTO keselamatan kerja dibahas terinci di Buku 04 dan modul keselamatan kerja.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang verifikasi akhir sebelum masuk ke studi kasus terpadu Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji Megger 1.000 V saat kabel masih terhubung ke terminal VFD atau modul relai elektronik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Studi Kasus Desain Terpadu Sizing Kabel Motor Industri, BOM, dan Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh metode dari Bab 1 hingga Bab 20 dalam satu proyek desain lengkap motor pompa industri 75 kW.</p>
  <details>
  <summary><h3>A. Tahap 1: Identitas beban, IB, dan koreksi lingkungan proyek 75 kW</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus desain dan kebutuhan KHA tabel untuk pompa air pendingin utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan nilai <code>I_B</code>, memilih <code>I_n</code>, menghitung <code>C_tot</code>, dan menentukan <code>I_t,min</code>.</p>
  <h4>Poin bahasan</h4><p>Mengintegrasikan prosedur Bab 1, Bab 5–6, dan Bab 8–9 menggunakan acuan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p>Data kasus: Motor 75 kW, 400 V, 3-fasa, <code>&eta; = 0,94</code>, <code>cos &phi; = 0,87</code>, panjang 95 m, XLPE metode E, suhu ruang 40 &deg;C (<code>C_a = 0,91</code>), pengelompokan 3 sirkuit rapat satu lapis (<code>C_g = 0,80</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <code>I_B</code>, pilih CB <code>I_n</code> standar di atasnya, hitung <code>C_tot = C_a &times; C_g</code>, lalu dapatkan <code>I_t,min = I_n / C_tot</code>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> <code>I_B = 75.000 / (&radic;3 &times; 400 &times; 0,87 &times; 0,94) = 132,37 A</code>. Pilih CB <code>I_n = 160 A</code> (relai disetel <code>132,4 A</code>). Dengan <code>C_tot = 0,91 &times; 0,80 = 0,728</code>, dibutuhkan <code>I_t &ge; 219,8 A</code>. Diperlukan kabel Cu/XLPE <code>95 mm&sup2;</code> (<code>I_t &approx; 240–260 A</code> pada metode E). <strong>Latihan:</strong> Hitung ulang <code>I_t,min</code> apabila suhu ruang naik menjadi 45 &deg;C (<code>C_a = 0,87</code>).</p>
  <h4>Batas Cakupan</h4><p>Kabel tegangan menengah di atas 1 kV tidak termasuk dalam studi kasus ini (rujuk Buku 40/44).</p>
  <h4>Keterkaitan</h4><p>Mengawali verifikasi jatuh tegangan pada Subbab 21B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengelompokan 3 sirkuit sehingga salah memilih ukuran 50 mm&sup2; atau 70 mm&sup2;.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Verifikasi jatuh tegangan normal dan starting DOL</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah kabel 95 mm² lulus batas drop tegangan operasi dan start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi <code>&Delta;U_norm%</code> dan <code>&Delta;U_start%</code> secara berdampingan.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan metode Bab 11–12 berdasarkan IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1) dan Schneider Electric Electrical Installation Guide (Chapter G & H). Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kabel 95 mm&sup2; (<code>R = 0,193 &Omega;/km</code>, <code>X = 0,08 &Omega;/km</code>), <code>L = 0,095 km</code>, <code>I_L/I_N = 7,2</code>, <code>cos &phi;_start = 0,30</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing <code>&Delta;U_norm</code> dan <code>&Delta;U_start</code> lalu bandingkan terhadap anggaran 3% (normal cabang) dan 15% (starting terminal motor).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Drop normal: <code>4,52 V</code> (<code>1,13%</code> &le; 3%, LULUS). Drop starting DOL (<code>I_L = 953,1 A</code>): <code>21,05 V</code> (<code>5,26%</code> &le; 15%, LULUS). <strong>Latihan:</strong> Tentukan apakah 95 mm&sup2; masih lulus batas starting 15% apabila panjang rute diperpanjang menjadi 160 m.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan dip tegangan trafo hulu (periksa terpisah bila trafo &lt;1.000 kVA).</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan oleh verifikasi hubung singkat dan PE pada Subbab 21C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa drop normal 1,13% dan mengabaikan drop starting 5,26% atau skenario perpanjangan rute.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Verifikasi hubung singkat adiabatik, Tipe 2, dan PE</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keamanan mekanis dan termal kabel saat gangguan terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat <code>I^2t</code>, pemilihan kombinasi Tipe 2, dan ukuran konduktor PE.</p>
  <h4>Poin bahasan</h4><p>Mengintegrasikan Bab 14–17 dengan referensi IEC 60364-4-43 (Protection against overcurrent), ABB Manual motor starters, contactors and overload relays (1SBC100195C0202), dan Siemens Dimensioning the protective conductor (IEC 60364-5-54 Tabel A.54.2). Sumber: IEC 60364-4-43; Siemens, Dimensioning the protective conductor — IEC 60364-5-54 Tabel A.54.2 (2022); ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi arus hubung singkat busbar MCC <code>I_k3max = 30 kA</code>, MCCB pembatas arus <code>I_cu = 36 kA</code> dengan <code>I^2t_let = 1,8 &times; 10^6 A^2s</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan <code>I^2t_let</code> terhadap <code>k^2 S^2</code> untuk Cu/XLPE 95 mm&sup2; (<code>k = 143</code>) dan tentukan <code>S_PE</code> standar tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ketahanan kabel 95 mm&sup2; adalah <code>(143 &times; 95)^2 = 184.552.225 A^2s</code> (jauh di atas <code>1,8 &times; 10^6 A^2s</code>, LULUS). Ukuran PE menurut tabel untuk 95 mm&sup2; adalah <code>S/2 = 47,5 mm&sup2;</code> (pilih standar <code>50 mm&sup2;</code> Cu). <strong>Latihan:</strong> Periksa apakah <code>S_PE = 50 mm&sup2;</code> Cu/PVC (<code>k = 143</code>) juga aman terhadap energi gangguan bumi <code>3,2 &times; 10^6 A^2s</code>.</p>
  <h4>Batas Cakupan</h4><p>Untuk arus gangguan asimetris ekstrem di dekat gardu induk besar, verifikasi ulang kurva pembatas arus pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan daftar komponen final (BOM) pada Subbab 21D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi ukuran PE terpisah pada kabel 3-inti tanpa inti ground bawaan.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Penyusunan Bill of Materials (BOM) dan daftar kabel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rincian material siap pengadaan beserta cadangan panjang penarikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat kabel schedule lengkap termasuk kode kabel, panjang + slack, lug, dan gland.</p>
  <h4>Poin bahasan</h4><p>Mengintegrasikan praktik terminasi Bab 20 dan penentuan ukuran Prysmian Electrical Information for Low Voltage Cables. Sumber: Prysmian Group, Electrical Information for Low Voltage Cables.</p>
  <h4>Definisi &amp; notasi</h4><p><code>Slack</code>: cadangan panjang tekuk dan terminasi kedua ujung (umumnya +5–10% atau +3–5 m per ujung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar setiap item: kabel daya 3&times;95+50 mm&sup2; Cu/XLPE/PVC (<code>95 m + 10 m slack = 105 m</code>), lug tembaga 95 mm&sup2; (6 buah), lug 50 mm&sup2; (2 buah), gland kuningan M50/M63 (2 buah), serta starter Tipe 2 lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan panjang rute 95 m ditambah slack 5 m di MCC dan 5 m di motor, total pengadaan kabel adalah <code>105 m</code> (+10,5%). <strong>Latihan:</strong> Hitung total panjang pengadaan kabel (dibulatkan ke kelipatan 5 m di atas) untuk rute 138 m dengan slack 4 m di panel dan 6 m di motor.</p>
  <h4>Batas Cakupan</h4><p>Harga satuan dan ketersediaan drum pabrikan harus dikonfirmasi pada saat tender proyek.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan daftar material ke daftar periksa inspeksi Subbab 21E.</p>
  <h4>Kesalahan umum</h4><p>Memesan panjang kabel tepat sama dengan jarak gambar denah tanpa cadangan tekuk dan pemotongan.</p>
  </details>
  <details>
  <summary><h3>E. Tahap 5: Checklist verifikasi desain dan audit silang</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa akhir agar tidak ada satu pun kriteria IEC terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau kelengkapan tujuh pemeriksaan wajib desain kabel motor.</p>
  <h4>Poin bahasan</h4><p>Merangkum standar IEC 60364-5-52 (Tabel B.52.1–B.52.21 dan Annex G Tabel G.52.1), IEC 60034-12:2024 (Starting performance of single-speed three-phase cage induction motors), IEC 60364-4-43 (Protection against overcurrent), dan ABB Manual motor starters, contactors and overload relays (1SBC100195C0202). Sumber: IEC 60034-12:2024; IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); IEC 60364-4-43; ABB, Manual motor starters, contactors and overload relays 1SBC100195C0202.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh cek wajib: (1) <code>I_B</code>, (2) <code>C_tot</code> dan <code>I_z</code>, (3) <code>&Delta;U_norm</code>, (4) <code>&Delta;U_start</code>, (5) <code>I_B &le; I_n &le; I_z</code>, (6) <code>I^2t &le; k^2 S^2</code>, (7) <code>S_PE &amp; Z_s</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap parameter dengan nilai hitung, batas standar, dan status LULUS/GAGAL sebelum gambar disetujui untuk konstruksi (IFC).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada studi kasus pompa 75 kW: <code>I_B = 132,37 A</code>; <code>I_z = 174,7–189,3 A &ge; 160 A</code>; <code>&Delta;U_norm = 1,13% &le; 3%</code>; <code>&Delta;U_start = 5,26% &le; 15%</code>; <code>I^2t</code> lulus; <code>PE = 50 mm&sup2;</code> lulus. <strong>Latihan:</strong> Susun tabel cek 7 baris serupa untuk motor 37 kW (<code>I_B = 67 A</code>, <code>I_n = 80 A</code>, <code>L = 70 m</code>) memakai kabel <code>35 mm&sup2;</code>.</p>
  <h4>Batas Cakupan</h4><p>Checklist ini berlaku untuk sistem tegangan rendah &le;1 kV AC.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dokumentasi serah terima ke tim pemeliharaan pada Subbab 21F.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan gambar konstruksi tanpa menandatangani verifikasi jatuh tegangan starting dan koordinasi Tipe 2.</p>
  </details>
  <details>
  <summary><h3>F. Tahap 6: Dokumentasi as-built, uji komisioning, dan arsip pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus hidup desain kabel dengan catatan uji aktual yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan hasil uji IR, pengukuran arus starting aktual, dan suhu terminasi.</p>
  <h4>Poin bahasan</h4><p>Menyatukan protokol inspeksi lapangan Bab 20 dan pencatatan baseline untuk pemeliharaan prediktif. Sumber: IEC 60364-5-52 (Tabel B.52.1–B.52.21 & Annex G Tabel G.52.1); Schneider Electric, Electrical Installation Guide (2018, Ch. G & H).</p>
  <h4>Definisi &amp; notasi</h4><p><code>As-built</code>: gambar dan jadwal kabel sesuai realisasi lapangan termasuk nomor label, panjang aktual, dan rute tray.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam nilai IR (M&Omega;), arus starting puncak/RMS aktual saat komisioning pertama, waktu akselerasi aktual <code>t_s</code>, dan foto termografi beban penuh sebagai baseline tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hasil uji aktual pompa 75 kW mencatat <code>IR = 1.850 M&Omega;</code>, arus start RMS <code>890 A</code> selama <code>3,8 s</code>, serta suhu terminasi maksimum <code>46 &deg;C</code> (naik 11 K di atas ambien 35 &deg;C). <strong>Latihan:</strong> Jelaskan indikator tren apa yang perlu diwaspadai jika pada inspeksi tahun ketiga suhu terminasi naik menjadi <code>66 &deg;C</code> pada beban dan ambien sama.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perawatan berkala panel MCC secara menyeluruh dibahas pada Buku 01 rumpun ini.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Blueprint Buku 05 dan menjadi jembatan ke Buku 06 (*Ground Fault dan Earth Leakage Protection*).</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan data baseline IR dan termografi awal sehingga tim pemeliharaan sulit mendeteksi penuaan isolasi sejak dini.</p>
  </details>
</details>
