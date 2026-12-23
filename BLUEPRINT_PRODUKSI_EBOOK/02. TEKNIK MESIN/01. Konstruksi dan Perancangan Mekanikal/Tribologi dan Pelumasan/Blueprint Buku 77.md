<h1>Keausan yang Menggerogoti: Mekanisme Keausan dan Persamaan Archard</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin — Cabang 01. Konstruksi dan Perancangan Mekanikal — Rumpun Tribologi dan Pelumasan — Blueprint Buku 77 (18 bab, 94 subbab).</p>

<p><strong>Batas Cakupan:</strong> Mekanisme keausan: adhesive/scuffing, abrasive, fatigue (delaminasi, spalling, pitting), corrosive/oxidative wear, erosive; persamaan Archard (V = K·W·L/H) dan specific wear rate k; faktor laju keausan (beban, kecepatan, temperatur, material, pelumasan); klasifikasi abrasive dua dan tiga benda; pencegahan keausan. TIDAK membahas analisis kegagalan mendalam dan FMEA (milik rumpun Analisis Kegagalan Mesin dan FMEA), dan tidak membahas tribocorrosion mendalam (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Bhushan, B. (2013). <em>Introduction to Tribology</em> (Ed. 2). Wiley.</li>
<li>Hutchings, I., &amp; Shipway, P. (2017). <em>Tribology: Friction and Wear of Engineering Materials</em> (Ed. 2). Butterworth-Heinemann.</li>
<li>Mang, T., &amp; Dresel, W. (2017). <em>Lubricants and Lubrication</em> (Ed. 3). Wiley-VCH.</li>
<li>Stachowiak, G. W., &amp; Batchelor, A. W. (2014). <em>Engineering Tribology</em> (Ed. 4). Butterworth-Heinemann.</li>
</ul>

<h2>Daftar Bab Buku 77</h2>

<details>
<summary><h2>Bab 1: Keausan Adesif dan Pengelupasan (Scuffing) akibat Sambungan Mikro yang Putus</h2></summary>
<p><strong>Catatan:</strong> Memahami mekanisme terikatnya tonjolan permukaan mikro (asperity) lalu robek ketika kedua benda saling bergeser.</p>
  <details>
  <summary><h3>A. Terbentuknya sambungan las mikro pada puncak kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa kontak nyata hanya terjadi pada sebagian kecil luas permukaan tampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kontak nyata hanya terjadi pada sebagian kecil luas permukaan tampak.</p>
  <h4>Poin bahasan</h4><p>Luas kontak nyata A_r = W / H; puncak asperity menanggung tekanan setara kekerasan H.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada skala mikroskopis, semua permukaan logam bergelombang sehingga seluruh beban normal W dipikul segelintir puncak kekasaran yang langsung luluh dan terikat secara adesif (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio A_r/A_nominal memakai A_r = W/H dengan W dalam newton dan H dalam Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban W = 500 N pada baja lunak H = 1,5 GPa (1,5×10⁹ Pa) menghasilkan luas kontak nyata hanya A_r = 500/(1,5×10⁹) = 0,33 mm² meski luas tampak blok adalah 100 mm² (hanya 0,33%!)! Latihan: Hitung A_r bila beban naik dua kali menjadi 1.000 N.</p>
  <h4>Batas Cakupan</h4><p>Dasar mikro-kontak tanpa model stokastik Greenwood-Williamson penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi akar persamaan Archard Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua balok logam datar yang menumpuk bersentuhan penuh di 100% luas bidangnya.</p>
  </details>
  <details>
  <summary><h3>B. Perpindahan material dan robeknya sambungan adesif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan putusnya ikatan tepat di bidang temu vs putus di dalam badan material lebih lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan putusnya ikatan tepat di bidang temu vs putus di dalam badan material lebih lunak.</p>
  <h4>Poin bahasan</h4><p>Ikatan lebih kuat dari bahan lunak → material berpindah menempel di permukaan lawan.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila kekuatan ikatan sambungan mikro melampaui kekuatan geser bahan yang lebih lunak, penggeseran akan merobek serpih logam lunak dan menempelkannya ke permukaan keras (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati arah goresan dan keberadaan lapisan logam pindahan (transfer film) pada sisi lawan.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja keras yang bergesek kering dengan bushing perunggu meninggalkan noda tipis kuning keemasan di permukaan poros akibat transfer adesif partikel perunggu. Latihan: Mengapa dua logam identik yang sama jenis jauh lebih rentan mengalami keausan adesif berat?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar keausan adesif.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemilihan pasangan material berbeda kekerasan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira memasangkan dua baja tahan karat persis sama adalah cara terbaik mengurangi aus.</p>
  </details>
  <details>
  <summary><h3>C. Pengelupasan berat (scuffing) saat lapisan pelumas pecah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali scuffing sebagai keausan adesif cepat pada roda gigi atau piston akibat suhu kilat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali scuffing sebagai keausan adesif cepat pada roda gigi atau piston akibat suhu kilat tinggi.</p>
  <h4>Poin bahasan</h4><p>Tanda scuffing: goresan sobekan searah gerak, suara decit keras, lonjakan gesekan mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Scuffing terjadi ketika film pelumas maupun oksida pelindung robek akibat kombinasi tekanan tinggi dan kecepatan geser tinggi sehingga terjadi pengelasan lokal luas (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah terjadi kenaikan suhu oli tajam dan perubahan garis gores kasar searah luncur pada permukaan gigi atau dinding silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda gigi berkecepatan 12 m/s yang kehilangan pasokan oli selama 30 detik, gesekan melonjak dari μ = 0,05 ke μ lebih dari 0,30 sehingga permukaan gigi langsung terkelupas parah! Latihan: Sebutkan 2 pemicu utama scuffing selain kekurangan oli.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis awal scuffing; analisis FMEA rinci berada di rumpun Analisis Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke peta tekanan-kecepatan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lecet halus running-in dengan kerusakan scuffing yang progresif cepat.</p>
  </details>
  <details>
  <summary><h3>D. Peran lapisan oksida tipis sebagai pelindung alami dari adesi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami mengapa keberadaan sedikit udara/oksigen justru menekan keausan adesif logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa keberadaan sedikit udara/oksigen justru menekan keausan adesif logam.</p>
  <h4>Poin bahasan</h4><p>Oksida logam rapuh mencegah kontak logam-murni-lawan-logam-murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan oksida tipis beberapa nanometer di permukaan logam secara alami memisahkan atom kedua logam agar tidak langsung menyatu secara metalurgis (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan koefisien keausan K logam di udara normal (~10⁻⁵–10⁻⁴) terhadap kondisi vakum bersih (~10⁻² atau lebih parah!).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruang hampa (vakum) tempat lapisan oksida yang tergores tidak bisa tumbuh ulang, keausan adesif logam dapat melonjak 100 kali lebih cepat daripada di udara normal! Latihan: Mengapa pelumas padat MoS₂ sangat dibutuhkan di sambungan satelit luar angkasa?</p>
  <h4>Batas Cakupan</h4><p>Kaitan awal dengan pelumasan padat Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan keausan oksidatif Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan lingkungan bebas oksigen (vakum) selalu membuat permukaan logam lebih awet.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan praktis keausan adesif pada mesin harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum tiga tuas utama menekan adesi: pisahkan permukaan, bedakan kekerasan, gunakan aditif EP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga tuas utama menekan adesi: pisahkan permukaan, bedakan kekerasan, gunakan aditif EP.</p>
  <h4>Poin bahasan</h4><p>Film oli cukup, pasangan tak sejenis, pengerasan permukaan, aditif anti-wear (ZDDP/EP).</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan adesif paling efektif dicegah dengan memastikan kedua permukaan logam dipisahkan film pelumas atau lapisan kimia reaktif bertekanan ekstrem (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan berurutan: (1) perbaiki pasokan/viskositas oli; (2) pakai pasangan berbeda kekerasan; (3) tambahkan pelapisan keras bila kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti pasangan bantalan baja-baja dengan baja keras-perunggu serta menambah oli anti-wear menekan laju aus adesif lebih dari 10 kali lipat! Latihan: Sebutkan 1 aplikasi yang menggunakan pelapisan keras karena tidak boleh diberi oli cair.</p>
  <h4>Batas Cakupan</h4><p>Panduan pencegahan awal tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke strategi pencegahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambah kekerasan satu komponen tanpa mengecek kecukupan film oli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Keausan Abrasif Dua Benda dan Tiga Benda oleh Partikel Keras Terjepit</h2></summary>
<p><strong>Catatan:</strong> Membedakan pengikisan permukaan oleh puncak keras yang terikat (dua benda) dan oleh partikel pasir/geram bebas (tiga benda).</p>
  <details>
  <summary><h3>A. Keausan abrasif dua benda (two-body abrasion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami penggoresan permukaan lunak oleh tonjolan tajam keras milik permukaan lawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penggoresan permukaan lunak oleh tonjolan tajam keras milik permukaan lawan.</p>
  <h4>Poin bahasan</h4><p>Contoh: kertas amplas, kikir, atau permukaan poros kasar mengikis bushing lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada abrasi dua benda, partikel keras terikat kaku pada salah satu benda sehingga setiap lintasan geser langsung memotong alur mikro (ploughing atau cutting) pada permukaan lebih lunak (Stachowiak dan Batchelor, 2014, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah alur goresan tampak lurus sejajar dan seragam searah gerak relatif kedua komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros baja berpermukaan kasar (Ra = 3,2 μm) yang berputar di dalam bushing nilon bekerja seperti kikir halus yang cepat menggerus diameter dalam bushing dalam hitungan jam! Latihan: Bagaimana cara paling cepat mencegah abrasi dua benda pada pasangan poros-bushing?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme dasar; pemesinan amplas di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan efek kekasaran Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperkeras bushing lunak sudah cukup tanpa menghaluskan kekasaran poros lawan.</p>
  </details>
  <details>
  <summary><h3>B. Keausan abrasif tiga benda (three-body abrasion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bagaimana partikel keras bebas (pasir, debu silika, serpih logam) berguling dan menggores di celah sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana partikel keras bebas (pasir, debu silika, serpih logam) berguling dan menggores di celah sempit.</p>
  <h4>Poin bahasan</h4><p>Contoh: debu tanah masuk ke gemuk bantalan, geram logam terjepit di antara gigi roda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada abrasi tiga benda, partikel bebas hanya menggores saat terjepit kuat di celah sempit sehingga laju ausnya sering lebih rendah daripada abrasi dua benda tetapi sulit diprediksi karena acak (Hutchings dan Shipway, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi lesung acak, goresan pendek patah-patah, dan permukaan tampak buram (matte) sebagai tanda khas abrasi tiga benda.</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel debu silika berukuran 15 μm (lebih keras dari baja!) yang menyusup ke celah oli bantalan jurnal setebal 12 μm akan langsung tergilas dan memahat kedua permukaan! Latihan: Mengapa filtrasi oli hingga di bawah tebal film pelumas sangat penting?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis visual abrasi bebas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke kebersihan oli Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Menganggap partikel debu sangat halus berukuran mikron selalu aman melintas di dalam oli.</p>
  </details>
  <details>
  <summary><h3>C. Rasio kekerasan partikel terhadap permukaan (H_a / H_m)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui syarat fisika kapan suatu partikel benar-benar sanggup menggores logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui syarat fisika kapan suatu partikel benar-benar sanggup menggores logam.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis: abrasi berat terjadi bila H_a / H_m lebih dari 1,2.</p>
  <h4>Definisi &amp; notasi</h4><p>Partikel lunak tidak sanggup memotong permukaan yang jauh lebih keras; penggoresan mikro tajam melonjak drastis ketika kekerasan partikel melampaui sekitar 1,2 kali kekerasan permukaan (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai kekerasan Vickers (HV) partikel kontaminan (pasir kuarsa ≈ 800–1.000 HV) terhadap permukaan logam (baja lunak ≈ 200 HV, baja keras ≈ 700 HV).</p>
  <h4>Contoh &amp; latihan</h4><p>Pasir kuarsa (900 HV) memiliki rasio 900/200 = 4,5 terhadap baja lunak sehingga memotong amat cepat; terhadap permukaan baja dikeraskan 800 HV rasionya tinggal 1,12 sehingga laju aus anjlok tajam! Latihan: Hitung rasio H_a/H_m antara partikel aluminium oksida (2.000 HV) dan baja keras 700 HV.</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis rasio kekerasan tribologi.</p>
  <h4>Keterkaitan</h4><p>Dasar strategi pengerasan permukaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja biasa sudah tahan pasir tanah karena terasa keras di tangan.</p>
  </details>
  <details>
  <summary><h3>D. Tiga mode penghilangan bahan: ploughing, cutting, dan cracking</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan geseran plastis ke samping (tanpa serpih lepas) dari pemotongan serpih tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan geseran plastis ke samping (tanpa serpih lepas) dari pemotongan serpih tajam.</p>
  <h4>Poin bahasan</h4><p>Ploughing (terdorong ke tepi alur), Cutting (terpotong jadi serpih), Cracking (retak getas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bahan ulet, partikel runcing dengan sudut serang curam langsung memotong serpih logam (cutting), sedangkan partikel tumpul lebih banyak mendorong material membentuk bibir alur (ploughing) (Stachowiak dan Batchelor, 2014, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati bentuk serpih aus di bawah kaca pembesar: serpih spiral panjang menandakan pemotongan abrasif aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemotongan abrasif (cutting) menghilangkan volume logam jauh lebih cepat per lintasan dibanding ploughing karena energi tidak terbuang hanya mendesak bibir alur ke samping. Latihan: Mode mana yang dominan terjadi pada permukaan keramik getas saat tergores intan?</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi mikro-mekanisme abrasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke morfologi serpih aus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap goresan di permukaan otomatis berarti seluruh volume alurnya hilang terbuang.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan abrasi: penyegelan, filtrasi, dan pengerasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup sumber masuk debu luar serta meningkatkan ketahanan permukaan bila lingkungan kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup sumber masuk debu luar serta meningkatkan ketahanan permukaan bila lingkungan kotor.</p>
  <h4>Poin bahasan</h4><p>Cegah masuk (seal/wiper) → tangkap di jalan (filter/magnet) → keraskan permukaan (hardfacing).</p>
  <h4>Definisi &amp; notasi</h4><p>Cara paling murah melawan abrasi tiga benda adalah menghentikan partikel keras sebelum memasuki zona kontak, bukan mengganti komponen mahal berulang kali (Hutchings dan Shipway, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang seal debu pada silinder hidrolik luar ruang, filter oli berperingkat sesuai celah bantalan, dan pelapisan keras pada pisau gali tanah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin gali tanah yang tidak bisa disegel dari pasir, melapisi bibir bucket memakai las hardfacing keras (600+ HV) memperpanjang umur pakai 4–6 kali lipat dibanding baja polos! Latihan: Urutkan prioritas 3 langkah pencegahan abrasi pada gearbox pabrik semen.</p>
  <h4>Batas Cakupan</h4><p>Strategi praktis rekayasa pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan kebersihan oli Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Hanya sering mengganti oli baru di dalam tangki kotor tanpa memperbaiki seal debu yang robek.</p>
  </details>
  <details>
  <summary><h3>F. Contoh perhitungan cepat rasio kekerasan H_a/H_m pada tiga pasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melatih penentuan zona abrasi berat dari perbandingan kekerasan partikel terhadap tiga jenis permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan zona abrasi berat dari perbandingan kekerasan partikel terhadap tiga jenis permukaan.</p>
  <h4>Poin bahasan</h4><p>Kerak oksida besi (600 HV) melawan kuningan (130 HV), baja tahan karat austenitik (220 HV), dan baja perkakas D2 (750 HV).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis H_a/H_m di atas 1,2 memisahkan zona pengikisan cepat dari zona tahan abrasi (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung H_a/H_m untuk tiap pasangan lalu tandai status &#x27;Kikis Berat&#x27; bila lebih dari 1,2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kuningan: 600/130 = 4,62 (berat); SS 304: 600/220 = 2,73 (berat); baja perkakas D2: 600/750 = 0,80 (rendah/aman!). Latihan: Hitung rasio H_a/H_m bila partikel kaca (550 HV) masuk ke bushing perunggu (120 HV).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kekerasan awal tanpa model patah getas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.C dengan tiga angka konkret.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan kekerasan baja dari 200 ke 450 HV sudah aman melawan pasir kuarsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Keausan Lelah Permukaan: Delaminasi, Spalling, dan Pitting Kontak</h2></summary>
<p><strong>Catatan:</strong> Memahami kerusakan akibat tegangan kontak berulang jutaan siklus yang memicu retak bawah permukaan hingga kepingan logam lepas.</p>
  <details>
  <summary><h3>A. Tegangan geser maksimum di bawah permukaan kontak Hertz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mengapa retak lelah sering bermula dari kedalaman beberapa puluh hingga ratusan mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa retak lelah sering bermula dari kedalaman beberapa puluh hingga ratusan mikrometer.</p>
  <h4>Poin bahasan</h4><p>Pada kontak bola/rol keras, tegangan geser maksimum τ_max berada di kedalaman z ≈ 0,48·a (a = setengah lebar kontak).</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari tarik biasa yang memuncak di kulit luar, tekanan kontak Hertz memindahkan tegangan geser paling besar ke tepat di bawah permukaan sehingga retak merambat sejajar lalu menembus ke atas (Stachowiak dan Batchelor, 2014, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedalaman kritis tegangan maksimum z ≈ 0,5·a (atau 0,78·b untuk kontak garis rol) guna menentukan tebal minimum pengerasan kulit (case depth).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan bola berlebar kontak setengah a = 0,20 mm, puncak tegangan geser terjadi pada kedalaman z ≈ 0,10 mm; maka lapisan pengerasan tipis 0,05 mm tidak akan cukup aman! Latihan: Mengapa case hardening pada roda gigi dibuat lebih dalam dari posisi τ_max?</p>
  <h4>Batas Cakupan</h4><p>Hasil kualitatif-kuantitatif dasar kontak Hertz.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan batas ketebalan pelapisan padat Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan lapisan keras ultra-tipis pada lintasan bantalan rol lalu heran mengapa lapisannya mengelupas.</p>
  </details>
  <details>
  <summary><h3>B. Delaminasi pada kontak luncur berulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami terkelupasnya serpih pipih tipis akibat akumulasi regangan plastis di bawah permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami terkelupasnya serpih pipih tipis akibat akumulasi regangan plastis di bawah permukaan.</p>
  <h4>Poin bahasan</h4><p>Retak sejajar permukaan tumbuh → menyatu → serpih logam pipih (lamellar sheet) lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Teori delaminasi Suh menjelaskan bahwa dislokasi dan rongga mikro berkumpul di bawah permukaan luncur hingga membentuk retak mendatar yang melepaskan serpih tipis lebar (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati bentuk serpih aus di oli: kepingan pipih tipis dengan rasio lebar terhadap tebal lebih dari 10:1 menandakan mekanisme delaminasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder hidrolik atau bushing beban tinggi, delaminasi melepaskan serpih pipih berukuran 10–50 μm yang dapat terlihat berkilau di atas kertas saring oli! Latihan: Sebutkan 1 perbedaan bentuk serpih delaminasi dibanding serpih cutting abrasif.</p>
  <h4>Batas Cakupan</h4><p>Konsep mekanisme lelah luncur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis serpih aus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira keausan logam selalu berbentuk debu bulat halus.</p>
  </details>
  <details>
  <summary><h3>C. Pitting kontak pada gigi roda gigi dan lintasan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali lubang-lubang kecil (mikro dan makro) yang terbentuk akibat jutaan siklus tekanan Hertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali lubang-lubang kecil (mikro dan makro) yang terbentuk akibat jutaan siklus tekanan Hertz.</p>
  <h4>Poin bahasan</h4><p>Micropitting (tampilan buram abu-abu) vs Macropitting (lubang kawah jelas 0,5–2 mm).</p>
  <h4>Definisi &amp; notasi</h4><p>Pitting merupakan kegagalan lelah permukaan klasik pada kontak menggelinding-luncur di mana tekanan kontak melampaui batas ketahanan lelah permukaan atau pelumas terlalu tipis (Hutchings dan Shipway, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa garis pitch roda gigi: lubang kecil di awal siklus menandakan pemakaian berat atau viskositas oli kurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rasio beban dinamis C/P = 5, bantalan bola (p = 3) memiliki umur lelah L10 = 5³ = 125 juta putaran, sedangkan bantalan rol (p = 10/3) mencapai 5^(10/3) ≈ 214 juta putaran; begitu retak pitting pertama muncul, getaran dan suara langsung melonjak! Latihan: Mengapa menaikkan viskositas oli sedikit sering menekan munculnya micropitting?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis permukaan; hitungan umur bantalan L10 ada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh batas Archard Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pitting gigi sebagai akibat karat air tanpa memeriksa tekanan kontak.</p>
  </details>
  <details>
  <summary><h3>D. Spalling sebagai pelepasan kepingan besar tahap lanjut</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan spalling dalam yang luas dari pitting dangkal awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan spalling dalam yang luas dari pitting dangkal awal.</p>
  <h4>Poin bahasan</h4><p>Pitting dangkal meluas dan menyatu → bongkahan logam keras lebih besar terkelupas (spalling).</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila mesin tetap dioperasikan setelah pitting muncul, retak terus menjalar ke dalam dan menyambung hingga melepas kepingan logam lebar yang langsung merusak kehalusan putaran (Stachowiak dan Batchelor, 2014, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau perubahan suara dengung bantalan menjadi gemuruh kasar disertai munculnya serpih logam tebal di magnet penguras oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu serpih spalling sebesar 2 mm pada lintasan bantalan rol langsung meninggalkan kawah tajam yang memicu getaran hebat dan berisiko memecahkan sangkar bantalan! Latihan: Mengapa tidak aman membiarkan bantalan yang sudah mengalami spalling terus beroperasi?</p>
  <h4>Batas Cakupan</h4><p>Tingkat kegagalan lanjut; FMEA rinci ada di rumpun Analisis Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke batas normal vs dini Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengganti oli baru saja tanpa mengganti bantalan yang sudah mengalami spalling.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan keausan lelah: kebersihan oli, kedalaman keras, dan beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menekan tegangan puncak, menghindari penyok partikel asing, dan menjaga kekentalan film oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekan tegangan puncak, menghindari penyok partikel asing, dan menjaga kekentalan film oli.</p>
  <h4>Poin bahasan</h4><p>Tekanan kontak ↓, kekerasan cukup dalam, kekentalan oli cukup (λ lebih dari 1,5), bebas partikel.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu penyok kecil akibat partikel keras di dalam lintasan bantalan langsung menjadi pemusat tegangan yang memangkas umur lelah pitting hingga separuhnya (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan penyaringan oli halus, pelapisan film EHL yang cukup tebal, dan hindari benturan saat memasang bantalan dengan palu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan beban kontak hanya 10% dapat memperpanjang umur lelah pitting bantalan bola sekitar 37% karena hubungan pangkat tiga umur L10! Latihan: Hitung perkiraan kenaikan umur bantalan bola bila beban turun 20%.</p>
  <h4>Batas Cakupan</h4><p>Strategi praktis memperpanjang umur lelah permukaan.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis tren logam aus Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Mengetuk cincin luar bantalan saat pemasangan sehingga menimbulkan penyok cikal bakal spalling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Keausan Korosif dan Oksidatif pada Permukaan Gesek yang Bereaksi dengan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Memahami sinergi percepatan aus ketika reaksi kimia atau oksidasi terus mengikis permukaan baru yang terbuka akibat gesekan.</p>
  <details>
  <summary><h3>A. Mekanisme keausan korosif (tribokimia): gosok → bereaksi → kikis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan siklus percepatan aus di mana gesekan terus membuang lapisan pelindung kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan siklus percepatan aus di mana gesekan terus membuang lapisan pelindung kimia.</p>
  <h4>Poin bahasan</h4><p>Laju aus gabungan jauh lebih besar daripada (aus mekanis murni + korosi diam murni).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada keausan korosif, permukaan baru hasil gesekan sangat reaktif sehingga cepat membentuk lapisan rapuh bersama lingkungan kimia, lalu lapisan itu kembali terhapus oleh lintasan gesek berikutnya (Hutchings dan Shipway, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kenali ciri khas keausan korosif: produk aus berwarna gelap/berkarat halus disertai permukaan logam relatif licin namun terus menipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa air laut yang memakai poros baja biasa, gesekan seal mekanis terus menyeka lapisan karat tipis sehingga laju penipisan poros melonjak puluhan kali lipat dibanding korosi diam! Latihan: Mengapa mengganti bahan menjadi lebih tahan korosi sangat efektif menekan siklus ini?</p>
  <h4>Batas Cakupan</h4><p>Dasar sinergi korosi-aus; tribocorrosion mendalam di luar cakupan seri.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu batas Archard Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menguji ketahanan bahan hanya di rendaman diam tanpa memperhitungkan aksi gosokan seal.</p>
  </details>
  <details>
  <summary><h3>B. Keausan oksidatif ringan akibat pemanasan gesek lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami pembentukan dan pengelupasan oksida pada kontak baja berkecepatan sedang hingga tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembentukan dan pengelupasan oksida pada kontak baja berkecepatan sedang hingga tinggi.</p>
  <h4>Poin bahasan</h4><p>Suhu kilat (flash temperature) → oksida besi tipis (Fe₂O₃/Fe₃O₄) → lepas jadi serbuk halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan oksidatif sering kali berupa mekanisme keausan &#x27;ringan&#x27; yang stabil karena lapisan oksida mencegah pengelasan adesif berat selama kecepatan dan beban terkendali (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan warna serbuk oksida: cokelat kemerahan halus sering muncul dari oksidasi ringan di lingkungan lembap/berudara.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rel kereta dan cakram rem besi cor, lapisan oksida tipis yang terkendali justru mencegah kedua permukaan baja menempel keras saat bergeser cepat. Latihan: Mengapa suhu kilat puncak asperity bisa jauh lebih tinggi dari suhu ruang oli?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman dasar keausan oksidatif.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kesalahan menafsir warna permukaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung panik mengira setiap warna gelap tipis pada permukaan logam berarti kegagalan mesin fatal.</p>
  </details>
  <details>
  <summary><h3>C. Fretting corrosion pada sambungan getar beramplitudo sangat kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali serbuk karat merah halus di bawah cincin bantalan, pasak, atau baut yang bergetar mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali serbuk karat merah halus di bawah cincin bantalan, pasak, atau baut yang bergetar mikro.</p>
  <h4>Poin bahasan</h4><p>Gerak bolak-balik mikro (5–100 μm) memerangkap serbuk oksida keras di antara dua bidang rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Fretting terjadi pada sambungan yang seharusnya diam tetapi mengalami getaran kecil berulang sehingga menghasilkan serbuk oksida besi merah-cokelat abrasif yang tidak dapat keluar (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari tanda khas serbuk berwarna merah kecokelatan (seperti bubuk kakao/karat) keluar dari celah sambungan baut atau dudukannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan cincin dalam bantalan yang kurang kencang mengalami getaran mikro 20 μm dan langsung meninggalkan serbuk merah fretting di sekeliling poros dalam hitungan bulan! Latihan: Sebutkan 1 cara mencegah fretting pada sambungan pasak atau spline.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan fenomena fretting; tanpa pemodelan retak fatik fretting detail.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pasta rakitan anti-macet Buku 79 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira serbuk merah di celah sambungan kering selalu disebabkan masuknya air hujan.</p>
  </details>
  <details>
  <summary><h3>D. Peran minyak pelumas yang teroksidasi/asam terhadap keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat bagaimana degradasi kimia oli sendiri (TAN tinggi) dapat memicu korosi bantalan lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana degradasi kimia oli sendiri (TAN tinggi) dapat memicu korosi bantalan lunak.</p>
  <h4>Poin bahasan</h4><p>Asam organik oli tua menyerang lapisan timbal/tembaga/kuningan pada bushing.</p>
  <h4>Definisi &amp; notasi</h4><p>Minyak pelumas yang bekerja terlalu panas dalam waktu lama mengalami oksidasi dan membentuk senyawa asam lemah yang melarutkan permukaan logam lunak komponen mesin (Mang dan Dresel, 2017, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau kenaikan angka keasaman (TAN) dan warna oli yang menghitam tajam dalam laporan analisis oli Buku 78.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat TAN oli hidrolik naik melebihi batas aman (misal naik lebih dari 1,5 mg KOH/g dari oli baru), unsur tembaga (Cu) pada laporan analisis oli sering ikut melonjak akibat serangan korosif ringan! Latihan: Sebutkan 1 pemicu cepat kenaikan keasaman oli selain air.</p>
  <h4>Batas Cakupan</h4><p>Jembatan langsung ke kimia oli bekas Buku 78.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke TAN/TBN Buku 78 Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambah oli segar sedikit tanpa menguras oli lama yang sudah sangat asam.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pencegahan: isolator kimia, bahan tahan karat, dan kurangi getar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup celah serangan lingkungan melalui pemilihan bahan, pelapisan, atau penghilangan getaran mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup celah serangan lingkungan melalui pemilihan bahan, pelapisan, atau penghilangan getaran mikro.</p>
  <h4>Poin bahasan</h4><p>Aditif inhibitor korosi, ganti stainless/keramik, kencangkan sambungan press-fit.</p>
  <h4>Definisi &amp; notasi</h4><p>Memutus salah satu mata rantai (bahan kimia agresif atau gerak gesek) langsung menghentikan percepatan keausan korosif secara tuntas (Hutchings dan Shipway, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah lebih murah mengendalikan lingkungan (oli + inhibitor + segel air) atau mengganti bahan menjadi tahan korosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sambungan spline kering, pemakaian pasta rakitan MoS₂ dan peningkatan kekencangan jepit langsung memutus masuknya oksigen serta gerak mikro fretting! Latihan: Sebutkan 1 bahan non-logam yang kebal korosi pada pompa kimia ringan.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab keausan korosif dan oksidatif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan keausan erosif Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan kekerasan baja karbon untuk mengatasi serangan cairan asam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keausan Erosif oleh Aliran Partikel dan Tetes Cairan</h2></summary>
<p><strong>Catatan:</strong> Memahami mekanisme pengikisan oleh tumbukan berulang partikel padat maupun tetesan air berkecepatan tinggi yang terbawa fluida.</p>
  <details>
  <summary><h3>A. Mekanisme tumbukan partikel padat dalam aliran fluida (slurry/gas)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan bagaimana partikel tersuspensi mengikis belokan pipa, nozel, dan sudu pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana partikel tersuspensi mengikis belokan pipa, nozel, dan sudu pompa.</p>
  <h4>Poin bahasan</h4><p>Laju erosi berbanding lurus dengan v^n (pangkat kecepatan n umumnya 2–3!).</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan erosif sangat peka terhadap kecepatan aliran fluida karena energi kinetik tiap partikel sebanding dengan kuadrat kecepatannya (Stachowiak dan Batchelor, 2014, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dampak kenaikan kecepatan aliran v terhadap laju erosi memakai rasio (v_2/v_1)^2,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan kecepatan aliran bubur pasir di dalam pipa sebesar 40% (1,4×) dapat melipatgandakan laju erosi menjadi 1,4^2,5 ≈ 2,3 kali lebih cepat! Latihan: Mengapa belokan siku 90° pipa selalu lebih cepat bocor daripada bagian lurus?</p>
  <h4>Batas Cakupan</h4><p>Gambaran pengantar erosi fluida; desain pipa slurry penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluarga lima mekanisme keausan utama Bab 1–5.</p>
  <h4>Kesalahan umum</h4><p>Mempersempit diameter pipa untuk menghemat biaya tanpa menyadari lonjakan kecepatan mempercepat erosi.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh sudut tumbukan pada bahan ulet vs bahan getas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa karet/baja lunak paling parah di sudut landai sedangkan keramik di sudut tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa karet/baja lunak paling parah di sudut landai sedangkan keramik di sudut tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Bahan ulet: puncak erosi di 15°–30°; Bahan getas: puncak erosi di 90°.</p>
  <h4>Definisi &amp; notasi</h4><p>Partikel yang menyerempet pada sudut kecil memotong serpih bahan ulet (cutting), sementara tumbukan tegak lurus memecahkan jaringan permukaan bahan getas (Hutchings dan Shipway, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkirakan sudut tumbuk dominan fluida di titik rawan sebelum memilih pelapis ulet (karet/poliuretan) atau keras (keramik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa penyemprot lurus berkecepatan landai, lapisan keramik alumina amat tahan; sebaliknya di sudut siku tumbukan tegak 90°, lapisan karet elastomer tebal menyerap energi pantul jauh lebih baik! Latihan: Pada sudut berapa baja karbon lunak mengalami erosi partikel paling parah?</p>
  <h4>Batas Cakupan</h4><p>Pembeda praktis sudut tumbuk.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemilihan pelapisan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai pelapis keramik getas pada titik tumbukan langsung 90° tanpa peredam.</p>
  </details>
  <details>
  <summary><h3>C. Erosi tetesan cairan dan kavitasi pada pompa dan turbin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali kerusakan berlubang tajam akibat pecahnya gelembung uap (kavitasi) atau tumbukan tetes air cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kerusakan berlubang tajam akibat pecahnya gelembung uap (kavitasi) atau tumbukan tetes air cepat.</p>
  <h4>Poin bahasan</h4><p>Tetes air berkecepatan tinggi (lebih dari 100 m/s) dan implosi gelembung menciptakan tekanan kejut lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kavitasi tidak memerlukan partikel pasir padat sama sekali: pecahnya gelembung uap di dekat permukaan sudu memancarkan pancaran mikro cairan yang menggerogoti logam keras sekalipun (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati bentuk permukaan seperti sarang lebah berlubang tajam di sisi tekan rendah impeler pompa disertai suara seperti kerikil di dalam casing.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa sentrifugal yang mengalami kavitasi, impeler besi cor bisa berlubang parah hanya dalam beberapa ratus jam kerja meski memompa air bersih! Latihan: Apa langkah utama mencegah kavitasi selain mengganti bahan impeler?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan kavitasi dari sisi tribologi.</p>
  <h4>Keterkaitan</h4><p>Membedakan dari pitting mekanis Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira lubang erosi kavitasi pada pompa air bersih disebabkan oleh pasir tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan erosi: turunkan kecepatan, perlebar radius belok, dan ganti pelapis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan perbaikan geometri aliran lebih dulu sebelum membeli pelapis mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan perbaikan geometri aliran lebih dulu sebelum membeli pelapis mahal.</p>
  <h4>Poin bahasan</h4><p>Radius belokan besar (long-radius elbow), kurangi kecepatan aliran, pasang wear pad.</p>
  <h4>Definisi &amp; notasi</h4><p>Memperbesar radius belokan pipa dan menurunkan kecepatan aliran jauh lebih efektif dan ekonomis dibanding hanya menebalkan dinding pipa polos (Stachowiak dan Batchelor, 2014, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti siku 90° tajam dengan lengkungan panjang R ≥ 3D dan pasang pelat aus mudah diganti (sacrificial tee/elbow) pada zona tumbuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan blind-tee (kantong mati kecil tempat fluida memantul melawan fluida sendiri) memungkinkan pasir menabrak bantalan pasir, bukan menabrak dinding logam! Latihan: Mengapa menaikkan diameter pipa 20% sangat menekan erosi slurry?</p>
  <h4>Batas Cakupan</h4><p>Strategi pencegahan praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan 5 mekanisme sebelum rumus kuantitatif Archard Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambal pelat pipa tipis di belokan berulang kali tanpa mengurangi kecepatan aliran.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat mengenali 5 mekanisme keausan utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan ciri visual lima mekanisme aus dari Bab 1–5 dalam satu kunci identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan ciri visual lima mekanisme aus dari Bab 1–5 dalam satu kunci identifikasi.</p>
  <h4>Poin bahasan</h4><p>Adesif (sobek/transfer), Abrasif (alur sejajar), Lelah (kawah pitting), Korosif (karat halus), Erosif (alur bergelombang/sarang lebah).</p>
  <h4>Definisi &amp; notasi</h4><p>Mengenali mekanisme keausan yang sedang terjadi adalah syarat mutlak sebelum memilih solusi pencegahan atau menerapkan persamaan laju aus yang tepat (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengamatan visual + lokasi kejadian + kondisi lingkungan untuk menyaring satu mekanisme dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Goresan sejajar di bushing kotor → abrasif; lubang kawah di garis pitch roda gigi bersih → lelah pitting; serbuk merah di bawah bantalan bergetar → fretting korosif! Latihan: Sebutkan 1 bahaya bila salah mendiagnosis mekanisme aus di mesin.</p>
  <h4>Batas Cakupan</h4><p>Penutup blok mekanisme keausan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan Persamaan Archard Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua permukaan aus disebabkan satu penyebab sama yaitu &#x27;kurang oli&#x27;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan Archard: Volume Aus sebanding Beban dan Jarak Geser per Kekerasan</h2></summary>
<p><strong>Catatan:</strong> Menguasai rumus kuantitatif paling terkenal dalam tribologi untuk menaksir laju kehilangan volume logam pada kontak luncur.</p>
  <details>
  <summary><h3>A. Bentuk baku persamaan Archard: V = K · W · L / H</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami arti fisis dan satuan SI setiap variabel di dalam persamaan Archard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arti fisis dan satuan SI setiap variabel di dalam persamaan Archard.</p>
  <h4>Poin bahasan</h4><p>V = volume aus (m³), K = koefisien aus tak berdimensi, W = beban normal (N), L = jarak geser (m), H = kekerasan (Pa).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Archard menyatakan bahwa volume material yang hilang berbanding lurus dengan beban normal dan jarak geser total, serta berbanding terbalik dengan kekerasan permukaan yang lebih lunak (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh variabel dikonversi ke satuan SI murni (N, m, Pa) sehingga satuan m³ langsung keluar tanpa kesalahan pangkat sepuluh.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban W = 100 N, jarak L = 1.000 m, K = 10⁻⁴, dan baja H = 2×10⁹ Pa (2 GPa): V = (10⁻⁴ × 100 × 1.000) / (2×10⁹) = 5×10⁻⁹ m³ (5 mm³)! Latihan: Hitung volume aus bila jarak geser L naik dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Paling akurat untuk keausan adesif dan abrasif kondisi tunak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan laju aus spesifik Bab 7 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kekerasan H dalam satuan MPa atau HV mentah tanpa mengonversi ke Pa (1 HV ≈ 9,81 MPa).</p>
  </details>
  <details>
  <summary><h3>B. Mengubah volume aus V menjadi kedalaman aus linear d</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan kehilangan volume (mm³) menjadi penipisan tebal bushing atau pelat (mm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kehilangan volume (mm³) menjadi penipisan tebal bushing atau pelat (mm).</p>
  <h4>Poin bahasan</h4><p>d = V / A_nominal = K · p · L / H (dengan tekanan rata-rata p = W / A).</p>
  <h4>Definisi &amp; notasi</h4><p>Bagi insinyur perancangan mesin, angka kedalaman aus linier d jauh lebih bermakna karena langsung dapat dibandingkan terhadap batas kelonggaran celah komponen (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi volume aus V dengan luas kontak tampak A_nominal (m²), atau gunakan tekanan nominal p = W/A langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika volume aus V = 5 mm³ terjadi merata di luas kontak A = 500 mm², kedalaman penipisan hanya d = 5/500 = 0,01 mm (10 μm)! Latihan: Hitung kedalaman aus bila luas kontak dipersempit menjadi 100 mm² dengan volume sama.</p>
  <h4>Batas Cakupan</h4><p>Asumsi penipisan seragam di seluruh bidang kontak.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan studi pin-bushing Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap luas kontak nominal memperkecil total volume aus V padahal hanya mengecilkan kedalaman d.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa koefisien aus K sangat bervariasi dalam orde besaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami rentang nilai tipikal K dari pelumasan baik hingga gesekan kering parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami rentang nilai tipikal K dari pelumasan baik hingga gesekan kering parah.</p>
  <h4>Poin bahasan</h4><p>Kering tak sejenis: 10⁻³–10⁻⁴; Kering sejenis: 10⁻²; Pelumasan baik: 10⁻⁷–10⁻⁹.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai K mencerminkan peluang suatu kontak asperity benar-benar lepas menjadi serpih aus, sehingga kehadiran film pelumas langsung menjatuhkan K ribuan hingga jutaan kali lipat (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai K hanya dari uji eksperimen kondisi serupa (kering vs oli, sejenis vs tak sejenis), jangan tebak lintas rezim.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan pelumas batas menurunkan K dari 10⁻⁴ menjadi 10⁻⁷ — berarti pada beban dan jarak sama, umur pakai komponen melonjak 1.000 kali lebih lama! Latihan: Mengapa K tidak memiliki satuan?</p>
  <h4>Batas Cakupan</h4><p>Penekanan sifat empiris K.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sensitivitas faktor Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai K hasil uji oli bersih untuk memprediksi komponen yang bekerja kering berdebu.</p>
  </details>
  <details>
  <summary><h3>D. Konversi jumlah putaran dan waktu kerja ke jarak geser L</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung jarak tempuh geser total selama satu jam, hari, atau musim operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak tempuh geser total selama satu jam, hari, atau musim operasi.</p>
  <h4>Poin bahasan</h4><p>L = v · t = (π · D · N / 60) · t (dalam meter).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan hitung jarak geser total adalah penyebab paling sering prediksi umur keausan meleset jauh di proyek nyata (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan keliling v = π·D·N/60 (m/s), lalu kalikan dengan total waktu kerja dalam detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros Ø40 mm (D = 0,04 m) berputar N = 300 rpm memiliki keliling 0,1257 m dan v = 0,628 m/s; selama 100 jam (360.000 s), jarak geser L = 226.195 m (226,2 km)! Latihan: Hitung L untuk poros Ø20 mm pada 600 rpm selama 10 jam.</p>
  <h4>Batas Cakupan</h4><p>Rumus kinematika luncur berputar seragam.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam latihan satu musim kerja Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan rpm langsung dengan jam tanpa mengonversi menit ke detik dan diameter ke meter.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat cek kewajaran satuan rumus Archard</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Prosedur verifikasi 1 menit sebelum melaporkan angka prediksi volume aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Prosedur verifikasi 1 menit sebelum melaporkan angka prediksi volume aus.</p>
  <h4>Poin bahasan</h4><p>Cek N → m → Pa → m³ → ubah ke mm³ (× 10⁹).</p>
  <h4>Definisi &amp; notasi</h4><p>Membiasakan konversi 1 m³ = 10⁹ mm³ dan 1 GPa = 10⁹ Pa saling menghilangkan angka sembilan nol secara rapi sehingga salah ketik mudah tertangkap (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis W (N), L (m), H (GPa) → langsung peroleh V dalam mm³ = (K·W·L) / H_GPa!</p>
  <h4>Contoh &amp; latihan</h4><p>Rumus praktis cepat: karena 10⁹/10⁹ saling menghapus, K = 3×10⁻⁵, W = 200 N, L = 5.000 m, H = 1,5 GPa langsung memberi V = (3×10⁻⁵ × 200 × 5.000)/1,5 = 20 mm³! Latihan: Verifikasi V untuk K = 2×10⁻⁶, W = 500 N, L = 4.000 m, H = 1 GPa.</p>
  <h4>Batas Cakupan</h4><p>Trik penyederhanaan satuan SI yang sangat berguna.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan laju aus spesifik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira 1 m³ = 10⁶ mm³ sehingga hasil mm³ meleset 1.000 kali lebih kecil.</p>
  </details>
  <details>
  <summary><h3>F. Latihan cepat membandingkan volume aus tiga tingkat pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memperlihatkan langsung lompatan umur pakai komponen ketika koefisien aus K turun lintas orde.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan langsung lompatan umur pakai komponen ketika koefisien aus K turun lintas orde.</p>
  <h4>Poin bahasan</h4><p>W = 250 N, L = 20.000 m, H = 2,0 GPa pada K = 10⁻⁴ (kering), 10⁻⁶ (batas), 10⁻⁸ (baik).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena V berbanding lurus dengan K, perbaikan rezim pelumasan menghemat umur pakai ratusan hingga ribuan kali lebih efektif dibanding revisi kecil geometri (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ringkas V (mm³) = (K · W · L) / H_GPa untuk ketiga nilai K secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>K = 10⁻⁴ → V = 250 mm³; K = 10⁻⁶ → V = 2,5 mm³; K = 10⁻⁸ → V = 0,025 mm³ (turun 10.000× lipat!). Latihan: Hitung berapa meter jarak L yang sanggup ditempuh kondisi K = 10⁻⁸ untuk mencapai volume aus 1 mm³.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan sensitivitas orde K.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.C dan 6.E.</p>
  <h4>Kesalahan umum</h4><p>Meremehkan perubahan satu orde desimal nilai K pada perhitungan umur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Laju Keausan Spesifik (Specific Wear Rate) dan Cara Membandingkan Pasangan Bahan</h2></summary>
<p><strong>Catatan:</strong> Menggunakan parameter praktis k = K/H (mm³/(N·m)) dari katalog industri untuk membandingkan bahan tanpa harus selalu mengukur H.</p>
  <details>
  <summary><h3>A. Definisi specific wear rate k = V / (W · L)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyatukan koefisien K dan kekerasan H ke dalam satu angka terukur dari uji pin-on-disk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan koefisien K dan kekerasan H ke dalam satu angka terukur dari uji pin-on-disk.</p>
  <h4>Poin bahasan</h4><p>k = V / (W · L) = K / H, satuan lazim: mm³ / (N·m).</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam lembar data polimer, komposit, dan pelapisan industri, specific wear rate k jauh lebih sering dicantumkan daripada pasangan nilai K dan H terpisah karena k dapat diukur langsung dari uji aus (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan k langsung dalam V (mm³) = k · W (N) · L (m) tanpa perlu mencari nilai kekerasan permukaan polimer yang lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing PTFE berisi perunggu dengan k = 2×10⁻⁶ mm³/(N·m) pada beban W = 200 N dan jarak L = 50.000 m mengalami kehilangan volume V = 2×10⁻⁶ × 200 × 50.000 = 20 mm³! Latihan: Hitung V bila material diganti bahan lain dengan k = 5×10⁻⁷ mm³/(N·m).</p>
  <h4>Batas Cakupan</h4><p>Standar industri perbandingan polimer/bushing.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan persamaan Archard Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan K (tanpa satuan) dengan k (bersatuan mm³/(N·m)).</p>
  </details>
  <details>
  <summary><h3>B. Rentang nilai k untuk membandingkan kelas bahan bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengetahui orde angka k dari polimer murni cepat aus hingga keramik dan polimer berisikan serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui orde angka k dari polimer murni cepat aus hingga keramik dan polimer berisikan serat.</p>
  <h4>Poin bahasan</h4><p>PTFE murni: ~10⁻⁴–10⁻³; Nilon/POM: ~10⁻⁵; PTFE terisi perunggu/karbon: ~10⁻⁶; Pelapisan keras/DLC: ~10⁻⁷–10⁻⁸ mm³/(N·m).</p>
  <h4>Definisi &amp; notasi</h4><p>Membandingkan angka k pada beban dan kecepatan serupa memberikan dasar objektif ketika menimbang kenaikan harga material terhadap pertambahan umur pakai (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio k_lama / k_baru untuk menaksir berapa kali lipat umur komponen bertambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti PTFE murni (k = 5×10⁻⁴) menjadi PTFE terisi 15% serat kaca (k = 5×10⁻⁶) memangkas keausan 100 kali lipat sehingga umur bushing naik dari 1 minggu menjadi hampir 2 tahun! Latihan: Berapa kali lipat umur bertambah bila k turun dari 4×10⁻⁵ ke 8×10⁻⁶?</p>
  <h4>Batas Cakupan</h4><p>Angka orde panduan perbandingan katalog.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pelumas padat PTFE Buku 79 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih PTFE murni untuk bushing beban berat karena hanya tergiur koefisien geseknya yang rendah.</p>
  </details>
  <details>
  <summary><h3>C. Pentingnya kesamaan pasangan lawan (counterface) saat membandingkan k</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa nilai k bukan sifat tunggal satu bahan, melainkan sifat sistem pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa nilai k bukan sifat tunggal satu bahan, melainkan sifat sistem pasangan.</p>
  <h4>Poin bahasan</h4><p>Satu bushing nilon memberi nilai k sangat berbeda terhadap poros baja halus vs poros aluminium kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam tribologi, tidak ada &#x27;koefisien aus murni milik satu bahan&#x27;; angka k selalu bergantung pada kekasaran, kekerasan, dan jenis material lawan geseknya (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kondisi uji di samping setiap angka k: bahan poros lawan, kekasaran Ra, suhu, dan kering atau berpelumas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing polimer yang diuji terhadap baja dipoles Ra = 0,2 μm menunjukkan k = 10⁻⁶ mm³/(N·m), tetapi nilainya bisa melonjak 10× lebih buruk saat dipasangkan dengan poros kasar Ra = 1,6 μm! Latihan: Sebutkan 2 data uji wajib diperiksa sebelum membandingkan angka k dari dua brosur berbeda.</p>
  <h4>Batas Cakupan</h4><p>Kewaspadaan pembacaan lembar data vendor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan faktor laju aus Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka k terkecil dari dua katalog berbeda tanpa memeriksa kekasaran poros ujinya.</p>
  </details>
  <details>
  <summary><h3>D. Mengestimasi umur pakai (L_max) dari batas keausan izin d_izin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membalik persamaan V = k·W·L untuk memprediksi berapa jam mesin bekerja sebelum bushing wajib diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membalik persamaan V = k·W·L untuk memprediksi berapa jam mesin bekerja sebelum bushing wajib diganti.</p>
  <h4>Poin bahasan</h4><p>d_izin = k · p · L_max → L_max = d_izin / (k · p); t_umur = L_max / v.</p>
  <h4>Definisi &amp; notasi</h4><p>Prediksi umur komponen dari kedalaman izin d_izin memberi masukan langsung bagi jadwal pemeliharaan preventif dan garansi produk (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan tekanan p (MPa atau N/mm²), batas aus d_izin (mm), dan k (mm³/(N·m)) → pastikan konsistensi satuan menghasilkan L_max dalam meter!</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing p = 1 N/mm², d_izin = 0,5 mm, dan k = 5×10⁻⁶ mm³/(N·m): L_max = 0,5 / (5×10⁻⁶ × 1) = 100.000 m! Pada kecepatan luncur v = 0,2 m/s, umur teoretisnya = 500.000 s (≈ 139 jam kerja kontinu). Latihan: Hitung umur baru jika tekanan p diturunkan menjadi 0,5 N/mm².</p>
  <h4>Batas Cakupan</h4><p>Estimasi orde umur pakai ideal kondisi stabil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap prediksi umur teoretis sudah pasti sama persis tanpa faktor keamanan lingkungan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat K/H vs k dalam satu tabel konversi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan pembaca lancar berpindah antara notasi akademik (K, H) dan notasi katalog industri (k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca lancar berpindah antara notasi akademik (K, H) dan notasi katalog industri (k).</p>
  <h4>Poin bahasan</h4><p>k (m³/N·m) = K / H(Pa); k (mm³/N·m) = 10⁹ · K / H(Pa).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan mengonversi kedua notasi menghilangkan kebingungan saat mencocokkan buku teks dengan katalog pemasok bantalan atau bushing (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konversi satu arah: untuk baja H = 2 GPa (2×10⁹ Pa) dan K = 10⁻⁴ → k = 10⁻⁴ / 2 = 5×10⁻⁵ mm³/(N·m).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katalog melaporkan k = 1×10⁻⁵ mm³/(N·m) untuk paduan perunggu berkeras H = 1 GPa, maka koefisien Archard tak berdimensinya adalah K = k × H_GPa = 1×10⁻⁵! Latihan: Tentukan K dari k = 4×10⁻⁶ mm³/(N·m) dan H = 0,5 GPa.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab specific wear rate.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis faktor laju aus Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 10⁹ ketika mengonversi satuan m³ menjadi mm³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Faktor Laju Keausan: Beban, Kecepatan, Temperatur, Material, dan Keadaan Pelumasan</h2></summary>
<p><strong>Catatan:</strong> Memetakan bagaimana lima variabel operasi utama menaikkan atau menurunkan laju keausan secara tidak linier.</p>
  <details>
  <summary><h3>A. Batas faktor p·v (tekanan kali kecepatan) pada bantalan luncur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa kenaikan beban atau kecepatan di atas ambang tertentu memicu kegagalan panas mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa kenaikan beban atau kecepatan di atas ambang tertentu memicu kegagalan panas mendadak.</p>
  <h4>Poin bahasan</h4><p>p·v = (W/A) · v (MPa·m/s atau W/m²); sebanding dengan laju pembangkitan panas gesek!</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun persamaan Archard tampak linier, setiap kontak luncur memiliki batas termal p·v; begitu dilampaui, suhu permukaan melonjak dan laju keausan naik eksponensial (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai p·v operasi dan bandingkan terhadap batas katalog material bushing (misal nilon kering ~0,1 MPa·m/s, perunggu beroli ~1,5+ MPa·m/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing berbeban p = 0,5 MPa pada v = 0,4 m/s bekerja di p·v = 0,20 MPa·m/s — sudah dua kali melampaui batas nilon kering sehingga akan cepat meleleh! Latihan: Hitung p·v untuk W = 400 N, luas proyeksi 400 mm², dan v = 0,25 m/s.</p>
  <h4>Batas Cakupan</h4><p>Konsep batas termal PV; perhitungan perpindahan panas detail di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke peta mekanisme Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengecek beban p dan kecepatan v secara terpisah tanpa mengalikan keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh kecepatan luncur dan suhu kilat (flash temperature)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari kecepatan tinggi dapat mengubah keausan ringan menjadi scuffing berat karena panas lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari kecepatan tinggi dapat mengubah keausan ringan menjadi scuffing berat karena panas lokal.</p>
  <h4>Poin bahasan</h4><p>Daya gesek per satuan luas = μ · p · v → suhu kontak naik tajam saat v besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan luncur tidak hanya memperpanjang jarak tempuh L, tetapi juga menaikkan suhu kontak asperity sehingga melunakkan kekerasan H permukaan dan merusak film oli (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah komponen bekerja pada kecepatan rendah (dominasi beban mekanis) atau tinggi (dominasi pemanasan gesek).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kontak logam kering berkecepatan tinggi, kekerasan baja lokal dapat turun drastis saat suhu melampaui beberapa ratus derajat Celsius sehingga V = K·W·L/H membesar tidak linier! Latihan: Mengapa pendinginan oli sirkulasi wajib dipasang pada gearbox berkecepatan tinggi?</p>
  <h4>Batas Cakupan</h4><p>Gambaran pengaruh termal pada laju aus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi transisi keausan oksidatif Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kekerasan H selalu tetap sama pada segala kecepatan geser.</p>
  </details>
  <details>
  <summary><h3>C. Peran kekasaran permukaan (Ra) terhadap laju keausan awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami titik optimum kekasaran: terlalu kasar mengikir lawan, terlalu halus kadang menahan oli buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami titik optimum kekasaran: terlalu kasar mengikir lawan, terlalu halus kadang menahan oli buruk.</p>
  <h4>Poin bahasan</h4><p>Untuk bantalan luncur: poros Ra ≈ 0,2–0,4 μm sering optimal bagi bushing lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan lawan yang sangat kasar mempercepat abrasi dua benda, sedangkan permukaan terlalu mengkilap tanpa kantong mikro pada dinding silinder terkadang menyulitkan retensi film oli (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan spesifikasi kekasaran poros berada dalam rentang rekomendasi pabrikan bushing (tipikal 0,2–0,8 μm).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghaluskan poros dari Ra = 1,6 μm ke Ra = 0,4 μm dapat memangkas laju aus bushing polimer hingga 5–10 kali lipat! Latihan: Mengapa dinding silinder mesin tetap memiliki pola goresan silang (cross-hatch) halus?</p>
  <h4>Batas Cakupan</h4><p>Panduan kekasaran permukaan dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan running-in Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin halus seperti cermin selalu otomatis paling baik untuk semua permukaan mesin.</p>
  </details>
  <details>
  <summary><h3>D. Rezim pelumasan (batas, campuran, hidrodinamik) dan dampaknya pada aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat lompatan penurunan laju aus ketika kedua permukaan benar-benar terpisah film oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat lompatan penurunan laju aus ketika kedua permukaan benar-benar terpisah film oli.</p>
  <h4>Poin bahasan</h4><p>Rasio tebal film λ = h_min / σ_gabungan; λ kurang dari 1 (batas), 1–3 (campuran), λ lebih dari 3 (penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam rezim pelumasan penuh (hidrodinamik/EHL dengan λ lebih dari 3), kontak logam-lawan-logam praktis berhenti sehingga keausan turun hampir mendekati nol (Stachowiak dan Batchelor, 2014, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir kondisi start/stop (batas) dibanding operasi stabil kecepatan penuh (hidrodinamik).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagian besar keausan bantalan jurnal turbin justru terjadi dalam beberapa detik saat mesin baru mulai berputar dan saat berhenti karena λ sementara turun di bawah 1! Latihan: Mengapa mesin mobil yang sering dinyalakan-dimatikan jarak pendek lebih cepat aus dibanding perjalanan tol stabil?</p>
  <h4>Batas Cakupan</h4><p>Kaitan ringkas kurva Stribeck dengan laju aus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke buku pelumasan cair &amp; Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Mengira laju aus mesin berlangsung seragam sepanjang waktu dari start hingga berhenti.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan interaksi kelima faktor dalam diagnosis cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan lima tuas utama untuk menurunkan laju aus di mesin yang bermasalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima tuas utama untuk menurunkan laju aus di mesin yang bermasalah.</p>
  <h4>Poin bahasan</h4><p>Beban (W), Kecepatan (v), Suhu (T), Pasangan/Kekasaran (Material/Ra), Pelumasan (λ).</p>
  <h4>Definisi &amp; notasi</h4><p>Mendiagnosis keausan tinggi dengan meninjau kelima faktor secara berurutan mencegah tim mengganti material mahal padahal akar masalahnya hanya panas oli berlebih (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan perbaikan dari termurah: cek pelumas &amp; kebersihan → turunkan p/suhu → haluskan Ra → baru ganti material keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah bushing cepat habis dalam 2 minggu, cek dulu suhu kerja dan p·v sebelum memesan bahan tahan aus yang 5× lebih mahal! Latihan: Faktor mana yang paling mudah diperbaiki pada pompa yang olinya kepanasan?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab lima faktor laju aus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan peta mekanisme keausan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti material ke keramik mahal tanpa memeriksa suhu operasi dan kondisi pelumas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peta Mekanisme Keausan berdasarkan Tekanan Kontak dan Kecepatan Geser</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan diagram peta aus Lim-Ashby sebagai panduan visual melihat wilayah operasi aman vs wilayah aus parah.</p>
  <details>
  <summary><h3>A. Membaca sumbu tekanan ternormalisasi dan kecepatan ternormalisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami cara peta keausan memetakan kondisi kerja lintas ukuran komponen pada satu bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara peta keausan memetakan kondisi kerja lintas ukuran komponen pada satu bidang.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal: tekanan ternormalisasi (F/A)/H; sumbu horizontal: kecepatan geser ternormalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta mekanisme keausan (wear-mechanism map) merangkum ratusan hasil uji laboratorium baja menjadi wilayah visual yang memisahkan zona aus ringan, oksidatif, delaminasi, dan pelelehan (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik operasi mesin (p, v) di peta untuk mengetahui mekanisme mana yang paling mungkin aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban rendah dan kecepatan sedang, titik operasi berada di wilayah oksidatif ringan (K ≈ 10⁻⁶); mendorong beban atau kecepatan naik drastis melintasi batas menuju wilayah scuffing/pelelehan (K melonjak ke 10⁻³)! Latihan: Mengapa sumbu peta keausan sering menggunakan skala logaritmik?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep peta keausan tanpa penurunan numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1–4 dan faktor Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu mekanisme aus tunggal selalu aktif pada semua kecepatan mesin.</p>
  </details>
  <details>
  <summary><h3>B. Transisi tajam dari keausan ringan (mild) ke keausan berat (severe)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali bahaya melewati garis batas kritis ketika laju aus mendadak melompat 100–1.000 kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahaya melewati garis batas kritis ketika laju aus mendadak melompat 100–1.000 kali.</p>
  <h4>Poin bahasan</h4><p>Batas transisi pemicu: lonjakan beban W, lonjakan kecepatan v, atau habisnya oksida.</p>
  <h4>Definisi &amp; notasi</h4><p>Salah satu temuan terpenting tribologi adalah bahwa peningkatan kecil tekanan atau kecepatan di dekat garis batas dapat memicu lompatan tiba-tiba dari keausan ringan ke kerusakan cepat (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga titik desain mesin tetap memiliki margin aman yang cukup jauh di bawah garis transisi severe wear.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan beban kerja 25% dari 80 N ke 100 N di dekat ambang batas dapat melonjakkan laju aus tidak hanya +25%, melainkan 50× lipat disertai permukaan sobek! Latihan: Mengapa pengujian produk baru sebaiknya mencakup sedikit uji beban lebih (+20%)?</p>
  <h4>Batas Cakupan</h4><p>Pemahaman risiko non-linier batas operasi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan batas normal vs dini Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi linier hasil uji aus beban ringan untuk memperkirakan umur beban berat ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Empat wilayah utama pada peta keausan baja kering</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali posisi relatif wilayah ringan, delaminasi, oksidatif berat, dan seizure/leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali posisi relatif wilayah ringan, delaminasi, oksidatif berat, dan seizure/leleh.</p>
  <h4>Poin bahasan</h4><p>Bawah-kiri: ringan; Bawah-kanan: oksidatif suhu tinggi; Atas-kiri: delaminasi/plastik; Atas-kanan: leleh/seizure.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengetahui lokasi titik operasi pada empat kuadran tersebut, perancang dapat memilih intervensi paling akurat—entah mendinginkan suhu, menurunkan beban, atau mengeraskan permukaan (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kuadran masalah sebelum menyusun tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik kerja di zona kanan bawah (cepat tapi beban ringan) paling tertolong oleh pendinginan dan pelapisan oksida stabil, sedangkan zona kiri atas (lambat tapi amat berat) butuh kekerasan tinggi atau MoS₂! Latihan: Di kuadran mana posisi kerja engsel derek beban berat berkecepatan sangat lambat?</p>
  <h4>Batas Cakupan</h4><p>Pembacaan peta konseptual empat kuadran.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pilihan pelumasan padat Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Menangani masalah zona panas-cepat dengan hanya menebalkan material lunak.</p>
  </details>
  <details>
  <summary><h3>D. Dampak pelumasan dalam menggeser garis batas peta ke atas kanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa penambahan oli atau pelumas padat memperluas ruang kerja aman secara dramatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa penambahan oli atau pelumas padat memperluas ruang kerja aman secara dramatis.</p>
  <h4>Poin bahasan</h4><p>Kontak terlumasi memperlebar batas tekanan dan kecepatan aman jauh melampaui kondisi kering.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehadiran film pelumas menggeser batas transisi scuffing dan pelelehan ke tekanan serta kecepatan jauh lebih tinggi sehingga mesin modern mampu berjalan kompak dan bertenaga (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas aman p·v kering vs berpelumas saat menentukan ukuran komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah roda gigi yang pada kondisi kering langsung mengalami seizure di kecepatan 1 m/s dapat melaju tenang di 15 m/s saat dilumasi oli semprot berpendingin! Latihan: Sebutkan 1 fungsi ganda aliran oli pada peta keausan berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan pengaruh pelumas pada peta.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke buku pelumasan cair dan Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Memakai peta keausan kering mentah-mentah tanpa koreksi untuk menilai komponen terendam oli.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan manfaat peta mekanisme bagi perancang awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjadikan peta aus sebagai alat peringatan dini agar mesin tidak dirancang di tepi jurang transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadikan peta aus sebagai alat peringatan dini agar mesin tidak dirancang di tepi jurang transisi.</p>
  <h4>Poin bahasan</h4><p>Cek margin terhadap garis severe wear sebelum mengunci ukuran kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta mekanisme keausan menyatukan tekanan, kecepatan, dan mekanisme fisik dalam satu pandangan cepat sebelum masuk ke pencegahan Bab 10 (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai posisi operasi normal dan posisi puncak singkat di atas peta konseptual saat tinjauan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menurunkan tekanan kontak 30% lewat sedikit pelebaran muka roda gigi, titik operasi berpindah aman menjauh dari tepi transisi scuffing! Latihan: Sebutkan 2 cara menggeser titik operasi ke arah kiri-bawah pada peta keausan.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab peta mekanisme keausan.</p>
  <h4>Keterkaitan</h4><p>Menuju strategi pencegahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji titik kerja rata-rata dan mengabaikan beban puncak sesaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pencegahan Keausan dengan Kekerasan, Pelapisan, dan Pemilihan Pasangan Bahan</h2></summary>
<p><strong>Catatan:</strong> Menyusun strategi praktis menekan aus melalui peningkatan kekerasan permukaan, pelapisan tipis tahan aus, dan pemilihan pasangan logam tepat.</p>
  <details>
  <summary><h3>A. Meningkatkan kekerasan permukaan (H) dan batas manfaatnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa V = K·W·L/H memotong volume aus sebanding naiknya kekerasan selama tidak menjadi getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa V = K·W·L/H memotong volume aus sebanding naiknya kekerasan selama tidak menjadi getas.</p>
  <h4>Poin bahasan</h4><p>Pengerasan baja: dari ~200 HV menjadi 600–800 HV (potensi turun aus 3–4×!).</p>
  <h4>Definisi &amp; notasi</h4><p>Menaikkan kekerasan permukaan menekan kedalaman penetrasi asperity maupun partikel abrasif sekaligus menjaga inti logam tetap tangguh menahan benturan (Hutchings dan Shipway, 2017, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pengerasan permukaan (case hardening/nitriding) dibanding pengerasan penuh untuk poros dan gigi agar tidak retak kejut.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila baja lunak H = 200 HV diganti baja dikeraskan permukaan 700 HV, volume aus abrasif teoretis turun sebesar 200/700 = 0,29 (hemat lebih dari 70% aus!). Latihan: Apa bahaya bila seluruh badan poros roda gigi dibuat sangat keras 700 HV tanpa inti ulet?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan tribologi; proses perlakuan panas rinci ada di rumpun Perlakuan Panas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung persamaan Archard Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan menaikkan kekerasan selalu menyelesaikan keausan korosif atau kavitasi.</p>
  </details>
  <details>
  <summary><h3>B. Pasangan bahan tak sejenis dan aturan komponen pengorbanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih pasangan di mana satu komponen murah sengaja dibuat lebih lunak agar mudah diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pasangan di mana satu komponen murah sengaja dibuat lebih lunak agar mudah diganti.</p>
  <h4>Poin bahasan</h4><p>Poros baja keras mahal + bushing perunggu/polimer lunak murah yang mudah diganti.</p>
  <h4>Definisi &amp; notasi</h4><p>Memasangkan dua logam berbeda sifat menghindari keausan adesif lengket dan memusatkan keausan pada komponen murah yang cepat diganti selama jadwal servis (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi komponen termahal di sambungan (poros/rangka) dan pastikan pasangannya sedikit lebih lunak atau terlapisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti bushing perunggu Rp35.000 setahun sekali jauh lebih hemat dibanding harus membongkar dan membubut ulang poros baja utama Rp2.500.000! Latihan: Mengapa baut dan mur berpasangan dari bahan baja tahan karat identik rawan macet (galling)?</p>
  <h4>Batas Cakupan</h4><p>Prinsip desain perawatan cerdas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan bushing &amp; rantai Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membuat bushing dan poros dari dua baja keras berharga sama mahal tanpa pelapisan pembeda.</p>
  </details>
  <details>
  <summary><h3>C. Pelapisan tipis tahan aus (krom keras, keramik, PVD/DLC pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat kapan lapisan permukaan tipis berkinerja ekstrem jauh lebih murah daripada mengganti seluruh badan logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kapan lapisan permukaan tipis berkinerja ekstrem jauh lebih murah daripada mengganti seluruh badan logam.</p>
  <h4>Poin bahasan</h4><p>Hard chrome (tahan aus/korosi), TiN/DLC (sangat keras &amp; licin), hardfacing (abrasif berat).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelapisan permukaan memungkinkan komponen memanfaatkan inti baja murah yang kuat sekaligus mewarisi sifat tahan aus luar biasa pada bagian kulitnya saja (Stachowiak dan Batchelor, 2014, Bab 14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah lapisan cukup tebal terhadap beban kontak Hertz (Bab 3.A) agar substrat lunak di bawah tidak melesak.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang piston hidrolik memakai baja karbon murah yang dilapisi krom keras tipis (~20–30 μm) agar tahan gores debu dan kebal karat di udara lembap! Latihan: Mengapa pelapisan PVD/DLC tipis (2–4 μm) sangat efektif di atas baja keras tetapi cepat rusak di atas aluminium lunak?</p>
  <h4>Batas Cakupan</h4><p>Gambaran umum; rincian DLC ada di Buku 79 Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Buku 79 (Pelapisan Anti-Gesek).</p>
  <h4>Kesalahan umum</h4><p>Memasang lapisan keramik ultra-tipis pada substrat logam lunak dengan beban tekan besar.</p>
  </details>
  <details>
  <summary><h3>D. Memperbaiki geometri dan mengurangi tekanan kontak lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi beban per satuan luas dengan melebarkan kontak atau menghilangkan sudut tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi beban per satuan luas dengan melebarkan kontak atau menghilangkan sudut tajam.</p>
  <h4>Poin bahasan</h4><p>Tekanan p = W/A; sudut tajam menyebabkan tepi aus lebih cepat (edge loading).</p>
  <h4>Definisi &amp; notasi</h4><p>Memodifikasi ujung roda gigi atau bantalan (crowning) agar beban tersebar merata sering memangkas keausan lokal lebih efektif daripada mengganti bahan mahal (Hutchings dan Shipway, 2017, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri radius pinggir (chamfer/crowning) pada setiap kontak rol atau gigi agar sedikit ketidaklurusan poros tidak memusatkan beban di satu sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melebarkan muka bushing dari 20 mm ke 30 mm langsung menurunkan tekanan nominal p sebesar 33%, menurunkan laju penipisan linier d serta suhu kerja! Latihan: Sebutkan 1 akibat bila poros sedikit miring di dalam bushing kaku tanpa chamfer.</p>
  <h4>Batas Cakupan</h4><p>Optimasi geometri kontak dasar.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pengurangan p·v Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Hanya fokus mengganti pelapis keras sambil membiarkan beban tepi tajam terus menggores.</p>
  </details>
  <details>
  <summary><h3>E. Urutan prioritas biaya-manfaat dalam memilih tindakan pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun tangga tindakan dari biaya terendah hingga tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tangga tindakan dari biaya terendah hingga tertinggi.</p>
  <h4>Poin bahasan</h4><p>1. Pelumas &amp; seal bersih → 2. Perhalus Ra &amp; lebar kontak → 3. Pasangan tak sejenis → 4. Pengerasan/pelapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menerapkan perbaikan dari anak tangga termurah memastikan tim tidak memboroskan anggaran pada pelapisan eksotis ketika masalah dasarnya hanya segel debu bocor (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit 4 langkah tersebut sebelum mengajukan anggaran pelapisan khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbaiki seal debu seharga Rp25.000 pada pompa pasir langsung memangkas laju aus 80% tanpa perlu pelapisan keramik senilai jutaan rupiah! Latihan: Di anak tangga mana posisi &#x27;menurunkan kekasaran poros Ra dari 1,6 ke 0,4 μm&#x27;?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab pencegahan keausan.</p>
  <h4>Keterkaitan</h4><p>Menuju koreksi salah diagnosis warna Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke pelapisan DLC mahal sebelum memeriksa kebersihan pelumas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Menyimpulkan Mekanisme Aus hanya dari Warna Permukaan Bekas</h2></summary>
<p><strong>Catatan:</strong> Meluruskan kebiasaan tergesa-gesa mendiagnosis penyebab aus semata-mata dari warna hitam, cokelat, atau biru pada komponen bekas.</p>
  <details>
  <summary><h3>A. Mengapa satu warna permukaan dapat berasal dari beberapa sebab berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan contoh warna cokelat/hitam yang bisa berarti oksida ringan, varnish oli, maupun fretting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh warna cokelat/hitam yang bisa berarti oksida ringan, varnish oli, maupun fretting.</p>
  <h4>Poin bahasan</h4><p>Warna gelap ≠ selalu korosi air; warna mengilap ≠ selalu aman tanpa aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Warna permukaan logam bekas dipengaruhi ketebalan lapisan oksida, residu aditif oli, panas kilat, serta pantulan cahaya sehingga tidak dapat dipakai sendiri sebagai bukti tunggal mekanisme aus (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu padukan pengamatan warna dengan tekstur (halus vs sobek), lokasi, dan kondisi operasi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Warna kebiruan pada leher poros bisa menandakan panas berlebih akibat pelumasan gagal (tempering oksida lebih dari 280 °C), sedangkan lapisan hitam merata di roda gigi justru mungkin hanya residu aditif EP oli yang normal! Latihan: Sebutkan 2 penyebab berbeda munculnya warna cokelat kemerahan pada permukaan baja.</p>
  <h4>Batas Cakupan</h4><p>Kewaspadaan diagnosis visual lapangan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan pembedaan mekanisme Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Menulis laporan &#x27;gagal karena karat&#x27; setiap kali melihat warna cokelat di bantalan.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya mengabaikan permukaan mengilap (burnished/polishing wear)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari bahwa permukaan tampak licin seperti cermin justru bisa menandakan keausan abrasif halus atau korosif berlanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa permukaan tampak licin seperti cermin justru bisa menandakan keausan abrasif halus atau korosif berlanjut.</p>
  <h4>Poin bahasan</h4><p>Polishing wear menghapus tekstur asah asli tanpa meninggalkan goresan kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari scuffing yang kasar mencolok, keausan poles atau korosif ringan menghasilkan tampilan sangat mengilap yang sering menipu mata hingga dimensi komponen sudah menyusut melewati batas toleransi (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur dimensi aktual (diameter luar/dalam) memakai mikrometer alih-alih mengandalkan kilap permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing baja yang tampak mengilap mulus ternyata sudah membesar diameternya +0,25 mm akibat partikel halus 2 μm di dalam oli — memicu kebocoran tekanan! Latihan: Alat ukur sederhana apa yang wajib dipakai sebelum menyatakan permukaan mengilap masih sehat?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kuantitatif vs kesan visual.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke batas normal vs dini Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan komponen dalam kondisi &#x27;seperti baru&#x27; hanya karena permukaannya mengilap rata.</p>
  </details>
  <details>
  <summary><h3>C. Bukti wajib pelengkap warna: tekstur mikro, lokasi, dan ukuran serpih</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan metode investigasi tiga bukti sebelum menyimpulkan mekanisme aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode investigasi tiga bukti sebelum menyimpulkan mekanisme aus.</p>
  <h4>Poin bahasan</h4><p>Warna + Tekstur (gores/kawah/sobek) + Konteks (lokasi, beban, sampel oli/serpih).</p>
  <h4>Definisi &amp; notasi</h4><p>Menyilangkan bukti makro di permukaan komponen dengan analisis serpih aus dan catatan operasi menghasilkan diagnosis yang jauh lebih akurat dan tahan uji (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kaca pembesar 10×, periksa letak kerusakan (zona beban maksimum vs luar zona), lalu cocokkan dengan hasil filter magnet atau laporan oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Warna merah cokelat tepat di dudukan cincin dalam bantalan (zona tanpa oli bergetar) dipastikan fretting; warna merah serupa merata di seluruh ruang tangki air lebih mengarah ke karat air biasa. Latihan: Sebutkan 1 alat murah di bengkel yang sangat membantu membaca tekstur keausan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pemeriksaan lapangan dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke serpih aus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan hanya dari foto ponsel buram tanpa melihat tekstur aslinya.</p>
  </details>
  <details>
  <summary><h3>D. Dampak salah diagnosis terhadap tindakan perbaikan yang sia-sia</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat kerugian biaya akibat memilih obat yang salah untuk warna yang salah tafsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat kerugian biaya akibat memilih obat yang salah untuk warna yang salah tafsir.</p>
  <h4>Poin bahasan</h4><p>Salah diagnosis → ganti bahan/oli keliru → mesin rusak ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengobati fretting korosif dengan pelumas anti-wear berlebih atau mengobati abrasi halus dengan menaikkan kekentalan oli saja tidak menyelesaikan akar masalah (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu buat dua hipotesis mekanisme dan uji mana yang benar-benar didukung bukti tekstur dan pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pabrik terus mengganti merek oli karena mengira warna gelap poros berarti oli terbakar, padahal akar masalahnya adalah ketidaklurusan kopling yang memicu panas lokal dan fretting! Latihan: Mengapa pemeriksaan dimensi dan alinyemen sering lebih jujur daripada warna logam?</p>
  <h4>Batas Cakupan</h4><p>Penekanan akurasi root-cause awal.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan analisis minyak Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan merek pelumas setiap kali warna permukaan berubah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa 4 langkah inspeksi visual komponen aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Format inspeksi cepat sebelum memutuskan perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Format inspeksi cepat sebelum memutuskan perbaikan.</p>
  <h4>Poin bahasan</h4><p>Catat lokasi → ukur dimensi → periksa tekstur 10× → periksa serpih/oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa empat langkah menjaga objektivitas pemeriksaan lapangan sehingga diagnosis konsisten antar-teknisi (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lembar inspeksi singkat beserta satu foto makro berskala milimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mengukur pengurangan tebal 0,15 mm, menemukan alur sejajar 10×, dan melihat partikel silika di filter, diagnosis abrasi tiga benda terkunci pasti tanpa menebak warna! Latihan: Langkah mana yang paling penting ditambahkan jika warna permukaan terlihat kebiruan?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab salah tafsir warna.</p>
  <h4>Keterkaitan</h4><p>Menuju jembatan ke Buku 78 pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan komponen rusak ke gudang besi tua sebelum difoto dan diukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hubungan Keausan dengan Analisis Logam Aus dalam Minyak Buku 78</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana partikel hasil mekanisme aus Buku 77 terbawa aliran oli dan dibaca sebagai angka ppm pada Buku 78.</p>
  <details>
  <summary><h3>A. Perjalanan serpih aus dari permukaan kontak menuju botol sampel oli</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan proses fisik kehilangan volume V di Buku 77 ke pembacaan konsentrasi ppm di Buku 78.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan proses fisik kehilangan volume V di Buku 77 ke pembacaan konsentrasi ppm di Buku 78.</p>
  <h4>Poin bahasan</h4><p>Volume aus V → terbagi dalam volume oli V_oli → konsentrasi ppm (mg/kg).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh keausan pada komponen terlumasi meninggalkan jejak fisik berupa serpih logam mikroskopis yang tersuspensi di dalam oli sehingga dapat dipantau tanpa membongkar mesin (Mang dan Dresel, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir kasar kenaikan ppm logam: Δppm ≈ (m_aus dalam mg) / (m_oli dalam kg).</p>
  <h4>Contoh &amp; latihan</h4><p>Kehilangan volume baja hanya 5 mm³ (massa ≈ 39 mg) di dalam bak oli 4 L (~3,5 kg) sudah menaikkan kadar besi (Fe) oli sebesar ~11 ppm! Latihan: Hitung kenaikan ppm bila volume aus 10 mm³ baja larut merata di dalam bak oli 7 kg.</p>
  <h4>Batas Cakupan</h4><p>Pengantar kuantitatif penghubung Buku 77 → Buku 78.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Buku 78 (Analisis Minyak).</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan 15 ppm besi pada oli hanya karena serpih amat kecil tak berarti tanpa menghitung massa total oli.</p>
  </details>
  <details>
  <summary><h3>B. Mencocokkan jenis unsur logam (Fe, Cu, Al, Pb, Cr) dengan komponen aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengerti bagaimana peta material komponen menentukan unsur apa yang muncul saat terjadi aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerti bagaimana peta material komponen menentukan unsur apa yang muncul saat terjadi aus.</p>
  <h4>Poin bahasan</h4><p>Fe (roda gigi/poros/liner), Cu (bushing perunggu), Al (piston/housing), Cr (ring/krom keras), Pb (lapisan bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengetahui material tiap pasangan gesek dari rancangan mesin, analisis unsur logam di Buku 78 langsung menunjuk komponen mana yang sedang mengalami mekanisme aus Buku 77 (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar ringkas pasangan komponen–unsur logam pada setiap mesin kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Lonjakan serentak besi (Fe) dan tembaga (Cu) pada oli kompresor memberi sinyal kuat bahwa poros baja sedang menggerus bushing perunggu! Latihan: Unsur apa yang paling mungkin melonjak bila dinding silinder berlapis krom keras mengalami scuffing?</p>
  <h4>Batas Cakupan</h4><p>Dasar interpretasi metallurgi oli tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi AES logam aus Buku 78 Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka ppm laboratorium tanpa mengetahui bahan penyusun komponen di dalam mesin.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa serpih sangat besar lolos dari alat ukur spektrometri Buku 78</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari batas ukuran partikel (biasanya kurang dari ~5–10 μm) pada analisis spektrometri oli rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari batas ukuran partikel (biasanya kurang dari ~5–10 μm) pada analisis spektrometri oli rutin.</p>
  <h4>Poin bahasan</h4><p>Mekanisme ringan (oksidatif/abrasif halus) → serpih kecil terbaca AES; pitting/spalling → serpih besar lolos!</p>
  <h4>Definisi &amp; notasi</h4><p>Serpih besar hasil spalling atau scuffing berat kerap mengendap atau tidak teruapkan sempurna di plasma spektrometri sehingga inspeksi magnet dan filter tetap wajib melengkapi hasil laboratorium (Mang dan Dresel, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan pembacaan tren ppm laboratorium (Buku 78) dengan pemeriksaan visual sumbat magnet penguras oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada roda gigi yang sudah mulai pitting parah, serpih baja sebesar 100 μm langsung menempel di sumbat magnet meskipun angka Fe di kertas lab masih tampak landai! Latihan: Mekanisme aus mana yang paling berisiko lolos dari spektrometri AES?</p>
  <h4>Batas Cakupan</h4><p>Batas deteksi lintas buku.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Buku 78 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merasa 100% aman terhadap spalling hanya karena angka ppm besi masih normal.</p>
  </details>
  <details>
  <summary><h3>D. Bagaimana laju aus Archard tampak sebagai kemiringan tren ppm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghubungkan laju aus tunak dengan garis lurus naik perlahan vs keausan parah yang menanjak curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju aus tunak dengan garis lurus naik perlahan vs keausan parah yang menanjak curam.</p>
  <h4>Poin bahasan</h4><p>Aus tunak → Δppm/Δjam konstan kecil; Transisi severe wear → kemiringan grafik melompat tajam!</p>
  <h4>Definisi &amp; notasi</h4><p>Selama mesin bekerja normal di rezim ringan, konsentrasi logam aus naik linier lambat mengikuti jam operasi; setiap belokan naik curam pada grafik tren adalah peringatan dini transisi menuju severe wear (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju kenaikan ppm per 100 jam kerja terhadap garis dasar historis mesin yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan Fe dari 10 → 18 → 26 ppm tiap 250 jam (laju +8 ppm/250 jam) bersifat normal tunak; lompatan tiba-tiba 26 → 85 ppm menandakan mekanisme aus sudah berubah parah! Latihan: Apa yang terjadi jika dilakukan penambahan oli segar (top-up) di tengah periode tersebut?</p>
  <h4>Batas Cakupan</h4><p>Penafsiran tren laju aus sederhana.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung ke Buku 78 Bab 6 &amp; 17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan satu angka ppm tunggal tanpa mengetahui berapa jam oli sudah dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan posisi Buku 77 dan Buku 78 dalam perawatan berbasis kondisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menempatkan ilmu mekanisme keausan (sebab fisik) berdampingan dengan analisis oli (deteksi dini).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan ilmu mekanisme keausan (sebab fisik) berdampingan dengan analisis oli (deteksi dini).</p>
  <h4>Poin bahasan</h4><p>Buku 77 = memahami mekanisme di permukaan; Buku 78 = membaca jejaknya di cairan pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi pemahaman mekanisme Buku 77 dan pemantauan tren oli Buku 78 memungkinkan teknisi memprediksi serta menghentikan kerusakan mesin jauh sebelum komponen patah total (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua buku berpasangan: cek hasil lab → petakan unsur ke komponen → tentukan mekanisme aus yang mungkin → perbaiki akar masalah.</p>
  <h4>Contoh &amp; latihan</h4><p>Deteksi dini lonjakan Cu + pasir Si di Buku 78 langsung menunjuk abrasi tiga benda pada bushing perunggu Buku 77 — perbaikan seal segera menyelamatkan poros utama! Latihan: Sebutkan 1 perbedaan utama fokus Buku 77 dibandingkan Buku 78.</p>
  <h4>Batas Cakupan</h4><p>Penutup jembatan menuju Buku 78.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus penutup Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membaca laporan oli laboratorium tanpa memahami mekanisme aus fisik di balik angka-angkanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Pin, Bushing, dan Gigi Rantai dalam Satu Kerangka Archard</h2></summary>
<p><strong>Catatan:</strong> Menganalisis tiga pasangan kontak klasik pada mesin industri dan sepeda motor menggunakan satu kerangka perhitungan Archard terpadu.</p>
  <details>
  <summary><h3>A. Pasangan pin dan bushing rantai rol: sumber pemanjangan rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan mengapa rantai terasa &#x27;melar&#x27; sebenarnya akibat akumulasi keausan mikro di ratusan pin dan bushing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa rantai terasa &#x27;melar&#x27; sebenarnya akibat akumulasi keausan mikro di ratusan pin dan bushing.</p>
  <h4>Poin bahasan</h4><p>100 mata rantai × 0,05 mm aus per sendi = pemanjangan total rantai 5,0 mm!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rantai penggerak, keausan terjadi di area tersembunyi antara permukaan luar pin dan permukaan dalam bushing akibat gerak ayun saat memasuki dan meninggalkan sproket (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan keausan satu sendi d dengan jumlah total mata rantai n untuk memprediksi pemanjangan total ΔL_rantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila batas pakai pemanjangan rantai industri adalah 2%–3% pada rantai 100 mata berpitch 12,7 mm (total panjang 1.270 mm), batas total 25 mm tercapai saat tiap sendi hanya aus 0,25 mm! Latihan: Hitung pemanjangan total rantai 80 mata jika tiap pin-bushing aus 0,10 mm.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus terapan tingkat buku ajar.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan perhitungan Archard Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira rantai memanjang akibat baja mengalami peregangan elastis permanen.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung laju aus pin terhadap bushing memakai persamaan Archard</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan volume aus dan kedalaman penipisan antara pin keras dan bushing sedikit lebih lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan volume aus dan kedalaman penipisan antara pin keras dan bushing sedikit lebih lunak.</p>
  <h4>Poin bahasan</h4><p>W = gaya tarik rantai F_t; L = panjang luncur sudut tekuk × jumlah putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat mata rantai melengkung masuk dan keluar sproket dengan sudut tekuk kecil θ = 360°/z, jarak geser per siklus sangat kecil namun terakumulasi jutaan kali sepanjang tahun (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak geser per satu putaran rantai s_1 = 2 × (d_pin/2) × (2π/z), lalu kalikan dengan total putaran rantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin Ø4 mm pada sproket z = 20 gigi berputar menekuk θ = 18° (0,314 rad): geseran per masuk+keluar = 2 × 2 mm × 0,314 = 1,26 mm per putaran penuh rantai; dalam 10⁶ putaran, L mencapai 1.260 m! Latihan: Mengapa sproket dengan jumlah gigi lebih banyak memperkecil jarak geser pin-bushing?</p>
  <h4>Batas Cakupan</h4><p>Model kinematika geser rantai disederhanakan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus jarak geser Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pin dan bushing rantai tidak bergeser karena tidak berputar 360° penuh.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh keausan gigi rantai (sproket) dan bentuk kait hiu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melihat bagaimana pemanjangan rantai mengubah letak kontak dan mempercepat pengikisan gigi sproket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana pemanjangan rantai mengubah letak kontak dan mempercepat pengikisan gigi sproket.</p>
  <h4>Poin bahasan</h4><p>Pitch rantai memanjang lebih dari pitch sproket → beban hanya dipikul 1–2 gigi atas → aus tajam melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Begitu jarak antar-pin rantai bertambah akibat aus, rol rantai naik lebih tinggi di sisi gigi sproket sehingga tekanan kontak lokal melonjak dan mengikis gigi berbentuk sirip hiu (Stachowiak dan Batchelor, 2014, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keausan bersama: bila rantai sudah lewat batas 2%–3%, ganti satu set rantai beserta kedua sproketnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang rantai baru pada sproket lama yang giginya sudah membentuk kait hiu langsung mempercepat kerusakan rantai baru dalam hitungan minggu akibat abrasi dan beban kejut! Latihan: Mengapa rantai wajib diganti satu paket dengan sproket aus?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis sistemik keausan pasangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan komponen Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti rantai baru pada gigi sproket yang sudah runcing.</p>
  </details>
  <details>
  <summary><h3>D. Peran krusial pelumasan menembus celah sempit pin-bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali mengapa oli harus cukup encer untuk menyusup masuk ke celah dalam rantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa oli harus cukup encer untuk menyusup masuk ke celah dalam rantai.</p>
  <h4>Poin bahasan</h4><p>Menyemprot sisi luar rol tidak melindungi pin dalam jika oli gagal menembus sela pelat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan paling umum rantai terbuka adalah melumasi permukaan luar rol saja sementara pasangan pin-bushing di bagian dalam tetap bekerja kering dengan nilai K melonjak 100–1.000× lipat (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pelumas rantai penembus (atau rendam oli), serta pertimbangkan rantai O-ring/X-ring yang mengunci gemuk di dalam pin-bushing.</p>
  <h4>Contoh &amp; latihan</h4><p>Rantai sepeda motor ber-O-ring mempertahankan koefisien K pelumasan baik (~10⁻⁷) di dalam sendi sehingga mampu bertahan 3–5× lebih lama dibanding rantai terbuka kotor! Latihan: Mengapa gemuk kental biasa gagal melumasi celah dalam rantai cepat?</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis efek K pada pelumasan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan peran pelumas Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan gemuk lengket di sisi luar rantai yang justru menangkap debu pasir (abrasi tiga benda).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis satu kerangka Archard untuk tiga elemen rantai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup studi kasus dengan menyatukan perhitungan pin, bushing, dan gigi dalam satu prinsip V = K·W·L/H.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup studi kasus dengan menyatukan perhitungan pin, bushing, dan gigi dalam satu prinsip V = K·W·L/H.</p>
  <h4>Poin bahasan</h4><p>Kecilkan K (pelumasan dalam), kecilkan W (tegang pas), kecilkan L (sproket besar), besarkan H (pengerasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap tuas umur panjang rantai dapat dibaca langsung dari keempat variabel persamaan Archard secara sederhana dan terukur (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan umur rantai bila dua tuas digabung (misal tambah sproket + pelumasan teratur).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti sproket 15 gigi menjadi 20 gigi sekaligus menurunkan gaya tarik rantai (pada daya sama) dan sudut tekuk pin sehingga umur aus meningkat hampir dua kali lipat! Latihan: Variabel Archard mana yang paling drastis turun ketika rantai diberi seal O-ring?</p>
  <h4>Batas Cakupan</h4><p>Penutup studi kasus utama Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan hitung satu musim kerja Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan rantai melampaui kelonggaran izin sehingga beban W pada pin melonjak.</p>
  </details>
  <details>
  <summary><h3>F. Estimasi perbandingan umur rantai terbuka vs rantai ber-O-ring</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengkuantifikasi dampak perlindungan pelumas di dalam celah pin-bushing terhadap total jam operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi dampak perlindungan pelumas di dalam celah pin-bushing terhadap total jam operasi.</p>
  <h4>Poin bahasan</h4><p>Rantai 100 mata (batas aus per sendi 0,25 mm) pada kondisi kering kotor vs tersegel oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Menjaga oli tetap berada di dalam sendi pin-bushing menurunkan nilai K secara drastis sepanjang umur rantai (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio umur pakai L_O-ring / L_terbuka = K_terbuka / K_O-ring pada beban dan ukuran sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rantai terbuka kotor memiliki K = 2×10⁻⁵ dan bertahan 400 jam, rantai O-ring berpelumas baik (K = 4×10⁻⁶) teoretis mampu mencapai 2.000 jam (5× lebih lama!) dengan beban sama! Latihan: Berapa kali lipat umur bertambah bila K turun dari 1×10⁻⁵ menjadi 1×10⁻⁶?</p>
  <h4>Batas Cakupan</h4><p>Taksiran rasio orde umur rantai.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus rantai Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira rantai O-ring hanya lebih mahal tanpa memberi penghematan umur nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Menghitung Volume Aus dari Koefisien Archard dan Jarak Geser Satu Musim Kerja</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu lengkap menghitung total volume aus, kedalaman penipisan, dan sisa umur bantalan luncur selama satu musim produksi.</p>
  <details>
  <summary><h3>A. Data soal lengkap mesin pertanian bekerja satu musim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan parameter beban, ukuran poros, putaran, jam kerja, kekerasan, dan K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter beban, ukuran poros, putaran, jam kerja, kekerasan, dan K.</p>
  <h4>Poin bahasan</h4><p>D = 30 mm, lebar b = 40 mm, W = 1.200 N, N = 120 rpm, operasi 8 jam/hari × 100 hari, H = 1,0 GPa, K = 5×10⁻⁶.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan terpadu satu musim menguji ketelitian mengonversi seluruh satuan waktu, putaran, dan ukuran ke SI sebelum dimasukkan ke persamaan Archard (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan semua data ke dalam satu kolom SI: D = 0,03 m, W = 1.200 N, t = 800 jam = 2,88×10⁶ s, H = 10⁹ Pa.</p>
  <h4>Contoh &amp; latihan</h4><p>Luas proyeksi bantalan A_p = D × b = 30 × 40 = 1.200 mm² sehingga tekanan nominal p = 1.200 / 1.200 = 1,0 MPa (aman untuk perunggu beroli!). Latihan: Hitung kecepatan keliling v poros Ø30 mm pada 120 rpm.</p>
  <h4>Batas Cakupan</h4><p>Contoh terpandu numerik lengkap.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 6.A–D secara berurutan.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka 800 jam ke rumus tanpa mengonversinya menjadi detik.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung total jarak geser L selama satu musim kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengonversi kecepatan luncur poros dan total jam operasi menjadi kilometer jarak geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kecepatan luncur poros dan total jam operasi menjadi kilometer jarak geser.</p>
  <h4>Poin bahasan</h4><p>v = π·D·N/60; L = v · t.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena jarak geser L terakumulasi jutaan putaran selama satu musim, kesalahan satu angka desimal pada D atau N akan menggeser prediksi aus secara besar (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung v = π × 0,03 × 120 / 60 = 0,1885 m/s, lalu kalikan dengan 2.880.000 detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Total jarak geser satu musim adalah L = 0,1885 × 2.880.000 = 542.867 m (≈ 542,9 km)! Latihan: Berapa km jarak geser bila putaran dinaikkan menjadi 180 rpm dengan jam kerja sama?</p>
  <h4>Batas Cakupan</h4><p>Verifikasi jarak tempuh geser.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak geser hanya sebanding keliling tanpa memperhatikan total waktu 800 jam.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung volume aus total V memakai persamaan Archard</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Substitusi K, W, L, dan H ke dalam rumus V = K·W·L/H.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Substitusi K, W, L, dan H ke dalam rumus V = K·W·L/H.</p>
  <h4>Poin bahasan</h4><p>V(m³) = (5×10⁻⁶ × 1.200 × 542.867) / 10⁹ = 3,257×10⁻⁶ m³ = 3.257 mm³ (atau pakai H = 1,0 GPa langsung dalam mm³).</p>
  <h4>Definisi &amp; notasi</h4><p>Menggunakan penyederhanaan praktis V(mm³) = K·W·L/H(GPa) mempercepat perhitungan sekaligus meminimalkan kesalahan pangkat nol (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pembilang K×W×L terlebih dahulu, lalu bagi dengan H dalam GPa untuk langsung memperoleh mm³.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembilang: 5×10⁻⁶ × 1.200 × 542.867 = 3.257,2 → dibagi H = 1,0 GPa menghasilkan V = 3.257 mm³ (≈ 3,26 cm³)! Periksa kewajaran: dengan K = 5×10⁻⁶ (pelumasan kurang baik/batas), volume aus memang cukup besar. Latihan: Hitung V bila pelumasan diperbaiki hingga K turun menjadi 5×10⁻⁷.</p>
  <h4>Batas Cakupan</h4><p>Penerapan penuh rumus Archard.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi kembali Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa apakah hasil perhitungan dalam m³ atau mm³ sehingga penipisan tampak mustahil.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah volume aus ke kedalaman penipisan radial bushing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kedalaman aus terhadap batas celah izin 0,25 mm untuk memutuskan jadwal ganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kedalaman aus terhadap batas celah izin 0,25 mm untuk memutuskan jadwal ganti.</p>
  <h4>Poin bahasan</h4><p>A_proj ≈ 1.200 mm² → d = V / A_proj (pendekatan awal seragam di sisi beban).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bantalan luncur, beban hanya menekan sisi setengah lingkaran bawah sehingga membagi volume aus terhadap luas proyeksi D×b memberi taksiran kasar kedalaman aus di sisi terbebani (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d = V / A_proj lalu bandingkan terhadap toleransi batas aus izin 0,25 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh K = 5×10⁻⁶, V = 3.257 mm³ / 1.200 mm² = 2,71 mm (jauh gagal melewati batas 0,25 mm!). Sebaliknya bila dilumasi baik (K = 5×10⁻⁷, V = 326 mm³), d = 0,27 mm (hampir pas 1 musim!) dan bila K = 1×10⁻⁷, d hanya 0,054 mm (bertahan hampir 5 musim!). Latihan: Hitung K maksimum yang diizinkan agar d ≤ 0,20 mm dalam 1 musim.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan kedalaman aus sisi terbebani.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke keputusan ganti komponen Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membagi V dengan luas penuh keliling 360° padahal sisi atas bantalan hampir tidak terbebani.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan sensitivitas dan rekomendasi desain akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan pengaruh perbaikan pelumasan vs menaikkan kekerasan bushing terhadap umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pengaruh perbaikan pelumasan vs menaikkan kekerasan bushing terhadap umur pakai.</p>
  <h4>Poin bahasan</h4><p>Opsi 1: naikkan H 1,0 → 1,5 GPa (turun 33%); Opsi 2: perbaiki pelumasan K turun 10× (turun 90%!).</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas akhir membantu insinyur memilih perbaikan paling berdampak besar per rupiah biaya (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua opsi secara kuantitatif sebelum menulis rekomendasi jadwal servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah saluran oli dan seal debu (menurunkan K 10× dari 5×10⁻⁶ ke 5×10⁻⁷) menyelamatkan bushing 15× lebih efektif dibanding sedikit menaikkan kekerasan perunggu! Latihan: Sebutkan 1 rekomendasi jadwal inspeksi untuk mesin tersebut di musim depan.</p>
  <h4>Batas Cakupan</h4><p>Penutup latihan mandiri Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan running-in Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di satu angka hasil hitung tanpa mengevaluasi apakah nilai K realistis bagi kondisi lapangan.</p>
  </details>
  <details>
  <summary><h3>F. Cek kelayakan termal p·v untuk bantalan latihan satu musim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melengkapi perhitungan volume aus Bab 14 dengan pemeriksaan faktor p·v terhadap batas bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi perhitungan volume aus Bab 14 dengan pemeriksaan faktor p·v terhadap batas bahan.</p>
  <h4>Poin bahasan</h4><p>p = 1,0 MPa, v = 0,1885 m/s → p·v = 0,189 MPa·m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah bantalan yang lolos perhitungan volume aus Archard tetap wajib lolos batas p·v agar panas gesek tidak melelehkan atau merusak film pelumasnya (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan tekanan p (MPa) dengan kecepatan keliling v (m/s) dan bandingkan terhadap batas katalog material.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai p·v = 1,0 × 0,1885 = 0,189 MPa·m/s melampaui batas nilon kering (~0,10) tetapi amat aman bagi perunggu berpelumas oli (~1,5+ MPa·m/s)! Latihan: Hitung p·v bila putaran naik menjadi 240 rpm dengan beban sama.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi ganda termal-aus pada latihan utama.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 8.A dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cek panas p·v setelah selesai menghitung kedalaman aus d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Running-In sebagai Keausan Terkendali yang Menguntungkan di Awal Pakai</h2></summary>
<p><strong>Catatan:</strong> Memahami mengapa laju keausan tinggi singkat pada jam pertama mesin baru justru menghaluskan permukaan dan menurunkan aus jangka panjang.</p>
  <details>
  <summary><h3>A. Perubahan profil kekasaran permukaan selama fase awal (running-in)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan pemangkasan puncak asperity tertinggi sehingga luas kontak nyata melebar rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pemangkasan puncak asperity tertinggi sehingga luas kontak nyata melebar rata.</p>
  <h4>Poin bahasan</h4><p>Awal pakai: puncak tajam cepat aus → luas dukung membesar → tekanan lokal turun drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada awal operasi mesin baru, permukaan hasil pemesinan memiliki puncak asperity tajam yang sengaja mengalami keausan ringan terkendali (running-in) agar berubah menjadi dataran rata yang cocok satu sama lain (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati grafik laju aus terhadap waktu (kurva bak mandi): tinggi di awal (running-in) → datar amat rendah (steady-state) → naik tajam di akhir (wear-out).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin baru yang melewati proses running-in dengan benar dapat memperbesar rasio luas kontak dukung awal dari ~10% menjadi lebih dari 60%, memangkas tekanan puncak lokal tajam! Latihan: Mengapa kurva laju aus memiliki bentuk datar panjang setelah fase running-in selesai?</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar tribologi awal pakai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke kekasaran Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua partikel logam halus yang muncul pada ganti oli pertama pasti berarti cacat pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa jadwal ganti oli perdana selalu jauh lebih singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami perlunya membuang serpih halus hasil running-in sebelum merusak komponen lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perlunya membuang serpih halus hasil running-in sebelum merusak komponen lain.</p>
  <h4>Poin bahasan</h4><p>Oli perdana dibuang cepat (misal 50–100 jam atau 1.000 km pertama) untuk mengeluarkan partikel awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Serpih logam halus hasil penyesuaian permukaan awal bila dibiarkan bersirkulasi lama akan bertindak sebagai partikel abrasif tiga benda yang memicu goresan permanen (Mang dan Dresel, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti jadwal buang oli perdana pabrikan beserta penggantian elemen filter olinya sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kotak roda gigi baru, analisis oli pada 100 jam pertama lazim menunjukkan kadar Fe sedikit lebih tinggi dibanding periode kedua (jam 100–1.000) yang kemudian mendatar rendah! Latihan: Apa risiko bila filter oli tidak ikut diganti saat oli perdana dikuras?</p>
  <h4>Batas Cakupan</h4><p>Praktik pemeliharaan awal mesin.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan garis dasar baru Buku 78 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka ppm logam oli perdana terhadap batas mesin yang sudah stabil lama.</p>
  </details>
  <details>
  <summary><h3>C. Aturan beban dan kecepatan aman selama masa running-in</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga agar proses penghalusan puncak asperity tidak berubah menjadi scuffing parah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar proses penghalusan puncak asperity tidak berubah menjadi scuffing parah.</p>
  <h4>Poin bahasan</h4><p>Gunakan beban bertahap (misal 50% → 75% → 100%) dan hindari putaran puncak panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Memaksakan beban maksimum ketika puncak asperity masih tajam dan luas kontak nyata masih kecil berisiko tinggi menembus film pelumas sehingga running-in gagal menjadi scuffing (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tahapan pemanasan beban bertahap dan pantau suhu oli agar tidak melampaui batas normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi industri besar kerap diuji jalan tanpa beban 4 jam, beban 50% selama 8 jam, dan beban 75% sebelum masuk operasi 100% penuh! Latihan: Mengapa suhu rumah bantalan baru sedikit lebih hangat selama 2 jam pertama operasi?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengoperasian awal dasar.</p>
  <h4>Keterkaitan</h4><p>Mencegah scuffing Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengoperasikan mesin baru pada beban 120% sejak menit pertama.</p>
  </details>
  <details>
  <summary><h3>D. Running-in pada pasangan komponen setelah penggantian suku cadang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengingat bahwa setiap kali satu komponen baru dipasang (bushing/ring piston), fase running-in terulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat bahwa setiap kali satu komponen baru dipasang (bushing/ring piston), fase running-in terulang.</p>
  <h4>Poin bahasan</h4><p>Bila satu bagian diganti baru, permukaan barunya kembali butuh penyesuaian awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah perbaikan besar atau penggantian cincin piston dan bantalan, kurva laju aus kembali melewati lonjakan awal pendek sehingga perlu dibedakan dari gejala kegagalan berulang (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buka siklus pencatatan tren baru pada buku riwayat perawatan setiap kali suku cadang utama diganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin diesel yang baru turun mesin (overhaul) kembali memperlihatkan kenaikan Fe sementara di 100 jam pertama sebelum turun stabil di 300 jam berikutnya. Latihan: Sebutkan 1 bahaya bila langsung memvonis overhaul gagal dari 1 sampel oli awal.</p>
  <h4>Batas Cakupan</h4><p>Jembatan langsung ke garis dasar baru Buku 78.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan Buku 78 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampur data sampel sebelum dan sesudah overhaul menjadi satu grafik tren tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan beda running-in normal vs keausan awal rusak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan cara membedakan penyesuaian sehat dari kerusakan dini sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara membedakan penyesuaian sehat dari kerusakan dini sejak awal.</p>
  <h4>Poin bahasan</h4><p>Running-in sehat: laju aus melandai &amp; suhu turun; Rusak dini: laju aus terus naik &amp; suara makin kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci pembeda terpenting adalah arah perubahan laju aus: running-in selalu melambat menuju nol mendekati tunak, sedangkan kegagalan dini selalu berakselerasi (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua titik sampel berurutan: apakah laju kenaikan (ppm/jam) mengecil atau justru membesar?</p>
  <h4>Contoh &amp; latihan</h4><p>Bila suhu bantalan baru turun dari 65 °C di jam ke-1 menjadi 52 °C stabil di jam ke-8, running-in sukses; bila terus naik ke 85 °C, hentikan segera untuk cek kelonggaran dan pelumas! Latihan: Tanda suhu mana yang wajib memicu penghentian mesin baru?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab running-in.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan batas Archard Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua gejala hangat sedikit di awal operasi pasti kegagalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Batas Persamaan Archard untuk Keausan Lelah dan Korosi yang Dominan</h2></summary>
<p><strong>Catatan:</strong> Memahami secara jujur kapan rumus linier V = K·W·L/H masih berlaku dan kapan ia gagal total memprediksi umur komponen.</p>
  <details>
  <summary><h3>A. Mengapa keausan lelah (pitting/spalling) melanggar hukum linier Archard</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan periode inkubasi panjang tanpa kehilangan volume lalu lonjakan tiba-tiba saat kepingan lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan periode inkubasi panjang tanpa kehilangan volume lalu lonjakan tiba-tiba saat kepingan lepas.</p>
  <h4>Poin bahasan</h4><p>Archard: V naik linier dari L = 0; Lelah: V ≈ 0 selama jutaan siklus lalu melompat drastis!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kontak menggelinding yang didominasi kelelahan Hertz, keausan tidak terjadi secara bertahap sejak putaran pertama melainkan mengikuti hukum probabilitas umur lelah L10 setelah periode inkubasi (Hutchings dan Shipway, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model umur lelah (misal L10 berbasis rasio C/P) untuk bantalan bola/rol dan gigi pitting, bukan V = K·W·L/H.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan bola yang sudah berputar 50 juta kali mungkin kehilangan volume hampir nol mg, namun pada putaran ke-52 juta satu kawah spalling langsung muncul dan merusak bantalan! Latihan: Mengapa persamaan Archard tidak cocok untuk menghitung umur bantalan bola bersih?</p>
  <h4>Batas Cakupan</h4><p>Batas domain teoretis Archard.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 3.C–D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan nilai K Archard untuk memprediksi kapan bantalan rol akan mengalami spalling.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa keausan korosif dan oksidatif berat tidak proporsional terhadap L saja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyadari peran waktu tinggal kimia (t) di samping jarak geser (L).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari peran waktu tinggal kimia (t) di samping jarak geser (L).</p>
  <h4>Poin bahasan</h4><p>Korosi bergantung pada waktu paparan t, pH, suhu, dan konsentrasi oksigen/kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua mesin yang menempuh jarak geser L identik dapat mengalami keausan korosif berbeda jauh jika salah satunya bekerja lambat selama berbulan-bulan di lingkungan asam basah (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah komponen berada dalam lingkungan agresif (asam, air laut, uap panas); bila ya, perlakukan Archard hanya sebagai batas bawah konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa air asin yang berputar lambat 1 tahun penuh akan menipis jauh lebih parah daripada poros identik yang menempuh jarak L sama dalam 2 hari di udara kering! Latihan: Variabel apa yang hilang dari V = K·W·L/H untuk menjelaskan reaksi kimia?</p>
  <h4>Batas Cakupan</h4><p>Batas kimia lingkungan pada model mekanis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu paparan lingkungan saat memperkirakan umur komponen korosif.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh ketidaklinieran suhu dan transisi rezim di beban tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menunjukkan bahwa K sendiri bukan konstanta mutlak begitu beban W memicu panas berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa K sendiri bukan konstanta mutlak begitu beban W memicu panas berlebih.</p>
  <h4>Poin bahasan</h4><p>Ketika beban melampaui batas transisi p·v, K dapat melompat 100×–1.000× lipat!</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Archard mengasumsikan nilai K tetap konstan sepanjang rentang beban; begitu kenaikan beban mengubah rezim dari oksidatif ringan ke scuffing atau pelelehan, rumus linier langsung runtuh (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pastikan titik operasi masih berada di dalam wilayah rezim yang sama dengan saat nilai K diukur (cek peta Bab 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K = 10⁻⁶ diukur pada beban 50 N, memakainya untuk beban 500 N yang memicu suhu kilat di atas batas oli akan menaksir volume aus ratusan kali lebih kecil dari kenyataan! Latihan: Mengapa pengujian skala kecil kadang gagal memprediksi keausan mesin ukuran penuh?</p>
  <h4>Batas Cakupan</h4><p>Batas konstanta empiris K.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ke peta mekanisme Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien K adalah konstanta fisika universal seperti gravitasi g = 9,81.</p>
  </details>
  <details>
  <summary><h3>D. Daftar cepat: kapan pakai Archard vs model lain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyediakan kunci keputusan model prediksi umur yang tepat sesuai mekanisme dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci keputusan model prediksi umur yang tepat sesuai mekanisme dominan.</p>
  <h4>Poin bahasan</h4><p>Adesif/abrasif stabil → Archard; Pitting/spalling → umur lelah L10; Korosif → uji lapangan kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Memilih alat analisis yang sesuai mekanisme dominan menyelamatkan tim dari keyakinan palsu akibat rumus yang dipakai di luar domainnya (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mekanisme dominan (Bab 5.E) terlebih dahulu sebelum memilih rumus hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bushing perunggu kering lambat → Archard tepat; untuk bantalan bola mesin cuci → rumus L10 tepat; untuk katup pompa asam → uji korosi material tepat! Latihan: Model mana yang tepat untuk menghitung keausan bantalan rem sepeda motor?</p>
  <h4>Batas Cakupan</h4><p>Peta pemilihan model analitis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis serpih aus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai persamaan Archard untuk seluruh jenis kegagalan permukaan tanpa kecuali.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan nilai sejati Archard sebagai penuntun arah perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghargai kegunaan besar Archard meski bukan peramal eksak hingga tiga desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghargai kegunaan besar Archard meski bukan peramal eksak hingga tiga desimal.</p>
  <h4>Poin bahasan</h4><p>Archard unggul untuk perbandingan orde besar (A vs B) dan arah desain (naikkan H, turunkan W).</p>
  <h4>Definisi &amp; notasi</h4><p>Meski prediksi absolutnya selalu mengandung ketidakpastian orde faktor 2–3, persamaan Archard tetap sangat tajam untuk membandingkan opsi material, kekerasan, dan pelumasan di tahap desain (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Archard sebagai alat perbandingan relatif (&#x27;opsi B sekitar 4× lebih awet daripada A&#x27;) bukan janji tanggal rusak presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hitungan menunjukkan pasangan baru memangkas aus dari 2 mm menjadi 0,05 mm per musim, selisih 40 kali lipat tersebut amat kokoh meski angka K memiliki ketidakpastian faktor 2! Latihan: Mengapa insinyur tetap menyertakan faktor keamanan pada prediksi umur aus?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab batas persamaan Archard.</p>
  <h4>Keterkaitan</h4><p>Menuju informasi serpih aus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai prediksi Archard hingga satuan hari tepat seperti jam dinding.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Serpih Aus (Wear Debris) sebagai Pembawa Informasi Mekanisme yang Terjadi</h2></summary>
<p><strong>Catatan:</strong> Membaca ukuran, bentuk, dan warna serpih logam yang tertangkap di filter atau magnet untuk mengungkap apa yang sedang terjadi di dalam mesin.</p>
  <details>
  <summary><h3>A. Morfologi serpih sebagai &#x27;sidik jari&#x27; mekanisme aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengaitkan lima bentuk serpih khas langsung ke mekanisme penyebabnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan lima bentuk serpih khas langsung ke mekanisme penyebabnya.</p>
  <h4>Poin bahasan</h4><p>Serpih spiral/keriting → abrasif; pipih tipis → delaminasi; bongkah tebal → spalling/scuffing; bulat kecil → lelah gelinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk geometris serpih aus membawa catatan langsung mengenai bagaimana ia dilepaskan dari permukaan komponen tanpa harus membuka mesin (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cuci serpih dari sumbat magnet memakai pelarut bersih lalu amati siluet dan ketebalannya di bawah pembesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan serpih berbentuk keriting tipis mirip tatal bubut mikro di dalam filter oli langsung membuktikan adanya partikel pasir keras yang sedang memahat (cutting) logam mesin! Latihan: Mekanisme apa yang paling mungkin menghasilkan kepingan pipih lebar seperti sisik ikan?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan morfologi dasar (ferrography rinci di luar cakupan seri).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis tekstur Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Membuang residu sumbat magnet begitu saja tanpa mengamati bentuk serpihnya.</p>
  </details>
  <details>
  <summary><h3>B. Rentang ukuran serpih sebagai penanda keparahan keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan serbuk halus normal (kurang dari 10 μm) dari serpih bahaya besar (lebih dari 50–100 μm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan serbuk halus normal (kurang dari 10 μm) dari serpih bahaya besar (lebih dari 50–100 μm).</p>
  <h4>Poin bahasan</h4><p>Normal/running-in: kurang dari 5–10 μm; Aus sedang: 15–50 μm; Kegagalan aktif: lebih dari 100 μm (tampak mata telanjang).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran serpih aus cenderung naik tajam seiring memburuknya tingkat keparahan kerusakan sehingga munculnya partikel yang tampak oleh mata telanjang selalu merupakan sinyal waspada tinggi (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Raba dengan ujung jari di atas kain putih bersih atau amati kilau logam besar saat oli mengalir keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kepingan logam sepanjang 1–2 mm sudah menempel di jaring saringan hisap pompa, mesin sudah melampaui tahap aus normal dan wajib segera diinspeksi! Latihan: Mengapa serpih berukuran lebih dari 100 μm tidak terlihat jelas pada uji spektrometri AES rutin?</p>
  <h4>Batas Cakupan</h4><p>Panduan praktis ukuran serpih.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Buku 78 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan partikel mengilap kasar di dasar ember oli bekas karena merasa filter oli akan menangkap semuanya.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan serpih logam komponen vs serpih non-logam (debu, cat, seal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghindari salah tuduh ketika serpih ternyata berasal dari serpihan seal karet atau pasir luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari salah tuduh ketika serpih ternyata berasal dari serpihan seal karet atau pasir luar.</p>
  <h4>Poin bahasan</h4><p>Uji magnet sederhana: tertarik magnet → baja/besi; tidak tertarik → aluminium, perunggu, plastik, atau pasir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan cepat memakai magnet dan pembesar membedakan kerusakan gigi baja (magnetik) dari aus bushing perunggu atau masuknya kotoran luar non-magnetik (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan magnet kecil berbungkus plastik bersih untuk memisahkan fraksi besi dari endapan lain di filter.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan banyak butir bening berkilau yang tidak tertarik magnet di filter menunjukkan masuknya pasir silika dari udara luar — segera periksa seal pernapasan tangki! Latihan: Bila ditemukan serpih kuning mengilap non-magnetik di oli gearbox, komponen apa kemungkinan asalnya?</p>
  <h4>Batas Cakupan</h4><p>Uji pemilahan cepat bengkel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke unsur logam Buku 78 Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua serbuk kasar di filter berasal dari gigi roda gigi baja.</p>
  </details>
  <details>
  <summary><h3>D. Mengumpulkan serpih saat servis tanpa mengontaminasi sampel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Prosedur sederhana menangkap serpih dari sumbat magnet dan filter lipatan untuk dokumentasi tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Prosedur sederhana menangkap serpih dari sumbat magnet dan filter lipatan untuk dokumentasi tren.</p>
  <h4>Poin bahasan</h4><p>Foto magnet sebelum dilap; potong kertas filter dan periksa di antara lipatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyimpan foto magnet dari setiap periode ganti oli memungkinkan perbandingan visual langsung apakah jumlah dan ukuran serpih membesar dari servis ke servis (Mang dan Dresel, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan penggaris atau koin kecil di samping foto magnet sebagai pembanding skala ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua foto berurutan menunjukkan endapan magnet beralih dari debu hitam halus (&#x27;bulu beludru&#x27;) di servis 1 menjadi serpih tajam berkilau di servis 2 — tanda tegas spalling mulai terjadi! Latihan: Mengapa penting membersihkan sumbat magnet hingga tuntas setiap kali dipasang kembali?</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan dokumentasi perawatan praktis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis tren Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Memotret magnet tanpa pembersihan lama sehingga serpih servis kemarin terhitung ulang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan cepat peta serpih → mekanisme → tindakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup bab serpih aus dengan alur tindakan lapangan yang tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup bab serpih aus dengan alur tindakan lapangan yang tegas.</p>
  <h4>Poin bahasan</h4><p>Tatal keriting → perbaiki filter/seal; serpih pipih/bongkah → jadwalkan bongkar periksa pitting.</p>
  <h4>Definisi &amp; notasi</h4><p>Membaca serpih aus secara konsisten memberi mata tambahan di dalam ruang mesin tertutup sehingga keputusan berhenti darurat dapat diambil tepat waktu (Stachowiak dan Batchelor, 2014, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan 3 tingkat respons: bersih (lanjut operasi), debu halus meningkat (pantau dekat &amp; cek oli), bongkah tampak mata (stop &amp; inspeksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan tiga keping spalling 1,5 mm pada sumbat magnet pompa produksi memicu penggantian bantalan terjadwal akhir pekan — menghindari kerusakan poros total di hari kerja! Latihan: Apa respons tepat saat melihat debu besi sangat halus tipis merata setelah 100 jam pertama mesin baru?</p>
  <h4>Batas Cakupan</h4><p>Penutup bab informasi serpih aus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan akhir batas normal vs dini Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menunda inspeksi mesin meski sumbat magnet sudah dipenuhi potongan logam tampak mata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kapan Keausan Dianggap Normal dan Kapan Menjadi Gejala Kegagalan Dini</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir Buku 77: menetapkan batas objektif antara keausan yang sudah diperhitungkan dalam desain dan keausan abnormal yang menuntut tindakan segera.</p>
  <details>
  <summary><h3>A. Definisi keausan normal (expected wear) dalam umur desain produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memahami bahwa hampir tidak ada komponen bergesek yang nol aus; normal berarti sesuai rencana umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa hampir tidak ada komponen bergesek yang nol aus; normal berarti sesuai rencana umur.</p>
  <h4>Poin bahasan</h4><p>Normal = laju aus stabil rendah, masih di dalam toleransi, dan mencapai target jam pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Keausan dianggap normal apabila laju penipisannya melandai stabil pasca running-in, tidak mempercepat kenaikan suhu atau getaran, dan konsisten dengan umur desain yang dijadwalkan (Hutchings dan Shipway, 2017, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju penipisan aktual (mm/1.000 jam) terhadap anggaran batas aus desain (d_izin / L_target).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bushing dirancang bertahan 10.000 jam dengan batas aus 0,50 mm (0,05 mm/1.000 jam), penipisan 0,04 mm pada 1.000 jam pertama termasuk normal sehat! Latihan: Kapan angka 0,04 mm/1.000 jam justru dianggap tidak normal?</p>
  <h4>Batas Cakupan</h4><p>Penetapan ambang kinerja normal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke latihan umur pakai Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan seluruh komponen bergerak memiliki keausan nol mutlak sepanjang umur pakai.</p>
  </details>
  <details>
  <summary><h3>B. Lima tanda tegas keausan sudah berubah menjadi kegagalan dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali sinyal bahaya yang wajib memicu investigasi akar masalah sebelum terjadi patah total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali sinyal bahaya yang wajib memicu investigasi akar masalah sebelum terjadi patah total.</p>
  <h4>Poin bahasan</h4><p>Laju aus menanjak cepat, serpih lebih dari 100 μm, lonjakan suhu/getaran, pitting/scuffing aktif, gagal sebelum 50% umur.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari aus normal yang dapat diprediksi, kegagalan dini selalu menandakan adanya satu variabel di luar batas desain—seperti kontaminasi, ketidaklurusan, beban lebih, atau salah pelumas (Bhushan, 2013, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kelima sinyal sekaligus saat setiap jadwal inspeksi berkala atau rapat tinjauan kerusakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa yang bushing-nya dirancang tahan 2 tahun namun habis hanya dalam 3 bulan (12,5% umur rencana!) dengan suhu naik 20 °C jelas mengalami kegagalan dini akibat salah pasang atau kekurangan pelumas! Latihan: Sebutkan 2 tanda peringatan dini yang muncul tanpa perlu membongkar mesin.</p>
  <h4>Batas Cakupan</h4><p>Daftar indikator operasional lapangan.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemantauan tren Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Menerima komponen cepat aus sebagai &#x27;takdir mesin tua&#x27; dan menggantinya berulang kali tanpa mencari penyebab.</p>
  </details>
  <details>
  <summary><h3>C. Pentingnya menetapkan batas buang (condemnation limit) tertulis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memberikan angka milimeter atau toleransi celah tegas agar teknisi tahu kapan part wajib diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan angka milimeter atau toleransi celah tegas agar teknisi tahu kapan part wajib diganti.</p>
  <h4>Poin bahasan</h4><p>Contoh: ganti rantai bila mulur lebih dari 3%; ganti bushing bila celah lebih dari 0,30 mm; ganti rem bila tebal kurang dari 2 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas buang tertulis menghilangkan perdebatan subjektif di bengkel dan memastikan komponen diganti sebelum merusak komponen pasangan yang jauh lebih mahal (Stachowiak dan Batchelor, 2014, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan angka batas buang di manual perawatan setiap komponen aus kritis berdasarkan hasil hitung Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Menetapkan batas tebal kampas rem minimum 2,0 mm memastikan pelat besi kampas tidak pernah menyentuh cakram sehingga cakram mahal tetap awet bertahun-tahun! Latihan: Mengapa batas buang tidak boleh ditetapkan terlalu mepet 0,1 mm sebelum patah total?</p>
  <h4>Batas Cakupan</h4><p>Pedoman standar batas pakai perawatan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis keputusan Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan teknisi menaksir &#x27;masih lumayan tebal&#x27; hanya dengan pandangan mata.</p>
  </details>
  <details>
  <summary><h3>D. Menindaklanjuti kegagalan dini kembali ke perbaikan desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menutup siklus rekayasa dengan menerjemahkan bukti lapangan ke revisi material, pelumas, atau bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup siklus rekayasa dengan menerjemahkan bukti lapangan ke revisi material, pelumas, atau bentuk.</p>
  <h4>Poin bahasan</h4><p>Temuan aus dini → identifikasi mekanisme (Bab 1–5) → cek faktor (Bab 8) → revisi pencegahan (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan dini di lapangan merupakan sumber data paling berharga untuk menyempurnakan pemilihan material, toleransi, maupun perlindungan pelumasan pada generasi mesin berikutnya (Hutchings dan Shipway, 2017, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat penyebab terverifikasi dalam buku log keausan produk agar tidak terulang di varian baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah dua mesin mengalami pitting dini di sisi kanan gigi, pemeriksaan ulang menunjukkan poros sedikit lentur — menambah ketebalan poros dan crowning gigi langsung menuntaskan masalah selamanya! Latihan: Sebutkan 1 perbedaan antara &#x27;perbaikan sementara&#x27; dan &#x27;perbaikan akar masalah&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Siklus umpan balik rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan ke Buku 78 dan Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Hanya memesan suku cadang pengganti yang identik terus-menerus tanpa merevisi penyebab dasarnya.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis akhir Buku 77 dan jembatan menuju Buku 78</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkum seluruh kerangka keausan mekanis dan membuka pintu langsung ke pemantauan minyak bekas Buku 78.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh kerangka keausan mekanis dan membuka pintu langsung ke pemantauan minyak bekas Buku 78.</p>
  <h4>Poin bahasan</h4><p>5 Mekanisme → Archard &amp; k → Peta Aus → Pencegahan → Serpih Aus → Buku 78 (Analisis Minyak).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menguasai lima mekanisme keausan, persamaan Archard, pencegahan, serta pembacaan serpih aus di Buku 77, pembaca telah siap penuh mendeteksi seluruh gejala tersebut secara dini melalui analisis minyak bekas pada Buku 78 (Mang dan Dresel, 2017, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cek penutup 3 langkah: (1) pastikan mekanisme dominan teridentifikasi; (2) verifikasi batas buang komponen; (3) lanjutkan pemantauan rutin tren logam aus di Buku 78.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi rantai maupun bushing pertanian satu musim, kita dapat memprediksi laju aus memakai Archard sekaligus menangkap peringatan dini lonjakan Fe/Cu di laboratorium minyak Buku 78! Latihan: Sebutkan 1 keuntungan terbesar menggabungkan ilmu Buku 77 dan Buku 78 di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Blueprint Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 77 langsung ke Buku 78 (Analisis Minyak dan Tren Logam Aus).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke pemantauan minyak Buku 78 tanpa memahami mekanisme fisik yang melahirkan logam aus tersebut.</p>
  </details>
</details>
