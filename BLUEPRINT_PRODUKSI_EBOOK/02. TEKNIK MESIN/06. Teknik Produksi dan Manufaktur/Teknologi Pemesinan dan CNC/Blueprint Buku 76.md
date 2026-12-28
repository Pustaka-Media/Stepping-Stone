<h1>Material Alat Potong: Dari HSS ke Keramik dan PCD</h1>
<h2>Daftar Bab Buku 76</h2>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &nbsp;|&nbsp; <strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur &nbsp;|&nbsp; <strong>Rumpun:</strong> Teknologi Pemesinan dan CNC &nbsp;|&nbsp; <strong>Identitas:</strong> Blueprint Buku 76.md</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas klasifikasi, metalurgi, sifat mekanis-termal, substrat, pelapisan (CVD/PVD), dan prosedur pemilihan material alat potong mulai dari baja karbon perkakas, HSS, paduan cor kobalt, karbida semen (tungsten/titanium karbida), cermet, keramik (oksida, nitrida, SiAlON), CBN, hingga PCD sesuai standar ISO 513:2012(E) dan pengkodean sisipan ISO 1832:2017(E). Persamaan umur pahat Taylor dan optimasi ekonomi kecepatan potong telah dibahas di <em>Blueprint Buku 75.md</em>, sedangkan dinamika pemesinan berkecepatan tinggi (HSM/HSC) dibahas di <em>Blueprint Buku 77.md</em>.</p>
<p><strong>Sumber Utama:</strong> [S-1] sampai [S-7] tercantum lengkap pada bagian Daftar Pustaka dan Sumber Primer di akhir dokumen.</p>

<details>
<summary><h2>Bab 1: Syarat Dasar dan Trade-off Material Alat Potong</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan lima sifat fundamental yang harus dipenuhi material alat potong serta dilema klasik kekerasan vs ketangguhan.</p>
  <details>
  <summary><h3>A. Lima syarat utama material alat potong berkinerja tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria evaluasi universal mulai dari HSS hingga PCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lima sifat wajib material pahat (kekerasan panas, ketangguhan, kestabilan kimia, ketahanan kejut termal, dan ketidakreaktifan) [S-4].</p>
  <h4>Poin bahasan</h4><p>Kekerasan panas (hot hardness) untuk menahan deformasi dan abrasi; ketangguhan (toughness) untuk mencegah patah getas; ketidakreaktifan terhadap benda kerja; kestabilan kimia anti-difusi/oksidasi; dan ketahanan kejut termal [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>HV = kekerasan Vickers (kgf/mm²); K_Ic = ketangguhan retak (MPa·m^(1/2)); TRS = Transverse Rupture Strength (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan cepat: bandingkan skor kekerasan suhu 800–1.000 °C, nilai TRS/K_Ic, dan potensi reaksi kimia (afinitas) terhadap unsur besi atau titanium pada benda kerja [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Intan (PCD) adalah material terkeras (~8.000–10.000 HV) tetapi gagal memotong baja pada suhu tinggi karena karbon larut ke dalam besi (reaksi kimia/difusi cepat) [S-4]. Latihan: Sebutkan dua sifat utama yang paling dibutuhkan saat membubut baja keras dengan benturan terputus (jawaban: kekerasan panas dan ketangguhan retak tinggi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus parameter v_c/f/a_p atau hukum Taylor secara rinci (sudah dibahas di Buku 75).</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan perbandingan seluruh keluarga material pahat dari Bab 2 hingga Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih material pahat hanya berdasarkan angka kekerasan suhu ruang (HV pada 20 °C) tanpa menilai ketangguhan atau afinitas kimia.</p>
  </details>
  <details>
  <summary><h3>B. Kurva trade-off kekerasan panas vs ketangguhan</h3></summary>
  <p><strong>Catatan:</strong> Memahami posisi relatif HSS, karbida, cermet, keramik, cBN, dan PCD di peta sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan trade-off terbalik antara ketahanan aus/kekerasan panas dan ketangguhan benturan [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Urutan naik kekerasan panas & tahan aus: HSS → karbida mikro/WC-Co → karbida bersalut → cermet → keramik → cBN → PCD. Urutan naik ketangguhan: hampir berkebalikan [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>T_soft = suhu pelunakan (°C); TRS = kuat patah melintang (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah seleksi: operasi stabil kontinu → geser ke kanan (lebih keras, tahan aus); operasi terputus, mesin tua kurang kaku, atau benda kerja berkerak → geser ke kiri (lebih tangguh) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat memotong poros tempa berkerak dengan cekam konvensional bergetar, karbida tangguh (TRS ≈ 2.200–3.000 MPa) bertahan jauh lebih lama daripada keramik oksida murni (TRS ≈ 500–800 MPa) yang langsung retak [S-2]. Latihan: Urutkan HSS, karbida, dan keramik dari yang paling tangguh ke paling keras (jawaban: HSS → karbida → keramik).</p>
  <h4>Batas Cakupan</h4><p>Angka TRS dan HV spesifik bervariasi menurut ukuran butir dan kandungan pengikat tiap pabrikan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan sumbu vertikal dan horizontal grafik ISO 513 pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan material paling keras (mis. keramik atau cBN murni) pada mesin kurang kaku lalu menyalahkan kualitas insert saat rompal.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kekerasan alat terhadap kekerasan benda kerja</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rasio kekerasan minimum agar tepi potong dapat menembus benda kerja tanpa tumpul seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan pasangan pahat–benda kerja menggunakan rasio kekerasan panas [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Kaidah rekayasa: material pahat sebaiknya minimal 1,5–2× (bahkan 3× pada suhu kerja) lebih keras daripada benda kerja pada suhu antarmuka pemotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>R_H = HV_pahat(T) / HV_benda(T) (rasio kekerasan pada suhu potong T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: hitung R_H pada suhu kerja (mis. 600–800 °C). Jika R_H turun mendekati 1,2, deformasi plastis ujung pahat akan berlangsung dalam hitungan detik [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baja keras 60 HRC setara ≈ 700 HV pada suhu ruang. HSS (≈ 850 HV) segera melunak di atas 550 °C (R_H jatuh di bawah 1,0), sedangkan cBN (≈ 3.000–4.500 HV) tetap keras di atas 1.000 °C sehingga R_H tetap tinggi [S-2][S-4]. Latihan: Hitung rasio R_H pada suhu ruang antara WC-Co (1.600 HV) dan baja karbon normalisasi (200 HV) (jawaban: 8,0).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan inklusi fase keras mikro (seperti SiC atau Al₂O₃) di dalam matriks benda kerja lunak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan pelunakan termal baja kecepatan tinggi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kekerasan pahat pada suhu 20 °C dengan benda kerja padahal suhu ujung potong mencapai 800 °C.</p>
  </details>
  <details>
  <summary><h3>D. Konduktivitas termal dan ekspansi termal material pahat</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa cepat pahat membuang panas dan seberapa rentan terhadap retak kejut termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konduktivitas termal k dan koefisien ekspansi α_CTE antar keluarga material pahat [S-2].</p>
  <h4>Poin bahasan</h4><p>PCD dan cBN memiliki k sangat tinggi (menjauhkan panas dari ujung potong); keramik oksida Al₂O₃ memiliki k rendah sehingga rentan thermal shock; WC-Co berada di tengah dan stabil [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p><em>k</em>: konduktivitas termal (W/m·K); <em>α<sub>CTE</sub></em>: koefisien ekspansi termal linear (10⁻⁶/K); <em>σ<sub>f</sub></em>: kekuatan patah lentur (MPa); <em>E</em>: modulus elastisitas Young (GPa atau MPa); <em>R<sub>ts</sub></em>: indeks ketahanan kejutan termal (W/m) [S-1][S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan risiko kejut termal relatif: semakin besar k dan kekuatan patah σ_f, serta semakin kecil α_CTE dan modulus E, semakin aman pahat menerima fluktuasi suhu frais.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan rumus <em>R<sub>ts</sub></em> ≈ (<em>σ<sub>f</sub></em> × <em>k</em>) / (<em>E</em> × <em>α<sub>CTE</sub></em>), bandingkan Al<sub>2</sub>O<sub>3</sub> murni (<em>σ<sub>f</sub></em> = 350 MPa, <em>k</em> = 25 W/m·K, <em>E</em> = 380.000 MPa, <em>α<sub>CTE</sub></em> = 8,0×10⁻⁶/K → <em>R<sub>ts</sub></em> ≈ 2.878 W/m) terhadap Si<sub>3</sub>N<sub>4</sub> (<em>σ<sub>f</sub></em> = 750 MPa, <em>k</em> = 30 W/m·K, <em>E</em> = 310.000 MPa, <em>α<sub>CTE</sub></em> = 3,2×10⁻⁶/K → <em>R<sub>ts</sub></em> ≈ 22.681 W/m). Latihan: hitung ulang <em>R<sub>ts</sub></em> jika <em>k</em> Al<sub>2</sub>O<sub>3</sub> turun menjadi 18 W/m·K [S-2].</p>
  <h4>Batas Cakupan</h4><p>Analisis distribusi suhu zona potong dibahas pada Buku 75 Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan pendingin untuk keramik (Bab 9) dan cBN/PCD (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan coolant air dingin berdebit kecil pada keramik Al₂O₃ dengan asumsi pendinginan selalu memperpanjang umur pahat.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 76 terhadap rumpun Teknologi Pemesinan dan CNC</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas cakupan buku agar fokus pada material pahat, struktur mikro, pelapisan, dan seleksi grade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan Buku 76 terhadap Buku 75 (parameter & Taylor) dan Buku 77 (HSM/trochoidal) [S-1].</p>
  <h4>Poin bahasan</h4><p>Fokus Buku 76: evolusi HSS → karbida → cermet → keramik → cBN → PCD, standar ISO 513, pelapisan CVD/PVD, metalurgi serbuk, brazed/clamped, dan seleksi grade.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 513 = standar klasifikasi material potong keras untuk pembuangan geram [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur baca: sifat dasar & evolusi (Bab 1–2) → ISO 513 (Bab 3) → HSS (Bab 4) → karbida & cermet (Bab 5–7) → pelapisan (Bab 8) → keramik (Bab 9–10) → cBN & PCD (Bab 11–12) → aplikasi, biaya, dan keberlanjutan (Bab 13–18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh batas: Saat membahas keuntungan cBN pada baja 60 HRC, buku ini membahas komposisi binder 40–65% vs 85–100% dan kode ISO BL/BH [S-3][S-4], sedangkan perhitungan rinci umur Taylor/Gilbert merujuk ke Buku 75. Latihan: Tentukan buku mana yang paling tepat untuk mempelajari rumus MRR frais (jawaban: Buku 75).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain lintasan CAM trochoidal atau diagram lobus kestabilan HSM (ranah Buku 77).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh 18 bab Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengulang derivasi persamaan Taylor dan rumus kekasaran teoritis secara penuh di dalam bab material pahat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Sejarah dan Evolusi Material Alat Potong</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri lompatan produktivitas pemesinan sepanjang lebih dari satu abad seiring penemuan setiap generasi material pahat.</p>
  <details>
  <summary><h3>A. Era baja karbon tinggi dan baja paduan awal (abad ke-19)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa baja perkakas biasa segera mencapai batas kecepatan potong rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan suhu pelunakan (~200–250 °C) pada baja perkakas karbon tinggi sebelum munculnya HSS [S-1].</p>
  <h4>Poin bahasan</h4><p>Struktur martensit temper yang melunak cepat akibat difusi karbon pada suhu rendah; kecepatan potong terbatas sekitar 5–10 m/min pada baja lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>T_temper = batas suhu temper baja karbon (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan v_c praktis baja karbon (≈ 10 m/min) dengan generasi sesudahnya untuk melihat rasio lompatan produktivitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan baja ringan menggunakan baja perkakas karbon (v_c = 10 m/min), membubut poros Ø50 mm sepanjang 200 mm (f = 0,2 mm/rev) butuh n = 64 rpm dan waktu potong t_m = 200/(0,2×64) ≈ 15,6 min — dibanding kurang dari 1 min pada karbida modern [S-1]. Latihan: Mengapa baja karbon masih relevan hanya untuk perkakas tangan non-produksi? (jawaban: biaya rendah dan mudah diasah untuk beban panas minimal).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konteks historis rekayasa manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding awal sebelum penemuan HSS di Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan baja perkakas karbon biasa dengan HSS dalam hal ketahanan panas pemotongan.</p>
  </details>
  <details>
  <summary><h3>B. Lahirnya High-Speed Steel (HSS) dan revolusi Taylor–White</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji terobosan metalurgi 1900-an yang melipatgandakan kecepatan potong pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan efek kekerasan sekunder (secondary hardening) paduan W–Mo–Cr–V pada HSS [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Penambahan tungsten, molibdenum, kromium, dan vanadium membentuk karbida stabil yang mempertahankan kekerasan hingga ~550–600 °C; lompatan v_c ke kisaran 25–40 m/min pada baja lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>HSS = High-Speed Steel; T-series (basis W) dan M-series (basis Mo).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kenaikan produktivitas: berpindah dari v_c = 10 m/min ke 30 m/min melipatgandakan laju potong 3× lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada awal abad ke-20, penggantian baja karbon ke HSS memangkas waktu pembubutan komponen serupa dari ~15 min menjadi ~5 min (hemat ~67% waktu potong) [S-1]. Latihan: Sebutkan dua unsur paduan utama yang membentuk seri M dan seri T pada HSS (jawaban: Molibdenum pada seri M dan Tungsten pada seri T).</p>
  <h4>Batas Cakupan</h4><p>Detail komposisi dan perlakuan panas modern HSS dikaji khusus pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sejarah F. W. Taylor (juga di Buku 75) ke perkembangan material.</p>
  <h4>Kesalahan umum</h4><p>Menganggap HSS sudah punah total, padahal tetap unggul pada tap, reamer, broach, dan pahat profil kompleks.</p>
  </details>
  <details>
  <summary><h3>C. Penemuan karbida semen (WC–Co) tahun 1920-an</h3></summary>
  <p><strong>Catatan:</strong> Memahami lompatan metalurgi serbuk yang memungkinkan pemotongan kontinu berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip material komposit serbuk WC keras dalam matriks logam kobalt ulet [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Sinterisasi fase cair WC–Co oleh industri lampu kawat tungsten (Krupp Widia); kenaikan kekerasan panas hingga ~800–900 °C; lompatan v_c ke 100–200 m/min.</p>
  <h4>Definisi &amp; notasi</h4><p>WC = tungsten karbida; Co = pengikat kobalt (% berat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati peran dua fase: WC menanggung kekerasan dan tahan aus, Co mengikat partikel dan memberi ketangguhan retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beralih dari HSS (30 m/min) ke karbida WC–Co awal (120 m/min) menaikkan kecepatan potong 4× lipat dan memaksa perancang mesin bubut meningkatkan daya motor serta kekakuan spindel [S-1]. Latihan: Unsur mana dalam karbida WC–Co yang berfungsi sebagai pengikat tangguh? (jawaban: Kobalt/Co).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme sinterisasi dan pengaruh ukuran butir WC dikaji rinci di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan evolusi karbida bersalut pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira WC–Co adalah paduan leleh tuang biasa, bukan produk metalurgi serbuk (powder metallurgy).</p>
  </details>
  <details>
  <summary><h3>D. Gelombang insert indexable, pelapisan CVD/PVD, dan keramik</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan besar pasca-1950 yang meniadakan kebutuhan pengasahan ulang insert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sinergi antara konsep insert yang dapat diindeks (indexable) dan teknologi pelapisan tipis [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Pengenalan insert sekali pakai yang dijepit mekanis; pelapisan CVD (TiC, TiN, Al₂O₃) akhir 1960-an lalu PVD tahun 1980-an; lahirnya keramik oksida dan Si₃N₄ untuk pemotongan sangat cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>CVD = Chemical Vapor Deposition; PVD = Physical Vapor Deposition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis lompatan: pelapisan setebal 2–15 µm mampu menggandakan umur pahat karbida tanpa mengorbankan ketangguhan substrat di bawahnya [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggabungan substrat karbida tangguh dengan lapisan Al₂O₃ tahan difusi memungkinkan pembubutan baja stabil melampaui 250–350 m/min tanpa perlu mengasah ulang insert [S-4]. Latihan: Sebutkan satu keuntungan operasional utama insert dijepit mekanis dibanding pahat brazed (jawaban: waktu ganti cepat tanpa pengasahan ulang dan konsistensi posisi ujung potong).</p>
  <h4>Batas Cakupan</h4><p>Detail proses vakum CVD dan PVD diuraikan lengkap pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kemunculan material superkeras sintetis pada Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mengasah ulang insert karbida bersalut sehingga lapisan tipis tahan aus di bidang rake/flank hilang.</p>
  </details>
  <details>
  <summary><h3>E. Era material superkeras sintetis (cBN dan PCD) dan masa kini</h3></summary>
  <p><strong>Catatan:</strong> Meninjau puncak piramida kekerasan pahat yang menggantikan sebagian operasi penggerindaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi tekanan/suhu ekstrem (HPHT) sintesis cBN/PCD serta peran pemesinan hijau [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Sintesis berlian polikristalin (PCD) untuk aluminium/CFRP dan boron nitrida kubik (cBN) untuk baja keras/besi tuang; pergeseran dari gerinda silindris ke hard turning kering.</p>
  <h4>Definisi &amp; notasi</h4><p>HPHT = High Pressure High Temperature; PCD = Polycrystalline Diamond; cBN = Cubic Boron Nitride.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan setiap generasi material dengan lompatan kurva v_c: HSS (~30) → karbida (~200) → bersalut (~300+) → keramik/cBN/PCD (~500–1.500 m/min sesuai material) [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hard turning poros gigi 60 HRC memakai cBN menggantikan gerinda silindris pada banyak aplikasi karena waktu siklus lebih cepat dan bebas lumpur pendingin gerinda [S-4]. Latihan: Sebutkan pasangan material benda kerja utama untuk PCD dan cBN (jawaban: PCD untuk non-ferro/abrasif seperti Al-Si dan komposit; cBN untuk ferro keras seperti baja lebih dari 45 HRC dan besi tuang).</p>
  <h4>Batas Cakupan</h4><p>Rincian struktur pengikat cBN/PCD dibahas khusus pada Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Menutup bab sejarah dan membawa pembaca ke standar kode industri ISO 513 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aplikasi PCD dan cBN sehingga memakai PCD untuk membubut baja keras.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Klasifikasi Standar ISO 513 dan Kode Warna (P/M/K/N/S/H)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bahasa internasional yang dipakai seluruh pabrikan alat potong untuk mengelompokkan benda kerja dan grade insert.</p>
  <details>
  <summary><h3>A. Enam kelompok aplikasi ISO 513 dan kode warnanya</h3></summary>
  <p><strong>Catatan:</strong> Membaca pita warna kemasan insert lintas merek tanpa bingung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keenam kelompok ISO 513 (P, M, K, N, S, H), warna resminya, dan contoh materialnya [S-3][S-5][S-6].</p>
  <h4>Poin bahasan</h4><p>P (biru) baja; M (kuning) baja tahan karat; K (merah) besi tuang; N (hijau) non-ferro/aluminium/plastik; S (cokelat) superalloy & titanium; H (abu-abu) material keras lebih dari 45 HRC [S-3][S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 513:2012(E) = standar internasional klasifikasi dan aplikasi material potong keras [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur identifikasi wajib: kenali material benda kerja → petakan ke huruf & warna ISO → identifikasi modus keausan dominan → pilih sub-grade angka (01–50) [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang AISI 316L masuk kelompok M (kuning) karena sifat austenitik dan pengerasan kerjanya; blok besi tuang GG25 masuk K (merah) karena serpihan grafit abrasif [S-5][S-6]. Latihan: Tentukan huruf dan warna ISO untuk Inconel 718 dan aluminium 6061 (jawaban: Inconel = S cokelat; Al 6061 = N hijau).</p>
  <h4>Batas Cakupan</h4><p>ISO 513 sengaja tidak menetapkan nilai kecepatan potong wajib maupun kesetaraan mutlak antar-merek [S-6].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat membaca kode huruf material pahat di Subbab 3.B dan Bab 5–12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap warna pita biru/kuning/merah hanya konvensi pemasaran satu merek tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Arti skala angka 01–50: ketahanan aus vs ketangguhan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan trade-off yang tersembunyi di balik kode P10, P25, atau M40.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah pergeseran sifat ketika angka ISO 513 naik dari 01 ke 40/50 [S-3].</p>
  <h4>Poin bahasan</h4><p>Angka kecil (01, 05, 10) = lebih keras, tahan aus tinggi, cocok kecepatan tinggi dan kondisi stabil finishing. Angka besar (30, 40, 50) = lebih tangguh, tahan benturan, cocok pengasaran berat atau potongan terputus [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>P01–P50, M01–M40, K01–K40, N01–N30, S01–S30, H01–H30 [S-3][S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah geser angka: bila insert patah/chipping → naikkan angka (mis. P15 → P30); bila insert cepat aus flank/kawah tanpa rompal → turunkan angka (mis. P30 → P15) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembubutan kontinu stabil baja 1045, grade P10–P15 memberi umur aus panjang. Namun pada pembubutan poros beralur pasak (terputus), beralihlah ke P30–P40 agar tepi potong tidak patah oleh benturan [S-3][S-5]. Latihan: Mana yang lebih tangguh antara K10 dan K30? (jawaban: K30).</p>
  <h4>Batas Cakupan</h4><p>Dua pabrikan berbeda dengan label 'P25' dapat memiliki komposisi pelapis dan ketebalan berbeda [S-6].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode ISO dengan diagram pilihan grade praktis pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih P05 untuk pengasaran terputus berat karena berasumsi angka lebih kecil selalu berarti 'kualitas lebih tinggi'.</p>
  </details>
  <details>
  <summary><h3>C. Kode identifikasi material potong keras ISO 513: HW, HC, CA, CN, BL, BH, DP</h3></summary>
  <p><strong>Catatan:</strong> Membaca nomenklatur resmi bahan dasar insert di lembar teknis standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali awalan dua huruf ISO 513:2012 untuk karbida, cermet, keramik, cBN, dan PCD [S-3].</p>
  <h4>Poin bahasan</h4><p>Karbida: HW (WC tidak bersalut ≥1 µm), HF (WC submikron kurang dari 1 µm), HT (cermet TiC/TiN), HC (karbida bersalut). Keramik: CA (Al₂O₃), CR (Al₂O₃ reinforced), CM (mixed), CN (Si₃N₄), CC (bersalut). Superkeras: BL (low cBN), BH (high cBN), BC (cBN bersalut), DP (PCD) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh penulisan standar: HC–P15 (karbida bersalut untuk baja stabil), CN–K10 (keramik Si₃N₄ untuk besi tuang) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan datasheet: uraikan kode depan (material dasar & pelapisan) terpisah dari kode belakang (grup aplikasi benda kerja).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert berkode BL–H10 adalah cBN kandungan rendah (low-content cBN dengan pengikat keramik) yang dirancang untuk finishing baja keras grup H10 (stabil, kecepatan tinggi) [S-3][S-4]. Latihan: Terjemahkan kode HF–N10 dan CC–K10 menurut ISO 513:2012 (jawaban: HF–N10 = karbida WC berbutir halus tidak bersalut untuk non-ferro; CC–K10 = keramik bersalut untuk besi tuang).</p>
  <h4>Batas Cakupan</h4><p>Edisi ISO 513:2012 menggantikan ISO 513:2004 [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi kamus standar untuk seluruh bab material pahat dari Bab 5 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan kode ISO 513 (material pahat) dengan kode ISO 1832 (bentuk/dimensi insert seperti CNMG120408).</p>
  </details>
  <details>
  <summary><h3>D. Sub-grup benda kerja indikatif dan modus keausan dominan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kode ISO P/M/K/N/S/H dengan mekanisme kerusakan yang harus dilawan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan modus keausan dominan dan kekerasan indikatif pada tiap kelompok ISO 513 [S-5][S-6].</p>
  <h4>Poin bahasan</h4><p>Pemetaan modus keausan dominan dan rentang kekerasan indikatif tiap kelompok ISO 513: P (baja, ~125–330 HB: kawah difusi &amp; deformasi plastis), M (baja tahan karat, ~150–330 HB: pengerasan kerja &amp; takik/notch), K (besi cor, ~120–320 HB: abrasi sisi), N (aluminium, ~30–150 HB: adhesi/BUE), S (superalloy/titanium: panas lokal &amp; takik), dan H (baja keras, 45–65 HRC: abrasi/retak tepi) [S-1][S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Machinability relatif (baja 1112 = 100%): N ~300–500%, P(1045) ~55–65%, K(GG25) ~50–80%, M(304) ~40–45%, H(50 HRC) ~20–30%, S(Inconel/Ti) ~10–20% [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta modus keausan untuk menetapkan syarat grade: P butuh tahan difusi kawah; M butuh ketajaman; K butuh tahan abrasi flank; N butuh permukaan licin anti-adhesi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat membubut baja karbon AISI 1045 (~200 HB, kelompok P), keausan kawah difusi menjadi pemicu ganti insert utama, sedangkan besi cor kelabu (~220 HB, kelompok K) didominasi abrasi flank; sebagai pelengkap pembanding umum, indeks machinability baja AISI 1020 (~65–72%) lebih tinggi dari baja tahan karat 304 (~40–45%) relatif terhadap AISI B1112 (100%) [S-1][S-2][S-3]. Latihan: sebutkan modus keausan utama dan perkiraan rentang kekerasan untuk kelompok ISO M dan ISO N.</p>
  <h4>Batas Cakupan</h4><p>Nilai machinability bersifat relatif indikatif untuk perbandingan cepat, bukan konstanta desain presisi [S-6].</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke pembahasan lintas merek di Subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai grade keramik oksida tahan kawah untuk mengatasi adhesi/BUE pada aluminium lunak ISO N.</p>
  </details>
  <details>
  <summary><h3>E. Kesetaraan grade antar-merek dan jebakan substitusi</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas aman saat mengganti pemasok insert di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi risiko menganggap dua grade dari merek berbeda dengan label P20 sebagai identik [S-6].</p>
  <h4>Poin bahasan</h4><p>ISO 513 bukan tabel kesetaraan kimia; perbedaan ukuran butir WC, persentase Co, struktur lapisan CVD/PVD, serta teknologi edge honing membedakan kinerja nyata di mesin [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-reference chart = tabel panduan awal padanan merek (bukan jaminan identik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol substitusi aman: cek posisi relatif di grafik pabrikan → periksa jenis lapisan (CVD vs PVD) & geometri chipbreaker → lakukan uji coba terbatas sebelum mengganti stok massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan Vendor A (insert CVD berlapis Al<sub>2</sub>O<sub>3</sub> tebal 12 µm untuk pembubutan baja AISI 4140 kontinu pada <em>v<sub>c</sub></em> = 240 m/menit, umur tepi 28 menit) terhadap Vendor B (insert PVD berlapis TiAlN tipis 3 µm untuk frais terputus pada <em>v<sub>c</sub></em> = 180 m/menit, umur tepi 35 menit) [S-2][S-4]. Latihan: pilih kandidat yang paling tepat untuk alur terputus berkecepatan sedang dan jelaskan mengapa tebal lapisan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyebutkan nomor grade komersial proprietary satu merek untuk menjaga netralitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan pembelian cerdas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pemasok insert hanya berdasarkan kolom 'padanan P20' pada brosur tanpa uji coba fisik.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan sistem penunjukan insert gabungan (ISO 1832 + ISO 513)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kode bentuk geometris dari kode bahan potong pada kotak insert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca spesifikasi lengkap satu kotak insert yang menggabungkan geometri (ISO 1832) dan material (ISO 513) [S-3].</p>
  <h4>Poin bahasan</h4><p>Peran ISO 1832 (mis. CNMG 120408: bentuk, clearance, toleransi, tipe, ukuran, tebal, radius) yang selalu dipasang bersama pilihan grade ISO 513 (mis. HC–P15) agar pahat lengkap [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>CNMG = kode geometri ISO 1832; HC–P15 = kode material/aplikasi ISO 513 [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan baca kotak insert: (1) periksa pita warna & kelas ISO 513; (2) periksa kode geometri ISO 1832 (terutama radius hidung dan chipbreaker); (3) periksa jumlah sisi aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kotak berlabel 'CNMG 120408 — P15/K20' berarti insert rombik 80° negatif berlubang (r_ε = 0,8 mm) yang cocok untuk finishing-medium baja stabil (P15) serta besi tuang medium (K20) [S-3]. Latihan: Pada kode gabungan 'SNMG 120408 — M25', bagian mana yang merujuk pada material dan aplikasi benda kerja? (jawaban: M25).</p>
  <h4>Batas Cakupan</h4><p>Rincian lengkap setiap huruf ISO 1832 hanya diringkas sebagai konteks pendukung ISO 513.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka bahasan mendalam keluarga pertama: HSS (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memesan insert hanya dengan kode 'CNMG 120408' tanpa mencantumkan kelompok ISO/grade yang dibutuhkan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Baja Kecepatan Tinggi (HSS) dan Metalurgi Serbuk PM-HSS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur mikro, kelas T dan M, keunggulan HSS kobalt, serta lompatan ketangguhan PM-HSS untuk perkakas presisi.</p>
  <details>
  <summary><h3>A. Komposisi dasar seri Tungsten (T) dan Molibdenum (M)</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran masing-masing unsur paduan terhadap kekerasan dan stabilitas karbida HSS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan komposisi, biaya, dan penerapan umum kelas T1 dan M2/M35/M42 [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Seri T (12–18% W, 4% Cr, 1–5% V) vs Seri M (5–10% Mo, 1,5–6% W, 4% Cr, 1–3% V). Seri M mendominasi lebih dari 90% pasar modern karena lebih hemat dan ketangguhan lebih baik. Penambahan kobalt (5% pada M35, 8% pada M42) menaikkan hot hardness.</p>
  <h4>Definisi &amp; notasi</h4><p>M2 = HSS serbaguna; M35 = +5% Co; M42 = +8% Co (67–70 HRC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih grade berdasar aplikasi: M2 untuk bor/end mill umum baja lunak; M35/M42 untuk baja tahan karat, baja paduan lebih keras, atau suhu potong lebih tinggi [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mata bor M42 (8% Co) mencapai kekerasan ~68–70 HRC dibanding M2 (~64–65 HRC) sehingga bertahan lebih baik saat mengebor baja tahan karat 304 tanpa melunak cepat [S-2]. Latihan: Unsur apa yang membedakan M42 dari M2 dan apa fungsinya? (jawaban: penambahan kobalt ~8% untuk menaikkan kekerasan panas).</p>
  <h4>Batas Cakupan</h4><p>Standar perlakuan panas khusus oven garam atau vakum dibahas ringkas di Subbab 4.C.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan HSS konvensional vs PM-HSS di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bor berwarna hitam atau emas pasti terbuat dari HSS kobalt M42 padahal bisa saja M2 berlapis oksida/TiN.</p>
  </details>
  <details>
  <summary><h3>B. HSS konvensional vs Powder Metallurgy HSS (PM-HSS)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana atomisasi serbuk menghilangkan segregasi karbida besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan distribusi karbida halus seragam pada PM-HSS dibanding HSS tuang konvensional [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Pada HSS konvensional, karbida dingin lambat membentuk jaringan kasar (segregasi) yang rapuh. PM-HSS dibuat dengan atomisasi gas cepat lalu Hot Isostatic Pressing (HIP), menghasilkan karbida halus merata, ketangguhan lebih tinggi, dan kemampuan digerinda lebih tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>PM-HSS = Powder Metallurgy High-Speed Steel; HIP = Hot Isostatic Pressing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keuntungan praktis PM-HSS: mampu menampung kadar vanadium (V) dan kobalt (Co) jauh lebih tinggi tanpa menjadi terlalu getas untuk digiling atau dipakai pada gigi hob/broach.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pahat hob roda gigi dan tap berpresisi tinggi berbahan PM-HSS dapat menerima 20–40% tambahan ketahanan aus tepi potong dibanding HSS biasa berkat distribusi karbida VC halus yang tidak mudah rontok [S-2]. Latihan: Mengapa HSS tuang konvensional tidak sanggup menampung kadar vanadium sangat tinggi? (jawaban: terbentuk karbida kasar berkelompok yang membuat baja getas dan sulit diasah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail reaktor atomisasi gas.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep metalurgi serbuk yang akan memuncak pada karbida WC–Co di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan performa ketangguhan HSS kobalt tuang M42 dengan PM-HSS pada pemotongan bergetar.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip perlakuan panas dan kekerasan sekunder HSS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa HSS justru mengeras kembali pada suhu temper 550–560 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tahapan pemanasan awal, austenitisasi tinggi (~1.220 °C), quenching, dan temper ganda/tiga kali [S-2].</p>
  <h4>Poin bahasan</h4><p>Kebutuhan suhu tinggi mendekati titik leleh untuk melarutkan karbida paduan; transformasi austenit sisa selama temper ganda/tiga kali pada 550–560 °C untuk mencapai puncak kekerasan sekunder ~64–66 HRC (M2).</p>
  <h4>Definisi &amp; notasi</h4><p>Secondary hardening = presipitasi karbida paduan halus saat temper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kontrol mutu perlakuan panas: preheat bertahap → austenit singkat → quench oli/garam → minimal 2× siklus temper penuh agar austenit sisa hilang [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pahat M2 yang di-temper hanya satu kali masih menyisakan austenit sisa rapuh yang dapat berubah ukuran di kemudian hari atau retak saat pengasahan; temper ganda/tiga kali menstabilkan struktur pada 65 HRC [S-2]. Latihan: Pada kisaran suhu berapa puncak kekerasan sekunder HSS umumnya terjadi? (jawaban: sekitar 550–560 °C).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi tungku vakum industri.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa batas aman pemotongan HSS selalu berada di bawah suhu temper ~550–600 °C.</p>
  <h4>Kesalahan umum</h4><p>Mengasah HSS kering terlalu panas hingga ujung membiru (lebih dari 600 °C) sehingga kehilangan kekerasan hasil temper.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi tak tergantikan HSS pada era karbida</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan HSS justru pilihan teknis dan ekonomis paling cerdas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat kategori perkakas di mana HSS/PM-HSS mengalahkan karbida solid [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Tap dan dies ulir, broach profil kompleks, gear hob, serta perkakas berdiameter sangat panjang/fleksibel di mesin tua kurang kaku. Keunggulan: ketangguhan lentur tinggi, mudah dibentuk profil tajam, dan biaya per buah rendah untuk batch kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Broaching = pemotongan profil dalam satu tarikan; Hobbing = pemotongan gigi roda gigi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: apakah mesin kurang kaku/kecepatan rendah/profil sangat rumit/batch kurang dari 10 pcs? Pilih HSS atau PM-HSS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuat alur pasak dalam (keyway) pada baja karbon untuk 5 buah puli jauh lebih murah memakai broach HSS daripada memesan broach karbida solid yang mudah patah akibat sedikit ketidaksejajaran [S-2]. Latihan: Mengapa mata bor kecil yang dipegang bor tangan (hand drill) wajib memakai HSS bukan karbida? (jawaban: getaran dan lendutan tangan langsung mematahkan karbida yang getas).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kecepatan potong HSS dirujuk ke Buku 75.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan menuju keluarga material paling dominan di CNC modern: karbida semen (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengganti semua mata bor atau end mill HSS di bengkel kecil dengan karbida solid padahal spindel hanya sanggup 2.000 rpm dan longgar.</p>
  </details>
  <details>
  <summary><h3>E. Pelapisan PVD dan oksidasi uap pada perkakas HSS</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan umur HSS dengan lapisan tipis suhu rendah agar temper tidak rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa HSS hanya boleh dilapisi PVD (kurang dari 500 °C), bukan CVD (~1.000 °C) [S-2].</p>
  <h4>Poin bahasan</h4><p>Suhu deposisi CVD (~900–1.050 °C) akan merusak/melunakkan struktur temper HSS (~550 °C). Proses PVD (TiN, TiCN, TiAlN) berjalan di 200–500 °C sehingga kekerasan inti HSS tetap utuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Steam oxide (black oxide) = lapisan tipis Fe₃O₄ pencegah adhesi geram pada bor HSS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi peningkatan: pelapisan TiN emas (kekerasan ~2.300 HV, tebal 2–4 µm) mengurangi gesekan dan kerap memperpanjang umur bor/tap HSS 2–3× lipat dibanding uncoated.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mata bor HSS M2 dilapisi TiN (PVD pada 450 °C) mempertahankan kekerasan inti 64 HRC sementara permukaan tepi mendapat kekerasan 2.300 HV untuk melawan abrasi [S-2]. Latihan: Mengapa proses CVD suhu tinggi tidak cocok untuk HSS? (jawaban: melampaui suhu temper 550 °C sehingga inti HSS kehilangan kekerasannya).</p>
  <h4>Batas Cakupan</h4><p>Teori lengkap kimia PVD/CVD dikaji menyeluruh di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas struktur dan manufaktur karbida WC–Co di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengirim perkakas HSS ke fasilitas pelapisan CVD tanpa memperhatikan kompatibilitas suhu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Karbida Semen (WC–Co) Tidak Bersalut: Struktur dan Sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tulang punggung industri pemesinan modern: peran butir WC, pengikat Co, dan sinterisasi fase cair.</p>
  <details>
  <summary><h3>A. Arsitektur dua fase WC–Co dan peran kobalt</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kombinasi keramik keras dan logam ulet melahirkan material revolusioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan persentase kobalt (% Co) terhadap kekerasan, ketangguhan, dan ketahanan deformasi plastis [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Butir Tungsten Karbida (WC) menyumbang kekerasan dan tahan aus; logam kobalt (Co) mengisi celah antar butir (tipikal 6–12% berat) sebagai pengikat tangguh. Menaikkan Co meningkatkan ketangguhan tetapi menurunkan kekerasan dan tahan aus [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>wt.% Co = persen berat kobalt; WC = tungsten karbida (α-WC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan tren: grade keras (K01/P01) umumnya 5–6% Co; grade serbaguna 6–9% Co; grade sangat tangguh (P40/K30/bor bentur) 10–12% Co [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Substrat karbida 6% Co memiliki kekerasan lebih tinggi dibanding 10% Co untuk ukuran butir sama, sehingga cocok untuk pemotongan kontinu besi tuang; namun 10% Co jauh lebih tahan benturan pada end mill [S-2]. Latihan: Jika sebuah insert karbida mengalami chipping akibat benturan, apakah kandungan Co perlu dinaikkan atau diturunkan? (jawaban: dinaikkan).</p>
  <h4>Batas Cakupan</h4><p>Karbida paduan kubik (TiC/TaC/NbC) untuk baja dibahas khusus di Subbab 5.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan substrat sebelum pelapisan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira peningkatan persentase Co membuat karbida lebih keras.</p>
  </details>
  <details>
  <summary><h3>B. Ukuran butir WC: kasar, sedang, halus, hingga submikron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terobosan butir ultra-halus yang menaikkan kekerasan sekaligus ketangguhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kode ISO 513 HW (≥1 µm) dan HF (kurang dari 1 µm) beserta dampaknya pada kekuatan tepi potong [S-2][S-3].</p>
  <h4>Poin bahasan</h4><p>Ukuran butir: kasar (3–6 µm), sedang (1–3 µm), halus/submikron (0,5–0,8 µm), ultra-halus (0,2–0,5 µm). Hukum Hall-Petch: memperkecil butir WC pada % Co tetap secara simultan meningkatkan kekerasan dan ketahanan retak [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>d_WC = ukuran butir rata-rata WC (µm); HF = submikron/fine grain [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Penerapan praktis: karbida HF (submikron/ultra-halus) wajib dipakai untuk end mill solid bertepi tajam, bor mikro, serta pemesinan aluminium (N) dan titanium (S) yang membutuhkan tepi tajam tanpa rompal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill solid karbida berbutir 0,5 µm mampu menjaga ketajaman sudut tajam saat memotong aluminium dan Ti-6Al-4V tanpa mengalami micro-chipping dini seperti butir kasar 3 µm [S-2][S-3]. Latihan: Apa kode awal ISO 513 untuk karbida WC tidak bersalut berbutir kurang dari 1 µm? (jawaban: HF).</p>
  <h4>Batas Cakupan</h4><p>Pengendalian inhibitor pertumbuhan butir (VC, Cr₃C₂) selama sinterisasi dibahas ringkas pada Subbab 5.D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan mikrostruktur serbuk ke performa nyata end mill solid.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan spesifikasi ukuran butir WC dan mengasumsikan semua karbida 10% Co memiliki ketajaman tepi yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Penambahan karbida kubik (TiC, TaC, NbC) untuk memotong baja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa WC–Co murni cepat mengalami kawah saat memotong baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi TiC, TaC, dan NbC dalam menekan keausan kawah (difusi) pada pembubutan baja grup P [S-2].</p>
  <h4>Poin bahasan</h4><p>WC murni memiliki kelarutan tinggi dalam baja panas sehingga cepat larut (crater wear). Menambahkan TiC (tahan difusi kawah), TaC (meningkatkan tahan deformasi plastis/kekuatan panas), dan NbC menghasilkan grade kelas P klasik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>γ-phase = larutan padat karbida kubik (Ti,Ta,Nb,W)C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembeda cepat: grade WC–Co murni (straight grade) → untuk K, N, S. Grade campuran WC–TiC–TaC–Co → klasik untuk P (sebelum dominasi karbida bersalut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan baja karbon pada kecepatan tinggi dengan insert WC–Co murni langsung memicu kawah dalam di bidang rake; penambahan 10–15% TiC membentuk lapisan pelindung kimia yang menekan difusi karbon ke geram baja [S-2]. Latihan: Unsur karbida apa yang terutama ditambahkan untuk menahan keausan kawah difusi pada baja? (jawaban: Titanium karbida / TiC).</p>
  <h4>Batas Cakupan</h4><p>Pada insert modern, lapisan CVD Al₂O₃/TiCN sebagian besar telah mengambil alih fungsi penghalang difusi ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman substrat gradien di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert WC–TiC–TaC untuk memotong besi tuang atau titanium yang tidak membutuhkannya dan justru menurunkan ketangguhan.</p>
  </details>
  <details>
  <summary><h3>D. Tahapan manufaktur metalurgi serbuk dan penyusutan sinterisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengintip bagaimana serbuk halus berubah menjadi insert padat berpresisi mikron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan proses penggilingan serbuk, pengepresan hijau (green compact), sinterisasi fase cair (~1.400–1.500 °C), dan finishing/honing [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>Mixing WC + Co + lilin parafin (ball milling); pressing menjadi bentuk hijau rapuh; sintering vakum/HIP di mana Co meleleh membasahi WC; penyusutan linier drastis (~18–20%) yang harus dikompensasi cetakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Green body = benda hasil pres sebelum sinter; S_lin = persentase penyusutan linier (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompensasi cetakan sederhana: D_cetakan ≈ D_akhir / (1 − S_lin). Untuk penyusutan linier 18%, dimensi cetakan sekitar 22% lebih besar dari ukuran insert jadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert persegi dengan sisi akhir yang diinginkan 12,70 mm dan penyusutan linier 18% (S_lin = 0,18) harus dicetak pada ukuran hijau ≈ 12,70 / (1 − 0,18) = 15,49 mm [S-1]. Latihan: Hitung perkiraan ukuran cetakan bila sisi akhir 16,0 mm dan S_lin = 0,20 (jawaban: 20,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali atmosfer vakum oven sinter atau proses penggerindaan tepi otomatis.</p>
  <h4>Keterkaitan</h4><p>Membawa pembaca ke dunia karbida bersalut (HC) pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penyusutan sinterisasi dan mengira insert langsung ditekan pada ukuran akhir.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi karbida tidak bersalut (HW/HF) di bengkel modern</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan karbida polos justru lebih unggul daripada karbida berlapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tiga ceruk aplikasi di mana insert/end mill karbida tidak bersalut masih menjadi pilihan utama [S-4].</p>
  <h4>Poin bahasan</h4><p>Pemesinan superalloy HRSA/titanium (butuh tepi sangat tajam tanpa risiko penumpukan ketebalan lapisan), pembubutan baja keras kecepatan rendah, dan pemesinan aluminium lunak (mencegah adhesi pada lapisan berbasis Ti) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>HW/HF = karbida tidak bersalut ISO 513 [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangan biaya dan ketajaman: lapisan tipis CVD membulatkan tepi potong alami; untuk material lengket atau tipis yang peka gaya dorong, HF polos dipoles kerap lebih baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan finishing paduan titanium dengan insert HF tajam (tidak bersalut, dipoles) menjaga gaya potong rendah dan mencegah pengelasan geram serta pengelupasan lapisan seperti yang kadang terjadi pada insert CVD tebal [S-4]. Latihan: Sebutkan satu kelompok material ISO yang sering memakai karbida tidak bersalut tajam (jawaban: ISO N — aluminium lunak, atau ISO S — titanium).</p>
  <h4>Batas Cakupan</h4><p>Performa karbida bersalut dibandingkan penuh pada Bab 6 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menjadi landasan memahami rekayasa substrat bergradien di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Berasumsi karbida bersalut selalu 100% mengalahkan karbida tidak bersalut pada semua material.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Karbida Semen Bersalut (HC) dan Rekayasa Substrat Gradien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa lebih dari 80% insert CNC modern berupa karbida bersalut dengan lapisan gradien kaya kobalt.</p>
  <details>
  <summary><h3>A. Konsep substrat fungsional bergradien (Co-enriched surface zone)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan permukaan tahan retak dengan inti tahan deformasi plastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur gradien zona permukaan kaya kobalt (~15–30 µm) pada insert karbida grup P [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Lapisan luar substrat diperkaya Co (lebih tangguh) untuk menghentikan perambatan retak dari lapisan CVD menuju inti, sementara bagian inti tetap rendah Co dan kaya karbida kubik agar kaku menahan deformasi plastis suhu tinggi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Co-enriched zone = zona permukaan kaya kobalt (tebal 15–30 µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Efek sinergi tiga lapis: lapisan keras luar (CVD tahan aus) + zona gradien permukaan (penahan retak) + inti kaku (penahan deformasi plastis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat retak mikro termal muncul pada lapisan CVD Al₂O₃, retak tersebut tertahan dan kehilangan energi di zona kaya kobalt setebal ~20 µm sehingga insert tidak langsung patah belah [S-4]. Latihan: Mengapa zona kaya kobalt hanya diletakkan di permukaan tipis, bukan seluruh isi insert? (jawaban: jika seluruh isi tinggi Co, kekerasan inti turun dan ujung mudah mengalami deformasi plastis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika difusi nitrogen tungku sinter.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metalurgi substrat Bab 5 dengan teknologi pelapisan tipis Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasah ulang permukaan atas insert gradien sehingga lapisan CVD dan zona kaya kobalt terbuang.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik insert HC untuk baja (P), stainless (M), dan besi tuang (K)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan arsitektur substrat–pelapis terhadap modus keausan tiap grup ISO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rancangan khas grade HC untuk grup P, M, dan K [S-4][S-5].</p>
  <h4>Poin bahasan</h4><p>HC–P: substrat gradien + CVD tebal (TiCN + Al₂O₃) tahan kawah. HC–M: substrat lebih tangguh + PVD tajam/CVD sedang tahan takik dan adhesi. HC–K: substrat keras tahan abrasi + CVD Al₂O₃ tebal kering.</p>
  <h4>Definisi &amp; notasi</h4><p>TiCN = titanium karbonitrida; Al₂O₃ = aluminium oksida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit gradien substrat dan pemilihan ketebalan zona diperkaya kobalt: (1) identifikasi jenis operasi (pembubutan kontinu vs pemotongan terputus/frais); (2) verifikasi keberadaan lapisan permukaan kaya Co (umumnya 15–30 µm bebas fasa gamma) pada lembar data teknis grade [S-4]; (3) cocokkan kekerasan tepi potong terhadap ketangguhan inti untuk mencegah retak menjalar; (4) validasi lewat uji potong singkat 5 menit sambil memeriksa tanda chipping tepi [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert HC–K10 untuk besi tuang memakai lapisan Al₂O₃ tebal di atas substrat rendah Co tanpa gradien lunak untuk melawan abrasi grafit kering pada suhu tinggi [S-4]. Latihan: Mengapa insert HC–M untuk baja tahan karat lebih sering memakai pelapis PVD dibanding HC–P? (jawaban: PVD menjaga tepi potong lebih tajam untuk menekan work hardening dan adhesi).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan parameter spesifik per grup dirujuk ke Buku 75 Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembaca memilih kombinasi substrat-pelapis di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert HC–K (sangat keras tapi kurang gradien tangguh) untuk frais terputus baja paduan.</p>
  </details>
  <details>
  <summary><h3>C. Ketebalan lapisan CVD vs PVD dan efeknya pada ketajaman tepi</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan praktis di balik perbedaan angka mikron lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan ketebalan lapisan CVD (6–20 µm) versus PVD (1–5 µm) berdasarkan tuntutan ketajaman radius tepi potong (<em>r<sub>n</sub></em>) dan batas keausan kawah [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Rentang ketebalan lapisan CVD tebal vs PVD tipis; efek ketebalan lapisan terhadap pembulatan tepi potong efektif (<em>r<sub>n</sub></em>); pemilihan ketebalan untuk finishing tajam vs roughing berat; merujuk ke Bab 8.A–8.B untuk mekanisme tegangan sisa tarik/tekan [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_coat = ketebalan lapisan (µm); r_n = radius pengasahan tepi mikro (µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: butuh umur aus maksimal pada pembubutan kontinu baja/besi tuang → CVD (8–18 µm). Butuh tepi tajam & tahan kejut pada frais/stainless/superalloy → PVD (2–4 µm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insert finishing baja lunak dengan tuntutan ketajaman tinggi (<em>r<sub>n</sub></em> ≤ 15 µm) memakai PVD tipis 2–3 µm agar radius tepi tidak membesar, sedangkan roughing baja karbon memilih CVD tebal 12–16 µm untuk ketahanan kawah [S-4]. Latihan: tentukan ketebalan lapisan paling sesuai jika target ketebalan geram minimum <em>h<sub>ex</sub></em> = 0,03 mm.</p>
  <h4>Batas Cakupan</h4><p>Rincian reaktor deposisi dibahas tuntas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6.B; mekanisme deposisi dan tegangan sisa CVD/PVD dibahas khusus pada Bab 8.A–8.B.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan lapisan makin tebal selalu makin baik untuk semua operasi termasuk frais halus.</p>
  </details>
  <details>
  <summary><h3>D. Preparasi tepi potong (edge honing / T-land) sebelum pelapisan</h3></summary>
  <p><strong>Catatan:</strong> Mengamati detail mikroskopis yang menentukan umur insert sebelum dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi ER (rounded/honed), chamfer (T-land), dan tepi tajam (F-edge) terhadap ketahanan chipping [S-2].</p>
  <h4>Poin bahasan</h4><p>Tepi tajam alami mudah rompal pada karbida; pengasahan sikat/blasting (ER = 0,02–0,06 mm) menyebarkan tegangan kontak; T-land negatif menguatkan tepi untuk baja keras atau pengasaran terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>ER = edge rounding (µm); T-land = chamfer negatif (mis. 0,10 mm × 20°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan tepi: tajam/ER kecil (10–25 µm) → aluminium, finishing stainless; ER sedang (30–50 µm) → baja P umum; ER besar/T-land → pengasaran berat & besi tuang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert frais baja berat dengan T-land 0,15 mm × 15° mampu menahan beban kejut masuk benda kerja tanpa rompal, sementara tepi tajam tanpa T-land patah pada 10 pukulan pertama [S-2]. Latihan: Mengapa ujung insert yang terlalu tajam justru berumur lebih pendek saat mengasari baja tempa berkerak? (jawaban: konsentrasi tegangan mekanis tinggi memicu micro-chipping segera).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan mesin brushing abrasif pabrik insert.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri mikro ke ketahanan benturan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan insert tajam untuk finishing aluminium (tanpa honing) guna mengasari baja karbon.</p>
  </details>
  <details>
  <summary><h3>E. Mendeteksi kegagalan adhesi lapisan (delaminasi/spalling)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kapan masalah ada pada ikatan lapisan, bukan sekadar keausan normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan delaminasi lapisan dari keausan abrasi merata melalui inspeksi visual 10–20× [S-2].</p>
  <h4>Poin bahasan</h4><p>Tanda spalling: serpihan lapisan terkelupas tajam memperlihatkan warna substrat WC abu-abu kusam secara mendadak; penyebab umum: thermal shock ekstrem, getaran hebat, atau adhesi BUE.</p>
  <h4>Definisi &amp; notasi</h4><p>Spalling = pengelupasan serpihan lapisan keras dari substrat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis cepat: bila lapisan atas terkelupas lebar saat VB masih kecil → cek aliran coolant (thermal shock), cek chatter, atau pertimbangkan lapisan PVD yang memiliki tegangan tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan emas TiN di atas CVD terkelupas seperti kulit cat di sekitar hidung setelah 3 menit membubut baja lunak pada kecepatan rendah. Penyebab: siklus tumbuh-lepas BUE mencabut lapisan dari substrat [S-2]. Latihan: Tindakan parameter apa yang pertama kali dicoba saat spalling dipicu BUE? (jawaban: naikkan kecepatan potong melewati zona BUE).</p>
  <h4>Batas Cakupan</h4><p>Pengujian scratch adhesion test di laboratorium berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum mendalami saudara dekat karbida: Cermet (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan mutu seluruh batch insert ketika spalling sebenarnya dipicu semprotan coolant putus-putus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Cermet (Basis TiC/TiCN): Spesialis Finishing Mengilap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas material komposit keramik–logam berbasis titanium karbonitrida yang unggul melawan BUE dan menghasilkan permukaan cermin.</p>
  <details>
  <summary><h3>A. Komposisi cermet modern: Ti(C,N) dalam pengikat Ni–Co</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur kimia cermet (kode ISO HT) dari karbida WC–Co.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan ikatan kimia rendah antara Ti(C,N) dan baja dibanding WC [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Cermet = CERamic + METal. Awalnya TiC + Ni, kini berkembang menjadi inti-kulit (core-rim) Ti(C,N) dengan pengikat Ni–Co dan paduan Mo₂C/WC/TaC. Afinitas kimia sangat rendah terhadap besi menekan BUE dan difusi kawah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>HT = kode ISO 513 untuk karbida berbasis TiC/TiN (cermet) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola keausan khas cermet: aus secara halus mempertahankan ketajaman (self-sharpening wear pattern), menjaga gaya potong tetap rendah sepanjang umur pakai [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada finishing baja karbon rendah yang lengket dan rawan BUE, cermet HT–P10 mempertahankan dimensi presisi dan kilap permukaan jauh lebih lama dibanding karbida polos [S-4]. Latihan: Apa kepanjangan dari istilah cermet dan unsur pengikat utamanya? (jawaban: ceramic-metal; nikel/Ni dan kobalt/Co).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan diagram fasa kuartener Ti-C-N-Ni.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara langsung kelemahan dan kekuatan cermet terhadap karbida di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cermet hanyalah nama lain dari keramik oksida Al₂O₃.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan finishing vs kelemahan ketangguhan & thermal shock</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa cermet luar biasa di finishing tetapi buruk di roughing berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tahan aus, tahan BUE, kuat tekan, dan tahan kejut termal cermet terhadap karbida WC–Co [S-4].</p>
  <h4>Poin bahasan</h4><p>Cermet lebih tahan aus dan anti-adhesi, tetapi kuat tekannya lebih rendah serta ketahanan kejut termalnya di bawah karbida WC–Co [S-4]. Karena itu cermet menghindari a_p besar, f berat, dan potongan terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Self-sharpening = pola aus yang menjaga tepi tetap tajam dan gaya potong rendah [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah aplikasi aman: gunakan cermet untuk finishing kontinu ringan (a_p ≤ 1–1,5 mm, f rendah–sedang) dengan kondisi mesin kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti finishing baja tahan karat/baja karbon rendah dari karbida P15 ke cermet meningkatkan umur pahat 1,5–2× dan memberi kilap halus; namun memakainya untuk roughing a_p = 4 mm langsung mematahkan hidung insert [S-4]. Latihan: Sebutkan dua kelemahan cermet dibanding karbida semen WC–Co (jawaban: kekuatan tekan lebih rendah dan ketahanan kejut termal lebih buruk).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi khusus cermet berlapis PVD untuk frais finishing berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke daftar material benda kerja ideal cermet pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert cermet untuk pengasaran baja tempa berkerak dan beralur pasak.</p>
  </details>
  <details>
  <summary><h3>C. Material benda kerja ideal bagi cermet (P, M, K)</h3></summary>
  <p><strong>Catatan:</strong> Menargetkan penggunaan cermet pada pekerjaan yang paling menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan keluarga benda kerja utama tempat cermet unggul: baja karbon rendah, baja tahan karat, dan besi tuang nodular [S-4].</p>
  <h4>Poin bahasan</h4><p>Aplikasi unggulan: finishing baja karbon rendah (smearing/BUE), baja feritik dan baja tahan karat, besi tuang nodular (GGG), serta pemecahan masalah kilap pada seluruh logam ferro [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Smearing = penempelan/corengan material ulet pada permukaan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa uji cermet: apakah benda kerja ferro mengalami BUE/permukaan kusam dengan karbida? Apakah kedalaman potong ringan dan stabil? Jika ya, cermet kandidat kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembubutan poros hidrolik baja lunak St52 yang menuntut R_a ≤ 0,8 µm bebas goresan, insert cermet HT–P05 menghilangkan masalah BUE yang sebelumnya muncul pada karbida [S-4]. Latihan: Mengapa cermet cocok untuk aplikasi 'smearing' baja lunak? (jawaban: ketahanan adhesi/afinitas kimianya terhadap besi sangat rendah).</p>
  <h4>Batas Cakupan</h4><p>Cermet jarang dipakai untuk superalloy berbasis nikel/titanium atau aluminium lunak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan cermet berlapis PVD di Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai cermet untuk memotong aluminium cor tinggi silikon (domain PCD).</p>
  </details>
  <details>
  <summary><h3>D. Cermet berlapis PVD dan tren perbaikan ketangguhan</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana produsen menambal kelemahan kejut cermet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat penambahan lapisan PVD tipis (TiAlN/TiN) pada substrat cermet [S-4].</p>
  <h4>Poin bahasan</h4><p>Pelapisan PVD memberi tambahan perisai aus abrasi dan oksidasi sekaligus menyuntikkan tegangan tekan permukaan sehingga cermet sanggup melayani pembubutan sedikit terputus ringan dan kecepatan lebih tinggi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>PVD-coated cermet = cermet dengan lapisan PVD tipis 2–3 µm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi peningkatan: bandingkan harga cermet polos vs cermet PVD terhadap umur mata potong pada komponen presisi bervolume besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cermet berlapis PVD digunakan dalam finishing roda gigi transmisi baja paduan karena mempertahankan toleransi ukuran ketat lebih lama dibanding cermet tanpa pelapis [S-4]. Latihan: Apakah pelapisan PVD pada cermet mengubah aturan bahwa cermet tetap untuk finishing? (jawaban: tidak — fokus utamanya tetap finishing/semi-finishing ringan).</p>
  <h4>Batas Cakupan</h4><p>Rincian proses PVD dijelaskan penuh pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 7 ke pembahasan umum teknologi pelapisan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cermet PVD sudah setangguh karbida P35 sehingga aman dipakai mengasari berat.</p>
  </details>
  <details>
  <summary><h3>E. Kaidah pendinginan dan pencegahan retak pada cermet</h3></summary>
  <p><strong>Catatan:</strong> Menjaga umur pakai cermet dari risiko thermal shock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan strategi pendinginan yang aman (kering atau aliran kontinu stabil) bagi operasi cermet [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Karena ketahanan kejut termal cermet lebih rendah daripada karbida, pemotongan kering pada finishing cepat sering lebih aman; bila coolant wajib untuk toleransi termal, aliran harus deras, merata, dan tidak pernah terputus.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal cracking = retak tegak lurus tepi potong akibat pendinginan mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan bengkel: pada cermet, pilih 'kering penuh' atau 'basah penuh berdebit stabil'; hindari 'setengah basah / terciprat'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing poros baja dengan cermet pada a_p = 0,4 mm menunjukkan retak sisir setelah 15 menit saat nosel coolant hanya memercik sesekali. Beralih ke aliran stabil penuh (atau kering) langsung menggandakan umur tepi insert [S-4]. Latihan: Mengapa aliran coolant tidak boleh terputus-putus saat memakai cermet? (jawaban: karena ketahanan kejut termal cermet lebih rendah daripada WC–Co).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum mengupas tuntas dunia rekayasa permukaan CVD & PVD di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip thermal shock pada Buku 75 Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi debit coolant hingga menetes kecil demi menghemat cairan saat memotong memakai cermet.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Teknologi Pelapisan Pahat: CVD, PVD, dan Lapisan Multi-Lapis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kimia dan fisika di balik lapisan tipis beberapa mikron yang melipatgandakan produktivitas pemesinan.</p>
  <details>
  <summary><h3>A. Prinsip CVD (Chemical Vapor Deposition): suhu tinggi dan ketebalan</h3></summary>
  <p><strong>Catatan:</strong> Memahami reaksi gas pada 900–1.050 °C yang menumbuhkan lapisan lekat padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme dasar, keunggulan, dan keterbatasan proses pelapisan CVD [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Reaksi gas kimia di atas substrat karbida panas (~900–1.050 °C); mampu melapisi merata lubang/sudut kompleks dengan lapisan tebal (5–20 µm). Keunggulan: daya lekat sangat kuat dan tahan kawah suhu tinggi; kelemahan: tegangan tarik sisa dan sedikit menumpulkan tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>CVD = Chemical Vapor Deposition; MT-CVD = Medium-Temperature CVD (~700–900 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evolusi penting: MT-CVD menggunakan gas CH₃CN untuk menumbuhkan kolom kristal TiCN pada suhu lebih rendah sehingga menekan kerapuhan antarmuka eta-phase.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert bubut baja modern umumnya memakai urutan lapisan MT-CVD TiCN (tahan abrasi) + CVD Al₂O₃ (penghalang panas/difusi) + TiN tipis (indikator aus emas di flank) [S-2][S-4]. Latihan: Mengapa lapisan TiN emas tipis sering ditaruh paling luar pada insert CVD? (jawaban: memudahkan inspeksi visual batas keausan flank dengan mata telanjang/10×).</p>
  <h4>Batas Cakupan</h4><p>Reaksi kimia gas berbahaya (HCl, TiCl₄) dikelola di fasilitas reaktor tertutup pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan langsung dengan PVD pada Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap warna emas pada insert adalah bukti bahwa seluruh lapisan hanya TiN.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip PVD (Physical Vapor Deposition): suhu rendah dan tepi tajam</h3></summary>
  <p><strong>Catatan:</strong> Memahami proses penguapan/sputtering vakum di bawah 500 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme, keunggulan, dan keterbatasan pelapisan PVD dibanding CVD [S-2].</p>
  <h4>Poin bahasan</h4><p>Penguapan fisik atau cathodic arc/magnetron sputtering pada suhu 200–500 °C; ketebalan tipis (1–5 µm); menghasilkan tegangan sisa tekan (compressive residual stress) yang menghambat perambatan retak pada frais dan HSS [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>PVD = Physical Vapor Deposition; arc evaporation / sputtering.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah pilih cepat: end mill solid, bor, tap, HSS, serta insert frais baja/stainless/titanium → utamakan PVD [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill solid karbida berujung tajam untuk frais baja tahan karat memakai lapisan PVD TiAlN (3 µm) yang menyimpan tegangan tekan permukaan sehingga tepi tahan retak kejut saat pemotongan terputus [S-2]. Latihan: Sebutkan dua keunggulan PVD dibanding CVD untuk pahat frais bertepi tajam (jawaban: menjaga ketajaman tepi dan menyuntikkan tegangan tekan residual).</p>
  <h4>Batas Cakupan</h4><p>Sifat line-of-sight PVD menuntut rotasi rak pemegang insert yang rapi di dalam ruang vakum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan CVD vs PVD dari Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih CVD tebal untuk pahat frais akhir mikro karena mengira lebih tebal pasti lebih awet.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi tiap senyawa pelapis: TiN, TiCN, Al₂O₃, TiAlN, AlCrN</h3></summary>
  <p><strong>Catatan:</strong> Membaca fungsi spesifik di balik singkatan kimia yang sering tercantum di brosur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi utama lima senyawa pelapis paling populer (kekerasan, gesekan, stabilitas oksidasi) [S-2].</p>
  <h4>Poin bahasan</h4><p>TiN (gesekan rendah, indikator aus, ~2.300 HV); TiCN (keras & tahan abrasi, ~3.000 HV); Al₂O₃ (stabil kimia & isolator termal sangat baik pada suhu lebih dari 1.000 °C); TiAlN/AlTiN (lapisan Al₂O₃ tipis pelindung otomatis saat panas, unggul frais kering); AlCrN (tahan oksidasi ekstrem & kejut termal).</p>
  <h4>Definisi &amp; notasi</h4><p>T_ox = suhu mulai oksidasi lapisan (°C): TiN ~550 °C, TiCN ~400 °C, TiAlN ~800–900 °C, AlCrN ~1.000–1.100 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan cepat: baja kering cepat → Al₂O₃ (CVD) atau TiAlN/AlTiN (PVD); aluminium anti-lengket → DLC atau ZrN/tidak bersalut dipoles.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kecepatan potong baja kering dinaikkan sehingga suhu ujung menembus 750 °C, lapisan TiN murni mulai teroksidasi menjadi TiO₂ lunak, sedangkan TiAlN membentuk kerak Al₂O₃ mikro padat yang justru melindungi pahat [S-2]. Latihan: Senyawa pelapis mana yang bekerja paling baik sebagai isolator panas pada insert bubut CVD? (jawaban: Al₂O₃).</p>
  <h4>Batas Cakupan</h4><p>Varian nano-komposit komersial proprietary tiap vendor tidak diuraikan satu per satu.</p>
  <h4>Keterkaitan</h4><p>Membantu menafsirkan kode katalog saat seleksi grade di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai lapisan berbasis Ti (seperti TiN/TiAlN) untuk aluminium lengket yang justru memiliki afinitas adhesi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur nano-layer dan pelapisan khusus aluminium (DLC/Diamond)</h3></summary>
  <p><strong>Catatan:</strong> Mengamati inovasi lapisan berstruktur puluhan lapis tipis dan pelapis intan CVD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat struktur multi-layer/nano-layer serta pelapis DLC/CVD-diamond untuk non-ferro abrasif [S-2].</p>
  <h4>Poin bahasan</h4><p>Struktur nano-layer bergantian (misal TiAlN/AlCrN) untuk menghambat perambatan retak mikro; pelapisan licin bebas logam pengikat (DLC/ZrN/TiB<sub>2</sub>) guna menekan built-up edge (BUE) pada aluminium; larangan pemakaian pelapis berlian CVD pada logam ferro dirujuk silang ke Bab 12.C [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>DLC = Diamond-Like Carbon; CFRP = Carbon Fiber Reinforced Polymer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah keselamatan kimia: dilarang memakai pelapis DLC atau intan CVD untuk memotong baja/besi karena karbon bereaksi/larut cepat pada suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan struktur pelapisan tunggal TiN (3 µm) terhadap nano-layer TiAlN/AlCrN (40+ lapisan @50 nm) yang membelokkan arah retak di batas antarmuka sehingga umur pahat meningkat pada pemesinan kering. Latihan: bandingkan keunggulan lapisan DLC tipis (1–2 µm) terhadap CVD-diamond tebal (8–12 µm) untuk pemesinan pelat CFRP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peralatan plasma deposisi DLC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.B; rincian larangan afinitas kimia karbon-besi pada PCD dan berlian dibahas tuntas di Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bor berlapis diamond mahal untuk baja lunak.</p>
  </details>
  <details>
  <summary><h3>E. Perawatan pasca-pelapisan (post-treatment blasting)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tahap akhir yang menghilangkan tegangan tarik berbahaya pada lapisan CVD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana wet-blasting/micro-blasting pasca-CVD menghaluskan permukaan dan memperpanjang umur frais [S-2].</p>
  <h4>Poin bahasan</h4><p>Tetesan mikro (droplets) pada PVD atau tegangan tarik pada CVD dihaluskan menggunakan semburan partikel abrasif halus (alumina/SiC) sehingga gesekan geram berkurang dan risiko retak berkurang drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-treatment = perlakuan permukaan mekanis setelah reaktor pelapisan selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi efektivitas lapisan atas anti-gesek pada benda uji: (1) pastikan nilai kekasaran permukaan bidang garuk (<em>R<sub>a</sub></em> ≤ 0,2 µm) sebelum dipakai [S-4]; (2) jalankan pemotongan referensi tanpa mengubah parameter <em>v<sub>c</sub></em> dan <em>f<sub>z</sub></em>; (3) periksa mikroskop saku 20× setiap 5 menit untuk mendeteksi awal BUE atau pengelupasan lapisan atas; (4) hentikan uji dan evaluasi ulang pilihan pelumasan atau sudut garuk bila penumpukan material mulai tampak [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert CVD Al₂O₃ yang diberi micro-blasting pasca-pelapisan pada zona rake dapat mengurangi tegangan tarik lapisan terluar dan mencegah pengelupasan saat dipakai membubut baja tahan karat. Latihan: Sebutkan dua manfaat menghaluskan permukaan lapisan setelah proses deposisi (jawaban: menurunkan gesekan geram dan meredam tegangan tarik/mikro-droplet).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum masuk ke keluarga material non-logam keras: Keramik (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus hidup manufaktur insert dari Bab 5.D hingga siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua lapisan yang keluar dari reaktor CVD/PVD langsung siap pakai tanpa preparasi permukaan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Keramik Oksida, Campuran, dan Diperkuat Whisker</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas keramik berbasis Al₂O₃ yang mendorong kecepatan potong baja dan superalloy jauh melampaui batas karbida.</p>
  <details>
  <summary><h3>A. Keramik oksida murni (Al₂O₃ + ZrO₂) — kode CA</h3></summary>
  <p><strong>Catatan:</strong> Memahami kestabilan kimia luar biasa sekaligus kerapuhan ekstrem keramik putih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komposisi, keunggulan, dan batasan thermal shock keramik oksida Al₂O₃ [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Al₂O₃ murni berwarna putih; penambahan zirkonia (ZrO₂) untuk menghambat perambatan retak (transformation toughening). Sangat stabil secara kimia pada suhu tinggi, namun ketahanan kejut termalnya rendah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>CA = kode ISO 513 keramik berbasis Al₂O₃ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan operasi wajib: gunakan kering (dry) pada kondisi stabil kontinu tanpa getaran; jangan disiram coolant dingin yang memicu retak mendadak [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing besi tuang kelabu secara kering dengan keramik CA–K05 dapat beroperasi stabil pada 400–600 m/min — jauh melampaui karbida — namun satu guncangan keras atau tetesan coolant segera mematahkannya [S-4]. Latihan: Apa fungsi penambahan ZrO₂ dalam matriks keramik Al₂O₃? (jawaban: menghambat perambatan retak untuk sedikit menaikkan ketangguhan).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan termodinamika transformasi fasa tetragonal–monoklinik ZrO₂.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar sebelum melihat keramik campuran (CM) dan whisker (CR).</p>
  <h4>Kesalahan umum</h4><p>Menyiram flood coolant dingin pada insert keramik Al₂O₃ putih.</p>
  </details>
  <details>
  <summary><h3>B. Keramik campuran (Al₂O₃ + TiC/Ti(C,N)) — kode CM</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keramik hitam yang lebih keras, lebih tangguh, dan lebih konduktif termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penambahan karbida/karbonitrida kubik memperbaiki kinerja Al₂O₃ pada baja keras [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Partikel TiC atau Ti(C,N) (~20–30%) dalam matriks Al₂O₃ membentuk keramik hitam; meningkatkan ketangguhan, konduktivitas termal, dan ketahanan keausan abrasi dibanding keramik oksida murni [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>CM = kode ISO 513 mixed ceramic (Al₂O₃ + komponen non-oksida) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah aplikasi: pilihan ekonomis sebelum beralih ke cBN untuk pembubutan kontinu stabil baja keras 45–55 HRC (grup H) atau besi tuang keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembubutan kering cincin baja 52 HRC yang kontinu tanpa alur pasak, keramik campuran CM–H10 mampu memberi hasil mendekati cBN dengan harga insert jauh lebih rendah [S-4]. Latihan: Sebutkan dua sifat Al₂O₃ yang membaik akibat penambahan partikel TiC/Ti(C,N) (jawaban: ketangguhan dan konduktivitas termal).</p>
  <h4>Batas Cakupan</h4><p>Pada potongan terputus keras lebih dari 55 HRC, cBN tetap lebih andal daripada keramik campuran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keramik dengan cBN pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai keramik CM pada pembubutan baja keras beralur pasak (benturan tinggi).</p>
  </details>
  <details>
  <summary><h3>C. Keramik diperkuat whisker (Al₂O₃ + SiCw) — kode CR</h3></summary>
  <p><strong>Catatan:</strong> Memahami terobosan serat mikro SiC yang membuat keramik tahan kejut dan boleh memakai coolant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme penguatan whisker SiC dan penerapannya pada paduan nikel HRSA [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Serat kristal tunggal silikon karbida (SiCw) bertindak seperti tulangan mikro di dalam beton; mendongkrak ketangguhan patah secara drastis sehingga memungkinkan penggunaan flood coolant dan kecepatan tinggi pada superalloy berbasis nikel [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>CR = kode ISO 513 Al₂O₃ reinforced ceramic; SiCw = Silicon Carbide whisker [S-3][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jendela kecepatan ekstrem: pada Inconel 718, karbida terbatas ~30–45 m/min, sedangkan keramik SiCw mampu memotong pada 200–350 m/min (melunakkan material sesaat di depan tepi potong).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan pengasaran selubung turbin Inconel 718 dengan insert bundar (RNGN) keramik CR–S10 menggunakan flood coolant memangkas waktu potong 4–6× lipat dibanding karbida [S-4]. Latihan: Mengapa keramik whisker SiCw sanggup memakai coolant dibanding keramik Al₂O₃ murni? (jawaban: tulangan whisker SiC mendongkrak ketangguhan retak dan ketahanan kejut termalnya secara drastis).</p>
  <h4>Batas Cakupan</h4><p>Debu pengasahan whisker SiC memerlukan prosedur K3 pernapasan khusus di pabrik pembuat; insert jadi dipakai utuh tanpa diasah ulang.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke keramik Si₃N₄ dan SiAlON di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keramik SiCw aman untuk memotong paduan titanium (titanium bereaksi kimia kuat dengan keramik pada suhu tinggi).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk geometri negatif dan T-land wajib pada insert keramik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hampir semua insert keramik dipasang negatif tanpa sudut rake positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan alasan kekuatan tekan keramik yang jauh melampaui kekuatan tariknya [S-2].</p>
  <h4>Poin bahasan</h4><p>Keramik sangat kuat menahan beban tekan namun lemah menahan beban tarik/lentur. Insert negatif (mis. SNGA/CNGA/RNGA) bersama T-land lebar (0,2 mm × 20°) memastikan tegangan utama di ujung selalu bersifat tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>RNGA/SNGA = insert keramik negatif dengan T-land.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kekakuan mutlak: gunakan tool holder baja kaku ≥1.200 MPa (dengan shim karbida rata), minimalkan overhang, dan gunakan ramping entry/exit agar tepi tidak langsung menerima kejut penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai insert keramik bundar (RNGA) membentuk sudut masuk κ_r sangat kecil secara alami sehingga beban kejut tersebar sepanjang busur lebar dan menunda takik (notch wear) [S-4]. Latihan: Mengapa insert keramik berbentuk bundar sangat digemari untuk superalloy Inconel? (jawaban: kekuatan tepi maksimum dan sudut masuk kecil mengurangi takik).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gaya potong spesifik dikaji pada Buku 74 dan Buku 75.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke protokol pemakaian keramik aman di Subbab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Memilih insert keramik tajam tanpa T-land (radius 35° positif) untuk pengasaran material keras.</p>
  </details>
  <details>
  <summary><h3>E. Aturan keselamatan dan pencegahan kegagalan katastropik keramik</h3></summary>
  <p><strong>Catatan:</strong> Mengelola risiko serpihan pecah panas dan suhu ekstrem saat memotong pada 300–800 m/min.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist 4 syarat sebelum menekan Cycle Start dengan insert keramik [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Strategi masuk potong melingkar (roll-in entry) untuk mencegah beban kejut tepi keramik; pencegahan diam sesaat (dwell) yang memicu retak termal lokal; penutupan rapat kabin pengaman mesin terhadap geram membara dan serpihan insert pecah; prosedur pemeriksaan kerataan shim dirujuk ke Bab 15.B [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Roll-in entry = jalur masuk busur halus untuk menghindari benturan frontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasi aman insert keramik: (1) pastikan lintasan CAM memakai roll-in melengkung tanpa tabrakan tegak lurus; (2) nonaktifkan perintah dwell (G04) di zona pemotongan aktif; (3) pastikan pintu pelindung polikarbonat terkunci rapat sebelum putaran spindel tinggi; (4) lakukan pengamatan suara potong selama 1 menit pertama dan segera hentikan bila muncul nada berderit kasar [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roughing paduan Inconel dengan keramik SiAlON pada <em>v<sub>c</sub></em> = 250 m/menit dioperasikan dengan lintasan roll-in 0,5×<em>D<sub>c</sub></em> dan jendela pengaman tertutup penuh karena geram terlontar membara. Latihan: identifikasi bahaya memprogram berhenti sementara di tengah dinding aktif dengan pahat keramik masih menempel.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum mengkaji keramik silikon nitrida & SiAlON pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat kerapuhan intrinsik Bab 1 dengan disiplin operasi CNC.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan keramik dengan pintu kabin mesin terbuka sedikit untuk melihat percikan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Keramik Silikon Nitrida (Si₃N₄) dan SiAlON</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas keramik berpenguat diri (self-reinforced) berbasis nitrida yang mendominasi pemesinan besi tuang kelabu dan superalloy.</p>
  <details>
  <summary><h3>A. Struktur kristal memanjang Si₃N₄ dan ketahanan kejut termal</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa keramik silikon nitrida jauh lebih tangguh daripada Al₂O₃ murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme penguatan mandiri (self-reinforcement) kristal memanjang pada Si₃N₄ (kode ISO CN) [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Kristal berbentuk jarum/memanjang saling mengunci sehingga membelokkan jalur retak mikro; koefisien ekspansi termal sangat rendah (~3×10⁻⁶/°C) memberi ketahanan kejut termal tinggi untuk frais kering besi tuang [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>CN = kode ISO 513 keramik berbasis Si₃N₄ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan Al₂O₃: Si₃N₄ unggul jauh pada ketangguhan benturan dan kejut termal, namun stabilitas kimianya terhadap baja rendah [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka blok mesin besi tuang kelabu GG25 memakai insert Si₃N₄ (CN–K10) mampu beroperasi stabil pada 500–800 m/min secara kering tanpa retak kejut termal [S-4]. Latihan: Apa keunggulan utama struktur kristal memanjang pada Si₃N₄? (jawaban: menghambat dan membelokkan perambatan retak sehingga ketangguhan meningkat drastis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika sinterisasi tekanan gas GPSN.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluarga keramik oksida Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Si₃N₄ cocok dipakai untuk semua jenis baja karena ketangguhannya tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Batas kimia Si₃N₄: mengapa unggul di besi tuang tetapi gagal di baja</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal memakai keramik nitrida pada benda kerja berbasis besi ulet bersuhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelarutan kimia Si₃N₄ pada geram baja kontinu dibanding geram patah besi tuang kelabu [S-4].</p>
  <h4>Poin bahasan</h4><p>Kurangnya stabilitas kimia Si₃N₄ terhadap baja menyebabkan difusi/pelarutan cepat pada suhu tinggi, memicu keausan kawah hebat. Pada besi tuang kelabu, geram pendek rapuh dan pelumasan grafit meminimalkan kontak difusi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Difusi kimia = larutnya silikon dan nitrogen ke dalam matriks besi panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tegas: CN (Si₃N₄) → utamakan grup K (besi tuang kelabu, GCI). Hindari memakainya pada grup P (baja karbon/paduan) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti insert besi tuang CN–K10 untuk membubut poros baja 1045 mengakibatkan tepi potong tergerus kawah parah dalam hitungan menit akibat reaksi kimia [S-4]. Latihan: Mengapa besi tuang kelabu aman dipotong memakai Si₃N₄ sedangkan baja 1045 tidak? (jawaban: geram besi tuang pendek dan berpelumas grafit sehingga difusi kimia jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4><p>Untuk baja, gunakan karbida CVD Al₂O₃, cermet, keramik oksida/campuran, atau cBN.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke modifikasi kimia SiAlON pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan besi tuang ulet (ductile iron) dengan besi tuang kelabu — nodular iron lebih ulet dan sering lebih baik memakai CC atau karbida.</p>
  </details>
  <details>
  <summary><h3>C. SiAlON: menggabungkan ketangguhan Si₃N₄ dengan kestabilan kimia</h3></summary>
  <p><strong>Catatan:</strong> Memahami keramik modern yang menjadi senjata utama pengasaran paduan nikel HRSA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana substitusi sebagian Si–N dengan Al–O membentuk SiAlON untuk superalloy [S-4].</p>
  <h4>Poin bahasan</h4><p>SiAlON (Si–Al–O–N) mempertahankan jaringan kristal memanjang Si₃N₄ sambil memperoleh kestabilan kimia tinggi mirip Al₂O₃. Sangat ideal untuk pembubutan dan frais cepat paduan tahan panas (Inconel, Waspaloy) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>SiAlON = larutan padat keramik silikon-aluminium-oksinitrida [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan antara CR (SiCw) dan SiAlON pada Inconel: CR unggul di finishing/semi-finishing cepat dan ketahanan aus; SiAlON unggul di pengasaran lebih berat atau berkerak yang menuntut ketangguhan lebih tinggi [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengasaran cakram turbin Inconel 718 berkerak tempa menggunakan insert SiAlON bundar mampu menahan beban kejut lebih baik dibanding keramik Al₂O₃ murni pada v_c ≈ 180–250 m/min [S-4]. Latihan: Unsur tambahan apa yang memperbaiki stabilitas kimia Si₃N₄ sehingga terbentuk SiAlON? (jawaban: Aluminium/Al dan Oksigen/O).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram kesetimbangan fasa α/β-SiAlON secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjembatani keramik Bab 10 dengan perbandingan superalloy di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan SiAlON untuk memotong titanium paduan — titanium tetap bereaksi kuat dengan oksigen/nitrogen di suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Keramik bersalut (CC) untuk besi tuang nodular</h3></summary>
  <p><strong>Catatan:</strong> Melihat bagaimana pelapisan Al₂O₃/TiN menutup celah kimia Si₃N₄.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran pelapisan tipis pada keramik (kode ISO CC) untuk meningkatkan ketahanan aus dan kimia [S-3].</p>
  <h4>Poin bahasan</h4><p>Lapisan CVD Al₂O₃/TiCN di atas substrat Si₃N₄ mencegah kontak langsung antara nitrida dan besi panas sehingga memperluas pemakaian ke besi tuang nodular/ulet (GGG) dan baja tertentu [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>CC = kode ISO 513 untuk keramik bersalut [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi biaya: bandingkan kenaikan harga CC terhadap pengurangan keausan kawah saat memotong besi tuang nodular pada kecepatan lebih dari 400 m/min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert CC–K15 (Si₃N₄ berlapis Al₂O₃) sanggup memotong rumah diferensial besi tuang nodular secara kering dengan umur lebih lama dibanding Si₃N₄ polos yang cepat tergerus difusi [S-3]. Latihan: Apa arti kode awalan CC menurut ISO 513:2012? (jawaban: keramik bersalut / coated ceramic).</p>
  <h4>Batas Cakupan</h4><p>Rincian ketebalan pelapis mengacu kembali ke Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dan Bab 10 dalam satu konsep hibrida.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan tipis pada CC memperbaiki ketangguhan benturan makro — ketangguhan tetap ditentukan substrat keramik.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan biaya dan produktivitas: karbida vs Si₃N₄ di besi tuang</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan investasi insert keramik pada lini blok mesin benar-benar menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan waktu siklus saat beralih dari karbida K10 ke Si₃N₄ CN–K10 pada besi tuang kelabu [S-4].</p>
  <h4>Poin bahasan</h4><p>Kecepatan potong Si₃N₄ mencapai 2–3× karbida sehingga waktu potong turun 50–67%; kelayakan ekonomis mensyaratkan mesin berdaya tinggi, spindel cepat, dan volume produksi besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_ratio = Q_keramik / Q_karbida; t_m = waktu potong (min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perbandingan waktu potong pada l_m dan f sama: t_m2 / t_m1 = v_c1 / v_c2 (metode evaluasi penuh biaya merujuk Buku 75 Bab 14–15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Frais muka besi tuang kelabu sepanjang 400 mm memakai karbida (v_c = 250 m/min, t_m = 0,80 min) vs Si₃N₄ (v_c = 650 m/min, t_m = 0,31 min) — waktu potong turun 61% [S-4]. Latihan: Hitung persentase penghematan waktu potong jika v_c naik dari 200 ke 500 m/min pada f tetap (jawaban: 1 − 200/500 = 60%).</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi rinci Gilbert (T_c, v_min) dibahas khusus di Buku 75.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke material superkeras berbasis ferro di Bab 11: cBN.</p>
  <h4>Kesalahan umum</h4><p>Membeli insert Si₃N₄ untuk mesin lama yang putaran spindelnya hanya sanggup mencapai 200 m/min.</p>
  </details>
  <details>
  <summary><h3>F. Inspeksi keausan dan tanda awal retak pada Si₃N₄/SiAlON</h3></summary>
  <p><strong>Catatan:</strong> Memantau batas akhir umur agar keramik tidak meledak merusak benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola keausan flank seragam vs retak tepi serta tindakan preventif pada keramik nitrida [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Tepi potong keramik yang aus berlebihan menaikkan gaya radial drastis dan memicu patahan getas seketika; pentingnya jadwal penggantian preventif konservatif dan pemeriksaan permukaan insert sebelum indeks.</p>
  <h4>Definisi &amp; notasi</h4><p>VB_batas = batas keausan flank konservatif keramik (sering 0,20–0,30 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memaksa Si₃N₄ atau SiAlON bekerja hingga suara berderit keras; catat jumlah komponen aman dan terapkan counter di CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada produksi massal tromol rem besi tuang kelabu, operator menetapkan penggantian preventif Si₃N₄ pada VB = 0,25 mm sebelum muncul retakan sudut yang dapat mematahkan seluruh dudukan insert. Latihan: Mengapa jadwal penggantian preventif lebih penting pada keramik dibanding karbida tangguh? (jawaban: karena kegagalan akhir keramik cenderung patah getas katastropik yang merusak benda kerja).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum memasuki dua material superkeras: cBN (Bab 11) dan PCD (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip block replacement pada Buku 75 Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menunggu bunyi berdecit keras sebagai sinyal mengganti insert keramik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Boron Nitrida Kubik (cBN): Raja Pemesinan Baja Keras</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas material terkeras kedua setelah intan yang stabil secara kimia terhadap besi panas untuk hard turning dan besi tuang.</p>
  <details>
  <summary><h3>A. Sifat kristal cBN dan stabilitas kimianya terhadap besi</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa cBN sanggup memotong baja 60 HRC di mana intan justru gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kekerasan panas (~3.000–4.500 HV), konduktivitas termal tinggi, dan kestabilan kimia cBN terhadap logam ferro [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Struktur kubik mirip intan namun terdiri dari atom boron dan nitrogen (tidak larut ke dalam besi pada suhu lebih dari 1.000 °C). Ketahanan aus dan kejut termal sangat baik pada suhu merah menyala [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>cBN / PCBN = Polycrystalline Cubic Boron Nitride.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cBN untuk grup H (baja keras 45–65 HRC) dan grup K (besi tuang keras/pearlitik) pada kecepatan potong jauh melampaui karbida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pembubutan kering cincin bantalan 60 HRC, insert cBN bekerja pada suhu lokal tinggi sambil mempertahankan ketajaman tepi dan kilap permukaan R_a ≈ 0,4 µm [S-4]. Latihan: Mengapa cBN tidak mengalami reaksi difusi cepat seperti intan saat memotong baja keras? (jawaban: tidak mengandung karbon bebas yang larut ke dalam besi panas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme katalis sintesis HPHT pabrik.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara langsung kedua kelas pengikat cBN pada Subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai cBN yang mahal untuk baja lunak karbon rendah (ISO P) — baja lunak ulet cepat merusak cBN secara kimia/adhesif dan jauh lebih murah memakai karbida.</p>
  </details>
  <details>
  <summary><h3>B. Low-content cBN (BL, 40–65%) vs High-content cBN (BH, 85–100%)</h3></summary>
  <p><strong>Catatan:</strong> Memilih persentase cBN dan pengikat yang tepat untuk finishing vs roughing/besi tuang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan komposisi, pengikat, dan aplikasi utama kode ISO 513 BL dan BH [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>BL (low cBN, 40–65% dengan pengikat keramik seperti TiN/TiC): sangat tahan aus kimia, ideal untuk finishing kontinu baja keras (45–65 HRC). BH (high cBN, 85–100% dengan pengikat logam): lebih tangguh, tahan kejut termal, ideal untuk besi tuang kelabu kecepatan tinggi dan baja keras terputus berat [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>BL = low-content cBN; BH = high-content cBN; BC = cBN bersalut [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan pilih cepat: finishing baja keras kontinu → BL (H01–H10); baja keras beralur/terputus berat atau besi tuang kelabu/superalloy tertentu → BH (K01–K10 / H20–H30) [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing dudukan bearing 62 HRC kontinu memakai grade BL (50% cBN, pengikat TiC) memberi umur pahat lebih panjang daripada BH karena pengikat keramik menahan aus kimia/kawah dengan lebih baik [S-4]. Latihan: Kelas cBN mana (BL atau BH) yang dipilih untuk pengasaran baja keras dengan benturan alur pasak? (jawaban: BH — high-content cBN yang lebih tangguh).</p>
  <h4>Batas Cakupan</h4><p>Varian cBN bersalut TiN/TiAlN (BC) dibahas sebagai pelengkap ketahanan kawah dan indikator aus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nomenklatur ISO 513 Bab 3.C ke pilihan praktis di bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kandungan cBN 90% (BH) selalu lebih awet daripada 50% (BL) pada finishing baja keras kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi tip cBN brazed pada karbida vs full-face insert</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan harga per mata potong tanpa mengorbankan kekuatan ikatan ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konstruksi tipped insert (braze/Safe-Lok) dan solid PCBN untuk aplikasi berbeda [S-4].</p>
  <h4>Poin bahasan</h4><p>Karena blok PCBN sangat mahal, sebagian besar insert cBN berupa ujung segitiga kecil (tip) yang di-braze ke badan insert karbida WC–Co (terkadang memakai penguncian mekanis tambahan seperti Safe-Lok untuk mencegah tip lepas akibat panas) [S-4]. Insert solid PCBN dipakai pada pengasaran berat multi-sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Braze = penyolderan keras suhu tinggi antara tip cBN dan pembawa karbida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan biaya per tepi (C_t): insert cBN brazed 1 sudut memiliki C_t tinggi namun tetap dapat bersaing jika menggantikan proses gerinda mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemotongan terputus keras, teknologi pengunci mekanis tip cBN mencegah pelepasan braze akibat tegangan geser dan suhu tinggi di sekitar sudut hidung [S-4]. Latihan: Mengapa sebagian besar insert cBN dibuat berupa tip kecil di atas karbida, bukan satu keping penuh? (jawaban: menekan biaya material PCBN yang sangat mahal dan memanfaatkan ketangguhan badan karbida).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian metalurgi solder perak/aktif untuk brazing PCBN.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan ekonomis hard turning vs gerinda pada Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan a_p melebihi panjang sisi aktif tip cBN yang di-braze sehingga badan karbida ikut menyentuh benda kerja.</p>
  </details>
  <details>
  <summary><h3>D. Hard turning dengan cBN vs penggerindaan silindris</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan pembubutan baja keras dapat menggantikan mesin gerinda sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan fleksibilitas, waktu siklus, dan keterbatasan R_a antara hard turning cBN dan gerinda [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Hard turning mampu menyelesaikan beberapa profil (diameter luar, muka, tirus, alur) dalam satu kali cekam (single setup), bebas lumpur gerinda (kering), dan memotong lebih cepat; gerinda tetap unggul untuk toleransi super ketat (kurang dari IT5) dan R_a kurang dari 0,2 µm.</p>
  <h4>Definisi &amp; notasi</h4><p>IT = International Tolerance grade; single-setup = penyelesaian multi-fitur dalam satu pencekaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria keputusan: bila toleransi ≥ ±0,005–0,010 mm dan R_a ≥ 0,4 µm dengan banyak fitur profil → evaluasi hard turning cBN. Bila R_a ≤ 0,2 µm bebas jejak spiral → pilih gerinda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Poros transmisi 58 HRC memiliki 3 bahu diameter dan 1 alur muka. Hard turning cBN menyelesaikannya dalam 1 cekam (45 detik) tanpa coolant, memangkas waktu setup dan biaya limbah dibanding 2 operasi gerinda terpisah [S-4]. Latihan: Sebutkan satu alasan teknis mengapa mesin gerinda belum sepenuhnya digantikan hard turning cBN (jawaban: kebutuhan kekasaran ekstrem R_a di bawah 0,2 µm atau permukaan bebas ulir mikro untuk seal kecepatan tinggi).</p>
  <h4>Batas Cakupan</h4><p>Aspek integritas white layer dari panas berlebih dirujuk ke Buku 75 Bab 9.A.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai tambah strategis material cBN dalam perencanaan proses pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mencoba hard turning cBN di mesin bubut tua berpresisi rendah dengan runout spindel tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Rekondisi, inspeksi, dan larangan pendinginan setengah-setengah</h3></summary>
  <p><strong>Catatan:</strong> Menjaga umur tip cBN agar investasi mahal terbayar penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pemakaian kering vs basah serta pemeriksaan tepi potong cBN sebelum digunakan [S-4].</p>
  <h4>Poin bahasan</h4><p>Finishing baja keras dengan BL-cBN biasanya dilakukan kering (memanfaatkan pelunakan termal lokal benda kerja); bila coolant dipakai untuk kendali dimensi, pastikan semburan deras kontinu. Gunakan T-land mikro untuk melindungi tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kering penuh vs basah penuh (tanpa percikan terputus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan biarkan keausan flank cBN melampaui batas tipis (≈ 0,15–0,25 mm) jika ingin menjaga keutuhan white layer dan keakuratan profil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memotong baja keras 60 HRC memakai cBN kering menjaga kestabilan suhu tanpa kejut pendinginan; jika operator meneteskan coolant tipis ke permukaan panas, retak mikro di ujung cBN langsung mempercepat chipping [S-4]. Latihan: Mengapa pemeriksaan runout cekam wajib dilakukan sebelum menjalankan cBN pada baja keras? (jawaban: karena kedalaman potong cBN kecil ~0,15 mm, runout besar langsung menimbulkan potongan terputus dan beban kejut berlebih).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum beralih ke puncak piramida kekerasan: PCD (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pemotongan kering yang juga dibahas pada Buku 75 Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan a_p = 2 mm pada insert cBN finishing baja keras yang dirancang untuk a_p 0,1–0,3 mm.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Intan Polikristalin (PCD) dan Material Superkeras Non-Ferro</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas material terkeras di dunia (PCD, kode ISO DP) untuk aluminium abrasif, tembaga, dan komposit CFRP.</p>
  <details>
  <summary><h3>A. Struktur PCD: butir intan sintetis dengan pengikat logam</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana orientasi kristal acak membuat PCD lebih tangguh dibanding intan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur sinter PCD (kode ISO 513 DP) dan pengaruh ukuran butir intan (halus vs kasar) [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>PCD terdiri atas partikel intan sintetis yang disinter HPHT bersama pengikat logam (kobalt). Berbeda dari intan kristal tunggal yang punya bidang belah rapuh, orientasi acak PCD membuatnya isotropik dan jauh lebih tangguh [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>DP = kode ISO 513 untuk Polycrystalline Diamond dengan pengikat [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilihan ukuran butir PCD: butir halus (2–5 µm) untuk tepi sangat tajam & kilap cermin; butir sedang/kasar (10–30 µm) untuk tahan abrasi maksimum pada Al-Si tinggi atau komposit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Finishing cermin aluminium piston (Al-Si 12%) menggunakan PCD berbutir halus memberi kekasaran mengilap tanpa BUE, sementara roughing Al-Si 18% lebih memilih PCD berbutir kasar yang lebih tahan abrasi partikel silikon keras [S-4]. Latihan: Mengapa PCD lebih tahan patah dibanding intan kristal tunggal alami? (jawaban: orientasi kristal acak menghilangkan satu bidang belah lemah yang mudah terbelah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknologi pemotongan kawat EDM untuk membentuk profil insert PCD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep ukuran butir dari Bab 5.B ke puncak material pahat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua insert PCD memiliki ukuran butir dan ketajaman tepi yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Ketahanan abrasi ekstrem dan umur 10–50× di aluminium/CFRP</h3></summary>
  <p><strong>Catatan:</strong> Mengukur lonjakan efisiensi PCD pada material non-ferro abrasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan umur pakai dan kecepatan potong PCD dibanding karbida WC pada paduan Al-Si dan CFRP [S-4].</p>
  <h4>Poin bahasan</h4><p>Pada aluminium cor otomotif tinggi silikon (lebih dari 12% Si) dan serat karbon/kaca (CFRP/GFRP), partikel keras segera menumpulkan karbida; PCD bertahan 10–50× lebih lama dengan gaya potong rendah dan tanpa BUE [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Al-Si = paduan aluminium-silikon cor; CFRP = komposit serat karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan: walaupun harga insert PCD 5–15× insert karbida, biaya per lubang/komponen turun drastis karena waktu ganti pahat hampir hilang pada produksi massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengeboran lubang presisi rumah transmisi Al-Si 12% dengan bor karbida bertahan ~500 lubang, sedangkan bor berujung PCD sanggup mencapai 15.000+ lubang (30× lebih lama!) dengan toleransi diameter stabil [S-4]. Latihan: Sebutkan dua contoh material non-logam yang sangat cocok dipotong memakai PCD (jawaban: komposit CFRP/GFRP dan grafit/keramik hijau belum sinter).</p>
  <h4>Batas Cakupan</h4><p>Detail laju pemotongan dan delaminasi CFRP merupakan topik khusus manufaktur komposit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta aplikasi ISO N dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai PCD mahal untuk aluminium murni lunak bervolume kecil (10 pcs) yang sebenarnya cukup memakai karbida tajam dipoles.</p>
  </details>
  <details>
  <summary><h3>C. Larangan keras PCD pada logam ferro (baja & besi tuang)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan kimia seketika akibat pelarutan karbon ke dalam besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan reaksi grafitisasi dan difusi karbon saat PCD bersentuhan dengan baja panas [S-4].</p>
  <h4>Poin bahasan</h4><p>Intan adalah alotrop karbon (C). Di atas suhu ~700 °C saat berkontak dengan unsur besi (Fe), nikel (Ni), atau kobalt (Co) yang menjadi bahan benda kerja, karbon intan terlarut cepat (difusi) dan berubah menjadi grafit lunak [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Grafitisasi = transformasi kristal intan sp³ menjadi grafit sp² lunak pada suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keselamatan material mutlak: PCD hanya untuk kelompok ISO N (aluminium, tembaga, kuningan, plastik, komposit, grafit) — DILARANG untuk grup P, M, K, S (berbasis Fe/Ni/Co), dan H [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu percobaan keliru menggunakan insert PCD untuk membubut poros baja karbon pada v_c = 300 m/min melenyapkan tepi potong intan dalam waktu kurang dari 30 detik karena difusi karbon cepat ke dalam besi [S-4]. Latihan: Material superkeras mana yang harus dipilih untuk memotong baja keras 60 HRC sebagai ganti PCD? (jawaban: cBN / PCBN).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian laboratorium sangat khusus (mis. pendinginan kriogenik/getaran ultrasonik pada baja) berada di luar lingkup produksi standar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan garis pemisah absolut antara Bab 11 (cBN) dan Bab 12 (PCD).</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'intan memotong segalanya' lalu mencoba PCD pada stainless steel atau Inconel.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan dan manajemen debu pada pemesinan PCD</h3></summary>
  <p><strong>Catatan:</strong> Menjaga suhu tepi potong di bawah batas grafitisasi dan keamanan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan strategi pendinginan (emulsi/MQL) untuk aluminium dan ekstraksi vakum untuk CFRP/grafit.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kebutuhan pendinginan pada PCD: pemesinan kering dengan penyedot debu vakum HEPA khusus untuk CFRP/grafit yang bersifat abrasif dan menghasilkan debu halus (pedoman K3 pemesinan komposit dan rekomendasi pemasok alat) [S-4]; penggunaan emulsi/MQL untuk paduan aluminium silikon tinggi agar geram tidak lengket [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>HEPA = High-Efficiency Particulate Air filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan pendinginan untuk pemesinan PCD: (1) identifikasi apakah benda kerja berupa komposit/grafit (berdebu konduktif/abrasif) atau paduan aluminium-silikon (berpotensi BUE); (2) untuk CFRP dan grafit, wajibkan pemesinan kering dengan ekstraksi vakum lokal berfilter HEPA tepat di titik potong [S-4]; (3) untuk aluminium-silikon, terapkan emulsi atau MQL guna menjaga suhu tepi dan evakuasi geram; (4) periksa filter dan jalur hisap sebelum memulai setiap shift kerja [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengeboran dan trimming panel CFRP menggunakan pahat PCD dijalankan kering disertai tudung hisap vakum HEPA di dekat spindel agar serat karbon tidak merusak bantalan mesin maupun saluran napas operator [S-4]. Latihan: tentukan metode pendinginan tepat untuk pembubutan piston Al-18%Si.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan standar instalasi HVAC pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek K3 lintas material pada Buku 75 Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Memotong CFRP kering memakai PCD tanpa ekstraktor debu sehingga debu serat halus memenuhi bengkel.</p>
  </details>
  <details>
  <summary><h3>E. PCD tanpa pengikat (binderless) dan layanan pengasahan ulang</h3></summary>
  <p><strong>Catatan:</strong> Melihat generasi terbaru PCD murni dan cara memulihkan insert PCD bernilai tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan CVD-diamond/binderless PCD serta opsi regrinding/relapping tepi potong PCD [S-4].</p>
  <h4>Poin bahasan</h4><p>Ketiadaan pengikat kobalt pada intan CVD tebal atau binderless PCD menaikkan ketahanan panas dan ketahanan kimia terhadap asam/abrasif ekstrem. Insert PCD brazed sering dapat diasah ulang (EDM/laser/roda intan) beberapa kali untuk menekan biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Relapping/re-tipping = pemulihan tepi atau penggantian tip PCD pada badan insert lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya per siklus hidup: bila regrinding PCD biaya 25% harga baru dan memulihkan 85–95% umur awal, total biaya per komponen turun drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik otomotif mengirim kembali 100 buah reamer PCD yang aus ke vendor untuk di-re-tipping dan di-lapping presisi dengan biaya jauh lebih rendah dibanding membeli badan baja/karbida baru. Latihan: Sebutkan satu keuntungan utama intan murni tanpa pengikat (binderless) dibanding PCD standar berpengikat kobalt (jawaban: stabilitas suhu dan ketahanan aus/abrasi jauh lebih tinggi karena tidak ada fase logam lunak).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok material pahat utama (Bab 4–12) sebelum masuk ke matriks seleksi di Bab 13–14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keberlanjutan ekonomi ke Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuang badan insert PCD aus ke kotak skrap besi biasa alih-alih program daur ulang/re-tipping vendor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Memilih Material Pahat untuk Berbagai Kelompok Benda Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh keluarga HSS–PCD menjadi tabel pemilihan nyata untuk enam grup ISO P, M, K, N, S, dan H.</p>
  <details>
  <summary><h3>A. Matriks pilihan pahat untuk Baja (ISO P) dan Stainless (ISO M)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan hierarki pilihan pertama, kedua, dan alternatif untuk logam ferro paling umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelayakan HSS, karbida HC, cermet HT, dan keramik pada baja P serta stainless M [S-4][S-5].</p>
  <h4>Poin bahasan</h4><p>ISO P: pilihan #1 karbida CVD/PVD (HC–P10–P35); finishing anti-BUE = cermet (HT); profil rumit/batch kecil = HSS/PM-HSS. ISO M: pilihan #1 karbida PVD tajam/CVD sedang (HC–M15–M30); finishing mengilap = cermet; bor/tap kecil = HSS-Co.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan #1 = rasio biaya–kinerja terbaik di mayoritas bengkel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan cepat P/M: apakah profil rumit/mesin tua? → HSS/PM-HSS. Apakah finishing ringan bermasalah BUE? → cermet. Selain itu → karbida HC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel umum yang mengerjakan baja 1045 (P) dan stainless 304 (M) dalam batch 50–200 pcs dapat menstandarkan dua grade inti: satu HC–P20 CVD untuk bubut baja dan satu HC–M20 PVD tajam untuk stainless serta frais umum [S-4]. Latihan: Material pahat apa yang paling tepat untuk finishing baja lunak rawan smearing/BUE? (jawaban: cermet).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kecepatan potong pasti dirujuk ke Buku 75 Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 4, 6, 7, dan 8 dalam keputusan praktis.</p>
  <h4>Kesalahan umum</h4><p>Membeli lima belas grade berbeda hanya untuk satu bengkel kecil yang memotong baja karbon biasa.</p>
  </details>
  <details>
  <summary><h3>B. Matriks pilihan pahat untuk Besi Tuang (ISO K)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan umur aus pada geram rapuh abrasif dari baja cor kelabu hingga nodular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karbida HC–K, Si₃N₄ (CN), keramik oksida/bersalut (CA/CC), dan high-cBN (BH) pada besi tuang [S-4].</p>
  <h4>Poin bahasan</h4><p>Volume kecil/mesin standar → HC–K10–K20 kering. Volume tinggi mesin cepat GCI → Si₃N₄ (CN–K10) atau cBN BH (untuk stabilitas dimensi garis produksi otomotif). Besi tuang nodular (DCI) → HC–K atau CC.</p>
  <h4>Definisi &amp; notasi</h4><p>GCI = Grey Cast Iron; DCI = Ductile Cast Iron (nodular).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi berdasar volume: batch kurang dari 100 pcs → karbida K; batch ribuan blok mesin dengan rpm tinggi → Si₃N₄ atau BH-cBN.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lini produksi massal piringan rem GCI memilih keramik Si₃N₄ (CN–K10) untuk pengasaran kering cepat dan BH-cBN untuk finishing akhir agar toleransi kerataan terjaga ratusan komponen tanpa ganti insert [S-4]. Latihan: Mengapa Si₃N₄ polos kurang ideal dibanding CC/karbida untuk besi tuang nodular (DCI)? (jawaban: DCI menghasilkan geram lebih kontinu dan panas sehingga difusi kimia lebih tinggi).</p>
  <h4>Batas Cakupan</h4><p>Menghindari tumpang tindih dengan metalurgi pengecoran.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6, 10, dan 11 pada satu famili benda kerja.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert cermet untuk pengasaran kulit coran besi tuang berpasir.</p>
  </details>
  <details>
  <summary><h3>C. Matriks pilihan pahat untuk Aluminium dan Non-Ferro (ISO N)</h3></summary>
  <p><strong>Catatan:</strong> Memilih di antara karbida dipoles, DLC, dan PCD berdasarkan kadar silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan karbida tajam HF cukup dan kapan PCD wajib digunakan [S-4].</p>
  <h4>Poin bahasan</h4><p>Al tempa lunak (6061, 7075) batch kecil–sedang → karbida submikron HF tidak bersalut dipoles. Al-Si cor abrasif (lebih dari 7–12% Si) atau produksi massal → PCD (DP–N01–N10) atau CVD diamond.</p>
  <h4>Definisi &amp; notasi</h4><p>wt.% Si = kadar silikon dalam paduan aluminium cor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang praktis industri: di bawah ~7% Si (volume sedang) → HF/DLC ekonomis; di atas 12% Si (hipereutektik, abrasif tinggi) → PCD hampir selalu lebih murah per komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemesinan blok silinder Al-Si 17%, karbida polos tumpul setelah 20 buah, sedangkan PCD sanggup bertahan lebih dari 800 buah sambil menjaga kilap dinding [S-4]. Latihan: Kelompok warna ISO apa yang menandai seluruh insert untuk aluminium dan plastik? (jawaban: Hijau — ISO N).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemesinan kayu atau batu alam.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5.B, 8.D, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai insert HC–P (karbida baja berlapis Al₂O₃ tumpul) untuk aluminium lunak yang langsung memicu BUE parah.</p>
  </details>
  <details>
  <summary><h3>D. Matriks pilihan pahat untuk Superalloy (ISO S) dan Titanium</h3></summary>
  <p><strong>Catatan:</strong> Menghadapi panas terkurung dengan memisahkan strategi Ni-based HRSA vs Ti-alloy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pilihan material pahat untuk Inconel/HRSA versus Ti-6Al-4V [S-4].</p>
  <h4>Poin bahasan</h4><p>Titanium (Ti-6Al-4V): sangat reaktif terhadap keramik, sehingga pilihan utama adalah karbida tajam PVD/uncoated (HF/HC–S15–S25) + HPC (atau PCD hanya pada finishing sangat dingin khusus). Inconel 718: karbida S untuk v_c rendah/kaku, dan keramik CR (SiCw) atau SiAlON untuk v_c tinggi!</p>
  <h4>Definisi &amp; notasi</h4><p>HRSA = Heat-Resistant Super Alloy (basis Ni/Co/Fe).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga ketegasan batas kimia: jangan pindahkan insert keramik SiAlON dari lini Inconel ke lini Titanium!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik turbin memakai SiAlON bundar untuk mengasari casing Inconel 718 (200 m/min) dan langsung beralih ke karbida submikron tajam (HF–S10) + HPC 70 bar saat membubut cakram Ti-6Al-4V (50 m/min) [S-4]. Latihan: Mengapa keramik oksida dan SiAlON umumnya dihindari pada pemotongan paduan titanium? (jawaban: reaktivitas kimia titanium sangat tinggi terhadap oksigen/nitrogen pada suhu potong).</p>
  <h4>Batas Cakupan</h4><p>Detail laju potong dan parameter pendinginan Ti/Inconel dibahas di Buku 75 Bab 12.D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan peringatan kimia Bab 9, 10, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua logam 'grup S cokelat' dan memakai keramik SiAlON untuk titanium.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pilihan pahat untuk Baja Dikeraskan (ISO H, 45–68 HRC)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas transisi antara karbida, keramik campuran CM, dan cBN BL/BH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih material pahat ekonomis berdasarkan rentang kekerasan HRC dan sifat potongan (kontinu vs terputus) [S-4][S-5].</p>
  <h4>Poin bahasan</h4><p>45–50 HRC (pra-keras/dies): karbida PVD mikro keras (HC–H) sering masih sanggup. 50–58 HRC kontinu stabil: keramik CM (hitam) atau BL-cBN. lebih dari 58–65 HRC presisi: BL-cBN (kontinu) atau BH-cBN (terputus).</p>
  <h4>Definisi &amp; notasi</h4><p>HRC = skala kekerasan Rockwell C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist sebelum membeli cBN: apakah kekerasan memang lebih dari 50 HRC? Apakah mesin cukup kaku dan bebas getaran? Jika belum, mulai uji dengan keramik CM atau karbida H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cetakan injeksi baja 48 HRC pada frais finishing ringan masih ekonomis memakai end mill karbida submikron berlapis AlTiN, sedangkan bantalan 62 HRC menuntut insert BL-cBN [S-4]. Latihan: Pada pembubutan kontinu baja 54 HRC yang anggaran insertnya ketat, alternatif ekonomis apa yang patut diuji selain cBN? (jawaban: keramik campuran CM / Al₂O₃+TiC).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok matriks seleksi enam grup ISO 513.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke pemetaan kegagalan & optimasi grade di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membeli insert cBN untuk baja 38 HRC yang masih sangat efisien dipotong karbida PVD.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Diagnosis Keausan untuk Penggantian Grade Pahat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara membaca kerusakan fisik insert untuk memutuskan apakah perlu beralih ke grade lebih keras, lebih tangguh, atau beda keluarga.</p>
  <details>
  <summary><h3>A. Aturan geser grade di dalam katalog ISO 513</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengamatan mikroskop menjadi keputusan ganti grade yang presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kaidah pergeseran angka grade (mis. P25 → P15 atau P35) berdasarkan pola keausan dominan [S-3].</p>
  <h4>Poin bahasan</h4><p>Aus flank/kawah mulus cepat tanpa rompal → butuh tahan aus lebih tinggi (geser ke angka ISO lebih kecil atau CVD lebih tebal). Chipping/patah getas/retak → butuh ketangguhan lebih tinggi (geser ke angka ISO lebih besar atau PVD/Co lebih tinggi) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>VB = keausan sisi; KT = kawah; Chipping = rompal mikro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah grade hanya setelah parameter dasar (v_c, coolant, overhang) dipastikan benar sesuai Buku 75 Bab 18.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert HC–P25 mengalami aus flank seragam sangat cepat pada pembubutan kontinu tanpa getaran. Solusi material: geser ke HC–P15 (substrat lebih keras & Al₂O₃ lebih tebal) alih-alih terus menurunkan v_c [S-3]. Latihan: Bila insert P15 sering rompal kecil saat menabrak alur pasak, ke arah angka mana grade harus digeser? (jawaban: angka lebih besar, mis. P25–P35).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang rumus perhitungan VB atau ISO 3685 dari Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kode ISO 513 Bab 3.B ke pemecahan masalah nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggeser ke grade lebih keras ketika masalah sebenarnya adalah chipping akibat getaran.</p>
  </details>
  <details>
  <summary><h3>B. Kapan ganti pelapis (CVD ↔ PVD) tanpa mengganti keluarga material</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kegagalan prematur cukup dengan mengganti teknologi pelapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan transisi CVD→PVD atau PVD→CVD berdasarkan gejala retak termal dan adhesi [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Gejala retak sisir (comb cracks) pada frais/delaminasi tepi → beralih dari CVD ke PVD (tegangan tekan, tipis). Gejala kawah cepat pada pembubutan kontinu kering cepat → beralih dari PVD ke CVD Al₂O₃ tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Comb cracks = retak termal tegak lurus tepi potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit pola gagal: jika retak termal dominan → utamakan PVD TiAlN/AlCrN; jika difusi kawah dominan → utamakan CVD Al₂O₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert frais muka baja menggunakan CVD mulai menunjukkan retak sisir halus setelah 12 menit; mengganti ke grade PVD bertegangan tekan untuk kelas P25 yang sama menggandakan umur mata potong [S-2]. Latihan: Kapan peralihan dari PVD ke CVD lebih menguntungkan? (jawaban: pembubutan kontinu kecepatan tinggi yang menuntut perisai panas Al₂O₃ tebal anti-kawah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ulang parameter reaktor Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pengetahuan fisik Bab 8.A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh pemegang pahat ke keramik padahal cukup berpindah dari CVD ke PVD.</p>
  </details>
  <details>
  <summary><h3>C. Kapan naik kelas dari karbida ke cermet, keramik, atau cBN</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal bahwa batas fisik substrat WC–Co sudah tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan empat indikator bahwa pekerjaan layak ditingkatkan ke material non-karbida [S-4].</p>
  <h4>Poin bahasan</h4><p>Indikator: (1) BUE dan finishing kusam kronis pada baja lunak → cermet; (2) waktu siklus besi tuang/Inconel terhambat v_c rendah pada mesin kaku → Si₃N₄/SiAlON/CR; (3) kekerasan lebih dari 50–55 HRC → CM/cBN; (4) abrasi ekstrem non-ferro lebih dari 12% Si → PCD.</p>
  <h4>Definisi &amp; notasi</h4><p>Upgrade material = kenaikan kelas dari HSS → HC → HT/keramik/cBN/PCD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kondisi prasyarat terpenuhi (daya mesin, rpm, kekakuan cekam) sebelum menaikkan kelas material pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika mesin frais besi tuang hanya berputar 800 rpm (v_c maks 200 m/min), menaikkan kelas dari karbida ke Si₃N₄ tidak memberi manfaat karena mesin tidak sanggup mencapai jendela kecepatan keramik (lebih dari 450 m/min). Latihan: Sebutkan satu prasyarat mesin wajib sebelum naik kelas ke keramik Si₃N₄/CR (jawaban: kecepatan spindel dan daya motor memadai serta kekakuan tinggi).</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi BEQ dibahas rinci pada Buku 75 Bab 15.C.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 15 tentang kompatibilitas mesin.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kelas material ke keramik/cBN pada mesin tua longgar dengan harapan semua masalah otomatis hilang.</p>
  </details>
  <details>
  <summary><h3>D. Peran geometri chipbreaker dan T-land sebelum menyalahkan material</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan masalah geometri pemotongan dari masalah komposisi bahan insert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah kegagalan disebabkan salah pilihan sudut/T-land/chipbreaker, bukan mutu material [S-2].</p>
  <h4>Poin bahasan</h4><p>Geometri finishing tipis (-F) dipakai untuk roughing berat akan selalu patah meski bahannya sangat tangguh; geometri kasar (-R) dipakai untuk finishing ringan akan mendorong gaya radial tinggi dan menimbulkan getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>-F = finishing; -M = medium; -R = roughing (konvensi umum katalog).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist ganda: verifikasi (1) kode geometri chipbreaker sesuai a_p/f aktual dan (2) kode material ISO 513 sesuai benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert HC–P35 (sangat tangguh) tetap rompal di sudut saat dipakai mengasari baja tempa a_p = 4 mm karena chipbreaker yang terpasang adalah tipe finishing ringan (-F) bertepi terlalu tipis. Mengganti ke tipe -R pada grade sama langsung menghentikan patah. Latihan: Sebutkan akibat memakai chipbreaker roughing (-R) pada a_p finishing 0,3 mm (jawaban: geram tidak patah dan gaya dorong tinggi memicu getaran).</p>
  <h4>Batas Cakupan</h4><p>Bentuk spesifik huruf chipbreaker berbeda-beda antar pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum masuk ke syarat mesin dan pemegang pahat di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menilai mutu material insert 'lemah' hanya karena salah memilih tipe chipbreaker finishing untuk pengasaran.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi kartu riwayat uji grade di bengkel</h3></summary>
  <p><strong>Catatan:</strong> Membangun memori teknis internal agar bengkel tidak mengulang uji coba gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang format pencatatan ringkas hasil pengujian perbandingan grade insert.</p>
  <h4>Poin bahasan</h4><p>Kolom inti: tanggal, kode material & HB, operasi, kode insert ISO 1832 + ISO 513, parameter (v_c, f, a_p), mode keausan dominan 10×, umur (pcs/edge), dan catatan keputusan [S-7].</p>
  <h4>Definisi &amp; notasi</h4><p>Trial log = buku catatan pengujian grade alat potong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan foto makro tepi insert aus (10×) untuk setiap uji gagal agar dapat dibandingkan cepat saat mengganti lot material atau vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan riwayat menunjukkan insert keramik SiAlON (<em>RNGN 120400</em>, ISO 1832 [S-7]) mengalami patah tepi setelah 18 komponen pada dinding tipis Inconel 718 (38 HRC) dengan <em>v<sub>c</sub></em> = 260 m/menit, <em>f</em> = 0,25 mm/put, <em>a<sub>p</sub></em> = 1,5 mm; setelah diturunkan ke <em>f</em> = 0,16 mm/put dan sudut masuk roll-in, umur naik ke 34 komponen per tepi [S-4][S-7]. Latihan: buat kolom data wajib pada kartu uji bila sebuah grade baru gagal dini.</p>
  <h4>Batas Cakupan</h4><p>Tidak terikat perangkat lunak PLM khusus.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke aspek sistem pencekaman dan kekakuan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ingatan lisan operator untuk memilih grade insert bagi proyek berulang tahunan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Kesesuaian Mesin, Pemegang Pahat, dan Strategi Pendinginan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menegaskan bahwa material pahat terbaik pun akan gagal jika dipasangkan pada mesin, holder, atau sistem pendingin yang salah.</p>
  <details>
  <summary><h3>A. Syarat daya, rpm, dan kekakuan mesin untuk tiap generasi pahat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan infrastruktur bengkel sanggup mengeluarkan potensi material pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan rpm dan kekakuan mesin bagi HSS, karbida, keramik, cBN, dan PCD [S-1][S-2].</p>
  <h4>Poin bahasan</h4><p>HSS butuh torsi tinggi rpm rendah; karbida butuh keseimbangan daya/kekakuan; keramik & PCD butuh rpm sangat tinggi dan daya besar; cBN butuh presisi runout spindel ultra-rendah (kurang dari 5 µm).</p>
  <h4>Definisi &amp; notasi</h4><p>TIR = Total Indicator Runout (mm/µm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat kecocokan: hitung rpm yang diperlukan untuk v_c minimum material pahat (mis. Si₃N₄ 450 m/min) pada diameter benda kerja Anda sebelum membeli insert.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai PCD Ø8 mm pada mesin yang spindelnya maksimal 4.000 rpm hanya memberi v_c = (π×8×4.000)/1000 ≈ 100 m/min — jauh di bawah zona produktif aluminium 400–1.000 m/min [S-4]. Latihan: Berapa rpm yang dibutuhkan agar end mill PCD Ø10 mm mencapai v_c = 600 m/min? (jawaban: ≈ 19.099 rpm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan daya dan torsi spindel rinci dibahas pada Buku 75 Bab 1.D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seleksi grade Bab 13 dengan realitas peralatan pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan lonjakan produktivitas 3× dari keramik pada mesin konvensional berkecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>B. Presisi tool holder, shim karbida, dan pengaruh runout</h3></summary>
  <p><strong>Catatan:</strong> Melindungi insert getas (keramik/cBN/PCD) dari tegangan lentur akibat dudukan rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pentingnya kerataan dudukan insert, shim karbida, dan torsi kunci baut [S-2].</p>
  <h4>Poin bahasan</h4><p>Kotoran serbuk 0,05 mm di bawah insert keramik/cBN menciptakan titik tumpu lentur yang langsung membelah insert; shim karbida rusak wajib diganti; baut klem harus dikencangkan memakai kunci torsi (torque wrench).</p>
  <h4>Definisi &amp; notasi</h4><p>Shim = pelat tumpu keras di bawah insert; Runout = eksentrisitas putar pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pahat multi-gigi frais, runout lebih dari 0,02 mm membuat satu gigi menanggung beban hampir dua kali lipat dan cepat patah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengganti shim karbida yang gompal akibat kecelakaan lama dan memakai kunci torsi terkalibrasi, umur insert keramik CM naik 2,5× karena bidang tumpu kembali rata sempurna. Latihan: Mengapa baut penjepit insert tidak boleh dikencangkan dengan pipa sambungan ekstra? (jawaban: merusak ulir, melengkungkan dudukan, dan memberi tegangan awal berlebih yang memecahkan insert).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan sistem hidraulik/shrink-fit holder secara detail.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan persyaratan kerataan tool holder ISO 3685 (Buku 75 Bab 5.B).</p>
  <h4>Kesalahan umum</h4><p>Memasang insert cBN baru di atas dudukan kantong holder yang sudah gompal.</p>
  </details>
  <details>
  <summary><h3>C. Panduan pendinginan aman berdasarkan material pahat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan kering vs basah yang berbeda drastis antar material pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan matriks pendinginan aman (kering, MQL, flood) untuk HSS, karbida, cermet, keramik, cBN, dan PCD [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>HSS: flood wajib (cegah temper hilang). Karbida bubut: flood/HPC; frais baja: kering/udara. Cermet: kering atau flood stabil. Al₂O₃/CM/Si₃N₄: kering penuh. CR (SiCw): boleh flood penuh! cBN finishing: kering penuh. PCD Al: flood/MQL; CFRP: kering + vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal shock = pemicu retak utama jika salah pilih coolant pada keramik/cermet/cBN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi kegagalan dan penguncian parameter pasca-retak: (1) hentikan siklus dengan aman dan bersihkan insert menggunakan udara bertekanan rendah; (2) amati tepi potong dengan lup 20×–40× untuk mengklasifikasikan mode keausan dominan (aus sisi, kawah, BUE, retak sisir, atau chipping) [S-4]; (3) bandingkan pola tersebut dengan matriks koreksi (turunkan <em>v<sub>c</sub></em> untuk aus cepat/kawah, naikkan ketangguhan grade untuk chipping); (4) catat perubahan tunggal pada kartu riwayat pahat sebelum melanjutkan uji ulang [S-2][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada satu mesin CNC multi-palet yang berganti dari bor HSS (wajib flood) ke frais keramik Si₃N₄ (wajib kering), program NC harus memuat perintah M09 dan tiupan udara singkat sebelum insert keramik menyentuh benda kerja. Latihan: Sebutkan satu jenis keramik yang aman dan lazim memakai flood coolant (jawaban: keramik diperkuat whisker SiCw / kode CR).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan tangki emulsi dan refraktometer dirujuk ke Buku 75 Bab 10–11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat konduktivitas termal Bab 1.D ke operasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan coolant flood menyala otomatis di seluruh operasi tanpa membedakan antara bor HSS dan insert keramik.</p>
  </details>
  <details>
  <summary><h3>D. Perkakas solid vs insert indexable vs tipped/brazed</h3></summary>
  <p><strong>Catatan:</strong> Memilih arsitektur konstruksi pahat berdasarkan diameter dan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan batas ekonomis konstruksi solid, brazed, dan clamped indexable [S-1].</p>
  <h4>Poin bahasan</h4><p>Solid carbide/HSS dominan di diameter kecil (kurang dari 12–16 mm) karena ruang baut tidak cukup; indexable clamped unggul di diameter sedang–besar (biaya ganti cepat, badan baja tahan lama); brazed/tipped dipakai untuk cBN/PCD atau geometri khusus sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Solid tool = satu batang penuh material potong; Indexable = badan baja dengan insert lepas-pasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangan ukuran: saat D meningkat melampaui ~16–20 mm, biaya satu batang solid karbida melambung sehingga konstruksi insert indexable jauh lebih hemat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill Ø6 mm hampir selalu berupa karbida solid 4-flute karena tidak muat dipasang baut insert, sedangkan frais muka Ø63 mm jauh lebih murah memakai 5–6 insert indexable yang diganti saat aus. Latihan: Mengapa tip cBN umumnya di-braze pada insert karbida? (jawaban: untuk menekan biaya material superkeras sekaligus memanfaatkan ketangguhan badan karbida).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan momen inersia balance tool holder HSK pada putaran lebih dari 20.000 rpm (dibahas di Buku 77).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5, 11, dan 12 dalam keputusan pembelian.</p>
  <h4>Kesalahan umum</h4><p>Membeli end mill karbida solid Ø32 mm untuk pengasaran umum padahal holder indexable jauh lebih ekonomis.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas cekam dan pencegahan kegagalan dini material keras</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pengaruh penjepitan benda kerja terhadap umur insert getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kestabilan cekam dan overhang sebelum menggunakan cermet, keramik, atau cBN [S-2].</p>
  <h4>Poin bahasan</h4><p>Gaya potong dinamis atau slip benda kerja pada cekam langsung menimbulkan kejut yang menghancurkan insert keras. Gunakan rahang cekam lunak (soft jaws) yang dibubut rata serta overhang pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhang ratio = L/D (panjang menjorok dibanding diameter).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan L/D ≤ 3–4 untuk holder baja saat memakai insert keramik/cBN agar getaran mikro tidak merusak tepi potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembubutan dalam baja keras dengan cBN gagal karena getaran pada overhang L/D = 5,5 dengan batang baja. Mengganti ke batang karbida solid (modulus 3× lebih tinggi) langsung menstabilkan potongan. Latihan: Sebutkan alasan mengapa soft jaws sering dipakai untuk finishing cBN/cermet pada benda kerja presisi (jawaban: memperbesar luas kontak pencekaman sehingga runout turun dan kekakuan naik).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum memasuki manajemen biaya dan rantai pasok di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan hubungan kubik lendutan L³ pada Buku 75 Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang benda kerja terlalu menjorok keluar cekam tanpa tailstock saat memotong memakai keramik.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Ekonomi Material Pahat, Total Biaya, dan Pengadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu insinyur dan tim pengadaan memilih grade bukan dari harga beli per kotak, melainkan biaya total per komponen.</p>
  <details>
  <summary><h3>A. Mitos harga insert murah vs biaya per komponen jadi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa insert yang 2× lebih mahal sering menurunkan biaya total pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya per komponen sederhana saat membandingkan insert standar dan insert premium beda material [S-1].</p>
  <h4>Poin bahasan</h4><p>Di banyak pabrik modern, biaya alat potong hanya berkisar 3–6% dari total biaya produksi komponen, sedangkan biaya mesin/operator dan overhead mencapai jauh lebih besar. Menghemat harga insert tapi memperlambat waktu potong 20% adalah kerugian bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>C_tool% = porsi biaya insert terhadap total biaya per komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip pengadaan berbasis nilai (Total Cost of Ownership): bandingkan penghematan menit mesin + pengurangan scrap terhadap selisih harga insert.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert karbida A (2 USD/edge) butuh 3,0 min potong (tarif mesin 1,50 USD/min → 4,50 USD), sementara insert keramik/cBN B (8 USD/edge) memotong dalam 1,5 min (2,25 USD) dengan umur sama 20 pcs/edge. Insert A = 4,60 USD/pcs; Insert B = 2,65 USD/pcs (hemat 42%!) [S-1]. Latihan: Berapa penghematan per 1.000 pcs jika beralih dari Insert A ke B? (jawaban: 1.950 USD).</p>
  <h4>Batas Cakupan</h4><p>Derivasi rumus penuh Gilbert C_u dan T_min berada di Buku 75 Bab 14–15.</p>
  <h4>Keterkaitan</h4><p>Memberi argumen finansial kuat saat mengusulkan kenaikan kelas material pahat.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan keputusan pemilihan grade insert sepenuhnya kepada departemen pembelian yang hanya menawar harga per kotak.</p>
  </details>
  <details>
  <summary><h3>B. Standarisasi stok dan rasionalisasi jumlah grade di gudang</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi modal mati dan risiko salah ambil insert di lantai bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun strategi penyederhanaan stok dengan memilih grade 'general purpose' berjangkauan luas [S-4].</p>
  <h4>Poin bahasan</h4><p>Banyak pabrikan menyediakan grade serbaguna yang mencakup rentang P15–P30 atau M15–M30; membatasi jumlah varian di lemari perkakas menekan biaya inventaris, mencegah salah pasang, dan meningkatkan daya tawar volume pembelian.</p>
  <h4>Definisi &amp; notasi</h4><p>SKU = Stock Keeping Unit (jumlah varian kode insert unik di gudang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan 80/20 gudang perkakas: gunakan 2–3 grade karbida serbaguna untuk ~80% pekerjaan umum, dan sediakan grade spesialis (cermet/keramik/cBN/PCD) hanya untuk komponen bottleneck atau volume tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bengkel memangkas 42 SKU insert bubut baja yang saling tumpang tindih menjadi 8 SKU inti (mis. P15, P25, M20, K15, N10, plus 3 ukuran geometri), memangkas nilai stok gudang 35% dan kesalahan pasang hingga mendekati nol. Latihan: Sebutkan satu risiko mempertahankan terlalu banyak varian grade hampir serupa di rak gudang (jawaban: modal terikat, risiko salah pasang oleh operator, dan kesulitan mencapai volume diskon).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan safety stock EOQ secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan teknis Bab 13 dengan manajemen operasional.</p>
  <h4>Kesalahan umum</h4><p>Memesan grade khusus untuk setiap proyek kecil 10 pcs sehingga rak penuh sisa kotak insert tak terpakai.</p>
  </details>
  <details>
  <summary><h3>C. Uji coba komparatif adil antar pemasok alat potong</h3></summary>
  <p><strong>Catatan:</strong> Menghindari klaim pemasaran sepihak dengan protokol uji terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan pembandingan dua grade berbeda merek untuk aplikasi yang sama.</p>
  <h4>Poin bahasan</h4><p>Kunci kondisi identik: lot benda kerja, mesin, holder, coolant, dan kriteria akhir umur (mis. VB = 0,30 mm); ukur tidak hanya jumlah pcs/edge, tetapi juga kecepatan potong aman, kualitas permukaan R_a, dan konsistensi antar 3 kali replikasi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Cost-per-part = biaya total per komponen saat uji vendor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan hanya menguji 1 mata potong; selalu uji minimal 3 tepi untuk membedakan kualitas nyata dari keberuntungan acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat Vendor A mengklaim insert barunya bertahan 2× lebih lama di benda kerja yang berbeda lot (lebih lunak), insinyur meminta uji ulang berdampingan di batang uji 1045 yang sama agar perbandingannya adil. Latihan: Sebutkan dua parameter uji yang wajib dikunci saat membandingkan dua merek insert (jawaban: kekerasan lot benda kerja dan kriteria akhir keausan VB/R_a).</p>
  <h4>Batas Cakupan</h4><p>Protokol uji laboratorium lengkap merujuk ISO 3685 (Buku 75 Bab 5).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kartu riwayat uji Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah kecepatan potong dan jenis insert sekaligus saat melakukan uji vendor.</p>
  </details>
  <details>
  <summary><h3>D. Waspada insert tiruan (counterfeit) dan mutu bahan baku</h3></summary>
  <p><strong>Catatan:</strong> Mengenali risiko teknis dan K3 akibat pembelian insert murah tak jelas sumbernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi ciri umum ketidakkonsistenan insert palsu dan dampaknya pada proses otomatis.</p>
  <h4>Poin bahasan</h4><p>Insert tiruan kerap memakai substrat WC berpori tanpa kendali ukuran butir, lapisan tipis tidak merata, serta toleransi dimensi buruk yang membuat ukuran berubah saat indeks insert baru [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Repeatability = kemampuan posisi ujung potong kembali persis saat insert diindeks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi keaslian: beli dari distributor resmi, periksa konsistensi warna/marking laser, dan cek pergeseran diameter pertama saat mengindeks insert baru di mesin CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian ke insert murah non-resmi menyebabkan variasi diameter 0,06 mm setiap kali insert diindeks sehingga operator kehilangan waktu untuk melakukan sentuh-ulang offset tiap kali ganti tepi. Latihan: Mengapa ketidakkonsistenan dimensi insert sangat berbahaya pada lini pemesinan otomatis malam hari? (jawaban: dapat memicu scrap massal atau tabrakan/patah pahat tanpa pengawasan).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dampak rekayasa mutu, bukan prosedur hukum merek dagang.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke keandalan dan keamanan produksi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membeli insert 'diskon 70%' tanpa sertifikasi mutu untuk pemotongan komponen kritis.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pengasahan ulang vs sekali pakai (disposable)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan daur ulang/regrind menghemat biaya pada solid carbide, HSS, dan PCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelayakan ekonomis regrinding end mill solid karbida dan bor dibandingkan membeli baru [S-1].</p>
  <h4>Poin bahasan</h4><p>End mill solid karbida Ø10–20 mm biasanya dapat diasah ulang (dan dilapisi ulang PVD) 2–4 kali dengan biaya ~30–45% harga baru, sementara insert kecil indeksable umumnya sekali pakai lalu didaur ulang serbuknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Regrind + Recoat = asah ulang geometri lalu pelapisan ulang PVD.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat ekonomis regrind: biaya asah + lapis ulang harus jauh di bawah harga baru dan toleransi diameter sedikit mengecil masih dapat dikompensasi di program CNC (wear/radius comp).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: End mill solid karbida Ø16 mm seharga 80 USD diasah ulang dan dilapisi ulang PVD dengan biaya 28 USD (35% harga baru), menghemat 52 USD per siklus untuk 3 kali regrind. Latihan: Apa syarat mutlak agar end mill solid hasil regrind tetap menghasilkan ukuran kantong akurat di CNC? (jawaban: ukur diameter aktual baru dan perbarui kompensasi radius pahat D di kontrol CNC).</p>
  <h4>Batas Cakupan</h4><p>Perlu dicatat bahwa lapisan CVD tidak dapat dilapiskan ulang mudah pada karbida bekas pakai.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka bahasan keberlanjutan serta daur ulang tungsten di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kembali end mill hasil regrind dengan diameter menyusut 0,3 mm tanpa memperbarui offset radius di mesin CNC.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Keberlanjutan, Daur Ulang Tungsten, dan Tren Hijau</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau kelangkaan bahan baku kritis (W dan Co), proses daur ulang karbida bekas, serta pergeseran menuju pemesinan tanpa limbah.</p>
  <details>
  <summary><h3>A. Mengapa tungsten (W) dan kobalt (Co) termasuk bahan baku kritis</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan geopolitik dan lingkungan di balik nilai jual tinggi skrap karbida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketergantungan industri pahat pada pasokan W/Co global dan pentingnya pemisahan skrap karbida [S-2].</p>
  <h4>Poin bahasan</h4><p>Cadangan tungsten dan kobalt terkonsentrasi di sedikit negara, dengan dampak penambangan tinggi dan fluktuasi harga tajam. Karbida bekas mengandung 80–90%+ WC bernilai ekonomi jauh lebih tinggi daripada skrap baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Critical Raw Materials (CRM) = bahan baku strategis berisiko pasokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Praktik bengkel wajib: pisahkan kotak skrap karbida (insert bekas, end mill patah) dari geram baja/aluminium agar dapat dijual kembali ke program buy-back vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel menengah yang mengumpulkan 50 kg insert karbida bekas per tahun dapat menukarkannya melalui skema daur ulang vendor untuk memotong biaya pembelian insert baru secara nyata sekaligus menekan jejak karbon tambang. Latihan: Mengapa insert karbida bekas dilarang dibuang ke tong skrap baja biasa? (jawaban: mengandung tungsten dan kobalt langka bernilai tinggi yang mencemari lelehan baja dan hilang dari rantai daur ulang).</p>
  <h4>Batas Cakupan</h4><p>Harga pasar skrap WC/Co berubah mengikuti indeks komoditas global.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesadaran biaya siklus hidup Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampur insert cermet, keramik, HSS, dan karbida dalam satu ember skrap sehingga nilai beli kembali anjlok.</p>
  </details>
  <details>
  <summary><h3>B. Proses daur ulang karbida: metode seng (zinc) dan kimia</h3></summary>
  <p><strong>Catatan:</strong> Mengenal secara ringkas bagaimana insert bekas kembali menjadi serbuk WC murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan prinsip dasar daur ulang fisik (zinc process) dan daur ulang kimia pada karbida semen [S-2].</p>
  <h4>Poin bahasan</h4><p>Metode seng: lelehan seng menembus pengikat Co sehingga insert hancur menjadi serbuk daur ulang (reclaimed WC–Co) tanpa memisahkan unsur kimia — hemat energi untuk grade umum. Metode kimia: oksidasi/pelarutan untuk menghasilkan serbuk WC sangat murni setara bahan tambang baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Zinc recycling = proses pemisahan mekanis-termal dengan uap seng.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan cepat: daur ulang menghemat energi dan emisi karbon secara signifikan dibanding menambang serta memurnikan bijih tungsten baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Insert karbida bekas dari program buy-back pabrikan diproses ulang melalui metode kimia menghasilkan serbuk APT/WC murni yang siap dipakai mencetak insert generasi terbaru tanpa kehilangan performa [S-2]. Latihan: Sebutkan satu keuntungan utama metode daur ulang seng dibanding metode kimia (jawaban: konsumsi energi lebih rendah dan proses lebih ringkas).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa pabrik hidrometalurgi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan lingkaran tertutup (circular economy) dari metalurgi serbuk Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap insert hasil daur ulang kimia pasti memiliki mutu lebih rendah daripada bijih baru.</p>
  </details>
  <details>
  <summary><h3>C. Dampak material pahat terhadap pengurangan limbah coolant</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemajuan pelapisan dan keramik dengan pemesinan kering ramah lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pelapisan TiAlN/AlCrN, Al₂O₃, keramik Si₃N₄, dan cBN memungkinkan pengurangan coolant [S-2][S-4].</p>
  <h4>Poin bahasan</h4><p>Material pahat tahan panas tinggi mengizinkan pemotongan kering atau MQL sehingga menekan ribuan liter limbah emulsi B3 setiap tahun, meningkatkan kebersihan bengkel, dan menurunkan biaya energi pompa coolant.</p>
  <h4>Definisi &amp; notasi</h4><p>Dry machining = pemesinan tanpa cairan pendingin; MQL = pelumasan kuantitas minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi terpadu: saat menghitung manfaat beralih ke grade tahan panas untuk dry machining, masukkan penghematan biaya pengolahan limbah coolant (Buku 75 Bab 11.B).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti frais baja dari karbida tua ber-coolant ke grade PVD AlTiN kering sekaligus menghemat biaya pembuangan emulsi dan menghilangkan retak kejut termal pada tepi potong [S-2]. Latihan: Sebutkan dua material pahat yang memang secara alami mendukung pemotongan kering (jawaban: keramik Si₃N₄/Al₂O₃ dan cBN untuk hard turning).</p>
  <h4>Batas Cakupan</h4><p>Tidak semua operasi (mis. lubang dalam aluminium) dapat langsung dijadikan kering.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 15.C dengan arah tren industri di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kering pada material HSS suhu rendah demi mengejar label hijau tanpa mengganti material pahat.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif pengikat bebas kobalt dan riset pengurangan unsur langka</h3></summary>
  <p><strong>Catatan:</strong> Meninjau inovasi akademik dan industri untuk mengganti pengikat Co pada WC dan cBN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan alasan K3/lingkungan mendorong riset pengikat alternatif (Ni, Fe, Fe–Ni–Al) bagi karbida semen [S-2].</p>
  <h4>Poin bahasan</h4><p>Debu kobalt (Co) memiliki perhatian kesehatan kerja (potensi iritasi/toksisitas pernapasan) dan kelangkaan pasokan akibat lonjakan permintaan baterai kendaraan listrik. Riset terus mengembangkan pengikat Ni–Cr dan Fe-aluminida berkinerja setara.</p>
  <h4>Definisi &amp; notasi</h4><p>Binderless / Co-free carbide = karbida tanpa pengikat kobalt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspada K3: operator bengkel dilarang menggerinda kering insert WC–Co tanpa ekstraktor debu lokal dan masker sesuai MSDS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel perkakas selalu menggerinda karbida dalam kondisi basah (emulsi/oli gerinda khusus) dengan ekstraktor debu untuk mencegah inhalasi aerosol kobalt oleh teknisi pengasah. Latihan: Sebutkan dua faktor pendorong riset penggantian pengikat kobalt pada karbida semen (jawaban: persaingan pasokan dengan industri baterai dan pertimbangan kesehatan/K3 debu kobalt).</p>
  <h4>Batas Cakupan</h4><p>Teknologi komersial pengikat non-Co untuk produksi massal masih terus berkembang.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan tanggung jawab K3 dengan pengamatan tren material masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menggerinda patah ujung insert karbida secara kering di gerinda bangku terbuka tanpa ventilasi debu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa pemilahan dan keselamatan limbah pahat bengkel</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan operasional praktis bagi kepala bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun SOP pemilahan empat wadah terpisah untuk skrap perkakas bekas.</p>
  <h4>Poin bahasan</h4><p>Wadah 1: Karbida solid & insert WC–Co (nilai jual tinggi). Wadah 2: HSS & baja perkakas. Wadah 3: Insert cBN/PCD (program khusus re-tip/daur ulang). Wadah 4: Keramik rusak (non-daur ulang WC).</p>
  <h4>Definisi &amp; notasi</h4><p>Segregasi skrap = pemisahan limbah berdasarkan komposisi kimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata kelola bengkel berbasis prinsip segregasi material WC–Co versus HSS dan keramik pada [S-2]: (1) sediakan minimal tiga wadah logam tertutup berlabel jelas (karbida WC–Co, HSS/baja perkakas, dan limbah khusus keramik/PCD); (2) pisahkan insert retak/pecah memakai penjepit atau sarung tangan tahan sayat untuk mencegah luka tepi tajam; (3) tempatkan wadah jauh dari percikan cairan pendingin agar nilai daur ulang tungsten-kobalt tetap tinggi; (4) timbang dan serahkan ke pengumpul daur ulang atau limbah industri berizin sesuai jadwal berkala bengkel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengelompokan 4 wadah rapi dengan penimbangan bulanan meningkatkan nilai pengembalian skrap karbida bengkel hingga hampir 100% tanpa potongan penalti kontaminasi keramik atau baja. Latihan: Mengapa insert keramik Al₂O₃ tidak boleh dimasukkan ke wadah daur ulang karbida? (jawaban: mengontaminasi proses peleburan/kimia WC dan menurunkan nilai beli skrap).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum bab sintesis akhir dan transisi ke Buku 77 (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori material dengan tata kelola bengkel bersih.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan insert aus berserakan di lantai atau masuk ke dalam tumpukan geram mesin.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Tren Masa Depan, dan Jembatan ke Buku 77</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta material alat potong dalam satu panduan keputusan serta mengantar pembaca menuju strategi pemesinan berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Panduan keputusan satu halaman: dari HSS hingga PCD</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ringkasan operasional cepat untuk seluruh enam keluarga material pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan alur seleksi 6 langkah saat merancang perkakas untuk komponen baru [S-3][S-4].</p>
  <h4>Poin bahasan</h4><p>Langkah: (1) petakan benda kerja ke grup ISO 513 (P/M/K/N/S/H) & kekerasan; (2) cek sifat potongan (kontinu vs terputus) & kekakuan mesin; (3) periksa batas rpm/daya; (4) pilih keluarga utama (HSS/HC/HT/Keramik/cBN/PCD); (5) pilih pelapis (PVD/CVD) & geometri chipbreaker; (6) tetapkan strategi pendinginan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur seleksi: ISO 513 → Kekakuan → rpm/Daya → Material Pahat → Pelapis/Geometri → Coolant.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ringkasan ini bersama checklist penetapan parameter Buku 75 Bab 20.A sebelum merilis program CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas: Komponen blok mesin Al-Si 14% volume 20.000 pcs/tahun → ISO N → kontinu kaku → rpm spindel tinggi tersedia → pilih PCD (DP–N01) → flood/MQL [S-3][S-4]. Latihan: Rute keputusan apa yang menghasilkan pilihan BH-cBN? (jawaban: besi tuang kelabu kecepatan tinggi atau baja keras lebih dari 55 HRC dengan potongan terputus).</p>
  <h4>Batas Cakupan</h4><p>Menjadi ringkasan akhir seluruh Bab 1–17 tanpa menambah materi baru.</p>
  <h4>Keterkaitan</h4><p>Menutup secara terpadu seluruh isi Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung memilih kode insert komersial tanpa memverifikasi grup ISO 513 dan kekakuan mesin.</p>
  </details>
  <details>
  <summary><h3>B. Arah riset masa depan: tekstur laser, pelapisan cerdas, dan hibrida</h3></summary>
  <p><strong>Catatan:</strong> Mengamati inovasi permukaan dan material generasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan konsep surface texturing laser, pelapis adaptif suhu tinggi (self-lubricating), dan insert aditif [S-2].</p>
  <h4>Poin bahasan</h4><p>Tekstur alur mikro laser di bidang rake yang menyimpan pelumas/mengurangi luas kontak geram; lapisan nano-komposit yang membentuk film oksida licin otomatis di atas 800 °C; dan pencetakan 3D badan holder berkanal pendingin internal mendekati tepi potong.</p>
  <h4>Definisi &amp; notasi</h4><p>LST = Laser Surface Texturing; AM = Additive Manufacturing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kesiapan teknologi (TRL): utamakan inovasi yang sudah teruji secara ekonomis dan tersedia luas di katalog resmi sebelum menggunakannya pada lini produksi kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemegang pahat bubut cetak 3D dengan saluran pendingin internal terarah (tekanan 70 bar tepat di bawah geram pada pemesinan Ti-6Al-4V) mampu menurunkan temperatur zona potong dan memperpanjang umur pahat sekitar 30–50% dibandingkan nozel eksternal konvensional [S-2][S-4]. Latihan: jelaskan keunggulan geometris saluran melengkung cetak 3D dibanding pengeboran lurus konvensional.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gambaran tren tingkat pengantar, bukan detail parameter laser femtodetik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif evolusi dari Bab 2 hingga masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua inovasi makalah laboratorium otomatis tersedia murah untuk produksi massal.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali batasan ilmu material pahat terhadap strategi proses</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa mengganti material pahat saja tidak cukup bila strategi lintasan CAM keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sinergi antara material pahat canggih (Buku 76) dan strategi pemotongan dinamis (Buku 77) [S-1].</p>
  <h4>Poin bahasan</h4><p>Bahkan end mill karbida PVD terbaik pun akan cepat patah jika disuruh memotong alur penuh (100% engagement) dalam baja keras; dengan strategi trochoidal/HSM (Buku 77), pahat yang sama mampu memotong 3–5× lebih cepat dan lebih awet.</p>
  <h4>Definisi &amp; notasi</h4><p>HSM/HSC = High-Speed Machining/Cutting; Engagement = sudut kontak pahat–benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola pikir holistik: optimasi sejati menggabungkan parameter tepat (Buku 75), material pahat tepat (Buku 76), dan lintasan CAM/dinamika mesin tepat (Buku 77).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat memotong kantong dalam baja paduan P20, beralih dari slot penuh ke lintasan trochoidal berlebar radial tipis memungkinkan end mill karbida PVD AlTiN yang sama bekerja pada kecepatan dan umur jauh lebih tinggi. Latihan: Bila material pahat sudah optimal namun produktivitas kantong tetap mentok karena panas dan getaran, buku mana yang menjadi langkah lanjutan? (jawaban: Buku 77).</p>
  <h4>Batas Cakupan</h4><p>Detail rumus ketebalan geram trochoidal dan diagram stability lobe disimpan untuk Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus ke Buku 77 di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4><p>Berharap satu insert super-mahal dapat menebus kesalahan strategi pemotongan alur penuh yang kasar.</p>
  </details>
  <details>
  <summary><h3>D. Matriks troubleshooting terpadu lintas material pahat (HSS hingga PCD)</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis diagnosis cepat empat kegagalan klasik pemesinan ke tindakan koreksi berbasis kelas material ISO 513.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis gejala kegagalan chatter, BUE, keausan kawah (crater), dan thermal shock serta memilih langkah koreksi lintas material pahat dari HSS hingga PCD [S-1][S-4].</p>
  <h4>Poin bahasan</h4><p>Pemetaan gejala ke penyebab dominan; perbedaan tindakan koreksi antara HSS, karbida semen, keramik, CBN, dan PCD; hierarki koreksi (parameter potong terlebih dahulu sebelum mengganti grade lebih mahal) [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4><p><em>VB</em>: keausan tepi sisi (mm); <em>KT</em>: kedalaman kawah muka garuk (mm); <em>BUE</em>: penumpukan material benda kerja di ujung potong [S-1][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur diagnosis 4 langkah: (1) tentukan gejala utama (suara chatter, permukaan kasar akibat BUE, kawah panas di bidang rake, atau retak sisir tegak lurus tepi); (2) cek apakah material pahat cocok dengan kelompok ISO benda kerja [S-3]; (3) koreksi parameter operasi sesuai tabel (turunkan <em>v<sub>c</sub></em> atau perbaiki pendinginan); (4) hanya naikkan kelas grade ke lebih keras/tangguh bila langkah (2) dan (3) sudah optimal [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kasus terpadu: (a) <em>BUE pada aluminium N</em> dengan karbida dilapisi TiAlN → ganti ke karbida polos dipoles/DLC atau PCD + MQL; (b) <em>retak sisir pada frais baja P</em> dengan banjir emulsi → hentikan emulsi dan beralih ke kering/udara tekan serta grade PVD [S-4]; (c) <em>chatter pada finishing baja keras H</em> → perpendek overhang terlebih dahulu sebelum mengganti CBN. Latihan: susun koreksi untuk keausan kawah cepat saat membubut baja paduan dengan karbida grade P25.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan ekonomis laju produksi biaya minimum (lihat Blueprint Buku 75.md) atau parameter trokoidal HSM (lihat Blueprint Buku 77.md).</p>
  <h4>Keterkaitan</h4><p>Menyintesis aplikasi Bab 4–12 dan melengkapi penutup manajemen perkakas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli insert CBN atau PCD mahal untuk mengatasi chatter yang sebenarnya disebabkan oleh penjepitan benda kerja kendur.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Buku 77: Pemesinan Berkecepatan Tinggi (HSM)</h3></summary>
  <p><strong>Catatan:</strong> Menutup Blueprint Buku 76 dengan mengantar pembaca ke puncak produktivitas CNC modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana seluruh keluarga material pahat yang telah dikuasai dipakai di era HSM/HSC.</p>
  <h4>Poin bahasan</h4><p>Ringkasan koneksi: HSM memanfaatkan putaran tinggi, a_e kecil, a_p besar, serta strategi trochoidal yang hanya dimungkinkan oleh substrat karbida submikron HF, pelapisan PVD tahan oksidasi tinggi (AlTiN/AlCrN), cBN, dan PCD yang seimbang (balance G2.5).</p>
  <h4>Definisi &amp; notasi</h4><p>G2.5 = standar keseimbangan dinamis tool holder kecepatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persiapan membaca Buku 77: pastikan konsep ukuran butir WC, tegangan tekan PVD, dan ketahanan kejut termal sudah dipahami mantap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penutup: Pada aluminium dirgantara, kombinasi end mill PCD seimbang (Buku 76) dan strategi HSM pada 24.000 rpm (Buku 77) melahirkan laju pelepasan material ribuan cm³/min tanpa melampaui batas suhu [S-4]. Latihan: Sebutkan dua syarat material pahat untuk operasi HSM kering baja keras (jawaban: substrat karbida submikron tangguh dan pelapis PVD tahan oksidasi tinggi seperti AlTiN/AlCrN).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail kalkulasi lintasan trochoidal agar fokus Buku 76 tetap murni.</p>
  <h4>Keterkaitan</h4><p>Menutup secara tuntas seluruh 18 bab Blueprint Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengadopsi rpm HSM tanpa memeriksa apakah material pahat dan pelapisan mendukung suhu serta keseimbangan dinamis.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Sumber Primer</h2>
<ol>
<li><strong>[S-1]</strong> Groover, M. P. (2020). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (ed. ke-7). Hoboken, NJ: John Wiley &amp; Sons. (Dasar klasifikasi material pahat, indeks machinability AISI B1112, kekerasan panas, ketangguhan retak, HSS, karbida semen, keramik, CBN, dan PCD).</li>
<li><strong>[S-2]</strong> Kalpakjian, S., &amp; Schmid, S. R. (2020). <em>Manufacturing Engineering and Technology</em> (ed. ke-8). Pearson. (Metalurgi bubuk karbida WC-Co, pelapisan CVD/PVD, sifat fisik-termal material pahat, dan panduan aplikasi per material benda kerja).</li>
<li><strong>[S-3]</strong> ISO. (2012). <em>ISO 513:2012(E) — Classification and application of hard cutting materials for metal removal with defined cutting edges — Designation of the main groups and groups of application</em>. Jenewa: International Organization for Standardization. Diakses dari <a href="https://cdn.standards.iteh.ai/samples/59932/d271ad516f744c8ca6782f6b4772bf87/ISO-513-2012.pdf">https://cdn.standards.iteh.ai/samples/59932/d271ad516f744c8ca6782f6b4772bf87/ISO-513-2012.pdf</a>.</li>
<li><strong>[S-4]</strong> Sandvik Coromant. (t.t.). <em>Cutting tool materials</em>. Knowledge Base — Materials. Diakses dari <a href="https://www.sandvik.coromant.com/en-gb/knowledge/materials/cutting-tool-materials">https://www.sandvik.coromant.com/en-gb/knowledge/materials/cutting-tool-materials</a>.</li>
<li><strong>[S-5]</strong> CuttingToolsAI. (t.t.). <em>ISO 513 Material Groups Chart</em> (referensi sekunder pelengkap visual). Diakses dari <a href="https://cuttingtoolsai.eu/material/">https://cuttingtoolsai.eu/material/</a>.</li>
<li><strong>[S-6]</strong> Machally. (2026). <em>ISO 513 Material Groups Explained</em> (referensi sekunder pelengkap kontekstual). Diakses dari <a href="https://machally.com/us/blog/iso-513-material-groups-explained/">https://machally.com/us/blog/iso-513-material-groups-explained/</a>.</li>
<li><strong>[S-7]</strong> ISO. (2017). <em>ISO 1832:2017(E) — Indexable inserts for cutting tools — Designation</em> (ed. ke-6). Jenewa: International Organization for Standardization. Diakses dari <a href="https://cdn.standards.iteh.ai/samples/69202/2c2fc914eec64de0a093ca7175749223/ISO-1832-2017.pdf">https://cdn.standards.iteh.ai/samples/69202/2c2fc914eec64de0a093ca7175749223/ISO-1832-2017.pdf</a>.</li>
</ol>
