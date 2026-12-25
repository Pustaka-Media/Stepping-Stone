<h1>Arc Flash: Energi Insiden, Boundary, dan NFPA 70E</h1>

<p><strong>Catatan:</strong> Blueprint Produksi Ebook Bidang 04 (KELISTRIKAN) — Cabang Instalasi, Proteksi, dan Keselamatan Listrik, Rumpun K3 Kelistrikan dan Bahaya Arc Flash (Buku 17).</p>

<p><strong>Batas Cakupan:</strong> Mekanisme terbentuknya busur api listrik (arc flash) dan arc blast; model perhitungan empiris IEEE Std 1584-2018 (lima konfigurasi elektroda VCB, VCBB, HCB, VOA, HOA, faktor variasi arus, faktor koreksi ukuran kotak CF, dan interpolasi tegangan); energi insiden (cal/cm² dan J/cm²); Arc Flash Boundary (AFB) serta batas kejut (LAB/RAB); estimasi tegangan di atas 15 kV (Persamaan Lee) dan sistem DC; persyaratan operasional NFPA 70E-2024 (ESWC, EEWP, penilaian risiko, pelabelan, siklus 5 tahunan) dan rekayasa mitigasi. TIDAK membahas fisiologi kejut/fibrilasi lengkap (dibahas di Buku 16) dan TIDAK membahas katalog serta standar uji APD/pakaian arc-rated (dibahas di Buku 19, rumpun K3 Kelistrikan dan Bahaya Arc Flash).</p>

<h2>Daftar Sumber Utama</h2>
<ul>
  <li><strong>IEEE Std 1584-2018:</strong> IEEE (2018). IEEE Std 1584-2018 — IEEE Guide for Performing Arc-Flash Hazard Calculations (Overview). Tautan: <a href="https://r7.ieee.org/sas-pesias/wp-content/uploads/sites/47/2020/02/Introduction-to-the-2018-Edition-of-IEEE-1584.pdf">https://r7.ieee.org/sas-pesias/wp-content/uploads/sites/47/2020/02/Introduction-to-the-2018-Edition-of-IEEE-1584.pdf</a></li>
  <li><strong>NFPA 70E-2024:</strong> NFPA (2024). NFPA 70E-2024 — Standard for Electrical Safety in the Workplace (Selection Tables). Tautan: <a href="https://ehs.media.uconn.edu/wp-content/uploads/sites/3238/2025/04/2024-NFPA-70E-Tables-Accessible-1.pdf">https://ehs.media.uconn.edu/wp-content/uploads/sites/3238/2025/04/2024-NFPA-70E-Tables-Accessible-1.pdf</a></li>
  <li><strong>IEEE 1584-2018 Calculation Guide:</strong> Maplesoft / IEEE (2018). Arc Flash Calculation (IEEE 1584-2018) Step-by-Step Guide. Tautan: <a href="https://www.maplesoft.com/applications/download.aspx?id=155119/AcrFlashCalculation_IEE1584-2018_final.pdf">https://www.maplesoft.com/applications/download.aspx?id=155119/AcrFlashCalculation_IEE1584-2018_final.pdf</a></li>
  <li><strong>Ralph H. Lee (1982):</strong> Lee, R. H. (1982). The Other Electrical Hazard: Electric Arc Blast Burns. IEEE Transactions on Industry Applications, IA-18(3), 246–251.</li>
  <li><strong>Doan (2010) / Stokes &amp; Oppenlander (1991):</strong> Doan, D. R. (2010). Arc Flash Calculations for Exposures to DC Systems. IEEE Transactions on Industry Applications, 46(6), 2299–2302; Stokes, A. D., & Oppenlander, W. T. (1991). Electric arcs in open air. J. Phys. D: Appl. Phys., 24(1), 26–35.</li>
  <li><strong>NFPA 70E-2024 Training Guide:</strong> Electrical Association (2024). 2024 NFPA 70E Safety Training Summary. Tautan: <a href="https://www.electricalassociation.com/common/Uploaded%20files/PowerPoints/PowerPoint%2070E%202024-reformatted-video.pdf">https://www.electricalassociation.com/common/Uploaded%20files/PowerPoints/PowerPoint%2070E%202024-reformatted-video.pdf</a></li>
  <li><strong>SNI 0225:2011 (PUIL 2011):</strong> BSN / Ditjen Gatrik ESDM (2011). SNI 0225:2011 (PUIL 2011) — Persyaratan Umum Instalasi Listrik. Tautan: <a href="https://indonesiakompeten.com/wp-content/uploads/2025/01/102-PUIL-2011rev-1.pdf">https://indonesiakompeten.com/wp-content/uploads/2025/01/102-PUIL-2011rev-1.pdf</a></li>
  <li><strong>Permenaker RI No. 12 Tahun 2015:</strong> Kementerian Ketenagakerjaan RI (2015). Peraturan Menteri Ketenagakerjaan No. 12 Tahun 2015 tentang K3 Listrik di Tempat Kerja.</li>
</ul>

<h2>Daftar Bab Buku 17</h2>

<details>
<summary><h2>Bab 1: Peta Bahaya Arc Flash dan Batas Cakupan Standar</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedakan bahaya busur api listrik (arc flash) dari kejut listrik dan arc blast, memetakan kerangka regulasi NFPA 70E-2024 serta IEEE Std 1584-2018, dan menegaskan batas cakupan terhadap Buku 16 dan Buku 19.</p>
  <details>
  <summary><h3>A. Perbedaan fundamental kejut listrik, arc flash, dan arc blast</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tiga mode bahaya utama pada instalasi bertegangan (kejut, busur api termal, dan ledakan tekanan) beserta besaran fisika penentunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejut listrik terjadi ketika arus mengalir menembus jaringan tubuh melalui kontak langsung atau tak langsung (Sumber: NFPA 70E-2024).</li>
    <li>Arc flash adalah pelepasan energi radiasi dan konveksi intens dari plasma busur udara yang memicu luka bakar termal (Sumber: IEEE Std 1584-2018).</li>
    <li>Arc blast adalah gelombang kejut tekanan, lontaran logam cair, dan impuls akustik akibat ekspansi udara mendadak (Sumber: NFPA 70E-2024).</li>
    <li>Ambang luka bakar derajat dua yang dirujuk dalam pemetaan batas busur adalah 1,2 cal/cm² atau 5,0 J/cm² pada kulit terbuka (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi insiden $E$ dinyatakan dalam $\text{cal/cm}^2$ atau $\text{J/cm}^2$, dengan faktor konversi tepat $1\text{ cal/cm}^2 = 4{,}184\text{ J/cm}^2$. Arus kejut diukur dalam mA, sedangkan energi busur melibatkan arus gangguan hubung singkat $I_{bf}$ dalam kA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan konversi energi insiden adalah $E_{\text{J}} = 4{,}184 \times E_{\text{cal}}$. Prosedur identifikasi bahaya memisahkan evaluasi jarak kejut (Limited/Restricted Approach) dari evaluasi batas termal (Arc Flash Boundary).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah studi menghasilkan energi insiden $E = 8{,}5\text{ cal/cm}^2$ pada jarak kerja 455 mm. Dalam satuan SI: $E_{\text{J}} = 8{,}5 \times 4{,}184 = 35{,}56\text{ J/cm}^2$, yaitu $7{,}1\times$ di atas ambang luka bakar $5{,}0\text{ J/cm}^2$. Latihan 1.1: Konversikan energi insiden $14{,}2\text{ cal/cm}^2$ ke $\text{J/cm}^2$ dan hitung rasionya terhadap ambang luka bakar derajat dua $5{,}0\text{ J/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi bahaya harus menyebut ketiga komponen (kejut, arc flash, arc blast) terpisah; ambang acuan luka bakar derajat dua adalah $1{,}2\text{ cal/cm}^2$ ($5{,}0\text{ J/cm}^2$) untuk durasi paparan singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan fondasi fisiologi kejut pada Buku 16 dengan fokus pemodelan energi insiden pada Bab 4 dan analisis tekanan arc blast pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem tegangan rendah 400 V bebas bahaya arc flash karena arus kejut kecil atau menilai jarak aman hanya dari aturan tegangan kejut.</p>
  </details>
  <details>
  <summary><h3>B. Posisi Buku 17 terhadap Buku 16 (fisiologi kejut) dan Buku 19 (APD)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: SNI 0225:2011 (PUIL 2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan batas materi Buku 17 agar tumpang tindih dengan buku fisiologi kejut dan katalog alat pelindung diri tetap terkendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 16 menguraikan kurva IEC 60479-1, ambang let-go, fibrilasi ventrikel, dan tegangan langkah-sentuh (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Buku 17 berfokus pada mekanisme busur api, perhitungan IEEE Std 1584-2018, energi insiden, AFB, dan persyaratan administratif NFPA 70E-2024 (Sumber: NFPA 70E-2024).</li>
    <li>Pemilihan spesifikasi garmen arc-rated, rating ATPV/EBT, dan pemeliharaan APD dibahas khusus pada Buku 19 (Sumber: NFPA 70E-2024).</li>
    <li>Keterkaitan regulasi Indonesia diikat melalui ketentuan keselamatan instalasi dalam PUIL 2011 dan K3 listrik nasional (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi batas cakupan memisahkan keluaran studi teknik ($I_{arc}$, $E$, $AFB$, waktu kliring $T$) dari dokumen spesifikasi pakaian pelindung (rating garmen pada Buku 19).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja lintas buku: (1) identifikasi bahaya kejut (Buku 16); (2) hitung $I_{arc}$, $E$, dan $AFB$ serta susun label &amp; izin kerja (Buku 17); (3) terjemahkan $E$ menjadi kebutuhan lapisan pelindung sesuai Buku 19.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel MCC 400 V dengan $E = 6{,}4\text{ cal/cm}^2$ dan $AFB = 1{,}35\text{ m}$, Buku 17 bertanggung jawab memastikan keabsahan angka $6{,}4\text{ cal/cm}^2$ dan $1{,}35\text{ m}$ serta penandaan batas kerja; detail pemilihan kain/hood dialihkan ke Buku 19. Latihan 1.2: Diberikan empat topik (perhitungan $C_F$, kurva fibrilasi IEC 60479-1, uji laundry kain FR, dan penyusunan EEWP), tentukan alokasi buku (16, 17, atau 19) beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka energi insiden dan jarak batas dalam Buku 17 tidak boleh melompat ke rekomendasi merek atau standar uji kain APD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontrak cakupan untuk Bab 16–18 (NFPA 70E) serta rujukan silang menuju Buku 19 pada rumpun K3 Kelistrikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis spesifikasi teknis penuh rating garmen ATPV/ELIM di tengah Bab perhitungan IEEE 1584 atau mengulang kurva fibrilasi jantung.</p>
  </details>
  <details>
  <summary><h3>C. Peta standar utama: IEEE Std 1584-2018, NFPA 70E-2024, dan regulasi Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Permenaker RI No. 12 Tahun 2015.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan fungsi komplementer antara standar perhitungan teknik, standar praktik kerja aman, dan regulasi K3 listrik di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEEE Std 1584-2018 adalah panduan rekayasa empiris untuk menghitung $I_{arc}$, energi insiden, dan $AFB$ pada sistem 208 V hingga 15 kV (Sumber: IEEE Std 1584-2018).</li>
    <li>NFPA 70E-2024 menetapkan program keselamatan kerja listrik, kondisi kerja aman listrik (ESWC), izin kerja bertegangan, dan pelabelan (Sumber: NFPA 70E-2024).</li>
    <li>SNI 0225:2011 (PUIL 2011) mengatur persyaratan pemasangan, koordinasi proteksi dasar, dan proteksi sentuh di Indonesia (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Permenaker RI No. 12 Tahun 2015 mewajibkan perencanaan, pemasangan, pemeriksaan, dan pengujian K3 listrik oleh ahli berkompeten (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki rujukan membedakan dokumen wajib hukum (regulasi nasional seperti Permenaker) dari standar konsensus sukarela yang diadopsi dalam kebijakan perusahaan (IEEE 1584 dan NFPA 70E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kepatuhan berlapis: verifikasi dulu legalitas instalasi (PUIL 2011 &amp; Permenaker No. 12/2015), lalu lakukan analisis kuantitatif busur api (IEEE 1584-2018), dan terapkan prosedur kerja aman (NFPA 70E-2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik di Jawa Barat memiliki panel LVMDP 400 V dengan arus gangguan 35 kA. Kepatuhan legal menuntut sertifikasi ahli K3 listrik (Permenaker 12/2015) dan verifikasi PUIL 2011, sementara label energi insiden $E = 11{,}2\text{ cal/cm}^2$ dihitung dengan IEEE 1584-2018 dan tata cara pembukaan panel diatur NFPA 70E-2024. Latihan 1.3: Susun matriks tiga kolom yang memetakan 4 aspek (izin kerja, rumus $I_{arc}$, pemeriksaan berkala nasional, dan label panel) ke standar yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi arc flash di Indonesia wajib menyelaraskan satuan SI (mm, m, $\text{J/cm}^2$) dengan acuan label internasional ($\text{cal/cm}^2$) agar tidak memicu salah baca.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke rincian evolusi IEEE 1584 pada Bab 6 dan prosedur administrasi NFPA 70E pada Bab 16–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap IEEE 1584 memuat aturan izin kerja bertegangan atau sebaliknya memakai PUIL 2011 sebagai pengganti perhitungan energi insiden.</p>
  </details>
  <details>
  <summary><h3>D. Anatomi studi arc flash end-to-end pada fasilitas industri</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan tahapan teknis studi arc flash mulai dari pengumpulan data lapangan hingga penerbitan label dan rencana mitigasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 adalah pemutakhiran diagram satu garis (SLD) dan survei impedansi sumber, trafo, kabel, serta motor kontributor (Sumber: IEEE Std 1584-2018).</li>
    <li>Tahap 2 menghitung arus hubung singkat tiga fasa ($I_{bf}$) pada skenario sumber maksimum dan minimum utilitas (Sumber: IEEE Std 1584-2018).</li>
    <li>Tahap 3 memverifikasi koordinasi proteksi dan membaca waktu kliring ($T$) dari kurva TCC pada $I_{arc}$ dan $I_{arc,min}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Tahap 4 mengeksekusi perhitungan $E$ dan $AFB$, lalu menyusun label peralatan dan rekomendasi mitigasi pada bus kritis (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol utama studi meliputi $I_{bf}$ (kA), $I_{arc}$ (kA), $I_{arc,min}$ (kA), waktu kliring $T$ (detik atau siklus), jarak kerja $D$ (mm), dan dimensi enklosur $H_{enc} \times W_{enc} \times D_{enc}$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengendalian mutu data memakai pengecekan rasio beban terhadap impedansi sumber serta pencocokan tap trafo; setiap bus studi minimal didokumentasikan dengan 10 parameter masukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik memiliki 42 bus distribusi (1 trafo 20 kV/400 V, 1600 kVA, $Z = 6\%$). Sebelum menjalankan IEEE 1584, arus gangguan di sisi sekunder diperkirakan $I_{bf} \approx \frac{1600}{\sqrt{3} \times 0{,}4 \times 0{,}06} = 38{,}49\text{ kA}$. Jika kontribusi motor induksi 1000 kVA menambah 4,5 kA, total $I_{bf} = 42{,}99\text{ kA}$. Latihan 1.4: Hitung perkiraan arus hubung singkat trafo tiga fasa 20 kV/400 V, 1000 kVA dengan impedansi $Z = 5\%$ (abaikan impedansi jaringan hulu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh menghitung energi insiden menggunakan gambar SLD yang belum diverifikasi lapangan atau asumsi setelan trip relai tanpa pembacaan aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka kerja besar untuk Bab 8–13 dan persyaratan dokumentasi studi 5 tahunan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi arus gangguan motor lokal atau tidak memeriksa skenario sumber minimum yang justru memperlambat waktu trip proteksi.</p>
  </details>
  <details>
  <summary><h3>E. Data statistik dan pelajaran kunci dari insiden busur api nyata</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pola pemicu umum insiden busur api di lapangan agar evaluasi risiko tidak berhenti pada persamaan matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebagian besar insiden arc flash terjadi saat peralatan sedang diinteraksi langsung, seperti racking pemutus tenaga atau pengukuran bertegangan (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Kesalahan manusia (perkakas jatuh, salah identifikasi panel, kabel uji tersambung pada terminal arus) mendominasi pemicu awal (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Kerusakan isolasi terakumulasi oleh debu konduktif, kelembapan, kondensasi, dan masuknya hama ke dalam kompartemen busbar (Sumber: NFPA 70E-2024).</li>
    <li>Penundaan kliring oleh proteksi hulu sering mengubah gangguan kecil menjadi pelepasan energi ekstrem di atas 40 cal/cm² (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas kejadian ($P$) dan keparahan energi ($E$) membentuk matriks risiko; tugas dengan $E$ tinggi tetapi dilakukan terisolasi memiliki risiko lebih rendah daripada tugas rutin bertegangan dengan $E$ sedang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis akar masalah memisahkan faktor pemicu (kesalahan isolasi/alat), faktor peredam yang gagal (proteksi lambat/interlock rusak), dan faktor paparan (jarak pekerja di dalam $AFB$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel 480 V dengan $I_{arc} = 20\text{ kA}$, bila proteksi instan memutus pada $T = 0{,}05\text{ s}$, energi insiden relatif terkendali ($\propto 0{,}05$). Apabila relai gagal dan pemutus cadangan baru trip pada $T = 1{,}20\text{ s}$, energi membengkak $\frac{1{,}20}{0{,}05} = 24\times$ lipat. Latihan 1.5: Hitung faktor kenaikan energi insiden ketika kegagalan pemutus utama memperpanjang durasi busur dari 3 siklus menjadi 36 siklus pada sistem 50 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi keselamatan tidak boleh menormalkan pekerjaan bertegangan hanya karena energi insiden terhitung tampak moderat; eliminasi sumber energi tetap prioritas pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks fisika gangguan pada Bab 3 serta tabel kemungkinan insiden NFPA 70E pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kejadian busur api hanya mungkin terjadi pada instalasi tua; komisioning panel baru juga rawan akibat baut longgar atau benda tertinggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Terbentuknya Busur Api Listrik dan Plasma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan fisika plasma busur api: tembus dielektrik udara, suhu inti busur, karakteristik tegangan-arus nonlinier, keseimbangan energi radiasi-konveksi, dan perbedaan dinamika busur AC vs DC.</p>
  <details>
  <summary><h3>A. Tembus dielektrik udara dan inisiasi kanal plasma</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kondisi medan listrik dan ionisasi yang mengubah udara isolator menjadi kanal plasma konduktif berenergi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan dielektrik udara kering pada tekanan atmosfer dan medan seragam berada di kisaran 3 kV/mm puncak (Sumber: IEEE Std 1584-2018).</li>
    <li>Tegangan rendah (di bawah 1 kV) jarang menembus celah udara 25 mm secara langsung tanpa kontaminasi, jembatan konduktif, atau kontak awal (Sumber: IEEE Std 1584-2018).</li>
    <li>Saat kontak diputus atau perkakas menyentuh busbar, penguapan logam cepat mengisi celah dengan uap konduktif bertekanan (Sumber: IEEE Std 1584-2018).</li>
    <li>Hukum Paschen menjelaskan variasi tegangan tembus gas sebagai fungsi hasil kali tekanan dan jarak elektroda ($p \cdot d$) (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik rata-rata celah udara dirumuskan $E_d = V/d$ (kV/mm), dengan $V$ tegangan puncak antarkonduktor dan $d$ jarak celah bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penilaian potensi inisiasi busur: (1) hitung medan listrik nominal puncak $V_{pk}/d$; (2) bandingkan dengan ambang udara bersih ~3 kV/mm dan udara tercemar/lembap ~0,5–1 kV/mm; (3) periksa kemungkinan jembatan mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Celah busbar 400 V RMS memiliki tegangan puncak $V_{pk} = 400\sqrt{2} = 565{,}7\text{ V}$. Untuk celah $G = 25\text{ mm}$, medan rata-rata hanya $E_d = 0{,}5657 / 25 = 0{,}0226\text{ kV/mm}$ (kurang dari 1% ambang udara bersih). Artinya, busur 400 V hampir selalu diinisiasi jembatan mekanis/kontaminasi. Latihan 2.1: Hitung medan listrik puncak (kV/mm) pada busbar 11 kV RMS dengan celah udara 120 mm, lalu nilai apakah aman terhadap tembus dielektrik udara bersih 3 kV/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Inisiasi tegangan rendah tidak dapat dinilai dari jarak dielektrik murni; kondisi kebersihan permukaan dan prosedur perkakas berisolasi harus dievaluasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisika untuk skenario pemicu mekanis dan termal di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan busbar 400 V kebal busur api semata karena medan listrik statisnya jauh di bawah 3 kV/mm.</p>
  </details>
  <details>
  <summary><h3>B. Suhu inti plasma, radiasi benda hitam, dan penguapan tembaga</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi suhu ekstrem inti busur api, ekspansi volume penguapan logam, dan daya radiasi permukaan plasma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu plasma inti busur listrik dapat mencapai sekitar 19.000 °C (35.000 °F), jauh melampaui suhu permukaan matahari (Sumber: Ralph H. Lee (1982)).</li>
    <li>Tembaga mengalami ekspansi volume sangat drastis saat berubah dari fase padat menjadi uap panas pada tekanan atmosfer (Sumber: Ralph H. Lee (1982)).</li>
    <li>Menurut hukum Stefan-Boltzmann, kerapatan fluks radiasi meningkat sebanding pangkat empat suhu mutlak ($T_K^4$) (Sumber: Ralph H. Lee (1982)).</li>
    <li>Spektrum emisi busur mencakup radiasi ultraviolet (UV), cahaya tampak intens, dan inframerah (IR) penyebab luka bakar (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Stefan-Boltzmann: $q_r = \varepsilon \sigma T_K^4$, dengan $\sigma = 5{,}67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$, $\varepsilon$ emisivitas plasma ($0{,}3$–$0{,}9$), dan $T_K$ suhu mutlak (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $q_r$ sebagai pendekatan orde besar emisi permukaan plasma untuk memahami mengapa busur berdurasi puluhan milidetik sanggup memanaskan kulit melewati ambang cedera.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan fluks radiasi permukaan pada $T_1 = 5000\text{ K}$ dan $T_2 = 10000\text{ K}$ ($\varepsilon = 0{,}5$). Rasionya adalah $(10000/5000)^4 = 16\times$ lipat. Pada $T_1 = 5000\text{ K}$: $q_r = 0{,}5 \times 5{,}67\times10^{-8} \times 5000^4 = 1{,}77 \times 10^7\text{ W/m}^2$ ($1772\text{ W/cm}^2$). Latihan 2.2: Hitung rasio peningkatan daya radiasi termal apabila suhu efektif permukaan plasma naik dari 8000 K menjadi 12000 K dengan emisivitas tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai radiasi aktual pada posisi pekerja bergantung kuat pada jarak kerja, emisivitas efektif, dan refleksi dinding kubikel (faktor enklosur).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke model perpindahan panas dan energi insiden pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suhu busur hanya beberapa ratus derajat seperti kebakaran kabel biasa atau mengabaikan bahaya UV terhadap mata.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik tegangan-arus (V-I) nonlinier busur listrik</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku resistansi negatif busur api sehingga arus gangguan busur ($I_{arc}$) selalu lebih kecil daripada arus hubung singkat mantap ($I_{bf}$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resistansi kanal plasma menurun saat arus meningkat karena derajat ionisasi dan penampang kanal melebar (Sumber: IEEE Std 1584-2018).</li>
    <li>Tegangan busur relatif datar terhadap arus dan lebih dipengaruhi panjang celah elektroda ($G$) serta konfigurasi geometris (Sumber: IEEE Std 1584-2018).</li>
    <li>Akibat jatuh tegangan busur $V_{arc}$, arus busur tiga fasa pada sistem 400–480 V sering turun hingga 40%–75% dari $I_{bf}$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Penurunan arus $I_{arc}$ ini dapat membuat pemutus tenaga keluar dari zona trip magnetik instan dan memperlambat waktu kliring (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan daya busur tiga fasa: $P_{arc} = \sqrt{3}\,V_{arc}\,I_{arc}\,\cos\varphi_{arc}$, dengan resistansi efektif busur $R_{arc} = V_{arc}/I_{arc}$ yang bersifat nonlinier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam rangkaian induktif sederhana, arus busur dapat diilustrasikan dengan penyelesaian vektor terhadap tegangan sumber $V_s$ dan reaktansi sistem $X_s$: $I_{arc} \approx \frac{\sqrt{V_s^2 - V_{arc}^2}}{X_s}$ saat faktor daya busur mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bus 400 V fasa-fasa ($V_{LL} = 400\text{ V}$, $V_{LN} = 231\text{ V}$), jika $I_{bf} = 30\text{ kA}$ maka reaktansi sistem $X_s = 231/30000 = 0{,}0077\,\Omega$. Dengan asumsi jatuh tegangan busur per fasa $V_{arc} = 115\text{ V}$, estimasi vektor $I_{arc} = \sqrt{231^2 - 115^2}/0{,}0077 = 200{,}3 / 0{,}0077 = 26{,}0\text{ kA}$ (86,7% dari $I_{bf}$). Latihan 2.3: Ulangi estimasi vektor tersebut apabila jatuh tegangan busur per fasa naik menjadi $150\text{ V}$ akibat celah melebar, lalu hitung persentase penurunan arus terhadap $I_{bf}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan vektor sederhana hanya untuk intuisi fisika; perhitungan label resmi pada sistem 208 V–15 kV wajib memakai model empiris IEEE 1584-2018.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan langsung mengapa Bab 9 menghitung $I_{arc}$ dan $I_{arc,min}$ sebelum membaca waktu trip TCC di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $I_{bf}$ (bolted fault) secara langsung untuk membaca waktu trip pemutus tenaga, yang sering menghasilkan perkiraan durasi terlalu optimis.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi plasma, daya busur maksimum, dan teori Ralph Lee</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kondisi transfer daya maksimum saat resistansi busur sama dengan magnitudo impedansi sistem (teorema transfer daya).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya listrik yang disalurkan ke busur mencapai puncak teoretis ketika resistansi busur $R_{arc}$ menyamai reaktansi sumber $X_s$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Pada kondisi daya maksimum ($R_{arc} = X_s$), arus busur bernilai $\frac{1}{\sqrt{2}} = 0{,}707$ dari arus hubung singkat mantap $I_{bf}$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Batas daya maksimum tiga fasa teoretis dirumuskan $P_{max} = 0{,}5 \times \sqrt{3}\,V_{LL}\,I_{bf}$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Konsep ini melandasi metode estimasi konservatif Lee untuk sistem tegangan menengah-tinggi di atas 15 kV (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sumber murni induktif ($Z_s = jX_s$) dan busur murni resistif ($R_{arc}$), daya tiga fasa adalah $P_{arc} = 3 I^2 R_{arc} = 3 \frac{V_{LN}^2 R_{arc}}{X_s^2 + R_{arc}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunan $\frac{dP_{arc}}{dR_{arc}} = 0$ terjadi saat $R_{arc} = X_s$, memberikan $P_{max} = \frac{3 V_{LN}^2}{2 X_s} = \frac{3}{2} V_{LN} I_{bf} = 0{,}5\,\sqrt{3}\,V_{LL}\,I_{bf}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bus 13,8 kV dengan $I_{bf} = 20\text{ kA}$, daya busur maksimum teoretis Lee adalah $P_{max} = 0{,}5 \times \sqrt{3} \times 13{,}8\text{ kV} \times 20\text{ kA} = 239{,}0\text{ MW}$. Apabila busur berlangsung 0,25 s, energi listrik total yang dilepas mencapai $239{,}0 \times 0{,}25 = 59{,}76\text{ MJ}$. Latihan 2.4: Hitung daya busur maksimum teoretis (MW) dan energi total (MJ) selama 0,15 s untuk gardu 20 kV dengan arus gangguan tiga fasa 16 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan Lee sangat konservatif untuk kubikel tegangan rendah/menengah tertentu, tetapi tetap menjadi acuan standar di atas 15 kV.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan penuh Persamaan Lee pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka daya busur terus meningkat seiring bertambahnya resistansi busur tanpa menyadari adanya titik maksimum $R_{arc} = X_s$.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena pemadaman sendiri (self-extinguishing) pada tegangan rendah</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan busur api AC cenderung padam pada titik potong nol arus (current zero) versus bertahan sebagai busur berkelanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus AC melintasi nol dua kali per siklus (setiap 10 ms pada 50 Hz dan 8,33 ms pada 60 Hz) sehingga membuka peluang deionisasi (Sumber: IEEE Std 1584-2018).</li>
    <li>Jika tegangan pemulihan transien melampaui kekuatan dielektrik celah pasca-nol, busur akan menyala kembali (restrike) (Sumber: IEEE Std 1584-2018).</li>
    <li>IEEE Std 1584-2018 mencatat bahwa busur berkelanjutan masih mungkin terjadi tetapi kecil kemungkinannya pada tegangan 240 V ke bawah dengan $I_{bf}$ di bawah 2 kA (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada sistem 125 kVA ke bawah (di bawah 240 V), pengecualian historis IEEE 1584-2002 diperketat pada edisi 2018 berbasis pengujian laboratorium (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval antar-titik nol arus: $t_0 = \frac{1}{2f}$. Untuk $f = 50\text{ Hz}$, $t_0 = 10\text{ ms}$; untuk $f = 60\text{ Hz}$, $t_0 = 8{,}33\text{ ms}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria evaluasi keberlanjutan: periksa tegangan nominal, kapasitas arus gangguan ($I_{bf}$), konfigurasi celah ($G$), dan ada tidaknya penutup enklosur yang memerangkap plasma panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo distribusi 230 V, 400 kVA memiliki impedansi 4%, menghasilkan $I_{bf} = \frac{400}{\sqrt{3}\times 0{,}23 \times 0{,}04} = 25{,}1\text{ kA}$. Meskipun tegangannya di bawah 240 V, nilai $I_{bf} = 25{,}1\text{ kA}$ jauh melampaui ambang 2 kA sehingga busur berkelanjutan tetap harus dimodelkan. Latihan 2.5: Sebuah panel penerangan 220 V tiga fasa disuplai melalui kabel panjang sehingga arus gangguan hanya 1,4 kA. Evaluasi status potensi busur berkelanjutan berdasarkan kriteria IEEE 1584-2018.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian 240 V / 2 kA tidak berarti nol risiko; percikan awal tetap dapat memicu luka bakar lokal atau kebakaran bila terdapat bahan mudah terbakar.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke batas keberlakuan model IEEE 1584-2018 pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan seluruh panel 220/230 V tanpa memeriksa apakah $I_{bf}$ sebenarnya melebihi 2 kA.</p>
  </details>
  <details>
  <summary><h3>F. Perbedaan fisika busur api AC versus DC</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Doan (2010) / Stokes &amp; Oppenlander (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan stabilitas, ketiadaan titik potong nol, dan perilaku propagasi antara busur arus bolak-balik (AC) dan arus searah (DC).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Busur DC tidak memiliki titik potong nol arus (current zero) sehingga jauh lebih sulit dipadamkan dibandingkan busur AC (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Gaya Lorentz mendorong busur menjauh dari sumber listrik (motor effect) dan dapat memanjangkan busur secara dinamis di ruang terbuka (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada sistem baterai dan panel surya (PV), arus busur DC tetap dipasok tanpa interupsi sampai pemutus DC khusus atau sekering cepat memutus rangkaian (Sumber: NFPA 70E-2024).</li>
    <li>NFPA 70E-2024 menetapkan ambang bahaya arc flash DC pada tegangan di atas 150 V DC dan energi insiden melebihi 1,2 cal/cm² (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya busur DC ideal: $P_{arc,DC} = V_{arc}\,I_{arc}$, tanpa faktor $\sqrt{3}$ atau pergeseran fasa induktif mantap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam analisis baterai DC, impedansi dalam ($R_{int}$) menentukan arus gangguan $I_{bf,DC} = V_{oc}/R_{tot}$ dan kondisi daya maksimum terjadi pada $R_{arc} = R_{tot}$, menghasilkan $I_{arc} = 0{,}5\,I_{bf,DC}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank baterai UPS 480 V DC memiliki arus hubung singkat $I_{bf,DC} = 6{,}0\text{ kA}$. Menurut model daya maksimum Doan, kondisi terburuk terjadi pada $I_{arc} = 0{,}5 \times 6{,}0 = 3{,}0\text{ kA}$ dan $V_{arc} = 240\text{ V}$, menghasilkan $P_{max,DC} = 240 \times 3000 = 720\text{ kW}$. Latihan 2.6: Hitung $I_{arc}$, $V_{arc}$, dan daya maksimum busur DC (kW) pada sistem baterai 250 V DC dengan $I_{bf,DC} = 4{,}4\text{ kA}$ menggunakan pendekatan Doan.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem DC di atas 150 V wajib dinilai dengan metode DC khusus (Doan / Stokes-Oppenlander / tabel DC NFPA 70E), bukan persamaan AC IEEE 1584.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalur menuju pembahasan lengkap arc flash DC pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus tiga fasa AC IEEE 1584 untuk menghitung bahaya busur pada string PV 1000 V DC atau bank baterai UPS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Mekanisme Pemicu Gangguan dan Eskalasi ke Arc Flash</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana gangguan tanah, kesalahan manusia, degradasi isolasi, dan gaya elektrodinamik dapat mengubah gangguan kecil menjadi busur api tiga fasa berenergi penuh.</p>
  <details>
  <summary><h3>A. Eskalasi dari gangguan tanah (single-line-to-ground) ke tiga fasa</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan jalur propagasi plasma yang memicu gangguan satu fasa ke tanah berubah menjadi gangguan tiga fasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan awal pada panel paling sering berawal dari kontak satu fasa ke rangka tanah akibat isolasi retak atau baut kendor (Sumber: IEEE Std 1584-2018).</li>
    <li>Awan gas ionisasi dari busur satu fasa segera menyebar di ruang terbatas dan menjembatani celah ke dua fasa lainnya dalam hitungan milidetik (Sumber: IEEE Std 1584-2018).</li>
    <li>Sistem pembumian impedansi tinggi (HRG) membatasi arus gangguan tanah, tetapi tidak mencegah eskalasi jika pemicu awal melibatkan dua fasa sekaligus (Sumber: IEEE Std 1584-2018).</li>
    <li>Model IEEE 1584-2018 berfokus pada gangguan busur tiga fasa sebagai skenario konservatif utama (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus gangguan satu fasa ke tanah ($I_{SLG}$) bergantung pada impedansi urutan nol ($Z_0$) dan tahanan pembumian ($R_g$), sedangkan eskalasi tiga fasa ditentukan oleh $I_{bf}$ simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis skenario eskalasi memeriksa: (1) apakah proteksi tanah memutus sebelum ionisasi menjembatani fasa lain; (2) apakah jarak isolasi dan partisi penghalang membatasi perpindahan plasma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel 400 V TN-S, gangguan SLG bernilai 18 kA. Jika proteksi arus lebih belum memutus dalam 20 ms, lonjakan plasma menjembatani fasa R-S-T sehingga arus naik ke $I_{bf} = 32\text{ kA}$. Energi termal sesaat naik sebanding rasio arus/daya busur. Latihan 3.1: Sebuah sistem 6,6 kV menggunakan resistor pembumian netral (NGR) 400 A. Jelaskan mengapa studi IEEE 1584 tetap wajib menghitung arus gangguan tiga fasa penuh $I_{bf} = 18\text{ kA}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan arus tanah lewat NGR/HRG tidak otomatis menurunkan label energi insiden arc flash tiga fasa kecuali desain busbar terisolasi penuh (metal-clad/GIS).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan koordinasi proteksi tanah di Buku 12 dengan pemodelan busur tiga fasa pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemasangan HRG selalu menjamin tidak akan pernah terjadi arc flash tiga fasa di dalam switchgear.</p>
  </details>
  <details>
  <summary><h3>B. Pemicu manusia: perkakas jatuh, kesalahan racking, dan probe ukur</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi aktivitas kerja lapangan yang paling sering menyulut busur api dan mekanisme kontak elektrodinamik yang terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Racking masuk/keluar pemutus tenaga berdaya (CB) di dalam kubikel bertegangan adalah tugas berisiko tinggi karena gaya mekanis besar dan ruang sempit (Sumber: NFPA 70E-2024).</li>
    <li>Kunci pas atau obeng tak terisolasi yang jatuh di antara dua busbar fasa menciptakan hubung singkat keras yang langsung meledak menjadi busur (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Multimeter yang salah posisi selektor (mode arus dipasang pada terminal tegangan) dapat memicu ledakan busur tepat di depan wajah teknisi (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Membuka pintu panel berengsel tanpa melepas tegangan membuka potensi gangguan bila kabel kontrol atau isolator sudah rapuh (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aktivitas interaksi langsung didefinisikan NFPA 70E-2024 berdasarkan ada tidaknya potensi memengaruhi kondisi konduktor atau peralatan di dalam batas aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penilaian tugas memisahkan kondisi peralatan normal (tertutup, dirawat, pintu terkunci) dari kondisi abnormal (indikasi panas, bunyi dengung, bekas jelaga) sebelum menentukan kemungkinan insiden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi melakukan racking CB 11 kV secara manual berdiri pada jarak kerja 455 mm padahal $AFB = 2{,}8\text{ m}$. Jika busur terpicu, energi insiden di posisi dada dapat melampaui 25 cal/cm². Dengan remote racking pada jarak 3,5 m, posisi berada di luar $AFB$ (kurang dari 1,2 cal/cm²). Latihan 3.2: Jika energi insiden turun kira-kira berbanding terbalik dengan kuadrat jarak ($E \propto 1/D^2$), hitung penurunan energi insiden dari jarak 0,455 m ke jarak 3,0 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tindakan manusia tanpa verifikasi ESWC tidak dapat dianggap aman meskipun peralatan masih baru dipasang.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut langsung ke evaluasi tabel kemungkinan insiden NFPA 70E pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap inspeksi termografi lewat jendela IR memiliki risiko setara dengan membuka pintu panel dan mengukur dengan probe sentuh.</p>
  </details>
  <details>
  <summary><h3>C. Degradasi isolasi, kontaminasi debu konduktif, dan tracking</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: SNI 0225:2011 (PUIL 2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana polusi permukaan dan kelembapan menurunkan tegangan tembus hingga memicu flashover di dalam panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Debu semen, serat logam, garam laut, dan kelembapan membentuk lapisan elektrolit tipis pada isolator busbar (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Arus bocor permukaan menimbulkan panas lokal (dry-band arcing) dan jejak karbon konduktif permanen (tracking) (Sumber: IEEE Std 1584-2018).</li>
    <li>Panjang rambat (creepage distance) yang berkurang akibat polusi dapat memicu flashover pada tegangan kerja nominal tanpa surja petir (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Jadwal pembersihan, pemanas anti-kondensasi (space heater), dan kontrol IP enklosur merupakan mitigasi preventif kritis (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak rambat ($d_c$) adalah lintasan terpendek sepanjang permukaan isolator antara dua bagian bertegangan, dibedakan dari jarak bebas udara ($d_{cl}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan pemeliharaan menggunakan uji tahanan isolasi (megger), inspeksi visual korona/jelaga, serta pemantauan kelembapan relatif ruang panel (jaga di bawah 60%–65% RH bila memungkinkan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Busbar 6,6 kV dirancang dengan jarak rambat 160 mm. Bila akumulasi debu basah menurunkan ketahanan permukaan efektif dari 200 V/mm menjadi 35 V/mm, tegangan flashover turun menjadi $160 \times 35 = 5600\text{ V}$, hanya sedikit di atas tegangan puncak fasa-tanah ($6600\sqrt{2}/\sqrt{3} = 5389\text{ V}$, margin ~3,9%) sehingga rawan terlampaui saat surja atau kontaminasi berlanjut. Latihan 3.3: Hitung tegangan puncak fasa-fasa pada sistem 13,8 kV RMS dan tentukan jarak rambat minimum jika kekuatan permukaan tercemar turun menjadi 60 V/mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Panel yang beroperasi di lingkungan korosif atau pesisir wajib memakai klasifikasi IP dan interval pemeliharaan lebih ketat daripada ruang ber-AC.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong audit pemeliharaan peralatan pada Bab 17 dan inspeksi berkala Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keamanan busbar hanya dari nilai megger saat kondisi kering siang hari, padahal kondensasi terjadi pada dini hari.</p>
  </details>
  <details>
  <summary><h3>D. Sambungan longgar, thermal runaway, dan kegagalan terminasi</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Permenaker RI No. 12 Tahun 2015.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kenaikan resistansi kontak pada terminasi baut longgar dengan pelepasan panas Joule hingga pelelehan isolator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus termal beban (panas-dingin) melonggarkan baut terminasi tembaga-aluminium jika tidak memakai ring pegas dan torsi standar (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Daya panas lokal $P = I^2 R_c$ menaikkan suhu titik kontak dan mempercepat oksidasi yang semakin memperbesar resistansi $R_c$ (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Ketika suhu melampaui batas isolasi PVC/XLPE atau dudukan resin, selubung meleleh dan memicu hubung singkat antar-fasa (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Survei termografi inframerah (IR) berkala mampu mendeteksi titik panas sebelum berubah menjadi busur api destruktif (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan rugi daya kontak: $P_c = I^2 R_c$, dengan $I$ arus beban RMS (A) dan $R_c$ resistansi kontak sambungan ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi dini: ukur selisih suhu ($\Delta T$) antar fasa sejenis pada beban terukur; evaluasi kembali tren oksidasi dan jadwalkan pengencangan ulang memakai kunci torsi saat panel padam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sambungan busbar membawa arus beban 800 A. Sambungan sehat memiliki $R_c = 10\,\mu\Omega$ ($P = 800^2 \times 10^{-5} = 6{,}4\text{ W}$). Akibat kendor dan oksidasi, $R_c$ naik menjadi $250\,\mu\Omega$, sehingga panas lokal melonjak menjadi $800^2 \times 250\times10^{-6} = 160\text{ W}$ pada satu baut. Latihan 3.4: Hitung daya panas lokal (W) pada sambungan yang mengalirkan arus 1250 A jika resistansi kontak meningkat dari $8\,\mu\Omega$ menjadi $180\,\mu\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran termografi wajib mencatat arus beban saat foto diambil agar anomali pada beban rendah tidak terlewat.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan keandalan instalasi pada Bab 19 dan pemeriksaan K3 Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan pengencangan baut menggunakan kira-kira tangan tanpa kunci torsi atau menunda perbaikan titik panas kritis saat beban puncak.</p>
  </details>
  <details>
  <summary><h3>E. Gaya elektrodinamik dan perjalanan busur (arc travel) pada busbar</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pergerakan cepat busur api sepanjang busbar akibat gaya Lorentz serta implikasinya terhadap lokasi kerusakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus gangguan tinggi pada konduktor sejajar menghasilkan gaya magnetik tolak-menolak (gaya Lorentz) yang mendorong plasma menjauh dari sumber (Sumber: IEEE Std 1584-2018).</li>
    <li>Busur api bergerak cepat sepanjang rel busbar hingga terhenti di ujung rel, pemisah kompartemen, atau penghalang isolasi (Sumber: IEEE Std 1584-2018).</li>
    <li>Posisi berhenti busur di ujung kubikel menjelaskan mengapa energi termal sangat terkonsentrasi pada sisi pintu atau terminasi akhir (Sumber: IEEE Std 1584-2018).</li>
    <li>Penghalang isolasi dan konfigurasi VCBB di IEEE 1584-2018 dibuat untuk menangkap efek pemusatan energi saat busur menabrak penghalang (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya magnetik puncak per satuan panjang antara dua busbar sejajar: $F/L = \frac{\mu_0\,I_{pk}^2}{2\pi\,s}$, dengan $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$ dan $s$ jarak pusat-ke-pusat konduktor (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $F/L$ untuk mengevaluasi risiko deformasi mekanis penyangga isolator dan mengidentifikasi kompartemen akhir tempat busur berpotensi terkonsentrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua busbar sejajar berjarak $s = 0{,}05\text{ m}$ dilalui arus puncak gangguan $I_{pk} = 50\text{ kA}$. Gaya per meter: $F/L = \frac{2 \times 10^{-7} \times (50000)^2}{0{,}05} = 10000\text{ N/m}$ ($10\text{ kN/m}$). Latihan 3.5: Hitung gaya elektrodinamik per meter (kN/m) pada dua busbar berjarak 80 mm jika arus puncak gangguan mencapai 64 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerusakan mekanis akibat gaya elektrodinamik pada saat hubung singkat dapat meruntuhkan penyangga isolator dan menciptakan busur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung menuju klasifikasi lima konfigurasi elektroda IEEE 1584-2018 (terutama VCBB) pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan titik kerusakan terparah selalu tepat di lokasi awal jatuhnya perkakas tanpa memperhitungkan arah pergerakan busur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Energi Insiden, Konveksi, Radiasi, dan Ambang Luka Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan arti fisika energi insiden (cal/cm² dan J/cm²), mekanisme perpindahan panas menuju permukaan kulit, kurva Stoll, dan hubungan energi terhadap jarak serta durasi.</p>
  <details>
  <summary><h3>A. Definisi energi insiden (cal/cm² dan J/cm²) serta satuan konversi</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan energi insiden secara tepat dan mengonversi satuan termal US/internasional secara konsisten dalam studi arc flash.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi insiden adalah jumlah energi termal yang jatuh pada permukaan pada jarak tertentu selama kejadian busur api (Sumber: NFPA 70E-2024).</li>
    <li>Satuan standar studi Amerika adalah $\text{cal/cm}^2$, sedangkan satuan SI pada IEEE 1584-2018 adalah $\text{J/cm}^2$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Faktor konversi eksak adalah $1\text{ cal/cm}^2 = 4{,}184\text{ J/cm}^2$, sehingga $1{,}2\text{ cal/cm}^2 \approx 5{,}02\text{ J/cm}^2$ (dibulatkan 5,0 J/cm²) (Sumber: IEEE Std 1584-2018).</li>
    <li>Energi insiden bergantung pada daya busur, durasi, jarak kerja, serta geometri kubikel yang memfokuskan radiasi (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol energi insiden adalah $E$ (atau $E_{inc}$). Notasi $E_{cal}$ menyatakan $\text{cal/cm}^2$ dan $E_J$ menyatakan $\text{J/cm}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi dua arah: $E_J = 4{,}184\,E_{cal}$ dan $E_{cal} = E_J / 4{,}184$. Pembulatan desain keselamatan sebaiknya selalu ke atas untuk menjaga margin proteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perhitungan IEEE 1584-2018 Annex D.2 (480 V, VCB, 45 kA) menghasilkan energi insiden pada arus busur tereduksi sebesar $E_J = 53{,}156\text{ J/cm}^2$. Konversi ke kalori: $E_{cal} = 53{,}156 / 4{,}184 = 12{,}70\text{ cal/cm}^2$. Latihan 4.1: Konversikan nilai $E_J = 12{,}152\text{ J/cm}^2$ dan $E_J = 13{,}343\text{ J/cm}^2$ (IEEE 1584-2018 Annex D.1) ke satuan $\text{cal/cm}^2$ hingga dua angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mencampur $\text{J/cm}^2$ dan $\text{cal/cm}^2$ pada label peralatan tanpa mencantumkan satuan secara tegas di belakang angka.</p>
  <h4>Keterkaitan</h4>
  <p>Melayani seluruh bab perhitungan IEEE 1584 (Bab 6–13) dan sistem label NFPA 70E (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membaca $50\text{ J/cm}^2$ sebagai $50\text{ cal/cm}^2$ (kesalahan faktor 4,184 kali lipat) saat menginterpretasikan hasil software.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme perpindahan panas: radiasi, konveksi gas panas, dan percikan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kontribusi radiasi elektromagnetik, semburan plasma konvektif, dan tetesan logam cair dalam membentuk energi insiden total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Radiasi termal merambat seketika dengan kecepatan cahaya dan menembus udara bebas menuju permukaan tubuh pekerja (Sumber: Ralph H. Lee (1982)).</li>
    <li>Konveksi membawa uap logam dan udara superpanas keluar dari mulut kubikel dalam semburan terarah (plasma jet) (Sumber: IEEE Std 1584-2018).</li>
    <li>Partikel logam cair yang terlontar dapat menempel pada permukaan pakaian atau kulit dan menyalurkan panas terus-menerus (Sumber: NFPA 70E-2024).</li>
    <li>Enklosur terbuka memfokuskan radiasi dan konveksi ke arah depan pintu kubikel (efek meriam/gun-barrel effect) (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total energi insiden $E_{tot} = E_{rad} + E_{konv} + E_{partikel}$, meskipun model empiris IEEE 1584 mengukur efek gabungannya lewat kalorimeter tembaga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalorimeter pengujian IEEE 1584 menyerap energi gabungan pada sensor pelat tembaga berjarak $D$ sehingga hasilnya sudah mencerminkan radiasi dan konveksi sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sebuah busur di dalam panel kubikel tertutup yang pintunya terbuka memusatkan 2,5 kali energi dibanding udara terbuka, energi radiasi murni 3,2 cal/cm² dapat meningkat menjadi $3{,}2 \times 2{,}5 = 8{,}0\text{ cal/cm}^2$ pada jarak yang sama. Latihan 4.2: Jika busur terbuka menghasilkan $E = 2{,}8\text{ cal/cm}^2$ dan faktor pemusatan enklosur meningkatkan fluks total sebesar 1,85 kali, hitung energi insiden di depan bukaan panel.</p>
  <h4>Batas Cakupan</h4>
  <p>Model teoretis radiasi murni tidak cukup untuk kubikel sempit; efek konveksi dan pantulan dinding harus masuk lewat koefisien konfigurasi elektroda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penting untuk memahami faktor koreksi kotak $CF$ pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira berdiri sedikit miring di samping pintu panel yang terbuka otomatis bebas dari semburan gas konveksi panas.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Stoll dan ambang luka bakar derajat dua (1,2 cal/cm²)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asal mula angka 1,2 cal/cm² (5,0 J/cm²) sebagai batas awal luka bakar derajat dua yang dapat disembuhkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva Stoll menghubungkan kerapatan fluks panas ($\text{cal/(cm}^2\cdot\text{s)}$) dan durasi paparan ($t$) dengan ambang melepuh kulit manusia (Sumber: Ralph H. Lee (1982)).</li>
    <li>Pada paparan singkat sekitar 0,1 s, energi sekitar 1,2 cal/cm² ($5{,}0\text{ J/cm}^2$) menjadi batas 50% probabilitas awal luka bakar derajat dua (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada durasi paparan lebih lama (mendekati 10–30 s), kulit mampu membuang sebagian panas sehingga ambang energi kumulatif naik (Sumber: Ralph H. Lee (1982)).</li>
    <li>NFPA 70E-2024 menjadikan 1,2 cal/cm² sebagai definisi resmi Arc Flash Boundary (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan kurva Stoll untuk paparan singkat: $E_{Stoll} \approx 1{,}2\,t^{0{,}292}\text{ cal/cm}^2$ (berlaku sebagai ilustrasi kecenderungan orde singkat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $E = 1{,}2\text{ cal/cm}^2$ ($5{,}0\text{ J/cm}^2$) secara tetap sebagai ambang batas penentuan $AFB$ sesuai definisi NFPA 70E-2024 dan IEEE 1584-2018.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada durasi paparan $T = 0{,}5\text{ s}$, bila fluks panas terukur adalah $6{,}0\text{ cal/(cm}^2\cdot\text{s)}$, energi total adalah $E = 6{,}0 \times 0{,}5 = 3{,}0\text{ cal/cm}^2$, jauh di atas batas $1{,}2\text{ cal/cm}^2$. Latihan 4.3: Hitung fluks panas rata-rata maksimum ($\text{cal/(cm}^2\cdot\text{s)}$) yang masih di bawah batas $1{,}2\text{ cal/cm}^2$ jika durasi busur adalah 0,08 s (4 siklus pada 50 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang 1,2 cal/cm² adalah batas kulit terbuka (bukan nilai jaminan nol cedera untuk mata atau saluran napas).</p>
  <h4>Keterkaitan</h4>
  <p>Melayani definisi teknis Arc Flash Boundary pada Bab 13 dan label peralatan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka paparan 1,1 cal/cm² tidak menimbulkan rasa sakit atau mengira 1,2 cal/cm² aman untuk mata telanjang.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan linear energi insiden terhadap durasi busur (T)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan proporsionalitas langsung energi insiden terhadap waktu kliring proteksi dan menghitung dampak pemangkasan waktu trip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $I_{arc}$, konfigurasi, dan jarak kerja tetap, energi insiden berbanding lurus secara linear dengan durasi busur $T$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Dalam persamaan IEEE 1584-2018, faktor pengali $\frac{T}{50}$ (dengan $T$ dalam milidetik) menegaskan kelinieran energi terhadap waktu (Sumber: IEEE Std 1584-2018).</li>
    <li>Memangkas waktu kliring dari 500 ms menjadi 50 ms menurunkan energi insiden tepat sebesar 90% (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Oleh sebab itu, rekayasa proteksi cepat sering jauh lebih efektif daripada menambah beban mitigasi administratif (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsionalitas waktu: $E_2 = E_1 \times \frac{T_2}{T_1}$, dengan $T_1, T_2$ durasi busur dalam detik atau milidetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi ini saat melakukan studi sensitivitas cepat (misalnya mengevaluasi dampak mengaktifkan mode pemeliharaan ERMS atau relai busur api).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah switchgear 480 V menghasilkan $E_1 = 22{,}4\text{ cal/cm}^2$ pada waktu kliring relai $T_1 = 0{,}60\text{ s}$. Apabila Maintenance Mode memangkas waktu trip menjadi $T_2 = 0{,}09\text{ s}$, energi insiden baru adalah $E_2 = 22{,}4 \times \frac{0{,}09}{0{,}60} = 3{,}36\text{ cal/cm}^2$. Latihan 4.4: Suatu panel MCC memiliki $E = 18{,}0\text{ cal/cm}^2$ pada $T = 0{,}45\text{ s}$. Tentukan waktu kliring maksimum (ms) agar energi insiden turun menjadi paling tinggi $8{,}0\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemangkasan durasi hanya valid jika koordinasi proteksi tetap aman dari gangguan trip salah (nuisance tripping) atau bila hanya diaktifkan sementara saat pekerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung Bab 12 (pembacaan kurva TCC) dan Bab 19 (mitigasi aktif).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menurunkan energi insiden dengan mengganti kabel tanpa menyentuh waktu kliring proteksi yang lambat.</p>
  </details>
  <details>
  <summary><h3>E. Peluruhan energi terhadap jarak kerja (D) dan eksponen jarak</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa jarak adalah salah satu pengurang energi paling drastis melalui eksponen jarak $k_{12}$ dalam IEEE 1584-2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sumber titik di udara terbuka, energi meluruh mengikuti hukum kuadrat terbalik ($E \propto D^{-2}$) (Sumber: Ralph H. Lee (1982)).</li>
    <li>Di dalam enklosur kubikel, efek pengarahan bukaan membuat eksponen jarak sedikit lebih kecil dari 2 (sekitar $-1{,}4$ hingga $-1{,}65$ bergantung konfigurasi) (Sumber: IEEE Std 1584-2018).</li>
    <li>Jarak kerja baku untuk panel tegangan rendah (600 V ke bawah) lazimnya 455 mm (18 inci), sedangkan switchgear 15 kV menggunakan 910 mm (36 inci) (Sumber: NFPA 70E-2024).</li>
    <li>Peralatan dengan eksponen lebih rendah menjaga fluks energi tetap tinggi pada jarak lebih jauh (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan daya terhadap jarak: $E(D_2) = E(D_1) \times \left(\frac{D_1}{D_2}\right)^{x}$, dengan $x$ eksponen jarak empiris (mendekati $1{,}47$–$1{,}64$ untuk beberapa konfigurasi enklosur).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dampak penambahan alat bantu panjang (hot stick / remote operator) dengan menaikkan $D$ dari jarak tangan ke jarak badan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel dengan $E_1 = 12{,}0\text{ cal/cm}^2$ di $D_1 = 455\text{ mm}$ dan eksponen jarak $x = 1{,}6$, jika pekerja mundur ke $D_2 = 910\text{ mm}$ ($2\times$ jarak): $E_2 = 12{,}0 \times (0{,}5)^{1{,}6} = 12{,}0 \times 0{,}3299 = 3{,}96\text{ cal/cm}^2$. Latihan 4.5: Gunakan eksponen jarak $x = 1{,}5$ untuk menghitung energi insiden pada jarak $D_2 = 750\text{ mm}$ jika $E_1 = 16{,}0\text{ cal/cm}^2$ pada $D_1 = 455\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak kerja $D$ tidak boleh diperbesar secara semu pada label bila teknisi masih harus menjangkau sekering/terminal dengan panjang lengan 455 mm.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan aljabar menuju persamaan eksplisit $AFB$ pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap memakai jarak 910 mm sah untuk panel MCC 400 V padahal posisi wajah teknisi saat membaca multimeter berjarak ~455 mm.</p>
  </details>
  <details>
  <summary><h3>F. Konsep 'energi tak terbatas' dan aturan praktis di atas 40 cal/cm²</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan perlindungan termal ketika energi insiden melampaui 40 cal/cm² akibat ancaman gelombang ledakan (arc blast).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NFPA 70E-2024 menekankan bahwa ketika risiko energi insiden melampaui 40 cal/cm², bahaya tekanan ledakan dan trauma mekanis menjadi sangat kritis (Sumber: NFPA 70E-2024).</li>
    <li>Di atas 40 cal/cm², fokus harus bergeser total pada eliminasi (pemadaman), operasi jarak jauh, atau mitigasi rekayasa untuk menurunkan energi (Sumber: NFPA 70E-2024).</li>
    <li>Pada praktik industri, bus dengan $E$ melebihi 40 cal/cm² kerap dilabeli status 'Bahaya Ekstrem — Dilarang Bekerja Bertegangan' (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Label 40 cal/cm² bukan angka sakti tempat risiko berhenti; ledakan tekanan tetap dapat mematikan meskipun tidak terjadi luka bakar kulit (Sumber: Ralph H. Lee (1982)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kebijakan praktis $E_{crit} = 40\text{ cal/cm}^2$ ($167{,}36\text{ J/cm}^2$) membatasi kategori sistem berenergi sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur eskalasi desain: identifikasi seluruh bus dengan $E \ge 40\text{ cal/cm}^2$, kelompokkan berdasarkan penyebab (durasi panjang vs $I_{bf}$ tinggi), lalu terapkan mitigasi aktif (Bab 19).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel sekunder trafo 2000 kVA memiliki $E = 54{,}8\text{ cal/cm}^2$ pada waktu trip pemutus utama 0,85 s. Untuk menurunkannya di bawah $40\text{ cal/cm}^2$ (target $30\text{ cal/cm}^2$), waktu kliring maksimum adalah $T \le 0{,}85 \times \frac{30}{54{,}8} = 0{,}465\text{ s}$. Latihan 4.6: Sebuah bus switchgear menghasilkan $E = 62{,}0\text{ cal/cm}^2$ pada waktu kliring 0,72 s. Hitung batas waktu kliring maksimum (s) agar energi insiden turun di bawah $12{,}0\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menganggap penambahan lapisan kain apa pun menyelesaikan risiko ledakan tekanan pada energi insiden sangat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari strategi prioritas mitigasi rekayasa di Bab 19 dan aturan izin kerja di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka 40 cal/cm² adalah batas tahan tubuh atau sekadar mengganti label tanpa mengupayakan de-energizing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Arc Blast: Gelombang Tekanan, Akustik, dan Pecahan Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bahaya non-termal yang menyertai busur api: ekspansi udara mendadak, tekanan ledakan pada pintu kubikel, impuls kebisingan, lontaran logam cair, dan risiko runtuhnya struktur.</p>
  <details>
  <summary><h3>A. Mekanisme ekspansi termal udara dan pembentukan gelombang tekanan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konversi sebagian energi busur api menjadi gelombang tekanan mendadak di dalam ruang kubikel tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanasan udara secara mendadak dalam milidetik menghasilkan ekspansi volumetrik ekstrem dan lonjakan tekanan statis serta dinamis (Sumber: Ralph H. Lee (1982)).</li>
    <li>Tekanan puncak terjadi sangat cepat pada 10–30 ms pertama setelah busur dimulai, sering jauh sebelum pemutus tenaga selesai membuka (Sumber: IEEE Std 1584-2018).</li>
    <li>Pintu kubikel yang tidak dirancang tahan busur (non-arc-resistant) dapat terlepas dan terlempar dengan kecepatan tinggi (Sumber: NFPA 70E-2024).</li>
    <li>Kenaikan tekanan juga ditentukan oleh rasio energi busur terhadap volume bersih kompartemen ($\text{kJ/m}^3$) (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan tekanan dasar Lee untuk jarak bebas: $P \propto \frac{I_{arc}}{D}$, sedangkan dalam ruang tertutup kenaikan tekanan bergantung pada rapat energi $e_v = E_{arc}/V_{enc}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bahaya mekanis memeriksa kekuatan engsel/gerendel pintu, adanya katup pelepas tekanan atas (top plenum/duct), dan posisi pekerja terhadap jalur buka pintu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daya busur 20 MW berlangsung selama 0,02 s pertama melepas energi $E_{arc} = 20\times10^6 \times 0{,}02 = 400\text{ kJ}$. Di dalam kubikel bervolume $V_{enc} = 0{,}8\text{ m}^3$, rapat energi mencapai $e_v = 400 / 0{,}8 = 500\text{ kJ/m}^3$, cukup untuk melengkungkan pintu pelat baja tipis. Latihan 5.1: Hitung rapat energi busur ($\text{kJ/m}^3$) dalam 0,03 s pertama pada daya busur 15 MW di dalam kompartemen bervolume $1{,}2\text{ m}^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurangan waktu trip dari 0,5 s menjadi 0,1 s memang memangkas energi insiden termal 80%, tetapi tidak selalu memangkas puncak tekanan awal yang terjadi pada 20 ms pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pilihan switchgear arc-resistant pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proteksi termal cukup mencegah bahaya terlemparnya pintu kubikel akibat lonjakan tekanan awal.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan gelombang kejut dan ambang cedera mekanis tubuh</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi ambang tekanan terhadap gendang telinga, paru-paru, dan risiko jatuh dari tangga atau platform kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gendang telinga manusia dapat mengalami ruptur mulai sekitar 35 kPa (5 psi) puncak gelombang kejut (Sumber: Ralph H. Lee (1982)).</li>
    <li>Tekanan jauh lebih kecil (mulai beberapa kPa) sudah cukup untuk mendorong pekerja kehilangan keseimbangan di atas tangga atau scaffolding (Sumber: NFPA 70E-2024).</li>
    <li>Gaya dorong pada tubuh berbanding lurus dengan tekanan dikali luas permukaan dada ($F = \Delta P \times A$) (Sumber: Ralph H. Lee (1982)).</li>
    <li>Ruang sempit di bawah tanah atau lorong panel beton memantulkan gelombang tekanan dan memperbesar durasi impuls (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya dorong frontal: $F = \Delta P \times A$, dengan $\Delta P$ tekanan lebih (Pa) dan $A$ luas proyeksi tubuh bagian depan ($\approx 0{,}5\text{–}0{,}7\text{ m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dampak sekunder: selalu identifikasi keberadaan tangga, tepi dek terbuka, dan benda keras di belakang punggung teknisi saat bekerja dekat switchgear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila impuls tekanan lebih sesaat mencapai $\Delta P = 10\text{ kPa}$ ($10{,}000\text{ N/m}^2$) dan luas dada pekerja $A = 0{,}6\text{ m}^2$, gaya dorong frontal sesaat adalah $F = 10000 \times 0{,}6 = 6000\text{ N}$ (setara dorongan massa ~612 kgf). Latihan 5.2: Hitung gaya dorong frontal (kN) pada seorang pekerja dengan luas proyeksi tubuh $0{,}55\text{ m}^2$ ketika mengalami gelombang tekanan 6,5 kPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata letak lorong keluar darurat di ruang switchgear wajib memberi ruang gerak bebas tanpa hambatan di belakang operator.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan hierarki pengendalian eliminasi dan jarak jauh di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahaya jatuh dari ketinggian akibat ledakan busur skala menengah saat bekerja memakai tangga portabel.</p>
  </details>
  <details>
  <summary><h3>C. Impuls kebisingan (dB SPL) dan perlindungan pendengaran</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami tingkat tekanan suara impuls dari ledakan busur api dan hubungan logaritmik desibel terhadap energi akustik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ledakan busur api industri dapat memancarkan kebisingan impuls melampaui 140 dB hingga 160 dB pada jarak kerja dekat (Sumber: NFPA 70E-2024).</li>
    <li>Ambang batas impuls sesaat tanpa pelindung pendengaran umumnya berada pada 140 dB puncak (Sumber: NFPA 70E-2024).</li>
    <li>Kenaikan 3 dB berarti penggandaan intensitas energi akustik; kenaikan 20 dB berarti tekanan suara sepuluh kali lipat (Sumber: Ralph H. Lee (1982)).</li>
    <li>Energi akustik tidak tercakup dalam angka energi insiden cal/cm² pada label peralatan (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat tekanan suara: $L_p = 20 \log_{10}\left(\frac{p_{rms}}{p_0}\right)$, dengan tekanan referensi $p_0 = 20\,\mu\text{Pa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengonversi tingkat bising antar jarak bebas, terapkan pelemahan 6 dB setiap kali jarak digandakan: $L_{p2} = L_{p1} - 20 \log_{10}(D_2/D_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila impuls ledakan tercatat $L_{p1} = 152\text{ dB}$ pada jarak $D_1 = 0{,}6\text{ m}$, maka pada jarak $D_2 = 2{,}4\text{ m}$ ($4\times$ jarak), tingkat kebisingan turun menjadi $152 - 20\log_{10}(4) = 152 - 12{,}04 = 139{,}96\text{ dB}$. Latihan 5.3: Hitung tingkat tekanan suara impuls (dB) pada jarak 3,0 m jika sumber pada jarak 0,5 m menghasilkan 158 dB (asumsi radiasi sferis bebas).</p>
  <h4>Batas Cakupan</h4>
  <p>Semua operasi di dalam batas arc flash harus selalu memperhitungkan mitigasi paparan akustik impuls ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tinjauan bahaya fisik di samping luka bakar pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan busur kecil berdurasi singkat tidak merusak pendengaran karena total energi termalnya kecil.</p>
  </details>
  <details>
  <summary><h3>D. Lontaran logam cair dan proyektil dari komponen yang menguap</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya sekunder akibat tetesan tembaga/aluminium cair dan serpihan baut yang terpental akibat tekanan arc blast.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelelehan dan penguapan busbar melepaskan tetesan logam cair bersuhu tinggi dengan kecepatan proyektil ratusan meter per detik (Sumber: Ralph H. Lee (1982)).</li>
    <li>Benda logam asing (mur, klem, ujung kunci pas) yang terperangkap di area busur dapat terakselerasi menjadi pecahan tajam (shrapnel) (Sumber: NFPA 70E-2024).</li>
    <li>Pembersihan kompartemen pasca-pemeliharaan wajib menggunakan daftar periksa alat (tool accountability) untuk memastikan tidak ada barang tertinggal (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Pengukuran energi insiden kalorimeter tembaga tidak dirancang memodelkan daya tembus proyektil padat (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik proyektil: $E_k = \frac{1}{2} m v^2$, dengan $m$ massa serpihan (kg) dan $v$ kecepatan lontaran (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inspeksi penutupan panel memastikan seluruh baut klem terpasang benar, penutup pelindung lengkap, dan tidak ada perkakas atau kain lap tersisa di atas rel busbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mur baja bermassa $m = 0{,}015\text{ kg}$ (15 gram) terlempar dengan kecepatan $v = 80\text{ m/s}$ akibat ekspansi arc blast. Energi kinetiknya adalah $E_k = 0{,}5 \times 0{,}015 \times 80^2 = 48\text{ J}$. Latihan 5.4: Hitung energi kinetik (J) serpihan aluminium bermassa 8 gram yang terpental dengan kecepatan 120 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada pelindung kain termal yang mampu menahan proyektil logam padat berenergi kinetik tinggi; disiplin housekeeping adalah kontrol utama.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan tata cara penutupan panel pasca-servis pada Bab 16 dan pengendalian risiko Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan baut cadangan atau pengikat kabel logam longgar di dasar kompartemen switchgear.</p>
  </details>
  <details>
  <summary><h3>E. Asap beracun, gas ozon, dan dekomposisi bahan isolasi</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Permenaker RI No. 12 Tahun 2015.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya pernapasan akibat asap tembaga oksida, karbon monoksida, dan gas dekomposisi resin isolasi pasca-insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguapan isolator polimer (PVC, epoksi, resin fenolik) selama busur menghasilkan asap beracun termasuk HCl, CO, dan senyawa organik volatil (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Ozon ($O_3$) dan nitrogen oksida ($NO_x$) terbentuk dari ionisasi udara sekitar busur berenergi tinggi (Sumber: Ralph H. Lee (1982)).</li>
    <li>Pada switchgear berisolasi gas $SF_6$, busur internal dapat mengurai gas menjadi produk samping korosif dan beracun (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Ventilasi darurat dan prosedur evakuasi ruang tertutup wajib aktif sebelum personel kembali memasuki ruang panel pasca-insiden (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi gas berbahaya dinyatakan dalam ppm atau $\text{mg/m}^3$, dibandingkan dengan nilai ambang batas (NAB) paparan singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasca kejadian busur di ruang tertutup: (1) isolasi daya dari luar ruangan; (2) jalankan ventilasi pembuangan penuh; (3) uji atmosfer sebelum inspeksi kerusakan tanpa alat bantu pernapasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang panel tertutup berukuran $6\text{ m} \times 4\text{ m} \times 3\text{ m}$ ($V = 72\text{ m}^3$). Untuk mengganti udara 10 kali per jam (10 ACH) saat pembersihan asap, laju alir exhaust fan harus $Q = 10 \times 72 = 720\text{ m}^3/\text{jam}$ ($0{,}20\text{ m}^3/\text{s}$). Latihan 5.5: Hitung debit udara minimum ($\text{m}^3/\text{jam}$) sistem ventilasi darurat 12 ACH untuk ruang switchgear berukuran $8\text{ m} \times 5\text{ m} \times 3{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang memasuki ruang switchgear berasap pasca-gangguan hanya untuk mengecek pemutus mana yang trip sebelum udara terverifikasi aman.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek K3 lingkungan kerja sebelum audit pemulihan pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuka pintu ruang panel tertutup tanpa sistem ventilasi dan alat ukur gas setelah terjadi ledakan listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Evolusi Model IEEE 1584: Dari Edisi 2002 ke 2018</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perubahan besar antara IEEE Std 1584-2002 dan 2018: lonjakan jumlah uji laboratorium, perubahan dari 2 menjadi 5 konfigurasi elektroda, penghapusan faktor pembumian K2, dan pembaruan faktor variasi arus.</p>
  <details>
  <summary><h3>A. Lompatan data uji laboratorium: ~300 uji menuju lebih dari 1.800 uji</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan basis empiris statistik yang mendasari pembaruan besar IEEE Std 1584-2018 dibandingkan edisi 2002.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEEE Std 1584-2002 dibangun dari sekitar 300 pengujian busur api laboratorium (Sumber: IEEE Std 1584-2018).</li>
    <li>IEEE Std 1584-2018 memperluas basis data hingga lebih dari 1.800 pengujian dari lima laboratorium berbeda (Sumber: IEEE Std 1584-2018).</li>
    <li>Peningkatan volume data mengurangi ketergantungan pada ekstrapolasi kasar pada arus rendah dan konfigurasi kotak non-standar (Sumber: IEEE Std 1584-2018).</li>
    <li>Hasil pengujian edisi 2002 tetap dimasukkan dan diselaraskan ke dalam regresi multi-variabel edisi 2018 (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio peningkatan jumlah sampel uji: $r_n = N_{2018} / N_{2002}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta basis data ini untuk memahami mengapa perbedaan hasil studi antara edisi 2002 dan 2018 sering signifikan dan memerlukan pemutakhiran studi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan basis data uji dari 300 menjadi 1.860 pengujian memberikan rasio $1860 / 300 = 6{,}2\times$ lebih banyak titik kalibrasi empiris. Jika sebuah parameter dikaji merata pada 5 konfigurasi, rata-rata terdapat $1860/5 = 372$ uji per konfigurasi. Latihan 6.1: Hitung persentase kenaikan jumlah sampel pengujian apabila basis data berkembang dari 310 uji pada 2002 menjadi 1.850 uji pada 2018.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi arc flash yang masih menggunakan persamaan 2002 tidak lagi mencerminkan praktik rekayasa terbaik mutakhir dan wajib dijadwalkan pembaruan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar historis bagi rincian konfigurasi baru pada Bab 8 dan pembaruan berkala Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka energi insiden studi 2002 dan 2018 secara mentah tanpa mengecek apakah konfigurasi elektrodanya berubah.</p>
  </details>
  <details>
  <summary><h3>B. Transisi dari 2 konfigurasi (2002) menjadi 5 konfigurasi (2018)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak pengenalan orientasi konduktor horizontal dan penghalang isolasi terhadap keakuratan prediksi energi insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2002 hanya mengenal dua kondisi umum: udara terbuka (open air) dan dalam kotak (in box) (Sumber: IEEE Std 1584-2018).</li>
    <li>Edisi 2018 membagi menjadi lima konfigurasi presisi: VCB, VCBB, HCB, VOA, dan HOA (Sumber: IEEE Std 1584-2018).</li>
    <li>Pengujian membuktikan bahwa busbar horizontal yang mengarah ke pekerja (HCB) dapat menghasilkan energi insiden jauh lebih tinggi daripada busbar vertikal (VCB) (Sumber: IEEE Std 1584-2018).</li>
    <li>Penghalang isolasi di ujung busbar vertikal (VCBB) menangkap dan memantulkan plasma keluar ke arah pintu panel (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima kode resmi konfigurasi: `VCB`, `VCBB`, `HCB`, `VOA`, dan `HOA`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kubikel pada SLD wajib ditetapkan konfigurasi aktualnya berdasar inspeksi fisik foto dalam panel, bukan asumsi seragam `VCB`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sebuah panel distribusi lama dikelompokkan sebagai 'in box' pada edisi 2002 menghasilkan $E = 7{,}8\text{ cal/cm}^2$, pemodelan ulang sebagai `HCB` pada edisi 2018 dapat melonjak menjadi misalnya $16{,}4\text{ cal/cm}^2$ ($2{,}1\times$ lebih tinggi) akibat arah tembakan plasma langsung ke bukaan. Latihan 6.2: Hitung rasio perubahan energi insiden apabila revisi dari 'in box' 2002 ($9{,}5\text{ cal/cm}^2$) menjadi konfigurasi `VCBB` 2018 menghasilkan $14{,}2\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang menetapkan `VCB` untuk seluruh peralatan dalam satu pabrik tanpa bukti visual orientasi busbar.</p>
  <h4>Keterkaitan</h4>
  <p>Diuraikan mendalam per masing-masing konfigurasi pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan orientasi terminasi kabel keluar horizontal dengan rel busbar vertikal di ruang belakang switchgear.</p>
  </details>
  <details>
  <summary><h3>C. Penghapusan faktor pembumian (K2) pada edisi 2018</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan ilmiah dihapuskannya penalti K2 untuk sistem tak dibumikan (ungrounded/HRG) pada perhitungan energi insiden 2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2002 memakai faktor $K_2 = -0{,}113$ (grounded) vs $K_2 = 0$ (ungrounded/HRG), yang menaikkan energi insiden sistem tak dibumikan (Sumber: IEEE Std 1584-2018).</li>
    <li>Uji laboratorium skala besar IEEE 1584-2018 menunjukkan bahwa setelah busur tiga fasa terbentuk, sistem grounded dan ungrounded berperilaku serupa (Sumber: IEEE Std 1584-2018).</li>
    <li>Akibatnya, koefisien pembumian $K_2$ dihapus sepenuhnya dari persamaan edisi 2018 (Sumber: IEEE Std 1584-2018).</li>
    <li>Kendati demikian, jenis pembumian tetap memengaruhi arus gangguan satu fasa ke tanah awal sebelum eskalasi (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam edisi 2002, faktor pengali dari $K_2$ adalah $10^{K_2}$: $10^{-0{,}113} = 0{,}7709$ (grounded) berbanding $10^0 = 1{,}00$ (ungrounded).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus parameter status pembumian dari input rumus energi insiden tiga fasa IEEE 1584-2018, namun pertahankan di bagian evaluasi proteksi gangguan tanah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada edisi 2002, rasio energi insiden ungrounded terhadap grounded akibat $K_2$ adalah $\frac{1{,}00}{0{,}7709} = 1{,}297$ (selisih hampir +30%). Pada edisi 2018, kedua sistem memakai persamaan yang sama persis sehingga rasionya menjadi $1{,}00$. Latihan 6.3: Hitung persentase penurunan relatif yang akan terjadi apabila faktor koreksi $10^{-0{,}113}$ dibandingkan dengan $10^0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh menambahkan faktor penalti manual +30% pada sistem IT/HRG ketika menggunakan IEEE 1584-2018.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan diskusi pembumian dengan analisis eskalasi SLG di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan software edisi 2018 namun masih mengira perubahan resistor NGR langsung menurunkan energi insiden tiga fasa.</p>
  </details>
  <details>
  <summary><h3>D. Pembaruan model variasi arus busur: dari 85% menjadi faktor VarCf</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pendekatan penurunan arus tetap 85% (edisi 2002) dengan faktor koreksi variasi berbasis persamaan ($VarC_f$) pada edisi 2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2002 mengharuskan pengujian kasus arus tereduksi tunggal pada $I_{arc,min} = 0{,}85\,I_{arc}$ untuk tegangan di bawah 1 kV (Sumber: IEEE Std 1584-2018).</li>
    <li>Edisi 2018 mengganti angka tetap 85% dengan fungsi polinomial $VarC_f$ yang berlaku hingga 15 kV (Sumber: IEEE Std 1584-2018).</li>
    <li>Persamaan edisi 2018 menghitung $I_{arc,min} = I_{arc}\,(1 - 0{,}5\,VarC_f)$ untuk mengecek pergeseran waktu trip proteksi (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Nilai energi insiden dan $AFB$ akhir yang dipilih adalah nilai yang lebih tinggi antara kasus $I_{arc}$ dan $I_{arc,min}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor reduksi efektif adalah $f_{red} = 1 - 0{,}5\,VarC_f$. Apabila $VarC_f = 0{,}246$, maka $f_{red} = 1 - 0{,}123 = 0{,}877$ ($87{,}7\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan dua evaluasi terpisah: baca $T_1$ pada $I_{arc}$ dan baca $T_2$ pada $I_{arc,min}$; ambil $\max(E_1, E_2)$ dan $\max(AFB_1, AFB_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IEEE 1584-2018 Annex D.2 (480 V, VCB, 45 kA), $I_{arc} = 28{,}793\text{ kA}$ memberi $E = 2{,}77\text{ cal/cm}^2$ ($11{,}585\text{ J/cm}^2$), sedangkan $I_{arc,min} = 25{,}244\text{ kA}$ ($f_{red} = 0{,}8767$) menunda trip sehingga $E = 12{,}70\text{ cal/cm}^2$ ($53{,}156\text{ J/cm}^2$). Latihan 6.4: Hitung nilai rasio $I_{arc,min}/I_{arc}$ dan perkiraan $VarC_f$ untuk contoh IEEE 1584-2018 Annex D.1 di mana $I_{arc} = 12{,}979\text{ kA}$ dan $I_{arc,min} = 12{,}675\text{ kA}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengabaian kasus $I_{arc,min}$ dapat meremehkan energi insiden hingga lebih dari 4 kali lipat seperti terbukti pada Annex D.2.</p>
  <h4>Keterkaitan</h4>
  <p>Diuraikan teknis penuh beserta contoh interpolasinya di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek waktu kliring pada $I_{arc}$ rata-rata dan melewatkan lompatan curam pada kurva TCC saat arus turun ke $I_{arc,min}$.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi ukuran kotak (enclosure size correction factor CF)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pengenalan dimensi kotak aktual (tinggi, lebar, kedalaman) pada edisi 2018 dibandingkan faktor jarak tetap edisi 2002.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2002 menggunakan satu ukuran kotak tipikal per jenis peralatan tanpa memperhitungkan lebar, tinggi, dan kedalaman aktual (Sumber: IEEE Std 1584-2018).</li>
    <li>Edisi 2018 memperkenalkan Equivalent Enclosure Size ($EES$) dan faktor koreksi ukuran kotak $CF$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Kedalaman enklosur membedakan kotak dangkal (*shallow*, kedalaman $\le 203{,}2\text{ mm}$ atau 8 inci) dari kotak tipikal (*typical*) untuk tegangan di bawah 600 V (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Dimensi tinggi atau lebar lebih dari $1244{,}6\text{ mm}$ (49 inci) dibatasi pada nilai maksimum $1244{,}6\text{ mm}$ dalam perhitungan $CF$ (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran kotak standar referensi memiliki lebar dan tinggi $508\text{ mm} \times 508\text{ mm}$ ($20\text{ inci} \times 20\text{ inci}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran lapangan mencatat tiga dimensi dalam ($H_{enc}, W_{enc}, D_{enc}$ dalam mm) khusus untuk konfigurasi tertutup (`VCB`, `VCBB`, `HCB`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel MCC memiliki dimensi kompartemen $H_{enc} = 610\text{ mm}$, $W_{enc} = 508\text{ mm}$, dan $D_{enc} = 305\text{ mm}$ pada 480 V. Karena $D_{enc} = 305\text{ mm} &gt; 203{,}2\text{ mm}$, enklosur digolongkan *typical*. Lebar dan tinggi berada di bawah batas $1244{,}6\text{ mm}$. Latihan 6.5: Tentukan apakah kotak panel kontrol 400 V berukuran $H = 400\text{ mm}$, $W = 350\text{ mm}$, $D = 180\text{ mm}$ termasuk kategori *typical* atau *shallow* dalam IEEE 1584-2018.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk tegangan di atas 600 V, efek kedalaman tidak dibedakan (*shallow* tidak berlaku); semua enklosur menggunakan persamaan *typical*.</p>
  <h4>Keterkaitan</h4>
  <p>Diperdalam secara matematis lengkap di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dimensi luar lemari total 2200 mm × 1800 mm alih-alih dimensi kompartemen individu tempat busbar berada.</p>
  </details>
  <details>
  <summary><h3>F. Interpolasi tiga tegangan referensi: 600 V, 2,7 kV, dan 14,3 kV</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur perhitungan bertingkat edisi 2018 yang menggantikan pembagian kaku rendah/menengah pada edisi 2002.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Edisi 2002 memiliki diskontinuitas lompatan persamaan tepat di batas 1000 V (Sumber: IEEE Std 1584-2018).</li>
    <li>Edisi 2018 menghitung nilai antara pada tiga jangkar tegangan uji ($V_{oc}$ = 600 V, 2.700 V, dan 14.300 V) lalu menginterpolasi linear (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk sistem di atas 600 V, interpolasi dilakukan pada dua pasang tegangan (600–2700 V dan 2700–14300 V) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Skema interpolasi menghilangkan lompatan kurva tak realistis saat tegangan sistem bergeser dari 600 V ke 690 V atau 1000 V (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum interpolasi linear antara titik $(V_1, Y_1)$ dan $(V_2, Y_2)$: $Y = \frac{Y_2 - Y_1}{V_2 - V_1}(V_{oc} - V_1) + Y_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pasangan interpolasi sesuai rentang $V_{oc}$: untuk $600 &lt; V_{oc} \le 2700\text{ V}$ gunakan jangkar 600 V dan 2700 V; untuk $2700 &lt; V_{oc} \le 15000\text{ V}$ gunakan jangkar 2700 V dan 14300 V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila energi insiden antara pada 2700 V adalah $E_{2700} = 18{,}0\text{ J/cm}^2$ dan pada 14300 V adalah $E_{14300} = 29{,}6\text{ J/cm}^2$, maka untuk sistem 6600 V: $E = \frac{29{,}6 - 18{,}0}{14300 - 2700}(6600 - 2700) + 18{,}0 = \frac{11{,}6}{11600}\times 3900 + 18{,}0 = 21{,}90\text{ J/cm}^2$. Latihan 6.6: Lakukan interpolasi linear energi insiden pada sistem 4160 V apabila nilai antara $E_{2700} = 10{,}5\text{ J/cm}^2$ dan $E_{14300} = 22{,}1\text{ J/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap nilai antara wajib menggunakan unit konsisten (kA untuk $I_{arc}$, $\text{J/cm}^2$ untuk $E$, dan mm untuk $AFB$) sebelum interpolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus interpolasi penuh pada Bab 9, 11, dan 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi tegangan menggunakan satuan campuran (kV dan V) dalam satu rumus yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rentang Keberlakuan dan Batas Model IEEE 1584-2018</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas sah penggunaan model empiris IEEE 1584-2018 (tegangan, frekuensi, arus gangguan, celah, jarak kerja, dan dimensi kotak) serta tanda peringatan saat perhitungan berubah menjadi ekstrapolasi.</p>
  <details>
  <summary><h3>A. Rentang tegangan (208 V–15 kV) dan frekuensi (50/60 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi apakah tegangan nominal tiga fasa dan frekuensi jaringan berada di dalam wilayah sah model empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model IEEE 1584-2018 berlaku untuk sistem tiga fasa AC dengan tegangan antar-fasa 208 V hingga 15.000 V (Sumber: IEEE Std 1584-2018).</li>
    <li>Frekuensi operasi yang dicakup adalah 50 Hz dan 60 Hz (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk sistem di atas 15 kV (misalnya jaringan 20 kV atau 33 kV di Indonesia), wajib digunakan metode lain seperti persamaan Lee (Sumber: IEEE Std 1584-2018).</li>
    <li>Sistem satu fasa dan arus searah (DC) berada di luar ruang lingkup langsung IEEE 1584-2018 (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel tegangan sistem: $V_{oc}$ (kV atau V RMS antar-fasa). Rentang valid: $0{,}208\text{ kV} \le V_{oc} \le 15\text{ kV}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan gerbang awal sebelum memasukkan parameter ke software: jika $V_{oc} &gt; 15\text{ kV}$, alihkan bus ke lembar kerja Persamaan Lee (Bab 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jaringan distribusi PLN Indonesia (20 kV / 400 V), sisi primer switchgear 20 kV berada di luar batas 15 kV sehingga wajib dihitung dengan Persamaan Lee, sementara sisi sekunder panel LVMDP 400 V berada di dalam rentang sah IEEE 1584-2018. Latihan 7.1: Klasifikasikan empat bus berikut (230 V tiga fasa 50 Hz, 6,6 kV tiga fasa 50 Hz, 20 kV tiga fasa 50 Hz, dan 480 V DC) ke dalam kelompok valid atau di luar lingkup IEEE 1584-2018.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mengandalkan ekstrapolasi diam-diam perangkat lunak untuk sistem 20 kV tanpa verifikasi manual terhadap metode Lee.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan kasus di atas 15 kV ke Bab 14 dan kasus DC ke Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan perhitungan sisi primer 20 kV dan sisi sekunder 400 V dengan satu templat IEEE 1584 yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Rentang arus hubung singkat (Ibf) pada dua kelompok tegangan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa batas bawah dan atas arus gangguan tiga fasa simetris ($I_{bf}$) yang valid dalam regresi polinomial IEEE 1584-2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk rentang 208 V hingga 600 V, nilai sah $I_{bf}$ adalah 0,5 kA hingga 106 kA (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk rentang 601 V hingga 15.000 V, nilai sah $I_{bf}$ adalah 0,2 kA hingga 65 kA (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Nilai $I_{bf}$ yang jauh di bawah batas minimum atau melebihi batas atas berisiko memicu ketidakstabilan polinomial derajat 6 dan 7 (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Sistem dengan arus gangguan sangat rendah (kurang dari 2 kA pada 240 V ke bawah) dicatat memiliki potensi busur berkelanjutan kecil (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus gangguan tiga fasa simetris RMS ($I_{bf}$) dinyatakan dalam kA (bukan arus puncak asimetris).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kedua kondisi operasi (sumber utilitas maksimum dan minimum) agar masing-masing tetap berada dalam koridor valid model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sub-panel 400 V di ujung kabel feeder panjang 180 m memiliki $I_{bf} = 0{,}42\text{ kA}$. Nilai ini di bawah batas bawah 0,5 kA IEEE 1584-2018 sehingga software harus memunculkan peringatan ekstrapolasi. Latihan 7.2: Periksa keabsahan nilai $I_{bf}$ pada tiga bus: (a) 480 V, 92 kA; (b) 480 V, 118 kA; (c) 11 kV, 48 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Memasukkan arus hubung singkat puncak (kA peak) ke kolom input RMS (kA RMS) menyebabkan lonjakan palsu lebih dari 2 kali lipat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga stabilitas numerik untuk polinomial arus busur Bab 9 dan energi insiden Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan batas polinomial saat menghitung sub-panel kecil di ujung jalur panjang.</p>
  </details>
  <details>
  <summary><h3>C. Batas celah konduktor (G) dan jarak kerja minimum (D)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan rentang jarak antar-elektroda ($G$) dan jarak kerja minimum ($D$) agar hasil perhitungan tetap realistis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 208 V–600 V, rentang celah konduktor ($G$) yang sah adalah 6,35 mm hingga 76,2 mm (0,25–3 inci) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk 601 V–15.000 V, rentang celah konduktor ($G$) yang sah adalah 19,05 mm hingga 254 mm (0,75–10 inci) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Jarak kerja minimum ($D$) yang diperbolehkan dalam model adalah 305 mm (12 inci) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Lebar enklosur harus lebih besar dari empat kali jarak celah ($W_{enc} &gt; 4G$) agar koreksi kotak sah (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah $G$ adalah jarak bersih terpendek antar-fasa telanjang (mm); jarak kerja $D$ adalah jarak antara sumber busur dan dada/wajah pekerja (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai tipikal IEEE 1584 jika pengukuran langsung belum memungkinkan (misalnya 32 mm untuk panel MCC 400–600 V atau 152 mm untuk switchgear 15 kV), lalu verifikasi ulang saat pemadaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah busbar 400 V memiliki celah antar-fasa $G = 45\text{ mm}$ di dalam kotak sempit berlebar $W_{enc} = 160\text{ mm}$. Uji syarat lebar: $4G = 4 \times 45 = 180\text{ mm}$. Karena $W_{enc} = 160\text{ mm} &lt; 180\text{ mm}$, ukuran kotak melanggar batas geometri model! Latihan 7.3: Tentukan lebar kotak minimum ($W_{enc}$ dalam mm) yang sah untuk panel 11 kV dengan celah busbar $G = 152\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh memakai jarak kerja $D &lt; 305\text{ mm}$ dalam perhitungan IEEE 1584-2018 karena memicu ekstrapolasi tak stabil di dekat plasma.</p>
  <h4>Keterkaitan</h4>
  <p>Melayani pemodelan konfigurasi VCB/VCBB/HCB pada Bab 8 dan jarak kerja Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak celah dari pusat-ke-pusat busbar alih-alih jarak bersih permukaan-ke-permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Batas ukuran bukaan enklosur dan pembatasan 1244,6 mm</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan aturan pembatasan dimensi (*capping*) untuk panel atau gardu besar agar faktor koreksi ukuran kotak tidak menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi terbesar enklosur yang dikoreksi dalam model adalah 1.244,6 mm (49 inci) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Luas bukaan maksimum yang dikoreksi dalam model adalah $1{,}549\text{ m}^2$ ($2.401\text{ in}^2$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Kotak berukuran lebih besar dari 49 inci tetap dapat dimodelkan, tetapi nilai $W_{enc}$ atau $H_{enc}$ dipotong (capped) pada 1.244,6 mm (Sumber: IEEE Std 1584-2018).</li>
    <li>Pembatasan ini mencegah koreksi ukuran kotak menjadi berlebihan pada ruangan tertutup atau rak bus terbuka luas (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas dimensi efektif: $H_{eff} = \min(H_{enc}, 1244{,}6\text{ mm})$ dan $W_{eff} = \min(W_{enc}, 1244{,}6\text{ mm})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas bukaan $A_{open} = H_{eff} \times W_{eff}$; apabila kedua sisi bernilai 1.244,6 mm, luas tepat sama dengan $1{,}549\text{ m}^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah ruang kabinet switchgear memiliki kompartemen selebar $W_{enc} = 1800\text{ mm}$ dan setinggi $H_{enc} = 900\text{ mm}$. Nilai yang masuk persamaan $CF$ adalah $W_{eff} = 1244{,}6\text{ mm}$ dan $H_{eff} = 900\text{ mm}$, sehingga luas efektif $A_{eff} = 1{,}2446 \times 0{,}900 = 1{,}120\text{ m}^2$. Latihan 7.4: Tentukan $H_{eff}$, $W_{eff}$, dan luas efektif ($\text{m}^2$) untuk kompartemen busbar berukuran $H = 1400\text{ mm}$ dan $W = 1600\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Walaupun dimensi besar dipotong ke 1.244,6 mm, hasil perhitungan tetap wajib diberi catatan batas pemodelan di laporan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat menghitung $EES$ dan $CF$ di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan dimensi ruang total (misalnya 6000 mm × 3000 mm) tanpa memotong nilai ke 1.244,6 mm.</p>
  </details>
  <details>
  <summary><h3>E. Aturan batas durasi busur 2 detik (2-second rule)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rasionalisasi aturan praktis pemotongan waktu maksimum 2 detik saat tidak ada halangan fisik yang mencegah pekerja menjauh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika waktu kliring pemutus sangat panjang (misalnya 5–10 detik), IEEE 1584 mengizinkan pembatasan durasi evaluasi maksimum 2 detik dengan syarat jelas (Sumber: IEEE Std 1584-2018).</li>
    <li>Dasarnya adalah asumsi pekerja dapat bereaksi dan bergerak keluar dari jangkauan langsung busur dalam 2 detik (Sumber: IEEE Std 1584-2018).</li>
    <li>Aturan 2 detik tidak boleh dipakai bila pekerja bekerja di ruang sangat sempit, terikat harness jatuh, atau sulit meloloskan diri cepat (Sumber: NFPA 70E-2024).</li>
    <li>Pada kondisi terhalang, studi wajib memakai waktu kliring aktual perangkat proteksi hulu (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi evaluasi: $T_{eval} = \min(T_{TCC}, 2{,}0\text{ s})$ hanya jika syarat akses meloloskan diri terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan secara eksplisit pada laporan studi setiap bus yang dipotong oleh aturan 2 detik beserta alasan teknis dan apakah ada risiko terperangkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bus sekunder trafo memiliki proteksi hulu yang baru trip pada $T_{TCC} = 4{,}8\text{ s}$. Apabila energi insiden pada $2{,}0\text{ s}$ adalah $18{,}5\text{ cal/cm}^2$, maka bila dipakai waktu penuh $4{,}8\text{ s}$ (untuk pekerja terikat di tangga sempit), energi melambung menjadi $18{,}5 \times \frac{4{,}8}{2{,}0} = 44{,}4\text{ cal/cm}^2$. Latihan 7.5: Sebuah panel di ruang bawah tanah sempit memiliki energi insiden $14{,}0\text{ cal/cm}^2$ jika dipotong pada 2,0 s, tetapi waktu trip aktual relai adalah 3,6 s. Hitung energi insiden aktual yang harus dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan aturan 2 detik secara membabi buta pada ruang bawah tanah/manhole merupakan pelanggaran serius analisis keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung erat dengan pembacaan kurva TCC pada Bab 12 dan prosedur kerja ruang terbatas pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta bahwa panel dipotong pada 2 detik sehingga pemilik fasilitas mengira pemutus mampu trip dalam 2 detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Lima Konfigurasi Elektroda: VCB, VCBB, HCB, VOA, dan HOA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan definisi fisik, contoh peralatan nyata, dan perilaku pancaran plasma dari kelima konfigurasi elektroda resmi IEEE Std 1584-2018.</p>
  <details>
  <summary><h3>A. VCB — Vertical Conductors inside a Metal Box</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali geometri busbar vertikal di dalam kompartemen logam dan alasan mengapa konfigurasi ini menjadi acuan dasar switchgear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada konfigurasi VCB, konduktor fasa tersusun vertikal sejajar di dalam kotak logam dengan bukaan menghadap depan (Sumber: IEEE Std 1584-2018).</li>
    <li>Busur yang bergerak ke bawah didorong gaya elektrodinamik namun tidak langsung menumbuk penghalang isolasi di ujungnya (Sumber: IEEE Std 1584-2018).</li>
    <li>Contoh tipikal meliputi bagian riser vertikal MCC, switchgear tertentu, dan panel distribusi bertumpuk tanpa sekat bawah (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada banyak kasus tegangan rendah, VCB menghasilkan energi insiden lebih rendah dibandingkan HCB maupun VCBB (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi: `VCB` (Vertical Conductors/Electrodes inside a metal Box/enclosure).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi visual di lapangan: pastikan busbar fasa vertikal telanjang tidak berakhir tepat di atas lempeng penghalang isolasi horizontal dekat bukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IEEE 1584-2018 Annex D.2 (`VCB`, 480 V, 45 kA, $G = 32\text{ mm}$), energi insiden rata-rata adalah $2{,}77\text{ cal/cm}^2$ ($11{,}585\text{ J/cm}^2$) dan kasus arus tereduksi adalah $12{,}70\text{ cal/cm}^2$ ($53{,}156\text{ J/cm}^2$). Latihan 8.1: Identifikasi apakah panel busbar vertikal tanpa sekat bawah dengan pintu logam depan dan $D_{enc} = 350\text{ mm}$ cocok dimodelkan sebagai `VCB`, dan sebutkan dua data dimensi wajib yang harus dicatat.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi VCB hanya tepat bila arah terminasi atau busbar yang sedang diinteraksi pekerja benar-benar vertikal dan bebas penghalang ujung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pembanding bagi VCBB (subbab B) dan HCB (subbab C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan `VCB` secara otomatis untuk semua panel listrik tanpa membuka gambar tata letak internal atau inspeksi.</p>
  </details>
  <details>
  <summary><h3>B. VCBB — Vertical Conductors terminating in an Insulating Barrier</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme pemantulan energi ke arah depan akibat penghalang isolasi di ujung busbar vertikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>VCBB terjadi saat elektroda vertikal berakhir di pelat penghalang isolasi (insulating barrier), seperti dudukan pemutus atau sekat kompartemen (Sumber: IEEE Std 1584-2018).</li>
    <li>Gaya Lorentz mendorong plasma menghantam penghalang isolasi lalu membelokkan awan plasma langsung ke arah bukaan pintu depan (Sumber: IEEE Std 1584-2018).</li>
    <li>Efek pembelokan ini menyebabkan energi insiden VCBB sering lebih tinggi secara signifikan daripada VCB pada kondisi arus dan waktu yang sama (Sumber: IEEE Std 1584-2018).</li>
    <li>Contoh umum meliputi terminasi atas pemutus tenaga tipe molded case (MCCB) dan bagian busbar yang melewati bushing pelat isolasi (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi: `VCBB` (Vertical Conductors/Electrodes inside a metal Box terminating in an insulating Barrier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah terdapat pelat isolasi tegak lurus tepat di ujung lintasan bawah busbar vertikal; jika ya, wajib alihkan model dari `VCB` ke `VCBB`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sebuah kompartemen memiliki $E_{VCB} = 9{,}2\text{ cal/cm}^2$, keberadaan penghalang isolasi pada terminasi bawah dapat menaikkan energi insiden menjadi $E_{VCBB} = 13{,}8\text{ cal/cm}^2$ (kenaikan 50%). Latihan 8.2: Hitung persentase selisih energi insiden jika insinyur salah memilih `VCB` ($8{,}4\text{ cal/cm}^2$) padahal kondisi lapangan sebenarnya `VCBB` ($12{,}6\text{ cal/cm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Peningkatan penggunaan sekat isolasi internal pada panel modern justru harus ditinjau ulang karena memicu perilaku VCBB.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan temuan gaya elektrodinamik busur pada Bab 3.E dalam pemodelan empiris.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tambahan sekat isolasi di bawah busbar vertikal selalu mengurangi energi insiden di depan pintu panel.</p>
  </details>
  <details>
  <summary><h3>C. HCB — Horizontal Conductors inside a Metal Box</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa orientasi konduktor horizontal yang mengarah ke pekerja menghasilkan fluks energi tertinggi dalam pengujian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada HCB, elektroda atau stab pemutus tersusun horizontal mengarah lurus keluar menuju bukaan pintu panel (Sumber: IEEE Std 1584-2018).</li>
    <li>Gaya magnetik mendorong plasma lurus menembak ke arah dada dan wajah pekerja (directional plasma jet) (Sumber: IEEE Std 1584-2018).</li>
    <li>Energi insiden HCB sering menjadi yang tertinggi di antara seluruh lima konfigurasi IEEE 1584-2018 (Sumber: IEEE Std 1584-2018).</li>
    <li>Contoh klasik adalah stab busbar belakang pemutus daya draw-out (ACB/VCB) dan terminasi lug horizontal menghadap pintu (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi: `HCB` (Horizontal Conductors/Electrodes inside a metal Box).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib memilih `HCB` ketika melakukan evaluasi pekerjaan racking CB draw-out atau inspeksi kompartemen belakang dengan ujung busbar mengarah ke teknisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu panel switchgear tegangan rendah 480 V, $I_{bf} = 35\text{ kA}$, konfigurasi `HCB` dapat mencapai $24{,}5\text{ cal/cm}^2$ sementara `VCB` pada durasi serupa hanya sekitar $11{,}8\text{ cal/cm}^2$ (lebih dari $2\times$ lipat). Latihan 8.3: Jika sebuah bus switchgear 480 V dengan $I_{bf} = 40\text{ kA}$ awalnya dimodelkan sebagai `VCB` ($E = 10{,}2\text{ cal/cm}^2$), tetapi inspeksi racking menunjukkan stab horizontal (`HCB`) yang menaikkan $E$ sebesar $2{,}2\times$, hitung energi insiden revisi dan bandingkan dengan batas 40 cal/cm².</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan menetapkan `VCB` pada kompartemen stab draw-out horizontal adalah salah satu penyebab utama label arc flash terlalu rendah (under-estimation).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan utama untuk mitigasi remote racking pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai asumsi `VCB` untuk kompartemen pemutus draw-out padahal stab fasa jelas menonjol horizontal menghadap pintu.</p>
  </details>
  <details>
  <summary><h3>D. VOA — Vertical Conductors in Open Air</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perilaku busur api konduktor vertikal tanpa dinding pantul enklosur pada instalasi luar ruang atau rangka terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>VOA mewakili konduktor vertikal di udara terbuka tanpa kotak logam di sekelilingnya (Sumber: IEEE Std 1584-2018).</li>
    <li>Energi radiasi menyebar merata ke segala arah (360°) sehingga fluks panas di depan pekerja jauh lebih kecil dibanding di dalam kotak (Sumber: IEEE Std 1584-2018).</li>
    <li>Tidak ada faktor koreksi ukuran kotak ($CF = 1$) karena tidak ada dinding pantul maupun semburan konvektif terarah (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Contoh aplikasi meliputi terminasi riser terbuka, tiang tegangan menengah luar ruang, dan rel bus telanjang pada gardu terbuka (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi: `VOA` (Vertical Conductors/Electrodes in Open Air); koreksi kotak $CF = 1{,}00$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tidak ada dinding logam di jarak dekat belakang maupun samping yang dapat memantulkan atau mengarahkan plasma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila busur di dalam panel `VCB` menghasilkan $E = 14{,}0\text{ cal/cm}^2$, busur pada kondisi arus dan jarak sama di udara terbuka (`VOA`) umumnya berada di kisaran $4{,}0\text{–}6{,}5\text{ cal/cm}^2$ akibat hilangnya pemusatan enklosur. Latihan 8.4: Jelaskan dua alasan fisika mengapa nilai $CF$ tidak berlaku untuk konfigurasi `VOA` serta berikan dua contoh aset nyata di fasilitas industri.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan `VOA` pada panel tanpa pintu penutup (open-front) tetap tidak sah karena dinding samping dan belakang masih memantulkan energi.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan `HOA` pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap panel yang pintunya sedang terbuka lebar dapat dimodelkan sebagai `VOA`.</p>
  </details>
  <details>
  <summary><h3>E. HOA — Horizontal Conductors in Open Air</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali konfigurasi elektroda horizontal di udara terbuka seperti saluran udara atau busbar gardu induk terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HOA memodelkan konduktor horizontal yang tidak tertutup enklosur logam (Sumber: IEEE Std 1584-2018).</li>
    <li>Tanpa dinding kotak, faktor koreksi enklosur ditetapkan $CF = 1$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Gaya Lorentz tetap dapat menggerakkan busur di sepanjang konduktor horizontal menuju ujung terbuka (Sumber: IEEE Std 1584-2018).</li>
    <li>Contoh tipikal meliputi saluran udara tegangan menengah (SUTM) telanjang dan konduktor bus gardu induk terbuka (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode konfigurasi: `HOA` (Horizontal Conductors/Electrodes in Open Air).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `HOA` untuk pekerjaan pada penghantar terbuka horizontal di bawah 15 kV; untuk tegangan di atas 15 kV beralih ke Persamaan Lee.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jaringan saluran udara 13,8 kV dengan celah antar-fasa $G = 200\text{ mm}$ dan $I_{bf} = 12\text{ kA}$, konfigurasi yang tepat adalah `HOA`. Nilai $G = 200\text{ mm}$ masih sah dalam batas 19,05–254 mm IEEE 1584-2018. Latihan 8.5: Bandingkan kecocokan konfigurasi (`HOA` vs `HCB` vs Lee) untuk: (a) bus udara 11 kV terbuka; (b) stab pemutus draw-out 11 kV di dalam switchgear; (c) saluran udara 20 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati pada saluran udara panjang yang memiliki jarak antar-fasa melampaui 254 mm; di atas batas tersebut perhitungan masuk kategori ekstrapolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pemetaan seluruh 5 konfigurasi resmi IEEE 1584-2018.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan `HOA` untuk menghitung bahaya pada box junction kabel tegangan menengah di dalam dinding baja.</p>
  </details>
  <details>
  <summary><h3>F. Prosedur audit visual untuk memilih konfigurasi yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa praktis bagi insinyur lapangan saat menetapkan konfigurasi elektroda dan mengidentifikasi kasus campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu panel switchgear dapat memiliki lebih dari satu konfigurasi berbeda di kompartemen busbar utama, kompartemen CB, dan kompartemen kabel (Sumber: IEEE Std 1584-2018).</li>
    <li>Jika kompartemen mencampur busbar vertikal dan stab horizontal yang mungkin disentuh dalam tugas berbeda, pilih konfigurasi paling konservatif atau hitung keduanya (Sumber: NFPA 70E-2024).</li>
    <li>Foto inspeksi internal (diambil saat padam atau lewat gambar pabrikan terverifikasi) wajib dilampirkan pada arsip studi (Sumber: IEEE Std 1584-2018).</li>
    <li>Ketidakpastian orientasi konduktor tidak boleh diselesaikan dengan memilih konfigurasi energi terendah (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan selubung terburuk (*bounding envelope*): $E_{label} = \max(E_{VCB}, E_{VCBB}, E_{HCB})$ apabila akses tugas menyentuh zona campuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 4 langkah: (1) identifikasi keberadaan enklosur logam; (2) tentukan orientasi konduktor (vertikal/horizontal); (3) periksa keberadaan penghalang isolasi ujung; (4) ukur $H_{enc}, W_{enc}, D_{enc}, G$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel LVMDP, kompartemen kabel masuk memiliki lug vertikal tanpa penghalang (`VCB`, $E = 8{,}6\text{ cal/cm}^2$), sedangkan laci ACB draw-out memiliki stab horizontal (`HCB`, $E = 18{,}9\text{ cal/cm}^2$). Apabila dipasang satu label pintu depan untuk seluruh panel, nilai konservatif $18{,}9\text{ cal/cm}^2$ harus dipakai. Latihan 8.6: Susun keputusan label (satu label vs dua label terpisah) untuk switchgear 6,6 kV yang kompartemen busbarnya `VCBB` ($11{,}2\text{ cal/cm}^2$) dan kompartemen CB-nya `HCB` ($21{,}4\text{ cal/cm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap asumsi konfigurasi wajib dapat ditelusuri kembali ke bukti foto atau gambar manufaktur pada dokumen studi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang masukan bagi seluruh perhitungan di Bab 9–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil gambar brosur katalog umum yang berbeda dengan tata letak fisik internal panel aktual di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Arus Busur Rata-Rata dan Faktor Variasi Arus (Iarc dan Iarc,min)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus arus busur rata-rata IEEE 1584-2018 pada tiga jangkar tegangan, metode interpolasi arus, serta koreksi variasi arus minimum untuk pengujian waktu kliring proteksi.</p>
  <details>
  <summary><h3>A. Persamaan arus busur rata-rata pada tiga tegangan jangkar</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur logaritmik dan polinomial derajat 6 pada Persamaan (1) IEEE 1584-2018 untuk menghitung $I_{arc}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan (1) menghitung arus busur RMS rata-rata ($I_{arc}$) pada tiga tegangan acuan: 600 V, 2.700 V, dan 14.300 V (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Bentuk matematisnya menggabungkan suku logaritma arus gangguan ($\lg I_{bf}$), celah ($\lg G$), dan polinomial orde 6 terhadap $I_{bf}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Sepuluh koefisien empiris ($k_1$ hingga $k_{10}$) bernilai unik untuk setiap kombinasi konfigurasi dan jangkar tegangan (Sumber: IEEE Std 1584-2018).</li>
    <li>Hasil $I_{arc}$ selalu dinyatakan dalam kA RMS (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk resmi Persamaan (1): $I_{arc,V_{oc}} = 10^{k_1 + k_2\lg I_{bf} + k_3\lg G} \left(k_4 I_{bf}^6 + k_5 I_{bf}^5 + k_6 I_{bf}^4 + k_7 I_{bf}^3 + k_8 I_{bf}^2 + k_9 I_{bf} + k_{10}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai logaritma basis 10 (`lg`), evaluasi faktor eksponensial dan faktor polinomial secara terpisah dalam ketelitian penuh (minimal 6 angka penting), lalu kalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus acuan IEEE 1584-2018 Annex D.1 (4160 V, VCB, $I_{bf} = 15\text{ kA}$), arus busur antara pada 600 V adalah $I_{arc,600} = 11{,}117\text{ kA}$. Pada Annex D.2 (480 V, VCB, $I_{bf} = 45\text{ kA}$), $I_{arc,600} = 32{,}449\text{ kA}$. Latihan 9.1: Hitung rasio $I_{arc,600}/I_{bf}$ untuk Annex D.1 dan Annex D.2, lalu jelaskan mengapa persentasenya lebih kecil pada arus gangguan yang lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan pernah membulatkan koefisien $k_4$–$k_{10}$ secara kasar karena suku $I_{bf}^6$ sangat sensitif terhadap kesalahan pembulatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi langkah interpolasi arus pada subbab B dan variasi arus pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma natural (`ln`) alih-alih logaritma basis 10 (`log10` / `lg`) saat memprogram rumus di spreadsheet.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi linear arus busur antara 600 V, 2,7 kV, dan 14,3 kV</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Persamaan (16)–(18) untuk memperoleh arus busur akhir $I_{arc}$ pada tegangan sistem di antara jangkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem dengan $V_{oc} \le 600\text{ V}$ memakai persamaan penyesuaian tegangan rendah dari $I_{arc,600}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk $600 &lt; V_{oc} \le 2700\text{ V}$, interpolasi dilakukan antara $I_{arc,600}$ dan $I_{arc,2700}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk $2700 &lt; V_{oc} \le 15000\text{ V}$, interpolasi dilakukan antara $I_{arc,2700}$ dan $I_{arc,14300}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Nilai $I_{arc}$ akhir ini digunakan langsung untuk membaca waktu trip pertama pada kurva TCC (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk interpolasi tegangan menengah: $I_{arc,1} = \frac{I_{arc,2700} - I_{arc,600}}{2{,}1}(V_{oc} - 2{,}7) + I_{arc,2700}$; $I_{arc,2} = \frac{I_{arc,14300} - I_{arc,2700}}{11{,}6}(V_{oc} - 14{,}3) + I_{arc,14300}$ (dengan $V_{oc}$ dalam kV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $I_{arc,2700}$ dan $I_{arc,14300}$ terlebih dahulu jika $V_{oc} &gt; 2{,}7\text{ kV}$, lalu masukkan ke persamaan $I_{arc,2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan $I_{arc,2700} = 12{,}80\text{ kA}$ dan $I_{arc,14300} = 13{,}96\text{ kA}$. Untuk bus $V_{oc} = 6{,}6\text{ kV}$: $I_{arc} = \frac{13{,}96 - 12{,}80}{11{,}6}(6{,}6 - 14{,}3) + 13{,}96 = 0{,}1 \times (-7{,}7) + 13{,}96 = 13{,}19\text{ kA}$. Latihan 9.2: Hitung $I_{arc}$ akhir untuk bus $V_{oc} = 11{,}0\text{ kV}$ apabila $I_{arc,2700} = 18{,}20\text{ kA}$ dan $I_{arc,14300} = 19{,}94\text{ kA}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan $V_{oc}$ dalam kV saat memakai pembagi $2{,}1$ atau $11{,}6$, dan dalam V saat memakai pembagi $2100$ atau $11600$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan ulang untuk interpolasi energi insiden (Bab 11) dan $AFB$ (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda negatif pada suku $(V_{oc} - 14{,}3)$ sehingga menghasilkan nilai $I_{arc}$ lebih besar dari $I_{arc,14300}$.</p>
  </details>
  <details>
  <summary><h3>C. Faktor koreksi variasi arus busur (VarCf) dan arus minimum Iarc,min</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus busur tereduksi ($I_{arc,min}$) menggunakan faktor variasi empiris $VarC_f$ guna menangkap ketidakpastian busur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku busur di dunia nyata tidak konstan; hambatan plasma berfluktuasi sehingga arus efektif bisa turun di bawah rata-rata (Sumber: IEEE Std 1584-2018).</li>
    <li>Persamaan (2) mendefinisikan $I_{arc,min} = I_{arc}\,(1 - 0{,}5\,VarC_f)$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk sistem di atas 600 V, $VarC_f$ diterapkan pada arus antara sebelum interpolasi; untuk 600 V ke bawah diterapkan pada $I_{arc}$ akhir (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Semakin rendah tegangan sistem (misalnya 208–480 V), semakin besar variasi arus akibat rasio jatuh tegangan busur terhadap tegangan sumber (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan (2): $I_{arc,min} = I_{arc}\,(1 - 0{,}5\,VarC_f)$, dengan $VarC_f$ diperoleh dari fungsi polinomial 6 derajat terhadap $V_{oc}$ sesuai konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua nilai $I_{arc}$ dan $I_{arc,min}$, lalu tandai keduanya pada kurva TCC pemutus tenaga terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $I_{arc} = 28{,}793\text{ kA}$ dan $VarC_f = 0{,}2466$ (mendekati Annex D.2 pada 480 V VCB), maka $I_{arc,min} = 28{,}793 \times (1 - 0{,}5 \times 0{,}2466) = 28{,}793 \times 0{,}8767 = 25{,}243\text{ kA}$. Latihan 9.3: Sebuah bus 600 V memiliki $I_{arc} = 22{,}50\text{ kA}$ dan $VarC_f = 0{,}184$. Hitung $I_{arc,min}$ hingga dua angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $I_{arc,min}$ tidak boleh melebihi $I_{arc}$; pastikan faktor pengali $(1 - 0{,}5\,VarC_f)$ selalu berada di bawah 1,00.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pemicu kasus kedua pada pembacaan waktu kliring TCC di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faktor $0{,}5$ pada rumus berarti arus minimum adalah setengah dari $I_{arc}$ tanpa mengalikan $VarC_f$.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan sensitivitas Iarc terhadap celah konduktor (G)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai bagaimana pelebaran celah busbar meningkatkan tegangan busur, menurunkan arus $I_{arc}$, dan menggeser titik trip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelebaran celah $G$ memperpanjang lintasan plasma dan menaikkan jatuh tegangan busur $V_{arc}$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Akibatnya, arus $I_{arc}$ menurun ketika $G$ diperbesar, terutama pada sistem tegangan rendah di bawah 600 V (Sumber: IEEE Std 1584-2018).</li>
    <li>Pengaruh ganda terjadi: penurunan $I_{arc}$ cenderung menurunkan daya busur, namun jika memperlambat waktu trip proteksi maka energi insiden justru melompat naik (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Pada tegangan tinggi (mendekati 14,3 kV), sensitivitas $I_{arc}$ terhadap $G$ jauh lebih kecil karena $V_{arc} \ll V_{oc}$ (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas logaritmik dikendalikan oleh koefisien $k_3$ pada suku $k_3 \lg G$ dalam Persamaan (1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila data celah lapangan belum pasti, lakukan uji sensitivitas dua nilai ($G$ minimum dan maksimum tipikal) untuk memastikan apakah waktu trip melompati lutut kurva TCC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel 480 V, memperbesar celah dari $G_1 = 25\text{ mm}$ ke $G_2 = 38\text{ mm}$ dapat menurunkan $I_{arc}$ dari 26,4 kA ke 24,1 kA. Bila batas trip instan pemutus adalah 25,0 kA, perubahan 13 mm tersebut memindahkan titik kerja dari zona trip instan (0,04 s) ke zona tunda waktu (0,35 s). Latihan 9.4: Hitung perubahan persentase rasio waktu kliring apabila penurunan celah menyebabkan arus bergeser melewati batas pickup magnetik dari 0,35 s ke 0,045 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menganggap celah lebih kecil selalu lebih aman; uji pergeseran kurva TCC wajib dilakukan.</p>
  <h4>Keterkaitan</h4>
  <p>Berinteraksi langsung dengan desain jarak busbar dan koordinasi proteksi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan satu nilai tebakan $G$ tanpa memeriksa apakah terdapat ambang pickup instan dekat $I_{arc}$.</p>
  </details>
  <details>
  <summary><h3>E. Validasi hasil perhitungan arus busur terhadap kasus uji Annex D</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan contoh resmi Annex D.1 dan D.2 IEEE 1584-2018 untuk memverifikasi ketepatan spreadsheet atau perangkat lunak studi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum digunakan untuk studi produksi, spreadsheet atau skrip internal wajib diverifikasi terhadap kasus uji resmi IEEE 1584-2018 Annex D (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Annex D.1 menguji kasus tegangan menengah: 4160 V, VCB, $I_{bf} = 15\text{ kA}$, menghasilkan $I_{arc} = 12{,}979\text{ kA}$ dan $I_{arc,min} = 12{,}675\text{ kA}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Annex D.2 menguji kasus tegangan rendah: 480 V, VCB, $I_{bf} = 45\text{ kA}$, menghasilkan $I_{arc} = 28{,}793\text{ kA}$ dan $I_{arc,min} = 25{,}244\text{ kA}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Toleransi selisih verifikasi yang diterima secara rekayasa adalah kurang dari 0,5% (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif: $\varepsilon = \frac{|Y_{hitung} - Y_{acuan}|}{Y_{acuan}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji regresi pada minimal 3 titik (tegangan rendah VCB, tegangan menengah VCB, dan tegangan rendah HCB/VCBB) setiap kali memperbarui versi software.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila skrip Python menghasilkan $I_{arc} = 28{,}810\text{ kA}$ untuk Annex D.2 (acuan $28{,}793\text{ kA}$), galat relatifnya adalah $\varepsilon = \frac{|28{,}810 - 28{,}793|}{28{,}793} \times 100\% = 0{,}059\%$ (lulus, di bawah 0,5%). Latihan 9.5: Hitung galat relatif (%) bila sebuah spreadsheet menghasilkan $I_{arc} = 13{,}085\text{ kA}$ pada kasus uji Annex D.1 ($12{,}979\text{ kA}$) dan tentukan apakah melampaui batas toleransi 0,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil perangkat lunak yang gagal melewati uji verifikasi Annex D tidak boleh dipakai menerbitkan label keselamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian prosedur penjaminan mutu studi pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai keluaran spreadsheet buatan sendiri tanpa pernah mencocokkan dengan angka acuan resmi Annex D.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengaruh Ukuran Enklosur, Kedalaman, dan Faktor Koreksi CF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghitung Equivalent Enclosure Size (EES) dan faktor koreksi ukuran kotak (CF), serta dampak kotak dangkal versus kotak tipikal pada energi insiden.</p>
  <details>
  <summary><h3>A. Pengukuran lapangan tiga dimensi enklosur (Henc, Wenc, Denc)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan cara pengukuran tinggi, lebar, dan kedalaman internal kompartemen panel yang konsisten dengan pengujian IEEE 1584-2018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga dimensi internal yang diukur adalah tinggi bukaan ($H_{enc}$), lebar bukaan ($W_{enc}$), dan kedalaman internal ($D_{enc}$) dalam mm (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Dimensi diambil dari kompartemen tempat busbar berada (misalnya satu laci starter MCC atau satu sel switchgear), bukan tinggi total lemari luar (Sumber: IEEE Std 1584-2018).</li>
    <li>Jarak kerja tetap diukur dari bagian konduktor bertegangan terdekat ke wajah/dada pekerja, bukan dari permukaan luar pintu (Sumber: IEEE Std 1584-2018).</li>
    <li>Jika terdapat sekat logam penuh antar-kompartemen, masing-masing kompartemen dimodelkan sebagai enklosur terpisah (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol dimensi: $H_{enc}$ (mm), $W_{enc}$ (mm), $D_{enc}$ (mm). Konversi dari inci: $1\text{ in} = 25{,}4\text{ mm}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pita ukur non-konduktif (fiberglass) hanya saat peralatan dalam kondisi terverifikasi padam (ESWC) atau rujuk gambar dimensional pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar pabrikan menunjukkan ukuran kompartemen MCC dalam inci: $24\text{ in} \times 20\text{ in} \times 12\text{ in}$. Dalam satuan SI: $H_{enc} = 24 \times 25{,}4 = 609{,}6\text{ mm}$, $W_{enc} = 508{,}0\text{ mm}$, $D_{enc} = 304{,}8\text{ mm}$. Latihan 10.1: Konversikan ukuran panel kontrol $18\text{ in} \times 16\text{ in} \times 7\text{ in}$ ke milimeter dan periksa apakah kedalamannya di bawah batas $203{,}2\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggunakan pita ukur logam di dekat bagian bertegangan saat survei panel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan wajib untuk penentuan klasifikasi kotak pada subbab B dan $EES$ pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dimensi total panel board 600 mm × 2000 mm padahal ruang pemutus berada dalam kotak dalam tersendiri berukuran 400 mm × 500 mm.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi kotak tipikal (typical) versus dangkal (shallow)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kriteria kedalaman enklosur yang menuntut koefisien kotak dangkal versus kotak tipikal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi kotak dangkal (*shallow*) hanya berlaku untuk sistem bertegangan di bawah 600 V dengan kedalaman $D_{enc} \le 203{,}2\text{ mm}$ (8 inci) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Pada tegangan di atas 600 V, seluruh enklosur selalu diklasifikasikan sebagai *typical* terlepas dari kedalamannya (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Kotak dangkal cenderung menahan pantulan lebih dekat ke mulut bukaan dan mengubah sensitivitas ukuran kotak terhadap energi (Sumber: IEEE Std 1584-2018).</li>
    <li>Contoh panel *shallow* meliputi panel beban dinding (*lighting panelboard*) tegangan 220/380 V berprofil tipis (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat logika *shallow*: $(V_{oc} &lt; 600\text{ V}) \land (D_{enc} \le 203{,}2\text{ mm})$. Selain itu masuk kelas *typical*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tegangan nominal terlebih dahulu sebelum memeriksa kedalaman agar tidak salah memakai tabel koefisien `Shallow` pada sistem 690 V atau 4,16 kV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) Panel penerangan 400 V, $D_{enc} = 150\text{ mm}$ masuk kelas *shallow*. (2) Panel LVMDP 400 V, $D_{enc} = 600\text{ mm}$ masuk kelas *typical*. (3) Panel 690 V, $D_{enc} = 190\text{ mm}$ masuk kelas *typical* karena $V_{oc} &gt; 600\text{ V}$. Latihan 10.2: Klasifikasikan tiga panel berikut (*typical* atau *shallow*): (a) 480 V, $D = 200\text{ mm}$; (b) 480 V, $D = 250\text{ mm}$; (c) 2400 V, $D = 190\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menganggap panel tipis 150 mm selalu lebih kecil energinya dibanding panel dalam 400 mm adalah kekeliruan fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan pilihan persamaan $CF$ pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koefisien `Shallow` untuk kubikel 3,3 kV yang tipis atau lupa menerapkan `Shallow` pada panel penerangan 400 V berprofil 140 mm.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Equivalent Enclosure Size (EES)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan nilai ukuran enklosur ekuivalen ($EES$) dalam inci dari dimensi terukur $H_{enc}$ dan $W_{enc}$ serta aturan pembatasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebelum menghitung $CF$, tinggi dan lebar yang melebihi 1.244,6 mm (49 inci) dipotong pada 49 inci (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Nilai $EES$ dihitung sebagai rata-rata antara tinggi efektif ($H_1$) dan lebar efektif ($W_1$) dalam inci (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk kotak tipikal, batas referensi minimum berlaku saat $EES &gt; 20\text{ inci}$ ($508\text{ mm}$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Konversi satuan mm ke inci pada rumus IEEE dilakukan dengan membagi `25,4` (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus dasar: $EES = \frac{H_1 + W_1}{2}$, dengan $H_1$ dan $W_1$ dimensi efektif dalam inci setelah penerapan batas maksimum 49 inci dan penyesuaian konfigurasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $EES$ persis dalam inci ketika dimasukkan ke persamaan polinomial faktor koreksi $CF$ dari Tabel 7 IEEE 1584-2018.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kompartemen `VCB` memiliki $H_{enc} = 610\text{ mm}$ ($24{,}02\text{ in}$) dan $W_{enc} = 508\text{ mm}$ ($20{,}00\text{ in}$). Rata-rata dasarnya $EES = \frac{24{,}02 + 20{,}00}{2} = 22{,}01\text{ in}$. Karena lebih besar dari 20 inci, $CF$ akan lebih besar dari 1,00 untuk kotak tipikal. Latihan 10.3: Hitung $EES$ (inci) untuk kompartemen `VCB` berukuran $H_{enc} = 914{,}4\text{ mm}$ dan $W_{enc} = 762\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati mencampur satuan mm ke dalam rumus $CF$ yang mengharapkan $EES$ dalam inci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi variabel input tunggal untuk persamaan faktor koreksi $CF$ pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memotong nilai $H_{enc}$ atau $W_{enc}$ yang di atas 1244,6 mm sebelum menghitung rata-rata $EES$.</p>
  </details>
  <details>
  <summary><h3>D. Rumus faktor koreksi ukuran kotak (CF) dan koefisien b1–b3</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan struktur polinomial kuadratik $CF$ berdasarkan Tabel 7 IEEE 1584-2018 untuk kelas *typical* dan *shallow*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor koreksi ukuran kotak ($CF$) memodifikasi energi insiden dan jarak $AFB$ relatif terhadap kotak standar 20 inci × 20 inci (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk kotak *typical*: $CF = b_1 EES^2 + b_2 EES + b_3$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk kotak *shallow*: $CF = \frac{1}{b_1 EES^2 + b_2 EES + b_3}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Koefisien $b_1, b_2, b_3$ ditentukan khusus untuk tiap konfigurasi (`VCB`, `VCBB`, `HCB`) (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk konfigurasi udara terbuka (`VOA`, `HOA`), faktor koreksi tidak dihitung ($CF = 1{,}00$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah $CF$ diperoleh, periksa kewajarannya: kotak lebih besar dari standar 20×20 inci biasanya menghasilkan $CF &gt; 1{,}0$ (dalam konteks pembagi $\lg(1/CF)$ sehingga $E$ berkurang!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IEEE 1584-2018 Annex D.1 (4160 V, VCB), diperoleh $CF = 1{,}284$; sedangkan pada Annex D.2 (480 V, VCB), diperoleh $CF = 1{,}085$. Karena masuk sebagai suku $\lg(1/CF)$ di dalam eksponen 10, energi insiden dibagi tepat oleh $CF$: untuk Annex D.1, faktor pengali adalah $1/1{,}284 = 0{,}779$ (penurunan 22,1% akibat kotak lebih besar). Latihan 10.4: Hitung persentase perubahan energi insiden akibat ukuran kotak pada kasus Annex D.2 yang memiliki $CF = 1{,}085$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan posisi $CF$ berada di penyebut ($\lg(1/CF)$); membalik menjadi $\lg(CF)$ akan memberi arah fisika yang terbalik.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dimasukkan ke Persamaan Energi Insiden Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kotak lebih besar selalu memperbesar energi insiden tanpa memahami mekanisme pembagian energi ke volume ruang lebih luas.</p>
  </details>
  <details>
  <summary><h3>E. Dampak kesalahan estimasi ukuran kotak terhadap label energi insiden</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkuantifikasi sensitivitas angka energi insiden terhadap salah ukur lebar/tinggi kompartemen atau salah memilih kelas *shallow*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah memakai ukuran kotak standar 20×20 inci pada switchgear besar dapat membuat energi insiden terlalu tinggi (terlalu konservatif) hingga 25%–35% (Sumber: IEEE Std 1584-2018).</li>
    <li>Sebaliknya, memakai ukuran kotak besar untuk laci starter MCC kecil dapat meremehkan energi insiden secara berbahaya (Sumber: IEEE Std 1584-2018).</li>
    <li>Pengaruh $CF$ juga merambat ke nilai Arc Flash Boundary ($AFB$) melalui relasi eksponensial jarak (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Oleh sebab itu, dokumentasi foto dengan penggaris acuan sangat membantu audit akurasi dimensi (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio energi akibat dua nilai faktor koreksi kotak berbeda: $\frac{E_2}{E_1} = \frac{CF_1}{CF_2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat melakukan skrining cepat tanpa dimensi aktual, gunakan ukuran kotak konservatif terkecil yang masuk akal lalu tandai sebagai 'sementara menunggu verifikasi dimensi'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sebuah laci MCC sebenarnya memiliki $CF_1 = 0{,}92$ (kotak kecil), namun insinyur keliru memakai ukuran panel besar dengan $CF_2 = 1{,}25$, energi insiden yang dilaporkan terhitung $E_2 = E_1 \times \frac{0{,}92}{1{,}25} = 0{,}736\,E_1$ (terlalu rendah 26,4%!). Latihan 10.5: Jika nilai energi insiden benar adalah $10{,}8\text{ cal/cm}^2$ dengan $CF = 0{,}95$, hitung nilai keliru yang muncul bila software memakai $CF = 1{,}28$ akibat kesalahan input ukuran lemari.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggunakan nilai dimensi default software sebagai data permanen pada label keselamatan akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi audit mutu data masukan Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginput ukuran satu rak lemari gabungan untuk mewakili satu kompartemen pemutus kecil di dalamnya.</p>
  </details>
  <details>
  <summary><h3>F. Kasus khusus: enklosur berlubang, pintu kaca, dan panel non-standar</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas penafsiran model kotak ketika konstruksi panel memiliki bukaan belakang, kisi ventilasi besar, atau penutup akrilik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $CF$ IEEE 1584-2018 diturunkan dari kotak baja tertutup 5 sisi dengan 1 sisi bukaan depan menghadap sensor (Sumber: IEEE Std 1584-2018).</li>
    <li>Penambahan kisi ventilasi besar atau jalur pelepas tekanan atas dapat mengubah dinamika arc blast, namun model termal $E$ tetap mengasumsikan bukaan depan konservatif (Sumber: IEEE Std 1584-2018).</li>
    <li>Jendela pengamatan kaca/polikarbonat biasa tidak melindungi terhadap energi insiden tinggi apabila pecah oleh tekanan busur (Sumber: NFPA 70E-2024).</li>
    <li>Panel non-logam (fiberglass/polikarbonat) dapat terbakar atau meleleh saat busur internal dan tidak memberikan peredaman pantulan seperti baja (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi batas geometris: panel dengan sisi belakang terbuka harus dievaluasi pada sisi kerja masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat anomali material enklosur pada catatan kaki laporan studi dan tinjau apakah potensi kebakaran sekunder memerlukan kontrol tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah switchgear memiliki jendela inspeksi akrilik tipis di pintu depan. Saat busur dengan rapat energi $e_v = 400\text{ kJ/m}^3$ terjadi, jendela akrilik dapat pecah dalam kurang dari 15 ms sehingga bukaan efektif penuh tetap terbuka menghadap operator. Latihan 10.6: Identifikasi dua keterbatasan pemodelan IEEE 1584-2018 pada kotak distribusi luar ruang berbahan polikarbonat (non-logam) dan sarankan langkah konservatif yang aman.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang menganggap panel plastik atau pintu akrilik sebagai penghalang arc-resistant.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke mitigasi switchgear tahan busur pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi nilai energi insiden dengan alasan pintu panel memiliki lubang ventilasi di bagian atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Persamaan Energi Insiden dan Interpolasi Tegangan Menengah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur lengkap persamaan energi insiden ($E$) IEEE 1584-2018, pengaruh eksponen $k_1$–$k_{13}$, teknik interpolasi, dan perbedaan ekstrem hasil pada arus rata-rata versus tereduksi.</p>
  <details>
  <summary><h3>A. Anatomi persamaan energi insiden IEEE 1584-2018</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah setiap faktor fisik dalam persamaan energi insiden $E$ (satuan $\text{J/cm}^2$ dan $\text{cal/cm}^2$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor konstanta depan $\frac{12{,}552}{50}\,T$ mengonversi keluaran dasar energi pada durasi referensi 50 ms ke durasi aktual $T$ (ms) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Di dalam pangkat 10 terdapat kontribusi celah ($k_2\lg G$), polinomial $I_{bf}$ derajat 7, jarak kerja ($k_{12}\lg D$), arus busur ($k_{13}\lg I_{arc}$), dan ukuran kotak ($\lg(1/CF)$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Konstanta $12{,}552\text{ J/cm}^2$ sama persis dengan $3{,}0\text{ cal/cm}^2$ ($3{,}0 \times 4{,}184 = 12{,}552$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Hasil langsung persamaan adalah $\text{J/cm}^2$; pembagian dengan 4,184 menghasilkan $\text{cal/cm}^2$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk resmi: $E = \frac{12{,}552}{50}\,T\,10^{k_1 + k_2\lg G + k_3\frac{I_{arc}}{k_4 I_{bf}^7 + \cdots + k_{10} I_{bf}} + k_{11}\lg I_{bf} + k_{12}\lg D + k_{13}\lg I_{arc} + \lg(1/CF)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai $E$ pada ketiga jangkar tegangan ($E_{600}$, $E_{2700}$, $E_{14300}$) dengan memasukkan arus busur jangkar yang bersesuaian, lalu baru lakukan interpolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi faktor konversi depan: jika $T = 100\text{ ms}$, maka $\frac{12{,}552}{50}\times 100 = 25{,}104\text{ J/cm}^2$, yang setara tepat dengan $25{,}104 / 4{,}184 = 6{,}00\text{ cal/cm}^2$. Latihan 11.1: Hitung nilai faktor pengali depan (dalam $\text{J/cm}^2$ dan $\text{cal/cm}^2$) untuk durasi busur $T = 180\text{ ms}$ (9 siklus pada 50 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan durasi $T$ dimasukkan dalam milidetik (ms), bukan detik (s); memasukkan detik mengecilkan hasil sebesar 1.000 kali lipat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perhitungan $I_{arc}$ dari Bab 9 dan $CF$ dari Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan satuan $T$ dalam detik ke rumus berbasis 50 ms tanpa konversi $\times 1000$.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi linear energi insiden pada sistem 601 V hingga 15 kV</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus interpolasi tiga jangkar untuk menentukan energi insiden akhir pada sistem tegangan menengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sistem $600 &lt; V_{oc} \le 2700\text{ V}$, interpolasi dilakukan antara $E_{600}$ dan $E_{2700}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk sistem $2700 &lt; V_{oc} \le 15000\text{ V}$, interpolasi dilakukan antara $E_{2700}$ dan $E_{14300}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Perhitungan interpolasi wajib memakai durasi kliring $T$ yang sama (diperoleh dari pembacaan TCC pada arus $I_{arc}$ akhir) pada ketiga jangkar tegangan (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Untuk kasus arus tereduksi, ulangi seluruh proses memakai $I_{arc,min}$ dan durasi kliring kedua $T_{min}$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi tegangan menengah: $E_1 = \frac{E_{2700} - E_{600}}{2{,}1}(V_{oc} - 2{,}7) + E_{2700}$; $E_2 = \frac{E_{14300} - E_{2700}}{11{,}6}(V_{oc} - 14{,}3) + E_{14300}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $E_{akhir,avg}$ dan $E_{akhir,min}$; laporkan nilai maksimum sebagai energi insiden desain pada bus tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bus 11,0 kV dengan $E_{2700} = 16{,}5\text{ J/cm}^2$ dan $E_{14300} = 28{,}1\text{ J/cm}^2$, maka $E_2 = \frac{28{,}1 - 16{,}5}{11{,}6}(11{,}0 - 14{,}3) + 28{,}1 = 1{,}0 \times (-3{,}3) + 28{,}1 = 24{,}80\text{ J/cm}^2$ ($5{,}93\text{ cal/cm}^2$). Latihan 11.2: Hitung energi insiden akhir (dalam $\text{J/cm}^2$ dan $\text{cal/cm}^2$) untuk bus 3,3 kV apabila $E_{2700} = 14{,}2\text{ J/cm}^2$ dan $E_{14300} = 25{,}8\text{ J/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggabungkan waktu kliring berbeda di dalam satu rumus interpolasi tegangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung saat menghitung $AFB$ pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca waktu trip pada $I_{arc,600}$ untuk menghitung $E_{600}$ dan waktu trip berbeda pada $I_{arc,14300}$ untuk menghitung $E_{14300}$.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa arus busur tereduksi (Iarc,min) bisa menghasilkan energi 4x lebih besar</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kasus nyata Annex D.2 untuk menunjukkan bahaya perubahan titik kerja dari zona trip instan ke zona tunda waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Annex D.2 (480 V, VCB, 45 kA), arus rata-rata $I_{arc} = 28{,}793\text{ kA}$ menghasilkan $E = 2{,}77\text{ cal/cm}^2$ ($11{,}585\text{ J/cm}^2$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Saat arus turun hanya 12,3% ke $I_{arc,min} = 25{,}244\text{ kA}$, pemutus jatuh ke wilayah tunda waktu yang lebih lama sehingga $E$ melompat menjadi $12{,}70\text{ cal/cm}^2$ ($53{,}156\text{ J/cm}^2$) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Lonjakan tersebut merupakan kenaikan sebesar 4,59 kali lipat hanya akibat fluktuasi arus busur wajar (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Fenomena ini paling sering terjadi tepat di dekat lutut kurva trip instan (instantaneous pickup) pemutus MCCB/ACB atau relai (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lonjakan energi: $R_E = \frac{E(I_{arc,min})}{E(I_{arc})}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali $I_{arc}$ dan $I_{arc,min}$ mengapit ambang pickup instan pemutus, selalu periksa margin setelan agar keduanya tetap di zona cepat bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Annex D.2, rasio energi tepat adalah $R_E = \frac{53{,}156}{11{,}585} = 4{,}588\times$. Bila dikombinasikan dengan perbandingan jarak, batas $AFB$ juga ikut melompat tajam dari $1{,}029\text{ m}$ ke $2{,}669\text{ m}$ ($2{,}59\times$ lebih jauh). Latihan 11.3: Hitung rasio $R_E$ pada Annex D.1 di mana $E(I_{arc}) = 12{,}152\text{ J/cm}^2$ dan $E(I_{arc,min}) = 13{,}343\text{ J/cm}^2$, lalu jelaskan mengapa lompatannya jauh lebih kecil dibanding Annex D.2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyembunyikan kasus $I_{arc,min}$ pada laporan studi adalah cacat audit keselamatan serius.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan teknik penyesuaian kurva TCC pada Bab 12 dan optimasi proteksi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus yang lebih kecil pasti menghasilkan energi insiden yang lebih kecil dalam semua situasi.</p>
  </details>
  <details>
  <summary><h3>D. Energi insiden maksimum dari dua skenario sumber (Max vs Min Utility)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa analisis sumber utilitas minimum (arus gangguan rendah) wajib dijalankan sejajar dengan sumber maksimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas gangguan utilitas atau generator bervariasi antara beban puncak (seluruh trafo paralel) dan beban ringan (satu trafo / mode darurat) (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada mode arus minimum (misalnya pasokan genset darurat), pemutus sering trip jauh lebih lambat sehingga energi insiden dapat melampaui mode jaringan PLN normal (Sumber: IEEE Std 1584-2018).</li>
    <li>Setiap skenario sumber (Max, Min, Genset, Tie-Breaker Closed/Open) harus dihitung lengkap dengan pasangan $I_{arc}$ dan $I_{arc,min}$ (Sumber: NFPA 70E-2024).</li>
    <li>Label akhir menampilkan kasus terburuk di antara seluruh mode operasi wajar fasilitas (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skenario penentu: $E_{design} = \max_{s \in S} \left\{ E_s(I_{arc}),\, E_s(I_{arc,min}) \right\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan mode operasi di laporan studi agar operator mengetahui kapan bahaya tertinggi muncul (misalnya saat kopel bus tie ditutup).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik memiliki dua skenario: (1) PLN normal ($I_{bf} = 38\text{ kA}$, trip $0{,}06\text{ s}$, $E = 5{,}4\text{ cal/cm}^2$); (2) Genset darurat ($I_{bf} = 9{,}2\text{ kA}$, trip $0{,}95\text{ s}$, $E = 19{,}8\text{ cal/cm}^2$). Label wajib mengacu pada $19{,}8\text{ cal/cm}^2$ jika kedua mode sering beroperasi. Latihan 11.4: Tentukan energi insiden desain dan rasio perbandingan dari tiga skenario operasi: Tie-Open ($7{,}2\text{ cal/cm}^2$), Tie-Closed ($14{,}6\text{ cal/cm}^2$), dan Genset-Backup ($18{,}3\text{ cal/cm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Apabila terdapat mode langka (misalnya tie-breaker hanya saat pemeliharaan), label khusus atau catatan prosedur dapat diberikan secara tegas.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan dokumentasi laporan studi lima tahunan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan studi pada arus hubung singkat maksimum utilitas dan melupakan operasi genset.</p>
  </details>
  <details>
  <summary><h3>E. Studi sensitivitas energi insiden dengan variasi parameter utama</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun metode analisis sensitivitas untuk mengetahui parameter mana yang paling menentukan lonjakan atau penurunan energi insiden.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter paling dominan terhadap $E$ berturut-turut biasanya adalah waktu kliring ($T$), jarak kerja ($D$), konfigurasi elektroda, dan arus gangguan ($I_{bf}$) (Sumber: IEEE Std 1584-2018).</li>
    <li>Plot tornado (variasi $\pm 20\%$ tiap masukan) mempermudah identifikasi prioritas rekayasa mitigasi (Sumber: IEEE Std 1584-2018).</li>
    <li>Peningkatan $I_{bf}$ hanya memperbesar $E$ jika waktu kliring tetap; jika kenaikan $I_{bf}$ memicu trip instan lebih cepat, $E$ justru turun drastis (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Sensitivitas jarak menunjukkan manfaat besar pemakaian tongkat operasi terisolasi maupun remote switching (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks sensitivitas lokal relatif: $S_x = \frac{\Delta E / E}{\Delta x / x}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk durasi busur, $S_T = 1{,}0$; untuk jarak kerja, $S_D \approx -1{,}5$ hingga $-1{,}65$; untuk $I_{bf}$, tanda $S_{I_{bf}}$ dapat negatif tepat di dekat batas trip instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel tertentu dengan $E = 15{,}0\text{ cal/cm}^2$, menaikkan jarak kerja 20% ($D: 455 \to 546\text{ mm}$) dengan eksponen $-1{,}55$ menghasilkan $E = 15{,}0 \times 1{,}2^{-1{,}55} = 11{,}31\text{ cal/cm}^2$ (turun 24,6%). Latihan 11.5: Gunakan $S_D = -1{,}6$ untuk memperkirakan persentase perubahan energi insiden apabila jarak kerja ditingkatkan dari 455 mm menjadi 600 mm (+31,9%).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas menjadi bukti kuantitatif terbaik untuk mengajukan anggaran proyek mitigasi proteksi ke manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke rekayasa mitigasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan menurunkan arus gangguan dengan mengganti trafo kecil otomatis menurunkan energi insiden tanpa mengecek perpanjangan waktu trip.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penentuan Durasi Busur dari Kurva Waktu-Arus (TCC) Proteksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembacaan waktu kliring ($T$) secara presisi dari kurva koordinasi proteksi (TCC) untuk sekering, MCCB, ACB, dan relai arus lebih, termasuk kontribusi motor dan waktu buka pemutus mekanis.</p>
  <details>
  <summary><h3>A. Arus melalui perangkat proteksi versus arus total di lokasi busur</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan arus gangguan total di busbar ($I_{arc}$) dengan arus parsial yang benar-benar mengalir melewati pemutus hulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika sebuah bus disuplai oleh dua trafo paralel atau motor lokal, arus yang melewati tiap pemutus hulu lebih kecil daripada arus busur total (Sumber: IEEE Std 1584-2018).</li>
    <li>Membaca kurva TCC memakai arus busur total alih-alih arus cabang yang melalui pemutus akan menghasilkan waktu trip terlalu cepat dan energi terlalu kecil (Sumber: IEEE Std 1584-2018).</li>
    <li>Untuk pemutus busbar dengan sumber tunggal tanpa motor besar, arus yang lewat pemutus sama dengan $I_{arc}$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Arus kontribusi motor lokal tetap harus dihitung pada $E$ dan perlahan meluruh seiring waktu (decay) (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum pembagian arus simpul bus: $I_{arc,total} = I_{hulu,1} + I_{hulu,2} + I_{motor}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu baca TCC setiap perangkat proteksi hulu memakai arus parsial yang melewatinya ($I_{hulu,k}$), lalu gunakan waktu pemutusan akhir saat seluruh kontribusi besar terisolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel 400 V mendapat suplai dari dua trafo identik paralel ($I_{hulu,1} = I_{hulu,2} = 14\text{ kA}$) sehingga arus busur total adalah $I_{arc} = 28\text{ kA}$. Relai pengumpan tiap trafo wajib dibaca pada 14 kA (bukan 28 kA!). Bila 14 kA memberi waktu trip 0,48 s sedangkan 28 kA hanya 0,12 s, salah baca menyebabkan energi insiden meleset 4 kali lipat. Latihan 12.1: Suatu bus disuplai satu trafo (18 kA) dan sekumpulan motor induksi (4,5 kA). Tentukan arus mana yang dipakai untuk membaca kurva TCC pemutus utama trafo dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecekan kontribusi cabang adalah langkah audit pertama saat memverifikasi hasil perangkat lunak arc flash.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan akurasi input waktu kliring bagi persamaan energi insiden Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai $I_{arc}$ total bus untuk membaca TCC relai pada sistem bus paralel atau loop.</p>
  </details>
  <details>
  <summary><h3>B. Membaca kurva waktu-arus (TCC) pemutus tenaga (MCCB &amp; ACB)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami pita toleransi kurva TCC (batas atas maksimum clearing time) untuk pemutus kotak cetak (MCCB) dan pemutus udara (ACB).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva TCC pabrikan memiliki pita lebar antara batas minimum trip dan batas maksimum pemutusan (clearing time) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Studi arc flash wajib menggunakan batas atas pita (maximum clearing time) agar mencakup toleransi mekanis dan penuaan perangkat (Sumber: IEEE Std 1584-2018).</li>
    <li>Waktu total kliring ACB sudah harus mencakup waktu tunda elektronik (ST/I) ditambah waktu buka mekanis kontak (3–5 siklus) (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada zona arus sangat tinggi, pemutus pembatas arus (current-limiting) mampu memangkas arus puncak sekaligus waktu kliring di bawah setengah siklus (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu total kliring: $T_{clear} = T_{relay/trip} + T_{breaker}$, dengan $T_{breaker}$ umumnya 0,05–0,08 s untuk CB tegangan menengah dan 0,03–0,05 s untuk ACB tegangan rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot garis vertikal pada $I_{arc}$ dan $I_{arc,min}$ di lembar TCC, lalu baca perpotongan dengan tepi atas (slowest edge) kurva proteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kurva relai tegangan menengah, pada arus $I_{arc} = 11{,}5\text{ kA}$, waktu operasi relai adalah $0{,}18\text{ s}$. Jika waktu buka mekanis VCB adalah 3 siklus pada 50 Hz ($3/50 = 0{,}06\text{ s}$), waktu total kliring adalah $T = 0{,}18 + 0{,}06 = 0{,}24\text{ s}$ ($240\text{ ms}$). Latihan 12.2: Hitung waktu total kliring (ms) pada jaringan 60 Hz jika relai digital memutus pada 120 ms dan waktu buka mekanis pemutus tenaga adalah 4 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang membaca tengah pita atau tepi bawah kurva TCC untuk mengurangi angka label energi insiden secara tidak sah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi diskusi proteksi MCCB/ACB pada buku rumpun proteksi di Bidang 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan waktu buka mekanis pemutus (breaker opening time) saat memakai relai terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik kliring sekering pembatas arus (current-limiting fuse)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan sekering cepat dalam memangkas energi $I^2t$ sekaligus zona batas bawah tempat waktu lebur memanjang drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada arus gangguan sangat tinggi, sekering pembatas arus meleleh dalam waktu kurang dari setengah siklus (kurang dari 10 ms pada 50 Hz) (Sumber: NFPA 70E-2024).</li>
    <li>Pita kurva sekering menampilkan kurva minimum melting (MM) dan total clearing (TC); studi wajib memakai kurva TC (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada arus busur lebih kecil (misalnya $I_{arc,min}$), waktu lebur sekering dapat memanjang tajam hingga melebihi 1–2 detik sehingga energi insiden melonjak drastis (Sumber: IEEE Std 1584-2018).</li>
    <li>NFPA 70E-2024 mengizinkan penurunan satu kategori pada kondisi tertentu di bawah 600 V bila dilindungi sekering/MCCB pembatas arus $\le 200\text{ A}$ (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi pelepasan sekering: $I^2t$ (*let-through energy*, $\text{A}^2\cdot\text{s}$), berbanding lurus dengan pemanasan busur selama durasi peleburan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan titik kerja $I_{arc,min}$ terhadap batas bawah rentang pembatasan arus (*current-limiting range*) pada kurva TC sekering.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sekering kelas J 200 A memiliki waktu total clearing $0{,}01\text{ s}$ pada $I_{arc} = 18\text{ kA}$, tetapi melambat menjadi $0{,}35\text{ s}$ apabila $I_{arc,min} = 4{,}2\text{ kA}$. Kenaikan durasi sebesar $35\times$ dapat membuat kasus $I_{arc,min}$ mendominasi label bahaya. Latihan 12.3: Hitung waktu 0,5 siklus (ms) pada jaringan 50 Hz dan 60 Hz untuk memverifikasi apakah suatu sekering benar-benar bekerja pada rentang pembatasan arus.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mengasumsikan sekering berukuran besar (misalnya 1200 A) otomatis selalu memangkas energi insiden bila arus busur minimum tidak cukup tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan strategi mitigasi sekering cepat di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kurva minimum melting alih-alih kurva total clearing ketika menghitung durasi busur sekering.</p>
  </details>
  <details>
  <summary><h3>D. Waktu tunda relai arus lebih (IEC/IEEE Inverse Curves &amp; Instantaneous)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu operasi relai digital secara analitik menggunakan persamaan kurva standar IEC 60255 atau IEEE C37.112.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relai arus lebih waktu terbalik (IDMT) memiliki waktu operasi yang mengecil tajam saat kelipatan arus terhadap setelan pickup ($M = I / I_p$) membesar (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada kurva IEC Standard Inverse (SI): $t = TMS \times \frac{0{,}14}{M^{0{,}02} - 1}$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Elemen instantaneous (50) memotong kurva tepat pada ambang pickup tinggi sehingga memberikan durasi sangat singkat (15–30 ms sebelum waktu buka CB) (Sumber: IEEE Std 1584-2018).</li>
    <li>Kesalahan setelan TMS (Time Multiplier Setting) satu tingkat saja dapat menaikkan energi insiden secara proporsional (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kelipatan arus: $M = \frac{I_{arc}}{I_{pickup}}$, dengan $I_{pickup}$ dinyatakan dalam ampere primer sesuai rasio trafo arus (CT).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_{relai}$ pada $I_{arc}$ dan $I_{arc,min}$, tambahkan waktu buka pemutus $t_{CB}$, lalu bandingkan dengan batas elemen instantaneous (50).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relai IEC SI disetel $I_p = 800\text{ A}$ dan $TMS = 0{,}20$. Pada arus busur $I_{arc} = 6400\text{ A}$, maka $M = 6400/800 = 8$. Waktu relai: $t = 0{,}20 \times \frac{0{,}14}{8^{0{,}02} - 1} = 0{,}20 \times \frac{0{,}14}{0{,}04246} = 0{,}659\text{ s}$. Jika $t_{CB} = 0{,}06\text{ s}$, maka $T = 0{,}719\text{ s}$. Latihan 12.4: Hitung waktu operasi relai (s) untuk kurva IEC SI yang sama ($I_p = 800\text{ A}$, $TMS = 0{,}20$) apabila arus gangguan turun ke $I_{arc,min} = 4800\text{ A}$ ($M = 6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati pada kejenuhan trafo arus (CT saturation) saat arus sangat tinggi yang dapat memperlambat trip atau mengubah bentuk sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik optimasi setelan relai untuk mitigasi Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva `Very Inverse` pada spreadsheet padahal relai aktual di panel diprogram memakai kurva `Standard Inverse`.</p>
  </details>
  <details>
  <summary><h3>E. Dampak kegagalan koordinasi dan peran pemutus cadangan (hulu)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi pemutus pelindung yang benar: gangguan di sisi saluran masuk (line side) pemutus hanya diputus oleh perangkat hulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan yang terjadi pada terminal masuk (line side) sebuah pemutus utama tidak dapat diputus oleh pemutus tersebut dan wajib diselesaikan oleh perangkat hulu (Sumber: IEEE Std 1584-2018).</li>
    <li>Akibatnya, energi insiden di sisi line-side panel sering jauh lebih tinggi daripada di sisi load-side/busbar (Sumber: IEEE Std 1584-2018).</li>
    <li>Pelabelan harus mencerminkan lokasi paling kritis (line side) apabila kedua sisi berada di dalam satu kompartemen tanpa penghalang (Sumber: NFPA 70E-2024).</li>
    <li>Pemasangan penghalang baja terpisah (metal-clad compartmentalization) memungkinkan pelabelan sisi beban dan sisi sumber dibedakan (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembedaan zona: $T_{bus} = T_{main\_CB}$ (hanya jika gangguan di sisi beban), sedangkan $T_{line\_side} = T_{upstream\_feeder}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara eksplisit pada SLD apakah setiap bus mencakup terminal line-side pemutus utama trafo.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel LVMDP 400 V, gangguan di busbar diputus ACB utama dalam $0{,}15\text{ s}$ ($E = 7{,}4\text{ cal/cm}^2$). Namun gangguan di lug kabel masuk sisi atas ACB hanya diputus relai sisi primer 20 kV dalam $0{,}82\text{ s}$, menghasilkan $E = 40{,}5\text{ cal/cm}^2$. Latihan 12.5: Hitung rasio selisih energi insiden antara sisi line-side ($0{,}90\text{ s}$) dan sisi load-side ($0{,}18\text{ s}$) apabila arus busur dan jarak kerjanya identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan paling fatal dalam studi arc flash adalah memutus gangguan di sisi line-side memakai kurva trip pemutus itu sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan pelabelan NFPA 70E pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang label hijau 4 cal/cm² di pintu LVMDP berdasarkan trip ACB utama padahal lug line-side terbuka di belakang pintu yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Batas waktu minimum fisik pemutus dan kejenuhan proteksi</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas bawah waktu kliring realistis serta alasan mengapa arus sangat tinggi tidak lagi mengurangi waktu pemutusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemutus tenaga mekanis memiliki batas kecepatan fisik buka kontak (umumnya tidak kurang dari 30–50 ms untuk ACB/VCB standar) (Sumber: IEEE Std 1584-2018).</li>
    <li>Pada kurva relai digital, setelah melewati pickup instan (50), waktu operasi menjadi konstan datar (definite minimum time) (Sumber: IEEE Std 1584-2018).</li>
    <li>Penambahan arus gangguan di atas titik datar hanya menaikkan energi insiden karena durasi tidak dapat dipangkas lebih jauh (Sumber: IEEE Std 1584-2018).</li>
    <li>Hanya perangkat pembatas arus super cepat (sekering cepat, pyrotechnic limiter, atau arc eliminator) yang mampu memutus di bawah 10–15 ms (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu total kliring minimum: $T_{min} = t_{relay,inst} + t_{CB,mech}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek nilai $T$ hasil pembacaan kurva; jika muncul angka tak realistis (misalnya 0,002 s pada VCB 11 kV), perbaiki waktu buka mekanis pemutus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu switchgear 11 kV memiliki relai instan $t_{relay,inst} = 0{,}015\text{ s}$ dan VCB $t_{CB,mech} = 0{,}050\text{ s}$, sehingga batas bawah waktu kliring adalah $T_{min} = 0{,}065\text{ s}$. Jika $I_{bf}$ naik dari 18 kA ke 28 kA, $T$ tetap terkunci pada 65 ms sehingga $E$ meningkat tajam. Latihan 12.6: Sebuah VCB memiliki $T_{min} = 60\text{ ms}$. Jika energi insiden pada $I_{arc} = 12\text{ kA}$ adalah $4{,}2\text{ cal/cm}^2$, perkirakan apakah energi insiden saat $I_{arc}$ melonjak dua kali lipat akan tetap aman di bawah $8\text{ cal/cm}^2$ bila $T$ tetap 60 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh memakai durasi 0 ms atau mengabaikan waktu padam busur internal pada ruang kontak pemutus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi pemilihan peredam aktif seperti arc flash relay dan crowbar pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemutus mekanis biasa mampu memotong busur secepat sekering pembatas arus dalam setengah siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arc Flash Boundary (AFB) dan Jarak Kerja (Working Distance)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan konsep jarak batas busur api (AFB) pada 1,2 cal/cm², metode penurunan persamaan AFB di IEEE 1584-2018, penentuan jarak kerja baku, dan perbandingan AFB terhadap batas kejut.</p>
  <details>
  <summary><h3>A. Definisi resmi Arc Flash Boundary (AFB) pada ambang 1,2 cal/cm²</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan AFB sebagai batas jarak pendekatan minimum tempat energi insiden tepat sama dengan 1,2 cal/cm² (5,0 J/cm²).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arc Flash Boundary adalah jarak pendekatan dari sumber busur potensial tempat energi insiden bernilai tepat 1,2 cal/cm² atau 5,0 J/cm² (Sumber: NFPA 70E-2024).</li>
    <li>Di luar AFB, risiko awal luka bakar derajat dua pada kulit terbuka dianggap berada di bawah ambang batas referensi (Sumber: NFPA 70E-2024).</li>
    <li>AFB dihitung untuk kedua kasus ($I_{arc}$ dan $I_{arc,min}$), lalu diambil jarak yang paling jauh (konservatif) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>AFB bisa jauh lebih besar maupun lebih kecil daripada Limited Approach Boundary tergantung besar energi insiden (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi definisi: $E(D = AFB) = 5{,}0\text{ J/cm}^2 = 1{,}2\text{ cal/cm}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai batas AFB secara fisik di lantai memakai pita barikade kuning/merah sementara selama pekerjaan bertegangan berlangsung agar personel non-terkualifikasi tetap berada di luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IEEE 1584-2018 Annex D.2 (480 V, VCB, 45 kA), kasus $I_{arc}$ menghasilkan $AFB = 1.029\text{ mm}$ ($1{,}03\text{ m}$), sedangkan kasus $I_{arc,min}$ menghasilkan $AFB = 2.669\text{ mm}$ ($2{,}67\text{ m}$). Nilai resmi yang dicantumkan di label adalah $2{,}67\text{ m}$. Latihan 13.1: Sebuah panel menghasilkan $AFB_1 = 890\text{ mm}$ pada $I_{arc}$ dan $AFB_2 = 1.540\text{ mm}$ pada $I_{arc,min}$. Tentukan nilai AFB label (m) dan selisih area lingkaran bahaya ($\pi r^2$, dalam $\text{m}^2$) antara keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menganggap AFB sebagai garis dinding tahan api; area luar AFB masih rentan terhadap kebisingan impuls dan proyektil jika arc blast besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong aturan pengendalian barikade dan label peralatan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil jarak AFB dari kasus $I_{arc}$ rata-rata dan mengabaikan perluasan drastis akibat $I_{arc,min}$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan aljabar persamaan AFB IEEE 1584-2018</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan jarak AFB secara langsung dengan memecahkan persamaan energi insiden terhadap jarak $D$ pada kondisi $E = 5{,}0\text{ J/cm}^2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena $D$ hanya muncul pada suku $k_{12}\lg D$ di dalam eksponen 10, persamaan energi insiden dapat dibalik eksak terhadap $D$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Pada sistem 601 V–15 kV, nilai $AFB$ dihitung di tiga jangkar tegangan ($AFB_{600}$, $AFB_{2700}$, $AFB_{14300}$) lalu diinterpolasi linear (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Konstanta $12{,}552 / 5{,}0 = 2{,}5104$ muncul di dalam logaritma sebagai $\lg(12{,}552/5{,}0) = 0{,}3997$ (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Keluaran perhitungan $AFB$ berujung dalam satuan milimeter (mm) (Sumber: IEEE 1584-2018 Calculation Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk invers jarak: $AFB = 10^{\frac{k_1 + k_2\lg G + k_3(\cdots) + k_{11}\lg I_{bf} + k_{13}\lg I_{arc} + \lg(1/CF) + \lg(12{,}552 T / (50 \times 5{,}0))}{-k_{12}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perkiraan cepat tanpa memanggil ulang koefisien lengkap, gunakan hubungan skala langsung: $AFB = D \times \left(\frac{E_J}{5{,}0}\right)^{1/(-k_{12})}$ (dengan $E_J$ dalam $\text{J/cm}^2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu panel 480 V ($D = 455\text{ mm}$, $E_{cal} = 12{,}0\text{ cal/cm}^2 = 50{,}21\text{ J/cm}^2$) dengan eksponen jarak $-k_{12} = 1{,}60$, perkiraan cepat memberi: $AFB = 455 \times (50{,}21 / 5{,}0)^{1/1{,}60} = 455 \times 10{,}042^{0{,}625} = 455 \times 4{,}228 = 1.924\text{ mm}$ ($1{,}92\text{ m}$). Latihan 13.2: Hitung perkiraan jarak $AFB$ (m) dari panel yang memiliki $E = 20{,}0\text{ cal/cm}^2$ pada $D = 455\text{ mm}$ dengan eksponen jarak $-k_{12} = 1{,}55$.</p>
  <h4>Batas Cakupan</h4>
  <p>Apabila hasil perhitungan menghasilkan $AFB &lt; 305\text{ mm}$, dokumentasikan angka secara hati-hati dengan mencatat batas bawah model jarak.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapkan segitiga perhitungan lengkap IEEE 1584 bersama Bab 9 ($I_{arc}$) dan Bab 11 ($E$).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagi $1{,}2$ untuk nilai $E$ yang masih bersatuan $\text{J/cm}^2$ (atau pembagi $5{,}0$ untuk satuan $\text{cal/cm}^2$).</p>
  </details>
  <details>
  <summary><h3>C. Penetapan jarak kerja baku (Working Distance D) per jenis peralatan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih jarak kerja $D$ yang realistis sesuai postur tubuh teknisi saat berinteraksi dengan tiap kelompok panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak kerja adalah jarak antara sumber busur potensial dengan wajah dan dada teknisi, bukan ujung jari (Sumber: NFPA 70E-2024).</li>
    <li>Peralatan tegangan rendah (panelboard, MCC, switchgear 600 V ke bawah) lazimnya memakai $D = 455\text{ mm}$ (18 inci) (Sumber: NFPA 70E-2024).</li>
    <li>Switchgear tegangan menengah (1–15 kV) menggunakan jarak kerja tipikal $D = 910\text{ mm}$ (36 inci) untuk operasi berdiri (Sumber: NFPA 70E-2024).</li>
    <li>Bila pekerjaan dilakukan dengan tongkat panjang (hot stick) pada jarak 1,8 m, label dapat mencatat jarak kerja khusus disertai prosedur tertulis (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak kerja standar: $D_{LV} = 455\text{ mm}$ (18 in), $D_{MV} = 910\text{ mm}$ (36 in).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ulang postur kerja di lapangan; jika ruang gang panel sempit sehingga teknisi membungkuk dekat busbar, kecilkan $D$ sesuai realitas fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Switchgear 11 kV menghasilkan $E = 6{,}2\text{ cal/cm}^2$ pada jarak baku $D = 910\text{ mm}$. Jika seorang teknisi membungkuk untuk membaca nomor seri di jarak $D = 500\text{ mm}$ (eksponen jarak $1{,}5$), energi melonjak menjadi $6{,}2 \times (910/500)^{1{,}5} = 6{,}2 \times 2{,}456 = 15{,}23\text{ cal/cm}^2$. Latihan 13.3: Hitung lonjakan energi insiden jika jarak kerja panel MCC 400 V ($E = 7{,}5\text{ cal/cm}^2$ pada $455\text{ mm}$) berkurang menjadi $320\text{ mm}$ dengan eksponen jarak $1{,}6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang memperbesar $D$ secara semu hanya untuk menekan angka label ke bawah kategori tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan standar jarak kerja dengan tabel NFPA 70E pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak kerja 910 mm pada panel LVMDP 400 V tempat teknisi rutin melakukan pengukuran tegangan memakai multimeter genggam.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan AFB terhadap Limited dan Restricted Approach Boundary</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketiga batas pendekatan NFPA 70E agar zona proteksi kejut dan zona proteksi busur api tidak tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limited Approach Boundary (LAB) adalah batas luar bahaya kejut bagi pekerja non-terkualifikasi tanpa pendamping (Sumber: NFPA 70E-2024).</li>
    <li>Restricted Approach Boundary (RAB) adalah batas dalam bahaya kejut tempat risiko loncatan/kontak meningkat tajam (Sumber: NFPA 70E-2024).</li>
    <li>Untuk sistem AC 301 V–1 kV dengan bagian tetap terbuka, LAB adalah 1,07 m (3 ft 6 in) dan RAB adalah 0,30 m (1 ft) (Sumber: NFPA 70E-2024 Table 130.4(E)(b)).</li>
    <li>AFB dapat melampaui LAB pada panel berenergi tinggi (misalnya $AFB = 2{,}7\text{ m} &gt; LAB = 1{,}07\text{ m}$), atau lebih kecil dari LAB pada panel kecil (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kontrol efektif bagi personel non-terkualifikasi: $D_{outer} = \max(LAB,\,AFB)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cantumkan ketiga jarak ($AFB$, $LAB$, $RAB$) secara terpisah dan jelas pada label peralatan serta formulir izin kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panel 480 V dengan $E = 12{,}7\text{ cal/cm}^2$ dan $AFB = 2{,}67\text{ m}$, batas kejut tetap $LAB = 1{,}07\text{ m}$ dan $RAB = 0{,}30\text{ m}$. Seorang pengawas non-terkualifikasi tidak boleh berdiri di jarak $1{,}8\text{ m}$ karena meskipun di luar $LAB$, ia masih berada di dalam $AFB$. Latihan 13.4: Tentukan jarak berdiri minimum aman bagi seorang tamu/pengawas non-terkualifikasi di depan panel 480 V yang memiliki $LAB = 1{,}07\text{ m}$ dan $AFB = 1{,}95\text{ m}$, serta panel kedua dengan $LAB = 1{,}07\text{ m}$ dan $AFB = 0{,}65\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketiga batas bersifat saling melengkapi dan tidak dapat saling menggantikan dalam penilaian risiko.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tabel pelabelan NFPA 70E Pasal 130.5(H) pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pekerja yang berdiri di luar jarak kejut LAB otomatis aman dari luka bakar busur api.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan lantai, barikade sementara, dan visibilitas AFB</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan penandaan visual yang jelas di ruang switchgear agar seluruh personel mematuhi AFB saat pintu panel dibuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita barikade atau tanda lantai kuning/hitam menandai batas terjauh antara AFB dan LAB selama aktivitas perawatan bertegangan (Sumber: NFPA 70E-2024).</li>
    <li>Saat pintu panel tertutup normal dan terkunci rapi tanpa indikasi gangguan, barikade AFB umumnya tidak diaktifkan untuk lalu lintas rutin (Sumber: NFPA 70E-2024).</li>
    <li>Jika jarak AFB melebihi lebar lorong kerja, akses lorong harus ditutup sementara atau dijaga petugas pengawas keselamatan (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Tanda permanen di lantai tidak boleh menjadi satu-satunya pengingat tanpa memverifikasi kesesuaiannya terhadap pemutakhiran studi 5 tahunan (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar lorong aman minimum ($W_{aisle}$) dibandingkan terhadap $AFB$ dan ruang buka pintu panel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengamanan zona: pasang barikade, tempelkan pemberitahuan 'Bahaya Arc Flash', dan pastikan jalur keluar darurat di kedua ujung lorong tidak terhalang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah ruang panel memiliki lebar lorong bebas $1{,}8\text{ m}$ dari muka switchgear hingga dinding belakang. Jika panel yang akan dibuka memiliki $AFB = 2{,}4\text{ m}$, maka seluruh lebar lorong masuk ke dalam zona bahaya; tidak ada siapa pun yang boleh melintas di belakang operator tanpa perlindungan setara. Latihan 13.5: Suatu koridor switchgear memiliki panjang 12 m dan lebar 2,0 m. Panel di tengah koridor memiliki $AFB = 2{,}8\text{ m}$. Hitung panjang segmen koridor yang wajib ditutup sementara selama pekerjaan berlangsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menempatkan barikade AFB secara menempel di belakang punggung teknisi sehingga menghambat evakuasi cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan praktik fisik ruang panel dengan audit K3 pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Melukis garis permanen AFB 1,0 m pada lantai padahal label panel hasil revisi 2018 telah naik menjadi 2,6 m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Model Energi Insiden untuk Tegangan di Atas 15 kV (Persamaan Lee)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metode estimasi konservatif Ralph Lee untuk sistem tegangan menengah-tinggi di atas 15 kV (termasuk jaringan distribusi 20 kV Indonesia), batas akurasi, dan alternatif perangkat lunak termal.</p>
  <details>
  <summary><h3>A. Kapan Persamaan Lee wajib digunakan (&gt;15 kV)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kondisi batas tempat IEEE 1584-2018 berhenti berlaku dan metode Ralph Lee mengambil alih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model empiris IEEE 1584-2018 memiliki batas atas tegangan 15.000 V tiga fasa (Sumber: IEEE Std 1584-2018).</li>
    <li>Untuk sistem di atas 15 kV (seperti 20 kV, 33 kV, 66 kV, atau 150 kV), NFPA 70E-2024 Annex D merujuk metode teoretis Ralph Lee (Sumber: Ralph H. Lee (1982)).</li>
    <li>Di Indonesia, jaringan primer PLN umumnya 20 kV sehingga sisi tegangan menengah gardu konsumen selalu berada di ranah ini (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Metode Lee berlaku lebih baik untuk busur udara terbuka; di dalam kubikel tertutup hasilnya dapat sangat konservatif (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi pemicu: $V_{LL} &gt; 15\text{ kV}$ tiga fasa AC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tegangan nominal setiap bus pada SLD; beri tanda warna berbeda untuk seluruh bus di atas 15 kV agar memakai metode Lee.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gardu induk pabrik 20 kV / 400 V, sisi kubikel incoming 20 kV wajib dihitung memakai Persamaan Lee, sedangkan bus LVMDP 400 V memakai IEEE 1584-2018. Latihan 14.1: Identifikasi metode perhitungan standar (IEEE 1584-2018 atau Lee) untuk empat bus berikut: 13,8 kV, 15,0 kV, 20,0 kV, dan 33,0 kV.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang memaksa rumus IEEE 1584-2018 untuk menghitung bus 20 kV hanya demi memperoleh angka energi insiden yang tampak lebih kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan ketentuan batas tegangan pada Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan Lee secara seragam untuk seluruh bus tegangan rendah 400 V tanpa memeriksa ketidakpraktisan angka konservatifnya.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan dan bentuk praktis rumus energi insiden Lee</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan rumus energi insiden teoretis Lee berbasis daya maksimum $0{,}5\sqrt{3} V I_{bf}$ yang dipancarkan secara sferis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lee mengasumsikan daya busur maksimum $P_{max} = 0{,}5\sqrt{3}\,V\,I_{bf}$ meradiasi seragam ke seluruh permukaan bola berjari-jari $D$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Luas permukaan bola radiasi adalah $4\pi D^2$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Bentuk praktis energi insiden Lee (SI): $E = \frac{0{,}5\sqrt{3}\,V\,I_{bf}\,t}{4\pi D^2}$ (dengan $E$ dalam $\text{J/m}^2$; dibagi $10^4$ untuk $\text{J/cm}^2$) (Sumber: Ralph H. Lee (1982)).</li>
    <li>Dalam satuan praktis NFPA 70E Annex D: $E = 2{,}142 \times 10^6\,\frac{V\,I_{bf}\,t}{D^2}$ ($\text{cal/cm}^2$, dengan $V$ dalam kV, $I_{bf}$ dalam kA, $t$ dalam s, $D$ dalam mm) (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi konstanta: $\frac{0{,}5\sqrt{3} \times 10^6}{4\pi \times 10^4 \times 4{,}184} \times 10^6$ (konversi $\text{kV}\cdot\text{kA}$ dan $\text{mm}^2$ ke $\text{m}^2$) menghasilkan faktor tepat $1{,}648 \times 10^6$ (murni sferis) atau $2{,}142 \times 10^6$ (dengan faktor konservatif Lee 1,3× untuk pantulan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor $2{,}142 \times 10^6$ (bentuk NFPA 70E Annex D.3) untuk perhitungan konservatif industri di atas 15 kV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kubikel 20 kV memiliki $I_{bf} = 16\text{ kA}$, waktu kliring $t = 0{,}15\text{ s}$, dan jarak kerja $D = 910\text{ mm}$. Energi insiden Lee: $E = \frac{2{,}142\times10^6 \times 20 \times 16 \times 0{,}15}{910^2} = \frac{1{,}02816\times10^8}{828100} = 124{,}16\text{ cal/cm}^2$. Latihan 14.2: Hitung energi insiden Lee ($\text{cal/cm}^2$) untuk gardu 33 kV, $I_{bf} = 12\text{ kA}$, $t = 0{,}10\text{ s}$, pada jarak kerja $D = 1200\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka energi insiden Lee yang sangat besar pada jarak dekat menegaskan mengapa pemeliharaan sistem 20 kV+ mengandalkan pemutusan jarak jauh dan pemadaman total.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menghitung Arc Flash Boundary Lee pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan jarak kerja $D$ atau memasukkan $D$ dalam meter ke rumus konstanta milimeter.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Arc Flash Boundary (AFB) metode Lee</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Ralph H. Lee (1982).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan jarak batas busur api ($AFB$) tepat pada ambang 1,2 cal/cm² langsung dari persamaan energi insiden Lee.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan menetapkan $E = 1{,}2\text{ cal/cm}^2$ dalam persamaan Lee dan menyelesaikan untuk $D$, diperoleh rumus tertutup $AFB$ (Sumber: Ralph H. Lee (1982)).</li>
    <li>Jarak $AFB$ Lee dalam milimeter: $AFB = \sqrt{\frac{2{,}142 \times 10^6 \, V \, I_{bf} \, t}{1{,}2}}$ (Sumber: NFPA 70E-2024).</li>
    <li>Bentuk sederhana: $AFB \approx 1336\,\sqrt{V \, I_{bf} \, t}$ (mm) atau $1{,}336\,\sqrt{V \, I_{bf} \, t}$ (m), dengan $V$ (kV), $I_{bf}$ (kA), $t$ (s) (Sumber: Ralph H. Lee (1982)).</li>
    <li>Pada tegangan tinggi, $AFB$ metode Lee dapat mencapai belasan hingga puluhan meter untuk waktu kliring lambat (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta akar: $\sqrt{2{,}142\times10^6 / 1{,}2} = \sqrt{1{,}785\times10^6} = 1336{,}04$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan $AFB$ ke meter sebelum menuliskan ke label dan cek apakah radius aman melampaui ruang pagar gardu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kasus 20 kV, $I_{bf} = 16\text{ kA}$, $t = 0{,}15\text{ s}$: $AFB = 1{,}336 \times \sqrt{20 \times 16 \times 0{,}15} = 1{,}336 \times \sqrt{48} = 1{,}336 \times 6{,}928 = 9{,}26\text{ m}$. Latihan 14.3: Hitung $AFB$ Lee (m) untuk gardu 33 kV, $I_{bf} = 12\text{ kA}$, $t = 0{,}10\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka AFB di atas 5 m memerlukan koordinasi pengosongan area gardu sebelum manuver switching berisiko.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding terhadap $AFB$ empiris IEEE 1584 di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan tanda akar sehingga hanya mengakar $t$ alih-alih hasil kali $V \cdot I_{bf} \cdot t$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan konservatifitas Lee vs IEEE 1584 di batas 15 kV</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan seberapa jauh deviasi hasil Persamaan Lee terhadap IEEE 1584-2018 tepat pada titik perbatasan tegangan 13,8–15 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di sekitar tegangan 13,8–15 kV, metode Lee sering memberikan energi insiden 2–5 kali lebih tinggi daripada model empiris IEEE 1584-2018 untuk kondisi busur bebas (Sumber: IEEE Std 1584-2018).</li>
    <li>Alasan utamanya adalah asumsi Lee bahwa 100% daya busur maksimum terkonversi menjadi radiasi panas tanpa rugi celah/arus (Sumber: Ralph H. Lee (1982)).</li>
    <li>Pada saluran terbuka tegangan menengah, metode Lee juga mengasumsikan titik transfer daya maksimum $R_{arc} = X_s$, yang sering jarang tercapai saat busur pendek (Sumber: IEEE Std 1584-2018).</li>
    <li>Perbedaan ini memicu fenomena 'lompatan label' antara kubikel 13,8 kV dan 20 kV di dalam satu gardu yang berdekatan (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konservatifitas: $R_{Lee/1584} = \frac{E_{Lee}}{E_{1584}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan catatan penjelasan teknis pada laporan studi apabila terjadi lonjakan besar tepat di perbatasan 15 kV agar tim operasi memahami sumber perbedaan metodologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bus 13,8 kV terbuka ($I_{bf} = 15\text{ kA}$, $t = 0{,}12\text{ s}$, $D = 910\text{ mm}$), metode Lee menghasilkan $E_{Lee} = \frac{2{,}142\times10^6 \times 13{,}8 \times 15 \times 0{,}12}{910^2} = 64{,}25\text{ cal/cm}^2$, sementara model `HOA` IEEE 1584-2018 mungkin sekitar $14\text{–}18\text{ cal/cm}^2$. Latihan 14.4: Hitung rasio $R_{Lee/1584}$ apabila hasil IEEE 1584-2018 pada bus 13,8 kV tersebut adalah $16{,}5\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menganggap lonjakan angka di 20 kV berarti kesalahan software; itu adalah sifat bawaan model konservatif Lee.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu tim manajemen memutuskan investasi simulasi lanjutan atau switching jarak jauh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka Lee yang terlalu konservatif untuk menggugat kelayakan sistem proteksi 20 kV yang sebenarnya sudah cepat.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif simulasi: ARCPRO untuk sistem tegangan tinggi terbuka</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan perangkat lunak khusus (ARCPRO) yang sering digunakan utilitas transmisi untuk busur satu fasa ke tanah di atas 15 kV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sistem transmisi udara terbuka di atas 15 kV, gangguan paling umum adalah satu fasa ke tanah (SLG), bukan tiga fasa simultan (Sumber: NFPA 70E-2024).</li>
    <li>Metode komersial tervalidasi uji utilitas (seperti ARCPRO) memodelkan busur satu fasa ke tanah secara lebih realistis dibanding rumus Lee tiga fasa (Sumber: NFPA 70E-2024).</li>
    <li>Parameter input tambahan mencakup tinggi konduktor, kecepatan angin, dan karakteristik busur terbuka (Sumber: NFPA 70E-2024).</li>
    <li>Metode alternatif hanya boleh dipakai bila terdokumentasi sah, ditinjau insinyur berkualifikasi, dan selaras dengan kondisi kerja riil (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan lingkup: Lee (3-fasa, konservatif, tanpa software khusus) vs ARCPRO (SLG udara terbuka, berbasis uji transmisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode Lee sebagai skrining pertama; hanya beralih ke pemodelan alternatif bila pekerjaan bertegangan pada utilitas tinggi tidak terhindarkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jaringan udara 150 kV dengan $I_{bf,3\phi} = 25\text{ kA}$, rumus Lee 3-fasa memberi angka ratusan cal/cm² yang membuat pekerjaan berjarak dekat tampak mustahil. Pemodelan busur tunggal (SLG) dengan jarak kerja hot-stick 3,5 m jauh lebih realistis. Latihan 14.5: Sebutkan dua keunggulan utama dan dua syarat penggunaan metode pemodelan alternatif di atas 15 kV sesuai praktik NFPA 70E-2024.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan SLG dilarang dipakai pada kubikel switchgear tertutup tempat gangguan awal sangat cepat tereskalasi ke tiga fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi evaluasi tegangan tinggi di samping Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pemodelan busur satu fasa untuk menekan angka energi insiden di dalam kubikel GIS/AIS tertutup.</p>
  </details>
  <details>
  <summary><h3>F. Implikasi praktis pada kubikel 20 kV PLN dan gardu pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: SNI 0225:2011 (PUIL 2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hasil analisis Lee pada operasi nyata panel 20 kV di industri Indonesia (manuver LBS/CB, grounding switch, interlock).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jaringan 20 kV pelanggan di Indonesia, waktu trip relai feeder PLN sering berkisar 0,3–1,0 s sehingga energi insiden Lee mudah melampaui 40 cal/cm² (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Operasi manuver 20 kV wajib memanfaatkan tuas remote, pengunci interlock mekanis, atau SCADA jarak jauh di luar batas AFB (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Pengecekan ketiadaan tegangan (voltage detector 20 kV) dan penutupan earthing switch hanya dilakukan setelah isolasi sumber terverifikasi ganda (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Penghalang kompartemen logam (metal-clad switchgear) dan katup pelepas tekanan ke atas menjadi desain kunci keselamatan gardu (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak aman kerja pada instalasi 20 kV menggabungkan $AFB$ (Lee) dan jarak bebas kejut minimum 20 kV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan urutan manuver tertulis (switching sheet) yang disetujui pengawas K3 listrik sebelum membuka atau menutup pemutus 20 kV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gardu pelanggan 20 kV menerima suplai PLN dengan $I_{bf} = 10\text{ kA}$ dan trip relai $t = 0{,}50\text{ s}$. Pada jarak kerja $D = 910\text{ mm}$, $E_{Lee} = \frac{2{,}142\times10^6 \times 20 \times 10 \times 0{,}50}{910^2} = 258{,}7\text{ cal/cm}^2$ dan $AFB = 1{,}336\sqrt{20\times10\times0{,}5} = 13{,}36\text{ m}$. Manuver manual langsung tanpa pengurangan waktu trip sangat berisiko fatal. Latihan 14.6: Hitung waktu kliring maksimum (s) agar energi insiden Lee pada gardu 20 kV, $I_{bf} = 10\text{ kA}$, $D = 910\text{ mm}$ turun di bawah $40\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi dengan pengelola jaringan (PLN) untuk mengetahui arus gangguan dan waktu trip aktual sisi hulu wajib didokumentasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Berujung langsung pada penerapan hierarki pengendalian di Bab 17 dan mitigasi aktif di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pintu kubikel 20 kV standar sudah cukup melindungi operator saat melakukan manuver manual di depan sel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Bahaya Arc Flash pada Sistem Arus Searah (DC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas analisis energi insiden untuk bank baterai UPS, sistem tenaga surya (PV), dan penggerak DC menggunakan model Doan, Stokes-Oppenlander, serta ambang tabel DC NFPA 70E-2024.</p>
  <details>
  <summary><h3>A. Ambang bahaya DC NFPA 70E-2024 (150 V DC dan 1,2 cal/cm²)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan batas tegangan dan energi tempat sistem arus searah mulai diwajibkan menjalani analisis arc flash.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NFPA 70E-2024 menetapkan ambang bahaya arc flash DC pada tegangan di atas 150 V DC dan energi insiden melebihi 1,2 cal/cm² (5,0 J/cm²) (Sumber: NFPA 70E-2024).</li>
    <li>Di bawah 100 V DC, bahaya kejut elektrik umumnya rendah, tetapi bahaya termal kontak hubung singkat tetap muncul jika daya melebihi 1.000 W (Sumber: NFPA 70E-2024).</li>
    <li>Rentang 100–150 V DC memerlukan evaluasi bahaya kejut dan termal kontak, namun risiko busur berkelanjutan umumnya rendah (Sumber: NFPA 70E-2024).</li>
    <li>Contoh sistem di atas 150 V DC meliputi bank baterai UPS 240–480 V DC, string panel surya 600–1.500 V DC, dan traksi DC (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga ambang DC NFPA 70E-2024: termal kontak ($P_{max} &gt; 1000\text{ W}$), kejut ($V \ge 100\text{ V DC}$, $40\text{ mA}$), arc flash ($V &gt; 150\text{ V DC}$ dan $E &gt; 1{,}2\text{ cal/cm}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji seluruh parameter sumber DC sebelum memilih apakah perlu analisis daya maksimum Doan/Stokes atau tabel DC NFPA 70E-2024.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bank baterai telekomunikasi 48 V DC memiliki $I_{bf} = 5{,}0\text{ kA}$. Daya maksimum kontak $P_{max} = 0{,}25 \times 48 \times 5000 = 60\text{ kW}$ ($&gt; 1000\text{ W}$), sehingga bahaya termal kontak tinggi meski berada di bawah ambang 150 V DC untuk arc flash berkelanjutan. Latihan 15.1: Klasifikasikan jenis bahaya wajib (termal kontak, kejut, arc flash) pada: (a) baterai 48 V DC, $I_{bf} = 3\text{ kA}$; (b) UPS 384 V DC, $I_{bf} = 4\text{ kA}$; (c) string PV 1000 V DC, $I_{sc} = 18\text{ A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Walaupun string PV tunggal memiliki arus kecil (~18 A), tegangan 1000 V DC tetap berbahaya karena potensi busur seri yang tidak padam sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengantar AC vs DC pada Bab 2.F menuju rumus kuantitatif subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem baterai 48 V aman dari percikan termal atau sebaliknya menyimpulkan semua sumber DC di bawah 600 V bebas busur.</p>
  </details>
  <details>
  <summary><h3>B. Model daya maksimum DC (Doan 2010) untuk ruang terbuka dan enklosur</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Doan (2010) / Stokes &amp; Oppenlander (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung arus busur terburuk, energi insiden di udara terbuka, dan faktor pengali kotak menurut metode Doan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Doan menganggap daya busur maksimum tercapai saat resistansi busur sama dengan tahanan dalam sumber ($R_{arc} = R_s$) (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Kondisi maksimum memberikan $I_{arc} = 0{,}5\,I_{bf}$ dan $V_{arc} = 0{,}5\,V_{sys}$, sehingga $P_{max} = 0{,}25\,V_{sys}\,I_{bf}$ (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Energi insiden di udara terbuka: $E_{DC,open} = \frac{0{,}01 \times V_{sys} \times I_{bf} \times t}{D^2}$ (kal/cm²; dengan $D$ dalam cm, atau konversi $1/4\pi \cdot 4{,}184$) (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Untuk peralatan di dalam enklosur logam, NFPA 70E Annex D.5 menganjurkan faktor pengali hingga 3 kali lipat ($E_{box} = 3 \times E_{open}$) (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus praktis SI/cm: $E_{open} = \frac{0{,}25\,V_{sys}\,I_{bf}\,t}{4\pi\,D_{cm}^2\,\cdot 4{,}184} = \frac{0{,}00475\,V_{sys}\,I_{bf}\,t}{D_{cm}^2}$ ($\text{cal/cm}^2$). Dengan pembulatan konservatif faktor 2–3× untuk enklosur menjadi $E_{box} \approx \frac{0{,}0143\,V_{sys}\,I_{bf}\,t}{D_{cm}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi apakah sumber DC berupa baterai (resistansi hampir tetap) atau panel surya (sumber arus nonlinier dengan titik MPP) sebelum memakai model Doan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank baterai UPS 480 V DC ($I_{bf} = 5{,}0\text{ kA} = 5000\text{ A}$) mengalami busur selama $t = 0{,}20\text{ s}$ pada jarak kerja $D = 45{,}5\text{ cm}$ ($455\text{ mm}$). Di udara terbuka: $E_{open} = \frac{0{,}00475 \times 480 \times 5000 \times 0{,}20}{45{,}5^2} = \frac{2280}{2070{,}25} = 1{,}10\text{ cal/cm}^2$. Di dalam kabinet baterai tertutup ($3\times$): $E_{box} = 3{,}30\text{ cal/cm}^2$. Latihan 15.2: Hitung $E_{open}$ dan $E_{box}$ ($3\times$) untuk bank baterai 600 V DC, $I_{bf} = 8{,}0\text{ kA}$, $t = 0{,}50\text{ s}$, pada jarak kerja $D = 45{,}5\text{ cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan satuan arus ($\text{A}$ vs $\text{kA}$) dan jarak ($\text{cm}$ vs $\text{mm}$) saat memakai variasi konstanta Doan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding terhadap model empiris Stokes-Oppenlander pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor enklosur 3× pada kabinet rak baterai UPS tertutup yang menghadap teknisi.</p>
  </details>
  <details>
  <summary><h3>C. Model empiris Stokes &amp; Oppenlander (1991) untuk busur DC</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Doan (2010) / Stokes &amp; Oppenlander (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami persamaan tegangan busur nonlinear berbasis celah ($g$) yang memberikan hasil lebih realistis dibandingkan asumsi tetap 50%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Stokes &amp; Oppenlander menurunkan tegangan busur DC sebagai fungsi panjang celah $g$ (mm) dan arus busur $I_{arc}$ (A) (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Rumus tegangan busur: $V_{arc} = (20 + 0{,}534\,g)\,I_{arc}^{0{,}12}$ (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Model ini sangat berguna saat busur pendek terjadi di antara dua busbar baterai dengan celah diketahui pasti (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
    <li>Penyelesaian $I_{arc}$ dilakukan secara iteratif terhadap hukum Kirchhoff $V_{sys} = V_{arc} + I_{arc}\,R_{sys}$ (Sumber: Doan (2010) / Stokes &amp; Oppenlander (1991)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keseimbangan: $V_{sys} - I_{arc} R_{sys} = (20 + 0{,}534\,g)\,I_{arc}^{0{,}12}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah $I_{arc}$ dan $V_{arc}$ konvergen, hitung daya busur $P_{arc} = V_{arc} I_{arc}$, lalu alirkan ke persamaan energi insiden jarak $D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada celah $g = 25\text{ mm}$ dan perkiraan arus $I_{arc} = 3000\text{ A}$, $V_{arc} = (20 + 0{,}534 \times 25) \times 3000^{0{,}12} = 33{,}35 \times 2{,}6137 = 87{,}17\text{ V}$. Untuk sistem 480 V DC, nilai ini jauh lebih kecil dari asumsi Doan ($240\text{ V}$). Latihan 15.3: Hitung tegangan busur $V_{arc}$ menurut Stokes-Oppenlander untuk celah $g = 40\text{ mm}$ dan arus $I_{arc} = 4000\text{ A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini awalnya diturunkan untuk elektroda bebas horizontal/vertikal tertentu; konfirmasikan apakah ada koreksi faktor kotak untuk aplikasi tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan model konservatif Doan dari subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $V_{arc}$ lebih besar daripada tegangan sumber baterai $V_{sys}$ pada iterasi tanpa mengecek apakah busur sebenarnya padam.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kategori DC NFPA 70E-2024 (150–600 V DC)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca parameter batas pendekatan dan ambang arus gangguan dari Tabel 130.7(C)(15)(b) NFPA 70E-2024 untuk sistem DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel DC NFPA 70E-2024 mencakup baterai penyimpanan dan switchboard DC pada tegangan di atas 150 V hingga 600 V DC (Sumber: NFPA 70E-2024).</li>
    <li>Parameter acuan tabel adalah durasi busur maksimum 2 detik dan jarak kerja minimum 455 mm (18 inci) (Sumber: NFPA 70E-2024).</li>
    <li>Pada arus gangguan di bawah 1,5 kA, batas busur $AFB = 900\text{ mm}$ (3 ft); pada rentang 1,5 kA hingga di bawah 3 kA, $AFB = 1{,}2\text{ m}$ (4 ft) (Sumber: NFPA 70E-2024).</li>
    <li>Pada rentang 3 kA hingga di bawah 7 kA, $AFB = 1{,}8\text{ m}$ (6 ft); pada rentang 7 kA hingga di bawah 10 kA, kategori naik ke tingkat tertinggi (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pita arus gangguan DC: $&lt;1{,}5\text{ kA}$, $1{,}5\text{–}3\text{ kA}$, $3\text{–}7\text{ kA}$, dan $7\text{–}10\text{ kA}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan durasi kliring tidak melebihi 2 detik sebelum menggunakan tabel; bila $I_{bf} \ge 10\text{ kA}$, analisis energi insiden wajib dijalankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem bank baterai UPS 384 V DC memiliki arus hubung singkat terukur $I_{bf} = 4{,}2\text{ kA}$ dan sekering memutus pada $0{,}8\text{ s}$ ($\le 2\text{ s}$). Berdasarkan tabel DC NFPA 70E-2024, batas $AFB$ adalah $1{,}8\text{ m}$ (6 ft) pada jarak kerja $455\text{ mm}$. Latihan 15.4: Tentukan $AFB$ (m) dari tabel DC NFPA 70E-2024 untuk switchboard DC 480 V dengan $I_{bf} = 2{,}4\text{ kA}$ dan durasi busur maksimum 1,5 s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel tidak berlaku bila $I_{bf}$ melampaui 10 kA atau jika durasi busur melampaui 2 detik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan cepat bagi fasilitas DC sebelum melakukan studi analitik penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tabel DC 150–600 V untuk sistem baterai atau array PV bertegangan 1.000 V DC atau 1.500 V DC.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya khusus sistem fotovoltaik (PV) dan superkapasitor (EDLC)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi karakteristik unik sumber energi tak dapat dimatikan (PV siang hari) dan pelepasan cepat EDLC dalam revisi terbaru NFPA 70E-2024.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modul PV tetap bertegangan selama terkena cahaya matahari sehingga sulit mencapai kondisi kerja bebas energi penuh di siang hari (Sumber: NFPA 70E-2024).</li>
    <li>Revisi NFPA 70E-2024 menambahkan aturan risiko khusus untuk superkapasitor (EDLC) yang memadukan bahaya baterai dan kapasitor (Sumber: NFPA 70E-2024).</li>
    <li>Busur seri pada konektor MC4 longgar memicu kebakaran atap tanpa selalu menaikkan arus melampaui rating sekering string (Sumber: NFPA 70E-2024).</li>
    <li>Pemutus dan sekering DC berating tegangan penuh ($V_{DC}$) wajib dipasang; pemutus AC standar dapat meledak saat mencoba memutus arus DC (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi tersimpan kapasitor/EDLC: $E_{cap} = \frac{1}{2} C V^2$ (Joule).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan evaluasi termal kontak, kejut, dan arc flash pada EDLC sesuai klausul baru Pasal 390 NFPA 70E-2024.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modul superkapasitor bank 200 V DC memiliki kapasitansi total $C = 5{,}0\text{ F}$. Energi tersimpan saat penuh adalah $E_{cap} = 0{,}5 \times 5{,}0 \times 200^2 = 100.000\text{ J}$ ($100\text{ kJ}$). Karena tegangan melebihi 150 V DC, bahaya arc flash dan kejut keduanya wajib dikendalikan. Latihan 15.5: Hitung energi tersimpan (kJ) pada bank superkapasitor 180 V DC dengan kapasitansi total 8,5 F dan periksa apakah melewati ambang tegangan arc flash DC NFPA 70E-2024.</p>
  <h4>Batas Cakupan</h4>
  <p>Memakai pemutus MCB/MCCB bertanda AC murni pada jalur PV DC 1000 V adalah bahaya fatal kegagalan pemadaman busur.</p>
  <h4>Keterkaitan</h4>
  <p>Berakhir pada ringkasan persyaratan kepatuhan sistem energi baru di Bab 16–20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mematikan inverter AC otomatis menonaktifkan tegangan DC dari atap panel surya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persyaratan Keselamatan Kerja NFPA 70E-2024: ESWC dan EEWP</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan inti operasional NFPA 70E-2024: prioritas utama membangun kondisi kerja aman listrik (Electrically Safe Work Condition), verifikasi bebas tegangan, izin kerja bertegangan (EEWP), dan kualifikasi personel.</p>
  <details>
  <summary><h3>A. Membangun Electrically Safe Work Condition (ESWC)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan urutan wajib untuk mengubah peralatan bertegangan menjadi kondisi kerja bebas energi listrik yang terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NFPA 70E-2024 mewajibkan konduktor $\ge 50\text{ V}$ ditempatkan dalam ESWC sebelum dikerjakan bila pekerja masuk LAB atau berinteraksi dengan risiko arc flash (Sumber: NFPA 70E-2024).</li>
    <li>Proses ESWC mencakup identifikasi semua sumber daya (termasuk umpan balik/backfeed), pemutusan penuh, penguncian LOTO, dan uji bebas tegangan (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Langkah penutup adalah pemasangan pembumian sementara (temporary grounding) bila terdapat potensi induksi atau energi sisa (Sumber: NFPA 70E-2024).</li>
    <li>Tahap pelepasan energi tersimpan mencakup pengosongan bank kapasitor dan pegas mekanis pemutus tenaga (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur verifikasi wajib: *Test-Before-Touch* dengan metode tiga titik (*Live-Dead-Live*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan 6 langkah baku ESWC secara berurutan tanpa melompati satu langkah pun sebelum menyentuh bagian konduktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemeliharaan panel trafo 400 V yang memiliki genset cadangan melalui ATS, isolasi sumber PLN saja tidak menciptakan ESWC karena potensi backfeed genset atau tegangan balik dari trafo tegangan (VT). Seluruh jalur balik wajib diputus, dikunci (LOTO), dan diuji. Latihan 16.1: Susun urutan 6 langkah ESWC untuk pekerjaan penggantian MCCB di sub-panel yang memiliki kapasitor bank paralel 100 kVAR.</p>
  <h4>Batas Cakupan</h4>
  <p>Indikator lampu panel atau posisi tuas pemutus 'OFF' tidak boleh dijadikan bukti satu-satunya bahwa konduktor telah padam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi hierarki eliminasi risiko pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati uji ulang alat detektor tegangan (*Live-Dead-Live*) saat selesai mengukur konduktor mati.</p>
  </details>
  <details>
  <summary><h3>B. Syarat pengecualian dan Energized Electrical Work Permit (EEWP)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kondisi ketat yang membolehkan pekerjaan bertegangan dan elemen wajib dokumen izin kerja EEWP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pekerjaan bertegangan hanya diperbolehkan bila pemadaman menimbulkan bahaya tambahan (seperti memutus alat penunjang hidup atau ventilasi area berbahaya) atau tidak layak secara desain (Sumber: NFPA 70E-2024).</li>
    <li>Pengujian diagnostik (mengukur tegangan, arus, atau termografi) dikecualikan dari izin tertulis EEWP, namun tetap wajib menerapkan kontrol risiko penuh (Sumber: NFPA 70E-2024).</li>
    <li>EEWP wajib memuat deskripsi pekerjaan, justifikasi mengapa tidak bisa dipadamkan, hasil penilaian risiko (kejut &amp; arc flash), serta tanda tangan persetujuan manajemen (Sumber: NFPA 70E-2024).</li>
    <li>Revisi NFPA 70E-2024 menegaskan syarat dua orang (2-person requirement) untuk tanggap darurat cepat selama pekerjaan berizin EEWP (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembedaan status tugas: *De-energized* (ESWC) vs *Energized Diagnostic* (tanpa EEWP, tetap pakai batas aman) vs *Energized Repair/Alteration* (wajib EEWP bertanda tangan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan formulir persetujuan bertingkat yang tidak dapat ditandatangani oleh pelaksana sendiri tanpa tinjauan manajer keselamatan/fasilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggantian fuse atau pengencangan lug busbar di panel produksi hanya demi menghindari kehilangan output 2 jam BUKAN justifikasi sah pemadaman tak layak menurut NFPA 70E-2024. Sebaliknya, mematikan sistem alarm kebakaran rumah sakit aktif tanpa suplai cadangan termasuk bahaya tambahan. Latihan 16.2: Evaluasi tiga skenario (pengukuran tegangan multimeter, penggantian kontaktor lini produksi karena alasan target kuota, dan perbaikan pompa ventilasi tambang darurat) — tentukan mana yang wajib EEWP atau wajib padam.</p>
  <h4>Batas Cakupan</h4>
  <p>Kenyamanan operasional atau alasan kehilangan biaya produksi rutin tidak pernah sah menggugurkan kewajiban ESWC.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan penilaian risiko dan tanda tangan otorisasi di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu formulir izin kerja umum pabrik sebagai pengganti EEWP tanpa memuat nilai $E$, $AFB$, dan justifikasi tertulis.</p>
  </details>
  <details>
  <summary><h3>C. Kualifikasi personel: Qualified Person vs Unqualified Person</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan kompetensi, keterampilan praktis, dan batas kewenangan pekerja listrik terkualifikasi dalam NFPA 70E-2024.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Qualified Person adalah individu yang terbukti memiliki keterampilan, pengetahuan konstruksi/operasi peralatan, serta pelatihan keselamatan untuk mengenali bahaya listrik (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Seseorang dapat berstatus terkualifikasi pada panel 400 V tetapi tetap tidak terkualifikasi pada switchgear 11 kV (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Personel terkualifikasi wajib mampu membedakan bagian hidup terbuka, menetapkan tegangan nominal, dan menentukan jarak pendekatan ($LAB$, $RAB$, $AFB$) (Sumber: NFPA 70E-2024).</li>
    <li>Personel non-terkualifikasi dilarang melewati $LAB$ atau $AFB$ kecuali didampingi terus-menerus dan diberi pengarahan bahaya (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status kualifikasi bersifat spesifik-peralatan dan spesifik-tugas, bukan sertifikat seumur hidup tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat matriks kualifikasi tahunan tiap teknisi yang mencakup jenis peralatan, batas tegangan maksimum, dan lisensi K3 listrik nasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teknisi pemeliharaan terlatih dalam sistem motor 400 V diminta melakukan inspeksi terminal busbar 6,6 kV tanpa pelatihan tegangan menengah. Meskipun memegang ijazah listrik, untuk tugas 6,6 kV ia berstatus *unqualified person*. Latihan 16.3: Susun 4 indikator uji kompetensi praktis wajib yang harus didemonstrasikan teknisi sebelum diizinkan masuk ke dalam $LAB$ panel LVMDP 400 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengalaman kerja bertahun-tahun tanpa pelatihan keselamatan terbaru dan pembuktian kemahiran tidak memenuhi syarat *Qualified Person*.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan ketentuan lisensi ahli K3 listrik Permenaker RI No. 12 Tahun 2015.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua staf berlatar belakang teknik elektro otomatis terkualifikasi di seluruh ruang switchgear.</p>
  </details>
  <details>
  <summary><h3>D. Pelatihan ulang (retraining) dan arsip dokumentasi pelatihan</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan pemicu wajib pelatihan ulang serta unsur minimum arsip pelatihan yang sah secara audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelatihan ulang wajib dilakukan apabila pekerja melanggar prosedur aman, ada teknologi/peralatan baru, atau tugas berubah (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Tugas berisiko yang dilakukan kurang dari sekali dalam setahun wajib didahului pelatihan ulang sebelum pelaksanaan (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Evaluasi pembaruan program keselamatan kerja listrik dilakukan minimal setiap 3 tahun (Sumber: NFPA 70E-2024).</li>
    <li>Arsip pelatihan harus disimpan selama masa kerja karyawan dan memuat nama, tanggal, serta rincian materi yang dikuasai (Sumber: NFPA 70E-2024 Training Guide).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus audit: pelatihan berkala (maks. 3 tahun) dan tinjauan studi arc flash (maks. 5 tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar pengingat otomatis untuk jadwal penyegaran pelatihan dan evaluasi observasi kerja lapangan tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik hanya melakukan racking VCB 11 kV sekali setiap 18 bulan saat shutdown besar. Karena frekuensi tugas kurang dari sekali setahun, NFPA 70E mewajibkan penyegaran pelatihan racking sebelum shutdown dilakukan. Latihan 16.4: Sebutkan tiga kondisi pemicu pelatihan ulang (selain siklus 3 tahunan) beserta satu bukti arsip wajib yang diperiksa auditor.</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikat kehadiran kelas tanpa uji demonstrasi kemahiran tidak cukup untuk memenuhi syarat pelatihan NFPA 70E-2024.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata kelola audit kepatuhan pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus catatan pelatihan lama sebelum masa kerja personel berakhir atau mengabaikan tugas tahunan yang jarang dikerjakan.</p>
  </details>
  <details>
  <summary><h3>E. Job Safety Planning dan pengarahan pra-kerja (Job Briefing)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rincian rencana keselamatan kerja dan komunikasi singkat pra-kerja sebelum panel dibuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap tugas listrik wajib didahului perencanaan keselamatan (Job Safety Planning) oleh personel terkualifikasi (Sumber: NFPA 70E-2024).</li>
    <li>Job Briefing membahas bahaya spesifik lokasi, jarak $LAB$/$RAB$/$AFB$, energi insiden, status pemadaman, dan nomor kontak darurat (Sumber: NFPA 70E-2024).</li>
    <li>Jika cakupan pekerjaan berubah atau ditemukan kondisi panel abnormal di tengah tugas, briefing ulang wajib dilaksanakan sebelum lanjut (Sumber: NFPA 70E-2024).</li>
    <li>Dokumentasi briefing memastikan setiap anggota tim memahami perannya masing-masing, termasuk siapa penjaga darurat (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen inti Job Briefing: Bahaya → Batas → Prosedur → Alat &amp; Verifikasi → Rencana Darurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan briefing berdurasi 5–10 menit langsung di dekat area kerja (namun di luar zona bahaya) memakai label panel aktual sebagai rujukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum membuka pintu MCC 400 V ($E = 9{,}8\text{ cal/cm}^2$, $AFB = 1{,}65\text{ m}$), kepala regu memverifikasi: posisi sakelar pemutus darurat, keberadaan pemadam api listrik, jalur evakuasi tidak terhalang palet barang, dan lokasi tombol komunikasi tanggap darurat. Latihan 16.5: Rancang poin-poin singkat Job Briefing (5 elemen) untuk pekerjaan pemeriksaan sambungan kabel pada panel distribusi 400 V berlabel $E = 14{,}2\text{ cal/cm}^2$ dan $AFB = 2{,}1\text{ m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menjalankan briefing hanya berupa tanda tangan massal di kantor tanpa diskusi kondisi fisik aktual di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Berjalan beriringan dengan penilaian risiko Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan pekerjaan ketika menemukan bau hangus atau kabel terkelupas tanpa menghentikan kerja dan melakukan briefing ulang.</p>
  </details>
  <details>
  <summary><h3>F. Perencanaan tanggap darurat dan ketersediaan personel kedua</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kesiapan respons medis awal dan pemutusan daya darurat bila insiden tetap terjadi (tanpa mengulas protokol klinis RJP di Bidang 05).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pekerja yang bertanggung jawab atas respons darurat harus terlatih melepaskan korban dari kontak listrik secara aman dan prosedur pertolongan pertama/RJP (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Prosedur detail klinis RJP dan tata laksana luka bakar medis dibahas terpisah pada Bidang 05 (Kedokteran dan Ilmu Kesehatan) (Sumber: NFPA 70E-2024).</li>
    <li>Peralatan tanggap darurat di ruang panel harus mencakup tongkat penyelamat berisolasi (rescue hook) dan akses cepat ke sakelar pemutus utama (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Uji kesiapan pemadaman darurat dan akses komunikasi wajib dicoba berkala setiap tahun (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persyaratan waktu: personel kedua (safety watch) harus berada di luar batas $AFB$ namun tetap memiliki garis pandang dan akses komunikasi instan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan lokasi alamat ruang panel jelas agar tim darurat eksternal tidak tersesat di dalam kompleks pabrik besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pekerjaan berizin EEWP di dalam gardu lantai basement, personel kedua berdiri pada jarak $3{,}0\text{ m}$ (di luar $AFB = 2{,}2\text{ m}$) membawa radio komunikasi langsung ke ruang kontrol listrik dan tahu posisi tepat pemutus utama luar ruangan. Latihan 16.6: Identifikasi tiga komponen wajib kesiapan tanggap darurat di ruang switchgear terpencil (tanpa menyebut prosedur medis klinis).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengawas darurat tidak boleh merangkap pekerjaan membuka baut atau memeriksa kabel secara bersamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup lingkup operasional NFPA 70E pada Bab 16 sebelum masuk ke hierarki pengendalian di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan personel kedua tepat di sebelah operator di dalam zona AFB sehingga keduanya berisiko cedera bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penilaian Risiko, Hierarki Pengendalian, dan Tabel Kemungkinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara melakukan penilaian risiko listrik menurut Pasal 110.3(H) NFPA 70E-2024, hierarki enam tingkat pengendalian bahaya, dan pembacaan Tabel Kemungkinan Insiden 130.5(C).</p>
  <details>
  <summary><h3>A. Hierarki enam tingkat pengendalian risiko listrik</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan urutan prioritas pengendalian risiko NFPA 70E-2024 mulai dari eliminasi energi hingga kontrol terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam tingkat hierarki berurutan dari paling efektif ke paling lemah adalah: (1) Eliminasi, (2) Substitusi, (3) Kontrol Rekayasa, (4) Kesadaran/Peringatan, (5) Kontrol Administratif, dan (6) Pelindung Diri (Sumber: NFPA 70E-2024).</li>
    <li>Eliminasi (mematikan daya dan memverifikasi ESWC) adalah prioritas wajib pertama sebelum mempertimbangkan lapisan lain (Sumber: NFPA 70E-2024).</li>
    <li>Kontrol rekayasa mencakup relai arc flash, sakelar pemeliharaan ERMS, pembatas arus, dan remote racking (Sumber: NFPA 70E-2024).</li>
    <li>Rincian teknis pemilihan lapisan pelindung diri (tingkat 6) dibahas khusus di Buku 19, bukan di buku ini (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan penurunan efektivitas: $\text{Eliminasi} &gt; \text{Substitusi} &gt; \text{Rekayasa} &gt; \text{Kesadaran} &gt; \text{Administratif} &gt; \text{Tingkat 6 (Buku 19)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat merancang solusi pengurangan risiko, wajib mengevaluasi tingkat 1 sampai 5 terlebih dahulu sebelum mengandalkan tingkat terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pekerjaan racking VCB 11 kV berenergi $22\text{ cal/cm}^2$: memasang sistem motorisasi jarak jauh (*remote racking*) termasuk Kontrol Rekayasa (tingkat 3), menempel label peringatan termasuk Kesadaran (tingkat 4), dan menulis SOP switching termasuk Kontrol Administratif (tingkat 5). Latihan 17.1: Kelompokkan lima tindakan berikut ke tingkat hierarki yang tepat: (a) mengganti panel dengan desain arc-resistant; (b) mematikan dan LOTO panel; (c) memasang barikade AFB; (d) membatasi akses hanya personel terkualifikasi; (e) memasang remote actuator.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang melompat langsung ke perlindungan pasif tingkat 6 bila eliminasi atau kontrol rekayasa murah dapat diterapkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan teknologi mitigasi di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap label peringatan yang jelas (tingkat 4) sudah cukup menggantikan kebutuhan pemadaman daya atau kontrol rekayasa.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian risiko tiga langkah NFPA 70E Pasal 110.3(H)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan proses identifikasi bahaya, estimasi kemungkinan/keparahan, dan penentuan kontrol tambahan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: identifikasi bahaya (kejut, arc flash, arc blast) dan batas tegangan/energi peralatan (Sumber: NFPA 70E-2024).</li>
    <li>Langkah 2: estimasi risiko dengan menggabungkan probabilitas terjadinya cedera dan keparahan potensialnya (Sumber: NFPA 70E-2024).</li>
    <li>Langkah 3: terapkan langkah pengendalian mengikuti hierarki 6 tingkat apabila risiko residual belum berada di tingkat dapat diterima (Sumber: NFPA 70E-2024).</li>
    <li>Kesalahan manusia (*human error*) wajib dipertimbangkan secara eksplisit dalam setiap penilaian risiko listrik (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor risiko konseptual: $R = P_{\text{kemungkinan}} \times S_{\text{keparahan}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat penilaian risiko di formulir kerja sebelum tugas dimulai, termasuk identifikasi titik gagal tunggal (*single point of failure*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel 400 V ($E = 3{,}8\text{ cal/cm}^2$) sedang dalam kondisi tertutup normal tanpa aktivitas sentuh: kemungkinan sangat rendah sehingga risiko rendah. Ketika teknisi membuka pintu dan melakukan pengencangan baut bertegangan, kemungkinan melonjak ke tinggi sehingga tindakan eliminasi wajib dijalankan. Latihan 17.2: Berikan dua contoh faktor kesalahan manusia yang dapat menaikkan probabilitas kejadian dalam penilaian risiko pengujian panel distribusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian risiko wajib diulang apabila peralatan menunjukkan tanda anomali seperti suara dengung, karat berat, atau bekas panas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi diskusi faktor manusia dari Bab 3.B dan Job Briefing Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai risiko semata dari angka $E$ di label tanpa memasukkan faktor kemungkinan interaksi tugas dan kondisi panel.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Tabel 130.5(C) Estimate of Likelihood of Occurrence</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status kemungkinan arc flash ('Ya' atau 'Tidak') berdasarkan kondisi peralatan dan jenis tugas interaksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 130.5(C) memetakan tugas AC dan DC ke kolom kemungkinan kejadian: `Yes` (perlu kontrol arc flash) atau `No` (tidak diperlukan kontrol arc flash tambahan) (Sumber: NFPA 70E-2024).</li>
    <li>Tugas pada peralatan berpenutup terpasang benar dan dirawat tanpa interaksi konduktor (misalnya membaca panel meter atau mengoperasikan sakelar normal) sering bernilai `No` (Sumber: NFPA 70E-2024).</li>
    <li>Aktivitas membuka penutup berengsel, memasukkan/mengeluarkan laci starter, racking CB, dan uji tegangan langsung umumnya bernilai `Yes` (Sumber: NFPA 70E-2024).</li>
    <li>Syarat kondisi 'normal' meliputi: terpasang benar, dirawat baik, pintu tertutup/terbaut rapi, dan tidak ada indikasi kegagalan mendekat (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status kondisi normal memerlukan keempat syarat terpenuhi sekaligus (logika AND).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kondisi fisik peralatan terlebih dahulu; jika salah satu syarat normal gagal (misalnya satu baut pintu hilang atau ada bunyi arcing), status tugas berubah menjadi `Yes`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang operator menekan tombol Start/Stop motor pada panel MCC yang semua pintu tertutup, terkunci, terawat baik, dan bebas tanda anomali: Tabel 130.5(C) menilai kemungkinan arc flash `No`. Apabila pintu MCC sedang diganjal terbuka atau baut hilang, status berubah menjadi `Yes`. Latihan 17.3: Evaluasi status kemungkinan arc flash (`Yes` atau `No`) untuk: (a) membaca kWh meter lewat kaca pintu panel normal; (b) mengoperasikan CB 400 V yang pintu depannya penyok dan kurang baut; (c) memeriksa kabel berisolasi tanpa manipulasi kabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel 130.5(C) hanya berlaku untuk menentukan ada/tidaknya kemungkinan kejadian, bukan menggantikan perhitungan energi insiden.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang praktis untuk menentukan apakah prosedur barikade AFB harus diaktifkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap operasi tombol tekan di pabrik wajib memakai kontrol arc flash ekstrem, atau sebaliknya melonggarkan kontrol saat pintu panel rusak.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan metode Incident Energy Analysis vs metode Tabel Kategori</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami aturan tegas NFPA 70E bahwa kedua metode evaluasi bahaya tidak boleh dicampur pada satu peralatan yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NFPA 70E-2024 menyediakan dua metode terpisah untuk mengevaluasi bahaya arc flash: (1) Analisis Energi Insiden (IEEE 1584) atau (2) Metode Tabel Kategori (Sumber: NFPA 70E-2024).</li>
    <li>Kedua metode tidak boleh dicampur pada satu peralatan (dilarang mengambil nilai $E$ dari IEEE 1584 lalu menggunakan jarak $AFB$ dari tabel) (Sumber: NFPA 70E-2024).</li>
    <li>Metode tabel menuntut verifikasi ketat batas arus hubung singkat maksimum dan waktu kliring maksimum; bila melampaui batas tabel, analisis energi insiden wajib dijalankan (Sumber: NFPA 70E-2024).</li>
    <li>Untuk industri modern dengan proteksi beragam, analisis energi insiden IEEE 1584-2018 jauh lebih akurat dan fleksibel (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip konsistensi tunggal: tiap bus memilih tepat satu metode (`IEEE 1584` ATAU `Tabel Kategori`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan label peralatan tidak menampilkan angka `cal/cm²` bersamaan dengan nomor `PPE Category 1–4` agar tidak membingungkan pekerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik mempunyai studi IEEE 1584-2018 yang menghasilkan $E = 6{,}8\text{ cal/cm}^2$ dan $AFB = 1{,}4\text{ m}$ pada panel 480 V. Dilarang menambahkan label 'Category 2' atau mengambil $AFB$ dari tabel kategori umum pada peralatan yang sama. Latihan 17.4: Sebutkan dua syarat teknis yang menyebabkan sebuah panel 480 V tidak boleh menggunakan metode Tabel Kategori dan wajib dihitung dengan IEEE 1584-2018.</p>
  <h4>Batas Cakupan</h4>
  <p>Label ganda (mencampur hasil `cal/cm²` dan nomor kategori) adalah temuan ketidaksesuaian umum saat audit NFPA 70E.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan aturan isi label peralatan pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode tabel sebagai jalan pintas pada switchgear besar yang arus gangguannya melebihi batas tabel.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kondisi peralatan abnormal dan indikator bahaya awal</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Permenaker RI No. 12 Tahun 2015.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali tanda peringatan fisik di ruang listrik yang menuntut penghentian segera operasi normal sebelum terjadi busur api.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikasi bahaya mendekat (*impending failure*) meliputi bau isolasi terbakar, perubahan warna logam, bunyi mendesis/korona, dan getaran abnormal (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Kehadiran air/kondensasi di dalam panel atau bekas jelaga hitam membatalkan asumsi kondisi peralatan normal pada Tabel 130.5(C) (Sumber: NFPA 70E-2024).</li>
    <li>Jika tanda abnormal ditemukan, area harus langsung dikosongkan ke luar jarak aman dan pemadaman dilakukan dari pemutus hulu jarak jauh (Sumber: NFPA 70E-2024).</li>
    <li>Inspeksi visual dan pencatatan kondisi lingkungan wajib menjadi bagian dari patroli rutin operator (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status peralatan: `Normal` (seluruh 4 syarat NFPA 70E terpenuhi) vs `Abnormal` (minimal 1 tanda anomali).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa tanda fisik cepat (dengar–cium–lihat dari luar pintu) sebelum mengoperasikan sakelar manual apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator mendengar bunyi gemeretak lirih dari dalam kubikel 11 kV saat hendak memindahkan posisi sakelar. Langkah aman adalah menjauh ke luar $AFB$, mengabarkan pengawas ruang kontrol, dan memadamkan beban dari sisi hulu jarak jauh — bukan membuka pintu kubikel untuk mengecek. Latihan 17.5: Sebutkan empat indikator fisik eksternal yang dapat diamati tanpa membuka pintu panel untuk mengenali potensi kegagalan busur api.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi manual jarak dekat pada peralatan yang sedang menunjukkan suara arcing atau asap berisiko fatal seketika.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur inspeksi pemeliharaan preventif pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka pintu panel bertegangan menggunakan obeng untuk mencari sumber bau gosong saat sistem masih menyala penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Batas Pendekatan Kejut, Pelabelan Peralatan, dan Dokumentasi Studi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci persyaratan teknis pelabelan peralatan listrik Pasal 130.5(H) NFPA 70E-2024, isi minimum label, pembaruan berkala 5 tahunan, serta pengarsipan dokumen studi arc flash.</p>
  <details>
  <summary><h3>A. Unsur wajib pada label arc flash Pasal 130.5(H) NFPA 70E-2024</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan setiap label peringatan peralatan di lapangan memuat informasi akurat dan lengkap sesuai klausul terbaru NFPA 70E-2024.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label peralatan (switchgear, panelboard, MCC, kontrol industri) yang berpotensi memerlukan pemeriksaan/pemeliharaan bertegangan wajib dipasang di lokasi mudah terlihat (Sumber: NFPA 70E-2024).</li>
    <li>Isi wajib label mencakup: (1) Tegangan nominal sistem; (2) Arc Flash Boundary ($AFB$); dan (3) salah satu dari energi insiden + jarak kerja, atau kategori (tidak dicampur) (Sumber: NFPA 70E-2024).</li>
    <li>Pemilik peralatan bertanggung jawab atas keakuratan data, pemasangan, dan pemeliharaan fisik label agar tetap terbaca (Sumber: NFPA 70E-2024).</li>
    <li>Penambahan tanggal studi dan nama/kode bus mempermudah pelacakan ulang dokumen analisis (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga blok inti label: [Identitas &amp; Tegangan] + [Batas Arc Flash &amp; Energi Insiden/Jarak Kerja] + [Batas Kejut: LAB &amp; RAB].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bahan stiker vinyl tahan UV/kelembapan berstandar industri dengan kontras tinggi (oranye `WARNING` atau merah `DANGER` untuk $&gt;40\text{ cal/cm}^2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Format teks label panel LVMDP-01: `WARNING — Arc Flash &amp; Shock Hazard | Tegangan: 400 V AC | Working Distance: 455 mm | Incident Energy: 11,2 cal/cm² | Arc Flash Boundary: 1,75 m | LAB: 1,07 m | RAB: 0,30 m | Tgl Studi: Des 2026`. Latihan 18.1: Periksa contoh label berikut dan temukan 2 kekurangan terhadap NFPA 70E-2024: `WARNING — 480 V | Energi: 9,4 | Kategori 2 | Tgl: 2019`.</p>
  <h4>Batas Cakupan</h4>
  <p>Label yang mencampur `cal/cm²` dan nomor kategori sekaligus, atau yang tidak mencantumkan satuan energi/jarak, gagal memenuhi syarat audit.</p>
  <h4>Keterkaitan</h4>
  <p>Berujung dari perhitungan $E$ (Bab 11) dan $AFB$ (Bab 13) menuju penerapan visual pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang satu stiker peringatan generik 'AWAS TEGANGAN TINGGI' tanpa angka energi insiden maupun batas jarak.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan label, warna sinyal (WARNING vs DANGER), dan aksesibilitas</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tata letak pemasangan label yang mudah dibaca operator tanpa harus membuka pintu panel bertegangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label dipasang di permukaan luar pintu panel pada posisi setinggi mata atau dekat pegangan pintu sebelum operator membuka pengunci (Sumber: NFPA 70E-2024).</li>
    <li>Pada praktik ANSI Z535 / industri, kata sinyal `WARNING` (oranye) dipakai untuk energi di bawah 40 cal/cm², sedangkan `DANGER` (merah) dipakai untuk energi ekstrem $\ge 40\text{ cal/cm}^2$ (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Jika satu switchgear memiliki banyak sel dengan tingkat bahaya berbeda, setiap sel kompartemen diberi label spesifik masing-masing (Sumber: IEEE Std 1584-2018).</li>
    <li>Label lama yang sudah pudar atau kedaluwarsa wajib dicabut bersih agar tidak menimbulkan dua angka berbeda pada satu pintu (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan warna sinyal praktis: $E &lt; 40\text{ cal/cm}^2 \to$ `WARNING` (oranye); $E \ge 40\text{ cal/cm}^2 \to$ `DANGER` (merah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi penempatan label pasca-pemasangan: pastikan tidak tertutup papan nama alat, gembok LOTO, atau engsel pintu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Switchgear 11 kV terdiri dari 5 sel: incoming (`DANGER`, $48{,}2\text{ cal/cm}^2$), bus-tie (`WARNING`, $18{,}5\text{ cal/cm}^2$), dan tiga sel outgoing (`WARNING`, $6{,}4\text{ cal/cm}^2$). Masing-masing sel mendapat label sesuai nilainya agar operator tidak salah baca. Latihan 18.2: Tentukan kata sinyal (`WARNING` atau `DANGER`) dan posisi pemasangan untuk tiga panel: Panel A ($4{,}5\text{ cal/cm}^2$), Panel B ($38{,}9\text{ cal/cm}^2$), dan Panel C ($52{,}0\text{ cal/cm}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Label di bagian dalam pintu panel tidak sah karena operator sudah terpapar bahaya sebelum bisa membacanya.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan manajemen perubahan label pasca-modifikasi jaringan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan label baru tepat di sebelah label lama tahun 2018 sehingga memicu kebingungan nilai mana yang berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Tabel batas pendekatan kejut AC (LAB dan RAB) NFPA 70E-2024</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca nilai Limited dan Restricted Approach Boundary dari Tabel 130.4(E)(a)/(b) NFPA 70E-2024 untuk melengkapi informasi label.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limited Approach Boundary (LAB) membedakan kondisi konduktor bergerak (exposed movable) dari bagian tetap (exposed fixed circuit part) (Sumber: NFPA 70E-2024).</li>
    <li>Pada tegangan 50 V–300 V AC (fixed), LAB adalah 1,07 m (3 ft 6 in) dan RAB adalah 'Hindari Kontak' (Avoid Contact) (Sumber: NFPA 70E-2024).</li>
    <li>Pada 301 V–1 kV AC (fixed), LAB adalah 1,07 m (3 ft 6 in) dan RAB adalah 0,30 m (1 ft) (Sumber: NFPA 70E-2024).</li>
    <li>Pada 15,1 kV–36 kV AC (fixed), LAB meningkat menjadi 1,83 m (6 ft) dan RAB menjadi 0,79 m (2 ft 7 in) (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pendekatan dalam meter dikonversi presisi dari kaki/inci ($1\text{ ft} = 0{,}3048\text{ m}$, $1\text{ in} = 0{,}0254\text{ m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai LAB dan RAB sesuai tegangan fasa-fasa nominal aktual peralatan (bukan tegangan fasa-tanah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konversi jarak kejut panel 400 V (kelas 301 V–1 kV AC): $LAB = 3\text{ ft }6\text{ in} = 3(0{,}3048) + 6(0{,}0254) = 1{,}0668\text{ m} \approx 1{,}07\text{ m}$; $RAB = 1\text{ ft} = 0{,}3048\text{ m} \approx 0{,}30\text{ m}$. Latihan 18.3: Konversikan jarak kejut kelas 15,1 kV–36 kV AC (LAB = 6 ft, RAB = 2 ft 7 in) ke meter hingga dua angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggunakan nilai tegangan fasa-tanah (230 V) untuk membaca baris tabel kelas tegangan panel 400 V tiga fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan $AFB$ vs $LAB$/$RAB$ dari Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pekerja non-terkualifikasi boleh berdiri di dalam RAB selama mengenakan alas kaki keselamatan standar.</p>
  </details>
  <details>
  <summary><h3>D. Siklus tinjauan wajib 5 tahunan dan pemicu pembaruan studi</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan jadwal peninjauan ulang studi arc flash serta kondisi teknis yang mewajibkan studi ulang lebih cepat dari 5 tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>NFPA 70E-2024 mewajibkan analisis energi insiden ditinjau ulang saat terjadi modifikasi besar atau minimal setiap 5 tahun sekali (Sumber: NFPA 70E-2024).</li>
    <li>Pemicu studi ulang sebelum 5 tahun meliputi penambahan trafo/genset, perubahan arus gangguan utilitas (PLN), penggantian pemutus tenaga, atau perubahan setelan relai (Sumber: NFPA 70E-2024).</li>
    <li>Jika terjadi penambahan motor besar (misalnya chiller 500 kW), kontribusi hubung singkat lokal naik sehingga label bus terkait wajib dievaluasi ulang (Sumber: IEEE Std 1584-2018).</li>
    <li>Hasil tinjauan 5 tahunan tetap wajib didokumentasikan tertulis meskipun kesimpulannya tidak ada perubahan angka label (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval maksimum: $\Delta t_{review} \le 5\text{ tahun}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan titik pemeriksaan 'Dampak Studi Arc Flash' di dalam formulir Management of Change (MOC) proyek teknik pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pabrik menyelesaikan studi arc flash pada Desember 2026. Batas waktu tinjauan ulang berikutnya adalah paling lambat Desember 2031. Apabila pada Juli 2028 pabrik mengganti trafo 1000 kVA ($Z = 5\%$) menjadi 1600 kVA ($Z = 6\%$), arus gangguan naik sehingga studi ulang wajib dilakukan pada Juli 2028 tanpa menunggu 2031. Latihan 18.4: Hitung rasio perubahan arus hubung singkat sekunder trafo dari skenario 1000 kVA ($Z=5\%$) menjadi 1600 kVA ($Z=6\%$) pada tegangan 400 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengganti pemutus atau mengubah setelan trip tanpa memperbarui label akan menyesatkan pekerja saat pemeliharaan berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bagian wajib tata kelola audit kepatuhan Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira label arc flash berlaku seumur hidup pabrik setelah dipasang pertama kali.</p>
  </details>
  <details>
  <summary><h3>E. Isi minimum laporan teknis studi arc flash yang dapat diaudit</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merinci struktur dokumen laporan studi agar mudah ditinjau ulang oleh insinyur independen maupun auditor K3 listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporan studi memuat: ringkasan eksekutif, metodologi &amp; standar acuan, daftar bus kritis ($&gt;40\text{ cal/cm}^2$), tabel asumsi data, dan SLD terbaru (Sumber: IEEE Std 1584-2018).</li>
    <li>Sertakan tabel keluaran lengkap tiap bus: $V$, konfigurasi, $I_{bf}$, $I_{arc}$, $I_{arc,min}$, $T$, $E$ ($\text{cal/cm}^2$ &amp; $\text{J/cm}^2$), $D$, $AFB$, $LAB$, $RAB$, serta perangkat proteksi penentu (Sumber: IEEE Std 1584-2018).</li>
    <li>Lampirkan kurva TCC terkoordinasi dan rekomendasi mitigasi prioritas pada bus berenergi tinggi (Sumber: IEEE Std 1584-2018).</li>
    <li>Sertakan tanda tangan dan kredensial insinyur studi serta daftar perubahan pasca-verifikasi lapangan (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jejak audit: setiap nilai `E` pada label pintu harus dapat ditelusuri ke baris tabel laporan, berkas proyek simulasi, dan setelan relai aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan laporan dalam format PDF dan berkas asli perangkat lunak simulasi (digital backup) di ruang kontrol serta repositori manajemen K3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Auditor mengambil sampel acak panel MCC-04 berlabel $E = 8{,}3\text{ cal/cm}^2$. Dalam 2 menit, tim teknik harus dapat menunjukkan baris MCC-04 di tabel laporan lengkap dengan nama CB hulu, kurva TCC, tanggal uji, dan foto orientasi busbar. Latihan 18.5: Sebutkan minimal 6 kolom data wajib yang harus hadir dalam tabel keluaran studi arc flash per bus.</p>
  <h4>Batas Cakupan</h4>
  <p>Laporan yang hanya menyertakan daftar angka label tanpa kurva TCC dan SLD as-built tidak layak lolos audit teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Tersambung dengan integrasi sistem dokumentasi aset pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyimpan berkas lunak proyek simulasi sehingga saat tinjauan 5 tahunan semua data harus dibangun ulang dari nol.</p>
  </details>
  <details>
  <summary><h3>F. Penyesuaian pelabelan untuk fasilitas di Indonesia (bahasa &amp; satuan)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: SNI 0225:2011 (PUIL 2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan format label NFPA 70E-2024 dengan kebutuhan pekerja lapangan Indonesia (Bahasa Indonesia, meter/mm, dan $\text{cal/cm}^2$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Label keselamatan kerja di Indonesia sebaiknya ditulis dalam Bahasa Indonesia lugas (atau dwibahasa) agar mudah dipahami operator lokal (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Gunakan satuan jarak metrik (m dan mm) secara konsisten di lapangan agar teknisi tidak bingung mengonversi kaki/inci saat darurat (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Energi insiden dapat ditulis dalam $\text{cal/cm}^2$ (dan opsional $\text{J/cm}^2$ dalam kurung) agar selaras dengan rating perlengkapan kerja (Sumber: IEEE Std 1584-2018).</li>
    <li>Sertakan kode identifikasi aset internal pabrik dan nomor kontak darurat tim listrik/K3 (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format metrik baku: $AFB$ dalam `m` (2 desimal), $D$ dalam `mm`, $E$ dalam `cal/cm²` (atau disertai `J/cm²`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji keterbacaan label dari jarak 1 meter pada pencahayaan ruang panel aktual sebelum pencetakan massal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Label dwibahasa: `PERINGATAN / WARNING: Bahaya Arc Flash &amp; Kejut | Energi Insiden: 11,2 cal/cm² (46,9 J/cm²) | Jarak Kerja: 455 mm | Batas Arc Flash (AFB): 1,75 m`. Nilai `46,9 J/cm²` diperoleh dari $11{,}2 \times 4{,}184 = 46{,}86\text{ J/cm}^2$. Latihan 18.6: Konversikan label berbahasa Inggris `AFB: 6 ft 4 in | D: 18 in | E: 7.5 cal/cm²` menjadi format metrik Indonesia baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Hindari ukuran huruf terlalu kecil di bawah 8 pt pada informasi jarak aman dan tegangan nominal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan regulasi dan pelabelan sebelum masuk ke rekayasa mitigasi pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan label impor penuh istilah asing dalam satuan inci/kaki yang tidak dipahami teknisi lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Rekayasa Mitigasi Energi Insiden dan Desain Sistem Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan solusi teknis untuk menurunkan energi insiden secara permanen: mode pemeliharaan ERMS, zone-selective interlocking (ZSI), relai busur optik, sekering cepat, switchgear arc-resistant, dan remote racking.</p>
  <details>
  <summary><h3>A. Maintenance Mode / Energy-Reducing Maintenance Switching (ERMS)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja sakelar pemeliharaan sementara yang menurunkan ambang pickup instan untuk memangkas durasi busur saat kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ERMS adalah sakelar pengaktif mode pemeliharaan sementara pada ACB/relai digital yang mengaktifkan setelan trip instan sangat rendah tanpa tunda waktu (Sumber: NFPA 70E-2024).</li>
    <li>Saat diaktifkan selama pekerjaan, waktu kliring dapat turun dari 500 ms ke 30–50 ms sehingga memangkas energi insiden hingga lebih dari 85% (Sumber: IEEE Std 1584-2018).</li>
    <li>Sistem wajib memiliki lampu indikator biru mencolok yang menandakan ERMS aktif dan prosedur wajib untuk mematikannya kembali pasca-kerja (Sumber: NFPA 70E-2024).</li>
    <li>Label panel dapat mencantumkan dua nilai energi insiden: mode Normal dan mode ERMS Aktif (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengurangan energi ERMS: $\eta = \left(1 - \frac{T_{ERMS}}{T_{normal}}\right) \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arus start motor terbesar tidak memicu trip salah saat ERMS aktif; jika berisiko, jadwalkan ERMS hanya saat beban proses utama rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah panel LVMDP memiliki $E_{normal} = 28{,}0\text{ cal/cm}^2$ ($T_{normal} = 0{,}50\text{ s}$). Saat sakelar ERMS diaktifkan, waktu kliring turun ke $T_{ERMS} = 0{,}05\text{ s}$, sehingga $E_{ERMS} = 28{,}0 \times \frac{0{,}05}{0{,}50} = 2{,}80\text{ cal/cm}^2$ (penurunan 90%). Latihan 19.1: Hitung energi insiden baru dan persentase penurunan apabila ERMS memangkas durasi kliring dari 620 ms menjadi 65 ms pada panel berlabel $34{,}5\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Lupa mengembalikan sakelar ERMS ke posisi normal setelah kerja dapat menyebabkan pemadaman meluas saat motor besar start.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan konkret Kontrol Rekayasa (tingkat 3) dari Bab 17.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan nilai energi insiden mode ERMS pada label tanpa prosedur ketat memverifikasi lampu indikator ERMS menyala.</p>
  </details>
  <details>
  <summary><h3>B. Zone-Selective Interlocking (ZSI) pada switchgear</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana komunikasi logika cepat antar-pemutus menghilangkan waktu tunda koordinasi saat gangguan terjadi di dalam bus utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada koordinasi konvensional, pemutus hulu wajib menunggu tunda waktu (misalnya 0,3–0,5 s) agar pemutus hilir sempat memutus gangguan (Sumber: IEEE Std 1584-2018).</li>
    <li>ZSI menghubungkan pemutus hilir dan hulu dengan kabel sinyal kontrol: bila gangguan berada di dalam zona bus utama (pemutus hilir tidak mengirim sinyal *restrain*), pemutus hulu langsung trip cepat (Sumber: IEEE Std 1584-2018).</li>
    <li>Hasilnya adalah koordinasi selektif tetap terjaga untuk beban hilir sekaligus memangkas energi insiden busbar utama (Sumber: NFPA 70E-2024).</li>
    <li>ZSI memerlukan pengujian fungsi sinyal komunikasi rutin agar jalur interlock tidak putus diam-diam (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logika Boolean ZSI: $\text{Trip\_Cepat}_{hulu} = I_{\ge pickup} \land \neg(\text{Restrain}_{hilir})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesiapan kabel interlock, catu daya kontrol, dan hasil uji injeksi sekunder saat komisioning switchgear baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gangguan terjadi di busbar utama LVMDP. Tanpa ZSI, ACB utama menunggu tunda ST = 0,40 s + waktu buka 0,04 s = 0,44 s ($E = 18{,}2\text{ cal/cm}^2$). Dengan ZSI, tidak ada sinyal restrain dari feeder sehingga ACB trip dalam 0,07 s ($E = 18{,}2 \times \frac{0{,}07}{0{,}44} = 2{,}90\text{ cal/cm}^2$). Latihan 19.2: Hitung energi insiden dengan ZSI apabila $E$ tanpa ZSI adalah $24{,}0\text{ cal/cm}^2$ ($T = 0{,}48\text{ s}$) dan waktu kliring ZSI adalah $0{,}08\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sinyal ZSI yang putus menyebabkan gagal selektivitas atau gagal percepatan jika tidak dipantau alarm pengawas (self-supervision).</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan relai busur optik pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel ZSI saat konstruksi namun lupa mengaktifkan fitur ZSI pada trip unit elektronik.</p>
  </details>
  <details>
  <summary><h3>C. Relai busur api optik dan deteksi ganda (cahaya + arus)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan deteksi busur api ultra-cepat menggunakan sensor serat optik cahaya kilat yang digabung konfirmasi arus lebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Busur api menghasilkan kilatan cahaya sangat intens dalam milidetik pertama, jauh sebelum suhu naik drastis (Sumber: IEEE Std 1584-2018).</li>
    <li>Relai arc flash memakai logika `AND` antara detektor cahaya (sensor serat optik) dan pickup arus lebih untuk mencegah trip salah akibat lampu kilat kamera (Sumber: NFPA 70E-2024).</li>
    <li>Waktu respons relai busur api hanya sekitar 1–2 ms; total waktu kliring bergantung langsung pada kecepatan buka pemutus tenaga (Sumber: IEEE Std 1584-2018).</li>
    <li>Ketika dipadukan dengan perangkat hubung singkat cepat (*crowbar/quencher*), durasi busur bahkan dapat dipotong di bawah 4 ms (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu kliring sistem relai optik: $T_{tot} = T_{relay,optik} + T_{CB,mech}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rencanakan jalur penempatan sensor serat optik agar menjangkau seluruh kompartemen rawan (busbar utama, ruang CB, dan terminasi kabel).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada switchgear 11 kV, relai konvensional memutus dalam $0{,}45\text{ s}$ ($E = 36{,}0\text{ cal/cm}^2$). Dengan relai busur optik ($2\text{ ms}$) dan VCB cepat ($48\text{ ms}$), total waktu kliring turun menjadi $0{,}050\text{ s}$, sehingga $E = 36{,}0 \times \frac{0{,}050}{0{,}45} = 4{,}00\text{ cal/cm}^2$. Latihan 19.3: Bandingkan waktu kliring total dan energi insiden antara relai optik + VCB ($2\text{ ms} + 55\text{ ms}$) versus relai standar ($500\text{ ms}$) pada bus berenergi awal $42{,}0\text{ cal/cm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembersihan lensa sensor optik dan uji injeksi cahaya (light test) harus masuk jadwal pemeliharaan tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapkan solusi mitigasi aktif bersama ERMS (subbab A) dan ZSI (subbab B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sensor cahaya murni tanpa interlock arus sehingga membuka pintu panel di bawah sinar matahari langsung memicu pemadaman.</p>
  </details>
  <details>
  <summary><h3>D. Sekering pembatas arus dan penyesuaian desain impedansi sumber</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai trade-off penurunan energi insiden lewat pembatasan arus puncak versus perubahan kapasitas trafo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti pemutus standar lambat dengan sekering pembatas arus kelas J/RK1/L dapat memangkas energi let-through $I^2t$ secara drastis pada arus tinggi (Sumber: NFPA 70E-2024).</li>
    <li>Reaktor pembatas arus atau memilih trafo dengan impedansi lebih tinggi (misalnya $Z = 6\%$–$8\%$ alih-alih $4\%$) menurunkan $I_{bf}$ (Sumber: IEEE Std 1584-2018).</li>
    <li>Namun penurunan $I_{bf}$ wajib diverifikasi ulang pada TCC karena dapat memperlambat waktu trip bila arus turun ke zona tunda waktu (Sumber: IEEE Std 1584-2018).</li>
    <li>Pemisahan operasi dua trafo paralel (bus-tie Normally Open) adalah cara termurah memangkas $I_{bf}$ hampir separuhnya (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan arus trafo tunggal vs paralel: $I_{bf,paralel} \approx 2 \times I_{bf,tunggal}$ (mengabaikan impedansi jaringan hulu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dampak perubahan impedansi terhadap jatuh tegangan start motor terbesar agar operasi pabrik tidak terganggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua trafo identik 1600 kVA ($Z = 6\%$) pada 400 V dioperasikan paralel sehingga $I_{bf} \approx 2 \times 38{,}49 = 76{,}98\text{ kA}$. Dengan membuka pemutus bus-tie (mode N.O.), arus gangguan pada masing-masing busbar turun menjadi $38{,}49\text{ kA}$ (memangkas setengah arus sekaligus mengurangi beban kejut gaya elektrodinamik menjadi seperempat!). Latihan 19.4: Hitung rasio penurunan gaya elektrodinamik ($F \propto I_{pk}^2$) ketika pemutus bus-tie dibuka sehingga arus gangguan turun dari 60 kA menjadi 30 kA.</p>
  <h4>Batas Cakupan</h4>
  <p>Interlock mekanis wajib dipasang pada konfigurasi bus-tie N.O. agar tidak tertutup tak sengaja saat kedua trafo menyala penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan skenario operasi Max/Min Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ukuran trafo saat ekspansi pabrik tanpa mengecek apakah rating pemutus tenaga eksisting masih sanggup memutus $I_{bf}$ baru.</p>
  </details>
  <details>
  <summary><h3>E. Switchgear tahan busur (Arc-Resistant Switchgear — IEEE C37.20.7)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE Std 1584-2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami peran desain enklosur tahan busur yang mengarahkan ledakan plasma dan gas panas menjauh dari operator melalui saluran atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Switchgear arc-resistant (IEC 62271-200 IAC / IEEE C37.20.7) dirancang dan diuji menahan tekanan serta energi busur internal di dalam kabinet (Sumber: IEEE Std 1584-2018).</li>
    <li>Pintu diperkuat gerendel dan engsel berat, sedangkan gas panas dibuang aman melalui saluran atas (*arc plenum/duct*) keluar gedung (Sumber: NFPA 70E-2024).</li>
    <li>Klasifikasi Tipe 2B melindungi operator di sisi depan, samping, belakang, bahkan saat membuka kompartemen tegangan rendah (Sumber: IEEE Std 1584-2018).</li>
    <li>Perlindungan arc-resistant hanya aktif apabila seluruh pintu dan penutup tertutup terkunci penuh sesuai spesifikasi pabrikan (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas rating uji dinyatakan dengan arus gangguan tahan (kA) dan durasi maksimum (s), misalnya `40 kA / 0,5 s`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan arus gangguan tersedia di lokasi instalasi dan waktu kliring proteksi tidak melampaui rating uji `kA / s` pada pelat nama kubikel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Switchgear arc-resistant memiliki rating uji `31,5 kA / 0,5 s`. Jika studi menunjukkan $I_{bf} = 28\text{ kA}$ dan waktu trip maksimum $T = 0{,}42\text{ s}$, kondisi masih aman di dalam rating uji. Bila ekspansi menaikkan $I_{bf}$ menjadi $38\text{ kA}$, perlindungan struktur kubikel tidak lagi terjamin. Latihan 19.5: Evaluasi kelayakan rating kubikel arc-resistant `25 kA / 0,5 s` jika sistem memiliki $I_{bf} = 22\text{ kA}$ dan waktu kliring proteksi $0{,}65\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dilarang melubangi atau melepas pelat penutup plenum pembuang gas panas pada instalasi switchgear arc-resistant.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pembahasan bahaya arc blast mekanis dari Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap switchgear arc-resistant tetap melindungi pekerja saat pintu depannya sedang dibuka lebar untuk inspeksi.</p>
  </details>
  <details>
  <summary><h3>F. Operasi jarak jauh (remote switching, remote racking, dan jendela IR)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai efektivitas peningkatan jarak fisik antara operator dan sumber busur hingga keluar dari batas AFB.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Remote racking dan sakelar switching jarak jauh memindahkan operator ke luar zona $AFB$ (3–10 m atau ruang kontrol terpisah) (Sumber: NFPA 70E-2024).</li>
    <li>Pada posisi di luar $AFB$, energi insiden yang diterima operator turun ke bawah $1{,}2\text{ cal/cm}^2$ tanpa mengandalkan lapisan penahan termal berat (Sumber: NFPA 70E-2024).</li>
    <li>Pemasangan jendela inspeksi inframerah (IR window) memungkinkan pemindaian suhu busbar saat pintu tetap tertutup dan terkunci penuh (Sumber: NFPA 70E-2024).</li>
    <li>Kombinasi remote operation + jendela IR menghilangkan mayoritas alasan teknis untuk membuka panel bertegangan (Sumber: NFPA 70E-2024).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat keberhasilan: $D_{remote} &gt; \max(AFB,\,LAB)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai pengembalian investasi keselamatan dengan membandingkan biaya jendela IR/remote racking terhadap penurunan paparan risiko tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada switchgear 11 kV dengan $AFB = 2{,}8\text{ m}$ dan $E = 22{,}0\text{ cal/cm}^2$ di jarak 910 mm, menggunakan kabel kontrol remote sepanjang $5{,}0\text{ m}$ menurunkan energi insiden menjadi $22{,}0 \times (0{,}91/5{,}0)^{1{,}5} = 1{,}71\text{ cal/cm}^2$ (atau bahkan di bawah $1{,}2\text{ cal/cm}^2$ jika melampaui $AFB$ aktual!). Latihan 19.6: Jika sebuah panel 480 V memiliki $AFB = 2{,}1\text{ m}$, tentukan panjang minimum kabel remote switching agar operator memiliki margin keamanan minimal 30% di luar batas AFB.</p>
  <h4>Batas Cakupan</h4>
  <p>Saat memasang jendela IR, pastikan material lensa (CaF2/kristal khusus) tersertifikasi menahan benturan tekanan arc blast kubikel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian solusi rekayasa mitigasi sebelum tahap integrasi dan audit Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan remote control dengan panjang kabel hanya 1,5 m pada panel yang memiliki AFB 2,8 m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Integrasi Studi Arc Flash, Pengujian Berkala, dan Audit Kepatuhan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh sistem manajemen keselamatan busur api: integrasi studi dengan program K3 nasional (Permenaker 12/2015), daftar periksa audit lapangan, verifikasi mutu software, dan rencana perbaikan berkelanjutan.</p>
  <details>
  <summary><h3>A. Integrasi hasil studi arc flash ke program K3 listrik nasional</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: Permenaker RI No. 12 Tahun 2015.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan keluaran studi IEEE 1584 dan NFPA 70E dengan kewajiban pemeriksaan dan pengujian berkala K3 listrik di Indonesia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permenaker RI No. 12 Tahun 2015 mewajibkan pemeriksaan berkala minimal 1 tahun sekali dan pengujian minimal 5 tahun sekali pada instalasi listrik tempat kerja (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
    <li>Siklus pengujian 5 tahunan nasional sangat sejalan dengan kewajiban peninjauan ulang studi arc flash 5 tahunan NFPA 70E-2024 (Sumber: NFPA 70E-2024).</li>
    <li>Hasil uji tahanan isolasi, pembumian, dan verifikasi torsi sambungan (PUIL 2011) langsung menurunkan probabilitas pemicu busur api (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Integrasi keduanya menghilangkan duplikasi survei aset dan mempercepat penutupan temuan K3 oleh manajemen (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinkronisasi jadwal: Inspeksi visual/termografi (1 tahunan) + Audit program kerja aman (3 tahunan) + Pengujian &amp; tinjauan studi arc flash (5 tahunan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan laporan studi arc flash sebagai lampiran teknis resmi dalam berkas dokumen pengesahan K3 listrik fasilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah fasilitas menyusun kalender 5 tahunan (2026–2031): setiap tahun (2027–2030) dilakukan termografi IR, audit sampel label, dan pengujian fungsi ERMS; pada tahun 2031 dilaksanakan pengujian riksa uji K3 sekaligus pemutakhiran penuh model IEEE 1584-2018. Latihan 20.1: Petakan tiga aktivitas keselamatan listrik (termografi IR, audit program kerja aman NFPA 70E, dan tinjauan studi IEEE 1584) ke interval tahunan maksimum masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan memisahkan laporan konsultan K3 lokal dan konsultan studi arc flash ke dua departemen berbeda yang tidak saling berbagi SLD terbaru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali peta standar pada Bab 1.C menjadi sistem operasional utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan pembaruan studi arc flash tanpa menyelaraskannya dengan jadwal riksa uji resmi dan pemadaman tahunan (shutdown).</p>
  </details>
  <details>
  <summary><h3>B. Penjaminan mutu (QA/QC) sebelum menerbitkan label baru</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: IEEE 1584-2018 Calculation Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan mutu independen terhadap model simulasi, asumsi konfigurasi, dan hasil keluaran sebelum stiker dicetak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lakukan uji spot manual minimal pada 10% jumlah bus (atau minimal 3 bus kritis) guna memverifikasi kewajaran hasil perangkat lunak (Sumber: IEEE 1584-2018 Calculation Guide).</li>
    <li>Pastikan tidak ada peringatan ekstrapolasi ($V$, $I_{bf}$, $G$, $D$, atau ukuran kotak di luar batas) yang diabaikan tanpa catatan teknis (Sumber: IEEE Std 1584-2018).</li>
    <li>Verifikasi konsistensi label: satu metode saja (bukan campuran `cal/cm²` + nomor kategori), satuan jelas, dan mencantumkan $AFB$ terburuk (Sumber: NFPA 70E-2024).</li>
    <li>Cocokkan kembali sampel nomor tag panel dan nilai setelan relai aktual di lapangan dengan berkas proyek simulasi (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target akurasi audit spot: galat $\le 1\%$ terhadap perhitungan ulang independen (misalnya Annex D IEEE 1584-2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar tanda tangan QA/QC dua pihak (pembuat studi dan peninjau independen) sebelum proses pencetakan massal label dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah studi mencakup 65 bus peralatan. Jumlah minimum sampel uji spot QA/QC 10% adalah $\lceil 65 \times 0{,}10 \rceil = 7$ bus (diutamakan 4 bus dengan energi tertinggi, 2 bus dekat ambang trip instan, dan 1 bus sisi line-side). Latihan 20.2: Jika sebuah kompleks pabrik memiliki 128 bus studi, tentukan jumlah minimum bus sampel uji spot (10%) dan sebutkan tiga kriteria pemilihan bus prioritas.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencetak dan menempel ratusan label sebelum peninjau independen mengonfirmasi kurva TCC adalah penyebab utama biaya cetak ulang besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi Annex D pada Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan hasil software otomatis tanpa membaca log peringatan ekstrapolasi atau memeriksa titik kerja $I_{arc,min}$.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa audit kepatuhan lapangan (field audit checklist)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024 Training Guide.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun indikator objektif yang dapat diukur saat inspeksi mendadak terhadap pekerjaan listrik di pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator administratif: apakah ESWC diprioritaskan, apakah EEWP lengkap jika bertegangan, dan apakah pekerja memiliki pelatihan valid (Sumber: NFPA 70E-2024 Training Guide).</li>
    <li>Indikator visual ruang panel: apakah seluruh label utuh dan terbaca, apakah barikade AFB dipasang saat pintu dibuka, dan apakah jalur evakuasi bebas hambatan (Sumber: NFPA 70E-2024).</li>
    <li>Indikator peralatan: apakah semua baut pintu lengkap, tidak ada celah terbuka abnormal, dan indikator lampu ERMS berfungsi (Sumber: NFPA 70E-2024).</li>
    <li>Setiap temuan ketidaksesuaian diberi kategori risiko (Mayor/Minor), penanggung jawab, dan tenggat penutupan terukur (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan audit: $K = \frac{N_{sesuai}}{N_{total}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan observasi langsung saat pekerjaan berlangsung (bukan sekadar wawancara dokumen) untuk menilai perilaku nyata *Test-Before-Touch* dan Briefing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 25 butir daftar periksa audit lapangan pada dua ruang switchgear, 22 butir sesuai, 2 butir minor (label sedikit terkelupas, palet kardus menghalangi sedikit sudut koridor), dan 1 butir mayor (EEWP tanpa tanda tangan manajer). Skor kepatuhan $K = 22/25 = 88\%$, namun pekerjaan berizin mayor wajib dihentikan segera hingga disahkan. Latihan 20.3: Hitung skor kepatuhan (%) dari audit 40 butir yang menemukan 36 butir sesuai, dan tentukan prioritas penutupan untuk 1 temuan mayor vs 3 temuan minor.</p>
  <h4>Batas Cakupan</h4>
  <p>Skor persentase tinggi tidak boleh menutupi satu pun temuan mayor yang menyangkut nyawa pekerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke kewajiban pelatihan ulang jika pelanggaran terdeteksi pada Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kepatuhan K3 hanya dari kelengkapan binder kertas di kantor tanpa pernah mengamati praktik kerja aktual di ruang panel.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas anggaran dan peta jalan mitigasi bus berenergi ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan investasi perbaikan berdasarkan rasio penurunan energi insiden per biaya dan frekuensi akses panel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritaskan seluruh bus dengan energi insiden di atas 40 cal/cm² terlebih dahulu, terutama yang sering dibuka untuk inspeksi atau switching (Sumber: NFPA 70E-2024).</li>
    <li>Solusi biaya rendah-cepat (penyesuaian setelan relai, pembukaan bus-tie N.O., pemasangan jendela IR) dieksekusi dalam 3–6 bulan pertama (Sumber: IEEE Std 1584-2018).</li>
    <li>Solusi modal menengah (ERMS, ZSI, remote racking) dijadwalkan pada siklus shutdown tahunan berikutnya (Sumber: NFPA 70E-2024).</li>
    <li>Solusi modal besar (penggantian switchgear arc-resistant, relai busur optik terpadu) masuk ke rencana belanja modal jangka menengah 2–3 tahun (Sumber: IEEE Std 1584-2018).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks efektivitas biaya mitigasi: $IEC_{biaya} = \frac{\Delta E\text{ (cal/cm}^2)}{\text{Biaya (juta rupiah)}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel peringkat seluruh bus kritis sehingga manajemen dapat langsung melihat dampak nyata setiap rupiah investasi keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi A (re-setting relai &amp; bus-tie N.O.) menurunkan $E$ sebesar $22\text{ cal/cm}^2$ dengan biaya Rp 20 juta ($IEC = 1{,}10$). Opsi B (upgrade pemutus baru) menurunkan $E$ sebesar $25\text{ cal/cm}^2$ dengan biaya Rp 250 juta ($IEC = 0{,}10$). Opsi A memberi efektivitas 11 kali lebih tinggi per rupiah. Latihan 20.4: Hitung indeks efektivitas biaya ($\text{cal/cm}^2$ per juta rupiah) dan tentukan prioritas antara pemasangan ERMS (penurunan 18 cal/cm², biaya Rp 45 juta) dan jendela IR + remote racking (penurunan 24 cal/cm², biaya Rp 80 juta).</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan penurunan biaya tidak boleh menunda penghentian kerja bertegangan tanpa kontrol pada bus di atas 40 cal/cm².</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan semua opsi rekayasa Bab 19 ke dalam rencana kerja manajemen nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran besar untuk mengganti satu panel jarang diakses sementara panel utama 400 V yang dibuka tiap minggu tetap berenergi 45 cal/cm².</p>
  </details>
  <details>
  <summary><h3>E. Penutup: menuju budaya keselamatan listrik tanpa cedera (zero incident)</h3></summary>
  <p><strong>Catatan:</strong> Acuan utama: NFPA 70E-2024.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum keterpaduan antara ketepatan perhitungan teknik, disiplin prosedur, dan perbaikan desain sebagai kunci pencegahan insiden busur api.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan presisi IEEE 1584-2018 tidak melindungi siapa pun apabila hasil label diabaikan oleh pekerja di lapangan (Sumber: NFPA 70E-2024).</li>
    <li>Sebaliknya, kepatuhan administratif tinggi akan menjadi rapuh apabila label panel dibangun dari asumsi konfigurasi atau waktu kliring yang salah (Sumber: IEEE Std 1584-2018).</li>
    <li>Integrasi sinergis antara Buku 16 (fisiologi kejut), Buku 17 (energi insiden, boundary, NFPA 70E), dan Buku 19 (APD) membentuk benteng keselamatan berlapis (Sumber: SNI 0225:2011 (PUIL 2011)).</li>
    <li>Komitmen kepemimpinan yang mendukung hak pekerja menghentikan pekerjaan tidak aman (*Stop Work Authority*) adalah penentu akhir keberhasilan (Sumber: Permenaker RI No. 12 Tahun 2015).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga keselamatan busur api: $\text{Studi Teknik Akurat} + \text{Rekayasa Mitigasi} + \text{Disiplin Kerja ESWC}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan evaluasi tahunan tren hampir celaka (*near-miss*), temuan termografi, dan jumlah pekerjaan berizin EEWP dengan target penurunan EEWP menuju nol setiap tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fasilitas yang berhasil menurunkan jumlah pekerjaan berizin EEWP dari 14 tugas/tahun menjadi 2 tugas/tahun melalui pemadaman terencana dan jendela IR mengalami penurunan eksposur risiko sebesar $\frac{14 - 2}{14} \times 100\% = 85{,}7\%$. Latihan 20.5: Hitung persentase penurunan paparan risiko tahunan apabila program perbaikan ESWC menurunkan aktivitas buka panel bertegangan dari 35 kejadian/tahun menjadi 7 kejadian/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap pekerja di semua jenjang wajib memiliki wewenang nyata menghentikan pekerjaan tanpa sanksi apabila mendeteksi label kedaluwarsa atau kondisi abnormal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 17 secara utuh dan mengarahkan pembaca menuju Buku 19 untuk pendalaman pemilihan serta pemeliharaan APD arc-rated.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selesainya proyek pemasangan label stiker sebagai akhir program keselamatan listrik alih-alih awal dari disiplin berkelanjutan.</p>
  </details>
</details>
