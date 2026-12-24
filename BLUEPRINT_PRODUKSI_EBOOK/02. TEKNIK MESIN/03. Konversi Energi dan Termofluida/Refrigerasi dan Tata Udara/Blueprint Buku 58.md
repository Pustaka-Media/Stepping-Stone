<h1>Diagnosis Cerdas: Superheat, Subcooling, dan Kebocoran</h1>

<h2>Daftar Bab Buku 58</h2>

<p><strong>Batas Cakupan:</strong> Troubleshooting sistem refrigerasi: parameter kunci — suction/discharge pressure &amp; temp, superheat, subcooling; chart tekanan–temperatur refrigeran; diagnosis kurang refrigeran, overcharge, compressor inefficiency, restricted line, dirty coil, expansion valve fault; gangguan electrical (capacitor, contactor) tingkat pengantar; leak detection (electronic, UV, nitrogen); vacuum dan charging; peran superheat/subcooling dalam desain dan pemilihan katup ekspansi ada di Buku 52 (Konversi Energi dan Termofluida); penanganan refrigeran aman; studi kasus pengantar. TIDAK membahas pemrograman kontroler dan elektronika kendali secara detail (dasar kontrol tata udara ada di Buku 54 (Konversi Energi dan Termofluida); arsitektur kendali dan mikrokontroler ada di rumpun Sistem Tertanam dan Mikrokontroler di Kontrol Mekatronika dan Robotika), tidak membahas brazing dan pemodelan perpipaan (di luar cakupan seri ini), dan tidak membahas refrigeran alternatif pemilihan (milik Buku 50 (Konversi Energi dan Termofluida)).</p>

<p><strong>Sumber Primer &amp; Otoritatif:</strong></p>
<ul>
<li>Silberstein, E., Obrzut, J., Tomczyk, J., Whitman, B., &amp; Johnson, B. (2021). <em>Refrigeration &amp; Air Conditioning Technology</em> (9th ed.). Boston, MA: Cengage Learning. ISBN 978-0-357-12227-3.</li>
<li>ASHRAE. (2021). <em>2021 ASHRAE Handbook — Fundamentals (SI Edition)</em>. Atlanta, GA: ASHRAE. ISBN 978-1-947192-90-4 (catatan: edisi 2025 telah menggantikan edisi 2021).</li>
<li>Stoecker, W. F., &amp; Jones, J. W. (1982). <em>Refrigeration and Air Conditioning</em> (2nd ed.). New York: McGraw-Hill. ISBN 978-0-07-061619-6.</li>
<li>Stoecker, W. F. (1998). <em>Industrial Refrigeration Handbook</em>. New York: McGraw-Hill. ISBN 978-0-07-061623-3.</li>
<li>McQuiston, F. C., Parker, J. D., &amp; Spitler, J. D. (2005). <em>Heating, Ventilating, and Air Conditioning: Analysis and Design</em> (6th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-471-47015-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Metodologi Diagnosis Sistematis Sistem Refrigerasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka pikir pemecahan masalah berbasis bukti termodinamika sebelum teknisi membuka katup atau menambah refrigeran.</p>
  <details>
  <summary><h3>A. Mengapa menebak tekanan saja sering salah arah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya kebiasaan populer menambah refrigeran semata berdasarkan pembacaan manometer rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara logis mengapa tekanan isap rendah dapat dipicu oleh aliran udara kurang, sumbatan pipa, atau kebocoran.</p>
  <h4>Poin bahasan</h4><p>Tekanan isap rendah sebagai gejala multi-sebab; prinsip korelasi vs kausalitas; urutan pemeriksaan non-invasif sebelum akses sirkuit refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>p_suc = tekanan isap (bar g); p_dis = tekanan buang (bar g); SH = superheat (K); SC = subcooling (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Catat suhu ruang, luar ruang, dan kondisi filter udara. Langkah 2: Ukur p_suc, p_dis, T_suc, T_liq, dan arus listrik sekaligus. Langkah 3: Bandingkan kelima parameter bersama sebelum mengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC split R-410A, tekanan isap 6,5 bar g dapat terjadi baik akibat kurang refrigeran (SH naik 16,0 K, SC turun 1,5 K) maupun koil evaporator kotor (SH turun mendekati 2 K). Latihan: Sebutkan dua kesalahan mahal jika teknisi langsung menambah refrigeran pada kasus koil kotor.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pola pikir diagnostik; tidak merinci perbaikan mekanik unit. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh prosedur diagnosis pada Bab 5 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan refrigeran setiap kali melihat jarum biru turun tanpa mengukur superheat dan aliran udara.</p>
  </details>
  <details>
  <summary><h3>B. Enam langkah diagnosis terstruktur dari keluhan hingga verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan alur kerja standar layanan agar diagnosis konsisten, aman, dan terdokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan urutan wawancara, inspeksi visual, pengukuran termal-listrik, hipotesis, perbaikan, dan uji verifikasi.</p>
  <h4>Poin bahasan</h4><p>Wawancara riwayat gangguan; pemeriksaan aliran udara dan daya listrik; pengukuran parameter refrigeran; isolasi akar masalah; koreksi; pengujian ulang saat stabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline = rekaman kondisi normal terverifikasi; ΔT_air = selisih suhu udara kembali dan suplai (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Verifikasi apakah masalah ada di sisi listrik, aliran udara, atau sirkuit refrigeran. Langkah 2: Uji tepat satu hipotesis penyebab utama dengan data ukur. Langkah 3: Ukur ulang parameter setelah perbaikan selama minimal 15–20 menit stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi memeriksa filter buntu dan blower lambat pada menit ke-2 sebelum memasang manifold gauge, mencegah kerugian pelepasan refrigeran tak perlu. Latihan: Susun urutan 6 langkah pada keluhan ruang pendingin tiba-tiba naik dari 2 °C ke 10 °C.</p>
  <h4>Batas Cakupan</h4><p>Prosedur lapangan umum lintas jenis sistem kompresi uap. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mendasari format studi kasus pada Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan data awal dan langsung mengganti komponen berdasarkan tebakan.</p>
  </details>
  <details>
  <summary><h3>C. Waktu stabilisasi sistem sebelum pembacaan parameter valid</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa lama sistem wajib berjalan agar pembacaan superheat dan subcooling mencerminkan kondisi tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pembacaan transien start-up yang menyesatkan dari kondisi operasi tunak (steady-state).</p>
  <h4>Poin bahasan</h4><p>Durasi stabilisasi unit AC split (10–15 menit) vs chiller/cold room (20–30 menit); perubahan beban termal akibat pintu terbuka; efek siklus defrost.</p>
  <h4>Definisi &amp; notasi</h4><p>Steady-state = kondisi ketika perubahan tekanan &lt;0,1 bar dan suhu &lt;0,5 °C selama 5 menit berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Nyalakan unit pada beban normal dan pastikan seluruh kipas serta pompa beroperasi. Langkah 2: Pantau p_suc, p_dis, dan T_suc setiap 3 menit. Langkah 3: Mulai catat data diagnosis hanya setelah tiga pembacaan berurutan stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Membaca superheat 2 menit setelah kompresor menyala dapat memperlihatkan SH = 20 K semu sebelum evaporator terisi refrigeran cair merata. Latihan: Mengapa pemeriksaan beban dingin di cold storage sebaiknya dilakukan saat pintu tertutup rapat?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada disiplin pengukuran lapangan. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pengukuran akurat pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengatur katup ekspansi berdasarkan angka gauge pada menit pertama setelah sistem dinyalakan.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan buku dan rujukan lintas seri</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara diagnosis lapangan, desain katup ekspansi, kontrol, dan pemilihan refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke buku pendamping yang tepat untuk topik di luar lingkup troubleshooting dasar.</p>
  <h4>Poin bahasan</h4><p>Peran SH/SC dalam desain TXV ada di Buku 52; dasar kontrol tata udara ada di Buku 54; pemilihan refrigeran alternatif ada di Buku 50; brazing dan pemodelan pipa di luar cakupan seri.</p>
  <h4>Definisi &amp; notasi</h4><p>TXV = Thermostatic Expansion Valve; Buku 50/52/54 = rujukan lintas dalam rumpun Konversi Energi dan Termofluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pisahkan gejala operasi (di buku ini) dari perancangan ulang kapasitas katup (Buku 52). Langkah 2: Pisahkan gangguan kontaktor/kapasitor (di buku ini) dari logika kontroler DDC (Buku 54). Langkah 3: Dokumentasikan kebutuhan penggantian desain bila ditemukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diagnosis menemukan katup ekspansi terlalu kecil meski sistem bersih dan muatan tepat, penentuan ulang ukuran orifis dirujuk ke Buku 52. Latihan: Kelompokkan tiga kasus masalah ke buku ini atau buku lintas yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan batas editorial seluruh buku. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjaga fokus tanpa tumpang tindih dengan Buku 50, 52, dan 54.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengelas ulang sistem atau memprogram ulang papan inverter hanya dari panduan diagnostik dasar.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan kerja dasar saat pengukuran bertekanan dan bertegangan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan risiko utama cedera dingin (frostbite), semburan tekanan tinggi, dan sengatan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan APD minimum dan teknik pemasangan selang berrugi rendah (low-loss fitting).</p>
  <h4>Poin bahasan</h4><p>Kacamata pelindung dan sarung tangan tahan dingin; bahaya kontak cairan R-410A bertekanan; isolasi daya listrik saat inspeksi panel; ventilasi area ruang mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-loss fitting = konektor katup penahan semburan refrigeran; PPE/APD = alat pelindung diri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pasang APD mata dan tangan sebelum menyambung selang. Langkah 2: Tutup semua katup manifold dan periksa kondisi seal karet selang. Langkah 3: Lepas selang sisi tekanan tinggi dengan cepat memakai low-loss fitting sambil menghindari arah wajah.</p>
  <h4>Contoh &amp; latihan</h4><p>Cairan R-410A yang menyembur ke udara atmosfer langsung menguap pada −51,6 °C dan dapat menyebabkan radang dingin parah pada kulit dalam hitungan detik. Latihan: Daftar tiga pemeriksaan wajib pada selang manifold sebelum dipakai di tekanan 30 bar.</p>
  <h4>Batas Cakupan</h4><p>Pengantar keselamatan umum; tidak menggantikan sertifikasi K3 refrigeran resmi. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Diperluas khusus untuk penanganan refrigeran pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melepas selang tekanan tinggi tanpa kacamata pelindung atau memegang fitting logam basah dengan tangan telanjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Instrumen Ukur Kunci: Manifold Gauge, Termometer Pipa, dan Clamp Meter</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas akurasi, pemasangan, dan kalibrasi alat ukur utama yang menentukan validitas setiap keputusan diagnostik.</p>
  <details>
  <summary><h3>A. Manifold gauge analog versus digital dan kesalahan pembacaan paralaks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keandalan dan resolusi pengukur tekanan mekanik dengan instrumen digital terintegrasi P–T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tekanan gauge dengan ketelitian memadai serta menghindari salah baca skala antar refrigeran.</p>
  <h4>Poin bahasan</h4><p>Skala tekanan gauge (bar g / psi g) vs tekanan absolut; pengaruh paralaks analog; keunggulan manifold digital (hitung SH/SC real-time, kompensasi ketinggian); risiko selang bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>bar g = tekanan di atas atmosfer; p_abs = p_gauge + 1,013 bar (di permukaan laut).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan jarum analog menunjuk nol tepat pada tekanan atmosfer sebelum dipasang (atau zeroing sensor digital). Langkah 2: Baca jarum tegak lurus pada skala refrigeran yang benar. Langkah 3: Catat satuan gauge atau absolut secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R-410A, perbedaan pembacaan 0,3 bar di sisi isap menggeser suhu jenuh sekitar 1 °C sehingga memengaruhi akurasi SH secara langsung. Latihan: Konversikan pembacaan 8,1 bar g menjadi tekanan absolut dalam kPa pada permukaan laut.</p>
  <h4>Batas Cakupan</h4><p>Membahas penggunaan dasar; tidak mengulas desain transduser piezoresistif internal. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pembacaan chart P–T pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kalibrasi titik nol manifold setelah jatuh sehingga seluruh diagnosis bergeser 1–2 bar.</p>
  </details>
  <details>
  <summary><h3>B. Teknik pemasangan sensor suhu pipa (pipe clamp) bebas bias udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mendapat pembacaan suhu permukaan pipa mendekati suhu refrigeran aktual di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi galat pengukuran suhu pipa isap dan pipa cair yang sering mencapai 2–4 °C.</p>
  <h4>Poin bahasan</h4><p>Pengaruh oksidasi/cat pipa; pasta termal kontak; penempatan jauh dari sumber panas kompresor/angin kipas; isolasi busa sementara di atas probe.</p>
  <h4>Definisi &amp; notasi</h4><p>T_suc = suhu pipa isap (°C); T_liq = suhu pipa cair keluar kondenser (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bersihkan permukaan pipa tembaga lurus sejauh 15–30 cm dari kompresor atau kondenser. Langkah 2: Oleskan sedikit pasta termal, jepit probe tipe-K/RTD erat, dan bungkus isolasi. Langkah 3: Tunggu 2–3 menit sampai suhu stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Probe yang dijepit longgar di dekat hembusan kipas kondenser hangat dapat membaca T_liq 3 °C terlalu tinggi sehingga subcooling terlihat hilang semu. Latihan: Jelaskan perbedaan lokasi ukur T_suc untuk diagnosis sistem total versus penyetelan TXV.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengukuran kontak permukaan lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada perhitungan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membaca suhu pipa dengan termometer inframerah (IR gun) pada pipa tembaga mengkilap yang memiliki emisivitas sangat rendah.</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan clamp meter arus, multimeter, dan ohmmeter untuk diagnosis awal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data kelistrikan (ampere, tegangan, tahanan) dengan kesehatan mekanik kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa deviasi tegangan pasok dan arus kerja kompresor terhadap nilai nameplate (RLA/FLA).</p>
  <h4>Poin bahasan</h4><p>Pengukuran arus beban penuh (RLA) dan arus rotor terkunci (LRA); toleransi tegangan ±10%; ketidakseimbangan tegangan 3-fasa (&lt;2%); pengujian tahanan belitan.</p>
  <h4>Definisi &amp; notasi</h4><p>RLA = Rated Load Amps; LRA = Locked Rotor Amps; V_unbalance = deviasi tegangan maksimum terhadap rata-rata (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur tegangan pada terminal masuk saat kompresor sedang berjalan (bukan hanya standby). Langkah 2: Jepit tepat satu kabel fasa dengan clamp meter untuk membaca arus aktual. Langkah 3: Bandingkan rasio arus aktual/RLA terhadap kondisi tekanan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus kompresor 25% di bawah RLA mengindikasikan beban refrigeran sangat ringan (kurang muatan atau katup kompresor bocor), sedangkan arus &gt;115% RLA sering terkait tekanan buang ekstrem atau koil kotor. Latihan: Hitung persentase ketidakseimbangan bila tegangan 3-fasa terbaca 380 V, 386 V, dan 394 V.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran pengantar; tidak membahas analisis harmonisa daya VFD. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar Bab 12 tentang gangguan kapasitor dan kontaktor.</p>
  <h4>Kesalahan umum</h4><p>Menjepit kabel fasa dan netral secara bersamaan dengan clamp meter sehingga pembacaan selalu nol.</p>
  </details>
  <details>
  <summary><h3>D. Psikrometer, anemometer, dan termometer udara untuk uji sisi udara</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kondisi udara masuk dan keluar koil guna memisahkan masalah perpindahan panas dari masalah refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beda suhu udara kering (ΔT_air) koil evaporator dan pendekatan suhu kondenser.</p>
  <h4>Poin bahasan</h4><p>T_ret dan T_sup evaporator; kisaran ΔT_air normal AC (9–12 K); beda suhu kondenser (Condenser Split / CTD); pemeriksaan kecepatan aliran udara.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_air = T_ret − T_sup (K); CTD = T_sat,cond − T_amb,in (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu udara kembali (return) tepat di depan filter dan suhu suplai (supply) di kisi keluar. Langkah 2: Hitung ΔT_air = T_ret − T_sup. Langkah 3: Bandingkan dengan kisaran 9–12 K untuk AC nyaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC split dengan T_ret = 25,5 °C dan T_sup = 14,5 °C, diperoleh ΔT_air = 11,0 K (normal). Jika ΔT_air hanya 6 K, kemungkinan kurang kapasitas atau airflow terlalu besar. Latihan: Apa kemungkinan penyebab jika ΔT_air naik menjadi 15 K pada koil kotor?</p>
  <h4>Batas Cakupan</h4><p>Analisis udara sensibel praktis; psikrometri rinci berada pada modul tata udara terkait. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada diagnosis dirty coil di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu udara suplai jauh di tengah ruangan yang sudah bercampur udara kamar.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kalibrasi cepat dan pemeliharaan alat ukur layanan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin alat ukur tetap akurat agar tidak menghasilkan kesalahan diagnosis berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji validitas ice-bath 0 °C pada termometer dan uji kebocoran internal manifold sebelum tugas lapangan.</p>
  <h4>Poin bahasan</h4><p>Uji titik es (air + es hancur = 0 °C); pemeriksaan nol gauge; inspeksi karet O-ring dan depressor valve; pencatatan tanggal kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ice-bath test = metode verifikasi suhu acuan 0,0 °C pada tekanan atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Celupkan probe suhu ke campuran es dan air yang diaduk dan pastikan pembacaan 0,0 ± 0,5 °C. Langkah 2: Hubungkan manifold ke tekanan atmosfer dan pastikan nol stabil. Langkah 3: Ganti O-ring yang retak atau mengeras.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang manifold dengan O-ring haus dapat menyebabkan udara luar masuk saat vakum dan membuat pembacaan mikron gagal turun meski pompa vakum bekerja prima. Latihan: Jadwalkan inspeksi rutin bulanan untuk lima instrumen ukur utama teknisi.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perawatan alat lapangan dasar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan data bagi Bab 14 (uji vakum mikron).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu set manifold yang sama untuk pengisian oli, vakum dalam, dan uji tekanan tinggi tanpa pernah membersihkan residu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Membaca Chart Tekanan–Temperatur (P–T) Refrigeran Secara Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan penerjemahan tekanan gauge menjadi suhu jenuh untuk refrigeran murni maupun campuran zeotropik.</p>
  <details>
  <summary><h3>A. Konsep titik jenuh (saturation) dan hubungan satu-ke-satu P–T</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan suhu dapat dibaca langsung dari tekanan dan kapan tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan zona campuran dua fase (berlaku chart P–T) dari zona uap superheat atau cairan subcooled.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan cair-uap di dalam evaporator dan kondenser; kemandirian P–T di area jenuh; tidak berlakunya P–T langsung pada pipa isap/cair fase tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sat = suhu jenuh (°C); p_sat = tekanan jenuh (bar g atau kPa abs).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi apakah refrigeran berada dalam kondisi dua fase (evaporator/kondenser). Langkah 2: Baca tekanan gauge dan konversi ke T_sat menggunakan chart P–T refrigeran yang tepat. Langkah 3: Bandingkan T_sat dengan suhu pipa aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R-410A pada tekanan isap 8,1 bar g (~910 kPa abs), suhu jenuhnya adalah sekitar 4,0 °C. Jika suhu pipa isap terbaca 10,5 °C, uap tersebut sudah lepas dari kurva jenuh (superheated). Latihan: Mengapa suhu gas buang kompresor tidak bisa dibaca dari chart P–T?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan data termodinamika ASHRAE (2021); pemilihan refrigeran dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib perhitungan superheat dan subcooling di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu evaporator otomatis sama dengan suhu udara kamar atau suhu pipa keluar.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan refrigeran tunggal/azeotrop vs campuran zeotropik (glide)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa refrigeran seri 400 memerlukan perhatian khusus pada titik embun (dew) dan titik gelembung (bubble).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kolom yang benar (Dew Point vs Bubble Point) pada chart P–T untuk menghitung SH dan SC.</p>
  <h4>Poin bahasan</h4><p>R-22/R-134a/R-32 (tanpa glide berarti); R-410A (glide sangat kecil ~0,1 K); R-407C/R-404A (glide nyata 1–6 K); aturan pakai Dew untuk SH dan Bubble untuk SC.</p>
  <h4>Definisi &amp; notasi</h4><p>T_dew = suhu titik embun (°C); T_bubble = suhu titik gelembung (°C); Glide = T_dew − T_bubble (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cek jenis refrigeran pada nameplate unit. Langkah 2: Untuk menghitung superheat di evaporator, selalu gunakan T_dew dari tekanan isap. Langkah 3: Untuk menghitung subcooling di kondenser, selalu gunakan T_bubble dari tekanan buang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R-407C yang memiliki glide ~5–6 K, kesalahan memakai T_bubble untuk menghitung superheat dapat membuat pembacaan SH meleset hingga 5 K dan menyebabkan floodback kompresor. Latihan: Sebutkan jenis kurva yang dipakai saat menghitung SC pada unit R-407C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencampuran kimia refrigeran alternatif (lihat Buku 50). Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar dalam perhitungan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang refrigeran zeotropik seri 400 dalam fase uap sehingga komposisi fraksi kimianya berubah (fraksinasi).</p>
  </details>
  <details>
  <summary><h3>C. Konversi satuan tekanan (psi, bar, kPa, inHg, mikron) tanpa keliru</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan bahasa satuan antar alat ukur Amerika, Eropa, dan Jepang di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara cepat dan akurat nilai tekanan lintas satuan untuk pembacaan tabel P–T.</p>
  <h4>Poin bahasan</h4><p>1 bar = 100 kPa = 14,504 psi; 500 mikron = 0,5 Torr = 66,7 Pa; perbedaan tekanan gauge vs absolut; akurasi pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>1 Torr = 1 mmHg = 133,322 Pa = 1.000 mikron (μmHg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Kenali satuan asli alat ukur (psi g atau bar g). Langkah 2: Kalikan faktor konversi eksak sebelum masuk ke chart P–T. Langkah 3: Verifikasi hasil terhadap kisaran fisik masuk akal (mis. R-410A AC di 4 °C ≈ 8,1 bar g / 118 psi g).</p>
  <h4>Contoh &amp; latihan</h4><p>Target vakum 500 mikron setara dengan 66,7 Pa (0,000667 bar abs), sedangkan 250 mikron setara dengan 33,3 Pa — jauh lebih presisi daripada jarum gauge vakum analog inHg. Latihan: Konversikan tekanan 27,3 bar abs menjadi psi abs dan kPa.</p>
  <h4>Batas Cakupan</h4><p>Latihan konversi operasional dasar. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 14 (target vakum mikron) dan Bab 15 (pengisian).</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka −29 inHg pada manifold analog sudah membuktikan vakum 500 mikron tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan aplikasi P–T digital vs chart cetak tahan air</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan, risiko salah baca, dan kompatibilitas basis data refrigeran modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi konsistensi pembacaan aplikasi seluler terhadap tabel referensi resmi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Kelebihan aplikasi (auto-interpolasi dew/bubble, koreksi tekanan atmosfer ketinggian); risiko pemilihan kode refrigeran mirip (R-404A vs R-407A); keandalan chart cetak tanpa baterai.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linier = perkiraan nilai suhu di antara dua baris tekanan tabel P–T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa nama lengkap dan kode warna refrigeran sebelum memilih di aplikasi. Langkah 2: Cek apakah satuan disetel ke gauge (relatif) sesuai ketinggian lokasi. Langkah 3: Lakukan cek silang berkala dengan chart cetak pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan memilih R-410A vs R-32 pada aplikasi manifold digital saat mengukur tekanan 8,1 bar g menghasilkan kesalahan T_sat dan mengacaukan seluruh diagnosis SH/SC. Latihan: Lakukan interpolasi suhu untuk tekanan di tengah dua baris tabel P–T cetak.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan penggunaan alat bantu lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup dasar P–T sebelum masuk ke inti superheat dan subcooling di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan chart P–T R-22 lama untuk mendiagnosis mesin ber-R-32 atau R-410A.</p>
  </details>
  <details>
  <summary><h3>E. Membangun tabel referensi cepat kondisi operasi normal berdasarkan iklim</h3></summary>
  <p><strong>Catatan:</strong> Menyusun patokan suhu evaporasi dan kondensasi normal di lingkungan tropis lembap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kisaran tekanan kerja wajar AC split, chiller, dan cold room tanpa menghafal ratusan angka.</p>
  <h4>Poin bahasan</h4><p>Aturan pendekatan suhu evaporator (10–14 K di bawah suhu ruang AC); aturan pendekatan suhu kondenser (10–15 K di atas suhu udara luar); variasi akibat kelembapan dan tipe koil.</p>
  <h4>Definisi &amp; notasi</h4><p>T_sat,evap ≈ T_ret − (12 s.d. 18 K); T_sat,cond ≈ T_amb + (10 s.d. 15 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu udara luar T_amb (mis. 33 °C). Langkah 2: Tambahkan condenser split tipikal (+12 K) untuk mengestimasi T_sat,cond (~45 °C). Langkah 3: Cari tekanan yang sesuai pada chart P–T sebagai patokan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Di siang hari tropis 33 °C, AC split R-410A normalnya berkondensasi sekitar 45 °C (p_dis_abs ≈ 2.730 kPa / 26,3 bar g) dengan rasio kompresi CR = 2.730 / 910 = 3,00. Latihan: Estimasi suhu kondensasi normal bila T_amb naik menjadi 38 °C di atap gedung.</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis estimasi awal; batas eksak merujuk spesifikasi pabrikan unit. Rujukan: McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur pada Bab 5 hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan buang 27 bar g pada siang terik 35 °C otomatis berarti overcharge padahal suhu ambiennya memang tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menguasai Superheat dan Subcooling sebagai Jantung Diagnosis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan, membedakan lokasi ukur, dan mengajarkan interpretasi tepat nilai superheat dan subcooling.</p>
  <details>
  <summary><h3>A. Definisi termodinamika superheat dan peran perlindungannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penambahan panas sensibel pada uap refrigeran jenuh sebelum memasuki kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung superheat dengan tepat dan menjelaskan mengapa nilainya tidak boleh nol di saluran isap.</p>
  <h4>Poin bahasan</h4><p>Uap jenuh vs uap panas lanjut; perlindungan kompresor dari liquid slugging; pengaruh superheat terlalu tinggi terhadap suhu gas buang kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>SH = T_suc − T_sat,evap (K); SH_total (di kompresor) vs SH_evap (keluar evaporator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca tekanan isap dan konversi ke T_sat,evap (gunakan T_dew bila zeotropik). Langkah 2: Ukur suhu pipa isap aktual T_suc. Langkah 3: Kurangkan SH = T_suc − T_sat,evap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R-410A dengan p_suc = 8,1 bar g (T_sat,evap = 4,0 °C) dan T_suc = 10,5 °C, diperoleh SH = 10,5 − 4,0 = 6,5 K (sehat untuk sistem TXV). Bila p_suc turun hingga T_sat = −2,0 °C dan T_suc naik 14,0 °C, SH melonjak menjadi 16,0 K (tanda kurang muatan). Latihan: Hitung SH bila p_suc memberi T_sat = 2,5 °C dan T_suc = 12,0 °C.</p>
  <h4>Batas Cakupan</h4><p>Aspek desain katup ekspansi dibahas di Buku 52; di sini fokus pada diagnosis lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 5 (undercharge) dan Bab 10 (TXV fault).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan superheat sampai 0 K demi mengejar pendinginan cepat hingga cairan masuk ke silinder kompresor.</p>
  </details>
  <details>
  <summary><h3>B. Definisi subcooling dan indikasi cadangan refrigeran cair kondenser</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pendinginan sensibel cairan refrigeran di bawah suhu kondensasi jenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung subcooling dan menggunakannya untuk mendeteksi kekurangan maupun kelebihan muatan pada sistem TXV.</p>
  <h4>Poin bahasan</h4><p>Cairan jenuh vs cairan dingin lanjut; pencegahan flash gas di pipa cair menuju katup ekspansi; kenaikan efek refrigerasi per kg massa; kisaran normal 4–8 K.</p>
  <h4>Definisi &amp; notasi</h4><p>SC = T_sat,cond − T_liq (K); T_sat,cond memakai T_bubble untuk refrigeran zeotropik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca tekanan buang dan konversi ke T_sat,cond (T_bubble). Langkah 2: Ukur suhu pipa cair keluar kondenser T_liq dengan probe berisolasi. Langkah 3: Hitung SC = T_sat,cond − T_liq.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan T_sat,cond = 45,0 °C dan T_liq = 38,0 °C, diperoleh SC = 7,0 K (normal). Pada overcharge, T_sat naik ke 52,0 °C sementara T_liq hanya 40,0 °C sehingga SC melonjak ke 12,0 K. Latihan: Tafsirkan jika T_sat = 41,0 °C dan T_liq = 39,5 °C (SC = 1,5 K).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembacaan diagnostik di pipa cair keluar kondenser. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Dipakai utama untuk mendiagnosis TXV pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai subcooling tinggi pada sistem pipa kapiler tanpa mengecek apakah beban ruang dan suhu ambien normal.</p>
  </details>
  <details>
  <summary><h3>C. Aturan emas pemilihan metode: sistem TXV pakai SC, sistem kapiler pakai SH</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku respons kedua perangkat ekspansi terhadap perubahan muatan refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih parameter utama yang valid (SH atau SC) sebelum menyesuaikan muatan refrigeran.</p>
  <h4>Poin bahasan</h4><p>Fixed orifice / pipa kapiler (tidak mengatur SH aktif → gunakan metode Charging Superheat); TXV / EEV (mengatur SH konstan → gunakan metode Subcooling); risiko mengandalkan parameter yang salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed orifice = pembatas tetap (kapiler/piston); TXV = katup ekspansi termostatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa jenis perangkat ekspansi yang terpasang pada unit. Langkah 2: Jika fixed orifice/kapiler, periksa dan isi berdasarkan target SH terkoreksi suhu bola basah/kering. Langkah 3: Jika TXV, isi berdasarkan target SC pabrikan sambil memastikan SH berada di rentang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem TXV yang kurang refrigeran ringan, katup masih membuka lebar mencoba mempertahankan SH tetap ~6 K, sehingga gejala paling jujur justru terlihat dari SC yang jatuh ke 1,5 K! Latihan: Mengapa melihat SH saja bisa menipu teknisi saat mendiagnosis kekurangan muatan ringan pada unit TXV?</p>
  <h4>Batas Cakupan</h4><p>Aturan umum diagnosis; rancangan teknis katup merujuk Buku 52. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 ke Bab 5 (undercharge), Bab 6 (overcharge), dan Bab 15 (charging).</p>
  <h4>Kesalahan umum</h4><p>Mengisi sistem kapiler hanya berdasarkan SC atau mengisi sistem TXV hanya berdasarkan tekanan isap.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan superheat evaporator versus total suction superheat kompresor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tambahan panas yang terserap sepanjang jalur pipa isap terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kerusakan isolasi pipa isap dari lonjakan perbedaan SH_total dan SH_evap.</p>
  <h4>Poin bahasan</h4><p>Titik ukur A (keluar evaporator / bulb TXV) vs titik ukur B (15 cm sebelum servis valve kompresor); panas buangan lingkungan ke pipa isap; target pick-up SH pipa isap &lt;3–4 K.</p>
  <h4>Definisi &amp; notasi</h4><p>SH_line = SH_total − SH_evap (panas lanjut tambahan akibat perolehan kalor pipa isap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu pipa dekat bulb TXV untuk mendapat SH_evap. Langkah 2: Ukur suhu pipa di dekat kompresor untuk mendapat SH_total. Langkah 3: Bila SH_line &gt; 5 K, periksa ketebalan dan kebocoran isolasi pipa isap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang mesin bersuhu 40 °C, pipa isap tanpa isolasi dapat menambah SH_line sebesar 8 K sehingga gas masuk kompresor terlalu panas meski TXV sudah disetel benar. Latihan: Apa dampak jangka panjang SH_total yang terlalu tinggi (&gt;20 K) terhadap oli kompresor?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi diagnostik suhu jalur isap. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah diagnosis antara undercharge dan kerusakan isolasi pipa.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang TXV lebih terbuka hanya untuk menekan suhu kompresor yang sebenarnya panas karena isolasi pipa robek.</p>
  </details>
  <details>
  <summary><h3>E. Matriks kombinasi empat kuadran SH dan SC untuk diagnosis cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta sintesis visual-logis yang mengaitkan pasangan tren SH/SC dengan penyebab paling mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis cepat enam kategori gangguan utama dari tren naik/turun SH dan SC.</p>
  <h4>Poin bahasan</h4><p>SH tinggi + SC rendah = kurang refrigeran; SH rendah + SC tinggi = overcharge; SH tinggi + SC tinggi = sumbatan pipa cair (restricted line); SH rendah + SC rendah = TXV macet terbuka atau koil kotor.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks tren = kombinasi deviasi (↑ / Normal / ↓) terhadap nilai acuan unit sehat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tentukan status SH (rendah &lt;4 K, normal 5–8 K, tinggi &gt;11 K). Langkah 2: Tentukan status SC (rendah &lt;3 K, normal 4–8 K, tinggi &gt;10 K). Langkah 3: Cocokkan pasangan ke hipotesis gangguan lalu konfirmasi dengan ΔT_air dan arus listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pembacaan menunjukkan SH = 16,0 K (tinggi) dan SC = 1,5 K (rendah) disertai arus kompresor rendah, hipotesis terkuat adalah kurang refrigeran. Bila SH = 16,0 K dan SC = 12,0 K, curigai sumbatan filter-drier (Bab 8). Latihan: Tentukan hipotesis awal bila SH = 2 K dan SC = 11 K.</p>
  <h4>Batas Cakupan</h4><p>Panduan penyaringan awal; tidak menggantikan verifikasi individual di Bab 5–11. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan langsung bagi Bab 5 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matriks kuadran berlaku kaku tanpa memeriksa aliran udara evaporator dan kondenser terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>F. Koreksi tekanan ketinggian dan pengaruhnya pada SH/SC</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pembacaan tekanan gauge terhadap lokasi dataran tinggi agar suhu jenuh tidak meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi tekanan atmosfer untuk lokasi ketinggian di atas 500 m dpl.</p>
  <h4>Poin bahasan</h4><p>Penurunan tekanan atmosfer (~0,11 bar per 1.000 m); perbedaan p_abs lokal vs permukaan laut; penyesuaian titik nol manifold digital.</p>
  <h4>Definisi &amp; notasi</h4><p>p_atm = tekanan atmosfer lokal (bar); elevasi h (m dpl).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ketahui ketinggian lokasi h dan perkirakan p_atm lokal. Langkah 2: Hitung p_abs = p_gauge + p_atm lokal sebelum membaca tabel P–T absolut. Langkah 3: Lakukan zeroing gauge digital di lokasi sebelum penyambungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Di kota pegunungan 1.000 m dpl (p_atm ≈ 0,90 bar), memakai tabel gauge permukaan laut menimbulkan galat ~0,11 bar pada sisi tekanan rendah. Latihan: Mengapa gauge analog dengan sekrup zeroing tetap perlu dicek saat berpindah dari pantai ke puncak bukit?</p>
  <h4>Batas Cakupan</h4><p>Koreksi lingkungan pengukuran lapangan. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketepatan pembacaan Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka konstan 1,013 bar untuk perhitungan P–T absolut di dataran tinggi di atas 1.500 m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Diagnosis Kurang Refrigeran (Undercharge) dan Kelaparan Evaporator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan jejak parameter lengkap akibat hilangnya sebagian muatan refrigeran serta pembedaannya dari gangguan lain.</p>
  <details>
  <summary><h3>A. Jejak tekanan, SH, SC, dan arus listrik pada sistem kurang refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perubahan serempak seluruh parameter kunci ketika muatan berkurang 15%–40%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala undercharge murni dari sumbatan katup ekspansi atau evaporator kotor.</p>
  <h4>Poin bahasan</h4><p>p_suc turun; p_dis turun ringan; SH naik tinggi (mis. 16,0 K); SC turun rendah (mis. 1,5 K); ΔT_air turun; arus kompresor di bawah RLA.</p>
  <h4>Definisi &amp; notasi</h4><p>Starved evaporator = kondisi evaporator kekurangan cairan sehingga luas penukar kalor tidak terpakai penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa T_sat,evap (biasanya turun di bawah titik beku bila parah). Langkah 2: Verifikasi SH naik tinggi dan SC jatuh mendekati 0–2 K. Langkah 3: Cek apakah ada bunga es lokal di bagian awal pipa masuk evaporator.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit R-410A yang kehilangan 25% muatan dapat menunjukkan p_suc turun hingga T_sat = −2,0 °C, T_suc = 14,0 °C (SH = 16,0 K), T_sat,cond = 41,0 °C, T_liq = 39,5 °C (SC = 1,5 K), dan arus 80% RLA. Latihan: Jelaskan mengapa bagian tengah dan akhir evaporator menjadi hangat saat evaporator kelaparan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala operasi; pencarian titik bocor ada di Bab 13. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 13 (deteksi kebocoran) dan Bab 15 (pengisian ulang).</p>
  <h4>Kesalahan umum</h4><p>Menambah refrigeran begitu saja tanpa mencari dan memperbaiki kebocoran penyebab kurang muatan.</p>
  </details>
  <details>
  <summary><h3>B. Risiko bunga es (frosting) dan panas berlebih kompresor akibat undercharge</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak berantai apabila unit terus dipaksa beroperasi dalam kondisi kurang refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai potensi kerusakan kompresor hermetik berpendingin gas isap (suction-cooled).</p>
  <h4>Poin bahasan</h4><p>Pembekuan permukaan pipa kapiler/awal evaporator; penurunan densitas gas isap pendingin lilitan motor; suhu gas buang (discharge temp) melampaui 110–120 °C; degradasi oli.</p>
  <h4>Definisi &amp; notasi</h4><p>T_dis = suhu pipa buang tepat keluar kompresor (°C); Suction-gas cooling = pendinginan motor kompresor oleh uap isap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur T_dis sekitar 15 cm dari port keluar kompresor. Langkah 2: Periksa apakah T_dis mendekati batas aman oli/kompresor (lazim &lt;115 °C). Langkah 3: Hentikan unit bila terjadi overheating atau pembekuan parah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor hermetik, uap refrigeran dingin dari evaporator berfungsi mendinginkan kumparan motor. Saat SH naik di atas 20 K akibat kurang muatan, motor kehilangan pendinginan hingga memicu trip internal overload. Latihan: Mengapa suhu pipa buang tinggi merupakan indikator dini kerusakan oli?</p>
  <h4>Batas Cakupan</h4><p>Analisis keandalan termal pengantar. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 ke diagnosis efisiensi kompresor Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menutup alarm overload atau memaksa unit menyala semalaman untuk mendinginkan ruangan.</p>
  </details>
  <details>
  <summary><h3>C. Gejala gelembung kaca pengamat (sight glass) dan batas keandalannya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kapan sight glass berguna dan kapan justru menyesatkan teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari overcharge akibat menafsirkan gelembung flash gas saat beban transien sebagai kurang refrigeran.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sight glass di pipa cair sebelum TXV; munculnya gelembung akibat kurang muatan vs rugi tekanan pipa (pressure drop) vs start-up transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Flash gas = sebagian cairan refrigeran menguap dini sebelum mencapai katup ekspansi akibat penurunan tekanan atau pemanasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tunggu kondisi tunak 15 menit pada beban normal sebelum melihat sight glass. Langkah 2: Jika tampak gelembung, periksa pula SC dan Δp melewati filter-drier. Langkah 3: Jangan mengisi hanya sampai gelembung hilang bila SC sudah melampaui target.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter-drier yang tersumbat sebagian menyebabkan penurunan tekanan sehingga gelembung muncul di sight glass hilir meskipun kondenser sebenarnya sudah penuh dan subcooling hulu tinggi. Latihan: Sebutkan dua kondisi saat sight glass bergelembung bukan berarti kurang refrigeran.</p>
  <h4>Batas Cakupan</h4><p>Praktik lapangan untuk sistem komersial ber-sight glass. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan restricted line pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran terus-menerus hingga kaca bening meski unit menggunakan refrigeran zeotropik saat suhu ambien rendah.</p>
  </details>
  <details>
  <summary><h3>D. Pola kebocoran lambat vs kebocoran besar dan riwayat pengisian ulang</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan catatan servis sebelumnya untuk mendeteksi laju kebocoran tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan unit memerlukan uji tekan nitrogen menyeluruh daripada sekadar top-up.</p>
  <h4>Poin bahasan</h4><p>Unit yang memerlukan isi ulang tiap 6 bulan; perbedaan antara hilangnya muatan 5% per tahun vs 50% dalam seminggu; kewajiban hukum/lingkungan memperbaiki bocor sebelum isi ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Top-up = penambahan refrigeran tanpa memperbaiki sumber bocor (praktik tidak direkomendasikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa buku riwayat pemeliharaan untuk tanggal dan massa pengisian terakhir. Langkah 2: Jika ada penurunan muatan berulang, jadwalkan evakuasi dan uji tekan nitrogen. Langkah 3: Catat jenis dan jumlah refrigeran setelah kebocoran diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah unit split 1,5 kg membutuhkan penambahan 300 g setiap 6 bulan, tingkat kebocorannya mencapai 40% per tahun — jauh melampaui batas toleransi praktik baik dan berisiko gagal kompresor. Latihan: Buat argumen teknis bagi pemilik gedung mengapa perbaikan bocor lebih murah daripada top-up tahunan.</p>
  <h4>Batas Cakupan</h4><p>Mengedepankan etika rekayasa dan praktik servis bertanggung jawab. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju prosedur uji kebocoran di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melakukan top-up berulang kali selama bertahun-tahun hingga oli kompresor terbuang bersama kebocoran.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur pemulihan benar saat kurang refrigeran terkonfirmasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum langkah kerja tuntas dari isolasi gangguan sampai verifikasi performa kembali normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan benar sebelum mengembalikan muatan penuh ke sistem.</p>
  <h4>Poin bahasan</h4><p>Recovery sisa refrigeran; pencarian dan perbaikan kebocoran; uji tekan nitrogen; vakum dalam hingga ≤500 mikron; pengisian berdasarkan timbangan digital; cek ulang SH/SC.</p>
  <h4>Definisi &amp; notasi</h4><p>Recovery = penarikan refrigeran ke tabung khusus tanpa dilepas ke atmosfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tarik sisa refrigeran menggunakan mesin recovery. Langkah 2: Cari serta perbaiki bocor dan verifikasi dengan uji tekan serta vakum. Langkah 3: Isi sesuai berat nameplate lalu verifikasi SH, SC, dan ΔT_air.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi dengan timbangan pada sistem yang sudah diketahui kebocorannya diperbaiki mengembalikan efisiensi nominal dengan galat &lt;2% dibanding menebak dari jarum gauge. Latihan: Urutkan lima langkah pemulihan setelah kurang muatan terkonfirmasi.</p>
  <h4>Batas Cakupan</h4><p>Prosedur standar servis; detail pengelasan/brazing di luar cakupan seri ini. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mengacu ke Bab 13, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menambah refrigeran tanpa menguji vakum setelah terjadi kebocoran besar di sisi isap bertekanan rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Diagnosis Kelebihan Refrigeran (Overcharge) dan Gas Tak Terkondensasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bahaya penumpukan cairan di kondenser serta kemiripan gejalanya dengan udara/NCG di dalam sistem.</p>
  <details>
  <summary><h3>A. Jejak tekanan buang tinggi, SC tinggi, dan SH rendah pada overcharge</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme berkurangnya luas permukaan kondensasi efektif akibat banjir cairan refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala overcharge pada sistem kapiler maupun TXV.</p>
  <h4>Poin bahasan</h4><p>p_dis naik drastis; SC melonjak tinggi (mis. 12,0 K); p_suc naik ringan; SH turun (khususnya kapiler); arus listrik kompresor di atas RLA.</p>
  <h4>Definisi &amp; notasi</h4><p>Flooded condenser = sebagian besar tabung kondenser terisi cairan sehingga luas transfer laten menyusut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan koil kondenser bersih dan kipas luar berputar normal. Langkah 2: Cek p_dis, SC (&gt;10 K), dan arus kompresor (&gt;RLA). Langkah 3: Verifikasi pada sistem kapiler apakah SH jatuh terlalu rendah (&lt;3 K).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika unit R-410A terisi berlebih, suhu jenuh kondenser naik dari 45,0 °C ke 52,0 °C sementara suhu pipa cair 40,0 °C menghasilkan SC = 12,0 K disertai naiknya arus kompresor dan penurunan COP. Latihan: Mengapa overcharge parah memicu trip sakelar tekanan tinggi (HPS)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis lapangan; bukan prosedur pump-down penyimpanan khusus. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan koil kotor pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira naiknya tekanan buang dan SC pasti karena kipas lemah tanpa menimbang histori pengisian terakhir.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya liquid slugging dan pencucian oli pada kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kerusakan mekanik katup dan bantalan akibat cairan refrigeran tak teruapkan kembali ke kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa overcharge berisiko mematahkan katup reed atau merusak gulungan scroll.</p>
  <h4>Poin bahasan</h4><p>Fluida cair tidak dapat dimampatkan (incompressible); benturan hidrolik pada langkah kompresi; pengenceran dan pencucian oli (oil dilution/foaming); bunyi ketukan logam saat start-up.</p>
  <h4>Definisi &amp; notasi</h4><p>Liquid slugging = masuknya cairan refrigeran dalam jumlah besar ke ruang kompresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pantau suhu pipa isap dan bunyi akustik kompresor saat operasi beban rendah. Langkah 2: Periksa apakah SH jatuh di bawah 2–3 K atau muncul kondensasi es pada bodi kompresor. Langkah 3: Segera kurangi muatan berlebih dengan recovery ke tabung.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari uap, cairan refrigeran melarutkan oli pelumas di karter kompresor dan menimbulkan lonjakan tekanan sesaat yang dapat memecahkan pelat katup hanya dalam hitungan detik. Latihan: Sebutkan dua tanda visual pada kompresor yang mengindikasikan liquid floodback.</p>
  <h4>Batas Cakupan</h4><p>Analisis mekanisme kegagalan dasar. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan kerusakan mekanik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melepaskan kelebihan refrigeran langsung ke udara bebas (venting) alih-alih menariknya ke tabung recovery.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan overcharge versus udara/NCG yang terjebak di kondenser</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan uji kesetimbangan suhu-tekanan saat unit mati untuk mendeteksi udara tanpa salah buang muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi keberadaan gas tak terkondensasi (NCG) seperti udara atau nitrogen sisa uji tekan.</p>
  <h4>Poin bahasan</h4><p>Gejala NCG mirip overcharge (p_dis tinggi, arus tinggi); penyebab NCG (vakum kurang dalam, selang manifold tak di-purge); uji standing pressure terhadap suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>NCG = Non-Condensable Gas (udara, N₂, O₂); Standing pressure = tekanan sistem saat kompresor mati cukup lama hingga suhu merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Matikan sistem dan tunggu hingga suhu pipa seluruhnya sama dengan suhu lingkungan (~1–2 jam). Langkah 2: Baca tekanan gauge dan bandingkan terhadap tekanan jenuh chart P–T pada suhu lingkungan tersebut. Langkah 3: Bila tekanan lebih tinggi dari chart &gt;0,5–1 bar, curigai adanya NCG.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu ruang mesin stabil 30 °C dan tekanan R-410A saat unit mati terbaca jauh di atas tekanan jenuh 30 °C (~17,9 bar g), gas nitrogen atau udara terperangkap di sirkuit. Latihan: Apa konsekuensi jika teknisi lupa mem-purge selang kuning sebelum pengisian?</p>
  <h4>Batas Cakupan</h4><p>Metode uji lapangan klasik; tidak menggantikan analisis kromatografi gas. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke disiplin vakum pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi refrigeran terus-menerus pada sistem ber-NCG padahal masalah utamanya adalah udara terperangkap.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kesalahan pengisian akibat suhu ambien ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana teknisi tanpa timbangan sering melakukan overcharge saat mengisi di hari dingin atau hujan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko salah diagnosa tekanan ketika cuaca berubah dari malam ke siang terik.</p>
  <h4>Poin bahasan</h4><p>Pengisian berdasarkan tekanan di suhu ambien 22 °C; lonjakan tekanan buang ekstrem saat cuaca mencapai 36 °C; aturan timbangan digital wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambient swing = perubahan suhu udara luar yang menggeser seluruh kurva tekanan kondenser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bandingkan suhu ambien saat pengisian terakhir dengan suhu hari kejadian trip. Langkah 2: Jika memungkinkan, isi ulang berdasarkan berat nameplate menggunakan timbangan. Langkah 3: Jika top-up terpaksa pada sistem TXV, pantau SC tetap pada rentang pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengisian R-410A yang terlihat 'pas' pada pagi hari sejuk dapat menyebabkan tekanan buang naik hingga trip HPS saat siang terik pukul 13.00. Latihan: Sebutkan mengapa metode timbangan tidak terpengaruh oleh suhu cuaca saat pengisian.</p>
  <h4>Batas Cakupan</h4><p>Praktik lapangan harian lintas musim. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada SOP pengisian di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menutup separuh aliran udara kondenser dengan kardus secara permanen sebagai 'solusi' pada unit overcharge.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur aman pengurangan muatan berlebih dan verifikasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langkah recovery bertahap hingga SH, SC, dan arus kembali ke zona sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kelebihan muatan dalam porsi kecil terukur tanpa membuat sistem berubah menjadi kurang muatan.</p>
  <h4>Poin bahasan</h4><p>Gunakan mesin recovery + tabung bersih; tarik bertahap 50–100 g sambil memantau SC/SH dan arus; hindari melepaskan uap ke atmosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Incremental recovery = penarikan refrigeran bertahap dengan pengukuran ulang stabil di tiap langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pasang selang ke mesin recovery dan tabung kosong di atas timbangan. Langkah 2: Tarik 50–100 g refrigeran (tergantung kapasitas unit). Langkah 3: Tunggu sistem stabil 10 menit dan evaluasi ulang p_dis, SC, SH, dan arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memantau timbangan recovery sambil melihat turunnya SC dari 12,0 K ke 7,0 K, teknisi menghentikan penarikan tepat saat efisiensi optimum tercapai tanpa perlu menguras seluruh muatan. Latihan: Mengapa penarikan uap/cair bertahap lebih aman daripada mengosongkan sekaligus untuk sistem besar?</p>
  <h4>Batas Cakupan</h4><p>Prosedur praktis layanan lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan penyimpangan muatan sebelum masuk ke kesehatan mekanik kompresor di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur beberapa jenis refrigeran berbeda ke dalam satu tabung recovery yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Diagnosis Ketidakefisienan Kompresor dan Rasio Kompresi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tanda-tanda kebocoran internal katup atau keausan gulungan scroll ketika sistem tidak mampu mempertahankan beda tekanan.</p>
  <details>
  <summary><h3>A. Perhitungan rasio kompresi (CR) sebagai indikator kesehatan mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan absolut antara tekanan buang dan tekanan isap terhadap efisiensi volumetrik kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kompresi (CR) dalam satuan tekanan absolut dan menilai apakah masih dalam batas wajar.</p>
  <h4>Poin bahasan</h4><p>Wajib menggunakan tekanan absolut (bar abs / kPa abs); kenaikan CR akibat koil kotor atau kurang muatan; penurunan efisiensi volumetrik saat CR tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>CR = p_dis,abs / p_suc,abs (tanpa dimensi; tidak boleh memakai gauge!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ubah p_suc dan p_dis ke satuan absolut dengan menambahkan 101,3 kPa (1,013 bar). Langkah 2: Bagi CR = p_dis,abs / p_suc,abs. Langkah 3: Bandingkan terhadap rentang wajar AC (2,5–3,8) atau refrigerasi suhu rendah (5–8).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC R-410A sehat dengan p_suc_abs = 910 kPa dan p_dis_abs = 2.730 kPa, CR = 3,00. Bila kondenser kotor menaikkan p_dis_abs ke 3.380 kPa, CR melonjak ke 3,71 sehingga kerja kompresor dan suhu buang meningkat tajam. Latihan: Hitung kesalahan nilai CR jika seseorang lupa menambahkan 101,3 kPa pada kasus normal.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada analisis operasional; tidak merinci perhitungan termodinamika ruang mati silinder. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama data arus untuk membedakan masalah kompresor dan beban.</p>
  <h4>Kesalahan umum</h4><p>Menghitung CR menggunakan angka tekanan gauge langsung sehingga nilai rasio tampak membesar tidak masuk akal.</p>
  </details>
  <details>
  <summary><h3>B. Jejak katup kompresor bocor / lemah pompa (inefficient compressor)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala kompresor menyala dan berputar normal tetapi gagal menciptakan beda tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kompresor lemah pompa dari sistem yang kurang refrigeran atau TXV macet terbuka.</p>
  <h4>Poin bahasan</h4><p>p_suc lebih tinggi dari normal; p_dis lebih rendah dari normal; arus listrik rendah di bawah RLA; ΔT_air sangat kecil; SH dan SC tidak menunjukkan kelaparan/overcharge khas.</p>
  <h4>Definisi &amp; notasi</h4><p>Inefficient pumping = penurunan kapasitas kompresor memindahkan massa refrigeran per putaran akibat kebocoran internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur p_suc, p_dis, dan arus listrik saat unit berjalan stabil. Langkah 2: Amati apakah tekanan isap tinggi bersamaan dengan tekanan buang rendah dan arus rendah. Langkah 3: Lakukan uji waktu penyetaraan tekanan saat unit dimatikan (equalization test).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor piston dengan pelat katup patah memungkinkan gas buang panas merembes kembali ke sisi isap; akibatnya p_suc tetap tinggi, p_dis gagal naik, dan arus motor turun karena kerja bersih kecil. Latihan: Mengapa ΔT_air evaporator hampir nol pada kompresor yang benar-benar kehilangan kompresi?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis mekanik luar; pembongkaran internal kompresor hermetik berada di luar cakupan lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dan Bab 6 sebagai alternatif penjelasan rendahnya kapasitas dingin.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran pada kompresor lemah pompa karena melihat tekanan buang rendah.</p>
  </details>
  <details>
  <summary><h3>C. Uji penyetaraan tekanan cepat dan uji pompa turun (pump-down test)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi integritas katup isap dan katup buang kompresor secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji penahanan vakum/tekanan internal untuk memastikan kebocoran katup sebelum penggantian kompresor.</p>
  <h4>Poin bahasan</h4><p>Equalization test saat kompresor mati; uji cepat pump-down dengan menutup service valve (khusus kompresor ber-valve dan berkeahlian); pengukuran kecepatan naiknya p_suc.</p>
  <h4>Definisi &amp; notasi</h4><p>Equalization rate = kecepatan bertemunya p_dis dan p_suc setelah daya diputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan sistem menggunakan katup servis dan aman untuk uji. Langkah 2: Catat beda tekanan sebelum mematikan kompresor lalu ukur selang waktu penyetaraannya. Langkah 3: Bandingkan gejala dengan batas pabrikan (penyetaraan dalam hitungan detik pada sistem TXV tanpa bleed-port menandakan bocor internal).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor scroll yang aus berat atau katup buang patah, begitu listrik dimatikan p_dis dan p_suc menyatu hampir seketika meski TXV dalam kondisi menutup rapat. Latihan: Sebutkan jenis sistem (mis. kapiler) di mana penyetaraan tekanan cepat adalah hal yang normal.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk verifikasi diagnostik aman; hindari membuat vakum ekstrem dengan kompresor sendiri. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan mahal mengganti kompresor yang ternyata masih baik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kompresor yang sedang diuji untuk memvakum pipa udara luar (menyedot kelembapan ke oli).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh suhu gas buang (discharge temp) dan risiko pelapisan oli terbakar</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi beban termal berlebih yang mempercepat keausan dan kerusakan kimia di dalam kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur T_dis dan mengidentifikasi faktor eksternal yang mendorong suhu buang melampaui 115 °C.</p>
  <h4>Poin bahasan</h4><p>Penyebab T_dis tinggi: CR terlalu tinggi, SH isap tinggi, koil kondenser kotor, udara/NCG; pembentukan asam dan lumpur (sludge) akibat suhu tinggi; warna oli menghitam.</p>
  <h4>Definisi &amp; notasi</h4><p>Oil breakdown = dekomposisi termal oli pelumas dan refrigeran menjadi asam serta kerak karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu pipa tembaga 15 cm dari port buang kompresor. Langkah 2: Jika T_dis &gt; 110–115 °C, segera selidiki penyebab (SH tinggi, CR tinggi, atau koil kotor). Langkah 3: Lakukan uji keasaman oli bila kompresor baru mengalami overheating lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor dengan rasio kompresi 3,71 akibat koil kotor dan SH isap 18 K dapat menaikkan T_dis hingga di atas 125 °C, menghanguskan lapisan isolator lilitan motor dan memicu burnout dini. Latihan: Urutkan tiga pemeriksaan pertama jika T_dis terukur 120 °C.</p>
  <h4>Batas Cakupan</h4><p>Batas suhu aktual bergantung jenis kompresor dan oli (POE/mineral). Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 (undercharge) dan Bab 9 (dirty coil) ke umur pakai kompresor.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bodi kompresor yang sangat panas sampai air mendesis adalah kondisi normal pada semua AC.</p>
  </details>
  <details>
  <summary><h3>E. Diagnosis awal gangguan oli dan bunyi abnormal pada kompresor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali indikasi kekurangan pelumasan, busa oli, dan beban mekanik tidak normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan gejala kebisingan dudukan karet dari kerusakan bantalan atau slugging internal.</p>
  <h4>Poin bahasan</h4><p>Bunyi getaran rangka vs ketukan internal logam; penurunan level oil sight glass pada kompresor semi-hermetik; perubahan warna oli (jernih vs cokelat/hitam).</p>
  <h4>Definisi &amp; notasi</h4><p>Oil foaming = pendidihan refrigeran terlarut dalam oli saat tekanan turun cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi visual baut dan karet peredam getar (rubber mount) kompresor. Langkah 2: Dengarkan karakter bunyi saat start-up versus operasi tunak. Langkah 3: Periksa level dan kejernihan oli bila tersedia sight glass.</p>
  <h4>Contoh &amp; latihan</h4><p>Suara ketukan keras tepat 2–3 detik setelah kompresor hidup pada cuaca dingin biasanya berasal dari cairan refrigeran yang terkumpul di karter (migration) selama mati dan mendidih tiba-tiba. Latihan: Apa fungsi crankcase heater pada unit outdoor komersial?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan pengantar kesehatan mekanik; tidak membahas perbaikan internal kompresor. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Menutup diagnosis kompresor sebelum beralih ke sumbatan saluran pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kompresor baru tanpa membersihkan jalur pipa dan mengganti filter-drier setelah burnout asam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Diagnosis Saluran Tersumbat (Restricted Line) dan Filter-Drier</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana penyumbatan di pipa cair, filter-drier, atau pipa kapiler meniru gejala kurang refrigeran.</p>
  <details>
  <summary><h3>A. Membedakan sumbatan pipa cair (restricted line) dari kurang refrigeran</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pembeda paling tajam antara kurang muatan dan sumbatan: nilai subcooling!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi sumbatan saluran menggunakan pasangan SH tinggi + SC tinggi serta beda suhu lintas komponen.</p>
  <h4>Poin bahasan</h4><p>SH tinggi (evaporator kelaparan); SC tinggi (refrigeran menumpuk di kondenser); ΔT lintas filter-drier; risiko salah menambah refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_drier = T_masuk_drier − T_keluar_drier (K; normalnya &lt;1–2 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa tren SH dan SC secara bersamaan. Langkah 2: Jika SH tinggi dan SC tinggi, raba atau ukur suhu di kedua ujung filter-drier dan saluran pipa cair. Langkah 3: Beda suhu &gt;2 K menandakan sumbatan parsial dan flashing.</p>
  <h4>Contoh &amp; latihan</h4><p>Filter-drier yang tersumbat lumpur membuat cairan tertahan di kondenser (SC = 12,0 K) sementara evaporator kekurangan cairan (SH = 16,0 K). Bila teknisi hanya melihat p_suc rendah lalu menambah refrigeran, p_dis langsung meledak tinggi. Latihan: Mengapa sisi keluar filter-drier terasa dingin atau berembun saat tersumbat parah?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis luar komponen; pengelasan penggantian filter-drier di luar cakupan seri ini. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mengklarifikasi kontras langsung terhadap Bab 5 (undercharge).</p>
  <h4>Kesalahan umum</h4><p>Menambah refrigeran pada sistem tersumbat hingga membuat kondenser penuh cairan dan kompresor trip.</p>
  </details>
  <details>
  <summary><h3>B. Penyebab umum penyumbatan: kelembapan, kotoran, lilin, dan kerak tembaga</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber kontaminasi internal yang menyumbat filter-drier atau pipa kapiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kualitas prosedur vakum dan penggantian drier mencegah sumbatan berulang.</p>
  <h4>Poin bahasan</h4><p>Sumbatan es (moisture freeze-up) di kapiler/TXV suhu rendah; serpihan oksida tembaga (bila tanpa purge nitrogen saat pengelasan); lumpur asam pasca-burnout; paraffin/wax.</p>
  <h4>Definisi &amp; notasi</h4><p>Moisture freeze-up = pembekuan tetesan air menjadi kristal es yang memblokir orifis pada suhu &lt;0 °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Amati apakah sumbatan bersifat hilang-timbul (khas es air) atau permanen (khas partikel/lumpur). Langkah 2: Uji indikator kelembapan pada sight glass (hijau = kering, kuning = basah). Langkah 3: Rencanakan penggantian drier dan vakum dalam bila basah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumbatan akibat kelembapan sering terlihat saat unit mulai dingin lalu tiba-tiba p_suc anjlok ke vakum; jika unit dimatikan sejenak sampai es mencair, aliran kembali normal sementara sebelum membeku lagi. Latihan: Mengapa sumbatan es hampir selalu terjadi tepat di ujung keluaran katup ekspansi atau pipa kapiler?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada diagnosis gejala; teknik pengelasan ber-nitrogen berada di luar cakupan seri. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menekankan pentingnya vakum dalam pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan pipa kapiler untuk mencairkan es tanpa pernah mengevakuasi air dan mengganti filter-drier.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis sumbatan pipa kapiler dan layar saring (inlet screen)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola penurunan tekanan ekstrem pada saluran berdiameter sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi penyempitan menggunakan pemetaan profil suhu sepanjang pipa cair.</p>
  <h4>Poin bahasan</h4><p>Pipa kapiler tersumbat parsial vs total; layar saring TXV buntu; ciri embun es tepat sebelum titik sumbatan; tekanan isap jatuh ke vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>Inlet screen = saringan halus di port masuk katup ekspansi atau distributor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ikuti jalur pipa cair dari kondenser hingga evaporator sambil memeriksa perubahan suhu mendadak. Langkah 2: Tandai titik tempat suhu pipa turun drastis (titik flashing akibat restriksi). Langkah 3: Rencanakan pembersihan/penggantian filter dan layar saring.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika terdapat lekukan pipa cair tajam (kinked line) atau saringan TXV penuh serpihan, pipa menjadi dingin dan berembun tepat di hilir titik tersebut sebelum mencapai evaporator. Latihan: Bedakan lokasi munculnya embun es antara undercharge ringan dan pipa cair tertekuk di tengah jalur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ukuran ulang pipa kapiler. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan gangguan TXV di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti TXV baru tanpa memeriksa dan membersihkan layar saring atau mengganti filter-drier di hulunya.</p>
  </details>
  <details>
  <summary><h3>D. Restriksi di sisi saluran isap (suction line) dan dampaknya pada kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan gejala pipa isap tertekuk atau filter isap (suction drier) tersumbat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi perbedaan penurunan tekanan antara evaporator keluar dan port masuk kompresor.</p>
  <h4>Poin bahasan</h4><p>Tekanan di evaporator normal tetapi p_suc di kompresor rendah; Δp_suction &gt; 0,2–0,3 bar; penurunan kapasitas dan kenaikan suhu gas buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Suction-line restriction = hambatan aliran uap kembali dari evaporator ke kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bandingkan suhu pipa isap sebelum dan sesudah suction filter-drier (jika terpasang). Langkah 2: Periksa fisik pipa isap terhadap tekukan (kink) di balik dinding atau plafon. Langkah 3: Verifikasi Δp bila tersedia dua port servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sumbatan di suction filter-drier menyebabkan p_suc kompresor tampak rendah dan SH kompresor tinggi padahal evaporator sebenarnya masih penuh refrigeran dan tidak kelaparan. Latihan: Mengapa suction filter-drier sering dilepas setelah proses pembersihan pasca-burnout selesai?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis jalur tekanan rendah dasar. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Menutup cakupan restriksi di kedua sisi tekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda suhu di suction drier yang membuat teknisi salah menyimpulkan kurang refrigeran.</p>
  </details>
  <details>
  <summary><h3>E. Kapan filter-drier wajib diganti sebagai tindakan preventif servis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan praktis penggantian drier tiap kali sirkuit refrigeran dibuka ke udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe drier sesuai fungsi (liquid-line standar vs burnout clean-up).</p>
  <h4>Poin bahasan</h4><p>Batas jenuh pengering (molecular sieve/activated alumina); larangan penggunaan ulang drier lama; penandaan arah panah aliran (flow arrow).</p>
  <h4>Definisi &amp; notasi</h4><p>Bi-flow drier = filter-drier dua arah khusus untuk unit heat pump.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ganti filter-drier setiap kali sirkuit refrigeran terbuka lebih dari beberapa menit. Langkah 2: Pastikan panah arah aliran menunjuk ke katup ekspansi. Langkah 3: Gunakan drier kapasitas penyerap asam tinggi bila baru terjadi burnout motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang filter-drier searah secara terbalik pada pipa cair atau memasang drier satu arah pada AC heat pump akan menghambat aliran dan memerangkap kotoran di sisi yang salah. Latihan: Mengapa filter-drier baru harus tetap disegel rapat hingga detik terakhir sebelum dipasang?</p>
  <h4>Batas Cakupan</h4><p>Praktik standar layanan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbaikan sebelum masuk ke Bab 9 (koil kotor).</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali filter-drier lama demi menghemat biaya kecil setelah pekerjaan perbaikan besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Diagnosis Koil Kotor (Dirty Coil) dan Masalah Aliran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana gangguan perpindahan panas di sisi udara menciptakan tekanan ekstrem dan salah diagnosis refrigeran.</p>
  <details>
  <summary><h3>A. Dampak koil kondenser kotor terhadap tekanan buang dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penurunan kemampuan kondenser melepas kalor saat sirip tertutup debu, lemak, atau lumut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jejak koil kondenser kotor dan membedakannya dari overcharge.</p>
  <h4>Poin bahasan</h4><p>p_dis melonjak tinggi (mis. CR naik 3,00 → 3,71); T_sat,cond naik di atas ambien +20 K; arus kompresor tinggi; suhu cairan keluar tinggi; SC bisa normal/turun sedikit.</p>
  <h4>Definisi &amp; notasi</h4><p>CTD = Condenser Temperature Difference (T_sat,cond − T_amb,in).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi visual sirip kondenser dengan senter dari arah berlawanan. Langkah 2: Hitung CTD = T_sat,cond − T_amb,in (normal 10–15 K). Langkah 3: Bila CTD &gt; 18 K dan kipas normal, bersihkan koil sebelum mengubah muatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC R-410A di suhu luar 33 °C, koil tersumbat menaikkan T_sat,cond dari 45 °C ke 55 °C sehingga p_dis_abs naik dari 2.730 ke 3.380 kPa (CR = 3,71) dan konsumsi listrik melonjak tajam. Latihan: Bagaimana membedakan koil kotor dari overcharge menggunakan suhu cairan keluar kondenser?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis termal; tidak membahas formulasi kimia deterjen pembersih koil. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama Bab 6 (overcharge).</p>
  <h4>Kesalahan umum</h4><p>Melepas refrigeran pada unit yang kondensernya kotor sehingga saat nanti koil dicuci unit langsung berubah kurang muatan.</p>
  </details>
  <details>
  <summary><h3>B. Masalah kipas kondenser, sirkulasi ulang udara panas, dan posisi outdoor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penyebab kenaikan tekanan buang meski sirip kondenser tampak bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi resirkulasi udara buang dan penurunan kecepatan putaran kipas luar.</p>
  <h4>Poin bahasan</h4><p>Motor kipas lemah atau kapasitor turun (Bab 12); bilah kipas terpasang terbalik; penempatan outdoor di ruang sempit/tertutup; jarak hambatan dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Short-cycling udara = udara panas keluaran kondenser langsung terhisap kembali ke sisi masuk koil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Rasakan kuat hembusan udara keluar kipas dan periksa arah putaran. Langkah 2: Ukur suhu udara tepat di sisi masuk sirip belakang versus suhu udara lingkungan bebas. Langkah 3: Bila selisih &gt;3–5 K, periksa penghalang di depan unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit outdoor yang diletakkan di balkon tertutup kaca dapat menghisap ulang udara buangnya sendiri pada suhu 42 °C meski cuaca luar hanya 32 °C, memicu trip tekanan tinggi setiap siang. Latihan: Sebutkan dua koreksi tata letak agar resirkulasi udara berhenti.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan lapangan instalasi; pemodelan CFD berada di luar cakupan. Rujukan: McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan pengujian kapasitor kipas di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyemprot koil dengan air bertekanan tanpa memeriksa apakah suhu udara masuk sudah panas akibat resirkulasi.</p>
  </details>
  <details>
  <summary><h3>C. Dampak koil evaporator kotor dan filter buntu terhadap SH dan pembekuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa aliran udara rendah menurunkan kapasitas penyerapan panas evaporator secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan evaporator buntu aliran udara dari kurang refrigeran.</p>
  <h4>Poin bahasan</h4><p>p_suc turun rendah; SH jatuh sangat rendah (&lt;3 K pada sistem kapiler); ΔT_air bisa tampak besar semu (&gt;14 K) karena debit udara kecil; pembentukan bunga es menyeluruh di koil.</p>
  <h4>Definisi &amp; notasi</h4><p>Airflow starvation = kekurangan debit udara (CFM atau L/s) melintasi koil evaporator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi filter udara, kisi suplai, dan permukaan koil indoor dari debu/lendir. Langkah 2: Periksa ΔT_air dan kecepatan blower. Langkah 3: Jika p_suc rendah disertai SH rendah dan es tebal merata, pulihkan aliran udara terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika filter AC buntu setengah, refrigeran tidak sempat menguap sempurna di evaporator sehingga cairan merembes keluar, menurunkan SH di bawah 3 K, dan membekukan seluruh permukaan koil menjadi blok es. Latihan: Mengapa ΔT_air yang terlalu tinggi (mis. 16 K) sering menandakan aliran udara kurang, bukan AC 'terlalu dingin'?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis pengantar sistem udara; penyeimbangan saluran ducting rinci di luar cakupan. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah diagnosis undercharge di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencairkan es dengan benda tajam sehingga menusuk pipa tembaga koil evaporator.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan roda blower, sabuk penggerak longgar, dan kipas kotor</h3></summary>
  <p><strong>Catatan:</strong> Mengulas penurunan aliran udara akibat debu pada bilah squirrel-cage atau slip sabuk V-belt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kehilangan CFM meski filter tampak bersih dan koil baru dicuci.</p>
  <h4>Poin bahasan</h4><p>Penumpukan debu di lengkungan bilah blower (menurunkan debit hingga 20%–35%); sabuk kendor/aus pada AHU; motor blower melambat atau terbalik fasa (3-fasa).</p>
  <h4>Definisi &amp; notasi</h4><p>CFM = Cubic Feet per Minute (laju alir udara volumetrik); slip = selip sabuk antara puli motor dan fan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa kebersihan bilah blower indoor memakai senter. Langkah 2: Pada AHU ber-sabuk, periksa ketegangan sabuk dan cek debu karet hitam di lantai box. Langkah 3: Verifikasi arus motor dan arah putaran kipas 3-fasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilah blower AC split yang terselubung lapisan debu tebal berputar pada RPM normal tetapi hanya memindahkan sebagian kecil volume udara, menyebabkan keluhan kurang dingin dan pembekuan koil. Latihan: Apa indikasi cepat bahwa kipas sentrifugal 3-fasa berputar ke arah terbalik?</p>
  <h4>Batas Cakupan</h4><p>Inspeksi mekanik dasar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian pemeriksaan sisi udara Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti filter udara berulang kali tanpa pernah membuka dan membersihkan roda blower di dalamnya.</p>
  </details>
  <details>
  <summary><h3>E. Dampak sirip tertekuk dan teknik pembersihan koil yang aman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hilangnya luas efektif perpindahan panas akibat kerusakan fisik sirip aluminium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode pembersihan dan perataan sirip yang menjaga keutuhan lapisan hidrofilik.</p>
  <h4>Poin bahasan</h4><p>Penyemprotan sejajar arah sirip dengan tekanan sedang; larangan air jet terlalu keras dari samping; penggunaan sisir sirip (fin comb); pengamanan kotak listrik sebelum pencucian.</p>
  <h4>Definisi &amp; notasi</h4><p>Fin comb = alat sisir khusus perata sirip aluminium berdasarkan jarak fins-per-inch (FPI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Matikan aliran listrik total (LOTO) dan lindungi panel PCB dengan plastik. Langkah 2: Semprot air bersih/cairan ringan tegak lurus bidang koil dari sisi keluar udara menuju sisi masuk. Langkah 3: Ratakan sirip rebah secara hati-hati memakai fin comb.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan mesin jet-washer bertekanan tinggi yang menyapu miring dapat merebahkan ratusan sirip aluminium sekaligus dan menurunkan kapasitas kondenser secara permanen. Latihan: Mengapa membilas sisa cairan kimia basa hingga bersih mutlak wajib dilakukan setelah mencuci koil?</p>
  <h4>Batas Cakupan</h4><p>Praktik perawatan ringan; perbaikan pipa bocor koil di luar cakupan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup diagnosis sisi udara sebelum beralih ke gangguan katup ekspansi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyemprot koil dengan pembersih asam kuat pekat hingga merusak lapisan pelindung dan menimbulkan korosi dini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Diagnosis Gangguan Katup Ekspansi (TXV, EEV, dan Orifice)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tanda-tanda penyimpangan perangkat pengatur aliran refrigeran saat muatan sistem dan aliran udara sudah normal.</p>
  <details>
  <summary><h3>A. Peran sensing bulb TXV dan kesalahan umum pemasangannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana posisi dan kontak termal sensing bulb mengendalikan bukaan katup ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala bulb lepas, tanpa isolasi, atau dipasang di sisi bawah pipa isap.</p>
  <h4>Poin bahasan</h4><p>Sensing bulb berisi fluida penggerak; pemasangan posisi jam 4 atau jam 8 (pipa &gt;7/8 inci); isolasi penuh dari udara ruang; efek tetesan oli di dasar pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>TXV hunting = osilasi bukaan katup berulang yang membuat p_suc dan SH naik-turun periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa kekencangan klem logam dan lapisan isolasi pada sensing bulb. Langkah 2: Pastikan bulb jauh dari percabangan pipa atau genangan oli. Langkah 3: Evaluasi apakah isolasi basah atau terlepas sebelum menyetel sekrup TXV.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensing bulb yang terlepas dari pipa isap membaca suhu ruang mesin 35 °C sehingga mengira SH sangat tinggi, membuka katup penuh, dan membanjiri kompresor dengan cairan. Latihan: Mengapa klem plastik kabel (cable tie) tidak layak menggantikan klem logam tembaga/baja pada bulb TXV?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada diagnosis lapangan; pemilihan ukuran katup merujuk Buku 52. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 (superheat) dengan penyimpangan katup ekspansi.</p>
  <h4>Kesalahan umum</h4><p>Memutar sekrup penyetel TXV sebelum memeriksa apakah sensing bulb terpasang erat dan terisolasi.</p>
  </details>
  <details>
  <summary><h3>B. TXV macet tertutup (stuck closed) versus kehilangan muatan bulb</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gejala aliran refrigeran terhenti total atau sangat kecil ke evaporator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan TXV kehilangan gas bulb dari sumbatan filter-drier di pipa cair.</p>
  <h4>Poin bahasan</h4><p>p_suc sangat rendah/vakum; SH melonjak &gt;20 K; SC normal-tinggi; respons nol terhadap pemanasan bulb dengan telapak tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Power element = kepala diafragma dan pipa kapiler berisi muatan gas sensing bulb.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan filter-drier di hulu TXV tidak memiliki ΔT &gt; 2 K. Langkah 2: Lepas sementara sensing bulb dan genggam hangat dengan tangan (tambahkan panas ~36 °C). Langkah 3: Amati apakah p_suc dan SH merespons turun — bila tidak ada reaksi sama sekali, curigai power element bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pipa kapiler kecil pada sensing bulb patah akibat getaran, tekanan di atas diafragma hilang sehingga pegas penutup menekan katup tertutup permanen meski evaporator sangat panas. Latihan: Sebutkan perbedaan gejala antara TXV macet tertutup dan filter-drier tersumbat penuh.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji respons mekanik dasar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8 (restricted line).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem kekurangan refrigeran saat TXV sebenarnya menutup akibat power element bocor.</p>
  </details>
  <details>
  <summary><h3>C. TXV macet terbuka (stuck open) dan risiko floodback kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tanda katup ekspansi gagal menutup atau terganjal kotoran di dudukan jarum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi banjir cairan evaporator yang mengancam keselamatan kompresor.</p>
  <h4>Poin bahasan</h4><p>p_suc tinggi; SH sangat rendah (0–2 K); SC turun rendah; bodi kompresor berembun/berair hingga beku; suara gemericik cairan.</p>
  <h4>Definisi &amp; notasi</h4><p>Floodback = kembalinya cairan refrigeran tak teruapkan ke saluran isap kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Verifikasi apakah airflow evaporator dan kebersihan koil normal. Langkah 2: Periksa SH (mendekati 0 K) dan SC (rendah). Langkah 3: Dinginkan bulb dengan es/air dingin sementara untuk melihat apakah katup mau menutup dan menaikkan SH.</p>
  <h4>Contoh &amp; latihan</h4><p>Serpihan logam kecil yang tersangkut di kursi katup (valve seat) membuat TXV terus mengalirkan cairan berlebih sehingga pada beban malam hari kompresor mengalami banjir cairan berulang. Latihan: Mengapa TXV terlalu besar (oversized) juga memicu gejala hunting dan SH rendah?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis operasional; perhitungan kapasitas orifis ada di Buku 52. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dengan bahaya liquid slugging pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi muatan refrigeran untuk menaikkan SH pada sistem yang TXV-nya sebenarnya macet terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan katup ekspansi elektronik (EEV) tingkat pengantar</h3></summary>
  <p><strong>Catatan:</strong> Mengulas mode kegagalan dasar EEV modern: sensor suhu rusak, motor stepper macet, atau koil lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan pemeriksaan fisik dan elektrik sederhana pada EEV tanpa masuk ke pemrograman PLC.</p>
  <h4>Poin bahasan</h4><p>Koil stepper terpasang longgar; pembacaan sensor termistor pipa isap meleset; pemeriksaan hambatan kumparan motor stepper; catatan rujukan kontroler ke Buku 54.</p>
  <h4>Definisi &amp; notasi</h4><p>EEV = Electronic Expansion Valve; Termistor = sensor resistansi suhu (NTC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan soket koil dan posisi koil di bodi EEV terkunci rapat. Langkah 2: Periksa apakah pembacaan sensor suhu isap/tekanan masuk akal dibanding alat ukur independen. Langkah 3: Uji kontinuitas tahanan antar-pin koil motor stepper saat daya mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila termistor pipa isap terputus atau bergeser nilai resistansinya, kontroler membaca suhu palsu dan membuka atau menutup EEV di luar batas wajar. Latihan: Mengapa masalah logika papan elektronik EEV berada di luar cakupan buku diagnostik dasar ini?</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; detail arsitektur kontroler berada di Buku 54. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghormati batas cakupan buku terhadap kontrol elektronik.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh bodi mekanik EEV padahal hanya sensor termistornya yang longgar atau korslet.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi saluran equalizer eksternal dan tanda sumbatannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi saluran penyeimbang tekanan pada TXV evaporator berrugi tekanan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi efek saluran equalizer tertekuk atau tersumbat terhadap kinerja katup.</p>
  <h4>Poin bahasan</h4><p>Equalizer internal vs eksternal; posisi sambungan equalizer (hilir sensing bulb); efek sumbatan (TXV gagal membuka/menutup presisi).</p>
  <h4>Definisi &amp; notasi</h4><p>External equalizer = pipa kapiler kecil penghubung tekanan keluar evaporator ke bawah diafragma TXV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi apakah TXV bertipe equalizer eksternal. Langkah 2: Periksa secara visual apakah pipa kapiler equalizer tertekuk, retak, atau tersumbat oli. Langkah 3: Pastikan posisinya berada tepat di hilir sensing bulb.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaporator besar dengan distributor multi-jalur dapat memiliki rugi tekanan 0,5 bar; tanpa equalizer eksternal yang sehat, tekanan masuk yang tinggi di bawah diafragma akan memaksa TXV menutup dini dan membuat SH terlalu tinggi. Latihan: Mengapa posisi equalizer harus di hilir sensing bulb?</p>
  <h4>Batas Cakupan</h4><p>Analisis diagnostik komponen; perancangan distributor ada di Buku 52. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian gangguan mekanik sirkuit refrigeran.</p>
  <h4>Kesalahan umum</h4><p>Menukar TXV equalizer eksternal dengan tipe internal saat penggantian komponen di unit komersial besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diagnosis Perangkat Bantu Sirkuit: Solenoid, Akumulator, dan Receiver</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas gejala kerusakan komponen pendukung yang sering diabaikan dalam penelusuran gangguan sistem komersial.</p>
  <details>
  <summary><h3>A. Katup solenoid pipa cair: koil putus, macet terbuka, dan macet tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tanda katup solenoid gagal membuka saat termostat meminta pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kerusakan koil elektrik solenoid dari penyumbatan mekanik plunger.</p>
  <h4>Poin bahasan</h4><p>Penerapan pada sistem pump-down; uji magnet/indikator medan saat koil diberi tegangan; uji hambatan koil ohmmeter; beda suhu lintas bodi katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Solenoid valve = katup penutup elektrik dua posisi (buka/tutup).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan tegangan pasok hadir di terminal koil solenoid saat perintah dingin aktif. Langkah 2: Cek adanya medan magnet di mur atas koil (deteksi obeng tipis/indikator magnet). Langkah 3: Jika ada tegangan dan tidak ada magnet, matikan listrik dan ukur tahanan koil (terbuka = putus).</p>
  <h4>Contoh &amp; latihan</h4><p>Koil solenoid terbakar membuat sistem menjalankan pump-down terus-menerus atau gagal membuka aliran meski kompresor hidup, menampilkan gejala mirip sumbatan total. Latihan: Apa bahaya jika plunger solenoid macet terbuka pada sistem pump-down di malam hari?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis dasar; pengkabelan sistem kontrol rinci merujuk Buku 54. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar gangguan elektrikal pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh badan katup berlas ketika sebenarnya hanya koil elektrik lepasnya yang terbakar.</p>
  </details>
  <details>
  <summary><h3>B. Akumulator saluran isap: jebakan oli tersumbat dan cairan berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran pengaman akumulator di depan kompresor serta gejala bila lubang balik oli buntu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi tingkat cairan tidak normal di akumulator memakai pemetaan suhu permukaan.</p>
  <h4>Poin bahasan</h4><p>Lubang pengembali oli (oil return orifice) di kaki pipa U; gejala pembekuan separuh bawah bodi akumulator; kekurangan oli perlahan di kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>Suction accumulator = tangki penangkap cairan sisa di jalur isap sebelum kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Amati adanya garis embun es horizontal yang stabil di dinding luar akumulator (menandakan batas cairan). Langkah 2: Periksa apakah evaporator mengalami banjir cairan (SH rendah). Langkah 3: Periksa penurunan level oli kompresor bila lubang orifice diduga tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika saringan kecil di dasar akumulator buntu, oli pelumas terjebak di dalamnya bersama refrigeran cair sehingga kompresor kehilangan pelumasan secara perlahan. Latihan: Mengapa suhu dasar akumulator terasa sangat dingin saat sistem sedang banjir cairan?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis pengantar sistem komersial. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan kesehatan oli Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan akumulator tanpa memperbaiki penyebab floodback utama di evaporator atau TXV.</p>
  </details>
  <details>
  <summary><h3>C. Liquid receiver: kapasitas simpan, katup king valve, dan risiko banjir</h3></summary>
  <p><strong>Catatan:</strong> Mengulas fungsi tangki penyimpan cairan keluar kondenser pada sistem TXV dan pump-down.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tanda-tanda receiver kekurangan cairan versus terlalu penuh.</p>
  <h4>Poin bahasan</h4><p>Kapasitas simpan tipikal 80% muatan penuh (bukan 100% agar tersedia ruang ekspansi termal); fungsi king valve saat servis; posisi sight glass setelah receiver.</p>
  <h4>Definisi &amp; notasi</h4><p>King valve = katup isolasi utama di keluaran liquid receiver.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan king valve terbuka penuh saat operasi normal (hanya ditutup saat pump-down). Langkah 2: Periksa apakah suhu pipa keluar receiver konsisten dengan subcooling sehat. Langkah 3: Hindari mengisi receiver sampai 100% cairan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Receiver yang terisi penuh cairan tanpa ruang uap dapat pecah atau melepaskan katup pengaman (PRV) akibat ekspansi hidrolik saat suhu ruang mesin meningkat tajam. Latihan: Mengapa sistem ber-receiver umumnya memiliki rentang pengisian aman yang sedikit lebih lebar dibanding sistem kapiler?</p>
  <h4>Batas Cakupan</h4><p>Pengenalan operasional sistem komersial. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 (overcharge) dengan prosedur pump-down.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuka kembali king valve setelah selesai pekerjaan servis sehingga kompresor langsung trip atau vakum.</p>
  </details>
  <details>
  <summary><h3>D. Check valve, katup pembalik (reversing valve), dan kebocoran pintasan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala kebocoran internal pada katup 4-arah pompa kalor (heat pump) yang memangkas kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji beda suhu pipa (4-pipe touch/clamp test) untuk mendeteksi pintasan gas panas.</p>
  <h4>Poin bahasan</h4><p>Bocor internal katup 4-arah: gas buang panas merembes ke pipa isap dingin; kenaikan p_suc dan suhu isap; penurunan p_dis; kegagalan perpindahan mode dingin-panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Reversing valve = katup pengubah arah aliran 4-arah pada sistem heat pump.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu keempat pipa di sekitar bodi reversing valve saat mode dingin stabil. Langkah 2: Periksa apakah suhu pipa isap ke kompresor jauh lebih panas daripada pipa keluar evaporator. Langkah 3: Bila beda suhu &gt;5–8 K tanpa sebab isolasi, curigai kebocoran internal slide katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC heat pump, sedikit kebocoran di reversing valve menyebabkan gejala menyerupai kompresor lemah pompa (p_suc naik, p_dis turun, kapasitas anjlok). Latihan: Sebutkan satu uji cepat membedakan kerusakan solenoid pilot katup 4-arah dari macetnya slide mekanik.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; tidak merinci perbaikan mekanik internal katup. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi diferensiasi gangguan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengganti kompresor karena dikira lemah pompa tanpa memeriksa kebocoran pintasan reversing valve.</p>
  </details>
  <details>
  <summary><h3>E. Sakelar pengaman tekanan rendah (LPS) dan tinggi (HPS)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan peran sakelar pelindung dari kerusakan sensor/relay palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi apakah trip LPS/HPS disebabkan oleh kondisi tekanan nyata atau kerusakan sakelar sendiri.</p>
  <h4>Poin bahasan</h4><p>Setpoint cut-out/cut-in; manual reset vs auto reset; pemeriksaan dengan manifold independen sebelum menganggap sakelar rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>LPS = Low Pressure Switch; HPS = High Pressure Switch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca tekanan aktual di manifold tepat saat alarm terjadi. Langkah 2: Bandingkan pembacaan terhadap setpoint pada nameplate sakelar. Langkah 3: Bila tekanan normal namun kontak terbuka terus, uji kontinuitas sakelar saat daya mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Sakelar HPS manual-reset yang trip setelah koil kotor dibersihkan harus di-reset secara manual — sering kali mesin dikira mati total padahal hanya menunggu tombol reset ditekan. Latihan: Mengapa mem-bypass sakelar HPS secara permanen sangat berbahaya?</p>
  <h4>Batas Cakupan</h4><p>Aspek keselamatan dasar; pengkabelan interlock rinci merujuk Buku 54. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju gangguan elektrikal Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjembatani (jumper) sakelar tekanan rendah atau tinggi secara permanen saat troubleshooting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Gangguan Elektrikal Tingkat Pengantar: Kapasitor, Kontaktor, dan Motor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dua komponen elektrikal paling sering rusak di lapangan beserta metode uji aman tanpa masuk ke pemrograman kontroler.</p>
  <details>
  <summary><h3>A. Pemeriksaan aman kapasitor start/run dan penurunan kapasitansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanda kapasitor melemah, menggembung, atau terbuka yang membuat motor gagal berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kapasitor secara aman menggunakan prosedur pelepasan muatan (discharge) dan meter kapasitansi.</p>
  <h4>Poin bahasan</h4><p>Kapasitor run vs start; toleransi kapasitansi (±5%–10%); gejala motor berdengung tanpa berputar (locked rotor); panas berlebih dan trip overload.</p>
  <h4>Definisi &amp; notasi</h4><p>C = kapasitansi (μF); MFD = satuan microfarad pada label kapasitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Putuskan daya total (LOTO) dan lepaskan kabel kapasitor. Langkah 2: Kosongkan muatan sisa menggunakan resistor 20 kΩ (bukan obeng langsung bila tegangan tinggi). Langkah 3: Ukur nilai μF dan bandingkan terhadap label (ganti bila turun &gt;10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Kapasitor kipas kondenser 5 μF yang menurun menjadi 2,8 μF masih membuat kipas berputar lambat sehingga tekanan buang naik drastis dan meniru gejala koil kotor atau overcharge. Latihan: Hitung batas bawah aman kapasitor berlabel 45 μF ±5%.</p>
  <h4>Batas Cakupan</h4><p>Pengujian komponen diskrit pengantar; kontroler inverter/PCB tidak dibahas detail (Buku 54). Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan kinerja kipas kondenser di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kapasitansi saat daya masih hidup atau menyentuh terminal kapasitor sebelum mengosongkan muatannya.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis kontaktor: kontak terbakar (pitting), koil lemah, dan bunyi chattering</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kerusakan kontak mekanis yang memicu tegangan jatuh dan panas pada terminal kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan beda tegangan lintas kontak tertutup sebagai indikator kontak sudah hangus.</p>
  <h4>Poin bahasan</h4><p>Pitting/karbonasi pada plat kontak; chattering akibat tegangan koil rendah; uji voltage drop lintas kontak saat beban penuh; bahaya kehilangan satu fasa (single-phasing).</p>
  <h4>Definisi &amp; notasi</h4><p>Voltage drop = selisih tegangan antara terminal masuk (L1) dan keluar (T1) kontaktor saat tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi visual apakah plat kontak menghitam/berlubang saat daya mati total. Langkah 2: Saat unit berjalan normal, ukur voltage drop lintas L1–T1 (batas baik &lt;0,1–0,2 V). Langkah 3: Jika &gt;0,5–1 V, segera jadwalkan penggantian kontaktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontak L1–T1 yang berkarbonasi menimbulkan rugi panas besar, menurunkan tegangan masuk kompresor hingga arus melonjak, dan sering menyebabkan kabel sekun meleleh. Latihan: Mengapa suara berdengung keras pada kontaktor dapat dipicu oleh debu di inti besi atau tegangan koil turun?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis komponen daya dasar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan motor akibat tegangan tak seimbang.</p>
  <h4>Kesalahan umum</h4><p>Mengamplas kasar kontak perak kontaktor yang sudah berlubang berat alih-alih menggantinya dengan unit baru.</p>
  </details>
  <details>
  <summary><h3>C. Uji dasar belitan motor kompresor satu-fasa (C–S–R) dan tiga-fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kontinuitas, hubungan singkat ke bodi (ground fault), dan keseimbangan tahanan belitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah kompresor mengalami open winding, shorted winding, atau grounded winding.</p>
  <h4>Poin bahasan</h4><p>Terminal Common, Start, Run (C–S–R); aturan R_SR = R_CS + R_CR pada motor 1-fasa; keseimbangan tahanan antar fasa (T1–T2–T3) pada motor 3-fasa; uji megohmmeter (megger) ke ground.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground fault = kebocoran arus listrik dari lilitan menuju bodi logam kompresor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Matikan listrik total dan tunggu suhu kompresor tidak terlalu panas (agar overload internal tidak terbuka palsu). Langkah 2: Ukur tahanan antar terminal C–S, C–R, dan S–R. Langkah 3: Ukur tahanan isolasi tiap terminal terhadap pipa tembaga bersih/ground (harus &gt;2–10 MΩ).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ketiga pembacaan terminal ke bodi menunjukkan nol ohm atau sangat rendah, motor sudah terbakar dan mengalami short ke ground — kompresor wajib diganti dan oli diuji keasamannya. Latihan: Pada motor 1-fasa bila R_CR = 2,0 Ω dan R_CS = 4,5 Ω, berapa perkiraan R_SR yang normal?</p>
  <h4>Batas Cakupan</h4><p>Uji listrik pengantar; tidak membahas perbaikan gulung ulang motor. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Membedakan kegagalan elektrikal dari kegagalan mekanik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kompresor terbakar hanya karena R_CS terbaca tak terhingga saat internal thermal overload masih terbuka karena panas.</p>
  </details>
  <details>
  <summary><h3>D. Gangguan overload protector, kabel longgar, dan koneksi sekun panas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali penyebab trip berulang yang bersumber dari sambungan mekanis kabel yang kendur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan inspeksi visual/termografi sederhana untuk menemukan titik sambungan panas dini.</p>
  <h4>Poin bahasan</h4><p>Terminal sekun menghitam; insulasi kabel mengeras/retak; kencangkan baut terminal sesuai torsi; peran internal/external thermal overload.</p>
  <h4>Definisi &amp; notasi</h4><p>Hot spot = titik panas lokal akibat peningkatan tahanan kontak listrik (P = I²·R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi visual warna isolasi kabel di dekat kompresor dan kontaktor saat daya mati. Langkah 2: Periksa kekencangan seluruh sekrup terminal dengan obeng berisolasi. Langkah 3: Ganti sekun yang berubah warna atau berkarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Koneksi sekun kompresor yang sedikit longgar pada arus 15 A dengan tahanan kontak 0,1 Ω membuang panas I²R = 22,5 W di satu titik kecil hingga membakar blok terminal hermetik. Latihan: Mengapa baut terminal kabel aluminium membutuhkan perhatian lebih ketat terhadap pelonggaran termal?</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan visual dan termal dasar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah kebakaran panel dan kegagalan terminal kompresor.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti MCB/kontaktor yang gosong tanpa memotong dan mengganti ujung kabel yang sudah teroksidasi.</p>
  </details>
  <details>
  <summary><h3>E. Batas diagnosis elektronik: papan kontrol inverter dan rujukan Buku 54</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gangguan daya AC sederhana dari kerusakan elektronika kendali dan papan inverter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan masalah cukup diperbaiki dengan cek tegangan/sekring versus eskalasi ke teknisi elektronika.</p>
  <h4>Poin bahasan</h4><p>Gejala kode error PCB; uji tegangan suplai masuk ke papan kontrol; pembatasan risiko kapasitor DC bus bertegangan tinggi (&gt;300 V DC); rujukan arsitektur ke Buku 54.</p>
  <h4>Definisi &amp; notasi</h4><p>DC bus = bagian penyearah tegangan tinggi pada unit inverter yang tetap menyimpan muatan setelah daya diputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Catat kode kedip lampu/layar error sebelum memutus daya. Langkah 2: Periksa sekring papan dan tegangan masuk AC. Langkah 3: Tunggu minimal 5–10 menit setelah daya mati sebelum mendekati kapasitor DC bus.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan inverter modern menyimpan tegangan DC tinggi meski MCB sudah turun; karena buku ini berfokus pada troubleshooting termal dan elektrikal pengantar, analisis mikro-sirkuit diarahkan ke Buku 54. Latihan: Sebutkan dua tindakan aman sebelum mencabut konektor papan kontrol inverter.</p>
  <h4>Batas Cakupan</h4><p>Menjaga kepatuhan batas cakupan buku terhadap Buku 54 dan rumpun mikrokontroler. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian elektrikal sebelum masuk ke inti deteksi kebocoran Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh papan inverter segera setelah MCB dimatikan tanpa menunggu pelepasan tegangan DC bus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Deteksi Kebocoran Refrigeran (Leak Detection): Elektronik, UV, dan Nitrogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik profesional menemukan titik bocor mikro sebelum sistem diisi ulang.</p>
  <details>
  <summary><h3>A. Inspeksi visual tanda oli dan uji gelembung sabun (bubble test)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan jejak fisik kebocoran oli dan pembentukan gelembung sebagai garis pertahanan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melokalisasi kebocoran di sambungan flare, katup servis, dan lekukan U-bend secara murah dan akurat.</p>
  <h4>Poin bahasan</h4><p>Bercak oli berdebu pada sambungan pipa; perbedaan cairan sabun rumah tangga (korosif) vs larutan pendeteksi profesional non-korosif; keterbatasan di area tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bubble test = pengujian pembentukan gelembung gas pada titik bocor yang diberi larutan surfaktan khusus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cari bercak berminyak atau debu lengket pada fitting flare, schrader core, dan dasar koil. Langkah 2: Oleskan larutan pendeteksi gelembung komersial di sekeliling sambungan. Langkah 3: Tunggu 1–2 menit sambil mengamati gelembung mikro yang tumbuh perlahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran mikro pada sambungan flare mungkin membutuhkan 30–60 detik untuk membentuk satu gelembung kecil; terburu-buru mengelap cairan sering melewatkan titik bocor asli. Latihan: Mengapa sabun pencuci piring biasa tidak disarankan pada pipa tembaga/aluminium jangka panjang?</p>
  <h4>Batas Cakupan</h4><p>Metode dasar lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Sering dipadukan dengan uji tekan nitrogen pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan inspeksi visual saja pada koil evaporator yang tertanam rapat di dalam casing.</p>
  </details>
  <details>
  <summary><h3>B. Uji tekan nitrogen kering (standing pressure decay test)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan gas inert kering bertekanan untuk membuktikan ada tidaknya kebocoran tanpa melepas refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan tekanan akibat suhu lingkungan serta estimasi massa kebocoran gas nitrogen.</p>
  <h4>Poin bahasan</h4><p>Wajib nitrogen bebas oksigen (OFN) dengan regulator bertekanan aman (jangan melampaui MAWP sisi isap/unit); dilarang memakai oksigen atau udara bertekanan; pengaruh perubahan suhu ΔT pada tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>OFN = Oxygen-Free Nitrogen; p_1/T_1 = p_2/T_2 (koreksi hukum gas ideal dalam Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tarik seluruh refrigeran (recovery) lalu hubungkan tabung OFN lewat regulator. Langkah 2: Naikkan tekanan bertahap sesuai batas aman komponen (mis. 20–25 bar untuk R-410A, cek label unit). Langkah 3: Diamkan 12–24 jam sambil mencatat suhu awal dan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam volume pipa 20 L (0,02 m³) pada T = 300 K, penurunan tekanan nitrogen sebesar 0,5 bar (50.000 Pa) setelah koreksi suhu setara dengan hilangnya massa gas sebesar Δm = (50.000 × 0,02 × 0,028) / (8,314 × 300) = 11,23 g. Latihan: Mengapa tekanan bisa tampak turun 0,5 bar di malam hari meski sistem tidak bocor?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan prinsip hukum gas ideal; tidak membahas pengelasan perbaikan pipa. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib sebelum prosedur vakum pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tabung oksigen las atau tabung nitrogen tanpa regulator ke sirkuit AC (risiko ledakan fatal!).</p>
  </details>
  <details>
  <summary><h3>C. Detektor kebocoran elektronik (heated diode dan inframerah)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara kerja sensor elektronik berkepekaan tinggi untuk menangkap kebocoran beberapa gram per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoperasikan probe detektor elektronik secara lambat dan sistematis agar tidak menghasilkan alarm palsu.</p>
  <h4>Poin bahasan</h4><p>Prinsip sensor heated diode vs NDIR infrared; sensitivitas 3–5 g/tahun; kecepatan gerak probe (~2–5 cm/s); penempatan di sisi bawah sambungan (uap refrigeran lebih berat dari udara).</p>
  <h4>Definisi &amp; notasi</h4><p>g/yr = gram per tahun laju kebocoran terdeteksi; Trace gas = campuran 95% N₂ + 5% H₂ untuk uji bocor non-refrigeran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan area kerja relatif tenang dari angin kencang. Langkah 2: Gerakkan ujung sensor perlahan (&lt;5 cm/s) mengelilingi bagian bawah fitting dan koil. Langkah 3: Konfirmasi setiap bunyi alarm dengan mengulang dari udara bersih dan bubble test.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak teknisi gagal menemukan bocor karena mengayunkan probe terlalu cepat atau menahannya di atas pipa, padahal gas refrigeran yang lebih berat mengumpul di bawah fitting. Latihan: Mengapa uap parfum, lem, atau pembersih koil dapat memicu bunyi palsu pada sensor heated diode?</p>
  <h4>Batas Cakupan</h4><p>Panduan operasi alat deteksi umum. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji gelembung sabun di area sempit dan dalam koil.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan korek api atau detektor halide kuno pada refrigeran modern atau hidrokarbon mudah terbakar.</p>
  </details>
  <details>
  <summary><h3>D. Metode pewarna fluoresen UV (ultraviolet dye) dan batas pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan dan risiko menyuntikkan pewarna khusus ke dalam sirkuit oli refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan metode UV layak dipakai dan kapan harus dihindari (mis. risiko garansi pabrikan).</p>
  <h4>Poin bahasan</h4><p>Injeksi terukur sesuai kapasitas oli; sirkulasi beberapa hari agar mencapai titik bocor; inspeksi kacamata kuning + senter UV; risiko dosis berlebih terhadap viskositas oli atau klaim garansi.</p>
  <h4>Definisi &amp; notasi</h4><p>UV dye = zat fluoresen larut oli yang memancarkan cahaya terang di bawah sinar ultraviolet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa kebijakan pabrikan terkait izin pemakaian pewarna UV. Langkah 2: Suntikkan dosis tepat (jangan berlebihan) melalui port servis. Langkah 3: Biarkan sistem berjalan normal beberapa hari, lalu pindai sambungan dan saluran drainase evaporator dengan senter UV.</p>
  <h4>Contoh &amp; latihan</h4><p>Pewarna UV sangat efektif untuk melacak kebocoran sangat lambat di dalam koil evaporator atau bawah lantai yang sulit dijangkau probe elektronik, namun pewarna lama yang menumpuk dapat mengacaukan analisis visual. Latihan: Sebutkan satu kelemahan utama metode pewarna UV pada unit yang sudah terlanjur kosong refrigeran.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan metode; pemodelan aliran oli berada di luar cakupan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi terakhir saat metode nitrogen dan elektronik belum membuahkan hasil.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan pewarna UV berulang kali setiap servis hingga mengubah sifat pelumasan oli kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan titik rawan kebocoran klasik dan pelaporan perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum area statistik paling sering bocor pada AC split, VRF, dan cold room.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan lokasi bocor dan bukti uji tekan pasca-perbaikan bagi pemilik gedung.</p>
  <h4>Poin bahasan</h4><p>Sambungan flare bergetar; pentil schrader valve core dan tutup karetnya; lekukan U-bend koil evaporator (korosi asam kondensat); sambungan pipa kapiler bergesekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Schrader core = katup pentil servis berpegas yang sering menjadi titik bocor tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Prioritaskan pemeriksaan pada seluruh titik sambungan mekanis dan area getaran tinggi. Langkah 2: Kencangkan atau ganti tutup pentil servis (brass cap dengan O-ring). Langkah 3: Dokumentasikan foto hasil bubble/uji tekan sebelum melakukan vakum.</p>
  <h4>Contoh &amp; latihan</h4><p>Lebih dari seperempat keluhan kebocoran ringan pada AC split berasal dari mur flare yang kurang torsi atau pentil schrader yang seal-nya getas akibat panas berulang. Latihan: Mengapa tutup logam kuningan ber-O-ring menjadi garis pertahanan kedua pada port servis?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi dan dokumentasi; pengelasan tidak dibahas. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka prosedur evakuasi vakum di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan pentil schrader terbuka tanpa tutup kuningan setelah melepas selang manifold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Prosedur Vakum Dalam (Evacuation) dan Uji Peluruhan Mikron</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa pengeluaran udara dan uap air hingga 500 mikron mutlak menentukan umur kompresor.</p>
  <details>
  <summary><h3>A. Mengapa vakum menghilangkan air bukan sekadar udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara tekanan sangat rendah dan penurunan titik didih air hingga suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan target mikron yang wajib dicapai agar seluruh uap air teruapkan dari permukaan dalam pipa.</p>
  <h4>Poin bahasan</h4><p>Air mendidih pada suhu ruang ~20 °C di sekitar tekanan ~17.500 mikron; kebutuhan vakum ≤500 mikron untuk menarik kelembapan terperangkap di oli POE yang higroskopis.</p>
  <h4>Definisi &amp; notasi</h4><p>Higroskopis = sifat oli ester (POE) yang sangat cepat menyerap kelembapan udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan seluruh gas nitrogen uji tekan telah dilepas ke nol atmosfer. Langkah 2: Jalankan pompa vakum bertahap hingga menembus di bawah 500 mikron (66,7 Pa). Langkah 3: Hindari menebak vakum hanya dari durasi waktu (mis. asal 15 menit).</p>
  <h4>Contoh &amp; latihan</h4><p>500 mikron setara 66,7 Pa (0,000667 bar abs) dan 250 mikron setara 33,3 Pa — penurunan tekanan ini memaksa uap air mendidih keluar dari sela koil bahkan pada suhu ruangan normal. Latihan: Mengapa oli POE pada unit R-410A jauh lebih sensitif terhadap kelembapan dibanding oli mineral R-22?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan prinsip vakum ASHRAE (2021) dan Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung sebelum pengisian refrigeran pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pompa vakum hanya selama 10 menit tanpa micron gauge dengan alasan 'biasanya sudah cukup'.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan micron gauge digital dan penempatan yang benar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa alat pengukur vakum tidak boleh dipasang terlalu dekat dengan mulut pompa vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang setup evakuasi berkecepatan tinggi dengan melepas inti pentil (valve core removal tool).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan selang 1/4 inci tipis dan pentil schrader; fungsi VCRT (Valve Core Removal Tool) dan selang vakum berdiameter besar; posisi micron gauge terjauh dari pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>VCRT = Valve Core Removal Tool; Standing vacuum = pembacaan mikron setelah katup pompa ditutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Lepas pentil servis memakai VCRT agar aliran evakuasi tidak tercekik. Langkah 2: Gunakan selang khusus vakum (vacuum-rated) berdiameter besar (3/8 atau 1/2 inci) langsung ke pompa. Langkah 3: Pasang micron gauge pada port terpisah sejauh mungkin dari hisapan pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang micron gauge di manifold langsung di atas pompa akan membaca vakum pompa sendiri (mis. 100 mikron) padahal tekanan di dalam koil evaporator yang jauh masih 2.000 mikron. Latihan: Mengapa melepas valve core mempercepat waktu vakum hingga beberapa kali lipat?</p>
  <h4>Batas Cakupan</h4><p>Prosedur alat vakum standar lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar uji peluruhan vakum (decay test).</p>
  <h4>Kesalahan umum</h4><p>Memakai selang pengisian standar yang sudah berumur untuk vakum dalam hingga udara merembes lewat pori karet.</p>
  </details>
  <details>
  <summary><h3>C. Uji peluruhan vakum (vacuum decay test): membedakan bocor vs air</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca kurva kenaikan tekanan setelah pompa vakum diisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan apakah kenaikan angka mikron berasal dari kebocoran fisik atau sisa kelembapan (outgassing).</p>
  <h4>Poin bahasan</h4><p>Isolasi sistem dari pompa pada ~300–400 mikron; amati selama 10–15 menit; naik lalu melandai di bawah 500–1.000 mikron = kelembapan; naik terus tanpa melandai ke atmosfer = bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>Outgassing = pelepasan perlahan uap air yang masih terperangkap di dalam oli atau kotoran pipa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Capai vakum di bawah 300–400 mikron lalu tutup katup isolasi menuju pompa vakum. Langkah 2: Tunggu 10–15 menit dan catat kenaikan angka mikron tiap 2 menit. Langkah 3: Plot pola kenaikan — melandai berarti lembap, naik linier terus berarti bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila angka naik dari 350 mikron ke 800 mikron lalu berhenti datar selama 10 menit, masih ada sisa air di dalam sistem yang perlu dievakuasi ulang; bila terus melaju melewati 2.000→5.000 mikron, masih ada titik bocor terbuka. Latihan: Apa langkah selanjutnya jika uji peluruhan menunjukkan kenaikan linier tak berhenti?</p>
  <h4>Batas Cakupan</h4><p>Aturan diagnostik vakum standar industri. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran verifikasi kebocoran Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengisi refrigeran saat micron gauge naik melewati 1.500 mikron hanya karena lelah menunggu.</p>
  </details>
  <details>
  <summary><h3>D. Teknik triple evacuation untuk sistem besar atau sangat lembap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode memutus vakum memakai nitrogen kering untuk mempercepat pengeringan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan siklus evakuasi–pemutusan nitrogen–evakuasi saat sistem kemasukan air atau pasca-banjir.</p>
  <h4>Poin bahasan</h4><p>Evakuasi tahap 1 (mis. 1.500 mikron); pecah vakum dengan OFN kering hingga sedikit di atas atmosfer (~0,2 bar g); evakuasi ulang hingga ≤500 mikron.</p>
  <h4>Definisi &amp; notasi</h4><p>Triple evacuation = proses vakum dan pembilasan gas nitrogen kering berulang (hingga tiga kali).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Vakum sistem hingga sekitar 1.500 mikron lalu tutup pompa. Langkah 2: Masukkan nitrogen kering secukupnya (~0,2–0,3 bar g) agar nitrogen menyerap uap air bebas. Langkah 3: Buang nitrogen dan ulangi hingga siklus ketiga mencapai dan bertahan ≤500 mikron.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada evaporator chiller yang sempat bocor tabung air, nitrogen kering bertindak seperti spons gas untuk mengikat molekul uap air yang sulit menguap hanya lewat vakum tunggal. Latihan: Mengapa gas pemecah vakum harus berupa nitrogen kering, bukan udara bebas?</p>
  <h4>Batas Cakupan</h4><p>Praktik standar pemulihan sistem basah. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi pembersihan setelah sumbatan es Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nitrogen bertekanan tinggi saat micron gauge masih tersambung (merusak sensor mikron seketika!).</p>
  </details>
  <details>
  <summary><h3>E. Perawatan oli pompa vakum dan pencegahan kontaminasi balik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kemampuan pompa vakum menarik tekanan dalam dengan rutin mengganti oli beningnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tanda oli pompa jenuh air dan langkah mematikan pompa tanpa menyedot oli ke dalam pipa.</p>
  <h4>Poin bahasan</h4><p>Oli pompa tampak keruh seperti susu (tanda penuh air); penggantian oli setiap tugas berat; fungsi gas ballast valve; penutupan katup isolasi sebelum mematikan sakelar pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Gas ballast = katup kecil pada pompa vakum untuk membantu membuang uap air dari oli pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa kejernihan oli di kaca intip pompa sebelum bekerja. Langkah 2: Bila keruh atau cokelat, kuras dan ganti dengan oli vakum segar. Langkah 3: Saat selesai vakum, selalu tutup katup isolasi sistem terlebih dahulu baru matikan listrik pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa vakum dengan oli penuh air hanya mampu mencapai ~3.000 mikron sekeras apa pun mesinnya berputar karena uap air dari oli itu sendiri terus menguap kembali. Latihan: Apa akibatnya bila listrik pompa dimatikan selagi katup menuju AC masih terbuka?</p>
  <h4>Batas Cakupan</h4><p>Perawatan alat servis lapangan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjamin keberhasilan Bab 14 sebelum masuk ke Bab 15 (pengisian).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu isi oli pompa vakum selama setahun penuh hingga berkarat dan kehilangan daya isap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengisian Refrigeran (Charging) Akurat dengan Timbangan, SH, dan SC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengisian muatan akhir agar sistem mencapai efisiensi penuh tanpa merusak kompresor.</p>
  <details>
  <summary><h3>A. Pengisian berdasarkan berat (weigh-in) sebagai metode paling presisi</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan timbangan digital terkalibrasi saat sistem kosong total atau baru selesai perbaikan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan massa refrigeran akibat panjang pipa ekstra di atas standar pabrikan.</p>
  <h4>Poin bahasan</h4><p>Data muatan dasar nameplate; faktor koreksi panjang pipa (mis. 15–20 g/m di luar 5 m standar); purge selang kuning; catatan berat akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>m_total = m_base + (L_aktual − L_std) × f_pipe (g atau kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Baca muatan standar m_base dan panjang pipa standar L_std pada buku manual unit. Langkah 2: Hitung tambahan massa untuk kelebihan panjang pipa cair. Langkah 3: Purge udara dari selang kuning, nol-kan timbangan (tare), lalu isi perlahan sesuai total massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC split dengan muatan dasar 1.000 g (untuk pipa ≤5 m) dan tambahan 20 g/m, jika panjang pipa aktual adalah 12 m maka tambahan yang diperlukan adalah (12 − 5) × 20 = 140 g sehingga total pengisian tepat 1.140 g. Latihan: Berapa total muatan jika panjang pipa 18 m dengan tambahan 15 g/m?</p>
  <h4>Batas Cakupan</h4><p>Mengikuti spesifikasi umum pabrikan; tidak membahas pemodelan kerugian pipa (di luar cakupan seri). Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil akhir setelah vakum Bab 14 tuntas.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah purge udara di selang pengisian kuning sehingga udara langsung masuk merusak vakum 500 mikron.</p>
  </details>
  <details>
  <summary><h3>B. Pengisian cair versus pengisian uap untuk refrigeran campuran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kewajiban mengisi refrigeran zeotropik seri 400 dalam fase cair untuk mencegah fraksinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pengisian cair aman melalui sisi tekanan tinggi (saat unit mati) atau menggunakan throttling adaptor.</p>
  <h4>Poin bahasan</h4><p>Sifat fraksinasi R-410A/R-407C/R-404A bila diisi uap; bahaya cairan masuk langsung ke sisi isap kompresor yang berjalan; fungsi charging throttle/flasher.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksinasi = perubahan komposisi kimia refrigeran campuran akibat komponen volatil menguap lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa posisi tabung (tegak dengan dip tube atau terbalik untuk fase cair). Langkah 2: Saat sistem masih vakum/mati, masukkan cairan awal lewat port tekanan tinggi. Langkah 3: Jika perlu menambah saat kompresor berjalan, masukkan cairan sangat perlahan ke sisi isap lewat adaptor flasher.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi R-407C dalam fase uap dari tabung tegak menyebabkan komponen ber-titik didih rendah keluar lebih dulu sehingga sisa di tabung maupun isi AC memiliki komposisi berubah dan kehilangan kapasitas. Latihan: Sebutkan dua perbedaan prosedur pengisian antara R-32 (tunggal) dan R-407C (zeotropik).</p>
  <h4>Batas Cakupan</h4><p>Prosedur aman lintas jenis refrigeran umum. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan sifat zeotropik pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menumpahkan cairan refrigeran deras langsung ke port isap saat kompresor menyala hingga memicu benturan hidrolik.</p>
  </details>
  <details>
  <summary><h3>C. Penyetelan akhir metode Superheat untuk unit fixed orifice/kapiler</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyesuaian tipis muatan pada unit kapiler saat berat pabrik tidak diketahui atau tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung target superheat ideal berdasarkan suhu udara luar dan suhu bola basah dalam ruang.</p>
  <h4>Poin bahasan</h4><p>Pengaruh suhu ambien luar dan beban dalam ruang terhadap target SH; penggunaan tabel charging superheat; pengisian bertahap 30–50 g per langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Target SH = nilai superheat acuan yang berubah mengikuti T_wb,in dan T_db,out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan filter bersih, aliran udara normal, dan unit stabil 15 menit. Langkah 2: Ukur T_wb udara kembali dan T_db udara luar untuk membaca Target SH dari grafik pabrikan. Langkah 3: Tambah refrigeran sedikit demi sedikit jika SH aktual &gt; Target SH (atau tarik jika jauh lebih rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC kapiler, kondisi panas luar 35 °C dengan beban ruang normal lazim menghasilkan Target SH sekitar 6–8 K; jika aktual masih 15 K, tambah perlahan hingga masuk jendela ±2 K. Latihan: Mengapa menargetkan SH tetap 6 K pada hari dingin 22 °C bisa membuat unit kapiler menjadi overcharge?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi pengisian akhir. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan emas Bab 4 pada unit fixed orifice.</p>
  <h4>Kesalahan umum</h4><p>Mengisi refrigeran terus-menerus di malam dingin hingga pipa isap sedingin es tanpa memantau target SH.</p>
  </details>
  <details>
  <summary><h3>D. Penyetelan akhir metode Subcooling untuk unit TXV / EEV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyetelan presisi subcooling mengoptimalkan kapasitas kondenser dan mencegah flash gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rentang SC terhadap label pabrikan sambil memastikan SH tetap aman (4–8 K).</p>
  <h4>Poin bahasan</h4><p>Nilai target SC lazim 4–8 K (atau tertera di nameplate); stabilisasi 10–15 menit tiap penambahan kecil; cek silang arus kompresor dan ΔT_air.</p>
  <h4>Definisi &amp; notasi</h4><p>Nameplate target SC = nilai subcooling desain yang dicetak pabrikan di unit outdoor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan sistem stabil minimal 15 menit pada beban normal. Langkah 2: Hitung SC = T_sat,cond − T_liq. Langkah 3: Bandingkan terhadap target nameplate — tambah bertahap jika SC terlalu rendah, atau recovery sedikit bila SC terlalu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nameplate mencantumkan target SC = 7 K dan pembacaan aktual stabil di 3 K dengan SH = 6 K, penambahan sedikit refrigeran cair menaikkan SC ke 7 K tanpa mengganggu kestabilan SH yang dijaga TXV. Latihan: Mengapa SC pada unit TXV sangat sensitif terhadap kebersihan koil kondenser?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyetelan lapangan; bukan modifikasi bukaan katup TXV. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan emas Bab 4 pada unit TXV.</p>
  <h4>Kesalahan umum</h4><p>Mengutak-atik sekrup TXV terlebih dahulu saat subcooling rendah padahal unit hanya kurang sedikit muatan.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi akhir, pelepasan selang minim rugi, dan label servis</h3></summary>
  <p><strong>Catatan:</strong> Menutup pekerjaan pengisian dengan pencatatan lengkap guna memudahkan diagnosis masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melepas selang manifold dengan kehilangan minimal dan menempelkan tag riwayat muatan.</p>
  <h4>Poin bahasan</h4><p>Melepas selang tekanan tinggi dengan cepat memakai low-loss fitting; pemeriksaan akhir kebocoran pentil servis; pencatatan tanggal, jenis refrigeran, massa isi, SH, SC, dan arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Service tag = label riwayat servis yang ditempel di dalam panel unit outdoor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan semua parameter akhir (p_suc, p_dis, SH, SC, ΔT_air, arus) tercatat lengkap. Langkah 2: Lepas selang tekanan tinggi dan rendah dengan cepat agar refrigeran tak terbuang. Langkah 3: Uji gelembung pada pentil servis lalu pasang tutup kuningan ber-O-ring.</p>
  <h4>Contoh &amp; latihan</h4><p>Pencatatan data baseline saat unit sehat (mis. R-410A, 1,14 kg, SH 6,5 K, SC 7,0 K, ΔT_air 11,0 K, arus 6,2 A) menghemat separuh waktu diagnosis jika muncul keluhan dua tahun kemudian. Latihan: Rancang format kolom wajib untuk stiker servis unit AC komersial.</p>
  <h4>Batas Cakupan</h4><p>Praktik penjaminan mutu layanan. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke pencatatan baseline Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan lokasi kerja tanpa memasang ulang tutup pentil atau tanpa mencatat jumlah refrigeran yang ditambahkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gangguan Sistem Khusus: Defrost, Kompresor Inverter, dan Multi-Split</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip diagnosis dasar ke tiga varian sistem yang lazim ditemui teknisi modern.</p>
  <details>
  <summary><h3>A. Diagnosis kegagalan siklus defrost pada ruang pendingin (cold room)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tanda koil membeku padat akibat gagalnya pencairan bunga es otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pembekuan koil karena defrost gagal dari kurang refrigeran atau filter buntu.</p>
  <h4>Poin bahasan</h4><p>Defrost pemanas listrik vs hot-gas; timer/kontroler defrost; pemanas drainase (drain heater) mampet; sensor terminasi defrost bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Defrost termination = batas suhu (mis. 8–10 °C) saat siklus pemanasan dihentikan dan pendinginan dimulai kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi apakah es menutup seluruh sirip secara tebal merata dan meluap ke baki air. Langkah 2: Jalankan mode defrost manual dan periksa arus elemen pemanas (clamp meter). Langkah 3: Pastikan air lelehan mengalir lancar dan kipas berhenti selama defrost.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila drain heater tersumbat es, air lelehan defrost membeku kembali di lantai baki dan merembes hingga mengenai bilah kipas evaporator. Latihan: Mengapa kipas evaporator harus mati selama proses pemanasan defrost berlangsung?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis pengantar cold room; tidak membahas pemrograman timer digital. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Memperkaya diagnosis pembekuan koil Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan cold room kekurangan refrigeran setiap kali melihat koil membeku penuh es.</p>
  </details>
  <details>
  <summary><h3>B. Tantangan diagnosis SH dan SC pada unit kompresor inverter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa frekuensi berubah-ubah membuat angka tekanan dan arus tidak bisa dibaca dengan patokan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengunci sementara mode uji (test/forced-high mode) agar parameter termal dapat dibandingkan secara adil.</p>
  <h4>Poin bahasan</h4><p>Modulasi RPM kompresor dan bukaan EEV secara simultan; efek beban parsial pada arus rendah; penggunaan mode test run pabrikan untuk menyamakan frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Test run mode = mode pemaksaan kompresor berjalan pada kapasitas nominal tetap selama servis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Aktifkan mode test run / forced cooling sesuai manual unit jika tersedia. Langkah 2: Tunggu minimal 15–20 menit sampai frekuensi dan EEV stabil. Langkah 3: Catat SH, SC, dan arus pada kondisi uji tetap tersebut (jangan membandingkan saat inverter sedang melambat 30%).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AC inverter berbeban ringan, tekanan isap normal dapat tampak jauh lebih tinggi (mis. 10 bar g pada R-410A) dan arus hanya 35% RLA semata karena putaran kompresor memang diturunkan sistem kontrol. Latihan: Mengapa mengisi refrigeran pada unit inverter tanpa mengunci kapasitas atau menimbang muatan sangat rawan overcharge?</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar; logika kontrol inverter detail ada di Buku 54. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah diagnosis tekanan pada unit modern.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan arus AC inverter yang sedang di frekuensi 30 Hz terhadap angka RLA beban penuh di nameplate.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis dasar sistem multi-split dan VRF (indikasi awal)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gejala kebocoran, pipa tertukar, atau salah alamat unit indoor pada sistem banyak cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gangguan lokal satu unit indoor dari gangguan sistem outdoor bersama.</p>
  <h4>Poin bahasan</h4><p>Uji isolasi satu unit indoor; pemeriksaan apakah pipa komunikasi/pipa refrigeran tertukar; penelusuran suhu pipa tiap cabang distributor.</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-piping = kesalahan tukar pemasangan pipa refrigeran atau kabel kontrol antar dua unit indoor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Matikan semua unit indoor kecuali satu unit yang dikeluhkan untuk menguji responsnya. Langkah 2: Raba suhu pipa isap unit tersebut untuk memastikan refrigeran mengalir sesuai perintah. Langkah 3: Jika unit lain ikut dingin, periksa cross-piping atau EEV bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada instalasi multi-split baru, kabel kontrol unit A yang tertukar dengan pipa unit B menyebabkan unit A tidak dingin saat dinyalakan sendiri sementara unit B malah membeku. Latihan: Sebutkan satu cara cepat membuktikan tidak ada cross-wiring pada instalasi 3-unit indoor.</p>
  <h4>Batas Cakupan</h4><p>Indikasi awal tingkat lapangan; pemrograman alamat VRF berada di Buku 54. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghormati batas cakupan buku.</p>
  <h4>Kesalahan umum</h4><p>Menambah refrigeran pada sistem multi-split ketika hanya satu unit indoor yang mengalami keluhan kurang dingin.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan pompa air dingin dan aliran evaporator pada chiller kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan peran pompa air dingin chiller terhadap blower udara pada AC split.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi aliran air kurang (low flow) dari lonjakan ΔT air dingin dan trip anti-freeze.</p>
  <h4>Poin bahasan</h4><p>Pola ΔT_chw normal (5–6 K); lonjakan ΔT_chw &gt; 8 K tanda strainer buntu atau pompa lemah; penurunan p_suc dan risiko beku penukar kalor pelat (PHE).</p>
  <h4>Definisi &amp; notasi</h4><p>PHE = Plate Heat Exchanger (penukar kalor pelat brazed yang sangat sensitif terhadap pembekuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu air dingin masuk dan keluar chiller (ΔT_chw). Langkah 2: Periksa perbedaan tekanan strainer dan katup isolasi pompa. Langkah 3: Verifikasi aliran air sebelum mengubah setelan refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Strainer yang tersumbat kerak memotong aliran air hingga ΔT_chw naik dari 5 K ke 10 K; akibatnya suhu air keluar jatuh mendekati 0 °C dan memicu trip proteksi beku meski refrigeran sehat penuh. Latihan: Mengapa evaporator PHE jauh lebih rentan pecah saat beku dibanding evaporator shell-and-tube?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis antarmuka air pengantar. Rujukan: McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip airflow Bab 9 ke sisi fluida cair.</p>
  <h4>Kesalahan umum</h4><p>Melepas sensor anti-freeze chiller karena terus trip akibat strainer buntu.</p>
  </details>
  <details>
  <summary><h3>E. Pola gangguan musiman dan lingkungan korosif pesisir</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pengaruh udara laut bergaram, kelembapan tinggi, dan hujan deras terhadap keandalan unit outdoor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan titik pemeriksaan pencegahan korosi dini pada lokasi pesisir tropis.</p>
  <h4>Poin bahasan</h4><p>Korosi galvanik dan degradasi sirip aluminium dekat pantai; kerusakan isolasi kabel akibat tikus/hujan; penumpukan debu semen atau minyak dapur di sekitar outdoor.</p>
  <h4>Definisi &amp; notasi</h4><p>Coil coating = lapisan pelindung anti-korosi (epoxy/blue fin/gold fin) pada sirip koil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Inspeksi ujung sirip dan pipa tembaga bagian bawah unit luar untuk bintik korosi hijau/putih. Langkah 2: Periksa kondisi seal kotak listrik dan isolasi pipa terhadap masuknya air hujan. Langkah 3: Jadwalkan pembilasan air tawar lebih sering di area dekat pantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit AC tanpa lapisan anti-korosi yang dipasang 500 m dari garis pantai dapat mengalami kebocoran mikro pada U-bend koil kondenser hanya dalam 2–3 tahun akibat korosi garam. Latihan: Mengapa unit outdoor di belakang restoran cepat kotor meski tidak dekat jalan raya?</p>
  <h4>Batas Cakupan</h4><p>Konteks lingkungan operasional lapangan. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemeliharaan preventif.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit outdoor berkerak lemak dapur atau garam tanpa jadwal bilas berkala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penanganan Refrigeran Aman, Recovery, dan Kepatuhan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan etika dan protokol keselamatan penanganan refrigeran bertekanan serta pencegahan emisi ke atmosfer.</p>
  <details>
  <summary><h3>A. Prinsip dasar recovery dan larangan melepas refrigeran (venting)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak lingkungan pelepasan refrigeran sintetis (GWP tinggi) dan kewajiban penarikan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan alur penarikan refrigeran ke tabung recovery tanpa mencampurkan jenis fluida.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi ODP dan GWP singkat (rincian pemilihan di Buku 50); metode recovery uap vs cair (push-pull); pemisahan tabung khusus per jenis refrigeran.</p>
  <h4>Definisi &amp; notasi</h4><p>Recovery cylinder = tabung baja bersertifikasi ganda (katup merah cair &amp; biru uap) khusus refrigeran tarikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan tabung recovery bersih dan khusus untuk jenis refrigeran yang sama. Langkah 2: Letakkan tabung di atas timbangan digital untuk membatasi pengisian maksimal 80% kapasitas cairan. Langkah 3: Jalankan mesin recovery hingga tekanan unit mencapai batas vakum rendah sesuai aturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi tabung recovery hingga 100% penuh cairan tidak menyisakan ruang ekspansi uap; bila tabung diletakkan di bak mobil terbuka di siang terik, tekanan dapat melonjak ekstrem dan memicu katup pengaman. Latihan: Mengapa mencampur R-22 dan R-410A dalam satu tabung merusak nilai daur ulang keduanya?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prosedur aman lapangan; pemilihan refrigeran masa depan berada di Buku 50. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjaga keselarasan keselamatan dari Bab 1 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabung bekas sekali pakai (disposable cylinder) untuk menampung hasil recovery bertekanan.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan khusus refrigeran mudah terbakar ringan (A2L seperti R-32)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah tambahan keamanan untuk menghindari sumber penyalaan pada unit R-32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat alat servis yang kompatibel dengan kelas keselamatan A2L.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi ASHRAE A2L (toksisitas rendah, mudah terbakar ringan); batas konsentrasi mudah terbakar bawah (LFL); penggunaan mesin recovery dan pompa vakum spark-free (A2L-rated).</p>
  <h4>Definisi &amp; notasi</h4><p>A2L = kelas keselamatan refrigeran ASHRAE 34; LFL = Lower Flammability Limit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan ventilasi ruangan sangat baik dan jauhkan sumber percikan api. Langkah 2: Gunakan peralatan recovery dan vakum bersertifikasi A2L (bebas percikan listrik). Langkah 3: Pastikan tidak ada sisa kantong uap R-32 sebelum pekerjaan panas dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa vakum atau mesin recovery lama tanpa fitur spark-free dapat memercikkan bunga api di sakelar internal saat menyedot uap R-32 yang bocor. Latihan: Mengapa pendeteksi kebocoran elektronik untuk R-32 harus terverifikasi mendukung refrigeran A2L?</p>
  <h4>Batas Cakupan</h4><p>Panduan keselamatan pengantar; regulasi lokal wajib dipatuhi. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesadaran keselamatan pada unit modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap R-32 sama persis perilakunya dengan R-410A tanpa mematuhi syarat alat bebas percikan api.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur penanganan tabung bertekanan dan penyimpanan aman</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan pengangkutan, pengikatan, dan batas suhu penyimpanan tabung refrigeran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari bahaya ledakan atau kerusakan katup akibat tabung jatuh dan panas matahari langsung.</p>
  <h4>Poin bahasan</h4><p>Pengikatan tegak saat diangkut; pemasangan tutup pelindung katup; batas suhu penyimpanan (&lt;50 °C); pemeriksaan tanggal uji hidrostatik tabung recovery.</p>
  <h4>Definisi &amp; notasi</h4><p>Hydrostatic test = uji berkala ketahanan tekanan tabung baja (biasanya tiap 5 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pasang tutup pengaman ulir setiap kali tabung dipindahkan. Langkah 2: Ikat tabung dengan tali penahan di posisi tegak di kendaraan. Langkah 3: Simpan di area berventilasi teduh jauh dari api dan sinar matahari langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabung refrigeran yang terguling dan mematahkan leher katupnya dapat meluncur seperti roket akibat semburan tekanan puluhan bar. Latihan: Mengapa tabung refrigeran tidak boleh dipanaskan dengan api las untuk mempercepat pengisian?</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan dasar K3. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Mencegah kecelakaan kerja di seluruh prosedur servis.</p>
  <h4>Kesalahan umum</h4><p>Menaruh tabung refrigeran di dalam bagasi mobil tertutup yang terparkir di bawah terik matahari siang.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan limbah oli bekas dan filter-drier terkontaminasi asam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur aman membuang oli kompresor terbakar dan menjaga kulit dari paparan bahan korosif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan oli layak pakai dari oli asam tercemar pasca-burnout.</p>
  <h4>Poin bahasan</h4><p>Bahaya kontak kulit dengan oli asam (POE pasca-burnout); penggunaan sarung tangan nitril; penampungan dalam jerigen tertutup berlabel B3.</p>
  <h4>Definisi &amp; notasi</h4><p>Acid test kit = kit uji cepat keasaman oli kompresor untuk menentukan risiko burnout lanjutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Gunakan sarung tangan nitril dan kacamata saat menguras oli kompresor yang terbakar. Langkah 2: Lakukan uji keasaman menggunakan acid test kit bila ada indikasi bau hangus. Langkah 3: Kumpulkan oli dan filter-drier bekas ke wadah limbah B3 berlabel sesuai peraturan.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli dari kompresor burnout mengandung asam kuat yang bila tertinggal di dalam pipa akan merusak lapisan isolator tembaga kompresor pengganti dalam beberapa bulan. Latihan: Apa dua tindakan wajib sebelum memasang kompresor baru pasca-burnout?</p>
  <h4>Batas Cakupan</h4><p>Panduan K3 dan lingkungan pengantar. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kerusakan elektrikal Bab 12 dengan pembersihan sistem.</p>
  <h4>Kesalahan umum</h4><p>Membuang oli kompresor bekas ke saluran pembuangan air umum.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa keselamatan akhir sebelum meninggalkan lokasi kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyusun verifikasi 5 menit terakhir agar seluruh pengaman aktif dan area aman bagi pengguna gedung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada alat tertinggal, panel tertutup rapat, dan tutup servis terpasang kuat.</p>
  <h4>Poin bahasan</h4><p>Penutupan panel listrik; pemasangan tutup pentil servis; pengecekan bunyi getaran abnormal; pembersihan area kerja dan serah terima laporan.</p>
  <h4>Definisi &amp; notasi</h4><p>Handover checklist = daftar serah terima akhir pasca-pekerjaan servis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan seluruh sekrup panel outdoor/indoor terpasang rapat dan aliran drainase tidak tertekuk. Langkah 2: Periksa stabilitas unit selama 5–10 menit terakhir setelah penutup terpasang. Langkah 3: Serahkan catatan pembacaan akhir (SH, SC, ΔT_air, arus) kepada pengelola fasilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sering kali pemasangan ulang pelindung bodi outdoor menurunkan sedikit suhu kerja atau memicu bunyi getaran baru bila baut kurang kencang — verifikasi akhir memastikan masalah tuntas tanpa kunjungan ulang. Latihan: Buat 5 poin daftar serah terima standar untuk layanan pemeliharaan AC.</p>
  <h4>Batas Cakupan</h4><p>Menutup aspek keselamatan dan etika servis. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penutup pada studi kasus Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan panel listrik terbuka atau kabel sensor menggantung setelah pekerjaan selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Pengantar: Analisis Data Lapangan Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menyusun diagnosis mandiri menggunakan enam skenario data pengukuran lapangan yang berbeda.</p>
  <details>
  <summary><h3>A. Studi kasus 1: AC split R-410A kurang dingin di ruang kantor</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus klasik kekurangan refrigeran dengan data p_suc, p_dis, SH, SC, dan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kesimpulan penyebab tunggal dan urutan pemulihan dari lembar data lapangan.</p>
  <h4>Poin bahasan</h4><p>Data ukur: T_amb 33 °C, T_sat,evap −2,0 °C, T_suc 14,0 °C (SH 16,0 K), T_sat,cond 41,0 °C, T_liq 39,5 °C (SC 1,5 K), ΔT_air 6 K, arus 78% RLA.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnosis diferensial = membandingkan hipotesis undercharge vs sumbatan pipa cair.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pastikan koil dan filter bersih (data menunjukkan normal). Langkah 2: Evaluasi pasangan SH = 16,0 K (tinggi) dan SC = 1,5 K (rendah). Langkah 3: Simpulkan kurang refrigeran (bukan sumbatan karena SC rendah) lalu lanjutkan ke cari bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan SH tinggi + SC rendah + arus rendah mengeliminasi sumbatan filter-drier dan koil kotor. Langkah benar: recovery, cari bocor dengan nitrogen/elektronik, vakum ≤500 mikron, isi dengan timbangan. Latihan: Bagaimana keputusan Anda berubah jika SC terbaca 12,0 K?</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4, 5, 13, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan top-up tanpa pernah mencari titik kebocoran di flare fitting.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: AC unit atap (rooftop) trip tekanan tinggi saat siang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan overcharge versus koil kondenser kotor menggunakan data CTD dan subcooling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan korektif tercepat dan paling aman saat alarm HPS aktif berulang.</p>
  <h4>Poin bahasan</h4><p>Data ukur: T_amb 33 °C, T_sat,cond 55 °C (p_dis_abs 3.380 kPa, CR 3,71), T_liq 47 °C (SC 8 K), arus 118% RLA, sirip belakang penuh debu berminyak.</p>
  <h4>Definisi &amp; notasi</h4><p>CTD = 55 − 33 = 22 K (jauh di atas batas normal 10–15 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Cek nilai CTD = 22 K dan inspeksi fisik sirip kondenser. Langkah 2: Perhatikan SC normal (8 K) sementara T_liq tinggi (47 °C). Langkah 3: Bersihkan koil terlebih dahulu sebelum menyentuh muatan refrigeran.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pencucian koil dan perbaikan sirkulasi udara, CTD turun menjadi 12 K, CR kembali ke 3,00, dan arus turun normal tanpa kehilangan satu gram pun refrigeran. Latihan: Apa tanda tambahan bila kasus ini ternyata murni overcharge bukan koil kotor?</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6, 7, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Membuang sebagian refrigeran saat koil masih kotor untuk memaksa tekanan turun.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Cold room suhu turun lambat meski baru diisi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak udara/NCG dan sumbatan filter-drier pasca-perbaikan tergesa-gesa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bukti kuat adanya penyumbatan parsial dan kelembapan di sistem TXV.</p>
  <h4>Poin bahasan</h4><p>Data ukur: T_sat,evap −12 °C, SH 18 K, T_sat,cond 48 °C, T_liq 35 °C (SC 13 K), ΔT lintas filter-drier 6 K, sight glass bergelembung.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT_drier = 6 K (bukti langsung flashing akibat hambatan mekanis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Amati pasangan SH tinggi (18 K) + SC tinggi (13 K). Langkah 2: Verifikasi beda suhu di kedua sisi filter-drier (6 K). Langkah 3: Simpulkan filter-drier tersumbat — gelembung sight glass hilir merupakan flash gas lokal, bukan kurang muatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila teknisi terdorong menambah refrigeran karena melihat sight glass bergelembung, tekanan buang akan melonjak ekstrem. Solusi tepat adalah recovery, ganti filter-drier, uji vakum ≤500 mikron, dan isi ulang tepat. Latihan: Mengapa standing pressure test juga disarankan bila curiga ada udara NCG?</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6, 8, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hilangnya gelembung sight glass sebagai satu-satunya acuan pengisian.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: Evaporator membeku penuh menjadi blok es berulang</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri rangkaian kegagalan sederhana dari debu blower hingga kapasitor kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan masalah aliran udara dari gangguan sirkuit refrigeran.</p>
  <h4>Poin bahasan</h4><p>Data ukur: p_suc rendah (T_sat −4 °C), SH 1,5 K, ΔT_air 15 K, blower terdengar pelan dan penuh debu lembap.</p>
  <h4>Definisi &amp; notasi</h4><p>Low airflow = penyebab utama SH rendah + ΔT_air tinggi + es menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Matikan pendinginan agar es mencair alami tanpa benda tajam. Langkah 2: Bersihkan filter, koil, dan roda blower serta uji kapasitor kipas indoor. Langkah 3: Ukur ulang p_suc, SH, dan ΔT_air setelah aliran udara kembali normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah blower dibersihkan dan kapasitor kipas lemah diganti, laju udara naik kembali sehingga T_sat,evap naik ke +4 °C, SH pulih ke 6,5 K, dan ΔT_air turun sehat ke 11,0 K. Latihan: Mengapa kasus ini tidak pernah memerlukan penambahan refrigeran?</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2, 9, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menambah refrigeran pada koil beku hingga cairan mengalir masuk merusak kompresor saat es nanti mencair.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 5: Kompresor hidup normal tetapi ruangan tidak dingin sama sekali</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua kemungkinan besar: kehilangan kompresi internal vs TXV macet/katup pintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data arus listrik dan rasio kompresi absolut untuk mengisolasi kerusakan.</p>
  <h4>Poin bahasan</h4><p>Data ukur: T_amb 32 °C, p_suc tinggi (11,5 bar g), p_dis rendah (16,5 bar g), arus 55% RLA, ΔT_air 2 K, CR absolut sangat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Low CR + low amps = ciri khas kompresor lemah pompa atau kebocoran pintasan internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung rasio kompresi absolut (CR = 17,5 / 12,5 = 1,40 — terlalu rendah). Langkah 2: Pastikan bukan reversing valve bocor (jika heat pump) dengan uji 4-pipa. Langkah 3: Lakukan equalization test untuk mengonfirmasi katup kompresor bocor internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan arus 55% RLA membuktikan motor berputar tanpa beban pemampatan berarti. Mengisi refrigeran hanya akan membuang biaya tanpa memperbaiki beda tekanan. Latihan: Sebutkan satu alasan mengapa penggantian kompresor harus selalu diikuti penggantian filter-drier.</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: Stoecker (1998).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan penggantian kompresor tanpa memeriksa kemungkinan bocor internal pada reversing valve.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus 6: Chiller kecil trip anti-freeze akibat low water flow</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sumbatan strainer air dingin dari kekurangan muatan refrigeran pada evaporator PHE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan urutan verifikasi hidrolik sebelum menyentuh sirkuit refrigeran chiller.</p>
  <h4>Poin bahasan</h4><p>Data ukur: ΔT_chw 10 K (normal 5 K), p_suc turun, T_chw,out 1,5 °C, alarm anti-freeze aktif, strainer kotor berkerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Low water flow = berkurangnya debit air dingin melalui evaporator PHE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ukur suhu air masuk dan keluar chiller (ΔT_chw = 10 K terlalu besar). Langkah 2: Periksa diferensial tekanan dan bersihkan strainer Y-type. Langkah 3: Uji ulang ΔT_chw dan kestabilan p_suc sebelum menilai muatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah strainer dibersihkan, debit air pulih sehingga ΔT_chw kembali 5 K, T_chw,out naik aman ke 6,5 °C, dan alarm anti-freeze berhenti permanen tanpa menambah refrigeran. Latihan: Mengapa menonaktifkan sensor anti-freeze pada evaporator PHE bisa langsung memecahkan pelat dalamnya?</p>
  <h4>Batas Cakupan</h4><p>Skenario edukasi terstruktur. Rujukan: McQuiston, Parker &amp; Spitler (2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16 (chiller kecil) dengan metodologi diagnosis Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan setpoint T_chw atau melepas proteksi anti-freeze saat aliran air sebenarnya terhambat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Praktik Diagnostik dan Daftar Periksa Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh disiplin pengukuran, pola pikir, dan standar layanan menjadi panduan siap pakai.</p>
  <details>
  <summary><h3>A. Ringkasan alur pohon keputusan dari keluhan ke tindakan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua bab menjadi satu bagan alur logis yang dapat diikuti teknisi dalam 5 menit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan urutan paling hemat waktu dan paling rendah risiko dari gejala umum.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: Aliran udara &amp; listrik dasar; Tahap 2: Baca P–T dan hitung SH/SC; Tahap 3: Terapkan matriks kuadran; Tahap 4: Konfirmasi dengan CTD/ΔT_drier/CR; Tahap 5: Perbaikan + vakum + timbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision tree = pohon keputusan diagnostik berbasis bukti terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Jangan pernah memasang selang sebelum memastikan aliran udara dan daya listrik sehat. Langkah 2: Gunakan SH untuk unit kapiler dan SC untuk unit TXV. Langkah 3: Selalu konfirmasi satu hipotesis dengan minimal dua tanda independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengikuti pohon keputusan lima tahap mencegah &gt;80% kesalahan layanan umum seperti top-up berulang, overcharge saat koil kotor, dan penggantian kompresor yang masih bagus. Latihan: Uji pohon keputusan tersebut pada satu kasus gabungan baru pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Sintesis seluruh buku. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh Bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap verifikasi sisi udara dan elektrikal karena ingin segera memasang manifold.</p>
  </details>
  <details>
  <summary><h3>B. Lima jebakan pengukuran lapangan paling sering memicu salah diagnosa</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti lima kesalahan teknis halus yang merusak keakuratan angka SH dan SC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan baca skala, posisi sensor, non-steady state, unit zeotropik, dan tekanan gauge.</p>
  <h4>Poin bahasan</h4><p>1) Membaca CR pakai gauge; 2) Memakai T_bubble untuk SH zeotropik; 3) Menjepit sensor tanpa isolasi; 4) Membaca saat baru nyala 2 menit; 5) Menebak vakum tanpa micron gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>Measurement bias = penyimpangan sistematis pembacaan alat yang mengarahkan ke kesimpulan salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Audit ulang metode pemasangan sensor dan jenis refrigeran yang dipilih di aplikasi. Langkah 2: Pastikan sistem stabil minimal 10–15 menit. Langkah 3: Catat setiap konversi satuan gauge→absolut secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap satu dari lima jebakan ini mampu menggeser perhitungan SH/SC lebih dari 3–5 K — cukup untuk membalik keputusan dari kurang muatan menjadi normal atau sebaliknya. Latihan: Sebutkan koreksi praktis untuk masing-masing dari lima jebakan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan kualitas data pengukuran. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 2, 3, dan 4.</p>
  <h4>Kesalahan umum</h4><p>Terlalu percaya pada angka layar digital tanpa memeriksa apakah probe sudah terpasang benar di pipa.</p>
  </details>
  <details>
  <summary><h3>C. Lembar pencatatan data standar (diagnostic log sheet)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan struktur data wajib untuk memantau kesehatan aset pendinginan dari tahun ke tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi seluruh parameter dasar unit agar tren degradasi terdeteksi sebelum terjadi breakdown.</p>
  <h4>Poin bahasan</h4><p>Identitas unit &amp; refrigeran; kondisi udara (T_amb, T_ret, T_sup, ΔT_air); sisi refrigeran (p_suc, p_dis, T_suc, T_liq, SH, SC, T_dis); sisi listrik (V, I vs RLA); catatan layanan &amp; vakum.</p>
  <h4>Definisi &amp; notasi</h4><p>Trend monitoring = pembandingan data layanan berkala untuk mendeteksi kebocoran atau fouling dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Isi lembar log setiap kali selesai servis berkala atau perbaikan besar. Langkah 2: Bandingkan nilai terbaru dengan rekaman baseline sebelumnya. Langkah 3: Tandai setiap pergeseran SH &gt; +3 K, CTD &gt; +3 K, atau arus &gt; +10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan SC perlahan dari 7,0 K → 5,5 K → 3,8 K selama tiga kunjungan enam bulanan mengungkap kebocoran mikro jauh sebelum ruangan terasa panas. Latihan: Rancang kartu log digital ringkas berbasis 12 kolom kunci.</p>
  <h4>Batas Cakupan</h4><p>Standar dokumentasi operasional. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemeliharaan rutin dengan keandalan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hasil pemeriksaan hanya di ingatan teknisi tanpa dokumentasi tertulis bagi pemilik unit.</p>
  </details>
  <details>
  <summary><h3>D. Batas kompetensi teknis dan kapan eskalasi spesialis diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan garis tegas antara pemeliharaan diagnostik dasar dan pekerjaan desain/rekayasa lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi yang harus dialihkan ke insinyur desain atau teknisi elektronika/las tersertifikasi.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan brazing/pengelasan pipa; penggantian desain kapasitas katup TXV (Buku 52); perbaikan papan kontroler inverter (Buku 54); retrofit refrigeran alternatif (Buku 50); insiden kebocoran A2L/amonia besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Escalation boundary = batas kewenangan aman berdasarkan kompetensi dan sertifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Identifikasi apakah masalah berupa gejala operasi sementara atau cacat desain permanen. Langkah 2: Evaluasi risiko keselamatan kerja (tekanan, gas beracun/flammable, tegangan tinggi DC). Langkah 3: Serahkan kepada spesialis bersertifikasi lengkap dengan lembar data ukur diagnostik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyerahkan lembar log lengkap (p_suc, p_dis, SH, SC, ΔT_air, arus) kepada tim spesialis memangkas biaya inspeksi ulang dan mempercepat penyelesaian akar masalah. Latihan: Buat kriteria eskalasi 4 poin untuk tim teknisi gedung.</p>
  <h4>Batas Cakupan</h4><p>Menutup cakupan etis dan teknis buku. Rujukan: Silberstein et al. (2021).</p>
  <h4>Keterkaitan</h4><p>Selaras dengan rujukan lintas Buku 50, 52, dan 54.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan modifikasi sirkuit atau perbaikan PCB tegangan tinggi di luar pelatihan dan sertifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Arah pengembangan keterampilan teknisi diagnostik masa depan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau peran sensor nirkabel, analitik data cloud, dan refrigeran rendah-GWP terhadap profesi layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pemahaman termodinamika dasar (SH, SC, P–T) tetap menjadi inti meski alat makin cerdas.</p>
  <h4>Poin bahasan</h4><p>Manifold dan probe Bluetooth terintegrasi; analitik pemeliharaan prediktif berbasis tren SH/SC; transisi ke refrigeran A2L/alami; pentingnya ketelitian manual dan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Predictive diagnostics = pendeteksian dini penyimpangan kinerja menggunakan tren data kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Kuasai perhitungan manual P–T, SH, SC, dan CR sebelum bergantung pada aplikasi otomatis. Langkah 2: Adopsi alat digital nirkabel untuk meningkatkan presisi pencatatan dan pelaporan. Langkah 3: Perbarui sertifikasi keselamatan untuk refrigeran baru (A2L).</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi pintar mampu menghitung SH secara instan dalam 0,1 detik, tetapi hanya teknisi yang memahami termodinamika siklus yang mampu mendeteksi kapan sensor itu sendiri dipasang keliru atau kapan sumbatan filter-drier menyamar sebagai kurang refrigeran. Latihan: Susun rencana belajar 3 bulan untuk menguasai penuh perangkat diagnostik digital dan uji vakum mikron.</p>
  <h4>Batas Cakupan</h4><p>Sintesis penutup buku; tidak memprediksi produk dagang tertentu. Rujukan: ASHRAE (2021).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 58 secara tuntas dan bersiap menuju buku berikutnya dalam rumpun Refrigerasi dan Tata Udara.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alat serba otomatis menghilangkan kebutuhan memahami fisika dasar tekanan–temperatur.</p>
  </details>
</details>
