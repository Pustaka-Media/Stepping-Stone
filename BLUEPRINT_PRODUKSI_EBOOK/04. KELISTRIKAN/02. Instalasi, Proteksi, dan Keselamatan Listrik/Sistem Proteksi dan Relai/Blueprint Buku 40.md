<h1>Rele Arus Lebih (OCR): Karakteristik Inverse dan Extremely Inverse</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Karakteristik IEC 60255: Standard Inverse (SI); Very Inverse (VI); Extremely Inverse (EI); definite time; setting pickup dan dial. TIDAK membahas differential relay (dibahas di Buku 41, rumpun Sistem Proteksi dan Relai). Selain itu, tidak membahas rele jarak (Buku 42), rele Buchholz (Buku 43), Restricted Earth Fault / REF (Buku 44), studi koordinasi TCC/ETAP/SKM menyeluruh (Buku 45), maupun arsitektur internal numerical relay dan protokol IEC 61850 (Buku 46).</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
  <li>IEC 60255-151:2009 — <em>Measuring relays and protection equipment — Part 151: Functional requirements for over/under current protection</em> (Clause 4.4.1.3 Eq. 1, Annex A Table A.1).</li>
  <li>IEC 60255-1:2022 — <em>Measuring relays and protection equipment — Part 1: Common requirements</em>.</li>
  <li>IEEE Std C37.112-2018 — <em>IEEE Standard for Inverse-Time Characteristics Equations for Overcurrent Relays</em>.</li>
  <li>ANSI/IEEE Std C37.2-2022 — <em>IEEE Standard for Electrical Power System Device Function Numbers, Acronyms, and Contact Designations</em>.</li>
  <li>IEC 61869-2:2012 — <em>Instrument transformers — Part 2: Additional requirements for current transformers</em> (kelas proteksi 5P/10P dan ALF).</li>
  <li>IEC 60909-0:2016 — <em>Short-circuit currents in three-phase a.c. systems — Part 0: Calculation of currents</em>.</li>
  <li>IEC 60076-5:2006 — <em>Power transformers — Part 5: Ability to withstand short circuit</em>.</li>
  <li>IEC 60287-1-1:2023 — <em>Electric cables — Calculation of the current rating</em> (acuan dasar KHA).</li>
  <li>IEEE Std C57.109-2018 — <em>IEEE Guide for Liquid-Immersed Transformers Through-Fault-Current Duration</em>.</li>
  <li>IEC 60871-1:2014 — <em>Shunt capacitors for a.c. power systems having a rated voltage above 1 000 V</em>.</li>
  <li>IEC 61850-7-4 — <em>Communication networks and systems for power utility automation — Part 7-4: Basic communication structure — Compatible logical node classes and data object classes</em> (kelas PTOC/PIOC/RDIR/PVOC).</li>
  <li>IEC 60364-4-43 — <em>Low-voltage electrical installations — Part 4-43: Protection for safety — Protection against overcurrent</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Rele Arus Lebih (OCR) dalam Arsitektur Proteksi Tenaga Listrik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memosisikan OCR sebagai tulang punggung proteksi non-unit arus berlebih, menguraikan rantai perangkat keras eksternal, lima kriteria mutu proteksi, peran utama serta cadangan, dan batas tegas buku ini terhadap rumpun proteksi lain.</p>

  <details>
  <summary><h3>A. Peran proteksi arus lebih terhadap gangguan hubung singkat dan beban lebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan alasan fisik pemasangan rele arus lebih (OCR) pada jaringan tenaga untuk memutus arus gangguan sebelum merusak isolasi maupun konduktor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan lonjakan arus beban lebih termal terhadap lonjakan arus hubung singkat tiga fasa dan fasa-ke-tanah.</li>
    <li>Dampak kuadrat arus terhadap pemanasan kabel serta gaya elektrodinamik pada rel daya (busbar).</li>
    <li>Konsep pemutusan cepat agar hanya segmen terganggu yang terisolasi dari sumber utama.</li>
    <li>Acuan fungsi proteksi sesuai IEC 60255-151:2009 dan prinsip zona proteksi Sistem Tenaga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus gangguan I_f merupakan arus berlebih akibat kegagalan isolasi, sedangkan arus beban lebih I_L melampaui arus nominal konduktor I_n tanpa kehilangan jalur normal; energi termal sebanding dengan integral I²·t (A²·s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria bahaya termal konduktor menggunakan batas ketahanan adiabatik I²·t ≤ k²·S² sehingga waktu kerja rele harus lebih singkat dari waktu batas kerusakan isolasi.</p>
  <ul>
    <li>Tetapkan arus nominal beban I_n dan arus hubung singkat minimum serta maksimum pada titik proteksi.</li>
    <li>Hitung batas energi termal izin konduktor berdasarkan luas penampang S dan konstanta bahan k.</li>
    <li>Bandingkan durasi pemutusan gabungan rele ditambah waktu buka pemutus tenaga (PMT) terhadap kurva termal tersebut.</li>
    <li>Pastikan arus beban normal tetap jauh di bawah ambang mulai kerja (pickup) rele.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyalur 20 kV dengan kabel tembaga XLPE 150 mm² (k = 143 A·√s/mm²) menahan gangguan 10 kA maksimum sekitar (143 × 150 / 10000)² = 4,60 s; OCR dengan waktu total pemutusan 0,45 s jauh aman dari batas termal.</p>
  <ul>
    <li>Hitung batas waktu adiabatik bila penampang kabel turun menjadi 95 mm² pada arus gangguan 8 kA.</li>
    <li>Jelaskan mengapa gaya mekanik antar-konduktor justru ditentukan oleh puncak sesaat I_p alih-alih I_rms.</li>
    <li>Tentukan kondisi ketika arus beban lebih 1,15 I_n tidak boleh memicu pemutusan seketika.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menempatkan fungsi OCR sebagai pelindung termal dan mekanik dasar; analisis stabilitas sudut rotor dan diferensial unit dibahas terpisah pada Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan bagi seluruh pembahasan kode fungsi pada Bab 2.A serta penentuan batas termal kurva pada Bab 12.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4; IEC 60255-1:2022.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua arus di atas arus nominal selalu berupa hubung singkat sehingga memasang waktu tunda nol detik yang memicu trip palsu.</p>

  </details>

  <details>
  <summary><h3>B. Rantai kerja proteksi: CT, rele OCR, sumber DC, kumparan trip, dan PMT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan fisik aliran sinyal sejak arus gangguan muncul di saluran hingga kontak pemutus tenaga terbuka penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi transformator arus (CT) menurunkan arus primer ratusan hingga ribuan ampere ke nilai sekunder standar 1 A atau 5 A.</li>
    <li>Peran sumber tegangan searah (baterai gardu) menjamin keandalan kumparan trip saat tegangan AC sistem kolaps.</li>
    <li>Alokasi total waktu pembersihan gangguan (fault clearing time): waktu rele, waktu kontak bantu, dan waktu busur PMT.</li>
    <li>Skema sambungan tipikal satu fasa dan tiga fasa menuju rangkaian pemutusan pemutus tenaga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu pembersihan gangguan t_clear = t_relay + t_cb + t_arc (s), dengan t_relay waktu operasi OCR, t_cb waktu mekanik pemutus tenaga, dan t_arc durasi pemadaman busur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap elemen dalam rantai proteksi terhubung seri secara fungsional; kegagalan satu mata rantai meniadakan pemutusan utama dan memaksa proteksi cadangan bekerja.</p>
  <ul>
    <li>Gambar diagram satu garis dari rel daya, CT, terminal masukan OCR, kontak trip, hingga kumparan pemutus PMT.</li>
    <li>Catat waktu buka mekanik PMT dari lembar uji pabrik (lazimnya 40–80 ms pada tegangan menengah).</li>
    <li>Periksa kapasitas jatuh tegangan kabel kontrol DC agar tegangan di kumparan trip tetap di atas 80% nominal.</li>
    <li>Jumlahkan t_relay dan t_cb guna memverifikasi pemenuhan batas t_clear gardu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>OCR bekerja pada 0,30 s, relai trip bantu 0,01 s, dan PMT memadamkan busur pada 0,06 s sehingga t_clear = 0,37 s.</p>
  <ul>
    <li>Hitung waktu maksimum yang tersisa untuk t_relay jika standar gardu menuntut t_clear tidak melebihi 0,50 s dan PMT butuh 70 ms.</li>
    <li>Uraikan akibat jika sumber DC proteksi terhubung melalui MCB bersama penerangan ruang kontrol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas rantai fungsional eksternal OCR saja; sirkuit optoisolator dan konversi analog-ke-digital internal rele diuraikan di Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan konversi rasio CT di Bab 3.A dan verifikasi pengujian trip di Bab 19.B. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4; IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>C. Lima kriteria kinerja proteksi: sensitivitas, selektivitas, kecepatan, keandalan, dan ekonomi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan lima sifat mutu sistem proteksi agar pembaca memahami kompromi rekayasa ketika memilih karakteristik kurva OCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti keandalan ganda: dependability (pasti bekerja saat gangguan) versus security (tidak salah kerja saat normal).</li>
    <li>Pertukaran antara kecepatan pemutusan gangguan dekat sumber dan kejelasan selektivitas bertingkat.</li>
    <li>Sensitivitas deteksi gangguan impedansi tinggi di ujung saluran terpanjang.</li>
    <li>Keseimbangan biaya proteksi terhadap nilai aset yang dilindungi pada jaringan tegangan menengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin selektivitas Δt (s) adalah selisih waktu kerja minimum antara proteksi hulu dan hilir pada arus gangguan yang sama; sensitivitas K_s = I_f,min / I_pickup (tanpa satuan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan jenis kurva OCR selalu mencari kompromi antara meminimalkan Δt di daerah hulu dan menjaga K_s ≥ 1,2–1,5 untuk gangguan ujung saluran.</p>
  <ul>
    <li>Evaluasi rasio K_s terhadap arus gangguan minimum di titik terjauh zona lindung.</li>
    <li>Tetapkan apakah aset menuntut keamanan tinggi (hindari trip palsu) atau kecepatan mutlak (cegah kerusakan berat).</li>
    <li>Periksa kesesuaian waktu kerja berjenjang terhadap batas kerusakan peralatan utama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penyulang ujung dengan I_f,min = 420 A dan pickup OCR 300 A, nilai K_s = 420 / 300 = 1,40 sehingga masih sensitif mendeteksi gangguan minimum.</p>
  <ul>
    <li>Sebutkan skenario saat kenaikan security justru berisiko menurunkan dependability pada rele arus lebih.</li>
    <li>Hitung arus gangguan minimum yang diperlukan agar K_s mencapai 1,5 jika pickup disetel 240 A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas studi selektivitas TCC multi-level menggunakan perangkat lunak seperti ETAP atau SKM yang menjadi topik Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi trade-off antara definite time (Bab 4.B) dan inverse time (Bab 5.A). <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4; IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>D. Proteksi utama dan proteksi cadangan berbasis OCR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tugas OCR sebagai pengaman primer pada penyulang distribusi dibandingkan perannya sebagai cadangan jauh bagi proteksi unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran primer OCR pada jaringan radial tegangan menengah dan instalasi industri.</li>
    <li>Peran cadangan lokal (local backup) dan cadangan jarak jauh (remote backup) pada gardu induk.</li>
    <li>Konsep tumpang tindih zona proteksi tanpa menyisakan daerah buta (blind spot).</li>
    <li>Keterbatasan proteksi cadangan akibat efek arus cabang masuk (infeed) pada bus antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor arus cabang masuk (infeed factor) didefinisikan sebagai perbandingan arus gangguan yang melewati rele cadangan terhadap arus gangguan total pada titik gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proteksi cadangan OCR harus tetap aktif apabila rele utama atau PMT hilir gagal memutus gangguan, tetapi waktu tundanya wajib melampaui total t_clear proteksi utama.</p>
  <ul>
    <li>Identifikasi zona utama yang dilindungi langsung oleh masing-masing PMT.</li>
    <li>Tentukan titik sambung CT sehingga proteksi hulu dan hilir saling tumpang tindih melewati PMT.</li>
    <li>Periksa penurunan arus gangguan terukur pada rele cadangan ketika lebih dari satu sumber menyuplai bus antara.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua penyulang paralel masing-masing menyumbang 1,8 kA ke gangguan bus 3,6 kA, rele cadangan di satu sisi hanya melihat 1,8 kA sehingga waktu kerjanya memanjang dibanding perkiraan tanpa infeed.</p>
  <ul>
    <li>Jelaskan risiko penempatan CT di sisi busbar saja tanpa tumpang tindih ke arah penyulang.</li>
    <li>Tunjukkan dampak infeed terhadap pemilihan kurva SI versus EI pada rele cadangan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi breaker failure (50BF) secara mendalam maupun skema teleproteksi saluran transmisi pada Buku 42.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut pada pembahasan penempatan pickup dan zona proteksi penyulang pada Bab 15.A dan sisi primer trafo pada Bab 16.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4; IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>E. Peta batas cakupan OCR terhadap rele diferensial, jarak, Buchholz, dan REF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan peta tegas agar pembaca tidak mencampuradukkan peran OCR dengan keluarga rele proteksi lain dalam rumpun Sistem Proteksi dan Relai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas cakupan buku ini: karakteristik IEC 60255, IEEE C37.112, definite time, pickup, dial, serta aplikasi dasar.</li>
    <li>Perbedaan sifat non-unit (OCR) terhadap sifat unit absolut (diferensial, Buchholz, dan REF).</li>
    <li>Kaitan buku ini dengan buku tetangga dalam rumpun yang sama agar rujukan belajar tersusun rapi.</li>
    <li>Skenario industri ketika OCR cukup sendiri dibanding ketika wajib didampingi rele unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proteksi non-unit mengukur arus lokal satu ujung saluran tanpa batas fisik tetap, sedangkan proteksi unit membandingkan besaran dua sisi batas peralatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menentukan jenis rele, petakan nilai ekonomis aset, panjang saluran, serta tuntutan waktu pemutusan gangguan internal.</p>
  <ul>
    <li>Tentukan apakah gangguan di luar zona perlu ditunda atau ditolak sepenuhnya.</li>
    <li>Gunakan OCR untuk penyulang distribusi, cadangan trafo, dan motor standar.</li>
    <li>Rujuk buku khusus bila sistem menuntut proteksi unit cepat atau pengukuran impedansi transmisi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Transformator distribusi 1000 kVA umumnya memakai OCR sisi primer dan sekunder (serta Buchholz bila berpendingin minyak), sedangkan trafo daya 60 MVA menambahkan rele diferensial 87T dan REF.</p>
  <ul>
    <li>Bandingkan kelebihan utama OCR dibanding rele diferensial dalam hal kebutuhan komunikasi dan biaya CT.</li>
    <li>Identifikasi nomor buku tetangga yang tepat jika persoalan menyangkut kegagalan gas minyak trafo atau zona impedansi saluran 150 kV.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan secara eksplisit bahwa buku ini tidak membahas rele diferensial (Buku 41), rele jarak (Buku 42), Buchholz (Buku 43), REF (Buku 44), studi koordinasi TCC menyeluruh (Buku 45), dan arsitektur digital IEC 61850 (Buku 46).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar arsitektur di Bab 1 dan mengantarkan pembaca ke terminologi resmi ANSI/IEEE C37.2 pada Bab 2. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4; IEC 60255-1:2022.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Nomor Fungsi ANSI/IEEE C37.2 dan Pemetaan Kode IEC 61850 untuk Arus Lebih</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyeragamkan kosakata simbol proteksi arus lebih agar pembaca fasih membaca kode ANSI 50/51/50N/51N/50G/51G/51V/67/67N, mengenali padanan node logika IEC 61850, serta menulis lembar setting yang akurat.</p>

  <details>
  <summary><h3>A. Klasifikasi nomor fungsi ANSI/IEEE C37.2: kode 50 dan 51</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan nomor perangkat standar ANSI/IEEE C37.2-2022 untuk proteksi arus lebih seketika (50) dan arus lebih berwaktu tunda (51).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna resmi kode 50 (Instantaneous Overcurrent) dan kode 51 (AC Inverse-Time Overcurrent).</li>
    <li>Penggunaan gabungan 50/51 dalam satu rele proteksi modern pada diagram satu garis.</li>
    <li>Konvensi penandaan huruf tambahan seperti 50P/51P untuk elemen fasa.</li>
    <li>Pembedaan simbol grafik dan label gambar teknik gardu antara standar ANSI dan IEC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ANSI 50 menyatakan fungsi pemutusan arus lebih tanpa waktu tunda disengaja (instantaneous), sedangkan ANSI 51 menyatakan fungsi arus lebih yang bekerja menurut karakteristik waktu tunda (definite atau inverse).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembacaan diagram satu garis dilakukan dengan memetakan nomor ANSI ke lokasi CT serta arah pengawatan sinyal trip menuju PMT.</p>
  <ul>
    <li>Identifikasi simbol lingkaran rele pada gambar satu garis beserta angka kodenya.</li>
    <li>Pisahkan fungsi seketika (50) untuk arus sangat tinggi dari fungsi tunda (51) untuk selektivitas.</li>
    <li>Periksa sufiks huruf untuk memastikan elemen yang dimaksud mengukur arus fasa atau tanah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Label 50/51P pada penyulang 20 kV menunjukkan rele fasa memiliki tingkat tunda waktu (51) untuk arus gangguan jauh sekaligus tingkat seketika (50) untuk hubung singkat dekat gardu.</p>
  <ul>
    <li>Sebutkan arti label 50/51 pada sisi primer transformator 20/0,4 kV.</li>
    <li>Jelaskan risiko gambar teknik bila angka 51 tertulis tanpa keterangan apakah kurvanya definite time atau inverse.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas penomoran standar ANSI/IEEE C37.2-2022 untuk elemen arus lebih; perangkat tegangan, frekuensi, dan sinkronisasi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka Bab 1.A dan menyiapkan notasi kerja untuk Bab 4 (definite/instantaneous) serta Bab 5 (inverse). <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022; IEC 61850-7-4 (kelas PTOC/PIOC/RDIR/PVOC).</p>

  </details>

  <details>
  <summary><h3>B. Elemen gangguan tanah: perbedaan kode 50N/51N dan 50G/51G</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kerancuan klasik antara arus residual tiga CT fasa (N) dan arus tanah terukur langsung melalui CT netral atau core-balance (G).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengawatan penjumlahan vektor tiga CT fasa (Holmgreen) untuk membentuk 3I₀ pada 50N/51N.</li>
    <li>Pengawatan CT inti keseimbangan (CBCT) atau CT titik bintang netral untuk 50G/51G.</li>
    <li>Kepekaan deteksi gangguan tanah kecil pada masing-masing metode pengukuran.</li>
    <li>Pengaruh ketidakseimbangan rasio dan kejenuhan salah satu CT fasa terhadap arus residual palsu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus residual I_res = I_a + I_b + I_c = 3I₀ (A), dihitung dari penjumlahan vektor tiga CT fasa; arus tanah langsung I_G diukur tunggal melalui CT netral atau CBCT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kondisi seimbang ideal tanpa gangguan tanah, jumlah vektor I_a + I_b + I_c bernilai nol sehingga elemen 51N maupun 51G hanya membaca arus bocor atau gangguan tanah nyata.</p>
  <ul>
    <li>Periksa gambar skematik sambungan sekunder CT: apakah tiga sekunder dirangkai paralel menuju masukan N atau berasal dari satu CT khusus G.</li>
    <li>Catat nilai pickup minimum masing-masing skema dalam persen terhadap arus nominal CT.</li>
    <li>Evaluasi potensi arus salah ukur ketika gangguan fasa-ke-fasa menyebabkan salah satu CT jenuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rasio tiga CT fasa adalah 600/5 A, arus gangguan tanah 30 A sangat sulit dibaca akurat oleh 51N (hanya 5% dari I_n), tetapi terbaca jernih pada 51G memakai CBCT 50/1 A.</p>
  <ul>
    <li>Gambarkan perbedaan sumber arus masukan antara 51N dan 51G pada kabel tiga inti berisolasi tanah.</li>
    <li>Mengapa sistem netral mengambang atau ditanahkan melalui tahanan tinggi lebih memilih CBCT dibanding skema Holmgreen?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi gangguan tanah terbatas (64REF) yang merupakan cakupan khusus Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat teknis untuk perancangan setting gangguan tanah pada Bab 18.A dan Bab 18.B. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022; IEC 61850-7-4 (kelas PTOC/PIOC/RDIR/PVOC).</p>

  </details>

  <details>
  <summary><h3>C. Elemen arus lebih berarah (67/67N) dan terkendali tegangan (51V)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan fungsi lanjutan turunan OCR yang memakai tegangan referensi untuk menentukan arah aliran gangguan atau menurunkan pickup saat tegangan jatuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan fungsi 67/67N pada jaringan loop, cincin tertutup, dan saluran paralel dua sumber.</li>
    <li>Prinsip perbandingan sudut fasa antara arus gangguan dan tegangan polarisasi.</li>
    <li>Perbedaan voltage-restrained overcurrent dan voltage-controlled overcurrent pada kode 51V.</li>
    <li>Peran 51V dalam mengamankan gangguan ujung pada generator atau sistem ber-impedansi sumber besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut karakteristik rele (RCA) merupakan sudut optimum antara tegangan polarisasi V_pol dan arus gangguan I_f yang menghasilkan torsi atau keputusan arah maju maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Elemen 67 hanya melepas sinyal trip apabila besaran arus melampaui ambang pickup sekaligus sudut fasa berada di dalam sektor arah maju.</p>
  <ul>
    <li>Tentukan kebutuhan arah kerja dengan menguji apakah gangguan di belakang rele dapat menghasilkan arus lebih tinggi dari pickup.</li>
    <li>Pilih jenis tegangan polarisasi (fasa-fasa kuadratur untuk 67 atau residual 3V₀ untuk 67N).</li>
    <li>Pada aplikasi 51V, periksa batas penurunan tegangan yang memicu pengurangan nilai pickup.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua saluran paralel antara Gardu A dan B, gangguan di saluran 1 memicu arus mundur di sisi A saluran 2; hanya rele 67 yang mengarah ke saluran 2 yang menahan trip sehingga saluran sehat tetap beroperasi.</p>
  <ul>
    <li>Mengapa rele non-arah 51 gagal menjaga selektivitas pada jaringan cincin tertutup?</li>
    <li>Sebutkan bahaya jika polaritas sambungan VT terbalik ketika mengoperasikan elemen 67.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uraian hanya pada tingkat konsep fungsional ANSI; detail koordinasi sudut dan proteksi impedansi dibahas pada Buku 42 dan Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan kajian aplikasi lanjutan gangguan tanah berarah pada Bab 18.C. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022; IEC 61850-7-4 (kelas PTOC/PIOC/RDIR/PVOC).</p>

  </details>

  <details>
  <summary><h3>D. Pemetaan kode ANSI ke node logika IEC 61850 untuk OCR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kode konvensional ANSI/IEEE dengan nama kelas logical node (LN) pada sistem dokumentasi gardu modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan ANSI 50 dengan PIOC (Instantaneous Overcurrent).</li>
    <li>Padanan ANSI 51 dengan PTOC (Time Overcurrent).</li>
    <li>Padanan ANSI 67 dengan kombinasi PTOC/PIOC dan RDIR (Directional Element).</li>
    <li>Padanan ANSI 51V dengan PVOC serta kegunaan peta silang saat membaca daftar setting.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>PIOC, PTOC, RDIR, dan PVOC adalah kelas logical node standar IEC 61850 yang mendefinisikan antarmuka data fungsional proteksi arus lebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penerjemahan silang dilakukan satu banding satu untuk menyamakan lembar setting, log kejadian, dan gambar sistem antara konsultan lama dan baru.</p>
  <ul>
    <li>Identifikasi fungsi proteksi pada dokumen proyek (misal 51N atau 50P).</li>
    <li>Cocokkan dengan nama node logika yang relevan tanpa mengubah parameter waktu atau arus.</li>
    <li>Tambahkan keterangan nomor instansi (misal PTOC1 untuk fasa, PTOC2 untuk tanah).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas konfigurasi gardu menuliskan PTOC1 untuk kurva IEC Standard Inverse fasa (51P) dan PIOC1 untuk tahap seketika (50P).</p>
  <ul>
    <li>Padankan kode ANSI 50G dan 67N ke nama kelas logical node yang sesuai.</li>
    <li>Jelaskan manfaat mencantumkan kedua nomenklatur dalam lembar setelan proteksi gardu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan padanan penamaan logical node untuk pembacaan spesifikasi; struktur file SCL, pesan GOOSE, dan jaringan Ethernet gardu menjadi materi Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya dokumentasi setelan dan verifikasi pengujian pada Bab 19.A. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022; IEC 61850-7-4 (kelas PTOC/PIOC/RDIR/PVOC).</p>

  </details>

  <details>
  <summary><h3>E. Konvensi penandaan fungsi pada diagram satu garis dan lembar setting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tata cara penulisan parameter OCR yang seragam, tanpa tafsir ganda, dan mudah diaudit oleh teknisi pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen wajib dalam satu blok label OCR: kode ANSI, rasio CT, kurva, pickup, TMS/TD, dan waktu reset.</li>
    <li>Penulisan satuan eksplisit antara arus primer (A) dan arus sekunder (A) untuk mencegah kesalahan kelipatan rasio.</li>
    <li>Tanda bintang atau catatan kaki pada kurva khusus pabrikan di luar daftar standar.</li>
    <li>Pengarsipan nomor revisi lembar setting agar sesuai kondisi terpasang di panel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio CT ditulis N_p / N_s (misal 400/5 A); penulisan pickup wajib menyebut basisnya apakah dalam ampere sekunder (I_s,sec), primer (I_s,prim), atau kelipatan nominal (× I_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lembar setting dianggap lengkap bila teknisi uji dapat menyetel ulang rele dari nol hanya berdasarkan lembar tersebut tanpa menebak asumsi desainer.</p>
  <ul>
    <li>Cantumkan identitas penyulang, nomor bay, dan rasio CT aktif beserta inti CT yang dipakai.</li>
    <li>Tuliskan jenis standar kurva lengkap dengan edisinya (misal IEC 60255-151 Standard Inverse).</li>
    <li>Sertakan nilai pickup primer, sekunder, faktor pengali waktu TMS/TD, serta batas waktu reset.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri lengkap: 51P | CT 400/5 A | IEC SI | I_s = 1,00 × I_n (5,0 A sec / 400 A prim) | TMS = 0,25 | Reset = Instant.</p>
  <ul>
    <li>Perbaiki entri cacat berikut menjadi entri lengkap: 'OCR 51 = 300, dial 0,2'.</li>
    <li>Jelaskan risiko salah paham bila nilai pickup 1,2 ditulis tanpa keterangan apakah 1,2 A atau 1,2 × I_n.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur manajemen aset perangkat lunak SCADA atau protokol komunikasi data jarak jauh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan parameter untuk seluruh perhitungan setting dari Bab 11 hingga Bab 19. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022; IEC 61850-7-4 (kelas PTOC/PIOC/RDIR/PVOC).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran Ukur Arus, Rasio CT, dan Konversi Primer ke Sekunder</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan dasar besaran listrik yang masuk ke terminal OCR: konversi rasio CT, sifat transien offset DC, perbedaan fundamental terhadap True RMS, arus transien sehat, serta batas ketelitian pengukuran.</p>

  <details>
  <summary><h3>A. Konversi arus primer ke sekunder melalui rasio CT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan dasar menghitung arus sekunder yang benar-benar dibaca terminal OCR dari arus gangguan primer di jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan perbandingan lilitan ideal dan rasio arus nominal pada transformator arus.</li>
    <li>Standar arus sekunder 5 A (panel jarak dekat) versus 1 A (kabel kontrol panjang untuk tekan rugi burden).</li>
    <li>Konversi nilai pickup primer ke ampere sekunder dan ke persen/kelipatan I_n.</li>
    <li>Pengecekan batas beban terus-menerus terminal masukan arus rele.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio transformasi arus CTR = I_p,n / I_s,n (tanpa satuan). Dalam kondisi linier, I_sec = I_prim / CTR dan I_prim = I_sec × CTR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh perhitungan kurva IEC maupun IEEE hanya peka terhadap rasio M = I / I_s, sehingga nilai M identik baik dihitung dalam basis primer maupun sekunder asalkan keduanya sebasis.</p>
  <ul>
    <li>Catat rasio CT aktif sesuai tap sambungan di kotak terminal CT, bukan hanya angka pada pelat nama maksimum.</li>
    <li>Bagi arus beban dan arus gangguan primer dengan CTR untuk memperoleh besaran terminal rele.</li>
    <li>Verifikasi bahwa I_pickup,sec tidak melebihi rentang pengaturan perangkat keras rele.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>CT 600/5 A (CTR = 120) membaca gangguan primer 3600 A sebagai I_sec = 3600 / 120 = 30 A. Jika pickup disetel 4,0 A sekunder (480 A primer), maka M = 30 / 4,0 = 7,5.</p>
  <ul>
    <li>Hitung arus sekunder saat gangguan 2500 A pada CT 500/1 A dan bandingkan dengan CT 500/5 A.</li>
    <li>Sebuah rele disetel 1,2 × I_n pada CT 300/5 A; berapa ampere primer batas mulai kerjanya?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan konstruksi inti magnetik atau kurva eksitasi kejenuhan CT; batas tersebut dibahas tuntas di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung wajib untuk semua studi kasus pada Bab 6, 7, 11, dan 12. <strong>Sumber:</strong> IEC 61869-2:2012; IEC 60909-0:2016; IEC 60255-151:2009 Clause 5.</p>

  </details>

  <details>
  <summary><h3>B. Komponen arus simetris, offset DC, dan nilai RMS dalam pengukuran OCR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana komponen asimetris (DC offset) pada detik awal gangguan memengaruhi pembacaan arus oleh rele arus lebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk gelombang arus hubung singkat sesaat setelah terjadi gangguan pada sudut fasa tertentu.</li>
    <li>Konstanta waktu peluruhan L/R pada sistem tenaga di sekitar gardu induk versus penyulang jauh.</li>
    <li>Kemampuan penyaring (filter) fundamental rele modern menolak komponen DC dibandingkan rele elektromekanik.</li>
    <li>Pengaruh faktor puncak asimetri terhadap pemilihan pickup tahap seketika (50).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus sesaat gangguan dimodelkan sebagai i(t) = √2·I_ac·sin(ωt + α − φ) − √2·I_ac·sin(α − φ)·e^(−t/τ), dengan konstanta waktu sistem τ = L/R (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gangguan dekat pembangkit (rasio X/R tinggi), komponen DC meluruh lebih lambat sehingga arus puncak dapat mendekati 1,8–2,5 kali nilai RMS simetrisnya.</p>
  <ul>
    <li>Hitung atau ambil rasio X/R titik gangguan dari data studi hubung singkat.</li>
    <li>Tentukan τ = (X/R) / (2πf) untuk menilai lamanya bertahan komponen DC.</li>
    <li>Bila elemen 50 tidak memiliki filter DC yang memadai, tambahkan faktor keamanan pickup agar tidak salah kerja karena gangguan luar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem 50 Hz dengan X/R = 12, konstanta waktu τ = 12 / (2π × 50) = 0,0382 s (sekitar 1,9 siklus). Pada 3 siklus (~60 ms), sisa komponen DC tinggal e^(−0,06/0,0382) = 20,8%.</p>
  <ul>
    <li>Bandingkan konstanta waktu τ pada penyulang distribusi (X/R = 3) terhadap rel daya gardu induk (X/R = 15) di frekuensi 50 Hz.</li>
    <li>Mengapa elemen inverse 51 lebih kebal terhadap offset DC dibanding elemen instan 50?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau sifat sinyal arus masukan; penurunan transformasi Fourier diskret (DFT) pada prosesor rele diuraikan pada Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penetapan margin aman high-set 50 di Bab 14.B dan evaluasi saturasi CT akibat DC di Bab 13.C. <strong>Sumber:</strong> IEC 61869-2:2012; IEC 60909-0:2016; IEC 60255-151:2009 Clause 5.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan pembacaan RMS sejati (True RMS) dan komponen fundamental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dampak harmonisa beban non-linier terhadap pembacaan arus oleh OCR yang memakai algoritma fundamental versus True RMS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan harmonisa ke-3, ke-5, ke-7, dan seterusnya pada arus beban industri modern (VSD, tungku busur).</li>
    <li>Kecenderungan elemen fundamental mengabaikan harmonisa tinggi sehingga tepat untuk proteksi hubung singkat.</li>
    <li>Alasan elemen termal atau pengaman beban lebih kadang membutuhkan True RMS.</li>
    <li>Potensi salah tafsir hasil ukur tang ampere non-RMS dibanding layar baca rele.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus RMS sejati I_rms = √(I₁² + I₂² + I₃² + ... + I_h²), sedangkan arus fundamental hanya mempertahankan suku I₁ (50 Hz atau 60 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Distorsi harmonisa total arus THD_I = √(Σ_{h≥2} I_h²) / I₁ menjelaskan seberapa jauh I_rms menyimpang di atas I₁.</p>
  <ul>
    <li>Periksa buku manual OCR untuk memastikan apakah elemen 51 membaca fundamental DFT atau True RMS.</li>
    <li>Pada instalasi dengan THD_I di atas 15%, hitung selisih antara nilai ukur tang ampere biasa dan bacaan rele.</li>
    <li>Sesuaikan margin pickup beban hanya bila elemen benar-benar memakai pengukuran True RMS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila I₁ = 200 A dan komponen harmonisa gabungan sebesar 80 A, maka I_rms = √(200² + 80²) = 215,4 A (naik 7,7% di atas I₁).</p>
  <ul>
    <li>Hitung THD_I pada contoh numerik di atas dalam persen.</li>
    <li>Jelaskan mengapa beban tungku induksi berpotensi memicu trip beban lebih palsu pada rele True RMS.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik mitigasi harmonisa maupun penapis aktif pada sistem tenaga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan evaluasi arus beban nyata pada penentuan pickup di Bab 11.A. <strong>Sumber:</strong> IEC 61869-2:2012; IEC 60909-0:2016; IEC 60255-151:2009 Clause 5.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh arus transien penyalaan dan gangguan fasa-ke-fasa terhadap besaran ukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola arus sementara yang dapat memicu OCR meski bukan gangguan permanen, khususnya arus inrush dan starting motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil puncak arus asut (starting current) motor induksi sebesar 5–8 × I_n selama beberapa detik.</li>
    <li>Ciri gelombang asimetris bermuatan harmonisa kedua pada arus inrush transformator.</li>
    <li>Hubungan antara arus gangguan tiga fasa (I_f3φ) dan gangguan fasa-ke-fasa (I_f2φ = 0,866 × I_f3φ).</li>
    <li>Konsekuensi penggunaan satu nilai pickup terhadap rentang jenis gangguan berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem seimbang tanpa impedansi urutan berbeda, arus gangguan dua fasa memenuhi I_f2φ = (√3 / 2) × I_f3φ ≈ 0,866 × I_f3φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Elemen OCR fasa harus tahan tidak bekerja selama lonjakan transien sehat (motor start, inrush), namun tetap sensitif menangkap gangguan fasa-ke-fasa terendah di ujung saluran.</p>
  <ul>
    <li>Susun daftar puncak arus transien sehat beserta durasinya pada penyulang yang dilindungi.</li>
    <li>Bandingkan nilai minimum I_f2φ di ujung saluran terhadap puncak transien sehat tersebut.</li>
    <li>Gunakan perbedaan durasi (kurva inverse) atau penundaan elemen 50 agar kedua syarat terpenuhi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu saluran memiliki I_f3φ ujung = 1200 A, maka I_f2φ ujung = 0,866 × 1200 = 1039 A. Bila pickup disetel 300 A, rasio kepekaan gangguan dua fasa masih K_s = 1039 / 300 = 3,46.</p>
  <ul>
    <li>Hitung arus gangguan dua fasa minimum bila I_f3φ = 750 A dan uji apakah pickup 400 A masih memenuhi K_s ≥ 1,5.</li>
    <li>Bedakan sifat harmonisa arus inrush trafo terhadap arus hubung singkat murni.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teknik penguncian harmonisa kedua (2nd harmonic restraint) pada rele diferensial tidak dibahas di sini melainkan di Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan langsung ke aplikasi trafo (Bab 16.B) dan motor induksi (Bab 17.A). <strong>Sumber:</strong> IEC 61869-2:2012; IEC 60909-0:2016; IEC 60255-151:2009 Clause 5.</p>

  </details>

  <details>
  <summary><h3>E. Akurasi, resolusi setting, dan batas arus ukur maksimum rele</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa keterbatasan fisik rangkaian pengukuran OCR seperti kelas ketelitian arus, resolusi langkah setting, dan rentang arus linear maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ketelitian arus kerja (pickup accuracy) tipikal ±2% hingga ±5% sesuai IEC 60255-151.</li>
    <li>Batas linieritas masukan arus rele (umumnya 20 × I_n atau 40 × I_n kontinu/singkat).</li>
    <li>Konsekuensi pembulatan langkah setting TMS (misal kelipatan 0,01 atau 0,05) terhadap waktu kerja nyata.</li>
    <li>Perhitungan ketidakpastian gabungan dari kesalahan CT dan kesalahan rele.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian gabungan arus kerja ε_total ≈ √(ε_CT² + ε_relay²), sedangkan kesalahan waktu tunda Δt_err pada kurva IDMT bergantung pada toleransi kelas IEC 60255-151.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mendekati ambang batas pickup (M antara 1,05 hingga 1,3), kesalahan kecil dalam pengukuran arus memicu perubahan waktu kerja yang sangat besar karena kemiringan kurva curam.</p>
  <ul>
    <li>Baca kelas akurasi arus dan waktu dari lembar data resmi pabrikan OCR.</li>
    <li>Hindari menyetel titik koordinasi di daerah M ≤ 1,3 tempat kesalahan pengukuran mendominasi.</li>
    <li>Periksa arus puncak maksimum yang masih dibaca linier oleh terminal arus rele sebelum memotong (clipping).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila rele hanya menjamin linieritas hingga 20 × I_n pada CT 5 A (yaitu 100 A sekunder), gangguan 130 A sekunder pada kurva EI akan dibaca seakan 100 A sehingga waktu trip terukur sedikit lebih lambat dari kurva teoretis.</p>
  <ul>
    <li>Hitung arus primer maksimum yang terbaca linier bila CT = 400/5 A dan batas linearitas rele = 20 × I_n.</li>
    <li>Mengapa langkah pembulatan TMS dari 0,202 ke 0,20 dapat diabaikan atau justru perlu dicatat?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji kalibrasi metrologi laboratorium maupun sertifikasi tipe pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi toleransi uji kurva pada Bab 19.C dan pemilihan CT di Bab 13.A. <strong>Sumber:</strong> IEC 61869-2:2012; IEC 60909-0:2016; IEC 60255-151:2009 Clause 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Karakteristik Waktu Tetap (Definite Time) dan Elemen Seketika (Instantaneous 50)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas karakteristik waktu paling sederhana pada OCR—definite time dan instantaneous—beserta metode penjenjangan waktu, batas transient overreach, perbandingan awal terhadap IDMT, dan peran rasio drop-off.</p>

  <details>
  <summary><h3>A. Prinsip dan struktur karakteristik waktu tetap (Definite Time / DT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku elemen arus lebih berwaktu tetap yang selalu trip pada durasi konstan begitu arus melewati ambang pickup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kurva tangga vertikal-horizontal karakteristik Definite Time (DT).</li>
    <li>Dua parameter utama yang cukup disetel: ambang arus pickup I_s dan waktu tunda tetap t_d.</li>
    <li>Kelebihan DT pada jaringan dengan arus gangguan relatif konstan di sepanjang saluran.</li>
    <li>Kelemahan utama DT ketika menghadapi gangguan arus besar dekat gardu induk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakteristik Definite Time memenuhi: untuk I &lt; I_s waktu t = ∞ (tidak bekerja); untuk I ≥ I_s waktu t = t_d (konstan, dalam detik), lepas dari seberapa besar rasio I / I_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena waktu kerja tidak mengecil saat arus gangguan membesar, DT tidak peka terhadap variasi impedansi sumber antara beban puncak dan beban rendah.</p>
  <ul>
    <li>Tetapkan arus pickup I_s di atas arus beban maksimum dengan margin keamanan yang cukup.</li>
    <li>Pilih waktu tunda t_d yang melebihi waktu pembersihan gangguan proteksi hilir ditambah margin selektivitas Δt.</li>
    <li>Evaluasi apakah waktu t_d tersebut masih berada di bawah batas ketahanan termal kabel dekat sumber.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rele DT dengan I_s = 300 A dan t_d = 0,60 s akan memutus gangguan 900 A maupun gangguan 6000 A sama-sama pada 0,60 s.</p>
  <ul>
    <li>Bandingkan waktu trip DT pada contoh di atas dengan risiko kerusakan busbar jika arus gangguan 6000 A berlangsung 0,60 s.</li>
    <li>Sebutkan satu kondisi jaringan pendek tempat kurva DT lebih menguntungkan dibanding IDMT.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penggunaan blok definite-time bertingkat pada rele jarak zona 2/3 yang menjadi materi Buku 42.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung sebelum masuk ke kurva inverse-time pada Bab 5.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1 (definite time & instantaneous); ANSI/IEEE C37.2-2022.</p>

  </details>

  <details>
  <summary><h3>B. Pengaturan waktu berjenjang (time grading) pada sistem Definite Time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan metode penetapan tangga waktu bertingkat dari ujung beban terjauh menuju sumber utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan margin diskriminasi Δt tetap (lazim 0,25–0,40 s) pada setiap tingkat PMT.</li>
    <li>Masalah penumpukan waktu tunda total (cumulative delay) bila jumlah tingkat proteksi melebihi 3–4 jenjang.</li>
    <li>Komponen penyusun Δt: waktu buka PMT hilir, waktu overshoot rele, dan faktor keamanan.</li>
    <li>Strategi kombinasi DT bertingkat dengan elemen seketika (50) di dekat sumber.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai N penyulang seri, waktu tunda tingkat ke-k dihitung mundur dari beban terjauh (k = 1): t_k = t_1 + (k − 1) × Δt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin dekat ke pembangkit atau gardu induk, semakin lama waktu tunda DT—padahal arus gangguan di sana justru paling besar.</p>
  <ul>
    <li>Mulai penetapan waktu dari rele paling hilir dengan waktu minimum yang masih aman dari transien.</li>
    <li>Tambahkan margin Δt secara bertahap menuju hulu.</li>
    <li>Periksa batas maksimum izin pemutusan di rel daya sumber; jika terlampaui, beralihlah ke kurva IDMT atau tambahkan tingkat 50.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika terdapat 4 tingkat seri mulai dari t_1 = 0,10 s dengan Δt = 0,35 s, maka t_2 = 0,45 s, t_3 = 0,80 s, dan t_4 = 1,15 s di sisi sumber.</p>
  <ul>
    <li>Hitung waktu kerja di sisi sumber jika terdapat 5 tingkat dengan t_1 = 0,15 s dan Δt = 0,30 s.</li>
    <li>Mengapa metode DT berjenjang murni jarang dipakai pada gardu induk yang memiliki lebih dari tiga segmen penyulang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau prinsip matematis time grading sederhana; studi koordinasi TCC menyeluruh dibahas pada Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan solusi waktu cepat untuk gangguan arus tinggi di Bab 14.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1 (definite time & instantaneous); ANSI/IEEE C37.2-2022.</p>

  </details>

  <details>
  <summary><h3>C. Elemen seketika (Instantaneous 50) dan mekanisme waktu operasi nol-tunda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan elemen seketika murni tanpa waktu tunda disengaja terhadap elemen waktu tetap sangat pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu operasi intrinsik rele seketika (lazimnya 10–35 ms untuk rele numerik).</li>
    <li>Syarat mutlak pemakaian elemen 50: harus terdapat impedansi pemisah antara lokasi rele dan proteksi hilir.</li>
    <li>Efek jangkauan berlebih (transient overreach) akibat offset DC yang dapat membuat elemen 50 salah memutus gangguan di luar zona.</li>
    <li>Penggunaan istilah definite-time sangat pendek (misal 0,05 s) untuk mengganti seketika murni pada sistem ber-X/R tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor transient overreach O_T = (I_sym,trip − I_pickup) / I_pickup atau perbandingan jangkauan lebih arus asimetris terhadap batas setting simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Elemen 50 disetel melampaui arus gangguan maksimum di ujung zona hilir agar tidak pernah berlomba dengan PMT di bawahnya.</p>
  <ul>
    <li>Hitung arus gangguan maksimum di bus sekunder transformator atau ujung penyulang berikutnya.</li>
    <li>Kalikan dengan faktor keamanan (umumnya 1,2–1,35 untuk rele numerik terfilter, lebih tinggi bila tanpa filter DC).</li>
    <li>Pastikan nilai tersebut masih berada di bawah arus gangguan dekat sumber di zona sendiri.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus gangguan maksimum di sisi sekunder trafo (ditinjau dari sisi primer) setara 1100 A, elemen 50 sisi primer disetel 1,25 × 1100 = 1375 A agar hanya trip untuk gangguan internal trafo.</p>
  <ul>
    <li>Hitung setting aman elemen 50 sisi primer jika arus gangguan maksimum sekunder setara 800 A dan faktor keamanan 1,3.</li>
    <li>Jelaskan mengapa elemen 50 tidak efektif bila busbar sumber dan busbar hilir dihubungkan oleh kabel pendek berimpedansi hampir nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendalaman optimasi koordinasi elemen 50 terhadap batas saturasi CT dibahas lanjut di Bab 14.B dan 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelengkap langsung karakteristik IDMT pada proteksi penyulang (Bab 15.B). <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1 (definite time & instantaneous); ANSI/IEEE C37.2-2022.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kinerja Definite Time terhadap karakteristik Inverse (IDMT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun panduan keputusan praktis kapan insinyur harus memilih Definite Time alih-alih kurva Inverse.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku waktu terhadap variasi arus gangguan: datar pada DT versus menurun drastis pada IDMT.</li>
    <li>Kemudahan koordinasi DT pada sistem pembangkitan lemah atau jaringan terisolasi (microgrid).</li>
    <li>Keunggulan IDMT pada penyulang panjang dengan perbedaan besar antara arus gangguan pangkal dan ujung.</li>
    <li>Kesesuaian kombinasi kedua karakteristik dalam satu skema multi-stage (51 IDMT + 50/50DT).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio variasi arus gangguan R_f = I_f,max / I_f,min mengukur seberapa besar perbedaan arus gangguan pangkal terhadap ujung zona lindung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin besar nilai R_f, semakin besar manfaat kurva IDMT dalam mempercepat pemutusan gangguan pangkal tanpa kehilangan selektivitas di ujung.</p>
  <ul>
    <li>Hitung R_f pada segmen saluran yang sedang dievaluasi.</li>
    <li>Jika R_f kurang dari 1,5, evaluasi kemudahan DT sebagai pilihan sederhana.</li>
    <li>Jika R_f lebih dari 2–3, utamakan kurva inverse (SI, VI, atau EI) dan tambahkan tahap 50 bila perlu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang dengan I_f,min = 1800 A dan I_f,max = 6000 A (R_f = 3,33) bila memakai pickup 300 A (M = 6 sampai 20) dengan SI TMS = 0,30 menghasilkan t = 1,151 s di ujung dan t = 0,680 s di pangkal — memangkas energi termal gangguan pangkal dibanding DT konstan 1,151 s.</p>
  <ul>
    <li>Bandingkan waktu trip contoh di atas bila menggunakan kurva VI TMS = 0,30 (M = 6 menghasilkan 0,810 s; M = 20 menghasilkan 0,213 s).</li>
    <li>Sebutkan skenario mikrogrid tenaga surya/baterai dengan arus gangguan terbatas sehingga DT lebih disukai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya meninjau aspek karakter arus-waktu; tidak mencakup aspek ekonomi pengadaan panel maupun SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Bab 4 (waktu tetap) ke Bab 5 (prinsip inverse). <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1 (definite time & instantaneous); ANSI/IEEE C37.2-2022.</p>

  </details>

  <details>
  <summary><h3>E. Karakteristik hysteresis, rasio drop-off, dan waktu reset Definite Time</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana elemen DT kembali ke kondisi siap setelah arus gangguan turun di bawah nilai ambang pickup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti rasio drop-off (kembali/k_r) antara arus lepas terhadap arus mulai kerja.</li>
    <li>Mengapa nilai k_r selalu kurang dari 100% (lazimnya 95%–98% pada rele numerik).</li>
    <li>Peran waktu tunda reset (reset delay) pada gangguan busur yang menyala-padam secara berulang.</li>
    <li>Dampak tidak langsung drop-off rendah terhadap risiko kegagalan kembali normal saat arus beban tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio drop-off k_r = I_reset / I_pickup × 100%. Syarat operasi aman menuntut arus beban normal maksimum I_L,max &lt; I_reset = k_r × I_pickup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio drop-off yang rendah memaksa insinyur menaikkan setting pickup agar rele mampu lepas kembali setelah beban kembali normal.</p>
  <ul>
    <li>Baca nilai k_r dari spesifikasi pabrik rele (umumnya 0,95 untuk numerik modern, bisa 0,80–0,85 pada rele lama).</li>
    <li>Pastikan I_pickup &gt; I_L,max / k_r untuk mencegah rele tetap terkunci (chattering/hanging) sesudah gangguan.</li>
    <li>Setel waktu reset DT bila terdapat kebutuhan meredam gangguan intermiten.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan I_L,max = 280 A dan k_r = 0,95, batas minimum pickup agar rele pasti lepas kembali adalah I_pickup &gt; 280 / 0,95 = 294,7 A (praktis dipilih 300 A atau lebih).</p>
  <ul>
    <li>Hitung arus pickup minimum bila I_L,max = 280 A tetapi rele elektromekanik lama hanya memiliki k_r = 0,85.</li>
    <li>Uraikan risiko jika arus beban kembali ke 290 A saat rele dengan pickup 300 A dan k_r = 0,90 belum sempat reset.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam dinamika reset inverse dan emulasi piringan induksi dibahas tersendiri pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup uraian DT dan melengkapi pemahaman siklus hidup satu kejadian gangguan sebelum memasuki kurva IDMT. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1 (definite time & instantaneous); ANSI/IEEE C37.2-2022.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip Karakteristik Inverse-Time (IDMT) dan Indeks Multiple of Pickup</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan dasar teoretis kurva waktu terbalik (IDMT), variabel tak berdimensi M/PSM, anatomi konstanta kurva IEC dan IEEE, kemiringan pada plot log-log, serta batas keabsahan matematis dan fisiknya.</p>

  <details>
  <summary><h3>A. Konsep dasar IDMT (Inverse Definite Minimum Time)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan gagasan inti kurva waktu terbalik: semakin besar arus gangguan, semakin cepat rele memutus sirkuit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar sejarah piringan induksi elektromekanik yang menghasilkan torsi sebanding kuadrat arus.</li>
    <li>Pengertian zona inverse dan daerah datar minimum time akibat kejenuhan magnetik rele lama.</li>
    <li>Alasan istilah IDMT tetap dipertahankan pada era rele numerik berstandar IEC 60255.</li>
    <li>Manfaat langsung sifat inverse terhadap pengurangan energi kerusakan I²·t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakteristik IDMT menghubungkan waktu operasi t (s) sebagai fungsi menurun monoton terhadap arus gangguan I (A), dengan bentuk asimtotik mendekati nilai minimum pada arus sangat besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara kualitatif, waktu t mendekati tak hingga saat I mendekati pickup dari atas dan mengecil cepat ketika I jauh melampaui pickup.</p>
  <ul>
    <li>Petakan rentang arus gangguan minimum hingga maksimum pada sumbu mendatar berskala logaritmik.</li>
    <li>Amati kemiringan kurva pada daerah kerja utama untuk menilai sensitivitas waktu terhadap perubahan arus.</li>
    <li>Verifikasi bahwa waktu minimum pada arus tertinggi masih memenuhi batas selektivitas dan termal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva SI dengan TMS = 0,5, kenaikan arus dari M = 2 ke M = 10 memangkas waktu trip dari 5,015 s menjadi 1,485 s — jauh lebih adaptif dibanding waktu tetap.</p>
  <ul>
    <li>Jelaskan mengapa kurva IDMT memiliki sumbu ganda log-log saat digambar pada kertas koordinasi proteksi.</li>
    <li>Apa yang terjadi pada rumus teoretis bila arus tepat sama dengan arus pickup (M = 1)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus spesifik untuk masing-masing keluarga standar dibahas terperinci pada Bab 6 sampai Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka konseptual bagi kurva IEC SI, VI, EI, LTI, dan IEEE C37.112. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 Eq. (1); IEEE Std C37.112-2018.</p>

  </details>

  <details>
  <summary><h3>B. Indeks Multiple of Pickup (M) atau Plug Setting Multiplier (PSM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan definisi rasio arus gangguan terhadap nilai pickup sebagai variabel bebas utama seluruh persamaan kurva OCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan makna notasi M (standar IEC/IEEE) dan PSM (terminologi elektromekanik klasik).</li>
    <li>Sifat M yang tak berdimensi sehingga nilainya sama di sisi primer maupun sekunder CT.</li>
    <li>Syarat domain matematis M &gt; 1 agar penyebut persamaan inverse selalu bernilai positif.</li>
    <li>Rentang praktis nilai M yang lazim digunakan dalam evaluasi kurva (umumnya 1,2 sampai 20).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>M = PSM = I / I_s (tanpa satuan), dengan I adalah arus gangguan aktual dan I_s adalah arus pickup pada basis satuan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua standar modern menyatakan waktu trip sebagai fungsi dari M dan pengali waktu TMS/TD, bukan dari ampere absolut.</p>
  <ul>
    <li>Pastikan I dan I_s menggunakan basis yang seragam (keduanya primer atau keduanya sekunder).</li>
    <li>Hitung rasio M = I / I_s; bila M ≤ 1, rele berada dalam kondisi tidak bekerja (non-operating).</li>
    <li>Bila M melampaui batas puncak kurva terdefinisi (lazimnya 20 pada beberapa standar uji), periksa aturan pemotongan (clipping) pabrikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Arus gangguan primer 2400 A dengan CT 400/5 A (6 A → 480 A) dan setting pickup 120% dari nominal CT (6 A sec / 480 A prim) menghasilkan M = 2400 / 480 = 5,0.</p>
  <ul>
    <li>Buktikan bahwa perhitungan M pada sisi sekunder untuk contoh di atas memberi angka identik.</li>
    <li>Hitung nilai M jika arus gangguan hanya 528 A primer pada pickup yang sama, dan komentarilah stabilitas waktu trip di daerah tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan rasio untuk elemen arus fasa/tanah tunggal; faktor koreksi rasio tidak seimbang tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh tabel hitung Bab 6, 7, 8, 9, dan prosedur pengujian Bab 19. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 Eq. (1); IEEE Std C37.112-2018.</p>

  </details>

  <details>
  <summary><h3>C. Anatomi parameter persamaan umum: k, α, c, dan pengali waktu TMS/TD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan arti fisis setiap konstanta dalam persamaan keluarga kurva IEC 60255-151 dan IEEE C37.112.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh konstanta k (atau A) sebagai pengali skala vertikal waktu operasi dasar.</li>
    <li>Pengaruh eksponen α (atau p) sebagai penentu kecuraman kemiringan kurva inverse.</li>
    <li>Peran konstanta tambahan c (atau B) sebagai batas lantai waktu minimum (floor term) di arus sangat besar.</li>
    <li>Pengali waktu TMS (Time Multiplier Setting) atau TD (Time Dial) untuk menggeser kurva secara paralel pada sumbu waktu logaritmik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum IEC 60255-151: t(I) = TMS × [k / (M^α − 1) + c]. Bentuk IEEE C37.112: t(I) = TD × [A / (M^p − 1) + B].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai c = 0 pada kurva standar IEC berarti waktu secara teoretis menuju nol saat M membesar tak terbatas; nilai B &gt; 0 pada kurva IEEE memberi batas waktu minimum asimtotik.</p>
  <ul>
    <li>Identifikasi apakah standar yang digunakan proyek memakai IEC (TMS, c = 0) atau IEEE (TD, B &gt; 0).</li>
    <li>Amati eksponen α atau p: nilai α lebih besar berarti kurva jauh lebih curam.</li>
    <li>Gunakan TMS atau TD untuk menyesuaikan waktu operasi tanpa mengubah bentuk kemiringan dasar kurva.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 10, mengganti α dari 0,02 (SI) ke 2,0 (EI) mengubah karakteristik respons dari landai menjadi sangat curam terhadap arus gangguan besar.</p>
  <ul>
    <li>Mengapa mengubah TMS dari 0,2 menjadi 0,4 menggandakan waktu kerja pada setiap nilai M secara tepat?</li>
    <li>Sebutkan perbedaan utama antara kurva tanpa floor term (IEC) dan dengan floor term positif (IEEE) saat M = 50.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Detail angka konstanta resmi masing-masing jenis kurva dipaparkan di Bab 6, 7, 8, dan 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan umum untuk membaca seluruh persamaan matematis di paruh tengah buku. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 Eq. (1); IEEE Std C37.112-2018.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kemiringan kurva dalam bidang log-log</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pembaca membaca bentuk visual kurva SI, VI, EI, dan LTI ketika diplot bersama pada grafik waktu-arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi skala sumbu: arus (atau M) mendatar logaritmik dan waktu (detik) tegak logaritmik.</li>
    <li>Titik perpotongan antar-kurva ketika disetel memiliki waktu trip sama di satu nilai M tertentu.</li>
    <li>Perubahan bentuk kemiringan: landai (SI), menengah (VI), hingga sangat curam (EI).</li>
    <li>Kesesuaian bentuk kemiringan terhadap karakteristik sekering (fuse) dan kerusakan termal kabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada plot log-log, kemiringan logaritmik kurva didefinisikan sebagai s(M) = d(log t) / d(log M) yang bernilai negatif di seluruh daerah M &gt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua kurva yang berpotongan pada satu titik arus, kurva yang lebih curam berada di atas (lebih lambat) di sisi kiri titik potong dan berada di bawah (lebih cepat) di sisi kanan titik potong.</p>
  <ul>
    <li>Plot minimal tiga titik (M = 2, 5, 10) untuk setiap jenis kurva pada kertas log-log yang sama.</li>
    <li>Tentukan satu titik arus uji acuan dan samakan waktu trip seluruh kurva di titik tersebut.</li>
    <li>Amati perbedaan waktu di M = 2 (arus kecil) dan M = 20 (arus sangat besar) untuk memahami konsekuensi koordinasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika SI, VI, dan EI disetel sama-sama trip pada 0,60 s saat M = 10 (TMS masing-masing 0,20; 0,40; 0,74), maka pada M = 2 kurva EI bekerja paling lambat (19,73 s) dibanding SI (2,01 s).</p>
  <ul>
    <li>Hitung waktu trip SI, VI, dan EI pada M = 20 untuk setting contoh di atas menggunakan persamaan masing-masing.</li>
    <li>Mengapa kemiringan EI sangat cocok bila dipasang di hulu sebuah sekering lebur?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan perangkat lunak plot TCC otomatis seperti ETAP/SKM yang dibahas pada Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi grafis sebelum analisis kuantitatif rinci di Bab 6 dan Bab 7. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 Eq. (1); IEEE Std C37.112-2018.</p>

  </details>

  <details>
  <summary><h3>E. Syarat batas keabsahan model kurva inverse</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah penerapan keliru persamaan IEC/IEEE di luar rentang arus, waktu, maupun asumsi keandalan perangkat yang berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah arus operasi efektif (lazimnya M ≥ 1,05 hingga 1,10 atau 1,20 bergantung standar pabrikan).</li>
    <li>Batas atas linearitas M = 20 atau pemotongan nilai waktu minimum pada rele digital.</li>
    <li>Waktu operasi aktual yang tidak mungkin lebih kecil dari waktu mekanis PMT ditambah waktu proses internal rele.</li>
    <li>Pengaruh saturasi CT yang membuat arus ukur riil menyimpang jauh di bawah arus gangguan primer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona ketidakpastian dekat ambang kerja berada pada 1,0 &lt; M ≤ 1,15 tempat toleransi pengukuran arus dapat menggeser status rele antara bekerja dan tidak bekerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan matematis standar berlaku akurat selama CT belum jenuh, arus berada dalam rentang linear rele, dan frekuensi sistem mendekati nilai nominal.</p>
  <ul>
    <li>Periksa batas arus kerja minimum yang dijamin oleh pabrikan (minimum operate current).</li>
    <li>Uji apakah nilai hitung waktu trip berada di atas waktu intrinsik minimum rele (lazimnya ≥ 0,02–0,04 s).</li>
    <li>Pastikan arus gangguan tertinggi tidak membuat CT jenuh sehingga waktu aktual melambat tak terduga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 20 dan TMS = 0,05, rumus IEC EI menghasilkan t = 0,010 s. Di lapangan, waktu aktual tidak akan kurang dari ~0,025 s karena jeda pemrosesan rele dan kontak keluaran.</p>
  <ul>
    <li>Mengapa rumus SI pada M = 1,02 secara teori menghasilkan angka ratusan detik namun tidak pernah diandalkan untuk koordinasi?</li>
    <li>Sebutkan tiga faktor fisik lapangan yang dapat membuat kurva aktual melambat dari kurva hitung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model fisik saturasi inti besi CT dibahas terperinci di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rambu kehati-hatian sebelum menggunakan rumus detail IEC 60255-151 di Bab 6 hingga Bab 8. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 Eq. (1); IEEE Std C37.112-2018.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Persamaan Kurva IEC 60255-151: Standard Inverse (SI) dan Perilaku Matematisnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas tuntas kurva Standard Inverse (Curve A) menurut IEC 60255-151:2009: persamaan baku, tabel acuan terverifikasi, sensitivitas kemiringan, perhitungan balik TMS, skenario ideal, dan keterbatasannya terhadap sekering.</p>

  <details>
  <summary><h3>A. Persamaan resmi IEC 60255-151:2009 untuk Standard Inverse (SI / Curve A)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan memverifikasi persamaan standar IEC 60255-151:2009 Clause 4.4.1.3 dan Annex A Tabel A.1 untuk kurva Standard Inverse (Normal Inverse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai konstanta baku IEC SI: k = 0,14; α = 0,02; dan c = 0.</li>
    <li>Sinonim sebutan di lapangan: Standard Inverse (SI), Normal Inverse (NI), atau Curve A.</li>
    <li>Makna fisik eksponen sangat kecil (α = 0,02) yang membuat penurunan waktu berlangsung landai.</li>
    <li>Rentang arus kerja normal kurva dari M = 1,05–1,10 sampai M = 20 atau lebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan SI menurut IEC 60255-151:2009: t(I) = TMS × [0,14 / (M^0,02 − 1)], dengan M = I / I_s (M &gt; 1) dan t dalam detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suku M^0,02 dihitung secara presisi tanpa pembulatan dini karena selisih kecil pada angka desimal kelima menggeser hasil bagi secara nyata.</p>
  <ul>
    <li>Tentukan nilai M = I / I_s dari arus gangguan dan setting pickup.</li>
    <li>Hitung nilai M^0,02 menggunakan kalkulator ilmiah atau fungsi logaritma e^(0,02 · ln M).</li>
    <li>Kurangi hasilnya dengan 1, lalu bagi 0,14 dengan selisih tersebut.</li>
    <li>Kalikan dengan TMS aktif untuk mendapatkan waktu operasi akhir t dalam detik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 10 dan TMS = 1,0: 10^0,02 = 1,047129 sehingga t = 0,14 / 0,047129 = 2,971 s. Pada TMS = 0,10, waktu operasi menjadi 0,297 s.</p>
  <ul>
    <li>Hitung waktu trip SI pada M = 3 dan TMS = 0,25 lalu cocokkan dengan nilai dasar M = 3 pada tabel referensi.</li>
    <li>Tunjukkan besarnya galat persen bila seseorang membulatkan 10^0,02 menjadi 1,047 saja.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kurva Standard Inverse IEC 60255-151; kurva VI dan EI dikupas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan hitung bagi tabel kurva SI di Bab 6.B dan studi koordinasi dasar penyulang di Bab 15.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

  <details>
  <summary><h3>B. Tabel acuan waktu operasi SI untuk berbagai nilai M dan TMS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel verifikasi cepat kurva SI agar pembaca memiliki patokan numerik saat memeriksa perhitungan manual maupun hasil uji injeksi sekunder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik acuan TMS = 1,0: M=1,2 (38,324 s); M=1,5 (17,194 s); M=2 (10,029 s); M=3 (6,302 s).</li>
    <li>Titik acuan menengah TMS = 1,0: M=5 (4,280 s); M=7 (3,528 s); M=10 (2,971 s).</li>
    <li>Titik acuan arus tinggi TMS = 1,0: M=15 (2,516 s); M=20 (2,267 s).</li>
    <li>Cara membaca proporsionalitas linear: nilai untuk TMS sebarang diperoleh cukup dengan mengalikan angka kolom TMS = 1,0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu operasi dasar t_base(M) adalah waktu trip pada TMS = 1,0 sehingga untuk setiap nilai TMS berlaku t(M, TMS) = TMS × t_base(M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesalahan tabel daring tak resmi kerap muncul (misal mencantumkan 3,02 s pada M = 10); verifikasi langsung memakai rumus asli wajib dilakukan sebelum penyusunan lembar setting.</p>
  <ul>
    <li>Pilih baris M terdekat atau hitung langsung dengan persamaan baku bila M berada di antara titik tabel.</li>
    <li>Kalikan t_base dengan TMS untuk memperoleh waktu target.</li>
    <li>Bandingkan hasil uji lapangan terhadap angka tabel terverifikasi dalam batas toleransi kelas IEC 60255-151.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk TMS = 0,40 dan M = 5: t = 0,40 × 4,280 = 1,712 s.</p>
  <ul>
    <li>Verifikasi bahwa waktu trip SI pada M = 15 dan TMS = 0,20 adalah 0,503 s.</li>
    <li>Jelaskan mengapa rasio waktu M=2 terhadap M=20 untuk kurva SI hanya sekitar 4,42 kali.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel kurva IEEE Moderately Inverse (dibahas di Bab 9.B).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan verifikasi uji lapangan pada Bab 19.C. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas kurva SI di daerah arus rendah versus daerah arus tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perbedaan laju perubahan waktu kurva SI ketika arus berubah di sekitar pickup dibanding saat arus gangguan sangat besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan sangat curam di wilayah M = 1,2–2,0 akibat penyebut (M^0,02 − 1) mendekati nol.</li>
    <li>Perilaku relatif mendatar di wilayah M = 10–20 dibandingkan kurva VI maupun EI.</li>
    <li>Alasan perubahan impedansi sumber gardu (beban puncak vs rendah) hanya sedikit mengganggu koordinasi SI.</li>
    <li>Kelemahan waktu trip SI yang tetap lambat saat menghadapi gangguan hubung singkat dekat gardu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas relatif didefinisikan sebagai |(Δt / t) / (ΔM / M)|, menunjukkan berapa persen waktu trip berubah untuk setiap persen kenaikan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat landai di arus tinggi membuat kurva SI tangguh untuk sistem yang variasi arus gangguannya sedang namun kurang optimal bila digabung dengan sekering.</p>
  <ul>
    <li>Bandingkan selisih waktu antara M = 1,2 dan M = 2,0 terhadap selisih waktu antara M = 10 dan M = 20.</li>
    <li>Periksa efek kenaikan arus 10% pada titik M = 1,5 dibanding titik M = 10.</li>
    <li>Gunakan temuan ini untuk memutuskan apakah elemen seketika (50) perlu ditambahkan di atas kurva SI.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TMS = 1,0, lonjakan arus dari M = 1,2 ke M = 2,0 memangkas waktu 38,324 s ke 10,029 s (turun 73,8%), sedangkan lonjakan serupa dari M = 10 ke M = 20 hanya memangkas 2,971 s ke 2,267 s (turun 23,7%).</p>
  <ul>
    <li>Hitung persentase penurunan waktu SI saat M naik dari 5 ke 10.</li>
    <li>Jelaskan mengapa margin selektivitas antar-rele SI relatif stabil meski arus gangguan bergeser akibat perubahan konfigurasi trafo.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemodelan stabilitas frekuensi jaringan selama gangguan berlangsung.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemilihan kurva antara SI (Bab 6) dan VI/EI (Bab 7). <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan balik TMS dari target waktu operasi SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyelesaian aljabar terbalik untuk memperoleh nilai TMS ketika arus gangguan dan waktu trip yang diinginkan sudah diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus balik TMS = t_target × (M^0,02 − 1) / 0,14.</li>
    <li>Penanganan pembulatan TMS ke langkah resolusi perangkat keras (0,01 atau 0,025 atau 0,05).</li>
    <li>Pengecekan batas bawah TMS (lazimnya 0,05) dan batas atas (lazimnya 1,0–1,5).</li>
    <li>Evaluasi waktu trip aktual setelah TMS dibulatkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TMS_calc = t_target / t_base(M) = t_target × (M^0,02 − 1) / 0,14.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila TMS hasil hitung lebih kecil dari batas minimum perangkat keras rele, pilihan yang tepat adalah menaikkan pickup (jika sensitivitas masih aman) atau berpindah ke karakteristik kurva lain.</p>
  <ul>
    <li>Tentukan arus gangguan titik koordinasi dan hitung nilai M = I / I_s.</li>
    <li>Tetapkan t_target = t_hilir + Δt pada arus gangguan tersebut.</li>
    <li>Hitung TMS_calc lalu bulatkan ke atas ke kelipatan langkah setting terdekat agar margin Δt tidak berkurang.</li>
    <li>Hitung ulang t_actual memakai TMS yang telah dibulatkan dan catat selisihnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Target t = 0,60 s pada M = 10 dengan kurva SI menghasilkan TMS_calc = 0,60 / 2,9706 = 0,2020. Jika dibulatkan ke 0,20 waktu menjadi 0,594 s; jika harus menjaga margin ketat, bulatkan ke 0,21 (0,624 s).</p>
  <ul>
    <li>Hitung TMS kurva SI untuk mencapai t_target = 0,80 s pada M = 7, lalu bulatkan ke langkah 0,05 terdekat ke atas.</li>
    <li>Mengapa dalam koordinasi hulu-hilir pembulatan ke atas lebih aman dibanding ke bawah?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perhitungan TMS untuk satu titik; koordinasi multi-bus diuraikan di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada perhitungan TMS kurva VI/EI di Bab 7.D dan Bab 12.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

  <details>
  <summary><h3>E. Peran kurva SI pada sistem dengan arus gangguan didominasi impedansi sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tipe jaringan distribusi dan gardu yang paling diuntungkan oleh pemakaian kurva Standard Inverse.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri sistem dengan variasi arus gangguan kecil sepanjang penyulang pendek hingga sedang.</li>
    <li>Keunggulan SI ketika koordinasi melibatkan beberapa rele OCR elektromekanik dan digital seri.</li>
    <li>Kesesuaian SI pada proteksi gangguan tanah (51N) berimpedansi tahanan netral tetap (NGR).</li>
    <li>Situasi saat SI justru gagal mengamankan kabel dibanding VI atau EI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan yang ditanahkan melalui tahanan netral (NGR), arus gangguan tanah maksimum hampir konstan di seluruh panjang penyulang karena didominasi R_NGR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dominasi impedansi sumber membuat arus gangguan pangkal dan ujung tidak terpaut jauh, sehingga kecuraman sedang kurva SI menjaga selektivitas dengan baik.</p>
  <ul>
    <li>Evaluasi rasio R_f = I_f,max / I_f,min pada penyulang yang sedang dikaji.</li>
    <li>Untuk gangguan tanah dengan NGR, periksa apakah arus gangguan ujung ≥ 80% arus gangguan pangkal.</li>
    <li>Pilih SI jika keseragaman margin waktu di seluruh rentang arus lebih penting daripada pemutusan super cepat di arus puncak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang 20 kV dengan NGR 40 Ω membatasi arus gangguan tanah sekitar 288 A di pangkal dan ~275 A di ujung; kurva SI mudah dikoordinasikan tanpa waktu trip melompat ekstrem.</p>
  <ul>
    <li>Mengapa kurva SI populer sebagai pilihan awal (default) pada hampir semua gardu distribusi 20 kV?</li>
    <li>Sebutkan satu contoh jaringan tempat kurva SI lebih buruk kinerjanya daripada Extremely Inverse.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rancangan sistem pentanahan NGR sendiri tidak diulas di sini melainkan merujuk pada rumpun Pembumian dan Proteksi Petir.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke aplikasi 51N pada Bab 18.A dan penyulang distribusi di Bab 15.A. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

  <details>
  <summary><h3>F. Keterbatasan kurva SI saat berhadapan dengan sekering (fuse) dan cold load pickup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan batas keandalan kurva SI ketika harus berkoordinasi dengan sekering tegangan menengah atau beban berarus asut tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan mencolok kemiringan antara sekering lebur (sangat curam, mendekati I²·t) dan kurva SI (landai).</li>
    <li>Risiko persilangan (crossing) kurva SI dengan kurva total clearing fuse bila arus gangguan tinggi.</li>
    <li>Kerentanan trip palsu pada SI ketika beban dingin (cold load pickup) menyala serentak sesudah pemadaman lama.</li>
    <li>Alasan beralih ke kurva VI atau EI pada kondisi beban berkarakteristik I²·t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karakteristik lebur sekering mengikuti hubungan mendekati I²·t = konstan (kemiringan log-log ≈ −2), jauh lebih curam daripada SI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyelaraskan kurva landai (SI) di hulu kurva curam (fuse) memaksa TMS dinaikkan tinggi sehingga waktu trip di arus sedang menjadi terlalu lambat.</p>
  <ul>
    <li>Tumpangkan kurva SI terhadap kurva minimum melting dan total clearing fuse pada satu bidang log-log.</li>
    <li>Periksa titik ketika kurva SI mulai mendekati atau memotong kurva total clearing fuse.</li>
    <li>Jika titik potong terjadi dalam rentang arus gangguan nyata, ganti kurva rele ke VI atau EI.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Fuse 63 A yang putus pada 0,10 s saat arus 1200 A tidak dapat dilindungi baik oleh SI karena SI butuh waktu lambat di arus 400 A agar tetap di atas kurva fuse pada 1200 A.</p>
  <ul>
    <li>Gambarkan secara konseptual mengapa kurva SI dan kurva fuse cenderung saling memotong di sisi kanan grafik.</li>
    <li>Sebutkan dua beban rumah tangga atau industri yang menciptakan lonjakan cold load pickup.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Studi lengkap koordinasi fuse-saving dan fuse-blowing pada jaringan distribusi dibahas di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama mempelajari kurva Very Inverse dan Extremely Inverse pada Bab 7. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 4.4.1.3 & Annex A Table A.1 (Curve A — Standard Inverse).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kurva Very Inverse (VI) dan Extremely Inverse (EI) IEC 60255-151</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tuntas dua kurva ber-kemiringan curam dalam IEC 60255-151:2009—Very Inverse (Curve B) dan Extremely Inverse (Curve C)—mencakup rumus, perbandingan terhadap SI, perhitungan balik TMS, kecocokan dengan sekering, dan risiko persilangan kurva.</p>

  <details>
  <summary><h3>A. Persamaan resmi Very Inverse (VI / Curve B) IEC 60255-151:2009</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan rumus baku, konstanta, dan sifat fisis kurva Very Inverse sebagai jembatan kemiringan antara SI dan EI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku IEC VI: k = 13,5; α = 1,0; dan c = 0.</li>
    <li>Kemudahan perhitungan manual karena penyebut linear (M − 1) tanpa pangkat pecahan.</li>
    <li>Peningkatan kecuraman respons waktu terhadap arus gangguan besar dibanding kurva SI.</li>
    <li>Aplikasi utama VI pada saluran panjang yang arus gangguannya turun tajam terhadap jarak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan VI menurut IEC 60255-151:2009: t(I) = TMS × [13,5 / (M − 1)], dengan M = I / I_s (M &gt; 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat nilai M berlipat ganda di daerah M besar, waktu operasi VI hampir berbanding terbalik sebanding dengan M (mendekati t ∝ 1/M).</p>
  <ul>
    <li>Hitung rasio M = I / I_s pada titik gangguan.</li>
    <li>Kurangi M dengan 1, lalu bagi 13,5 dengan selisih tersebut.</li>
    <li>Kalikan dengan TMS aktif untuk mendapatkan waktu operasi t dalam detik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TMS = 1,0: M = 2 memberi 13,500 s; M = 5 memberi 3,375 s; M = 10 memberi 1,500 s; dan M = 20 memberi 0,711 s. Rasio waktu M=2 terhadap M=20 mencapai 19,0 kali.</p>
  <ul>
    <li>Hitung waktu trip VI pada M = 4 dan TMS = 0,30 tanpa kalkulator ilmiah.</li>
    <li>Mengapa rumus VI jauh lebih mudah diperiksa di lapangan dibanding rumus SI?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengupas kurva IEC VI; kurva IEEE VI yang menggunakan p = 2 dibahas di Bab 9.C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan langsung dengan kurva SI (Bab 6.A) dan EI (Bab 7.B). <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>B. Persamaan resmi Extremely Inverse (EI / Curve C) IEC 60255-151:2009</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan rumus baku Extremely Inverse yang kemiringannya mendekati karakteristik termal I²·t konduktor dan sekering lebur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku IEC EI: k = 80; α = 2,0; dan c = 0.</li>
    <li>Kesesuaian bentuk kurva EI dengan persamaan kerusakan termal kabel serta kurva lebur sekering.</li>
    <li>Sifat sangat lambat pada arus berlebih kecil (membantu menahan cold load pickup dan starting motor).</li>
    <li>Sifat sangat cepat memutus pada gangguan hubung singkat arus besar di dekat sumber.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan EI menurut IEC 60255-151:2009: t(I) = TMS × [80 / (M² − 1)], dengan M = I / I_s (M &gt; 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk M ≥ 5, suku pengurang 1 menjadi kecil dibandingkan M² sehingga kurva EI mengikuti pendekatan I²·t ≈ konstan.</p>
  <ul>
    <li>Kuadratkan nilai M terlebih dahulu, kemudian kurangi dengan 1.</li>
    <li>Bagi konstanta 80 dengan hasil (M² − 1).</li>
    <li>Kalikan dengan TMS untuk memperoleh waktu operasi akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TMS = 1,0: M = 2 memberi 26,667 s; M = 3 memberi 10,000 s; M = 5 memberi 3,333 s; M = 10 memberi 0,808 s; dan M = 20 memberi 0,201 s.</p>
  <ul>
    <li>Hitung waktu trip EI pada M = 8 dan TMS = 0,50.</li>
    <li>Bandingkan rasio penurunan waktu antara M = 2 dan M = 20 pada kurva EI (~132,7 kali) terhadap kurva SI (~4,42 kali).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas IEC EI; kurva IEEE EI diuraikan terpisah di Bab 9.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar koordinasi dengan sekering (Bab 7.E) dan beban inrush/cold load (Bab 11.D). <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan kuantitatif SI, VI, dan EI pada titik uji seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketiga kurva utama IEC 60255-151 secara berdampingan pada dua kondisi: TMS sama dan waktu target sama pada M = 10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada TMS = 0,10 dan M = 10: SI = 0,297 s; VI = 0,150 s; EI = 0,081 s.</li>
    <li>Pada TMS = 1,0 dan M = 2: SI = 10,029 s; VI = 13,500 s; EI = 26,667 s.</li>
    <li>Pada TMS = 1,0 dan M = 20: SI = 2,267 s; VI = 0,711 s; EI = 0,201 s.</li>
    <li>Interpretasi keputusan saat seluruh kurva disamakan waktu tripnya di satu titik koordinasi arus menengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi waktu pada M_ref = 10 dilakukan dengan menyetel TMS_kurva = t_ref / t_base(10), sehingga ketiga kurva berpotongan tepat di (M = 10, t = t_ref).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sebelah kiri titik potong (M &lt; 10), urutan dari terlambat ke tercepat adalah EI → VI → SI. Di sebelah kanan titik potong (M &gt; 10), urutannya terbalik menjadi SI → VI → EI.</p>
  <ul>
    <li>Susun tabel nilai M = 2, 5, 10, dan 20 untuk ketiga kurva pada TMS = 1,0.</li>
    <li>Hitung faktor normalisasi masing-masing kurva agar t(10) = 0,60 s.</li>
    <li>Bandingkan energi termal relatif I²·t pada M = 20 guna menilai keuntungan pemakaian EI.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar t = 0,60 s di M = 10, dipakai TMS SI = 0,202; VI = 0,400; EI = 0,7425. Pada M = 20, waktu trip masing-masing menjadi SI = 0,458 s, VI = 0,284 s, dan EI = 0,149 s.</p>
  <ul>
    <li>Hitung waktu trip ketiga kurva yang dinormalisasi di atas ketika arus turun ke M = 2.</li>
    <li>Jika energi gangguan sebanding dengan t pada arus tetap, berapa persen energi termal yang dihemat EI dibanding SI pada M = 20?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya mencakup kurva standar IEC tanpa suku c &gt; 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan kuantitatif utama saat memilih jenis kurva di Bab 15 dan Bab 16. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan balik TMS untuk kurva VI dan EI beserta batas praktiknya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan aljabar balik guna mencari TMS yang tepat untuk kurva VI dan EI sekaligus memeriksa kelayakan langkah pengaturannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus balik VI: TMS = t_target × (M − 1) / 13,5.</li>
    <li>Rumus balik EI: TMS = t_target × (M² − 1) / 80.</li>
    <li>Kecenderungan nilai TMS kurva EI tampak jauh lebih besar dari SI pada arus tinggi.</li>
    <li>Pemeriksaan waktu trip minimum pada arus gangguan puncak agar tidak melampaui batas fisik PMT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TMS_VI = t_target · (M − 1) / 13,5 dan TMS_EI = t_target · (M² − 1) / 80.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena nilai t_base EI kecil di M besar, TMS EI yang diperlukan dapat mendekati 0,7–1,0; sebaliknya pada arus kecil (M = 2) nilai TMS yang sama menghasilkan waktu sangat panjang.</p>
  <ul>
    <li>Tentukan M di titik koordinasi utama dan waktu target t_target.</li>
    <li>Hitung TMS sesuai kurva yang dipilih lalu periksa rentang setting maksimum rele.</li>
    <li>Verifikasi waktu trip di M_min (ujung saluran) tidak terlalu lambat hingga merusak isolasi, dan di M_max tidak lebih cepat dari margin hilir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Target t = 0,50 s pada M = 10: untuk VI dibutuhkan TMS = 0,50 × 9 / 13,5 = 0,333 (bulat ke 0,34 → 0,510 s); untuk EI dibutuhkan TMS = 0,50 × 99 / 80 = 0,619 (bulat ke 0,62 → 0,501 s).</p>
  <ul>
    <li>Hitung TMS kurva EI untuk target t = 0,40 s pada M = 6.</li>
    <li>Periksa waktu trip pada M = 2 jika TMS EI = 0,62, dan bahas apakah waktu tersebut masih masuk akal untuk gangguan ujung saluran.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode optimasi numerik multi-variabel untuk ratusan rele.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali dalam pemilihan TMS berbasis batas termal di Bab 12. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>E. Kesesuaian VI dan EI pada jaringan ber-sekering dan saluran distribusi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi jaringan yang secara alami cocok memakai kurva Very Inverse maupun Extremely Inverse.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan VI pada saluran panjang tempat rasio I_f,max / I_f,min bernilai sedang hingga besar.</li>
    <li>Pemanfaatan EI pada penyulang distribusi perumahan dan industri yang dipenuhi sekering cut-out.</li>
    <li>Kemampuan EI memberi ruang koordinasi dengan recloser yang memakai profil lengkung curam.</li>
    <li>Alasan saluran dengan variasi impedansi tinggi terbantu oleh kemiringan tajam VI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sekering lebur kelas K maupun T memiliki kemiringan waktu-arus yang sangat curam di daerah lebur cepat sehingga sejajar dengan kurva IEC EI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memilih EI di hulu sekering memungkinkan margin waktu tetap konsisten di sepanjang pita arus gangguan tanpa memperlambat pemutusan gangguan pangkal.</p>
  <ul>
    <li>Ukur rasio arus gangguan maksimum di pangkal terhadap minimum di ujung penyulang.</li>
    <li>Periksa apakah proteksi hilir menggunakan sekering lebur, rele kurva curam, atau rele SI.</li>
    <li>Pilih VI bila hilir berupa OCR dengan penurunan arus sedang; pilih EI bila hilir berupa sekering atau beban dingin berat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang pedesaan 20 kV sepanjang 18 km memiliki gangguan pangkal 4500 A dan ujung 750 A (rasio 6:1) dengan banyak cabang ber-fuse; kurva EI menjaga selektivitas cabang sambil memutus cepat gangguan pangkal.</p>
  <ul>
    <li>Mengapa mencampur rele EI di hulu dengan rele SI di hilir bisa berbahaya pada arus gangguan rendah?</li>
    <li>Sebutkan dua keuntungan pemakaian kurva VI dibanding SI pada jaringan distribusi industri berbeban motor besar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva TCC khusus pabrikan fuse (S&amp;C, Cooper) secara rinci yang berada di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rekomendasi aplikasi penyulang di Bab 15.A dan proteksi beban inrush di Bab 16.B. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>F. Risiko salah pilih kurva: perpotongan tersembunyi di daerah arus kecil atau besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan cara mendeteksi risiko persilangan kurva ketika dua tingkatan proteksi memakai keluarga kurva IEC yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya menempatkan kurva lebih curam (EI) di hilir kurva landai (SI) tanpa verifikasi rentang arus rendah.</li>
    <li>Bahaya menempatkan kurva landai (SI) di hulu kurva curam (EI) pada gangguan arus tinggi.</li>
    <li>Kewajiban menguji margin selektivitas di minimal dua titik ekstrim: I_f,min dan I_f,max.</li>
    <li>Cara memperbaiki persilangan kurva: menyamakan keluarga kurva atau menaikkan pickup/TMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat bebas persilangan antara rele hulu (u) dan hilir (d) adalah t_u(I) − t_d(I) ≥ Δt untuk seluruh nilai I dalam rentang I_f,min ≤ I ≤ I_f,max.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pengecekan di satu titik arus saja tidak pernah cukup apabila kurva hulu dan hilir memiliki eksponen α yang berbeda.</p>
  <ul>
    <li>Identifikasi jenis kurva dan pickup rele hulu serta rele hilir.</li>
    <li>Hitung Δt = t_u − t_d pada arus gangguan terkecil dan terbesar zona tumpang tindih.</li>
    <li>Jika salah satu ujung memberi Δt &lt; Δt_min, samakan jenis kurva atau tambahkan batas definite-time.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila rele hulu SI disetel t = 0,80 s di I = 3000 A dan rele hilir EI disetel t = 0,40 s di I = 3000 A, keduanya terlihat rapi di 3000 A. Namun di I = 900 A kurva EI hilir melambat tajam melampaui kurva SI hulu sehingga rele hulu trip duluan.</p>
  <ul>
    <li>Hitung titik arus ketika kurva hulu dan hilir bersilang jika hulu memakai SI dan hilir memakai EI dengan pickup sama.</li>
    <li>Mengapa aturan praktis di banyak utilitas mewajibkan satu penyulang memakai keluarga kurva yang seragam?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pencegahan persilangan dua tingkatan OCR; analisis multi-tingkat ada di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kewaspadaan teknis sebelum mempelajari kurva LTI (Bab 8) dan IEEE (Bab 9). <strong>Sumber:</strong> IEC 60255-151:2009 Annex A Table A.1 (Curve B — Very Inverse & Curve C — Extremely Inverse).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kurva Long-Time Inverse (LTI) dan Karakteristik Short-Time Khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kurva Long-Time Inverse untuk aplikasi tunda panjang (motor asut berat dan SBEF), kurva Short-Time Inverse khusus, kurva warisan (legacy), serta teknik pemotongan batas waktu minimum/maksimum pada kurva IDMT.</p>

  <details>
  <summary><h3>A. Persamaan dan konstanta Long-Time Inverse (LTI) IEC 60255-151</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan kurva Long-Time Inverse (LTI) yang memiliki waktu operasi jauh lebih panjang untuk proteksi beban lebih dan gangguan tanah tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku LTI: k = 120; α = 1,0; dan c = 0.</li>
    <li>Perbandingan langsung skala waktu LTI (k = 120) terhadap VI (k = 13,5): tepat 8,89 kali lebih lambat pada M yang sama.</li>
    <li>Alasan pemakaian LTI pada jaringan dengan arus gangguan tanah kecil atau motor berwaktu asut panjang.</li>
    <li>Perbedaan penamaan pabrikan antara Long-Time Inverse dan Long-Time Standby Earth Fault.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan LTI: t(I) = TMS × [120 / (M − 1)], dengan M = I / I_s (M &gt; 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meski bentuk kemiringannya identik dengan VI (eksponen α = 1), konstanta k yang besar memberi ruang tunda hingga puluhan detik tanpa membutuhkan TMS berlebihan.</p>
  <ul>
    <li>Gunakan persamaan LTI ketika target waktu trip berada di rentang 5 hingga 60 detik pada arus gangguan menengah.</li>
    <li>Hitung rasio M seperti pada kurva VI, lalu kalikan 120 / (M − 1) dengan TMS.</li>
    <li>Periksa kesesuaian daya tahan termal peralatan terhadap waktu tunda panjang tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TMS = 1,0: M = 2 memberi 120,000 s; M = 5 memberi 30,000 s; M = 10 memberi 13,333 s; dan M = 20 memberi 6,316 s. Pada TMS = 0,10 dan M = 10 hasilnya 1,333 s.</p>
  <ul>
    <li>Hitung waktu trip LTI pada M = 5 dan TMS = 0,50.</li>
    <li>Buktikan secara aljabar bahwa perbandingan waktu LTI terhadap VI selalu konstan sebesar 120 / 13,5 = 8,889.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kurva thermal overload IEC 60255-149 (kode 49) yang memodelkan konstanta pemanasan eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada proteksi motor asut berat di Bab 17.B. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A (Long-Time Inverse & karakteristik khusus pabrikan).</p>

  </details>

  <details>
  <summary><h3>B. Aplikasi LTI pada proteksi gangguan tanah cadangan dan motor ber-inersi tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan situasi rekayasa spesifik ketika kurva SI maupun EI tidak memadai karena waktu operasinya terlalu cepat pada arus menengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan LTI pada proteksi Standby Earth Fault (SBEF) untuk transformator ber-pentanahan tahanan.</li>
    <li>Pemanfaatan LTI untuk memberi kesempatan motor ber-inersi tinggi (kipas boiler, penggilingan) menyelesaikan starting 15–25 detik.</li>
    <li>Keunggulan menjaga nilai TMS di rentang tengah (0,2–0,8) alih-alih memaksa TMS &gt; 2,0 pada kurva SI.</li>
    <li>Kewaspadaan terhadap waktu pemutusan berlebih bila terjadi hubung singkat fasa-tanah solid.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu asut motor t_start adalah durasi sejak motor diberi tegangan hingga arus turun mendekati arus nominal I_n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pengamanan motor menuntut t_relay(I_start) &gt; t_start ditambah margin keamanan, namun tetap berada di bawah batas waktu macet rotor (locked-rotor withstand time).</p>
  <ul>
    <li>Plot titik arus asut (I_start, t_start) dan titik batas macet rotor panas pada sumbu log-log.</li>
    <li>Uji apakah kurva LTI berada di antara kedua titik tersebut dengan TMS dalam rentang standar rele.</li>
    <li>Pastikan terdapat elemen high-set 50 yang terpisah untuk memutus hubung singkat terminal motor secara cepat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 6,6 kV berarus asut M = 5,0 selama 12 s memerlukan t_op sekitar 15 s. Kurva LTI cukup memakai TMS = 0,50 (15,0 s), sedangkan SI terpaksa dinaikkan hingga TMS ≈ 3,45 (di luar batas banyak rele).</p>
  <ul>
    <li>Jelaskan risiko termal bila kurva LTI dipasang pada kabel penyulang tanpa pendamping elemen 50/51 biasa.</li>
    <li>Pada proteksi SBEF trafo dengan NGR, mengapa pemutusan lambat 5–10 s justru dipilih?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Proteksi lengkap motor termasuk 49 (thermal) dan 46 (unbalance) disinggung ringkas di Bab 17 tanpa detail penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi studi aplikasi motor pada Bab 17.B. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A (Long-Time Inverse & karakteristik khusus pabrikan).</p>

  </details>

  <details>
  <summary><h3>C. Kurva Short-Time Inverse (STI) khusus pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal variasi kurva berwaktu pendek yang tersedia di sejumlah rele numerik untuk proteksi cepat di dekat rel daya atau cadangan sekunder.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum kurva Short-Time Inverse (misal k = 0,05; α = 0,04) yang tidak termasuk tiga kurva inti IEC.</li>
    <li>Kegunaan STI ketika proteksi hulu tidak dapat menerima waktu tunda panjang.</li>
    <li>Perbedaan mencolok antara STI pabrikan satu dengan pabrikan lainnya karena belum sepenuhnya diseragamkan di Annex A IEC.</li>
    <li>Kewajiban mencantumkan rumus eksplisit pabrikan dalam lembar setting bila memakai STI.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Short-Time Inverse umumnya memakai bentuk IEC k / (M^α − 1) dengan konstanta k kecil sehingga waktu trip berada di kisaran 0,05–0,50 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemakaian kurva non-standar lintas pabrikan memperumit pemeliharaan dan penggantian rele di masa depan.</p>
  <ul>
    <li>Salin rumus persis dari manual teknis pabrikan saat merancang kurva STI.</li>
    <li>Uji kesesuaian waktu pada minimal tiga nilai M sebelum menerapkannya di sistem nyata.</li>
    <li>Hindari pemakaian STI jika kurva SI/VI dengan TMS rendah sudah memenuhi batas waktu gardu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva STI contoh k = 0,05 dan α = 0,04 di M = 10 dan TMS = 1,0: t = 0,05 / (10^0,04 − 1) = 0,518 s — hampir enam kali lebih cepat dari SI TMS = 1,0.</p>
  <ul>
    <li>Verifikasi angka 0,518 s pada contoh di atas dengan menghitung 10^0,04 terlebih dahulu.</li>
    <li>Mengapa standar dokumentasi gardu melarang menulis label 'STI' tanpa melampirkan rumus pabrikan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas semua varian kurva RI elektromekanik tua secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca saat menemui pilihan menu kurva tambahan di perangkat uji Bab 19. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A (Long-Time Inverse & karakteristik khusus pabrikan).</p>

  </details>

  <details>
  <summary><h3>D. Kurva RI (Inverse-Time untuk rele elektromekanik khusus) dan kurva khusus utilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan keberadaan kurva warisan (legacy) seperti RI dan kurva RXIDG yang masih ditemui pada instalasi lama di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri persamaan RI yang tidak mengikuti bentuk sederhana k / (M^α − 1).</li>
    <li>Alasan rele numerik modern menyediakan emulasi kurva legacy untuk memudahkan retrofit satu unit di panel lama.</li>
    <li>Risiko salah memadankan kurva RI dengan SI saat mengganti sebagian rele di satu gardu.</li>
    <li>Pentingnya audit lembar setting eksisting sebelum proyek peremajaan proteksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva RI standar lama dinyatakan oleh t = 1 / [0,339 − (0,236 / M)] × K (K = pengali waktu) untuk M terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan legacy memiliki domain berbatas bawah lebih tinggi dari 1,0; perhitungan di luar batas manual pabrikan tidak berlaku.</p>
  <ul>
    <li>Identifikasi apakah gardu yang diuji masih menyimpan rele elektromekanik tua.</li>
    <li>Jika mengganti satu unit saja, periksa opsi emulasi kurva legacy pada rele numerik pengganti.</li>
    <li>Bila seluruh penyulang diremajakan sekaligus, migrasikan seluruhnya ke standar IEC 60255-151 atau IEEE C37.112.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyek penggantian satu panel penyulang lama ber-kurva RI, menyetel rele baru dengan kurva SI tanpa cek plot TCC dapat memicu persilangan waktu pada arus gangguan rendah.</p>
  <ul>
    <li>Sebutkan keuntungan dan kerugian mengemulasi kurva lama dibanding migrasi penuh ke IEC SI/VI/EI.</li>
    <li>Mengapa pengecekan rasio I_reset / I_pickup tetap wajib saat melakukan retrofit rele lama ke digital?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya sebagai pengenalan identifikasi di lapangan, bukan panduan merancang ulang rele elektromekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan varian kurva sebelum memasuki standar Amerika Utara IEEE C37.112 pada Bab 9. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A (Long-Time Inverse & karakteristik khusus pabrikan).</p>

  </details>

  <details>
  <summary><h3>E. Penggabungan karakteristik waktu tetap sebagai batas atas atau bawah kurva inverse</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan praktik menggabungkan kurva LTI/IDMT dengan pemotong waktu tetap (definite-time capping) agar perilaku tetap terkendali di ujung kurva.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep minimum definite time (t_min) agar kurva tidak bekerja terlalu cepat saat gangguan sangat dekat.</li>
    <li>Konsep maximum definite time (t_max) untuk membatasi lamanya pemutusan gangguan arus kecil di ujung saluran.</li>
    <li>Diagram bentuk kurva hibrida IDMT + DT pada layar pengaturan rele modern.</li>
    <li>Kesesuaian fitur ini terhadap batas ketahanan termal dan koordinasi gardu induk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva IDMT berbatas waktu memenuhi t_eff(I) = max(t_min, min(t_max, t_IDMT(I))) untuk I &gt; I_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penambahan t_min efektif mencegah salah trip pada transien puncak tanpa mengubah koordinasi di rentang arus gangguan sedang.</p>
  <ul>
    <li>Periksa waktu trip kurva inverse pada I_f,min; jika melebihi batas termal, tetapkan batas t_max.</li>
    <li>Periksa waktu trip pada I_f,max; jika terlalu dekat dengan waktu rele hilir, sisipkan t_min.</li>
    <li>Catat kedua nilai batas secara eksplisit dalam lembar setting.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva SI yang memakan waktu 4,2 s di arus gangguan sangat rendah dapat dibatasi t_max = 2,5 s sehingga tetap memutus gangguan impedansi tinggi sebelum kabel memanas berlebih.</p>
  <ul>
    <li>Gambarkan sketsa sederhana kurva EI yang dipotong pada t_min = 0,20 s dan t_max = 5,0 s.</li>
    <li>Jelaskan risiko memasang t_max terlalu rendah hingga menyentuh durasi cold load pickup.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas logika blok terprogram khusus (PLC/PSL) di dalam rele digital yang masuk Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan keluarga kurva IEC dan membuka kajian kurva IEEE C37.112 di Bab 9. <strong>Sumber:</strong> IEC 60255-151:2009 Annex A (Long-Time Inverse & karakteristik khusus pabrikan).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Karakteristik IEEE C37.112: Kurva MI, VI, dan EI serta Perbandingan terhadap IEC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas keluarga kurva standar Amerika Utara IEEE C37.112-2018 (MI, VI, EI), menekankan peran floor term B dan jebakan eksponen pada VI, membandingkannya terhadap IEC 60255-151, serta menjelaskan verifikasi skala TD antar-pabrikan.</p>

  <details>
  <summary><h3>A. Bentuk umum persamaan IEEE C37.112-2018 dan peran konstanta lantai B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan standar kurva arus lebih Amerika Utara IEEE C37.112-2018 beserta perbedaan mendasar dari IEC 60255-151.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur persamaan resmi t(I) = TD × [A / (M^p − 1) + B] pada IEEE C37.112-2018.</li>
    <li>Makna fisik konstanta positif B (floor term) sebagai sisa waktu asimtotik saat M membesar.</li>
    <li>Perbedaan penamaan pengali waktu: Time Dial (TD) pada IEEE versus TMS pada IEC.</li>
    <li>Catatan perbedaan skala TD antar-pabrikan (misal normalisasi TD/7 pada beberapa rele lama).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada IEEE C37.112-2018, waktu operasi memenuhi t(I) = TD × [A / (M^p − 1) + B] untuk M &gt; 1, dengan A, B, p konstanta positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keberadaan B &gt; 0 mencerminkan karakter fisik piringan induksi elektromekanik yang kejenuhan fluksnya mencegah waktu operasi menyentuh nol di arus tinggi.</p>
  <ul>
    <li>Pastikan standar kurva pada dokumen proyek memang IEEE C37.112 (bukan IEC).</li>
    <li>Periksa manual pabrikan rele untuk memastikan apakah skala TD dipakai langsung (1–15) atau dibagi faktor tertentu (misal TD/7).</li>
    <li>Hitung suku A / (M^p − 1), tambahkan B, lalu kalikan dengan TD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M → ∞, kurva IEEE VI tetap memiliki batas lantai sebesar TD × 0,4910 s, sedangkan kurva IEC VI secara matematis menuju nol detik.</p>
  <ul>
    <li>Mengapa mencampur konstanta IEC ke rumus IEEE atau sebaliknya menimbulkan galat fatal pada waktu trip?</li>
    <li>Sebutkan fungsi praktis batas lantai B &gt; 0 terhadap selektivitas arus gangguan sangat besar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengupas bentuk kurva arus lebih IEEE C37.112; aturan instalasi NEC/ANSI lain tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan fundamental antar-standar yang diawali di Bab 5.C. <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>B. Kurva IEEE Moderately Inverse (MI) dan perbandingannya terhadap IEC SI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan konstanta resmi dan perilaku numerik kurva IEEE Moderately Inverse (MI).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku IEEE MI: A = 0,0515; B = 0,1140; dan p = 0,02.</li>
    <li>Kesamaan eksponen p = 0,02 dengan IEC SI namun berbeda jauh pada konstanta skala A dan floor term B.</li>
    <li>Nilai cek TD = 1,0: M=2 (3,803 s); M=5 (1,688 s); M=10 (1,207 s); M=20 (0,948 s).</li>
    <li>Pengaruh dominan suku B = 0,1140 di wilayah M tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan IEEE MI: t(I) = TD × [0,0515 / (M^0,02 − 1) + 0,1140].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada M = 10, suku B sudah menyumbang hampir 9,4% dari total waktu operasi MI, dan porsi ini meningkat di M = 20.</p>
  <ul>
    <li>Hitung M^0,02 − 1 menggunakan ketelitian minimal 5 desimal.</li>
    <li>Bagi 0,0515 dengan hasil tersebut, tambahkan 0,1140, lalu kalikan dengan TD.</li>
    <li>Bandingkan profil kemiringan dengan IEC SI sebelum melakukan substitusi peralatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TD = 1,0 dan M = 10: 0,0515 / 0,047129 = 1,0927 s; ditambah 0,1140 menjadi 1,207 s.</p>
  <ul>
    <li>Hitung waktu operasi IEEE MI pada M = 3 dan TD = 2,0.</li>
    <li>Uraikan mengapa mengganti rele IEC SI dengan IEEE MI tanpa mengubah nilai dial akan menghasilkan waktu trip yang jauh lebih cepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kurva US CO-8 elektromekanik spesifik selain lewat pendekatan IEEE C37.112.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan perbandingan terhadap IEC SI (Bab 6.A). <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>C. Kurva IEEE Very Inverse (VI) dan perbedaan tajamnya terhadap IEC VI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membongkar jebakan umum akibat kesamaan nama 'Very Inverse' antara standar IEEE dan IEC padahal eksponennya berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku IEEE VI: A = 19,61; B = 0,4910; dan p = 2,00.</li>
    <li>Perbedaan eksponen mencolok: IEEE VI memakai kuadrat (p = 2), sedangkan IEC VI memakai linear (α = 1).</li>
    <li>Nilai cek TD = 1,0: M=2 (7,028 s); M=5 (1,308 s); M=10 (0,689 s); M=20 (0,540 s).</li>
    <li>Konsekuensi suku lantai besar B = 0,4910 terhadap waktu trip di M ≥ 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan IEEE VI: t(I) = TD × [19,61 / (M² − 1) + 0,4910].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena p = 2, kurva IEEE VI turun jauh lebih curam di arus rendah hingga menengah, tetapi melandai kembali karena nilai B = 0,4910 mendominasi di arus sangat tinggi.</p>
  <ul>
    <li>Verifikasi nama standar lengkap pada lembar setting agar tidak tertukar antara 'IEC Very Inverse' dan 'IEEE Very Inverse'.</li>
    <li>Hitung (M² − 1) lalu bagi 19,61 dengan hasil tersebut.</li>
    <li>Tambahkan 0,4910 sebelum mengalikan dengan TD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 10 dan TD = 1,0: 19,61 / 99 = 0,1981 s; ditambah 0,4910 menjadi 0,689 s. Di sini, 71% waktu operasi justru berasal dari konstanta lantai B!</p>
  <ul>
    <li>Hitung porsi persentase konstanta B terhadap total waktu IEEE VI pada M = 20.</li>
    <li>Jelaskan risiko salah koordinasi bila insinyur memakai tabel IEC VI padahal rele di panel disetel ke IEEE VI.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Variasi skala pabrikan TD (seperti 0,5–10 atau 1–15) perlu dicek pada masing-masing manual produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan terhadap IEC VI di Bab 7.A. <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>D. Kurva IEEE Extremely Inverse (EI) dan komparasi dengan IEC EI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis persamaan IEEE EI serta menyoroti kemiripan eksponen kuadratnya dengan IEC EI beserta perbedaan batas lantainya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta baku IEEE EI: A = 28,2; B = 0,1217; dan p = 2,00.</li>
    <li>Kedua standar (IEEE dan IEC) memakai eksponen kuadrat p = α = 2,0 sehingga kemiringan daerah menengah sejajar.</li>
    <li>Nilai cek TD = 1,0: M=2 (9,522 s); M=5 (1,297 s); M=10 (0,407 s); M=20 (0,192 s).</li>
    <li>Perbandingan langsung waktu trip IEEE EI vs IEC EI saat disamakan di arus menengah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan IEEE EI: t(I) = TD × [28,2 / (M² − 1) + 0,1217].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai A = 28,2 lebih kecil dari k = 80 (IEC), tetapi adanya B = 0,1217 membuat IEEE EI mendatar lebih awal pada gangguan sangat besar.</p>
  <ul>
    <li>Hitung 28,2 / (M² − 1) untuk nilai M yang diminta.</li>
    <li>Tambahkan 0,1217 dan kalikan dengan TD.</li>
    <li>Bandingkan nilai waktu terhadap IEC EI pada M = 2, 10, dan 20 bila akan melakukan penggantian lintas standar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 10 dan TD = 1,0: 28,2 / 99 = 0,2848 s; ditambah 0,1217 menjadi 0,407 s.</p>
  <ul>
    <li>Tentukan TD pada IEEE EI agar waktu operasi di M = 10 tepat sama dengan IEC EI TMS = 0,50 (0,404 s).</li>
    <li>Bandingkan hasil waktu pada M = 2 dan M = 20 antara kedua kurva yang sudah disamakan tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi kurva CO-11 atau IAC spesifik pabrikan tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan kajian IEC EI di Bab 7.B. <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>E. Tabel perbedaan fundamental IEC 60255-151 versus IEEE C37.112</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh perbedaan parameter, notasi, perilaku batas, dan konvensi wilayah penerapan antara kedua standar global utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi pengali waktu: TMS (0,05–1,0 tipikal) versus TD (0,5–15 tipikal bergantung pabrikan).</li>
    <li>Keberadaan konstanta lantai B &gt; 0 pada IEEE dibanding c = 0 pada kurva standar IEC.</li>
    <li>Perbedaan nilai eksponen pada kelas nama yang sama (khususnya VI: α=1 vs p=2).</li>
    <li>Dominasi IEC di Eropa/Asia/Indonesia (PLN) versus dominasi IEEE di Amerika Utara dan proyek migas tertentu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar acuan menentukan persamaan operasi sekaligus aturan karakteristik reset yang dipakai (lihat Bab 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengerjakan proyek multinasional atau fasilitas migas, langkah pertama sebelum menghitung koordinasi adalah mengunci standar kurva yang berlaku di seluruh instalasi.</p>
  <ul>
    <li>Catat standar acuan yang diminta pada spesifikasi teknis proyek.</li>
    <li>Jangan pernah mencampur dua standar dalam satu lembar koordinasi tanpa konversi dan verifikasi grafik menyeluruh.</li>
    <li>Periksa apakah rele mendukung standar reset yang selaras dengan standar kurva tripnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kilang industri di Indonesia kerap menggunakan panel buatan Amerika (IEEE C37.112) di sisi beban proses sementara gardu penyuplai PLN memakai IEC 60255-151 — titik temu wajib dikoordinasikan melalui plot arus-waktu bersama.</p>
  <ul>
    <li>Sebutkan tiga jebakan terbesar saat mengoordinasikan penyulang PLN (IEC SI) dengan panel pelanggan migas (IEEE VI).</li>
    <li>Mengapa eksponen pada IEC VI dan IEEE VI tidak dapat saling disubstitusi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan kurva arus lebih waktu; perbedaan standar uji isolasi dan EMC tidak diulas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan silang penting sebelum memasuki dinamika reset pada Bab 10. <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

  <details>
  <summary><h3>F. Panduan normalisasi dan verifikasi skala Time Dial antar-pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindarkan kesalahan berlipat ganda akibat variasi internal skala TD/TMS pada rele numerik dari berbagai produsen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan penggunaan faktor TD/7 pada beberapa seri rele Amerika Serikat versus TD langsung pada IEEE C37.112.</li>
    <li>Penggunaan pengali skala 0,05–1,0 versus 1–10 pada perangkat lunak pengaturan.</li>
    <li>Cara memverifikasi skala TD hanya dengan satu titik uji sederhana pada M = 10.</li>
    <li>Pentingnya mencatat versi firmware rele dalam berkas arsip setting.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala pabrikan S_f dapat diverifikasi langsung melalui uji injeksi satu titik: S_f = t_terukur(M, TD=1) / t_rumus(M, TD=1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil ukur di TD = 1 melenceng sekitar 7 kali lipat dari rumus baku IEEE, dapat dipastikan rele memakai normalisasi TD/7.</p>
  <ul>
    <li>Baca bab rumus kurva pada buku manual rele spesifik yang terpasang.</li>
    <li>Lakukan uji verifikasi cepat satu titik di M = 5 atau M = 10 sebelum menyerahkan rele untuk operasi.</li>
    <li>Dokumentasikan setiap faktor skala non-baku di lembar setting agar tidak membingungkan tim pemeliharaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rele IEEE VI yang disetel TD = 1,0 ternyata trip pada 0,098 s di M = 10 alih-alih 0,689 s — perbandingan 0,689 / 0,098 ≈ 7 membuktikan adanya pembagi internal 7.</p>
  <ul>
    <li>Bila rele memakai skala TD/7, berapa nilai TD yang harus dimasukkan untuk memperoleh waktu trip 0,689 s di M = 10 pada kurva IEEE VI?</li>
    <li>Sebutkan prosedur singkat pencegahan kesalahan skala ini pada tahap komisioning.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas panduan navigasi menu perangkat lunak spesifik merek tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke prosedur pengujian verifikasi menyeluruh di Bab 19. <strong>Sumber:</strong> IEEE Std C37.112-2018 (Moderately Inverse, Very Inverse, Extremely Inverse).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Karakteristik Reset Rele Arus Lebih pada Gangguan Intermiten dan Auto-Reclose</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perilaku pasca-gangguan OCR—reset instan, definite-time, dan inverse IEC/IEEE—menjelaskan bahaya ratcheting pada gangguan berkedip, interaksi dengan dead time auto-reclose, serta pedoman pemilihan reset pada rele digital.</p>

  <details>
  <summary><h3>A. Tiga mode reset OCR: instan, definite-time, dan inverse (emulasi piringan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku internal OCR setelah arus gangguan turun kembali di bawah batas pickup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reset instan (instantaneous reset): akumulator waktu langsung kembali ke nol begitu arus turun di bawah I_reset.</li>
    <li>Reset waktu tetap (definite-time reset): penghitung waktu menahan nilai atau menunggu t_reset tetap sebelum nol.</li>
    <li>Reset inverse (disk-emulation reset): akumulator meluruh secara bertahap meniru piringan induksi yang berputar balik.</li>
    <li>Kesesuaian masing-masing mode dengan kondisi gangguan stabil versus gangguan berulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>State akumulator termal/waktu R (0 ≤ R ≤ 1) bertambah selama I ≥ I_s hingga R = 1 (trip), dan meluruh menurut mode reset saat I &lt; I_reset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mode reset menentukan seberapa cepat rele melupakan kejadian arus lebih sebelumnya sehingga sangat berpengaruh pada gangguan busur dan siklus auto-reclose.</p>
  <ul>
    <li>Periksa apakah proteksi hilir menggunakan rele digital ber-reset instan atau rele elektromekanik ber-reset piringan.</li>
    <li>Pada gangguan permanen tunggal, ketiga mode memberi waktu trip identik.</li>
    <li>Pada urutan gangguan beruntun, hitung sisa nilai R sebelum pulsa gangguan berikutnya muncul.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua gangguan singkat berdurasi 0,30 s (waktu trip target 0,50 s) yang dipisahkan jeda sehat 0,20 s, rele reset instan mengulang dari 0 di gangguan kedua, sedangkan rele reset lambat dapat menjumlahkan memori dan salah trip.</p>
  <ul>
    <li>Jelaskan secara fisis mengapa rele elektromekanik tidak mungkin memiliki reset instan.</li>
    <li>Sebutkan satu skenario lapangan yang menuntut reset instan dan satu skenario yang membutuhkan reset inverse.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas logika reset elemen 51; urutan logika auto-reclose (kode 79) tidak diuraikan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman koordinasi saat gangguan intermiten (Bab 10.C) dan auto-reclose (Bab 10.D). <strong>Sumber:</strong> IEEE Std C37.112-2018 (persamaan reset inverse); IEC 60255-151:2009 Clause 4.4.3.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan reset inverse IEEE C37.112-2018</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan model matematis peluruhan waktu reset pada kurva IEEE yang meniru gerak balik piringan induksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan waktu reset t_r(I) = TD × [t_r1 / (1 − M²)] untuk 0 ≤ M &lt; 1.</li>
    <li>Pengaruh besar arus beban normal terhadap lambatnya proses reset (saat M mendekati 1 dari bawah).</li>
    <li>Waktu reset tercepat terjadi ketika arus jatuh mendekati nol (M = 0).</li>
    <li>Kesesuaian karakteristik reset inverse saat rele digital harus berkoordinasi dengan rele elektromekanik lama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam IEEE C37.112-2018, waktu kembali penuh dari R = 1 ke R = 0 pada arus I &lt; I_s dinyatakan oleh t_r(M) = TD × [t_r1 / (1 − M²)] dengan konstanta t_r1 spesifik tiap jenis kurva.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika M = 0 (saluran terputus mati), waktu reset bernilai minimum TD × t_r1; saat arus beban kembali ke 0,8 I_s (M = 0,8), penyebut menjadi 1 − 0,64 = 0,36 sehingga reset 2,78 kali lebih lambat.</p>
  <ul>
    <li>Catat nilai t_r1 dari standar IEEE C37.112 atau manual pabrikan (umumnya berkisar 4,85 s untuk MI, 21,6 s untuk VI, dan 29,1 s untuk EI).</li>
    <li>Hitung rasio arus pasca-gangguan M = I_load / I_s.</li>
    <li>Hitung waktu reset aktual untuk menilai apakah akumulator sempat kembali nol selama selang waktu mati (dead time).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk nilai acuan t_r1 = 21,6 s dan TD = 0,5, reset pada arus nol memakan 10,8 s; jika arus beban langsung pulih ke M = 0,7, waktu reset melambat menjadi 10,8 / (1 − 0,49) = 21,2 s.</p>
  <ul>
    <li>Hitung perbandingan waktu reset pada M = 0,5 terhadap M = 0 untuk kurva dengan konstanta t_r1 apa pun.</li>
    <li>Mengapa rele yang hampir trip pada penyulang berbeban berat sangat rentan gagal reset sempurna?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas detail rangkaian damper magnetik pada piringan elektromekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menganalisis bahaya ratcheting pada Bab 10.C. <strong>Sumber:</strong> IEEE Std C37.112-2018 (persamaan reset inverse); IEC 60255-151:2009 Clause 4.4.3.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena ratcheting pada gangguan intermiten (pecking fault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme salah trip akibat penumpukan sisa memori akumulator ketika terjadi rentetan gangguan busur berulang singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti gangguan intermiten/berkedip (misal ranting pohon menyentuh saluran udara berulang kali).</li>
    <li>Mekanisme akumulasi bertahap (ratcheting): naik cepat saat arus lebih, turun lambat saat jeda normal.</li>
    <li>Kondisi kritis ketika rele hulu ber-reset lambat (piringan/inverse) sementara rele hilir ber-reset instan.</li>
    <li>Cara mengatasi ratcheting: menyamakan mode reset atau memakai waktu reset pendek terkontrol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ratcheting terjadi apabila kenaikan fraksi waktu trip per siklus gangguan ΔR_on melebihi peluruhan selama jeda sehat ΔR_off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika net ΔR = ΔR_on − ΔR_off &gt; 0 pada setiap siklus gangguan intermiten, rele akhirnya akan trip meski setiap pulsa gangguan berdurasi jauh lebih pendek dari waktu trip nominal.</p>
  <ul>
    <li>Bandingkan durasi pulsa gangguan t_on terhadap waktu trip rele t_op untuk memperoleh ΔR_on = t_on / t_op.</li>
    <li>Bandingkan durasi jeda sehat t_off terhadap waktu reset t_r untuk memperoleh ΔR_off = t_off / t_r.</li>
    <li>Bila ΔR_on &gt; ΔR_off, evaluasi kemungkinan mengganti mode reset ke instan atau definite-time pendek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika setiap kedipan berlangsung 0,20 s (t_op = 1,0 s → naik 20%) dan jeda normal 0,50 s (t_r = 5,0 s → turun 10%), setiap kedipan menambah 10% akumulator; pada kedipan ke-9 rele sudah mencapai ≥ 100% dan salah trip.</p>
  <ul>
    <li>Hitung pada contoh di atas berapa nilai t_r maksimum agar rele tidak mengalami ratcheting.</li>
    <li>Mengapa proteksi penyulang kabel bawah tanah dengan gangguan busur berkedip lebih peka terhadap pemilihan reset?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi gangguan impedansi tinggi berbasis harmonisa.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan parameter reset pada lembar setting Bab 2.E dan aplikasi penyulang Bab 15.C. <strong>Sumber:</strong> IEEE Std C37.112-2018 (persamaan reset inverse); IEC 60255-151:2009 Clause 4.4.3.</p>

  </details>

  <details>
  <summary><h3>D. Interaksi waktu reset dengan siklus Auto-Reclose (AR) tegangan menengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan keselarasan antara waktu mati (dead time) recloser atau PMT dengan mode reset OCR hulu agar tidak terjadi trip serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kerja auto-reclose pada gangguan temporer (trip → dead time → reclose).</li>
    <li>Masalah yang muncul bila rele hulu belum reset penuh saat PMT hilir kembali menutup ke gangguan permanen.</li>
    <li>Perhitungan waktu reset minimum agar margin selektivitas Δt tetap utuh pada upaya penutupan ulang kedua.</li>
    <li>Keuntungan reset instan atau reset definite-time singkat (0,1–0,5 s) pada rele penyulang modern.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa memori saat reclose R_rem = max(0, R_trip1 − t_dead / t_r) memperpendek waktu kerja efektif pada gangguan kedua menjadi t_op2 = (1 − R_rem) × t_op1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada rele hulu yang sempat bergerak 60% menuju trip selama gangguan pertama, dead time yang terlalu singkat membuat rele hulu trip lebih dulu saat gangguan tetap ada di penutupan ulang.</p>
  <ul>
    <li>Catat waktu mati (dead time) pertama dari skema auto-reclose penyulang (umumnya 0,3–1,0 s untuk cepat, 10–30 s untuk lambat).</li>
    <li>Hitung berapa besar R yang dicapai rele hulu saat proteksi hilir memutus gangguan pertama.</li>
    <li>Pastikan mode reset rele hulu memulihkan R ke nol atau ke tingkat aman sebelum dead time berakhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rele hulu ber-waktu trip 0,80 s mencapai R = 0,40 / 0,80 = 0,50 saat hilir memutus di 0,40 s. Dengan reset instan, penutupan ulang kedua mengulang penuh 0,80 s; dengan reset inverse 5,0 s dan dead time 0,50 s, sisa R = 0,40 sehingga hulu trip hanya dalam 0,48 s.</p>
  <ul>
    <li>Hitung sisa margin selektivitas pada contoh di atas bila proteksi hilir masih butuh 0,40 s pada percobaan kedua.</li>
    <li>Kapan reset inverse justru dipertahankan pada penyulang yang memakai auto-reclose?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memasuki konfigurasi timer dan lockout siklus kode 79 secara mendetail.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan studi koordinasi penyulang ber-recloser pada Bab 15.C. <strong>Sumber:</strong> IEEE Std C37.112-2018 (persamaan reset inverse); IEC 60255-151:2009 Clause 4.4.3.</p>

  </details>

  <details>
  <summary><h3>E. Reset definite-time dan rekomendasi praktik pengaturan reset pada rele digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pedoman ringkas pemilihan mode reset pada berbagai instalasi agar konsisten dan aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan reset definite-time pendek (misal 0,10–0,50 s) sebagai titik tengah antara instan dan inverse.</li>
    <li>Kewaspadaan saat menerapkan reset instan di dekat proteksi elektromekanik lama.</li>
    <li>Pengaturan standar untuk penyulang kabel bawah tanah versus saluran udara (SUTM).</li>
    <li>Pengecekan hasil reset saat uji fungsi injeksi arus sekunder.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reset definite-time menjaga akumulator tidak langsung nol selama durasi t_reset, tetapi pasti mereset tuntas setelah t_reset tercapai tanpa tergantung sisa arus di bawah pickup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada jaringan yang seluruhnya memakai rele numerik tanpa gangguan berkoordinasi dengan disk mekanis, reset instan atau definite-time singkat (≤ 0,1 s) meminimalkan risiko salah trip.</p>
  <ul>
    <li>Periksa jenis semua rele seri di satu penyulang (numerik seluruhnya atau campuran elektromekanik).</li>
    <li>Pilih reset instan untuk jaringan numerik penuh; pilih emulasi reset inverse bila berada di hulu rele elektromekanik yang memerlukan koordinasi ketat.</li>
    <li>Catat pilihan mode dan waktu reset pada lembar setting resmi gardu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu penyulang baru ber-rele numerik penuh disetel reset instan (t_r = 0,0 s) sehingga waktu recovery sesudah gangguan temporer tidak menimbulkan akumulasi semu pada arus beban tinggi.</p>
  <ul>
    <li>Bandingkan perilaku rele ber-reset instan vs reset definite-time 1,0 s ketika terjadi dua lonjakan starting motor berjarak 0,5 s.</li>
    <li>Sebutkan item uji yang perlu ditambahkan bila rele disetel menggunakan emulasi reset inverse.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengujian khusus karakteristik reset otomatis pabrikan perangkat uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup paruh teori kurva (Bab 4–10) dan mengantarkan ke perancangan setting nyata pada Bab 11. <strong>Sumber:</strong> IEEE Std C37.112-2018 (persamaan reset inverse); IEC 60255-151:2009 Clause 4.4.3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penentuan Setting Pickup (I_s, PSM) untuk Arus Beban, Overload, dan Cold Load Pickup</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun metodologi penentuan ambang arus mulai kerja (pickup) dari beban puncak, rasio drop-off, KHA konduktor, sensitivitas gangguan minimum, lonjakan cold load pickup, serta pembulatan langkah setting.</p>

  <details>
  <summary><h3>A. Penentuan arus pickup (I_s) dari arus beban maksimum dan rasio drop-off</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur baku menghitung batas minimum setting pickup agar rele tidak pernah trip saat beban puncak maupun gagal kembali normal sesudahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan arus beban puncak normal I_L,max terhadap arus darurat singkat (emergency overload).</li>
    <li>Penggunaan faktor keamanan beban K_L (umumnya 1,10–1,25) dan pembagi rasio drop-off k_r.</li>
    <li>Perhitungan batas atas pickup agar tetap sensitif menangkap gangguan minimum di ujung zona.</li>
    <li>Konversi nilai akhir I_s ke basis primer, sekunder, serta kelipatan arus nominal CT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah pickup memenuhi I_s,min = (K_L × I_L,max) / k_r. Batas atas sensitivitas memenuhi I_s,max = I_f,min / K_s dengan K_s ≥ 1,2–1,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setting pickup hanya sah apabila jendela aman I_s,min ≤ I_s ≤ I_s,max benar-benar terbuka dan tidak kosong.</p>
  <ul>
    <li>Kumpulkan data arus beban puncak tahunan beserta kemungkinan manuver pengalihan beban antar-penyulang.</li>
    <li>Hitung I_s,min menggunakan K_L dan k_r sesuai spesifikasi rele.</li>
    <li>Hitung I_s,max dari arus gangguan minimum dua fasa di ujung penyulang.</li>
    <li>Pilih nilai I_s yang mudah dibaca di dalam jendela tersebut, lalu konversikan ke ampere sekunder.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila I_L,max = 240 A, K_L = 1,20, dan k_r = 0,95, maka I_s,min = 288 / 0,95 = 303,2 A. Dengan I_f,min = 1200 A dan K_s = 1,5, batas atas I_s,max = 800 A. Nilai praktis dipilih I_s = 320 A (4,0 A sec pada CT 400/5 A).</p>
  <ul>
    <li>Tentukan jendela pickup aman bila I_L,max = 350 A, K_L = 1,15, k_r = 0,95, dan I_f,min = 1000 A (K_s = 1,5).</li>
    <li>Tindakan apa yang harus diambil apabila I_s,min ternyata lebih besar dari I_s,max?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan pickup proteksi diferensial maupun impedansi saluran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal penentuan TMS pada Bab 12.A dan studi kasus penyulang di Bab 15.A. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60287-1-1:2023 (acuan KHA); IEC 60909-0:2016.</p>

  </details>

  <details>
  <summary><h3>B. Batas pickup terhadap kemampuan hantar arus kontinu konduktor (KHA)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setting pickup OCR selaras dengan batas arus kontinu kabel atau saluran udara agar tidak terjadi panas berlebih kronis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara arus beban maksimum I_L,max dan kapasitas hantar arus KHA (I_z) kabel.</li>
    <li>Koreksi KHA terhadap suhu lingkungan, susunan kabel, dan resistivitas termal tanah.</li>
    <li>Alasan OCR umumnya tidak dimaksudkan menggantikan fungsi termal penuh pada kabel distribusi.</li>
    <li>Pengaturan alarm beban lebih terpisah (misal 90%–100% KHA) sebelum mencapai pickup trip.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat proteksi beban lebih sederhana mensyaratkan I_pickup ≤ 1,25 × I_z bila OCR juga diandalkan menahan pemanasan lambat kabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kabel yang dioperasikan dekat KHA, celah antara I_z dan batas atas trip menjadi sempit sehingga pengamatan suhu atau alarm beban sangat membantu.</p>
  <ul>
    <li>Ambil data KHA kabel terpasang dari spesifikasi pabrikan setelah faktor koreksi lingkungan.</li>
    <li>Bandingkan nilai I_s yang dihitung dari arus beban puncak terhadap I_z.</li>
    <li>Jika I_s melebihi 1,25 I_z akibat arus gangguan atau manuver, tambahkan fungsi alarm arus lebih atau evaluasi penggantian penampang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel XLPE 3×150 mm² dengan KHA terkoreksi 310 A jika disetel I_s = 360 A masih berada pada 1,16 × KHA (aman), tetapi bila dinaikkan menjadi 450 A (1,45 × KHA) tidak lagi menjaga kabel dari beban lebih berkelanjutan.</p>
  <ul>
    <li>Hitung rasio I_s / I_z bila kabel memiliki KHA 260 A dan pickup OCR disetel 300 A.</li>
    <li>Mengapa pemakaian kurva EI pada I_s = 1,15 × I_z memberi waktu tunda sangat lama saat beban 1,3 × I_z?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perhitungan derating KHA tanah dan pemasangan multi-sirkuit sesuai IEC 60287 secara terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas beban kontinu (Bab 11.B) ke ketahanan hubung singkat adiabatik (Bab 12.B). <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60287-1-1:2023 (acuan KHA); IEC 60909-0:2016.</p>

  </details>

  <details>
  <summary><h3>C. Batas bawah pickup untuk menjamin sensitivitas gangguan ujung saluran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kemampuan OCR menangkap arus gangguan terendah (terutama fasa-ke-fasa atau impedansi sedang) di titik terjauh zona lindung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan I_f2φ minimum pada kondisi pembangkitan terendah (minimum fault level).</li>
    <li>Perhitungan faktor kepekaan K_s = I_f,min / I_s untuk zona utama (≥ 1,5) dan zona cadangan (≥ 1,2).</li>
    <li>Pengaruh panjang penyulang dan ukuran penampang konduktor terhadap anjloknya I_f,min.</li>
    <li>Pertimbangan penggunaan voltage-controlled overcurrent (51V) atau rele jarak bila K_s terlalu kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor sensitivitas K_s = I_f,min / I_s, dengan I_f,min dihitung pada konfigurasi sumber paling lemah (jumlah trafo/generator minimum).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyetel pickup terlalu tinggi hanya demi bebas dari beban puncak berisiko menciptakan titik buta di ujung penyulang terpanjang.</p>
  <ul>
    <li>Ambil nilai arus hubung singkat minimum dua fasa di ujung penyulang saat beban ringan/sistem lemah.</li>
    <li>Hitung rasio K_s terhadap I_s yang diusulkan.</li>
    <li>Jika K_s &lt; 1,2, turunkan I_s bila masih di atas beban puncak atau tambahkan perangkat pengaman antara seperti recloser.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang ujung berarus gangguan I_f3φ,min = 620 A memiliki I_f2φ,min = 0,866 × 620 = 537 A. Pada pickup I_s = 400 A, nilai K_s = 1,34 — cukup sebagai cadangan namun mepet untuk proteksi utama yang menuntut ≥ 1,5.</p>
  <ul>
    <li>Berapa nilai pickup maksimum agar contoh di atas memenuhi K_s = 1,5 pada gangguan dua fasa?</li>
    <li>Mengapa evaluasi sensitivitas selalu dilakukan pada gangguan dua fasa, bukan tiga fasa?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan impedansi jaringan urutan positif-negatif-nol secara lengkap sesuai IEC 60909-0.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penentuan jendela pickup pada Bab 11.A dan strategi segmentasi penyulang Bab 15.D. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60287-1-1:2023 (acuan KHA); IEC 60909-0:2016.</p>

  </details>

  <details>
  <summary><h3>D. Cold Load Pickup (CLPU): lonjakan beban pasca-pemadaman dan cara menanganinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis lonjakan arus saat penyulang dihidupkan kembali setelah padam lama serta strategi mencegah trip palsu OCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab fisik CLPU: hilangnya faktor keragaman (diversity factor) pendingin ruangan, pemanas, pompa, dan kompresor.</li>
    <li>Profil umum CLPU: lonjakan 2–4 × beban normal yang meluruh selama beberapa detik hingga puluhan menit.</li>
    <li>Pilihan penanganan: memilih kurva EI, menaikkan pickup sementara (fitur CLPU timer), atau menunda elemen 50.</li>
    <li>Perbedaan profil CLPU pada jaringan perumahan dibanding jaringan industri bermotor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor cold load K_clpu adalah perbandingan arus puncak penyalaan ulang sesaat setelah padam lama terhadap arus beban tunak sebelum padam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menaikkan pickup permanen hanya demi menahan CLPU akan merusak sensitivitas gangguan ujung sepanjang waktu operasi normal.</p>
  <ul>
    <li>Ukur atau estimasi profil lonjakan dan lama peluruhan CLPU dari rekaman SCADA historis penyulang.</li>
    <li>Uji apakah kurva IDMT yang dipilih (terutama EI) mampu melewati titik (I_clpu, t_clpu) tanpa trip.</li>
    <li>Jika tidak cukup, aktifkan logika pengali pickup sementara (CLPU blocking/raise) selama durasi peluruhan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang berbeban normal 200 A mengalami CLPU 2,5 × (500 A) selama 15 detik. Dengan pickup 300 A (M = 500/300 = 1,67), kurva SI TMS = 0,20 trip terlalu cepat pada 2,73 s, sedangkan EI TMS = 0,74 bertahan hingga 33,3 s.</p>
  <ul>
    <li>Hitung waktu bertahan kurva IEC VI TMS = 0,40 pada kondisi CLPU 500 A (M = 1,67) di atas.</li>
    <li>Jelaskan mengapa fitur pengali pickup sementara lebih aman dibanding menaikkan I_s permanen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan otomatis restorasi beban pada sistem DMS/SCADA.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat alasan pemilihan kurva EI pada Bab 7.E dan aplikasi penyulang Bab 15.A. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60287-1-1:2023 (acuan KHA); IEC 60909-0:2016.</p>

  </details>

  <details>
  <summary><h3>E. Toleransi setting pickup pada rele elektromekanik versus rele numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak resolusi langkah pengaturan (tap setting) terhadap ketepatan pencapaian nilai pickup ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah diskret besar pada plug bridge elektromekanik (misal 50%, 75%, 100%, 125%, 150%, 200% I_n).</li>
    <li>Resolusi sangat halus pada rele numerik modern (umumnya langkah 0,01 × I_n atau 0,01 A).</li>
    <li>Aturan pembulatan nilai pickup ideal ke tap terdekat tanpa melanggar batas beban atau sensitivitas.</li>
    <li>Dampak pembulatan tap terhadap pergeseran nilai M dan waktu operasi seluruh kurva.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat kuantisasi pickup ε_q = |I_s,set − I_s,calc| / I_s,calc × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap perubahan nilai pickup ikut menggeser nilai M untuk semua arus gangguan, sehingga TMS wajib dihitung ulang berdasarkan I_s,set yang benar-benar dipasang.</p>
  <ul>
    <li>Hitung nilai pickup ideal terlebih dahulu.</li>
    <li>Pilih nilai tap diskret terdekat yang tersedia pada perangkat keras rele.</li>
    <li>Gunakan nilai I_s,set terpilih (bukan nilai sebelum pembulatan) pada seluruh perhitungan TMS berikutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil hitung ideal I_s = 1,08 × I_n. Pada rele numerik bisa langsung disetel 1,08 × I_n, sedangkan pada rele elektromekanik bertap 100% dan 125% terpaksa memilih 1,25 × I_n (naik 15,7%), sehingga M di seluruh rentang gangguan turun.</p>
  <ul>
    <li>Jika CT 400/5 A dan pickup ideal 432 A, hitung nilai M untuk gangguan 2400 A pada rele numerik (1,08 I_n) vs rele bertap 1,25 I_n.</li>
    <li>Mengapa setelah membulatkan pickup, insinyur wajib mengulang pengecekan rasio sensitivitas K_s?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penggantian jembatan plug elektromekanik bertegangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat sebelum menghitung TMS dan TD secara tuntas di Bab 12. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60287-1-1:2023 (acuan KHA); IEC 60909-0:2016.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengaturan Time Multiplier Setting (TMS) dan Time Dial (TD) Berbasis Batas Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penetapan pengali waktu TMS/TD pada titik koordinasi, verifikasi batas termal adiabatik kabel dan trafo, kompromi waktu gardu induk, penanganan TMS ekstrem, serta pengujian skenario kontingensi N−1.</p>

  <details>
  <summary><h3>A. Metodologi penetapan TMS dan TD pada satu titik koordinasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan langkah urut menghitung pengali waktu (TMS/TD) agar kurva memenuhi waktu target sekaligus menjaga margin selektivitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan titik koordinasi kritis (lazimnya pada arus gangguan maksimum di ujung hilir zona yang bersinggungan).</li>
    <li>Menghitung waktu operasi proteksi hilir t_hilir pada arus tersebut, lalu menambah margin Δt.</li>
    <li>Pemakaian persamaan balik TMS sesuai standar IEC atau TD sesuai standar IEEE.</li>
    <li>Verifikasi mundur waktu operasi aktual setelah pembulatan langkah TMS.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_target = t_hilir(I_k) + Δt, dengan margin diskriminasi tipikal Δt = 0,25–0,40 s untuk PMT modern dan rele numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penambahan margin Δt tidak cukup dilakukan sekali jika kurva hulu dan hilir memiliki kemiringan berbeda; periksa pula arus gangguan minimum.</p>
  <ul>
    <li>Tentukan arus gangguan maksimum yang dilihat bersama oleh rele hulu dan rele hilir.</li>
    <li>Hitung waktu trip rele hilir pada arus tersebut dan tambahkan Δt yang disepakati.</li>
    <li>Hitung TMS hulu memakai rumus balik kurva terpilih.</li>
    <li>Bulatkan TMS ke atas sesuai langkah perangkat keras rele, lalu hitung ulang waktu trip aktual.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila rele hilir memutus gangguan 3000 A pada 0,25 s dan margin Δt = 0,35 s, maka t_target hulu = 0,60 s. Jika rele hulu memakai kurva SI dengan pickup 300 A (M = 10), TMS = 0,60 / 2,9706 = 0,202 → dibulatkan ke 0,21 (t = 0,624 s).</p>
  <ul>
    <li>Ulangi perhitungan di atas bila rele hulu menggunakan kurva VI dengan pickup 300 A.</li>
    <li>Komponen apa saja yang memengaruhi besar kecilnya nilai margin Δt?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas koordinasi jaringan bertingkat lebih dari dua titik secara menyeluruh (cakupan Buku 45).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus balik Bab 6.D dan Bab 7.D dalam konteks koordinasi nyata. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60076-5:2006 (batas tahan hubung singkat 2 s); IEC 60364-4-43.</p>

  </details>

  <details>
  <summary><h3>B. Pembatasan TMS oleh batas termal adiabatik kabel dan transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan nilai TMS hasil koordinasi terhadap kurva kerusakan termal konduktor dan batas tahan hubung singkat transformator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan waktu tahan adiabatik kabel: t_lim = (k · S / I_f)².</li>
    <li>Batas ketahanan hubung singkat transformator tenaga (lazimnya 2 s pada arus simetris maksimum sesuai standar IEC 60076-5).</li>
    <li>Syarat mutlak t_clear(I_f) ≤ t_lim(I_f) untuk seluruh rentang arus gangguan.</li>
    <li>Tindakan perbaikan jika batas termal terpotong oleh kurva OCR: percepat kurva atau pasang tingkat 50.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta bahan k untuk isolasi XLPE: tembaga k = 143 A·√s/mm², aluminium k = 94 A·√s/mm² (batas suhu awal 90 °C ke akhir 250 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TMS tidak boleh dinaikkan tanpa memeriksa apakah kurva masih aman di bawah batas kerusakan termal kabel pada gangguan pangkal dan ujung.</p>
  <ul>
    <li>Hitung waktu batas termal t_lim pada arus gangguan maksimum pangkal saluran dan arus minimum ujung.</li>
    <li>Jumlahkan waktu trip OCR dengan waktu buka PMT untuk memperoleh t_clear.</li>
    <li>Verifikasi bahwa t_clear berada aman di bawah t_lim (lazimnya diberi faktor keamanan minimal 10%–20%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel aluminium XLPE 120 mm² (k = 94) mengalami gangguan 6 kA: t_lim = (94 × 120 / 6000)² = 3,53 s. Selama t_clear di bawah ~2,8 s, kabel aman dari kerusakan termal hubung singkat.</p>
  <ul>
    <li>Hitung batas waktu adiabatik bila kabel yang sama dialiri gangguan 12 kA.</li>
    <li>Jika t_clear terhitung 0,95 s pada 12 kA, apakah kabel tersebut masih aman? Berikan langkah perbaikan bila tidak.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau batas hubung singkat adiabatik pendek; pemanasan kontinu siklus beban dibahas di Bab 11.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi verifikasi wajib setiap kali menetapkan TMS di Bab 15 dan Bab 16. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60076-5:2006 (batas tahan hubung singkat 2 s); IEC 60364-4-43.</p>

  </details>

  <details>
  <summary><h3>C. Kompromi waktu trip antara sisi gardu induk dan batas atas waktu pemutus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola keterbatasan waktu maksimum izin pemutusan di rel daya utama (incomer) ketika banyak tingkatan penyulang menumpuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak penurunan Δt di tiap tingkat (misal dari 0,40 s menjadi 0,25 s saat seluruh perangkat bertipe numerik).</li>
    <li>Penggunaan zona interlock blokir selektivitas (Reverse Interlocking / Logic Selectivity) sebagai pengurang waktu.</li>
    <li>Batas aman waktu pembersihan gangguan busbar 20 kV untuk meminimalkan energi busur api (arc flash).</li>
    <li>Konsekuensi penggunaan kurva EI untuk menekan waktu di arus besar agar tidak melebihi batas gardu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pembersihan total di busbar sumber menentukan besarnya energi insiden busur api yang berbanding lurus dengan t_clear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memangkas waktu tunda di sisi sumber tanpa kehilangan selektivitas menuntut perpaduan antara margin Δt realistis, kurva yang tepat, atau pemakaian elemen 50.</p>
  <ul>
    <li>Periksa jumlah total tingkatan OCR dari beban hilir hingga sisi incoming gardu induk.</li>
    <li>Evaluasi waktu trip incoming pada arus gangguan rel daya maksimum.</li>
    <li>Jika waktu melampaui batas gardu, turunkan Δt secara realistis sesuai akurasi rele digital/PMT atau pilih kurva lebih curam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti empat rele elektromekanik (Δt = 0,40 s) ke rele numerik penuh (Δt = 0,25 s) menghemat 0,45 s waktu tunda kumulatif di sisi sumber tanpa mengorbankan selektivitas.</p>
  <ul>
    <li>Hitung penghematan waktu kumulatif untuk 3 jenjang margin saat Δt diturunkan dari 0,38 s ke 0,25 s.</li>
    <li>Mengapa proteksi incoming sering tetap dibatasi di bawah 1,0 s pada gangguan busbar maksimum?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan detail energi insiden arc flash (IEEE 1584) tidak diulas di buku ini karena merupakan topik K3 kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pertimbangan kecepatan pemutusan pada Bab 14 (high-set 50). <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60076-5:2006 (batas tahan hubung singkat 2 s); IEC 60364-4-43.</p>

  </details>

  <details>
  <summary><h3>D. Penanganan TMS sangat kecil atau sangat besar di luar rentang perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan jalan keluar teknis ketika hasil perhitungan TMS ternyata jatuh di bawah 0,05 atau melampaui batas atas rele.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab TMS &lt; 0,05: pickup terlalu rendah, target waktu terlalu cepat, atau kurva terlalu landai pada M kecil.</li>
    <li>Penyebab TMS &gt; 1,0–1,5: memakai kurva SI untuk aplikasi tunda panjang atau nilai M terlalu tinggi pada kurva EI.</li>
    <li>Langkah koreksi berurutan: sesuaikan jenis kurva, evaluasi pickup (bila masih di dalam jendela aman), atau tambah definite-time.</li>
    <li>Bahaya memaksa pembulatan TMS ke 0,05 ketika rumus menuntut 0,02 tanpa mengecek ulang koordinasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang pengaturan praktis TMS pada mayoritas rele IEC 60255-151 berkisar antara 0,05 hingga 1,00 (sebagian hingga 1,50).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai TMS yang menyentuh batas ekstrem menandakan ketidakcocokan antara pilihan karakteristik kurva dan kebutuhan fisik jaringan.</p>
  <ul>
    <li>Jika TMS_calc &lt; 0,05: coba beralih dari SI ke VI atau EI sehingga nilai t_base mengecil dan TMS naik ke rentang nyaman.</li>
    <li>Jika TMS_calc &gt; 1,00 pada SI/VI: evaluasi peralihan ke LTI (k = 120) untuk motor/SBEF atau tambah penundaan DT.</li>
    <li>Selalu verifikasi ulang seluruh titik gangguan setelah mengganti kurva.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada M = 10 dan target waktu sangat cepat 0,10 s: kurva SI membutuhkan TMS = 0,034 (di bawah batas 0,05), sedangkan kurva VI menghasilkan TMS = 0,067 dan kurva EI menghasilkan TMS = 0,124 — keduanya masuk rentang standar.</p>
  <ul>
    <li>Buktikan ketiga nilai TMS pada contoh di atas dengan membagi 0,10 terhadap nilai dasar masing-masing kurva.</li>
    <li>Mengapa menaikkan TMS dari 0,034 ke 0,05 pada kurva SI dapat merusak selektivitas terhadap proteksi hulu?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas manipulasi perangkat lunak pabrikan untuk memaksa nilai di luar spesifikasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke pemilihan LTI di Bab 8.A dan kurva EI di Bab 7.B. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60076-5:2006 (batas tahan hubung singkat 2 s); IEC 60364-4-43.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi konsistensi waktu operasi pada beban puncak, beban minimum, dan N-1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketangguhan setting TMS terhadap perubahan konfigurasi operasi sistem tenaga nyata sepanjang tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan level arus gangguan ketika satu transformator gardu keluar operasi (kontingensi N−1).</li>
    <li>Pengaruh sumber terdistribusi (DG/PLTS) terhadap pergeseran arus gangguan di sepanjang penyulang.</li>
    <li>Pengujian tiga kondisi sekaligus: beban puncak (semua sumber aktif), beban rendah, dan N−1.</li>
    <li>Dokumentasi skenario terburuk sebagai acuan tunggal persetujuan setting.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontingensi N−1 menggambarkan kondisi sistem ketika satu komponen utama (trafo atau saluran paralel) terlepas sehingga impedansi sumber naik dan I_f turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setting TMS yang hanya diuji pada kondisi normal berisiko kehilangan sensitivitas atau melanggar margin saat gardu beroperasi dalam mode N−1.</p>
  <ul>
    <li>Ambil minimal dua himpunan nilai arus gangguan: maksimum (normal/seluruh trafo paralel) dan minimum (N−1/pembangkitan rendah).</li>
    <li>Uji waktu trip serta margin Δt untuk masing-masing himpunan nilai.</li>
    <li>Laporkan deviasi terbesar dan pastikan kedua skenario tetap berada di dalam batas termal dan selektivitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua trafo paralel menyuplai I_f = 8 kA (M = 20 pada SI TMS = 0,25 → 0,567 s). Saat satu trafo padam (N−1), I_f turun menjadi 4 kA (M = 10 → 0,743 s); waktu trip masih jauh di bawah batas termal kabel.</p>
  <ul>
    <li>Hitung waktu trip pada kondisi normal dan N−1 untuk contoh di atas bila kurva yang dipakai adalah EI TMS = 0,50.</li>
    <li>Mengapa pergeseran waktu trip lebih besar pada kurva EI dibanding SI saat arus turun akibat N−1?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas studi aliran daya dan hubung singkat otomatis di perangkat lunak ETAP/DIgSILENT.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup perancangan TMS dan menyiapkan pengecekan saturasi CT pada Bab 13. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60076-5:2006 (batas tahan hubung singkat 2 s); IEC 60364-4-43.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Batas Kinerja Transformator Arus (CT), Beban Sekunder, dan Risiko Saturasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan faktor fisik CT yang membatasi akurasi OCR: kelas proteksi 5P/10P, perhitungan burden dan ALF efektif, saturasi akibat arus besar serta DC offset, dampaknya pada elemen 50, dan aturan polaritas serta keselamatan pengawatan.</p>

  <details>
  <summary><h3>A. Kelas ketelitian CT proteksi menurut IEC 61869-2 (5P, 10P, dan ALF)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan spesifikasi transformator arus proteksi dari CT pengukuran agar OCR menerima sinyal yang tidak terpotong saat hubung singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti kode kelas proteksi seperti 5P10, 5P20, atau 10P20 pada pelat nama CT.</li>
    <li>Makna Accuracy Limit Factor (ALF): kelipatan arus nominal di mana kesalahan komposit masih di bawah batas kelas.</li>
    <li>Alasan CT pengukuran (kelas 0,5 atau 1,0) justru dirancang cepat jenuh sehingga dilarang dipakai untuk OCR.</li>
    <li>Pemilihan nilai ALF yang memadai dibanding arus gangguan maksimum di titik pasang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada CT kelas 5P20, kesalahan komposit total tetap ≤ 5% hingga arus primer mencapai ALF = 20 kali arus nominal pada beban sekunder (burden) pengenalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika rasio arus gangguan maksimum terhadap nominal CT melebihi ALF efektif, inti besi CT masuk daerah jenuh dan memicu perlambatan kerja rele.</p>
  <ul>
    <li>Baca pelat nama CT inti proteksi: daya pengenal (VA), kelas (5P/10P), dan nilai ALF.</li>
    <li>Hitung kelipatan arus gangguan maksimum I_f,max / I_p,n.</li>
    <li>Pastikan nilai ALF efektif (setelah memperhitungkan burden nyata) melebihi kelipatan arus gangguan maksimum tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>CT 400/5 A kelas 5P20 menjamin ketelitian proteksi hingga 20 × 400 = 8000 A pada burden pengenalnya. Jika arus gangguan maksimum 6500 A (16,25 × I_n), CT bekerja di daerah linier aman.</p>
  <ul>
    <li>Hitung batas arus primer linier sebuah CT 600/1 A kelas 5P10 pada burden pengenal.</li>
    <li>Mengapa CT inti metering kelas 0,2 tidak boleh dihubungkan ke terminal rele OCR?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek CT proteksi yang relevan dengan OCR; desain inti kelas PX/TPY untuk diferensial dibahas di Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat perhitungan burden efektif di Bab 13.B dan evaluasi saturasi di Bab 13.C. <strong>Sumber:</strong> IEC 61869-2:2012 (kelas proteksi 5P/10P, ALF, knee-point voltage).</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan burden sekunder aktual dan ALF efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh panjang kabel kontrol dan beban rele terhadap kenaikan atau penurunan batas jenuh nyata sebuah transformator arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen burden total: impedansi lilitan sekunder CT (R_ct), resistansi kabel pergi-pulang (R_lead), dan burden rele (R_relay).</li>
    <li>Perbedaan mencolok rugi daya kabel pada CT sekunder 5 A dibandingkan 1 A (rasio kuadrat 25:1).</li>
    <li>Rumus ALF efektif ketika burden terpasang lebih kecil daripada burden pengenal pelat nama.</li>
    <li>Pemanfaatan CT 1 A untuk kabel kontrol panjang guna menjaga margin anti-saturasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ALF_eff = ALF_rated × (S_rated + S_ct) / (S_actual + S_ct), dengan S adalah daya semu burden (VA) dan S_ct = I_s,n² · R_ct.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menurunkan burden aktual (misal memakai rele numerik berdaya kecil dan kabel besar) secara otomatis meningkatkan ALF_eff di atas angka pelat nama.</p>
  <ul>
    <li>Hitung resistansi kabel kontrol pergi-pulang: R_lead = 2 · ρ · L / A_kabel.</li>
    <li>Hitung daya rugi kabel S_lead = I_s,n² · R_lead dan tambahkan daya input OCR.</li>
    <li>Masukkan ke rumus ALF_eff dan bandingkan hasilnya terhadap kelipatan gangguan maksimum.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>CT 5P10, 15 VA (5 A, R_ct = 0,2 Ω → S_ct = 5 VA) melayani kabel+rele total 5 VA (S_actual = 5 VA): ALF_eff = 10 × (15 + 5) / (5 + 5) = 20,0 — naik dua kali lipat dari angka pelat nama!</p>
  <ul>
    <li>Hitung rugi daya S_lead pada kabel 40 m (R_lead = 0,30 Ω) untuk CT sekunder 5 A dan bandingkan dengan CT sekunder 1 A.</li>
    <li>Mengapa pemakaian CT lama 5 A yang diganti ke rele numerik biasanya membuat margin anti-saturasi membaik?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pengukuran resistansi lilitan sekunder menggunakan jembatan Kelvin di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk memeriksa tegangan knee-point dan saturasi pada Bab 13.C. <strong>Sumber:</strong> IEC 61869-2:2012 (kelas proteksi 5P/10P, ALF, knee-point voltage).</p>

  </details>

  <details>
  <summary><h3>C. Dampak saturasi CT terhadap pembacaan arus OCR dan perlambatan waktu trip</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan gejala fisik gelombang arus terpotong saat inti CT jenuh serta akibat berbahaya yang ditimbulkannya terhadap OCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme terpotongnya puncak gelombang sekunder ketika fluks inti mencapai titik jenuh (knee-point).</li>
    <li>Pengaruh komponen offset DC (rasio X/R tinggi) yang mempercepat terjadinya saturasi CT jauh di bawah arus simetris batasnya.</li>
    <li>Kecenderungan nilai RMS terukur menyusut di bawah nilai gangguan riil sehingga waktu trip IDMT melambat atau gagal trip elemen 50.</li>
    <li>Pengamatan rekaman gelombang gangguan (COMTRADE) untuk mengenali ciri saturasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan titik jenuh (knee-point voltage) V_kp adalah titik pada kurva eksitasi di mana kenaikan tegangan 10% memicu kenaikan arus eksitasi 50%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saturasi CT pada proteksi OCR umumnya menghasilkan kegagalan kerja lambat (under-reaching / delayed trip), berbeda dengan rele diferensial yang bisa salah trip.</p>
  <ul>
    <li>Bandingkan tegangan sekunder puncak saat gangguan V_sec = I_f,sec × (R_ct + R_lead + R_relay) terhadap V_kp CT.</li>
    <li>Periksa rasio X/R jaringan: bila tinggi, pertimbangkan faktor asimetri DC (1 + X/R) untuk saturasi transien.</li>
    <li>Pastikan rele tetap melihat cukup arus di periode awal setengah siklus sebelum inti CT jenuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>CT dengan V_kp = 180 V pada arus gangguan 100 A sekunder dan impedansi total loop 2,2 Ω membutuhkan tegangan 220 V — CT pasti jenuh dan memangkas arus bacaan sehingga waktu trip kurva VI/EI melambat nyata.</p>
  <ul>
    <li>Hitung kebutuhan tegangan loop sekunder bila arus gangguan 40 A (CT 1 A) dan total impedansi R = 3,5 Ω.</li>
    <li>Sebutkan tiga tanda visual pada rekaman gelombang arus yang mengindikasikan CT mengalami saturasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mitigasi saturasi transien khusus rele diferensial (harmonic/restraint bias) menjadi cakupan Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan verifikasi keandalan tahap high-set 50 di Bab 14.B. <strong>Sumber:</strong> IEC 61869-2:2012 (kelas proteksi 5P/10P, ALF, knee-point voltage).</p>

  </details>

  <details>
  <summary><h3>D. Batas saturasi CT terhadap koordinasi elemen high-set (50) dan selektivitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana saturasi CT pada gangguan besar dapat membuat elemen 50 gagal bekerja sehingga melempar pemutusan ke tingkat 51 yang lebih lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario CT hilir jenuh pada gangguan besar dekat busbar sementara CT hulu tetap linier.</li>
    <li>Efek pergeseran waktu trip antara dua tingkatan IDMT saat salah satu CT mengalami saturasi parsial.</li>
    <li>Strategi penundaan singkat elemen 50 atau penurunan beban sekunder CT agar tidak kalah cepat.</li>
    <li>Pengecekan kesesuaian kelas CT ketika menaikkan kapasitas sumber trafo gardu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi CT jenuh, arus fundamental hasil ukur I_1,sat selalu ≤ I_1,actual sehingga waktu operasi aktual t_sat ≥ t_normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika CT di penyulang jenuh saat gangguan berat, elemen 50 yang diharapkan trip 20 ms bisa tidak aktif dan memaksa rele incoming gardu ikut trip.</p>
  <ul>
    <li>Evaluasi rasio arus gangguan maksimum terhadap ALF_eff pada CT penyulang.</li>
    <li>Bila rasio mendekati atau melampaui ALF_eff, periksa penurunan setting pickup 50 atau perbesar penampang kabel CT.</li>
    <li>Catat potensi perlambatan waktu pada laporan kajian proteksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang yang semula memiliki I_f,max = 5 kA meningkat menjadi 11 kA setelah penambahan trafo kedua di gardu; CT 400/5 A 5P20 (batas 8 kA) mulai jenuh sehingga elemen 50 berisiko meleset.</p>
  <ul>
    <li>Mengapa peningkatan kapasitas trafo gardu induk mengharuskan audit ulang ALF CT seluruh penyulang keluar?</li>
    <li>Sebutkan dua langkah teknis termurah untuk meningkatkan ALF_eff tanpa mengganti fisik CT.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penggantian CT menjadi sensor optik atau Rogowski coil modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke perancangan elemen high-set 50 di Bab 14. <strong>Sumber:</strong> IEC 61869-2:2012 (kelas proteksi 5P/10P, ALF, knee-point voltage).</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan polaritas dan keamanan pengawatan rangkaian sekunder CT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan aturan keselamatan kerja fatal serta pengecekan polaritas yang berpengaruh pada penjumlahan arus residual 50N/51N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan keras membuka rangkaian sekunder CT saat sisi primer bertegangan atau berarus.</li>
    <li>Konvensi penandaan terminal P1–P2 (primer) dan S1–S2 (sekunder) untuk arus sefasa.</li>
    <li>Akibat fatal pembalikan polaritas satu fasa CT terhadap arus residual palsu 3I₀ pada 51N.</li>
    <li>Fungsi shorting link dan test block di panel proteksi untuk isolasi uji aman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu CT fasa terbalik polaritasnya pada skema Holmgreen, arus residual palsu saat beban seimbang sebesar |I_a + I_b − I_c| = 2 × I_load.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu kesalahan polaritas CT saja cukup membuat rele 51N langsung trip seketika begitu penyulang diberi beban normal.</p>
  <ul>
    <li>Pastikan semua tanda P1 menghadap ke arah sumber (busbar) secara konsisten di ketiga fasa.</li>
    <li>Periksa koneksi S1 semua fasa terhubung ke sisi masukan sama di terminal rele dan titik bintang S2 ditanahkan hanya di satu titik.</li>
    <li>Uji rasio dan polaritas dengan injeksi primer sebelum penyulang dioperasikan pertama kali.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada beban seimbang 200 A per fasa, membalik satu CT memunculkan arus residual semu 2 × 200 = 400 A primer — jauh di atas pickup normal 51N (misal 60 A).</p>
  <ul>
    <li>Buktikan secara vektor mengapa pembalikan satu CT menghasilkan magnitudo tepat dua kali arus beban fasa.</li>
    <li>Mengapa pentanahan sekunder CT hanya boleh dilakukan di tepat satu titik?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian rasio dan tegangan knee-point detail di laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan aspek keselamatan dan validasi fisik untuk pengujian komisioning di Bab 19. <strong>Sumber:</strong> IEC 61869-2:2012 (kelas proteksi 5P/10P, ALF, knee-point voltage).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pengaturan Elemen High-Set (50) untuk Gangguan Arus Tinggi Dekat Sumber</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perancangan tingkat arus lebih seketika (50) dan berwaktu tunda pendek (50DT) di atas kurva IDMT: penentuan margin anti-overreach, perhitungan panjang zona lindung, penanganan transien DC, dan peran pada skema fuse-saving.</p>

  <details>
  <summary><h3>A. Tujuan pemakaian elemen high-set (50) di atas kurva IDMT (51)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penambahan elemen seketika (high-set) memangkas drastis energi kerusakan di pangkal saluran tanpa merusak koordinasi ujung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemangkasan bagian atas kurva IDMT sehingga gangguan arus sangat tinggi langsung diputus cepat.</li>
    <li>Pengurangan stres termal dan mekanik pada rel daya, kabel pangkal, dan belitan transformator.</li>
    <li>Kemampuan mengurangi total waktu tunda berjenjang di sisi gardu induk.</li>
    <li>Syarat mutlak adanya pemisahan impedansi (misal trafo atau saluran panjang) agar selektivitas terjaga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi 51 + 50 menghasilkan waktu operasi t_eff(I) = min(t_51(I), t_50) untuk I ≥ I_50, dengan t_50 bernilai intrinsik (10–35 ms) atau waktu tetap sangat singkat (50–100 ms).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Elemen high-set memungkinkan kurva 51 tetap disetel landai atau cukup lambat untuk selektivitas gangguan jauh sekaligus memberi proteksi kilat di pangkal.</p>
  <ul>
    <li>Periksa rasio antara arus gangguan maksimum di pangkal dan arus gangguan maksimum di ujung zona.</li>
    <li>Pastikan rasio tersebut memadai (lazimnya &gt; 1,3–1,5) sehingga ambang I_50 dapat duduk aman di antaranya.</li>
    <li>Aktifkan elemen 50 hanya jika margin terhadap transient overreach terpenuhi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada transformator distribusi, arus gangguan di sisi primer 4500 A sedangkan gangguan maksimum sisi sekunder (dirujuk ke primer) 950 A. Setting I_50 = 1300 A memutus gangguan internal primer dalam 0,03 s alih-alih menunggu kurva 51 di 0,80 s.</p>
  <ul>
    <li>Hitung penghematan energi termal relatif I²·t saat waktu pemutusan gangguan 4500 A turun dari 0,80 s menjadi 0,03 s.</li>
    <li>Sebutkan kondisi jaringan pendek tempat elemen high-set 50 tidak boleh diaktifkan tanpa waktu tunda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elemen instantaneous khusus proteksi diferensial unit pada Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan dasar ANSI 50 pada Bab 4.C dengan optimasi koordinasi di lapangan. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60909-0:2016 (jangkauan high-set 50).</p>

  </details>

  <details>
  <summary><h3>B. Penentuan margin aman I_50 terhadap arus gangguan ujung zona hilir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ambang pickup I_50 agar tidak pernah berlomba trip (overreach) terhadap proteksi yang berada di sisi hilir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan nilai arus gangguan tiga fasa maksimum di batas ujung zona (I_f,end,max).</li>
    <li>Faktor keamanan K_50 terhadap kesalahan CT, toleransi rele, dan transient overreach offset DC.</li>
    <li>Perbedaan kebutuhan K_50 untuk rele numerik berfilter DC (1,20–1,35) dibanding rele lama tanpa filter (1,5–2,0).</li>
    <li>Pemeriksaan ulang batas bawah I_50 terhadap arus inrush trafo atau arus asut motor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setting pickup high-set memenuhi I_50 ≥ K_50 × I_f,end,max, dan wajib pula berada di atas puncak arus transien sehat yang melewati lokasi CT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyetel I_50 terlalu dekat dengan I_f,end,max akan membuat gangguan tepat di belakang bus hilir turut memicu trip di sisi hulu.</p>
  <ul>
    <li>Hitung arus gangguan maksimum di bus sekunder trafo atau di lokasi recloser hilir.</li>
    <li>Kalikan dengan K_50 yang sesuai dengan tipe filter rele dan rasio X/R jaringan.</li>
    <li>Bandingkan dengan arus asut maksimum beban atau inrush trafo; gunakan nilai yang lebih besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saluran dengan arus gangguan ujung zona 2100 A dan rele numerik ber-X/R sedang (K_50 = 1,25), maka I_50 minimum = 1,25 × 2100 = 2625 A (praktis dipilih 2700 A).</p>
  <ul>
    <li>Hitung nilai I_50 bila saluran tersebut terletak dekat gardu induk ber-X/R tinggi sehingga dipakai K_50 = 1,40.</li>
    <li>Jelaskan mengapa untuk proteksi primer trafo, arus inrush trafo sering kali lebih menentukan nilai I_50 dibanding gangguan sekunder.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan formula kompensasi arus DC asimetris lengkap untuk pemutus tenaga.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada studi penyulang Bab 15.B dan trafo Bab 16.C. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60909-0:2016 (jangkauan high-set 50).</p>

  </details>

  <details>
  <summary><h3>C. Jangkauan proteksi elemen 50 (zone coverage) pada saluran seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase panjang saluran yang terlindungi secara seketika oleh elemen high-set pada kondisi gangguan puncak dan minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan arus gangguan sebanding dengan kebalikan jumlah impedansi sumber dan saluran Z_s + x · Z_L.</li>
    <li>Mengapa elemen 50 tidak pernah melindungi 100% panjang saluran bila harus selektif terhadap bus hilir.</li>
    <li>Variasi panjang zona lindung saat level gangguan sumber menurun (mode N−1).</li>
    <li>Konsep zona tumpang tindih dengan kurva 51 yang tetap melindungi ujung saluran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jangkauan panjang zona seketika x (km) diperoleh dengan menyelesaikan I_f(x) = I_50 terhadap jarak x dari gardu sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semakin tinggi impedansi sumber relatif terhadap impedansi saluran, semakin pendek persentase panjang saluran yang dapat dicakup elemen 50.</p>
  <ul>
    <li>Hitung impedansi sumber Z_s dan impedansi saluran per kilometer z_L.</li>
    <li>Tentukan impedansi total maksimum Z_tot = V_ph / I_50 yang masih memicu elemen 50.</li>
    <li>Kurangi Z_s dari Z_tot lalu bagi dengan z_L untuk memperoleh panjang zona x.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem 20 kV (V_ph = 11547 V) dengan Z_s = 1,5 Ω, z_L = 0,4 Ω/km, panjang total 10 km, dan I_50 = 2800 A: Z_tot = 4,12 Ω → x = (4,12 − 1,5) / 0,4 = 6,55 km (65,5% panjang saluran).</p>
  <ul>
    <li>Hitung ulang jangkauan x pada contoh di atas bila satu trafo gardu keluar sehingga Z_s naik menjadi 2,5 Ω.</li>
    <li>Jelaskan risiko salah paham jika mengira elemen 50 melindungi seluruh panjang penyulang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode perhitungan impedansi jarak terkompensasi (rele 21) berada di luar buku ini (lihat Buku 42).</p>

  <h4>Keterkaitan</h4>
  <p>Membantu evaluasi efektivitas elemen 50 pada penyulang distribusi panjang di Bab 15.B. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60909-0:2016 (jangkauan high-set 50).</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan elemen high-set berwaktu tunda sangat pendek (50DT / I&gt;&gt;)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan manfaat memberi waktu tunda 0,04–0,10 s pada tingkat high-set untuk menangkal transien DC, inrush singkat, dan gangguan luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyaringan komponen offset DC yang meluruh cepat dalam 2–4 siklus pertama.</li>
    <li>Koordinasi dua tingkat high-set: I&gt;&gt; (t = 0,05 s) dan I&gt;&gt;&gt; (seketika 0,00 s).</li>
    <li>Pengurangan sensitivitas terhadap gangguan sesaat akibat lonjakan penutupan kapasitor atau PMT.</li>
    <li>Kompromi antara tambahan jeda 50 ms terhadap keamanan (security) yang meningkat tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen 50DT bekerja bila arus bertahan ≥ I_50 selama durasi kontinu t_d50 (umumnya 0,04–0,15 s) tanpa turun di bawah I_reset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penundaan 50 ms saja sudah cukup meluruhkan sebagian besar komponen DC transien awal pada jaringan distribusi biasa.</p>
  <ul>
    <li>Tetapkan I&gt;&gt; pada nilai aman terhadap gangguan ujung zona hilir.</li>
    <li>Tambahkan waktu tunda kecil (misal 0,05 s atau 0,08 s) bila terdapat lonjakan transien penutupan rutin.</li>
    <li>Pertahankan I&gt;&gt;&gt; seketika murni hanya di atas batas puncak gangguan asimetris dan inrush.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saluran udara dengan riwayat sambaran petir dan transien switching, menyetel I&gt;&gt; = 2000 A dengan t = 0,06 s memangkas trip palsu sambil tetap jauh lebih cepat dari kurva 51 (0,55 s).</p>
  <ul>
    <li>Sebutkan perbedaan manfaat antara menambah faktor K_50 versus menambah waktu tunda 0,06 s.</li>
    <li>Kapan tingkat I&gt;&gt;&gt; seketika murni wajib dihindari pada penyulang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas skema pemblokiran otomatis berbasis sinyal komunikasi GOOSE (Buku 46).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada pengaturan pengaman primer trafo di Bab 16.C. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60909-0:2016 (jangkauan high-set 50).</p>

  </details>

  <details>
  <summary><h3>E. Interaksi elemen 50 terhadap siklus Auto-Reclose (skema fuse-saving)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan penerapan khusus elemen seketika yang aktif hanya pada upaya trip pertama untuk menyelamatkan sekering cabang dari gangguan temporer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kerja: trip cepat pertama memutus gangguan temporer sebelum sekering sempat leleh.</li>
    <li>Penguncian (blocking) elemen 50 sesudah trip pertama sehingga bila gangguan permanen, kurva 51 mengambil alih.</li>
    <li>Peluang besar menurunkan frekuensi pemadaman permanen di penyulang udara pedesaan.</li>
    <li>Risiko kedipan tegangan yang dirasakan pelanggan industri bila diterapkan di penyulang utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam mode fuse-saving, elemen 50 diaktifkan pada siklus awal (shot 1) lalu dimatikan otomatis (lockout sementara) selama percobaan penutupan ulang berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keberhasilan skema menuntut waktu total trip cepat plus buka PMT lebih singkat daripada kurva minimum melting sekering cabang.</p>
  <ul>
    <li>Bandingkan waktu kerja elemen 50 ditambah waktu PMT terhadap kurva leleh minimum sekering terkecil di penyulang.</li>
    <li>Konfigurasikan penonaktifan otomatis 50 setelah siklus reclose pertama.</li>
    <li>Evaluasi toleransi pelanggan utama terhadap kedipan tegangan sesaat sebelum mengaktifkan skema ini.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekering 25 A mulai meleleh pada 0,09 s saat arus 800 A. Elemen 50 yang trip dalam 0,02 s ditambah PMT 0,05 s (total 0,07 s) berhasil menyelamatkan sekering pada gangguan ranting temporer.</p>
  <ul>
    <li>Apa yang terjadi pada gangguan permanen di cabang ber-fuse jika elemen 50 lupa dimatikan pada percobaan penutupan ulang kedua?</li>
    <li>Mengapa penyulang kawasan industri sensitif umumnya lebih memilih skema fuse-blowing?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Studi rinci koordinasi kurva TCC sekering-recloser dibahas penuh di Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep high-set (Bab 14) ke aplikasi penyulang distribusi (Bab 15.C). <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60909-0:2016 (jangkauan high-set 50).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi OCR pada Penyulang Distribusi Radial dan Percabangan Beban</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori kurva dan setting ke jaringan distribusi 20 kV radial: perancangan paket setting terpadu, koordinasi dengan recloser dan sekering cabang, strategi penyulang sangat panjang, serta daftar periksa pra-komisioning.</p>

  <details>
  <summary><h3>A. Perancangan setelan OCR terpadu pada penyulang distribusi radial 20 kV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum alur kerja utuh dari data jaringan hingga lembar setting final untuk satu penyulang distribusi radial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data wajib minimum: tegangan nominal, rasio CT, I_load,max, profil CLPU, serta I_f3φ/I_f2φ di pangkal dan ujung.</li>
    <li>Alur keputusan memilih kurva (SI untuk jaringan standar/NGR, VI/EI untuk rasio arus tinggi dan cabang ber-fuse).</li>
    <li>Penetapan I_pickup, TMS, dan elemen 50/50N dalam satu lembar kerja terverifikasi.</li>
    <li>Pengecekan batas termal kabel pangkal serta sensitivitas ujung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu paket setting penyulang radial mencakup minimal empat fungsi: 51P, 50P, 51N/51G, dan 50N/50G.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh parameter dipilih secara berurutan mulai dari batas beban bawah, batas sensitivitas atas, koordinasi waktu hilir, hingga batas termal puncak.</p>
  <ul>
    <li>Validasi rasio CT dan arus beban puncak untuk menetapkan I_s fasa.</li>
    <li>Pilih kurva IEC sesuai karakter impedansi dan proteksi hilir.</li>
    <li>Hitung TMS agar selektif terhadap proteksi hilir sekaligus aman di bawah batas termal kabel.</li>
    <li>Tambahkan elemen 50 jika arus gangguan pangkal jauh melampaui ujung zona.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang 20 kV (CT 400/5 A, I_L,max = 260 A, I_f,pangkal = 5200 A, I_f,ujung = 980 A): dipilih pickup I_s = 320 A (4,0 A sec), kurva IEC VI dengan TMS = 0,28 (M=16,25 → 0,248 s; M=3,06 → 1,835 s).</p>
  <ul>
    <li>Verifikasi ulang angka waktu trip 0,248 s dan 1,835 s pada contoh numerik di atas menggunakan persamaan IEC VI.</li>
    <li>Hitung faktor sensitivitas K_s pada gangguan dua fasa di ujung penyulang bila I_f3φ,ujung = 980 A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas satu penyulang radial beserta antarmuka langsungnya; koordinasi jaringan loop dibahas pada Buku 42 dan Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan konsep Bab 11, Bab 12, Bab 13, dan Bab 14 dalam satu studi kasus nyata. <strong>Sumber:</strong> IEC 60255-151:2009; IEEE Std C37.112-2018 (koordinasi penyulang radial).</p>

  </details>

  <details>
  <summary><h3>B. Koordinasi bertingkat antara OCR gardu induk dan recloser/sectionalizer di saluran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penyesuaian pickup, jenis kurva, dan TMS saat sebuah penyulang panjang terbagi oleh satu atau lebih recloser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip pembagian beban dan arus gangguan di titik lokasi recloser tengah saluran.</li>
    <li>Penyelarasan jenis kurva antara OCR gardu induk (hulu) dan recloser (hilir) agar tidak bersilang.</li>
    <li>Alokasi margin waktu Δt antara kurva lambat recloser dan kurva gardu induk.</li>
    <li>Pertimbangan pengaruh waktu mati auto-reclose recloser terhadap reset OCR gardu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin koordinasi recloser–OCR gardu Δt = t_OCR(I_f,rec) − t_rec,slow(I_f,rec) ≥ 0,25–0,35 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menggunakan keluarga kurva yang sama (misal keduanya IEC VI atau keduanya EI) jauh memudahkan penjagaan margin di sepanjang bentang arus gangguan.</p>
  <ul>
    <li>Peroleh kurva cepat dan kurva lambat yang aktif pada recloser lapangan.</li>
    <li>Evaluasi waktu trip recloser lambat pada arus gangguan maksimum di titik pemasangan recloser.</li>
    <li>Setel TMS OCR gardu sehingga memberi margin Δt memadai di atas kurva lambat recloser.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Recloser di tengah penyulang memiliki kurva lambat t = 0,42 s pada arus gangguan lokal 2800 A. OCR gardu induk disetel minimal t = 0,42 + 0,30 = 0,72 s pada 2800 A agar recloser selalu mengisolasi gangguan hilir lebih dulu.</p>
  <ul>
    <li>Sebutkan akibat operasional jika kurva gardu induk lebih cepat daripada kurva lambat recloser pada gangguan permanen di hilir recloser.</li>
    <li>Mengapa OCR gardu sebaiknya menggunakan mode reset instan ketika berkoordinasi dengan recloser?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika urutan hitungan sectionalizer elektronik secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pembahasan reset Bab 10.D dengan penerapan penyulang udara nyata. <strong>Sumber:</strong> IEC 60255-151:2009; IEEE Std C37.112-2018 (koordinasi penyulang radial).</p>

  </details>

  <details>
  <summary><h3>C. Koordinasi awal OCR penyulang terhadap sekering cabang (cut-out)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan praktis menjaga selektivitas dasar antara OCR utama penyulang dengan sekering lebur di percabangan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan kurva minimum melting (awal leleh) dan total clearing (padam sempurna) sekering.</li>
    <li>Alasan kurva Extremely Inverse (EI) menghasilkan margin paling sejajar dengan sekering cabang.</li>
    <li>Penentuan batas arus atas koordinasi (maksimum arus di mana sekering masih sempat putus lebih dulu).</li>
    <li>Konsekuensi penggunaan elemen 50 terhadap potensi sekering gagal melebur (fuse-saving) atau putus serentak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat selektivitas hulu-hilir terhadap sekering menuntut t_OCR(I) ≥ K_fuse × t_fuse,total(I) (lazimnya margin minimal 0,15–0,25 s atau faktor 1,25–1,35).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sekering harus sudah selesai memadamkan busur sebelum OCR gardu menyelesaikan pergerakannya menuju trip.</p>
  <ul>
    <li>Identifikasi rating sekering terbesar yang terpasang di percabangan penyulang tersebut.</li>
    <li>Baca kurva total clearing sekering pada arus gangguan maksimum titik cabang.</li>
    <li>Pilih kurva EI atau VI untuk OCR penyulang agar tidak bersilangan di rentang arus menengah hingga tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika cabang memakai sekering 63 A dengan total clearing 0,18 s pada 1800 A, OCR penyulang harus tetap di atas 0,18 + 0,22 = 0,40 s pada 1800 A.</p>
  <ul>
    <li>Mengapa rating sekering terbesar di suatu penyulang menjadi pembatas utama penyetelan kurva OCR gardu?</li>
    <li>Bedakan tujuan menjaga jarak terhadap minimum melting versus total clearing.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan grafik TCC lengkap multi-ukuran fuse dibahas mendalam pada Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan keunggulan kurva EI dari Bab 7.E. <strong>Sumber:</strong> IEC 60255-151:2009; IEEE Std C37.112-2018 (koordinasi penyulang radial).</p>

  </details>

  <details>
  <summary><h3>D. Strategi mengatasi penyulang sangat panjang dengan rasio I_f,min / I_L,max kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun opsi rekayasa ketika gangguan ujung saluran terlalu kecil untuk dibedakan jelas dari beban puncak normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala klasik jendela pickup tertutup atau K_s &lt; 1,2 pada penyulang pedesaan puluhan kilometer.</li>
    <li>Opsi 1: pemasangan recloser tengah saluran untuk memperpendek zona pengamatan OCR gardu.</li>
    <li>Opsi 2: mengandalkan proteksi gangguan tanah (51N/51G) karena pickup jauh lebih rendah.</li>
    <li>Opsi 3: penggunaan elemen 51V atau pemindahan ke rele jarak bila arus beban mendekati gangguan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila I_f2φ,ujung &lt; 1,5 × I_L,max, OCR fasa tunggal di gardu induk secara prinsip tidak dapat membedakan dengan aman beban puncak dari gangguan ujung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memaksakan pickup rendah pada kondisi tersebut akan menyebabkan pemadaman massal akibat trip beban lebih saat jam sibuk.</p>
  <ul>
    <li>Hitung rasio I_f2φ,ujung / I_L,max untuk setiap penyulang panjang.</li>
    <li>Jika rasio &lt; 1,5, evaluasi penambahan recloser tengah dengan pickup lebih kecil sesuai arus beban segmen hilir.</li>
    <li>Pastikan proteksi gangguan tanah 51N/51G tetap peka memutus gangguan fasa-tanah ujung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang 28 km berbeban pangkal 260 A memiliki I_f2φ,ujung hanya 340 A (rasio 1,31). Memasang recloser di km 14 (beban hilir 90 A) memungkinkan pickup recloser disetel 120 A sehingga K_s melompat menjadi 340 / 120 = 2,83.</p>
  <ul>
    <li>Sebutkan keterbatasan OCR konvensional dalam melindungi penyulang berbeban besar tetapi sangat panjang.</li>
    <li>Mengapa proteksi 51N/51G tidak terpengaruh oleh tingginya arus beban tiga fasa seimbang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Detail perhitungan rele jarak mho/quadrilateral untuk saluran panjang diuraikan di Buku 42.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis sensitivitas Bab 11.C dengan arsitektur jaringan distribusi. <strong>Sumber:</strong> IEC 60255-151:2009; IEEE Std C37.112-2018 (koordinasi penyulang radial).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa kelayakan akhir setting OCR penyulang sebelum komisioning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan gerbang verifikasi sistematis agar tidak ada kesalahan angka, satuan, atau batas fisik sebelum lembar setting disahkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecocokan rasio CT di lapangan dengan rasio yang dipakai dalam perhitungan.</li>
    <li>Kesesuaian nilai pickup terhadap beban puncak, KHA, CLPU, dan sensitivitas ujung.</li>
    <li>Pengecekan margin selektivitas minimal di arus gangguan maksimum serta minimum.</li>
    <li>Kejelasan penulisan satuan primer/sekunder, standar kurva (IEC/IEEE), TMS/TD, dan mode reset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa pra-komisioning memastikan setiap asumsi desain telah diverifikasi ulang terhadap data instalasi aktual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu kesalahan satuan (memasukkan nilai primer ke kolom sekunder) atau tertukarnya nama kurva IEC/IEEE dapat menggagalkan seluruh koordinasi.</p>
  <ul>
    <li>Verifikasi ulang rasio CT dan tap aktif di panel serta kotak terminal luar.</li>
    <li>Cek tanda tangan dan perhitungan ulang semua angka kunci (I_s, TMS, I_50, waktu trip di M = 2 dan M = 10).</li>
    <li>Konfirmasi kesesuaian mode reset dan batas saturasi CT sebelum uji injeksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit lembar setting menemukan nilai 51N tertulis 1,0 A tanpa label 'sekunder' pada CT 400/5 A; konfirmasi berhasil mencegah teknisi menyetel 0,2 × I_n secara keliru.</p>
  <ul>
    <li>Susun lima pertanyaan pemeriksaan tercepat yang wajib dijawab sebelum menyetujui lembar setting baru.</li>
    <li>Mengapa pengecekan silang dengan dua nilai M berbeda efektif menangkap kesalahan input jenis kurva?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pelaksanaan uji injeksi sekunder dibahas terperinci di Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi aplikasi penyulang dan mengantarkan ke proteksi transformator di Bab 16. <strong>Sumber:</strong> IEC 60255-151:2009; IEEE Std C37.112-2018 (koordinasi penyulang radial).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi OCR pada Sisi Primer Transformator Tenaga dan Arus Inrush</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan OCR non-unit pada sisi primer transformator: konversi arus nominal dan gangguan melalui impedansi serta vektor grup, ketahanan terhadap inrush magnetisasi, setting high-set 50, batas termal kerusakan, dan koordinasi primer–sekunder.</p>

  <details>
  <summary><h3>A. Peran OCR sisi primer transformator tenaga sebagai pengaman utama dan cadangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas tanggung jawab OCR pada sisi tegangan tinggi transformator distribusi dan daya tanpa mencampurkannya dengan rele diferensial atau Buchholz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan OCR (50/51) sebagai pengaman utama pada trafo distribusi berdaya kecil hingga menengah.</li>
    <li>Pemanfaatan OCR sebagai cadangan eksternal (through-fault backup) pada trafo daya besar yang sudah memakai 87T.</li>
    <li>Kewajiban memetakan arus gangguan sisi sekunder ke sisi primer melalui perbandingan rasio tegangan (vektor grup).</li>
    <li>Batas tegas: buku ini tidak membahas rele diferensial 87T (Buku 41), Buchholz (Buku 43), maupun REF (Buku 44).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus nominal primer trafo I_n,HV = S_n / (√3 · V_HV). Arus gangguan sisi sekunder yang dirujuk ke sisi primer mengikuti perbandingan tegangan dan tipe belitan (Dyn5, Dyn11, YNd5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proteksi OCR primer tidak boleh trip oleh arus inrush saat penyalaan maupun oleh gangguan sekunder yang seharusnya diputus PMT sisi sekunder.</p>
  <ul>
    <li>Hitung arus nominal primer I_n,HV dari daya semu S_n (MVA atau kVA) dan tegangan nominal V_HV.</li>
    <li>Hitung arus gangguan maksimum di bus sekunder lalu konversikan ke arus fasa sisi primer.</li>
    <li>Pastikan efek vektor grup (misal Dyn11 pada gangguan fasa-ke-fasa sekunder) diperhitungkan pada arus fasa primer.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Trafo 2000 kVA, 20/0,4 kV, Z_k = 6% memiliki I_n,HV = 2000 / (√3 × 20) = 57,7 A. Arus hubung singkat tiga fasa di bus sekunder (sumber tak terbatas) setara 57,7 / 0,06 = 962 A di sisi primer.</p>
  <ul>
    <li>Hitung arus nominal primer dan arus gangguan maksimum sekunder (dirujuk ke primer) untuk trafo 1000 kVA, 20/0,4 kV, Z_k = 5%.</li>
    <li>Mengapa transformator daya besar tetap memerlukan OCR meskipun sudah dilengkapi rele diferensial 87T dan Buchholz?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rancangan bias persentase dan penguncian harmonisa kedua rele diferensial 87T dikupas khusus pada Buku 41.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan arus transien di Bab 3.D dan membuka perancangan elemen trafo di Bab 16.B. <strong>Sumber:</strong> IEC 60076-5:2006; IEEE Std C57.109-2018 (kurva kerusakan termal transformator).</p>

  </details>

  <details>
  <summary><h3>B. Titik arus inrush magnetisasi dan ketahanan OCR saat energisasi trafo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kurva 51 dan elemen 50 pada sisi primer transformator tidak mengalami salah kerja akibat lonjakan arus magnetisasi sesaat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Besar tipikal titik inrush magnetisasi: 8–12 × I_n selama 0,10 s (pedoman praktis evaluasi proteksi trafo).</li>
    <li>Sifat asimetris satu arah arus inrush yang kaya komponen harmonisa kedua.</li>
    <li>Kewajiban menempatkan kurva 51 dan elemen 50 secara aman di kanan-atas titik inrush.</li>
    <li>Perbedaan ketahanan terhadap inrush antara kurva SI, VI, dan EI pada setting TMS rendah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik uji inrush praktis dimodelkan pada (I_inrush ≈ 8–12 × I_n, t ≈ 0,10 s) untuk verifikasi cepat kurva OCR sisi primer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Apabila waktu trip OCR pada 10 × I_n lebih singkat daripada 0,10 s, transformator berisiko langsung trip setiap kali PMT primer ditutup.</p>
  <ul>
    <li>Plot titik inrush (misal 10 × I_n pada 0,10 s) pada grafik waktu-arus sisi primer trafo.</li>
    <li>Uji waktu operasi kurva 51 pada M = 10 × I_n / I_pickup; pastikan ≥ 0,15–0,20 s agar memberi ruang aman.</li>
    <li>Verifikasi pula agar setting elemen seketika I_50 tidak tersentuh oleh puncak inrush.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk trafo 2000 kVA (I_n = 57,7 A), titik inrush 10 × I_n adalah 577 A selama 0,10 s. Bila pickup 51 disetel 75 A (M = 7,69) dengan SI TMS = 0,15, waktu trip adalah 0,15 × 3,36 = 0,50 s — aman jauh di atas 0,10 s.</p>
  <ul>
    <li>Uji ulang waktu trip pada contoh di atas bila kurva diganti ke EI TMS = 0,15 pada M = 7,69.</li>
    <li>Faktor fisik apa saja yang menyebabkan besar arus inrush berbeda-beda setiap kali trafo dinyalakan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma second-harmonic blocking internal rele diferensial (Buku 41).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan penetapan pickup high-set primer pada Bab 16.C. <strong>Sumber:</strong> IEC 60076-5:2006; IEEE Std C57.109-2018 (kurva kerusakan termal transformator).</p>

  </details>

  <details>
  <summary><h3>C. Setting elemen high-set (50) primer trafo terhadap gangguan sekunder dan inrush</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang pickup I_50 sisi primer agar hanya menangkap gangguan hubung singkat internal primer atau bushing HV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah pertama: ≥ 1,25–1,35 × arus gangguan tiga fasa maksimum bus sekunder (dirujuk ke primer).</li>
    <li>Batas bawah kedua: aman di atas puncak arus inrush magnetisasi (lazimnya 10–14 × I_n bila tanpa tunda).</li>
    <li>Penggunaan nilai terbesar dari kedua batas bawah sebagai I_50 final.</li>
    <li>Opsi penundaan kecil 0,06–0,10 s pada I_50 agar lebih kebal terhadap puncak transien awal inrush.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_50,HV = max(K_50 × I_f,LV,max(ref HV), K_inrush × I_n,HV), dengan K_50 ≈ 1,25–1,35 dan K_inrush lazimnya 10–12 (tanpa tunda) atau 8–10 (tunda singkat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan nilai maksimum menjamin elemen seketika tidak salah trip baik karena gangguan eksternal di sisi sekunder maupun karena penyalaan trafo.</p>
  <ul>
    <li>Hitung arus gangguan maksimum bus sekunder yang dirujuk ke sisi primer dan kalikan 1,30.</li>
    <li>Hitung perkalian arus nominal primer trafo dengan faktor inrush yang sesuai.</li>
    <li>Ambil angka terbesar di antara keduanya dan pastikan masih di bawah arus gangguan bus primer.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada trafo 2000 kVA (I_n = 57,7 A, Z_k = 6%): 1,30 × 962 A = 1251 A, sedangkan 12 × 57,7 A = 692 A. Di sini gangguan sekunder mendominasi sehingga dipilih I_50 = 1300 A.</p>
  <ul>
    <li>Hitung I_50 pada trafo 2000 kVA dengan Z_k = 10% (arus gangguan sekunder turun) dan tentukan batas mana yang kini mendominasi.</li>
    <li>Mengapa untuk trafo berimpedansi tinggi, batas inrush justru sering mengalahkan batas gangguan sekunder?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas kejenuhan CT HV dibahas mengikuti metodologi Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus margin high-set dari Bab 14.B ke aset transformator nyata. <strong>Sumber:</strong> IEC 60076-5:2006; IEEE Std C57.109-2018 (kurva kerusakan termal transformator).</p>

  </details>

  <details>
  <summary><h3>D. Kurva ketahanan kerusakan termal transformator (ANSI/IEEE C57.109 dan IEC 60076-5)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa agar kurva 51 sisi primer tidak pernah memotong kurva batas ketahanan termal dan mekanik belitan transformator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna kurva batas kerusakan (damage curve) trafo: 2 detik pada arus hubung singkat simetris maksimum.</li>
    <li>Perubahan bentuk kurva kerusakan untuk trafo kategori I–IV menurut standar internasional.</li>
    <li>Penggunaan faktor koreksi 0,58 untuk gangguan satu fasa-ke-tanah sekunder pada trafo vektor Dyn.</li>
    <li>Syarat koordinasi ideal: kurva 51 primer berada nyaman di antara kurva beban/inrush (bawah-kiri) dan kurva kerusakan (atas-kanan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas termal sederhana memenuhi I²·t ≤ (I_sc)² × 2 s (dengan I_sc = I_n / z_k pada impedansi sumber tak terbatas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap detik tambahan pada arus hubung singkat besar memperpendek umur isolasi kertas trafo dan menaikkan risiko deformasi belitan.</p>
  <ul>
    <li>Plot titik I_sc (pada 2 s) dan tarik kurva I²·t yang sesuai spesifikasi trafo.</li>
    <li>Verifikasi bahwa waktu total pemutusan t_clear sisi primer selalu berada di bawah kurva tersebut.</li>
    <li>Jika trafo vektor Dyn mengalami gangguan fasa-tanah sekunder, periksa sensitivitas arus primer yang hanya sekitar 0,58 × arus sekunder dirujuk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Trafo 2000 kVA (I_n = 57,7 A, Z_k = 6%) memiliki I_sc = 962 A pada batas tahan 2,0 s. Kurva 51 primer harus memutus gangguan 962 A jauh sebelum 2,0 s (misal 0,65–0,90 s agar masih selektif dengan PMT sekunder).</p>
  <ul>
    <li>Hitung arus batas tahan 2 detik pada trafo 10 MVA, 20/6,6 kV, Z_k = 8% (dirujuk ke sisi 20 kV).</li>
    <li>Mengapa proteksi trafo vektor Dyn memiliki celah sensitivitas ketika gangguan satu fasa-tanah terjadi di belitan delta atau bintang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengujian hubung singkat dinamis pabrik maupun analisis gas terlarut (DGA).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi batas termal dari Bab 12.B. <strong>Sumber:</strong> IEC 60076-5:2006; IEEE Std C57.109-2018 (kurva kerusakan termal transformator).</p>

  </details>

  <details>
  <summary><h3>E. Koordinasi OCR primer terhadap OCR sekunder dan penyulang hilir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan waktu berjenjang antara penyulang keluar sekunder, PMT incoming sekunder, dan PMT sisi primer trafo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga lapis pengaman pada trafo distribusi/gardu: penyulang keluar → incomer LV/MV → primer HV.</li>
    <li>Pemilihan nilai pickup primer lazimnya 1,2–1,5 × I_n,HV agar mengizinkan beban darurat singkat trafo.</li>
    <li>Menjaga selektivitas tetap utuh pada arus gangguan maksimum sisi sekunder tanpa menembus kurva kerusakan trafo.</li>
    <li>Pemanfaatan elemen 50N/51N pada sisi bintang sekunder untuk melengkapi gangguan tanah yang kurang terbaca di sisi primer.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin waktu koordinasi sisi primer ke incomer sekunder Δt = t_HV(I_f,LV,max) − t_LV(I_f,LV,max) ≥ 0,25–0,40 s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika trafo memakai pendinginan bertingkat (ONAN/ONAF), batas beban lebih pickup wajib mengacu pada kapasitas maksimum atau disertai kurva alarm termal.</p>
  <ul>
    <li>Tentukan kurva dan waktu trip incomer sekunder terlebih dahulu.</li>
    <li>Tambahkan margin Δt pada arus gangguan maksimum bus sekunder (dirujuk ke sisi primer).</li>
    <li>Pilih kurva (umumnya SI atau VI) dan TMS sisi primer agar berada di bawah batas 2 detik trafo.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila incomer sekunder memutus gangguan 962 A (dirujuk ke primer) dalam 0,55 s, maka OCR primer disetel ~0,90 s pada 962 A sehingga masih menyisakan ruang lebih dari 1,0 s di bawah batas termal 2,0 s.</p>
  <ul>
    <li>Mengapa gangguan satu fasa-tanah di sisi sekunder trafo Dyn lebih tepat ditangani oleh elemen 51N sekunder daripada menunggu OCR primer?</li>
    <li>Sebutkan tiga kurva yang harus selalu tampil bersama pada satu plot proteksi arus lebih transformator.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Proteksi gangguan tanah terbatas khusus belitan (64REF) dikupas tersendiri pada Buku 44.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi trafo dan mengantarkan ke proteksi motor induksi di Bab 17. <strong>Sumber:</strong> IEC 60076-5:2006; IEEE Std C57.109-2018 (kurva kerusakan termal transformator).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi OCR pada Motor Induksi Tegangan Menengah dan Beban Berdinamika Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penerapan OCR pada motor induksi (jendela starting vs macet rotor, pemilihan kurva LTI/EI, setting high-set 50, keterbatasan dibanding kode 49) serta penyesuaian singkat pada beban kapasitor dan industri dinamis.</p>

  <details>
  <summary><h3>A. Karakteristik arus asut (starting) dan batas waktu macet rotor motor induksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua titik kurva fisik utama yang mengapit pengaturan OCR pada motor induksi tegangan menengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lonjakan arus asut motor Direct-On-Line (DOL) sebesar 5–8 × I_n selama beberapa detik hingga belasan detik.</li>
    <li>Perbedaan batas waktu macet rotor (locked-rotor withstand time) dalam kondisi dingin (cold) dan panas (hot).</li>
    <li>Penurunan waktu asut dibanding kondisi normal bila tegangan busbar anjlok saat motor besar start.</li>
    <li>Risiko kerusakan isolasi rotor akibat panas berlebih bila motor gagal berputar dan proteksi terlambat trip.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela operasi aman motor berada di atas kurva starting (I_start, t_start) namun di bawah batas macet rotor panas (I_LR, t_LR,hot).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proteksi motor yang hanya memakai kurva SI/EI tanpa memperhatikan kedua titik tersebut dapat trip palsu saat asut atau membiarkan rotor terbakar saat macet.</p>
  <ul>
    <li>Kumpulkan lembar data motor dari pabrikan: I_n, I_start / I_n, t_start (pada 100% dan 80% tegangan), serta t_LR,hot dan t_LR,cold.</li>
    <li>Plot kurva arus asut beserta kurva batas macet rotor pada grafik log-log.</li>
    <li>Pastikan durasi starting tetap jelas lebih pendek daripada t_LR,hot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 6,6 kV dengan I_n = 85 A, I_start = 6 × I_n (510 A), t_start = 8 s, dan t_LR,hot = 14 s memiliki ruang sempit 6 detik di mana kurva proteksi harus duduk aman.</p>
  <ul>
    <li>Mengapa verifikasi waktu asut motor wajib ikut dicek pada kondisi tegangan 80% nominal?</li>
    <li>Bedakan tujuan t_LR,cold dengan t_LR,hot dalam analisis pengoperasian ulang motor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain kumparan sangkar tupai maupun metode starting soft-starter/VSD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan kurva LTI/EI motor di Bab 17.B. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60871-1:2014 (kapasitor); panduan proteksi motor MV.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan kurva IDMT/LTI untuk melewati arus asut namun melindungi macet rotor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kurva Extremely Inverse atau Long-Time Inverse disesuaikan agar melewati profil starting motor tanpa memotong batas macet rotor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan pickup fasa 51 motor lazimnya 1,15–1,25 × I_n (bergantung service factor motor).</li>
    <li>Pengujian waktu trip kurva SI, EI, dan LTI pada titik M_start = I_start / I_pickup.</li>
    <li>Alasan LTI (k = 120) sangat efektif untuk motor ber-inersi tinggi (t_start ≥ 10–15 s).</li>
    <li>Pemanfaatan elemen macet rotor terpisah (51LR) pada rele proteksi motor modern bila t_start mendekati t_LR,hot.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila I_pickup = 1,2 × I_n dan I_start = 6 × I_n, maka rasio starting M_start = 6 / 1,2 = 5,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu trip rele pada M_start wajib memenuhi t_start + margin ≤ t_relay(M_start) &lt; t_LR,hot.</p>
  <ul>
    <li>Tetapkan I_pickup di atas arus beban kontinu sesuai service factor motor.</li>
    <li>Hitung M_start = I_start / I_pickup.</li>
    <li>Uji TMS pada kurva EI atau LTI sehingga t_relay(M_start) duduk aman di antara t_start dan t_LR,hot.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh motor 6,6 kV (I_n = 85 A, I_pickup = 102 A, I_start = 510 A → M = 5,0, t_start = 8 s, t_LR,hot = 14 s), kurva LTI dengan TMS = 0,36 menghasilkan t_op = 0,36 × 30,0 = 10,80 s — tepat di tengah jendela aman!</p>
  <ul>
    <li>Hitung TMS kurva IEC EI agar memberi waktu trip yang sama (10,8 s) pada M = 5,0 dan nilai apakah angkanya masih dalam rentang rele standar.</li>
    <li>Mengapa motor yang gagal start pada detik ke-12 tidak boleh dibiarkan menunggu kurva SI TMS tinggi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Detail konstanta termal pemanasan dan pendinginan model kode 49 (IEC 60255-149) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus kurva LTI dari Bab 8.B ke kasus nyata. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60871-1:2014 (kapasitor); panduan proteksi motor MV.</p>

  </details>

  <details>
  <summary><h3>C. Setting elemen seketika (50) motor terhadap arus subtransien awal starting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang pickup I_50 motor agar memutus hubung singkat terminal seketika namun kebal terhadap lonjakan siklus pertama saat motor dinyalakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak sesaat asimetris arus starting pada setengah siklus pertama dapat melampaui 1,6–2,0 × nilai RMS I_start.</li>
    <li>Aturan praktis faktor keamanan I_50 motor: 1,7–2,0 × I_start (seketika murni) atau 1,25–1,4 × I_start (bila tunda singkat 0,06–0,10 s).</li>
    <li>Peran elemen 50 melindungi kabel feeder motor dan kotak terminal dari gangguan fasa-fasa besar.</li>
    <li>Kewaspadaan terhadap arus gangguan balik motor besar ketika terjadi gangguan di busbar utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_50,motor ≥ K_asym × I_start,rms, dengan K_asym ≈ 1,7–2,0 untuk elemen seketika murni (tanpa tunda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyetel I_50 hanya sedikit di atas I_start,rms (misal 1,2× tanpa tunda) hampir pasti menyebabkan trip saat penyalaan pertama.</p>
  <ul>
    <li>Ambil nilai arus starting RMS I_start dari kurva pabrikan.</li>
    <li>Kalikan dengan K_asym sesuai keberadaan filter DC dan waktu tunda elemen 50.</li>
    <li>Pastikan nilai akhir I_50 masih berada di bawah arus hubung singkat minimum terminal motor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk motor 6,6 kV dengan I_start = 510 A RMS, setting seketika murni memakai I_50 = 1,8 × 510 = 918 A (praktis disetel 950 A). Jika diberi tunda singkat 0,08 s, nilai dapat diturunkan menjadi 1,35 × 510 ≈ 700 A.</p>
  <ul>
    <li>Hitung setting I_50 murni bila motor memiliki I_n = 120 A dan rasio starting 6,5×.</li>
    <li>Jelaskan risiko membiarkan I_50 disetel terlalu tinggi hingga melampaui arus gangguan dua fasa di terminal motor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kontribusi arus hubung singkat balik (motor backfeed) ke busbar pada analisis IEEE 1584.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penerapan elemen 50 dari Bab 14.B. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60871-1:2014 (kapasitor); panduan proteksi motor MV.</p>

  </details>

  <details>
  <summary><h3>D. Keterbatasan OCR murni untuk proteksi beban lebih termal kontinu motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa OCR 51 tetap tidak ideal menggantikan model termal 49 pada beban motor berfluktuasi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>OCR tidak memiliki memori panas kumparan sebelum motor mengalami beban berlebih ringan.</li>
    <li>Beban berulang (intermittent duty) atau suhu ruang tinggi tidak terbaca oleh elemen arus lebih sederhana.</li>
    <li>Peran elemen 49 (thermal overload) yang melengkapi 50/51 pada motor tegangan menengah bernilai tinggi.</li>
    <li>Batas minimum proteksi arus lebih gangguan tanah (50G/51G) memakai CBCT untuk keselamatan personel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model termal orde satu memantau kenaikan suhu θ(t) berdasarkan konstanta waktu pemanasan τ_heat dan pendinginan τ_cool.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi standar industri yang sehat untuk motor tegangan menengah adalah 50/51 (hubung singkat) + 49 (termal) + 50G/51G (tanah via CBCT) + 46 (ketidakseimbangan).</p>
  <ul>
    <li>Pisahkan tugas proteksi hubung singkat (50/51) dari tugas proteksi pemanasan lambat (49).</li>
    <li>Jika motor hanya memakai rele OCR sederhana, tambahkan pemeriksaan suhu belitan RTD bila tersedia.</li>
    <li>Pastikan arus gangguan tanah motor diamankan dengan CBCT peka agar tidak menunggu arus fasa membesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor yang baru saja bekerja penuh selama 5 jam lalu dimatikan 2 menit masih dalam keadaan panas; OCR 51 tanpa memori termal menganggap motor dingin sehingga mengizinkan waktu asut penuh kedua kali yang berpotensi merusak isolasi.</p>
  <ul>
    <li>Sebutkan tiga kondisi operasional motor yang tidak dapat dideteksi secara akurat oleh OCR 51 murni.</li>
    <li>Mengapa motor ber-tegangan menengah selalu dianjurkan memakai CBCT (50G) ketimbang hanya 51N?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Persamaan kurva thermal replica IEC 60255-149 berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan pengawatan CBCT 50G/51G di Bab 18.B. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60871-1:2014 (kapasitor); panduan proteksi motor MV.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi setting OCR untuk beban industri dinamis selain motor (kapasitor dan tungku)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi gambaran ringkas penyesuaian dasar pickup dan penundaan OCR pada beban non-motor yang memiliki arus transien khas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bank kapasitor: lonjakan arus switching frekuensi tinggi dan kandungan harmonisa menuntut pickup 1,30–1,45 × I_n.</li>
    <li>Beban tungku busur / pengelasan: fluktuasi arus ekstrem singkat membutuhkan penundaan agar tidak trip palsu.</li>
    <li>Penggunaan pembacaan fundamental vs True RMS pada beban penyearah (VSD/rectifier).</li>
    <li>Pemisahan proteksi beban lokal agar gangguan cabang tidak mematikan seluruh busbar pabrik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bank kapasitor, batas aman pickup kontinu lazimnya mengacu pada standar IEC 60871 yang mengizinkan arus hingga 1,30 × I_n akibat toleransi kapasitansi dan harmonisa tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menyetel pickup kapasitor ketat pada 1,10 × I_n hampir pasti memicu trip berulang saat tegangan sistem naik 5% atau harmonisa hadir.</p>
  <ul>
    <li>Identifikasi jenis beban khusus di luar motor induksi biasa.</li>
    <li>Tambahkan margin pickup sesuai standar peralatan terkait (misal 1,35 × I_n untuk kapasitor).</li>
    <li>Gunakan waktu tunda pendek (0,05–0,10 s) pada elemen 50 kapasitor agar kebal terhadap lonjakan switching.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bank kapasitor 20 kV dengan arus nominal 45 A disetel pickup 51 pada 1,35 × 45 = 60,8 A untuk menahan toleransi pabrik serta arus harmonisa jaringan tanpa salah kerja.</p>
  <ul>
    <li>Mengapa arus inrush penyambungan antar-bank kapasitor (back-to-back) menuntut elemen 50 memiliki waktu tunda atau filter frekuensi?</li>
    <li>Sebutkan perbedaan utama karakter arus starting motor dibanding lonjakan switching bank kapasitor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa panduan ringkas penyesuaian OCR; proteksi ketidakseimbangan tegangan/arus khusus bank kapasitor (60) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian beban industri dan membuka pembahasan gangguan tanah serta berarah di Bab 18. <strong>Sumber:</strong> IEC 60255-151:2009; IEC 60871-1:2014 (kapasitor); panduan proteksi motor MV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proteksi Gangguan Tanah Berbasis Arus Lebih (50N/51N dan 50G/51G) serta Dasar 67/67N</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan proteksi gangguan tanah residual (50N/51N) dan terukur langsung via CBCT (50G/51G), dasar kerja arah 67/67N, pencegahan sympathetic tripping dan arus residual palsu, serta penyelarasan elemen fasa dan tanah.</p>

  <details>
  <summary><h3>A. Perancangan setting 50N/51N (residual) dan pengaruh sistem pentanahan netral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pilihan nilai pickup serta kurva gangguan tanah residual (51N) terhadap jenis pentanahan titik netral gardu induk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh sistem ditanahkan langsung (solidly grounded), tahanan rendah (NGR 12–40 Ω), dan tahanan tinggi.</li>
    <li>Rentang umum pickup 51N: 10%–30% × I_n,CT (mempertimbangkan arus ketidakseimbangan beban normal).</li>
    <li>Alasan NGR tetap cocok memakai kurva SI karena arus gangguan tanah relatif seragam sepanjang penyulang.</li>
    <li>Risiko arus residual palsu akibat saturasi salah satu CT fasa saat gangguan fasa-ke-fasa berat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem dengan NGR R_N, arus gangguan tanah maksimum dibatasi sekitar I_gf,max ≈ V_ph / R_N (mengabaikan impedansi saluran yang relatif kecil dibanding R_N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena arus beban normal tiga fasa hampir seimbang, pickup 51N dapat disetel jauh lebih sensitif daripada pickup fasa 51P.</p>
  <ul>
    <li>Identifikasi jenis pentanahan netral sistem dan hitung arus gangguan tanah maksimum I_gf,max.</li>
    <li>Tetapkan pickup 51N di kisaran 10%–25% dari I_n,CT (namun di atas arus ketidakseimbangan normal dan arus bocor kapasitif).</li>
    <li>Pilih kurva (lazimnya SI atau DT) dan koordinasikan TMS dengan margin Δt yang sama seperti elemen fasa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem 20 kV (V_ph = 11547 V) dengan NGR 40 Ω memiliki I_gf,max ≈ 289 A. Dengan CT 400/5 A dan pickup 51N disetel 0,15 × I_n (60 A primer / 0,75 A sec), nilai M = 289 / 60 = 4,82; kurva SI TMS = 0,15 trip dalam 0,66 s.</p>
  <ul>
    <li>Hitung arus gangguan tanah maksimum bila nilai tahanan NGR diturunkan menjadi 12 Ω pada sistem 20 kV.</li>
    <li>Mengapa pickup 51N pada sistem saluran udara dengan beban tak seimbang jarang disetel di bawah 10% × I_n,CT?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perhitungan dimensi fisik tahanan NGR atau pentanahan gardu (lihat rumpun Pembumian dan Proteksi Petir).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan klasifikasi ANSI Bab 2.B ke perhitungan setting lapangan. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022 (50N/51N/50G/51G/67/67N); IEC 60255-151:2009.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan setting 50G/51G menggunakan CT Core-Balance (CBCT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keunggulan kepekaan tinggi dan ketahanan terhadap arus residual palsu saat memakai pengukuran CBCT langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara pemasangan CBCT: ketiga konduktor fasa melewati satu jendela inti besi, sedangkan selubung logam (screen) kabel wajib dilewatkan balik jika ditanahkan.</li>
    <li>Keunggulan rasio rendah CBCT (misal 50/1 A atau 100/1 A) sehingga mampu membaca gangguan tanah 5–20 A secara akurat.</li>
    <li>Bebas dari masalah ketidakcocokan rasio maupun saturasi asimetris antar tiga CT fasa.</li>
    <li>Aplikasi utama CBCT pada penyulang kabel, motor tegangan menengah, dan sistem ditanahkan tahanan tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Flux total yang melingkari inti CBCT sebanding langsung dengan jumlah vektor sesaat (I_a + I_b + I_c) = 3I₀ tanpa dikurangi ketidakseimbangan karakteristik magnetik tiga CT terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kesalahan paling umum saat memasang CBCT di kabel berpelindung logam adalah membiarkan kawat pentanahan layar melewati jendela hanya sekali sehingga meniadakan bacaan arus gangguan.</p>
  <ul>
    <li>Pastikan kabel layar logam melewati kembali jendela CBCT sebelum menuju titik pentanahan.</li>
    <li>Tetapkan pickup 50G/51G di atas arus bocor kapasitif kabel (I_cap) dengan margin minimal 2–3 kali.</li>
    <li>Pilih waktu tunda singkat (0,10–0,30 s) untuk 50G agar kebal terhadap transien kapasitif penyalaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 6,6 kV dengan kabel 150 m memiliki arus bocor kapasitif normal 0,4 A. Menggunakan CBCT 50/1 A, setting 51G dapat disetel sangat sensitif pada 5 A primer (0,10 A sec) dengan waktu trip 0,30 s.</p>
  <ul>
    <li>Gambarkan jalur kabel pentanahan layar (screen) yang benar dan salah ketika menembus inti CBCT.</li>
    <li>Mengapa CBCT tetap kebal terhadap trip palsu akibat gangguan hubung singkat fasa-ke-fasa arus sangat besar?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi gangguan tanah terbatas 64REF pada belitan transformator (Buku 44).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan 51N versus 51G yang dimulai di Bab 2.B. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022 (50N/51N/50G/51G/67/67N); IEC 60255-151:2009.</p>

  </details>

  <details>
  <summary><h3>C. Dasar kerja Directional Overcurrent (67 dan 67N) pada jaringan dua sumber</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan konsep polarisasi arah sebagai solusi ketika arus gangguan dapat mengalir dari dua sisi menuju satu titik rele.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa OCR non-arah gagal membedakan gangguan maju dari gangguan mundur pada busbar dengan dua penyulang paralel atau sumber DG.</li>
    <li>Koneksi tegangan polarisasi kuadratur (90°) untuk 67 fasa dan tegangan residual 3V₀ (open delta VT) untuk 67N tanah.</li>
    <li>Pengertian Relay Characteristic Angle (RCA / MTA) dan garis batas bidang trip 180°.</li>
    <li>Pencegahan kegagalan arah saat tegangan jatuh mendekati nol pada gangguan tiga fasa tepat di busbar (voltage memory).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria arah maju terpenuhi ketika sudut fasa arus gangguan I_f berada di dalam rentang RCA ± 90° terhadap tegangan polarisasi V_pol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi 67 tidak mengubah persamaan kurva waktu-arus (IEC/IEEE); ia semata berfungsi sebagai gerbang izin (enable gate) agar elemen 51 hanya menghitung waktu untuk gangguan di arah maju.</p>
  <ul>
    <li>Identifikasi lokasi jaringan yang dialiri arus gangguan dua arah.</li>
    <li>Tetapkan sudut RCA sesuai rasio X/R saluran (umumnya +30° hingga +45° pada penyulang distribusi untuk 67; −15° hingga −45° pada sistem NGR untuk 67N).</li>
    <li>Pastikan sumber tegangan VT memakai sambungan polaritas yang benar dan aktifkan fitur memory voltage untuk gangguan dekat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada saluran paralel Gardu A–B, saat gangguan terjadi di saluran 1 dekat bus A, rele 67 di saluran 2 sisi A melihat arus besar mengalir ke arah bus A (mundur). Karena di luar sektor RCA ± 90°, rele saluran 2 menahan trip.</p>
  <ul>
    <li>Mengapa penentuan arah gangguan tanah 67N pada sistem NGR memakai sudut RCA yang berbeda dari sistem solidly grounded?</li>
    <li>Sebutkan bahaya menyambungkan VT dengan urutan fasa terbalik pada rele 67.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Skema teleproteksi directional comparison dan koordinasi jaringan loop kompleks diuraikan pada Buku 42 dan Buku 45.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kode ANSI 67/67N di Bab 2.C ke perancangan praktis. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022 (50N/51N/50G/51G/67/67N); IEC 60255-151:2009.</p>

  </details>

  <details>
  <summary><h3>D. Koordinasi gangguan tanah (51N) terhadap arus residual palsu dan gangguan impedansi tinggi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membahas cara menjaga keseimbangan antara kepekaan menangkap gangguan tanah berimpedansi tinggi dan keamanan dari trip palsu akibat saturasi CT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan penundaan waktu tetap minimum (0,10–0,15 s) atau setting pickup 50N cukup tinggi untuk menolak lonjakan residual palsu saat fasa-fasa berat.</li>
    <li>Pengaruh arus kapasitif pengisian kabel panjang (charging current) saat gangguan satu fasa di penyulang lain (sympathetic tripping).</li>
    <li>Pemanfaatan elemen 67N untuk memblokir sympathetic tripping pada gardu dengan banyak penyulang kabel.</li>
    <li>Batas kemampuan OCR 51N dalam mendeteksi kawat putus jatuh ke tanah kering/aspal (HIF).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus kapasitif gangguan pada penyulang kabel sehat dapat mencapai I_cap = 3 · ω · C_0 · V_ph ketika gangguan tanah terjadi di penyulang tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada gardu dengan banyak kabel bawah tanah panjang, I_cap satu penyulang sehat bisa cukup besar untuk memicu trip palsu 51N non-arah bila pickup disetel terlalu kecil.</p>
  <ul>
    <li>Hitung arus kapasitif tiap penyulang kabel dari data kapasitansi urutan nol C_0.</li>
    <li>Pastikan pickup 51N non-arah jauh di atas I_cap (atau aktifkan arah 67N bila arus gangguan tanah kecil).</li>
    <li>Untuk gangguan tanah impedansi tinggi (pohon/aspal), pahami batas sensitivitas fisiknya agar tidak memberi jaminan palsu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyulang kabel 20 kV sepanjang 15 km dengan I_cap ≈ 18 A tidak aman memakai 51N non-arah pada pickup 15 A; dengan menaikkan pickup ke ≥ 40 A (atau memakai 67N), sympathetic tripping dapat dicegah.</p>
  <ul>
    <li>Jelaskan fenomena sympathetic tripping pada dua penyulang kabel yang terhubung di satu busbar gardu induk.</li>
    <li>Mengapa kawat putus 20 kV yang jatuh di atas tanah kering berbatu sering gagal dideteksi oleh OCR 51N standar?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Deteksi gangguan impedansi tinggi (HIF) berbasis kecerdasan buatan/spektrum harmonisa bukan bagian dari buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek keandalan proteksi tanah sebelum uji fungsi di Bab 19. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022 (50N/51N/50G/51G/67/67N); IEC 60255-151:2009.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi koordinasi elemen fasa (50/51P) dan elemen tanah (50N/51N)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menyusun satu paket setting serasi antara elemen fasa dan tanah tanpa menyebabkan tumpang tindih tak perlu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kurva fasa (berbasis arus beban/gangguan fasa-fasa) dari kurva tanah (berbasis arus 3I₀/NGR).</li>
    <li>Penggunaan keluarga kurva yang selaras di kedua elemen agar mudah diuji dan diaudit.</li>
    <li>Penanganan kondisi ketika gangguan satu fasa-ke-tanah sangat besar (solidly grounded) sehingga memicu 51P dan 51N bersamaan.</li>
    <li>Pencatatan urutan prioritas indikasi LED trip agar tim lapangan cepat menemukan jenis gangguan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gangguan fasa-ke-tanah pada sistem solidly grounded dapat menghasilkan arus fasa lebih besar dari I_f3φ, sehingga elemen 51N/50N dan 51P/50P sama-sama melihat arus gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koordinasi independen antara 51N dan 51P wajib diperiksa ulang agar waktu trip elemen tanah tetap selaras dengan proteksi hilir maupun hulu.</p>
  <ul>
    <li>Susun lembar setting terpisah yang berdampingan untuk 50/51P dan 50/51N (atau 50/51G).</li>
    <li>Bandingkan waktu trip keduanya pada arus gangguan tanah maksimum guna mengetahui elemen mana yang akan trip terlebih dulu.</li>
    <li>Pastikan pencatatan kode event/LED panel membedakan trip fasa dari trip tanah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem solidly grounded dengan I_gf = 3500 A, elemen 51N (pickup 80 A) melihat M = 43,8 sedangkan elemen 51P (pickup 320 A) melihat M = 10,9; keduanya harus diperiksa batas waktu minimum dan margin selektivitasnya.</p>
  <ul>
    <li>Mengapa pemisahan indikasi trip 51P dan 51N sangat membantu tim patroli gangguan saluran udara?</li>
    <li>Pada sistem NGR 40 Ω, apakah elemen 51P akan ikut bekerja saat gangguan fasa-ke-tanah murni?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Detail pencatatan rekaman gangguan dan protokol pengiriman alarm SCADA dibahas pada Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teknis aplikasi dan mengantarkan ke pengujian serta pengesahan kurva pada Bab 19. <strong>Sumber:</strong> ANSI/IEEE Std C37.2-2022 (50N/51N/50G/51G/67/67N); IEC 60255-151:2009.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Prosedur Uji Fungsi, Pengesahan Setting, dan Verifikasi Karakteristik Kurva OCR</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menguraikan verifikasi lapangan yang aman: isolasi rangkaian uji sekunder, uji pickup/drop-off, uji tiga titik kurva inverse, uji elemen 50 dan trip PMT, satu studi kasus terpadu lengkap dari data hingga tabel uji, serta tata kelola arsip dan audit pasca-gangguan.</p>

  <details>
  <summary><h3>A. Persiapan keselamatan dan isolasi rangkaian sebelum uji injeksi sekunder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur keselamatan standar sebelum menghubungkan alat uji injeksi arus sekunder ke terminal rele OCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan aman antara pengujian panel offline (gardu padam) dan pengujian online (penyulang masih berbeban).</li>
    <li>Penggunaan test block atau shorting switch untuk menghubung-singkat CT eksternal sebelum membuka jalur ke rele.</li>
    <li>Pemutusan jalur kontak trip menuju kumparan PMT agar tidak memadamkan beban tak terencana saat pengujian.</li>
    <li>Pengecekan kecocokan versi berkas setting yang akan diuji terhadap lembar setting resmi terbaru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji injeksi sekunder dilakukan dengan menyuntikkan arus uji terkalibrasi langsung ke masukan terminal rele tanpa melalui lilitan primer CT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelalaian paling berbahaya dalam uji injeksi sekunder adalah membiarkan jalur sekunder CT terbuka saat beban berjalan atau lupa mengembalikan link trip setelah uji selesai.</p>
  <ul>
    <li>Konfirmasi izin kerja (permit to work) dan lakukan penandaan (tagging) di panel yang akan diuji.</li>
    <li>Isolasi jalur kontak trip dan pastikan sisi CT dihubung-singkat aman.</li>
    <li>Verifikasi bahwa catu daya DC bantu rele berada pada tegangan nominal kerja sebelum injeksi dimulai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji rele penyulang aktif memakai test plug, steker uji secara otomatis menghubung-singkat sisi CT dan memutus jalur trip sebelum menyambungkan terminal injeksi ke rele.</p>
  <ul>
    <li>Sebutkan tiga langkah wajib pengembalian kondisi normal (normalisasi) setelah seluruh uji injeksi selesai.</li>
    <li>Mengapa pengujian wajib mencatat nomor revisi berkas setting yang aktif di memori rele?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur K3 tegangan tinggi umum dan izin kerja gardu mengikuti aturan instalasi lokal serta standar keselamatan terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kewaspadaan CT dari Bab 13.E ke praktik pengujian lapangan. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>B. Uji nilai pickup (start) dan nilai drop-off (reset) elemen 50 dan 51</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ambang kerja arus mulai serta arus kembali normal agar sesuai batas toleransi spesifikasi IEC 60255-151.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode ramp naik bertahap (current ramp up) untuk menangkap titik pasti arus mulai kerja I_pick,ukur.</li>
    <li>Metode ramp turun bertahap (current ramp down) untuk menangkap arus lepas I_drop,ukur.</li>
    <li>Perhitungan rasio drop-off aktual k_r = I_drop,ukur / I_pick,ukur.</li>
    <li>Pencocokan hasil ukur terhadap batas toleransi pabrikan (lazimnya ±2% sampai ±5%).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase penyimpangan pickup ε_p = (I_pick,ukur − I_pick,set) / I_pick,set × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada elemen seketika (50), gunakan durasi pulsa ramp yang singkat agar komponen pengujian tidak memanas akibat arus injeksi besar.</p>
  <ul>
    <li>Mulai injeksi dari sekitar 80% nilai I_set lalu naikkan perlahan dengan langkah halus hingga indikator Start/Pickup aktif.</li>
    <li>Catat I_pick,ukur, lalu turunkan arus perlahan hingga indikator Start padam dan catat I_drop,ukur.</li>
    <li>Hitung ε_p dan rasio k_r; pastikan keduanya berada di dalam batas toleransi manual rele.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Elemen 51 disetel 4,00 A sekunder: hasil uji memberi I_pick,ukur = 4,04 A (+1,0%) dan I_drop,ukur = 3,86 A (rasio k_r = 95,5%). Nilai ini lulus toleransi ±5%.</p>
  <ul>
    <li>Hitung galat persen dan rasio drop-off jika setting 5,00 A memberi pickup 4,90 A dan drop-off 4,65 A.</li>
    <li>Mengapa saat menguji elemen 51 fasa, pengujian sebaiknya dilakukan pada ketiga fasa (R/S/T) secara bergantian?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pengujian otomatis memakai skrip perangkat lunak pabrikan alat uji tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori rasio drop-off Bab 4.E dengan verifikasi nyata di panel. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>C. Uji waktu operasi kurva inverse pada minimal tiga titik M terverifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kurva aktif di dalam rele benar-benar mengikuti jenis standar (IEC SI/VI/EI/LTI atau IEEE) dan nilai TMS/TD yang diminta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan satu titik uji saja tidak cukup: dua kurva berbeda (misal SI dan EI) dapat berpotongan di satu nilai M.</li>
    <li>Pemilihan tiga titik uji standar: arus rendah (M = 2), menengah (M = 5), dan tinggi (M = 10).</li>
    <li>Perhitungan batas toleransi waktu uji sesuai kelas akurasi IEC 60255-151 (umumnya ±5% atau ±20–40 ms mana yang lebih besar).</li>
    <li>Pencatatan waktu trip untuk kedua saluran keluaran (LED/event log dan kontak trip fisik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat waktu uji ε_t = (t_ukur − t_teori) / t_teori × 100%, dengan t_teori dihitung langsung dari persamaan baku IEC 60255-151 atau IEEE C37.112.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menguji di M = 2, 5, dan 10 langsung menangkap tiga kesalahan klasik sekaligus: salah pilih jenis kurva, salah input skala TD/TMS, dan salah rasio pickup.</p>
  <ul>
    <li>Hitung t_teori untuk M = 2, M = 5, dan M = 10 menggunakan persamaan kurva yang disahkan.</li>
    <li>Suntikkan arus langkah (step injection) masing-masing titik dari nol dan catat waktu hingga kontak trip menutup.</li>
    <li>Bandingkan selisih t_ukur terhadap t_teori; bila meleset di atas toleransi, periksa ulang pengaturan kurva dan firmware.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva IEC SI TMS = 0,30 (pickup 4,0 A sec): suntikan M=2 (8 A) memberi target 3,009 s; M=5 (20 A) target 1,284 s; dan M=10 (40 A) target 0,891 s.</p>
  <ul>
    <li>Hitung ketiga titik waktu target (M = 2, 5, 10) jika setting diubah menjadi IEC VI TMS = 0,40.</li>
    <li>Sebutkan gejala hasil uji yang akan terlihat bila seorang teknisi tidak sengaja memasukkan kurva IEEE VI padahal lembar uji menghitung IEC VI.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup detail kalibrasi internal alat uji injeksi sekunder.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tabel verifikasi Bab 6.B, Bab 7.C, dan Bab 9.F. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>D. Uji waktu elemen 50, pengujian fungsi trip kontak ke PMT, dan simulasi reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi pengujian karakteristik rele dengan pembuktian bahwa perintah trip benar-benar membuka PMT fisik dan rele dapat pulih normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji waktu operasi elemen seketika (50) pada 1,5–2,0 × I_50 untuk memeriksa waktu intrinsik (10–40 ms).</li>
    <li>Uji fungsional trip PMT (trip test) dengan menutup jalur kontak trip setelah beban terisolasi aman.</li>
    <li>Uji mode reset: menyuntikkan arus gangguan lebih pendek dari t_op lalu menurunkan arus di bawah pickup untuk memverifikasi perilaku instan vs inverse.</li>
    <li>Pengecekan nyala LED indikator, target bendera, dan alarm SCADA agar sesuai jenis gangguan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian ujung-ke-ujung (end-to-end functional trip) memastikan kontinuitas rangkaian dari terminal keluaran rele → kabel panel → kumparan trip → kontak mekanis PMT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rele yang lulus sempurna saat uji injeksi sekunder tetap gagal melindungi sistem jika satu baut klem kabel ke kumparan trip kendor atau putus.</p>
  <ul>
    <li>Lakukan uji pulsa arus tinggi untuk elemen 50 dan catat waktu respons kontak.</li>
    <li>Verifikasi bahwa mode reset yang diuji sesuai pengaturan (instan atau inverse/DT).</li>
    <li>Lepas isolasi uji dan lakukan satu kali simulasi trip nyata terhadap PMT kosong untuk memastikan pemutusan mekanik berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji trip akhir memastikan saat rele 51N diberi sinyal simulasi gangguan tanah, PMT terbuka dalam 55 ms, lampu indikator 'Earth Fault' menyala, dan status di layar SCADA berubah menjadi 'OPEN / EF TRIP'.</p>
  <ul>
    <li>Mengapa uji fungsi trip akhir (trip test ke PMT) tidak boleh dilewatkan sesudah uji injeksi sekunder?</li>
    <li>Bagaimana cara sederhana membuktikan di meja uji bahwa mode reset inverse benar-benar aktif?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pemeliharaan mekanik pemutus tenaga (tahanan kontak, waktu serempak) berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rantai perangkat keras Bab 1.B dan logika reset Bab 10. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus terpadu: perhitungan lengkap dan verifikasi lembar setting satu gardu mini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan seluruh konsep dari Bab 1 hingga Bab 19 dalam satu contoh komprehensif penyulang industri dari data mentah hingga tabel uji akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data sistem: tegangan 20 kV, NGR 40 Ω, CT penyulang 400/5 A 5P20 (15 VA), I_L,max = 250 A, CLPU = 450 A (10 s).</li>
    <li>Arus gangguan: I_f3φ,pangkal = 5800 A, I_f3φ,ujung = 1100 A (I_f2φ,ujung = 953 A), titik gangguan hilir (recloser) = 2400 A dengan kurva lambat 0,35 s.</li>
    <li>Penetapan setting fasa 51P, 50P, tanah 51N, dan verifikasi batas termal kabel Al XLPE 150 mm² (k = 94).</li>
    <li>Penyusunan tiga titik verifikasi uji injeksi sekunder lengkap dalam ampere sekunder dan detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terpadu mengunci konsistensi lintas parameter: satu pilihan pickup mengendalikan M, TMS, margin selektivitas, batas termal, ALF CT, dan angka uji komisioning.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh angka diselesaikan langkah demi langkah memakai rumus baku tanpa loncatan aljabar agar dapat ditiru pembaca pada proyek nyata.</p>
  <ul>
    <li>Hitung pickup 51P aman di atas beban puncak dan drop-off: I_s,min = (1,2 × 250)/0,95 = 315,8 A → pilih 320 A (4,0 A sec, 0,80 × I_n).</li>
    <li>Cek sensitivitas ujung K_s = 953 / 320 = 2,98 (sangat aman). Cek CLPU M = 450/320 = 1,41.</li>
    <li>Pilih kurva IEC VI untuk koordinasi recloser dan beban dingin; di titik recloser 2400 A (M = 7,5), t_target = 0,35 + 0,30 = 0,65 s → TMS = 0,65 × 6,5 / 13,5 = 0,313 → bulat ke 0,32 (t = 0,665 s).</li>
    <li>Cek batas termal kabel Al 150 mm² di 5800 A: t_lim = (94 × 150 / 5800)² = 5,91 s. Waktu trip 51P di 5800 A (M = 18,125) = 0,32 × 13,5 / 17,125 = 0,252 s (t_clear ~ 0,32 s, jauh aman!).</li>
    <li>Tetapkan high-set 50P di atas gangguan recloser: 1,25 × 2400 = 3000 A (37,5 A sec), t = 0,06 s. Cek ALF CT: 5800/400 = 14,5 &lt; 20 (linier aman).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel verifikasi uji injeksi 51P (IEC VI, I_s = 4,0 A sec, TMS = 0,32): M = 2 (8,0 A) → 4,320 s; M = 5 (20,0 A) → 1,080 s; M = 10 (40,0 A) → 0,480 s. Elemen 51N (pickup 60 A / 0,75 A sec, IEC SI TMS = 0,15) pada I_gf = 289 A (M = 4,82) → 0,657 s.</p>
  <ul>
    <li>Hitung waktu trip 51P studi kasus di atas saat kondisi CLPU 450 A (M = 1,41) dan buktikan bahwa rele tidak akan trip selama 10 detik.</li>
    <li>Uji ulang batas termal kabel apabila penampang diperkecil menjadi Al XLPE 95 mm².</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus ini tidak mencakup pemodelan grafis jaringan bertingkat menggunakan ETAP/SKM (cakupan Buku 45).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh rangkaian pengetahuan buku dari Bab 1 sampai Bab 19. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

  <details>
  <summary><h3>F. Dokumentasi akhir, arsip digital setting, dan audit pasca-gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tata kelola arsip setting proteksi agar tetap akurat selama puluhan tahun umur operasi gardu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan wajib: berkas PDF lembar perhitungan, berkas asli konfigurasi rele, dan laporan hasil uji bertanda tangan.</li>
    <li>Penggunaan kode revisi dan tanggal berlaku agar tidak ada dua versi setting berbeda di panel dan kantor.</li>
    <li>Pemanfaatan rekaman kejadian (event log / SOE) dan gelombang (COMTRADE) untuk memvalidasi kebenaran kurva saat gangguan nyata terjadi.</li>
    <li>Jadwal audit ulang setting setiap kali ada perubahan kapasitas trafo, penambahan sumber DG, atau perubahan konfigurasi jaringan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus hidup manajemen setting mencakup empat tahap berulang: desain → verifikasi uji → operasi &amp; arsip → tinjauan pasca-gangguan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setting terbaik di atas kertas akan kehilangan nilai apabila perubahan sementara saat manuver tidak pernah dikembalikan atau dicatat kembali.</p>
  <ul>
    <li>Unggah berkas konfigurasi akhir yang telah ditarik ulang dari rele (as-left file) sesudah komisioning.</li>
    <li>Cantumkan nama penyusun, pemeriksa, dan pengesah pada setiap lembar setting final.</li>
    <li>Setelah gangguan nyata di lapangan, bandingkan arus dan waktu trip aktual terhadap kurva teoretis untuk mendeteksi potensi saturasi CT atau kesalahan setting.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat gangguan tanah 280 A terjadi dan rekaman SOE menunjukkan waktu trip 51N sebesar 0,68 s (sesuai prediksi 0,66 s), hal tersebut membuktikan rantai CT, rele, dan koordinasi bekerja sebagaimana dirancang.</p>
  <ul>
    <li>Mengapa arsip file setting sebaiknya ditarik ulang dari rele setelah uji selesai (as-left), bukan hanya mengarsipkan file sebelum uji?</li>
    <li>Sebutkan tiga pemicu perubahan jaringan yang mewajibkan peninjauan ulang setting OCR eksisting.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tata cara pemrosesan sinyal rekaman COMTRADE secara mendalam dan protokol komunikasi IEC 61850 dibahas di Buku 46.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 40. <strong>Sumber:</strong> IEC 60255-151:2009 Clause 5–6 (pengujian dan akurasi); IEC 60255-1:2022.</p>

  </details>

</details>
