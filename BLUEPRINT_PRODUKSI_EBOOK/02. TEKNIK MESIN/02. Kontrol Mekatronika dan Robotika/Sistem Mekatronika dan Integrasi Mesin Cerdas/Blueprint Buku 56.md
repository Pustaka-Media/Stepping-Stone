<h1>Desain Andal Mekatronika: DFMEA Lintas-Domain dan Pengujian Integrasi</h1>

<h2>Daftar Bab Buku 56</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang: Kontrol Mekatronika dan Robotika | Rumpun: Sistem Mekatronika dan Integrasi Mesin Cerdas | Berkas: <code>Blueprint Buku 56.md</code> | Struktur: 19 bab, 99 subbab.</p>

<p><strong>Batas Cakupan:</strong> Keandalan sistem mekatronik lintas-domain (mekanik, listrik-elektronik, dan perangkat lunak); perbedaan DFMEA komponen versus DFMEA lintas-domain; identifikasi interface failure mode; prioritas risiko RPN versus Action Priority (AP) AIAG-VDA 2019; arsitektur fail-safe dan diagnostik dasar; keselamatan fungsional antarmuka (rantai E-Stop); strategi pengujian integrasi; pengantar Hardware-in-the-Loop (HIL) dan injeksi kesalahan; Environmental Stress Screening (ESS) dan pengantar HALT/HASS; ketahanan EMC/catu daya; dokumentasi bukti uji; serta ketertelusuran kebutuhan ke desain, DFMEA, dan verifikasi. MIL/SIL (software-in-the-loop) dibahas pada Buku 50; analisis SIL (Safety Integrity Level) dan standar functional safety rinci (ISO 13849-1, IEC 62061) dibahas pada Buku 22; sedangkan FMEA proses dan analisis kegagalan komponen mesin rinci berada di rumpun Analisis Kegagalan Mesin dan FMEA. Buku ini tidak mencakup sertifikasi keselamatan produk oleh pihak ketiga.</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
  <li><strong>[S1]</strong> AIAG &amp; VDA. (2019). <em>Failure Mode and Effects Analysis: FMEA Handbook</em> (1st ed.). Automotive Industry Action Group / Verband der Automobilindustrie. ISBN: 978-1-60534-367-9.</li>
  <li><strong>[S2]</strong> IEC 60812:2018. <em>Failure modes and effects analysis (FMEA and FMECA)</em>. International Electrotechnical Commission.</li>
  <li><strong>[S3]</strong> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons. ISBN: 978-0-470-97982-2.</li>
  <li><strong>[S4]</strong> VDI/VDE 2206:2021. <em>Development of Mechatronic and Cyber-Physical Systems</em>. Verein Deutscher Ingenieure.</li>
  <li><strong>[S5]</strong> Bolton, W. (2015). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (6th ed.). Pearson. ISBN: 978-1-292-07668-3.</li>
  <li><strong>[S6]</strong> Lee, E. A., &amp; Seshia, S. A. (2017). <em>Introduction to Embedded Systems: A Cyber-Physical Systems Approach</em> (2nd ed.). MIT Press. ISBN: 978-0-262-53381-2.</li>
  <li><strong>[S7]</strong> U.S. Department of Defense. (1993). <em>MIL-HDBK-344A: Environmental Stress Screening of Electronic Equipment</em>.</li>
  <li><strong>[S8]</strong> Isermann, R. (2006). <em>Fault-Diagnosis Systems: An Introduction from Fault Detection to Fault Tolerance</em>. Springer. ISBN: 978-3-540-24112-6.</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Keandalan Sistem Mekatronika dan Peta Buku</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan fondasi konseptual keandalan sistem mekatronik lintas-domain, memetakan tiga domain kegagalan utama, dan menegaskan batas cakupan terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Perbedaan keandalan komponen tunggal dan keandalan sistem terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa komponen yang andal secara terpisah tetap dapat gagal saat dirangkai dalam sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan analisis keandalan tingkat komponen dengan analisis keandalan tingkat sistem beserta faktor interaksinya.</p>
  <h4>Poin bahasan</h4><p>Keandalan intrinsik komponen; efek rantai seri; kegagalan interaksi antarmuka; beban lingkungan gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan sistem seri $R_{\text{sys}} = \prod_{i=1}^{n} R_i \le \min(R_i)$ selalu lebih rendah atau sama dengan komponen terlemahnya [S3, Bab 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi seluruh komponen kritis dalam jalur fungsi utama. 2. Hitung keandalan gabungan menggunakan model struktur yang sesuai (seri atau paralel). 3. Tambahkan mode kegagalan antarmuka di antara komponen sebagai node risiko tersendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga subsistem (sensor $R=0{,}98$, kontroler $R=0{,}99$, aktuator $R=0{,}97$) yang dirangkai seri menghasilkan $R_{\text{sys}} = 0{,}98 \times 0{,}99 \times 0{,}97 = 0{,}9411$ ($94{,}11\%$). Latihan: hitung $R_{\text{sys}}$ bila keandalan aktuator naik menjadi $0{,}99$ (Kunci: $0{,}98 \times 0{,}99 \times 0{,}99 = 0{,}9605$ atau $96{,}05\%$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsep dasar interaksi sistem sebelum masuk ke perhitungan distribusi di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemikiran lintas-domain pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sistem otomatis andal jika seluruh komponen dibeli dari pemasok bermutu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Tiga domain kegagalan: mekanik, elektrik-elektronik, dan perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan karakter kegagalan fisik akibat keausan, kerusakan listrik, dan cacat logika perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan mode kegagalan mekatronika ke dalam domain mekanik, listrik-elektronik, atau perangkat lunak beserta mekanismenya.</p>
  <h4>Poin bahasan</h4><p>Keausan/fatik mekanik; transien/panas elektronik; bug deterministik dan kondisi balapan perangkat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan perangkat lunak bersifat sistematis (muncul kembali pada kondisi masukan identik), sedangkan kegagalan mekanik cenderung bergantung pada umur pakai $t$ dan siklus beban $N$ [S4, Bag. 3; S8, Bab 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pisahkan akar penyebab kegagalan ke domain fisik, listrik, atau kode. 2. Tentukan apakah kegagalan bersifat acak, keausan, atau sistematis. 3. Pilih metode mitigasi yang sesuai (penguatan material, proteksi sirkuit, atau verifikasi logika).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aktuator macet bisa disebabkan oleh korosi ulir (mekanik), relay lengket (listrik), atau kondisi batas limit switch yang terlewat di kode (perangkat lunak). Latihan: sebutkan domain kegagalan untuk overflow penghitung pulsa encoder (Kunci: domain perangkat lunak/firmware).</p>
  <h4>Batas Cakupan</h4><p>Hanya sampai tingkat taksonomi sistem; mekanisme fisika fatik rinci ada di rumpun Keandalan Mesin.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis fungsi lintas-domain pada Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan bug perangkat lunak seolah memiliki laju kegagalan acak konstan seperti komponen elektronik.</p>
  </details>
  <details>
  <summary><h3>C. Siklus hidup desain andal dalam kerangka V-Model VDI/VDE 2206</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan aktivitas keandalan dan pengujian integrasi pada sisi kiri dan kanan V-Model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan penyusunan DFMEA, perencanaan pengujian, dan verifikasi integrasi pada tiap tahap siklus pengembangan.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi sistem sisi kiri V; integrasi dan uji bertahap sisi kanan V; gerbang peninjauan kematangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap spesifikasi kebutuhan di sisi kiri V dipasangkan dengan satu protokol verifikasi di sisi kanan V (ketertelusuran dua arah) [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kebutuhan keandalan dan keselamatan pada tahap konsep. 2. Bangun DFMEA lintas-domain sejajar dengan desain arsitektur subsistem. 3. Eksekusi pengujian integrasi HIL dan ESS sebelum pengesahan rilis produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target ketersediaan 99,6% pada sisi kiri diverifikasi melalui uji ketahanan dan MTTR pada sisi kanan V. Latihan: sebutkan sisi V tempat pembaruan DFMEA pertama kali dimulai (Kunci: sisi kiri, pada tahap perancangan arsitektur dan subsistem).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manajemen proyek perangkat lunak Agile secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 56 dengan alur pemodelan MIL/SIL pada Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Menyusun dokumen DFMEA baru setelah prototipe fisik selesai dibuat sehingga perubahan desain menjadi mahal.</p>
  </details>
  <details>
  <summary><h3>D. Peta hubungan Buku 56 dengan Buku 22, Buku 50, dan rumpun FMEA rinci</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas tegas agar pembaca tidak bingung membedakan cakupan buku ini dari buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi rujukan buku yang tepat untuk MIL/SIL, analisis SIL keselamatan, dan FMEA proses manufaktur.</p>
  <h4>Poin bahasan</h4><p>Batas Buku 50 (MIL/SIL); batas Buku 22 (ISO 13849-1, IEC 62061, SIL); batas rumpun Analisis Kegagalan Mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku ini menjembatani verifikasi perangkat lunak (Buku 50) menuju pengujian perangkat keras terintegrasi (HIL, ESS) dan antarmuka keselamatan dasar tanpa masuk ke sertifikasi pihak ketiga [S4, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek topik pertanyaan apakah menyangkut simulasi kontrol murni (rujuk Buku 50). 2. Cek apakah menyangkut perhitungan Performance Level atau SIL formal (rujuk Buku 22). 3. Gunakan Buku 56 untuk DFMEA lintas-domain, uji HIL, ESS, dan ketertelusuran integrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: merancang injeksi kesalahan kabel encoder pada rak HIL dikerjakan di Buku 56, sedangkan merancang model PID kontinu di simulasi dikerjakan di Buku 50. Latihan: buku mana yang membahas sertifikasi ISO 13849-1 secara rinci? (Kunci: Buku 22 pada rumpun PLC/Otomasi).</p>
  <h4>Batas Cakupan</h4><p>Pagar cakupan berlaku untuk seluruh 19 bab buku ini.</p>
  <h4>Keterkaitan</h4><p>Mencegah duplikasi materi di cabang Kontrol Mekatronika dan Robotika.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah SIL (Software-in-the-Loop) dengan SIL (Safety Integrity Level).</p>
  </details>
  <details>
  <summary><h3>E. Kosakata dasar keandalan: failure, fault, error, dan degradasi kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan istilah teknis kegagalan agar komunikasi antar-disiplin tidak rancu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fault (penyebab/cacat), error (penyimpangan keadaan), dan failure (kegagalan fungsi sistem).</p>
  <h4>Poin bahasan</h4><p>Hierarki fault-error-failure; degradasi kinerja; intermittent fault; permanent fault.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai kausal standar: $\text{fault} \rightarrow \text{error} \rightarrow \text{failure}$ (satu fault laten tidak langsung menjadi failure selama mekanisme deteksi/toleransi bekerja) [S8, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat gejala luar yang terlihat pengguna sebagai failure. 2. Lacak penyimpangan sinyal atau state internal sebagai error. 3. Identifikasi akar cacat komponen atau kode sebagai fault.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel sensor kendor (fault) menyebabkan pembacaan tegangan turun menjadi 0 V (error) sehingga mesin berhenti darurat di luar jadwal (failure). Latihan: klasifikasikan lonjakan overshoot sementara yang masih di bawah batas trip (Kunci: error atau degradasi kinerja, belum menjadi failure total).</p>
  <h4>Batas Cakupan</h4><p>Definisi mengacu pada standar teknik mekatronika dan diagnosis kesalahan umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa baku di seluruh tabel DFMEA dan laporan anomali Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis gejala failure pada kolom penyebab (cause) di lembar kerja DFMEA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fondasi Probabilitas dan Metrik Keandalan untuk Integrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metrik kuantitatif keandalan sistem, diagram blok keandalan, serta batasan asumsi distribusi yang lazim dipakai dalam teknik mekatronika.</p>
  <details>
  <summary><h3>A. Fungsi keandalan R(t), laju kegagalan lambda(t), dan kurva bak mandi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku kegagalan komponen sepanjang umur pakai dari cacat awal hingga keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang kelangsungan hidup komponen menggunakan model eksponensial untuk fase umur berguna.</p>
  <h4>Poin bahasan</h4><p>Reliability function $R(t)$; hazard rate $\lambda(t)$; infant mortality; useful life; wear-out.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fase laju kegagalan konstan: $R(t) = e^{-\lambda t}$ dengan $\lambda$ dalam kegagalan per jam dan $t$ dalam jam [S3, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan komponen berada pada fase umur berguna (bukan cacat awal atau keausan). 2. Konversi satuan $\lambda$ dan $t$ agar konsisten dalam jam. 3. Hitung $R(t) = e^{-\lambda t}$ dan bandingkan terhadap target keandalan spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dengan $\lambda = 2 \times 10^{-5}\text{/jam}$ memiliki $R(1.000) = e^{-0{,}02} = 0{,}9802$ ($98{,}02\%$) dan $R(5.000) = e^{-0{,}10} = 0{,}9048$ ($90{,}48\%$). Latihan: hitung $R(2.500)$ untuk nilai $\lambda$ yang sama (Kunci: $e^{-0{,}05} = 0{,}9512$ atau $95{,}12\%$).</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik Weibull penuh dengan estimasi parameter data lapangan ada di literatur keandalan lanjut.</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep penyaringan cacat awal (ESS) di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan laju kegagalan dalam satuan per juta jam dengan waktu operasi dalam hari tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan MTBF, MTTF, MTTR, dan ketersediaan operasional sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keandalan fisik dan kemudahan perbaikan terhadap waktu operasi bersih mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MTBF dan ketersediaan inheren (availability) sistem yang dapat diperbaiki.</p>
  <h4>Poin bahasan</h4><p>MTBF (repairable); MTTF (non-repairable); MTTR (waktu perbaikan rata-rata); inherent availability $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem eksponensial: $\text{MTBF} = 1/\lambda$ dan ketersediaan $A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$ [S3, Bab 16].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan apakah subsistem dapat diperbaiki (MTBF) atau sekali pakai (MTTF). 2. Hitung rata-rata waktu diagnosa dan penggantian sebagai MTTR. 3. Substitusikan ke rumus $A$ dan evaluasi selisih terhadap target uptime pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda = 2 \times 10^{-5}\text{/jam}$, diperoleh $\text{MTBF} = 50.000\text{ jam}$; pada mesin produksi dengan $\text{MTBF} = 500\text{ jam}$ dan $\text{MTTR} = 2\text{ jam}$, ketersediaan $A = 500 / 502 = 99{,}60\%$. Latihan: hitung $A$ jika MTTR dipersingkat menjadi $1\text{ jam}$ (Kunci: $500 / 501 = 99{,}80\%$).</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan operasional yang memasukkan waktu tunggu suku cadang tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menetapkan target pada Studi Kasus 2 (Bab 19A).</p>
  <h4>Kesalahan umum</h4><p>Mengartikan MTBF 50.000 jam sebagai jaminan satu unit pasti hidup tanpa gagal selama 50.000 jam.</p>
  </details>
  <details>
  <summary><h3>C. Diagram blok keandalan seri, paralel, dan konfigurasi k-out-of-n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model struktur logis keandalan untuk melihat titik tunggal kegagalan (single point of failure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keandalan gabungan konfigurasi seri dan paralel aktif untuk membandingkan opsi redundansi.</p>
  <h4>Poin bahasan</h4><p>Reliability Block Diagram (RBD); seri vs paralel aktif; konfigurasi $k$-out-of-$n$ ($k$ dari $n$).</p>
  <h4>Definisi &amp; notasi</h4><p>Paralel aktif $n$ kanal identik independen: $R_{\text{par}} = 1 - (1 - R)^n$; seri: $R_{\text{ser}} = \prod_{i=1}^n R_i$ [S3, Bab 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar blok fungsional sesuai ketergantungan keberhasilan operasi. 2. Identifikasi semua blok seri yang menjadi single point of failure. 3. Evaluasi kenaikan keandalan dan biaya jika blok terlemah diduplikasi paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sensor paralel identik dengan masing-masing $R = 0{,}90$ menghasilkan $R_{\text{par}} = 1 - 0{,}10^2 = 0{,}9900$; tiga kanal menghasilkan $1 - 0{,}10^3 = 0{,}9990$. Latihan: hitung $R_{\text{par}}$ dua pompa identik dengan $R = 0{,}95$ (Kunci: $1 - 0{,}05^2 = 0{,}9975$).</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan kegagalan antar-kanal bersifat independen; common-cause failure dibahas di Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan desain arsitektur redundansi di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem paralel tetap andal penuh padahal katup atau catu daya utamanya dipasang seri tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Inferensi tegangan-kekuatan (load-strength interference) lintas domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa kegagalan terjadi ketika beban puncak melampaui kekuatan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai margin desain dan risiko tumpang tindih antara sebaran beban operasi dan sebaran kekuatan komponen.</p>
  <h4>Poin bahasan</h4><p>Beban (stress/load); kekuatan (strength); safety margin; daerah interferensi (interference region).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan terjadi saat $L &gt; S$ (beban melampaui kekuatan); margin keamanan dasar ditentukan dari jarak antara rata-rata $\mu_S - \mu_L$ terhadap simpangan baku gabungan [S3, Bab 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi beban terburuk lintas-domain (torsi mekanik, arus puncak, suhu ruang). 2. Bandingkan nilai batas kekuatan komponen termasuk toleransi dan derating. 3. Perlebar jarak margin jika kurva beban dan kekuatan berpotensi saling bersinggungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: resistor daya 1 W yang menerima lonjakan transien 1,2 W pada suhu ruang tinggi berada pada daerah interferensi sehingga mudah rusak. Latihan: sebutkan dua cara memperkecil daerah interferensi beban-kekuatan (Kunci: menurunkan beban puncak/derating atau menaikkan kekuatan/rating komponen).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemahaman konseptual dan pemetaan margin desain, tanpa derivasi integral normal ganda.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan batas uji ESS dan HALT pada Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem hanya menggunakan nilai beban rata-rata tanpa memasukkan beban transien puncak.</p>
  </details>
  <details>
  <summary><h3>E. Batas penggunaan asumsi laju kegagalan konstan pada sistem mekanik</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan insinyur agar tidak menyalahgunakan model eksponensial untuk komponen aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan asumsi laju kegagalan konstan tidak sah dan harus diganti dengan model penuaan.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan eksponensial; fatik siklus; korosi; keausan bantalan dan sabuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk komponen mekanik aus, laju kegagalan $\lambda(t)$ meningkat seiring waktu atau siklus sehingga sering dimodelkan dengan distribusi Weibull bentuk $\beta &gt; 1$ [S3, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa mekanisme kegagalan dominan tiap komponen kritis. 2. Gunakan asumsi $\lambda$ konstan hanya untuk estimasi awal elektronik pada umur berguna. 3. Jadwalkan perawatan preventif atau uji umur dipercepat untuk komponen mekanik dengan $\beta &gt; 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: umur pakai bantalan gelinding didominasi fatik kontak sehingga peluang gagalnya naik tajam setelah melewati $L_{10}$. Latihan: sebutkan arti parameter bentuk Weibull $\beta &lt; 1$ vs $\beta &gt; 1$ (Kunci: $\beta &lt; 1$ menunjukkan cacat awal/infant mortality; $\beta &gt; 1$ menunjukkan keausan/wear-out).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik regresi Maximum Likelihood Estimation untuk data Weibull.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori probabilitas ke strategi pemeliharaan dan uji ESS Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan perhitungan MTBF eksponensial untuk memprediksi kapan rantai mekanis akan putus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: DFMEA Komponen versus DFMEA Lintas-Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan kerangka 7 langkah harmonisasi AIAG-VDA 2019 dari tingkat komponen ke tingkat sistem mekatronik lintas-domain.</p>
  <details>
  <summary><h3>A. Keterbatasan DFMEA silois per departemen mekanik, listrik, dan firmware</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan titik buta yang muncul ketika masing-masing disiplin bekerja terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi minimal tiga risiko kegagalan sistem yang lolos dari DFMEA departemen tunggal.</p>
  <h4>Poin bahasan</h4><p>Siloed FMEA; celah tanggung jawab antarmuka; duplikasi mitigasi yang saling bertabrakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan integrasi umumnya muncul di perbatasan dua subsistem yang masing-masing dinyatakan lulus inspeksi lokal [S1, Bag. 1; S2, Klausul 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan lembar DFMEA mekanik, listrik, dan firmware yang sudah ada. 2. Tandai setiap masukan dan keluaran yang melewati batas antar-disiplin. 3. Pindahkan seluruh interaksi tersebut ke dalam satu lembar DFMEA tingkat sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim mekanik merancang rem pegas menutup saat mati listrik, sementara tim firmware merancang pelepasan rem otomatis saat reboot, sehingga beban jatuh sesaat. Latihan: sebutkan satu kerugian membuat DFMEA hanya di satu departemen (Kunci: kegagalan interaksi antar-domain tidak memiliki pemilik analisis sehingga lolos ke tahap integrasi).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyatuan perspektif lintas-domain.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama perlunya Interface Matrix di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan berkas Excel FMEA departemen tanpa menyamakan tingkat keparahan efek sistem.</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan 7 langkah harmonisasi AIAG-VDA 2019 pada level sistem</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta utuh metodologi FMEA modern dari perencanaan hingga dokumentasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan dan menjelaskan fungsi tujuh langkah AIAG-VDA 2019 untuk proyek mekatronika.</p>
  <h4>Poin bahasan</h4><p>Step 1 Planning; Step 2 Structure; Step 3 Function; Step 4 Failure; Step 5 Risk; Step 6 Optimization; Step 7 Results Documentation.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan baku AIAG-VDA: Langkah 1 (perencanaan) &rarr; Langkah 2–4 (analisis sistem) &rarr; Langkah 5–6 (analisis &amp; mitigasi risiko) &rarr; Langkah 7 (dokumentasi hasil) [S1, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan cakupan, tim, dan tenggat pada Langkah 1. 2. Bangun pohon struktur, jaring fungsi, dan jaring kegagalan pada Langkah 2–4. 3. Nilai S/O/D/AP, tetapkan tindakan mitigasi, lalu dokumentasikan ringkasan risiko pada Langkah 5–7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum menilai angka S/O/D pada motor penggerak, tim wajib menyelesaikan pohon struktur dan daftar fungsi terlebih dahulu. Latihan: pada langkah keberapa Action Priority (AP) ditentukan dalam AIAG-VDA 2019? (Kunci: Langkah 5, Risk Analysis).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada DFMEA desain sistem, bukan PFMEA proses manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung Bab 3C–3E dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengisi kolom mode gagal dan angka RPN tanpa menyusun fungsi dan struktur sistem.</p>
  </details>
  <details>
  <summary><h3>C. Analisis struktur (Structure Analysis) hierarki sistem-subsistem-antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur pohon sistem yang eksplisit mencakup elemen antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun struktur tiga tingkat: System Item, Subsystem/Interface, dan Component/Code Element.</p>
  <h4>Poin bahasan</h4><p>System Item; Focus Element; Next Higher Level; Next Lower Level; boundary elements.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam DFMEA sistem, setiap Focus Element dihubungkan ke tingkat lebih tinggi (efek sistem) dan lebih rendah (penyebab teknis) [S1, Bab 2.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan sistem induk sebagai tingkat teratas (misal modul aktuator pintu). 2. Dekomposisi menjadi subsistem fisik, elektronik, firmware, serta elemen antarmuka. 3. Pastikan setiap konektor, poros kopling, dan bus komunikasi muncul eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada robot pick-and-place, kabel daya bergerak (drag chain cable) dimasukkan sebagai elemen antarmuka tersendiri antara base dan lengan atas. Latihan: sebutkan tingkat 'Next Higher Level' dari subsistem driver motor BLDC (Kunci: sistem penggerak/aktuator atau mesin induk).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur bill-of-materials manufaktur rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk analisis fungsi di Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kabel harness, konektor, dan baut pengikat dari pohon struktur DFMEA.</p>
  </details>
  <details>
  <summary><h3>D. Analisis fungsi (Function Analysis) dan jaring fungsi lintas domain</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi utama, fungsi keselamatan, dan syarat kinerja terukur pada tiap elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis pernyataan fungsi dalam format kata kerja + objek + target terukur.</p>
  <h4>Poin bahasan</h4><p>Primary function; secondary/safety function; persyaratan kuantitatif; function net.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan fungsi yang baik selalu terukur (misal 'menggerakkan pintu sejauh 1,0 m dalam $\le 3{,}0\text{ s}$ pada gaya maks 150 N') agar kegagalannya tegas [S1, Bab 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi utama tiap elemen sistem dan antarmuka. 2. Cantumkan target numerik atau toleransi kinerja dari dokumen kebutuhan. 3. Hubungkan fungsi antar-elemen untuk membentuk jaring fungsi lintas-domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi sensor suhu diubah dari 'membaca suhu' menjadi 'mengukur suhu stator $0\text{–}150\,^\circ\text{C}$ dengan akurasi $\pm 2\,^\circ\text{C}$ tiap $100\text{ ms}$'. Latihan: perbaiki pernyataan fungsi 'menjaga rem' agar terukur (Kunci: 'menahan beban statis 500 N tanpa selip lebih dari 1 mm saat catu daya terputus').</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketajaman bahasa spesifikasi fungsi.</p>
  <h4>Keterkaitan</h4><p>Mempermudah identifikasi mode kegagalan parsial dan intermiten pada Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menulis fungsi yang terlalu kabur sehingga sulit menentukan apakah sistem gagal atau tidak.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Failure Net (Failure Cause, Failure Mode, Failure Effect)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga hubungan sebab-akibat tiga tingkat agar tidak terjadi pencampuran kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rantai Failure Cause (FC) &rarr; Failure Mode (FM) &rarr; Failure Effect (FE) secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Failure Effect (Next Higher Level); Failure Mode (Focus Element); Failure Cause (Next Lower Level).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu Failure Mode dapat berasal dari beberapa Failure Cause berbeda dan menghasilkan satu atau lebih Failure Effect pada sistem [S1, Bab 2.4; S2, Klausul 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan Failure Mode sebagai negasi dari fungsi (hilang, parsial, berlebih, intermiten, tidak diinginkan). 2. Hubungkan setiap FM ke dampak nyata pengguna/keselamatan di kolom FE. 3. Lacak akar penyebab teknis di tingkat komponen atau kode di kolom FC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FM 'torsi keluaran terlalu rendah' memiliki FC mekanik (sabuk kendur) dan FC listrik (tegangan suplai turun), dengan FE 'pintu gagal menutup penuh dalam batas waktu'. Latihan: sebutkan empat kategori umum Failure Mode dari satu fungsi (Kunci: kehilangan fungsi, degradasi/parsial, fungsi berlebih, dan fungsi tidak diinginkan/intermiten).</p>
  <h4>Batas Cakupan</h4><p>Pencatatan berfokus pada kejelasan logika rantai kausal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penilaian S, O, D, dan AP pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaruh penyebab fisik seperti 'baut kendur' di kolom Failure Mode alih-alih di kolom Failure Cause.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Identifikasi Interface Failure Mode pada Batas Domain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah alat visual dan taksonomi untuk menangkap mode kegagalan di perbatasan mekanik, listrik, termal, dan perangkat lunak.</p>
  <details>
  <summary><h3>A. Taksonomi antarmuka mekatronik: mekanik, daya, sinyal, termal, dan data</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh jalur pertukaran energi dan informasi antar-subsistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kelima jenis antarmuka fisik/logis pada satu unit mesin cerdas.</p>
  <h4>Poin bahasan</h4><p>Mechanical load interface; power/energy; analog/digital signal; thermal transfer; data/protocol.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap antarmuka dikaji sebagai pertukaran energi, materi, atau informasi yang memiliki batas toleransi [S4, Bag. 4; S5, Bab 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh pasangan subsistem yang saling terhubung. 2. Beri label jenis interaksi (Mekanik, Daya, Sinyal, Termal, Data) pada tiap hubungan. 3. Catat kondisi batas kritis seperti tegangan maks, torsi puncak, atau laju baud.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: antara motor BLDC dan kontroler terdapat tiga antarmuka sekaligus: daya 3-fasa, sinyal Hall/encoder, dan perpindahan panas ke pelat pemasangan. Latihan: sebutkan jenis antarmuka antara sensor tekanan I2C dan mikrokontroler (Kunci: daya catu dan data/protokol digital).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas desain protokol jaringan tingkat fisik Ethernet/CAN secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi penyusunan Interface Matrix pada Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memetakan sambungan kabel listrik dan melupakan jalur rambatan panas maupun getaran mekanik.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Diagram (P-Diagram) untuk menangkap noise factor dan input</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan seluruh masukan, kontrol, keluaran ideal, kesalahan, dan gangguan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun P-Diagram lengkap untuk satu subsistem mekatronik kritis.</p>
  <h4>Poin bahasan</h4><p>Input signal; Control factors; Ideal function; Error states; Noise factors (5 kategori).</p>
  <h4>Definisi &amp; notasi</h4><p>Lima kategori noise factor standar AIAG-VDA: piece-to-piece variation, change over time, customer usage, external environment, dan system interaction [S1, Bab 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi ideal dan error state pada sisi kanan diagram. 2. Cantumkan input sinyal dan parameter desain yang bisa dikendalikan desainer. 3. Daftar seluruh noise factor dari lima kategori yang mampu mengganggu sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sensor posisi optik, debu pabrik (external environment) dan getaran rangka (system interaction) adalah noise factor utama penyebab error state. Latihan: sebutkan contoh noise factor kategori 'change over time' pada motor DC (Kunci: keausan sikat karbon atau penurunan pelumasan bantalan).</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai alat bantu pra-DFMEA sebelum pengisian tabel.</p>
  <h4>Keterkaitan</h4><p>Memperkaya kolom Failure Cause dan kontrol pencegahan di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kategori interaksi sistem padahal subsistem dipasang berdekatan dengan sumber panas/EMI.</p>
  </details>
  <details>
  <summary><h3>C. Interface Matrix dan Boundary Diagram untuk sistem mesin cerdas</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan matriks pasangan untuk memastikan tidak ada antarmuka yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat Boundary Diagram dan mengonversinya menjadi Interface Matrix yang dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Boundary diagram; scope line; matrix cells (P/E/I/M); tanda interaksi kuat vs lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ subsistem di dalam batas desain, terdapat maksimal $n(n-1)/2$ pasangan antarmuka potensial yang perlu diperiksa [S1, Bab 2.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar kotak subsistem di dalam garis batas desain dan lingkungan eksternal di luar batas. 2. Susun matriks baris-kolom berisi seluruh subsistem dan lingkungan luar. 3. Tandai setiap sel yang memiliki pertukaran fisik, energi, sinyal, atau data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem dengan $5$ subsistem memiliki $5 \times 4 / 2 = 10$ pasangan antarmuka internal yang wajib disaring pada matriks. Latihan: hitung jumlah pasangan antarmuka unik untuk $6$ subsistem (Kunci: $6 \times 5 / 2 = 15$ pasangan).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keteraturan dokumentasi batas sistem.</p>
  <h4>Keterkaitan</h4><p>Langsung dirujuk pada Studi Kasus 1 di Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan baris interaksi antara subsistem dengan lingkungan luar (suhu, debu, operator).</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan tersembunyi akibat kopling termal-mekanik dan interferensi EMI</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kegagalan yang sulit muncul saat simulasi ideal karena melibatkan fisika lintas-domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala kopling panas-gesekan dan derau elektromagnetik pada sambungan sistem.</p>
  <h4>Poin bahasan</h4><p>Thermal expansion mismatch; solder fatigue; conducted/radiated EMI; crosstalk.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan ekspansi termal $\Delta L = L_0 (\alpha_1 - \alpha_2) \Delta T$ menimbulkan tegangan geser berulang pada sambungan mekanik dan kaki komponen [S3, Bab 8; S5, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa pasangan material berbeda koefisien muai termal yang mengalami siklus panas tinggi. 2. Periksa jalur kabel sinyal sensor yang bersebelahan dengan kabel daya PWM motor. 3. Cantumkan potensi kegagalan intermiten tersebut pada DFMEA antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada panjang $L_0 = 200\text{ mm}$, beda $\alpha = 10 \times 10^{-6}\text{/K}$, dan $\Delta T = 50\text{ K}$, selisih pemuaian mencapai $\Delta L = 0{,}10\text{ mm}$ yang cukup mengikat bantalan presisi. Latihan: sebutkan dampak kabel encoder tak terpelindung yang diikat sejajar kabel motor PWM (Kunci: pulsa palsu akibat induksi EMI yang mengganggu estimasi kecepatan/posisi).</p>
  <h4>Batas Cakupan</h4><p>Mitigasi EMC rinci dijelaskan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan profil siklus termal pada uji ESS di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kegagalan hanya terjadi bila komponen bersentuhan langsung secara fisik.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan kontrak antarmuka perangkat lunak terhadap perangkat keras fisik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ketidakcocokan satuan, polaritas, tipe data, dan waktu tunggu antara kode dan perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi lima jenis pelanggaran kontrak antarmuka perangkat lunak-ke-perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Mismatch satuan SI; inversi polaritas; integer overflow; stale data; timeout komunikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sinyal yang melewati batas perangkat lunak ke keras wajib memiliki rentang valid $[y_{\min}, y_{\max}]$, laju pembaruan, dan status validitas/timeout [S6, Bab 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa dokumen ICD (Interface Control Document) untuk satuan, skala, dan tanda polaritas tiap sinyal. 2. Periksa batas tipe data integer/float terhadap nilai ekstrem fisik. 3. Pastikan kode menangani kondisi data basi (stale) atau putus komunikasi dengan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor torsi melaporkan satuan mNm tetapi fungsi proteksi firmware membacanya sebagai Nm, memicu trip palsu 1.000 kali lebih sensitif. Latihan: sebutkan risiko jika nilai sudut encoder 16-bit tidak ditangani saat wrap-around (Kunci: lonjakan posisi semu yang membuat kendali menggerakkan aktuator dengan kecepatan maksimum ke arah salah).</p>
  <h4>Batas Cakupan</h4><p>Pengujian injeksi kesalahan kode dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DFMEA sistem dengan verifikasi HIL pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan penetapan skala ADC dan arah putar motor ke asumsi lisan tanpa tertulis di ICD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penilaian Severity, Occurrence, Detection, RPN, dan Action Priority</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan skema penilaian risiko klasik RPN dengan pendekatan modern Action Priority (AP) AIAG-VDA 2019 beserta tata kelola eskalasinya.</p>
  <details>
  <summary><h3>A. Skala peringkat Severity (S), Occurrence (O), dan Detection (D) sistem</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria penilaian 1 sampai 10 yang objektif untuk tim lintas-disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai S, O, dan D secara konsisten dengan merujuk pada tabel kriteria AIAG-VDA 2019.</p>
  <h4>Poin bahasan</h4><p>Severity (1–10 dampak efek); Occurrence (1–10 peluang sebab); Detection (1–10 efektivitas deteksi sebelum rilis).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $S=9\text{–}10$ selalu mencerminkan dampak keselamatan atau pelanggaran regulasi tanpa/dengan peringatan [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nilai Severity berdasarkan dampak terburuk Failure Effect pada pengguna/keselamatan. 2. Nilai Occurrence berdasarkan frekuensi sebab dengan kontrol pencegahan yang sudah ada. 3. Nilai Detection berdasarkan kemampuan uji desain menangkap cacat sebelum produksi massal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan rem darurat diberi $S=10$ (keselamatan), bukan $S=5$ meskipun jarang terjadi. Latihan: sebutkan apakah nilai Detection diturunkan oleh inspeksi operator di lapangan setelah produk dijual (Kunci: tidak, Detection pada DFMEA menilai kemampuan deteksi sebelum desain dirilis ke produksi).</p>
  <h4>Batas Cakupan</h4><p>Mengikuti tabel konsep 1–10 AIAG-VDA 2019 tanpa mencetak ulang seluruh halaman tabel berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan RPN dan AP pada Bab 5B–5C.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan angka Severity karena merasa peluang terjadinya sangat kecil.</p>
  </details>
  <details>
  <summary><h3>B. Kelemahan matematis skor RPN klasik (kasus S tinggi, O dan D rendah)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa perkalian sederhana RPN = S x O x D dapat menutupi risiko keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara numerik kasus di mana RPN kecil tetap mengandung risiko tinggi.</p>
  <h4>Poin bahasan</h4><p>Rumus $\text{RPN} = S \times O \times D$; ambang batas sembarang; efek kompensasi perkalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor $\text{RPN} = S \times O \times D$ memperlakukan ketiga faktor berbobot sama sehingga $9 \times 2 \times 2 = 36$ tampak jauh lebih aman dari $4 \times 5 \times 5 = 100$ [S1, Bab 2.5; S2, Klausul 7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan pasangan skenario dengan S tinggi namun RPN rendah terhadap skenario S sedang namun RPN lebih besar. 2. Tunjukkan bahwa penggunaan batas RPN tunggal (misal hanya menindak $\text{RPN} \ge 100$) berisiko meloloskan bahaya keselamatan. 3. Beralih ke penilaian berbasis matriks prioritas (AP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahaya keselamatan ($S=9, O=2, D=2$) menghasilkan $\text{RPN} = 36$, sedangkan gangguan kosmetik ($S=4, O=5, D=5$) menghasilkan $\text{RPN} = 100$. Latihan: hitung RPN untuk $S=10, O=1, D=2$ dan jelaskan mengapa tetap wajib ditinjau (Kunci: $\text{RPN} = 20$; wajib ditinjau karena $S=10$ menyangkut keselamatan nyawa).</p>
  <h4>Batas Cakupan</h4><p>Menekankan kelemahan metodologis RPN sebagai alasan transisi ke AP.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan penerapan tabel Action Priority di Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan prioritas perbaikan tim semata-mata dari angka RPN terbesar.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Action Priority (AP: High, Medium, Low) standar AIAG-VDA 2019</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aturan prioritas terstruktur yang memberi bobot tertinggi pada Severity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan status Action Priority (H/M/L) dari kombinasi S, O, dan D.</p>
  <h4>Poin bahasan</h4><p>AP High (H); AP Medium (M); AP Low (L); prioritas hierarki S lalu O lalu D.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam AIAG-VDA 2019, AP mendahulukan $S$, diikuti $O$, lalu $D$ sehingga kombinasi $S=9\text{–}10$ dengan $O$ rendah tetap dapat berstatus High atau Medium [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa rentang nilai Severity terlebih dahulu ($9\text{–}10$, $7\text{–}8$, $4\text{–}6$, $2\text{–}3$). 2. Cocokkan dengan tingkat Occurrence dan Detection pada tabel logika AP AIAG-VDA. 3. Beri label H (wajib tindakan), M (sangat disarankan tindakan), atau L (dapat diterima).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus bahaya keselamatan ($S=9, O=2, D=2$) meskipun RPN hanya 36 tidak langsung dianggap selesai, melainkan mendapat tinjauan AP lebih ketat daripada kasus kosmetik. Latihan: sebutkan urutan bobot prioritas tiga parameter pada AP AIAG-VDA (Kunci: Severity tertinggi, kemudian Occurrence, lalu Detection).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada logika klasifikasi H/M/L.</p>
  <h4>Keterkaitan</h4><p>Menentukan skenario prioritas yang wajib masuk ke pengujian HIL pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap status AP Low berarti komponen tidak memerlukan pengujian standar sama sekali.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kontrol pencegahan (PC) dan kontrol deteksi (DC) pada nilai O dan D</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tindakan yang mencegah terjadinya sebab vs tindakan yang hanya mendeteksi cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan tiap kontrol desain sebagai Prevention Control (PC) atau Detection Control (DC).</p>
  <h4>Poin bahasan</h4><p>Prevention Control (memengaruhi O); Detection Control (memengaruhi D); bukti efektivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: perubahan desain/derating menurunkan $O$, sedangkan penambahan uji HIL/ESS menurunkan $D$ (tidak menurunkan $O$) [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis semua kontrol pencegahan (standar desain, simulasi, derating, proteksi mekanik) pada kolom PC. 2. Tulis semua uji verifikasi (HIL, uji siklus termal, uji beban) pada kolom DC. 3. Pastikan nilai O dan D hanya diturunkan setelah bukti PC/DC benar-benar selesai dan lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang pelindung polaritas balik (dioda/MOSFET) adalah PC yang menurunkan O; menambah uji injeksi polaritas balik di lab adalah DC yang menurunkan D. Latihan: termasuk kategori PC atau DC penambahan skrip uji regresi HIL? (Kunci: Detection Control / DC, memengaruhi nilai D).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan bukti pengujian laboratorium nyata.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tata kelola penutupan tindakan di Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai Occurrence hanya dengan menambah frekuensi inspeksi atau pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Tata kelola eskalasi temuan berisiko tinggi dan bukti penutupan tindakan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap tindakan mitigasi AP High memiliki pemilik, tenggat, dan bukti verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur penutupan baris tindakan optimasi dari status terbuka hingga terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Action owner; target completion date; status tindakan; bukti objektif penutupan; penilaian ulang S/O/D/AP.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu baris tindakan dianggap selesai hanya bila status = Verified dan disertai tautan bukti objektif (revisi gambar, laporan uji, atau commit kode) [S1, Bab 2.6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan satu nama pemilik dan tanggal target untuk setiap tindakan AP High/Medium. 2. Laksanakan perbaikan desain atau pengujian dan lampirkan nomor dokumen bukti. 3. Lakukan penilaian ulang S/O/D/AP pasca-tindakan oleh tim lintas-disiplin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tindakan 'tambahkan resistor pull-down pada sinyal enable' ditutup setelah revisi skematik v2.1 dan uji power-up HIL menunjukkan tidak ada lonjakan gerak. Latihan: sebutkan syarat minimal agar status tindakan DFMEA boleh diubah ke 'Selesai' (Kunci: ada bukti verifikasi objektif dan penilaian ulang AP yang disetujui tim).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan eskalasi manajemen tingkat lanjut dilanjutkan di Bab 17C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan DFMEA dengan sistem pelacakan anomali Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menutup baris risiko DFMEA berdasarkan janji lisan bahwa perubahan akan dilakukan nanti.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan daftar periksa audit mandiri penilaian DFMEA lintas-domain</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab penilaian risiko dengan daftar periksa konsistensi sebelum masuk ke arsitektur pengaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa setiap baris DFMEA berisiko tinggi bebas kesalahan penilaian umum.</p>
  <h4>Poin bahasan</h4><p>Konsistensi S vs FE; pemisahan PC dan DC; kelengkapan pemilik tindakan AP High.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit internal memastikan rasio ketidakkonsistenan antara nilai $S$ dan deskripsi dampak keselamatan bernilai nol [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa seluruh baris dengan $S=9\text{–}10$ apakah sudah benar-benar menyangkut dampak keselamatan atau regulasi. 2. Pastikan tidak ada tindakan DC yang dipakai untuk menurunkan angka O. 3. Pastikan seluruh baris AP High memiliki pemilik dan tanggal target tertulis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tinjauan mandiri menangkap 2 baris dengan $S=9$ yang belum memiliki pemilik tindakan sebelum rapat gerbang dimulai. Latihan: sebutkan satu hal yang wajib diperiksa ulang bila nilai D diturunkan menjadi 2 (Kunci: harus ada bukti uji verifikasi objektif yang mampu menangkap kegagalan tersebut sebelum produksi).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada peninjauan mutu lembar kerja DFMEA.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju arsitektur fail-safe Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengesahkan DFMEA tanpa melakukan pengecekan silang terhadap kolom PC, DC, dan bukti penutupan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Fail-Safe, Deteksi Kesalahan, dan Toleransi Gangguan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pola desain proteksi internal agar mesin tetap berada pada keadaan aman saat terjadi kegagalan sensor, aktuator, atau pengendali.</p>
  <details>
  <summary><h3>A. Konsep fail-safe, fail-operational, dan degradasi anggun (graceful degradation)</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi perilaku sistem saat mengalami kerusakan sesuai tingkat risikonya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan mode respons aman (safe state) yang paling sesuai untuk jenis mesin berbeda.</p>
  <h4>Poin bahasan</h4><p>Fail-safe (henti aman); fail-operational (tetap jalan); graceful degradation (kinerja diturunkan terbatas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem berisiko mekanis, keadaan aman biasanya berarti energi gerak diputus ($F=0$, rem aktif) dalam batas waktu henti $t_{\text{safe}}$ [S8, Bab 14].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Klasifikasikan apakah penghentian mendadak aman dilakukan bagi mesin/operator. 2. Pilih fail-safe untuk mesin stasioner yang dapat berhenti aman, atau fail-operational untuk sistem kritis yang tidak boleh berhenti. 3. Definisikan batas operasi terbatas pada mode degradasi anggun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pintu geser otomatis memilih fail-safe berhenti/membuka saat sensor terjepit gagal, sedangkan kemudi kendaraan memilih fail-operational terbatas. Latihan: sebutkan contoh mode degradasi anggun pada robot pembawa barang (Kunci: kecepatan dibatasi 30% dan peringatan aktif saat salah satu lidar mengalami penurunan sinyal).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur avionik redundansi rangkap tiga (TMR).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar skenario uji injeksi kesalahan di Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengira mematikan daya selalu menjadi keadaan aman padahal beban menggantung dapat jatuh bebas.</p>
  </details>
  <details>
  <summary><h3>B. Diagnostik dasar aktuator dan sensor: range check, plausibility, dan watchdog</h3></summary>
  <p><strong>Catatan:</strong> Memasang pemeriksa kewajaran sinyal dan pemantau kesehatan perangkat lunak secara ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang aturan pemeriksaan rentang, kelajuan ubah, dan watchdog timer pada kontroler.</p>
  <h4>Poin bahasan</h4><p>Range check; rate-of-change limit; plausibility check; hardware watchdog timer.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan rentang valid: $y_{\min} \le y \le y_{\max}$ dengan jeda konfirmasi (debounce) $t_{\text{db}}$ untuk mencegah trip palsu akibat spike sesaat [S6, Bab 9; S8, Bab 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan batas atas/bawah fisik sensor termasuk margin noise. 2. Pasang pemeriksa laju perubahan ($|\Delta y/\Delta t|$) terhadap batas fisika gerak mesin. 3. Aktifkan hardware watchdog yang memicu reset terkendali jika loop utama macet melewati batas waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor arus 4–20 mA yang terbaca 1,5 mA selama 50 ms langsung ditandai putus kabel (open-circuit). Latihan: mengapa watchdog timer harus memakai periferal perangkat keras terpisah dari loop perangkat lunak? (Kunci: agar tetap mampu mereset sistem saat CPU atau kode utama mengalami hang/deadlock).</p>
  <h4>Batas Cakupan</h4><p>Implementasi register mikrokontroler dibahas di rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Menjadi objek verifikasi utama saat pengujian fault injection di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mereset watchdog di dalam interrupt timer latar belakang sehingga hang di loop utama tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi anomali berbasis residu model sederhana (parity equation)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keluaran nyata dengan prediksi model sederhana untuk mendeteksi kerusakan lebih dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sinyal residu dasar dan menetapkan ambang batas deteksi kegagalan.</p>
  <h4>Poin bahasan</h4><p>Residu $r(t) = y_{\text{ukur}}(t) - y_{\text{model}}(t)$; ambang batas $\theta$; false alarm vs missed detection.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem linier orde satu, persamaan paritas sederhana menghitung residu $r(k) = y(k) - \hat{y}(k)$; alarm aktif jika $|r(k)| &gt; \theta$ selama beberapa sampel berturut-turut [S8, Bab 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bangun model referensi ringan (misal hubungan tegangan-kecepatan motor tunak). 2. Hitung selisih antara pengukuran nyata dan prediksi model setiap siklus. 3. Setel ambang $\theta$ di atas pita derau normal agar false alarm minimal namun kerusakan cepat terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor diperintahkan pada kecepatan 100 rad/s namun encoder hanya membaca 60 rad/s ($|r| = 40\text{ rad/s} &gt; \theta = 15\text{ rad/s}$) selama 0,2 s sehingga memicu peringatan macet mekanis. Latihan: sebutkan trade-off bila ambang batas $\theta$ disetel terlalu kecil (Kunci: deteksi menjadi lebih cepat tetapi risiko false alarm akibat derau normal meningkat tajam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas observer Kalman atau metode statistik PCA penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke teknik validasi model pada Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan sinyal tanpa menyaring derau transien sesaat saat perintah akselerasi berubah mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Redundansi fisik versus redundansi analitik beserta trade-off biaya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penambahan perangkat keras ganda dengan estimasi perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih opsi redundansi yang tepat berdasarkan anggaran biaya, ruang, dan tuntutan keandalan.</p>
  <h4>Poin bahasan</h4><p>Hardware redundancy (1oo2, 2oo3); analytical redundancy; voting logic; penalti biaya dan bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah satu sensor paralel identik ($R=0{,}90$) menaikkan keandalan dari $0{,}90$ ke $0{,}99$ dengan konsekuensi biaya 2x serta tambahan ruang dan kabel [S3, Bab 6; S8, Bab 14].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung peningkatan keandalan dan penurunan risiko AP dari opsi duplikasi perangkat keras. 2. Bandingkan dengan opsi redundansi analitik (misal estimasi arus motor menggantikan sensor torsi cadangan). 3. Pilih pendekatan berdasarkan kecukupan margin keselamatan dan biaya seri produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sakelar batas (limit switch) dipasang paralel sebagai redundansi fisik; untuk mesin murah, estimasi posisi dari langkah motor digunakan sebagai pembanding analitik. Latihan: sebutkan satu keunggulan redundansi analitik dibanding redundansi fisik (Kunci: tidak menambah biaya perangkat keras, bobot, kabel, maupun titik kegagalan konektor baru).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan desain awal sebelum masuk ke standar keselamatan formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan RBD Bab 2C ke pencegahan common-cause di Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua sensor identik tanpa merancang logika voting atau deteksi ketidaksepakatan (discrepancy check).</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan common-cause failure pada jalur sensor dan catu daya ganda</h3></summary>
  <p><strong>Catatan:</strong> Menghindari situasi di mana satu gangguan tunggal melumpuhkan kedua kanal redundan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi faktor penyebab umum (CCF) dan menerapkan teknik pemisahan fisik/keragaman.</p>
  <h4>Poin bahasan</h4><p>Common-Cause Failure (CCF); pemisahan fisik kabel; keragaman teknologi (diversity); catu daya terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua kanal berbagi satu regulator 5 V yang sama, keandalan sistem turun kembali dibatasi oleh blok seri regulator tersebut ($R_{\text{sys}} = R_{\text{reg}} \cdot R_{\text{par}}$) [S3, Bab 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Audit seluruh elemen bersama (common elements) di antara dua kanal redundan. 2. Pisahkan rute kabel, konektor, dan catu daya kanal A dan kanal B secara fisik. 3. Pertimbangkan keragaman teknologi sensor bila memungkinkan (misal optik + magnetik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua sensor pengaman yang kabelnya melintasi satu engsel pintu yang sama dapat putus bersamaan saat engsel terjepit. Latihan: sebutkan dua cara praktis menurunkan risiko CCF pada dua kanal sensor (Kunci: memisahkan rute kabel/catu daya fisik dan memakai prinsip kerja/merek sensor yang berbeda).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan faktor beta kuantitatif IEC 61508 secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar arsitektur kanal ganda untuk rantai E-Stop di Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sistem telah kebal dari kegagalan tunggal padahal kedua kanal berbagi satu blok terminal daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keselamatan Fungsional Antarmuka dan Rantai E-Stop</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan dan verifikasi antarmuka keselamatan dasar khususnya rantai Emergency Stop (E-Stop), dengan menjaga batas tegas terhadap analisis SIL formal pada Buku 22.</p>
  <details>
  <summary><h3>A. Perbedaan keselamatan fungsional antarmuka (Buku 56) dan analisis SIL (Buku 22)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pemeriksaan keandalan kabel/relay antarmuka dari perhitungan SIL/PL formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ruang lingkup keselamatan antarmuka dalam Buku 56 dibandingkan kajian standar formal pada Buku 22.</p>
  <h4>Poin bahasan</h4><p>Interface safety chain; dual-channel wiring; feedback monitoring; batas ISO 13849-1 / IEC 62061.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis Performance Level ($\text{PL}_a\text{–}\text{PL}_e$) dan Safety Integrity Level ($\text{SIL 1–3}$) dibahas lengkap di Buku 22, sedangkan bab ini memverifikasi ketahanan antarmuka fisik dan logika hentinya [S4, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh jalur sinyal penghentian darurat dan interlock pintu pengaman. 2. Pastikan arsitektur antarmuka bebas titik kegagalan tunggal pada level skematik. 3. Serahkan perhitungan probabilitas PFHd dan penentuan PL/SIL formal ke dokumen Buku 22.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memverifikasi apakah kontak E-Stop putus benar-benar memutus daya kontaktor motor adalah cakupan Buku 56, sedangkan menghitung $\text{MTTF}_d$ dan $\text{DC}_{\text{avg}}$ untuk klaim $\text{PL}_d$ adalah cakupan Buku 22. Latihan: sebutkan dua standar keselamatan mesin yang dirujuk secara rinci di Buku 22 (Kunci: ISO 13849-1 dan IEC 62061).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian risiko keselamatan mesin formal sesuai ISO 12100.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan awal Buku 56 pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim mesin memenuhi standar keselamatan hukum hanya dari lolos uji tombol E-Stop dasar.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur rantai Emergency Stop (E-Stop): kanal ganda dan pemutusan daya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prinsip dasar tombol E-Stop normally-closed (NC) dan pemutusan energi terkeras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema blok rantai E-Stop kanal ganda berbasis safety relay.</p>
  <h4>Poin bahasan</h4><p>Kontak NC (normally-closed); dual-channel wiring; safety relay; STO (Safe Torque Off).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip fail-safe kabel: jika kabel tombol E-Stop terputus secara tidak sengaja, rangkaian NC terbuka sehingga energi aktuator langsung diputus [S5, Bab 7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan dua kontak NC independen pada setiap tombol E-Stop. 2. Hubungkan kedua kanal ke modul safety relay yang memutus suplai koil kontaktor ganda seri atau input STO drive. 3. Pastikan pengaktifan ulang (reset) memerlukan aksi manual disengaja setelah tombol E-Stop dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tombol E-Stop tidak boleh hanya mengirim sinyal perangkat lunak ke PLC untuk menghentikan motor tanpa memutus jalur daya perangkat keras. Latihan: mengapa kontak NC lebih aman daripada kontak NO (normally-open) untuk E-Stop? (Kunci: kabel putus atau konektor lepas langsung terbaca sebagai kondisi henti darurat sehingga sistem masuk ke keadaan aman).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip arsitektur blok tanpa merinci pengkabelan merek safety relay tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian jarak henti di Bab 7C dan deteksi las kontak di Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menyalurkan arus besar motor langsung melalui kontak kecil tombol E-Stop tanpa kontaktor/relay.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan jarak aman dan waktu henti sistem berbasis kecepatan gerak</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan latensi deteksi dan pengereman dengan jarak aman operator dari bagian bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen jarak gerak selama waktu henti total pada kecepatan kerja maksimum.</p>
  <h4>Poin bahasan</h4><p>Waktu respons total $T = t_1 + t_2$ (deteksi + henti mekanik); kecepatan pendekatan/gerak $v$; margin $C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen jarak gerak selama respons henti: $S_0 = v \cdot T$ (dalam meter bila $v$ dalam $\text{m/s}$ dan $T$ dalam $\text{s}$), sebelum ditambah jarak margin fisik $C$ [S4, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur waktu total sejak tombol E-Stop/light curtain aktif hingga gerak berbahaya benar-benar nol ($T$). 2. Kalikan kecepatan maksimum $v$ dengan $T$ untuk memperoleh jarak luncur $S_0$. 3. Tambahkan margin keselamatan fisik dan tetapkan batas penempatan sensor pengaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan referensi $v = 1{,}6\text{ m/s}$ dan waktu respons total $T = 0{,}25\text{ s}$, komponen jarak gerak adalah $S_0 = 1{,}6 \times 0{,}25 = 0{,}400\text{ m} = 400\text{ mm}$ sebelum ditambah margin $C$. Latihan: hitung $S_0$ bila waktu respons meningkat menjadi $0{,}35\text{ s}$ pada kecepatan sama (Kunci: $1{,}6 \times 0{,}35 = 0{,}560\text{ m} = 560\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Merupakan perhitungan jarak konseptual; rumus koreksi penetrasi penuh mengikuti standar ISO 13855 pada kajian khusus.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada Studi Kasus 2 di Bab 19C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur waktu henti motor tanpa beban lalu memakainya untuk menetapkan jarak aman saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi kegagalan las kontak (welded contact) dan feedback monitoring relay</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan tersembunyi di mana kontaktor tetap menempel meskipun koil sudah mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi kontak bantu terhubung mekanis (mechanically linked contacts) pada umpan balik safety relay.</p>
  <h4>Poin bahasan</h4><p>Welded contact; force-guided / mirror contact; external device monitoring (EDM).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontak bantu NC dihubungkan seri ke input EDM; jika kontaktor utama K1 menempel (welded), kontak bantu tetap terbuka sehingga safety relay menolak reset pada siklus berikutnya [S5, Bab 7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang dua kontaktor seri dengan kontak bantu mekanis (force-guided). 2. Rangkaikan kontak bantu NC kedua kontaktor seri ke terminal feedback (EDM) safety relay. 3. Uji skenario simulasi satu kontaktor macet tertutup untuk memastikan mesin gagal di-reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat siklus uji harian, safety relay mendeteksi umpan balik EDM tidak menutup dalam waktu tunggu 200 ms lalu mengunci sistem dalam keadaan aman. Latihan: apa akibatnya jika kontaktor K1 mengalami las kontak tetapi tidak ada sirkuit EDM? (Kunci: kegagalan menjadi laten/tak terdeteksi sehingga saat K2 ikut gagal, mesin tidak bisa dihentikan oleh E-Stop).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema diagnostik internal semikonduktor OSSD.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan deteksi kesalahan pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kontaktor standar tanpa kontak bantu terhubung mekanis untuk umpan balik keselamatan.</p>
  </details>
  <details>
  <summary><h3>E. Batas wewenang: dokumentasi antarmuka vs sertifikasi keselamatan pihak ketiga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peran insinyur desain dalam menyiapkan bukti teknis dibanding peran lembaga sertifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dokumen bukti internal (skematik, hasil uji E-Stop, DFMEA) dari sertifikat kepatuhan hukum.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi internal; peninjauan independen; Notified Body / lembaga sertifikasi; batas tanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen hasil buku ini berfungsi sebagai bukti teknis awal untuk peninjauan desain, bukan pengganti sertifikasi CE/UL/SNI oleh pihak ketiga berwenang [S4, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan skematik E-Stop, hasil ukur waktu henti, dan laporan uji EDM dalam satu folder arsip. 2. Beri label jelas status dokumen sebagai 'verifikasi internal'. 3. Libatkan auditor keselamatan tersertifikasi sebelum mesin dipasarkan atau dioperasikan di pabrik publik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim R&amp;D menyimpan rekaman osiloskop waktu putus arus motor setelah E-Stop ditekan sebagai lampiran dossier teknis. Latihan: bolehkah tim desain menandatangani sertifikat SIL 3 mandiri hanya berdasarkan lulus DFMEA internal? (Kunci: tidak; klaim SIL formal memerlukan analisis standar lengkap dan asesmen independen).</p>
  <h4>Batas Cakupan</h4><p>Batas legal dan tata kelola keselamatan berlaku di seluruh buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke integritas dokumen bukti uji pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menulis kalimat klaim 'telah tersertifikasi aman' di brosur produk sebelum audit pihak ketiga selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi Pengujian Integrasi dalam V-Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun rencana pengujian integrasi bertahap berbasis risiko dari prioritas DFMEA hingga pemetaan cakupan kebutuhan.</p>
  <details>
  <summary><h3>A. Posisi pengujian integrasi antara MIL/SIL (Buku 50) dan uji lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan pengujian integrasi perangkat keras tepat di antara verifikasi simulasi dan uji pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan tahapan uji dari MIL/SIL, integrasi subsistem, HIL, hingga uji penerimaan lapangan.</p>
  <h4>Poin bahasan</h4><p>MIL/SIL (Buku 50); sub-assembly test; HIL; integration bench; field/SAT test.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian integrasi memverifikasi interaksi nyata listrik, mekanik, termal, dan waktu-nyata yang tidak tertangkap di simulasi perangkat lunak [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan logika kontrol dasar sudah lulus uji MIL/SIL pada Buku 50. 2. Uji antarmuka listrik/mekanik antar-subsistem secara bertahap di bangku uji (bench). 3. Lanjutkan ke pengujian HIL dan uji ketahanan sebelum uji lapangan terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: logika state machine pintu lulus SIL di Buku 50, lalu diuji dengan papan PCB nyata dan simulator beban motor pada rak HIL di Buku 56. Latihan: sebutkan satu risiko bila tim langsung melompat dari simulasi ke uji lapangan mesin penuh (Kunci: kerusakan perangkat keras mahal atau cedera akibat kesalahan polaritas, latensi, dan EMI yang belum tertangkap).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang prosedur pembuatan skrip regresi MIL yang sudah dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju Bab 9 (HIL) dan Bab 11 (ESS).</p>
  <h4>Kesalahan umum</h4><p>Mencari bug logika algoritma dasar di rak uji mesin penuh padahal jauh lebih cepat ditemukan di MIL/SIL.</p>
  </details>
  <details>
  <summary><h3>B. Rencana uji integrasi berbasis risiko dari prioritas AP tertinggi DFMEA</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan anggaran dan waktu uji pada skenario kegagalan berdampak paling tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan daftar kasus uji integrasi wajib langsung dari baris DFMEA berstatus AP High dan Medium.</p>
  <h4>Poin bahasan</h4><p>Risk-based testing; pemetaan AP High &rarr; uji wajib; pengurangan cakupan uji tidak relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas alokasi jam uji: 100% baris AP High wajib memiliki minimal satu kasus uji integrasi terotomasi atau terverifikasi penuh [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring seluruh baris DFMEA lintas-domain berdasarkan status AP High lalu AP Medium. 2. Tulis satu atau lebih kasus uji integrasi untuk memicu Failure Cause dan memverifikasi kontrol deteksi (DC). 3. Catat ID kasus uji kembali ke kolom bukti pada lembar DFMEA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris DFMEA 'encoder putus kabel (AP High)' diturunkan langsung menjadi kasus uji injeksi open-circuit selama 50 ms di rak HIL. Latihan: mengapa baris AP High wajib mendapat prioritas uji lebih dulu daripada AP Low? (Kunci: karena AP High membawa potensi bahaya keselamatan atau dampak kegagalan besar yang paling mendesak diverifikasi).</p>
  <h4>Batas Cakupan</h4><p>Pengujian fungsional dasar tetap diperlukan sebagai pelengkap uji berbasis risiko.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 5C dengan skenario Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membagi waktu uji secara merata ke seluruh fitur tanpa mempedulikan tingkat keparahan risikonya.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria masuk dan keluar (entry/exit criteria) setiap tingkat integrasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat tegas kapan sebuah prototipe boleh naik ke tahap pengujian berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan entry criteria dan exit criteria terukur untuk pengujian bangku dan HIL.</p>
  <h4>Poin bahasan</h4><p>Entry criteria; exit criteria; defect severity gate; kesiapan konfigurasi uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Exit criteria lulus tahap integrasi: 100% skenario prioritas AP High lulus, 0 cacat Kritis terbuka, dan seluruh dokumen konfigurasi terbekukan [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kelengkapan entry criteria (firmware ter-build, skematik bebas error ERC, alat ukur terkalibrasi). 2. Jalankan suite pengujian integrasi sesuai urutan prioritas. 3. Sahkan exit criteria bersama ketua uji dan desainer sebelum pindah ke tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji ESS tidak boleh dimulai (entry gate gagal) jika masih ada kegagalan catu daya dasar pada suhu ruang. Latihan: sebutkan satu dampak jika tidak ada exit criteria tegas sebelum uji lapangan (Kunci: cacat kritis yang belum tuntas terbawa ke lokasi pelanggan sehingga memicu downtime dan biaya perbaikan besar).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada gerbang mutu pengujian internal.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke klasifikasi anomali pada Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan pengujian ke tahap lebih mahal sambil menjanjikan 'bug kritis diperbaiki paralel nanti'.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan lingkungan uji, konfigurasi perangkat keras, dan versi firmware</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap hasil pengujian dapat diulang dengan kombinasi perangkat keras dan kode yang pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat ID revisi PCB, versi firmware, versi skrip uji, dan nomor seri alat ukur pada setiap sesi.</p>
  <h4>Poin bahasan</h4><p>Configuration management; Hardware Revision (HW Rev); Firmware hash/tag; calibration due date.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu hasil uji hanya sah bila pasangan $\{\text{HW Rev}, \text{FW Tag}, \text{Test Script vX}, \text{Cal Date}\}$ tercatat lengkap tanpa status kadaluarsa [S2, Klausul 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri label nomor seri dan revisi fisik pada setiap papan PCB dan aktuator uji. 2. Gunakan git tag atau commit hash untuk mengidentifikasi firmware yang di-flash. 3. Verifikasi stiker tanggal kalibrasi aktif seluruh alat ukur sebelum merekam data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan uji mencatat `PCB v2.3`, `FW v1.4.0 (commit a1b2c3)`, `DMM S/N 8842 (kalibrasi berlaku hingga 2027-06)`. Latihan: mengapa mencatat nama versi 'firmware terbaru' dilarang dalam laporan uji? (Kunci: karena bersifat ambigu dan tidak dapat ditelusuri ulang ketika commit baru masuk ke repositori).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas administrasi sistem ERP/PLM skala korporasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi integritas data pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji ulang setelah mengganti resistor pull-up secara manual tanpa menaikkan kode revisi papan.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan matriks cakupan uji terhadap daftar kebutuhan sistem</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persentase kebutuhan sistem yang sudah memiliki bukti verifikasi integrasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio cakupan pengujian kebutuhan (test coverage) dan mengidentifikasi kebutuhan yatim.</p>
  <h4>Poin bahasan</h4><p>Requirement coverage ratio; untested requirements; passed vs executed vs planned.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio cakupan uji: $\text{Coverage} = \frac{N_{\text{terverifikasi}}}{N_{\text{total}}} \times 100\%$ [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan setiap ID kebutuhan ke minimal satu ID kasus uji integrasi. 2. Tandai status tiap kasus uji (Belum Dijalankan, Lulus, Gagal, Terblokir). 3. Hitung persentase cakupan dan prioritaskan kebutuhan yang belum memiliki kasus uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $50$ kebutuhan integrasi sistem, sebanyak $46$ telah terhubung ke kasus uji dan lulus sehingga cakupan mencapai $46/50 \times 100\% = 92{,}0\%$. Latihan: berapa kebutuhan tersisa jika cakupan ditargetkan 100% dari 50 kebutuhan tersebut? (Kunci: 4 kebutuhan belum terverifikasi).</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan bidirectional RTM dibahas menyeluruh di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke laporan kematangan keandalan Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan persentase 'skrip uji ditulis' dengan persentase 'kebutuhan sudah lulus diuji'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Hardware-in-the-Loop (HIL) untuk Mekatronika</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan arsitektur, perangkat keras, dan anggaran waktu-nyata pengujian Hardware-in-the-Loop (HIL) tanpa terikat pada satu vendor simulator.</p>
  <details>
  <summary><h3>A. Konsep dasar HIL: menghubungkan ECU/PLC nyata ke simulator plant waktu nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja HIL di mana kontroler asli percaya sedang mengendalikan mesin sungguhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan aliran sinyal antara kontroler nyata, antarmuka I/O, dan model plant real-time.</p>
  <h4>Poin bahasan</h4><p>System Under Test (SUT/ECU/PLC); real-time plant simulator; I/O interface; closed-loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam HIL, kontroler menerima sinyal listrik tiruan dari sensor virtual dan mengirimkan perintah aktuator yang dibaca balik oleh model plant tiap periode $T_s$ [S4, Bag. 4; S6, Bab 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tempatkan ECU atau PLC produksi sebagai perangkat uji nyata (SUT). 2. Muat model dinamika plant (disusun di Buku 50) ke komputer target real-time. 3. Hubungkan keluaran PWM/relay/analog SUT ke input simulator dan umpan balik sensor virtual ke input SUT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontroler pintu otomatis nyata dipasang di rak HIL dan menggerakkan pintu virtual sehingga insinyur bisa menguji ratusan siklus macet tanpa merusak motor asli. Latihan: sebutkan satu keuntungan utama HIL dibanding uji langsung di mesin fisik penuh (Kunci: kondisi kegagalan berbahaya dan ekstrem dapat diuji berulang secara aman dan otomatis).</p>
  <h4>Batas Cakupan</h4><p>Bersifat konseptual dan netral vendor (tidak mengikat ke merek simulator tertentu).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan alur verifikasi dari Buku 50 menuju uji injeksi kesalahan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan model plant di sistem operasi desktop biasa yang tidak menjamin ketepatan waktu milidetik.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan arsitektur MIL, SIL, PIL, dan HIL dalam verifikasi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi dan nilai tambah masing-masing tahap X-in-the-Loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan objek nyata vs simulasi pada MIL, SIL, PIL, dan HIL.</p>
  <h4>Poin bahasan</h4><p>MIL (model+model); SIL (kode PC+model); PIL (kode target+model non-RT); HIL (ECU nyata+plant RT).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan verifikasi standar: $\text{MIL} \rightarrow \text{SIL} \rightarrow \text{PIL} \rightarrow \text{HIL}$ dengan tingkat realisme perangkat keras yang meningkat pada tiap tahap [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan MIL/SIL (Buku 50) untuk memverifikasi kebenaran algoritma dan kode logika. 2. Gunakan PIL untuk memastikan kode berjalan tepat di prosesor target. 3. Gunakan HIL untuk memverifikasi interaksi listrik I/O, latensi nyata, dan perilaku kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bug pembagian nol tercepat ditemukan di MIL/SIL, sedangkan noise tegangan pada pin ADC atau bounce relay baru terdeteksi pada HIL. Latihan: tahap mana yang menggunakan ECU fisik lengkap dengan konektor dan catu daya aslinya? (Kunci: HIL / Hardware-in-the-Loop).</p>
  <h4>Batas Cakupan</h4><p>Fokus utama Buku 56 adalah tahap HIL.</p>
  <h4>Keterkaitan</h4><p>Menjaga pemisahan bersih dari Buku 50.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan semua verifikasi dengan HIL saja sehingga biaya dan waktu antrean rak melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan perangkat keras real-time simulator dan antarmuka I/O analog/digital</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kebutuhan teknis modul I/O simulator agar cocok dengan spesifikasi kontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan kanal I/O, resolusi ADC/DAC, dan laju PWM pada spesifikasi rak HIL.</p>
  <h4>Poin bahasan</h4><p>Real-time OS target; ADC/DAC resolution; PWM capture; encoder quadrature; bus CAN/Modbus.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi tegangan simulator harus lebih baik dari sensitivitas kontroler agar tidak memicu kesalahan kuantisasi palsu [S5, Bab 3; S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Inventarisasi seluruh pin I/O pada ECU/PLC (jumlah kanal AI, AO, DI, DO, PWM, komunikasi). 2. Tentukan rentang tegangan, arus, dan frekuensi maksimum masing-masing sinyal. 3. Pilih modul I/O real-time dengan resolusi dan kecepatan pencuplikan yang memenuhi margin minimal 2x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika ECU membaca sensor posisi 0–5 V dengan ADC 10-bit (4,88 mV/LSB), modul DAC simulator minimal memakai 12-bit (1,22 mV/LSB) agar mulus. Latihan: sebutkan jenis sinyal khusus yang perlu disimulasikan untuk menguji pembacaan posisi motor servo (Kunci: sinyal quadrature encoder A/B/Z atau Resolver).</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan rekomendasi merek komersial spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar anggaran latensi di Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan simulasi sinyal komunikasi digital (CAN/UART) sehingga ECU terus masuk ke mode error timeout.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran latensi loop tertutup dan syarat determinisme waktu nyata HIL</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh rantai baca-hitung-tulis simulator selesai sebelum batas siklus berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa margin waktu (headroom) dari anggaran latensi satu langkah simulasi HIL.</p>
  <h4>Poin bahasan</h4><p>Real-time deadline; determinism; I/O read + model step + I/O write; overrun; jitter.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat determinisme keras: $t_{\text{read}} + t_{\text{calc}} + t_{\text{write}} \le T_s$; margin bebas dihitung sebagai $\frac{T_s - t_{\text{total}}}{T_s} \times 100\%$ [S6, Bab 11].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan periode langkah $T_s$ berdasarkan dinamika tercepat plant dan sinyal kontroler. 2. Ukur waktu eksekusi kasus terburuk (WCET) untuk baca I/O, komputasi model, dan tulis I/O. 3. Pastikan tersedia margin keamanan minimal 20–30% untuk mencegah overrun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $T_s = 1.000\,\mu\text{s}$ ($1\text{ ms}$) dan waktu eksekusi total $650\,\mu\text{s}$, sisa margin waktu adalah $(1.000 - 650)/1.000 \times 100\% = 35{,}0\%$. Latihan: hitung margin jika waktu eksekusi naik ke $850\,\mu\text{s}$ pada $T_s = 1.000\,\mu\text{s}$ (Kunci: $15{,}0\%$, sudah mendekati batas rawan overrun).</p>
  <h4>Batas Cakupan</h4><p>Optimasi kode C tingkat rendah berada di rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Mendasari stabilitas injeksi kesalahan real-time Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melihat waktu eksekusi rata-rata saja dan mengabaikan lonjakan kasus terburuk (jitter/overrun).</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi sinyal beban dan pengkondisian impedansi pada rak HIL</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan karakteristik listrik simulator agar sama dengan beban sensor dan aktuator asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perlunya signal conditioning dan dummy load pada antarmuka aktuator HIL.</p>
  <h4>Poin bahasan</h4><p>Signal conditioning; pull-up/pull-down; impedance matching; resistive/inductive dummy load.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran driver motor atau katup sering dilengkapi deteksi arus beban terbuka sehingga membutuhkan beban tiruan ($R_{\text{load}}$) yang sesuai rating arus nominal [S5, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa spesifikasi beban nominal dan deteksi open-load pada setiap output kontroler. 2. Pasang pengkondisi sinyal atau dummy load berdaya cukup dengan pembuangan panas aman. 3. Lakukan verifikasi titik nol dan rentang penuh seluruh kanal sebelum menjalankan uji otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: output driver solenoid 24 V/1 A dihubungkan ke resistor dummy load 24 ohm berpendingin agar diagnostik arus normal tidak memicu error palsu. Latihan: mengapa sinyal analog DAC simulator perlu diuji dengan multimeter referensi sebelum pengujian? (Kunci: untuk memastikan offset dan gain kabel harness tidak menggeser akurasi pembacaan ECU).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada keutuhan sinyal listrik rak uji.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan kesalahan listrik pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran arus tinggi ECU langsung ke pin input tegangan tinggi simulator tanpa proteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Injeksi Kesalahan (Fault Injection) pada Pengujian HIL</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan metode pengujian respons kegagalan sistem secara terkendali melalui injeksi kesalahan listrik, sensor, dan otomatisasi regresi pada platform HIL.</p>
  <details>
  <summary><h3>A. Klasifikasi injeksi kesalahan listrik: open-circuit, short-to-ground, short-to-battery</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan perangkat keras dan perangkat lunak terhadap tiga gangguan kabel paling umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skenario injeksi gangguan hubung terbuka dan hubung singkat pada rak HIL.</p>
  <h4>Poin bahasan</h4><p>Open-circuit; short-to-ground (GND); short-to-battery/supply (VCC); pin-to-pin short.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kesalahan kabel dasar wajib diuji pada tiap kanal sensor/aktuator kritis: putus kabel, hubung singkat ke GND, dan hubung singkat ke tegangan suplai [S5, Bab 7; S8, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kanal kritis dari DFMEA antarmuka Bab 4. 2. Terapkan open-circuit, short-to-GND, dan short-to-VCC satu per satu melalui modul proteksi FIU. 3. Catat apakah ECU mendeteksi gangguan, masuk ke keadaan aman, dan tidak mengalami kerusakan permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyuntikkan short-to-GND pada sinyal sensor tekanan 4–20 mA harus memicu diagnostik arus rendah tanpa membakar regulator 24 V. Latihan: sebutkan dampak yang paling sering terlewat saat menguji short-to-VCC pada pin input 5 V (Kunci: tegangan berlebih merusak pin ADC mikrokontroler bila resistor pembatas/clamping tidak memadai).</p>
  <h4>Batas Cakupan</h4><p>Pengujian hanya dilakukan pada rak dengan pembatas arus aman, bukan langsung pada baterai kapasitas penuh.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan komponen FIU yang dijelaskan di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji putus kabel secara manual sambil lupa menguji hubung singkat antar-kabel bersebelahan.</p>
  </details>
  <details>
  <summary><h3>B. Injeksi kesalahan sinyal sensor: drift, stuck-at, noise burst, dan spike</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketangguhan logika kontrol terhadap sinyal sensor rusak yang masih berada di dalam rentang listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan kesalahan sinyal logis pada model sensor virtual di HIL.</p>
  <h4>Poin bahasan</h4><p>Drift lambat; stuck-at (beku); noise burst; transient spike; intermittent drop.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal rusak dapat dimodelkan sebagai $y_{\text{fault}}(t) = y_{\text{true}}(t) + d(t) + n_{\text{burst}}(t)$ dengan nilai tetap dalam rentang valid sehingga range check biasa gagal menangkapnya [S8, Bab 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sisipkan blok modifikasi sinyal di antara model plant dan DAC simulator. 2. Uji pola stuck-at (nilai membeku) selama aktuator sedang bergerak aktif. 3. Uji drift lambat dan spike sesaat untuk memverifikasi efektivitas filter serta debounce.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor posisi membeku di 50% selama perintah gerak naik ke 100%; plausibility check berbasis arus/waktu harus mendeteksi kegagalan dalam 0,5 s. Latihan: mengapa kesalahan stuck-at di nilai tengah lebih berbahaya daripada open-circuit 0 V? (Kunci: karena nilainya masih berada di dalam rentang listrik normal sehingga range check sederhana tidak memicu alarm).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi fisik drift sensor dibahas pada Buku 48.</p>
  <h4>Keterkaitan</h4><p>Langsung memverifikasi efektivitas diagnostik Bab 6B–6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap range check saja sudah cukup untuk menangkap seluruh jenis kerusakan sensor.</p>
  </details>
  <details>
  <summary><h3>C. Fault Insertion Unit (FIU) dan otomatisasi skenario kegagalan berulang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sakelar relay terprogram untuk mengganti gangguan secara cepat dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang urutan injeksi kesalahan otomatis menggunakan FIU.</p>
  <h4>Poin bahasan</h4><p>Fault Insertion Unit (FIU); matriks relay terprogram; waktu tahan gangguan (fault duration); pemulihan otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>FIU menyisipkan gangguan secara deterministik pada jendela waktu spesifik $[t_{\text{start}}, t_{\text{end}}]$ dan selalu mencatat stempel waktunya [S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang modul FIU di antara harness ECU dan simulator HIL. 2. Skrip urutan pengujian otomatis (normal &rarr; injeksi gangguan &rarr; tunggu reaksi &rarr; lepas gangguan &rarr; cek pemulihan). 3. Simpan log hasil secara otomatis untuk tiap siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skrip otomatis memutus kabel sensor suhu selama 100 ms tepat saat motor berada pada torsi puncak, lalu memeriksa apakah mode proteksi aktif. Latihan: sebutkan satu keunggulan FIU otomatis dibanding mencabut kabel dengan tangan (Kunci: pewaktuan presisi milidetik, dapat diulang konsisten, dan aman dari percikan listrik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kerja tanpa terikat vendor modul FIU tertentu.</p>
  <h4>Keterkaitan</h4><p>Mendukung regresi firmware otomatis di Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan saluran gangguan FIU masih aktif setelah tes gagal sehingga tes berikutnya ikut terkontaminasi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi respons fail-safe, kode diagnostik (DTC), dan waktu pemulihan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sistem tidak hanya mendeteksi error tetapi juga merespons dengan aman dan mencatat kode benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi transisi state aman, waktu deteksi, pencatatan DTC, dan prosedur reset.</p>
  <h4>Poin bahasan</h4><p>Fault detection time (FDT); Fault reaction time (FRT); Diagnostic Trouble Code (DTC); latching vs auto-clear.</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu reaksi aman $t_{\text{safe}} = \text{FDT} + \text{FRT}$ wajib lebih kecil daripada batas waktu terjadinya bahaya (Fault Tolerant Time Interval / FTTI) [S8, Bab 14].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur waktu dari awal injeksi gangguan hingga DTC aktif (FDT). 2. Ukur waktu hingga aktuator benar-benar masuk keadaan aman (FRT). 3. Pastikan gangguan kritis terkunci (latching) dan hanya pulih melalui prosedur reset resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji putus kabel encoder, FDT terukur 20 ms dan rem mekanis menutup dalam FRT 80 ms sehingga total 100 ms memenuhi batas FTTI 150 ms. Latihan: kapan kode DTC sebaiknya menggunakan perilaku latching alih-alih auto-clear? (Kunci: pada kegagalan kritis keselamatan agar kerusakan intermiten tidak tersembunyi sebelum diperiksa teknisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format protokol diagnostik UDS/OBD-II secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian HIL dengan bukti pemenuhan DFMEA Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek lampu peringatan menyala tanpa memverifikasi bahwa daya aktuator benar-benar terputus.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian regresi otomatis pada platform HIL untuk pembaruan firmware</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan ulang seluruh skenario injeksi kesalahan setiap kali ada pembaruan kode produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun suite regresi HIL yang efisien untuk menjaga keandalan lintas revisi.</p>
  <h4>Poin bahasan</h4><p>Nightly HIL regression; smoke test vs full fault suite; laporan pass/fail otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap rilis firmware baru wajib melewati 100% suite regresi HIL untuk memastikan perbaikan satu bug tidak merusak mekanisme keselamatan yang lain [S4, Bag. 4; S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan skenario uji cepat (smoke test 10 menit) dan full fault suite (malam hari). 2. Jadwalkan eksekusi otomatis setelah build firmware lulus uji kompilasi/SIL. 3. Bandingkan ringkasan lulus/gagal terhadap baseline rilis sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaruan filter kecepatan tidak sengaja memperlambat FDT putus kabel dari 20 ms menjadi 180 ms; regresi HIL malam hari langsung memblokir rilis. Latihan: sebutkan keuntungan menjalankan full fault suite HIL pada malam hari (Kunci: memaksimalkan pemakaian perangkat keras rak HIL yang mahal tanpa menghambat kerja insinyur di siang hari).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengujian perangkat keras HIL; regresi kode murni dibahas di Buku 50.</p>
  <h4>Keterkaitan</h4><p>Tersambung langsung dengan kontrol revisi dan bukti uji Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji ulang fitur baru di HIL dan berasumsi fitur pengaman lama tidak terdampak.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa keamanan rak uji sebelum eksekusi injeksi kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan perangkat keras simulator dan cedera operator selama skenario hubung singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh proteksi arus, isolasi tegangan, dan tombol E-Stop rak uji berfungsi aktif.</p>
  <h4>Poin bahasan</h4><p>Current-limited power supply; sekering cepat; isolasi interlock penutup rak; E-Stop bangku uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Catu daya bangku uji injeksi kesalahan wajib dilengkapi pembatas arus ($I_{\text{limit}}$) yang disetel sedikit di atas arus operasi nominal [S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Verifikasi fungsi tombol E-Stop lokal pada rak HIL sebelum memberi daya ke ECU. 2. Atur batas arus suplai dan pastikan semua kabel uji short-circuit memiliki rating arus cukup. 3. Pastikan tidak ada beban induktif besar tanpa proteksi flyback saat relay FIU membuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum menguji short-to-GND pada sensor 5 V, catu daya dibatasi pada $I_{\text{limit}} = 0{,}5\text{ A}$ sehingga tidak ada jalur PCB yang terbakar. Latihan: sebutkan satu risiko bila pengujian hubung singkat dilakukan menggunakan baterai daya penuh tanpa sekering (Kunci: arus singkat sangat besar dapat merusak harness, papan PCB, atau menimbulkan percikan bahaya kebakaran).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur K3 listrik tegangan tinggi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pengujian injeksi kesalahan HIL sebelum masuk ke ESS Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas arus suplai saat menguji kesalahan kabel pada prototipe baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Uji Tegangan Lingkungan dan Environmental Stress Screening (ESS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penyaringan cacat manufaktur awal melalui siklus termal dan getaran acak beserta model percepatan Arrhenius.</p>
  <details>
  <summary><h3>A. Tujuan ESS: menyingkirkan cacat awal (infant mortality) sebelum pengiriman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan posisi ESS sebagai penyaring cacat produksi tanpa merusak unit yang sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan ESS dari uji kualifikasi desain dan uji umur dipercepat.</p>
  <h4>Poin bahasan</h4><p>Infant mortality; latent defects; solder dingin; konektor longgar; non-destructive screening.</p>
  <h4>Definisi &amp; notasi</h4><p>ESS menerapkan beban lingkungan terkontrol pada 100% unit produksi (atau sampel lot) untuk mengubah cacat laten menjadi kegagalan terdeteksi di pabrik [S3, Bab 12; S7, Bag. 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi jenis cacat manufaktur dominan (sambungan solder retak, baut kendor, komponen marginal). 2. Pilih jenis tegangan penyaring yang paling sensitif terhadap cacat tersebut. 3. Pastikan level tegangan masih di bawah batas ketahanan komponen sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit kontroler motor yang memiliki retak solder mikro lolos uji fungsional dingin tetapi langsung gagal saat menjalani siklus termal ESS sebelum dikirim ke pelanggan. Latihan: mengapa ESS tidak boleh dijalankan melampaui batas spesifikasi desain jangka panjang? (Kunci: agar tidak menguras umur pakai sisa komponen sehat dan menimbulkan cacat baru di lapangan).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip penyaringan produksi dan pemodelan dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kurva bak mandi Bab 2A dengan pengantar HALT/HASS Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira ESS mampu memperbaiki kesalahan desain arsitektur sistem.</p>
  </details>
  <details>
  <summary><h3>B. Profil uji siklus termal (thermal cycling) dan getaran acak (random vibration)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun parameter utama dua metode penyaringan lingkungan paling efektif di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang suhu, laju perubahan suhu, jumlah siklus, dan spektrum getaran acak ESS.</p>
  <h4>Poin bahasan</h4><p>Thermal cycling ($\Delta T$, ramp rate $^{\circ}\text{C/min}$, dwell time); Random vibration ($\text{G}_{\text{rms}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas siklus termal bergantung pada besar rentang $\Delta T = T_{\max} - T_{\min}$, laju perubahan suhu ($5\text{–}15\,^\circ\text{C/menit}$), dan jumlah siklus $N$ [S7, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan suhu batas atas dan bawah berdasarkan rating komponen terlemah di dalam rakitan. 2. Tetapkan laju ramp dan waktu dwell agar suhu internal komponen mencapai kestabilan. 3. Tambahkan getaran acak multi-sumbu (dalam batas mekanis) untuk memicu sambungan kendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil ESS elektronik mekatronika memakai 10 siklus dari $-20\,^\circ\text{C}$ ke $+70\,^\circ\text{C}$ ($\Delta T = 90\,^\circ\text{C}$) dengan pemantauan daya menyala (powered screening). Latihan: sebutkan perbedaan efek deteksi siklus termal dibanding getaran acak (Kunci: siklus termal memicu cacat solder dan ekspansi material, sedangkan getaran acak memicu retak mekanis dan konektor kendor).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ruang uji chamber atau shaker secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan desain profil Studi Kasus 2 Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji burn-in statis suhu tetap saja dengan mengira sama efektifnya seperti siklus termal cepat.</p>
  </details>
  <details>
  <summary><h3>C. Model percepatan Arrhenius untuk estimasi faktor akselerasi suhu (AF)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat mekanisme kegagalan termal-kimia dipercepat oleh kenaikan suhu uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor akselerasi suhu (AF) menggunakan persamaan Arrhenius dengan energi aktivasi $E_a$.</p>
  <h4>Poin bahasan</h4><p>Acceleration Factor (AF); energi aktivasi $E_a$ (eV); konstanta Boltzmann $k_B = 8{,}617 \times 10^{-5}\text{ eV/K}$; suhu Kelvin.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Arrhenius: $\text{AF} = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{stress}}}\right)\right]$ dengan suhu wajib dalam Kelvin ($T(\text{K}) = T(^\circ\text{C}) + 273{,}15$) [S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Konversi suhu operasi normal ($T_{\text{use}}$) dan suhu uji ($T_{\text{stress}}$) ke Kelvin. 2. Pilih nilai energi aktivasi $E_a$ sesuai mekanisme gagal dominan (lazim $0{,}7\text{ eV}$ untuk elektronik umum). 3. Hitung eksponen untuk mendapatkan AF dan estimasi ekuivalen waktu uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $E_a = 0{,}7\text{ eV}$, $T_{\text{use}} = 25\,^\circ\text{C}$ ($298{,}15\text{ K}$), dan $T_{\text{stress}} = 85\,^\circ\text{C}$ ($358{,}15\text{ K}$), diperoleh $\text{AF} = 96{,}0\times$. Latihan: mengapa salah memasukkan suhu dalam Celsius langsung merusak hasil AF? (Kunci: karena persamaan Arrhenius berbasis termodinamika absolut sehingga wajib memakai Kelvin).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk mekanisme degradasi yang diaktifkan suhu; tidak berlaku untuk getaran mekanis.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perancangan profil mesin pengemas di Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Memakai $E_a = 0{,}7\text{ eV}$ secara membabi buta untuk mekanisme korosi atau fatik solder tanpa verifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Efektivitas penyaringan (Precipitation Efficiency dan Screening Efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik proses ESS memicu cacat tersembunyi dan menangkapnya saat pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah cacat laten yang lolos ke pelanggan (defect escapees) dari nilai PE dan SE.</p>
  <h4>Poin bahasan</h4><p>Incoming defects ($D_{\text{in}}$); Precipitation Efficiency (PE); Screening Efficiency (SE); escapees ($D_{\text{out}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Cacat yang lolos ke lapangan dihitung sebagai $D_{\text{out}} = D_{\text{in}} \cdot (1 - \text{PE} \cdot \text{SE})$ dengan $0 \le \text{PE}, \text{SE} \le 1$ [S7, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perkirakan kepadatan cacat awal masuk ($D_{\text{in}}$) dari data historis produksi. 2. Tentukan PE (kemampuan tegangan mengubah cacat laten menjadi rusak) dan SE (kemampuan alat uji mendeteksi kerusakan). 3. Evaluasi $D_{\text{out}}$; bila terlalu tinggi, tingkatkan pemantauan aktif selama screening.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila terdapat $D_{\text{in}} = 100$ cacat awal, $\text{PE} = 0{,}80$, dan $\text{SE} = 0{,}90$, maka cacat yang lolos adalah $100 \times (1 - 0{,}72) = 28$ cacat. Latihan: hitung $D_{\text{out}}$ jika $\text{SE}$ ditingkatkan menjadi $0{,}95$ dengan pemantauan aktif (Kunci: $100 \times (1 - 0{,}76) = 24$ cacat).</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai panduan optimasi biaya vs kualitas ESS.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan mengapa uji fungsional aktif saat ESS lebih unggul dari uji pasif.</p>
  <h4>Kesalahan umum</h4><p>Memasang chamber mahal tetapi hanya menguji fungsi sekali di akhir sehingga cacat intermiten lolos (SE rendah).</p>
  </details>
  <details>
  <summary><h3>E. Risiko over-stressing yang menguras umur pakai sisa komponen sehat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan antara memunculkan cacat awal dan tidak merusak unit baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda kerusakan kelelahan kumulatif akibat profil ESS yang terlalu agresif.</p>
  <h4>Poin bahasan</h4><p>Cumulative fatigue damage; life consumption; over-stressing; margin screening.</p>
  <h4>Definisi &amp; notasi</h4><p>Target praktis ESS yang aman: menghabiskan kurang dari 5–10% umur pakai kelelahan desain komponen sehat [S3, Bab 12; S7, Bag. 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan level tegangan ESS terhadap batas destruksi/operasi dari dokumentasi komponen. 2. Lakukan uji verifikasi sampel unit yang sudah melewati ESS untuk mengecek sisa umur pakainya. 3. Hentikan atau turunkan profil bila ditemukan mode gagal baru yang tidak pernah muncul di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggetarkan papan PCB pada level $12\,\text{G}_{\text{rms}}$ selama 4 jam untuk unit kelas ruang kontrol justru mematahkan kaki kapasitor sehat. Latihan: sebutkan tanda bahwa profil ESS sudah mengalami over-stressing (Kunci: munculnya kegagalan berulang pada komponen sehat dengan pola kelelahan seragam di seluruh unit).</p>
  <h4>Batas Cakupan</h4><p>Penentuan batas operasi dan destruksi aktual dibahas di Bab 12B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ESS produksi dengan kajian HALT/HASS.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan durasi atau suhu ESS terus-menerus dengan asumsi semakin ekstrem pasti semakin baik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar HALT, HASS, dan Pemetaan Batas Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menemukan batas desain fisik menggunakan uji bertahap HALT dan menurunkannya ke profil penyaringan aman HASS.</p>
  <details>
  <summary><h3>A. Perbedaan pengujian kualifikasi, ESS produksi, HALT, dan HASS</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan istilah antar-empat jenis pengujian keandalan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan, jumlah sampel, sifat destruktif, dan tahap penerapan keempat metode uji.</p>
  <h4>Poin bahasan</h4><p>Qualification test (pass/fail); ESS (produksi); HALT (pengembangan/destruktif); HASS (produksi dipercepat).</p>
  <h4>Definisi &amp; notasi</h4><p>HALT dirancang untuk menemukan kelemahan desain pada tahap pengembangan (jumlah sampel sedikit, boleh rusak), sedangkan HASS digunakan pada produksi dengan margin aman dari batas HALT [S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan uji kualifikasi untuk membuktikan kepatuhan spesifikasi standar pelanggan. 2. Gunakan HALT saat prototipe awal untuk memperlebar margin desain. 3. Turunkan HASS dari hasil HALT untuk menggantikan ESS yang terlalu lambat pada lini produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji kualifikasi unit cukup bertahan di $+60\,^\circ\text{C}$, sedangkan pada HALT suhu dinaikkan bertahap hingga unit gagal (misal $+105\,^\circ\text{C}$) agar margin desain diketahui. Latihan: metode mana yang bertujuan memetakan batas operasi hingga menemukan titik lemah desain? (Kunci: HALT / Highly Accelerated Life Test).</p>
  <h4>Batas Cakupan</h4><p>Bersifat pengantar strategis tanpa masuk ke manual operasi chamber HALT.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konsep ESS pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai profil suhu destruktif HALT secara langsung untuk menyaring seluruh unit produksi.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan batas operasi (OL) dan batas destruksi (DL) dengan uji bertahap</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik mulai terjadinya kesalahan sementara dan titik kerusakan permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan grafik step-stress untuk menandai Lower/Upper Operating Limit dan Destruct Limit.</p>
  <h4>Poin bahasan</h4><p>Step-stress; Lower/Upper Operating Limit (LOL/UOL); Lower/Upper Destruct Limit (LDL/UDL).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan batas fisik yang sehat: batas operasi berada di luar rentang spesifikasi dan batas destruksi berada lebih jauh di luar batas operasi dengan margin lebar di tiap sisi [S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Mulai pengujian dari kondisi nominal lalu naikkan suhu atau getaran secara bertahap (step). 2. Catat titik ketika fungsi mulai menyimpang tetapi pulih saat tegangan turun sebagai Operating Limit (OL). 3. Catat titik kerusakan permanen yang tidak pulih sebagai Destruct Limit (DL).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah driver motor normal hingga $+90\,^\circ\text{C}$, mulai reset otomatis di $+95\,^\circ\text{C}$ (UOL), dan MOSFET terbakar di $+125\,^\circ\text{C}$ (UDL). Latihan: sebutkan arti margin desain antara spesifikasi maksimum $+70\,^\circ\text{C}$ dan UOL $+95\,^\circ\text{C}$ (Kunci: tersedia margin operasi $25\,^\circ\text{C}$ terhadap variasi suhu atau penuaan).</p>
  <h4>Batas Cakupan</h4><p>Nilai batas selalu unik untuk setiap model produk fisik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan profil HASS pada Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan uji HALT tepat saat spesifikasi lulus sehingga UOL dan UDL tidak pernah diketahui.</p>
  </details>
  <details>
  <summary><h3>C. Analisis akar masalah kegagalan awal dari spesimen hasil uji tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah setiap kerusakan saat HALT menjadi perbaikan desain yang permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur investigasi kegagalan spesimen sebelum melanjutkan kenaikan tegangan uji.</p>
  <h4>Poin bahasan</h4><p>Root Cause Failure Analysis (RCFA); inspeksi visual/mikroskop; perbaikan desain; re-test step-stress.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap titik lemah yang diperbaiki pada HALT harus menggeser batas OL/DL menjauh dari spesifikasi kerja dan didokumentasikan kembali di DFMEA [S1, Bab 2.6; S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hentikan langkah tegangan dan amankan bukti fisik/log tepat saat kegagalan terjadi. 2. Identifikasi apakah penyebabnya adalah kelemahan komponen, sambungan solder, atau desain mekanik. 3. Terapkan koreksi desain lalu ulangi uji untuk membuktikan peningkatan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: papan PCB retak di sekitar baut dudukan pada getaran $20\,\text{G}_{\text{rms}}$; menambah rusuk pengaku dan washer karet menaikkan batas menjadi $35\,\text{G}_{\text{rms}}$. Latihan: mengapa setiap temuan HALT wajib ditindaklanjuti sebelum produksi massal? (Kunci: karena titik lemah desain yang sama akan menjadi penyebab kegagalan utama di lapangan).</p>
  <h4>Batas Cakupan</h4><p>Teknik laboratorium analisis material mendalam berada di rumpun Ilmu Material.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke siklus rekonsiliasi DFMEA Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Mengganti komponen rusak selama HALT dengan suku cadang baru lalu langsung melanjutkan uji tanpa memperbaiki desain.</p>
  </details>
  <details>
  <summary><h3>D. Penetapan profil HASS yang aman di dalam margin batas operasi hasil HALT</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tegangan produksi cepat dari hasil pemetaan HALT dengan menyisakan margin aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan level tegangan HASS dan melakukan Proof-of-Screen (PoS) untuk mencegah over-stressing.</p>
  <h4>Poin bahasan</h4><p>HASS profile; margin dari OL/DL; Proof-of-Screen (PoS); Precipitation vs Detection screen.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis awal HASS: batas suhu sekitar $80\%$ dari jarak antara spesifikasi dan OL; getaran sekitar $50\%$ dari OL (wajib divalidasi lewat PoS) [S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil nilai LOL/UOL dan batas getaran dari laporan HALT final. 2. Tetapkan level screening HASS di dalam batas operasi dengan margin aman. 3. Jalankan Proof-of-Screen (ulangi profil HASS 20–50 kali pada unit sehat) untuk membuktikan tidak ada degradasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika spesifikasi atas $+60\,^\circ\text{C}$ dan UOL $+110\,^\circ\text{C}$ (jarak $50\,^\circ\text{C}$), maka titik awal HASS sekitar $60 + 0{,}8 \times 50 = +100\,^\circ\text{C}$. Latihan: sebutkan tujuan utama pelaksanaan Proof-of-Screen sebelum HASS diterapkan ke produksi (Kunci: membuktikan secara empiris bahwa profil HASS tidak menghabiskan umur pakai komponen sehat).</p>
  <h4>Batas Cakupan</h4><p>Hanya relevan untuk fasilitas produksi yang memiliki data HALT valid.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan ESS pada Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan profil HASS tanpa melalui validasi Proof-of-Screen sehingga unit sehat rusak sebelum dikirim.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan HALT/HASS untuk memprediksi MTBF kuantitatif lapangan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah umum mengenai konversi langsung hasil uji HALT ke angka jam MTBF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa HALT bukan alat estimasi MTBF lapangan dan menyebutkan alternatif yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kualitatif vs kuantitatif; tidak ada faktor akselerasi universal untuk multi-stress; batas prediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena HALT menggabungkan banyak tegangan ekstrem melampaui batas linear material, hasilnya tidak dapat dikonversi langsung ke nilai MTBF lapangan [S3, Bab 12].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan HALT untuk menemukan dan memperbaiki titik lemah desain serta memetakan margin. 2. Laporkan hasil HALT dalam bentuk batas suhu/getaran (OL/DL), bukan klaim jam MTBF. 3. Gunakan uji keandalan hidup dipercepat terkalibrasi (ALT) atau data lapangan untuk estimasi MTBF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pernyataan yang benar adalah 'batas operasi naik dari $+85\,^\circ\text{C}$ ke $+110\,^\circ\text{C}$', bukan 'MTBF naik menjadi 100.000 jam'. Latihan: bolehkah hasil lulus 5 jam HALT dikalikan sembarang angka menjadi klaim garansi 5 tahun? (Kunci: tidak; HALT tidak dirancang untuk memprediksi umur kuantitatif lapangan).</p>
  <h4>Batas Cakupan</h4><p>Menjaga integritas klaim statistik pada pelaporan manajemen Bab 17D.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali ke keterbatasan distribusi di Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memaksa insinyur keandalan menerbitkan angka MTBF dari tiga sampel uji HALT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kompatibilitas Elektromagnetik (EMC) dan Ketahanan Catu Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kegagalan intermiten yang dipicu oleh derau elektromagnetik dan fluktuasi tegangan suplai pada sistem mekatronik terintegrasi.</p>
  <details>
  <summary><h3>A. Jalur kopling interferensi elektromagnetik pada sistem motor dan sensor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana sinyal switching PWM motor mengganggu pembacaan sensor sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga elemen dasar masalah EMI: sumber derau, jalur kopling, dan korban.</p>
  <h4>Poin bahasan</h4><p>Source-path-victim model; conducted vs radiated emission; kapasitif dan induktif coupling.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan transien akibat perubahan arus cepat pada jalur daya: $V_{\text{noise}} = L \cdot \frac{di}{dt}$ [S5, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sumber derau utama (inverter PWM, kontaktor, relay DC). 2. Lacak jalur kopling (kabel daya-sinyal paralel, loop ground bersama, atau radiasi udara). 3. Putus jalur kopling di sumber, jalur, atau dengan memperkuat kekebalan korban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sakelar motor DC tanpa dioda flyback menghasilkan lonjakan tegangan tinggi yang me-reset mikrokontroler terdekat melalui jalur ground bersama. Latihan: sebutkan tiga elemen wajib dalam model analisis interferensi EMI (Kunci: sumber derau/source, jalur kopling/path, dan perangkat terdampak/victim).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi medan elektromagnetik 3D atau uji chamber anechoic penuh.</p>
  <h4>Keterkaitan</h4><p>Memperdalam bahasan kegagalan antarmuka Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki error pembacaan sensor hanya dengan filter perangkat lunak saat sumber EMI belum diredam.</p>
  </details>
  <details>
  <summary><h3>B. Uji ketahanan ESD, EFT/burst, dan surge secara konseptual pada antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan tiga ancaman transien listrik utama yang diuji pada konektor dan panel operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik pulsa dan lokasi dampak ESD, EFT/burst, dan surge pada mesin.</p>
  <h4>Poin bahasan</h4><p>ESD (pelepasan statis manusia); EFT/burst (switching beban induktif); Surge (petir/transien jaringan).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pulsa uji ketahanan standar (konsep IEC 61000-4-2/4/5) menguji port pengguna, jalur sinyal/daya cepat, serta saluran catu daya utama [S5, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan port eksternal yang mudah disentuh operator (panel, tombol, USB) untuk proteksi ESD. 2. Identifikasi kabel daya dan kontrol panjang untuk proteksi EFT/burst. 3. Pasang komponen proteksi transien (TVS/MOV) yang sesuai pada saluran suplai utama terhadap surge.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyentuh bingkai logam panel HMI di ruangan kering dapat memicu ESD beberapa kilovolt yang membuat layar membeku bila tidak ada TVS/grounding. Latihan: jenis gangguan transien mana yang paling khas berasal dari relay atau kontaktor yang membuka/menutup berulang? (Kunci: EFT / Electrical Fast Transient burst).</p>
  <h4>Batas Cakupan</h4><p>Hanya pada tingkat pengenalan desain antarmuka; sertifikasi EMC formal di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengujian rak integrasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang dioda TVS bertegangan terlalu tinggi sehingga tidak sempat menjepit lonjakan sebelum IC rusak.</p>
  </details>
  <details>
  <summary><h3>C. Brownout, voltage sag, dan perilaku reset terkendali pada mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Menjamin prosesor tetap berhenti atau reset dengan rapi saat tegangan catu turun sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang batas Brown-Out Detection (BOD) dan memeriksa respons pemulihan sistem.</p>
  <h4>Poin bahasan</h4><p>Voltage sag; brownout; Brown-Out Detection (BOD); glitch reset; inrush current.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang BOD dipilih di atas tegangan kerja minimum MCU ($V_{\text{BOD}} &gt; V_{\min,\text{MCU}}$) dan di bawah tegangan suplai nominal terendah termasuk toleransi [S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur penurunan tegangan terburuk pada rail 5 V/3,3 V saat motor berarus start (inrush) menyala. 2. Aktifkan fitur hardware BOD/supervisor IC untuk menahan pin reset selama tegangan belum stabil. 3. Verifikasi bahwa EEPROM/memori tidak korup ketika reset mendadak terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat motor konveyor mulai berjalan, tegangan rail 24 V turun sekejap ke 17 V yang menyebabkan reset acak pada PLC jika kapasitor penyangga kurang besar. Latihan: apa risiko jika fitur BOD dimatikan pada mikrokontroler? (Kunci: prosesor dapat mengeksekusi instruksi acak pada tegangan di bawah spesifikasi dan mengaktifkan aktuator secara tak terkendali).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang topologi catu daya switching SMPS rinci.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada penanganan masalah Studi Kasus 2 Bab 19D.</p>
  <h4>Kesalahan umum</h4><p>Menguji sistem kontrol hanya menggunakan catu daya laboratorium ideal tanpa simulasi kedipan tegangan.</p>
  </details>
  <details>
  <summary><h3>D. Praktik grounding bintang, shielding kabel, dan pemisahan jalur daya-sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kaidah pengkabelan praktis untuk mencegah loop tanah dan induksi lintas kabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak jalur kabel dan koneksi perisai (shield) yang tepat pada panel mekatronika.</p>
  <h4>Poin bahasan</h4><p>Star grounding; ground loop; shielded twisted pair; pemisahan jarak kabel daya vs sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tata letak dasar: pisahkan jalur kabel daya PWM dari kabel sinyal analog/encoder minimal 100–200 mm atau silangkan pada sudut $90^\circ$ bila terpaksa bertemu [S5, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hubungkan referensi ground sensitif secara bintang (star point) agar arus balik motor tidak mengalir lewat ground sensor. 2. Gunakan kabel pasangan terpilin berpelindung (shielded twisted pair) untuk sinyal lemah. 3. Pasang klem shield 360 derajat pada pelat tanah sesuai rekomendasi frekuensi sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan kabel encoder ke ducting logam terpisah dari kabel motor inverter langsung menghilangkan lonjakan pembacaan posisi palsu. Latihan: bagaimana posisi persilangan paling aman jika kabel sinyal terpaksa melewati kabel daya? (Kunci: bersilangan tegak lurus $90^\circ$ untuk meminimalkan induksi mutual).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kaidah praktis tingkat panel dan mesin.</p>
  <h4>Keterkaitan</h4><p>Menurunkan potensi kegagalan intermiten pada Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Mengikat rapi kabel sensor 4–20 mA bersama kabel motor 3-fasa dalam satu bundel panjang.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi kegagalan intermiten akibat derau transien pada rak uji</h3></summary>
  <p><strong>Catatan:</strong> Menangkap dan mencatat gangguan yang jarang muncul agar dapat direproduksi dan ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol pencatatan log otomatis untuk melacak anomali intermiten.</p>
  <h4>Poin bahasan</h4><p>Intermittent fault; trigger osiloskop; correlation log; environmental correlation.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan intermiten dianggap teratasi hanya bila akar penyebabnya teridentifikasi, diperbaiki, dan diuji ulang pada skenario pemicu yang sama tanpa muncul kembali [S8, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang pencatat tegangan/event (triggering) pada rail daya dan sinyal error selama uji ketahanan. 2. Catat aktivitas paralel yang terjadi tepat sebelum gangguan (misal penyalaan kontaktor lain). 3. Reproduksi pemicu tersebut secara sengaja untuk membuktikan keberhasilan perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: error komunikasi CAN hanya muncul tiap pukul 14.00 saat kompresor udara bengkel menyala; log tegangan menunjukkan voltage sag dan EFT burst bersamaan. Latihan: mengapa menutup tiket anomali dengan keterangan 'tidak dapat direproduksi' berbahaya? (Kunci: karena kegagalan transien masih tersimpan di desain dan pasti muncul kembali di fasilitas pelanggan).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan tiket anomali penuh dibahas di Bab 14C.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data bukti uji yang auditabel pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol reset dan melanjutkan uji tanpa menyimpan rekaman kondisi sebelum reset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dokumentasi Uji, Bukti Verifikasi, dan Integritas Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan struktur dokumentasi pengujian, integritas pencatatan log waktu-nyata, dan pelacakan anomali agar bukti verifikasi dapat diaudit.</p>
  <details>
  <summary><h3>A. Struktur standar laporan uji integrasi: identitas, konfigurasi, hasil, dan tanda tangan</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan isi laporan uji agar dapat dipahami dan ditinjau ulang oleh tim lintas-disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kerangka laporan uji integrasi yang lengkap dan sah secara teknis.</p>
  <h4>Poin bahasan</h4><p>ID dokumen & revisi; konfigurasi SUT; daftar alat ukur; ringkasan pass/fail; tanda tangan pengesahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan uji yang sah memuat lima elemen inti: identitas dokumen, konfigurasi perangkat keras/lunak, prosedur, data mentah/ringkasan hasil, dan tanda tangan pelaksana serta peninjau [S2, Klausul 8; S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi header identitas lengkap termasuk tanggal, lokasi, dan ID kebutuhan yang diuji. 2. Lampirkan daftar versi PCB, hash firmware, dan tanggal kalibrasi alat ukur. 3. Sajikan tabel hasil terukur terhadap kriteria toleransi, lalu sahkan dengan tanda tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan `TR-HIL-012 Rev B` mencatat hasil uji putus kabel encoder dengan FDT = 20 ms (lulus $\le 50\text{ ms}$) dan tautan ke log mentah CSV. Latihan: sebutkan dua komponen informasi yang wajib ada agar pengujian bisa diulang identik oleh insinyur lain (Kunci: konfigurasi revisi HW/FW dan daftar alat ukur beserta pengaturannya).</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan format kop surat korporasi spesifik.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan pengendalian konfigurasi dari Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan tangkapan layar grafik tanpa nama berkas log, satuan sumbu, maupun identitas versi kode.</p>
  </details>
  <details>
  <summary><h3>B. Pencatatan log waktu-nyata, stempel waktu tersinkronisasi, dan bukti lulus/gagal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan urutan kejadian lintas-perangkat saat menganalisis respons dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan logging sinkron dan ambang kelulusan otomatis berbasis data sinyal.</p>
  <h4>Poin bahasan</h4><p>Timestamp synchronization; sampling rate log; raw CSV/MDF; assertion pass/fail.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk korelasi kejadian antara PLC, ECU, dan simulator HIL, selisih jam (clock skew) antar-log wajib jauh lebih kecil daripada batas waktu respons terkecil ($t_{\text{skew}} \ll \text{FDT}$) [S6, Bab 11].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan satu sumber waktu referensi bersama (misal PTP/NTP atau sinyal trigger perangkat keras) untuk seluruh pencatat. 2. Rekam sinyal mentah dengan laju pencuplikan minimal 10x lebih cepat dari kejadian yang diamati. 3. Jalankan skrip pemeriksa otomatis atas berkas log untuk menentukan lulus/gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal digital trigger ditarik tinggi tepat saat FIU memutus kabel, menyinkronkan rekaman osiloskop dengan log internal ECU hingga resolusi sub-milidetik. Latihan: apa risiko jika log ECU dan log simulator memakai jam komputer yang berselisih 3 detik? (Kunci: urutan sebab-akibat tidak dapat dipastikan sehingga perhitungan FDT dan FRT menjadi keliru).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada integritas perekaman data uji.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi investigasi gangguan intermiten Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data hanya dalam format gambar terkompresi sehingga nilai numerik puncak tidak bisa diperiksa ulang.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen anomali (defect/issue tracking) dari temuan uji hingga verifikasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Mengelola siklus hidup setiap cacat pengujian agar tidak ada temuan yang hilang atau ditutup prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan alur kerja pelacakan anomali lengkap dengan tingkat keparahan dan bukti re-test.</p>
  <h4>Poin bahasan</h4><p>Status siklus hidup bug (New, Triaged, In Progress, Fixed, Verified); severity (Kritis, Mayor, Minor, Kosmetik).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu tiket anomali kritis tidak boleh diubah ke status Verified hanya karena kode telah diubah; wajib dilampiri bukti lulus uji ulang (re-test) pada konfigurasi terbaru [S1, Bab 2.6; S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat gejala, langkah reproduksi, log mentah, dan klasifikasi severity segera saat kegagalan terjadi. 2. Tugaskan pemilik perbaikan untuk menemukan akar masalah dan mengaitkannya ke DFMEA bila relevan. 3. Laksanakan re-test dan tutup tiket hanya setelah lulus pada build resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: temuan 'pintu tidak berhenti saat arus mencapai batas 5,0 A' diberi severity Kritis, diperbaiki di commit baru, lalu diverifikasi ulang di rak HIL sebelum tiket ditutup. Latihan: kapan sebuah temuan anomali uji harus ditandai sebagai severity Kritis? (Kunci: bila berdampak pada keselamatan, kerusakan perangkat keras, atau hilangnya fungsi utama tanpa jalur pemulihan).</p>
  <h4>Batas Cakupan</h4><p>Netral terhadap nama perangkat lunak issue tracker tertentu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil uji ke revisi DFMEA pada Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris gagal dari laporan pengujian setelah diperbaiki tanpa menyimpan jejak riwayat anomali.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol revisi terhadap skrip uji, dataset stimulus, dan hasil tangkapan osiloskop</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselarasan antara versi produk dengan versi skrip otomatis yang mengujinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan struktur repositori dan penamaan berkas bukti uji yang bebas duplikasi.</p>
  <h4>Poin bahasan</h4><p>Version control (Git); test script tagging; immutable raw data; checksum verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap rilis perangkat keras/lunak ($V_i$) harus dipasangkan dengan satu tag skrip uji ($T_i$) sehingga bukti pengujian historis tetap dapat direproduksi [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan seluruh skrip pengujian otomatis dan profil stimulus CSV di dalam repositori kontrol versi. 2. Perlakukan berkas log hasil eksekusi sebagai arsip read-only yang tidak disunting manual. 3. Cantumkan kode tag skrip dan checksum/hash pada laporan ringkasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berkas uji diberi nama `HIL_EStop_v2.1_2026-12-24_run04.csv` dan disimpan terpisah dari skrip `test_estop.py` pada tag `v2.1`. Latihan: sebutkan risiko jika seseorang menyunting berkas CSV hasil uji untuk menghapus titik spike sesaat (Kunci: merusak integritas bukti uji dan menyembunyikan masalah transien berbahaya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail administrasi server Git perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menunjang auditabilitas dokumen pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan skrip uji terbaru hanya di laptop pribadi seorang insinyur tanpa cadangan repositori.</p>
  </details>
  <details>
  <summary><h3>E. Auditabilitas dokumen bukti uji untuk peninjauan desain internal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan paket bukti dapat ditelusuri cepat oleh peninjau yang tidak terlibat langsung dalam pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan jejak audit sebelum peninjauan gerbang desain (design gate).</p>
  <h4>Poin bahasan</h4><p>Traceability link; timestamp; reviewer independence; readiness checklist.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria auditabilitas: seorang peninjau eksternal mampu melacak satu klaim kelulusan dari baris ringkasan langsung ke ID kebutuhan, skrip uji, dan data log mentah [S2, Klausul 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan satu halaman indeks yang menautkan seluruh laporan uji, revisi DFMEA, dan daftar anomali terbuka. 2. Pastikan seluruh tanda tangan persetujuan lengkap dan bertanggal. 3. Lakukan uji acak (spot check) pada tiga kasus prioritas AP High sebelum rapat gerbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peninjau memilih secara acak `REQ-SAFE-02`, membuka RTM, lalu langsung menemukan laporan `TR-HIL-012` dan grafik arus osiloskopnya dalam 2 menit. Latihan: sebutkan satu manfaat terbesar dokumentasi yang auditabel saat terjadi kegagalan di lapangan (Kunci: mempercepat penentuan apakah masalah berasal dari desain, penyimpangan produksi, atau penggunaan di luar batas).</p>
  <h4>Batas Cakupan</h4><p>Peninjauan internal bukan pengganti audit sertifikasi hukum pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak pengorganisasian bukti sebelum Bab 15 (RTM).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk ratusan berkas PDF tanpa indeks penomoran dan hubungan ID antar-dokumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Ketertelusuran Ujung-ke-Ujung: Kebutuhan, Desain, DFMEA, dan Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang matriks ketertelusuran dua arah (RTM) yang menyatukan dokumen kebutuhan, blok desain, analisis risiko DFMEA, dan bukti pengujian.</p>
  <details>
  <summary><h3>A. Arsitektur bidirectional traceability matrix (RTM) lintas domain</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan maju (kebutuhan ke uji) dan hubungan mundur (uji ke kebutuhan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur kolom minimal RTM dua arah untuk proyek mekatronika terintegrasi.</p>
  <h4>Poin bahasan</h4><p>Forward traceability; backward traceability; unique persistent ID; link status.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketertelusuran dua arah memastikan setiap kebutuhan diverifikasi oleh minimal satu uji (maju) dan setiap kasus uji melayani kebutuhan nyata (mundur) [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan skema ID unik permanen untuk kebutuhan (`REQ-xx`), elemen desain (`DES-xx`), baris DFMEA (`FM-xx`), dan uji (`TC-xx`). 2. Bangun tabel relasi yang menghubungkan keempat entitas tersebut. 3. Lakukan pemeriksaan berkala terhadap baris kosong yang kehilangan tautan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `REQ-04` (batas gaya jepit 150 N) tertaut maju ke `DES-M2` (saturasi motor), `FM-12` (gaya berlebih), dan `TC-HIL-07` (uji halangan). Latihan: sebutkan perbedaan antara forward traceability dan backward traceability (Kunci: forward melacak dari kebutuhan menuju implementasi dan uji; backward melacak balik dari hasil uji/desain ke kebutuhan asalnya).</p>
  <h4>Batas Cakupan</h4><p>Netral alat (dapat dikelola di spreadsheet terstruktur maupun alat ALM).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemetaan cakupan uji dari Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kembali nomor ID kebutuhan yang sudah dihapus untuk kebutuhan baru.</p>
  </details>
  <details>
  <summary><h3>B. Penautan ID kebutuhan ke blok desain, baris DFMEA, dan kasus uji HIL/ESS</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan risiko dengan pengujian fisik sehingga tidak ada pekerjaan sia-sia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menautkan satu kebutuhan keselamatan dari spesifikasi hingga hasil lulus pengujian HIL dan ESS.</p>
  <h4>Poin bahasan</h4><p>Many-to-many linking; link ke AP High; pemetaan verifikasi fisik (HIL/ESS/inspeksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan bernilai kritis lazim memiliki hubungan satu-ke-banyak (1 `REQ` ditautkan ke beberapa `TC` meliputi uji normal, batas, dan fault injection) [S1, Bab 2.5; S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil satu kebutuhan keselamatan atau kinerja utama dari spesifikasi. 2. Cantumkan ID blok mekanik/listrik/firmware yang mengimplementasikannya serta ID baris DFMEA terkait. 3. Tautkan semua kasus uji (HIL, ESS, pengukuran fisik) yang memvalidasi kebutuhan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebutuhan ketahanan suhu kerja $-10\text{–}+60\,^\circ\text{C}$ ditautkan ke DFMEA retak solder (`FM-22`) dan diverifikasi oleh `TC-ESS-01` (thermal cycling). Latihan: bolehkah satu kasus uji tunggal memverifikasi tiga kebutuhan sekaligus? (Kunci: boleh, asalkan masing-masing kriteria lulus/gagal kebutuhan tercatat terpisah dan jelas di dalam laporan uji).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan kebutuhan formal ada di Buku 50 dan standar ISO/IEC/IEEE 29148.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada Studi Kasus 1 (Bab 18E) dan Studi Kasus 2 (Bab 19E).</p>
  <h4>Kesalahan umum</h4><p>Menautkan kebutuhan hanya ke dokumen desain tanpa menyertakan ID kasus uji verifikasinya.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi celah verifikasi (untested requirements) dan kode yatim (orphan design)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan fitur yang lupa diuji dan komponen/kode yang tidak memiliki dasar kebutuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan audit celah RTM untuk menemukan untested requirements dan orphan design items.</p>
  <h4>Poin bahasan</h4><p>Untested requirement; orphan design/code; dead test case; gap closure plan.</p>
  <h4>Definisi &amp; notasi</h4><p>Target kesiapan rilis: 0% kebutuhan kritis yang berstatus untested dan setiap orphan design harus dievaluasi (didokumentasikan atau dihapus) [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Filter semua baris `REQ` yang kolom `TC` nya masih kosong atau belum lulus (gap verifikasi). 2. Filter semua `DES` atau `TC` yang tidak menunjuk ke satu pun `REQ` (orphan). 3. Tetapkan tindakan penutupan: tambah pengujian, perbarui kebutuhan, atau pangkas fitur tak perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan 2 kebutuhan diagnostik belum memiliki `TC` serta 1 blok timer di firmware yang tidak tertulis di spesifikasi mana pun. Latihan: sebutkan risiko keberadaan fitur kode yatim (orphan code) pada sistem mesin kritis (Kunci: menambah kompleksitas tersembunyi, potensi bug tak terduga, dan memperbesar beban verifikasi tanpa nilai kebutuhan jelas).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit matriks, bukan tinjauan baris kode sumber.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar laporan kesiapan pilot produksi Bab 19E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan baris kosong di RTM karena dianggap sekadar detail administrasi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis dampak perubahan rekayasa (ECR/ECO) berbasis peta ketertelusuran</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat evaluasi risiko ketika satu spesifikasi atau komponen berubah di tengah proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri seluruh dokumen DFMEA dan kasus uji yang terdampak akibat satu usulan perubahan.</p>
  <h4>Poin bahasan</h4><p>Engineering Change Request (ECR); Engineering Change Order (ECO); ripple-effect analysis; re-verification scope.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika satu elemen `DES` berubah, seluruh `REQ`, `FM`, dan `TC` yang terhubung padanya otomatis masuk daftar wajib tinjau dan uji ulang [S2, Klausul 8; S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terima usulan perubahan (misal penggantian pemasok motor atau perubahan batas tegangan). 2. Telusuri ID elemen yang diubah pada RTM untuk mendaftar seluruh `REQ`, `FM`, dan `TC` terkait. 3. Eksekusi ulang hanya uji yang terdampak dan perbarui dokumen revisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti sensor posisi dari analog ke CAN memicu peninjauan ulang DFMEA antarmuka (`FM-05` hingga `FM-09`) dan pengulangan suite HIL terkait. Latihan: sebutkan manfaat utama RTM saat memproses perubahan mendadak menjelang rilis (Kunci: mempercepat identifikasi ruang lingkup uji ulang secara tepat tanpa menguji ulang hal yang tidak terdampak atau melewatkan risiko baru).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas birokrasi persetujuan biaya finansial ECR di perusahaan.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan rekonsiliasi DFMEA Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Mengganti merek/tipe komponen penting secara diam-diam sebagai 'pengganti setara' tanpa analisis dampak RTM.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan RTM saat proyek beralih dari prototipe ke pilot produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar matriks tidak usang setelah produk memasuki tahap produksi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan sinkronisasi RTM setiap kali ada rilis revisi perangkat keras atau firmware.</p>
  <h4>Poin bahasan</h4><p>Baseline freezing; release audit; living document; transisi ke tim manufaktur.</p>
  <h4>Definisi &amp; notasi</h4><p>RTM wajib dibekukan (baseline) pada tiap milestone penting dan disinkronkan sebelum rilis pilot produksi dibuka [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bekukan versi RTM bersamaan dengan pembekuan BOM dan tag firmware prototipe final. 2. Jadwalkan pemeriksaan kelengkapan tautan otomatis/manual di setiap pertemuan tinjauan rilis. 3. Serahkan salinan RTM final ke tim produksi dan purnajual sebagai acuan perubahan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baseline `RTM v1.0` dikunci untuk pilot produksi 20 unit mesin pengemas dan menjadi acuan pembaruan saat umpan balik lapangan masuk. Latihan: mengapa RTM tidak boleh berhenti diperbarui setelah desain pertama lulus uji? (Kunci: karena perbaikan bug dan penggantian pemasok selama produksi terus berpotensi mengubah risiko sistem).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada transisi menuju pilot produksi.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengumpulan data kegagalan lapangan Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan RTM lama sebagai file mati sementara perubahan desain terus berlanjut tanpa pencatatan.</p>
  </details>
  <details>
  <summary><h3>F. Otomasi pemeriksaan kesehatan matriks ketertelusuran (RTM)</h3></summary>
  <p><strong>Catatan:</strong> Memakai skrip validasi sederhana agar celah tautan terdeteksi lebih cepat daripada audit manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tiga pemeriksaan otomatis dasar atas berkas CSV/spreadsheet RTM.</p>
  <h4>Poin bahasan</h4><p>Unlinked requirement check; orphan test check; broken ID check.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan otomatis menghasilkan laporan biner (LULUS/GAGAL) untuk setiap rilis baseline RTM [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekspor tabel relasi `REQ`, `DES`, `FM`, dan `TC` ke format CSV terstruktur. 2. Jalankan skrip pemeriksa untuk mendeteksi ID ganda, tautan patah, atau `REQ` tanpa `TC`. 3. Lampirkan ringkasan hasil skrip tersebut ke laporan kesiapan gerbang desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skrip Python sederhana mendeteksi 1 ID `REQ-17` tidak memiliki kasus uji dan 1 tautan salah ketik `TC-HLI-02` dalam waktu kurang dari 1 detik. Latihan: sebutkan jenis kesalahan manusia yang paling cepat tertangkap oleh skrip pemeriksa RTM (Kunci: salah ketik nomor ID tautan dan kebutuhan yang terlewat dari pemetaan uji).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep aturan validasi, bukan aplikasi ALM komersial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 15 dengan tata kelola revisi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan mata manusia untuk memeriksa ratusan baris relasi ketertelusuran menjelang tenggat rilis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi DFMEA dengan FMEA Produk Umum dan Tinjauan Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan hasil DFMEA lintas-domain dengan dokumen DFMEA pemasok komponen, rencana kontrol manufaktur, tinjauan DRBFM, dan data lapangan.</p>
  <details>
  <summary><h3>A. Memadukan DFMEA lintas-domain mekatronik dengan DFMEA komponen mekanik pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menghindari duplikasi dan celah asumsi antara dokumen pemasok dan tim integrator mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan antarmuka dan efek tingkat sistem dari DFMEA komponen pemasok ke DFMEA induk.</p>
  <h4>Poin bahasan</h4><p>Black-box / tier-1 DFMEA; asumsi kondisi operasi pemasok; penerjemahan Severity ke tingkat sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Severity pada DFMEA pemasok sering lebih rendah dari efek tingkat sistem sehingga wajib dinilai ulang pada konteks mesin lengkap [S1, Bab 2.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Minta ringkasan mode gagal antarmuka dan batas operasi dari pemasok motor/sensor/aktuator. 2. Bandingkan kondisi beban nyata mesin terhadap asumsi lingkungan pada dokumen pemasok. 3. Masukkan mode gagal yang berpotensi melanggar syarat sistem ke DFMEA lintas-domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok gearbox menilai kebocoran oli sebagai efek ringan, tetapi di mesin pengemas makanan hal tersebut menjadi bahaya kontaminasi produk berskor Severity tinggi. Latihan: mengapa kita tidak boleh langsung menyalin skor Severity dari pemasok komponen? (Kunci: karena pemasok hanya melihat dampak pada komponennya sendiri, bukan dampak akhir pada sistem dan pengguna).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian perjanjian hukum rahasia (NDA) dengan pemasok.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti DFMEA sistem dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerima surat jaminan kualitas pemasok tanpa memeriksa batas suhu dan beban puncak sesungguhnya.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi karakteristik khusus (Special Characteristics) ke rencana kontrol</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan parameter desain paling kritis agar ikut diawasi ketat selama proses manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi karakteristik khusus dari DFMEA dan menghubungkannya ke inspeksi produksi.</p>
  <h4>Poin bahasan</h4><p>Special Characteristics (CC/SC); toleransi kritis; transfer DFMEA &rarr; PFMEA &rarr; Control Plan.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter desain yang memiliki Severity tinggi ($S=9\text{–}10$) dan sangat sensitif terhadap variasi produksi ditandai sebagai Special Characteristic untuk dikendalikan ketat di lantai pabrik [S1, Bab 2.6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring baris DFMEA dengan dampak keselamatan atau kegagalan fungsi besar yang bergantung pada toleransi/proses. 2. Beri simbol karakteristik khusus pada gambar teknik dan dokumen spesifikasi. 3. Serahkan daftar tersebut ke tim manufaktur agar masuk ke PFMEA dan rencana kontrol (misal uji ESS/torsi baut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: torsi pengencangan baut dudukan sensor posisi ($6{,}0 \pm 0{,}5\text{ N}\cdot\text{m}$) ditandai sebagai karakteristik khusus yang wajib memakai kunci torsi terkalibrasi. Latihan: sebutkan jalur transfer risiko dari tim desain ke tim produksi (Kunci: dari karakteristik khusus DFMEA &rarr; PFMEA &rarr; Control Plan dan instruksi kerja perakitan).</p>
  <h4>Batas Cakupan</h4><p>Rincian PFMEA dan SPC produksi dibahas di rumpun Analisis Kegagalan Mesin dan FMEA.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain andal dengan penyaringan ESS Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis catatan 'kencangkan kuat' pada gambar kerja untuk sambungan kritis tanpa nilai torsi terukur.</p>
  </details>
  <details>
  <summary><h3>C. Peninjauan gerbang desain (Design Review Based on Failure Modes / DRBFM)</h3></summary>
  <p><strong>Catatan:</strong> Memfokuskan tinjauan teknik pada titik-titik perubahan dari desain sebelumnya yang sudah terbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan rapat tinjauan perubahan fokus DRBFM secara ringkas dan efektif.</p>
  <h4>Poin bahasan</h4><p>DRBFM (Toyota/AIAG-VDA); focus on changes; good design, good discussion, good review.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip DRBFM: perubahan sekecil apa pun dari desain mapan (baseline) adalah sumber utama kegagalan baru sehingga wajib dibahas khusus oleh tim ahli [S1, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftar seluruh perbedaan antara desain baru dan desain pendahulu yang sudah terbukti andal. 2. Diskusikan secara terfokus setiap risiko baru yang muncul akibat perubahan tersebut (termasuk perubahan lingkungan operasi). 3. Catat kekhawatiran (concerns) dan tindakan mitigasi langsung ke lembar DFMEA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memindahkan letak driver motor lebih dekat ke blok heater mesin mengundang tinjauan DRBFM khusus mengenai penurunan umur kapasitor elektrolitik. Latihan: kapan pendekatan DRBFM paling efisien digunakan? (Kunci: saat mengembangkan revisi atau varian baru berbasis desain produk lama yang sudah terbukti).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi praktis di gerbang desain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis perubahan ECR/ECO pada Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Membahas ulang komponen yang tidak berubah sama sekali sementara modifikasi kritis hanya lewat sekilas.</p>
  </details>
  <details>
  <summary><h3>D. Rekonsiliasi temuan pengujian integrasi kembali ke revisi dokumen DFMEA</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar DFMEA tetap mencerminkan realitas kegagalan yang ditemukan selama uji HIL dan ESS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui Failure Mode, Cause, nilai O/D, dan kontrol setelah pengujian selesai.</p>
  <h4>Poin bahasan</h4><p>Closed-loop DFMEA; mode gagal baru (unknown unknowns); kalibrasi ulang rating O dan D.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kegagalan tak terduga yang muncul pada uji integrasi, HIL, HALT, atau ESS wajib memicu penambahan baris baru atau penyesuaian rating pada DFMEA [S1, Bab 2.6; S2, Klausul 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan seluruh tiket anomali mayor/kritis dari hasil pengujian integrasi. 2. Cek apakah mode gagal tersebut sudah tercantum dalam DFMEA beserta akar penyebab yang sama. 3. Tambahkan baris yang terlewat dan perbarui tingkat keefektifan kontrol deteksi (D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian voltage sag menemukan reset acak PLC yang belum ada di DFMEA; baris baru ditambahkan lengkap dengan kontrol BOD dan uji regresi HIL. Latihan: apa tanda bahwa sebuah tim memelihara DFMEA sebagai 'living document'? (Kunci: dokumen terus diperbarui setiap kali temuan uji baru, perubahan desain, atau keluhan lapangan muncul).</p>
  <h4>Batas Cakupan</h4><p>Mencakup siklus umpan balik internal.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pelajaran arsip lapangan Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan DFMEA dalam arsip beku segera setelah prototipe pertama selesai dirancang.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran dari arsip kegagalan lapangan untuk memperkaya katalog mode gagal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data garansi dan laporan teknisi lapangan menjadi pengetahuan pencegahan generasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak pola kegagalan lapangan ke dalam katalog mode gagal standar tim.</p>
  <h4>Poin bahasan</h4><p>Lessons learned; field return analysis (FRACAS dasar); generic failure catalog.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi data kegagalan lapangan menutup siklus belajar keandalan: $\text{field failure} \rightarrow \text{RCFA} \rightarrow \text{lessons learned} \rightarrow \text{DFMEA generasi baru}$ [S3, Bab 13].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan laporan klaim garansi/servis lapangan berdasarkan akar masalah teknis terverifikasi. 2. Identifikasi mode gagal antarmuka yang paling sering berulang atau berbiaya tinggi. 3. Perbarui katalog mode gagal lintas-domain dan daftar periksa desain tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah ditemukan 5 unit mengalami korosi konektor di lingkungan pabrik lembap, rating proteksi IP65 ditambahkan sebagai syarat baku di proyek berikutnya. Latihan: sebutkan manfaat utama memiliki katalog mode gagal antarmuka internal bagi proyek baru (Kunci: mencegah tim mengulangi kesalahan desain lama dan mempercepat penyusunan Langkah 4 DFMEA).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan basis data analitik garansi skala besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tata kelola budaya keselamatan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan pengguna mesin atas kegagalan lapangan tanpa mengevaluasi apakah lingkungan nyata memang wajar terjadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Organisasi Tim, Tata Kelola Risiko, dan Budaya Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan peran tim lintas-disiplin, pengambilan keputusan saat terjadi konflik target proyek, serta komunikasi risiko ke manajemen.</p>
  <details>
  <summary><h3>A. Peran fasilitator DFMEA, insinyur mekanik, listrik, firmware, dan uji sistem</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pembagian tanggung jawab yang jelas agar analisis berjalan seimbang dan produktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tanggung jawab inti setiap anggota dalam sesi DFMEA lintas-domain.</p>
  <h4>Poin bahasan</h4><p>Moderator/fasilitator; domain expert (ME/EE/FW); test engineer; decision owner.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberhasilan DFMEA lintas-domain menuntut perwakilan aktif dari minimal tiga domain desain ditambah insinyur uji agar analisis efek dan deteksi realistis [S1, Bab 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tunjuk satu fasilitator netral untuk menjaga alur diskusi 7 langkah dan ketajaman batas waktu. 2. Pastikan ahli mekanik, listrik, firmware, dan uji hadir saat membahas antarmuka terkait. 3. Tugaskan pemilik tindakan konkret untuk tiap temuan prioritas tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat membahas macetnya aktuator, insinyur ME menjelaskan batas torsi, EE menjelaskan arus trip driver, FW menjelaskan timeout, dan insinyur uji merancang skenario HIL. Latihan: mengapa fasilitator sebaiknya fokus pada proses dan pertanyaan kunci bukan mendikte solusi teknis? (Kunci: agar semua disiplin ikut berkontribusi dan rasa kepemilikan terhadap risiko terbagi adil).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dinamika tim teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aspek manusia dengan keberhasilan proses Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan pengisian lembar DFMEA kepada satu insinyur magang sendirian tanpa diskusi tim.</p>
  </details>
  <details>
  <summary><h3>B. Pengambilan keputusan risiko saat terjadi konflik biaya, jadwal, dan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kerangka pertimbangan objektif ketika mitigasi desain memerlukan biaya atau waktu tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi alternatif mitigasi risiko menggunakan perbandingan penurunan risiko vs biaya/jadwal.</p>
  <h4>Poin bahasan</h4><p>Risk trade-off; cost of poor quality (CoPQ); interim containment vs permanent fix.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada risiko keselamatan ($S=9\text{–}10$), pertimbangan biaya atau jadwal tidak boleh mengalahkan kewajiban pengurangan risiko ke batas yang dapat diterima [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sajikan minimal dua opsi mitigasi beserta estimasi biaya, tambahan jadwal, dan penurunan skor AP/O/D. 2. Pisahkan risiko keselamatan (tidak bisa dikompromikan) dari risiko kenyamanan/kosmetik. 3. Dokumentasikan alasan pemilihan opsi dalam catatan keputusan teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan kontaktor ganda seri menaikkan biaya BOM 15 USD tetapi menghilangkan risiko titik tunggal kegagalan keselamatan pada rantai E-Stop sehingga wajib disetujui. Latihan: sebutkan arti tindakan containment sementara saat perbaikan permanen butuh waktu cetak PCB baru (Kunci: langkah mitigasi jangka pendek yang mencegah bahaya/cacat lolos sebelum desain permanen siap).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model finansial ROI bisnis menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Mendasari persetujuan risiko residual Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menunda perbaikan desain berisiko tinggi semata-mata agar tanggal demo prototipe tidak bergeser.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria penerimaan risiko residual dan persetujuan manajemen teknik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan siapa yang berwenang menerima risiko yang masih tersisa setelah mitigasi dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur dokumentasi dan pengesahan risiko residual.</p>
  <h4>Poin bahasan</h4><p>Residual risk; risk acceptance authority; eskalasi formal; catatan justifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua risiko residual berstatus AP High wajib dieskalasi ke manajemen teknik tingkat tinggi disertai justifikasi tertulis dan persetujuan resmi sebelum produk dirilis [S1, Bab 2.6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi ulang nilai S/O/D/AP setelah semua tindakan mitigasi selesai diterapkan. 2. Identifikasi setiap item yang masih menyisakan risiko residual moderat atau tinggi. 3. Minta tanda tangan persetujuan resmi dari pejabat berwenang sesuai matriks eskalasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena keterbatasan ruang mekanis, risiko kebocoran pelumas minor (AP Medium, non-keselamatan) diterima dengan syarat penambahan jadwal inspeksi tiap 6 bulan dan persetujuan manajer teknik. Latihan: siapa yang seharusnya menanggung persetujuan penerimaan risiko residual keselamatan? (Kunci: manajemen teknik/eksekutif berwenang, bukan insinyur pelaksana secara sepihak).</p>
  <h4>Batas Cakupan</h4><p>Batas hukum tetap mengikuti regulasi produk masing-masing negara.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke tata kelola bukti uji Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan risiko residual agar dokumen terlihat bersih tanpa ada baris terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Pelaporan metrik kematangan keandalan kepada pemangku kepentingan nonteknis</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tabel DFMEA dan log pengujian menjadi ringkasan visual yang mudah dipahami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan empat indikator utama kematangan keandalan secara jujur dan terukur.</p>
  <h4>Poin bahasan</h4><p>Jumlah AP High terbuka; rasio cakupan uji RTM; tren anomali kritis; hasil batas margin HALT.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan eksekutif ringkas wajib membedakan status 'lulus pengujian tervalidasi' dari 'belum diuji' tanpa mengaburkan angka [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sajikan tren penutupan baris AP High/Medium dari waktu ke waktu. 2. Tampilkan persentase cakupan uji RTM dan jumlah cacat Kritis terbuka. 3. Sertakan keputusan/dukungan spesifik yang dibutuhkan dari manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ringkasan satu halaman melaporkan 'AP High terbuka turun dari 8 menjadi 0; cakupan RTM 92,0% (46/50 kebutuhan); 4 kebutuhan menunggu uji ESS'. Latihan: mengapa menampilkan hanya persentase 'jumlah tes lulus' tanpa menyebut total kebutuhan menyesatkan? (Kunci: karena 100% lulus dari 5 tes kecil tetap menyembunyikan puluhan kebutuhan yang belum pernah diuji).</p>
  <h4>Batas Cakupan</h4><p>Menghindari klaim MTBF spekulatif dari data tidak memadai.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan catatan integritas HALT di Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Memberi warna hijau keseluruhan status proyek padahal masih ada satu cacat keselamatan kritis terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Pencegahan bias optimisme dan kelelahan dokumentasi dalam rapat FMEA</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kualitas berpikir kritis tim agar sesi DFMEA tidak berubah menjadi rutinitas membosankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan praktik fasilitasi efektif untuk menghindari bias dan kelelahan rapat.</p>
  <h4>Poin bahasan</h4><p>Optimism bias; normalization of deviance; time-boxing sesi; pembaruan inkremental.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi rapat DFMEA yang efektif dibatasi 90–120 menit per sesi dengan fokus pada satu subsistem atau daftar perubahan terbaru [S1, Bab 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bagikan diagram blok dan draf pohon struktur sebelum rapat agar waktu habis untuk analisis, bukan mengetik. 2. Gunakan pertanyaan pemicu konkret ('apa yang terjadi jika kabel ini putus saat beban penuh?'). 3. Catat dan akui temuan jujur tanpa budaya menyalahkan individu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daripada menyalin 200 baris lama dalam satu maraton 6 jam, tim membagi diskusi menjadi 3 sesi fokus 90 menit untuk antarmuka kritis saja. Latihan: sebutkan contoh 'normalization of deviance' dalam pengujian mekatronika (Kunci: terbiasa mengabaikan pesan peringatan kecil atau reset acak sesaat karena selama ini mesin masih bisa dinyalakan kembali).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kebiasaan kerja tim rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian konseptual sebelum dua studi kasus terpadu di Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Mengubah sesi DFMEA menjadi ajang saling menyalahkan antar-departemen sehingga masalah nyata disembunyikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 1: DFMEA Lintas-Domain dan Uji HIL Aktuator Listrik Linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan penerapan terpadu Interface Matrix, perbandingan RPN vs AP, dan uji fault injection HIL pada satu aktuator linier bermotor BLDC.</p>
  <details>
  <summary><h3>A. Deskripsi sistem aktuator sekrup bola bermotor BLDC dan batas operasinya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan spesifikasi teknis dan arsitektur lima subsistem pada aktuator studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan batas lingkungan, gaya dorong maksimum, dan batas waktu respons aman aktuator.</p>
  <h4>Poin bahasan</h4><p>Motor BLDC; driver PWM; sekrup bola (ball screw); encoder quadrature; sensor limit switch.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi ilustratif: gaya maks $F_{\max} = 500\text{ N}$, langkah gerak $300\text{ mm}$, suplai $24\text{ V DC}$, suhu kerja $0\text{–}50\,^\circ\text{C}$, dan batas waktu reaksi aman $\text{FTTI} = 150\text{ ms}$ [S5, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Petakan kelima subsistem utama beserta batas sistem terhadap beban mekanik luar. 2. Tetapkan syarat keselamatan dasar (tidak boleh melebihi batas ujung atau menjepit objek). 3. Daftarkan ID kebutuhan utama (`REQ-ACT-01` s.d. `08`) sebagai acuan DFMEA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan kontrol arah gerak saat mendekati batas ujung berpotensi membengkokkan rangka mesin atau merusak mur sekrup bola. Latihan: sebutkan subsistem yang bertindak sebagai pengukur umpan balik posisi utama pada aktuator ini (Kunci: encoder quadrature pada poros motor dan limit switch pada ujung langkah).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif netral vendor untuk tujuan pembelajaran desain.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penyusunan Interface Matrix pada Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Memulai penyusunan tabel DFMEA tanpa menetapkan batas lingkungan suhu dan tegangan suplai.</p>
  </details>
  <details>
  <summary><h3>B. Interface Matrix dan identifikasi tiga mode gagal antarmuka prioritas tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengekstrak risiko batas domain dari matriks 5 subsistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pasangan antarmuka dan memilih tiga mode gagal lintas-domain paling kritis.</p>
  <h4>Poin bahasan</h4><p>10 pasangan antarmuka ($5 \times 4 / 2$); putus kabel encoder; macet mekanis/over-current; noise PWM.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan 5 subsistem internal, terdapat $5 \times 4 / 2 = 10$ pasangan antarmuka potensial yang disaring pada matriks [S1, Bab 2.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Isi matriks interaksi Mekanik/Daya/Sinyal/Termal/Data untuk 5 subsistem aktuator. 2. Tandai tiga titik risiko tertinggi: sinyal encoder (EE-FW), daya motor/driver (ME-EE), dan batas ujung (ME-FW). 3. Tulis rantai FC &rarr; FM &rarr; FE masing-masing secara tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga mode gagal prioritas adalah (1) putus kabel encoder membuat kecepatan tak terkendali, (2) macet sekrup bola memicu arus berlebih dan panas driver, (3) interferensi PWM memicu pulsa limit switch palsu. Latihan: berapa pasangan antarmuka potensial bila ditambah satu subsistem rem elektromagnetik menjadi 6 subsistem? (Kunci: $6 \times 5 / 2 = 15$ pasangan).</p>
  <h4>Batas Cakupan</h4><p>Difokuskan pada tiga risiko utama agar ringkas dan dapat langsung diuji.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan evaluasi RPN vs AP pada Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan interaksi termal antara bodi motor yang panas dan papan driver di dekatnya.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan skor RPN klasik versus Action Priority AIAG-VDA pada aktuator</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan secara nyata mengapa AP lebih aman daripada batas RPN tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil urutan prioritas kedua metode pada mode gagal aktuator.</p>
  <h4>Poin bahasan</h4><p>RPN ($S \times O \times D$); AP High/Medium/Low; kasus S tinggi dengan RPN kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kasus putus kabel encoder ($S=9, O=2, D=2$), $\text{RPN} = 36$ tampak jauh di bawah kasus berisik mekanis ringan ($S=4, O=5, D=5 \implies \text{RPN} = 100$) [S1, Bab 2.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Beri nilai S, O, dan D untuk ketiga mode gagal antarmuka Bab 18B dan satu mode gangguan ringan. 2. Hitung skor RPN klasik dan tentukan status AP AIAG-VDA. 3. Tunjukkan bagaimana AP memprioritaskan bahaya keselamatan/integritas gerak di atas gangguan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gangguan getaran kosmetik ber-RPN 100 hanya berstatus AP Low/Medium, sedangkan bahaya gerak tak terkendali ber-RPN 36 tetap wajib ditinjau ketat karena $S=9$. Latihan: mengapa tim tidak boleh membuang baris ber-RPN 36 dari daftar uji HIL? (Kunci: karena tingkat keparahan $S=9$ sangat tinggi sehingga wajib dibuktikan bahwa kontrol deteksinya benar-benar bekerja).</p>
  <h4>Batas Cakupan</h4><p>Peringkat O dan D bersifat ilustratif sebelum bukti pengujian masuk.</p>
  <h4>Keterkaitan</h4><p>Menentukan skenario uji injeksi kesalahan wajib di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menyaring daftar pengujian HIL hanya dengan rumus Excel `RPN >= 100`.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan skenario fault injection HIL: putus kabel encoder dan macet mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menulis langkah operasional dua skenario uji HIL menggunakan FIU dan model beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang stimulus, kriteria lulus/gagal, dan pengukuran waktu reaksi pada rak HIL.</p>
  <h4>Poin bahasan</h4><p>Open-circuit FIU; torsi macet virtual; FDT & FRT; batas FTTI 150 ms.</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario lulus jika total waktu reaksi aman $\text{FDT} + \text{FRT} \le \text{FTTI} = 150\text{ ms}$ dan tidak terjadi gerak berlawanan tak terkendali [S6, Bab 9; S8, Bab 14].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Skenario 1: pada kecepatan normal, aktifkan open-circuit kanal A encoder lewat FIU selama 100 ms. 2. Skenario 2: naikkan torsi beban virtual secara tiba-tiba pada model plant untuk meniru macet mekanis. 3. Ukur FDT, FRT, kode DTC yang tercatat, dan posisi akhir aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat kabel encoder diputus, kontroler mendeteksi kehilangan pulsa dalam 25 ms (FDT), memutus PWM, dan mengaktifkan rem dalam 70 ms (FRT); total 95 ms (lulus $\le 150\text{ ms}$). Latihan: hitung sisa margin waktu terhadap batas FTTI 150 ms pada hasil tersebut (Kunci: $150 - 95 = 55\text{ ms}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kode skrip khusus vendor HIL.</p>
  <h4>Keterkaitan</h4><p>Langsung diverifikasi dalam pembaruan RTM Bab 18E.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan skenario macet mekanis hanya dengan menyuruh encoder berhenti tanpa menaikkan model arus beban motor.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi waktu respons penghentian aman dan pembaruan matriks ketertelusuran</h3></summary>
  <p><strong>Catatan:</strong> Menutup siklus verifikasi studi kasus 1 dari hasil uji kembali ke DFMEA dan RTM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui status kebutuhan, baris DFMEA, dan catatan bukti pada matriks ketertelusuran.</p>
  <h4>Poin bahasan</h4><p>Penutupan action item DFMEA; pembaruan D rating; tautan `REQ &harr; FM &harr; TC`.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bukti uji HIL yang lulus direkam dalam tautan RTM dua arah disertai ID laporan, revisi firmware, dan stempel waktu eksekusi [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Simpan rekaman log CSV kedua skenario uji dan catat nomor laporan `TR-HIL-ACT01`. 2. Tautkan laporan tersebut ke `REQ-ACT-04`, baris DFMEA `FM-01`, dan `TC-HIL-01/02`. 3. Tutup tindakan mitigasi dan lakukan penilaian ulang AP setelah bukti ditinjau bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah lulus `TC-HIL-01`, nilai Detection (D) mode gagal putus kabel encoder dapat diturunkan sesuai tabel bukti terverifikasi. Latihan: sebutkan dua dokumen yang wajib ikut diperbarui saat skenario HIL berhasil menangkap bug baru (Kunci: tiket anomali/defect tracker dan lembar DFMEA bila akar masalah belum terdaftar).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Keterkaitan</h4><p>Dilanjutkan ke Studi Kasus 2 (ESS &amp; E-Stop) pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan grafik lulus uji HIL di slide presentasi tanpa memperbarui tautan pada RTM dan DFMEA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 2: Integrasi ESS, Rantai E-Stop, dan Dokumentasi Mesin Pengemas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan desain profil ESS berbasis Arrhenius, pengujian jarak aman rantai E-Stop kanal ganda, penanganan voltage sag, dan paket dokumen kesiapan pilot produksi.</p>
  <details>
  <summary><h3>A. Profil lingkungan kerja mesin pengemas dan target ketersediaan operasional</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi lingkungan pabrik dan target keandalan sebagai dasar perancangan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketersediaan target dan memetakan faktor lingkungan utama mesin pengemas.</p>
  <h4>Poin bahasan</h4><p>Suhu ruang kerja $25\text{–}40\,^\circ\text{C}$; getaran lantai; debu ringan; target $A \ge 99{,}6\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan target $\text{MTBF} = 500\text{ jam}$ dan $\text{MTTR} = 2\text{ jam}$, ketersediaan inheren mencapai $A = 500 / (500 + 2) = 99{,}60\%$ [S3, Bab 16].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan data suhu lingkungan, kelembapan, siklus kerja jam/hari, dan profil start-stop motor. 2. Hitung target ketersediaan inheren dari ekspektasi MTBF dan MTTR teknisi pabrik. 3. Gunakan profil lingkungan ini sebagai acuan desain uji ESS dan EMC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengemas berjalan 16 jam/hari di suhu ruang $25\,^\circ\text{C}$ dengan panas internal panel mencapai $40\,^\circ\text{C}$; waktu perbaikan maksimal ditargetkan 2 jam. Latihan: berapa lama downtime rata-rata yang diizinkan jika MTBF turun ke $250\text{ jam}$ agar ketersediaan tetap $99{,}60\%$? (Kunci: $250 / (250 + \text{MTTR}) = 0{,}996 \implies \text{MTTR} \approx 1{,}0\text{ jam}$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif pada level sistem mesin pengemas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan akselerasi Arrhenius di Bab 19B.</p>
  <h4>Kesalahan umum</h4><p>Merancang mesin hanya untuk suhu lab AC $20\,^\circ\text{C}$ tanpa memperhitungkan panas akumulasi dalam panel tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan faktor akselerasi Arrhenius dan desain profil thermal cycling ESS</h3></summary>
  <p><strong>Catatan:</strong> Menentukan percepatan suhu dan mengestimasi efektivitas penyaringan cacat awal produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung AF Arrhenius dan memprediksi jumlah cacat yang lolos (escapees) pada lot produksi.</p>
  <h4>Poin bahasan</h4><p>Arrhenius AF ($E_a = 0{,}7\text{ eV}$); siklus termal; PE = 0,80; SE = 0,90; defect escapees.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Arrhenius ($25\,^\circ\text{C}$ ke $85\,^\circ\text{C}$): $\text{AF} = 96{,}0\times$; model ESS: $D_{\text{out}} = D_{\text{in}}(1 - \text{PE} \cdot \text{SE})$ [S3, Bab 12; S7, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung faktor akselerasi termal untuk verifikasi margin batas atas suhu komponen elektronik. 2. Tetapkan profil thermal cycling ESS produksi yang masih aman di bawah UOL (misal $-10\,^\circ\text{C}$ hingga $+65\,^\circ\text{C}$, 8 siklus dengan pemantauan daya aktif). 3. Estimasi $D_{\text{out}}$ untuk menilai apakah pemantauan sudah memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lot uji berisi $D_{\text{in}} = 100$ cacat awal laten dengan $\text{PE} = 0{,}80$ dan $\text{SE} = 0{,}90$, sebanyak $72$ cacat tertangkap di pabrik dan $28$ cacat berpotensi lolos. Latihan: sebutkan satu cara praktis untuk menekan angka $28$ cacat lolos tanpa menaikkan suhu uji melebihi batas aman (Kunci: meningkatkan Screening Efficiency / SE dengan menjalankan uji diagnostik aktif terus-menerus selama chamber beroperasi).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan validasi Proof-of-Screen fisik pada perangkat sesungguhnya.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11C dan 11D secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan chamber termal dengan unit dalam keadaan mati sehingga cacat intermiten tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian rantai E-Stop kanal ganda dan verifikasi jarak aman henti darurat</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi fungsi pemutusan energi, deteksi las kontak EDM, dan jarak henti mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji tombol E-Stop nyata dan menghitung jarak luncur berdasarkan waktu henti terukur.</p>
  <h4>Poin bahasan</h4><p>Dual-channel NC; EDM feedback check; kecepatan $v = 1{,}6\text{ m/s}$; waktu henti $T = 0{,}25\text{ s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen jarak gerak saat henti darurat: $S_0 = v \cdot T = 1{,}6 \times 0{,}25 = 0{,}400\text{ m} = 400\text{ mm}$ sebelum ditambah margin jarak keselamatan fisik $C$ [S4, Bag. 5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tekan tombol E-Stop saat konveyor berkecepatan penuh dan rekam waktu hingga gerak berhenti total menggunakan sensor/osiloskop. 2. Lakukan simulasi satu kontaktor macet tertutup untuk memastikan sirkuit EDM menolak reset. 3. Bandingkan jarak henti terukur dengan posisi batas pagar/light curtain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian pada beban penuh menghasilkan waktu respons total $T = 0{,}25\text{ s}$ ($S_0 = 400\text{ mm}$); tim memastikan light curtain dipasang jauh di luar $S_0 + C$. Latihan: apa yang harus dilakukan bila saat uji simulasi las kontak K1 mesin masih bisa di-reset? (Kunci: hentikan rilis mesin dan perbaiki pengkabelan/tipe force-guided contact pada sirkuit EDM hingga reset terkunci).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penerbitan sertifikat SIL/PL formal (rujuk Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 7B–7D.</p>
  <h4>Kesalahan umum</h4><p>Menguji E-Stop hanya dalam kondisi mesin diam atau tanpa beban produk penuh.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan temuan kegagalan intermiten akibat voltage sag saat start motor</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan penemuan, perbaikan, dan verifikasi ulang masalah penurunan tegangan panel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri penyebab reset acak PLC/MCU dan membuktikan keefektifan perbaikan hardware/BOD.</p>
  <h4>Poin bahasan</h4><p>Inrush current; voltage sag rail 24 V; kapasitor penyangga; BOD reset terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi berlapis: penguatan catu daya (atau soft-starter motor), pemisahan rail kontrol dari beban induktif, dan pengaktifan hardware BOD [S5, Bab 3; S6, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tangkap penurunan tegangan rail 24 V menggunakan osiloskop trigger saat motor konveyor mulai berputar. 2. Terapkan koreksi (misal pisahkan suplai kontrol dengan dioda OR-ing dan kapasitor penyangga + aktifkan BOD). 3. Ulangi skenario start-stop 50 kali berurutan pada suhu tinggi dan pastikan 0 reset acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rekaman osiloskop menunjukkan tegangan 24 V turun ke 16,5 V selama 40 ms saat start; penambahan modul penyangga dan pemisahan suplai menjaga rail kontrol stabil di atas 22 V. Latihan: sebutkan dua dokumen yang harus diperbarui setelah perbaikan ini lulus uji ulang (Kunci: tiket anomali/defect tracker dan lembar DFMEA mode gagal catu daya).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi pemecahan masalah terintegrasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 13C dan 13E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan jeda waktu acak di kode perangkat lunak tanpa memperbaiki penurunan tegangan fisik di panel.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan paket dokumen bukti uji dan daftar periksa kesiapan pilot produksi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh bukti verifikasi ke dalam satu paket peninjauan akhir yang siap diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan akhir dossier teknis internal sebelum melangkah ke pilot produksi.</p>
  <h4>Poin bahasan</h4><p>Paket bukti pilot; RTM 100% terpetakan; 0 AP High terbuka; catatan risiko residual; arsip revisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat keluar kesiapan pilot: 0 cacat Kritis terbuka, seluruh baris AP High memiliki bukti verifikasi atau persetujuan risiko residual resmi, serta cakupan RTM mendekati/mencapai 100% [S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun satu halaman indeks berisi tautan ke DFMEA lintas-domain, laporan HIL/E-Stop, laporan ESS, dan daftar anomali yang sudah ditutup. 2. Pastikan seluruh berkas merujuk satu baseline versi HW/FW yang sama. 3. Sahkan kesiapan pilot produksi bersama perwakilan ME, EE, FW, uji, dan manajemen teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: indeks paket `PILOT-PACK-PKG01` mencatat cakupan RTM 46/50 (92,0%) pada revisi sebelumnya yang ditutup hingga 50/50 (100%) setelah laporan uji ESS dan E-Stop final ditautkan. Latihan: sebutkan satu hal penting yang tidak boleh hilang dari daftar periksa sebelum mesin dikirim untuk uji lapangan pelanggan (Kunci: status verifikasi fungsi keselamatan E-Stop/EDM serta daftar batasan operasi tertulis bagi operator).</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan rangkaian 19 bab Blueprint Buku 56.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh bab dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke pilot produksi dengan membawa dokumen versi campur antara papan prototipe lama dan firmware baru.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan perbandingan hasil dan pelajaran penutup lintas 19 bab</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah keterkaitan DFMEA, HIL, ESS, E-Stop, dan RTM pada kedua studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan seluruh metode Buku 56 menjadi satu alur kerja keandalan sistem mekatronik.</p>
  <h4>Poin bahasan</h4><p>DFMEA lintas-domain; HIL fault injection; ESS Arrhenius; rantai E-Stop; bidirectional RTM.</p>
  <h4>Definisi &amp; notasi</h4><p>Keberhasilan desain andal terukur dari turunnya risiko AP High terbuka hingga 0 dan terverifikasinya cakupan RTM 100% pada bukti uji nyata [S1, Bab 2; S4, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan DFMEA lintas-domain untuk memetakan risiko antarmuka sejak tahap desain konsep. 2. Verifikasi risiko prioritas melalui pengujian HIL/FIU, rantai E-Stop, dan ESS sesuai mekanisme gagalnya. 3. Tutup siklus melalui RTM dua arah dan pembaruan dokumen setiap ada temuan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Studi Kasus 1 fokus utama ada pada HIL dan FDT/FRT aktuator, sedangkan pada Studi Kasus 2 fokus ada pada ESS termal, E-Stop, dan perbaikan voltage sag. Latihan: sebutkan urutan logis tiga pilar utama Buku 56 dari desain hingga rilis (Kunci: identifikasi risiko lewat DFMEA lintas-domain, verifikasi fisik lewat HIL/ESS/E-Stop, dan penguncian bukti lewat RTM serta dokumentasi auditabel).</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan Buku 56 secara utuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk melanjutkan ke pengujian sistem dan integrasi lanjut pada seri berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan masing-masing metode secara terpisah tanpa menghubungkannya lewat ID ketertelusuran bersama.</p>
  </details>
</details>
