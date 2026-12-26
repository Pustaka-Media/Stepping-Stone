<h1>Blueprint Buku 11: Kapasitor dan Kondensator dengan Dielektrik</h1>

<p><strong>Bidang:</strong> 03. FISIKA<br>
<strong>Cabang:</strong> 02. Elektromagnetisme<br>
<strong>Rumpun:</strong> Elektromagnetisme dalam Bahan Dielektrik dan Magnetik<br>
<strong>Nomor / Identitas Buku:</strong> No. 66 (Buku 11 pada rumpun)<br>
<strong>Target Pembaca:</strong> Mahasiswa fisika dan teknik elektro tingkat sarjana awal–menengah, perancang rangkaian elektronika dan sistem daya, serta praktisi laboratorium.<br>
<strong>Prasyarat:</strong> Kalkulus diferensial-integral, vektor dasar, hukum Gauss dan elektrostatika dasar (Buku 10 atau setara untuk teori polarisasi mikroskopis).<br>
<strong>Cakupan Utama:</strong> Kapasitansi berbagai geometri, syarat batas dielektrik berlapis, efek tepi (fringing field), energi dan gaya pada dielektrik, rangkaian RC dan paradoks dua kapasitor, permitivitas kompleks dan rugi dielektrik, model ESR/ESL/SRF, konduktivitas bocor dan relaksasi muatan, tembus listrik, teknologi kapasitor keramik/MLCC, film polimer swasembuh, elektrolit aluminium/tantalum, superkapasitor (EDLC), aplikasi filter/decoupling/PFC/pulsa, serta karakterisasi LCR/VNA dan standar IEC 60384-1.</p>

<details>
<summary><h2>Peta Keterkaitan dengan Buku Tetangga</h2></summary>
<p>Buku ini memfokuskan pembahasan pada fisika, pemodelan rangkaian nyata, teknologi dielektrik, dan aplikasi kapasitor/kondensator. Teori polarisasi mikroskopis dan model Clausius–Mossotti dibahas mendalam di <em>Buku 10 (Bahan Dielektrik: Polaritas dan Respons)</em>; fenomena feroelektrik, domain, histeresis P–E, dan piezoelektrik lanjutan berada di <em>Buku 12 (Ferroelektrik dan Piezoelektrik: Bahan dengan Memori)</em>; sedangkan sifat magnetik bahan, histeresis inti, superkonduktor, induktor, dan transformator diteruskan ke <em>Buku 13–17</em>.</p>
</details>

<h2>Daftar Bab Buku 11</h2>

<details>
<summary><h2>Bab 1: Peta Kapasitor dan Peran Dielektrik dalam Sistem Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kedudukan Buku 11 di antara teori polarisasi bahan (Buku 10), ferroelektrik/piezoelektrik (Buku 12), dan komponen magnetik (Buku 13–17), serta memperkenalkan parameter kerja utama kapasitor nyata berdasarkan standar IEC 60384-1.</p>
  <details>
  <summary><h3>A. Kedudukan Buku 11 dalam Rumpun Bahan Dielektrik dan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan komponen kapasitor nyata terhadap buku teori bahan di sebelahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan Buku 11 dari teori polarisasi mikroskopis (Buku 10) dan domain ferroelektrik bermemori (Buku 12).</p>
  <h4>Poin bahasan</h4><p>Perjalanan dari polarisasi molekuler (Buku 10) menuju perangkat penyimpan muatan dan energi listrik (Buku 11); batas terhadap histeresis ferroelektrik/piezoelektrik (Buku 12) dan komponen induktif magnetik (Buku 13–17).</p>
  <h4>Definisi &amp; notasi</h4><p>C kapasitansi (F); Q muatan bebas (C); V beda potensial antar-elektroda (V); ε_r permitivitas relatif (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan empat kolom (fokus fisis, besaran utama, skala komponen, nomor buku) untuk memetakan sebuah permasalahan kapasitor ke buku yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Desain bank kapasitor DC-link 400 V berbahan film polipropilena untuk inverter surya berada penuh di Buku 11, sedangkan analisis loop P–E kristal BaTiO₃ murni merupakan cakupan Buku 12. <strong>Latihan:</strong> Tentukan buku mana yang paling tepat untuk: (i) perhitungan efek bias DC pada MLCC X7R, (ii) penurunan rumus Clausius-Mossotti, dan (iii) pemodelan rugi histeresis inti ferit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan mikroskopis suseptibilitas listrik maupun polarisabilitas atom (Buku 10).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 10 dan rumpun Elektrostatika. Fondasi untuk Bab 2–18. Sumber: Ho2010, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua fenomena kapasitor berbahan keramik harus dibahas dengan teori domain ferroelektrik lengkap, padahal banyak analisis rangkaian cukup memakai parameter makroskopis ε_r(V,T).</p>
  </details>
  <details>
  <summary><h3>B. Definisi Kapasitansi dan Koefisien Geometri</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kapasitansi sebagai rasio muatan bebas terhadap beda potensial yang semata ditentukan geometri dan bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan C = Q/V untuk sistem dua konduktor dan membuktikan independensi C terhadap besar tegangan pada dielektrik linier.</p>
  <h4>Poin bahasan</h4><p>Sistem dua konduktor bermuatan +Q dan −Q; independensi C terhadap V pada medium linier isotropik; satuan farad (1 F = 1 C/V) dan rentang praktis pF hingga kF.</p>
  <h4>Definisi &amp; notasi</h4><p>C = Q/V (F); ε₀ = 8,8541878×10⁻¹² F/m; Q muatan bebas pada elektroda positif (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri muatan bebas +Q dan −Q pada kedua konduktor. 2) Hitung medan D dan E memakai hukum Gauss atau Laplace. 3) Evaluasi V = −∫ E·dl dari pelat negatif ke positif lalu hitung C = Q/V.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kapasitor menyimpan muatan bebas Q = 250 μC ketika diberi tegangan V = 50 V; kapasitansinya C = 250×10⁻⁶ / 50 = 5,0 μF. <strong>Latihan:</strong> Jika tegangan pada kapasitor linier tersebut dinaikkan menjadi 120 V, hitung muatan baru yang tersimpan dan buktikan rasio Q/V tidak berubah.</p>
  <h4>Batas Cakupan</h4><p>Definisi statis Q/V perlu diperluas menjadi kapasitansi diferensial dQ/dV pada bahan dielektrik tak-linier seperti keramik Kelas 2 (Bab 12C).</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur hitung wajib di seluruh Bab 2 dan Bab 4. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitansi sebuah kapasitor ideal bergantung pada besar tegangan atau arus yang mengalir; pada medium linier C murni fungsi geometri dan permitivitas.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Fungsi Utama Bahan Dielektrik di Antara Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kapasitor praktis hampir selalu diisi bahan dielektrik padat, cair, atau lapisan oksida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran dielektrik dalam (1) menaikkan kapasitansi oleh faktor ε_r, (2) menahan kuat medan tinggi E_bd, dan (3) menjaga jarak fisik d tetap.</p>
  <h4>Poin bahasan</h4><p>Perbandingan vakum vs dielektrik (C = ε_r C₀); pengurangan medan internal E = E₀/ε_r pada Q tetap; dukungan mekanis jarak elektroda sub-mikrometer; peningkatan rapat energi maksimum ½ε₀ε_r E_bd².</p>
  <h4>Definisi &amp; notasi</h4><p>C₀ kapasitansi vakum (F); ε_r permitivitas relatif; E_bd kuat tembus dielektrik (MV/m); figure of merit energi ε_r E_bd².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua bahan dielektrik menggunakan metrik rapat energi maksimum u_max = ½ε₀ ε_r E_bd² sebelum memilih bahan untuk kapasitor tegangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Polipropilena (ε_r = 2,2; E_bd = 600 MV/m) memiliki u_max = 3,51×10⁶ J/m³, sedangkan udara kering (ε_r = 1,0; E_bd = 3 MV/m) hanya u_max = 39,8 J/m³ — selisih hampir 10⁵ kali lipat. <strong>Latihan:</strong> Hitung u_max untuk mika (ε_r = 6,0; E_bd = 100 MV/m) dan bandingkan terhadap polipropilena di atas.</p>
  <h4>Batas Cakupan</h4><p>Nilai E_bd praktis komponen selalu lebih kecil daripada kuat tembus intrinsik karena cacat mikro, suhu, dan margin derating (Bab 11E).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis kuat tembus di Bab 11 dan perbandingan teknologi di Bab 12–15. Sumber: Kao2004, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengejar ε_r tertinggi tanpa melihat E_bd; bahan ber-ε_r sangat tinggi sering kali memiliki tegangan tembus rendah atau rugi dielektrik besar.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi dan Standar Spesifikasi Kapasitor (IEC 60384-1)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter dasar lembar data kapasitor menurut standar internasional IEC 60384-1 edisi 2021.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode parameter utama pada spesifikasi kapasitor tetap: C_R, toleransi, U_R, tan δ, R_ins, dan kategori iklim.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan IEC 60384-1:2021 (Ed. 6.0): kapasitansi pengenal C_R, tegangan pengenal U_R, faktor disipasi tan δ, resistansi isolasi R_ins, arus bocor, serta rentang suhu kategori (mis. 55/125/56).</p>
  <h4>Definisi &amp; notasi</h4><p>C_R kapasitansi pengenal (F); U_R tegangan kerja DC pengenal (V); tan δ tangen sudut rugi; R_ins resistansi isolasi (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca nilai C_R dan toleransi (±1% hingga +80%/−20%). 2) Pastikan tegangan operasi ≤ U_R setelah derating. 3) Verifikasi batas tan δ dan R_ins pada suhu uji.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor 10 μF ±10%, U_R = 50 V, kategori 55/125/56 berarti dapat beroperasi antara −55 °C hingga +125 °C dengan kapasitas terjamin antara 9,0 μF dan 11,0 μF pada kondisi standar 20 °C. <strong>Latihan:</strong> Tentukan batas atas dan bawah kapasitansi yang sah untuk kapasitor film 470 nF dengan kode toleransi J (±5%) dan M (±20%).</p>
  <h4>Batas Cakupan</h4><p>Aturan pengujian khusus tiap teknologi (MLCC, film, elektrolit, EDLC) diatur dalam standar sektoral IEC 60384-8/-9/-21/-22 dan IEC 62391-2.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan bahasa rekayasa untuk Bab 12–15 dan Bab 18. Sumber: IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kode tegangan pengenal U_R DC berlaku langsung untuk tegangan puncak AC gelombang sinus tanpa memeriksa derating frekuensi dan pemanasan arus riak.</p>
  </details>
  <details>
  <summary><h3>E. Peta Sejarah dan Evolusi Teknologi Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perkembangan dari botol Leyden abad ke-18 hingga superkapasitor karbon berpori modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat lompatan besar teknologi kapasitor dan parameter kunci yang ditingkatkan di tiap era.</p>
  <h4>Poin bahasan</h4><p>Botol Leyden (1745) berbasis kaca; kapasitor kertas/minyak akhir abad ke-19; pengembangan keramik BaTiO₃ (1940-an) dan elektrolit aluminium/tantalum; metallized polypropylene swasembuh; EDLC karbon nanostruktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi gravimetrik (Wh/kg) dan volumetrik (J/cm³); kepadatan daya (W/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga sumbu perbandingan (kapasitansi, tegangan tembus, rapat daya) untuk menempatkan tiap generasi teknologi pada peta evolusi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dibanding botol Leyden (~1 nF, beberapa kV), satu kapasitor MLCC 0603 modern (10 μF, 6,3 V) menaikkan kapasitansi sebesar 10⁴ kali lipat sekaligus memangkas volume hingga lebih dari 10⁶ kali lipat. <strong>Latihan:</strong> Bandingkan estimasi rapat energi (J/cm³) antara botol Leyden (1 nF, 10 kV, volume ~500 cm³) dan superkapasitor (100 F, 2,7 V, volume ~30 cm³).</p>
  <h4>Batas Cakupan</h4><p>Uraian historis bersifat ringkas untuk konteks; detail mekanisme bahan dikupas di Bab 12–15.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar Bab 1 sebelum memulai perhitungan geometri kapasitansi di Bab 2. Sumber: Ho2010, SimonGogotsi2008.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran fisik kapasitor selalu berbanding lurus dengan nilai kapasitansi; ketebalan dielektrik d dan permitivitas ε_r berpengaruh jauh lebih drastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kapasitansi Geometri Dasar dalam Vakum dan Dielektrik Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus tertutup kapasitansi untuk lima geometri klasik (pelat sejajar, koaksial, bola konsentris, dua kawat sejajar, dan bola terisolasi) dengan mengandaikan dielektrik homogen linier tanpa efek tepi.</p>
  <details>
  <summary><h3>A. Kapasitor Pelat Sejajar Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi rumus standar kapasitor pelat sejajar berdielektrik homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan C = ε₀ε_r A/d memakai hukum Gauss dan mengevaluasi ketelitiannya pada dimensi mikro.</p>
  <h4>Poin bahasan</h4><p>Asumsi medan homogen E = σ_f/(ε₀ε_r) di dalam pelat; perhitungan beda potensial V = E d; peran luas elektroda A dan ketebalan d; pemisahan jelas antara muatan bebas σ_f dan muatan terikat σ_b.</p>
  <h4>Definisi &amp; notasi</h4><p>A luas tumpang-tindih elektroda (m²); d jarak pisah pelat (m); σ_f = Q/A rapat muatan bebas (C/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan hukum Gauss pada kotak silinder yang menembus satu permukaan pelat untuk memperoleh D = σ_f. 2) Gunakan E = D/(ε₀ε_r). 3) Integrasikan V = E d dan susun C = Q/V.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pelat sejajar berluas A = 10 cm² (10⁻³ m²) dan jarak d = 0,10 mm (10⁻⁴ m) menghasilkan C₀ = 88,54 pF di vakum; bila diisi kaca ε_r = 4,5, kapasitansi naik menjadi C = 398,44 pF. <strong>Latihan:</strong> Berapa luas elektroda yang diperlukan untuk membuat kapasitor pelat sejajar 1,0 μF memakai film polipropilena (ε_r = 2,2) berketebalan d = 5,0 μm?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi (*fringing field*) yang baru dianalisis dan dikoreksi pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Bentuk geometri dasar yang dipakai untuk dielektrik berlapis di Bab 4A–4B. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ketebalan d dalam milimeter dan luas A dalam sentimeter persegi tanpa konversi ke meter sebelum memasukkan ε₀ dalam SI.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitor Silinder Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kapasitansi per satuan panjang kabel koaksial dan elektroda silindris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung C/L = 2πε₀ε_r / ln(b/a) serta mengevaluasi lokasi medan listrik maksimum di permukaan konduktor dalam.</p>
  <h4>Poin bahasan</h4><p>Simetri silindris pada jari-jari dalam a dan luar b; variasi medan E(r) = λ/(2πε₀ε_r r); optimasi rasio b/a = e ≈ 2,718 untuk meminimalkan medan maksimum pada V dan b tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>a jari-jari konduktor dalam (m); b jari-jari dalam selubung luar (m); L panjang kabel (m); λ = Q/L (C/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pakai hukum Gauss silinder berjari-jari r (a < r < b) untuk D(r) = λ/(2πr). 2) Integrasikan E(r) dari a ke b untuk mendapatkan V. 3) Susun C/L = λ/V.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kabel koaksial polietilena (ε_r = 2,3) dengan a = 1,0 mm dan b = 3,5 mm memiliki kapasitansi per meter C/L = 2π×8,854×10⁻¹²×2,3 / ln(3,5) = 102,14 pF/m. <strong>Latihan:</strong> Pada tegangan kerja 10 kV untuk kabel di atas, hitung besar medan listrik maksimum di permukaan konduktor dalam (r = a) dan di selubung luar (r = b).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek ujung pada panjang kabel terhingga dan ketebalan lapisan semikonduktif pengatur medan.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada desain kabel tegangan tinggi berlapis di Bab 4D. Sumber: PurcellMorin2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Memakai logaritma basis 10 (log₁₀) alih-alih logaritma natural (ln) pada rumus 2πε₀ε_r / ln(b/a).</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Bola Konsentris</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kapasitansi dua kulit bola konduktif sepusat berdielektrik seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung C = 4πε₀ε_r ab/(b − a) dan membuktikan limit b − a ≪ a kembali ke rumus pelat sejajar.</p>
  <h4>Poin bahasan</h4><p>Simetri bola dengan jari-jari dalam a dan luar b; profil E(r) = Q/(4πε₀ε_r r²); limit jarak tipis d = b − a → A = 4πa² sehingga C ≈ ε₀ε_r A/d; limit b → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>a jari-jari bola dalam (m); b jari-jari bola luar (m); d = b − a tebal ruang dielektrik (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan hukum Gauss bola di a < r < b. 2) Evaluasi V = [Q/(4πε₀ε_r)](1/a − 1/b). 3) Susun C = Q/V = 4πε₀ε_r ab/(b − a).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua kulit bola konsentris di udara dengan a = 2,0 cm dan b = 5,0 cm memiliki C = 4π×8,854×10⁻¹² × (0,02×0,05)/0,03 = 3,709 pF. <strong>Latihan:</strong> Buktikan bahwa ketika a = 10,0 cm dan b = 10,1 cm (d = 1,0 mm), selisih hasil rumus bola konsentris terhadap aproksimasi pelat sejajar ε₀(4πa²)/d hanya sekitar 1%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dua konduktor konsentris sempurna; bola eksentrik memerlukan metode bayangan atau fungsi harmonik khusus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum geometri klasik dan dasar perhitungan kapasitansi diri di Bab 2E. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Lupa memfaktorkan (1/a − 1/b) = (b − a)/(ab) sehingga menulis rumus terbalik (b − a)/(ab) di pembilang.</p>
  </details>
  <details>
  <summary><h3>D. Dua Silinder Sejajar (Saluran Transmisi Dua Kawat)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitansi per satuan panjang dari dua kawat silindris paralel yang dipisahkan jarak s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus eksak C/L = πε₀ε_r / arcosh(s/(2a)) dan aproksimasi kawat tipis s ≫ a.</p>
  <h4>Poin bahasan</h4><p>Konsep dua garis muatan bayangan; penentuan posisi garis muatan ekuivalen terhadap permukaan ekipotensial silinder; reduksi arcosh(s/2a) ≈ ln(s/a) saat s ≫ a.</p>
  <h4>Definisi &amp; notasi</h4><p>a jari-jari masing-masing kawat (m); s jarak pusat-ke-pusat antar kawat (m); syarat s > 2a.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rasio s/(2a). 2) Evaluasi arcosh(s/2a) = ln[s/(2a) + √((s/2a)² − 1)]. 3) Hitung C/L = πε₀ε_r / arcosh(s/2a).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua kawat tembaga paralel di udara berjari-jari a = 0,50 mm dengan jarak pusat s = 10,0 mm (s/2a = 10) memiliki arcosh(10) = 2,993 sehingga C/L = 9,29 pF/m. <strong>Latihan:</strong> Hitung kapasitansi per meter jika ruang antar dua kawat tersebut dibungkus isolasi PVC dengan ε_r = 3,5 (aproksimasi homogen penuh).</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak membutuhkan medium homogen tak terhingga; pada kabel pasangan terpilin berjaket tipis hanya sebagian garis medan berada dalam isolasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke analisis kapasitansi parasit jalur sejajar PCB di Bab 5D. Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus aproksimasi ln(s/a) ketika s hanya sedikit lebih besar daripada 2a sehingga mengabaikan efek kedekatan permukaan konduktor.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitansi Diri Konduktor Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep kapasitansi satu benda konduktif terhadap referensi potensial nol di tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi diri bola C = 4πε₀ε_r R dan menafsirkan relevansinya pada masalah elektrostatika tubuh manusia serta ESD.</p>
  <h4>Poin bahasan</h4><p>Limit b → ∞ pada Bab 2C; definisi potensial absolut V(∞) = 0; model kapasitansi tubuh manusia (*Human Body Model*, HBM ~ 100 pF) dalam pengujian pelepasan muatan statis (ESD).</p>
  <h4>Definisi &amp; notasi</h4><p>R jari-jari bola terisolasi (m); C_diri = 4πε₀ε_r R (F).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Set batas luar b → ∞ pada bola konsentris. 2) Evaluasi C_diri = 4πε₀ε_r R. 3) Gunakan Q = C_diri V untuk menaksir energi muatan statis ½C_diri V².</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Bola konduktif seukuran Bumi (R = 6,371×10⁶ m) di ruang hampa hanya memiliki kapasitansi diri C_diri = 708,7 μF — lebih kecil dari banyak kapasitor elektrolit di catu daya komputer. <strong>Latihan:</strong> Hitung berapa energi (dalam mJ) yang tersimpan pada kapasitansi tubuh manusia model HBM (100 pF) saat terisi tegangan statis 8,0 kV.</p>
  <h4>Batas Cakupan</h4><p>Kapasitansi diri nyata di dalam ruangan selalu lebih besar karena adanya kopling kapasitif ke dinding dan lantai (ground).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan pemahaman syarat batas antarmuka dielektrik di Bab 3. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konduktor terisolasi memiliki kapasitansi nol karena hanya ada satu benda; referensi keduanya adalah kulit bola di tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Syarat Batas Medan D dan E pada Antarmuka Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan aturan peralihan komponen medan listrik E dan pergeseran listrik D di perbatasan dua bahan dielektrik berbeda — fondasi wajib bagi kapasitor berlapis dan rongga udara.</p>
  <details>
  <summary><h3>A. Kontinuitas Komponen Tangensial Medan Listrik (E_∥)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa komponen sejajar permukaan dari medan E tidak pernah melompat melintasi batas dua dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan E_{1,∥} = E_{2,∥} memakai sifat konservatif medan elektrostatik ∮ E·dl = 0.</p>
  <h4>Poin bahasan</h4><p>Pemilihan loop persegi panjang tipis melintasi antarmuka (tinggi h → 0, panjang L); pembatalan kontribusi sisi pendek; konsekuensi bagi beda potensial di sepanjang perbatasan.</p>
  <h4>Definisi &amp; notasi</h4><p>E_{1,∥}, E_{2,∥} komponen medan listrik sejajar bidang antarmuka (V/m); t̂ vektor satuan tangensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat loop tipis melintasi batas bahan 1 dan bahan 2. 2) Terapkan ∮ E·dl = 0 dan biarkan tinggi h → 0. 3) Dapatkan (E_{1,∥} − E_{2,∥}) L = 0 → E_{1,∥} = E_{2,∥}.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika medan listrik dalam kaca (ε_{r1} = 4,5) memiliki komponen tangensial E_{1,∥} = 200 V/m di dekat batas menuju udara (ε_{r2} = 1,0), maka tepat di sisi udara nilai E_{2,∥} tetap 200 V/m. <strong>Latihan:</strong> Jelaskan mengapa syarat kontinuitas E_{∥} tetap berlaku meskipun terdapat rapat muatan permukaan bebas σ_f ≠ 0 di antarmuka.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada elektrostatika dan batas kuasistatis; dalam gelombang elektromagnetik berfrekuensi tinggi, ia tetap sah karena ∂B/∂t terhingga pada loop h → 0.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menganalisis kapasitor dielektrik paralel di Bab 4B. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan listrik E selalu berubah sebesar faktor ε₁/ε₂ di kedua arah komponen; hanya komponen normal E_⊥ yang melompat.</p>
  </details>
  <details>
  <summary><h3>B. Kontinuitas Komponen Normal Pergeseran Listrik (D_⊥)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan lompatan komponen normal vektor D akibat rapat muatan permukaan bebas σ_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan D_{1,⊥} − D_{2,⊥} = σ_f serta menentukan perbandingan medan normal E_{2,⊥}/E_{1,⊥} = ε_{r1}/ε_{r2} saat σ_f = 0.</p>
  <h4>Poin bahasan</h4><p>Kotak Gauss tipis melintasi antarmuka; penekanan bahwa hukum Gauss untuk D hanya melibatkan muatan bebas σ_f; lonjakan medan E_⊥ di dalam bahan ber-ε_r lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>D = ε₀ε_r E (C/m²); n̂ vektor normal dari bahan 2 ke bahan 1; σ_f rapat muatan bebas antarmuka (C/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan ∮ D·dA = Q_free,enc pada kotak Gauss tipis. 2) Ambil limit tebal kotak h → 0. 3) Untuk isolator sempurna tanpa muatan bebas (σ_f = 0), set ε_{r1} E_{1,⊥} = ε_{r2} E_{2,⊥}.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Medan listrik normal E_{1,⊥} = 1,0 MV/m berada di dalam epoksi (ε_{r1} = 4,0) dan menembus rongga udara tipis (ε_{r2} = 1,0, σ_f = 0); medan di dalam udara melonjak menjadi E_{2,⊥} = 4,0 MV/m — melampaui kuat tembus udara! <strong>Latihan:</strong> Jika antarmuka menyimpan muatan bebas terperangkap σ_f = 8,85×10⁻⁶ C/m², hitung selisih E_{1,⊥} − E_{2,⊥} bila kedua sisi berupa udara.</p>
  <h4>Batas Cakupan</h4><p>Di antarmuka dielektrik nyata berkonduktivitas tak nol, akumulasi muatan bebas ruang (Maxwell-Wagner, Bab 10C) dapat membentuk σ_f ≠ 0 saat tegangan DC diterapkan lama.</p>
  <h4>Keterkaitan</h4><p>Kunci utama untuk menganalisis pembagian tegangan kapasitor seri di Bab 4A dan peluahan parsial di Bab 11D. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa D_⊥ melompat bila ada σ_f ≠ 0, atau salah meletakkan faktor ε_r sehingga memprediksi medan di rongga udara lebih kecil dari medan di bahan padat.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Refraksi Garis Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat batas tangensial dan normal menjadi hukum pembelokan sudut garis medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut datang/bias garis medan memakai tan θ₁ / tan θ₂ = ε_{r1} / ε_{r2}.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi E₁ dan E₂ memakai sudut θ terhadap garis normal; pembagian E_{1,∥}/E_{1,⊥} oleh E_{2,∥}/E_{2,⊥}; pembelokan garis menjauhi normal saat memasuki bahan ber-ε_r lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>θ₁, θ₂ sudut vektor E terhadap garis normal permukaan (rad atau derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis E_{1,∥} = E₁ sinθ₁ dan E_{1,⊥} = E₁ cosθ₁. 2) Terapkan E_{1,∥} = E_{2,∥} dan ε_{r1}E_{1,⊥} = ε_{r2}E_{2,⊥}. 3) Bagi kedua persamaan untuk mendapatkan tan θ₁ / tan θ₂ = ε_{r1} / ε_{r2}.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Garis medan datang dari udara (ε_{r1} = 1,0) pada sudut θ₁ = 30° menuju permukaan keramik (ε_{r2} = 10,0); maka tan θ₂ = 10 × tan 30° = 5,774 sehingga θ₂ = 80,2° (membelok sangat landai di dalam keramik). <strong>Latihan:</strong> Hitung sudut θ₁ di dalam udara apabila garis medan di dalam kaca (ε_{r2} = 5,0) terukur membentuk sudut θ₂ = 60° terhadap garis normal.</p>
  <h4>Batas Cakupan</h4><p>Hukum refraksi ini berlaku untuk garis medan elektrostatik di antarmuka tanpa muatan bebas; berbeda dari hukum Snell gelombang cahaya yang bergantung pada √ε_r.</p>
  <h4>Keterkaitan</h4><p>Membantu memvisualisasikan distribusi medan di sekitar isolator berlekuk dan celah kapasitor. Sumber: Zangwill2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Tertukar dengan hukum Snell optika (sin θ₁/sin θ₂ = n₂/n₁); untuk medan elektrostatik digunakan fungsi tangen dan perbandingan linier ε_r.</p>
  </details>
  <details>
  <summary><h3>D. Muatan Terikat Permukaan (σ_b) pada Antarmuka Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rapat muatan polarisasi terikat yang muncul di permukaan dielektrik yang berhadapan dengan elektroda atau dielektrik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung σ_b = P·n̂ = ε₀(ε_r − 1) E_⊥ dan menunjukkan perannya dalam melemahkan medan internal pada Q tetap.</p>
  <h4>Poin bahasan</h4><p>Definisi polarisasi P = ε₀ χ_e E; hubungan σ_b = P·n̂; perbandingan σ_b terhadap σ_f di batas elektroda-dielektrik σ_b = −σ_f (1 − 1/ε_r); antarmuka antar dua dielektrik berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>P vektor polarisasi (C/m²); χ_e = ε_r − 1 suseptibilitas listrik; σ_b rapat muatan terikat (C/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung E_⊥ di dalam dielektrik dari D/ε. 2) Evaluasi P_⊥ = ε₀(ε_r − 1) E_⊥. 3) Tentukan tanda σ_b sesuai arah normal keluar n̂ dari bahan dielektrik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor pelat sejajar diisi mika (ε_r = 6,0) dengan rapat muatan bebas pada elektroda σ_f = +6,0 μC/m². Medan dalam mika menghasilkan σ_b = −6,0(1 − 1/6) = −5,0 μC/m², sehingga muatan neto efektif di antarmuka hanya +1,0 μC/m². <strong>Latihan:</strong> Hitung rapat muatan terikat neto yang muncul tepat di bidang batas antara lapisan polietilena (ε_{r1} = 2,3) dan keramik (ε_{r2} = 10) jika D_⊥ = 1,0×10⁻⁵ C/m².</p>
  <h4>Batas Cakupan</h4><p>Rapat muatan terikat volume ρ_b = −∇·P bernilai nol pada dielektrik homogen linier tanpa variasi suhu atau gradien komposisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 10 dengan perubahan medan E pada kapasitor berlapis di Bab 4. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan terikat σ_b dapat mengalir bebas keluar melalui kabel seperti muatan bebas σ_f.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Penyisipan Dielektrik: Kondisi Q Tetap vs V Tetap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perubahan E, D, σ_f, dan C ketika dielektrik dimasukkan dalam kondisi sirkuit terbuka versus terhubung baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi secara kuantitatif apakah besaran E, D, V, Q, C, dan U naik, turun, atau tetap pada kedua kondisi batas.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan lengkap (terputus dari baterai: Q tetap, D tetap, E turun ε_r×, V turun ε_r×, U turun ε_r×; terhubung baterai: V tetap, E tetap, D naik ε_r×, Q naik ε_r×, U naik ε_r×).</p>
  <h4>Definisi &amp; notasi</h4><p>Q₀, V₀, E₀, U₀ besaran awal di vakum; C = ε_r C₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi terlebih dahulu apakah elektroda terisolasi (Q konstan) atau tersambung ke sumber tegangan ideal (V konstan) sebelum mengevaluasi perubahan D, E, dan energi U.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor 100 pF terisi 100 V (Q₀ = 10 nC, U₀ = 0,50 μJ) lalu dilepas dari baterai; penyisipan dielektrik ε_r = 5 menaikkan C menjadi 500 pF, menurunkan V menjadi 20 V, dan menurunkan energi tersimpan menjadi 0,10 μJ. <strong>Latihan:</strong> Ulangi perhitungan di atas jika baterai 100 V tetap terhubung saat dielektrik ε_r = 5 dimasukkan, dan hitung berapa kerja yang dipasok baterai.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk dielektrik linier tanpa rugi histeresis ataupun konduktivitas bocor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting untuk penurunan gaya elektrostatik penyisipan dielektrik di Bab 6C–6D. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Bingung mengapa energi kapasitor berkurang pada Q tetap dan bertambah pada V tetap; pada Q tetap gaya isap melakukan kerja mekanis keluar sistem, sedangkan pada V tetap baterai ikut memasok kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dielektrik Berlapis: Konfigurasi Seri, Paralel, dan Gradien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan syarat batas Bab 3 untuk memecahkan struktur dielektrik berlapis datar maupun silindris serta dielektrik bergradien permitivitas kontinu, termasuk bahaya konsentrasi medan listrik di lapisan tipis ber-ε_r rendah.</p>
  <details>
  <summary><h3>A. Lapisan Dielektrik Sejajar Pelat (Konfigurasi Seri)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kapasitansi total untuk dua atau lebih lapisan dielektrik yang tersusun tegak lurus terhadap garis medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung C_tot = ε₀ A / Σ(d_i / ε_{r,i}) dan memverifikasi kesetaraannya dengan kapasitor terhubung seri.</p>
  <h4>Poin bahasan</h4><p>Kesamaan D_⊥ di tiap lapisan (bila σ_f = 0 di antarmuka); penjumlahan beda potensial V = Σ E_i d_i; identifikasi bahwa satu lapisan udara tipis pun mampu memangkas kapasitansi total secara drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>d_i tebal lapisan ke-i (m); ε_{r,i} permitivitas relatif lapisan ke-i; C_i = ε₀ε_{r,i} A/d_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan D₁ = D₂ = ... = Q/A. 2) Evaluasi V = (Q/ε₀A) Σ(d_i/ε_{r,i}). 3) Tulis 1/C_tot = Σ(1/C_i).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor pelat A = 10 cm² diisi keramik d₂ = 1,0 mm (ε_r = 100) namun memiliki celah udara d₁ = 0,10 mm (ε_r = 1,0); maka Σ(d_i/ε_{r,i}) = 1,1×10⁻⁴ m sehingga C_tot = 80,49 pF (jauh di bawah C₂ = 885,4 pF!). <strong>Latihan:</strong> Hitung persentase penurunan kapasitansi total jika celah udara setebal hanya 10 μm terbentuk di antara elektroda dan pelat keramik ε_r = 1000 berketebalan 1,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Mengandaikan antarmuka bebas muatan ruang terperangkap σ_f = 0 (berlaku pada AC atau saat baru diberi tegangan).</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil Bab 3B dan menjadi dasar perhitungan pembagian tegangan di Bab 4C. Sumber: Griffiths2013, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai ε_r secara rata-rata aritmetika biasa ketika lapisan sebenarnya tersusun seri tegak lurus medan.</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Dielektrik Sejajar Garis Medan (Konfigurasi Paralel)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kapasitansi total ketika dua bahan dielektrik mengisi porsi luas elektroda yang berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung C_tot = (ε₀/d) Σ(ε_{r,i} A_i) dan membuktikan kesetaraannya dengan kapasitor terhubung paralel.</p>
  <h4>Poin bahasan</h4><p>Kesamaan komponen tangensial E_∥ = V/d di seluruh lapisan; penjumlahan muatan bebas Q_tot = Σ σ_{f,i} A_i; pembagian rapat muatan bebas proporsional terhadap ε_{r,i}.</p>
  <h4>Definisi &amp; notasi</h4><p>A_i luas bagian dielektrik ke-i (m²); d jarak pelat seragam (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan E₁ = E₂ = V/d. 2) Hitung Q_i = ε₀ε_{r,i}(A_i/d)V. 3) Jumlahkan C_tot = Σ C_i.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor A = 20 cm², d = 0,50 mm terbagi dua sama luas: setengah udara (ε_r = 1,0) dan setengah polipropilena (ε_r = 2,2); C_tot = 17,71 + 38,96 = 56,67 pF. <strong>Latihan:</strong> Hitung perbandingan rapat muatan bebas σ_{f,2}/σ_{f,1} pada permukaan pelat logam di atas bahan polipropilena dibanding di atas udara.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi medan seragam mengabaikan gangguan fringing tipis tepat di sepanjang garis batas vertikal kedua bahan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan syarat batas Bab 3A dan menjadi model dasar saat sepotong dielektrik sebagian masuk ke pelat di Bab 6D. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus rata-rata harmonis (seri) untuk lapisan yang membentang penuh dari pelat bawah ke pelat atas.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian Tegangan Tak Merata dan Risiko Tembus Lapisan Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya klasik saat tegangan total tampak aman tetapi lapisan ber-ε_r rendah menanggung hampir seluruh medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_i dan E_i di masing-masing lapisan seri serta menguji kondisi E_i < E_{bd,i}.</p>
  <h4>Poin bahasan</h4><p>Rumus pembagi tegangan V_i = V · (d_i/ε_{r,i}) / Σ(d_k/ε_{r,k}); rasio kuat medan E₁/E₂ = ε_{r2}/ε_{r1}; efek fatal celah udara atau rongga dalam isolasi keramik.</p>
  <h4>Definisi &amp; notasi</h4><p>V_i jatuh tegangan lapisan ke-i (V); E_i = V_i/d_i kuat medan lapisan ke-i (V/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung penyebut efektif d_ef = Σ(d_k/ε_{r,k}). 2) Evaluasi E_i = V/(ε_{r,i} d_ef). 3) Bandingkan tiap E_i terhadap kuat tembus E_{bd,i}.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada pasangan udara 0,10 mm (ε_r = 1) dan keramik 1,0 mm (ε_r = 100) dengan V = 1000 V, tegangan di udara melonjak ke V₁ = 909,1 V (E₁ = 9,09 MV/m > E_{bd,udara} 3 MV/m!), sementara keramik hanya menanggung V₂ = 90,9 V (E₂ = 90,9 kV/m). <strong>Latihan:</strong> Tentukan tegangan total maksimum V_max yang dapat diterapkan pada pasangan udara-keramik di atas sebelum celah udara mulai mengalami tembus listrik.</p>
  <h4>Batas Cakupan</h4><p>Setelah lapisan udara tembus, seluruh tegangan 1000 V berpindah ke lapisan keramik yang selanjutnya berisiko tembus berantai.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan mekanisme peluahan parsial di dalam rongga padat pada Bab 11D. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Membagi tegangan total berdasarkan rasio ketebalan d_i saja tanpa memasukkan faktor 1/ε_{r,i}.</p>
  </details>
  <details>
  <summary><h3>D. Dielektrik Berlapis Silindris (Grading Kapasitif Kabel HV)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip pembagian medan seri pada geometri koaksial tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi medan E(r) pada dua lapisan silindris konsentris (r₁ < r₂ < r₃) untuk meratakan tegangan maksimum.</p>
  <h4>Poin bahasan</h4><p>Konstanta D(r) = λ/(2πr); strategi *capacitive grading* dengan memilih ε_{r1} > ε_{r2} (lapisan dalam berpermitivitas lebih tinggi) agar medan puncak di r₁ dan r₂ seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>r₁ jari-jari konduktor, r₂ batas antar-dielektrik, r₃ selubung luar; E₁(r₁)/E₂(r₂) = (ε_{r2} r₂)/(ε_{r1} r₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi V = [λ/(2πε₀)][ln(r₂/r₁)/ε_{r1} + ln(r₃/r₂)/ε_{r2}]. 2) Hitung E₁(r₁) dan E₂(r₂). 3) Pilih ε_{r1}/ε_{r2} sedemikian agar keduanya tidak melampaui E_bd masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kabel koaksial r₁ = 5 mm, r₂ = 10 mm, r₃ = 20 mm, penyisipan lapisan dalam ε_{r1} = 4,0 dan luar ε_{r2} = 2,0 membuat rasio puncak medan E₁(r₁)/E₂(r₂) = (2×10)/(4×5) = 1,0 — keduanya persis merata! <strong>Latihan:</strong> Hitung penurunan nilai medan listrik maksimum di r = r₁ untuk tegangan 50 kV dibanding kabel homogen berbahan tunggal ε_r = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Grading kapasitif efektif untuk tegangan AC; pada tegangan DC pembagian medan jangka panjang ditentukan oleh konduktivitas listrik σ(r) (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Memperluas geometri Bab 2B ke rekayasa isolasi tegangan tinggi nyata. Sumber: Kuffel2000, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan bahan ber-ε_r tinggi di lapisan luar, yang justru memperparah konsentrasi medan listrik di permukaan konduktor dalam r₁.</p>
  </details>
  <details>
  <summary><h3>E. Dielektrik Bergradien Permitivitas Kontinu ε_r(x)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus ketika permitivitas berubah mulus sepanjang arah tebal d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi dan distribusi medan untuk profil ε_r(x) linear atau eksponensial memakai integral 1/C = (1/ε₀A) ∫ dx/ε_r(x).</p>
  <h4>Poin bahasan</h4><p>Kontinuitas D_x = Q/A di seluruh 0 ≤ x ≤ d; profil linear ε_r(x) = ε₁ + (ε₂ − ε₁)x/d; pembandingan terhadap nilai rata-rata aritmetika dan geometris.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_r(x) fungsi permitivitas kontinu sepanjang x; d tebal total (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis E(x) = Q/[ε₀ A ε_r(x)]. 2) Integrasikan V = ∫₀^d E(x) dx. 3) Pecahkan C = ε₀ A / ∫₀^d [dx/ε_r(x)].</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk dielektrik bergradien linear dari ε₁ = 2,0 ke ε₂ = 8,0 (A = 10 cm², d = 1,0 mm), integral ∫ dx/ε_r(x) = d ln(8/2)/(8 − 2) = 0,231 d, sehingga C = 38,32 pF (lebih kecil dari rata-rata aritmetika ε_avg = 5,0 yang memberi 44,27 pF). <strong>Latihan:</strong> Hitung kapasitansi jika profil gradien berbentuk eksponensial ε_r(x) = ε₁ exp[αx] dengan ε₁ = 2,0 dan ε_r(d) = 8,0.</p>
  <h4>Batas Cakupan</h4><p>Model 1D mengasumsikan gradien hanya bergantung pada x dan seragam pada bidang pelat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4A dan menjadi pendekatan halus bagi lapisan multifungsi modern. Sumber: Griffiths2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Mengganti integral ∫ dx/ε_r(x) dengan d/ε_avg tanpa sadar bahwa rata-rata harmonis selalu lebih kecil daripada rata-rata aritmetika (ketidaksamaan AM-HM).</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Lapisan Berlapis terhadap Rangkaian Kapasitor Ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kapan pemodelan pelat berlapis boleh direduksi ke diagram rangkaian seri-paralel sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rangkaian ekivalen kapasitor seri-paralel dari geometri blok majemuk dan mengenali batas validitasnya.</p>
  <h4>Poin bahasan</h4><p>Aturan pemotongan bidang ekipotensial imajiner; contoh blok majemuk gabungan seri dan paralel; galat akibat mengabaikan pembelokan medan di sudut batas antarmuka.</p>
  <h4>Definisi &amp; notasi</h4><p>C_eq kapasitansi ekivalen (F); bidang ekipotensial imajiner.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambarkan blok majemuk dielektrik. 2) Identifikasi bagian yang searah dan tegak lurus pelat. 3) Uji apakah urutan pengelompokan (seri-dulu vs paralel-dulu) memberi selisih besar — selisih besar menandakan perlunya solusi numerik Laplace.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Blok gabungan yang memiliki setengah atas berisi bahan A+B dan setengah bawah bahan C memiliki batas atas dan bawah berbeda saat dianalisis sebagai seri-paralel dibanding paralel-seri ketika ε_A ≠ ε_B. <strong>Latihan:</strong> Hitung batas atas (potongan paralel) dan batas bawah (potongan seri) untuk kapasitor d = 1,0 mm, A = 10 cm² dengan tiga kuadran ε_r = 2 dan satu kuadran ε_r = 8.</p>
  <h4>Batas Cakupan</h4><p>Untuk akurasi tinggi pada batas majemuk tak simetris, metode elemen hingga (FEM) diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi jembatan menuju pembahasan distorsi tepi di Bab 5. Sumber: PurcellMorin2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan lempeng konduktor tipis imajiner di perbatasan dua bahan tanpa memeriksa apakah permukaan tersebut benar-benar ekipotensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Efek Fringing Field dan Metode Koreksi Tepi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah penyimpangan kapasitor nyata dari rumus ideal akibat pembelokan garis medan di tepi elektroda, beserta solusi analitik Kirchhoff, teknik guard ring, dan kapasitansi parasit PCB.</p>
  <details>
  <summary><h3>A. Kegagalan Rumus Pelat Sejajar pada Rasio d/L Tidak Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif mengapa rumus C₀ = ε₀A/d selalu meremehkan kapasitansi pelat terhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir besar koreksi fringing relatif ΔC/C₀ berdasarkan rasio d/L atau d/R.</p>
  <h4>Poin bahasan</h4><p>Kehadiran muatan tambahan di tepi dan bagian belakang elektroda; batas sah d/L ≪ 1; penaksiran orde pertama ΔC/C₀ ~ (d/L) ln(L/d).</p>
  <h4>Definisi &amp; notasi</h4><p>L sisi pelat persegi (m); R jari-jari pelat bundar (m); ΔC = C_nyata − C₀ kelebihan kapasitansi tepi (F).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio aspek d/L. 2) Bila d/L < 0,01, galat biasanya < 3%. 3) Bila d/L ≥ 0,05, wajib gunakan koreksi Kirchhoff atau simulasi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua cakram bundar berjari-jari R = 5,0 cm dengan jarak d = 1,0 cm (d/R = 0,20) memiliki C₀ = 6,95 pF, namun koreksi tepi Kirchhoff menaikkan kapasitansi aktual hingga sekitar 20% lebih besar. <strong>Latihan:</strong> Tentukan rasio jarak d terhadap jari-jari R maksimum bila desain sensor kapasitif menuntut galat fringing di bawah 2% tanpa guard ring.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri datar terbuka di ruang bebas tanpa selubung logam ground dekat.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2A dan memotivasi rumus koreksi tepi Bab 5B serta guard ring Bab 5C. Sumber: Jackson1999, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koreksi tepi mengurangi kapasitansi; karena adanya jalur tambahan garis medan melengkung, C_nyata selalu lebih besar daripada C₀.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Analitik Kirchhoff untuk Pelat Bundar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus klasik Kirchhoff yang diperoleh melalui metode pemetaan konformal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus Kirchhoff untuk menghitung kapasitansi dua cakram bundar sejajar berjari-jari R dan jarak d.</p>
  <h4>Poin bahasan</h4><p>Rumus Kirchhoff C = C₀ [1 + (d/(πR))(ln(16πR/d) − 1)] untuk pelat tipis di udara; perbandingan terhadap kasus dielektrik mengisi ruang antar pelat saja vs seluruh ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>R jari-jari pelat bundar (m); d jarak pisah (m); C₀ = ε₀ π R²/d.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung C₀ = ε₀ π R²/d. 2) Evaluasi faktor koreksi K = 1 + (d/(πR))[ln(16πR/d) − 1]. 3) Kalikan C = K C₀.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk R = 5,0 cm dan d = 5,0 mm (d/R = 0,10), C₀ = 13,91 pF dan K = 1 + (0,10/π)[ln(160π) − 1] = 1,166, menghasilkan C = 16,22 pF (koreksi +16,6%). <strong>Latihan:</strong> Bandingkan nilai C_Kirchhoff dengan C₀ untuk pelat bundar berjari-jari R = 5,0 cm pada jarak sangat rapat d = 0,50 mm.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengandaikan ketebalan pelat sangat tipis (t ≪ d) dan berada di medium homogen.</p>
  <h4>Keterkaitan</h4><p>Memberikan tolok ukur analitik bagi simulasi numerik di Bab 5E. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Kirchhoff untuk pelat persegi secara langsung tanpa mengganti jari-jari efektif atau memakai koreksi tepi persegi.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Cincin Pelindung (Guard Ring) untuk Pengukuran Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana elektroda cincin konsentris sepotensial meluruskan medan di area ukur pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang geometri guard ring (celah g dan lebar w) guna menghilangkan galat fringing pada pengukuran permitivitas ε_r bahan.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja elektroda ukur pusat dikelilingi guard ring berpotensial sama; koreksi celah efektif g/2; syarat lebar guard ring w ≥ 2d–3d untuk mengisolasi efek tepi luar.</p>
  <h4>Definisi &amp; notasi</h4><p>r_1 jari-jari elektroda ukur (m); g lebar celah pemisah ke guard ring (m); r_ef = r₁ + g/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur potensial guard ring sama persis dengan elektroda ukur. 2) Ukur arus hanya dari elektroda pusat. 3) Gunakan jari-jari efektif r_ef = r₁ + g/2 pada perhitungan ε_r.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada sel ukur permitivitas standar dengan r₁ = 25,0 mm dan celah g = 0,50 mm, jari-jari efektif r_ef = 25,25 mm memberi koreksi luas hanya +2,0% dan memaksa seluruh garis medan di bawah elektroda ukur tegak lurus sempurna. <strong>Latihan:</strong> Mengapa guard ring harus dijaga pada potensial identik dengan elektroda ukur, namun *tidak* disambungkan ke terminal arus alat ukur kapasitansi?</p>
  <h4>Batas Cakupan</h4><p>Celah terlalu besar (g > d) akan kembali menimbulkan distorsi lokal di tepi elektroda ukur.</p>
  <h4>Keterkaitan</h4><p>Standar praktik untuk karakterisasi bahan dielektrik di laboratorium (Bab 18A). Sumber: Kao2004, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan guard ring ke ground saat elektroda ukur juga terhubung ke ground dengan beda fasa atau impedansi berbeda sehingga justru menciptakan arus bocor samping.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitansi Parasit pada Jalur Cetak PCB dan Kabel</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep fringing field dengan kapasitansi tak diinginkan pada elektronika frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kapasitansi microstrip dan celah antar-jalur PCB menggunakan formula aproksimasi rekayasa.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi microstrip (jalur di atas bidang ground dengan substrat FR-4 ε_r ≈ 4,4); permitivitas efektif ε_eff karena sebagian medan melengkung di udara; kapasitansi kopling antar-jalur sejajar (crosstalk).</p>
  <h4>Definisi &amp; notasi</h4><p>w lebar jalur PCB (m); h tebal substrat (m); ε_eff < ε_r permitivitas efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio w/h. 2) Gunakan aproksimasi permitivitas efektif ε_eff ≈ (ε_r + 1)/2 + [(ε_r − 1)/2](1 + 12h/w)⁻¹/². 3) Taksir C/L ≈ ε₀ε_eff (w/h + koreksi tepi).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jalur PCB FR-4 (ε_r = 4,4) selebar w = 1,0 mm di atas substrat h = 0,50 mm (w/h = 2,0) memiliki ε_eff ≈ 3,34, jauh lebih rendah daripada 4,4 akibat fringing field di udara atas. <strong>Latihan:</strong> Tentukan bagaimana nilai ε_eff berubah saat lebar jalur dipersempit menjadi w = 0,20 mm (w/h = 0,40) dan jelaskan alasan fisisnya.</p>
  <h4>Batas Cakupan</h4><p>Rancangan impedansi terkontrol jalur RF penuh (50 Ω) berada di ranah rekayasa gelombang mikro/kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5A–5B dengan perancangan layout decoupling di Bab 16E. Sumber: Zangwill2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan permitivitas penuh substrat FR-4 (4,4) untuk menghitung kapasitansi atau kecepatan sinyal pada jalur microstrip terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Numerik Fringing Field terhadap Rumus Analitik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alur kerja dasar memecahkan persamaan Laplace 2D (metode beda hingga / relaksasi) untuk memetakan kontur potensial tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat muatan permukaan lokal σ_f(x) dari hasil kisi potensial dan membandingkan C_num terhadap rumus Kirchhoff.</p>
  <h4>Poin bahasan</h4><p>Diskritisasi Laplace ∇²V = 0 pada kisi 2D aksisimetris; syarat batas Dirichlet pada pelat dan domain luar; ekstraksi energi total ½∫ ε|∇V|² dV untuk memperoleh C = 2U/V².</p>
  <h4>Definisi &amp; notasi</h4><p>h ukuran langkah kisi numerik (m); V_{i,j} potensial simpul kisi (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan domain komputasi minimal 5× dimensi pelat. 2) Iterasikan relaksasi Laplace hingga residu < 10⁻⁶. 3) Hitung C dari energi medan total U = ½ε₀∫|∇V|² dV → C = 2U/V².</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Penggunaan metode energi U = ½∫ ε|∇V|² dV secara numerik cenderung jauh lebih tahan terhadap galat singularitas sudut tepi dibanding mengintegrasikan rapat muatan permukaan σ = −ε ∂V/∂n. <strong>Latihan:</strong> Jelaskan mengapa ketika ukuran domain simulasi luar terlalu sempit (misalnya berjarak 1d dari tepi pelat), nilai C_num akan terestimasi terlalu besar jika batas luar diberi syarat Dirichlet V = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan solver FEM komersial; fokus pada verifikasi konsep fisis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan analisis energi elektrostatik penuh di Bab 6. Sumber: Jackson1999, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak batas kotak komputasi terlalu dekat dengan elektroda sehingga memicu kopling kapasitif palsu ke batas kotak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Energi Elektrostatik dan Gaya pada Bahan Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rapat energi di dalam dielektrik, meluruskan pembukuan kerja baterai saat dielektrik disisipkan, dan menghitung gaya elektrostatik tarik-masuk maupun tekanan elektrostriksi.</p>
  <details>
  <summary><h3>A. Rapat Energi Elektrostatik di Dalam Dielektrik Linier</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan u_e = ½ D·E dan membandingkannya dengan vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat energi u_e = ½ ε₀ε_r E² dan membedakannya dari bagian energi polarisasi.</p>
  <h4>Poin bahasan</h4><p>Kerja untuk membangun rapat muatan bebas δW = ∫ V δρ_f d³r = ∫ E·δD d³r; hasil integrasi u_e = ½ D·E untuk medium linier; keterkaitan dengan energi total U = ½ Q V.</p>
  <h4>Definisi &amp; notasi</h4><p>u_e rapat energi elektrostatik (J/m³); D = ε₀ε_r E (C/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi kuat medan E di dalam dielektrik. 2) Hitung u_e = ½ ε₀ ε_r E². 3) Kalikan volume efektif untuk mendapatkan energi total U.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kapasitor film polipropilena (ε_r = 2,2) yang beroperasi pada kuat medan aman E = 200 MV/m, rapat energi tersimpan mencapai u_e = ½×8,854×10⁻¹²×2,2×(2×10⁸)² = 3,90×10⁵ J/m³ (0,39 J/cm³). <strong>Latihan:</strong> Hitung berapa volume dielektrik aktif (dalam cm³) yang diperlukan untuk menyimpan energi 100 J pada kuat medan kerja 200 MV/m dengan bahan polipropilena di atas.</p>
  <h4>Batas Cakupan</h4><p>Rumus ½ D·E hanya tepat untuk bahan linier tanpa histeresis; pada ferroelektrik (Buku 12) energi ditentukan oleh integral luas kurva ∫ E dD.</p>
  <h4>Keterkaitan</h4><p>Dasar dari perhitungan gaya mekanis pada Bab 6C–6D dan penyimpanan energi pulsa di Bab 17C. Sumber: Griffiths2013, PurcellMorin2013.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis u_e = ½ ε₀ E² di dalam dielektrik sehingga kehilangan faktor pengali ε_r.</p>
  </details>
  <details>
  <summary><h3>B. Dua Ekspresi Energi Total: ½CV² versus Q²/(2C)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ekspresi energi mana yang paling aman dipakai saat menganalisis perubahan geometri atau bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Q²/(2C) untuk sistem terisolasi dan ½CV² untuk sistem terhubung sumber tegangan konstan.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan matematis U = ½QV = ½CV² = Q²/(2C) pada konfigurasi tetap; variasi δU saat C berubah oleh δC; kerja baterai δW_baterai = V δQ = V² δC.</p>
  <h4>Definisi &amp; notasi</h4><p>δW_baterai kerja listrik yang diberikan sumber tegangan ideal (J); δW_mek kerja mekanis luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan variabel yang dijaga konstan selama pergeseran (Q atau V). 2) Pada Q tetap, ΔU = −(Q²/2C² )ΔC. 3) Pada V tetap, ΔU = +½V²ΔC dan ΔW_baterai = +V²ΔC.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor 10 μF diisi hingga 100 V (U = 50 mJ). Saat C dinaikkan menjadi 20 μF sementara V dijaga 100 V, energi naik menjadi 100 mJ sementara baterai memasok kerja 100 mJ (separuhnya 50 mJ tersimpan di kapasitor, separuhnya 50 mJ berubah menjadi kerja mekanis luar!). <strong>Latihan:</strong> Hitung ΔU bila perubahan C dari 10 μF ke 20 μF dilakukan dengan sakelar baterai dalam kondisi terbuka (Q tetap).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rugi panas resistansi kabel selama pengisian pada V tetap (dibahas di Bab 7C).</p>
  <h4>Keterkaitan</h4><p>Kunci utama untuk menghindari kesalahan tanda gaya di Bab 6C–6D. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menulis F = −d(½CV²)/dx pada kondisi V tetap sehingga memperoleh tanda gaya dorong yang salah arah.</p>
  </details>
  <details>
  <summary><h3>C. Gaya Elektrostatik pada Pelat dan Lempeng Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus gaya mekanis F_x dari prinsip kerja virtual pada kondisi Q tetap maupun V tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa kedua metode (Q tetap dan V tetap) menghasilkan besar dan arah gaya tarik yang identik: F_x = +½ V² (dC/dx).</p>
  <h4>Poin bahasan</h4><p>Penurunan F_x = −(∂U/∂x)_Q = +½ (Q²/C²)(dC/dx) = +½ V² (dC/dx); penurunan F_x = +(∂U/∂x)_V = +½ V² (dC/dx) setelah memasukkan kerja baterai; makna fisik gaya selalu menarik sistem ke konfigurasi C lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>F_x gaya elektrostatik sejajar perpindahan (N); dC/dx laju perubahan kapasitansi terhadap posisi (F/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan C(x) sebagai fungsi posisi lempeng x. 2) Turunkan dC/dx. 3) Evaluasi F_x = +½ V² (dC/dx) dan cek tanda menuju posisi yang memperbesar C.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kapasitor pelat udara A = 10 cm², d = 1,0 mm, V = 1000 V, laju dC/dd = −C/d = −8,85×10⁻⁹ F/m sehingga gaya tarik antar-pelat bernilai |F| = ½(10⁶)(8,85×10⁻⁹) = 4,43 mN. <strong>Latihan:</strong> Buktikan bahwa gaya tarik antar-pelat sejajar pada Q tetap (½ Q E) juga tepat sama dengan 4,43 mN untuk data di atas.</p>
  <h4>Batas Cakupan</h4><p>Pada sistem nyata dengan dielektrik cair, fenomena elektrostriksi menambah kontribusi variasi permitivitas terhadap kerapatan massa (Bab 6E).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada kasus penyisipan lempeng dielektrik parsial di Bab 6D. Sumber: Griffiths2013, Jackson1999.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor ½ dalam gaya tarik antar-pelat sehingga menghitung F = Q E (dua kali lipat terlalu besar) karena mengira pelat menarik muatannya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Isap Penyisipan Lempeng Dielektrik ke Antara Pelat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi gaya yang menarik sepotong isolator masuk ke celah medan listrik tak seragam di tepi kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya tarik F_isap = ½ ε₀(ε_r − 1)(w/d) V² dan mengenali peran medan tepi sebagai penyebab fisis gaya tersebut.</p>
  <h4>Poin bahasan</h4><p>Model kapasitas paralel C(x) = [ε₀ w/d][ε_r x + (L − x)]; evaluasi dC/dx = ε₀(ε_r − 1)w/d; asal mula gaya dari komponen fringing field di tepi lempeng (dipol terpolarisasi ditarik ke medan lebih kuat).</p>
  <h4>Definisi &amp; notasi</h4><p>w lebar lempeng (m); d jarak pelat (m); x panjang lempeng yang berada di dalam celah (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun C(x) sebagai gabungan paralel dua bagian (berisi dielektrik dan udara). 2) Hitung dC/dx. 3) Substitusi ke F_isap = ½ V² (dC/dx).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Lempeng kaca (ε_r = 4,0) selebar w = 5,0 cm dimasukkan ke celah pelat d = 1,0 mm yang bertegangan V = 500 V; gaya isap elektrostatik sebesar F_isap = ½×8,854×10⁻¹²×3×(0,05/0,001)×500² = 0,17 mN. <strong>Latihan:</strong> Hitung gaya isap bila tegangan dinaikkan menjadi 2000 V dan jelaskan mengapa gaya tersebut *tidak* bergantung pada kedalaman x selama lempeng masih sebagian berada di dalam celah.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi independen terhadap x tidak berlaku saat ujung depan lempeng hampir menyentuh ujung dalam atau baru mendekati tepi luar.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik aplikasi Bab 4B dan Bab 6C; menjadi dasar aktuator kapasitif dan pompa dielektroforetik. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan gaya isap berasal dari medan homogen di dalam pelat; medan homogen tegak lurus permukaan tidak bisa menghasilkan gaya horizontal masuk — hanya gradien fringing di tepi yang menarik lempeng.</p>
  </details>
  <details>
  <summary><h3>E. Tekanan Elektrostriksi dan Deformasi Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena perubahan ketebalan atau kerapatan dielektrik di bawah kuat medan listrik sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan tinggi permukaan cairan dielektrik (*Quincke/Pellat effect*) dan dampak elektrostriksi pada akustik kapasitor.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan permitivitas pada kerapatan bahan ρ_m (ρ_m dε/dρ_m); tekanan elektrostatik normal di antarmuka p_e = ½ε₀(ε_r − 1)E² (untuk udara-cairan pada medan tangensial); getaran akustik pada MLCC.</p>
  <h4>Definisi &amp; notasi</h4><p>p_e tekanan elektrostatik (Pa); ρ_m kerapatan massa fluida (kg/m³); h kenaikan kolom cairan (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung gaya tarik cairan dielektrik naik di antara pelat vertikal. 2) Samakan tekanan elektrostatik dengan tekanan hidrostatik ρ_m g h. 3) Pecahkan tinggi kenaikan kolom h = ε₀(ε_r − 1)E² / (2 ρ_m g).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua pelat vertikal berjarak d = 1,0 mm pada V = 3000 V (E = 3 MV/m) dicelupkan ke minyak trafo (ε_r = 2,2; ρ_m = 880 kg/m³); minyak naik setinggi h = [8,854×10⁻¹²×1,2×(3×10⁶)²]/(2×880×9,81) = 5,54 mm. <strong>Latihan:</strong> Tentukan bagaimana rumus kenaikan tinggi kolom cairan berubah apabila medan listrik di dalam fluida bersifat normal (tegak lurus permukaan cairan).</p>
  <h4>Batas Cakupan</h4><p>Rincian fisika piezoelektrik (regangan linier terhadap E) dibahas pada Buku 12; elektrostriksi selalu kuadratik (∝ E²).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan analisis transien rangkaian kapasitor di Bab 7. Sumber: Jackson1999, Zangwill2013, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan elektrostriksi (∝ E², terjadi di semua dielektrik) dengan piezoelektrik (∝ E, hanya terjadi pada kristal tak-sentrosimetris).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rangkaian Kapasitor, Pengisian RC, dan Disipasi Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan jaringan kapasitor seri-paralel, dinamika pengisian dan pengosongan RC, paradoks hilangnya setengah energi, serta pembagi tegangan kapasitif pada arus bolak-balik.</p>
  <details>
  <summary><h3>A. Jaringan Seri dan Paralel serta Pembagian Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitansi ekivalen, muatan, dan tegangan pada kombinasi kapasitor ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pembagian tegangan tak-merata pada kapasitor seri ber-C berbeda dan mengidentifikasi risiko tegangan lebih.</p>
  <h4>Poin bahasan</h4><p>Hukum paralel C_eq = Σ C_i (V sama, Q terbagi sebanding C); hukum seri 1/C_eq = Σ 1/C_i (Q sama, V terbagi berbanding terbalik terhadap C); perlunya resistor penyeimbang (*balancing resistor*).</p>
  <h4>Definisi &amp; notasi</h4><p>V_i = Q/C_i = V_tot (C_eq/C_i) (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Reduksi cabang paralel terlebih dahulu. 2) Gabungkan cabang seri. 3) Hitung ulang muatan Q dan tegangan masing-masing kapasitor untuk memastikan V_i < U_{R,i}.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua kapasitor C₁ = 10 μF (25 V) dan C₂ = 40 μF (25 V) dihubungkan seri pada sumber 30 V; maka C_eq = 8,0 μF, Q = 240 μC, sehingga V₁ = 24,0 V (mendekati batas!) sementara V₂ hanya 6,0 V. <strong>Latihan:</strong> Jika C₁ = 10 μF dan C₂ = 22 μF masing-masing memiliki rating tegangan 16 V dan dirangkai seri pada tegangan 28 V, periksa apakah keduanya berada dalam batas aman.</p>
  <h4>Batas Cakupan</h4><p>Pada keadaan tunak DC jangka panjang, pembagian tegangan kapasitor seri nyata ditentukan oleh resistansi isolasi bocor R_ins (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri lapis Bab 4A–4B ke tingkat rangkaian komponen. Sumber: PurcellMorin2013, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kapasitor seri selalu membagi tegangan tepat 50%-50% tanpa memeriksa nilai C maupun perbedaan arus bocor.</p>
  </details>
  <details>
  <summary><h3>B. Respons Transien Pengisian dan Pengosongan RC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi eksponensial tegangan dan arus saat kapasitor terhubung sumber DC melalui resistor seri R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung V_C(t), I(t), dan waktu untuk mencapai persentase tegangan tertentu memakai τ = RC.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial R dQ/dt + Q/C = V₀; pengisian V_C(t) = V₀(1 − e^{−t/τ}); pengosongan V_C(t) = V₀ e^{−t/τ}; aturan praktis 5τ mencapai 99,3% nilai tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = RC konstanta waktu (s); I₀ = V₀/R arus puncak awal (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan nilai R dan C. 2) Hitung τ = RC. 3) Evaluasi V_C(t) = V₀(1 − e^{−t/τ}) untuk pengisian atau V₀ e^{−t/τ} untuk pengosongan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rangkaian pengisian R = 10 kΩ, C = 47 μF, V₀ = 12,0 V memiliki τ = 470 ms; pada t = τ tegangan mencapai V_C = 7,59 V (63,2%) dan pada t = 5τ = 2,35 s mencapai 11,92 V. <strong>Latihan:</strong> Tentukan selang waktu yang dibutuhkan kapasitor di atas untuk mengisi dari 0 V hingga 10,0 V.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan R konstan dan mengabaikan induktansi parasit ESL (untuk R sangat kecil, osilasi RLC muncul).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan filter RC (Bab 16A) dan resistor pembuang muatan bleeder (Bab 17E). Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor sudah terisi penuh tepat pada t = τ; pada t = τ baru 63,2% tegangan akhir yang tercapai.</p>
  </details>
  <details>
  <summary><h3>C. Paradoks Dua Kapasitor dan Disipasi Setengah Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ke mana perginya tepat separuh energi baterai selama pengisian RC maupun saat dua kapasitor dihubungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa energi panas di resistor pengisian adalah tepat ½CV₀² (tidak bergantung pada nilai R!) dan menganalisis hubungan dua kapasitor.</p>
  <h4>Poin bahasan</h4><p>Energi baterai W_bat = QV₀ = CV₀² vs energi tersimpan U_C = ½CV₀²; integrasi ∫₀^∞ I²R dt = ½CV₀²; penyambungan kapasitor terisi C₁ ke kapasitor kosong C₂; peran radiasi elektromagnetik saat R → 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔE_hilang = ½ [C₁C₂/(C₁ + C₂)] (V₁ − V₂)² (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung muatan total Q_tot = C₁V₁ + C₂V₂. 2) Evaluasi tegangan akhir bersama V_f = Q_tot/(C₁ + C₂). 3) Hitung selisih energi awal dan akhir U_i − U_f.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor C₁ = 10 μF terisi 100 V (E_awal = 50,0 mJ) dihubungkan ke kapasitor kosong identik C₂ = 10 μF; tegangan akhir turun menjadi 50 V dengan energi total tersisa E_akhir = 25,0 mJ — tepat 25,0 mJ hilang menjadi panas (dan sebagian kecil radiasi bila R ≈ 0). <strong>Latihan:</strong> Buktikan bahwa apabila R dibuat 100× lebih kecil, arus puncak awal melonjak 100× tetapi total energi panas yang terdisipasi pada resistor pengisian tetap 25,0 mJ.</p>
  <h4>Batas Cakupan</h4><p>Dalam konverter daya switching modern, penyaluran muatan melalui induktor seri (resonant charging) dipakai untuk menghindari kerugian 50% tersebut.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa lonjakan arus *inrush* saat pengisian awal memerlukan pembatasan. Sumber: PurcellMorin2013, Griffiths2013.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin kecil nilai resistor R semakin kecil energi panas yang terbuang saat mengisi kapasitor dengan sumber tegangan tetap.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Dielektrik Nyata pada Konstanta Waktu τ</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ketergantungan permitivitas terhadap frekuensi dan arus bocor menggeser perilaku transien RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan deviasi kurva pengisian/pengosongan kapasitor nyata akibat resistansi bocor paralel R_p dan arus penyerapan.</p>
  <h4>Poin bahasan</h4><p>Tegangan tunak akhir saat ada R_p: V_akhir = V₀ [R_p/(R + R_p)]; modifikasi konstanta waktu efektif τ_ef = (R ∥ R_p) C; munculnya tegangan pulih (*voltage recovery*) setelah hubungan singkat sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>R_p resistansi bocor paralel (Ω); τ_ef = (R R_p / (R + R_p)) C (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tambahkan R_p paralel dengan C ideal. 2) Evaluasi pembagi tegangan R dan R_p pada t → ∞. 3) Hitung τ_ef memakai resistansi paralel R ∥ R_p.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor besar dengan R_p = 100 kΩ diisi melalui resistor R = 10 kΩ dari sumber 12,0 V; tegangan akhir hanya mencapai 12,0 × (100/110) = 10,91 V, bukan 12,0 V penuh. <strong>Latihan:</strong> Tentukan nilai minimum rasio R_p/R agar kesalahan tegangan akhir berada di bawah 0,1%.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci arus penyerapan dielektrik multi-eksponensial dibahas pada Bab 9E dan Bab 10E.</p>
  <h4>Keterkaitan</h4><p>Jembatan antara analisis RC ideal (Bab 7B) dan model kapasitor nyata (Bab 9). Sumber: Jonscher1983, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitor selalu menahan muatan tanpa penurunan selamanya saat sumber dilepas.</p>
  </details>
  <details>
  <summary><h3>E. Pembagi Tegangan Kapasitif untuk Tegangan AC</h3></summary>
  <p><strong>Catatan:</strong> Merancang dan mengevaluasi pembagi tegangan kapasitif (probe HV) yang lebih efisien daya dibanding pembagi resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan V_out/V_in = C₁/(C₁ + C₂) dan menghitung impedansi input pada frekuensi AC tertentu.</p>
  <h4>Poin bahasan</h4><p>Reaktansi kapasitif X_C = 1/(ωC); rasio V_out = V_in · X_{C2}/(X_{C1} + X_{C2}) = V_in · C₁/(C₁ + C₂); kompensasi probe osiloskop 10× (RC parallel matching).</p>
  <h4>Definisi &amp; notasi</h4><p>X_C = 1/(2πfC) (Ω); ω = 2πf (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis impedansi Z₁ = 1/(iωC₁) dan Z₂ = 1/(iωC₂). 2) Terapkan rumus pembagi tegangan. 3) Pastikan arus beban jauh lebih kecil daripada arus yang melalui C₂.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk menurunkan tegangan AC 10 kV ke 10 V (rasio 1000:1) pada 50 Hz, pasangan C₁ = 10 pF (rating HV) dan C₂ = 9,99 nF (rating LV) menghasilkan pembagian tepat tanpa disipasi panas resistif besar. <strong>Latihan:</strong> Hitung berapa besar impedansi total rangkaian pembagi kapasitif di atas pada frekuensi jaringan 50 Hz dan arus total yang ditarik dari sumber 10 kV.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfungsi untuk sinyal AC; pada DC murni tegangan kembali ditentukan oleh perbandingan resistansi bocor R₁ dan R₂.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mempersiapkan analisis respons frekuensi dielektrik rugi di Bab 8. Sumber: Kuffel2000, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan kapasitor nilai kecil di sisi bawah (V_out) ketika ingin menurunkan tegangan; kapasitor kecil justru memiliki reaktansi besar sehingga menanggung sebagian besar tegangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dielektrik Tak-Ideal: Permitivitas Kompleks dan Rugi Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan respons dielektrik terhadap medan bolak-balik menggunakan permitivitas kompleks ε*(ω), tangen sudut rugi tan δ, dan daya disipasi panas per satuan volume.</p>
  <details>
  <summary><h3>A. Permitivitas Kompleks ε*(ω) = ε' − iε''</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan representasi fasor permitivitas untuk memodelkan penyimpanan dan disipasi energi secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan rapat arus total J_tot = iωε₀ε*(ω)E dan memisahkan komponen arus reaktif dari arus sefasa rugi.</p>
  <h4>Poin bahasan</h4><p>Medan harmonik E(t) = Re(E₀ e^{iωt}); definisi ε*(ω) = ε'(ω) − iε''(ω); pemisahan arus kapasitif murni (mendahului E sebesar 90°) dan arus konduksi/rugi dielektrik (sefasa dengan E).</p>
  <h4>Definisi &amp; notasi</h4><p>ε' permitivitas riil (penyimpanan); ε'' faktor rugi dielektrik (disipasi); i = √−1 (konvensi fisika e^{+iωt}, atau j = +i dalam teknik elektro).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi D = ε₀(ε' − iε'')E ke J_tot = ∂D/∂t = iωD. 2) Dapatkan J_tot = ωε₀ε''E + iωε₀ε'E. 3) Identifikasi bagian riil sebagai konduktivitas AC efektif σ_AC = ωε₀ε''.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi f = 1 MHz, bahan isolator dengan ε' = 4,0 dan ε'' = 0,04 memiliki konduktivitas AC efektif σ_AC = (2π×10⁶)(8,854×10⁻¹²)(0,04) = 2,23×10⁻⁶ S/m. <strong>Latihan:</strong> Ubah ekspresi fasor menggunakan konvensi teknik elektro e^{+jωt} dan buktikan bahwa tanda pada permitivitas kompleks menjadi ε*(ω) = ε' − jε''.</p>
  <h4>Batas Cakupan</h4><p>Konvensi tanda imajiner negatif (ε' − iε'') selalu berlaku bersama faktor waktu e^{+iωt}; dengan e^{−iωt} tandanya berubah menjadi ε' + iε''.</p>
  <h4>Keterkaitan</h4><p>Dasar dari seluruh analisis tan δ (Bab 8B) dan model ESR (Bab 9). Sumber: Jonscher1983, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ε' + iε'' pada konvensi e^{+iωt} sehingga memprediksi energi panas negatif (dielektrik menghasilkan daya sendiri).</p>
  </details>
  <details>
  <summary><h3>B. Sudut Rugi δ dan Faktor Disipasi (tan δ / DF)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan besaran praktis yang dipakai standar IEC untuk menilai kualitas dielektrik kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tan δ = ε''/ε', sudut fasa φ = 90° − δ, dan faktor kualitas Q = 1/tan δ.</p>
  <h4>Poin bahasan</h4><p>Diagram fasor arus total I = I_C + I_R; hubungan tan δ = I_R/I_C = ε''/ε'; penyetaraan DF ≈ tan δ dalam persen atau ppm; urutan khas tan δ film PP (~10⁻⁴), keramik C0G (~10⁻³), X7R (~2×10⁻²), dan elektrolit (>0,1).</p>
  <h4>Definisi &amp; notasi</h4><p>δ sudut rugi dielektrik (rad); DF = tan δ faktor disipasi; Q = 1/tan δ faktor kualitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio tan δ = ε''/ε'. 2) Bila tan δ ≪ 1, aproksimasikan sin δ ≈ δ ≈ tan δ. 3) Evaluasi Q = 1/tan δ untuk aplikasi resonansi RF.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor film polipropilena dengan DF = 0,02% (tan δ = 2,0×10⁻⁴) memiliki faktor kualitas Q = 1/(2×10⁻⁴) = 5000 dan sudut rugi δ = 0,011°. <strong>Latihan:</strong> Bandingkan nilai faktor kualitas Q dan arus rugi pada I_C = 1,0 A antara kapasitor PP (tan δ = 2×10⁻⁴) dan keramik X7R (tan δ = 2,5×10⁻²).</p>
  <h4>Batas Cakupan</h4><p>Dalam frekuensi tinggi, nilai DF terukur alat LCR mencakup juga kontribusi resistansi elektroda logam (ESR total, Bab 9A).</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk menghitung daya panas dielektrik di Bab 8D. Sumber: IEC60384_1, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menukar tan δ dengan cos φ (faktor daya); keduanya hampir sama hanya untuk rugi kecil (δ ≪ 1), karena cos φ = sin δ.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Model Relaksasi Debye pada Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk frekuensi ε'(ω) dan ε''(ω) khas relaksasi dipol sebagai referensi lintas-buku ke Buku 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali puncak rugi ε'' pada frekuensi relaksasi ωτ_D = 1 beserta pergeseran ε' dari ε_s ke ε_∞.</p>
  <h4>Poin bahasan</h4><p>Persamaan Debye ε*(ω) = ε_∞ + (ε_s − ε_∞)/(1 + iωτ_D); puncak ε'' maksimum tepat di ω = 1/τ_D; diagram Cole-Cole setengah lingkaran; rujukan ke Buku 10 untuk derivasi mikroskopis dipol.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_s permitivitas statis (ω → 0); ε_∞ permitivitas frekuensi optik; τ_D waktu relaksasi Debye (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan bagian riil dan imajiner persamaan Debye. 2) Identifikasi nilai maksimum ε''_max = (ε_s − ε_∞)/2 pada ωτ_D = 1. 3) Hindari mengoperasikan kapasitor di dekat pita frekuensi ω ~ 1/τ_D.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Air murni pada 25 °C (ε_s = 78,4; ε_∞ ≈ 5,0; τ_D = 8,3 ps) mengalami puncak rugi dielektrik tepat di f = 1/(2πτ_D) = 19,2 GHz — alasan utama gelombang mikro 2,45 GHz mampu memanaskan air secara efektif. <strong>Latihan:</strong> Hitung nilai ε' dan tan δ air murni pada frekuensi f = 2,45 GHz berdasarkan parameter Debye di atas.</p>
  <h4>Batas Cakupan</h4><p>Derivasi mikroskopis persamaan Debye dan model Cole-Cole/Havriliak-Negami dibahas lengkap pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisis mengapa tan δ berubah tajam terhadap frekuensi dan suhu pada kapasitor polimer/polar. Sumber: Jonscher1983, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ε_r dan tan δ adalah konstanta tetap dari DC hingga GHz.</p>
  </details>
  <details>
  <summary><h3>D. Daya Disipasi Dielektrik per Satuan Volume dan Total</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panas Joule rata-rata yang dihasilkan di dalam volume dielektrik akibat medan AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung P_v = ½ωε₀ε''E₀² dan daya total P_loss = ω C V_rms² tan δ.</p>
  <h4>Poin bahasan</h4><p>Rata-rata waktu ⟨J_R·E⟩ = ½ σ_AC E₀² = ½ ω ε₀ ε'' E₀²; pengintegralan atas volume pelat sejajar Ad untuk menghasilkan P_loss = 2πf C V_rms² tan δ; konversi ke ESR ekivalen.</p>
  <h4>Definisi &amp; notasi</h4><p>P_v rapat daya rugi (W/m³); E₀ amplitudo puncak medan (V/m); V_rms tegangan efektif AC (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ω = 2πf. 2) Gunakan V_rms² (bukan V_peak² tanpa faktor ½!). 3) Evaluasi P_loss = ω C V_rms² tan δ dan ESR_d = tan δ / (ωC).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor 1,0 μF (tan δ = 0,002) menerima tegangan AC V_rms = 100 V pada frekuensi f = 100 kHz; daya disipasi dielektrik P_loss = (2π×10⁵)(10⁻⁶)(10⁴)(0,002) = 12,57 W dengan ESR dielektrik setara 3,18 mΩ. <strong>Latihan:</strong> Hitung kenaikan daya panas jika tegangan AC tetap 100 V_rms namun frekuensi dinaikkan menjadi 500 kHz (dengan asumsi tan δ konstan).</p>
  <h4>Batas Cakupan</h4><p>Kenaikan suhu aktual komponen bergantung pada resistansi termal kemasan ke lingkungan R_th (°C/W).</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan batas arus riak dan pemanasan diri di Bab 9D. Sumber: Kao2004, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tegangan puncak V_peak langsung ke rumus ω C V_rms² tan δ sehingga melebih-lebihkan disipasi panas sebesar faktor 2.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Suhu terhadap Rugi Dielektrik dan Kestabilan Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji umpan balik positif ketika peningkatan suhu menaikkan tan δ yang selanjutnya memperbesar panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kriteria kesetimbangan termal antara laju pembangkitan panas P_loss(T) dan laju pembuangan panas P_cool(T) = (T − T_a)/R_th.</p>
  <h4>Poin bahasan</h4><p>Kurva P_loss(T) yang dapat naik eksponensial terhadap suhu pada dielektrik polar/elektrolit; titik stabil vs titik runaway termal (garis pendinginan menyinggung kurva); batas rating suhu atas.</p>
  <h4>Definisi &amp; notasi</h4><p>T suhu inti kapasitor (°C); T_a suhu lingkungan (°C); R_th resistansi termal (°C/W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan T_naik = P_loss · R_th. 2) Pastikan T = T_a + T_naik < T_max rating. 3) Verifikasi ulang nilai tan δ pada suhu kerja T (bukan suhu ruang 25 °C).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika kapasitor memiliki P_loss = 2,0 W pada 25 °C dan R_th = 20 °C/W di lingkungan T_a = 45 °C, suhu awal naik ke 85 °C; bila tan δ meningkat 50% pada 85 °C, P_loss ikut naik ke 3,0 W sehingga suhu ekuilibrium bergeser ke 105 °C. <strong>Latihan:</strong> Jelaskan secara grafis bagaimana dua titik potong antara kurva eksponensial P_loss(T) dan garis lurus P_cool(T) membedakan operasi stabil dari runaway termal.</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika perpindahan panas transien penuh (persamaan difusi kalor 3D) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung menuju mekanisme tembus termal di Bab 11C. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi panas diri kapasitor hanya memakai nilai tan δ pada lembar data 20 °C padahal perangkat beroperasi pada 85–105 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model Rangkaian Ekivalen Kapasitor Nyata (ESR, ESL, dan Arus Bocor)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan efek bahan rugi, resistansi elektroda, dan geometri terminal ke dalam model rangkaian ekivalen standar untuk memprediksi respons impedansi kapasitor dari DC hingga GHz.</p>
  <details>
  <summary><h3>A. Arsitektur Model Empat Elemen (C, ESR, ESL, dan R_p)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model lumped-element yang mewakili kapasitor fisik nyata pada rentang frekuensi lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan menjelaskan asal fisik tiap elemen dalam model ekivalen standar: C, ESR, ESL, dan R_p.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi nominal C; resistansi seri ekivalen ESR (gabungan rugi dielektrik + resistansi pelat/kaki); induktansi seri ekivalen ESL (loop arus kaki & elektroda); resistansi bocor paralel R_p.</p>
  <h4>Definisi &amp; notasi</h4><p>ESR (mΩ atau Ω); ESL (pH atau nH); R_p (MΩ atau GΩ).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tempatkan R_p paralel dengan C ideal. 2) Hubungkan ESR dan ESL secara seri di luar cabang tersebut. 3) Gunakan R_p di dekat DC, C di frekuensi menengah, dan ESL di frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah MLCC 100 nF paket 0603 umumnya memiliki ESR ≈ 15 mΩ, ESL ≈ 0,5 nH, dan R_p > 10 GΩ, sedangkan kapasitor elektrolit aluminium 100 μF dapat memiliki ESR ≈ 100 mΩ dan ESL ≈ 15 nH. <strong>Latihan:</strong> Jelaskan mengapa untuk analisis decoupling pada frekuensi 100 MHz, elemen R_p hampir selalu dapat diabaikan sedangkan ESL menjadi dominan.</p>
  <h4>Batas Cakupan</h4><p>Untuk frekuensi multi-GHz pada kapasitor paket besar, model saluran transmisi terdistribusi lebih akurat daripada empat elemen terpusat.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis perhitungan SRF (Bab 9B) dan kurva impedansi (Bab 9C). Sumber: IEC60384_1, Kishi2003.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ESR semata berasal dari kawat kaki komponen dan melupakan kontribusi rugi dielektrik tan δ/(ωC) di frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Resonansi Diri (SRF)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan frekuensi tempat reaktansi kapasitif dan induktansi parasit saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung f_SRF = 1/(2π√(ESL · C)) dan membedakan perilaku kapasitif (f < f_SRF) dari perilaku induktif (f > f_SRF).</p>
  <h4>Poin bahasan</h4><p>Penjumlahan reaktansi X(ω) = ωL − 1/(ωC); kondisi resonansi X = 0 → Z(ω_SRF) = ESR murni; transisi fasa impedansi dari −90° ke +90° melewati f_SRF.</p>
  <h4>Definisi &amp; notasi</h4><p>f_SRF frekuensi resonansi diri (Hz); ω_SRF = 2π f_SRF (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil nilai C efektif (setelah derating bias DC bila MLCC Kelas 2) dan ESL total termasuk loop PCB. 2) Evaluasi f_SRF = 1/(2π√(ESL · C)). 3) Di atas f_SRF, komponen tidak lagi menyaring sebagai kapasitor!</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor MLCC 100 nF dengan ESL = 1,0 nH memiliki f_SRF = 1/[2π√(10⁻⁹×10⁻⁷)] = 15,92 MHz; tepat di frekuensi ini impedansi mencapai nilai minimumnya sebesar ESR. <strong>Latihan:</strong> Hitung perubahan f_SRF apabila induktansi jalur solder dan via PCB menambah ESL total dari 1,0 nH menjadi 4,0 nH.</p>
  <h4>Batas Cakupan</h4><p>Kapasitor elektrolit dan film bervolume besar biasanya memiliki f_SRF yang jauh lebih rendah (puluhan kHz hingga beberapa MHz).</p>
  <h4>Keterkaitan</h4><p>Sangat menentukan strategi pemilihan kapasitor bypass di Bab 16B–16C. Sumber: IEC60384_1, Kishi2003.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor 10 μF tunggal untuk meredam derau 100 MHz tanpa sadar bahwa pada frekuensi tersebut kapasitor sudah berubah menjadi induktor.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Impedansi |Z(f)| Berbentuk V</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil impedansi log-log terhadap frekuensi dari DC hingga ratusan MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tiga rezim kurva |Z(f)|: lereng −20 dB/dekade (kapasitif), lembah datar (ESR), dan lereng +20 dB/dekade (induktif).</p>
  <h4>Poin bahasan</h4><p>Persamaan |Z(ω)| = √[ESR² + (ω·ESL − 1/(ωC))²]; dampak penurunan ESR terhadap ketajaman lembah; perbandingan kurva |Z(f)| antara film, MLCC, dan elektrolit.</p>
  <h4>Definisi &amp; notasi</h4><p>|Z(f)| magnitudo impedansi (Ω); f frekuensi (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi 1/(ωC) pada frekuensi rendah. 2) Evaluasi ESR di sekitar f_SRF. 3) Evaluasi ω·ESL pada frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada f = 159 kHz (100× di bawah SRF), kapasitor 100 nF / 1 nH / 20 mΩ memiliki |Z| ≈ 10 Ω (kapasitif); di 15,9 MHz, |Z| = 0,02 Ω (ESR); di 159 MHz, |Z| ≈ 1,0 Ω (induktif). <strong>Latihan:</strong> Tentukan rentang frekuensi di mana impedansi kapasitor 100 nF / 1 nH / 20 mΩ tetap berada di bawah 0,10 Ω.</p>
  <h4>Batas Cakupan</h4><p>Resonansi anti-paralel ketika dua kapasitor berbeda digabung dibahas terpisah pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Alat diagnostik utama saat membaca datasheet dan hasil ukur LCR/VNA (Bab 18). Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengganti kapasitor dengan ESR lebih rendah akan menurunkan impedansi pada *seluruh* pita frekuensi; penurunan hanya terjadi tepat di sekitar lembah SRF.</p>
  </details>
  <details>
  <summary><h3>D. Pemanasan Diri akibat Arus Riak (I_rms² · ESR)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas arus bolak-balik efektif yang boleh melewati kapasitor tanpa merusak kemasan atau elektrolit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya panas P_ripple = I_rms² · ESR dan membandingkannya dengan rating I_ripple,max.</p>
  <h4>Poin bahasan</h4><p>Arus riak pada filter catu daya switching; ketergantungan ESR terhadap frekuensi; batasan kenaikan suhu ΔT maksimum (misalnya 10–15 °C untuk elektrolit aluminium agar awet).</p>
  <h4>Definisi &amp; notasi</h4><p>I_rms arus riak efektif (A); ΔT_max batas kenaikan suhu (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan nilai I_rms bentuk gelombang arus (segitiga/pulsa/sinus). 2) Ambil nilai ESR pada frekuensi riak dominan. 3) Hitung P = I_rms² · ESR dan cek ΔT = P · R_th ≤ ΔT_max.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor elektrolit 1000 μF dengan ESR = 40 mΩ pada 100 kHz dan R_th = 15 °C/W menerima arus riak I_rms = 2,5 A; daya panas P = 6,25×0,04 = 0,25 W sehingga suhu inti naik ΔT = 3,75 °C. <strong>Latihan:</strong> Jika arus riak dinaikkan menjadi 5,0 A_rms, hitung daya panas baru dan kenaikan suhu intinya.</p>
  <h4>Batas Cakupan</h4><p>Pada tegangan riak sinus sangat rendah, kerugian tegangan DC bocor umumnya dapat diabaikan dibanding I_rms²·ESR.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan model ESR (Bab 9A) dengan umur pakai elektrolit Arrhenius (Bab 14E). Sumber: IEC60384_1, Rabuffi2002.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai arus rata-rata DC atau arus puncak sesaat alih-alih nilai I_rms pada rumus disipasi panas.</p>
  </details>
  <details>
  <summary><h3>E. Penyerapan Dielektrik (Dielectric Absorption / Soakage)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena tegangan pulih kembali setelah kapasitor dilepas hubung-singkat sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan *soakage* dengan cabang paralel tambahan R_a–C_a dan menghitung persentase DA menurut standar.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pelepasan lambat dipol/ruang muatan terperangkap; protokol uji IEC (pengisian, pengosongan singkat, pengukuran tegangan pulih); perbandingan DA: PP/PTFE (<0,05%), PET (~0,5%), elektrolit (1–5%).</p>
  <h4>Definisi &amp; notasi</h4><p>DA = (V_pulih / V_isi) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Isi kapasitor pada V_isi selama 1 jam. 2) Hubung-singkatkan selama 10 detik lalu buka. 3) Ukur tegangan pulih puncak V_pulih setelah 15 menit dan hitung DA.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor sampel-dan-tahan (S&H) memakai PET (DA = 0,5%) setelah diisi 10 V dapat memunculkan tegangan sisa hingga 50 mV, sedangkan polipropilena (DA = 0,02%) hanya 2,0 mV. <strong>Latihan:</strong> Jelaskan mengapa kapasitor tegangan tinggi (filter daya DC) yang telah dikosongkan sesaat tetap wajib dipasang kawat *shorting* pengaman selama pemeliharaan.</p>
  <h4>Batas Cakupan</h4><p>Penyerapan dielektrik juga dapat mengganggu akurasi integrator analog presisi dan konverter ADC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka studi konduktivitas bocor serta muatan ruang di Bab 10. Sumber: Kao2004, Jonscher1983.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitor tegangan tinggi sudah aman disentuh setelah sekali disentuhkan resistor pengosong selama satu detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konduktivitas Bocor, Resistansi Isolasi, dan Waktu Relaksasi Muatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ketidaksempurnaan konduksi DC pada dielektrik nyata: arus bocor, konstanta waktu relaksasi intrinsik ε/σ, polarisasi antarmuka Maxwell-Wagner, serta ketergantungan suhu Arrhenius.</p>
  <details>
  <summary><h3>A. Arus Bocor Konduksi dan Resistansi Isolasi (R_ins)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konduktivitas kecil σ bahan dielektrik dengan resistansi isolasi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan R_ins · C = ε/σ untuk geometri kapasitor homogen apa pun.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm lokal J = σE; evaluasi arus bocor I_leak = ∫ J·dA = σ(Q/ε); kehebatan hasil universal R_ins · C = ε₀ε_r / σ yang independen dari luas A dan tebal d!</p>
  <h4>Definisi &amp; notasi</h4><p>σ konduktivitas listrik DC (S/m); I_leak arus bocor (A); R_ins = V/I_leak (Ω).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis I_leak = σ A (V/d). 2) Dapatkan R_ins = d/(σA). 3) Kalikan dengan C = ε₀ε_r A/d untuk membuktikan pembatalan faktor geometri A/d.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Film polietilena (ε_r = 2,3; σ = 1,0×10⁻¹⁵ S/m) memiliki hasil kali R_ins · C = 2,3×8,854×10⁻¹² / 10⁻¹⁵ = 20.365 Ω·F (≈ 20.365 s ≈ 5,6 jam!), sehingga kapasitor PE 1,0 μF memiliki R_ins ≈ 20 GΩ. <strong>Latihan:</strong> Hitung berapa besar arus bocor I_leak pada kapasitor PE 1,0 μF tersebut ketika diberi tegangan DC 500 V.</p>
  <h4>Batas Cakupan</h4><p>Hasil kali R_ins·C untuk komponen nyata sedikit lebih kecil karena adanya konduksi bocor permukaan di luar kemasan.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk mengevaluasi konstanta waktu self-discharge di Bab 10B. Sumber: Griffiths2013, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahan isolator sempurna memiliki σ = 0; seluruh dielektrik padat dan cair nyata memiliki σ sangat kecil yang meningkat tajam oleh suhu dan kelembapan.</p>
  </details>
  <details>
  <summary><h3>B. Waktu Relaksasi Muatan Intrinsik (τ_rel = ε/σ)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat muatan bebas di dalam bahan dielektrik meluruh sendiri ke elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan τ_rel = ε/σ dari persamaan kontinuitas dan hukum Gauss.</p>
  <h4>Poin bahasan</h4><p>Kombinasi ∂ρ_f/∂t + ∇·J = 0 dengan J = σE dan ∇·E = ρ_f/ε; solusi eksponensial ρ_f(t) = ρ_f(0) e^{−t/τ_rel}; perbandingan waktu pengosongan diri (self-discharge) kaca, polimer, dan elektrolit.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_rel = ε₀ε_r / σ waktu relaksasi dielektrik (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi J = σE ke persamaan kontinuitas. 2) Ganti ∇·E = ρ_f/ε. 3) Pecahkan ∂ρ_f/∂t = −(σ/ε)ρ_f untuk memperoleh τ_rel = ε/σ.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kaca soda-kapur (ε_r = 5,0; σ = 1,0×10⁻¹² S/m), waktu relaksasi muatan intrinsik adalah τ_rel = 44,27 s, sedangkan untuk polietilena mencapai 20.365 s (~5,66 jam). <strong>Latihan:</strong> Hitung waktu yang dibutuhkan agar tegangan kapasitor kaca bermuatan awal 100 V meluruh sendiri menjadi 50 V melalui kebocoran volume intrinsik.</p>
  <h4>Batas Cakupan</h4><p>Di lingkungan lembap, jalur bocor permukaan dapat memperpendek waktu self-discharge secara drastis melampaui nilai volume intrinsik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan peralihan pembagian tegangan DC versus AC pada dielektrik berlapis di Bab 10C. Sumber: PurcellMorin2013, Zangwill2013.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara waktu relaksasi muatan τ_rel = ε/σ dan waktu relaksasi dipol Debye τ_D.</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi Antarmuka Maxwell-Wagner pada Lapisan Berlapis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perbedaan rasio ε/σ di dua lapisan dielektrik memicu penumpukan muatan bebas di batas antar-lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat muatan antarmuka tunak σ_f pada kondisi DC dan menjelaskan transisi dari pembagian medan AC (oleh ε) ke DC (oleh σ).</p>
  <h4>Poin bahasan</h4><p>Pada t = 0⁺ berlaku ε₁E₁ = ε₂E₂ (tanpa muatan batas); pada t → ∞ (DC tunak) berlaku J₁ = J₂ → σ₁E₁ = σ₂E₂; akumulasi muatan bebas σ_f = ε₂E₂ − ε₁E₁ ≠ 0 bila ε₁/σ₁ ≠ ε₂/σ₂.</p>
  <h4>Definisi &amp; notasi</h4><p>J₁ = σ₁E₁, J₂ = σ₂E₂ rapat arus tunak (A/m²); τ_MW konstanta waktu Maxwell-Wagner (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung E_i saat t = 0⁺ memakai syarat kapasitif (Bab 4C). 2) Hitung E_i saat t → ∞ memakai syarat resistif σ₁E₁ = σ₂E₂. 3) Hitung muatan bebas batas tunak σ_f = ε₂E₂ − ε₁E₁.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dua lapisan tebal sama (d₁ = d₂ = 0,5 mm) dengan ε₁ = 2, σ₁ = 10⁻¹³ S/m dan ε₂ = 4, σ₂ = 10⁻¹² S/m diberi V = 1000 V; saat t = 0⁺ lapisan 1 memikul 667 V, tetapi pada DC tunak lapisan 1 memikul 909 V! <strong>Latihan:</strong> Hitung rapat muatan bebas antarmuka σ_f (dalam C/m²) yang terkumpul pada contoh di atas saat kondisi DC tunak tercapai.</p>
  <h4>Batas Cakupan</h4><p>Efek Maxwell-Wagner menjadi sumber utama dispersi frekuensi sangat rendah (< 100 Hz) pada isolator majemuk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat batas σ_f ≠ 0 (Bab 3B) dengan grading kabel HV DC (Bab 4D). Sumber: Kao2004, Jonscher1983.</p>
  <h4>Kesalahan umum</h4><p>Menganggap distribusi tegangan pada isolasi berlapis tetap mengikuti perbandingan 1/ε_r selamanya meskipun diberi tegangan DC konstan selama berjam-jam.</p>
  </details>
  <details>
  <summary><h3>D. Efek Suhu Arrhenius pada Resistansi Isolasi dan Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan penurunan tajam R_ins saat suhu operasi naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan konduktivitas σ(T) dan R_ins(T) menggunakan hubungan aktivasi termal Arrhenius.</p>
  <h4>Poin bahasan</h4><p>Konduksi ionik dan aktivasi pembawa muatan σ(T) = σ₀ exp(−E_a / k_B T); penurunan R_ins secara orde magnitudo setiap kenaikan suhu 15–30 °C; batasan arus bocor maksimum IEC.</p>
  <h4>Definisi &amp; notasi</h4><p>E_a energi aktivasi konduksi (eV); k_B = 8,6173×10⁻⁵ eV/K; T suhu mutlak (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah suhu ke kelvin (T = t_C + 273,15). 2) Evaluasi rasio σ(T₂)/σ(T₁) = exp[−(E_a/k_B)(1/T₂ − 1/T₁)]. 3) Hitung R_ins(T₂) = R_ins(T₁) · σ(T₁)/σ(T₂).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Polimer isolator dengan E_a = 0,60 eV memiliki R_ins = 10 GΩ pada 25 °C (298,15 K); saat suhu naik ke 85 °C (358,15 K), R_ins anjlok menjadi 0,20 GΩ (turun 50× lipat!). <strong>Latihan:</strong> Hitung arus bocor relatif pada suhu 105 °C dibanding 25 °C untuk isolator dengan energi aktivasi E_a = 0,50 eV.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme loncatan elektron (Poole-Frenkel) pada medan sangat tinggi mempercepat penurunan R_ins lebih jauh lagi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke analisis tembus termal pada Bab 11C. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi nilai resistansi isolasi terhadap suhu secara linear alih-alih eksponensial Arrhenius.</p>
  </details>
  <details>
  <summary><h3>E. Arus Penyerapan saat Pengujian DC dan Waktu Pembacaan R_ins</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa arus total yang terbaca megohmmeter terus menurun selama puluhan detik sebelum stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan tiga komponen arus pengisian DC: arus kapasitif awal I_C, arus penyerapan I_abs, dan arus bocor tunak I_leak.</p>
  <h4>Poin bahasan</h4><p>Superposisi I(t) = I_C(t) + I_abs(t) + I_leak; hukum pangkat Curie-von Schweidler I_abs ∝ t^{−n} (0 < n < 1); alasan standar IEC mewajibkan waktu tunggu 1 menit sebelum mencatat R_ins.</p>
  <h4>Definisi &amp; notasi</h4><p>I_abs arus penyerapan (A); n eksponen peluruhan Curie-von Schweidler.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Berikan langkah tegangan DC tetap. 2) Tunggu minimal 60 detik agar I_C dan sebagian besar I_abs meluruh. 3) Catat rasio indeks polarisasi PI = R_ins(10 menit) / R_ins(1 menit) untuk diagnosa kelembapan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor isolasi berdaya besar mencatat R_ins = 200 MΩ pada t = 1 menit dan naik ke R_ins = 600 MΩ pada t = 10 menit sehingga PI = 3,0 (menandakan isolasi kering dan sehat). <strong>Latihan:</strong> Jelaskan mengapa nilai indeks polarisasi PI ≈ 1,0 pada isolasi kertas-minyak atau motor umumnya mengindikasikan kontaminasi kelembapan atau jalur bocor konduktif.</p>
  <h4>Batas Cakupan</h4><p>Pengujian R_ins tegangan tinggi wajib mematuhi prosedur keselamatan pelepasan muatan sesudahnya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mempersiapkan analisis tembus listrik lengkap di Bab 11. Sumber: Jonscher1983, Kao2004, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca resistansi isolasi 2 detik setelah probe tersambung sehingga mencampurkan arus pengisian kapasitif sebagai arus bocor tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tembus Listrik (Dielectric Breakdown) dan Batas Tegangan Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kegagalan isolator pada medan listrik ekstrem: mekanisme tembus elektronik, termal, dan peluahan parsial dalam rongga udara, serta prinsip rekayasa derating tegangan dan perbandingan kuat tembus bahan.</p>
  <details>
  <summary><h3>A. Definisi Kuat Tembus Listrik (E_bd) dan Faktor Geometri</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kuat tembus intrinsik bahan dari tegangan tembus komponen praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan tembus V_bd = E_bd · d pada medan seragam dan menjelaskan faktor penguatan medan f_enh pada ujung tajam.</p>
  <h4>Poin bahasan</h4><p>Definisi E_bd (MV/m atau kV/mm); perbedaan kuat tembus intrinsik film tipis vs tebal (efek ketebalan E_bd ∝ d^{−α}); penguatan medan lokal di tepi elektroda dan benjolan mikro.</p>
  <h4>Definisi &amp; notasi</h4><p>E_bd kuat tembus (MV/m); V_bd tegangan tembus (V); f_enh = E_max/E_avg faktor ketidakseragaman medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung medan rata-rata E_avg = V/d. 2) Kalikan dengan faktor ketidakseragaman f_enh untuk memperoleh E_max. 3) Syarat aman menuntut E_max < E_bd / SF (faktor keamanan).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kapasitor film polipropilena tebal d = 10 μm dengan E_bd = 600 MV/m, tegangan tembus teoretis mencapai 6000 V; namun dengan tepi elektroda f_enh = 1,5 dan derating 2×, tegangan kerja aman dibatasi ~2000 V. <strong>Latihan:</strong> Jelaskan mengapa dua buah bola logam berjari-jari besar menghasilkan tegangan tembus udara lebih tinggi daripada dua jarum runcing pada jarak celah d yang sama.</p>
  <h4>Batas Cakupan</h4><p>Data E_bd di lembar data selalu harus ditinjau bersama suhu, durasi pulsa, dan kelembapan lingkungan.</p>
  <h4>Keterkaitan</h4><p>Membuka rincian tiga mekanisme utama tembus listrik di Bab 11B–11D. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus V_bd = E_bd · d secara polos untuk geometri runcing atau kabel koaksial tanpa menghitung medan maksimum lokal E_max.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Tembus Elektronik (Longsoran Elektron)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana satu elektron bebas dapat memicu ionisasi berantai di dalam dielektrik padat maupun gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep koefisien ionisasi Townsend dan kriteria longsoran pada celah gas maupun pita konduksi padat.</p>
  <h4>Poin bahasan</h4><p>Percepatan elektron di lintasan bebas rata-rata hingga energi ionisasi E_i; pembentukan pasangan elektron-lubang (impact ionization); karakteristik waktu sangat cepat (ns); pengaruh ketebalan tipis (efek kurva Paschen di gas).</p>
  <h4>Definisi &amp; notasi</h4><p>λ_mfp lintasan bebas rata-rata (m); E_i energi ionisasi/celah pita (eV); e E λ_mfp ≳ E_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan energi yang didapat elektron dalam satu lintasan bebas rata-rata dengan celah pita E_g. 2) Evaluasi skala medan ambang E_bd ~ E_g / (e λ_mfp). 3) Identifikasi tanda khas tembus elektronik berupa lubang mikro bersih dengan jejak karbon minimal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada udara atmosfer standar (λ_mfp ≈ 0,4 μm untuk elektron energi beberapa eV, E_i ≈ 15 eV), skala kasar eEλ_mfp ~ E_i memprediksi medan tembus orde beberapa MV/m (aktual ≈ 3,0 MV/m). <strong>Latihan:</strong> Gambarkan secara kualitatif mengapa pada tekanan udara sangat rendah (vakum tinggi), tegangan tembus celah justru naik sangat tajam kembali (cabang kiri kurva Paschen).</p>
  <h4>Batas Cakupan</h4><p>Model kuantum penuh hamburan fonon-elektron dalam isolator amorf dibahas mendalam pada literatur fisika zat padat (Kao 2004).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa bahan ber-bandgap lebar (SiO₂, Al₂O₃, polipropilena) umumnya memiliki E_bd intrinsik tertinggi. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa tembus listrik dalam kapasitor selalu membutuhkan panas tinggi; longsoran elektronik murni dapat terjadi dalam nanodetik sebelum suhu curah meningkat signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Tembus Termal (Thermal Runaway)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kegagalan yang terjadi akibat akumulasi panas Joule/rugi dielektrik lebih cepat daripada pembuangan kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kondisi keseimbangan panas Wagner-Dreyfus untuk memprediksi tegangan tembus termal V_th.</p>
  <h4>Poin bahasan</h4><p>Konduksi panas tunak pada ketebalan dielektrik d; kenaikan eksponensial σ(T) dan tan δ(T); ketidakseimbangan saat tegangan AC berfrekuensi tinggi atau suhu lingkungan melampaui batas.</p>
  <h4>Definisi &amp; notasi</h4><p>k_th konduktivitas termal dielektrik (W/(m·K)); V_th tegangan tembus termal (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi daya panas per volume P_v(T) = σ(T)E² (DC) atau ½ωε₀ε''(T)E₀² (AC). 2) Bandingkan dengan kapasitas perpindahan panas k_th ΔT/d². 3) Cari tegangan kritis ketika tidak ada lagi titik temu stabil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor AC yang beroperasi pada frekuensi 500 kHz memiliki tegangan tembus termal jauh lebih rendah daripada rating DC-nya karena rugi dielektrik meningkat sebanding dengan frekuensi ω. <strong>Latihan:</strong> Sebutkan tiga perubahan desain yang efektif mencegah tembus termal tanpa harus mengganti bahan dielektrik.</p>
  <h4>Batas Cakupan</h4><p>Pemecahan numerik persamaan panas nonlinier 3D tidak dilakukan; fokus pada kriteria konseptual dan parameter kunci.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung konsep umpan balik positif termal dari Bab 8E dan Arrhenius dari Bab 10D. Sumber: Kao2004, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai tegangan tembus impuls mikrodetik sebagai patokan untuk operasi tegangan AC kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Peluahan Parsial (Partial Discharge) dalam Rongga Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji mekanisme penuaan perlahan yang menghancurkan kapasitor tegangan tinggi akibat gelembung gas mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan pemicu PD (PDIV) pada model rongga udara tipis di dalam isolator padat (model abc).</p>
  <h4>Poin bahasan</h4><p>Penguatan medan di rongga udara E_cav ≈ ε_r E_solid (Bab 4C); peluahan berulang yang mengikis dinding rongga (electrical treeing); pengukuran muatan semu dalam pikocoulomb (pC).</p>
  <h4>Definisi &amp; notasi</h4><p>PDIV tegangan mula peluahan parsial (V); PDEV tegangan padam; q_app muatan semu (pC).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan model tiga kapasitor a-b-c (rongga seri bagian padat, paralel sisa volume). 2) Evaluasi kuat medan rongga E_cav terhadap E_{bd,gas} (3 MV/m). 3) Pastikan tegangan kerja puncak berada jauh di bawah PDIV.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Rongga udara pipih bertebal d_c = 50 μm di dalam isolator epoksi (ε_r = 4,0) tebal d = 2,0 mm mengalami medan 4× lipat lebih kuat daripada epoksi, sehingga peluahan parsial mulai muncul sekitar V_rms ≈ 1,1 kV — jauh sebelum tembus total epoksi. <strong>Latihan:</strong> Jelaskan mengapa pengisian minyak atau impregnasi vakum pada kapasitor kertas/film tegangan tinggi secara drastis menaikkan PDIV.</p>
  <h4>Batas Cakupan</h4><p>Detail instrumentasi detektor PD berbasis IEC 60270 berada pada ranah uji peralatan tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung syarat batas Bab 3B dan pembagian tegangan Bab 4C. Sumber: Kuffel2000, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya tembus seketika menjamin kapasitor HV bebas cacat; peluahan parsial beberapa pC dapat merusak isolator dalam hitungan bulan.</p>
  </details>
  <details>
  <summary><h3>E. Faktor Derating Tegangan dan Margin Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aturan pemilihan tegangan rating U_R berdasarkan tegangan kerja aktual, suhu, dan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan faktor derating standar (misal 50–80% U_R) serta membedakan derating DC, AC puncak, dan lonjakan transien.</p>
  <h4>Poin bahasan</h4><p>Rekomendasi derating per teknologi: keramik/MLCC (50–70% U_R), film PP (70–85% U_R), elektrolit aluminium (75–85% U_R), tantalum padat (≤ 50% U_R!); dampak lonjakan dV/dt dan suhu lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>SF = U_R / V_kerja faktor keamanan tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi tegangan maksimum termasuk ripple puncak dan transien switching. 2) Pilih faktor derating sesuai jenis dielektrik dan suhu. 3) Pilih nilai U_R standar katalog berikutnya yang memenuhi U_R ≥ V_max / DF_tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada rel daya 24 V DC yang mungkin mengalami lonjakan transien hingga 30 V, penggunaan kapasitor tantalum padat mewajibkan rating minimum U_R ≥ 30 / 0,50 = 60 V (dipilih 63 V), bukan 35 V. <strong>Latihan:</strong> Tentukan rating tegangan U_R standar minimum untuk kapasitor elektrolit aluminium pada rel 12 V DC dengan derating 80% dan suhu lingkungan 75 °C.</p>
  <h4>Batas Cakupan</h4><p>Aturan derating spesifik pabrikan selalu diutamakan di atas aturan jempol umum.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemilihan teknologi nyata pada Bab 12–15 dan matriks Bab 18E. Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitor 16 V tepat untuk rel daya 15 V tanpa menyisakan margin untuk riak, lonjakan, atau penuaan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kuat Tembus dan Rapat Energi Berbagai Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel komparatif kuantitatif bahan isolator utama untuk perancangan kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ε_r, E_bd, tan δ, dan rapat energi teoritis ½ε₀ε_r E_bd² dari udara, minyak trafo, kertas, PP, PET, mika, dan keramik.</p>
  <h4>Poin bahasan</h4><p>Komparasi angka kunci: udara kering (ε_r=1; E_bd=3 MV/m), minyak trafo (2,2; 15 MV/m), kertas terimpregnasi (4; 50 MV/m), PET (3,3; 500 MV/m), PP (2,2; 600 MV/m), keramik Kelas 1/2 (10–3000; 10–30 MV/m).</p>
  <h4>Definisi &amp; notasi</h4><p>u_max = ½ ε₀ ε_r E_bd² (J/m³ atau J/cm³).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun data (ε_r, E_bd, tan δ) tiap bahan. 2) Hitung u_max = ½ ε₀ ε_r E_bd². 3) Diskusikan kompromi antara ukuran fisik, rugi disipasi, dan kemampuan swasembuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Meskipun keramik BaTiO₃ memiliki ε_r = 2000, jika kuat tembus efektifnya hanya E_bd = 15 MV/m, nilai u_max = 1,99×10⁶ J/m³ ternyata masih di bawah film polipropilena (3,51×10⁶ J/m³) pada E_bd = 600 MV/m! <strong>Latihan:</strong> Hitung berapa tebal minimum lapisan polipropilena (E_bd = 600 MV/m) dan keramik (E_bd = 15 MV/m) untuk menahan tegangan tembus yang sama yaitu 1000 V.</p>
  <h4>Batas Cakupan</h4><p>Angka E_bd bergantung kuat pada ketebalan spesimen dan kualitas fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan menjadi pembuka perbandingan empat teknologi kapasitor komersial di Bab 12–15. Sumber: Kao2004, Rabuffi2002, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa keramik selalu mampu menyimpan rapat energi lebih besar daripada film polimer semata karena nilai ε_r-nya ribuan kali lebih tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kapasitor Keramik dan MLCC (Kelas 1 dan Kelas 2)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur dan perilaku kapasitor keramik berlapis (MLCC) sesuai standar IEC 60384-8/-9/-21/-22, termasuk fenomena penurunan kapasitansi akibat bias tegangan DC dan penuaan logaritmik.</p>
  <details>
  <summary><h3>A. Perbedaan Keramik Kelas 1 (NP0/C0G) dan Kelas 2 (X7R/X5R/Y5V)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan stabilitas, permitivitas, dan aplikasi kedua kelas utama keramik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara keramik Kelas 1 dan Kelas 2 berdasarkan toleransi pergeseran suhu, linieritas, dan kebutuhan ukuran kompak.</p>
  <h4>Poin bahasan</h4><p>Kelas 1 (C0G/NP0): paraelektrik, ±30 ppm/°C, ε_r ~ 10–100, tan δ < 0,1%, tanpa penuaan/bias DC. Kelas 2 (X7R ±15% −55..125°C; X5R −55..85°C; Y5V +22/−82%): berbasis BaTiO₃, ε_r ~ 1000–10000.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode EIA tiga karakter (mis. X7R = suhu bawah, suhu atas, toleransi ΔC/C); standar IEC 60384-8/-9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terjemahkan kode EIA (X/Y, 5/7/8, R/S/V) menjadi rentang suhu kerja dan batas perubahan kapasitansi ΔC/C sebelum memasukkan komponen ke rangkaian presisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada rangkaian osilator RF presisi 27 MHz, MLCC C0G 100 pF hanya bergeser < 0,3% sepanjang −55 °C hingga +125 °C, sedangkan X7R dapat bergeser hingga ±15% sehingga menggeser frekuensi secara tak terkendali. <strong>Latihan:</strong> Jelaskan mengapa kapasitor keramik Y5V tidak disarankan untuk filter waktu analog atau decoupling rel daya bersuhu kerja tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fisika struktur domain BaTiO₃ dan loop histeresis P–E berada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis struktur internal MLCC di Bab 12B. Sumber: IEC60384_8_9, Kishi2003.</p>
  <h4>Kesalahan umum</h4><p>Memakai MLCC X7R atau Y5V untuk rangkaian pewaktu RC/osilator presisi lalu heran mengapa frekuensi berubah drastis terhadap suhu dan tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Elektroda Berlapis MLCC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana tumpukan ratusan lapisan tipis dielektrik paralel menghasilkan kapasitansi besar dalam paket mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi total MLCC C = (N − 1) ε₀ ε_r A_eff / d dari jumlah lapisan elektroda N.</p>
  <h4>Poin bahasan</h4><p>Lapisan keramik hijau tipis (tebal 0,5–5 μm) diselingi elektroda logam dasar (Ni/Cu, teknologi BME) yang disambung berselang-seling ke dua terminasi ujung; hubungan seri-paralel dalam satu chip.</p>
  <h4>Definisi &amp; notasi</h4><p>N jumlah elektroda internal; N − 1 jumlah lapisan dielektrik aktif; A_eff luas tumpang-tindih efektif (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi jumlah lapisan aktif n_akt = N − 1. 2) Evaluasi C_layer = ε₀ε_r A_eff/d. 3) Kalikan C_tot = n_akt · C_layer.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah MLCC paket 0805 dengan A_eff = 2,0 mm², d = 2,0 μm, ε_r = 2500, dan 200 lapisan aktif menghasilkan kapasitansi total C = 200 × (8,854×10⁻¹²×2500×2×10⁻⁶)/(2×10⁻⁶) = 4,43 μF. <strong>Latihan:</strong> Hitung berapa banyak lapisan dielektrik aktif yang dibutuhkan untuk membuat MLCC 10 μF dengan parameter A_eff, d, dan ε_r yang sama.</p>
  <h4>Batas Cakupan</h4><p>Ketebalan elektroda Ni dan batas isolasi margin tepi membatasi jumlah maksimum lapisan di dalam ukuran paket tetap.</p>
  <h4>Keterkaitan</h4><p>Menerangkan keberhasilan ukuran paket 0402/0603 modern (IEC 60384-21/-22). Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MLCC memiliki satu pelat saja; setiap chip sebenarnya adalah ratusan kapasitor pelat sejajar terhubung paralel.</p>
  </details>
  <details>
  <summary><h3>C. Efek Bias Tegangan DC pada Keramik Kelas 2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan fenomena penurunan drastis kapasitansi efektif saat tegangan DC mendekati U_R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva DC-bias dan menjelaskan alasan fisis penyusutan kapasitas diferensial C(V) = dQ/dV.</p>
  <h4>Poin bahasan</h4><p>Penjenuhan orientasi dipol BaTiO₃ pada medan DC tinggi (orde beberapa MV/m karena d hanya mikrometer); perbedaan tajam antar ukuran paket (0402 turun lebih tajam daripada 1206 pada nilai C dan V sama).</p>
  <h4>Definisi &amp; notasi</h4><p>C_eff(V_DC) kapasitansi efektif pada tegangan bias DC; ΔC/C₀ persentase penurunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari kurva DC-bias resmi pabrikan untuk nomor komponen persis. 2) Baca kapasitansi efektif tepat di V_DC operasi (bukan di 0 V!). 3) Tambahkan komponen paralel atau naikkan ukuran paket/rating tegangan bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> MLCC X5R 10 μF / 6,3 V ukuran 0402 saat diberi tegangan bias 5,0 V DC dapat mengalami penurunan kapasitansi efektif hingga −70%, sehingga nilai riilnya hanya tersisa sekitar 3,0 μF! <strong>Latihan:</strong> Sebuah rangkaian decoupling membutuhkan minimum 10 μF efektif pada rel 5,0 V; berapa kapasitor X5R 10 μF (derating −60% di 5 V) yang harus dirangkai paralel untuk memenuhi syarat?</p>
  <h4>Batas Cakupan</h4><p>Keramik Kelas 1 (NP0/C0G) tidak mengalami efek bias DC yang berarti.</p>
  <h4>Keterkaitan</h4><p>Sering menjadi akar masalah ketidakstabilan regulator switching (LDO/Buck). Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa toleransi ±10% di datasheet tanpa membaca kurva DC-bias saat mendesain filter catu daya menggunakan MLCC Kelas 2.</p>
  </details>
  <details>
  <summary><h3>D. Penuaan Logaritmik dan Reset Termal (Curie Temperature)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan kapasitansi Kelas 2 terhadap waktu sejak pendinginan terakhir di bawah suhu Curie.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kehilangan kapasitansi penuaan menggunakan hukum logaritmik dekade waktu.</p>
  <h4>Poin bahasan</h4><p>Rumus penuaan C(t) = C₀ [1 − k_age log₁₀(t/t₀)]; nilai khas k_age ≈ 1–3% per dekade waktu (jam) untuk X7R; pemulihan kembali kapasitas (de-aging) saat dipanaskan di atas suhu Curie (~125 °C) selama penyolderan reflow.</p>
  <h4>Definisi &amp; notasi</h4><p>k_age laju penuaan per dekade waktu (%/dekade); t₀ waktu acuan (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan k_age dan t₀ (umumnya 1 jam). 2) Evaluasi jumlah dekade log₁₀(t/t₀). 3) Hitung C(t) setelah 1000 jam atau 10 tahun operasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> MLCC X7R 10 μF dengan laju penuaan k_age = 2,0%/dekade akan kehilangan 2% × log₁₀(10.000) = 8,0% kapasitansinya setelah 10.000 jam (~1,14 tahun), menyusut ke 9,2 μF. <strong>Latihan:</strong> Hitung berapa banyak penurunan kapasitansi tambahan antara umur 100 jam dan umur 100.000 jam (~11,4 tahun) untuk laju penuaan 2,5%/dekade.</p>
  <h4>Batas Cakupan</h4><p>Tidak terjadi pada keramik Kelas 1 (C0G/NP0) karena berada pada fase paraelektrik tanpa domain ferroelektrik.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan fisika transisi fase Curie di Buku 12. Sumber: Kishi2003, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyusutan kapasitansi setelah beberapa minggu menandakan kapasitor rusak; itu adalah relaksasi domain normal yang dapat di-reset dengan pemanasan.</p>
  </details>
  <details>
  <summary><h3>E. Efek Mikrofonik dan Risiko Retak Mekanis (Flex Crack)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua isu keandalan khas MLCC: bunyi akustik/tegangan mikrofonik serta keretakan akibat lenturan PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi penyebab derau mikrofonik pada MLCC Kelas 2 dan menjelaskan solusi mekanis (soft termination).</p>
  <h4>Poin bahasan</h4><p>Sifat piezoelektrik residu Kelas 2 yang mengubah getaran mekanis menjadi tegangan riak (dan sebaliknya, *singing capacitors*); keretakan lenturan (*flex crack*) yang memicu hubungan singkat internal; solusi kemasan *flexible termination* dan orientasi paralel sumbu lentur.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan mikrofonik V_m (mV); batas lenturan PCB (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hindari MLCC Kelas 2 pada jalur audio analog sensitif atau pilih C0G/film. 2) Tempatkan MLCC sejajar garis tepi PCB untuk mengurangi tegangan tarik. 3) Gunakan paket *soft termination* pada aplikasi otomotif/industri.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> MLCC X7R yang dipasang di dekat sakelar beban PWM 2 kHz dapat bergetar secara elektrostriktif/piezoelektrik dan menghasilkan dengungan terdengar pada papan sirkuit yang bertindak sebagai papan suara. <strong>Latihan:</strong> Jelaskan mengapa retakan lenturan pada MLCC sering kali tampak baru merusak komponen berbulan-bulan kemudian dalam bentuk arus bocor tinggi atau korsleting tiba-tiba.</p>
  <h4>Batas Cakupan</h4><p>Fisika kopling piezoelektrik kuantitatif dikupas tuntas pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan MLCC sebelum melangkah ke kapasitor film polimer di Bab 13. Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Memasang MLCC ukuran besar (1210/1812) tegak lurus terhadap garis tepi tekuk PCB dekat konektor atau sekrup pemasangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kapasitor Film Polimer dan Kemampuan Swasembuh (Self-Healing)</h2></summary>
<p><strong>Catatan:</strong> Membahas fisika dielektrik polimer pada kapasitor film (PP, PET, PEN, PPS, PTFE), konstruksi gulungan termetalisasi, mekanisme clearing/self-healing, serta keandalan termal dan daya pulsa tinggi tanpa mengulang teori polarisasi mikroskopis Buku 10.</p>
  <details>
  <summary><h3>A. Karakteristik Dielektrik Polimer: PP, PET, PPS, dan PTFE</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan parameter fisik film polimer industri untuk kapasitor daya dan sinyal presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis film polimer berdasarkan konstanta dielektrik ε_r, faktor disipasi tan δ, stabilitas suhu, dan kekuatan tembus listrik.</p>
  <h4>Poin bahasan</h4><p>Polipropilena (PP, MKP): ε_r ≈ 2,2, tan δ ≈ 2×10⁻⁴–5×10⁻⁴ (1 kHz), nonpolar, rugi sangat rendah. Poliester/PET (MKT): ε_r ≈ 3,2–3,3, tan δ ≈ 0,5%, rapat energi lebih tinggi tetapi kurang stabil terhadap suhu/frekuensi. PPS dan PEN untuk suhu tinggi (125–150 °C); PTFE untuk presisi ekstrem hingga 200 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>ε_r = permitivitas relatif film; tan δ = faktor disipasi; d_film = ketebalan film (μm); E_bd = kuat medan tembus (V/μm); kode IEC: KP/MKP (PP), KT/MKT (PET).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerapatan energi u_max = ½ ε₀ ε_r E_op² dan disipasi P = 2πf C V_rms² tan δ untuk menentukan apakah ukuran (PET) atau rugi rendah/stabilitas (PP) yang menjadi batas desain.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kapasitor film 10 μF pada 400 V_rms dan 20 kHz, bila memakai PP (tan δ = 3×10⁻⁴) maka P = 2π(2×10⁴)(10⁻⁵)(400)²(3×10⁻⁴) = 60,3 W; bila memakai PET (tan δ = 5×10⁻³) rugi melonjak menjadi 1005 W sehingga memicu kegagalan termal. <strong>Latihan:</strong> Hitung rasio kerapatan energi teoretis u_PET / u_PP jika keduanya beroperasi pada kuat medan yang sama E_op = 200 V/μm, lalu jelaskan alasan industri memilih PP untuk rangkaian snubber IGBT.</p>
  <h4>Batas Cakupan</h4><p>Sintesis kimia polimerisasi dan sifat mekanik umum polimer di luar fungsi dielektrik kapasitor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kajian material kapasitor setelah keramik di Bab 12 dan menjadi dasar konstruksi film termetalisasi di Bab 13B. Sumber: Rabuffi2002, Kao2004, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor MKT (PET) ber-tan δ tinggi pada rangkaian AC frekuensi tinggi hanya karena volumenya lebih kecil daripada MKP (PP).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Film/Foil vs Film Termetalisasi (Metallized Film)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan struktur elektroda aluminium/seng tipis dan pengaruhnya terhadap rapat energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan arus pulsa kapasitor film/foil dari rapat energi serta fitur swasembuh kapasitor film termetalisasi.</p>
  <h4>Poin bahasan</h4><p>Film/foil memakai foil logam setebal 5–8 μm (ESR sangat rendah, kemampuan dV/dt tinggi). Film termetalisasi mengendapkan uap Al/Zn setebal 10–50 nm langsung pada film sehingga menghemat ruang dan memungkinkan swasembuh; elektroda tersegmentasi (patterned metallization) membatasi arus ke titik gangguan.</p>
  <h4>Definisi &amp; notasi</h4><p>t_m = ketebalan metalisasi (nm); R_s = resistansi lembaran elektroda (Ω/sq); schoopage = penyemprotan logam ujung gulungan untuk kontak terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih film/foil bila puncak arus dI/dt = C·(dV/dt) sangat ekstrem dan ruang tersedia; pilih film termetalisasi tersegmentasi untuk DC-link rapat energi tinggi dengan proteksi swasembuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah lapisan metalisasi aluminium setebal 25 nm dengan resistivitas efektif ρ_eff ≈ 5×10⁻⁸ Ω·m memiliki resistansi lembaran R_s = ρ_eff / t_m = 5×10⁻⁸ / 2,5×10⁻⁸ = 2 Ω/sq, cukup kecil untuk rugi konduksi wajar namun cukup tipis untuk menguap saat busur mikro terjadi. <strong>Latihan:</strong> Jelaskan mengapa kapasitor film termetalisasi tetap memerlukan lapisan semprotan ujung (schoopage) dari paduan seng/timah untuk menyambungkan seluruh lapisan film ke kawat terminal.</p>
  <h4>Batas Cakupan</h4><p>Detail proses deposisi vakum industri (roll-to-roll evaporation chamber) hanya diringkas pada level fungsional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pilihan material di Bab 13A dengan fisika mekanisme clearing pada Bab 13C. Sumber: Rabuffi2002, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor termetalisasi memiliki batas dV/dt setinggi kapasitor film/foil tanpa memeriksa arus puncak dan ketebalan metalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Swasembuh (Self-Healing / Clearing) dan Energi Busur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fisika penguapan lokal elektroda tipis saat terjadi tembus titik cacat film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan waktu clearing, syarat energi busur minimum, dan batas perubahan kapasitansi akibat kejadian swasembuh berulang.</p>
  <h4>Poin bahasan</h4><p>Saat titik lemah film tembus pada medan tinggi, rapat arus ekstrem memanaskan busur mikro (T > 3000 K), menguapkan film lokal menjadi plasma/gas dan mengerosi lapisan metalisasi di sekeliling lubang hingga busur padam dalam 1–10 μs; kapasitor tetap berfungsi dengan kehilangan kapasitansi ΔC sangat kecil (ppm).</p>
  <h4>Definisi &amp; notasi</h4><p>E_cl = energi clearing (mJ); t_cl = durasi clearing (μs); ΔC/C = fraksi kehilangan kapasitansi per kejadian; P_gas = tekanan gas hasil dekomposisi polimer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa kapasitor beroperasi dalam rentang tekanan lilitan dan resistansi lembaran R_s yang memadai agar clearing tidak berubah menjadi hubung singkat permanen; pantau batas end-of-life IEC (biasanya ΔC/C = −2% hingga −5%).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika energi yang tersimpan di sekitar cacat adalah E_cl = 10 mJ dan setiap kejadian clearing mengerosi area metalisasi seluas 0,5 mm² pada kapasitor PP 10 μF (d = 5 μm, ε_r = 2,2), luas total pelat A ≈ C·d/(ε₀ε_r) = 10⁻⁵·5×10⁻⁶/(8,854×10⁻¹²·2,2) ≈ 2,57 m², sehingga ΔC/C per kejadian hanya 0,5×10⁻⁶/2,57 ≈ 1,9×10⁻⁷ (0,19 ppm). <strong>Latihan:</strong> Mengapa nilai tegangan kerja yang terlalu rendah justru dapat membuat proses clearing tidak sempurna saat cacat mikro terbentuk? Uraikan dari sisi energi busur E_cl dan ketersediaan oksigen terikat dalam film.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan hidrodinamika plasma busur clearing tiga dimensi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Merupakan kelanjutan langsung dari konstruksi Bab 13B dan berhubungan dengan mekanisme degradasi serta akhir umur pakai di Bab 13D. Sumber: Rabuffi2002, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitor swasembuh tidak akan pernah gagal; nyatanya akumulasi lubang clearing menurunkan kapasitansi dan meningkatkan ESR hingga memicu runaway termal.</p>
  </details>
  <details>
  <summary><h3>D. Degradasi, Arus Riak, dan Kurva Penurunan Kapasitansi (End-of-Life)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penuaan termal, korona tepi, dan kehilangan kapasitansi bertahap pada film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan penurunan umur pakai kapasitor film menggunakan hukum Arrhenius/medan terbalik dan mengevaluasi risiko arus riak.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penuaan: oksidasi film, pelucutan parsial (korona) pada rongga udara antar-lapisan, korosi elektrokimia metalisasi akibat kelembapan, serta erosi tepi akibat arus riak tinggi. Penuaan dipercepat oleh panas titik panas (hot-spot) dan tegangan DC+AC puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>L(T,V) = umur pakai pada suhu T dan tegangan V; V_0 = tegangan pengenal; ΔT_rise = kenaikan suhu titik panas (°C); PDIV = Partial Discharge Inception Voltage.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model empiris umur film L = L_0 · (V_0 / V)^n · 2^((T_0 − T)/ΔT_half) dengan eksponen tegangan n ≈ 7–10 untuk PP dan ΔT_half ≈ 7–10 °C guna mengevaluasi margin derating desain.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Jika kapasitor MKP memiliki umur L_0 = 100.000 jam pada V_0 = 1000 V dan T_0 = 70 °C (n = 8, ΔT_half = 8 °C), penurunan tegangan menjadi 850 V pada suhu yang sama memperpanjang umur teoretis menjadi 100.000 × (1000/850)⁸ ≈ 367.000 jam. <strong>Latihan:</strong> Hitung faktor percepatan umur jika suhu titik panas (hot-spot) sebuah kapasitor film naik dari 70 °C menjadi 86 °C pada tegangan tetap dengan ΔT_half = 8 °C.</p>
  <h4>Batas Cakupan</h4><p>Analisis kimia oksidasi radikal bebas tingkat molekuler tidak dirinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan batas tembus dari Bab 11 ke umur operasi jangka panjang dan menyiapkan analisis aplikasi PFC di Bab 17. Sumber: Rabuffi2002, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu ambien ruang sebagai dasar estimasi umur tanpa menambahkan kenaikan suhu internal ΔT_rise akibat arus riak.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitor Film Pengaman (Safety Class X dan Y) untuk Jala-Jala AC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan klasifikasi kapasitor interferensi elektromagnetik (EMI) yang terhubung langsung ke jala-jala AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kapasitor film kelas X1/X2 atau Y1/Y2 sesuai posisi rangkaian (antar-fasa vs fasa-ke-bumi) berdasarkan standar keselamatan.</p>
  <h4>Poin bahasan</h4><p>Kelas X (X1, X2, X3): dipasang antar-saluran (line-to-line); bila gagal hubung singkat berisiko kebakaran namun tidak menyetrum sasis. Kelas Y (Y1, Y2, Y4): dipasang dari saluran ke bumi pelindung (line-to-ground); kegagalan hubung singkat berisiko sengatan listrik sehingga wajib memiliki ketahanan impuls tinggi dan gagal terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>V_imp = tegangan uji impuls petir (kV); X2 = uji impuls 2,5 kV; X1 = 4 kV; Y2 = 5 kV; Y1 = 8 kV (IEC 60384-14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa posisi pemasangan pada filter EMI: gunakan minimal X2 di antara L–N pada jala-jala 230 V_rms dan Y1/Y2 di antara L/N–PE dengan batas arus bocor aman (biasanya < 0,25–0,75 mA per alat).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kapasitor Y2 4,7 nF pada jala-jala 230 V_rms 50 Hz, arus bocor kapasitif ke bumi adalah I_leak = 2π(50)(4,7×10⁻⁹)(230) = 0,340 mA, masih aman di bawah ambang sentuh tipikal peralatan kelas I (0,75 mA). <strong>Latihan:</strong> Mengapa kapasitor MKP DC 630 V biasa dilarang menggantikan kapasitor X2 275 V_AC pada masukan jala-jala listrik 230 V_rms meskipun rating tegangannya tampak lebih tinggi?</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi uji nyala api (UL 94 V-0) dan tata letak jarak rambat PCB (creepage/clearance) merujuk langsung ke standar keselamatan instalasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kapasitor film daya dan menjadi prasyarat filter EMI di Bab 16. Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Menukar kapasitor Y dengan kapasitor X pada jalur L/N ke sasis logam yang dapat disentuh pengguna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kapasitor Elektrolit (Aluminium dan Tantalum)</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip lapisan oksida anoda yang sangat tipis pada kapasitor elektrolit aluminium (Al₂O₃) dan tantalum (Ta₂O₅), struktur katoda elektrolit cair/polimer, karakteristik polaritas, arus riak, serta mekanisme kegagalan dan umur pakai.</p>
  <details>
  <summary><h3>A. Fisika Lapisan Oksida Anoda (Al₂O₃ dan Ta₂O₅) yang Ultra-Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana proses anodisasi elektrokimia menghasilkan ketebalan dielektrik orde nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketebalan lapisan oksida pembentuk dielektrik dari tegangan pembentukan V_f dan menjelaskan sumber kapasitansi volumetrik tinggi.</p>
  <h4>Poin bahasan</h4><p>Al₂O₃ amorf (ε_r ≈ 8–10, ketebalan tumbuh ~1,3–1,5 nm/V pembentukan); Ta₂O₅ (ε_r ≈ 25–27, ketebalan ~1,6–2,0 nm/V). Permukaan foil di-etching atau disinter menjadi bubuk berpori sehingga luas efektif A meningkat 20–200×.</p>
  <h4>Definisi &amp; notasi</h4><p>V_f = tegangan anodisasi/pembentukan (V); k_ox = laju pertumbuhan oksida (nm/V); d_ox = k_ox · V_f; A_eff = luas permukaan efektif hasil etsa/sinter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan C = ε₀ ε_r A_eff / (k_ox V_f) untuk melihat trade-off langsung antara tegangan rating dan kapasitansi per satuan volume (CV product).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kapasitor aluminium 50 V dengan tegangan pembentukan V_f ≈ 70 V dan k_ox = 1,4 nm/V, tebal oksida hanya d_ox = 98 nm. Dengan ε_r = 9, kapasitansi per luas efektif mencapai C/A_eff = 8,854×10⁻¹² × 9 / (98×10⁻⁹) = 0,813 mF/m² (81,3 nF/cm²); etsa foil 100× menghasilkan ~8,1 μF/cm² foil. <strong>Latihan:</strong> Bandingkan kapasitansi per satuan luas efektif (nF/cm²) antara Al₂O₃ (ε_r = 9, k_ox = 1,4 nm/V) dan Ta₂O₅ (ε_r = 26, k_ox = 1,7 nm/V) pada tegangan pembentukan yang sama V_f = 50 V.</p>
  <h4>Batas Cakupan</h4><p>Reaksi elektrokimia bak etsa industri dan mekanisme detail pertumbuhan oksida berpori tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Membandingkan pendekatan ultra-tipis oksida ini dengan film polimer di Bab 13 dan membuka struktur elektrolit cair/polimer di Bab 14B. Sumber: Ho2010, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor elektrolit dapat menahan tegangan terbalik; tegangan balik mereduksi/merusak lapisan oksida tipis sehingga menghasilkan gas hidrogen dan panas.</p>
  </details>
  <details>
  <summary><h3>B. Elektrolit Cair, Padat MnO₂, dan Polimer Konduktif (PEDOT)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran katoda elektrolit terhadap ESR, respons suhu, dan mode kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan karakteristik ESR, perilaku suhu rendah, dan risiko terbakar antara elektrolit cair, MnO₂ padat, dan polimer konduktif.</p>
  <h4>Poin bahasan</h4><p>Elektrolit cair (garam organik/glikol): dapat memperbaiki oksida (re-forming) namun mudah mengering dan ESR melonjak saat dingin. Tantalum MnO₂: stabil dan berumur panjang namun dapat memicu pembakaran eksotermik (thermal ignition) saat hubung singkat. Polimer konduktif (PEDOT:PSS): konduktivitas tinggi, ESR sangat rendah, gagal relatif aman tanpa api.</p>
  <h4>Definisi &amp; notasi</h4><p>ESR_e = komponen resistansi elektrolit; σ_e = konduktivitas ionik/elektronik elektrolit; T_max = suhu operasi maksimum (85, 105, 125 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang catu daya switching (SMPS), periksa rasio ESR(−40 °C)/ESR(25 °C): elektrolit cair bisa naik 5–20×, sedangkan polimer konduktif tetap hampir datar (< 1,5×).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah kapasitor aluminium cair 470 μF 25 V mungkin memiliki ESR = 120 mΩ pada 25 °C, sementara versi polimer konduktif berdimensi sama mencapai ESR = 12 mΩ, memangkas rugi I²·ESR akibat arus riak 2 A_rms dari 0,48 W menjadi 0,048 W. <strong>Latihan:</strong> Jelaskan mengapa tantalum berbasis MnO₂ biasanya mensyaratkan derating tegangan minimal 50% (mis. rating 16 V untuk rel 5–8 V), sementara tantalum polimer cukup 10–20%.</p>
  <h4>Batas Cakupan</h4><p>Sintesis kimia monomer PEDOT:PSS berada di luar cakupan fisika kapasitor buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur fisik internal ke parameter ESR model Bab 9 dan umur pakai di Bab 14D. Sumber: Ho2010, IEC60384_1.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kapasitor polimer konduktif pada motherboard/konverter DC-DC dengan elektrolit cair biasa tanpa mengecek batas rugi daya riak ESR.</p>
  </details>
  <details>
  <summary><h3>C. Polaritas, Arus Bocor, dan Prosedur Re-forming Penyimpanan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku arus bocor non-linier dan fenomena penipisan oksida saat disimpan lama tanpa bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan prosedur re-forming bertahap yang aman dan menghitung arus bocor tipikal dari spesifikasi katalog.</p>
  <h4>Poin bahasan</h4><p>Selama penyimpanan tanpa tegangan pada suhu tinggi, elektrolit cair sedikit melarutkan lapisan oksida tipis sehingga arus bocor melonjak tajam saat pertama diberi tegangan. Re-forming menerapkan tegangan bertahap melalui resistor pembatas arus hingga oksida kembali menebal dan arus bocor stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>I_leak = arus bocor tunak (μA); aturan katalog aluminium umum: I_leak ≤ 0,01·C(μF)·V_R(V) atau 3 μA (mana yang lebih besar) setelah 2 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi arus re-forming dengan resistor seri R_s ≈ V_R / I_max (mis. 1–5 mA) dan naikkan tegangan bertahap (25%, 50%, 75%, 100% V_R) sambil memantau tegangan kapasitor hingga mendekati V_sumber.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kapasitor elektrolit 2200 μF 400 V yang disimpan 5 tahun, batas arus bocor nominal katalog adalah 0,01 × 2200 × 400 = 8800 μA (8,8 mA). Bila dire-forming dengan resistor seri 100 kΩ pada 400 V, arus awal dibatasi 4 mA dan disipasi resistor awal 1,6 W. <strong>Latihan:</strong> Mengapa kapasitor elektrolit aluminium non-polar (bipolar) yang dibuat dengan menyambung dua anoda teroksidasi memiliki volume kira-kira dua kali lebih besar daripada versi polar berkapasitansi sama?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengujian pabrik atau standar penerimaan lot penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep arus bocor Bab 10 khusus untuk dielektrik oksida anoda yang bersifat asimetris (searah). Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan alat audio atau SMPS tua bertegangan tinggi ke stopkontak setelah bertahun-tahun disimpan tanpa re-forming.</p>
  </details>
  <details>
  <summary><h3>D. Hukum 10 °C Arrhenius, Pengeringan Elektrolit, dan Estimasi Umur</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak suhu ambien dan pemanasan internal akibat arus riak terhadap umur kapasitor cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung estimasi umur pakai operasional L_op dari data katalog L_0, suhu ambien T_a, dan kenaikan suhu riak ΔT_ripple.</p>
  <h4>Poin bahasan</h4><p>Laju penguapan uap pelarut elektrolit melalui segel karet (bung) mengikuti kinetika Arrhenius yang sering disederhanakan sebagai aturan penggandaan umur tiap penurunan 10 °C. Ketika 30–50% elektrolit hilang, ESR naik tajam dan kapasitansi turun di bawah batas spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>L_op = L_0 · 2^((T_max − T_core)/10); T_core = T_a + ΔT_ripple; ΔT_ripple = (I_rms / I_rms,rated)² · ΔT_max (tipikal ΔT_max = 5–10 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus riak efektif berbobot frekuensi I_rms,eff menggunakan faktor pengali frekuensi katalog, tentukan T_core, lalu terapkan rumus eksponensial 10 °C (dibatasi batas segel fisik ~15 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kapasitor 105 °C dengan L_0 = 5000 jam dioperasikan pada T_a = 65 °C dan pemanasan internal ΔT_ripple = 10 °C (sehingga T_core = 75 °C). Estimasi umur adalah L_op = 5000 × 2^((105−75)/10) = 5000 × 2³ = 40.000 jam (≈ 4,57 tahun operasi kontinu). <strong>Latihan:</strong> Hitung sisa estimasi umur pakai jika suhu ambien di sekitar kapasitor pada contoh di atas naik dari 65 °C menjadi 85 °C akibat kegagalan kipas pendingin.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme degradasi elastomer segel pada paparan ozon atau pelarut eksternal tidak dihitung dalam model sederhana ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan kapasitor bulk pada catu daya dan berbanding lurus dengan analisis termal Bab 8D. Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Menyusun kapasitor elektrolit rapat di samping heatsink transistor daya panas tanpa memperhitungkan penurunan umur eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Venting Keselamatan, Lonjakan Arus, dan Aplikasi Bulk SMPS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fitur keamanan mekanik (alur pelepasan tekanan) dan tata cara desain kapasitor bulk berdaya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tanda kegagalan mekanis elektrolit dan menerapkan kriteria seleksi untuk penapis masukan DC-bus penyearah.</p>
  <h4>Poin bahasan</h4><p>Saat terjadi overvoltage atau pembalikan polaritas, gas H₂ terbentuk cepat sehingga memicu pembukaan alur tekanan (score vent/safety vent) guna mencegah ledakan wadah. Pada aplikasi bulk SMPS, ukuran kapasitor ditentukan oleh waktu tahan (hold-up time) dan batas arus riak RMS 100/120 Hz + frekuensi switching.</p>
  <h4>Definisi &amp; notasi</h4><p>t_hold = ½ C (V_1² − V_2²) / P_out; V_1 = tegangan DC awal; V_2 = tegangan minimum konverter; P_out = daya beban/efisiensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai C minimum dari kebutuhan hold-up time, lalu periksa bahwa arus riak puncak dan RMS tidak melebihi batas katalog yang sudah dikoreksi suhu dan frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk catu daya P_in = 300 W dengan V_1 = 380 V, V_2 = 280 V, dan t_hold = 20 ms, diperlukan kapasitansi bulk minimum C = 2 · P_in · t_hold / (V_1² − V_2²) = 2(300)(0,02)/(144400−78400) = 181,8 μF (dipilih standar 220 μF atau 270 μF). <strong>Latihan:</strong> Jika desain di atas memerlukan hold-up time 30 ms dengan efisiensi konverter η = 90% dan daya keluaran P_out = 300 W, berapa kapasitansi minimum yang harus dipasang?</p>
  <h4>Batas Cakupan</h4><p>Topologi PFC aktif dan rangkaian kontroler PWM hanya disinggung sebagai pemberi konteks tegangan V_1.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok kapasitor dielektrik klasik sebelum beralih ke mekanisme lapis ganda elektrokimia pada Bab 15. Sumber: IEC60384_1, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kapasitas μF saat memilih kapasitor bulk SMPS lalu mengabaikan batas arus riak 100 Hz sehingga kapasitor menggembung dalam hitungan bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Superkapasitor dan Kapasitor Lapis Ganda Elektrokimia (EDLC)</h2></summary>
<p><strong>Catatan:</strong> Membahas prinsip penyimpanan energi elektrostatik tanpa reaksi redoks bulk pada antarmuka karbon berpori–elektrolit (EDLC), model Stern-Gouy-Chapman, sel asimetris/pseudokapasitor, karakteristik tegangan rendah dan ESR, serta rangkaian penyeimbang seri.</p>
  <details>
  <summary><h3>A. Lapis Ganda Elektrokimia: Model Helmholtz, Gouy-Chapman, dan Stern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pemisahan muatan pada jarak sub-nanometer menghasilkan kapasitansi orde Farad hingga ribuan Farad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi spesifik lapis ganda dari rumus Helmholtz dan membedakan lapisan kompak (Stern) dari lapisan difus.</p>
  <h4>Poin bahasan</h4><p>Pada antarmuka elektroda konduktif dan elektrolit cair, ion terlarut membentuk lapis ganda tipis d_H ≈ 0,3–1 nm. Model Helmholtz mengasumsikan kapasitor pelat sejajar murni; Gouy-Chapman menambahkan distribusi Boltzmann ion difus; Stern menggabungkannya secara seri (1/C_dl = 1/C_H + 1/C_diff).</p>
  <h4>Definisi &amp; notasi</h4><p>C_H = ε₀ ε_r / d_H (F/m²); 1/C_dl = 1/C_H + 1/C_diff; SSA = luas permukaan spesifik karbon aktif (m²/g, tipikal 1000–2500 m²/g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan batas atas kapasitansi per gram dari C_grav ≈ (ε₀ ε_r / d_H) · SSA_eff, mengingat hanya pori yang dapat diakses ukuran ion tersolvasi/desolvasi yang berkontribusi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan ε_r = 10, d_H = 0,5 nm, maka kapasitansi antarmuka Helmholtz adalah C_H = 8,854×10⁻¹² × 10 / 5×10⁻¹⁰ = 0,177 F/m² (17,7 μF/cm²). Untuk karbon berpori efektif SSA_eff = 1000 m²/g, kapasitansi spesifik mencapai ~177 F/g. <strong>Latihan:</strong> Hitung kapasitansi spesifik teoretis per gram jika pori karbon aktif memiliki SSA_eff = 1200 m²/g, d_H = 0,6 nm, dan ε_r efektif di dalam pori terkurung adalah 8.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kimia reaksi Faraday baterai litium-ion dan simulasi dinamika molekuler pelarut ionik tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri pelat sejajar Bab 2A ke skala antarmuka nano dan mendasari pemilihan material karbon di Bab 15B. Sumber: Conway1999, SimonGogotsi2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh luas permukaan pengukuran BET otomatis terpakai sebagai kapasitansi; pori terlalu sempit atau terlalu jauh tidak efektif terbasahi ion.</p>
  </details>
  <details>
  <summary><h3>B. Material Elektroda Karbon Berpori, Pseudokapasitor, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karbon aktif, CNT/grafena, oksida logam transisi, serta sel hibrida litium-ion capacitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyimpanan murni elektrostatik (EDLC) dari pseudokapasitansi redoks cepat permukaan dan menjelaskan dampak ukuran pori terhadap kapasitansi.</p>
  <h4>Poin bahasan</h4><p>EDLC memakai karbon aktif (AC), carbide-derived carbon (CDC), atau grafena; penyesuaian ukuran pori mendekati diameter ion terdesolvasi meningkatkan kapasitansi secara anomali. Pseudokapasitor (RuO₂, MnO₂, polimer konduktif) memanfaatkan transfer muatan cepat di permukaan. Sel hibrida menggabungkan satu elektroda tipe baterai dengan satu elektroda karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>E_s = energi spesifik (Wh/kg); P_s = daya spesifik (kW/kg); ΔV = jendela tegangan elektrolit (V); Q_redox = muatan pseudokapasitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram Ragone (P_s vs E_s) untuk memosisikan komponen: EDLC tipikal E_s ≈ 5–10 Wh/kg dengan P_s > 10 kW/kg; baterai Li-ion E_s ≈ 150–250 Wh/kg namun P_s jauh lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah superkapasitor silinder 100 F, 2,7 V dengan ESR = 10 mΩ menyimpan energi E = ½(100)(2,7)² = 364,5 J (0,1013 Wh) dan mampu menghasilkan daya beban maksimum P_max = V² / (4·ESR) = 2,7² / 0,04 = 182,25 W. <strong>Latihan:</strong> Bila sebuah modul terdiri dari 10 sel superkapasitor 100 F, 2,7 V, ESR = 10 mΩ yang disusun seri, hitung kapasitansi total, tegangan total, energi total (J dan Wh), serta daya maksimum P_max modul.</p>
  <h4>Batas Cakupan</h4><p>Detail sintesis laboratorium karbon aerogel dan oksida logam tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar fisika Bab 15A dan membatasi jendela tegangan elektrolit pada Bab 15C. Sumber: SimonGogotsi2008, Conway1999.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan tegangan kerja dan resistansi internal antara elektrolit berair (≤ 1,0–1,2 V) dan elektrolit organik (2,7–3,0 V).</p>
  </details>
  <details>
  <summary><h3>C. Elektrolit (Berair, Organik, Cairan Ionik) dan Jendela Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas kestabilan elektrokimia pelarut yang menentukan batas tegangan maksimum sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan energi tersimpan akibat perluasan jendela tegangan dari elektrolit berair ke organik atau cairan ionik.</p>
  <h4>Poin bahasan</h4><p>Elektrolit berair (H₂SO₄, KOH): konduktivitas tinggi (ESR rendah), aman/murah, tetapi dibatasi elektrolisis air pada ~1,0–1,23 V. Elektrolit organik (TEABF₄ dalam asetonitril atau propilena karbonat): V_max ≈ 2,7–2,85 V (asetonitril ber-ESR lebih rendah). Cairan ionik: V_max hingga 3,5–4,0 V namun viskositas tinggi dan mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>E = ½ C V_max²; jendela stabilitas elektrokimia (ESW = Electrochemical Stability Window); ν = viskositas elektrolit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan perluasan V_max ketika target desain adalah rapat energi karena E tumbuh kuadratik terhadap V_max; perhatikan batas toksisitas/titik nyala asetonitril untuk aplikasi tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada kapasitansi yang sama C = 100 F, perpindahan dari elektrolit berair (V_max = 1,0 V) ke elektrolit organik (V_max = 2,7 V) meningkatkan energi tersimpan sebesar (2,7/1,0)² = 7,29×, yaitu dari 50 J menjadi 364,5 J. <strong>Latihan:</strong> Hitung persentase kenaikan energi tersimpan jika teknologi elektrolit meningkat dari V_max = 2,7 V menjadi 3,0 V pada kapasitansi sel yang sama.</p>
  <h4>Batas Cakupan</h4><p>Kimia dekomposisi elektrolit berlebih pada tegangan di atas ESW hanya dirangkum sebagai batas keamanan operasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuat untuk kebutuhan penyeimbangan tegangan seri di Bab 15D. Sumber: SimonGogotsi2008, IEC62391_2.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan sel organik 2,7 V pada 3,0 V terus-menerus tanpa spesifikasi pabrik; dekomposisi pelarut menghasilkan gas CO₂/CH₄ dan pembengkakan sel.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Seri, Penyeimbangan Tegangan (Balancing), dan Self-Discharge</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembagian tegangan tidak merata pada tumpukan sel seri akibat variasi arus bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang resistor penyeimbang pasif agar sel dengan arus bocor terkecil tidak mengalami overvoltage pada kondisi tunak.</p>
  <h4>Poin bahasan</h4><p>Saat beberapa sel EDLC dihubungkan seri untuk tegangan sistem 12 V, 24 V, atau 48 V, toleransi kapasitansi (±20%) mendominasi pembagian tegangan transien, sedangkan perbedaan arus bocor mendominasi pembagian tegangan tunak. Self-discharge terjadi karena redistribusi muatan dalam pori dan reaksi redoks residu.</p>
  <h4>Definisi &amp; notasi</h4><p>I_bal = arus resistor penyeimbang (mA); R_bal = V_cell / I_bal; aturan praktis: I_bal ≥ 10 · I_leak,max; P_bal = V_cell² / R_bal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih R_bal berdasarkan arus bocor terburuk I_leak,max di suhu tertinggi untuk balancing pasif; bila efisiensi energi siaga sangat kritis, gunakan IC balancing aktif (switched capacitor/inductor).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk rangkaian seri 6 sel superkapasitor 2,7 V (total 16,2 V) dengan arus bocor terburuk I_leak,max = 0,2 mA, gunakan arus penyeimbang I_bal = 2 mA sehingga R_bal = 2,7 / 0,002 = 1,35 kΩ (dipilih 1,2 kΩ atau 1,5 kΩ). Disipasi per resistor hanya 2,7² / 1350 = 5,4 mW. <strong>Latihan:</strong> Hitung nilai resistor penyeimbang R_bal dan total daya disipasi siaga untuk tumpukan 18 sel 2,7 V (48,6 V) dengan I_leak,max = 0,5 mA jika digunakan faktor desain I_bal = 10·I_leak,max.</p>
  <h4>Batas Cakupan</h4><p>Skema pengontrol BMS (Battery Management System) berbasis mikrokontroler tingkat lanjut tidak dirancang rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis seri Bab 4A dan arus bocor Bab 10 ke tantangan praktis modul EDLC. Sumber: IEC62391_2, Conway1999.</p>
  <h4>Kesalahan umum</h4><p>Menyusun dua atau lebih superkapasitor secara seri tanpa rangkaian balancing; dalam beberapa jam sel berarus bocor kecil akan melebihi V_max dan rusak permanen.</p>
  </details>
  <details>
  <summary><h3>E. Karakterisasi Standar IEC 62391-2 dan Aplikasi Daya Puncak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan protokol uji kapasitansi arus konstan dan resistansi DC (ESR_DC) serta contoh penerapan daya puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi dan ESR_DC dari kurva pelepasan arus konstan standar IEC 62391-2 dan menilai kelayakan aplikasi buffer daya.</p>
  <h4>Poin bahasan</h4><p>IEC 62391-2 menetapkan metode pelepasan arus konstan (CC discharge) antara 0,8 V_R dan 0,4 V_R untuk mengukur kapasitansi C = I · Δt / (V_1 − V_2) dan pengukuran lompatan tegangan instan ΔV_drop untuk ESR_DC = ΔV_drop / I. Aplikasi: pengereman regeneratif, start dingin kendaraan, ride-through UPS singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>C = I · (t_2 − t_1) / (V_1 − V_2); ESR_DC = ΔV_drop / I; V_1 = 0,8 V_R; V_2 = 0,4 V_R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi sel pada tegangan V_R selama 30 menit (taper charge), lepas dengan arus konstan sesuai kelas daya (mA/F), ukur ΔV_drop pada awal pelepasan untuk ESR_DC, lalu ukur Δt antara 0,8 V_R dan 0,4 V_R.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada uji IEC 62391-2 sebuah sel 300 F, 2,7 V dilepas dengan arus konstan I = 15 A. Tegangan anjlok instan sebesar ΔV_drop = 0,045 V lalu turun dari 2,16 V (0,8 V_R) ke 1,08 V (0,4 V_R) dalam waktu Δt = 21,6 s. Maka ESR_DC = 0,045 / 15 = 3,0 mΩ dan C = 15 × 21,6 / (2,16 − 1,08) = 300,0 F. <strong>Latihan:</strong> Sebuah sistem UPS memerlukan pulsa 500 W selama 10 detik (5000 J). Jika tegangan superkapasitor diizinkan turun dari 24 V ke 12 V (75% energi terpakai), hitung kapasitansi ekivalen bank minimum yang dibutuhkan (abaikan ESR sementara).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ekonomi biaya per Wh terhadap baterai LFP atau timbal-asam berada di luar cakupan fisika buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teknologi kapasitor sebelum membahas sintesis aplikasi rangkaian di Bab 16–18. Sumber: IEC62391_2, SimonGogotsi2008.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kapasitansi superkapasitor dengan meter LCR 1 kHz; pada 1 kHz ion tidak sempat masuk ke pori karbon dalam sehingga pembacaan turun hingga 90% dari nilai DC sebenarnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Filter, Bypass, dan Decoupling pada Elektronika</h2></summary>
<p><strong>Catatan:</strong> Membahas pemanfaatan sifat ketergantungan frekuensi kapasitor nyata (ESR, ESL, SRF) untuk tapis pasif RC/LC, decoupling rel daya IC digital kecepatan tinggi, bypass AC pada penguat analog, serta tata letak PCB dan seleksi anti-resonansi.</p>
  <details>
  <summary><h3>A. Tapis Pasif RC dan LC: Fungsi Alih dan Batas Frekuensi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh ESR, ESL, dan toleransi kapasitor terhadap kurva redaman filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi potong f_c tapis RC/LC dan menjelaskan mengapa redaman pita henti memburuk di atas frekuensi resonansi diri (SRF).</p>
  <h4>Poin bahasan</h4><p>Pada filter lolos-rendah RC orde satu, f_c = 1/(2πRC) dengan kemiringan −20 dB/dekade. Filter LC orde dua memberikan −40 dB/dekade dengan frekuensi sudut f_0 = 1/(2π√(LC)) dan faktor kualitas Q. Pada frekuensi f > SRF, kapasitor bersifat induktif sehingga redaman berhenti meningkat atau malah memantul naik.</p>
  <h4>Definisi &amp; notasi</h4><p>f_c = 1/(2πRC); f_0 = 1/(2π√(LC)); H(jω) = V_out/V_in; SRF = 1/(2π√(L_ESL·C)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kapasitor dengan SRF minimal 3–5× di atas frekuensi interferensi tertinggi yang ingin diredam; gunakan kapasitor Kelas 1 (C0G) atau PP untuk frekuensi potong presisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Filter RC dengan R = 1 kΩ dan C = 100 nF memiliki f_c = 1/(2π·1000·10⁻⁷) = 1591,5 Hz. Jika kapasitor memiliki ESL = 1 nH, maka SRF = 1/(2π√(10⁻⁹·10⁻⁷)) = 15,92 MHz; pada 100 MHz kapasitor gagal mem-bypass karena |Z_ESL| = 0,628 Ω terus naik. <strong>Latihan:</strong> Hitung nilai kapasitansi C yang dibutuhkan agar filter lolos-rendah RC dengan R = 4,7 kΩ memiliki frekuensi potong f_c = 10 kHz, dan sebutkan jenis dielektrik yang paling tepat.</p>
  <h4>Batas Cakupan</h4><p>Sintesis filter aktif (Sallen-Key, Chebyshev orde tinggi dengan op-amp) tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan model RLC seri dari Bab 9A ke rangkaian pemrosesan sinyal. Sumber: PurcellMorin2013, IEC60384_8_9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan filter lolos-rendah RC menggunakan kapasitor 10 μF tunggal tetap efektif menyaring derau switching 50 MHz.</p>
  </details>
  <details>
  <summary><h3>B. Decoupling Rel Daya Digital dan Target Impedansi PDN</h3></summary>
  <p><strong>Catatan:</strong> Merancang jaringan distribusi daya (Power Distribution Network) dengan kombinasi kapasitor paralel bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung target impedansi Z_target dan mengidentifikasi bahaya puncak anti-resonansi akibat kapasitor paralel ber-Q tinggi.</p>
  <h4>Poin bahasan</h4><p>IC digital menarik pulsa arus cepat ΔI dalam waktu naik t_r yang memicu penurunan tegangan ΔV = L·dI/dt. Jaringan decoupling menjaga |Z_PDN(f)| ≤ Z_target = (V_DD × ripple%) / ΔI_max menggunakan kombinasi kapasitor bulk (elektrolit), menengah (MLCC 1–10 μF), dan frekuensi tinggi (MLCC 10–100 nF).</p>
  <h4>Definisi &amp; notasi</h4><p>Z_target = ΔV_max / ΔI_max; f_knee ≈ 0,5 / t_r; puncak anti-resonansi muncul ketika cabang induktif C_besar beresonansi paralel dengan cabang kapasitif C_kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan Z_target dan f_knee dari spesifikasi IC, tempatkan nilai kapasitansi yang bertingkat secara terukur dengan ESR terkendali agar puncak anti-resonansi tidak melewati batas Z_target.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Prosesor 1,2 V dengan toleransi riak ±5% (ΔV_max = 60 mV) dan lonjakan arus transien ΔI_max = 3 A memerlukan target impedansi PDN Z_target = 0,06 / 3 = 20 mΩ dari DC hingga f_knee ≈ 0,5 / (0,5 ns) = 1 GHz. <strong>Latihan:</strong> Hitung target impedansi PDN untuk rel FPGA 1,0 V dengan toleransi riak ±3% dan arus transien maksimum 5 A, lalu jelaskan mengapa satu kapasitor 100 μF dengan ESL = 5 nH tidak memadai di atas 1 MHz.</p>
  <h4>Batas Cakupan</h4><p>Simulasi bidang daya (power plane) PCB 3D full-wave electromagnetic solver di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan resonansi paralel dan seri Bab 9 dengan praktik perancangan elektronik modern. Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Memasang banyak kapasitor identik tanpa memperhitungkan induktansi via/jejak PCB yang sebenarnya mendominasi impedansi di atas 50 MHz.</p>
  </details>
  <details>
  <summary><h3>C. Bypass AC, Kopling Sinyal, dan Distorsi Dielektrik Audio</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak koefisien tegangan dan sifat piezoelektrik dielektrik terhadap distorsi sinyal analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kapasitor kopling dan bypass analog untuk meminimalkan distorsi harmonik total (THD) dan derau mikrofonik.</p>
  <h4>Poin bahasan</h4><p>Pada kapasitor kopling seri (memblokir DC, meloloskan AC), frekuensi potong bawah adalah f_L = 1/(2π R_in C). Dielektrik feroelektrik Kelas 2 (X7R/Y5V) menunjukkan ketergantungan kapasitansi terhadap tegangan sinyal instan sehingga menimbulkan distorsi harmonik genap/ganjil, ditambah efek mikrofonik (piezoelektrik) saat PCB bergetar.</p>
  <h4>Definisi &amp; notasi</h4><p>THD = Total Harmonic Distortion; f_L = 1/(2π R_in C); efek mikrofonik = timbulnya tegangan derau ΔV akibat regangan mekanis pada MLCC Kelas 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jalur sinyal audio dan sensor sensitif, gunakan kapasitor PP (MKP) atau keramik Kelas 1 (C0G/NP0); pilih kapasitansi sehingga f_L ≤ 0,1 × f_sinyal,min agar pergeseran fasa minimal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk penguat audio dengan impedansi masukan R_in = 10 kΩ dan kebutuhan respons rata hingga 20 Hz, memilih f_L = 2 Hz memerlukan C = 1/(2π·10⁴·2) = 7,96 μF (dipilih film 10 μF, menghasilkan f_L = 1,59 Hz). <strong>Latihan:</strong> Mengapa kapasitor keramik X7R sering menimbulkan bunyi denging (acoustic singing) atau derau mikrofonik saat dipasang di dekat rangkaian catu daya PWM atau penguat mikrofon?</p>
  <h4>Batas Cakupan</h4><p>Fisika domain feroelektrik dan mekanisme piezoelektrik intrinsik dibahas mendalam pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menerapkan klasifikasi dielektrik Bab 12A dan Bab 13A langsung ke skenario integritas sinyal analog. Sumber: IEC60384_8_9, Kishi2003.</p>
  <h4>Kesalahan umum</h4><p>Memakai MLCC X5R/X7R murah sebagai kapasitor kopling penguat mikrofon atau filter audio presisi lalu mengira distorsi berasal dari op-amp.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Tata Letak PCB, Induktansi Mounting (ESL_mount), dan Via</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kontribusi geometri jejak PCB dan jarak via terhadap impedansi efektif kapasitor terpasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tambahan induktansi loop dari panjang jejak dan via serta menerapkan aturan tata letak induktansi rendah.</p>
  <h4>Poin bahasan</h4><p>Induktansi efektif total bukanlah ESL internal kapasitor saja, melainkan L_total = L_ESL + L_pad + L_trace + L_via. Jejak sempit sepanjang 5 mm dan dua via dapat menambah 4–6 nH, yang jauh melampaui ESL internal MLCC 0402 (~0,3 nH).</p>
  <h4>Definisi &amp; notasi</h4><p>L_trace ≈ 0,5–1,0 nH/mm (tipikal mikrostrip); L_via ≈ 0,5–1,2 nH per via; L_eff = L_ESL + L_mount.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan kapasitor decoupling sedekat mungkin dengan pin daya/ground IC, gunakan pasangan via paralel sedekat pad (via-in-pad atau side-by-side via), dan perpendek jarak ke bidang daya/ground.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> MLCC 0603 dengan L_ESL = 0,6 nH yang dipasang dengan jejak 4 mm (≈ 3 nH) dan 2 via (≈ 1,4 nH) memiliki L_eff = 5,0 nH. Untuk C = 100 nF, SRF anjlok dari 20,5 MHz (komponen ideal) menjadi 1/(2π√(5×10⁻⁹·10⁻⁷)) = 7,12 MHz. <strong>Latihan:</strong> Hitung persentase penurunan frekuensi resonansi diri (SRF) jika kapasitor 10 nF (L_ESL = 0,5 nH) dipasang dengan induktansi loop tambahan L_mount = 4,5 nH.</p>
  <h4>Batas Cakupan</h4><p>Aturan desain manufaktur (DFM) soldering wave vs reflow tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori rangkaian induktansi parasitik Bab 9 ke praktik nyata perakitan papan sirkuit. Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi performa filter hanya dari datasheet SRF komponen tanpa menghitung induktansi tambahan jejak PCB dan konektor.</p>
  </details>
  <details>
  <summary><h3>E. Pengaman Muatan: Resistor Bleeder dan Waktu Pengosongan</h3></summary>
  <p><strong>Catatan:</strong> Merancang jaringan pengosongan muatan tersisa demi keselamatan teknisi dan standar IEC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi bleeder maksimum dan daya disipasi tunak untuk mengosongkan kapasitor tegangan tinggi ke ambang aman.</p>
  <h4>Poin bahasan</h4><p>Kapasitor berkapasitas besar pada catu daya DC atau filter AC dapat menyimpan tegangan berbahaya lama setelah daya diputus. Standar keselamatan mengharuskan pengosongan ke tegangan aman (< 50–60 V DC atau < 34 V_rms dalam beberapa detik) menggunakan resistor bleeder paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>V(t) = V_0 · e^(−t/(RC)); R_max = t / [C · ln(V_0 / V_safe)]; P_bleeder = V_0² / R_bleeder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung R_max untuk memenuhi batas waktu t, pilih resistor standar ≤ R_max dengan rating tegangan kerja memadai (atau seri 2–3 resistor), dan terapkan derating daya minimal 2×.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk kapasitor DC-bus C = 1000 μF yang terisi V_0 = 400 V dan harus turun ke V_safe = 50 V dalam t = 5 detik, diperlukan R_max = 5 / [0,001 × ln(400/50)] = 2404 Ω (dipilih 2,2 kΩ atau 2,4 kΩ). Pada 400 V, disipasi awal adalah P_bleeder = 400² / 2404 = 66,5 W (jika menggunakan bleeder pasif murni, jauh lebih baik memakai rangkaian switching bleeder aktif pada daya tinggi). <strong>Latihan:</strong> Hitung R_max dan disipasi daya tunak resistor bleeder pasif untuk kapasitor filter AC X2 2,2 μF yang terhubung ke puncak tegangan V_0 = 325 V dan harus turun ke V_safe = 34 V dalam 1 detik.</p>
  <h4>Batas Cakupan</h4><p>Detail sertifikasi keselamatan produk konsumen penuh (IEC 62368-1) hanya dirujuk sebagai konteks.</p>
  <h4>Keterkaitan</h4><p>Menerapkan waktu relaksasi/RC Bab 7B dan Bab 10C pada prosedur keselamatan kerja sistem berkapasitor. Sumber: IEC60384_1, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu resistor bleeder 0,25 W kecil pada bus 400 V sehingga resistor terbakar putus (open circuit) dan meninggalkan kapasitor bermuatan penuh tanpa disadari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Daya: Koreksi Faktor Daya (PFC) dan Pulse Power</h2></summary>
<p><strong>Catatan:</strong> Membahas pemanfaatan kapasitor pada sistem tenaga listrik AC dan energi pulsa tinggi: koreksi faktor daya (PFC), filter harmonik detuned, snubber semikonduktor daya, kapasitor DC-link inverter, serta pemakaian bank kapasitor daya pulsa.</p>
  <details>
  <summary><h3>A. Koreksi Faktor Daya (PFC) pada Jala-Jala AC Industri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan daya reaktif kapasitif Q_c dan ukuran kapasitor untuk memperbaiki cos φ beban induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran bank kapasitor PFC satu-fasa dan tiga-fasa untuk menaikkan faktor daya dari cos φ₁ ke target cos φ₂.</p>
  <h4>Poin bahasan</h4><p>Beban induktif (motor, transformator) menarik arus tertinggal (lagging) sehingga memperbesar arus total dan rugi I²R saluran. Pemasangan kapasitor paralel menyuplai daya reaktif lokal Q_c sehingga arus sumber turun dan kapasitas transformator dapat dioptimalkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_c = P · (tan φ₁ − tan φ₂) (VAR); C = Q_c / (2π f V_rms²) untuk satu-fasa; untuk tiga-fasa delta C_Δ = Q_c / (3 · 2π f V_LL²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cos φ₁ dan cos φ₂ ke tan φ, hitung Q_c total dalam kVAR, tentukan sambungan bintang (Y) atau delta (Δ), lalu konversi ke μF per fase; periksa kenaikan tegangan nominal akibat derating harmonik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Beban satu-fasa P = 10 kW pada V_rms = 230 V, f = 50 Hz memiliki faktor daya awal cos φ₁ = 0,70 (tan φ₁ = 1,0202) dan ingin diperbaiki menjadi cos φ₂ = 0,95 (tan φ₂ = 0,3287). Daya reaktif yang dibutuhkan adalah Q_c = 10.000 × (1,0202 − 0,3287) = 6,915 kVAR, sehingga C = 6915 / [2π(50)(230)²] = 416,1 μF. <strong>Latihan:</strong> Jika beban tiga-fasa 50 kW pada 400 V_LL, 50 Hz ditingkatkan faktor dayanya dari 0,75 menjadi 0,95, hitung Q_c total (kVAR) serta kapasitansi tiap cabang jika bank dirangkai delta (Δ).</p>
  <h4>Batas Cakupan</h4><p>Topologi PFC aktif berbasis konverter boost PWM pada catu daya elektronik kecil tidak dibahas detail.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hubungan fasa arus-tegangan AC Bab 8 dan teknologi film MKP Bab 13 pada skala tenaga listrik. Sumber: Rabuffi2002, Kuffel2000.</p>
  <h4>Kesalahan umum</h4><p>Memasang bank kapasitor PFC tanpa memeriksa apakah beban menghasilkan harmonik kuat (VFD/rectifier) yang dapat memicu resonansi paralel berbahaya.</p>
  </details>
  <details>
  <summary><h3>B. Resonansi Harmonik dan Bank Kapasitor Detuned (Reaktor Seri)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya resonansi antara bank kapasitor PFC dengan induktansi sumber dan cara meredamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung orde harmonik resonansi n_r dan memilih faktor detuning reaktor seri (p = 7% atau 14%).</p>
  <h4>Poin bahasan</h4><p>Kapasitor PFC membentuk rangkaian resonansi paralel dengan induktansi transformator sumber L_s pada orde harmonik n_r ≈ √(S_sc / Q_c). Jika n_r mendekati harmonik dominan (ke-5 atau ke-7), arus dan tegangan kapasitor berlipat ganda sehingga merusak dielektrik. Reaktor detuning dipasang seri dengan faktor p = X_L / X_C.</p>
  <h4>Definisi &amp; notasi</h4><p>n_r = √(S_sc / Q_c); p = X_L / X_C × 100%; f_tune = f_1 / √p; untuk p = 7% pada 50 Hz, f_tune = 189 Hz (orde 3,78).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n_r terhadap daya hubung singkat transformator S_sc; bila ada beban VFD/penyearah, pasang reaktor detuning 7% (f_tune = 189 Hz) atau 14% (f_tune = 134 Hz) agar sistem bersifat induktif bagi harmonik ke-5 ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Transformator berdaya hubung singkat S_sc = 12,5 MVA menyuplai bank kapasitor Q_c = 500 kVAR. Tanpa reaktor, orde resonansi paralel adalah n_r = √(12500 / 500) = 5,0 tepat di harmonik ke-5! Pemasangan reaktor p = 7% menggeser resonansi seri ke orde 1/√0,07 = 3,78 sehingga aman dari resonansi ke-5 dan ke-7. <strong>Latihan:</strong> Hitung frekuensi resonansi seri (Hz) dari bank kapasitor detuned p = 14% pada sistem 50 Hz, lalu hitung kenaikan tegangan tunak V_cap terhadap tegangan jala-jala V_line = V_cap × (1 − p).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan studi aliran daya harmonik multi-bus menggunakan perangkat lunak tenaga listrik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 17A untuk menjamin keandalan bank kapasitor film daya tinggi di industri modern. Sumber: Kuffel2000, Rabuffi2002.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemasangan reaktor 7% tidak mengubah tegangan kerja kapasitor; kenyataannya tegangan pada terminal kapasitor naik sekitar 1/(1−0,07) ≈ 7,5% sehingga rating tegangan kapasitor harus ditingkatkan (mis. 440 V atau 480 V pada sistem 400 V).</p>
  </details>
  <details>
  <summary><h3>C. Rangkaian Snubber RC pada Sakelar Daya (IGBT dan MOSFET)</h3></summary>
  <p><strong>Catatan:</strong> Merancang kapasitor snubber untuk menekan lonjakan tegangan dV/dt dan menggeser rugi pensaklaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran kapasitor dan resistor snubber berdasarkan energi induktansi parasitik atau kebutuhan batas dV/dt.</p>
  <h4>Poin bahasan</h4><p>Saat transistor/IGBT memutus arus I_off secara cepat, induktansi parasitik loop L_stray melepaskan energi ½ L_stray I_off² menjadi lonjakan tegangan. Snubber RC menyerap energi tersebut dan membatasi laju naik dV/dt sehingga mencegah kerusakan avalanche dan EMI.</p>
  <h4>Definisi &amp; notasi</h4><p>E_snub = ½ C_s V_DC²; R_s ≈ √(L_stray / C_s) atau dipilih untuk mengosongkan C_s dalam t_on,min ≥ 3–5 R_s C_s; P_R ≈ C_s V_DC² f_sw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih C_s dengan nilai dV/dt sangat tinggi (film PP foil/MKP), hitung rugi daya P_R pada resistor snubber (seluruh energi isi-ulang terbuang sebagai panas), dan jaga panjang kaki komponen seminimal mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Konverter pada V_DC = 600 V dan f_sw = 20 kHz memakai snubber C_s = 2,2 nF. Disipasi daya pada resistor snubber seri adalah P_R = C_s V_DC² f_sw = 2,2×10⁻⁹ × 600² × 2×10⁴ = 15,84 W, sehingga diperlukan resistor daya minimal 25–30 W. <strong>Latihan:</strong> Hitung nilai C_s yang diperlukan agar laju kenaikan tegangan sakelar tidak melampaui dV/dt = 1000 V/μs ketika memutus arus puncak I_off = 50 A.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian snubber tak-terdisipasi (lossless/regenerative snubber) dan clamp aktif tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip transien RC Bab 7B dan keunggulan pulsa kapasitor PP Bab 13A–B. Sumber: Rabuffi2002, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor keramik X7R biasa atau resistor snubber 2 W pada konverter tegangan tinggi sehingga komponen cepat meledak akibat dV/dt dan panas.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitor DC-Link pada Inverter Traksi dan Energi Terbarukan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan peran bank film MKP DC-link versus bank elektrolit aluminium pada konverter daya besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengevaluasi tegangan, arus riak RMS, serta ESL minimal pada kapasitor DC-link inverter.</p>
  <h4>Poin bahasan</h4><p>Kapasitor DC-link menyangga tegangan bus DC antara penyearah/baterai dan jembatan inverter PWM, menyerap arus riak frekuensi switching yang tinggi. Inverter traksi kendaraan listrik dan solar/wind modern semakin beralih dari elektrolit ke film MKP karena umur lebih panjang, tahan arus riak 3–5× lebih tinggi, dan fitur swasembuh.</p>
  <h4>Definisi &amp; notasi</h4><p>I_cap,rms ≈ I_out,rms · √[2M·(√3/(4π) + cos²φ·(√3/π − 9M/16))] (pendekatan SVM/SPWM 3-fasa); M = indeks modulasi; L_bus = induktansi busbar laminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kondisi arus riak terburuk (biasanya M ≈ 0,5–0,6 dan cos φ ≈ 1 pada inverter 3-fasa), bandingkan rating I_rms/μF film MKP vs elektrolit, dan rancang sambungan busbar berlapis (laminated busbar) untuk menekan ESL.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada inverter 3-fasa dengan arus keluaran I_out,rms = 100 A, indeks modulasi M = 0,6, dan cos φ = 0,8, pendekatan faktor arus riak memberikan I_cap,rms ≈ 55–65 A_rms; satu modul DC-link film 500 μF ber-ESR 1 mΩ mendisipasikan hanya ~3,6–4,2 W dibandingkan bank elektrolit yang jauh lebih panas. <strong>Latihan:</strong> Sebutkan tiga keunggulan utama kapasitor film MKP dibandingkan kapasitor elektrolit aluminium untuk inverter traksi kendaraan listrik pada rentang suhu kerja −40 °C hingga +105 °C.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis busbar tembaga berlapis dan sistem pendinginan cair pelat dingin tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pertimbangan film Bab 13 dan elektrolit Bab 14 dalam satu studi keputusan desain sistem daya. Sumber: Rabuffi2002, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan induktansi parasitik sambungan antara DC-link dan modul IGBT; lonjakan ΔV = L·dI/dt pada arus ratusan Ampere dapat melampaui rating V_CES transistor.</p>
  </details>
  <details>
  <summary><h3>E. Bank Kapasitor Daya Pulsa (Pulsed Power) dan Pelepasan Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip penyimpanan energi berdensitas tinggi dan pelepasan mikrodetik hingga milidetik pada sistem pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus puncak, periode osilasi RLC, dan kondisi redaman kritis pada sirkuit pelepasan bank kapasitor pulsa.</p>
  <h4>Poin bahasan</h4><p>Aplikasi daya pulsa (laser kilat, pengelasan spot, railgun penelitian, generator impuls Marx) membutuhkan pengisian lambat dan pelepasan sangat cepat. Bank kapasitor PP khusus dirancang menahan arus puncak kA–MA dan memiliki batas pembalikan tegangan (voltage reversal) yang ketat agar tidak cepat menua.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_0 = √(L/C); I_peak = (V_0 / Z_0)·f_damping; kondisi redaman kritis R = 2√(L/C); persen pembalikan tegangan VR% = e^(−π R / (2ω_d L)) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung impedansi karakteristik Z_0 dan arus puncak potensial I_peak; pastikan pembalikan tegangan VR% di bawah batas katalog kapasitor (umumnya ≤ 20% untuk umur panjang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Sebuah bank kapasitor pulsa C = 20 μF pada V_0 = 10 kV memiliki energi E = ½(20×10⁻⁶)(10⁴)² = 1000 J. Dengan induktansi sirkuit L = 2 μH dan rugi kecil, impedansi karakteristik adalah Z_0 = √(2×10⁻⁶/20×10⁻⁶) = 0,316 Ω dan arus puncak ideal mencapai I_peak = 10.000/0,316 = 31,6 kA (setengah periode t = π√(LC) = 19,9 μs). <strong>Latihan:</strong> Hitung resistansi redaman kritis R_crit untuk rangkaian bank kapasitor pulsa C = 20 μF dan L = 2 μH agar tidak terjadi pembalikan tegangan (voltage reversal = 0%).</p>
  <h4>Batas Cakupan</h4><p>Detail fisik konstruksi sakelar celah percik (spark gap) dan thyratron tegangan tinggi berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyintesis energi elektrostatik Bab 6A, transien RLC Bab 7, dan ketahanan pulsa film Bab 13. Sumber: Kuffel2000, Rabuffi2002.</p>
  <h4>Kesalahan umum</h4><p>Menguji atau melepaskan bank kapasitor pulsa 1 kJ tanpa prosedur grounding stick (shorting wand) dan perlindungan mata/telinga terhadap percikan busur listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Karakterisasi, Pengukuran LCR, dan Sintesis Pemilihan Kapasitor</h2></summary>
<p><strong>Catatan:</strong> Menutup buku dengan metode pengukuran parameter kapasitor nyata (LCR meter mode seri vs paralel, bias DC, ketidakpastian ukur), pembacaan datasheet standar IEC 60384-1, serta kerangka keputusan lintas teknologi untuk memilih kapasitor yang tepat.</p>
  <details>
  <summary><h3>A. Pengukuran Kapasitor dengan LCR Meter: Mode Seri (Cs) vs Paralel (Cp)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan menggunakan model rangkaian ekivalen seri atau paralel saat mengukur kapasitansi dan faktor disipasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode Cs–ESR atau Cp–Rp yang tepat berdasarkan besarnya impedansi |Z_C| dan memastikan kalibrasi Open/Short.</p>
  <h4>Poin bahasan</h4><p>Kapasitor bernilai besar (impedansi rendah, mis. |Z_C| < 10 Ω) didominasi oleh resistansi seri ESR sehingga diukur dengan mode seri (Cs–Rs atau Cs–D). Kapasitor bernilai kecil (impedansi tinggi, mis. |Z_C| > 10 kΩ) didominasi oleh jalur bocor paralel Rp sehingga diukur dengan mode paralel (Cp–Rp atau Cp–D). Koreksi Open/Short wajib untuk menghilangkan parasitik fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>C_s = C_p (1 + D²); D = tan δ = ω R_s C_s = 1/(ω R_p C_p); metode jembatan/auto-balancing bridge 4-terminal (Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi Open (tanpa komponen) dan Short (ujung penjepit dihubungkan singkat) pada frekuensi uji yang sama; pilih mode Cs bila |Z| < 100 Ω dan Cp bila |Z| > 10 kΩ; pakai sambungan 4-kawat Kelvin untuk ESR di bawah 1 Ω.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada frekuensi 1 kHz, sebuah kapasitor kecil C = 10 pF memiliki |Z_C| = 1/(2π·10³·10⁻¹¹) = 15,9 MΩ sehingga wajib diukur dalam mode Cp; sebaliknya elektrolit 1000 μF memiliki |Z_C| = 0,159 Ω sehingga wajib diukur dalam mode Cs dengan probe 4-kawat Kelvin. <strong>Latihan:</strong> Jika sebuah kapasitor memiliki D = tan δ = 0,1 pada frekuensi uji dan terbaca C_p = 100,0 μF pada mode paralel, hitung nilai C_s ekivalen pada mode seri menggunakan C_s = C_p (1 + D²).</p>
  <h4>Batas Cakupan</h4><p>Prinsip elektronik internal rangkaian detektor fasa vektor LCR meter komersial tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan model ekivalen Bab 9 dan rugi dielektrik Bab 8 dalam praktik laboratorium. Sumber: IEC60384_1, Kao2004.</p>
  <h4>Kesalahan umum</h4><p>Mengukur ESR kapasitor elektrolit rendah (< 50 mΩ) dengan klip buaya 2-kawat standar sehingga resistansi kontak klip lebih besar daripada ESR kapasitor sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Uji Bias DC, Frekuensi Tinggi (VNA), dan Ketidakpastian Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan LCR meter standar pada tegangan sinyal kecil dan cara mengukur MLCC serta SRF di atas puluhan MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pengujian bias DC untuk melihat penurunan kapasitansi Kelas 2 dan mengevaluasi sumber ketidakpastian pengukuran.</p>
  <h4>Poin bahasan</h4><p>Pengukuran LCR standar biasanya menggunakan sinyal AC 0,5–1 V_rms tanpa bias DC, sehingga tidak menangkap efek penurunan kapasitansi (DC bias derating) pada MLCC X5R/X7R. Untuk frekuensi > 10–100 MHz digunakan Vector Network Analyzer (VNA) metode S21 shunt-through. Ketidakpastian ukur dipengaruhi oleh suhu ruang, parasitik jig, dan toleransi tegangan AC.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_DUT ≈ 25 · S21 / (1 − S21) (shunt-through 50 Ω); u_c = ketidakpastian baku gabungan dari resolusi, suhu, dan kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menguji MLCC Kelas 2 untuk rel daya, gunakan bias tee bertegangan DC sesuai tegangan operasi nyata sambil tetap membatasi tegangan AC kecil agar tidak memanaskan sampel; dokumentasikan suhu uji (20–25 °C) dan waktu stabilisasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada uji shunt-through VNA (Z_0 = 50 Ω), bila pembacaan transmisi S21 = −30 dB (magnitudo linier 0,03162), perkiraan impedansi kapasitor decoupling pada frekuensi tersebut adalah |Z_DUT| ≈ 25 × 0,03162 / (1 − 0,03162) = 0,816 Ω. <strong>Latihan:</strong> Hitung perkiraan |Z_DUT| jika S21 pada uji shunt-through VNA di SRF sebuah MLCC turun menjadi −40 dB (|S21| = 0,01).</p>
  <h4>Batas Cakupan</h4><p>Teknik kalibrasi TRL (Thru-Reflect-Line) gelombang mikro lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kemampuan karakterisasi di Bab 18A dengan kondisi operasi nyata seperti yang diperingatkan pada Bab 12 dan Bab 16B. Sumber: Kishi2003, IEC60384_21_22.</p>
  <h4>Kesalahan umum</h4><p>Memercayai label katalog 10 μF X5R untuk perancangan filter aktif tegangan DC 5 V tanpa menguji atau membaca kurva bias DC pabrikan.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Datasheet dan Sistem Spesifikasi IEC 60384-1</h3></summary>
  <p><strong>Catatan:</strong> Mengurai istilah penting pada datasheet kapasitor serta arti kode suhu, tegangan kategori, dan standar uji ketahanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan parameter utama datasheet (C_R, U_R, U_C, tan δ, kategori iklim, dan endurance) untuk audit kelayakan desain.</p>
  <h4>Poin bahasan</h4><p>IEC 60384-1 menyeragamkan definisi kapasitansi pengenal C_R, tegangan pengenal U_R (pada suhu T_R), tegangan kategori U_C (pada suhu atas T_max), kategori iklim tiga angka (mis. 55/125/56 = −55 °C, +125 °C, 56 hari uji lembap), serta kriteria lulus uji ketahanan (ΔC/C, Δ tan δ, R_ins).</p>
  <h4>Definisi &amp; notasi</h4><p>C_R = kapasitansi nominal; U_R = rated voltage; U_C = category voltage; kode iklim LCT/UCT/jam-atau-hari uji lembap (damp heat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit empat parameter wajib di lembar data sebelum mengunci part number: (1) kapasitansi efektif pada suhu, frekuensi, dan bias DC nyata; (2) batas U_R/U_C dan arus riak; (3) ESR/ESL terhadap SRF; (4) kriteria umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Kode iklim 40/105/56 pada sebuah kapasitor film menandakan batas suhu bawah −40 °C, batas suhu atas +105 °C, dan ketahanan uji panas lembap tunak selama 56 hari (sesuai IEC 60068-2-78). <strong>Latihan:</strong> Jelaskan perbedaan antara U_R (rated voltage) dan U_C (category voltage) pada sebuah kapasitor film dengan T_R = 85 °C dan T_max = 105 °C.</p>
  <h4>Batas Cakupan</h4><p>Daftar kode kemasan mekanis SMD/through-hole lengkap merujuk pada dokumen pabrikan spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan istilah standar dari Bab 11, 12, 13, dan 14 menjadi daftar periksa baca datasheet tunggal. Sumber: IEC60384_1, IEC60384_8_9.</p>
  <h4>Kesalahan umum</h4><p>Mengira rating U_R masih berlaku penuh sampai suhu maksimum UCT tanpa menerapkan derating tegangan menuju U_C.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Perbandingan Teknologi Kapasitor Lintas Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis perbandingan kuantitatif lima keluarga kapasitor utama berdasarkan parameter fisika dan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan desain ke keluarga teknologi kapasitor yang paling cocok dengan memahami trade-off utamanya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ringkas: C0G/NP0 (pF–100 nF, stabil ekstrem, sangat linier), MLCC X7R/X5R (nF–100 μF, kompak, bias DC & mikrofonik), Film PP/MKP (nF–mF, rugi rendah, swasembuh, AC/pulsa), Elektrolit Al/Ta (μF–mF, CV tinggi, polar, batas umur kering/ESR), EDLC (F–kF, energi daya puncak, V ≤ 3 V, perlu balancing).</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu perbandingan utama: rentang C, V_max, tan δ, stabilitas suhu/DC, kemampuan AC/dV/dt, mode kegagalan dominan, dan umur pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi kandidat yang gagal memenuhi syarat mutlak (tegangan AC, suhu ekstrem, polaritas, arus riak, atau SRF), kemudian optimalkan trade-off ukuran, efisiensi daya, dan biaya di antara kandidat tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk rangkaian osilator RF 10 MHz pada ruang suhu −40..100 °C, eliminasi elektrolit (frekuensi/SRF gagal) dan X7R (pergeseran suhu/bias DC); pilih MLCC C0G (NP0) 47 pF dengan toleransi ±1% dan Q > 1000. <strong>Latihan:</strong> Buat keputusan pemilihan teknologi kapasitor beserta dua alasan fisika utamanya untuk tiga kasus: (1) filter snubber IGBT 600 V 30 kHz, (2) buffer 500 ms rel 5 V tanpa baterai, (3) decoupling pin MCU 3,3 V.</p>
  <h4>Batas Cakupan</h4><p>Harga pasar dan ketersediaan rantai pasok aktual tidak dimasukkan dalam matriks teknis permanen.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan sintesis seluruh bab teknologi (Bab 12–15) dan prasyarat alur keputusan di Bab 18E. Sumber: Ho2010, IEC60384_1, SimonGogotsi2008.</p>
  <h4>Kesalahan umum</h4><p>Memilih kapasitor hanya berdasarkan nilai kapasitansi μF dan tegangan V tertinggi dengan asumsi semua dielektrik berperilaku sama di AC dan suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Alur Keputusan Desain Kapasitor dan Jembatan ke Buku 12–17</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan kerangka kerja 7 langkah pemilihan kapasitor dan peta transisi ke buku lanjutan dalam rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi daftar periksa pemilihan kapasitor end-to-end dan mengidentifikasi topik mana yang diteruskan ke Buku 12 hingga Buku 17.</p>
  <h4>Poin bahasan</h4><p>Alur 7 langkah: (1) tetapkan fungsi rangkaian (sinyal/DC-link/PFC/pulsa), (2) hitung kapasitansi efektif minimum, (3) verifikasi tegangan puncak+AC+impuls & derating suhu, (4) periksa arus riak dan pemanasan I²·ESR, (5) cek SRF dan L_mount, (6) evaluasi umur pakai & mode kegagalan aman, (7) verifikasi dengan LCR/bias DC. Jembatan ke Buku 12 (feroelektrik/piezoelektrik) dan Buku 13–17 (bahan magnetik).</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist desain: C_eff ≥ C_min; V_op ≤ k_derating·U_R; T_core = T_a + I_rms²·ESR·R_th ≤ T_max; f_op ≤ 0,3·SRF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ketujuh langkah berurutan pada setiap desain baru, dokumentasikan margin derating, dan arsipkan kurva uji laboratorium terhadap batas datasheet.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada evaluasi akhir sebuah kapasitor DC-bus 22 μF 800 V MKP di inverter 400 V_DC, seluruh syarat terpenuhi: derating tegangan 50%, kenaikan suhu ΔT = 8 °C (T_core = 78 °C < 105 °C), umur estimasi > 100.000 jam, dan SRF jauh di atas frekuensi switching 20 kHz. <strong>Latihan:</strong> Susun daftar periksa audit desain 5 butir untuk memverifikasi pilihan kapasitor bank PFC 10 kVAR di panel listrik pabrik berbeban inverter VFD.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan feroelektrik lanjutan, histeresis P–E, magnetisme bahan, induktor inti, dan transformator diserahkan penuh ke Buku 12–17.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 11 secara utuh dan mengarahkan pembaca ke Buku 12 (*Ferroelektrik dan Piezoelektrik: Bahan dengan Memori*). Sumber: Griffiths2013, PurcellMorin2013, Jackson1999, Zangwill2013, Jonscher1983, Ho2010.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah verifikasi eksperimen atau lupa mendokumentasikan alasan derating saat menyerahkan desain ke tahap produksi massal.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Acuan</h2></summary>
<p>Seluruh kunci sitasi pada Brief subbab mengacu secara satu-ke-satu ke daftar sumber primer, buku akademik standar, artikel telaah sejawat, dan standar internasional di bawah ini:</p>
<ol>
<li><strong>[Griffiths2013]</strong> Griffiths, D. J. (2013). Introduction to Electrodynamics (4th ed.). Pearson. ISBN 978-0-321-85656-2.</li>
<li><strong>[PurcellMorin2013]</strong> Purcell, E. M., & Morin, D. J. (2013). Electricity and Magnetism (3rd ed.). Cambridge University Press. ISBN 978-1-107-01402-2. https://doi.org/10.1017/CBO9781139012973</li>
<li><strong>[Jackson1999]</strong> Jackson, J. D. (1999). Classical Electrodynamics (3rd ed.). John Wiley & Sons. ISBN 978-0-471-30932-1.</li>
<li><strong>[Zangwill2013]</strong> Zangwill, A. (2013). Modern Electrodynamics. Cambridge University Press. ISBN 978-0-521-89697-9.</li>
<li><strong>[Kao2004]</strong> Kao, K. C. (2004). Dielectric Phenomena in Solids: With Emphasis on Physical Concepts of Electronic Processes. Elsevier Academic Press. ISBN 978-0-12-396561-5.</li>
<li><strong>[Jonscher1983]</strong> Jonscher, A. K. (1983). Dielectric Relaxation in Solids. Chelsea Dielectrics Press. ISBN 978-0-9508711-0-3.</li>
<li><strong>[SimonGogotsi2008]</strong> Simon, P., & Gogotsi, Y. (2008). Materials for electrochemical capacitors. Nature Materials, 7(11), 845–854. https://doi.org/10.1038/nmat2297</li>
<li><strong>[Conway1999]</strong> Conway, B. E. (1999). Electrochemical Supercapacitors: Scientific Fundamentals and Technological Applications. Springer. https://doi.org/10.1007/978-1-4757-3058-6</li>
<li><strong>[IEC60384_1]</strong> IEC. (2021). IEC 60384-1:2021 (Ed. 6.0) — Fixed capacitors for use in electronic equipment — Part 1: Generic specification. International Electrotechnical Commission. ISBN 978-2-8322-9973-9.</li>
<li><strong>[IEC60384_8_9]</strong> IEC. (2024). IEC 60384-8:2024 & IEC 60384-9:2024 — Fixed capacitors of ceramic dielectric, Class 1 and Class 2. International Electrotechnical Commission.</li>
<li><strong>[IEC60384_21_22]</strong> IEC. (2024). IEC 60384-21:2024 & IEC 60384-22:2024 — Surface mount multilayer ceramic capacitors (MLCC), Class 1 and Class 2. International Electrotechnical Commission.</li>
<li><strong>[IEC62391_2]</strong> IEC. (2006). IEC 62391-2:2006 — Fixed electric double-layer capacitors for use in electronic equipment — Part 2: Power application. International Electrotechnical Commission.</li>
<li><strong>[Kuffel2000]</strong> Kuffel, E., Zaengl, W. S., & Kuffel, J. (2000). High Voltage Engineering: Fundamentals (2nd ed.). Newnes / Elsevier. ISBN 978-0-7506-3634-6.</li>
<li><strong>[Ho2010]</strong> Ho, J., Jow, T. R., & Boggs, S. (2010). Historical introduction to capacitor technology. IEEE Electrical Insulation Magazine, 26(1), 20–25. https://doi.org/10.1109/MEI.2010.5383924</li>
<li><strong>[Kishi2003]</strong> Kishi, H., Mizuno, Y., & Chazono, H. (2003). Base-metal electrode-multilayer ceramic capacitors: Past, present and future perspectives. Japanese Journal of Applied Physics, 42(1), 1–15. https://doi.org/10.1143/JJAP.42.1</li>
<li><strong>[Rabuffi2002]</strong> Rabuffi, M., & Picci, G. (2002). Status quo and future prospects for metallized polypropylene energy storage capacitors. IEEE Transactions on Plasma Science, 30(5), 1939–1942. https://doi.org/10.1109/TPS.2002.805318</li>
</ol>
</details>
