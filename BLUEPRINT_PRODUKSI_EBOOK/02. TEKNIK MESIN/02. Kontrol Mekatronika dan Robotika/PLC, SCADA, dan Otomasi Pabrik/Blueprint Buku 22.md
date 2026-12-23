<h1>Pagar Pelindung Digital: Keselamatan Mesin dan Keamanan Siber OT</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas keselamatan mesin tingkat pengantar (tombol henti darurat E-Stop, <em>guard interlock</em> dan <em>guard locking</em>, <em>enabling device</em>, kendali dua tangan, proteksi kehadiran, prinsip <em>fail-safe</em>, dan hierarki pengendalian risiko), pengantar <em>functional safety</em> — <em>Performance Level</em> (PL) menurut ISO 13849-1:2023 dan <em>Safety Integrity Level</em> (SIL) menurut IEC 62061:2021+AMD1:2024+AMD2:2026 — sebagai pemilik topik keselamatan mesin dan keselamatan fungsional di cabang Kontrol Mekatronika dan Robotika, serta keamanan siber sistem kontrol industri (OT) menurut seri IEC 62443 dan panduan NIST SP 800-82 Rev. 3 (2023): segmentasi jaringan (zona dan <em>conduit</em>), kontrol akses, <em>hardening</em> PLC/SCADA, manajemen <em>patch</em> dan MOC, pemantauan anomali pasif, serta respons insiden dasar. Buku ini <strong>TIDAK</strong> membahas desain keselamatan mesin lengkap dan penilaian risiko K3 menyeluruh (milik rumpun K3 dan Ergonomi Industri di cabang Rekayasa Terapan dan Keandalan), <strong>TIDAK</strong> membahas keamanan jaringan komputer umum dan kriptografi mendalam (milik cabang Jaringan Komputer dan Keamanan Siber di bidang 08 ILMU KOMPUTER), dan <strong>TIDAK</strong> membahas keselamatan sistem hidrolik/pneumatik secara mendalam (milik Buku 12 pada rumpun Hidrolik, Pneumatik, dan Daya Fluida).</p>

<details>
<summary><h2>Bab 1: Peta Risiko Mesin Industri dan Prinsip Dasar Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan kedudukan keselamatan mesin dan keamanan siber OT dalam arsitektur otomasi pabrik, memperkenalkan hierarki pengendalian risiko menurut ISO 12100:2010, serta menegaskan batas cakupan buku terhadap disiplin K3 lengkap, daya fluida, dan keamanan jaringan IT.</p>
  <details>
  <summary><h3>A. Kedudukan Keselamatan Mesin dan Keamanan Siber OT dalam Otomasi Pabrik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara fungsi kontrol produksi (PLC/SCADA), fungsi keselamatan fungsional (SRP/CS/SCS), dan perlindungan siber OT agar pembaca memahami alasan keduanya harus dirancang saling menopang sejak tahap spesifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi keselamatan mesin pada sel manufaktur terotomasi; perbedaan tujuan antara kontrol proses standar (BPCS), sistem keselamatan, dan keamanan siber OT; dampak kegagalan siber yang melumpuhkan fungsi proteksi fisik; peta isi dua puluh bab buku ini dan keterhubungannya dengan rumpun PLC/SCADA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BPCS (Basic Process Control System) adalah sistem kontrol produksi reguler; SRP/CS (Safety-Related Part of a Control System) menurut ISO 13849-1 (2023) adalah bagian sistem kontrol yang merespons sinyal terkait keselamatan; OT (Operational Technology) mencakup perangkat keras dan lunak pemantau serta pengendali proses fisik (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan tiga lapis arsitektur pabrik: (1) identifikasi aset produksi dan energi berbahaya pada sel mesin; (2) pisahkan jalur sinyal kontrol reguler, fungsi keselamatan, dan komunikasi supervisori; (3) tandai titik temu yang berpotensi menjadi vektor gangguan fisik maupun siber sesuai prinsip pemisahan tanggung jawab (IEC, 2019).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel robot pengelasan menggunakan PLC reguler untuk urutan pengelasan, <em>Safety PLC</em> untuk penghentian saat pagar dibuka, dan HMI untuk pemantauan produksi. Latihan: gambar diagram blok tiga lapis untuk konveyor pengemasan dengan dua tombol henti darurat, satu sensor pintu, dan tautan Ethernet menuju server SCADA.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membangun peta konseptual lintas sistem untuk konteks otomasi pabrik. Pembahasan detail arsitektur layar HMI, <em>alarm</em>, dan <em>historian</em> merupakan cakupan Buku 21; prosedur komisioning dan pencarian gangguan sistem berada di Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh bab buku ini dan terhubung langsung ke Bab 1.B mengenai hierarki pengendalian serta Bab 12 mengenai titik temu ancaman siber OT dan keselamatan mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap PLC reguler berkinerja tinggi otomatis layak menjalankan fungsi keselamatan tanpa sertifikasi dan arsitektur yang sesuai, atau memperlakukan keamanan siber OT sekadar urusan departemen TI.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki Pengendalian Risiko Tiga Langkah menurut ISO 12100</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan strategi mitigasi bahaya mesin dari desain yang aman secara inheren, pengamanan fisik dan sistem kontrol, hingga informasi penggunaan dan prosedur kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian bahaya (<em>hazard</em>), situasi berbahaya, dan kejadian berbahaya; Langkah 1 desain aman secara inheren (<em>inherently safe design</em>); Langkah 2 <em>safeguarding</em> dan tindakan protektif komplementer; Langkah 3 informasi untuk penggunaan (manual, label peringatan, pelatihan); alasan pengaman elektrik tidak boleh menggantikan eliminasi bahaya mekanis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Risiko dalam ISO 12100 (2010) adalah kombinasi antara tingkat keparahan bahaya (<em>severity of harm</em>) dan probabilitas terjadinya bahaya tersebut (<em>probability of occurrence of harm</em>). <em>Safeguarding</em> mencakup pelindung fisik (<em>guard</em>) dan perangkat protektif (<em>protective device</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur iteratif tiga langkah pengurangan risiko: Langkah 1—hilangkan atau perkecil energi berbahaya (gaya, kecepatan, sudut tajam); Langkah 2—tambahkan pelindung tetap, <em>guard interlock</em>, tirai cahaya, dan fungsi keselamatan SRP/CS untuk risiko tersisa; Langkah 3—cantumkan instruksi kerja aman, prosedur <em>lockout/tagout</em>, dan APD untuk risiko residual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin pemotong kertas industri, mengganti sudut tajam mekanisme luar dengan penutup membulat adalah Langkah 1; memasang kendali dua tangan dan tirai cahaya adalah Langkah 2; menempelkan tanda bahaya jepit dan kewajiban sarung tangan khusus perawatan adalah Langkah 3. Latihan: klasifikasikan lima tindakan mitigasi pada mesin <em>press</em> mekanik ke dalam tiga langkah tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip hierarki sebagai pintu masuk ke desain fungsi keselamatan. Pelaksanaan penilaian risiko K3 lengkap, ergonomi tempat kerja, dan regulasi ketenagakerjaan menyeluruh dibahas pada rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada konteks risiko Bab 1.A dan menjadi landasan bagi Bab 2 (prinsip <em>fail-safe</em>), Bab 4 (pelindung ber-<em>interlock</em>), serta Bab 7 (penyusunan SRS dari risiko tersisa).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasang tombol E-Stop atau stiker peringatan tanpa lebih dulu mengevaluasi apakah energi berbahaya dapat dikurangi atau ditutup dengan pelindung tetap.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Standar Keselamatan Mesin Tipe A, Tipe B, dan Tipe C</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan cakupan standar keselamatan mesin Tipe A, B1, B2, dan C agar pembaca tahu rujukan normatif mana yang harus diprioritaskan saat merancang atau mengaudit sel otomasi.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur piramida standar menurut ISO 12100 (2010); peran standar Tipe A (dasar umum); perbedaan standar Tipe B1 (aspek keselamatan tertentu seperti jarak aman dan PL) dan Tipe B2 (perangkat pengaman seperti E-Stop dan <em>interlock</em>); kekuatan standar Tipe C untuk jenis mesin spesifik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar Tipe A berlaku untuk semua mesin (misalnya ISO 12100:2010); Tipe B1 membahas aspek seperti SRP/CS (ISO 13849-1:2023, IEC 62061:2021); Tipe B2 membahas perangkat seperti ISO 13850 (2015) dan ISO 14119 (2024); Tipe C mengatur mesin spesifik seperti robot industri atau mesin <em>press</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penelusuran rujukan normatif: (1) periksa apakah tersedia standar Tipe C untuk tipe mesin yang dikaji; (2) jika tersedia dan berbeda dari Tipe B, utamakan persyaratan Tipe C; (3) gunakan Tipe B1/B2 untuk mengisi aspek teknis yang tidak dirinci Tipe C; (4) kembali ke prinsip umum Tipe A bila belum ada standar khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat merancang sistem kendali pengaman untuk mesin cetak injeksi baru, insinyur mengacu pada standar Tipe C mesin tersebut, lalu menerapkan ISO 13849-1:2023 untuk verifikasi PL dan ISO 14119:2024 untuk pemilihan <em>interlock</em> pintu. Latihan: susun daftar rujukan Tipe A, B1, dan B2 untuk stasiun pengisian botol otomatis.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan standar keselamatan mesin elektrik/elektronik/kontrol dan tidak membahas kode bejana tekan, keselamatan bangunan pabrik, atau kode instalasi listrik gedung tegangan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan peta regulasi yang dirujuk ulang secara spesifik di Bab 3 (ISO 13850), Bab 4 (ISO 14119), Bab 8 (ISO 13849-1), dan Bab 9 (IEC 62061).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan edisi standar lama yang telah dicabut tanpa memeriksa tanggal transisi harmonisasi, misalnya masih memakai ISO 14119:2013 padahal edisi 2024 telah berlaku.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan Keselamatan Fungsional dan Keamanan Siber OT (IEC TR 63074)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana insiden keamanan siber dapat mengganggu integritas fungsi keselamatan serta memperkenalkan kerangka dasar pertimbangan keamanan pada sistem kendali keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>safety–security co-engineering</em>; perbedaan ancaman acak/sistematis (keselamatan) vs ancaman disengaja (keamanan siber); peran IEC TR 63074 (2019) sebagai jembatan konseptual; contoh skenario serangan siber yang memengaruhi <em>interlock</em> atau parameter keselamatan; kebutuhan koordinasi antara insinyur keselamatan dan tim keamanan OT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Functional safety</em> berfokus pada kebebasan dari risiko tak dapat diterima akibat kegagalan fungsional acak maupun sistematis; <em>OT security</em> melindungi aset kontrol dari gangguan disengaja atau tidak disengaja yang menargetkan integritas, ketersediaan, dan kerahasiaan (IEC, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis keterkaitan awal: (1) daftar semua fungsi keselamatan yang memiliki antarmuka digital, port pemrograman, atau koneksi jaringan; (2) nilai apakah gangguan siber dapat menonaktifkan, menunda, atau memalsukan fungsi tersebut; (3) tentukan apakah diperlukan tindakan keamanan tambahan berdasarkan IEC 62443 untuk menjaga asumsi keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang penyerang memperoleh akses ke perangkat lunak konfigurasi <em>Safety PLC</em> melalui laptop pemeliharaan terinfeksi dan mengubah nilai waktu tunda penguncian pintu pengaman. Latihan: identifikasi tiga titik masuk digital pada sel mesin yang dapat memengaruhi validitas fungsi E-Stop atau <em>guard interlock</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci metodologi zona, <em>conduit</em>, SL-T, dan kontrol teknis siber OT disimpan untuk Bab 13 hingga Bab 19. Subbab ini berfokus pada kerangka konseptual keterkaitan keselamatan dan keamanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bagian I–II (keselamatan mesin &amp; <em>functional safety</em>) dengan Bagian III (keamanan siber OT), terutama Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan sistem keselamatan otomatis kebal dari serangan siber semata karena menggunakan perangkat keras bersertifikat SIL/PL.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Teknis dan Antarmuka dengan Disiplin Terkait</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan batasan materi yang menjadi tanggung jawab insinyur otomasi dalam buku ini sekaligus menunjukkan kapan harus berkolaborasi dengan ahli K3, daya fluida, dan jaringan IT.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan kewenangan antara desain fungsi keselamatan kontrol (cakupan buku ini) dan penilaian risiko ergonomi/K3 menyeluruh; pemisahan keselamatan hidrolik/pneumatik (Buku 12 rumpun daya fluida); batas pembahasan keamanan jaringan umum dan kriptografi mendalam (bidang Ilmu Komputer); daftar dokumen serah terima antar-disiplin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Antarmuka disiplin (<em>cross-discipline interface</em>) adalah batas tanggung jawab teknis di mana parameter masukan/keluaran dipertukarkan—misalnya nilai PLr yang diterima dari tim K3 atau batas tekanan aman yang disuplai oleh tim hidrolik (ISO, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi serah terima lintas disiplin: (1) pastikan tabel bahaya dan kebutuhan pengurangan risiko diterima dari tim K3; (2) dokumentasikan asumsi energi fluida dari tim mekanik/hidrolik; (3) kunci spesifikasi konektivitas ke jaringan pabrik bersama tim IT/OT sebelum pengadaan perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat merancang <em>clamping</em> hidrolik dengan pengaman pintu elektrik, insinyur otomasi memverifikasi sinyal <em>interlock</em> ke katup solenoida keselamatan, sementara penentuan ukuran akumulator dan katup pelepas tekanan tetap ditangani tim daya fluida. Latihan: buat matriks RACI sederhana untuk empat peran (K3, Mekanik/Fluida, Otomasi/OT, IT) pada proyek modifikasi mesin pengemas.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini secara eksplisit mengecualikan perancangan sirkuit hidrolik/pneumatik keselamatan, kalkulasi struktur pelindung baja, serta teori algoritma kriptografi asimetris yang berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup peta orientasi Bab 1 dan mengarahkan pembaca langsung menuju prinsip fisik dan perangkat keras proteksi pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perubahan logika keselamatan atau topologi jaringan secara sepihak tanpa melibatkan pemilik risiko K3 atau tim daya fluida terkait.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Fail-Safe, Keadaan Aman, dan Arsitektur Perangkat Keras Proteksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konsep fail-safe secara rekayasa—termasuk de-energize-to-safe, pembukaan paksa (positive opening), pembedaan keadaan aman antar-aplikasi, serta komponen well-tried—sebagai fondasi sebelum mempelajari perangkat E-Stop dan guard interlock.</p>
  <details>
  <summary><h3>A. Konsep De-Energize-to-Safe dan Pengecualiannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan prinsip pemutusan energi (<em>de-energize-to-safe</em>) menghasilkan keadaan aman dan kapan prinsip <em>energize-to-safe</em> justru dibutuhkan pada proses industri tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>fail-safe</em> dan <em>de-energize-to-safe</em>; perilaku rangkaian saat kabel putus atau catu daya 24 V DC hilang; contoh beban yang aman saat kehilangan daya (motor konveyor, solenoida pegas-kembali); pengecualian kritis (rem penahan gravitasi, <em>magnetic chuck</em>, sistem pemadam kebakaran, atau pendingin reaktor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>De-energize-to-safe</em> adalah prinsip desain di mana hilangnya energi listrik memicu aktuator kembali ke posisi aman oleh gaya pasif seperti pegas; <em>energize-to-safe</em> membutuhkan pasokan energi untuk mencapai atau mempertahankan keselamatan (IEC, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji konsekuensi kehilangan daya: (1) identifikasi semua aktuator dan elemen pemegang beban; (2) simulasikan pemutusan tegangan kontrol 24 V DC secara tiba-tiba; (3) amati apakah gerakan gravitasi, inersia, atau energi tersimpan menimbulkan bahaya baru; (4) tambahkan rem mekanik <em>spring-applied</em> atau suplai daya cadangan bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumbu vertikal lengan robot menggunakan rem <em>fail-safe</em> yang mencengkeram secara mekanis saat daya listrik dilepas sehingga lengan tidak jatuh menimpa operator. Latihan: tentukan mode aman (<em>de-energize</em> atau <em>energize</em>) beserta alasannya untuk empat aktuator: pemanas ekstruder, <em>clamping</em> benda kerja berputar, kipas ekstraksi gas beracun, dan motor penggiling.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan analisis <em>fail-safe</em> pada sisi kendali elektrik dan antarmuka aktuator. Analisis kegagalan katup hidrolik/pneumatik secara mendalam dikembalikan ke Buku 12 rumpun daya fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hierarki Langkah 2 dari Bab 1.B dan mendasari rangkaian E-Stop pada Bab 3 serta <em>guard locking</em> pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap pemutusan listrik pasti aman tanpa memperhitungkan benda kerja yang terlempar dari <em>magnetic chuck</em> atau beban vertikal yang meluncur bebas.</p>
  </details>
  <details>
  <summary><h3>B. Kontak Normal Terbuka vs Tertutup dan Mekanisme Positive Opening</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kontak sakelar keselamatan yang tepat menggunakan logika <em>normally closed</em> (NC) dan mekanisme <em>positive opening</em> (IEC 60947-5-1) untuk mencegah kegagalan tak terdeteksi akibat pengelasan kontak.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan perilaku kontak NO (<em>normally open</em>) dan NC (<em>normally closed</em>) saat kabel putus; fenomena pengelasan kontak (<em>contact welding</em>) akibat arus kejut; definisi dan simbol panah dalam lingkaran untuk <em>direct/positive opening action</em> menurut IEC 60947-5-1; larangan menggunakan sensor <em>proximity</em> standar tunggal tanpa verifikasi fungsi keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Positive opening operation</em> adalah pemisahan mekanis kontak tertutup secara pasti sebagai akibat langsung dari gerakan aktuator sakelar tanpa mengandalkan pegas (IEC 60947-5-1, 2024). Kontak NC digunakan pada jalur pengamanan agar kondisi kabel putus terbaca sebagai permintaan berhenti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi sakelar keselamatan elektromekanis: (1) pastikan kontak utama bertipe NC dan diberi simbol panah dalam lingkaran; (2) periksa arus hubung pendek prospektif dan proteksi sekring agar tidak melampaui rating kontak; (3) rancang pemasangan mekanis yang memaksa aktuator mencapai posisi bukaan penuh saat pintu digerakkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sakelar limit biasa pada pintu konveyor dapat gagal dalam kondisi tertutup jika pegasnya patah; sakelar keselamatan berlabel <em>positive opening</em> memaksa jembatan kontak terbuka secara mekanis. Latihan: bandingkan respons sistem keselamatan jika kabel sinyal putus pada konfigurasi tombol E-Stop berkontak NO versus NC.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip kontak elektromekanis pada level perangkat pengaman mesin. Standar detail pembuatan internal sakelar oleh pabrikan di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat teknis untuk memahami konstruksi tombol E-Stop (Bab 3.A) dan sakelar pintu Tipe 1–2 (Bab 4.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tombol E-Stop menggunakan kontak NO karena merasa pemrogramannya lebih mudah, padahal kabel putus tidak akan memicu penghentian mesin.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Safe State dan Waktu Respons Keselamatan Total</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan keadaan aman (<em>safe state</em>) yang terukur untuk setiap fungsi keselamatan serta menghitung anggaran waktu respons total dari deteksi bahaya hingga gerak berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>Ragam definisi <em>safe state</em> (daya putus total, kecepatan aman terbatas, posisi tertahan mekanis); komponen waktu respons total: waktu deteksi sensor, waktu tunda input/filter, waktu siklus <em>Safety PLC</em>, waktu jatuh kontaktor/rem, dan waktu perlambatan mekanis (<em>stopping time</em>); dampak waktu tunda terhadap penempatan pengaman fisik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safe state</em> adalah kondisi mesin ketika tidak terdapat risiko tak dapat diterima bagi personel. Waktu respons total ($t_{total}$) dalam perhitungan jarak pengaman mencakup penjumlahan seluruh waktu tunda elektrik, logika, dan mekanik ($t_1 + t_2 + \dots$, ISO 13855, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$T_{total} = t_{sensor} + t_{in} + t_{logic} + t_{out} + t_{actuator} + t_{stop}$$. Prosedur: ukur $t_{stop}$ dengan <em>stopping time analyzer</em> pada beban terberat dan kecepatan maksimum; pastikan setiap komponen elektronik diambil dari nilai <em>worst-case</em> lembar data pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tirai cahaya memiliki $t_{sensor} = 14\text{ ms}$, <em>Safety PLC</em> + modul I/O $t_{in}+t_{logic}+t_{out} = 30\text{ ms}$, kontaktor keselamatan $t_{actuator} = 25\text{ ms}$, dan waktu berhenti motor $t_{stop} = 210\text{ ms}$, sehingga $T_{total} = 279\text{ ms}$. Latihan: hitung kenaikan $T_{total}$ jika <em>input debounce filter</em> dinaikkan dari 5 ms menjadi 50 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini memberikan kerangka anggaran waktu dasar untuk desain kontrol. Pengukuran langsung kurva pengereman menggunakan peralatan uji dinamis dan sertifikasi kalibrasi alat ukur dijelaskan di prosedur uji validasi Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung saat menghitung jarak aman minimum tirai cahaya dan pemindai laser (Bab 5.D) serta syarat <em>guard locking</em> (Bab 4.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai waktu siklus PLC 10 ms dalam perhitungan jarak aman dan melupakan waktu berhenti mekanis (<em>coast-down time</em>) yang jauh lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Kegagalan Tunggal dan Prinsip Redundansi Kanal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan arsitektur kanal tunggal dan kanal ganda (<em>dual-channel</em>) serta menjelaskan bagaimana deteksi gangguan silang mencegah kegagalan berbahaya yang tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian akumulasi gangguan (<em>fault accumulation</em>); konsekuensi kegagalan tunggal pada sistem kanal tunggal; konsep <em>dual-channel redundancy</em> dengan pemantauan diskrepansi waktu; manfaat <em>diversity</em> teknologi untuk mengurangi risiko kegagalan sebab bersama; konsep awal pemantauan <em>feedback loop</em> (EDM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi kegagalan perangkat keras ($HFT = N$) berarti sistem tetap dapat menjalankan fungsi keselamatan meski terjadi $N$ kegagalan berbahaya secara bersamaan (IEC, 2021). Sistem kanal ganda dengan deteksi silang memiliki $HFT = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kanal ganda: (1) periksa apakah kedua kanal terhubung secara independen ke terminal input terpisah; (2) tentukan jendela waktu diskrepansi maksimum ($t_{disc}$, lazimnya 100–500 ms untuk tombol/pintu); (3) pastikan jika satu kanal gagal terbuka atau tetap tertutup, sistem mengunci keadaan aman dan menolak reset hingga diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu pengaman dilengkapi dua kontak NC independen menuju dua input <em>Safety PLC</em> dengan catu pulsa uji (<em>test pulse</em>) berbeda agar hubung singkat antar-kabel langsung terdeteksi. Latihan: gambar skema sederhana dua kontaktor keselamatan seri dengan kontak bantu NC terhubung ke input EDM (<em>External Device Monitoring</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi probabilitas kegagalan ($PFH$, $MTTF_D$, $DC_{avg}$, dan skor CCF) dibahas secara khusus pada Bab 8 dan Bab 9, bukan pada pengantar arsitektur ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani perangkat keras dasar Bab 2 menuju kategori arsitektur ISO 13849-1 (Bab 8.B) dan konsep <em>HFT</em> IEC 62061 (Bab 9.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua sakelar pintu secara paralel ke satu input PLC lalu mengira sistem sudah memenuhi redundansi kanal ganda.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Well-Tried Components dan Pengecualian Gangguan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kriteria komponen teruji (<em>well-tried components</em>) dan syarat ketat sebelum insinyur diizinkan menerapkan pengecualian gangguan (<em>fault exclusion</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian komponen <em>well-tried</em> menurut ISO 13849-1 (2023) (misalnya penggunaan ekstensif di aplikasi sejenis atau kepatuhan standar produk spesifik); prinsip <em>fault exclusion</em> pada kegagalan mekanis atau elektrik yang sangat kecil kemungkinannya; contoh valid (patah poros berlebih dimensi) vs tidak valid (kabel tidak akan pernah terjepit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Well-tried component</em> adalah komponen yang telah digunakan luas dengan hasil andal atau dibuat sesuai prinsip yang meminimalkan kegagalan terkait keselamatan (ISO, 2023). <em>Fault exclusion</em> adalah keputusan terdokumentasi bahwa mode kegagalan tertentu dianggap tidak terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan pengecualian gangguan: (1) pastikan mode kegagalan yang dikecualikan tercantum eksplisit pada standar relevan (misalnya tabel pengecualian gangguan ISO 13849-2); (2) verifikasi kondisi lingkungan, beban mekanik, dan suhu berada jauh di bawah batas rating; (3) catat justifikasi teknis dalam dokumen validasi keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>short circuit</em> antar-kabel 24 V DC di dalam satu panel dapat dikecualikan hanya jika kabel terlindungi penuh dalam saluran terpisah (<em>protected wiring</em>) sesuai standar; kabel di luar panel tanpa pelindung logam tidak boleh memakai pengecualian ini. Latihan: evaluasi apakah alasan 'relai kami merek terkenal sehingga kontaknya tidak akan pernah menempel' sah sebagai <em>fault exclusion</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan konsep rekayasa kontrol dan pengkabelan. Pengecualian gangguan khusus struktur baja mesin dan komponen hidrolik mengikuti standar masing-masing di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong analisis keandalan komponen pada Bab 8.C dan menjadi syarat saat memeriksa validitas <em>fault masking</em> serta rekaman validasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecualikan kemungkinan hubung singkat kabel sinyal hanya demi menghemat satu kanal input tanpa pemasangan pelindung kabel terstandar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Henti Darurat (E-Stop): Desain, Kategori Henti, dan Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persyaratan fungsional tombol henti darurat berdasarkan ISO 13850:2015 serta kategori henti 0, 1, dan 2 menurut IEC 60204-1:2016+AMD1:2021, termasuk penataan span of control, reset manual, dan pengkabelan ke relai atau PLC keselamatan.</p>
  <details>
  <summary><h3>A. Fungsi Komplementer dan Persyaratan Perangkat E-Stop (ISO 13850)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang fungsi henti darurat sebagai langkah protektif komplementer yang dapat dipicu dalam satu tindakan manusia tunggal sesuai persyaratan ISO 13850:2015.</p>
  <h4>Poin bahasan</h4>
  <p>Status E-Stop sebagai tindakan komplementer—bukan pengganti <em>guard</em> atau perangkat proteksi kehadiran; karakteristik fisik aktuator jamur merah dengan latar kuning; prinsip <em>direct opening action</em> dan tahan terhadap pembatalan tidak sengaja; syarat <em>latching</em> mekanis hingga dilepas secara sengaja; mesin yang dikecualikan (perkakas genggam tertentu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Emergency stop function</em> adalah fungsi yang dimaksudkan untuk mencegah atau mengurangi bahaya yang sedang atau akan terjadi terhadap manusia, mesin, atau pekerjaan dalam proses, yang diprakarsai oleh satu tindakan manusia tunggal (ISO 13850, 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kesesuaian tombol E-Stop: (1) periksa warna aktuator merah dengan latar belakang kuning berkontras tinggi; (2) pastikan mekanisme <em>latching</em> aktif sebelum kontak terbuka sepenuhnya (<em>self-latching</em>); (3) uji bahwa aksi melepaskan (<em>pull/twist-to-release</em>) tidak otomatis menghidupkan kembali mesin; (4) pastikan E-Stop memiliki prioritas lebih tinggi daripada semua perintah operasi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini pengemasan otomatis, menekan tombol E-Stop di panel utama harus langsung memutus gerak motor konveyor dan <em>sealer</em>, serta lampu indikator bahaya menyala hingga tombol diputar lepas dan tombol <em>Reset</em> biru ditekan. Latihan: periksa lima foto/ilustrasi panel operator hipotetis dan identifikasi pelanggaran terhadap syarat bentuk, warna, atau penghalang (<em>protective shroud</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan E-Stop elektrik dan terhubung kontrol mesin. E-Stop pada perangkat genggam nirkabel (<em>cableless control</em>) mengikuti IEC 62745 di luar lingkup dasar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan mekanisme <em>positive opening</em> (Bab 2.B) dan berlanjut ke pemilihan kategori henti (Bab 3.B) serta pengkabelan ke <em>Safety PLC</em> (Bab 3.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang selubung pelindung (<em>shroud</em>) di sekeliling tombol E-Stop yang terlalu tinggi sehingga menghambat operator memukul tombol saat panik.</p>
  </details>
  <details>
  <summary><h3>B. Kategori Henti 0, 1, dan 2 menurut IEC 60204-1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih kategori henti yang paling aman dan sesuai antara pemutusan daya langsung (Kategori 0), henti terkendali diikuti pemutusan daya (Kategori 1), atau henti terkendali dengan daya tetap tersambung (Kategori 2).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi teknis Kategori 0 (<em>uncontrolled stop</em>—pemutusan daya langsung ke aktuator); Kategori 1 (<em>controlled stop</em>—perlambatan aktif oleh <em>drive</em>/rem lalu daya diputus total); Kategori 2 (<em>controlled stop</em> dengan daya tetap tersedia pada aktuator); aturan wajib bahwa fungsi E-Stop hanya boleh menggunakan Kategori 0 atau Kategori 1 (ISO 13850, 2015).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut IEC 60204-1 (2016), <em>Stop Category 0</em> adalah pemutusan daya segera ke aktuator mesin; <em>Stop Category 1</em> adalah pemberhentian terkendali diikuti pemutusan daya setelah gerak berhenti; <em>Stop Category 2</em> mempertahankan daya pada aktuator setelah berhenti dan tidak sah untuk E-Stop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan kategori henti E-Stop: (1) ukur waktu berhenti bebas (<em>coast-down</em>) vs pengereman aktif (<em>ramp-down</em>); (2) jika pemutusan daya langsung menghasilkan waktu henti singkat tanpa menimbulkan bahaya tambahan, pilih Kategori 0; (3) jika inersia spindel besar membuat <em>coast-down</em> lambat atau berbahaya, pilih Kategori 1 dengan waktu tunda aman (<em>safe timer</em>) sebelum kontaktor/STO memutus daya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>centrifuge</em> atau gergaji bundar berinersia tinggi memakai Kategori 1 agar penggerak VFD melakukan <em>dynamic braking</em> hingga kecepatan nol dalam 2 detik sebelum kontaktor utama terbuka, karena Kategori 0 justru membiarkan bilah berputar bebas 25 detik. Latihan: tentukan kategori henti yang tepat untuk konveyor botol ringan, <em>spindle</em> mesin CNC kecepatan tinggi, dan robot kolaboratif dalam mode siaga.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pemilihan kategori henti pada sisi kontrol dan penggerak listrik. Perancangan resistan pengereman dan termal VFD dibahas di bidang Kelistrikan (04).</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan spesifikasi keluaran rangkaian daya pada Bab 6.B (<em>Safe Torque Off</em>) dan menjadi parameter wajib dalam SRS pada Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Kategori 2 pada tombol E-Stop karena operator ingin mesin lebih cepat dinyalakan ulang, padahal hal itu melanggar ISO 13850:2015.</p>
  </details>
  <details>
  <summary><h3>C. Span of Control, Zonasi E-Stop, dan Pengelompokan Tombol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang cakupan kendali (<em>span of control</em>) setiap tombol E-Stop pada lini produksi panjang agar tombol berhenti selalu berada dalam jangkauan operator dan tidak memicu kebingungan zona.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian <em>span of control</em> dalam ISO 13850 (2015); dilema E-Stop satu zona seluruh pabrik vs multi-zona independen; aturan penempatan tombol di stasiun operator, titik masuk, dan sisi belakang mesin; penggunaan tombol E-Stop <em>cable-pull</em> (tali tarik) pada konveyor panjang; penandaan batas zona yang jelas saat ada lebih dari satu zona.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Span of control</em> adalah bagian tertentu dari mesin atau instalasi yang berada di bawah kendali perangkat E-Stop spesifik (ISO 13850, 2015). Tombol <em>cable-pull</em> adalah perangkat E-Stop linier yang dapat dipicu dari titik mana pun di sepanjang tali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penataan zona E-Stop: (1) bagi lini panjang hanya jika area berbahaya antar-zona benar-benar terpisah secara fisik sehingga tidak menimbulkan risiko baru di batas sambungan; (2) pastikan setiap tombol memengaruhi seluruh area yang terlihat dari lokasi tombol tersebut; (3) jika E-Stop dapat dilepas sementara (<em>portable teach pendant</em>), terapkan indikator visual jelas untuk status aktif/nonaktifnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konveyor distribusi sepanjang 40 meter menggunakan dua sakelar <em>cable-pull</em> di sepanjang rangka sehingga pekerja di titik mana pun dapat segera menghentikan jalur tanpa berlari ke panel ujung. Latihan: evaluasilah risiko menempatkan dua tombol E-Stop berdekatan di satu platform yang satu menghentikan Pengisian dan yang satu menghentikan Penutupan Botol tanpa label zona.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata letak ergonomi jalur evakuasi pabrik secara umum merupakan wilayah K3 dan keselamatan bangunan; subbab ini fokus pada zonasi fungsi kontrol E-Stop.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan pemetaan zona <em>guard</em> (Bab 4.A) dan desain jaringan komunikasi keselamatan antar-panel pada Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tombol E-Stop yang hanya menghentikan satu modul kecil sementara konveyor pengumpan di dekatnya terus mendorong produk ke area bahaya.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Reset Manual, Deteksi Tepi, dan Pencegahan Restart Otomatis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang logika reset E-Stop yang aman sehingga pelepasan tombol atau pemulihan listrik tidak pernah memicu mesin bergerak kembali secara tak terduga.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan dua langkah pemulihan (melepas aktuator <em>latch</em> lalu menekan tombol <em>Reset</em> terpisah); perbedaan <em>monitored manual reset</em> (deteksi tepi turun/naik <em>trailing edge</em>) vs <em>automatic reset</em>; penempatan tombol <em>Reset</em> dengan pandangan jelas ke area berbahaya; hubungan dengan pencegahan <em>unexpected start-up</em> (ISO 14118, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Monitored manual reset</em> memastikan relai atau blok fungsi keselamatan memverifikasi transisi sinyal tombol <em>Reset</em> dari $0 \rightarrow 1 \rightarrow 0$ (deteksi tepi) sehingga tombol <em>Reset</em> yang macet tertutup tidak menyebabkan <em>restart</em> otomatis (ISO, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur logika pemulihan aman: (1) periksa semua input E-Stop bernilai <code>TRUE</code> (kontak NC tertutup); (2) verifikasi sinyal umpan balik kontaktor (EDM) bernilai <code>TRUE</code> (kontaktor benar-benar telah membuka); (3) tunggu pulsa tepi sah dari tombol <em>Reset</em> manual berlabel biru/putih; (4) izinkan status <em>Safe Ready</em> tanpa langsung menyalakan perintah <em>Start</em> produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat teknisi memutar lepas tombol E-Stop yang tadi ditekan, lampu biru <em>Reset</em> mulai berkedip. Jika teknisi menahan tombol <em>Reset</em> dengan selotip, blok fungsi keselamatan mendeteksi durasi tekan tidak wajar dan menolak mengaktifkan ulang kontaktor. Latihan: gambar <em>state diagram</em> empat kondisi (<code>NORMAL</code>, <code>ESTOP_ACTIVE</code>, <code>WAIT_RESET</code>, <code>FAULT_LOCKOUT</code>) untuk rangkaian E-Stop.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan logika reset elektrik pada kontrol mesin. Prosedur isolasi energi mekanis/LOTO untuk perawatan di dalam ruang mesin dirujuk ke Bab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi fungsi <em>reset</em> pada perangkat <em>guard interlock</em> (Bab 4) dan implementasi blok fungsi keselamatan standar pada Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pelepasan tombol E-Stop langsung ke perintah <em>Start</em> konveyor atau menempatkan tombol <em>Reset</em> di balik tembok tanpa garis pandang ke zona berbahaya.</p>
  </details>
  <details>
  <summary><h3>E. Skema Pengkabelan E-Stop ke Relai Keselamatan dan Modul Input Safety PLC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun skema pengkabelan E-Stop kanal ganda dengan deteksi hubung singkat silang menuju relai keselamatan konvensional maupun modul input <em>Safety PLC</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Pengkabelan seri beberapa tombol E-Stop vs pengkabelan bintang individu (<em>individual wiring</em>); mekanisme <em>test pulse</em> (pulsa uji) OSSD/dinamis untuk mendeteksi <em>cross-fault</em> antar-kabel; sambungan umpan balik kontaktor eksternal (EDM); penandaan kabel dan pemisahan jalur <em>power</em> dari jalur sinyal keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-fault</em> adalah hubung singkat antara dua konduktor kanal berbeda dalam satu rangkaian keselamatan. <em>Test pulse</em> adalah pulsa pemutus mikrodetik–milidetik dari sumber output uji untuk memverifikasi integritas kabel input secara kontinu (IEC, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi skema kabel: (1) pastikan Kanal 1 diberi suplai pulsa <code>T0</code> dan Kanal 2 diberi <code>T1</code> (berbeda fase); (2) pastikan hubung singkat antara Kanal 1 dan Kanal 2 memicu status <em>fault</em> dan mematikan keluaran; (3) batasi impedansi/resistansi seri dan kapasitansi kabel agar tidak melebihi batas spesifikasi <em>test pulse</em> pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat tombol E-Stop di satu lini masing-masing ditarik kabel terpisah menuju terminal input <em>Safety PLC</em> agar lokasi tombol yang tertekan langsung tampil di layar HMI tanpa mengorbankan integritas deteksi <em>cross-fault</em>. Latihan: gambarkan jalur <em>test pulse</em> dan temukan dampak jika teknisi tidak sengaja menyatukan kabel Kanal 1 dari dua tombol berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan perangkat lunak <em>Safety PLC</em> dan perbandingan mendalam dengan relai keselamatan disajikan di Bab 10. Kalkulasi tegangan jatuh kabel jarak jauh mengikuti praktik instalasi listrik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri bahasan khusus E-Stop dan menyiapkan pembaca memasuki konsep <em>guard interlocking</em> serta fenomena <em>fault masking</em> pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan empat tombol E-Stop dengan satu catu 24 V DC statis biasa saat <em>cross-fault</em> harus terdeteksi untuk mencapai kategori arsitektur tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengaman Pintu (Guard Interlocking) dan Perangkat Pengunci Pelindung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pelindung fisik serta perangkat interlocking dan guard locking berdasarkan edisi terbaru ISO 14119:2024—termasuk klasifikasi Tipe 1–5, pencegahan defeat/manipulasi, analisis fault masking (Annex J), dan sistem trapped key (Annex K).</p>
  <details>
  <summary><h3>A. Pelindung Tetap, Pelindung Bergerak, dan Kriteria Pemakaian Interlock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara pelindung tetap (<em>fixed guard</em>) dan pelindung bergerak ber-<em>interlock</em> berdasarkan frekuensi akses operator dan kebutuhan perawatan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian pelindung tetap (<em>fixed guard</em>, ISO 14120, 2015) yang memerlukan perkakas untuk dibuka; kriteria pemilihan pelindung bergerak ber-<em>interlock</em> (frekuensi akses $\ge 1$ kali per <em>shift</em> atau sesuai kebutuhan proses); perbedaan <em>interlock without guard locking</em> vs <em>with guard locking</em>; syarat kekuatan mekanik dan celah aman terhadap titik bahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interlocking guard</em> adalah pelindung bergerak yang terhubung ke perangkat <em>interlock</em> sehingga fungsi berbahaya berhenti saat pelindung dibuka dan tidak dapat berjalan selama pelindung terbuka (ISO 14119, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan jenis pelindung: (1) gunakan <em>fixed guard</em> untuk akses jarang (misalnya perawatan tahunan); (2) gunakan <em>interlocking guard</em> tanpa pengunci bila waktu berhenti mesin lebih singkat dari waktu yang diperlukan manusia untuk menjangkau titik bahaya; (3) wajibkan <em>guard locking</em> jika waktu berhenti melebihi waktu akses tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu akses panel sabuk transmisi yang dibuka sebulan sekali memakai <em>fixed guard</em> dengan baut <em>captive</em>; pintu ruang pemuat robot yang dibuka tiap 10 menit memakai pintu geser ber-<em>interlock</em>. Latihan: pilih jenis pelindung optimal untuk lima titik akses mesin pengisian dan pengepakan otomatis berdasarkan frekuensi akses dan inersia gerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain ketahanan impak material polikarbonat/baja pelindung dan dimensi bukaan mekanis mengikuti ISO 14120 dan bukan fokus kontrol otomasi pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti hierarki Langkah 2 Bab 1.B dan mengarahkan langsung ke klasifikasi perangkat <em>interlock</em> Tipe 1–5 pada Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pintu ber-<em>interlock</em> tanpa pengunci pada mesin penggiling berinersia besar yang masih berputar 15 detik setelah pintu ditarik terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Perangkat Interlock Tipe 1 hingga Tipe 5 (ISO 14119:2024)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan lima tipe perangkat <em>interlocking</em> menurut ISO 14119:2024 berdasarkan prinsip penggerak (mekanis/non-kontak) dan tingkat pengkodean (<em>uncoded</em>, <em>low</em>, <em>medium</em>, <em>high</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Tipe 1: mekanis tak berkode (limit switch, cam); Tipe 2: mekanis berkode (aktuator lidah/kunci khusus); Tipe 3: non-kontak tak berkode (induktif, kapasitif, optik); Tipe 4: non-kontak berkode (magnetik berkode, RFID); Tipe 5: perangkat <em>trapped key interlocking</em> (terintegrasi baru dari ISO/TS 19837 ke edisi 2024); karakteristik level pengkodean.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 14119 (2024) mendefinisikan tingkat pengkodean: <em>low</em> (1–9 kode unik), <em>medium</em> (10–1000 kode unik), dan <em>high</em> ($>1000$ kode unik, misalnya sensor RFID unik yang dipasangkan satu-lawan-satu dengan aktuator).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi tipe <em>interlock</em>: (1) nilai lingkungan kerja (debu, semprotan air, getaran, toleransi kelonggaran pintu); (2) tentukan tingkat motivasi <em>defeat</em>; (3) pilih Tipe 4 <em>high coded</em> (RFID) bila manipulasi dengan magnet/kunci cadangan mudah terjadi; (4) pertimbangkan Tipe 5 bila urutan akses mekanis tanpa kabel ke zona luas diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini makanan yang disemprot air bertekanan (<em>washdown</em>) memilih sakelar RFID Tipe 4 <em>high coded</em> IP69K karena tidak memiliki celah mekanis yang menampung kotoran dan sangat sulit dipalsukan dengan magnet biasa. Latihan: bandingkan kelebihan dan kelemahan Tipe 2 vs Tipe 4 <em>high coded</em> pada pintu bergetar tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip kerja dan klasifikasi pemilihan. Rincian persyaratan uji internal pabrikan dan sertifikasi laboratorium berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan dasar pemilihan perangkat keras untuk pencegahan <em>defeat</em> (Bab 4.D), analisis <em>fault masking</em> (Bab 4.E), dan <em>trapped key</em> (Bab 4.F).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sakelar magnetik standar Tipe 3 yang dapat dengan mudah diakali oleh operator menggunakan magnet permanen dari gudang.</p>
  </details>
  <details>
  <summary><h3>C. Guard Locking: Prinsip Power-to-Lock vs Power-to-Unlock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih prinsip kerja penguncian pintu (<em>power-to-lock</em> vs <em>power-to-unlock</em>) dan cara memverifikasi kondisi berhenti aman sebelum mengizinkan pintu terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>power-to-unlock</em> (penguncian pegas, aman untuk keselamatan manusia saat daya mati) vs <em>power-to-lock</em> (penguncian solenoida, lazimnya hanya untuk perlindungan proses); pemantauan gaya tahan pengunci ($F_{Zh}$); teknik pelepasan pengunci (<em>zero-speed monitor</em>, <em>safe timer</em> berdasarkan <em>stopping time</em>); fitur <em>escape release</em> dari dalam ruang bahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Guard locking device</em> menahan pelindung dalam posisi tertutup selama bahaya belum hilang (ISO 14119, 2024). <em>Power-to-unlock</em> mengunci pintu secara mekanis oleh pegas dan hanya membuka bila solenoida diberi tegangan setelah sinyal aman terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kondisi pelepasan kunci: (1) pastikan gaya tahan pintu aktual tidak melampaui $F_{Zh}$ perangkat; (2) ukur waktu henti maksimum $t_{stop}$ dengan beban terberat; (3) atur waktu tunda <em>safe timer</em> $\ge t_{stop} + \text{margin keamanan}$ atau gunakan <em>zero-speed monitor</em> bersertifikat; (4) pasang tuas <em>escape release</em> bila tubuh manusia dapat masuk seluruhnya ke dalam sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu sel pemrosesan bahan dengan pisau berputar cepat memakai <em>guard locking</em> tipe <em>power-to-unlock</em> dengan gaya tahan 2000 N; saat listrik pabrik padam, pintu tetap terkunci sehingga operator tidak dapat membuka pintu selagi pisau masih berputar. Latihan: tentukan apakah <em>power-to-unlock</em> atau <em>power-to-lock</em> cocok untuk pintu oven pemanas yang hanya perlu dilindungi dari gangguan suhu produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan kekuatan engsel, baut pintu, dan kerangka baja agar tahan gaya tarik di atas $F_{Zh}$ mengikuti standar desain mekanik ISO 14120.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan anggaran <em>stopping time</em> dari Bab 2.C dan terhubung ke syarat kategori henti pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pengunci tipe <em>power-to-lock</em> untuk bahaya <em>coasting</em> mekanik berenergi tinggi sehingga pintu langsung terbuka begitu listrik padam.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Defeat dan Manipulasi Perangkat Interlock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang langkah desain dan teknis guna meminimalkan motivasi maupun kemudahan operator melakukan <em>bypass</em> atau manipulasi pada perangkat <em>interlock</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab manusia melakukan <em>defeat</em> (akses perawatan sempit, waktu tunda lama, tombol reset jauh); prinsip desain minim motivasi (Klausul 5.2.3 ISO 13849-1, 2023); langkah teknis pencegahan menurut Tabel 5 ISO 14119 (2024): pengkodean tinggi, pemasangan tak terjangkau/tersembunyi, baut sekali arah (<em>one-way screw</em>), dan pemantauan plausibilitas siklus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Defeating</em> adalah tindakan yang membuat perangkat <em>interlocking</em> tidak berfungsi atau dilewati untuk memungkinkan mesin berjalan dalam kondisi tidak aman (ISO 14119, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit risiko manipulasi: (1) identifikasi tugas perawatan atau pembersihan yang menuntut akses berulang; (2) periksa apakah tersedia mode aman (<em>safe slow speed</em> / <em>enabling switch</em>) agar operator tak terdorong membongkar pintu; (3) terapkan kombinasi minimal satu langkah pencegahan desain fisik dan pengkodean tinggi sesuai Tabel 5 ISO 14119:2024.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin label otomatis, teknisi sering menyisipkan aktuator cadangan ke sakelar Tipe 2 saat menyetel gulungan. Solusinya adalah mengganti sakelar ke Tipe 4 <em>high coded</em> yang dipasang dengan baut <em>pin-in-torx</em> dan menambahkan mode <em>jog</em> kecepatan aman. Latihan: evaluasilah alasan operasional mengapa operator memanipulasi <em>interlock</em> pada sel paletisasi dan usulkan dua solusi ergonomis serta satu solusi pengkodean.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek penegakan disiplin kerja, kebijakan sanksi, dan budaya keselamatan pabrik dibahas pada disiplin manajemen K3, bukan inti teknis desain perangkat kontrol ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain <em>enabling device</em> (Bab 5.A) dan pemantauan anomali siklus pintu dalam proses validasi (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menempel stiker larangan 'Dilarang Bypass' sambil membiarkan sakelar mekanis tak berkode terbuka tepat setinggi pinggang operator.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena Fault Masking pada Sambungan Seri Interlock (Annex J)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan menghitung penurunan <em>Diagnostic Coverage</em> (DC) akibat <em>fault masking</em> ketika beberapa sakelar <em>interlock</em> elektromekanis disambungkan secara seri.</p>
  <h4>Poin bahasan</h4>
  <p>Bagaimana sambungan seri sakelar NC menutupi kegagalan hubung singkat atau kontak las pada satu pintu saat pintu lain dibuka; dampak terhadap nilai DC (dari <em>Medium/High</em> turun ke <em>Low/None</em>) dan hilangnya capaian PL d/e; integrasi ISO/TR 24119 menjadi Annex J dalam ISO 14119 (2024); solusi mitigasi: pengkabelan bintang ke input terpisah atau sakelar elektronik ber-OSSD berantai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fault masking</em> adalah kondisi di mana pembukaan satu perangkat keselamatan berurutan menyembunyikan keberadaan kegagalan berbahaya pada perangkat lain dalam rangkaian seri yang sama (ISO 14119, 2024, Annex J).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan <em>fault masking</em>: (1) hitung jumlah pintu bergerak yang berada pada satu jalur seri yang sama; (2) periksa frekuensi pembukaan masing-masing pintu per hari/jam; (3) gunakan aturan Annex J ISO 14119:2024 untuk menguji apakah dua pintu sering dibuka bersamaan; (4) jika probabilitas penutupan gangguan melampaui ambang batas, pisahkan ke kanal independen <em>Safety PLC</em> atau gunakan modul <em>intelligent daisy-chain</em> (OSSD).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lima pintu pengaman tipe kontak mekanis di satu lini disambung seri ke satu relai keselamatan. Ketika Pintu 1 rusak (hubung singkat), sistem tetap berhenti saat Pintu 2 dibuka dalam rutinitas normal sehingga kerusakan Pintu 1 tidak pernah terdeteksi hingga celaka terjadi. Latihan: gambar perbandingan topologi seri konvensional versus topologi bintang ke <em>Safety PLC</em> untuk tiga pintu.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan probabilistik detail $DC_{avg}$ keseluruhan subsistem dijelaskan pada Bab 8.D; subbab ini memfokuskan mekanisme fisik dan tata letak sambungan seri pintu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pengkabelan bintang (Bab 3.E) serta penilaian diagnostik DC pada Kategori 3 dan 4 di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim sistem lima pintu seri sakelar mekanis mencapai PL e hanya karena menggunakan relai keselamatan berlabel PL e.</p>
  </details>
  <details>
  <summary><h3>F. Sistem Pengunci Kunci Terperangkap (Trapped Key Interlocking, Tipe 5)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara kerja sistem <em>trapped key interlocking</em> Tipe 5 yang telah diintegrasikan penuh ke dalam Annex K ISO 14119:2024 untuk mengendalikan urutan akses berbahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip mekanis kunci yang tidak dapat dilepas sebelum kondisi aman tercapai (<em>transfer of key</em>); integrasi ISO/TS 19837 ke Annex K ISO 14119 (2024); komponen kunci: <em>power isolation unit</em>, <em>solenoid release key</em>, <em>access door lock</em>, dan <em>exchange box</em>; skenario penerapan ideal pada ruang sel besar dan lingkungan ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trapped key interlocking</em> (Tipe 5) adalah sistem mekanis murni maupun hibrida yang memaksa urutan operasi tertentu melalui pemindahan fisik kunci berkode—kunci hanya terlepas dari sakelar isolasi setelah daya diputus, dan daya tidak dapat dipulihkan sebelum semua kunci pintu dikembalikan (ISO 14119, 2024).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perancangan urutan <em>trapped key</em>: (1) petakan urutan wajib: Isolasi Daya → Lepas Kunci Primer → Masukkan ke <em>Exchange Box</em> → Ambil Kunci Pintu (dan <em>Personal Safety Key</em>); (2) pastikan jumlah kunci pintu sama dengan jumlah teknisi maksimum yang boleh masuk; (3) verifikasi kekuatan mekanis dan keunikan kode kunci agar tidak bisa digandakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sel robot pengelasan besar dengan tiga pintu masuk, teknisi memutar sakelar isolasi utama ke <code>OFF</code>, mencabut kunci utama, memasukkannya ke <em>exchange box</em>, lalu mengambil satu kunci pintu sekaligus membawanya masuk sebagai jaminan fisik bahwa tak seorang pun bisa menyalakan listrik dari panel. Latihan: rancang urutan transfer kunci untuk satu mesin pencampur dengan satu sakelar isolasi dan dua pintu perawatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan prinsip urutan kendali dan keamanan akses Tipe 5. Aspek integrasi katup pembuang tekanan mekanis untuk daya fluida berada di luar bahasan utama buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum perangkat <em>interlock</em> Bab 4.B dan menyediakan alternatif non-jaringan yang tangguh dari manipulasi siber sebelum masuk ke Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kunci cadangan identik tersimpan di laci operator tanpa kontrol ketat, sehingga prinsip mekanis 'satu kunci satu izin' gugur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perangkat Pengaktif (Enabling Device), Kendali Dua Tangan, dan Proteksi Kehadiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat perlindungan non-penghalang ketika operator wajib bekerja dekat atau menghadap titik bahaya: sakelar pengaktif tiga posisi, kendali dua tangan, tirai cahaya, pemindai area laser, serta perhitungan jarak aman pendekatan.</p>
  <details>
  <summary><h3>A. Enabling Device Tiga Posisi untuk Mode Ajar dan Pemeliharaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang penggunaan <em>three-position enabling switch</em> pada mode kerja khusus (ajar/kalibrasi/servis) dengan kecepatan atau gaya yang dibatasi secara aman.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip tiga posisi (1: dilepas = henti; 2: ditekan tengah = izin gerak; 3: ditekan panik penuh = henti); persyaratan transisi aman (melewati posisi 3 kembali ke 1 tidak boleh langsung mengizinkan gerak tanpa kembali dilepas penuh); penerapan pada <em>teach pendant</em> robot dan mode pemeliharaan; pasangan wajib bersama pembatasan kecepatan aman (<em>Safely Limited Speed</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Enabling device</em> adalah perangkat kendali tambahan manual yang, bila dioperasikan terus-menerus bersamaan dengan perintah <em>start</em>, memungkinkan mesin menjalankan fungsi berbahaya pada kondisi terbatas (ISO 12100, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur integrasi mode pemeliharaan dengan <em>enabling switch</em>: (1) verifikasi selektor mode terunci kunci (<em>key-operated mode selector</em>) berpindah ke <code>MANUAL/TEACH</code>; (2) pastikan semua gerakan dibatasi pada kecepatan aman (misalnya $\le 250\text{ mm/s}$ pada robot industri); (3) wajibkan sinyal ganda dari <em>enabling switch</em> posisi 2 ditahan kontinu agar motor diizinkan bergerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat teknisi mengajari titik las baru di dalam sel robot, pintu terbuka, mode diubah ke <code>TEACH</code>, dan robot hanya bisa digerakkan jika teknisi memegang tombol <em>deadman</em> di posisi tengah—jika panik (mencengkeram kuat ke posisi 3 atau melepasnya), robot langsung berhenti. Latihan: gambar diagram logika urutan kondisi <code>1 → 2 → 3 → 2 → 1</code> dan tandai posisi mana saja yang mengizinkan output penggerak aktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar spesifik keselamatan robot kolaboratif dan batas gaya tekan biomekanika dibahas di rumpun Robotika dan Sistem Robot Cerdas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan dilema motivasi <em>defeat</em> pintu (Bab 4.D) dan mendasari spesifikasi fungsi pemeliharaan dalam SRS (Bab 7.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikat <em>enabling switch</em> dengan tali karet agar operator bisa bekerja menggunakan dua tangan, sehingga fitur penyelamatan nyawa saat panik menjadi hilang.</p>
  </details>
  <details>
  <summary><h3>B. Kendali Dua Tangan (Two-Hand Control) menurut ISO 13851</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tipe kendali dua tangan yang tepat (Tipe I, II, IIIA, IIIB, IIIC) untuk memastikan kedua tangan operator berada di luar zona bahaya saat gerakan mesin berlangsung.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip kerja kendali dua tangan pada mesin tekan/pemotong siklus tunggal; definisi sinkronisasi ($\le 0{,}5\text{ s}$ pada Tipe III) untuk mencegah pengikatan satu tombol; perlindungan mekanis penghalang agar tombol tidak bisa ditekan memakai siku atau lutut; konsekuensi penting bahwa kendali dua tangan hanya melindungi operator penekan, bukan orang kedua di samping mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Two-hand control device</em> menurut ISO 13851 (2019) adalah perangkat yang mewajibkan kedua tangan digerakkan secara simultan pada dua tombol kontrol untuk memulai dan mempertahankan operasi berbahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan kelayakan kendali dua tangan: (1) periksa syarat waktu sinkronisasi $\Delta t = |t_{L} - t_{R}| \le 0{,}5\text{ s}$ (untuk Tipe III); (2) pastikan pelepasan salah satu atau kedua tombol segera menghentikan gerak; (3) hitung jarak aman tombol $S = K \cdot T + C$ dengan kecepatan pendekatan tangan $K = 1600\text{ mm/s}$ dan faktor $C = 250\text{ mm}$ (ISO 13855, 2010).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin <em>crimping</em> hidrolik meja kecil dengan waktu henti $T = 0{,}15\text{ s}$, jarak minimum kedua tombol dari titik jepit adalah $S = (1600 \times 0{,}15) + 250 = 490\text{ mm}$. Latihan: hitung ulang jarak minimum jika waktu henti meningkat menjadi $0{,}28\text{ s}$ dan sebutkan alasan mengapa kedua tombol wajib diberi pelindung sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan persyaratan fungsional kontrol elektrik. Perancangan rangka meja dan proteksi sisi samping bagi pihak ketiga ditangani melalui pelindung tetap tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan anggaran waktu respons (Bab 2.C) dan menjadi salah satu perangkat standar di blok fungsi <em>Safety PLC</em> (Bab 10.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kendali dua tangan Tipe I atau II tanpa persyaratan sinkronisasi sehingga operator dapat menjepit satu tombol lalu mengoperasikan mesin dengan satu tangan bebas.</p>
  </details>
  <details>
  <summary><h3>C. Tirai Cahaya (Light Curtain) dan Elektro-Sensitif Protektif (ESPE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih resolusi, tinggi deteksi, serta tipe kinerja (<em>Type 2</em> vs <em>Type 4</em>) tirai cahaya keselamatan menurut IEC 61496-1:2020 sesuai ukuran objek yang harus dideteksi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pemancar (<em>emitter</em>) dan penerima (<em>receiver</em>) berkas inframerah; klasifikasi resolusi deteksi: jari (14 mm), tangan (30 mm), dan tubuh/anggota badan (>40 mm); perbedaan <em>Type 2</em> (uji periodik internal, hingga PL c) vs <em>Type 4</em> (deteksi kegagalan kontinu tanpa kehilangan fungsi, hingga PL e); pengantar fungsi <em>muting</em> dan <em>blanking</em> (<em>fixed/floating</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ESPE (<em>Electro-Sensitive Protective Equipment</em>) adalah perangkat pendeteksi keberadaan orang melalui medan tak tampak seperti berkas cahaya (IEC 61496-1, 2020). <em>Muting</em> adalah penangguhan otomatis sementara fungsi keselamatan agar material bisa melintas tanpa menghentikan mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi tirai cahaya: (1) tentukan apakah area membutuhkan deteksi jari, tangan, atau akses tubuh penuh; (2) sesuaikan resolusi ($d \le 14\text{ mm}$ untuk jari, $d \le 30\text{ mm}$ untuk tangan); (3) pilih <em>Type 4</em> bila target PLr adalah d atau e; (4) pastikan ada pelindung fisik mencegah orang merangkak di bawah atau melompati berkas cahaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stasiun pemuatan manual mesin <em>riveting</em> memakai tirai cahaya <em>Type 4</em> beresolusi 14 mm sehingga ujung jari operator yang masuk langsung memutus output OSSD menuju <em>Safety PLC</em>. Latihan: rancang tata letak dua sensor fotolistrik <em>cross-beam muting</em> untuk palet yang melewati tirai cahaya konveyor tanpa mengizinkan manusia masuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Instalasi detail cermin pantul dan ketahanan optik terhadap asap las atau uap kimia merujuk ke lembar aplikasi pabrikan serta IEC 62046 (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke perhitungan jarak aman pada Bab 5.D dan integrasi pemrosesan OSSD pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan <em>floating blanking</em> terlalu lebar tanpa menghitung ulang penambahan faktor jarak aman $C$, sehingga tangan tetap bisa mencapai zona bahaya sebelum mesin berhenti.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Jarak Aman Pendekatan Minimum (ISO 13855 / IEC 62046)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak pemasangan minimum perangkat ESPE (tirai cahaya dan pemindai laser) terhadap zona bahaya agar mesin sudah berhenti sebelum anggota tubuh manusia mencapainya.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan dasar $S = (K \cdot T) + C$; pemilihan kecepatan pendekatan $K$ ($2000\text{ mm/s}$ untuk tangan/lengan jika hasil $\le 500\text{ mm}$, $1600\text{ mm/s}$ untuk pendekatan berjalan/tubuh bila $> 500\text{ mm}$); penentuan nilai intrusi $C$ berdasarkan resolusi deteksi ($C = 8(d - 14)$ untuk $d \le 40\text{ mm}$, atau $850\text{ mm}$ untuk akses tubuh tanpa deteksi tangan); perbedaan orientasi vertikal vs horizontal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S$ adalah jarak minimum dari bidang deteksi ke titik bahaya (mm); $K$ adalah kecepatan pendekatan tubuh/anggota tubuh (mm/s); $T$ adalah waktu respons berhenti total sistem (s); $C$ adalah jarak intrusi tambahan sebelum deteksi terjadi (mm) (ISO 13855, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pendekatan ortogonal vertikal ($d \le 40\text{ mm}$): $$S = (2000 \cdot T) + 8(d - 14)$$. Jika $S > 500\text{ mm}$, hitung ulang memakai $K = 1600\text{ mm/s}$ (dengan batas bawah $500\text{ mm}$). Untuk pemindai area horizontal dengan tinggi bidang $H$: $C = 1200 - 0{,}4H$ (batas minimum $850\text{ mm}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tirai cahaya beresolusi $d = 30\text{ mm}$ dipasang pada mesin dengan $T = 0{,}22\text{ s}$. Awal: $S = (2000 \times 0{,}22) + 8(30 - 14) = 440 + 128 = 568\text{ mm}$. Karena $>500\text{ mm}$, hitung ulang: $S = (1600 \times 0{,}22) + 128 = 480\text{ mm} \rightarrow$ gunakan batas $500\text{ mm}$. Latihan: hitung $S$ jika $d = 14\text{ mm}$ dan $T = 0{,}35\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengacu pada rumus baku ISO 13855:2010 (dengan catatan rujukan pembaruan aplikasi IEC 62046:2026); kasus khusus menjangkau ke atas bidang deteksi atau kecepatan tinggi di atas standar memerlukan verifikasi edisi terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil anggaran $T_{total}$ dari Bab 2.C dan menjadi syarat verifikasi fisik saat validasi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tirai cahaya 200 mm dari titik jepit hanya demi menghemat ruang lantai, tanpa memeriksa apakah $S$ hasil hitungan menuntut jarak 500 mm.</p>
  </details>
  <details>
  <summary><h3>E. Pemindai Area Laser (Safety Laser Scanner) dan Zona Bertingkat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonfigurasi zona peringatan (<em>warning field</em>) dan zona proteksi (<em>protective field</em>) pada <em>safety laser scanner</em> untuk aplikasi stasiun kerja maupun kendaraan terpandu otomatis (AGV).</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pengukuran <em>Time-of-Flight</em> (ToF) berkas laser infra merah; pembedaan <em>warning zone</em> (non-safety, membunyikan alarm atau mengurangi kecepatan) vs <em>protective zone</em> (safety, memicu henti aman); pertimbangan refleksi lantai, debu, dan sudut mati (<em>blind spot</em>); peralihan set zona dinamis (<em>dynamic field switching</em>) berdasarkan kecepatan AGV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety laser scanner</em> adalah perangkat AOPDDR (<em>Active Opto-electronic Protective Device responsive to Diffuse Reflection</em>) yang mendeteksi posisi orang pada bidang pemindaian dua dimensi (IEC 61496, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penataan bidang deteksi horizontal: (1) pastikan tinggi bidang pemindaian $H \le 300\text{ mm}$ agar orang tidak bisa merangkak di bawahnya; (2) hitung jarak zona proteksi $S = (1600 \cdot T) + C + Z$ di mana $Z$ adalah toleransi pengukuran alat (dari lembar data pabrikan); (3) tambahkan margin reflektor bila ada objek mengilap di tepi area.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: AGV berkecepatan 1,2 m/s memetakan tiga set zona dinamis (lambat, sedang, cepat) yang dipilih secara aman melalui sinyal kecepatan <em>encoder</em>; ketika manusia masuk zona peringatan 2,5 m, AGV menurunkan kecepatan menjadi 0,3 m/s sebelum berhenti total di zona proteksi 0,8 m. Latihan: identifikasi penyebab alarm palsu (<em>nuisance trip</em>) akibat sinar matahari langsung dan debu lantai, lalu ajukan langkah pemasangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma pemetaan navigasi SLAM dan perencanaan lintasan kendaraan otonom dibahas di rumpun Robotika dan Sistem Robot Cerdas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan opsi ESPE dari Bab 5.C dan mendukung pencegahan akses ulang tanpa reset (<em>restart interlock</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengonfigurasi satu zona proteksi statis yang terlalu sempit untuk AGV berkecepatan penuh sehingga jarak pengereman tidak mencukupi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peralatan Kelistrikan Mesin dan Rangkaian Daya untuk Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan perintah logika keselamatan dengan pemutusan daya aktual ke aktuator listrik: pemutus isolasi utama (IEC 60204-1), fungsi Safety Torque Off (STO) pada drive motor, pencegahan unexpected start-up (ISO 14118), kontaktor berkontak terikat mekanis, serta kompatibilitas elektromagnetik (EMC).</p>
  <details>
  <summary><h3>A. Perangkat Pemutus Daya Utama dan Persyaratan Isolasi Energi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang titik isolasi daya listrik mesin sesuai IEC 60204-1:2016+AMD1:2021 agar teknisi dapat melakukan perawatan dengan kepastian tidak ada tegangan tersisa.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis pemutus daya (<em>supply disconnecting device</em>): <em>switch-disconnector</em> dengan/tanpa sekring, <em>circuit-breaker</em>; posisi gagang warna merah-kuning (bila juga difungsikan sebagai penghenti darurat) vs hitam-abu-abu; syarat kemampuan digembok (<em>padlockable in OFF position</em>); penandaan rangkaian yang tetap bertegangan (<em>excepted circuits</em> seperti pencahayaan panel) dengan warna kabel oranye.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supply disconnecting device</em> memutus sumber energi listrik ke seluruh peralatan kelistrikan mesin selama perawatan atau pemeriksaan; <em>excepted circuit</em> adalah rangkaian yang tetap aktif meski sakelar utama mati dan harus ditandai khusus (IEC 60204-1, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi isolasi energi listrik: (1) pastikan sakelar pemutus utama mampu memutus arus beban penuh dan arus rotor terkunci motor terbesar; (2) periksa celah kontak pemutus atau mekanisme indikator posisi <code>OFF</code> yang akurat; (3) sediakan titik gembok fisik dan label peringatan untuk setiap <em>excepted circuit</em> berwarna oranye.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel mesin CNC memiliki pemutus utama bergagang hitam-abu-abu yang dapat digembok pada posisi <code>OFF</code>, sedangkan lampu kerja dalam ruang panel dan stopkontak layanan disuplai melalui <em>excepted circuit</em> berkabel oranye berlabel tegangan. Latihan: identifikasi tiga bahaya jika teknisi menggunakan tombol <em>Stop</em> HMI sebagai satu-satunya pemutus energi saat mengganti motor konveyor.</p>
  <h4>Batas Cakupan</h4>
  <p>Perancangan sistem proteksi hubung singkat gardu induk, koordinasi MCB/MCCB berkapasitas besar, dan <em>arc-flash study</em> adalah cakupan bidang Kelistrikan (04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar keselamatan perawatan sebelum membahas <em>unexpected start-up</em> (Bab 6.C) dan mengawali rancangan panel kontrol untuk seluruh Bagian II.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kabel warna biru atau merah biasa untuk rangkaian pengecualian (<em>excepted circuit</em>) sehingga teknisi mengira seluruh kabel di dalam panel sudah mati.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Safety Torque Off (STO) pada Penggerak Motor (VFD/Servo)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja <em>Safety Torque Off</em> (STO) pada penggerak motor modern dan keunggulannya dibandingkan pemutusan kontaktor daya di sisi keluaran <em>drive</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip STO yang memutus sinyal <em>gate driver</em> IGBT sehingga motor tidak dapat menghasilkan torsi; keunggulan bebas aus kontak dan menjaga umur kapasitor DC-bus saat sering berhenti karena pintu dibuka; pembedaan STO (Kategori 0/1) vs pemutusan isolasi listrik (<em>galvanic isolation</em>—STO tetap menyisakan tegangan berbahaya di terminal motor!); integrasi dual-kanal STO ke <em>Safety PLC</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safe Torque Off</em> (STO) adalah fungsi keselamatan terintegrasi pada <em>Power Drive System</em> (PDS) yang mencegah energi penghasil torsi mencapai motor (IEC 61800-5-2, 2016).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan STO: (1) pastikan terminal input ganda <code>STO_A</code> dan <code>STO_B</code> disambungkan secara independen dari sumber output keselamatan tersertifikasi; (2) bila digunakan sebagai Kategori 1, tambahkan <em>safe time delay</em> agar <em>drive</em> melakukan pengereman terkendali sebelum STO aktif; (3) wajibkan sakelar pemutus utama saat pekerjaan menyentuh kabel atau terminal motor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu masuk sel pengisian botol dibuka 60 kali per jam. Menggunakan STO menghilangkan kebutuhan memutus-nyambung kontaktor daya utama ribuan kali per minggu sekaligus menjaga kesiapan penggerak saat pintu kembali ditutup. Latihan: bandingkan risiko sengatan listrik saat membuka penutup terminal motor ketika mesin berhenti oleh STO versus oleh pemutus isolasi utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian fungsi gerak aman lanjutan seperti SS1, SS2, SLS (<em>Safely Limited Speed</em>), dan SOS dibahas sebatas pengenalan; implementasi servo gerak kompleks merupakan topik lanjut pengendalian gerak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan opsi aktuator modern bagi kategori henti 0 dan 1 (Bab 3.B) serta pengurangan jumlah kontaktor di Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan teknisi membongkar lilitan atau kabel motor dengan mengandalkan status STO aktif sebagai pengganti <em>lockout/tagout</em> pemutus utama.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Unexpected Start-Up (ISO 14118:2017)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tindakan teknis untuk mencegah mesin menyala secara tak terduga akibat perintah kontrol tersesat, pemulihan listrik, atau sinyal sensor palsu saat manusia berada di zona bahaya.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab <em>unexpected start-up</em> (kegagalan komponen kontrol, pemulihan daya PLN, gangguan elektromagnetik, operasi tombol tidak sengaja oleh pihak lain); hierarki langkah ISO 14118 (2017): isolasi energi dan pembuangan energi tersimpan (<em>lockout</em>), atau langkah kontrol otomatis dengan tingkat PL/SIL memadai untuk intervensi singkat; peringatan risiko mengandalkan tombol E-Stop untuk perawatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Unexpected start-up</em> adalah setiap penyalaan mesin yang tidak disengaja sehingga menimbulkan bahaya bagi personel di zona bahaya (ISO 14118, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan start-up tak terduga: (1) untuk intervensi masuk tubuh atau perawatan lama, gunakan isolasi energi total + gembok LOTO + pembuangan energi sisa; (2) untuk intervensi singkat dan sering tanpa memutus daya utama, terapkan fungsi SRP/CS pencegah start-up (misalnya <em>guard interlock</em> atau <em>trapped key</em>) dengan capaian PL/SIL setara risiko bahaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang operator masuk ke dalam terowongan konveyor untuk membersihkan kemacetan produk sambil hanya menekan tombol <em>Stop</em> di layar HMI. Jika PLC mengalami <em>watchdog restart</em> atau operator lain menekan <em>Start</em>, kecelakaan fatal dapat terjadi. Latihan: susun daftar periksa lima langkah pencegahan <em>unexpected start-up</em> sebelum pembersihan bilah pencampur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola prosedur administratif LOTO perusahaan dan perizinan kerja ruang terbatas merupakan domain K3 pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan aturan reset manual (Bab 3.D) dan integrasi sistem <em>trapped key</em> (Bab 4.F) serta pemutus daya utama (Bab 6.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tombol E-Stop sebagai satu-satunya tindakan pengaman saat masuk ke dalam mesin selama 30 menit untuk mengganti komponen mekanik.</p>
  </details>
  <details>
  <summary><h3>D. Kontaktor Keselamatan dan Mechanically Linked Contacts</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih dan memasang kontaktor berpasangan (<em>redundant safety contactors</em>) dengan kontak terikat mekanis (<em>mechanically linked</em>) guna mendukung pemantauan EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian <em>mechanically linked contacts</em> (IEC 60947-4-1) dan perbedaannya dengan <em>mirror contacts</em>; mengapa kontak bantu NC tidak pernah boleh tertutup bersamaan dengan kontak utama NO yang macet/terlas; fungsi rangkaian seri kontak bantu NC ke terminal <em>feedback</em>/EDM relai atau <em>Safety PLC</em>; cara membatasi lonjakan tegangan induktif koil (<em>surge suppressor</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mechanically linked contacts</em> menjamin secara mekanis bahwa tidak ada kontak NO dan NC dalam satu kontaktor yang dapat berada pada posisi tertutup secara bersamaan (IEC 60947-4-1, 2023). <em>Mirror contact</em> memberikan jaminan serupa khusus untuk kontak bantu NC terhadap kontak daya utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi rangkaian dua kontaktor seri ($K1, K2$): (1) sambungkan kontak daya utama $K1$ dan $K2$ secara seri ke beban motor; (2) sambungkan kontak bantu NC <em>mirror</em> dari $K1$ dan $K2$ secara seri ke terminal EDM; (3) pastikan jika satu kontak utama $K1$ terlas, kontak NC $K1$ tetap terbuka sehingga <em>Safety PLC</em> menolak reset siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor 7,5 kW dikendalikan dua kontaktor keselamatan seri berlabel <em>mirror contact</em>; pemantauan EDM mendeteksi koil $K1$ macet pada saat perintah mati sehingga $K2$ tetap memutus daya sekaligus mencegah mesin dihidupkan ulang. Latihan: gambar skema lengkap daya dan umpan balik EDM dua kontaktor keselamatan lengkap dengan <em>RC snubber</em>/dioda penekan lonjakan pada koil.</p>
  <h4>Batas Cakupan</h4>
  <p>Sizing daya kontak termal, umur listrik ($B_{10d}$), dan koordinasi sekring <em>Type 1/Type 2</em> untuk beban besar dirujuk ke lembar data pabrikan dan Bagian II (Bab 8.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pemantauan EDM pada Bab 2.D serta perhitungan keandalan komponen elektromekanis di Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang blok kontak bantu tambahan biasa yang hanya terpasang dengan klip plastik longgar tanpa jaminan <em>mirror/mechanically linked</em>, sehingga kontak las tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Kompatibilitas Elektromagnetik (EMC) Dasar pada Rangkaian Keselamatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan praktik dasar perutean kabel, pentanahan (<em>grounding</em>), dan peredaman transien agar sinyal keselamatan tidak terganggu maupun memicu kegagalan berbahaya akibat derau industri.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber interferensi elektromagnetik (EMI) di panel otomasi (inverter VFD, kontaktor besar, pengelasan); pemisahan saluran kabel (<em>cable tray segregation</em>) antara daya AC/VFD dan kabel sinyal 24 V DC keselamatan; penggunaan kabel berpelindung (<em>shielded cable</em>) dan penyambungan 360°; penekan lonjakan koil (dioda <em>freewheeling</em> pada DC, <em>varistor/RC</em> pada AC); kaitan dengan Annex L ISO 13849-1 (2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EMC (<em>Electromagnetic Compatibility</em>) adalah kemampuan peralatan berfungsi semestinya di lingkungan elektromagnetiknya tanpa menimbulkan gangguan tak dapat diterima bagi peralatan lain (ISO 13849-1, 2023, Annex L).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak panel ramah EMC: (1) jaga jarak fisik minimal 15–20 cm atau gunakan sekat logam pembumi antara kabel daya motor VFD dan kabel sinyal sensor/OSSD; (2) bila harus bersilangan, buat sudut persilangan $90^\circ$; (3) pasang <em>surge suppressor</em> langsung pada terminal koil kontaktor/solenoida untuk memangkas pulsa transien pemutusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Safety PLC</em> mengalami gangguan palsu berulang setiap kali motor induksi 15 kW di dekatnya dinyalakan. Pemeriksaan menemukan kabel input pintu diletakkan menempel sejajar dengan kabel keluaran VFD tanpa perisai. Latihan: identifikasi empat kesalahan tata letak EMC pada gambar rancangan panel hipotetis dan ajukan perbaikannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji emisi dan imunitas laboratorium standar IEC 61000-6-2/-4 serta perancangan filter EMI internal perangkat merupakan cakupan insinyur perangkat keras listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bagian I dan mempersiapkan landasan desain perangkat keras untuk verifikasi persyaratan lingkungan pada Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dioda <em>freewheeling</em> DC pada koil kontaktor tanpa memperhitungkan kenaikan waktu jatuh (<em>drop-out delay</em>) yang memperpanjang waktu henti total $T_{total}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konsep Inti Functional Safety dan Spesifikasi Kebutuhan Keselamatan (SRS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi pintu gerbang Bagian II dengan mengenalkan konsep inti functional safety pada mesin (high/continuous demand), perbedaan ruang lingkup SRP/CS dan SCS, penyusunan dokumen SRS lengkap sesuai Klausul 5.2 ISO 13849-1:2023, serta manajemen siklus hidup keselamatan dasar.</p>
  <details>
  <summary><h3>A. Arsitektur SRP/CS, Subsistem Input–Logika–Output, dan Mode Permintaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah fungsi keselamatan mesin ke dalam tiga blok subsistem dasar (Input, Logic, Output) serta membedakan mode permintaan tinggi/kontinu terhadap mode rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian SRP/CS (<em>Safety-Related Part of a Control System</em>) dan SCS (<em>Safety-Related Control System</em>); dekomposisi blok: <em>Input</em> (sensor, E-Stop, tirai cahaya), <em>Logic</em> (relai keselamatan, <em>Safety PLC</em>), dan <em>Output</em> (kontaktor, STO, katup solenoida); perbedaan <em>high/continuous demand mode</em> (mesin) vs <em>low demand mode</em> (sistem proses ESD/PFD).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ISO 13849-1 (2023), <em>PFH</em> (<em>average frequency of a dangerous failure per hour</em>) dipakai untuk <em>high/continuous demand mode</em> (permintaan $>1$ kali/tahun), berbeda dengan <em>PFDavg</em> yang dipakai di industri proses IEC 61511.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dekomposisi blok fungsi keselamatan: (1) tuliskan satu fungsi keselamatan secara utuh mulai dari peristiwa pemicu hingga aktuator berhenti; (2) petakan perangkat ke dalam kotak subsistem I (Input), L (Logika), dan O (Output); (3) pastikan tidak ada jalur paralel tersembunyi di luar kotak yang dapat memintas fungsi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi 'Henti saat Pintu Dibuka' terdiri dari subsistem Input (sakelar RFID pintu), subsistem Logika (<em>Safety PLC</em>), dan subsistem Output (dua kontaktor keselamatan seri). Latihan: gambarkan diagram blok subsistem SRP/CS untuk fungsi henti oleh tirai cahaya yang mengendalikan motor servo melalui input STO.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan sistem mesin bermode permintaan tinggi/kontinu. Perhitungan <em>PFDavg</em> dan <em>proof-test interval</em> pabrik petrokimia (<em>low demand</em> IEC 61511) tidak menjadi fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung blok perangkat keras Bagian I menuju perhitungan PL gabungan multi-subsistem di Bab 8.F dan SIL di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka <em>PFDavg</em> dari brosur industri proses untuk mengevaluasi keselamatan mesin pabrik yang menggunakan metrik <em>PFH</em>.</p>
  </details>
  <details>
  <summary><h3>B. Isi Wajib Safety Requirements Specification (SRS) per Fungsi Keselamatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun dokumen <em>Safety Requirements Specification</em> (SRS) yang jelas, terukur, dan dapat diuji untuk setiap fungsi keselamatan sesuai Klausul 5.2 dan Annex M ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Peran SRS sebagai kontrak teknis antara tim risiko, perancang, dan validator; atribut wajib SRS: ID dan deskripsi fungsi, pemicu (<em>triggering event</em>), reaksi yang diharapkan, <em>safe state</em>, kategori henti, waktu respons maksimum, mode operasi terkait, prioritas terhadap fungsi lain, serta target $PL_r$/$SIL$; pentingnya kejelasan tanpa ambiguitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SRS (<em>Safety Requirements Specification</em>) adalah dokumen yang menjabarkan seluruh persyaratan fungsional maupun non-fungsional yang wajib dipenuhi oleh fungsi keselamatan (ISO 13849-1, 2023, Klausul 5.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penulisan satu entri SRS yang dapat diuji: gunakan kalimat imperatif spesifik—'Ketika [pemicu] terjadi pada mode [mode], SRP/CS harus [reaksi/safe state] dalam waktu $\le$ [waktu] dengan tingkat [$PL_r$/$SIL$] dan tetap terkunci hingga [syarat reset]'. Hindari kata kabur seperti 'cepat', 'aman', atau 'sesuai standar'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>SF-02</code>: 'Ketika Pintu Akses Sel Robot <code>D1</code> dibuka pada mode <code>AUTO</code>, <em>Safety PLC</em> harus memutus input <code>STO</code> servo sumbu 1–6 (Stop Cat 0) dalam waktu total $\le 300\text{ ms}$ dengan target <code>PLr = d</code>, dan menolak start-up ulang hingga pintu tertutup dan tombol <code>RESET</code> ditekan.' Latihan: tulis satu entri SRS lengkap untuk tombol E-Stop pada konveyor pemotong.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan konten teknis SRS untuk sistem kontrol keselamatan mesin; dokumen kebutuhan keamanan siber (<em>CRS</em>) disusun terpisah namun terintegrasi pada Bab 20.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan wajib sebelum menghitung PL/SIL di Bab 8–9 dan menjadi acuan lulus/gagal saat validasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pengkabelan panel dan pemrograman <em>Safety PLC</em> sebelum SRS disepakati dan ditandatangani pemilik risiko.</p>
  </details>
  <details>
  <summary><h3>C. Spesifikasi Fungsi Keselamatan Khusus: Stop, Mode Operasi, dan Reset</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merinci persyaratan fungsional untuk tipe fungsi keselamatan yang paling sering ditemui di industri manufaktur sesuai Klausul 5.2.2 ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Persyaratan fungsi berhenti terkait keselamatan (<em>safety-related stop</em>); pemilihan mode operasi (Auto, Manual, Teach, Service) menggunakan selektor terkunci dan prioritas mode; pemantauan kecepatan/posisi aman; syarat fungsi <em>reset</em> manual dan <em>restart</em>; pencegahan interferensi antar-fungsi yang tumpang tindih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>safety-related stop</em> harus diutamakan atas seluruh perintah gerak operasi normal dan tidak boleh memicu kondisi berbahaya baru bagi fungsi keselamatan lain (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi konflik antar-fungsi: buat matriks interaksi semua fungsi keselamatan (<code>SF-01</code> s.d. <code>SF-n</code>) terhadap seluruh mode operasi (<code>AUTO</code>, <code>MANUAL</code>, <code>TEACH</code>, <code>MAINT</code>). Pastikan setiap sel menegaskan fungsi mana yang aktif, nonaktif, atau dimodifikasi (misalnya pintu terbuka ditangguhkan di <code>TEACH</code> tetapi diganti <em>enabling switch</em> + kecepatan terbatas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin paletisasi, fungsi <code>SF-03</code> (tirai cahaya area keluar) aktif di mode <code>AUTO</code> tetapi di-<em>mute</em> saat palet melintas; jika sensor <em>muting</em> gagal, sistem tidak boleh membiarkan manusia masuk tanpa memicu <code>SF-03</code>. Latihan: susun matriks empat fungsi keselamatan terhadap tiga mode operasi untuk sel pengelasan robot.</p>
  <h4>Batas Cakupan</h4>
  <p>Persyaratan spesifik per jenis mesin kompleks (seperti sinkronisasi <em>press</em> atau <em>crane</em>) mengacu pada standar Tipe C masing-masing mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan fungsi E-Stop (Bab 3), <em>guard</em> (Bab 4), dan <em>enabling switch</em> (Bab 5) ke dalam dokumen terpadu sebelum tahap desain arsitektur.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mematikan mode <code>AUTO</code> ketika pintu dibuka dalam mode <code>MANUAL</code>, sehingga dua fungsi keselamatan saling bertabrakan saat dijalankan.</p>
  </details>
  <details>
  <summary><h3>D. Aspek Keamanan Jarak Jauh dan Pemeliharaan dalam SRS (Klausul 5.2.4)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan persyaratan pengendalian akses jarak jauh (<em>remote access</em>) dan tugas pemeliharaan ke dalam dokumen SRS sebagaimana pembaruan penting ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan Klausul 5.2.2.10 (fungsi keselamatan untuk tugas pemeliharaan) dan Klausul 5.2.4 (akses jarak jauh) pada edisi ISO 13849-1 (2023); mengapa koneksi VPN atau <em>remote desktop</em> tidak boleh mengaktifkan gerakan berbahaya tanpa kehadiran pengawas lokal; persyaratan persetujuan lokal fisik; dokumentasi <em>bypass</em> pemeliharaan yang terkendali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ISO 13849-1 (2023), <em>remote access</em> ke SRP/CS mensyaratkan bahwa tindakan dari jarak jauh tidak boleh mengurangi efektivitas fungsi keselamatan atau memicu gerakan berbahaya yang tidak teramati secara lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penulisan klausul akses jarak jauh pada SRS: (1) tetapkan apakah akses jarak jauh bersifat <em>read-only</em> (diagnostik) atau <em>read-write</em> (modifikasi parameter); (2) bila <em>read-write</em> diizinkan, wajibkan sakelar otorisasi fisik di panel lokal dan verifikasi ulang pasca-perubahan; (3) cantumkan tautan ke persyaratan kontrol akses siber OT (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: insinyur vendor dari luar kota membutuhkan akses jarak jauh untuk memantau kode gangguan <em>Safety PLC</em>. SRS mengizinkan akses hanya melalui <em>jump host</em> VPN terotorisasi dan mengunci sakelar fisik panel agar vendor tidak dapat mengunduh program baru saat mesin berproduksi. Latihan: tuliskan dua persyaratan SRS untuk tugas pemeliharaan mingguan dan satu persyaratan untuk akses diagnostik vendor.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme teknis konfigurasi firewall, VPN, dan MFA untuk akses jarak jauh dibahas tuntas pada Bab 15.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan normatif antara persyaratan keselamatan fungsional (Bagian II) dan kontrol siber OT (Bagian III).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan modem 4G vendor selalu aktif langsung ke <em>Safety PLC</em> tanpa sakelar izin lokal atau pencatatan aktivitas.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Siklus Hidup Keselamatan Dasar dan Pencegahan Kegagalan Sistematis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami tahapan siklus hidup fungsi keselamatan (spesifikasi → desain → verifikasi → validasi → pemeliharaan → dekomisioning) untuk mencegah kegagalan sistematis manusia.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kegagalan acak perangkat keras (<em>random hardware failure</em>) vs kegagalan sistematis (<em>systematic failure</em>, kesalahan desain, salah ketik logika, salah kabel); peran ulasan sejawat (<em>peer review</em>) dan daftar periksa kompetensi; dokumentasi manajemen perubahan (<em>MOC</em>); pemisahan tanggung jawab perancang dan penguji saat validasi akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Systematic failure</em> adalah kegagalan yang berkaitan secara deterministik dengan sebab tertentu (misalnya kesalahan perangkat lunak atau salah spesifikasi) yang hanya dapat dihilangkan melalui modifikasi desain atau proses (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kendali kualitas proses desain SRP/CS: (1) gunakan <em>template</em> SRS baku dan daftar periksa ulasan desain; (2) simpan nomor versi gambar kelistrikan serta program <em>Safety PLC</em> dengan <em>checksum</em> unik; (3) larang perubahan parameter keselamatan di lantai pabrik tanpa tinjauan dampak dan pengujian ulang yang terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski semua sensor dan <em>Safety PLC</em> memiliki sertifikasi PL e, kesalahan penempatan kontak <code>NO</code> di blok logika <em>Safety PLC</em> merupakan kegagalan sistematis yang menggagalkan seluruh fungsi keselamatan. Latihan: identifikasi tiga contoh kegagalan sistematis di proyek otomasi dan tentukan mekanisme pencegahannya pada tiap tahap siklus hidup.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar manajemen fungsional korporat tingkat lanjut (FSM skala penuh IEC 61508-1) tidak dibahas mendetail; subbab ini menyasar skala praktis insinyur mesin dan otomasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pengendalian kesalahan perangkat lunak keselamatan (Bab 10.E) serta dokumentasi validasi akhir (Bab 11.D–E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan pengujian validasi akhir kepada orang yang sama yang merancang dan memprogram rangkaian keselamatan tanpa ulasan independen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penentuan Performance Level (PLr dan PL) menurut ISO 13849-1:2023</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode kuantitatif dan struktural ISO 13849-1:2023 (edisi keempat): grafik risiko S-F-P untuk menetapkan PLr, lima kategori arsitektur, estimasi MTTFD, cakupan diagnostik DCavg, mitigasi CCF (minimal 65 poin), serta penggabungan nilai PFH antar-subsistem.</p>
  <details>
  <summary><h3>A. Grafik Risiko Parameter S, F, dan P untuk Menentukan PLr (Annex A)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan <em>required Performance Level</em> ($PL_r$, skala <em>a</em> hingga <em>e</em>) bagi setiap fungsi keselamatan menggunakan grafik risiko tiga parameter dalam Annex A ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian parameter $S$ (<em>severity of injury</em>: S1 ringan/dapat pulih, S2 berat/ireversibel atau kematian); parameter $F$ (<em>frequency and/or exposure time</em>: F1 jarang–singkat, F2 sering–lama); parameter $P$ (<em>possibility of avoiding hazard</em>: P1 mungkin dihindari, P2 hampir mustahil); pembaruan probabilitas kejadian berbahaya rendah pada edisi 2023 (ISO 13849-1, 2023); sifat grafik Annex A yang informatif namun baku secara industri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PL_r$ adalah <em>Performance Level</em> minimum yang harus dicapai SRP/CS untuk mereduksi risiko bahaya ke tingkat yang dapat diterima. Skala PL terentang dari <code>PL a</code> ($10^{-5} \le PFH < 10^{-4}\text{ jam}^{-1}$) hingga <code>PL e</code> ($PFH < 10^{-7}\text{ jam}^{-1}$) (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan $PL_r$ dengan Annex A: (1) pastikan analisis dimulai tanpa mengandalkan fungsi SRP/CS yang sedang dirancang; (2) pilih S1 atau S2 berdasarkan cedera terparah yang wajar; (3) pilih F1 atau F2 berdasarkan paparan aktual (bila akses $\ge 1$ kali tiap 15 menit lazimnya F2); (4) pilih P1 atau P2 berdasarkan kecepatan bahaya dan jarak hindar; (5) baca jalur S–F–P ke output <code>a</code>–<code>e</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pintu masuk sel pemotong logam otomatis dibuka setiap 10 menit oleh operator; cedera amputasi dinilai <code>S2</code>, paparan sering <code>F2</code>, dan kecepatan pisau membuat menghindar hampir mustahil <code>P2</code> → jalur S2–F2–P2 menghasilkan <code>PLr = e</code>. Latihan: tentukan $PL_r$ untuk fungsi E-Stop pada konveyor pemindahan karton lambat (cedera memar ringan, jarang terpapar, mudah menghindar).</p>
  <h4>Batas Cakupan</h4>
  <p>Grafik Annex A berlaku untuk menentukan target pengurangan risiko pada sistem kontrol mesin. Metode matriks risiko K3 perusahaan yang lebih luas dibahas pada rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan input identifikasi bahaya dari Bab 1.B dan menetapkan target yang harus dicapai oleh rancangan arsitektur di Bab 8.B–F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan S2 menjadi S1 semata karena operator memakai sarung tangan, atau menurunkan F2 menjadi F1 agar biaya komponen turun tanpa justifikasi terdokumentasi.</p>
  </details>
  <details>
  <summary><h3>B. Lima Kategori Arsitektur SRP/CS: B, 1, 2, 3, dan 4</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perilaku struktural dan ketahanan gangguan dari kelima Kategori arsitektur ISO 13849-1:2023 (B, 1, 2, 3, dan 4) untuk memetakan komponen fisik ke diagram blok keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori B: prinsip keselamatan dasar, kanal tunggal tanpa diagnostik; Kategori 1: kanal tunggal memakai komponen dan prinsip <em>well-tried</em>; Kategori 2: kanal tunggal + kanal uji (<em>test equipment</em>) berkala untuk diagnostik; Kategori 3: dua kanal redundan + deteksi gangguan (gangguan tunggal tidak menghilangkan fungsi); Kategori 4: redundansi dua kanal + deteksi dini mencegah akumulasi gangguan (DC tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori adalah klasifikasi SRP/CS berdasarkan ketahanannya terhadap gangguan dan perilakunya setelah terjadi gangguan (ISO 13849-1, 2023). Kategori B, 1, 2 berstruktur kanal tunggal ($HFT = 0$ untuk B/1), sedangkan Kategori 3 dan 4 berstruktur kanal ganda ($HFT = 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan Kategori: (1) periksa target $PL_r$ yang harus dicapai (<code>PL e</code> mewajibkan Kategori 4 atau kombinasi ketat dengan $PFH < 10^{-7}$); (2) pastikan apakah kegagalan tunggal harus langsung terdeteksi sebelum permintaan berikutnya; (3) gambarkan diagram blok yang membedakan jalur Input (I), Logika (L), Output (O), dan kanal uji/pemantauan (TE/OM).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi <code>SF-02</code> (<code>PLr = d</code>) untuk pintu akses menggunakan dua sakelar RFID terpisah menuju <em>Safety PLC</em> dua kanal dan dua kontaktor seri ber-EDM sehingga memenuhi arsitektur Kategori 3. Latihan: jelaskan mengapa sistem Kategori 2 tidak cocok untuk fungsi yang diminta terus-menerus tanpa kesempatan menjalankan <em>test pulse</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kategori sendiri belum cukup menentukan PL; harus dipadukan dengan nilai $MTTF_D$, $DC_{avg}$, dan skor CCF sebagaimana diuraikan pada subbab C hingga E.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan konsep redundansi kualitatif Bab 2.D ke dalam klasifikasi struktural formal ISO 13849-1:2023.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem kanal ganda otomatis mencapai Kategori 4 tanpa memperhitungkan apakah $DC_{avg}$ sudah mencapai tingkat <em>High</em> ($\ge 99\%$) dan akumulasi gangguan benar-benar dicegah.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi MTTFD Tiap Kanal dan Nilai B10D Komponen Elektromekanis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu rata-rata menuju kegagalan berbahaya ($MTTF_D$) untuk setiap kanal menggunakan data $B_{10D}$ pabrikan serta menggabungkan banyak komponen melalui metode <em>parts count</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi dari $B_{10D}$ (jumlah siklus hingga 10% populasi mengalami kegagalan berbahaya) ke $MTTF_D$ berdasarkan frekuensi kerja tahunan ($n_{op}$); kelas $MTTF_D$: <em>Low</em> (3–<10 tahun), <em>Medium</em> (10–<30 tahun), <em>High</em> (30–100 tahun, dibatasi pada <em>cap</em> 100 tahun); rumus penggabungan seri <em>parts count</em> (Annex D ISO 13849-1, 2023); simetrisasi dua kanal asimetris; prosedur alternatif tanpa $MTTF_D$ (Klausul 6.1.9 edisi 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n_{op} = (d_{op} \times h_{op} \times 3600) / t_{cycle}$ adalah jumlah siklus operasi per tahun; $MTTF_D = B_{10D} / (0{,}1 \times n_{op})$ dalam satuan tahun (ISO 13849-1, 2023, Annex C &amp; D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu kanal berisi $k$ komponen seri: $$\frac{1}{MTTF_{D,\text{kanal}}} = \sum_{i=1}^{k} \frac{1}{MTTF_{D,i}}$$. Untuk dua kanal berbeda, lakukan simetrisasi: $MTTF_D = \frac{2}{3} \left[MTTF_{D,C1} + MTTF_{D,C2} - \frac{1}{\frac{1}{MTTF_{D,C1}} + \frac{1}{MTTF_{D,C2}}}\right]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontaktor memiliki $B_{10D} = 1{.}300{.}000$ siklus. Bila mesin bekerja $d_{op}=250$ hari/tahun, $h_{op}=16$ jam/hari, dan $t_{cycle}=30\text{ s}$, maka $n_{op} = (250\times16\times3600)/30 = 480{.}000$ siklus/tahun. Maka $MTTF_D = 1{.}300{.}000 / (0{,}1 \times 480{.}000) = 27{,}1\text{ tahun}$ (<em>Medium</em>). Latihan: hitung $MTTF_D$ gabungan satu kanal berisi sakelar pintu ($MTTF_D = 45$ thn) dan kontaktor ($MTTF_D = 27{,}1$ thn).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $B_{10D}$ selalu bergantung pada beban listrik aktual (AC-15/DC-13/AC-3) dari lembar data pabrikan. Jika data pabrikan tidak tersedia untuk komponen mekanik/fluida tertentu, edisi 2023 menyediakan alternatif Klausul 6.1.9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data keandalan kontaktor/sakelar dari Bab 6.D ke dalam perhitungan kuantitatif PL akhir di Bab 8.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $B_{10D}$ mekanis tanpa beban untuk menghitung umur kontak yang sebenarnya memutus beban induktif penuh.</p>
  </details>
  <details>
  <summary><h3>D. Diagnostic Coverage (DC dan DCavg) menurut Annex E</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan persentase kegagalan berbahaya yang mampu terdeteksi oleh mekanisme diagnostik otomatis (<em>Diagnostic Coverage</em>) serta menghitung rata-rata berbobot $DC_{avg}$.</p>
  <h4>Poin bahasan</h4>
  <p>Empat rentang klasifikasi DC: <em>None</em> (<60%), <em>Low</em> (60%–<90%), <em>Medium</em> (90%–<99%), <em>High</em> ($\ge 99\%$); contoh sumber diagnostik Tabel E.1 ISO 13849-1 (2023): pemantauan diskrepansi kanal ganda (hingga 99%), <em>test pulse</em> input, pemantauan <em>mirror contact</em> EDM (99%), dan <em>cross-monitoring</em> PLC; rumus pembobotan $DC_{avg}$ terhadap laju kegagalan tiap komponen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Diagnostic Coverage</em> ($DC$) adalah rasio antara laju kegagalan berbahaya yang terdeteksi ($\lambda_{DD}$) terhadap total laju kegagalan berbahaya ($\lambda_{D} = \lambda_{DD} + \lambda_{DU}$) (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$DC_{avg} = \frac{\sum_{i} \frac{DC_i}{MTTF_{D,i}}}{\sum_{i} \frac{1}{MTTF_{D,i}}}$$. Prosedur: (1) tetapkan $DC_i$ untuk setiap komponen berdasarkan Tabel E.1; (2) perhatikan bahwa <em>fault masking</em> pada sakelar seri (Bab 4.E) menurunkan $DC_i$ sakelar tersebut; (3) klasifikasikan hasil $DC_{avg}$ ke <em>None</em>, <em>Low</em>, <em>Medium</em>, atau <em>High</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kanal berisi satu sakelar ($MTTF_D = 100$ thn, $DC = 99\%$) dan satu kontaktor ber-EDM ($MTTF_D = 25$ thn, $DC = 99\%$) menghasilkan $DC_{avg} = (0{,}99/100 + 0{,}99/25)/(1/100 + 1/25) = 99\%$ (<em>High</em>). Jika EDM dicabut sehingga $DC$ kontaktor turun ke 0%, $DC_{avg}$ anjlok menjadi $19{,}8\%$ (<em>None</em>). Latihan: hitung dampak penghilangan EDM terhadap $DC_{avg}$ pada sistem dengan $MTTF_D$ sakelar 50 thn.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi Tabel E.1 merupakan metode penyederhanaan yang sah untuk sebagian besar SRP/CS mesin. Sistem elektronika kustom dengan FMEA perangkat keras penuh memerlukan perhitungan $\lambda_{DD}/\lambda_D$ khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peringatan <em>fault masking</em> dari Bab 4.E dan memverifikasi nilai <em>cross-monitoring</em> EDM dari Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim $DC = 99\%$ untuk sakelar pintu tunggal hanya karena disambungkan ke <em>Safety PLC</em> mahal.</p>
  </details>
  <details>
  <summary><h3>E. Common Cause Failure (CCF) dan Kriteria Skor Minimum 65 Poin (Annex F)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi dan merancang tindakan pencegahan kegagalan sebab bersama (<em>Common Cause Failure</em>) pada sistem redundan agar mencapai skor minimal 65 dari 100 poin sesuai Annex F ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian CCF (satu kejadian seperti lonjakan tegangan, panas berlebih, atau kesalahan desain meruntuhkan kedua kanal sekaligus); tujuh kategori penilaian Tabel F.1: pemisahan fisik, keragaman (<em>diversity</em>), desain/aplikasi, penilaian/analisis, kompetensi/pelatihan, dan perlindungan lingkungan; ambang kelulusan wajib $\ge 65/100$ poin untuk Kategori 2, 3, dan 4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Common Cause Failure</em> (CCF) adalah kegagalan beberapa komponen yang berasal dari satu kejadian tunggal, sehingga redundansi kanal ganda hilang secara serempak (ISO 13849-1, 2023, Annex F).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur skoring CCF Tabel F.1: (1) periksa pemisahan fisik kabel (15 poin) dan jarak antar-elemen logika; (2) periksa keragaman teknologi/komponen (20 poin); (3) periksa proteksi tegangan berlebih dan beban (15 poin); (4) nilai prosedur FMEA/evaluasi lingkungan (5–25 poin); (5) jumlahkan total—jika $<65$ poin, tambahkan tindakan mitigasi fisik sebelum mengklaim Kategori 3/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua kontaktor sejenis bersebelahan dalam satu panel tanpa pemisah kabel namun mendapat proteksi <em>overvoltage</em> (+15), pelatihan teknisi (+5), komponen <em>well-tried</em> (+5), EMC sesuai standar (+25), serta kajian FMEA (+10) dan pemisahan termal (+10) menghasilkan skor 70 poin (LULUS $\ge 65$). Latihan: audit skor CCF hipotetis untuk dua sakelar pintu identik yang ditarik dalam satu kabel <em>multi-core</em> tanpa perisai.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode poin Annex F adalah pendekatan kuantifikasi rekayasa standar mesin; pemodelan faktor $\beta$ penuh (<em>beta-factor model</em>) untuk sistem proses berisiko ekstrem mengikuti IEC 61508.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pemisahan jalur EMC (Bab 6.E) dan redundansi dua kanal (Bab 8.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan dua kanal sensor di dalam satu selubung kabel sempit tanpa pelindung lalu mengabaikan pengecekan skor CCF saat audit keselamatan.</p>
  </details>
  <details>
  <summary><h3>F. Penggabungan Subsistem dan Verifikasi PFH terhadap PLr (Tabel 9)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan nilai <em>PFH</em> atau <em>PL</em> dari beberapa subsistem (Input, Logika, Output) guna memverifikasi apakah arsitektur akhir memenuhi atau melampaui target $PL_r$.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 9 / grafik hubungan Kategori–$MTTF_D$–$DC_{avg}$ terhadap PL; aturan penjumlahan langsung $PFH_{total} = \sum PFH_i$ bila semua nilai PFH diketahui (ISO 13849-1, 2023); aturan konservatif kombinasi PL tanpa angka PFH (dibatasi PL terendah dan jumlah subsistem dengan PL terendah tersebut); pengenalan perangkat lunak bantu seperti SISTEMA (IFA).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PFH$ (<em>average frequency of a dangerous failure per hour</em>) menyatakan probabilitas kegagalan berbahaya per jam: PL a ($10^{-5}$ s.d. $<10^{-4}$), PL b ($3\times 10^{-6}$ s.d. $<10^{-5}$), PL c ($10^{-6}$ s.d. $<3\times 10^{-6}$), PL d ($10^{-7}$ s.d. $<10^{-6}$), PL e ($<10^{-7}$) (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode penjumlahan PFH: $$PFH_{\text{fungsi}} = PFH_I + PFH_L + PFH_O$$. Syarat lulus: (1) $PFH_{\text{fungsi}}$ jatuh di rentang $\le PL_r$; dan (2) tidak ada satu pun subsistem tunggal yang memiliki PL di bawah $PL_r$. Jika ada $>3$ subsistem dengan PL terendah sama (tanpa angka PFH), PL keseluruhan turun satu tingkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi pintu sel robot memiliki <code>PLr = d</code> ($PFH < 10^{-6}\text{ jam}^{-1}$). Subsistem Input RFID: $PFH_I = 1{,}5\times 10^{-8}$; <em>Safety PLC</em>: $PFH_L = 8{,}0\times 10^{-9}$; dua kontaktor seri Kategori 3: $PFH_O = 4{,}3\times 10^{-8}$. Total $PFH = 6{,}6\times 10^{-8}\text{ jam}^{-1}$ → mencapai <code>PL e</code> (MELAMPAUI <code>PLr = d</code>). Latihan: periksa apakah empat subsistem berlabel <code>PL d</code> tanpa data PFH masih bisa mencapai <code>PL d</code> menurut metode konservatif Tabel 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengajarkan perhitungan prinsip manual dan pemeriksaan silang; penguasaan antarmuka perangkat lunak spesifik vendor seperti SISTEMA berada di luar cakupan inti buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan perhitungan ISO 13849-1:2023 dan membuka perbandingan terhadap pendekatan SIL IEC 62061 pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memilih <em>Safety PLC</em> berlabel PL e lalu mengabaikan fakta bahwa sensor input bernilai PL c otomatis membatasi seluruh fungsi keselamatan maksimal di PL c.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Safety Integrity Level (SIL) menurut IEC 62061:2021+AMD2:2026</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan SIL untuk sistem kontrol keselamatan mesin menurut IEC 62061:2021 beserta pembaruan AMD1:2024 dan AMD2:2026, korelasi PL–SIL, konsep HFT dan SFF, fungsi reaksi gangguan, serta kriteria memilih antara ISO 13849-1 dan IEC 62061.</p>
  <details>
  <summary><h3>A. Cakupan dan Pembaruan IEC 62061:2021, AMD1:2024, dan AMD2:2026</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ruang lingkup IEC 62061:2021 sebagai standar keselamatan fungsional sistem kontrol elektrik/elektronik/terprogram (SCS) beserta pembaruan teknis pentingnya hingga AMD2:2026.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi IEC 62061 di bawah payung induk IEC 61508 untuk sektor mesin; ruang lingkup teknologi elektrik, elektronik, dan <em>programmable electronic</em> (serta referensi lintas subsistem non-listrik); penyelarasan istilah dengan ISO 13849-1 sejak edisi 2021; ringkasan pembaruan AMD1 (2024) dan AMD2 (2026) terkait <em>mode of operation</em>, <em>fault reaction function</em>, dan diagnostik (IEC, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SCS (<em>Safety-Related Control System</em>) dalam IEC 62061 (2021) adalah bagian sistem kontrol mesin yang bertanggung jawab menjalankan fungsi keselamatan untuk mencapai atau mempertahankan keadaan aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan penerapan IEC 62061: (1) pastikan apakah sistem kontrol didominasi subsistem elektrik/elektronik/PLC terprogram; (2) periksa apakah proyek mensyaratkan dokumentasi <em>SIL</em> (<em>Safety Integrity Level 1–3</em>); (3) selalu rujuk versi konsolidasi terbaru (IEC 62061:2021+AMD1:2024+AMD2:2026) untuk klausul diagnostik dan isolasi kanal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik manufaktur multinasional yang sudah memiliki tim proses berbasis IEC 61508/SIL memilih menggunakan IEC 62061:2021 untuk jalur mesin perakitan otomatis agar kosakata audit seragam. Latihan: sebutkan dua perbedaan cakupan teknologi antara IEC 62061 dan ISO 13849-1 ketika mesin juga memakai aktuator hidrolik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat tinggi mengenai <em>safety integrity</em> perangkat lunak <em>embedded</em> kompleks dan sertifikasi pabrikan komponen merujuk langsung ke seri penuh IEC 61508.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan pendekatan SIL dengan pendekatan PL yang telah dibahas lengkap di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip edisi lama IEC 62061:2005 yang sudah digantikan penuh oleh edisi 2021 beserta amandemen 2024 dan 2026.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi antara SIL (1–3) dan PL (a–e) Berdasarkan PFH</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan kesetaraan kuantitatif antara <em>Safety Integrity Level</em> (SIL 1, 2, 3) dan <em>Performance Level</em> (PL a–e) menggunakan rentang probabilitas kegagalan berbahaya per jam ($PFH$).</p>
  <h4>Poin bahasan</h4>
  <p>Tabel korelasi resmi ISO 13849-1 (2023) dan IEC 62061 (2021): PL a (di bawah SIL 1), PL b–c ($\leftrightarrow$ SIL 1, $10^{-6}$ s.d. $<10^{-5}$), PL d ($\leftrightarrow$ SIL 2, $10^{-7}$ s.d. $<10^{-6}$), PL e ($\leftrightarrow$ SIL 3, $10^{-8}$ s.d. $<10^{-7}$); alasan tidak ada SIL 4 pada mesin pabrik umum; keterbatasan konversi langsung tanpa memeriksa persyaratan kegagalan sistematis (<em>systematic capability</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$SIL$ adalah level diskrit (1 hingga 3 untuk mesin) yang menyatakan efektivitas pengurangan risiko acak dan sistematis (IEC, 2021). Kesetaraan kuantitatifnya bertumpu pada kesamaan rentang $PFH$ (<em>average frequency of a dangerous failure per hour</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan PL–SIL: (1) pastikan kedua sistem beroperasi pada <em>high/continuous demand mode</em>; (2) bandingkan angka $PFH$ numerik ($\text{jam}^{-1}$), bukan sekadar nama label; (3) verifikasi kesetaraan toleransi gangguan dan <em>systematic capability</em> (misalnya SIL 2 mensyaratkan $SC \ge 2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>light curtain</em> bersertifikat <code>SIL 3 / PL e</code> ($PFH = 1{,}2\times 10^{-8}\text{ jam}^{-1}$) dapat dipasangkan dengan <em>Safety PLC</em> <code>SIL 3 / PL e</code> dalam proyek berbasis ISO 13849-1 maupun IEC 62061. Latihan: bila seorang pemasok menawarkan relai berlabel <code>SIL 1</code> ($PFH = 4\times 10^{-6}\text{ jam}^{-1}$), apakah relai tersebut layak untuk <code>PLr = d</code>?</p>
  <h4>Batas Cakupan</h4>
  <p>Korelasi ini berlaku untuk mode permintaan tinggi/kontinu pada mesin; tidak berlaku otomatis untuk menyamakan PL dengan SIL mode rendah (<em>low demand</em> IEC 61511).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil perhitungan PFH pada Bab 8.F dengan konsep batasan arsitektur IEC 62061 pada Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua perangkat SIL 1 bisa disambung paralel begitu saja untuk mengklaim pencapaian SIL 2 tanpa analisis CCF dan <em>systematic capability</em>.</p>
  </details>
  <details>
  <summary><h3>C. Hardware Fault Tolerance (HFT) dan Safe Failure Fraction (SFF)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kombinasi <em>Hardware Fault Tolerance</em> (HFT) dan <em>Safe Failure Fraction</em> (SFF) membatasi capaian maksimum SIL pada suatu subsistem menurut IEC 62061.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi HFT ($N$ gangguan berbahaya yang dapat ditoleransi tanpa kehilangan fungsi keselamatan); definisi SFF sebagai rasio kegagalan aman + kegagalan berbahaya terdeteksi terhadap seluruh kegagalan; pengelompokan batasan arsitektur subsistem (Tabel 6 IEC 62061); persyaratan <em>AMD2</em> (2026) ketika <code>SFF < 60%</code> dan <code>HFT = 0</code> menggunakan <em>well-tried components</em> atau <em>fault exclusion</em> (IEC, 2026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$$SFF = \frac{\sum \lambda_S + \sum \lambda_{DD}}{\sum \lambda_S + \sum \lambda_{DD} + \sum \lambda_{DU}}$$, di mana $\lambda_S$ adalah laju kegagalan aman, $\lambda_{DD}$ berbahaya terdeteksi, dan $\lambda_{DU}$ berbahaya tak terdeteksi (IEC, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek batas arsitektur (<em>SIL claim limit</em>): (1) hitung atau ambil nilai $SFF$ dan $HFT$ dari lembar data pabrikan/FMEA; (2) periksa rasio laju uji diagnostik terhadap laju permintaan (syarat $\ge 100$ bila diagnostik wajib pada $HFT=0$, sesuai AMD2:2026); (3) cocokkan pasangan $(SFF, HFT)$ dengan tabel batas SIL maksimum sebelum menjumlahkan $PFH$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu modul sensor memiliki $SFF = 75\%$ dan arsitektur kanal tunggal ($HFT = 0$). Sesuai ketentuan IEC 62061, klaim maksimum subsistem tersebut adalah <code>SIL 1</code>; untuk mencapai <code>SIL 2</code> atau <code>SIL 3</code>, diperlukan redundansi kanal ($HFT = 1$) atau peningkatan diagnostik hingga $SFF \ge 90\%$. Latihan: hitung $SFF$ jika $\lambda_S = 40$, $\lambda_{DD} = 50$, dan $\lambda_{DU} = 10$ (dalam FIT).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rincian metode FMDEA internal komponen semikonduktor oleh produsen chip berada di luar lingkup insinyur pengguna akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan padanan konseptual dari kombinasi Kategori dan $DC_{avg}$ pada Bab 8.B dan 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim SIL 3 hanya karena hasil penjumlahan $PFH$ kecil, padahal arsitektur <code>HFT = 0</code> dengan <code>SFF < 90%</code> melanggar batasan arsitektur (<em>architectural constraint</em>).</p>
  </details>
  <details>
  <summary><h3>D. Fault Reaction Function dan Isolasi Kanal Gangguan (AMD2:2026)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang respons sistem ketika diagnostik otomatis mendeteksi kegagalan berbahaya, termasuk pengecualian isolasi kanal sementara sebagaimana diperjelas oleh IEC 62061:2021/AMD2:2026.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan umum Klausul 7.4.3.1: deteksi kegagalan berbahaya pada subsistem <code>HFT >= 1</code> harus memicu <em>fault reaction function</em> menuju <em>safe state</em>; larangan <em>restart</em> operasi normal sebelum gangguan diperbaiki; pembaruan Klausul 7.4.3.2 AMD2 (2026) tentang isolasi kanal rusak pada mesin tertentu yang tidak aman dihentikan seketika (dengan batas waktu perbaikan maksimum dan reduksi risiko kompensasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fault reaction function</em> adalah tindakan terprogram/terkabel yang dieksekusi segera setelah diagnostik menemukan kegagalan berbahaya guna mempertahankan atau mencapai keadaan aman (IEC, 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perancangan respons gangguan: (1) tetapkan keadaan aman default bila gangguan terdeteksi (lazimnya <em>de-energize</em>); (2) pastikan fungsi pemulihan terkunci (<em>lockout</em>) hingga perbaikan diverifikasi; (3) bila isolasi kanal sementara diizinkan (untuk <code>HFT >= 1</code>), tetapkan batas waktu perbaikan maksimum (<em>MTTR</em>) dan tindakan reduksi risiko sementara (misalnya membatasi kecepatan atau menutup area).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tungku peleburan kontinu, penghentian seketika dapat memicu bahaya ledakan uap. Menurut Klausul 7.4.3.2 AMD2:2026, kanal sensor suhu yang rusak diisolasi sementara sambil mempertahankan kanal sehat + menurunkan laju produksi hingga perbaikan selesai dalam batas waktu yang ditetapkan. Latihan: rumuskan <em>fault reaction</em> yang tepat untuk kerusakan satu kanal E-Stop pada konveyor pembotolan.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain sistem <em>fault-tolerant</em> tingkat pesawat terbang atau pembangkit nuklir dengan redundansi <em>2oo3/2oo4</em> kompleks berada di luar cakupan mesin industri dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke prinsip <em>safe state</em> (Bab 2.C) dan menjadi input langsung saat menguji injeksi gangguan di Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan mesin terus berjalan berhari-hari dalam kondisi 'degradasi satu kanal' tanpa alarm aktif maupun batas waktu perbaikan maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Praktis Memilih ISO 13849-1 vs IEC 62061</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan secara objektif apakah proyek otomasi mesin tertentu sebaiknya didokumentasikan memakai ISO 13849-1:2023, IEC 62061:2021+AMD2:2026, atau kombinasi terkelola keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan ISO 13849-1 (multi-teknologi: elektrik, mekanik, hidrolik, pneumatik; akrab di OEM Eropa dan produsen mesin standar); keunggulan IEC 62061 (berfokus pada sistem elektronik/terprogram kompleks, selaras dengan IEC 61508); metode gabungan yang diizinkan (memakai subsistem bersertifikat SIL di dalam arsitektur PL menggunakan tabel korelasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi <em>hybrid integration</em> memungkinkan perancang menggunakan komponen bersertifikat SIL (seperti VFD atau <em>Safety PLC</em>) sebagai subsistem dalam perhitungan $PFH$ total menurut ISO 13849-1:2023 (ISO, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi standar proyek: (1) periksa kontrak pelanggan, regulasi regional, dan standar Tipe C mesin; (2) bila mesin mengombinasikan kontrol elektrik dengan katup hidrolik/pneumatik, utamakan ISO 13849-1:2023; (3) bila sistem murni elektronik kompleks dengan antarmuka jaringan/proses berorientasi SIL, pertimbangkan IEC 62061:2021; (4) kunci satu standar utama dalam SRS agar tidak terjadi pencampuran aturan tak konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini pengemasan mekanik dengan banyak aktuator pneumatik memilih ISO 13849-1:2023 sebagai standar induk, sementara data $PFH_D$ untuk VFD penggerak servo diambil dari sertifikasi SIL 2 IEC 62061 pabrikan. Latihan: berikan rekomendasi standar (beserta alasannya) untuk mesin <em>press</em> hidrolik dan sistem kontrol terdistribusi penanganan material elektronik penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan dari sisi penerapan desain otomasi. Tinjauan hukum sertifikasi CE/UKCA atau regulasi ekspor per negara di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan kedua pilar <em>functional safety</em> dan menyiapkan pembaca masuk ke implementasi <em>Safety PLC</em> serta <em>safety fieldbus</em> pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan <em>fault exclusion</em> ISO 13849 dengan aturan SFF IEC 62061 dalam satu subsistem demi memilih angka paling menguntungkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Safety PLC, Relai Keselamatan, dan Jaringan Komunikasi Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori PL/SIL ke perangkat pemroses logika aktual: perbandingan relai keselamatan vs Safety PLC, arsitektur dual-prosesor, blok fungsi tersertifikasi, protokol safety fieldbus (prinsip black channel), dan pencegahan kesalahan sistematis perangkat lunak.</p>
  <details>
  <summary><h3>A. Perbandingan Relai Keselamatan Kabel Keras vs Safety PLC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih platform logika keselamatan paling ekonomis dan tepat guna antara relai keselamatan konvensional, <em>safety controller</em> terkonfigurasi, dan <em>Safety PLC</em> modular.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik relai keselamatan (1–3 fungsi sederhana, murah, tanpa <em>software validation</em>, minim diagnostik); <em>configurable safety relay</em> (4–16 fungsi menengah, antarmuka konfigurasi grafis sederhana); <em>Safety PLC</em> (banyak zona, integrasi <em>safety fieldbus</em>, diagnostik detail ke HMI, fleksibel saat ekspansi); pertimbangan titik impas (<em>break-even</em>) biaya dan kompleksitas perawatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety PLC</em> (<em>Programmable Electronic Safety Controller</em>) adalah pengontrol logika bersertifikat SIL 3 / PL e yang memproses logika keselamatan melalui arsitektur perangkat keras redundan dan perangkat lunak berstandar (IEC, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi platform logika: (1) hitung jumlah input keselamatan (E-Stop, pintu, tirai cahaya) dan jumlah zona output independen; (2) periksa kebutuhan diagnostik rinci ke HMI/SCADA; (3) jika $\le 3$ zona sederhana tanpa kebutuhan ekspansi, gunakan relai kabel keras; jika $>4$ zona dengan logika silang antar-sel, pilih <em>configurable controller</em> atau <em>Safety PLC</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin bor meja mandiri dengan 1 E-Stop dan 1 pintu pengaman paling efisien memakai satu relai keselamatan dua kanal. Sebaliknya, lini perakitan mobil dengan 24 pintu, 8 tirai cahaya, dan 12 zona E-Stop sangat tepat memakai <em>Safety PLC</em> berjaringan. Latihan: bandingkan estimasi kabel, biaya rekayasa, dan kemudahan <em>troubleshooting</em> kedua platform untuk sel mesin dengan 6 pintu dan 4 E-Stop.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi merek dagang atau pemrograman vendor spesifik (seperti TIA Portal, Studio 5000 GuardLogix, atau TwinSAFE) tidak menjadi tujuan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan desain pengkabelan E-Stop (Bab 3.E) menuju detail arsitektur internal <em>Safety PLC</em> pada Bab 10.B–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai puluhan relai keselamatan yang dirangkai silang rumit pada mesin besar sehingga sulit dilacak dan rentan salah pengkabelan saat perawatan.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Internal Safety PLC: Dual-Channel dan Cross-Monitoring</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana prosesor <em>Safety PLC</em> mencegah kegagalan perangkat keras internal melalui redundansi prosesor, pembandingan silang, dan uji <em>watchdog</em> kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep arsitektur <em>1oo2D</em> (<em>one-out-of-two with diagnostics</em>) atau prosesor <em>diverse</em> di dalam satu modul; siklus eksekusi <em>cross-check</em> hasil kalkulasi kedua CPU sebelum mengaktifkan output; memori terproteksi CRC/ECC; pemantauan <em>watchdog timer</em> perangkat keras; perbedaan mendasar dengan memori dan siklus pemindaian PLC standar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arsitektur <em>1oo2D</em> menjalankan logika secara paralel pada dua saluran pemroses independen dengan diagnostik silang kontinu; bila hasil keduanya berbeda, sistem langsung memaksa keluaran ke <em>safe state</em> (IEC, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi integrasi I/O <em>Safety PLC</em>: (1) pastikan input dual-kanal menggunakan terminal berpasangan sesuai panduan pabrikan; (2) periksa konfigurasi <em>discrepancy time</em> dan <em>test pulse</em>; (3) pastikan PLC standar (non-safety) hanya boleh <em>membaca</em> status keselamatan (<em>read-only tag</em>) dan tidak pernah bisa menulis paksa (<em>force</em>) ke koil output keselamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bit memori RAM di CPU A <em>Safety PLC</em> mengalami perubahan tak terduga (<em>bit flip</em>) akibat radiasi/transien. Saat CPU A dan CPU B membandingkan <em>checksum</em> hasil logika di akhir siklus <em>scan</em>, ketidakcocokan langsung terdeteksi sehingga seluruh modul output keselamatan dimatikan. Latihan: sebutkan dua bahaya apabila seorang programmer memetakan bit <em>bypass</em> dari layar HMI langsung ke fungsi keselamatan di <em>Safety PLC</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan mikroelektronika silikon CPU, desain ASIC, dan algoritme koreksi galat tingkat gerbang logika merupakan domain desain semikonduktor pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pemenuhan Kategori 4 / SIL 3 dan menjadi dasar perlindungan siber terhadap manipulasi memori logika pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan CPU PLC biasa yang diberi dua baris kode duplikat dalam satu prosesor dengan <em>Safety PLC</em> yang memiliki pemisahan perangkat keras asli.</p>
  </details>
  <details>
  <summary><h3>C. Blok Fungsi Keselamatan Bersertifikat (Certified Safety Function Blocks)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan blok fungsi keselamatan siap pakai yang telah divalidasi pabrikan (E-Stop, Guard, Two-Hand, EDM, Muting) guna menekan risiko kesalahan pemrograman.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan menggunakan <em>certified FB</em> (seperti <code>SF_EmergencyStop</code>, <code>SF_GuardMonitoring</code>, <code>SF_Equivalent</code>, <code>SF_TwoHandControlTypeIII</code>, <code>SF_EDM</code>, <code>SF_MutingSeq</code> menurut standar PLCopen Safety); larangan menulis ulang logika diskrepansi atau <em>edge-triggered reset</em> manual jika blok resmi tersedia; verifikasi parameter konfigurasi blok (<code>Activate</code>, <code>S_Reset</code>, <code>DiscrepancyTime</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blok fungsi keselamatan bersertifikat adalah modul logika baku (<em>pre-verified</em>) yang perilaku dan penanganan gangguannya telah diuji terhadap standar internasional seperti IEC 61131-3 / PLCopen Safety (IEC, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perakitan program keselamatan terstruktur: (1) petakan setiap <code>SF-xx</code> dari SRS ke blok fungsi bersertifikat yang sesuai; (2) tetapkan parameter waktu (misalnya <code>DiscrepancyTime</code> dan <code>MonitoringTime</code> EDM) berdasarkan karakteristik fisik perangkat keras; (3) hindari menyambungkan logika non-safety langsung ke pin kendali <code>Reset</code> atau <code>Override</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: insinyur menggunakan blok <code>SF_EDM</code> untuk memantau umpan balik dua kontaktor motor; jika sinyal <code>Feedback</code> tidak kembali menjadi <code>TRUE</code> dalam 200 ms setelah output mati, blok secara otomatis mengunci keluaran dalam status <em>fault</em>. Latihan: susun daftar blok fungsi keselamatan dan parameter input kritisnya untuk sistem satu tombol E-Stop + satu pintu ber-interlock + dua kontaktor seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintaks bahasa pemrograman spesifik satu merek tidak diuraikan; pembahasan berfokus pada konsep logika <em>safety function block</em> lintas platform.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan persyaratan reset (Bab 3.D) dan EDM (Bab 6.D) ke logika perangkat lunak, serta terkait langsung dengan Annex N (Bab 10.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat rangkaian <em>self-latching</em> dan timer <em>reset</em> manual menggunakan logika tangga standar karena tidak memahami parameter pin pada blok keselamatan bersertifikat.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Safety Fieldbus dan Prinsip Black Channel (IEC 61784-3)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bagaimana protokol komunikasi keselamatan industri (seperti PROFIsafe, CIP Safety, FSoE) mengirim data keselamatan secara andal di atas jaringan Ethernet standar.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>black channel</em>: media kabel, <em>switch</em>, dan protokol dasar (PROFINET, EtherNet/IP, EtherCAT) dianggap 'tak tepercaya'; lapisan keselamatan di atasnya mendeteksi semua galat transmisi (kerusakan bit, duplikasi, kehilangan, salah urutan, penundaan, salah alamat) memakai <em>CRC</em>, nomor urut, <em>timestamp/watchdog</em>, dan ID unik; dampak latensi jaringan terhadap waktu respons total $T_{total}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Black channel</em> adalah konsep di mana jalur komunikasi fisik tidak perlu memenuhi persyaratan keselamatan fungsional karena seluruh mekanisme deteksi kesalahan dijamin oleh lapisan protokol keselamatan ujung-ke-ujung (IEC 61784-3, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi <em>safety network</em>: (1) verifikasi alamat keselamatan (<em>F-Address</em> / <em>Safety ID</em>) bersifat unik di seluruh pabrik; (2) tetapkan parameter <em>watchdog timeout</em> jaringan ($T_{wd}$) sesuai beban trafik maksimum; (3) masukkan $T_{wd}$ ke dalam anggaran waktu respons total $T_{total}$ (Bab 2.C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Safety PLC</em> pusat berkomunikasi dengan enam blok remote I/O keselamatan melalui PROFIsafe pada kabel Ethernet standar yang juga membawa trafik HMI. Jika sebuah <em>switch</em> hang selama lebih dari 150 ms, mekanisme <em>watchdog</em> PROFIsafe otomatis menjatuhkan seluruh output keselamatan ke posisi aman. Latihan: sebutkan empat jenis gangguan paket jaringan yang wajib dideteksi lapisan <em>black channel</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme keamanan siber jaringan Ethernet dan segmentasi VLAN/firewall terhadap serangan <em>spoofing</em> atau <em>DoS</em> dibahas mendalam di Bab 13 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke anggaran waktu respons (Bab 2.C) dan menjadi titik kritis pertemuan keselamatan–keamanan siber (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap protokol <em>safety fieldbus</em> otomatis terlindung dari serangan <em>Denial of Service</em> (DoS) di jaringan pabrik sehingga tidak perlu segmentasi firewall.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Kegagalan Sistematis Perangkat Lunak Keselamatan (Annex N)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kaidah dasar penulisan dan pengelolaan kode keselamatan untuk menghindari kegagalan sistematis sesuai Annex N ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan bahasa ke <em>Limited Variability Language</em> (LVL—seperti FBD/LD sederhana) dibandingkan bahasa umum (<em>Full Variability Language</em>); prinsip modularitas dan kode mudah dibaca; larangan <em>pointer</em> tak terbatas, rekursi, dan <em>jump</em> tak terkendali; kunci proteksi kata sandi serta verifikasi <em>checksum/signature</em> unik setelah kompilasi; ulasan kode independen (<em>code review</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety-related application software</em> (SRASW) adalah perangkat lunak spesifik mesin yang diunduh ke <em>Safety PLC</em> untuk mengeksekusi fungsi keselamatan (ISO 13849-1, 2023, Annex N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kontrol kualitas SRASW: (1) pastikan logika tersusun dalam blok fungsional yang merujuk langsung ke ID SRS; (2) dokumentasikan <em>Safety Signature / Checksum</em> resmi hasil kompilasi final; (3) batasi hak akses edit proyek dengan kata sandi kuat dan arsipkan salinan <em>offline</em> yang telah diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah validasi selesai, program <em>Safety PLC</em> memiliki tanda tangan digital <code>0x8F4A2C91</code>. Saat inspeksi rutin enam bulan kemudian, teknisi menemukan nilai berubah menjadi <code>0x3D11E04B</code> yang menandakan telah terjadi modifikasi tak sah dan mesin harus diuji ulang. Latihan: susun daftar periksa lima butir ulasan kode SRASW sebelum mengunduh program ke mesin produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan perangkat lunak sistem tertanam (<em>firmware</em> bahasa C/Assembly) menurut kategori <em>Full Variability Language</em> (IEC 61508-3) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pencegahan kegagalan sistematis (Bab 7.E), persiapan uji validasi (Bab 11), dan verifikasi integritas program (Bab 16.F).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan program <em>Safety PLC</em> tidak terkunci kata sandi atau meninggalkan catatan kode lama di dalam proyek aktif yang dapat memicu kebingungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Validasi, Verifikasi, dan Dokumentasi Fungsi Keselamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prosedur validasi dan verifikasi keselamatan berdasarkan Klausul 10 ISO 13849-1:2023 (yang menggantikan bagian normatif ISO 13849-2:2012), termasuk pengujian injeksi gangguan, pemeriksaan lingkungan dan EMC, penyusunan validation record, serta pengelolaan perubahan.</p>
  <details>
  <summary><h3>A. Prinsip Validasi Terpadu Klausul 10 ISO 13849-1:2023</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tepat antara verifikasi desain dan validasi akhir serta merancang rencana validasi yang independen dan menyeluruh sesuai Klausul 10 ISO 13849-1:2023.</p>
  <h4>Poin bahasan</h4>
  <p>Peralihan bagian normatif ISO 13849-2 (2012) menjadi Klausul 10 terpadu pada ISO 13849-1 (2023); perbedaan <em>verification</em> (apakah desain memenuhi spesifikasi tiap tahap?) vs <em>validation</em> (apakah SRP/CS terpasang memenuhi SRS pada kondisi nyata?); kombinasi wajib metode analisis dan pengujian fisik; independensi personel validator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Validation</em> adalah konfirmasi melalui pemeriksaan dan penyediaan bukti objektif bahwa persyaratan keselamatan tertentu pada SRS telah terpenuhi sepenuhnya oleh SRP/CS yang terpasang (ISO 13849-1, 2023, Klausul 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan <em>Validation Plan</em>: (1) daftarkan seluruh fungsi <code>SF-01</code> s.d. <code>SF-n</code> dari SRS; (2) tentukan untuk setiap fungsi metode uji (analisis skema, inspeksi visual, uji fungsi normal, uji injeksi gangguan); (3) tetapkan kriteria <em>Pass/Fail</em> terukur (waktu respons, kategori henti, perilaku <em>reset</em>); (4) jadwalkan pelaksanaan sebelum mesin diserahkan ke produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang insinyur tidak cukup hanya menyatakan tirai cahaya berhenti saat tangan dilewatkan (<em>uji fungsional</em>); validator juga harus memastikan jarak pemasangan aktual sesuai rumus $S$ dan sistem menolak <em>restart</em> bila satu kanal OSSD diputus. Latihan: buatkan tabel rencana validasi empat kolom (ID Fungsi, Aspek Diuji, Metode Uji, Kriteria Lulus) untuk <code>SF-01</code> (E-Stop).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kelayakan struktural mekanik dan uji emisi kebisingan pabrik berada pada protokol uji terima pabrik (FAT/SAT) non-kontrol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang uji akhir bagi seluruh rancangan Bagian I dan Bagian II, serta selaras dengan prosedur komisioning pada Buku 23.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan validasi hanya berdasarkan simulasi layar komputer tanpa benar-benar mengukur waktu berhenti fisik dan memicu gangguan kabel di mesin nyata.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa dan Pengujian Injeksi Gangguan (Fault Injection Testing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang dan melaksanakan pengujian injeksi gangguan (<em>fault injection</em>) secara aman untuk membuktikan perilaku Kategori 2, 3, dan 4 sesuai klaim desain.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis gangguan yang diuji: kabel terbuka (<em>open circuit</em>), hubung singkat ke 24 V DC / 0 V (<em>short circuit</em>), <em>cross-fault</em> antar-kanal, dan simulasi kontak kontaktor macet; memastikan pengujian dilakukan tanpa merusak perangkat keras atau membahayakan penguji; pembuktian deteksi gangguan pada siklus berjalan maupun permintaan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Fault injection testing</em> adalah simulasi terkendali kegagalan komponen atau kabel pada SRP/CS untuk memverifikasi apakah mekanisme diagnostik dan toleransi gangguan berfungsi sesuai kategori yang diklaim (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji injeksi gangguan: (1) pastikan area berbahaya telah diamankan atau beban daya mekanik diisolasi sementara bila berisiko; (2) putus satu kabel Kanal 1 E-Stop/pintu → verifikasi mesin berhenti/tidak dapat jalan dan muncul pesan diagnostik; (3) hubung singkatkan Kanal 1 dan Kanal 2 → verifikasi <em>test pulse</em> mendeteksi <em>cross-fault</em> dan mengunci <em>reset</em>; (4) kembalikan kabel ke kondisi normal dan uji fungsi ulang penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji pintu ber-interlock Kategori 3, validator melepas kabel NC Kanal 1 di terminal panel. Pintu kemudian dibuka dan ditutup kembali; sistem wajib menolak status <em>Ready</em> dan menampilkan alarm <em>Channel Discrepancy</em> hingga kabel disambung ulang. Latihan: tuliskan urutan lima langkah uji injeksi gangguan aman untuk verifikasi fungsi umpan balik EDM dua kontaktor seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji destruktif tegangan tinggi atau <em>short circuit</em> daya utama tiga fasa pada motor tidak pernah dilakukan langsung pada instalasi produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan klaim <em>cross-fault</em> (Bab 3.E), <em>fault masking</em> (Bab 4.E), dan <em>fault reaction function</em> (Bab 9.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang kembali jembatan sementara atau meninggalkan kabel uji terlepas setelah selesai melakukan <em>fault injection</em>, sehingga malah menciptakan bahaya baru.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Kondisi Lingkungan, Mekanis, dan EMC (Klausul 10.7 & Annex L)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa perangkat dan instalasi SRP/CS mampu bertahan menghadapi kondisi lingkungan operasi nyata (suhu, getaran, kelembapan, debu, dan EMI).</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan peringkat IP (<em>Ingress Protection</em>) sensor pintu/tirai cahaya terhadap semprotan air atau serbuk logam; pengecekan rentang suhu dan kelembapan di dalam panel; verifikasi pemisahan jalur kabel EMC dan <em>grounding</em> perisai; pemeriksaan ketahanan getaran mekanis pada baut aktuator <em>interlock</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi lingkungan menurut Klausul 10.7 ISO 13849-1 (2023) memastikan bahwa seluruh kondisi operasi yang ditentukan pada SRS berada di dalam batas spesifikasi pabrikan dan tahan gangguan eksternal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi lapangan: (1) cocokkan kode IP pada pelat nama perangkat dengan kondisi lapangan (<em>washdown</em>, berdebu, berminyak); (2) ukur suhu puncak di dalam panel tertutup saat mesin beroperasi penuh; (3) periksa fisik pemisahan kabel VFD dari kabel sensor keselamatan serta keberadaan <em>surge suppressor</em> pada koil kontaktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sel pencucian suku cadang menggunakan sakelar pintu IP54 yang tidak tahan kabut kimia; validasi lingkungan menandai ketidaksesuaian dan mewajibkan penggantian ke sensor RFID IP67/IP69K sebelum produksi dimulai. Latihan: buat daftar periksa empat item untuk validasi lingkungan dan EMC pada mesin pemotong kayu berdebu tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian ruang iklim (<em>thermal chamber</em>) dan uji imunitas laboratorium standar bukan bagian dari validasi di lantai pabrik pengguna akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti praktik tata letak EMC dari Bab 6.E dan menjadi bukti pendukung skor CCF lingkungan pada Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui instalasi sensor di area pengelasan tanpa memeriksa apakah percikan api atau medan magnet kuat dapat mengganggu deteksi sensor magnetik.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan Rekaman Validasi (Validation Record, Klausul 10.8)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun berkas <em>validation record</em> yang lengkap, tertelusur, dan siap diaudit sebagai bukti hukum maupun teknis pemenuhan standar keselamatan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen wajib <em>validation record</em> (Klausul 10.8 ISO 13849-1, 2023): identitas mesin dan nomor seri, versi dokumen SRS dan skema kelistrikan, perhitungan PL/SIL (PFH, CCF, DC), <em>checksum</em> program <em>Safety PLC</em>, hasil uji fungsional dan <em>fault injection</em> bertanggal, daftar temuan/tindakan korektif, serta tanda tangan validator dan penanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Validation record</em> adalah laporan terdokumentasi yang mengaitkan setiap persyaratan dalam SRS dengan hasil pengujian aktual yang membuktikan kepatuhan SRP/CS (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan dokumentasi validasi: (1) kumpulkan seluruh lampiran hasil ukur (<em>stopping time</em>, foto jarak aman, <em>screenshot</em> tanda tangan program); (2) pastikan seluruh temuan kategori gagal telah diperbaiki dan diuji ulang (<em>re-tested</em>); (3) arsipkan versi cetak dan digital <em>read-only</em> di repositori pemeliharaan pabrik bersama dokumen <em>Technical File</em> mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lima tahun setelah mesin beroperasi, auditor eksternal meminta bukti bahwa pintu sel robot telah memenuhi <code>PL d</code>. Insinyur membuka bundel <em>Validation Record</em> yang memuat perhitungan PFH, <em>signature</em> <code>0x8F4A2C91</code>, dan rekaman waktu berhenti 245 ms bertanda tangan validator. Latihan: identifikasi tiga dokumen paling krusial yang sering hilang dari <em>validation record</em> pada proyek modifikasi kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Format hukum deklarasi kesesuaian (<em>Declaration of Conformity</em>) mengikuti regulasi negara/wilayah masing-masing di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpan bukti dari Bab 7 (SRS), Bab 8–9 (kalkulasi PL/SIL), dan Bab 10 (<em>Safety Signature</em>), serta menjadi baseline audit perubahan Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Semua tombol E-Stop berfungsi baik' dalam satu baris laporan tanpa mencantumkan waktu henti terukur, kategori, atau ID fungsi yang diuji.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Perubahan dan Uji Ulang Berkala Selama Operasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan prosedur <em>Management of Change</em> (MOC) agar modifikasi perangkat keras, penggantian merek komponen, atau pembaruan perangkat lunak tidak diam-diam menurunkan PL/SIL.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu wajib tinjauan ulang validasi (mengganti kontaktor dengan tipe beda, mengubah waktu tunda <em>timer</em>, memodifikasi logika <em>Safety PLC</em>, menambah pintu/sensor baru); konsep <em>like-for-like replacement</em>; jadwal uji bukti fungsi rutin (misalnya memeriksa E-Stop dan pintu tiap minggu/bulan); peninjauan ulang <em>validation record</em> pasca-perubahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Like-for-like replacement</em> adalah penggantian komponen rusak dengan komponen identik merek, tipe, dan spesifikasi keandalannya sehingga tidak mengubah kalkulasi $PFH$ maupun kategori arsitektur (ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi modifikasi keselamatan: (1) jika komponen pengganti identik penuh, lakukan uji fungsi sederhana pasca-ganti; (2) jika berbeda spesifikasi/merek/fungsi, wajib jalankan analisis dampak PL/SIL baru dan uji validasi terfokus pada fungsi terkait; (3) perbarui nomor versi SRS, gambar skema, <em>checksum</em> program, dan <em>validation record</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi mengganti sakelar pintu RFID yang rusak dengan sakelar magnetik standar murah karena stok gudang habis. Perubahan ini melanggar <em>like-for-like</em> dan seketika menjatuhkan fungsi pintu dari <code>PL d</code> ke bawah standar karena pengkodean hilang. Latihan: buat diagram alir keputusan MOC tiga cabang untuk menanggapi penggantian sensor, perubahan waktu tunda VFD, dan pembaruan <em>firmware Safety PLC</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinjauan MOC khusus keamanan siber dan <em>patch</em> perangkat lunak SCADA dibahas secara khusus pada Bab 17.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bagian II (<em>functional safety</em>) dan menjembatani pembaca menuju kebutuhan perlindungan siber terhadap modifikasi tak sah pada Bagian III.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbarui versi <em>firmware Safety PLC</em> atau mengubah parameter <code>DiscrepancyTime</code> demi meredam alarm tanpa menguji ulang fungsi keselamatan terkait.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Lanskap Ancaman OT dan Titik Temu dengan Keselamatan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka Bagian III (keamanan siber OT) dengan membedakan prioritas IT dan OT, memetakan vektor ancaman pada PLC/SCADA, menyoroti risiko akses jarak jauh terhadap fungsi keselamatan, serta memperkenalkan standar acuan IEC 62443 dan NIST SP 800-82 Rev. 3 (2023).</p>
  <details>
  <summary><h3>A. Perbedaan Prioritas Keamanan IT (CIA) vs OT (AIC dan Keselamatan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan karakteristik operasional dan prioritas risiko antara lingkungan <em>Information Technology</em> (IT) dan <em>Operational Technology</em> (OT) agar kontrol keamanan yang diterapkan tidak justru mengganggu produksi maupun keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Triad CIA pada IT (<em>Confidentiality</em> → <em>Integrity</em> → <em>Availability</em>) vs prioritas terbalik pada OT (<em>Safety</em> → <em>Availability</em> → <em>Integrity</em> → <em>Confidentiality</em>); perbedaan batas latensi <em>real-time</em>, umur pakai perangkat (10–25 tahun), toleransi <em>reboot/patching</em>, serta konsekuensi fisik jika terjadi gangguan; alasan metode keamanan IT baku (seperti pemindaian port agresif) sering berbahaya di OT.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>OT (<em>Operational Technology</em>) adalah perangkat keras dan lunak yang mendeteksi atau menyebabkan perubahan melalui pemantauan maupun pengendalian langsung terhadap proses fisik, perangkat, dan infrastruktur pabrik (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji keselarasan kontrol siber terhadap OT: sebelum menerapkan kebijakan keamanan dari tim IT (misalnya <em>auto-reboot patch</em>, <em>lockout</em> akun, atau enkripsi paksa), periksa tiga syarat: (1) apakah menghentikan kontrol proses atau fungsi keselamatan; (2) apakah menambah latensi di atas ambang <em>real-time</em>; (3) apakah tetap menyediakan akses darurat bagi operator saat insiden.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebijakan TI yang otomatis me-restart komputer server setiap hari Selasa pukul 02.00 untuk <em>update</em> sistem operasi dapat memutus tampilan HMI operator saat lini produksi berputar penuh dan memicu penghentian darurat berbiaya tinggi. Latihan: susun tabel perbandingan lima aspek (prioritas risiko, umur aset, toleransi latensi, jendela <em>patching</em>, dampak kegagalan) antara server email kantor dan PLC lini pengemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori enkripsi kriptografi mendalam dan kebijakan keamanan informasi korporat umum (ISO/IEC 27001) berada di bidang Ilmu Komputer (08), bukan fokus praktis OT di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pengenalan <em>co-engineering</em> dari Bab 1.D dan menyiapkan konteks bagi seluruh rancangan arsitektur OT pada Bab 13–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang perangkat lunak antivirus IT dengan jadwal <em>full scan</em> agresif di workstation HMI tanpa uji performa sehingga CPU melonjak 100% dan layar berhenti merespons.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Ancaman Siber dan Vektor Serangan pada PLC/SCADA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali jalur masuk utama (<em>attack vectors</em>) dan dampak potensial ancaman siber pada jaringan otomasi pabrik serta sistem kontrol keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Ancaman tidak disengaja (USB teknisi terinfeksi <em>malware</em>, salah konfigurasi IP/VLAN, pembaruan salah sasaran) vs ancaman disengaja (<em>ransomware</em> yang melumpuhkan HMI/historian, modifikasi logika PLC, manipulasi <em>setpoint</em>, serangan <em>Man-in-the-Middle</em> pada protokol tak terenkripsi); pelajaran umum dari insiden historis pada sistem kontrol dan keselamatan industri; permukaan serang fisik vs jaringan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Attack vector</em> adalah jalur atau mekanisme yang digunakan ancaman untuk mengakses aset OT tanpa otorisasi, seperti <em>removable media</em>, tautan akses jarak jauh vendor, atau koneksi datar IT–OT (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan permukaan serang sel otomasi: (1) daftarkan seluruh jalur masuk data ke sel (USB, kabel laptop <em>engineering</em>, koneksi Wi-Fi/seluler, tautan <em>upstream</em> ke SCADA/ERP); (2) nilai apakah tiap jalur memiliki otorisasi dan pemeriksaan; (3) klasifikasikan potensi dampaknya terhadap keselamatan manusia, kerusakan peralatan, dan kehilangan produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang teknisi membawa flashdisk pribadi untuk menyalin file laporan dari PC kantor lalu mencolokkannya ke workstation SCADA, sehingga <em>ransomware</em> menyebar dan mengenkripsi server <em>historian</em> serta layar pemantau produksi. Latihan: identifikasi empat vektor serangan paling realistis pada lini produksi yang memiliki satu workstation <em>engineering</em> Windows dan dua PLC terhubung ke jaringan kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis forensik <em>malware</em> tingkat <em>assembly</em> dan teknik <em>penetration testing</em> ofensif merupakan domain keamanan siber spesialis di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan katalog skenario ancaman yang dipakai saat melakukan penilaian risiko di Bab 14 dan pemantauan anomali di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir jaringan pabrik sudah aman 100% karena dianggap 'terisolasi (<em>air-gapped</em>)', padahal laptop vendor dan USB pemeliharaan rutin masuk keluar setiap minggu.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Serangan Siber pada Fungsi Keselamatan Mesin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan skenario spesifik bagaimana gangguan siber dapat menurunkan efektivitas SRP/CS atau membuat asumsi penilaian risiko ISO 13849-1 / IEC 62061 menjadi tidak valid.</p>
  <h4>Poin bahasan</h4>
  <p>Modifikasi parameter keselamatan jarak jauh (mengubah <em>timer</em> <em>guard locking</em> atau <em>discrepancy time</em>); menonaktifkan alarm atau layar pemantauan sehingga operator tidak sadar ada gangguan; banjir paket (<em>DoS</em>) yang memicu <em>trip</em> berulang pada <em>safety fieldbus</em> hingga mendorong operator melakukan <em>defeat</em>; keterkaitan dengan Klausul 5.2.4 ISO 13849-1 (2023) dan IEC TR 63074 (2019).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi keselamatan–keamanan (<em>safety–security interplay</em>) terjadi ketika pelanggaran keamanan siber menghilangkan independensi, integritas logika, atau ketersediaan sistem proteksi mesin (IEC, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penapisan dampak keselamatan akibat risiko siber: (1) periksa setiap ancaman pada jaringan OT; (2) tanyakan apakah ancaman tersebut mampu memengaruhi <code>Input</code>, <code>Logika</code>, atau <code>Output</code> dari salah satu fungsi <code>SF-xx</code> dalam SRS; (3) jika 'Ya', wajib eskalasi <em>Target Security Level</em> (SL-T) zona terkait dan kunci perlindungan fisik perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila jaringan <em>safety fieldbus</em> terhubung ke jaringan kantor tanpa segmentasi, serangan <em>flooding</em> membuat <em>watchdog</em> PROFIsafe berulang kali memutus lini; frustrasi produksi bisa mendorong operator melanggar prosedur <em>bypass</em> keamanan. Latihan: uraikan dua skenario bagaimana kompromi terhadap workstation <em>engineering</em> dapat membahayakan operator mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar sertifikasi siber khusus produk oleh vendor (IEC 62443-4-1 dan 4-2) disebut sebagai konteks pengadaan namun tidak diuraikan per klausa pengujiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke syarat <em>remote access</em> SRS (Bab 7.D) dan mengarahkan desain pemisahan jaringan keselamatan di Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan rapat desain keselamatan mesin dari rapat keamanan jaringan sehingga jalur <em>engineering</em> ke <em>Safety PLC</em> lupa diproteksi.</p>
  </details>
  <details>
  <summary><h3>D. Peta Seri Standar IEC 62443 untuk Sistem Otomasi Industri</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan struktur empat kelompok seri standar IEC 62443 (General, Policies &amp; Procedures, System, Component) agar pembaca mengetahui dokumen mana yang relevan untuk insinyur otomasi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Kelompok 1 (<em>General</em>): terminologi dan konsep (62443-1-1); Kelompok 2 (<em>Policies &amp; Procedures</em>): program keamanan pemilik aset (62443-2-1) dan kebutuhan penyedia layanan integrasi/pemeliharaan (62443-2-4); Kelompok 3 (<em>System</em>): penilaian risiko zona dan <em>conduit</em> (62443-3-2, 2020) serta persyaratan sistem teknis FR 1–7 (62443-3-3, 2013); Kelompok 4 (<em>Component</em>): pengembangan dan persyaratan teknis produk PLC/perangkat (62443-4-1/-4-2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IEC 62443 adalah keluarga standar internasional untuk keamanan siber sistem otomasi dan kontrol industri (<em>IACS</em>) yang membagi tanggung jawab antara pemilik aset (<em>asset owner</em>), integrator sistem (<em>system integrator</em>), dan pemasok produk (<em>product supplier</em>) (IEC, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penelusuran dokumen IEC 62443: (1) jika merancang arsitektur jaringan dan risiko pabrik → gunakan <code>62443-3-2</code> dan <code>62443-3-3</code>; (2) jika menyusun kebijakan tata kelola, kontrak vendor, dan MOC → gunakan <code>62443-2-1</code> dan <code>62443-2-4</code>; (3) saat menulis spesifikasi pengadaan PLC/firewall baru → minta bukti kepatuhan <code>62443-4-2</code> dari pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pabrik meminta integrator sistem baru memasang sel robot; kontrak proyek mensyaratkan arsitektur zona sesuai IEC 62443-3-2 (2020), perangkat PLC tersertifikasi 62443-4-2, dan prosedur kerja aman teknisi sesuai 62443-2-4. Latihan: petakan empat kebutuhan pabrik (membeli PLC aman, membagi VLAN jaringan, mengaudit prosedur vendor, membuat diagram SL-T) ke nomor bagian IEC 62443 yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian klausul <em>secure product development lifecycle</em> untuk pabrikan perangkat lunak/perangkat keras (62443-4-1) berada di luar lingkup insinyur pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan kerangka referensi utama untuk Bab 13 (3-2), Bab 14 (3-2), Bab 15 (3-3), dan Bab 20 (tanggung jawab bersama).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut satu nomor tunggal 'sertifikat IEC 62443' kepada vendor tanpa menyebut bagian spesifik dan <em>Security Level</em> yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Praktis NIST SP 800-82 Rev. 3 (2023) sebagai Pelengkap OT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan NIST SP 800-82 Rev. 3 (2023) sebagai panduan operasional pelengkap IEC 62443 dalam merancang arsitektur, kontrol, dan respons insiden OT.</p>
  <h4>Poin bahasan</h4>
  <p>Perluasan cakupan edisi Revisi 3 (2023) dari ICS menuju OT secara menyeluruh; keselarasan dengan kerangka manajemen risiko dan referensi arsitektur (<em>Purdue/defense-in-depth</em>); panduan praktis <em>tailoring</em> kontrol keamanan agar cocok dengan karakteristik latensi dan keselamatan OT; peran sebagai buku pedoman bagi pemantauan, <em>hardening</em>, dan respons insiden.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NIST SP 800-82 Rev. 3 (September 2023) adalah panduan resmi <em>National Institute of Standards and Technology</em> tentang pengamanan teknologi operasional (OT) dengan mempertimbangkan tuntutan kinerja, keandalan, dan keselamatan uniknya (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemanfaatan kombinasi standar: (1) gunakan IEC 62443-3-2/-3-3 untuk desain zona, <em>conduit</em>, dan target SL-T yang presisi; (2) rujuk NIST SP 800-82 Rev. 3 (2023) untuk taktik implementasi praktis (pemetaan <em>defense-in-depth</em>, <em>compensating controls</em>, dan panduan respons insiden OT).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim otomasi memakai IEC 62443-3-2 untuk membagi pabrik menjadi empat zona dengan target SL-T tertentu, lalu menggunakan tabel rekomendasi penguatan kontrol akses dan <em>incident response</em> dari NIST SP 800-82 Rev. 3 (2023) saat menyusun SOP harian. Latihan: identifikasi tiga alasan mengapa Revisi 3 (2023) mengganti istilah sempit ICS menjadi OT.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan penuh lampiran <em>overlay</em> kontrol NIST SP 800-53 Rev. 5 untuk sistem pemerintah AS tidak dibahas per butir di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke perancangan <em>defense-in-depth</em> Bab 13 dan penyusunan <em>playbook</em> respons insiden pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan IEC 62443 dan NIST SP 800-82 sebagai dua standar yang saling bertentangan padahal keduanya dirancang saling melengkapi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Model Arsitektur Purdue dan Segmentasi Zona serta Conduit (IEC 62443-3-2:2020)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan segmentasi jaringan industri secara terstruktur: mendefinisikan System under Consideration (SuC), memetakan aset ke lapisan model Purdue, mempartisi zona dan conduit (ZCR 3), memisahkan jaringan keselamatan dari jaringan kontrol reguler, dan mendokumentasikan arsitektur.</p>
  <details>
  <summary><h3>A. Definisi System under Consideration (SuC) dan Batas Perimeter (ZCR 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan batas sistem yang dikaji (<em>System under Consideration</em>), menginventarisasi seluruh aset dan titik akses perimeter sesuai persyaratan ZCR 1 IEC 62443-3-2:2020.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep SuC sebagai batas analisis risiko (satu mesin, satu lini, atau seluruh pabrik); identifikasi semua titik akses masuk dan keluar (<em>access points</em>): tautan ke jaringan korporat, akses jarak jauh vendor, port depan PLC, koneksi nirkabel, dan USB panel; bahaya titik akses tak terdokumentasi (<em>shadow OT</em> / modem 4G liar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SuC (<em>System under Consideration</em>) adalah himpunan peralatan, jaringan, dan aplikasi yang berada di dalam batas evaluasi keamanan siber; <em>access point</em> adalah antarmuka di mana data atau koneksi melintasi batas SuC (IEC 62443-3-2, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ZCR 1: (1) gambar garis batas perimeter di sekeliling diagram jaringan sel/lini; (2) daftarkan setiap aset fisik/virtual di dalam garis batas (PLC, <em>Safety PLC</em>, HMI, <em>switch</em>, <em>engineering workstation</em>); (3) beri nomor setiap panah yang menembus garis batas sebagai <em>access point</em> resmi; (4) verifikasi lapangan untuk mencari kabel atau modem tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sel pembotolan mencakup 2 PLC, 1 <em>Safety PLC</em>, 1 HMI, 1 <em>managed switch</em>, dan 1 VFD berjaringan. Ditemukan tiga titik akses: kabel fiber menuju server SCADA (Level 3), port Ethernet terbuka di pintu panel untuk laptop teknisi, dan modem VPN vendor. Latihan: gambar batas SuC dan tandai minimal empat titik akses pada sel produksi yang terhubung ke sistem ERP kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan inventaris jaringan korporat Level 4–5 (server email, Active Directory perusahaan) di luar cakupan langsung buku ini kecuali pada antarmuka batas DMZ.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama dari tujuh persyaratan ZCR yang dilanjutkan di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menggambar koneksi kabel Ethernet utama sambil melupakan keberadaan port Wi-Fi internal mesin atau modem pemeliharaan vendor.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Aset ke Lapisan Model Purdue (Level 0 hingga Level 4/5)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan perangkat otomasi pabrik ke dalam lapisan hierarki model referensi Purdue (ISA-95/PERA) untuk membentuk strategi pertahanan berlapis (<em>defense-in-depth</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi tiap lapisan: Level 0 (sensor fisik, aktuator, tombol E-Stop), Level 1 (<em>control</em>—PLC, RTU, <em>Safety PLC</em>, VFD), Level 2 (<em>supervisory</em>—HMI lokal, SCADA sel, <em>engineering workstation</em>), Level 3 (<em>site operations</em>—<em>historian</em>, MES, server pemantauan OT), Level 3.5 (<em>Industrial DMZ</em>—<em>jump host</em>, <em>patch server</em>, replika <em>historian</em>), dan Level 4–5 (jaringan IT/ERP/internet); aturan pemutusan koneksi langsung Level 1–2 ke Level 4–5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model Purdue (<em>Purdue Enterprise Reference Architecture</em>) adalah kerangka arsitektur berlapis yang memisahkan jaringan kontrol proses fisik dari jaringan bisnis korporat guna membatasi pergerakan lateral ancaman (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan Purdue: (1) tempatkan setiap aset pada satu level tunggal berdasarkan fungsi utamanya; (2) tempatkan <em>Industrial DMZ</em> (Level 3.5) sebagai penyangga wajib yang memutus sesi langsung dari IT (Level 4) ke OT (Level 3–1); (3) perbolehkan aliran data melalui <em>broker</em>/<em>proxy</em> di DMZ, bukan <em>routing</em> terbuka antar-lapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data produksi PLC (Level 1) dikirim ke <em>historian</em> OT (Level 3), lalu direplikasi ke server <em>historian</em> sekunder di DMZ (Level 3.5), dan hanya server DMZ yang boleh dibaca aplikasi ERP (Level 4)—tidak ada koneksi langsung ERP ke PLC. Latihan: klasifikasikan delapan perangkat pabrik (<em>light curtain</em>, <em>Safety PLC</em>, <em>jump host</em>, PC akuntansi, server MES, HMI panel, <em>switch</em> sel, VFD) ke dalam Level 0–4.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi arsitektur <em>cloud/IIoT</em> skala besar yang langsung mengirim data ke layanan SaaS dibahas sebatas prinsip pengamanan melalui gerbang DMZ.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep pemisahan jaringan dari Buku 21 dan mendasari partisi zona dan <em>conduit</em> pada Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jaringan Wi-Fi tamu atau PC kantor (Level 4) memiliki rute IP langsung ke antarmuka <em>web server</em> PLC (Level 1) tanpa perantara DMZ.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Zona Keamanan dan Conduit (ZCR 3)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membagi SuC menjadi kelompok aset dengan kebutuhan keamanan serupa (<em>zones</em>) dan merancang jalur komunikasi terkontrol (<em>conduits</em>) di antaranya sesuai IEC 62443-3-2:2020.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian zona (<em>group of physical/logical assets sharing common security requirements</em>) dan <em>conduit</em> (<em>logical grouping of communication channels connecting two or more zones</em>); prinsip <em>least privilege</em> pada lalu lintas antar-zona; perbedaan segmentasi fisik (perangkat terpisah) vs logis (VLAN + ACL/firewall); menghindari satu zona raksasa ('flat network') yang memudahkan penyebaran <em>ransomware</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Zone</em> mengelompokkan aset dengan profil risiko dan kebutuhan keamanan setara; <em>conduit</em> mengendalikan aliran komunikasi antar-zona menggunakan aturan pembatasan seperti firewall industri atau <em>data diode</em> (IEC 62443-3-2, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur partisi zona dan <em>conduit</em>: (1) pisahkan aset kritis keselamatan (<em>Safety Zone</em>), kontrol proses per lini (<em>Cell Zone</em>), supervisori (<em>SCADA Zone</em>), dan perantara (<em>IDMZ</em>); (2) buat daftar putih (<em>allowlist</em>) trafik wajib pada setiap <em>conduit</em> (IP sumber, IP tujuan, protokol, nomor port, arah); (3) blokir seluruh trafik lainnya (<em>default deny</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Conduit C1</em> antara <code>Zone SCADA (L2)</code> dan <code>Zone Cell A (L1)</code> hanya mengizinkan protokol baca/tulis tag spesifik pada port <code>TCP 44818</code> (EtherNet/IP) dari IP server SCADA tertentu ke PLC lini A, sementara seluruh trafik HTTP, SMB, dan RDP diblokir. Latihan: rancang tiga zona dan dua <em>conduit</em> untuk dua lini pengemasan independen yang berbagi satu layar SCADA pusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfigurasi baris perintah (<em>CLI</em>) spesifik firewall satu vendor jaringan dan <em>routing</em> BGP/OSPF korporat adalah domain bidang Ilmu Komputer (08).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pemetaan Purdue (Bab 13.B) dan menyiapkan batas penilaian risiko terperinci tiap zona pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat sepuluh VLAN terpisah namun menaruh aturan <code>permit any any</code> pada <em>router</em> di antaranya sehingga segmentasi sama sekali tidak menahan serangan.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan Jaringan Keselamatan dari Jaringan Kontrol Standar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pemisahan jaringan atau perlindungan ketat bagi komunikasi keselamatan (<em>safety fieldbus</em>) agar tetap terlindungi dari gangguan trafik tinggi maupun serangan dari jaringan kontrol standar.</p>
  <h4>Poin bahasan</h4>
  <p>Opsi pemisahan fisik (<em>dedicated safety network</em>) vs pemisahan logis berprioritas QoS dan VLAN ketat; bahaya menggabungkan kamera CCTV, trafik HDMI/SCADA berat, dan <em>safety fieldbus</em> pada satu <em>switch</em> unmanaged; penerapan <em>Industrial Managed Switch</em> dengan fitur <em>port security</em> dan <em>storm control</em>; penegasan kembali batasan prinsip <em>black channel</em> terhadap ketersediaan (DoS).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi zona keselamatan meminimalkan risiko <em>collateral damage</em> dari lalu lintas non-safety atau serangan siber pada perangkat kontrol standar yang berpotensi memicu <em>timeout</em> <em>watchdog</em> keselamatan (IEC, 2019; IEC, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi jaringan keselamatan: (1) jika memungkinkan, pisahkan jalur kabel dan <em>switch</em> khusus untuk <em>safety fieldbus</em>; (2) bila harus berbagi infrastruktur (<em>converged network</em>), wajib pakai <em>managed switch</em>, VLAN khusus keselamatan, QoS prioritas tertinggi, serta batasan <em>broadcast storm control</em>; (3) pastikan tidak ada port kosong terbuka untuk akses asing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pabrik percetakan, pemasangan tiga kamera IP baru di <em>switch unmanaged</em> yang sama dengan jaringan PROFIsafe membanjiri <em>bandwidth</em> sehingga PLC keselamatan berulang kali <em>trip</em>. Pemindahan kamera ke jaringan terpisah langsung menyelesaikan gangguan tersebut. Latihan: evaluasilah kelebihan dan kekurangan pemisahan fisik versus VLAN untuk sel robot dengan 1 <em>Safety PLC</em> dan 4 remote I/O.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian perhitungan <em>latency budget</em> dan konfigurasi protokol <em>time-sensitive networking</em> (TSN) tingkat lanjut berada di luar lingkup pengantar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan <em>black channel</em> (Bab 10.D) dan mencegah skenario gangguan ketersediaan (Bab 12.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>switch hub</em> murah tak terkelola (<em>unmanaged</em>) pada jaringan kontrol keselamatan karena menganggap 'kabel Ethernet sama saja'.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Diagram Zona–Conduit dan Asumsi Arsitektur (ZCR 6)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan paket dokumentasi arsitektur zona–conduit yang ringkas, akurat, dan terstandar sebagai landasan persetujuan pemilik aset dan audit kepatuhan.</p>
  <h4>Poin bahasan</h4>
  <p>Isi wajib dokumentasi ZCR 6 IEC 62443-3-2 (2020): diagram visual zona &amp; <em>conduit</em> berlabel, daftar aset dalam tiap zona, tabel kebijakan <em>conduit</em> (sumber, tujuan, protokol, port, arah), daftar <em>access point</em>, serta pencatatan asumsi dan ketergantungan (misalnya asumsi perlindungan fisik panel); manajemen versi diagram saat ada perubahan pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi <em>Zone and Conduit Diagram</em> (ZCD) adalah peta acuan arsitektur keamanan OT yang memfasilitasi audit, analisis risiko, pemecahan masalah, dan respons insiden (IEC 62443-3-2, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan ZCD siap pakai: (1) berikan kode unik pada tiap zona (<code>Z-01</code>, <code>Z-02</code>, ...) dan tiap <em>conduit</em> (<code>C-01</code>, <code>C-02</code>, ...); (2) sajikan tabel pendamping yang mencantumkan nilai <em>SL-T</em> (dari Bab 14) dan perangkat penegak aturan (firewall/switch/diode); (3) tandai tanggal revisi dan nama penanggung jawab agar sinkron dengan kondisi aktual lantai pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat terjadi dugaan infeksi di lini B, tim otomasi langsung membuka diagram ZCD untuk mengetahui <em>conduit</em> mana saja (<code>C-04</code> dan <code>C-05</code>) yang harus ditutup sementara tanpa mematikan lini A dan C. Latihan: lengkapi satu baris tabel kebijakan <em>conduit</em> untuk jalur unggah data harian dari server SCADA menuju <em>historian</em> di DMZ.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan perangkat lunak CMDB (<em>Configuration Management Database</em>) enterprise atau pemindai topologi otomatis komersial tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke penetapan nilai SL-T dan persetujuan pemilik (Bab 14) serta pemulihan insiden (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan diagram jaringan yang dibuat lima tahun lalu saat proyek awal tanpa pernah diperbarui ketika tiga mesin baru ditambahkan ke jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Penilaian Risiko Siber OT dan Target Security Level (SL-T)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur penilaian risiko siber berbasis IEC 62443-3-2:2020 (ZCR 2, 4, 5, dan 7): estimasi risiko awal terburuk, perbandingan terhadap risiko tolerabel, penetapan Target Security Level (SL-T 1–4) dan perbedaannya dengan SL-C/SL-A, hingga persetujuan pemilik aset.</p>
  <details>
  <summary><h3>A. Alur Tujuh Persyaratan ZCR dalam IEC 62443-3-2:2020</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurutkan tujuh persyaratan <em>Zone, Conduit, and Risk</em> (ZCR 1 hingga ZCR 7) sebagai prosedur sistematis penilaian risiko keamanan sistem OT.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan berurutan: ZCR 1 (identifikasi SuC &amp; perimeter), ZCR 2 (penilaian risiko awal <em>worst-case</em>), ZCR 3 (partisi zona &amp; <em>conduit</em>), ZCR 4 (bandingkan risiko awal vs tolerabel—apakah perlu penilaian terperinci?), ZCR 5 (penilaian risiko terperinci dan penetapan SL-T), ZCR 6 (dokumentasi persyaratan siber/CRS), ZCR 7 (persetujuan pemilik aset); sifat iteratif proses saat risiko belum tereduksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ZCR (<em>Zone, Conduit, and Risk requirement</em>) adalah tujuh tahap normatif dalam IEC 62443-3-2 (2020) untuk menghasilkan kebutuhan keamanan siber berbasis risiko yang terukur dan dapat diaudit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengambilan keputusan gerbang ZCR 4: jika risiko awal tanpa kontrol (<em>unmitigated worst-case</em>) berada di bawah batas tolerabel organisasi, dokumentasikan keputusan dan akhiri penilaian zona tersebut; jika melampaui batas tolerabel, lanjutkan wajib ke penilaian risiko terperinci ZCR 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem pendingin ruangan kantor kecil yang terisolasi fisik dan tak berdampak pada keselamatan, risiko awal berada di bawah ambang tolerabel sehingga ZCR 4 cukup mencatat dokumentasinya. Sebaliknya, pada lini pencampuran bahan kimia bertekanan, ZCR 4 memaksa analisis penuh ZCR 5. Latihan: urutkan enam aktivitas proyek keamanan OT hipotetis ke dalam tahapan ZCR 1 sampai ZCR 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Metodologi manajemen risiko bisnis enterprise (seperti COSO atau ISO 31000 korporat) berada di luar lingkup desain teknis OT ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan ZCR 1 &amp; 3 (Bab 13) dengan analisis mendalam ZCR 2, 4, 5, dan 7 pada subbab B–E Bab 14 ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak 'target kita SL 2 saja untuk semua zona' tanpa melewati analisis SuC dan risiko awal ZCR 1–4.</p>
  </details>
  <details>
  <summary><h3>B. Penilaian Risiko Awal (Worst-Case Unmitigated) dan Risiko Tolerabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai skenario dampak terburuk dari ancaman siber tanpa menghitung kontrol keamanan yang sudah ada (ZCR 2) serta membandingkannya dengan kriteria risiko tolerabel pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa penilaian awal mengabaikan kontrol <em>existing</em> (menghindari bias rasa aman semu); dimensi konsekuensi OT: cedera/kematian manusia (<em>safety</em>), dampak lingkungan, kerusakan peralatan utama, kerugian produksi/finansial, dan reputasi; pemetaan ke matriks kemungkinan × dampak sederhana; peran pemilik pabrik dalam menetapkan garis batas <em>tolerable risk</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Unmitigated consequence</em> adalah dampak terburuk yang secara wajar dapat terjadi bila suatu zona dikompromikan tanpa adanya tindakan pengaman siber aktif (IEC 62443-3-2, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur skoring risiko awal (skala 1–5 ilustratif pabrik): kalikan atau petakan matriks <code>Dampak Maksimum</code> (<code>1</code> = gangguan kecil tanpa henti produksi hingga <code>5</code> = korban jiwa/kerusakan besar pabrik) terhadap <code>Potensi Keterpaparan</code>; bila terdapat potensi cedera serius/kematian akibat kompromi siber pada fungsi keselamatan, otomatis tandai di atas ambang tolerabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kompromi pada <em>conduit</em> menuju PLC tungku pemanas berpotensi menyebabkan kegagalan kontrol suhu dan bahaya kebakaran (Dampak = 5, Kritis). Meskipun saat ini sudah ada firewall lama, penilaian ZCR 2 tetap mencatat dampak 5 dan meneruskannya ke ZCR 5. Latihan: evaluasi konsekuensi terburuk (<em>safety</em>, produksi, lingkungan) untuk dua aset berbeda: printer label kardus dan PLC pengontrol kecepatan spindel CNC.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan angka finansial toleransi risiko perusahaan dan nilai premi asuransi siber adalah wewenang manajemen puncak pemilik aset.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung hasil ZCR 1 dan 3 (Bab 13) dan menentukan zona mana yang wajib menjalani penilaian terperinci (Bab 14.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan tingkat risiko awal secara prematur hanya karena merasa 'pabrik kami terlalu kecil sehingga tak mungkin diserang peretas'.</p>
  </details>
  <details>
  <summary><h3>C. Penilaian Risiko Terperinci: Ancaman, Kerentanan, dan Konsekuensi (ZCR 5)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan penilaian risiko terperinci pada zona dan <em>conduit</em> prioritas tinggi untuk menghubungkan skenario ancaman nyata dengan kelemahan teknis dan kebutuhan kontrol.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen ZCR 5: inventarisasi ancaman (dari dalam/luar, disengaja/tidak disengaja), kerentanan yang diketahui (akun <em>default</em>, protokol tak terenkripsi, firmware usang), estimasi kemungkinan (<em>likelihood</em>), dan estimasi konsekuensi aktual; pemetaan kontrol mitigasi yang sesuai (<em>countermeasures</em>); perhitungan risiko residual setelah mitigasi diterapkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Risk = Likelihood × Consequence</em> dalam konteks ZCR 5 IEC 62443-3-2 (2020) membantu menentukan apakah mitigasi tambahan diperlukan agar risiko residual berada pada atau di bawah tingkat tolerabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis terperinci per zona/conduit: (1) tulis minimal 3–5 skenario ancaman spesifik (misalnya: 'laptop vendor terinfeksi menyambung ke zona sel'); (2) daftarkan kerentanan aktual zona tersebut; (3) estimasi kemungkinan dan dampak; (4) pilih kontrol kompensasi teknis/prosedural untuk menurunkan risiko residual hingga dapat diterima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <code>Zona Sel Pengelasan</code>, ancaman utama ialah penulisan ulang logika PLC melalui port pemrograman yang terbuka tanpa kata sandi. Kontrol yang dipilih meliputi penguncian fisik sakelar <code>RUN</code>, pembatasan akses VLAN, dan autentikasi berbasis peran agar risiko residual turun ke tingkat tolerabel. Latihan: susun satu skenario risiko terperinci lengkap (ancaman, kerentanan, dampak, mitigasi, risiko residual) untuk akses VPN vendor jarak jauh.</p>
  <h4>Batas Cakupan</h4>
  <p>Metodologi <em>hazard &amp; risk assessment</em> proses kimia skala kilang (Cyber-PHA / LOPA penuh) di luar cakupan buku tingkat pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung katalog ancaman (Bab 12.B) dan menghasilkan penetapan nilai <em>SL-T</em> di Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat daftar ancaman generik hasil salin-tempel dari internet tanpa menautkannya ke perangkat keras dan protokol nyata yang dipakai di pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Makna Security Level (SL 1–4) dan Perbedaan SL-T, SL-C, serta SL-A</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami arti keempat tingkat <em>Security Level</em> (SL 1 hingga SL 4) berdasarkan motivasi, sumber daya, dan kecakapan penyerang serta membedakan ketiga jenis SL dalam IEC 62443.</p>
  <h4>Poin bahasan</h4>
  <p>Empat tingkat profil ancaman: <code>SL 1</code> (pelanggaran kebetulan/tidak sengaja), <code>SL 2</code> (sumber daya rendah, keterampilan generik, motivasi rendah), <code>SL 3</code> (sumber daya sedang, keterampilan spesifik OT, motivasi sedang), <code>SL 4</code> (sumber daya besar, keterampilan OT canggih, motivasi tinggi/<em>nation-state</em>); perbedaan <em>SL-T</em> (Target), <em>SL-C</em> (Capability yang dimiliki perangkat/sistem), dan <em>SL-A</em> (Achieved setelah dioperasikan); aturan bahwa <code>SL-A >= SL-T</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SL-T</em> (<em>Target Security Level</em>) adalah tingkat keamanan yang <em>diinginkan</em> berdasarkan penilaian risiko; <em>SL-C</em> (<em>Capability Security Level</em>) adalah kemampuan keamanan <em>bawaan</em> desain produk/sistem; <em>SL-A</em> (<em>Achieved Security Level</em>) adalah tingkat keamanan <em>nyata</em> yang tercapai dan terukur di lapangan (IEC 62443-3-2, 2020; IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penetapan dan verifikasi vektor SL: (1) tetapkan <em>SL-T</em> untuk setiap zona dan <em>conduit</em> (dapat berupa vektor tujuh nilai untuk FR 1 s.d. FR 7); (2) bandingkan dengan <em>SL-C</em> perangkat keras/lunak yang dibeli; (3) jika <code>SL-C < SL-T</code>, wajib tambahkan kontrol kompensasi di sekitar perangkat (misalnya firewall eksternal atau prosedur fisik); (4) buktikan melalui audit bahwa <code>SL-A >= SL-T</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLC lama di lini produksi hanya memiliki kemampuan bawaan <code>SL-C = 1</code>, sementara penilaian risiko menetapkan <code>SL-T = 2</code>. Pabrik tetap dapat mencapai <code>SL-A = 2</code> dengan menaruh PLC tersebut di belakang firewall industri, mengunci panel secara fisik, dan memantau trafik secara pasif (<em>compensating controls</em>). Latihan: jelaskan perbedaan makna praktis antara SL 1, SL 2, dan SL 3 bagi sebuah pabrik manufaktur komponen otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat SL 4 yang dirancang untuk menahan aktor negara beranggaran tinggi berada di luar skala realistis mayoritas pabrik manufaktur umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke tujuh <em>Foundational Requirements</em> (FR 1–7) pada Bab 15 dan <em>compensating controls</em> untuk aset <em>legacy</em> pada Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mewajibkan seluruh zona (termasuk zona printer dan sensor dasar) mencapai SL 4 tanpa alasan risiko sehingga anggaran habis dan operasi harian lumpuh.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi CRS dan Persetujuan Pemilik Aset (ZCR 7)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan siklus penilaian risiko siber dengan merangkum kebutuhan keamanan dalam <em>Cybersecurity Requirements Specification</em> (CRS) serta memperoleh persetujuan formal pemilik aset.</p>
  <h4>Poin bahasan</h4>
  <p>Isi penting dokumen CRS (daftar <em>SL-T</em> per zona/conduit, persyaratan kontrol akses, aturan firewall, <em>hardening</em>, <em>logging</em>, dan pencadangan); peran <em>asset owner</em> dalam menyetujui atau menerima risiko residual secara resmi (ZCR 7); pentingnya menyimpan keputusan pengecualian risiko beserta batas waktu berlakunya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persetujuan pemilik aset (<em>owner approval</em>, ZCR 7 IEC 62443-3-2, 2020) adalah pengesahan tertulis bahwa pemilik fasilitas memahami dan menerima tingkat risiko residual serta bertanggung jawab menyediakan anggaran kontrol mitigasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan ZCR 6–7: (1) pastikan setiap <em>SL-T</em> memiliki daftar persyaratan teknis yang dapat diuji; (2) cantumkan secara transparan setiap celah (<em>gap</em>) di mana kontrol belum dapat dipasang seketika; (3) mintakan tanda tangan pemilik aset dan tetapkan jadwal tinjauan ulang berkala (misalnya tahunan atau setiap ada ekspansi lini).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim OT mencatat bahwa satu mesin <em>legacy</em> belum bisa dipasangi <em>patch</em> Windows hingga penghentian produksi tahunan. Pemilik pabrik menandatangani persetujuan risiko residual sementara selama 8 bulan dengan syarat kontrol kompensasi (USB dikunci &amp; pemantauan pasif) wajib aktif. Latihan: tuliskan tiga butir persyaratan CRS konkret yang bisa langsung diuji pada saat serah terima proyek sel mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola pengesahan finansial direksi dan kepatuhan regulasi privasi data korporat berada di luar cakupan teknis OT buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyandingkan dokumen CRS dengan dokumen SRS keselamatan (Bab 7.B) untuk disatukan dalam tata kelola terpadu Bab 20.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan risiko tinggi tanpa mitigasi dalam catatan pribadi insinyur tanpa pernah meminta pengesahan atau persetujuan resmi pemilik fasilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kontrol Akses, Identitas, dan Autentikasi Sistem Otomasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan tujuh Foundational Requirements (FR 1–FR 7) IEC 62443-3-3:2013 ke dalam kontrol akses praktis di lantai pabrik: RBAC pada PLC/HMI/SCADA, manajemen akun default dan kata sandi, pengamanan akses jarak jauh, serta perlindungan fisik port panel.</p>
  <details>
  <summary><h3>A. Tujuh Foundational Requirements (FR 1–FR 7) dalam IEC 62443-3-3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi setiap <em>Foundational Requirement</em> (FR 1 hingga FR 7) pada IEC 62443-3-3:2013 sebagai peta persyaratan teknis sistem kontrol industri.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan ketujuh FR: FR 1 (<em>Identification and Authentication Control</em>/IAC), FR 2 (<em>Use Control</em>/UC), FR 3 (<em>System Integrity</em>/SI), FR 4 (<em>Data Confidentiality</em>/DC), FR 5 (<em>Restricted Data Flow</em>/RDF), FR 6 (<em>Timely Response to Events</em>/TRE), dan FR 7 (<em>Resource Availability</em>/RA); kaitan antara FR 1–7 dengan nilai vektor SL-T zona dari Bab 14.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Foundational Requirements</em> (FR) adalah tujuh kelompok persyaratan teknis dasar sistem kontrol otomasi dalam IEC 62443-3-3 (2013) yang dipakai untuk mengubah target risiko menjadi spesifikasi keamanan yang dapat diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan kontrol teknis: (1) ambil target <code>SL-T</code> zona dari dokumen CRS; (2) petakan tiap persyaratan (<code>SR</code>) pada FR 1–FR 7 yang diwajibkan pada tingkat SL tersebut; (3) jika perangkat eksisting tidak mendukung satu SR (misalnya tidak mendukung MFA di PLC tua), terapkan kontrol kompensasi pada lapisan luar (<em>conduit</em> atau fisik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <code>Zona Sel Produksi (SL-T = 2)</code>, FR 1 dipenuhi lewat akun unik operator/teknisi di SCADA, FR 3 lewat penguncian <em>checksum</em> proyek PLC, dan FR 5 lewat aturan firewall <em>default deny</em>. Latihan: pasangkan lima mekanisme kontrol (RBAC HMI, <em>backup offline</em>, <em>log</em> alarm, firewall VLAN, verifikasi <em>firmware</em>) dengan nomor FR yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian seluruh sub-persyaratan <em>Requirement Enhancement</em> (RE) untuk SL 3 dan SL 4 merujuk langsung ke dokumen lengkap standar IEC 62443-3-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan hasil penilaian risiko (Bab 14) dengan seluruh praktik <em>hardening</em>, <em>patching</em>, pemantauan, dan respons insiden pada Bab 15–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya fokus pada firewall (FR 5) dan mengabaikan kontrol identitas (FR 1), integritas sistem (FR 3), serta ketersediaan sumber daya (FR 7).</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Akses Berbasis Peran (RBAC) di PLC, HMI, dan SCADA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang skema <em>Role-Based Access Control</em> (RBAC) yang memisahkan hak lihat, hak operasi, hak pemeliharaan, dan hak konfigurasi logika tanpa menghambat respons darurat operator.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>least privilege</em> dan pemisahan peran minimal (<em>Viewer</em>, <em>Operator</em>, <em>Maintenance Technician</em>, <em>Automation Engineer</em>, <em>Security Admin</em>); mengapa akun bersama (<em>shared generic login</em>) menyulitkan jejak audit; kebutuhan <em>auto-logout</em> layar HMI setelah waktu diam tertentu; pengecualian kritis: fungsi darurat keselamatan (E-Stop) tidak pernah boleh dikunci <em>login</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RBAC (<em>Role-Based Access Control</em>) adalah model pembatasan akses sistem di mana izin diberikan kepada <em>peran</em> fungsional tertentu, bukan langsung kepada tiap individu secara acak (IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan matriks RBAC otomasi: buat tabel baris = peran dan kolom = aksi (<code>Lihat Tren</code>, <code>Ack Alarm</code>, <code>Ubah Setpoint</code>, <code>Reset Gangguan</code>, <code>Edit Logika PLC</code>, <code>Kelola User</code>); pastikan tidak ada akun produksi biasa yang memegang hak <code>Edit Logika PLC</code> atau <code>Kelola User</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator lini produksi dapat menaikkan/menurunkan kecepatan konveyor dalam batas aman dan mengakui alarm tanpa masuk akun <em>Engineer</em>, sementara pengubahan parameter batas atas kecepatan atau logika interlock hanya terbuka bagi peran <code>Automation Engineer</code>. Latihan: rancang matriks RBAC empat peran × enam hak akses untuk satu stasiun pengisian botol.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur direktori identitas perusahaan skala global (SAML/OAuth2/Active Directory <em>forest</em>) di luar cakupan pengantar OT pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan FR 1 dan FR 2 (Bab 15.A) serta menopang akuntabilitas jejak <em>log</em> di Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh operator dan teknisi bekerja memakai satu akun <code>Admin</code> yang sama dengan kata sandi tertempel di bingkai monitor HMI.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Akun Default, Kata Sandi, dan Workstation Rekayasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan celah akun bawaan pabrikan (<em>default credentials</em>) dan memperkuat perlindungan kredensial pada perangkat PLC, <em>switch</em>, dan <em>engineering workstation</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya daftar kata sandi bawaan pabrikan yang beredar bebas di internet; prosedur perubahan kata sandi pertama saat komisioning (<em>commissioning hardening</em>); prinsip <em>password vault</em>/brankas kredensial terkelola untuk menyimpan kata sandi teknis pabrik; pencabutan akses mantan karyawan atau kontraktor yang selesai proyek; batasan <em>account lockout</em> di OT agar operator tidak terkunci saat krisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Default credentials</em> adalah pasangan nama pengguna dan kata sandi standar pabrik (seperti <code>admin/admin</code> atau <code>supervisor/1234</code>) yang melekat pada perangkat baru sebelum dikonfigurasi (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengelolaan kredensial OT: (1) ubah semua akun <em>default</em> sebelum perangkat disambungkan ke jaringan produksi; (2) matikan akun layanan/tamu yang tak terpakai; (3) simpan kata sandi proyek PLC di <em>password vault offline/dedicated</em> dengan mekanisme akses darurat (<em>break-glass</em>); (4) lakukan tinjauan akun aktif tiap 6 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat audit, ditemukan lima <em>managed switch</em> industri dan dua <em>web interface</em> VFD masih memakai kredensial bawaan pabrik sehingga siapa pun di jaringan dapat mematikan port PLC. Setelah diubah dan dicatat di brankas kredensial OT, akses liar tertutup. Latihan: sebutkan dua risiko apabila kebijakan <em>lockout</em> 3 kali salah kata sandi diterapkan kaku pada akun layar HMI utama di tengah insiden produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma <em>hashing</em> kata sandi dan protokol autentikasi kriptografis tingkat lanjut (Kerberos/PKI internal) merupakan bahasan bidang Ilmu Komputer (08).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke <em>hardening</em> <em>engineering workstation</em> (Bab 16.D) dan kepatuhan vendor (Bab 20.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kata sandi <em>Safety PLC</em> di file Excel tanpa proteksi di <em>desktop</em> workstation yang terhubung ke jaringan umum.</p>
  </details>
  <details>
  <summary><h3>D. Pengamanan Akses Jarak Jauh Vendor dan Insinyur (Jump Host, VPN, MFA)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang arsitektur akses jarak jauh yang terkendali, terpantau, dan terverifikasi sehingga dukungan vendor tidak membuka celah intrusi langsung ke PLC/SCADA.</p>
  <h4>Poin bahasan</h4>
  <p>Pola akses aman melalui <em>Industrial DMZ</em> (Level 3.5): Autentikasi Multi-Faktor (<em>MFA</em>) → <em>VPN</em> → <em>Jump Host</em> terisolasi di DMZ (tanpa <em>direct routing</em> ke Level 1); prinsip <em>time-bound/on-demand access</em> (koneksi dibuka hanya saat ada tiket kerja); perekaman sesi; kewajiban sakelar izin fisik di panel lokal untuk akses <em>write/download</em> ke <em>Safety PLC</em> (sesuai Klausul 5.2.4 ISO 13849-1, 2023).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Jump host</em> adalah server perantara yang diperkeras (<em>hardened</em>) di zona DMZ tempat pengguna jarak jauh mengautentikasi diri sebelum dapat menjalankan sesi terkontrol menuju aset OT internal (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur persetujuan akses jarak jauh vendor: (1) terima tiket kerja resmi berisi durasi, tujuan, dan daftar aset; (2) aktifkan akun sementara + MFA dan izinkan <em>conduit</em> VPN di DMZ hanya pada jadwal tersebut; (3) pastikan teknisi lokal mengawasi di lapangan dan memutar sakelar fisik lokal bila menyangkut <em>Safety PLC</em>; (4) putus koneksi dan cabut akun segera setelah pekerjaan selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vendor mesin kemas dari luar negeri perlu mendiagnosis <em>alarm</em> servo. Koneksi melewati VPN ber-MFA menuju <em>jump host</em> DMZ yang hanya menampilkan layar <em>engineering workstation</em> lini terkait (<em>view-only</em>) selama 2 jam atas pengawasan insinyur pabrik. Latihan: gambar diagram alir lima langkah pemutusan koneksi aman dari laptop vendor eksternal hingga PLC Level 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi penyedia layanan VPN komersial atau spesifikasi enkripsi TLS/IPsec tingkat paket berada di luar cakupan praktis buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan persyaratan <em>remote access</em> SRS keselamatan (Bab 7.D) dan mengimplementasikan batas DMZ dari Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan modem seluler/router <em>remote support</em> bawaan vendor terpasang permanen di dalam panel kontrol yang memintas firewall pabrik (<em>shadow backdoor</em>).</p>
  </details>
  <details>
  <summary><h3>E. Perlindungan Fisik Panel Kontrol, Port USB, dan Antarmuka Servis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pengamanan fisik pada panel otomasi guna mencegah penyusupan melalui port servis yang tidak terjaga seperti USB, RJ45, dan slot kartu memori.</p>
  <h4>Poin bahasan</h4>
  <p>Penguncian mekanis lemari panel (<em>keyed/badge enclosure lock</em>); pemblokir fisik port (<em>RJ45/USB port blocker</em>) pada PLC, HMI, dan <em>switch</em>; penonaktifan <em>autorun</em> dan pembatasan port USB pada <em>engineering workstation</em> serta HMI; kebijakan stasiun pemindaian <em>removable media</em> (kios antivirus); pencatatan buku log akses panel untuk teknisi luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Physical access control</em> adalah lapis pertahanan pertama OT yang membatasi siapa saja yang dapat menyentuh perangkat keras, menekan tombol sakelar fisik, atau mencolokkan kabel ke jaringan kontrol (IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi fisik keamanan panel: (1) pastikan pintu seluruh panel PLC/SCADA terkunci rapat dan kuncinya tidak dibiarkan menggantung; (2) periksa semua port RJ45/USB yang menganggur telah ditutup <em>port blocker</em> fisik atau dinonaktifkan secara logis; (3) pastikan slot kartu SD program PLC terkunci penutup; (4) sediakan prosedur pemeriksaan USB sebelum dimasukkan ke PC otomasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang kontraktor kebersihan tidak sengaja mencolokkan pengisi daya ponsel ke port USB HMI produksi untuk mengisi baterai; kejadian ini memicu <em>crash</em> layanan USB OS dan menghentikan tampilan produksi. Memasang <em>USB blocker</em> dan menutup akses port mencegah insiden serupa. Latihan: susun daftar periksa empat titik fisik yang harus diaudit tiap kuartal di panel kontrol utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem keamanan fisik perimeter gedung pabrik (pagar luar, pos satpam, sistem CCTV gedung) berada di luar lingkup teknik otomasi buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke pencegahan <em>removable media vector</em> (Bab 12.B) dan mendukung penguncian sakelar fisik PLC pada Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang firewall mahal bernilai ratusan juta rupiah sementara pintu panel PLC dibiarkan terbuka lebar di lorong yang dilalui semua tamu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Hardening PLC, Safety Controller, dan Server SCADA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu langkah penguatan konfigurasi (hardening) nyata pada aset inti otomasi: inventaris firmware dan protokol, penonaktifan layanan tak terpakai, kunci mode fisik PLC, hardening workstation rekayasa dan server SCADA, pencadangan offline, serta verifikasi integritas program.</p>
  <details>
  <summary><h3>A. Inventarisasi Aset Perangkat Keras, Firmware, dan Protokol OT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun inventaris aset OT yang akurat—mencakup tipe perangkat, alamat IP/MAC, versi <em>firmware</em>, dan protokol aktif—sebagai prasyarat seluruh tindakan <em>hardening</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa 'Anda tidak bisa melindungi apa yang tidak Anda ketahui'; atribut kunci inventaris OT: ID aset, lokasi fisik/panel, zona jaringan, pabrikan/model, nomor seri, versi <em>firmware</em>/OS, protokol yang digunakan, status masa dukungan (<em>End-of-Life</em>/EOL), dan pemilik aset; cara pengumpulan aman tanpa memicu <em>crash</em> (inspeksi visual, dokumentasi <em>as-built</em>, dan pemantauan pasif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>OT Asset Inventory</em> adalah basis data dinamis seluruh perangkat keras, perangkat lunak, <em>firmware</em>, dan interkoneksi komunikasi di lingkungan otomasi pabrik (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan inventaris awal: (1) lakukan jalan inspeksi fisik per panel untuk mencatat label model, versi <em>firmware</em>, dan koneksi kabel; (2) cocokkan dengan tabel ARP/MAC dari <em>managed switch</em> tanpa menjalankan <em>active port scan</em> agresif; (3) tandai perangkat yang sudah <em>End-of-Life</em> (EOL) atau memakai protokol <em>plaintext</em> sebagai kandidat kontrol kompensasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari inventaris pasif satu gedung produksi, ditemukan tiga PLC lama dari proyek 2008 yang tidak tercatat di daftar pemeliharaan dan masih menjalankan layanan HTTP serta SNMP <em>default</em> aktif. Latihan: buatkan format tabel inventaris 8 kolom dan isi tiga baris ilustratif (1 <em>Safety PLC</em>, 1 HMI, 1 <em>managed switch</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi harga lisensi perangkat lunak manajemen aset OT otomatis berskala enterprise tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung untuk penilaian kerentanan (Bab 17.B) dan <em>baseline</em> pemantauan anomali (Bab 18.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>network scanner</em> IT standar berkecepatan penuh langsung ke jaringan Level 1 untuk membuat inventaris, yang berisiko menggantung PLC lama.</p>
  </details>
  <details>
  <summary><h3>B. Penonaktifan Layanan, Port, dan Protokol Tidak Terpakai pada PLC/RTU</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkecil permukaan serang (<em>attack surface</em>) pada pengontrol industri dengan mematikan seluruh protokol, antarmuka web, dan port jaringan yang tidak dibutuhkan proses produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Layanan bawaan PLC yang kerap aktif padahal tak perlu: HTTP/HTTPS <em>web server</em>, Telnet, FTP, SNMP v1/v2c, TFTP, serta <em>routing</em> antar-interface Ethernet; penutupan port fisik tak terpakai pada <em>managed switch</em> (<em>admin down</em> + VLAN parkir); mematikan <em>broadcast discovery</em> yang tak dibutuhkan; uji fungsi produksi setelah tiap perubahan layanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Attack surface reduction</em> (pengurangan permukaan serang) adalah praktik menonaktifkan perangkat lunak, protokol, dan antarmuka yang tidak esensial guna menghilangkan jalur masuk potensial bagi ancaman (IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur <em>hardening</em> port &amp; layanan PLC: (1) dokumentasikan protokol apa saja yang benar-benar diperlukan (misalnya hanya EtherNet/IP ke SCADA dan protokol pemrograman dari IP <em>engineering station</em>); (2) nonaktifkan layanan FTP, Telnet, HTTP, dan SNMP yang tidak terpakai melalui perangkat lunak konfigurasi resmi; (3) pada <em>switch</em>, matikan semua port RJ45 kosong dan ikat port aktif ke <em>MAC address</em> perangkat sah (<em>port security</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PLC modern pada sel pengepakan memiliki <em>built-in web server</em> terbuka pada port <code>TCP 80</code> dan FTP pada <code>TCP 21</code> untuk unggah resep. Karena pabrik tidak memakai kedua fitur tersebut, insinyur mematikannya sehingga hanya protokol produksi terotentikasi yang tersisa aktif. Latihan: identifikasi empat layanan jaringan warisan (<em>legacy</em>) pada PLC/RTU yang seharusnya dimatikan jika tidak dibutuhkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian eksploitasi kerentanan spesifik layanan HTTP/SNMP tiap merek PLC berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan keamanan <em>conduit</em> (Bab 13.C) dan mempersiapkan integrasi kontrol perangkat keras fisik (Bab 16.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan protokol sinkronisasi waktu (NTP) atau pemantauan diagnostik penting secara membabi buta tanpa mengecek ketergantungan <em>log</em> SCADA.</p>
  </details>
  <details>
  <summary><h3>C. Kunci Mode Fisik (RUN/REM/PROG) dan Proteksi Penulisan Logika</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan fitur perlindungan bawaan PLC dan <em>Safety PLC</em>—khususnya sakelar kunci mode fisik dan kata sandi proyek—untuk mencegah modifikasi logika maupun penulisan tag dari jaringan.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi sakelar kunci PLC: <code>RUN</code> (hanya menjalankan program, memblokir <em>download/edit</em> logika dari jaringan), <code>REM</code> (<em>Remote</em>—mengizinkan ubahan dari jaringan), dan <code>PROG</code> (menghentikan operasi untuk pemrograman); kewajiban meninggalkan sakelar pada posisi <code>RUN</code> dan mencabut kuncinya selama operasi normal; proteksi <em>read/write password</em> level CPU dan pemisahan kata sandi <em>Safety Task</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Physical keyswitch protection</em> adalah mekanisme perangkat keras pada modul CPU PLC yang mencegah modifikasi kode atau perubahan mode jarak jauh melalui jaringan selama posisi kunci dikunci di <code>RUN</code> (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penguncian logika PLC: (1) setelah validasi selesai, aktifkan proteksi kata sandi akses proyek (level <em>Read</em> vs <em>Full Write/Safety</em>); (2) putar sakelar fisik CPU ke posisi <code>RUN</code> dan cabut anak kunci untuk disimpan di brankas pemeliharaan terkontrol; (3) pada antarmuka HMI/SCADA, aktifkan <em>write-protection</em> untuk tag kritis yang tidak boleh diubah dari luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun penyerang berhasil menembus jaringan Level 2 menuju alamat IP PLC, usaha mengunggah logika berbahaya ditolak seketika oleh CPU karena sakelar fisik terkunci di posisi <code>RUN</code> dan kunci fisiknya disimpan oleh penyelia pemeliharaan. Latihan: uraikan perbedaan dampak keamanan antara membiarkan sakelar CPU di posisi <code>REM</code> dibanding <code>RUN</code> selama jadwal produksi reguler.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak semua PLC mikro berbiaya rendah menyediakan sakelar kunci fisik; untuk perangkat tersebut, perlindungan dipindahkan ke firewall eksternal dan kata sandi tingkat perangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke perlindungan fisik panel (Bab 15.E) dan pengelolaan <em>Safety Signature</em> (Bab 10.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sakelar mode pada posisi <code>REM</code> sepanjang tahun karena teknisi malas memutar kunci saat harus mengubah nilai <em>timer</em>.</p>
  </details>
  <details>
  <summary><h3>D. Hardening Workstation Rekayasa (EWS) dan Server SCADA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkuat sistem operasi Windows/Linux pada <em>Engineering Workstation</em> (EWS) dan server SCADA yang sering menjadi sasaran utama <em>ransomware</em> dan pergerakan lateral.</p>
  <h4>Poin bahasan</h4>
  <p>Pencopotan perangkat lunak tak perlu (peramban internet umum, aplikasi perkantoran, <em>email client</em>, <em>game</em>); prinsip <em>application allowlisting</em> (hanya mengizinkan eksekusi aplikasi otomasi resmi); pemisahan penuh EWS dari koneksi internet langsung; penonaktifan <em>macro</em> dan <em>port sharing</em> SMBv1/RDP terbuka; pembaruan definisi <em>endpoint protection</em> secara terkendali melalui server lokal di DMZ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Engineering Workstation</em> (EWS) adalah komputer berhak akses tinggi yang menyimpan perangkat lunak konfigurasi serta berkas proyek sumber PLC, <em>Safety PLC</em>, HMI, dan SCADA (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur <em>hardening</em> EWS/SCADA: (1) pastikan tidak ada koneksi internet langsung atau aplikasi <em>chat/browser</em> pribadi; (2) aktifkan <em>firewall</em> lokal <em>host-based</em> dan matikan SMBv1 serta layanan <em>remote</em> yang tak diperlukan; (3) terapkan <em>application allowlisting</em> dalam mode uji sebelum <em>enforce</em>; (4) wajibkan <em>auto-lock</em> layar dan akun terpisah untuk penggunaan administrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>engineering workstation</em> lini pengemasan tidak memiliki Google Chrome, tidak terhubung ke email kantor, dan menolak menjalankan file <code>.exe</code> asing dari flashdisk melalui kebijakan <em>allowlisting</em>. Latihan: pilih empat aplikasi/layanan umum yang harus segera dihapus atau dinonaktifkan dari server SCADA baru berbasis Windows sebelum diserahkan ke produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar <em>hardening</em> <em>Group Policy</em> (GPO) dan skrip CIS Benchmark baris-demi-baris untuk setiap versi Windows Server berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pengelolaan kredensial (Bab 15.C) dan meminimalkan risiko infeksi <em>ransomware</em> sebelum membahas pemulihan di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai komputer server SCADA sekaligus untuk membuka email, berselancar di internet, dan mencetak laporan Excel pribadi.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Pencadangan Konfigurasi Offline (Golden Backup)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang strategi pencadangan <em>golden backup</em> proyek PLC, konfigurasi <em>switch</em>, parameter VFD, dan citra disk HMI/SCADA yang tahan terhadap serangan <em>ransomware</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep aturan pencadangan 3-2-1 yang disesuaikan untuk OT (minimal 1 salinan <strong>offline/air-gapped</strong> yang terputus fisik dari jaringan sehingga tak bisa dienkripsi <em>ransomware</em>); daftar item wajib cadang: <em>source project</em> PLC/<em>Safety PLC</em>, <em>firmware</em>, parameter VFD/servo, konfigurasi <em>managed switch</em>/firewall, serta <em>image</em> disk server SCADA/EWS; jadwal pencadangan setiap kali ada perubahan tervalidasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Golden backup</em> adalah salinan cadangan terverifikasi dalam keadaan bersih dan berjalan normal yang dapat dipakai memulihkan perangkat otomasi ke kondisi produksi terpercaya (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi cadangan OT: (1) pastikan berkas proyek PLC dilengkapi komentar, label simbol, dan versi perangkat lunak rekayasa yang cocok; (2) simpan satu salinan terenkripsi di media eksternal (<em>hard disk</em>/NAS terisolasi) di lemari tahan api terkunci; (3) uji coba pemulihan (<em>restore drill</em>) minimal sekali setahun pada perangkat cadangan agar cadangan tidak korup saat dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat <em>drive</em> penyimpanan PC HMI mendadak rusak dan terinfeksi, tim otomasi memasang SSD baru lalu memulihkan <em>image golden backup</em> beserta file konfigurasi terakhir dalam waktu kurang dari 90 menit. Latihan: buatkan daftar isi wajib paket <em>golden backup</em> untuk satu sel mesin berisi 1 <em>Safety PLC</em>, 2 VFD, 1 HMI, dan 1 <em>managed switch</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur <em>backup deduplication</em> atau replikasi <em>cloud disaster recovery</em> skala enterprise untuk data ERP berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung tahap pemulihan insiden siber pada Bab 19.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan satu-satunya cadangan proyek PLC di folder <em>shared drive</em> jaringan yang sama dengan server produksi sehingga ikut terenkripsi saat <em>ransomware</em> masuk.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Integritas Firmware dan Program PLC/Safety PLC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan mekanisme pemeriksaan integritas kriptografis (<em>hash/checksum</em>) guna memastikan <em>firmware</em> dan logika PLC yang berjalan di mesin bebas dari modifikasi tak sah.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>firmware</em> (sistem operasi perangkat keras) dan <em>user program</em> (logika aplikasi); cara memverifikasi <em>checksum</em> (SHA-256) berkas <em>firmware</em> resmi yang diunduh dari situs vendor sebelum pemasangan; perbandingan berkala <em>project checksum</em> / <em>Safety Signature</em> antara kondisi <em>online</em> PLC dengan <em>golden backup</em> yang disetujui; penjadwalan tinjauan integritas pada pemeliharaan rutin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi integritas (<em>integrity verification</em>, FR 3 IEC 62443-3-3, 2013) memastikan bahwa kode program, <em>firmware</em>, dan parameter konfigurasi belum berubah atau dirusak sejak terakhir kali divalidasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit integritas berkala: (1) sambungkan EWS resmi (secara <em>read-only</em>) ke PLC pada jendela pemeliharaan; (2) jalankan fitur <em>Compare Online vs Offline</em> serta catat nilai <em>Safety Signature / Checksum</em>; (3) bila ditemukan perbedaan yang tidak tercatat di log MOC, bekukan operasi zona terkait dan investigasi penyebab perubahan sebelum melanjutkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat audit kuartalan, fungsi <em>Compare</em> menemukan satu baris <em>bypass</em> sementara pada sinyal <em>interlock</em> pintu yang masih tertinggal sejak perbaikan tiga minggu lalu dan tidak tercatat dalam log MOC. Latihan: uraikan langkah verifikasi keamanan yang wajib dijalankan sebelum memasang file pembaruan <em>firmware</em> PLC yang dikirim lewat tautan email vendor.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme internal <em>secure boot</em> berbasis chip TPM dan kriptografi tanda tangan silikon pabrikan berada di luar kendali konfigurasi pengguna akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>Safety Signature</em> (Bab 10.E) dan manajemen perubahan (Bab 11.E) dengan pemantauan anomali perubahan logika di Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunduh file <em>firmware</em> PLC dari forum internet tidak resmi tanpa memverifikasi tanda tangan digital atau nilai <em>hash</em> SHA-256 pabrikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manajemen Patch, Kerentanan, dan Perubahan Terkendali di Lingkungan OT</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas realitas manajemen kerentanan di pabrik yang tak dapat sering dimatikan: siklus evaluasi risiko kerentanan OT, kontrol kompensasi untuk aset legacy, pengujian patch di staging, serta integrasi Management of Change (MOC) agar keselamatan dan keamanan tetap sinkron.</p>
  <details>
  <summary><h3>A. Tantangan Patching pada Sistem Produksi Kontinu dan Siklus Jendela Henti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami alasan <em>patching</em> agresif khas IT tidak dapat langsung ditiru di lingkungan OT serta menyusun jadwal <em>patching</em> terukur mengikuti jendela pemeliharaan pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa <em>patch</em> OT menuntut uji kompatibilitas vendor dan penghentian proses; risiko <em>downtime</em> mahal atau bahkan kehilangan sertifikasi keselamatan jika pembaruan <em>firmware</em> dilakukan sembarangan; pembedaan prioritas <em>patching</em> berdasarkan lapisan Purdue (DMZ/Level 3.5 lebih cepat, Level 1–2 menunggu <em>planned outage/turnaround</em>); pelibatan pemilik produksi sejak awal penjadwalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Planned maintenance window</em> adalah jadwal penghentian produksi yang telah disepakati lintas divisi sehingga tindakan pembaruan sistem operasi, <em>firmware</em>, dan uji fungsi keselamatan dapat dijalankan tanpa mengganggu target atau keselamatan (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan jadwal <em>patch</em>: (1) periksa apakah <em>patch</em> resmi telah divalidasi oleh pabrikan perangkat lunak SCADA/PLC (bukan hanya Microsoft/Linux); (2) nilai tingkat keterpaparan zona (aset di DMZ diprioritaskan lebih awal dibanding PLC terisolasi di Level 1); (3) selaraskan jadwal dengan siklus pemeliharaan tahunan/triwulanan pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: muncul kerentanan kritis pada layanan SMB Windows. Server <em>jump host</em> di DMZ segera diperbarui pada akhir pekan pertama, sedangkan workstation HMI lama yang tidak memiliki koneksi SMB langsung diberi aturan blokir firewall sambil menunggu penghentian produksi terencana bulan depan. Latihan: urutkan prioritas <em>patching</em> empat aset berbeda (server <em>jump host</em> DMZ, server <em>historian</em> Level 3, PC HMI terisolasi, <em>Safety PLC</em> Kategori 4) beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan alat otomatisasi <em>patch deployment</em> otomatis (WSUS/SCCM) untuk ribuan laptop kantor adalah tanggung jawab tim IT korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung perbedaan IT–OT (Bab 12.A) menuju teknik penilaian kerentanan OT di Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan <em>Windows Automatic Update</em> pada PC HMI produksi sehingga mesin mendadak <em>reboot</em> di tengah proses produksi berjalan.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Kerentanan dan Prioritisasi Risiko Khusus OT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan skor kerentanan umum (CVSS) dari dampak risiko aktual di lantai pabrik agar tim OT mampu memprioritaskan perbaikan secara rasional.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan buletin resmi (<em>security advisory</em> vendor PLC/SCADA dan CISA ICS Advisory); mengapa skor <code>CVSS 9.8</code> pada protokol yang tidak aktif atau berada di zona terisolasi tidak selalu berarti risiko darurat bagi pabrik; penggabungan skor keparahan teknis dengan faktor eksposur lokal dan dampak keselamatan (<em>safety impact</em>); pendokumentasian keputusan 'Patch', 'Mitigasi Kompensasi', atau 'Terima Sementara'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CVSS (<em>Common Vulnerability Scoring System</em>) adalah metrik numerik tingkat keparahan teknis kerentanan (0,0–10,0) yang dalam konteks OT harus selalu disaring ulang berdasarkan konteks keterpaparan jaringan dan dampak fisik (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur triase kerentanan OT: (1) cocokkan daftar model &amp; versi <em>firmware</em> pada inventaris (Bab 16.A) terhadap buletin kerentanan terbaru; (2) tanyakan apakah layanan rentan tersebut aktif dan dapat dijangkau dari zona luar; (3) nilai potensi dampak keselamatan dan produksi; (4) pilih tindakan: <em>Patch segera</em>, <em>Mitigasi kompensasi</em>, atau <em>Jadwalkan di outage berikutnya</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah kerentanan kritis CVSS 9,8 diumumkan pada antarmuka <em>web server</em> PLC merek X. Karena pada Bab 16.B insinyur sudah mematikan fitur <em>web server</em> dan memblokir port <code>TCP 80</code> di firewall <em>conduit</em>, risiko eksploitasi aktual turun drastis sehingga pembaruan <em>firmware</em> dapat ditunda dengan aman ke jadwal <em>shutdown</em> tahunan. Latihan: evaluasilah apakah kerentanan CVSS 7,5 pada server <em>jump host</em> DMZ lebih mendesak daripada CVSS 9,0 pada PLC <em>air-gapped</em> tanpa port terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik <em>reverse engineering</em> atau penulisan <em>proof-of-concept exploit</em> untuk membuktikan CVE berada di luar cakupan insinyur otomasi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan inventaris aset (Bab 16.A) dan mendasari keputusan kontrol kompensasi pada Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa teknisi menghentikan seluruh pabrik tiap kali muncul peringatan CVSS tinggi dari media sosial tanpa memverifikasi apakah fitur rentan benar-benar dipakai.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Kompensasi (Compensating Controls) untuk Aset Legacy</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang lapisan perlindungan alternatif (<em>compensating controls</em>) bagi mesin dan PLC berumur panjang (<em>legacy</em>) yang sudah tidak menerima pembaruan <em>patch</em> dari vendor.</p>
  <h4>Poin bahasan</h4>
  <p>Realitas perangkat OT <em>End-of-Life</em> (EOL) yang masih beroperasi 15–20 tahun karena biaya penggantian mekanik sangat besar; contoh kontrol kompensasi efektif: isolasi jaringan ketat (firewall industri di depan aset dengan <em>allowlist</em> sempit), penonaktifan port fisik, penguncian sakelar <code>RUN</code>, pemantauan trafik pasif (<em>IDS</em>), dan prosedur verifikasi USB; pencatatan tanggal rencana peremajaan aset (<em>lifecycle roadmap</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Compensating control</em> adalah mekanisme keamanan alternatif yang menurunkan risiko eksploitasi ke tingkat tolerabel ketika kontrol utama (seperti <em>patching</em> atau enkripsi bawaan) tidak dapat diterapkan secara teknis (IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan kontrol kompensasi aset <em>legacy</em>: (1) dokumentasikan alasan teknis mengapa aset tidak dapat di-<em>patch</em>; (2) tempatkan firewall/<em>gateway</em> eksternal untuk membatasi komunikasi hanya ke IP dan protokol mutlak; (3) tambahkan pemantauan pasif untuk mendeteksi upaya koneksi abnormal; (4) ajukan persetujuan risiko residual kepada pemilik aset (ZCR 7).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah mesin <em>milling</em> CNC keluaran 2005 masih menjalankan OS Windows XP tertanam dan tidak dapat diganti sebelum akhir dekade. Pabrik mengisolasinya di zona mikro terpisah di belakang firewall industri yang hanya mengizinkan transfer file G-code lewat stasiun pemindaian USB terawasi. Latihan: usulkan tiga kontrol kompensasi berlapis untuk PLC <em>legacy</em> yang hanya mendukung protokol Modbus TCP tanpa autentikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi ekonomi <em>capex/opex</em> pembelian lini mesin baru sepenuhnya ditangani oleh manajemen produksi dan keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan selisih <code>SL-C < SL-T</code> (Bab 14.D) dengan pemantauan anomali (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan PC HMI ber-OS kedaluwarsa tersambung bebas ke jaringan kantor hanya karena mesin tidak boleh diganti atau diperbarui.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Patch di Lingkungan Staging dan Rencana Rollback</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun protokol pengujian pembaruan perangkat lunak/firmware di lingkungan <em>staging</em> (pra-produksi) beserta langkah <em>rollback</em> cepat jika pembaruan menimbulkan masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>test bed/staging</em> (PLC cadangan, VM HMI, atau lini uji non-produksi); daftar periksa uji pra-produksi: kestabilan komunikasi SCADA, performa waktu siklus CPU, keutuhan fungsi keselamatan, dan tidak adanya konflik driver; kewajiban menyiapkan <em>golden backup</em> dan prosedur <em>rollback</em> teruji sebelum <em>patch</em> menyentuh mesin produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Rollback plan</em> adalah urutan langkah teknis terverifikasi untuk mengembalikan perangkat lunak, <em>firmware</em>, atau konfigurasi ke kondisi bersih sebelumnya apabila pembaruan gagal atau mengganggu operasi (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aman penerapan <em>patch</em> OT: (1) pastikan <em>golden backup</em> terbaru telah dibuat dan diuji; (2) instal dan uji <em>patch</em> di sistem <em>staging</em> minimal selama satu siklus kerja penuh yang mewakili; (3) dokumentasikan estimasi durasi <em>downtime</em> dan batas waktu <em>abort</em> (misalnya bila tidak pulih dalam 45 menit, eksekusi <em>rollback</em>); (4) jalankan uji fungsi dan keselamatan pasca-penerapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum memperbarui <em>firmware</em> pada <em>switch</em> inti sel robot, tim menguji <em>patch</em> di unit <em>spare</em> laboratorium selama 24 jam untuk memastikan konfigurasi VLAN dan prioritas QoS PROFIsafe tidak terhapus. Latihan: buat daftar periksa lima tahap pra- dan pasca-penerapan <em>patch</em> untuk satu server <em>historian</em> SCADA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembangunan <em>digital twin</em> fisik berskala penuh pabrik berada di luar skala anggaran umum pengantar manajemen <em>patch</em> ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan <em>golden backup</em> (Bab 16.E) dan memicu uji ulang fungsi keselamatan (Bab 11.E) bila menyentuh komponen terkait keselamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan <em>patch</em> langsung pada lima workstation produksi secara serentak tanpa mengujinya lebih dulu pada satu unit terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Management of Change (MOC) Keselamatan dan Keamanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan prosedur <em>Management of Change</em> (MOC) untuk perubahan fisik/logika keselamatan dan perubahan siber/jaringan agar satu perubahan tidak merusak lapisan lainnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu MOC terpadu: pembaruan <em>firmware</em> PLC, perubahan aturan firewall/<em>conduit</em>, penambahan perangkat IIoT baru, modifikasi kata sandi/akun, atau perubahan logika <em>Safety PLC</em>; alur kerja: Permintaan → Analisis Dampak Ganda (<em>Safety &amp; Security</em>) → Pengujian → Persetujuan → Implementasi → Pembaruan Dokumentasi (SRS, ZCD, <em>Checksum</em>, Inventaris).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Management of Change</em> (MOC) adalah proses terstruktur untuk memastikan setiap perubahan pada aset produksi atau kontrol dievaluasi dampaknya terhadap keselamatan, keandalan, dan keamanan siber sebelum dilaksanakan (IEC 62443-2-1, 2010; ISO 13849-1, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi MOC dua pertanyaan wajib: (1) <em>Tinjauan Keselamatan:</em> apakah perubahan memengaruhi fungsi <code>SF-xx</code>, waktu respons, kategori, atau <code>Safety Signature</code>? (2) <em>Tinjauan Keamanan:</em> apakah perubahan membuka <em>access point</em> baru, mengubah aturan <em>conduit</em>, atau menurunkan <code>SL-A</code>? Jika salah satu 'Ya', wajib libatkan pemilik disiplin terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim produksi ingin memasang <em>gateway</em> Wi-Fi pada mesin kemas untuk mengirim data OEE ke dashboard <em>cloud</em>. Alur MOC menghentikan pemasangan mendadak karena tim keamanan OT mendeteksi risiko <em>access point</em> baru yang menembus batas SuC dan menuntut pemasangan <em>conduit</em> melalui DMZ. Latihan: evaluasilah dampak keselamatan dan keamanan dari permintaan penambahan satu port <em>remote</em> VPN baru pada panel <em>Safety PLC</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi formulir elektronik MOC dengan sistem ERP perawatan korporat (misalnya SAP PM) disesuaikan dengan praktik masing-masing perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan MOC keselamatan (Bab 11.E) dan menjaga keakuratan diagram ZCD (Bab 13.E) sepanjang umur pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan tim vendor mengubah aturan firewall atau <em>firmware</em> PLC di akhir pekan secara lisan tanpa tiket MOC dan tanpa pembaruan diagram ZCD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemantauan Anomali, Deteksi Intrusi Pasif, dan Logging OT</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mendeteksi penyimpangan atau serangan sedini mungkin tanpa mengganggu kinerja kontrol: keunggulan pemantauan pasif (SPAN/TAP), baseline trafik protokol industri, deteksi perubahan logika PLC, sentralisasi log, serta indikator anomali kunci.</p>
  <details>
  <summary><h3>A. Pemindaian Aktif Berbahaya vs Pemantauan Pasif (SPAN/Network TAP)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode visibilitas jaringan OT yang aman melalui pencerminan trafik pasif (<em>SPAN</em> atau <em>Network TAP</em>) tanpa mengirim paket pengganggu ke PLC/RTU sensitif.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa <em>active scanning/polling</em> agresif dapat memicu <em>buffer overflow</em> atau <em>hang</em> pada perangkat kontrol lawas; perbedaan <em>SPAN/Port Mirroring</em> pada <em>managed switch</em> (murah, berisiko kehilangan paket saat beban penuh) vs <em>Network TAP</em> perangkat keras (independen, tidak pernah menyuntikkan paket balik ke jaringan produksi); penempatan titik sensor pada batas <em>switch</em> inti zona.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Passive network monitoring</em> adalah metode pengamatan salinan lalu lintas data jaringan secara satu arah (<em>read-only</em>) menggunakan <em>SPAN port</em> atau <em>TAP</em> perangkat keras tanpa berinteraksi langsung dengan perangkat OT (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penempatan titik pengamatan pasif: (1) identifikasi <em>switch</em> tempat trafik antar-zona (Level 1–2–3) berkumpul; (2) konfigurasi <em>mirroring</em> satu arah ke port sensor IDS/pemantau (pastikan tidak ada rute <em>transmit</em> kembali); (3) untuk zona kritis keselamatan, utamakan <em>hardware TAP</em> pasif agar kegagalan alat pemantau tidak pernah memutus kabel produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik minuman memasang <em>hardware TAP</em> di antara <em>switch</em> inti SCADA dan <em>switch</em> lini pengisian untuk mendeteksi trafik abnormal ke arah PLC tanpa pernah mengirim satu pun paket tambahan ke jaringan proses. Latihan: bandingkan kelebihan, kelemahan, dan biaya relatif antara <em>SPAN port</em> dan <em>optical/copper TAP</em> untuk memantau zona kontrol utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail perangkat lunak komersial pemantau paket (<em>OT NDR</em>) dan kalibrasi daya optik fiber tidak dibahas secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi larangan pemindaian agresif (Bab 12.A) dan menyediakan sumber data bagi deteksi anomali pada Bab 18.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor pemantau pasif yang salah konfigurasi sehingga tidak sengaja menjembatani trafik dari dua zona berbeda dan merusak segmentasi.</p>
  </details>
  <details>
  <summary><h3>B. Baseline Trafik Protokol Industri (Modbus TCP, EtherNet/IP, PROFINET)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat lalu lintas jaringan OT yang sangat teratur dan repetitif untuk membangun <em>baseline</em> komunikasi normal dan mengenali anomali.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa trafik OT jauh lebih deterministik dibanding jaringan IT kantor (pasangan IP–IP tetap, jadwal <em>polling</em> konstan, fungsi perintah terbatas); ciri umum protokol industri utama: Modbus TCP (port <code>502</code>, <em>function codes</em> baca/tulis), EtherNet/IP (port <code>44818</code>/<code>2222</code>), PROFINET; penyusunan <em>allowlist</em> komunikasi normal (siapa berbicara dengan siapa, kapan, dan memakai perintah apa).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Traffic baseline</em> adalah profil pola komunikasi normal jaringan otomasi selama siklus produksi penuh—mencakup daftar aset, pasangan alamat, protokol, <em>function code</em>, dan laju paket (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembentukan <em>baseline</em> OT: (1) rekam trafik pasif selama 1–2 minggu operasi normal (mencakup <em>start-up</em>, produksi puncak, dan pergantian produk); (2) ekstrak daftar unik pasangan <code>(IP Sumber, IP Tujuan, Protokol, Port, Function Code)</code>; (3) tinjau setiap entri tak dikenal untuk membersihkan konfigurasi liar sebelum mengaktifkan mode peringatan anomali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selama produksi normal, server HMI <code>10.10.2.5</code> hanya mengirim perintah <code>Read Holding Registers</code> (<code>FC 03</code>) Modbus TCP ke PLC <code>10.10.1.10</code>. Kemunculan tiba-tiba perintah <code>Write Single Coil</code> (<code>FC 05</code>) dari IP workstation tak dikenal langsung ditandai sebagai anomali kritis. Latihan: tuliskan tiga karakteristik yang membedakan pola trafik jaringan pabrik normal dari jaringan perkantoran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembongkaran struktur <em>frame</em> biner <em>hexadecimal</em> tiap protokol industri secara mendalam berada pada ranah analisis protokol tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan inventaris aset (Bab 16.A) dan aturan <em>conduit</em> (Bab 13.C) dengan deteksi intrusi pada Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan mode peringatan anomali sebelum menyelesaikan fase pembelajaran <em>baseline</em>, sehingga ratusan <em>false positive</em> membuat operator mengabaikan alarm nyata.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Perubahan Logika PLC, Force I/O, dan Perintah Tak Sah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pola perintah kontrol berbahaya yang wajib segera menghasilkan peringatan tingkat tinggi saat terdeteksi pada jaringan atau <em>log</em> PLC.</p>
  <h4>Poin bahasan</h4>
  <p>Peristiwa berisiko tinggi di OT: perintah <code>Download/Upload Program</code>, <code>Stop CPU</code>, <code>Change Mode (RUN→PROG)</code>, pengaktifan <em>Force I/O</em>, modifikasi parameter <em>setpoint</em> atau <em>timer</em> keselamatan di luar jadwal MOC, serta upaya pemindaian port atau <em>brute-force</em> kata sandi; korelasi peristiwa dengan jadwal pemeliharaan dan tiket MOC aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Unauthorized PLC state change</em> adalah setiap perubahan mode operasi, program, atau pemaksaan nilai I/O yang terjadi tanpa otorisasi tiket MOC atau di luar jendela pemeliharaan yang sah (IEC 62443-3-3, 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aturan deteksi anomali kritis: (1) tandai seluruh IP resmi EWS yang boleh mengirim perintah konfigurasi ke PLC; (2) picu alarm prioritas tinggi seketika bila muncul perintah <code>Stop CPU</code>, <code>Program Download</code>, atau <code>Force I/O</code> di luar jadwal kerja sah atau dari IP bukan EWS; (3) verifikasi silang terhadap log MOC sebelum menganggap alarm sebagai palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pukul 02.15 dini hari ketika tidak ada jadwal perawatan, sensor pasif menangkap paket <code>STOP CPU</code> menuju PLC konveyor utama dari alamat IP laptop asing. Sistem memicu eskalasi seketika kepada <em>shift leader</em> dan insinyur OT. Latihan: sebutkan empat peristiwa terkait PLC atau <em>Safety PLC</em> yang pantas diberi prioritas alarm tertinggi (P1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tindakan pencegahan langsung di dalam perangkat keras melalui <em>inline IPS</em> yang dapat memutus trafik produksi otomatis harus dikaji sangat hati-hati agar tidak mengganggu <em>safe state</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong pemantauan integritas program (Bab 16.F) dan aturan perubahan MOC (Bab 17.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan peringatan perubahan logika PLC sama rendahnya dengan <em>log</em> informasi harian biasa yang baru dibaca sebulan sekali.</p>
  </details>
  <details>
  <summary><h3>D. Sentralisasi Log, Sinkronisasi Waktu (NTP), dan Retensi Bukti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pengumpulan <em>log</em> terpusat dari firewall, <em>switch</em>, workstation, dan server SCADA ke server <em>Syslog/SIEM</em> dengan penanda waktu yang sinkron untuk mendukung investigasi insiden.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber <em>log</em> kunci di OT: firewall/<em>conduit</em>, <em>managed switch</em> (status port naik/turun), server SCADA/HMI (login gagal, perubahan <em>setpoint</em>), <em>jump host</em> DMZ (sesi vendor), dan EWS; kewajiban sinkronisasi jam menggunakan server NTP internal OT (tanpa menyambungkan PLC langsung ke internet); penentuan masa simpan (<em>retention</em>) <em>log</em> untuk kebutuhan audit dan rekonstruksi kejadian; perlindungan <em>log</em> agar tidak dapat dihapus penyerang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FR 6 (<em>Timely Response to Events</em>) IEC 62443-3-3 (2013) mewajibkan pengumpulan, pemeliharaan, dan tinjauan rekaman audit (<em>audit logs</em>) guna memastikan aktivitas mencurigakan dapat ditelusuri secara kronologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata kelola <em>logging</em> OT: (1) arahkan semua perangkat berkemampuan <em>syslog</em> untuk mengirim salinan <em>log</em> secara satu arah menuju kolektor log lokal di Level 3 atau DMZ; (2) sinkronkan seluruh jam perangkat ke satu server NTP lokal yang sama (toleransi selisih $<1\text{ s}$); (3) terapkan izin <em>append-only</em> dan retensi minimum sesuai kebijakan audit (misalnya 90–365 hari).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat terjadi gangguan mendadak pada dua PLC dan satu HMI, selisih jam 40 menit antar-perangkat membuat tim gagal menyusun kronologi serangan. Setelah seluruh perangkat disinkronkan ke satu server NTP internal di Level 3, urutan kejadian dapat direkonstruksi tepat per detik. Latihan: daftarkan empat sumber <em>log</em> paling bernilai di sel otomasi dan alasan pentingnya masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Arsitektur <em>big data</em> SIEM korporat dan penulisan aturan korelasi SPL/KQL tingkat lanjut dikelola oleh tim SOC/IT.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jejak audit untuk investigasi pasca-insiden pada Bab 19.E dan audit kepatuhan Bab 20.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>log</em> keamanan hanya tersimpan di dalam memori lokal PC atau <em>switch</em> yang cepat tertimpa dalam beberapa jam atau ikut hilang saat perangkat di-restart.</p>
  </details>
  <details>
  <summary><h3>E. Indikator Anomali Kunci dan Alur Eskalasi Operator ke Tim OT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar indikator praktis yang mudah dikenali oleh operator maupun teknisi pabrik beserta alur eskalasi cepat menuju insinyur otomasi dan tim keamanan.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala anomali non-jaringan yang sering pertama kali dilihat operator (layar HMI melambat drastis, jendela <em>pop-up</em> asing, kursor bergerak sendiri, file terenkripsi, alarm <em>trip</em> jaringan berulang tanpa sebab mekanik); prinsip <em>zero blame reporting</em> agar operator tidak takut melapor; alur eskalasi berjenjang (Operator → <em>Shift Supervisor</em> → Insinyur Otomasi/OT → Tim Keamanan/SOC); kaitan awal dengan respons insiden Bab 19.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eskalasi dini (<em>early escalation</em>) adalah prosedur pelaporan terstruktur dari personel lantai pabrik ketika muncul gejala anomali teknis maupun visual yang tidak biasa agar kerusakan dapat dibatasi sebelum menyebar (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur respons awal operator (3 langkah): (1) <strong>Amati &amp; Catat</strong> waktu, layar, dan pesan error yang muncul (jangan buru-buru me-<em>reboot</em> komputer karena dapat menghapus bukti memori!); (2) <strong>Amankan Fisik</strong> mesin ke <em>safe state</em> bila proses terlihat tak terkendali; (3) <strong>Lapor Segera</strong> melalui kontak darurat OT internal sambil menunggu arahan isolasi jaringan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator melihat <em>mouse</em> pada workstation SCADA bergerak sendiri dan menutup jendela pemantau alarm. Alih-alih langsung mencabut kabel listrik PC dan mengabaikannya, operator menekan tombol <em>Stop</em> lokal yang aman dan segera menelepon insinyur OT jaga. Latihan: buat poster kartu saku alur eskalasi 4 kotak untuk operator di ruang kontrol lini pengemasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis forensik memori RAM dan identifikasi indikator kompromi (<em>IoC</em>) tingkat mendalam dilakukan oleh tim spesialis respons insiden.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan mengalir langsung ke pelaksanaan <em>playbook</em> respons insiden serta pemulihan pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan operator langsung melakukan <em>format</em> ulang PC HMI yang terinfeksi sebelum insinyur OT sempat memeriksa apakah infeksi telah menyebar ke PLC lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Respons Insiden Dasar dan Pemulihan Sistem Kontrol Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali insinyur otomasi dengan prosedur respons insiden dan pemulihan OT berbasis NIST SP 800-82 Rev. 3 (2023): penyusunan playbook, koordinasi peran lintas tim, isolasi jaringan yang tetap menjaga safe state mesin, pemulihan bare-metal dari golden backup, serta evaluasi pasca-insiden.</p>
  <details>
  <summary><h3>A. Penyusunan Playbook Respons Insiden OT (NIST SP 800-82 Rev. 3)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang <em>playbook</em> respons insiden OT ringkas dan dapat dieksekusi di bawah tekanan untuk skenario paling umum (infeksi <em>ransomware</em>, akses tak sah, dan kehilangan visibilitas HMI).</p>
  <h4>Poin bahasan</h4>
  <p>Empat fase siklus hidup respons insiden NIST (Persiapan → Deteksi &amp; Analisis → Pembendungan, Pemberantasan, &amp; Pemulihan → Aktivitas Pasca-Insiden); perbedaan fokus <em>playbook</em> IT vs OT (mengutamakan keselamatan fisik dan penghentian aman proses sebelum memutus daya/jaringan); penyimpanan salinan cetak <em>playbook</em> agar tetap terbaca saat seluruh server jaringan lumpuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>OT Incident Response Playbook</em> adalah panduan langkah-demi-langkah teruji untuk menanggapi kategori insiden keamanan siber tertentu di lingkungan kontrol tanpa memperparah risiko keselamatan atau kerusakan fisik (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penulisan satu <em>playbook</em> siap pakai: untuk setiap skenario (misalnya 'Ransomware di HMI Level 2'), tentukan: (1) pemicu pengaktifan; (2) siapa koordinator insiden; (3) tindakan pengamanan fisik mesin; (4) langkah isolasi <em>conduit</em> spesifik; (5) kriteria pemulihan aman (<em>return-to-service</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat <em>ransomware</em> menyerang jaringan kantor Level 4, tim langsung membuka binder cetak <em>Playbook-01</em> di ruang kontrol, memeriksa apakah ada sesi <em>conduit</em> DMZ yang masih aktif, lalu menutup akses VPN/DMZ sebagai tindakan pencegahan sebelum infeksi menyeberang ke Level 3. Latihan: tuliskan draf lima langkah inti <em>playbook</em> untuk skenario 'Ditemukan USB asing tercolok ke workstation rekayasa'.</p>
  <h4>Batas Cakupan</h4>
  <p>Negosiasi pemerasan siber, aspek pelaporan hukum pidana, dan klaim asuransi siber korporat berada di luar ranah teknis insinyur OT.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti eskalasi anomali (Bab 18.E) dan memandu tiga subbab pelaksanaan di Bab 19.B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyimpan file <em>playbook</em> respons insiden di dalam server file jaringan yang justru ikut terkunci saat terjadi serangan <em>ransomware</em>.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Peran: Operator, Insinyur Otomasi, dan Tim Keamanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan garis komando dan koordinasi yang tegas antara operator produksi, insinyur otomasi/OT, tim keamanan/IT, dan manajemen pabrik selama insiden berlangsung.</p>
  <h4>Poin bahasan</h4>
  <p>Peran Operator &amp; <em>Shift Leader</em> (mengamankan proses fisik dan manusia, melaporkan gejala); peran Insinyur Otomasi/OT (mengevaluasi <em>safe state</em>, memutus <em>conduit</em> terpilih, memulihkan PLC/HMI); peran Tim Keamanan/SOC (menganalisis <em>malware</em>, mengamankan batas IT/DMZ, mengumpulkan bukti); peran Manajer Pabrik (otorisasi <em>shutdown</em> produksi dan komunikasi eksternal); pentingnya daftar kontak darurat <em>offline</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Incident Command Structure</em> (ICS) adalah pembagian wewenang sementara selama krisis guna memastikan keputusan keselamatan tidak tumpang tindih dengan keputusan teknis jaringan (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata kelola koordinasi krisis: (1) tegaskan satu aturan emas—<em>keputusan keselamatan proses fisik selalu berada pada pemilik produksi/OT</em>; (2) tim keamanan IT tidak diizinkan mematikan server atau memutus <em>switch</em> OT tanpa konfirmasi insinyur otomasi; (3) sediakan daftar nomor telepon seluler utama dan cadangan dalam bentuk cetak di tiap ruang kontrol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat SOC mendeteksi trafik mencurigakan menuju <em>historian</em> Level 3, alih-alih langsung memutus daya <em>switch</em> utama dari jauh, tim SOC menghubungi insinyur otomasi yang segera mengonfirmasi bahwa pemutusan sementara <em>conduit</em> <code>C-02</code> tidak akan mengganggu kontrol PID PLC lokal. Latihan: susun tabel pembagian tugas (1 kalimat per peran) untuk empat pihak saat terjadi dugaan peretasan layar HMI.</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen komunikasi media massa dan hubungan regulator pemerintah berada pada divisi hubungan masyarakat dan hukum korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke latihan simulasi <em>tabletop exercise</em> lintas tim pada Bab 20.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim IT memutus kabel jaringan lini produksi secara sepihak tanpa memberi tahu operator sehingga mesin kehilangan kontrol umpan balik secara mendadak.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Zona dan Jaringan dengan Tetap Mempertahankan Safe State</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan tindakan pembendungan (<em>containment</em>) dengan mengisolasi zona atau <em>conduit</em> yang terdampak sambil memastikan fungsi keselamatan mesin dan proses fisik tetap dalam keadaan aman.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan diagram ZCD (Bab 13.E) untuk menentukan <em>conduit</em> mana yang harus diputus; perbedaan <em>island mode</em> (PLC tetap berjalan mandiri secara lokal tanpa HMI/SCADA pusat) vs <em>controlled safe shutdown</em>; mengutamakan penguncian aturan firewall atau pemutusan <em>uplink</em> DMZ daripada mematikan sakelar listrik utama mesin secara kasar; pencegahan hilangnya fungsi <em>safety interlock</em> selama isolasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safe containment</em> adalah tindakan membatasi penyebaran gangguan siber antar-zona dengan tetap menjaga kondisi fisik mesin di dalam batas operasi aman atau <em>safe state</em> (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur isolasi aman berbasis ZCD: (1) pastikan status proses fisik stabil atau sudah dipindahkan ke <em>safe state</em> melalui kendali lokal; (2) tutup aturan <em>conduit</em> pada firewall di batas zona terdampak (mulai dari DMZ menuju Level 3, lalu Level 2); (3) verifikasi bahwa fungsi E-Stop dan <em>guard interlock</em> kabel keras tetap bekerja penuh; (4) pantau secara visual kondisi mesin selama masa isolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>ransomware</em> menyerang workstation HMI di Zona Lini B. Dengan merujuk ZCD, insinyur OT langsung mematikan port <em>uplink</em> menuju Zona Lini B pada <em>switch</em> inti; Lini A dan C tetap aman berproduksi sementara operator menghentikan Lini B secara tertib menggunakan kontrol lokal. Latihan: evaluasilah apakah aman mencabut kabel <em>safety fieldbus</em> untuk mengisolasi ancaman siber saat robot masih membawa beban berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tindakan penanggulangan siber ofensif (<em>hack-back</em>) dilarang secara hukum maupun etika profesi dan tidak termasuk dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peta <em>Zone and Conduit Diagram</em> (Bab 13.E) dan prinsip <em>safe state</em> (Bab 2.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut kabel fiber tulang punggung pabrik secara panik sebelum memeriksa apakah ada sistem pengawasan keselamatan terdistribusi yang bergantung padanya.</p>
  </details>
  <details>
  <summary><h3>D. Pemulihan Bare-Metal PLC/HMI dan Verifikasi Sebelum Operasi Ulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memulihkan aset OT yang terkompromi secara bersih dari <em>golden backup offline</em> serta menjalankan daftar periksa verifikasi keselamatan dan keamanan sebelum produksi dihidupkan kembali.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan pemulihan dari lapisan bawah/aman ke atas (memperbaiki akar penyebab/lubang masuk terlebih dahulu → memulihkan <em>switch</em>/firewall → memulihkan PLC/<em>Safety PLC</em> &amp; verifikasi <em>checksum</em> → memulihkan HMI/SCADA → membuka kembali <em>conduit</em> bertahap); bahaya memulihkan data tanpa membersihkan celah awal (infeksi berulang); pengujian fungsi keselamatan (<em>E-Stop, interlock</em>) wajib sebelum produksi penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bare-metal recovery</em> adalah pemulihan penuh sistem (OS, aplikasi, konfigurasi, atau <em>firmware</em> dan program PLC) pada media penyimpanan bersih dari salinan <em>golden backup offline</em> terpercaya (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemulihan dan <em>return-to-service</em>: (1) verifikasi akar celah (misalnya akun <em>default</em> atau modem liar) sudah ditutup; (2) instal ulang/pulihkan citra bersih dari media <em>offline</em> dan cocokkan <em>hash/Safety Signature</em>; (3) lakukan uji fungsi keselamatan inti dan verifikasi kalibrasi parameter proses; (4) nyalakan kembali produksi secara bertahap di bawah pemantauan ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah workstation SCADA diinstal ulang dari <em>golden backup</em> dan aturan firewall diperketat, tim membandingkan ulang tanda tangan digital program <em>Safety PLC</em> terhadap rekaman validasi terakhir sebelum menyetujui tombol <em>Start</em> lini produksi. Latihan: urutkan lima langkah pemulihan dari kondisi nol setelah serangan <em>ransomware</em> yang melumpuhkan EWS, HMI, dan <em>historian</em> Level 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode dekripsi paksa terhadap <em>ransomware</em> modern dan pemulihan data laboratorium forensik berada di luar lingkup insinyur otomasi pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan aset <em>golden backup</em> (Bab 16.E), <em>Safety Signature</em> (Bab 16.F), dan prinsip uji ulang keselamatan (Bab 11.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Segera menghubungkan kembali mesin ke jaringan lama begitu pemulihan selesai tanpa lebih dulu menutup kerentanan awal yang menjadi pintu masuk serangan.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Pasca-Insiden (Lessons Learned) dan Penguatan Berkelanjutan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan tinjauan pasca-insiden yang objektif dan berfokus pada perbaikan sistem untuk memperbarui arsitektur, <em>playbook</em>, dan pelatihan personel.</p>
  <h4>Poin bahasan</h4>
  <p>Penyusunan garis waktu (<em>timeline</em>) faktual berbasis <em>log</em> NTP; pertanyaan kunci rapat <em>lessons learned</em> tanpa budaya menyalahkan (<em>blameless post-mortem</em>): apa yang bekerja baik, di mana celah deteksi/isolasi, berapa lama waktu pemulihan aktual (<em>MTTR</em>), dan perbaikan apa yang harus masuk rencana kerja; pembaruan dokumen CRS, ZCD, <em>playbook</em>, dan materi pelatihan operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lessons learned review</em> adalah evaluasi terstruktur pasca-insiden guna mengubah pengalaman gangguan menjadi pembaruan kontrol teknis, prosedural, dan kesiapan manusia (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan pasca-insiden: (1) terbitkan laporan singkat dalam 1–2 minggu berisi kronologi, akar penyebab teknis, dampak produksi/keselamatan, dan daftar tindakan perbaikan; (2) tetapkan penanggung jawab serta tenggat waktu tiap perbaikan; (3) perbarui ZCD, CRS, dan <em>playbook</em> bila ada temuan perubahan arsitektur atau celah prosedur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rapat <em>lessons learned</em> pasca-insiden USB menemukan bahwa operator butuh waktu 35 menit hanya untuk menemukan kunci cadangan lemari <em>golden backup</em>. Tindakan perbaikannya ialah menambahkan prosedur akses kunci cepat dan jadwal latihan pemulihan setengah tahunan. Latihan: tuliskan tiga pertanyaan evaluasi objektif yang harus dijawab tim OT pasca-insiden gangguan HMI selama 4 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tindakan disipliner kepegawaian atau proses audit keuangan eksternal tidak dibahas dalam kerangka teknis pasca-insiden ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke siklus perbaikan tata kelola dan audit berkala pada Bab 20.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan insiden dengan kalimat 'kesalahan manusia (<em>human error</em>)' tanpa menggali mengapa sistem memungkinkan kesalahan tunggal itu berdampak luas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Pagar Pelindung Digital: Tata Kelola Siklus Hidup dan Kesiapan Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh prinsip keselamatan mesin (Bagian I), keselamatan fungsional PL/SIL (Bagian II), dan keamanan siber OT (Bagian III) ke dalam tata kelola siklus hidup terpadu, pengelolaan vendor, simulasi tabletop, audit kesiapan, serta jembatan menuju komisioning dan troubleshooting (Buku 23).</p>
  <details>
  <summary><h3>A. Integrasi Dokumen SRS Keselamatan dan CRS Keamanan Siber</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan <em>Safety Requirements Specification</em> (SRS) dan <em>Cybersecurity Requirements Specification</em> (CRS) ke dalam satu paket rekayasa pabrik yang konsisten dan saling mendukung.</p>
  <h4>Poin bahasan</h4>
  <p>Titik temu wajib kedua dokumen: akses jarak jauh <em>Safety PLC</em> (Klausul 5.2.4 ISO 13849-1, 2023), proteksi <em>checksum</em>/program keselamatan, isolasi zona <em>safety network</em>, serta pencadangan <em>golden backup</em>; peniadaan persyaratan kontradiktif (misalnya <em>auto-logout</em> layar yang menghambat tombol reset alarm darurat); keterlacakan ID fungsi <code>SF-xx</code> terhadap ID zona/conduit <code>Z-xx</code>/<code>C-xx</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Integrated Safety–Security Specification</em> adalah tautan matriks keterlacakan antara persyaratan keselamatan fungsional (SRS) dan kontrol keamanan siber (CRS) agar keduanya dapat diverifikasi dalam satu siklus proyek (IEC, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan konsistensi SRS–CRS: (1) tempatkan setiap fungsi <code>SF-xx</code> di baris tabel; (2) cantumkan zona/conduit tempat perangkatnya berada beserta <code>SL-T</code>; (3) periksa apakah ada kontrol keamanan (misalnya enkripsi atau <em>lockout</em>) yang mengganggu batas waktu respons $T_{total}$ atau akses darurat operator; (4) simpan paket terpadu di repositori dokumen teknis mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi <code>SF-02</code> (<code>guard interlock</code> sel robot, <code>PLr = d</code>) dipetakan langsung ke <code>Zone Z-01 (SL-T = 2)</code> dan mensyaratkan kunci mode fisik <code>RUN</code> serta blokir port servis pada <em>Safety PLC</em> agar nilai <code>Safety Signature</code> terjaga. Latihan: susun satu baris matriks keterlacakan SRS–CRS untuk fungsi E-Stop yang terhubung melalui <em>safety fieldbus</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Standarisasi sistem manajemen dokumen mutu korporat (misalnya ISO 9001) di luar rincian teknis matriks rekayasa ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis SRS (Bab 7.B), CRS (Bab 14.E), dan prinsip konvergensi awal (Bab 1.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan dokumen keselamatan di lemari tim K3 dan dokumen siber di server tim IT tanpa pernah disandingkan saat desain mesin baru.</p>
  </details>
  <details>
  <summary><h3>B. Pengawasan Vendor dan Integrator Sistem (Shared Responsibility)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan persyaratan teknis pengadaan dan pemeliharaan agar pemasok mesin (<em>OEM</em>), integrator sistem, dan kontraktor mematuhi standar keselamatan maupun keamanan siber pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>shared responsibility</em> dalam IEC 62443 (2020) antara pemilik aset, integrator sistem (62443-2-4), dan pemasok produk (62443-4-2); klausul wajib pengadaan mesin baru: serah terima <em>validation record</em> PL/SIL lengkap, bebas kredensial <em>default</em>, tanpa modem <em>remote</em> tersembunyi, dokumentasi ZCD &amp; <em>golden backup</em>, serta jadwal dukungan <em>patch</em>; daftar periksa serah terima (<em>FAT/SAT</em>) terpadu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Shared responsibility</em> (tanggung jawab bersama) menegaskan bahwa keamanan dan keselamatan siklus hidup hanya tercapai jika pemasok membangun produk aman, integrator mengonfigurasinya dengan benar, dan pemilik mengoperasikannya secara disiplin (IEC, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi &amp; serah terima proyek integrator: (1) masukkan syarat SRS, target PL/SIL, dan <code>SL-T</code> ke dokumen tender (<em>RFP</em>); (2) uji pemenuhan <em>hardening</em>, kunci <em>default password</em>, dan <em>fault injection</em> saat <em>Factory Acceptance Test</em> (FAT) di bengkel vendor; (3) tahan pelunasan akhir sampai <em>Validation Record</em>, ZCD, dan <em>golden backup</em> resmi diserahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat FAT mesin pengisian baru, insinyur pabrik menemukan vendor memasang router seluler tersembunyi untuk dukungan garansi. Berdasarkan klausul kontrak keamanan OT, router tersebut wajib dicabut dan dialihkan melalui DMZ resmi pabrik sebelum pengiriman disetujui. Latihan: tuliskan tiga klausul persyaratan siber dan dua klausul keselamatan yang wajib ada dalam dokumen tender mesin otomasi baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan bahasa kontrak hukum perdata, penalti keterlambatan, dan arbitrase sengketa komersial berada pada departemen legal perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung peta seri IEC 62443 (Bab 12.D) dan akses jarak jauh vendor (Bab 15.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli mesin baru hanya berdasarkan spesifikasi kecepatan produksi dan harga termurah tanpa menuntut dokumentasi PL/SIL dan arsitektur keamanan OT.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Tabletop Exercise: Skenario Gangguan Ganda Keselamatan dan Siber</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang dan menjalankan latihan diskusi meja (<em>tabletop exercise</em>) yang menguji kesiapan tim menghadapi skenario krisis gabungan (keselamatan mesin dan keamanan siber OT).</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa latihan <em>tabletop</em> murah, aman (tanpa menyentuh mesin aktif), namun sangat efektif menemukan celah komunikasi; contoh skenario: serangan <em>ransomware</em> pada server SCADA bertepatan dengan gangguan <em>sensor interlock</em> atau tuntutan <em>restart</em> produksi mendesak; peran fasilitator, pencatat waktu, dan peserta lintas fungsi; dokumentasi temuan perbaikan pasca-simulasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Tabletop exercise</em> adalah simulasi terstruktur berbasis diskusi skenario di ruang rapat untuk menguji efektivitas <em>playbook</em>, kejelasan peran, dan kecepatan pengambilan keputusan lintas tim tanpa risiko menghentikan pabrik nyata (NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaksanaan simulasi 90 menit: (1) siapkan skenario realistis dengan 3–4 suntikan kejadian bertahap (<em>injects</em>); (2) hadirkan operator, insinyur OT, K3, dan tim IT/keamanan; (3) uji apakah tiap peran tahu harus berbuat apa memakai salinan cetak ZCD &amp; <em>playbook</em>; (4) akhiri dengan 3 tindakan perbaikan prioritas bertenggat waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada simulasi 'Koneksi Vendor Mencurigakan saat Pergantian Shift', tim menyadari bahwa teknisi malam tidak memiliki salinan cetak nomor kontak insinyur OT maupun akses ke buku <em>password vault</em>. Temuan sederhana ini segera diperbaiki sebelum insiden nyata terjadi. Latihan: rancang dua <em>inject</em> beruntun untuk simulasi <em>tabletop</em> berdurasi 1 jam di lini perakitan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan fisik skala penuh dengan penghentian daya seluruh gedung (<em>live full-scale drill</em>) memerlukan perencanaan produksi dan otorisasi direksi tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji secara nyata efektivitas <em>playbook</em> dan pembagian peran yang dirancang di Bab 19.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat skenario simulasi yang terlalu dramatis (seperti film fiksi) sehingga tim lupa melatih prosedur dasar seperti isolasi <em>conduit</em> dan pengecekan <em>golden backup</em>.</p>
  </details>
  <details>
  <summary><h3>D. Audit Kepatuhan Berkala dan Metrik Kesiapan Pagar Pelindung Digital</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan indikator kinerja utama (KPI) dan jadwal audit berkala untuk memastikan tingkat keselamatan mesin dan keamanan siber OT tidak mengalami penurunan (<em>security/safety drift</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>drift</em> (kunci panel tak lagi terpasang, <em>bypass</em> sementara terlupakan, <em>access point</em> liar muncul seiring waktu); metrik keselamatan praktis (% fungsi <code>SF-xx</code> tervalidasi mutakhir, % perangkat lulus uji rutin E-Stop/pintu, jumlah temuan <em>defeat</em>); metrik keamanan OT praktis (% aset terinventarisasi lengkap, % akun <em>default</em> dihapus, usia <em>golden backup</em> teruji, jumlah titik <em>conduit</em> terpantau); siklus tinjauan kuartalan dan tahunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Safety and security drift</em> adalah penurunan bertahap efektivitas proteksi mesin dan jaringan OT akibat perubahan kecil harian yang tidak terkendali serta kurangnya audit berkala (IEC, 2020; ISO, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur skor kesiapan kuartalan (5 indikator inti): hitung persentase pemenuhan tiap metrik pada daftar periksa (misalnya: $100\%$ inventaris mutakhir, $100\%$ panel terkunci &amp; sakelar di <code>RUN</code>, $\le 30$ hari uji <em>backup</em> kritis, $0$ akun <em>default</em>, dan $100\%$ tiket MOC tertutup dengan <em>Safety Signature</em> cocok). Setiap metrik $<100\%$ langsung memicu tindakan korektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit kuartalan menemukan metrik 'panel terkunci' turun dari 100% menjadi 72% akibat satu proyek ekspansi yang masih berjalan. Temuan ini langsung ditindaklanjuti dengan penertiban akses kontraktor sebelum timbul insiden. Latihan: susun satu kartu skor ringkas berisi tiga metrik keselamatan dan tiga metrik keamanan siber OT yang bisa dilaporkan dalam 5 menit ke manajer pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit sertifikasi resmi pihak ketiga untuk penerbitan tanda CE atau sertifikat manajemen ISO/IEC dilaksanakan oleh lembaga tersertifikasi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemantauan MOC (Bab 17.E), audit integritas (Bab 16.F), dan perbaikan pasca-insiden (Bab 19.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur KPI keamanan OT dari jumlah serangan yang diblokir firewall sambil mengabaikan apakah <em>golden backup</em> bisa dipulihkan dan <em>interlock</em> tidak dimanipulasi.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Komisioning, Diagnostik, dan Troubleshooting (Buku 23)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan seluruh fondasi pagar pelindung digital di buku ini dengan praktik komisioning, diagnostik <em>online/offline</em>, dan pemecahan masalah sistem PLC/SCADA pada Buku 23.</p>
  <h4>Poin bahasan</h4>
  <p>Bagaimana perancangan E-Stop, <em>interlock</em>, PL/SIL, segmentasi zona, dan <em>logging</em> mempermudah <em>troubleshooting</em> harian di lantai pabrik (pengkabelan bintang mengungkap pintu mana yang bermasalah; <em>log</em> NTP menunjukkan urutan <em>trip</em> sebenarnya); peringatan keras agar teknisi tidak mematikan fungsi keselamatan atau keamanan demi mempercepat pencarian gangguan; ringkasan pencapaian belajar seluruh 20 bab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip <em>safe &amp; secure troubleshooting</em> menegaskan bahwa diagnostik gangguan sistem otomasi harus selalu mempertahankan <em>safe state</em> mesin dan integritas segmentasi jaringan (ISO 13849-1, 2023; NIST, 2023).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi dari desain menuju komisioning &amp; perawatan: (1) bawa bundel SRS, kalkulasi PL/SIL, <em>Validation Record</em>, ZCD, CRS, dan <em>golden backup</em> sebagai paket <em>handover</em> resmi ke tim pemeliharaan; (2) manfaatkan diagnostik kanal <em>Safety PLC</em> dan <em>log</em> <em>conduit</em> untuk mempercepat lokalisasi gangguan; (3) jika diperlukan <em>forcing</em> sementara saat uji, ikuti protokol keselamatan ketat dan pulihkan segera sebelum serah terima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat konveyor berhenti mendadak tanpa pesan jelas di layar utama, teknisi merujuk buku ini (topologi bintang + diagnostik <code>SF_GuardMonitoring</code>) lalu langsung menelusuri kode gangguan spesifik pada Pintu 3 dalam 2 menit tanpa pernah membuka jembatan kabel <em>bypass</em>. Latihan: susun daftar enam dokumen inti dari Buku 22 ini yang harus berada di tangan tim sebelum memulai komisioning pada Buku 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur rinci pemecahan masalah sinyal I/O tak terbaca, koil tidak menyala, serta <em>checklist</em> pra-start-up reguler sepenuhnya menjadi milik Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Buku 22 dan menyerahkan tongkat estafet operasional langsung kepada Buku 23 (<em>Saat Sistem Memberontak: Komisioning, Diagnostik, dan Troubleshooting</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan 'jembatan kabel uji coba' atau aturan firewall terbuka sementara pasca-troubleshooting hingga berbulan-bulan tanpa dicabut.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Sumber primer dan standar internasional terverifikasi yang dirujuk lintas Bab 1 hingga Bab 20.</p>
<ul>
  <li>IEC. (2013). <em>IEC 62443-3-3:2013 — Industrial communication networks — Network and system security — Part 3-3: System security requirements and security levels</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2016). <em>IEC 60204-1:2016+AMD1:2021 — Safety of machinery — Electrical equipment of machines — Part 1: General requirements</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2016). <em>IEC 61800-5-2:2016 — Adjustable speed electrical power drive systems — Part 5-2: Safety requirements — Functional</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2019). <em>IEC TR 63074:2019 — Safety of machinery — Security aspects related to functional safety of safety-related control systems</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2020). <em>IEC 61496-1:2020 — Safety of machinery — Electro-sensitive protective equipment — Part 1: General requirements and tests</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2020). <em>IEC 62443-3-2:2020 — Security for industrial automation and control systems — Part 3-2: Security risk assessment for system design</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2021). <em>IEC 61784-3:2021 — Industrial communication networks — Profiles — Part 3: Functional safety fieldbuses</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2021/2024/2026). <em>IEC 62061:2021+AMD1:2024+AMD2:2026 CSV — Safety of machinery — Functional safety of safety-related control systems</em>. International Electrotechnical Commission. https://webstore.iec.ch/en/publication/92835</li>
  <li>IEC. (2023). <em>IEC 60947-4-1:2023 — Low-voltage switchgear and controlgear — Part 4-1: Contactors and motor-starters</em>. International Electrotechnical Commission.</li>
  <li>IEC. (2024). <em>IEC 60947-5-1:2024 — Low-voltage switchgear and controlgear — Part 5-1: Control circuit devices and switching elements</em>. International Electrotechnical Commission.</li>
  <li>ISO. (2010). <em>ISO 12100:2010 — Safety of machinery — General principles for design — Risk assessment and risk reduction</em>. International Organization for Standardization.</li>
  <li>ISO. (2010). <em>ISO 13855:2010 — Safety of machinery — Positioning of safeguards with respect to the approach speeds of parts of the human body</em>. International Organization for Standardization.</li>
  <li>ISO. (2015). <em>ISO 13850:2015 — Safety of machinery — Emergency stop function — Principles for design</em>. International Organization for Standardization.</li>
  <li>ISO. (2015). <em>ISO 14120:2015 — Safety of machinery — Guards — General requirements for the design and construction of fixed and movable guards</em>. International Organization for Standardization.</li>
  <li>ISO. (2017). <em>ISO 14118:2017 — Safety of machinery — Prevention of unexpected start-up</em>. International Organization for Standardization.</li>
  <li>ISO. (2019). <em>ISO 13851:2019 — Safety of machinery — Two-hand control devices — Principles for design and selection</em>. International Organization for Standardization.</li>
  <li>ISO. (2023). <em>ISO 13849-1:2023 — Safety of machinery — Safety-related parts of control systems — Part 1: General principles for design</em> (Edisi ke-4). International Organization for Standardization.</li>
  <li>ISO. (2024). <em>ISO 14119:2024 — Safety of machinery — Interlocking devices associated with guards — Principles for design and selection</em> (Edisi ke-3, menggantikan ISO 14119:2013; mengintegrasikan ISO/TS 19837 sebagai Annex K dan ISO/TR 24119 sebagai Annex J). International Organization for Standardization.</li>
  <li>Stouffer, K., Pease, M., Tang, C. Y., Zimmerman, T., Pillitteri, V., Lightman, S., Hahn, A., Saravia, S., Sherule, A., &amp; Thompson, M. (2023). <em>NIST Special Publication 800-82 Rev. 3: Guide to Operational Technology (OT) Security</em>. National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-82r3</li>
</ul>
</details>
