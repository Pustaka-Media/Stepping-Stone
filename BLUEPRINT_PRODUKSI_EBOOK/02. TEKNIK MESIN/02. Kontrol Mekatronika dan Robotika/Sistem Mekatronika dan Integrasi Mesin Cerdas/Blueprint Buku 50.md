<h1>Model-Based Design: Dari Spesifikasi ke Sistem Terverifikasi</h1>

<h2>Daftar Bab Buku 50</h2>

<p><strong>Batas Cakupan:</strong> Model-based design (MBD): model plant dan model controller; desain dan analisis dengan diagram blok (pendekatan netral vendor); simulasi closed-loop; automatic/generated code (pengantar); co-simulation multidomain; requirement management dan ketertelusuran kebutuhan ke model ke uji; model-in-the-loop (MIL) dan software-in-the-loop (SIL) pengantar; batasan MBD. Perangkat lunak spesifik vendor (praktik dan lisensi) berada di luar cakupan 12 bidang. HIL dan pengujian integrasi berada di Buku 56 dan 68 (Kontrol Mekatronika dan Robotika). TIDAK membahas teori kendali mendalam (milik rumpun Teori Sistem Kendali), tidak membahas pemrograman embedded (milik rumpun Sistem Tertanam dan Mikrokontroler), dan tidak membahas dinamika multibody detail (milik rumpun Kinematika dan Dinamika Mesin di Konstruksi dan Perancangan Mekanikal).</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
  <li><strong>[S1]</strong> Nicolescu, G., &amp; Mosterman, P. J. (Eds.). (2010). <em>Model-Based Design for Embedded Systems</em>. CRC Press. ISBN: 978-1-4200-6784-2.</li>
  <li><strong>[S2]</strong> VDI/VDE 2206:2021. <em>Development of Mechatronic and Cyber-Physical Systems</em>. Verein Deutscher Ingenieure.</li>
  <li><strong>[S3]</strong> ISO/IEC/IEEE 29148:2018. <em>Systems and Software Engineering — Life Cycle Processes — Requirements Engineering</em>. ISO/IEC/IEEE.</li>
  <li><strong>[S4]</strong> Åström, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN: 978-0-691-19994-8.</li>
  <li><strong>[S5]</strong> Karnopp, D. C., Margolis, D. L., &amp; Rosenberg, R. C. (2012). <em>System Dynamics: Modeling, Simulation, and Control of Mechatronic Systems</em> (5th ed.). Wiley. ISBN: 978-0-470-88908-4.</li>
  <li><strong>[S6]</strong> Lee, E. A., &amp; Seshia, S. A. (2017). <em>Introduction to Embedded Systems: A Cyber-Physical Systems Approach</em> (2nd ed.). MIT Press. ISBN: 978-0-262-53381-2.</li>
  <li><strong>[S7]</strong> ISO 26262:2018. <em>Road Vehicles — Functional Safety</em> (rujukan terbatas ketertelusuran kebutuhan dan MIL/SIL pada level konsep).</li>
  <li><strong>[S8]</strong> Bolton, W. (2015). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (6th ed.). Pearson. ISBN: 978-1-292-07668-3.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Model-Based Design dan Batas Cakupan Buku</h2></summary>

<p><strong>Catatan:</strong> Bab ini menempatkan Model-Based Design (MBD) sebagai paradigma pengembangan mesin cerdas berbasis model yang dapat disimulasikan dan diuji sebelum perangkat keras dibangun.</p>
  <details>
  <summary><h3>A. Pergeseran dari desain berbasis prototipe fisik ke berbasis model</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan industri mekatronika mengadopsi MBD untuk menekan biaya iterasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan alur kerja tradisional berbasis prototipe fisik terhadap alur MBD terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Mahalnya revisi akhir pada perangkat keras; simulasi dini (front-loading); model sebagai sumber kebenaran tunggal (single source of truth).</p>
  <h4>Definisi &amp; notasi</h4><p>MBD adalah metodologi pengembangan yang menempatkan model matematis dan diagram blok terstruktur sebagai artefak utama dari spesifikasi hingga pengujian [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat mahalnya revisi akhir pada perangkat keras sebagai masukan kerja. 2. Susun perbandingan waktu dan biaya koreksi cacat pada fase spesifikasi, desain model, prototipe awal, dan produksi massal [S2]. 3. Periksa ketercapaian (membandingkan alur kerja tradisional berbasis prototipe fisik terhadap alur mbd terverifikasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cacat logika pengereman yang ditemukan saat simulasi model membutuhkan revisi menit, bukan fabrikasi ulang PCB berminggu-minggu. Latihan: identifikasi dua biaya iterasi fisik tertinggi pada mesin kemasan otomatis (Indikator jawaban: pastikan mencakup mahalnya revisi akhir pada perangkat keras secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menyajikan konsep tingkat sistem; tidak membahas pembelian lisensi perangkat lunak vendor.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum membedah V-Model pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MBD berarti tidak memerlukan pengujian perangkat keras fisik sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Empat pilar utama MBD: persyaratan, model, simulasi, dan verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan komponen inti yang saling mengait dalam satu alur MBD utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi setiap pilar dan hasil kerja yang dihasilkan pada masing-masing tahap.</p>
  <h4>Poin bahasan</h4><p>Requirements engineering; pemodelan plant dan controller; simulasi terotomatisasi; pembangkitan kode dan verifikasi loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur dasar: Kebutuhan &rarr; Model &rarr; Simulasi/MIL &rarr; Kode Otomatis &rarr; SIL &rarr; Integrasi Uji [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat requirements engineering sebagai masukan kerja. 2. Gunakan daftar periksa empat pilar sebelum memulai proyek mekatronika baru agar model tidak dibuat tanpa kriteria lulus. 3. Periksa ketercapaian (menjelaskan fungsi setiap pilar dan hasil kerja yang dihasilkan pada masing-masing tahap) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek penggerak pintu otomatis memiliki dokumen kebutuhan gaya jepit maks, model motor-pintu, skrip uji MIL, dan kode C hasil generate. Latihan: sebutkan keluaran wajib dari pilar simulasi (Indikator jawaban: pastikan mencakup requirements engineering secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server CI/CD enterprise.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca menuju struktur Bab 3 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggambar diagram blok sebelum menuliskan kebutuhan fungsional.</p>
  </details>
  <details>
  <summary><h3>C. Posisi model plant dan model controller dalam arsitektur tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dunia fisik yang dikendalikan dari logika komputasi pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar diagram blok tertutup sederhana yang memisahkan blok plant, sensor, aktuator, dan controller.</p>
  <h4>Poin bahasan</h4><p>Definisi plant (proses mekanik/elektrik/termal); definisi controller (perangkat lunak/logika diskrit); sinyal umpan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop tertutup terdiri dari referensi $r(t)$, galat $e(t) = r(t) - y_m(t)$, sinyal kendali $u(t)$, dan keluaran plant $y(t)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat definisi plant (proses mekanik/elektrik/termal) sebagai masukan kerja. 2. Pisahkan selalu subsistem plant kontinu dan subsistem controller diskrit dalam folder/blok berbeda agar mudah diuji dan di-generate. 3. Periksa ketercapaian (menggambar diagram blok tertutup sederhana yang memisahkan blok plant, sensor, aktuator, dan controller) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada oven presisi, plant adalah elemen pemanas dan massa udara, sedangkan controller adalah algoritma pengatur daya PWM. Latihan: identifikasi plant, sensor, dan aktuator pada sistem pengatur level tangki (Indikator jawaban: pastikan mencakup definisi plant (proses mekanik/elektrik/termal) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci masing-masing domain dikupas pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan MIL dan SIL pada Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Mencampur persamaan fisika motor di dalam blok kode yang nantinya akan di-generate ke mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>D. Kapan MBD bernilai tinggi vs berlebihan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan adopsi MBD berdasarkan kompleksitas, risiko, dan skala proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah sebuah proyek mesin layak memakai alur MBD penuh atau cukup skrip/prototipe langsung.</p>
  <h4>Poin bahasan</h4><p>Faktor penentu: kompleksitas multidomain, biaya kegagalan tinggi, kebutuhan sertifikasi, dan penggunaan ulang modul.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan: makin tinggi biaya prototipe fisik dan interaksi antar-domain, makin besar keuntungan MBD [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat faktor penentu: kompleksitas multidomain, biaya kegagalan tinggi, kebutuhan sertifikasi, dan penggunaan ulang modul sebagai masukan kerja. 2. Evaluasi empat kriteria (risiko keselamatan, jumlah aktuator/sensor, target reuse, dan waktu pengembangan) sebelum memilih alur MBD. 3. Periksa ketercapaian (menentukan apakah sebuah proyek mesin layak memakai alur mbd penuh atau cukup skrip/prototipe langsung) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: konveyor nyala-mati sederhana dengan 1 relay tidak memerlukan MBD penuh, sedangkan lengan robot 4-sumbu sangat diuntungkan oleh MBD. Latihan: nilai kelayakan MBD untuk pompa tekanan konstan dengan VFD (Indikator jawaban: pastikan mencakup faktor penentu: kompleksitas multidomain, biaya kegagalan tinggi, kebutuhan sertifikasi, dan penggunaan ulang modul secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Keputusan berbasis rekayasa, bukan aturan manajemen proyek korporat.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan analisis batasan MBD pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan alur MBD berat untuk tugas sakelar biner sederhana hingga menghabiskan waktu setup.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 50 terhadap Buku 56, 68, Teori Kendali, dan Embedded</h3></summary>
  <p><strong>Catatan:</strong> Memagari materi agar fokus pada metodologi MBD tanpa merembes ke buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan topik mana yang diselesaikan di Buku 50 dan mana yang diserahkan ke buku lain.</p>
  <h4>Poin bahasan</h4><p>HIL dan integrasi fisik (Buku 56 dan 68); teori kendali mendalam (Buku 69–72); kode embedded rendah (Buku 59–68); multibody detail.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan batas: Buku 50 berakhir pada pengantar MIL/SIL dan code generation, sementara HIL fisik dirujuk ke Buku 56/68 [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat hil dan integrasi fisik (buku 56 dan 68) sebagai masukan kerja. 2. Periksa batas cakupan ini di awal setiap desain studi kasus agar tidak menulis ulang teori PID atau driver register MCU. 3. Periksa ketercapaian (memetakan topik mana yang diselesaikan di buku 50 dan mana yang diserahkan ke buku lain) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembuatan harness dan kartu I/O rig HIL dibahas di Buku 56, sedangkan verifikasi kebutuhan lewat MIL dibahas di Buku 50. Latihan: tentukan buku rujukan untuk optimasi LQR kontinu dan penulisan interrupt SPI (Indikator jawaban: pastikan mencakup hil dan integrasi fisik (buku 56 dan 68) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjadi kontrak ruang lingkup bagi seluruh 20 bab Buku 50.</p>
  <h4>Keterkaitan</h4><p>Dirujuk ulang pada Bab 11, 12, 17, dan 20.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan teori kestabilan Nyquist penuh atau pemrograman RTOS di dalam buku pengantar MBD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Siklus V-Model VDI/VDE 2206 dalam Rekayasa Mekatronika</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan MBD dengan standar siklus pengembangan mekatronika V-Model sehingga setiap tahap desain memiliki pasangan verifikasi yang jelas.</p>
  <details>
  <summary><h3>A. Sisi kiri V-Model: dekomposisi sistem dari kebutuhan ke domain</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kebutuhan sistem besar menjadi subsistem mekanik, elektrik, dan kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur dekomposisi top-down dari persyaratan tingkat mesin ke spesifikasi komponen.</p>
  <h4>Poin bahasan</h4><p>System design; domain-specific design (mekanik, elektrik, informasi); definisi antarmuka antar-domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga lapisan sisi kiri: Sistem &rarr; Subsistem/Antarmuka &rarr; Komponen domain spesifik [S2, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat system design sebagai masukan kerja. 2. Tetapkan sinyal antarmuka (torsi, kecepatan, tegangan, bit status) sebelum tim mekanik dan elektrik bekerja paralel. 3. Periksa ketercapaian (menyusun alur dekomposisi top-down dari persyaratan tingkat mesin ke spesifikasi komponen) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin pengisi botol dipecah menjadi modul konveyor, nozzle pneumatik, dan kontroler PLC dengan batas antarmuka sinyal I/O yang jelas. Latihan: definisikan 3 sinyal antarmuka antara motor servo dan penggerak ulir (Indikator jawaban: pastikan mencakup system design secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kerangka VDI/VDE 2206:2021 tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan sisi kanan integrasi pada subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memulai desain detail masing-masing domain tanpa kontrak antarmuka tertulis.</p>
  </details>
  <details>
  <summary><h3>B. Sisi kanan V-Model: integrasi bertahap dan verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap lapisan desain diuji dari unit terkecil hingga sistem penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pasangan verifikasi untuk setiap fase sisi kiri V-Model.</p>
  <h4>Poin bahasan</h4><p>Unit verification (MIL/SIL); integration verification; system validation; loop iterasi antar-lapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan horizontal V-Model: Kebutuhan sistem berpasangan dengan validasi sistem; desain detail berpasangan dengan uji unit [S2, S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat unit verification (mil/sil) sebagai masukan kerja. 2. Gunakan daftar centang kriteria keluar (exit criteria) sebelum naik dari verifikasi unit ke integrasi subsistem. 3. Periksa ketercapaian (memetakan pasangan verifikasi untuk setiap fase sisi kiri v-model) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok algoritma pembatas torsi diverifikasi di MIL sebelum digabung dengan model penggerak dan sistem pengereman lengkap. Latihan: sebutkan pasangan uji untuk spesifikasi antarmuka sensor (Indikator jawaban: pastikan mencakup unit verification (mil/sil) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengujian HIL fisik berada di Buku 56 dan 68.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan V-Model ke matriks ketertelusuran Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menunda semua pengujian hingga prototipe mesin utuh selesai dirakit.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan verifikasi dan validasi dalam MBD</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan dua istilah kunci penjaminan mutu rekayasa sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertanyaan inti verifikasi ('apakah model dibangun benar?') dan validasi ('apakah model yang benar dibangun?').</p>
  <h4>Poin bahasan</h4><p>Verifikasi terhadap spesifikasi tertulis; validasi terhadap kebutuhan nyata pengguna dan data fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi membandingkan hasil terhadap persyaratan teknis; validasi membandingkan perilaku model terhadap sistem nyata/eksperimen [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat verifikasi terhadap spesifikasi tertulis sebagai masukan kerja. 2. Jalankan verifikasi pada setiap revisi model dan jadwalkan validasi setiap kali data uji bangku/prototipe baru tersedia. 3. Periksa ketercapaian (membedakan pertanyaan inti verifikasi ('apakah model dibangun benar?') dan validasi ('apakah model yang benar dibangun?')) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model motor yang lolos uji sintaks dan sesuai datasheet (verifikasi) tetap perlu dibandingkan terhadap kurva eksperimen dinamometer (validasi). Latihan: klasifikasikan 2 aktivitas uji ke verifikasi atau validasi (Indikator jawaban: pastikan mencakup verifikasi terhadap spesifikasi tertulis secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjadi dasar pengujian MIL/SIL (Bab 11–12) dan validasi model (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Mengarahkan penyusunan kriteria penerimaan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim model sudah tervalidasi hanya karena simulasi berjalan tanpa pesan error.</p>
  </details>
  <details>
  <summary><h3>D. Alur makro dan siklus mikro (micro-cycle) dalam VDI/VDE 2206</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat iteratif pengembangan mesin cerdas yang tidak pernah murni linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan siklus mikro (problem solving) di dalam kerangka makro V-Model.</p>
  <h4>Poin bahasan</h4><p>Siklus makro proyek; siklus mikro (analisis situasi, sasaran, sintesis, analisis/evaluasi, keputusan); iterasi terkelola.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap keputusan desain besar melewati minimal satu siklus evaluasi simulasi sebelum dibekukan [S2, Bag. 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat siklus makro proyek sebagai masukan kerja. 2. Dokumentasikan asumsi dan alasan pemilihan desain di akhir setiap siklus mikro agar riwayat keputusan tidak hilang. 3. Periksa ketercapaian (menerapkan siklus mikro (problem solving) di dalam kerangka makro v-model) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim mengganti strategi pengereman regeneratif menjadi resistor rem setelah siklus mikro simulasi menunjukkan lonjakan tegangan bus DC. Latihan: sebutkan empat langkah inti siklus mikro (Indikator jawaban: pastikan mencakup siklus makro proyek secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi Agile Scrum perangkat lunak penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman V-Model agar tidak dianggap kaku seperti waterfall murni.</p>
  <h4>Kesalahan umum</h4><p>Mengubah spesifikasi inti secara diam-diam tanpa mencatat iterasi siklus mikro.</p>
  </details>
  <details>
  <summary><h3>E. Konfigurasi manajemen versi untuk model, data, dan skrip uji</h3></summary>
  <p><strong>Catatan:</strong> Menjamin keterulangan simulasi saat beberapa insinyur bekerja bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata kelola repositori sederhana untuk berkas model, parameter, dan hasil uji.</p>
  <h4>Poin bahasan</h4><p>Version control; pemisahan file model biner vs parameter skrip teks; tagging rilis baseline.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline simulasi = pasangan unik (versi model + versi parameter + versi skrip uji) [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat version control sebagai masukan kerja. 2. Simpan seluruh konstanta numerik (massa, inersia, gain) dalam berkas teks terpisah agar mudah ditinjau perubahannya melalui diff. 3. Periksa ketercapaian (menyusun tata kelola repositori sederhana untuk berkas model, parameter, dan hasil uji) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat hasil simulasi berubah, tim melacak bahwa nilai inersia rotor pada berkas parameter naik dari 0,002 ke 0,004 kg·m². Latihan: sebutkan 3 artefak yang wajib dibekukan bersama saat rilis versi 1.0 (Indikator jawaban: pastikan mencakup version control secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Hanya prinsip manajemen konfigurasi untuk proyek MBD.</p>
  <h4>Keterkaitan</h4><p>Mendukung keterlacakan audit pada Bab 3 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh variasi model dengan nama 'final_rev2_beneran_ok' di folder lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Requirement Management dan Ketertelusuran (Traceability)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan setiap kebutuhan rekayasa ditulis secara teruji, diberi ID unik, dan ditautkan langsung ke blok model serta kasus uji.</p>
  <details>
  <summary><h3>A. Menulis kebutuhan fungsional dan kinerja yang dapat diuji</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat keinginan kabur menjadi spesifikasi kuantitatif yang tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang kebutuhan ambigu menjadi pernyataan terukur sesuai ISO/IEC/IEEE 29148.</p>
  <h4>Poin bahasan</h4><p>Sifat kebutuhan baik: tunggal, jelas, terukur, lengkap, konsisten, dan dapat diverifikasi (verifiable).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola kalimat: subjek + 'wajib' + perilaku/kinerja terukur + kondisi operasi [S3, Klausul 5.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat sifat kebutuhan baik: tunggal, jelas, terukur, lengkap, konsisten, dan dapat diverifikasi (verifiable) sebagai masukan kerja. 2. Hindari kata sifat subjektif seperti 'cepat', 'kuat', 'aman', atau 'mulus'; ganti dengan batas numerik dan satuan SI. 3. Periksa ketercapaian (menulis ulang kebutuhan ambigu menjadi pernyataan terukur sesuai iso/iec/ieee 29148) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalimat 'motor harus merespons cepat' diperbaiki menjadi 'REQ-01: Motor wajib mencapai 90% kecepatan target dalam waktu kurang dari 0,25 s pada beban nominal 2,0 N·m'. Latihan: tulis ulang 'sistem suhu harus stabil' (Indikator jawaban: pastikan mencakup sifat kebutuhan baik: tunggal, jelas, terukur, lengkap, konsisten, dan dapat diverifikasi (verifiable) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penulisan kebutuhan tingkat rekayasa mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama pembentukan ID dan tautan model pada subbab 3B–C.</p>
  <h4>Kesalahan umum</h4><p>Menyusun kebutuhan yang tidak mungkin dibuktikan lulus atau gagal melalui simulasi.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi kebutuhan: fungsional, kinerja, keselamatan, dan antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan persyaratan agar tidak ada dimensi penting yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan kebutuhan mesin cerdas ke empat kategori utama.</p>
  <h4>Poin bahasan</h4><p>Functional (apa yang dilakukan); Performance (seberapa baik); Safety/Constraint (batas aman); Interface (input/output/komunikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kebutuhan wajib memiliki ID unik seperti `REQ-F-001`, `REQ-P-002`, atau `REQ-S-001` [S3, Klausul 5.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat functional (apa yang dilakukan) sebagai masukan kerja. 2. Susun tabel daftar kebutuhan minimal berisi kolom ID, kategori, pernyataan, prioritas, dan metode verifikasi (MIL/SIL/Uji fisik). 3. Periksa ketercapaian (mengklasifikasikan kebutuhan mesin cerdas ke empat kategori utama) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas arus puncak 10 A masuk kategori `REQ-S`, sedangkan resolusi encoder 1024 PPR masuk kategori `REQ-I`. Latihan: klasifikasikan 'waktu henti darurat kurang dari 0,5 s' (Indikator jawaban: pastikan mencakup functional (apa yang dilakukan) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen kebutuhan otomotif penuh.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemetaan uji otomatis pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kebutuhan fungsional dan batasan desain solusi dalam satu kalimat panjang.</p>
  </details>
  <details>
  <summary><h3>C. Rantai ketertelusuran: Kebutuhan ke Model ke Uji (RTM)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kebutuhan yang terlupa dan tidak ada blok model tanpa alasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat Requirements Traceability Matrix (RTM) sederhana untuk satu subsistem kendali.</p>
  <h4>Poin bahasan</h4><p>Forward traceability (kebutuhan ke model/uji); backward traceability (model/uji ke kebutuhan); deteksi orphan dan gap.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan ketertelusuran: rasio kebutuhan terhubung ke kasus uji adalah $(N_{\text{tertaut}} / N_{\text{total}}) \times 100\%$ [S3, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat forward traceability (kebutuhan ke model/uji) sebagai masukan kerja. 2. Lakukan audit RTM setiap selesai merancang subsistem; tandai kebutuhan tanpa kasus uji (gap) dan blok tanpa kebutuhan (gold plating). 3. Periksa ketercapaian (membuat requirements traceability matrix (rtm) sederhana untuk satu subsistem kendali) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 18 dari 20 kebutuhan sudah memiliki blok model dan skrip uji, cakupan ketertelusuran adalah $90\%$ dengan 2 celah wajib ditutup. Latihan: hitung cakupan bila 14 dari 16 kebutuhan tertaut (kunci: $87{,}5\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan matriks spreadsheet/tabel ringan tanpa mewajibkan alat ALM mahal.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung verifikasi MIL (Bab 11) dan SIL (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Membuat model canggih dengan fitur tambahan yang tidak pernah diminta spesifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis dampak perubahan (change impact analysis)</h3></summary>
  <p><strong>Catatan:</strong> Menilai efek riak ketika satu spesifikasi berubah di tengah pengembangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak blok model, parameter, dan kasus uji yang terdampak saat satu kebutuhan direvisi.</p>
  <h4>Poin bahasan</h4><p>Aturan propagasi perubahan lewat RTM; pembaruan baseline; uji regresi selektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika `REQ-X` berubah, seluruh tautan langsung ke blok model dan uji pada baris RTM `REQ-X` berstatus 'perlu verifikasi ulang' [S3, Klausul 5.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat aturan propagasi perubahan lewat rtm sebagai masukan kerja. 2. Jangan langsung mengedit diagram blok saat menerima revisi lisan; perbarui ID kebutuhan dan RTM terlebih dahulu. 3. Periksa ketercapaian (melacak blok model, parameter, dan kasus uji yang terdampak saat satu kebutuhan direvisi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan batas kecepatan maksimum dari 1,0 ke 1,5 m/s memicu peninjauan ulang kebutuhan daya motor, saturasi PWM, dan uji waktu henti. Latihan: sebutkan 3 tautan RTM yang berubah saat massa beban naik 20% (Indikator jawaban: pastikan mencakup aturan propagasi perubahan lewat rtm secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas birokrasi Change Control Board perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke kontrol versi model pada Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter di model tanpa memperbarui kasus uji terkait.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria penerimaan dan batas toleransi numerik uji</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang kuantitatif tegas untuk menentukan lulus atau gagalnya hasil simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas toleransi error maksimum, overshoot, dan settling time untuk setiap kasus uji.</p>
  <h4>Poin bahasan</h4><p>Metrik lulus/gagal berbasis sinyal; toleransi komputasi; pembedaan warning vs failure.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria uji dinyatakan sebagai pertidaksamaan boolean atas sinyal waktu, misalnya $\max |e(t)| \le 0{,}05$ setelah $t_s$ [S1, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat metrik lulus/gagal berbasis sinyal sebagai masukan kerja. 2. Gunakan skrip pemeriksa otomatis (assertion) agar keputusan lulus/gagal tidak bergantung pada pengamatan mata terhadap grafik. 3. Periksa ketercapaian (menentukan batas toleransi error maksimum, overshoot, dan settling time untuk setiap kasus uji) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: spesifikasi akurasi posisi 1 mm diubah menjadi pernyataan uji $|x_{\mathrm{ref}} - x_{\mathrm{act}}| \le 0{,}001$ meter pada keadaan tunak. Latihan: tulis kriteria boolean untuk overshoot maksimum 10% (Indikator jawaban: pastikan mencakup metrik lulus/gagal berbasis sinyal secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjaga keobjektifan verifikasi otomatis pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mencegah perdebatan subjektif antara desainer dan penguji.</p>
  <h4>Kesalahan umum</h4><p>Menilai grafik simulasi secara visual saja dengan pernyataan 'tampaknya sudah cukup bagus'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemodelan Plant Fisik: Mekanik, Elektrik, Termal, dan Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum penyusunan model matematis plant multidomain dari hukum fisika dasar agar cukup akurat untuk desain dan pengujian kendali.</p>
  <details>
  <summary><h3>A. Model mekanik translasi dan rotasi (sistem pegas-massa-peredam)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial gerak linear/rotasi sebagai blok plant dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami ($\omega_n$) dan rasio redaman ($\zeta$) dari parameter massa, pegas, dan peredam.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton II / Euler; konstanta pegas ($k$); koefisien redaman viskos ($c$); frekuensi alami dan rasio redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: $m\ddot{x} + c\dot{x} + kx = F(t)$, dengan $\omega_n = \sqrt{k/m}$ dan $\zeta = c / (2\sqrt{km})$ [S5, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat hukum newton ii / euler sebagai masukan kerja. 2. Identifikasi seluruh penyimpanan energi (massa/pegas) dan disipasi (peredam), lalu tulis dalam bentuk turunan orde tertinggi di sisi kiri. 3. Periksa ketercapaian (menghitung frekuensi alami ($\omega_n$) dan rasio redaman ($\zeta$) dari parameter massa, pegas, dan peredam) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $m = 2\text{ kg}$, $c = 4\text{ N}\cdot\text{s/m}$, dan $k = 50\text{ N/m}$, diperoleh $\omega_n = 5\text{ rad/s}$ dan $\zeta = 0{,}2$. Latihan: hitung $\omega_n$ jika massa digandakan menjadi $8\text{ kg}$ (kunci: $2{,}5\text{ rad/s}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model lumped-parameter 1-DOF; dinamika multibody penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi plant uji standar pada Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjaga konsistensi satuan (memakai gram dan mm bercampur dengan Newton).</p>
  </details>
  <details>
  <summary><h3>B. Model motor DC dan penggerak elektromekanis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan persamaan listrik jangkar dan mekanika poros menjadi satu model terkopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu elektromekanis dasar motor DC dari parameter $J, R, K_t$.</p>
  <h4>Poin bahasan</h4><p>Gaya gerak listrik balik (back-EMF $K_e\omega$); torsi ($T = K_t i$); resistansi ($R$); induktansi ($L$); inersia rotor ($J$).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu mekanis disederhanakan (bila $L$ kecil dan gesekan diabaikan): $\tau_m = \frac{J \cdot R}{K_t^2}$ [S4, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat gaya gerak listrik balik (back-emf $k_e\omega$) sebagai masukan kerja. 2. Mulai dari dua persamaan terkopel (tegangan listrik dan torsi mekanik), lalu susun dua integrator berantai di diagram blok. 3. Periksa ketercapaian (menghitung konstanta waktu elektromekanis dasar motor dc dari parameter $j, r, k_t$) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $J = 10^{-4}\text{ kg}\cdot\text{m}^2$, $R = 2\ \Omega$, dan $K_t = 0{,}1\text{ N}\cdot\text{m/A}$, diperoleh $\tau_m = 0{,}02\text{ s}$. Latihan: hitung $\tau_m$ jika inersia beban ditambahkan menjadi $J = 3 \times 10^{-4}\text{ kg}\cdot\text{m}^2$ (kunci: $0{,}06\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model vektor PMSM/BLDC detail (milik Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang pada studi kasus co-simulation Bab 14 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan back-EMF sehingga arus dan kecepatan motor tumbuh tanpa batas fisik.</p>
  </details>
  <details>
  <summary><h3>C. Model sistem termal orde satu (kapasitansi dan resistansi termal)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan dinamika pemanasan dan pendinginan pada oven, cetakan, atau heatsink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu termal dan kenaikan suhu tunak dari daya pemanas.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi termal ($C_{th} = m c_p$); resistansi termal ($R_{th}$); kesetimbangan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: $C_{th}\frac{dT}{dt} = Q_{\text{in}} - \frac{T - T_{\text{amb}}}{R_{th}}$, dengan $\tau_{th} = R_{th} C_{th}$ [S5, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kapasitansi termal ($c_{th} = m c_p$) sebagai masukan kerja. 2. Gunakan analogi listrik (suhu sebagai tegangan, aliran panas sebagai arus) untuk menyusun diagram blok orde satu. 3. Periksa ketercapaian (menghitung konstanta waktu termal dan kenaikan suhu tunak dari daya pemanas) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $C_{th} = 500\text{ J/K}$ dan $R_{th} = 0{,}4\text{ K/W}$, maka $\tau_{th} = 200\text{ s}$; daya $100\text{ W}$ menaikkan suhu tunak sebesar $40\text{ K}$. Latihan: hitung kenaikan suhu tunak jika daya naik ke $150\text{ W}$ (kunci: $60\text{ K}$).</p>
  <h4>Batas Cakupan</h4><p>Model lumped-parameter seragam; gradien suhu 3D memerlukan FEA/CFD terpisah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keberagaman konstanta waktu plant untuk pemilihan solver Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai model mekanik tanpa membedakan bahwa konstanta waktu termal jauh lebih lambat dari elektrik.</p>
  </details>
  <details>
  <summary><h3>D. Model non-linearitas penting: saturasi, deadzone, dan gesekan kering</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan efek dunia nyata yang sering membuat kontroler gagal di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan memasang blok non-linearitas paling kritis pada model plant.</p>
  <h4>Poin bahasan</h4><p>Saturasi aktuator (batas tegangan/torsi); deadzone katup; backlash roda gigi; gesekan Coulomb.</p>
  <h4>Definisi &amp; notasi</h4><p>Saturasi: $u_{\text{sat}} = \min(\max(u, u_{\min}), u_{\max})$ [S4, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat saturasi aktuator (batas tegangan/torsi) sebagai masukan kerja. 2. Tambahkan satu per satu non-linearitas paling dominan mulai dari batas saturasi aktuator agar simulasi tidak menuntut gaya mustahil. 3. Periksa ketercapaian (memilih dan memasang blok non-linearitas paling kritis pada model plant) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: output PID meminta tegangan 48 V padahal catu daya hanya 24 V; tanpa blok saturasi, model memprediksi waktu respon jauh lebih cepat dari kenyataan. Latihan: sebutkan dampak windup integrator akibat saturasi (Indikator jawaban: pastikan mencakup saturasi aktuator (batas tegangan/torsi) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemodelan praktis tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar ketelitian model pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Merancang kontroler hanya di atas model linear murni lalu terkejut saat aktuator menyentuh batas.</p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan model (abstraksi) sesuai tujuan simulasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat kerincian model agar simulasi cepat namun tetap mewakili fenomena penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip parsimoni untuk memilih apa yang dimodelkan dan apa yang diabaikan.</p>
  <h4>Poin bahasan</h4><p>Bandwidth kepentingan; pemisahan skala waktu cepat/lambat; trade-off akurasi vs kecepatan komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: abaikan dinamika yang berfrekuensi lebih dari 10 kali bandwidth kendali apabila tidak memicu resonansi [S4, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat bandwidth kepentingan sebagai masukan kerja. 2. Catat seluruh asumsi penyederhanaan secara eksplisit di samping blok subsistem plant sebagai panduan peninjau. 3. Periksa ketercapaian (menerapkan prinsip parsimoni untuk memilih apa yang dimodelkan dan apa yang diabaikan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinamika induktansi motor ($\tau_e = 0{,}5\text{ ms}$) sering diabaikan dalam simulasi loop posisi mesin berbandwidth 5 Hz agar solver bekerja jauh lebih cepat. Latihan: sebutkan satu risiko jika mengabaikan fleksibilitas poros panjang (Indikator jawaban: pastikan mencakup bandwidth kepentingan secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma model order reduction berbasis SVD.</p>
  <h4>Keterkaitan</h4><p>Menjembatani hukum fisika Bab 4 dengan kestabilan solver Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh detail mikro (seperti riak PWM 20 kHz) ke simulasi profil produksi 10 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Diagram Blok, Formulasi State-Space, dan Solver Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara merepresentasikan persamaan fisik menjadi diagram blok yang sehat dan memilih solver numerik yang stabil.</p>
  <details>
  <summary><h3>A. Aturan translasi persamaan diferensial ke diagram blok</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan matematis menjadi jaringan blok gain, penjumlah, dan integrator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram blok tertutup dari persamaan gerak orde dua tanpa salah tanda umpan balik.</p>
  <h4>Poin bahasan</h4><p>Blok integrator ($1/s$); gain; summer; pembagian sinyal maju dan umpan balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi turunan tertinggi: $\ddot{x} = (F - c\dot{x} - kx)/m$, lalu integrasikan dua kali untuk memperoleh $\dot{x}$ dan $x$ [S4, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat blok integrator ($1/s$) sebagai masukan kerja. 2. Beri nama jelas pada setiap jalur sinyal beserta satuannya (misal `tau_Nm`, `omega_rad_s`) agar diagram terbaca mandiri. 3. Periksa ketercapaian (menyusun diagram blok tertutup dari persamaan gerak orde dua tanpa salah tanda umpan balik) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: umpan balik posisi ke summer input negatif membentuk gaya pegas pemulih $-kx$. Latihan: identifikasi akibat fatal jika tanda umpan balik peredam tertulis positif (kunci: sistem menjadi tidak stabil).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan netral vendor (berlaku pada Simulink, Scilab/Xcos, atau OpenModelica).</p>
  <h4>Keterkaitan</h4><p>Menjadi keterampilan inti sebelum membangun subsistem Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membuat garis sinyal bersilangan tanpa penamaan atau pengelompokan subsistem.</p>
  </details>
  <details>
  <summary><h3>B. Loop aljabar (algebraic loop) dan cara menghindarinya</h3></summary>
  <p><strong>Catatan:</strong> Mengenali umpan balik instan tanpa elemen memori yang memperlambat atau menggagalkan simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memutus loop aljabar pada diagram blok.</p>
  <h4>Poin bahasan</h4><p>Definisi direct feedthrough; kesalahan komputasi iteratif tiap langkah; penyisipan unit delay atau filter kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Loop aljabar muncul ketika keluaran blok bergantung langsung pada masukannya pada waktu $t$ yang sama: $y(t) = f(u(t), y(t))$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat definisi direct feedthrough sebagai masukan kerja. 2. Periksa susunan model; jika bukan fenomena fisik sejati, putus loop dengan elemen memori/delay satu langkah diskrit atau susun ulang persamaan secara eksplisit. 3. Periksa ketercapaian (mendeteksi dan memutus loop aljabar pada diagram blok) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kontroler proporsional langsung dihubungkan ke plant statik tanpa integrator menciptakan loop aljabar. Latihan: sebutkan dampak jika menyisipkan unit delay terlalu besar untuk memutus loop (Indikator jawaban: pastikan mencakup definisi direct feedthrough secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemecah Newton-Raphson internal solver.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kestabilan simulasi pada subbab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan warning algebraic loop menumpuk hingga simulasi melambat drastis.</p>
  </details>
  <details>
  <summary><h3>C. Solver fixed-step vs variable-step dan syarat kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode integrasi numerik yang tepat untuk simulasi desktop maupun kode real-time.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langkah waktu maksimum stabilitas solver Euler eksplisit untuk sistem orde satu.</p>
  <h4>Poin bahasan</h4><p>Fixed-step (wajib untuk kode real-time/HIL); variable-step (efisien untuk analisis desktop); Euler, RK4 (Runge-Kutta 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\dot{x} = -a x$ dengan Euler maju, syarat kestabilan numerik adalah $\Delta t \le 2/a$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat fixed-step (wajib untuk kode real-time/hil) sebagai masukan kerja. 2. Gunakan variable-step saat eksplorasi model awal, lalu beralih ke fixed-step saat mempersiapkan SIL dan pembangkitan kode. 3. Periksa ketercapaian (menghitung langkah waktu maksimum stabilitas solver euler eksplisit untuk sistem orde satu) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sistem dengan $a = 50\text{ s}^{-1}$, batas kestabilan Euler adalah $\Delta t \le 0{,}04\text{ s}$; praktik aman memilih $\Delta t \le 0{,}004\text{ s}$. Latihan: hitung batas kestabilan jika $a = 200\text{ s}^{-1}$ (kunci: $0{,}01\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan operasional solver, bukan pembuktian orde konvergensi numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simulasi desktop ke eksekusi diskrit controller pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah waktu terlalu besar sehingga simulasi meledak meski sistem fisiknya stabil.</p>
  </details>
  <details>
  <summary><h3>D. Sistem kaku (stiff systems) dan pemilihan solver implisit</h3></summary>
  <p><strong>Catatan:</strong> Menangani model multidomain yang menggabungkan dinamika sangat cepat dan sangat lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala kekakuan numerik (stiffness) dan memilih solver implisit yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Rasio kekakuan ($\lambda_{\max} / \lambda_{\min}$); dinamika elektrik ms vs termal menit; solver eksplisit vs implisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem kaku terjadi ketika rasio konstanta waktu terbesar terhadap terkecil jauh melebihi 100 hingga 1000 [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat rasio kekakuan ($\lambda_{\max} / \lambda_{\min}$) sebagai masukan kerja. 2. Bila solver eksplisit terpaksa memakai langkah mikro detik yang sangat lama, pindah ke solver implisit khusus stiff atau sederhanakan dinamika cepat. 3. Periksa ketercapaian (mengenali gejala kekakuan numerik (stiffness) dan memilih solver implisit yang sesuai) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulasi motor dengan induktansi cepat ($\tau_e = 0{,}2\text{ ms}$) digabung pemanasan bodi ($\tau_{th} = 200\text{ s}$) memiliki rasio kekakuan sejuta. Latihan: sebutkan dua cara mengatasi simulasi yang berjalan sangat lambat (Indikator jawaban: pastikan mencakup rasio kekakuan ($\lambda_{\max} / \lambda_{\min}$) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan matriks Jacobian implisit.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung untuk co-simulation multidomain Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksa solver Euler fixed-step menyelesaikan sistem kaku hingga memakan waktu berjam-jam.</p>
  </details>
  <details>
  <summary><h3>E. Konvergensi langkah waktu (step-size independence test)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa hasil simulasi mencerminkan fisika sistem, bukan artefak numerik solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan uji pemotongan langkah waktu separuh untuk memastikan grafik konvergen.</p>
  <h4>Poin bahasan</h4><p>Uji sensitivitas langkah waktu ($\Delta t$ vs $\Delta t/2$); toleransi relatif dan absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil dianggap konvergen bila perbedaan puncak/RMSE antara $\Delta t$ dan $\Delta t/2$ berada di bawah toleransi rekayasa (misal 1%) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat uji sensitivitas langkah waktu ($\delta t$ vs $\delta t/2$) sebagai masukan kerja. 2. Selalu jalankan satu uji banding dengan langkah waktu lebih kecil sebelum memercayai hasil simulasi akhir. 3. Periksa ketercapaian (menjalankan uji pemotongan langkah waktu separuh untuk memastikan grafik konvergen) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika overshoot berubah dari 18% ke 12% saat $\Delta t$ diperkecil dari 10 ms ke 2 ms, berarti langkah 10 ms belum akurat. Latihan: susun prosedur singkat verifikasi independensi solver dalam 3 langkah (Indikator jawaban: pastikan mencakup uji sensitivitas langkah waktu ($\delta t$ vs $\delta t/2$) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup pemeriksaan numerik dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian wajib protokol verifikasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerima grafik berosilasi halus akibat galat numerik sebagai perilaku asli plant.</p>
  </details>
  <details>
  <summary><h3>F. Checklist kerapian arsitektur diagram blok</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan standar keterbacaan model agar mudah diaudit tim lintas disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau model menggunakan enam kriteria kerapian visual dan fungsional.</p>
  <h4>Poin bahasan</h4><p>Arah aliran kiri ke kanan; batas maks blok per layar (hierarki subsistem); anotasi satuan; kode warna sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbacaan: satu lapisan diagram sebaiknya memuat tidak lebih dari 15–20 blok utama sebelum dipecah ke subsistem [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat arah aliran kiri ke kanan sebagai masukan kerja. 2. Tambahkan kotak catatan parameter dan rujukan ID kebutuhan di pojok atas setiap lapisan model. 3. Periksa ketercapaian (meninjau model menggunakan enam kriteria kerapian visual dan fungsional) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memecah model mesin kemasan menjadi 4 subsistem (Input/Sensor, Logika/Controller, Aktuator, Plant) memudahkan peninjauan tim. Latihan: sebutkan dua kerugian menyimpan 100 blok datar pada satu kanvas (Indikator jawaban: pastikan mencakup arah aliran kiri ke kanan secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Panduan praktik rekayasa kolaboratif.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan model rapi sebelum merancang arsitektur controller Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan garis sinyal mundur dari kanan ke kiri tanpa arah aliran konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arsitektur Model Controller: Kontinu, Diskrit, dan State Machine</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan sisi perangkat lunak/logika pengendali dengan memisahkan hukum kendali regulasi dari logika mode operasi.</p>
  <details>
  <summary><h3>A. Pemisahan supervisi mode operasi dan kendali kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membagi controller menjadi lapisan penentu mode (atas) dan lapisan regulasi sinyal (bawah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar arsitektur controller dua lapis untuk mesin cerdas sederhana.</p>
  <h4>Poin bahasan</h4><p>Supervisory logic (IDLE, RUN, FAULT, STOP); regulatory control (PID/feedforward); pencegahan konflik perintah.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan atas memilih set-point dan mengaktifkan/mematikan loop bawah secara sinkron [S6, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat supervisory logic (idle, run, fault, stop) sebagai masukan kerja. 2. Hindari mencampur pernyataan `if-else` keadaan mesin di dalam blok persamaan pengatur sinyal. 3. Periksa ketercapaian (menggambar arsitektur controller dua lapis untuk mesin cerdas sederhana) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin press, state machine mengatur urutan 'Tutup &rarr; Tekan &rarr; Tahan &rarr; Buka', sementara loop bawah menjaga gaya tekan tepat. Latihan: identifikasi dua mode operasi kritis pada pintu geser otomatis (Indikator jawaban: pastikan mencakup supervisory logic (idle, run, fault, stop) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur logika, bukan penurunan hukum kendali lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan FSM pada subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh logika urutan mesin ke dalam puluhan blok pembanding yang sulit dibaca.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan logika keputusan dengan Finite State Machine (FSM)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan transisi mode operasi mesin secara tegas, lengkap, dan bebas deadlock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang diagram state dengan kondisi transisi (guard) dan aksi masuk/keluar.</p>
  <h4>Poin bahasan</h4><p>State, transition, guard condition, entry/during/exit action; status awal default; penanganan fault.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap state aktif tunggal (eksklusif); transisi terjadi saat kondisi guard bernilai benar [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat state, transition, guard condition, entry/during/exit action sebagai masukan kerja. 2. Uji dua kelengkapan: tidak ada state buntu yang tak bisa keluar kecuali disengaja, dan kondisi guard antar-transisi keluar tidak boleh tumpang tindih. 3. Periksa ketercapaian (merancang diagram state dengan kondisi transisi (guard) dan aksi masuk/keluar) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: transisi dari `RUN` ke `FAULT` dipicu oleh `temp_C >= 120 OR e_stop == 1`. Latihan: sebutkan syarat transisi balik dari `FAULT` ke `IDLE` yang aman (Indikator jawaban: pastikan mencakup state, transition, guard condition, entry/during/exit action secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur paralel Statecharts tingkat lanjut penuh.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke verifikasi logika pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menentukan aksi masuk sehingga nilai integrator atau perintah kecepatan lama terbawa ke mode baru.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk dasar pengendali regulasi (PID diskrit) dalam MBD</h3></summary>
  <p><strong>Catatan:</strong> Memasang blok pengendali standar tanpa membahas teori penalaan PID mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan parameter proporsional, integral, derivatif, dan anti-windup pada diagram blok.</p>
  <h4>Poin bahasan</h4><p>Proportional, Integral, Derivative; anti-windup back-calculation/clamping; batas keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk diskrit paralel sederhana memakai akumulasi galat dan selisih terfilter [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat proportional, integral, derivative sebagai masukan kerja. 2. Selalu aktifkan fitur anti-windup dan pembatas turunan (filter derivatif) agar siap ketika ditransfer ke SIL/kode. 3. Periksa ketercapaian (memetakan parameter proporsional, integral, derivatif, dan anti-windup pada diagram blok) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat aktuator katup menyentuh batas buka 100%, clamping menghentikan akumulasi integral sehingga respon tidak melonjak saat galat berbalik; bila filter derivatif diset $N = 10$ pada $T_d = 0{,}05\text{ s}$, konstanta waktu filter adalah $\tau_f = T_d/N = 0{,}005\text{ s}$. Latihan: sebutkan tujuan filter pada suku derivatif dan hitung $\tau_f$ jika $T_d = 0{,}04\text{ s}, N = 8$ (Kunci: meredam penguatan derau sensor frekuensi tinggi; $\tau_f = 0{,}005\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Teori tuning PID, root locus, dan desain kompensator penuh berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan blok controller untuk pengujian closed-loop Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai derivatif murni tanpa filter yang langsung menguatkan derau sensor.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan laju multi-rate (fast loop vs slow loop)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan tugas kendali cepat dan pemantauan lambat pada periode sampling berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio laju sampling integer antara loop dalam (arus/torsi) dan loop luar (suhu/posisi).</p>
  <h4>Poin bahasan</h4><p>Task period ($T_{s,\text{fast}}$, $T_{s,\text{slow}}$); rate transition block; integritas data antar-laju.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio laju umumnya kelipatan bilangan bulat, misalnya $T_{s,\text{slow}} = 10 \times T_{s,\text{fast}}$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat task period ($t_{s,\text{fast}}$, $t_{s,\text{slow}}$) sebagai masukan kerja. 2. Pasang blok transisi laju eksplisit (rate transition) di batas subsistem cepat dan lambat untuk mencegah korupsi data. 3. Periksa ketercapaian (memilih rasio laju sampling integer antara loop dalam (arus/torsi) dan loop luar (suhu/posisi)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loop arus dijalankan setiap $1\text{ ms}$ (eksekusi $0{,}08\text{ ms}$, beban $8\%$) dan loop kecepatan setiap $10\text{ ms}$ (eksekusi $0{,}25\text{ ms}$, beban $2{,}5\%$), sehingga total beban CPU multi-rate hanya $10{,}5\%$ dibanding $33{,}0\%$ bila keduanya dipaksa pada $1\text{ ms}$ ($T_{s,\text{slow}} = 10 \times T_{s,\text{fast}}$). Latihan: mengapa memakai dua laju bukan kelipatan bulat (misal $3\text{ ms}$ dan $7\text{ ms}$) menyulitkan pembangkitan kode? (Kunci: diperlukan jadwal dasar pada kelipatan persekutuan terkecil $\text{KPK}(3,7) = 21\text{ ms}$, sehingga sinkronisasi buffer dan ukuran tabel jadwal menjadi lebih rumit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma penjadwalan RTOS RMS/EDF secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan subbab 7B tentang diskritisasi.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan seluruh pembacaan antarmuka HMI lambat pada frekuensi kontroler cepat hingga memboroskan CPU.</p>
  </details>
  <details>
  <summary><h3>E. Antarmuka standar input/output model controller</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan batas bus data yang bersih agar model controller siap diubah menjadi fungsi C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membungkus masukan dan keluaran controller dalam struktur bus yang terdokumentasi.</p>
  <h4>Poin bahasan</h4><p>Daftar input sensor, perintah operator, output aktuator, dan sinyal diagnostik; tipe data eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda tangan fungsi masa depan: `Controller_Step(const InBus* in, OutBus* out)` [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat daftar input sensor, perintah operator, output aktuator, dan sinyal diagnostik sebagai masukan kerja. 2. Hindari variabel global tersembunyi (data store bebas) yang merusak modularitas dan menyulitkan uji unit SIL. 3. Periksa ketercapaian (membungkus masukan dan keluaran controller dalam struktur bus yang terdokumentasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semua sinyal sensor masuk lewat satu bus `SensorIn` dan seluruh perintah motor keluar lewat bus `ActuatorOut`. Latihan: sebutkan dua keuntungan bus data dibanding puluhan port kabel terpisah (Indikator jawaban: pastikan mencakup daftar input sensor, perintah operator, output aktuator, dan sinyal diagnostik secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjadi jembatan rapi menuju code generation Bab 13.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada uji MIL (Bab 11) dan SIL (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sinyal fisik langsung (seperti tegangan internal motor) yang sebenarnya tidak punya sensor di mesin nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Diskritisasi, Periode Sampling, dan Efek Kuantisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan desain kendali di domain kontinu tidak rusak ketika diimplementasikan pada prosesor digital berwaktu diskrit.</p>
  <details>
  <summary><h3>A. Pemilihan frekuensi dan periode sampling ($f_s, T_s$)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan laju eksekusi pengendali agar mampu menangkap dinamika penting sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang periode sampling praktis berdasarkan bandwidth loop tertutup.</p>
  <h4>Poin bahasan</h4><p>Teorema Nyquist (batas bawah teoritis); aturan praktis kendali 10× hingga 20× bandwidth.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas teoritis $f_s \ge 2 f_{\max}$; aturan praktis kendali $f_s = (10 \text{ hingga } 20) \cdot f_{\text{bw}}$ [S4, Bab 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat teorema nyquist (batas bawah teoritis) sebagai masukan kerja. 2. Periksa kemampuan komputasi mikrokontroler target agar $T_s$ masih menyisakan cadangan beban CPU minimal 30%. 3. Periksa ketercapaian (menghitung rentang periode sampling praktis berdasarkan bandwidth loop tertutup) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bandwidth kendali posisi adalah $5\text{ Hz}$, maka $f_s$ praktis berada pada $50\text{–}100\text{ Hz}$ ($T_s = 10\text{–}20\text{ ms}$). Latihan: hitung $T_s$ praktis untuk sistem berbandwidth $20\text{ Hz}$ (kunci: $2{,}5\text{–}5\text{ ms}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan praktis, bukan pembuktian teorema sampling Shannon.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter inti blok Zero-Order Hold pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih frekuensi sampling tepat di batas Nyquist $2 f_{\text{bw}}$ yang membuat respon sangat buruk.</p>
  </details>
  <details>
  <summary><h3>B. Tiga metode diskritisasi dasar: Euler, ZOH, dan Tustin</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi filter atau blok kontinu ke persamaan beda diskrit secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku kestabilan dan kesesuaian frekuensi ketiga metode diskritisasi.</p>
  <h4>Poin bahasan</h4><p>Forward/Backward Euler; Zero-Order Hold (ZOH); Bilinear transform (Tustin).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi Tustin: $s \approx \frac{2}{T_s} \frac{z - 1}{z + 1}$ (menjaga pemetaan kestabilan bidang kiri ke dalam lingkaran satuan) [S4, Bab 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat forward/backward euler sebagai masukan kerja. 2. Gunakan Tustin untuk filter dan kompensator frekuensi; gunakan ZOH untuk pemodelan plant dengan penahan sinyal. 3. Periksa ketercapaian (membandingkan perilaku kestabilan dan kesesuaian frekuensi ketiga metode diskritisasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter lolos rendah orde satu $G(s) = \frac{1}{\tau s + 1}$ untuk meredam derau frekuensi tinggi dengan $\tau = 0{,}05\text{ s}$ dan $T_s = 0{,}01\text{ s}$ menghasilkan transformasi Tustin $G(z) = \frac{z + 1}{11z - 9} = \frac{0{,}0909(1 + z^{-1})}{1 - 0{,}8182 z^{-1}}$ (cek penguatan DC pada $z = 1$: $G(1) = 1{,}0$). Latihan: sebutkan satu keunggulan Tustin dibanding Euler maju untuk filter lolos rendah mendekati batas Nyquist (Kunci: Tustin selalu memetakan kutub stabil bidang kiri kontinu ke dalam lingkaran satuan diskrit sehingga menjamin kestabilan numerik).</p>
  <h4>Batas Cakupan</h4><p>Derivasi transformasi-Z mendalam berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan model diskrit untuk pembangkitan kode Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Euler maju pada konstanta waktu yang mendekati periode sampling $T_s$.</p>
  </details>
  <details>
  <summary><h3>C. Efek kuantisasi ADC, resolusi PWM, dan aritmetika fixed-point</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembulatan bit sinyal agar efek loncatan kecil terlihat di simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran langkah kuantisasi (LSB) dari resolusi bit ADC dan rentang tegangan.</p>
  <h4>Poin bahasan</h4><p>Resolusi bit ($N$); Least Significant Bit (LSB); batas derau kuantisasi; overflow aritmetika integer.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta q = \frac{V_{\text{ref}}}{2^N}$; galat pembulatan maksimum adalah $\pm \Delta q / 2$ [S6, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat resolusi bit ($n$) sebagai masukan kerja. 2. Tambahkan blok quantizer pada jalur sensor jika memakai sensor beresolusi rendah (8–10 bit) atau kontrol presisi tinggi. 3. Periksa ketercapaian (menghitung ukuran langkah kuantisasi (lsb) dari resolusi bit adc dan rentang tegangan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ADC 12-bit dengan rentang 5 V memiliki $\Delta q = 5/4096 \approx 1{,}22\text{ mV}$. Latihan: hitung resolusi ADC 10-bit pada rentang 5 V (kunci: $4{,}88\text{ mV}$).</p>
  <h4>Batas Cakupan</h4><p>Optimasi mendalam kode fixed-point berada di rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi model realistis antarmuka sensor pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menguji algoritma dengan angka floating-point 64-bit lalu mengasumsikan hasil identik pada integer 16-bit.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan aliasing dengan filter anti-aliasing</h3></summary>
  <p><strong>Catatan:</strong> Mencegah frekuensi derau tinggi terlipat menjadi sinyal palsu berfrekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan frekuensi potong dasar filter lolos rendah sebelum ADC.</p>
  <h4>Poin bahasan</h4><p>Fenomena aliasing; frekuensi Nyquist ($f_s / 2$); trade-off redaman derau vs keterlambatan fasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: pasang filter analog anti-aliasing dengan frekuensi potong $f_c$ sekitar $f_s / 5$ hingga $f_s / 3$; frekuensi lipat alias dihitung dengan $f_{\text{alias}} = |f_{\text{in}} - k f_s|$ dengan bilangan bulat $k$ terdekat [S4, Bab 8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat fenomena aliasing sebagai masukan kerja. 2. Uji dampak keterlambatan fasa filter terhadap kestabilan loop tertutup di model simulasi. 3. Periksa ketercapaian (menentukan frekuensi potong dasar filter lolos rendah sebelum adc) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem dengan $f_s = 100\text{ Hz}$ ($f_N = 50\text{ Hz}$), filter anti-aliasing analog diset sekitar $20\text{ Hz}$ untuk meredam derau $50/60\text{ Hz}$; jika sinyal $80\text{ Hz}$ lolos tanpa filter, ia terlipat menjadi $|80 - 100| = 20\text{ Hz}$. Latihan: hitung frekuensi palsu bila sinyal $90\text{ Hz}$ masuk ke ADC $100\text{ Hz}$ tanpa filter (Kunci: $|90 - 100| = 10\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Desain komponen aktif R-C op-amp detail berada di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemilihan sensor pada Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Mengira filter digital perangkat lunak setelah ADC mampu menghilangkan aliasing yang sudah terjadi.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan tipe data numerik (single, double, int) dalam model</h3></summary>
  <p><strong>Catatan:</strong> Mencegah overflow, underflow, dan ketidaksesuaian tipe data sebelum generate kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aturan tipe data eksplisit pada setiap blok komputasi controller.</p>
  <h4>Poin bahasan</h4><p>Floating-point (`float32`/`float64`) vs fixed-point (`int16`/`int32`); risiko pembagian dengan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan batas: setiap pembagi wajib dilindungi syarat $|d| \ge \varepsilon$ agar tidak menghasilkan `NaN`/`Inf` [S6, Bab 11].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat floating-point (`float32`/`float64`) vs fixed-point (`int16`/`int32`) sebagai masukan kerja. 2. Gunakan `float32` (single) untuk kesesuaian langsung dengan FPU mikrokontroler modern sekaligus menghemat RAM dibanding `double`. 3. Periksa ketercapaian (menentukan aturan tipe data eksplisit pada setiap blok komputasi controller) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memproteksi perhitungan efisiensi dengan `max(P_in, 1e-3)` mencegah crash saat daya input nol. Latihan: sebutkan dua bahaya pembagian oleh nol pada kode tertanam (Indikator jawaban: pastikan mencakup floating-point (`float32`/`float64`) vs fixed-point (`int16`/`int32`) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan transisi aman menuju Bab 13.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pemeriksaan statis kode pada SIL Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh blok default `double` pada MCU 32-bit yang hanya memiliki FPU single-precision.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Antarmuka Sinyal: Sensor, Aktuator, ZOH, dan Latensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan jembatan fisik antara controller diskrit dan plant kontinu agar dinamika penundaan waktu nyata tidak terabaikan.</p>
  <details>
  <summary><h3>A. Model Zero-Order Hold (ZOH) pada keluaran controller</h3></summary>
  <p><strong>Catatan:</strong> Merepresentasikan perilaku D/A atau PWM yang menahan nilai perintah selama satu periode $T_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan memasang blok ZOH di antara controller diskrit dan plant kontinu.</p>
  <h4>Poin bahasan</h4><p>Konversi sinyal tangga (staircase); penahanan nilai sepanjang $[kT_s, (k+1)T_s)$; rata-rata tunda $T_s/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlambatan fasa kira-kira akibat ZOH adalah $\Delta \phi \approx -\omega \cdot T_s / 2$ radian [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat konversi sinyal tangga (staircase) sebagai masukan kerja. 2. Hitung tambahan keterlambatan fasa pada frekuensi crossover; bila melebihi 10–15 derajat, perpendek periode sampling $T_s$. 3. Periksa ketercapaian (menjelaskan dan memasang blok zoh di antara controller diskrit dan plant kontinu) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada frekuensi $f = 5\text{ Hz}$ ($31{,}416\text{ rad/s}$) dan $T_s = 0{,}01\text{ s}$, tunda fasa ZOH adalah $0{,}157\text{ rad} = 9{,}0^\circ$. Latihan: hitung tunda fasa bila $T_s$ diperbesar menjadi $0{,}02\text{ s}$ (kunci: $18{,}0^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan pendekatan orde pertama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskritisasi controller pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran diskrit langsung ke plant tanpa menyadari adanya penahanan waktu ZOH.</p>
  </details>
  <details>
  <summary><h3>B. Model tunda waktu (transport delay) komputasi dan komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan latensi nyata pembacaan bus lapangan dan waktu eksekusi CPU ke dalam loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total dead-time loop dari penjumlahan latensi sensor, bus, CPU, dan aktuator.</p>
  <h4>Poin bahasan</h4><p>Total loop delay ($\tau_d$); waktu eksekusi (WCET); jitter komunikasi CAN/Ethernet.</p>
  <h4>Definisi &amp; notasi</h4><p>Total tunda: $\tau_d = \tau_{\text{sensor}} + \tau_{\text{bus}} + \tau_{\text{CPU}} + \tau_{\text{act}}$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat total loop delay ($\tau_d$) sebagai masukan kerja. 2. Lakukan uji sensitivitas dengan menaikkan $\tau_d$ ke nilai skenario terburuk (worst-case) guna melihat apakah loop masih stabil. 3. Periksa ketercapaian (menghitung total dead-time loop dari penjumlahan latensi sensor, bus, cpu, dan aktuator) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sensor 2 ms, bus 3 ms, CPU 1 ms, dan aktuator 4 ms, maka $\tau_d = 10\text{ ms}$. Latihan: sebutkan dampak utama jika latensi jaringan tiba-tiba melonjak dua kali lipat (Indikator jawaban: pastikan mencakup total loop delay ($\tau_d$) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis real-time scheduling jaringan TSN penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi faktor kritis dalam pengujian ketahanan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komunikasi antar-modul selalu berlangsung instan dalam nol detik.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan noise pengukuran, bias, dan drift sensor</h3></summary>
  <p><strong>Catatan:</strong> Menguji kekokohan algoritma kendali terhadap ketidaksempurnaan sensor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan blok derau putih terbatas dan offset konstan pada jalur umpan balik simulasi.</p>
  <h4>Poin bahasan</h4><p>Derau acak (Gaussian); bias offset; drift lambat; kegagalan putus sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal terukur: $y_m(t) = y(t) + b + n(t)$ dengan $b$ adalah bias dan $n(t)$ derau bervariasi nol [S4, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat derau acak (gaussian) sebagai masukan kerja. 2. Ambil parameter besar derau dan drift dari catatan kalibrasi nyata (seperti konsep Buku 48) agar uji realistis. 3. Periksa ketercapaian (menambahkan blok derau putih terbatas dan offset konstan pada jalur umpan balik simulasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sensor suhu rentang $0\text{–}200\,^\circ\text{C}$, derau $\pm 0{,}5\%$ span bernilai $\pm 1{,}0\,^\circ\text{C}$ yang memperlihatkan apakah suku derivatif PID membuat katup bergetar. Latihan: sebutkan perbedaan dampak bias konstan vs derau frekuensi tinggi (Kunci: bias konstan menimbulkan galat keadaan tunak/offset tetap, sedangkan derau frekuensi tinggi memicu fluktuasi tajam pada aksi kendali terutama suku derivatif).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kalibrasi fisik sensor merujuk ke Buku 48.</p>
  <h4>Keterkaitan</h4><p>Memperkuat realisme uji MIL pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menguji algoritma hanya dengan sinyal umpan balik mulus sempurna dari plant.</p>
  </details>
  <details>
  <summary><h3>D. Penskalakan satuan teknik ke sinyal listrik dan ADC</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan blok model controller yang membaca count/mA dengan plant bersatuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis blok konversi linear antara unit teknik ($\text{bar}, ^\circ\text{C}$) dan angka mentah ADC/mA.</p>
  <h4>Poin bahasan</h4><p>Gain dan offset penskalakan; batas saturasi range; deteksi sinyal di luar rentang (out-of-range).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus linear: $y_{\text{eng}} = y_{\min} + \frac{\text{raw} - \text{raw}_{\min}}{\text{raw}_{\max} - \text{raw}_{\min}}(y_{\max} - y_{\min})$ [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat gain dan offset penskalakan sebagai masukan kerja. 2. Pisahkan blok konversi perangkat keras di lapisan antarmuka (I/O wrapper) agar inti logika controller tetap murni dalam satuan SI. 3. Periksa ketercapaian (menulis blok konversi linear antara unit teknik ($\text{bar}, ^\circ\text{c}$) dan angka mentah adc/ma) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemancar $4\text{–}20\text{ mA}$ dikonversi linear menjadi $0\text{–}10\text{ bar}$; saat arus terbaca $12\text{ mA}$, nilainya adalah $0 + \frac{12 - 4}{20 - 4}(10 - 0) = 5{,}0\text{ bar}$. Latihan: hitung arus keluaran pemancar jika tekanan proses $8\text{ bar}$ (Kunci: $4 + \frac{8}{10}(16) = 16{,}8\text{ mA}$) serta sebutkan satu risiko mencampur satuan raw ADC di dalam rumus kendali (Kunci: parameter kendali kehilangan makna fisik SI dan rusak saat sensor diganti resolusinya).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur bersih antarmuka model.</p>
  <h4>Keterkaitan</h4><p>Mempermudah perpindahan model ke HIL pada Buku 56.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gain kontroler dalam satuan bit ADC yang membingungkan insinyur mekanik.</p>
  </details>
  <details>
  <summary><h3>E. Injeksi gangguan eksternal dan profil beban uji</h3></summary>
  <p><strong>Catatan:</strong> Merancang sinyal uji gangguan (disturbance) untuk menguji daya tahan sistem tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat skenario gangguan langkah, pulsa, dan beban siklik pada simulasi closed-loop.</p>
  <h4>Poin bahasan</h4><p>Load disturbance ($d(t)$); variasi beban mendadak; profil siklus operasi nyata pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ketahanan dasar: respon terhadap beban langkah sebesar 20–50% kapasitas nominal [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat load disturbance ($d(t)$) sebagai masukan kerja. 2. Simpan profil gangguan baku sebagai berkas sinyal bersama agar setiap revisi algoritma diuji melawan kondisi identik. 3. Periksa ketercapaian (membuat skenario gangguan langkah, pulsa, dan beban siklik pada simulasi closed-loop) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada motor nominal $100\text{ N}\cdot\text{m}$, injeksi gangguan beban langkah $20\text{–}50\%$ berarti beban $20\text{–}50\text{ N}\cdot\text{m}$ dijatuhkan tiba-tiba pada $t = 5\text{ s}$ untuk mengukur penurunan kecepatan dan waktu pulih. Latihan: sebutkan dua gangguan eksternal khas pada robot pengelasan (Kunci: perubahan gaya gesek/hambatan kabel las dan fluktuasi beban inersia akibat variasi geometri benda kerja).</p>
  <h4>Batas Cakupan</h4><p>Menutup penyusunan lingkungan uji plant.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada simulasi closed-loop Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji respon start-up tanpa beban lalu mengklaim kendali siap produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Simulasi Closed-Loop dan Analisis Kinerja Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pelaksanaan simulasi loop tertutup dan pembacaan metrik respon waktu untuk memastikan spesifikasi tercapai.</p>
  <details>
  <summary><h3>A. Metrik respon langkah: rise time, settling time, dan steady-state error</h3></summary>
  <p><strong>Catatan:</strong> Mengukur performa transien dan akurasi akhir dari grafik simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi settling time 2% dari rasio redaman dan frekuensi alami sistem orde dua.</p>
  <h4>Poin bahasan</h4><p>Rise time ($t_r$); peak time ($t_p$); settling time ($t_s$, kriteria 2%); steady-state error ($e_{ss}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan orde dua (redaman kurang): $t_s(2\%) \approx \frac{4}{\zeta \cdot \omega_n}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat rise time ($t_r$) sebagai masukan kerja. 2. Ekstrak seluruh metrik secara otomatis lewat skrip pasca-simulasi dan bandingkan langsung terhadap baris spesifikasi RTM. 3. Periksa ketercapaian (menghitung estimasi settling time 2% dari rasio redaman dan frekuensi alami sistem orde dua) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\zeta = 0{,}7$ dan $\omega_n = 5\text{ rad/s}$, estimasi $t_s(2\%) = 4 / 3{,}5 \approx 1{,}14\text{ s}$. Latihan: hitung $t_s(2\%)$ jika $\omega_n$ ditingkatkan menjadi $8\text{ rad/s}$ pada redaman sama (kunci: $0{,}71\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan metrik waktu praktis untuk evaluasi MBD.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kriteria lulus MIL pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengukur settling time hanya sampai grafik pertama kali menyentuh garis target tanpa menunggu osilasi mereda.</p>
  </details>
  <details>
  <summary><h3>B. Overshoot persen dan energi kendali (control effort)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kecepatan respon terhadap lonjakan berlebih dan pemakaian daya aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen overshoot dari rasio redaman serta memantau puncak sinyal kendali $u(t)$.</p>
  <h4>Poin bahasan</h4><p>Maximum percent overshoot (%OS); batas fisik aktuator; usaha kendali ($\int u^2 dt$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\%\text{OS} = \exp\left(-\frac{\pi \zeta}{\sqrt{1 - \zeta^2}}\right) \times 100\%$ (berlaku untuk $0 \le \zeta \lt 1$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat maximum percent overshoot (%os) sebagai masukan kerja. 2. Jangan menilai respon hanya dari keluaran $y(t)$; selalu plot sinyal aktuator $u(t)$ guna memeriksa saturasi dan keausan mekanis. 3. Periksa ketercapaian (menghitung persen overshoot dari rasio redaman serta memantau puncak sinyal kendali $u(t)$) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\zeta = 0{,}5$, overshoot teoretis adalah $16{,}3\%$. Latihan: hitung overshoot bila redaman dinaikkan ke $\zeta = 0{,}707$ (kunci: sekitar $4{,}3\%$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan sistem linear dominan orde dua.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metrik waktu pada subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengejar rise time super cepat dengan sinyal kendali yang selalu menabrak batas saturasi 100%.</p>
  </details>
  <details>
  <summary><h3>C. Sweep parameter dan analisis sensitivitas (Corner Cases)</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan sistem terhadap variasi parameter fisik akibat suhu, keausan, atau beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji sudut ekstrem (min/nominal/max) pada massa beban dan gesekan.</p>
  <h4>Poin bahasan</h4><p>Parameter nominal vs ekstrem; corner-case matrix; identifikasi parameter paling sensitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji minimal $2^k$ kombinasi sudut untuk $k$ parameter utama (misal massa min/maks dan tegangan suplai min/maks) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat parameter nominal vs ekstrem sebagai masukan kerja. 2. Jalankan skrip simulasi batch untuk memindai seluruh kombinasi parameter dan simpan nilai metrik terburuk (worst-case). 3. Periksa ketercapaian (merancang uji sudut ekstrem (min/nominal/max) pada massa beban dan gesekan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $k = 2$ parameter (massa $1\text{ kg}$ vs $5\text{ kg}$ dan tegangan $20\text{ V}$ vs $26\text{ V}$) terdapat $2^2 = 4$ kombinasi sudut; menambahkan suhu ($k = 3$) meningkatkan beban uji menjadi $2^3 = 8$ kombinasi sudut. Latihan: sebutkan dua parameter mesin yang paling berubah akibat keausan (Kunci: koefisien gesekan bantalan/rel dan backlash/kekakuan roda gigi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Monte Carlo stokastik penuh.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan strategi validasi robust sebelum ke Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjalankan simulasi satu kali pada nilai parameter katalog ideal.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi osilasi tersembunyi, saturasi berulang, dan chattering</h3></summary>
  <p><strong>Catatan:</strong> Membaca tanda masalah mekanis dan perangkat lunak dari grafik waktu simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola chattering sinyal kendali yang merusak umur katup dan gearbox.</p>
  <h4>Poin bahasan</h4><p>Limit cycle; osilasi frekuensi tinggi; windup integrator; beban puncak transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Pantau laju perubahan sinyal kendali $|\Delta u / \Delta t|$ terhadap batas mekanis aktuator [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat limit cycle sebagai masukan kerja. 2. Perbesar skala sumbu waktu (zoom-in) di sekitar titik transisi mode atau perubahan set-point untuk melihat lonjakan tajam. 3. Periksa ketercapaian (mengenali pola chattering sinyal kendali yang merusak umur katup dan gearbox) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perintah bukaan katup yang melonjak $40\%$ dalam $0{,}02\text{ s}$ memiliki laju perubahan $|\Delta u / \Delta t| = 2.000\%/\text{s}$ yang melebihi kemampuan mekanis katup proporsional dan memicu keausan dini. Latihan: sebutkan dua penyebab chattering pada loop kendali digital (Kunci: penguatan derivatif berlebih terhadap derau sensor dan pita histeresis kontroler relay yang terlalu sempit).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis tingkat simulasi.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan perbaikan filter dan hysteresis sebelum membekukan model.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan getaran cepat kecil pada grafik perintah karena grafik posisi terlihat mulus.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan otomatis hasil simulasi closed-loop</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan ringkasan grafis dan tabel metrik seragam untuk setiap revisi desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format laporan simulasi ringkas yang mudah dibandingkan antar-versi.</p>
  <h4>Poin bahasan</h4><p>Tanggal, hash versi model, parameter kunci, tabel lulus/gagal metrik, grafik respon dan effort.</p>
  <h4>Definisi &amp; notasi</h4><p>Template laporan: setiap grafik wajib memiliki judul, label sumbu + satuan, dan garis batas spesifikasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat tanggal, hash versi model, parameter kunci, tabel lulus/gagal metrik, grafik respon dan effort sebagai masukan kerja. 2. Otomatiskan ekspor grafik dan tabel ke berkas HTML/PDF ringkas setiap kali rangkaian simulasi dijalankan. 3. Periksa ketercapaian (menyusun format laporan simulasi ringkas yang mudah dibandingkan antar-versi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan versi v1.1 dan v1.2 menunjukkan settling time turun dari 1,8 s menjadi 1,1 s sambil menjaga effort tetap di bawah 80%. Latihan: daftar 4 elemen wajib pada legenda grafik simulasi (Indikator jawaban: pastikan mencakup tanggal, hash versi model, parameter kunci, tabel lulus/gagal metrik, grafik respon dan effort secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup fase analisis simulasi desktop.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke validasi model Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tangkapan layar grafik tanpa catatan nilai parameter yang dipakai saat itu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Validasi Model Plant Terhadap Data Eksperimen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan model plant benar-benar mencerminkan perilaku mesin nyata melalui pencocokan data uji fisik sebelum dipakai merancang kendali akhir.</p>
  <details>
  <summary><h3>A. Merancang uji identifikasi sederhana (step & ramp test)</h3></summary>
  <p><strong>Catatan:</strong> Mengambil data input-output nyata dari mesin atau bangku uji untuk mengkalibrasi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan sinyal eksitasi aman dan laju rekam data yang cukup untuk menangkap dinamika plant.</p>
  <h4>Poin bahasan</h4><p>Sinyal step/pulse; laju rekam data (minimal 10× dinamika); batas aman aktuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk respon orde satu, konstanta waktu $\tau$ terbaca saat keluaran mencapai $63{,}2\%$ dari perubahan tunak [S4, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat sinyal step/pulse sebagai masukan kerja. 2. Rekam input aktual ($u$) dan keluaran ($y$) secara sinkron dalam satu berkas waktu yang sama. 3. Periksa ketercapaian (menyiapkan sinyal eksitasi aman dan laju rekam data yang cukup untuk menangkap dinamika plant) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor diberi step 12 V; kecepatan tunak 100 rad/s dan mencapai 63,2 rad/s pada $t = 0{,}08\text{ s}$, maka $\tau = 0{,}08\text{ s}$. Latihan: hitung gain statik $K$ pada kasus tersebut (kunci: $8{,}33\text{ rad/(s}\cdot\text{V)}$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar praktis; teori identifikasi sistem ARX/OE penuh berada di Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pencocokan parameter pada subbab 10B.</p>
  <h4>Kesalahan umum</h4><p>Merekam data terlalu lambat sehingga transien cepat hilang di antara dua titik sampling.</p>
  </details>
  <details>
  <summary><h3>B. Pencocokan parameter dan metrik galat (RMSE, FIT%)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat prediksi model terhadap kurva data eksperimen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Root Mean Square Error (RMSE) dan persentase kecocokan (FIT%) antara data dan model.</p>
  <h4>Poin bahasan</h4><p>Data kalibrasi vs data validasi terpisah; residu ($e = y_{\text{nyata}} - y_{\text{model}}$); metrik RMSE.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{RMSE} = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (y_{\text{nyata},i} - y_{\text{model},i})^2}$ [S4, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat data kalibrasi vs data validasi terpisah sebagai masukan kerja. 2. Pisahkan selalu data menjadi dua himpunan: satu untuk menyetel parameter model, dan satu lagi yang belum pernah dilihat untuk menguji keabsahan. 3. Periksa ketercapaian (menghitung root mean square error (rmse) dan persentase kecocokan (fit%) antara data dan model) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat titik residu $0{,}1; -0{,}2; 0{,}1; 0{,}0\text{ rad/s}$ memberi $\text{RMSE} = \sqrt{0{,}06/4} \approx 0{,}122\text{ rad/s}$. Latihan: mengapa menguji model hanya pada data latih bisa menyesatkan? (Indikator jawaban: pastikan mencakup data kalibrasi vs data validasi terpisah secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi non-linear Gauss-Newton detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kualitas model sebelum pengujian MIL Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah parameter tiruan hingga grafik cocok sempurna padahal fisika modelnya salah.</p>
  </details>
  <details>
  <summary><h3>C. Analisis residu untuk menemukan fisika yang terlewat</h3></summary>
  <p><strong>Catatan:</strong> Membaca pola sisa galat guna mengetahui fenomena apa yang belum dimodelkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan residu acak putih (derau) dari residu terstruktur (bias/gesekan/delay hilang).</p>
  <h4>Poin bahasan</h4><p>Residu simetris acak vs residu periodik/bergeser; tanda keterlambatan waktu yang belum dimodelkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model dianggap memadai bila residu bermean mendekati nol dan bebas pola tren sistematis besar [S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat residu simetris acak vs residu periodik/bergeser sebagai masukan kerja. 2. Plot residu $e(t)$ terhadap waktu dan terhadap input $u(t)$; bila galat membesar di dekat kecepatan nol, curigai gesekan kering. 3. Periksa ketercapaian (membedakan residu acak putih (derau) dari residu terstruktur (bias/gesekan/delay hilang)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aktuator berkecepatan $1\text{ m/s}$, keterlambatan transport $20\text{ ms}$ yang lupa dimodelkan tampak sebagai residu ketinggalan sebesar $20\text{ mm}$ setiap terjadi perubahan gerak. Latihan: sebutkan arti jika residu berbentuk gelombang sinus konstan (Kunci: terdapat dinamika osilasi atau gangguan periodik seperti eksentrisitas/ketidakseimbangan yang belum masuk ke model).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan analisis visual dan statistik dasar.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke efek non-linearitas Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Melihat angka RMSE kecil lalu langsung mengabaikan pola residu yang jelas sistematis.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang lintas kondisi operasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan model tetap akurat pada beban ringan, beban penuh, dan suhu berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji model yang sudah dikalibrasi pada minimal dua rezim operasi berbeda.</p>
  <h4>Poin bahasan</h4><p>Regime beban rendah vs tinggi; rentang validitas model (operating envelope).</p>
  <h4>Definisi &amp; notasi</h4><p>Catat rentang validitas secara tegas: misalnya model sah untuk beban $0\text{–}10\text{ kg}$ dan suhu $20\text{–}50^\circ\text{C}$ [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat regime beban rendah vs tinggi sebagai masukan kerja. 2. Jangan menggunakan model di luar rentang validitas tanpa melakukan verifikasi eksperimen tambahan. 3. Periksa ketercapaian (menguji model yang sudah dikalibrasi pada minimal dua rezim operasi berbeda) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model katup hidrolik tervalidasi di oli $40^\circ\text{C}$ melenceng jauh saat start dingin pagi hari ($15^\circ\text{C}$) akibat lonjakan viskositas. Latihan: sebutkan dua kondisi operasi baru yang wajib diuji ulang (Indikator jawaban: pastikan mencakup regime beban rendah vs tinggi secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menghindari ekstrapolasi model buta.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengingat pada batasan MBD Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan model berlaku di seluruh suhu dan beban hanya dari satu eksperimen pendek.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi kartu identitas model (model card)</h3></summary>
  <p><strong>Catatan:</strong> Merekam versi, asumsi, sumber parameter, dan batas validitas di dalam satu kartu ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat model card satu halaman untuk setiap subsistem plant utama.</p>
  <h4>Poin bahasan</h4><p>Nama/versi model, pemilik, tanggal validasi, nilai RMSE validasi, rentang operasi sah, asumsi penyederhanaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap model plant yang masuk tahap MIL wajib memiliki model card terisi lengkap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat nama/versi model, pemilik, tanggal validasi, nilai rmse validasi, rentang operasi sah, asumsi penyederhanaan sebagai masukan kerja. 2. Tautkan berkas data eksperimen asli di dalam model card agar insinyur baru dapat mengulang validasi kapan saja. 3. Periksa ketercapaian (membuat model card satu halaman untuk setiap subsistem plant utama) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model card `Plant_Servo_v2` mencatat RMSE 0,12 rad/s, rentang 0–3000 RPM, dan asumsi poros kaku. Latihan: sebutkan 3 item terpenting pada model card (Indikator jawaban: pastikan mencakup nama/versi model, pemilik, tanggal validasi, nilai rmse validasi, rentang operasi sah, asumsi penyederhanaan secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata kelola teknis ringan.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh pertama buku sebelum masuk ke MIL pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mewariskan berkas model ke tim lain tanpa satu pun catatan batas keabsahan.</p>
  </details>
  <details>
  <summary><h3>F. Gerbang kesiapan masuk Model-in-the-Loop (MIL)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh prasyarat spesifikasi, model, dan solver siap sebelum uji MIL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi lima syarat lulus gerbang pra-MIL.</p>
  <h4>Poin bahasan</h4><p>RTM terisi; model plant tervalidasi; controller terpisah dari plant; solver konvergen; kasus uji otomatis siap.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang pra-MIL lulus jika 5 dari 5 prasyarat terpenuhi tanpa cacat kritis terbuka [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat rtm terisi sebagai masukan kerja. 2. Tinjau daftar periksa selama 15 menit bersama pemilik sistem sebelum membekukan baseline untuk pengujian formal. 3. Periksa ketercapaian (memverifikasi lima syarat lulus gerbang pra-mil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu kebutuhan keselamatan yang belum memiliki skrip uji menunda gerbang sampai kasus ujinya selesai dibuat. Latihan: jelaskan mengapa pemisahan plant-controller wajib sebelum MIL (Indikator jawaban: pastikan mencakup rtm terisi secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Penanda transisi utama dari pemodelan ke verifikasi.</p>
  <h4>Keterkaitan</h4><p>Membuka langsung Bab 11 (MIL).</p>
  <h4>Kesalahan umum</h4><p>Melompat ke uji MIL padahal model plant belum pernah dibandingkan dengan data nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Model-in-the-Loop (MIL): Pengujian Fungsional Berbasis Model</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tahap verifikasi simulasi pertama di mana model controller diuji secara tertutup melawan model plant di lingkungan yang sama.</p>
  <details>
  <summary><h3>A. Arsitektur test harness MIL (input, oracle, controller, plant)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan skenario pengujian dari model desain agar dapat diulang secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang struktur test harness MIL empat blok standar.</p>
  <h4>Poin bahasan</h4><p>Signal builder/test sequence; model controller (DUT); model plant; test assessment/oracle.</p>
  <h4>Definisi &amp; notasi</h4><p>Device Under Test (DUT) pada MIL adalah model diagram blok controller itu sendiri [S1, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat signal builder/test sequence sebagai masukan kerja. 2. Simpan test harness pada berkas terpisah yang mereferensikan model controller agar satu perubahan tidak merusak skenario uji. 3. Periksa ketercapaian (merancang struktur test harness mil empat blok standar) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu harness MIL menampung 15 skenario uji untuk pengatur pintu otomatis tanpa mengubah satu garis pun di dalam blok controller. Latihan: sebutkan fungsi blok oracle pada test harness (Indikator jawaban: pastikan mencakup signal builder/test sequence secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Berlaku umum tanpa bergantung pada satu merek perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan back-to-back dengan SIL pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter langsung di dalam model controller untuk mensimulasikan skenario uji.</p>
  </details>
  <details>
  <summary><h3>B. Merancang kasus uji normal, batas (boundary), dan kegagalan (fault)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun skenario uji menyeluruh agar celah logika tertangkap lebih dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis tiga kategori kasus uji MIL dari setiap kebutuhan RTM.</p>
  <h4>Poin bahasan</h4><p>Nominal operation; nilai batas (0%, 100%, tepat di ambang transisi); injeksi kegagalan sensor/aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan batas: uji pada $x_{\text{lim}} - \delta$, $x_{\text{lim}}$, dan $x_{\text{lim}} + \delta$ [S3, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat nominal operation sebagai masukan kerja. 2. Pastikan setiap baris `REQ` keselamatan memiliki minimal satu kasus uji injeksi kegagalan. 3. Periksa ketercapaian (menulis tiga kategori kasus uji mil dari setiap kebutuhan rtm) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas suhu trip $120^\circ\text{C}$ diuji pada $119{,}9^\circ\text{C}$ (tidak trip), $120{,}0^\circ\text{C}$ (trip), dan $120{,}1^\circ\text{C}$ (trip). Latihan: rancang 2 uji fault untuk sensor encoder (Indikator jawaban: pastikan mencakup nominal operation secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembangkitan kasus uji formal otomatis berbasis model checking.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke RTM pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji kondisi ideal normal dan melewatkan kasus batas serta kegagalan.</p>
  </details>
  <details>
  <summary><h3>C. Cakupan model (model coverage): decision dan condition</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar bagian logika model controller yang benar-benar tersentuh saat simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan perbedaan execution coverage, decision coverage, dan condition coverage.</p>
  <h4>Poin bahasan</h4><p>Dead logic detection; cabang `if-else` tak tersentuh; cakupan transisi state machine.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision coverage (%) $= (D_{\text{teruji}} / D_{\text{total}}) \times 100\%$ [S7, Bag. 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat dead logic detection sebagai masukan kerja. 2. Cari blok atau transisi dengan cakupan 0%; tambahkan kasus uji yang kurang atau hapus logika mati yang tak berguna. 3. Periksa ketercapaian (menafsirkan perbedaan execution coverage, decision coverage, dan condition coverage) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 18 dari 20 keputusan cabang dieksekusi, cakupan adalah $90\%$; dua cabang tersisa biasanya berada di blok proteksi fault. Latihan: sebutkan dampak membiarkan kode mati di dalam controller (Indikator jawaban: pastikan mencakup dead logic detection secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Cakupan MC/DC formal tinggi merujuk ke standar keselamatan khusus (ISO 26262/DO-178C).</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi kebutuhan pada subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cakupan 100% otomatis membuktikan tidak ada bug logika pada spesifikasi.</p>
  </details>
  <details>
  <summary><h3>D. Otomatisasi eksekusi uji regresi MIL</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembuatan skrip uji batch lokal oleh desainer saat membangun dan merevisi model MIL di komputer kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun skrip batch untuk menjalankan kasus uji MIL dan mencetak ringkasan lulus/gagal.</p>
  <h4>Poin bahasan</h4><p>Regression testing; penyimpanan laporan per build; penandaan kasus uji yang gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Target otomasi: 100% skrip uji MIL dapat dijalankan ulang dengan satu perintah skrip [S1, Bab 7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat regression testing sebagai masukan kerja. 2. Tentukan toleransi waktu simulasi agar seluruh suite regresi selesai dalam hitungan menit, bukan jam. 3. Periksa ketercapaian (menyusun skrip batch untuk menjalankan kasus uji mil dan mencetak ringkasan lulus/gagal) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah mengoreksi batas anti-windup secara lokal, desainer menjalankan satu skrip batch untuk mengeksekusi ulang seluruh 20 skenario uji MIL dan memverifikasi kelulusan. Latihan: sebutkan 3 informasi wajib pada baris ringkasan regresi (Kunci: ID skenario/kebutuhan, status lulus/gagal, dan nilai metrik terukur beserta selisih toleransinya).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada otomasi skrip batch lokal per desainer; orkestrasi eksekusi otomatis berbasis commit lintas cabang tim dibahas terpisah di Bab 16A.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang penuh pada SIL Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pengujian ulang secara manual dengan klik satu per satu setiap ada revisi kecil.</p>
  </details>
  <details>
  <summary><h3>E. Batas verifikasi MIL dan apa yang belum bisa ditangkap</h3></summary>
  <p><strong>Catatan:</strong> Menyadari keterbatasan pengujian berbasis model ideal sebelum melangkah ke kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan empat jenis cacat yang tidak dapat ditemukan pada tahap MIL.</p>
  <h4>Poin bahasan</h4><p>Overflow integer; galat pembangkitan kode; waktu eksekusi CPU (WCET); gangguan listrik/EMC nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>MIL hanya membuktikan kebenaran algoritma matematis dalam presisi floating-point desktop [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat overflow integer sebagai masukan kerja. 2. Catat daftar hal yang 'ditunda ke SIL/HIL' pada laporan penutupan MIL. 3. Periksa ketercapaian (menyebutkan empat jenis cacat yang tidak dapat ditemukan pada tahap mil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembulatan `float32` atau salah ukuran array C baru akan terlihat pada tahap SIL, bukan MIL. Latihan: sebutkan dua cacat fisik yang baru muncul pada pengujian HIL (Buku 56) (Indikator jawaban: pastikan mencakup overflow integer secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjaga ekspektasi realistis terhadap pengujian simulasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke SIL Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menutup proyek dan menyatakan perangkat lunak bebas bug hanya berdasarkan kelulusan MIL.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Software-in-the-Loop (SIL): Verifikasi Kode Hasil Generate</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tahap pengujian perangkat lunak di mana kode sumber (C/C++) yang dihasilkan dari model dikompilasi dan diuji terhadap model plant yang sama.</p>
  <details>
  <summary><h3>A. Prinsip dasar dan tujuan SIL dibandingkan MIL</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perilaku kode aktual identik secara fungsional dengan model controller asalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perbedaan objek uji (DUT) pada MIL vs SIL.</p>
  <h4>Poin bahasan</h4><p>Model controller diganti kode terkompilasi (DLL/executable); model plant tetap berjalan di desktop.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada SIL, DUT adalah kode C/C++ terkompilasi yang dieksekusi di komputer host [S1, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat model controller diganti kode terkompilasi (dll/executable) sebagai masukan kerja. 2. Pertahankan test harness dan kasus uji yang persis sama dengan MIL agar perbandingan adil satu banding satu. 3. Periksa ketercapaian (membandingkan perbedaan objek uji (dut) pada mil vs sil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok logika mesin press diubah menjadi fungsi C `PressCtrl_Step()`, lalu dijalankan ulang melawan model plant press yang sama. Latihan: sebutkan satu cacat yang tertangkap di SIL tetapi lolos di MIL (Indikator jawaban: pastikan mencakup model controller diganti kode terkompilasi (dll/executable) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar SIL tingkat konsep; PIL/HIL perangkat keras target berada di Buku 56 dan 68.</p>
  <h4>Keterkaitan</h4><p>Meneruskan langsung harness dari Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang skenario uji baru yang berbeda untuk SIL sehingga tidak bisa dibandingkan dengan MIL.</p>
  </details>
  <details>
  <summary><h3>B. Alur pembungkusan kode (wrapper) dan eksekusi di host</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kode sumber C ke lingkungan simulasi desktop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah antarmuka fungsi inisialisasi, langkah periodik, dan terminasi pada SIL.</p>
  <h4>Poin bahasan</h4><p>Fungsi `Init()`, `Step()`, `Terminate()`; pemetaan struktur input/output bus; sinkronisasi waktu $T_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap periode $T_s$, simulasi memanggil `Step()` tepat satu kali dengan input sensor terbaru [S6, Bab 10].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat fungsi `init()`, `step()`, `terminate()` sebagai masukan kerja. 2. Pastikan bendera optimasi kompilator mendekati pengaturan yang kelak dipakai di mikrokontroler target. 3. Periksa ketercapaian (menyusun langkah antarmuka fungsi inisialisasi, langkah periodik, dan terminasi pada sil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada simulasi $T_s = 10\text{ ms}$ selama $5\text{ s}$, fungsi `Ctrl_Step()` dipanggil tepat 500 kali secara sinkron. Latihan: hitung jumlah panggilan `Step()` untuk simulasi 2 detik pada $T_s = 2\text{ ms}$ (kunci: 1.000 kali).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi spesifik Makefile atau GCC embedded.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pembangkitan kode pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memanggil fungsi `Init()` antar-skenario uji sehingga sisa state dari uji sebelumnya mencemari uji berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian back-to-back (MIL vs SIL) dan ambang toleransi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif keluaran sinyal MIL dan SIL untuk memastikan kesetaraan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat maksimum absolut antara sinyal keluaran MIL dan SIL.</p>
  <h4>Poin bahasan</h4><p>Equivalence testing; selisih akibat pembulatan `float64` vs `float32` atau fixed-point; batas toleransi lulus.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{\text{btb}} = \max_k |y_{\text{MIL}}[k] - y_{\text{SIL}}[k]| \le \varepsilon_{\text{tol}}$ [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat equivalence testing sebagai masukan kerja. 2. Plot sinyal selisih $y_{\text{MIL}} - y_{\text{SIL}}$; bila melampaui toleransi, periksa tipe data, urutan operasi, atau inisialisasi memori. 3. Periksa ketercapaian (menghitung galat maksimum absolut antara sinyal keluaran mil dan sil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada keluaran posisi dengan toleransi $\varepsilon_{\text{tol}} = 0{,}001\text{ m}$, selisih maksimum $0{,}0004\text{ m}$ dinyatakan LULUS. Latihan: apakah selisih $0{,}0015\text{ m}$ lulus pada toleransi sama? (kunci: gagal).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metrik kesetaraan sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti verifikasi wajib rilis kode di RTM Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menumpuk dua grafik di layar tanpa menghitung selisih maksimum absolutnya.</p>
  </details>
  <details>
  <summary><h3>D. Analisis statis kode dan peringatan kompilator pada SIL</h3></summary>
  <p><strong>Catatan:</strong> Menangkap potensi bug memori, overflow, dan kode tak aman sebelum masuk ke mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran static analyzer dan compiler warning level ketat pada kode hasil generate.</p>
  <h4>Poin bahasan</h4><p>Compiler flags (`-Wall -Wextra`); kepatuhan aturan dasar MISRA-C (konsep); deteksi division-by-zero dan array out-of-bounds.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar mutu dasar: nol error kompilasi dan nol peringatan kritis yang belum dijelaskan alasannya [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat compiler flags (`-wall -wextra`) sebagai masukan kerja. 2. Jangan menonaktifkan peringatan kompilator demi mendapatkan build hijau; perbaiki akar masalah di tingkat model. 3. Periksa ketercapaian (menjelaskan peran static analyzer dan compiler warning level ketat pada kode hasil generate) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat analisis statis menandai satu operasi pembagian tanpa pelindung nol di dalam fungsi perhitungan efisiensi. Latihan: sebutkan dua kesalahan memori yang umum ditangkap analisis statis (Indikator jawaban: pastikan mencakup compiler flags (`-wall -wextra`) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi MISRA-C penuh tidak dibahas dalam pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian dinamis back-to-back pada subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengedit langsung file kode C hasil generate alih-alih memperbaiki blok di model asal.</p>
  </details>
  <details>
  <summary><h3>E. Kesiapan transisi dari SIL menuju HIL (rujukan ke Buku 56 & 68)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas selesai SIL dan daftar item yang harus diuji di perangkat keras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa serah terima dari tahap SIL menuju pengujian integrasi HIL.</p>
  <h4>Poin bahasan</h4><p>Waktu eksekusi nyata (WCET); interaksi driver ADC/PWM/CAN; noise fisik; perilaku catu daya dan brown-out.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan batas: SIL selesai di komputer host; HIL fisik dan pengujian integrasi berada di Buku 56 dan Buku 68 [S1, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat waktu eksekusi nyata (wcet) sebagai masukan kerja. 2. Serahkan kode C, berkas parameter, RTM terbaru, serta laporan back-to-back MIL-SIL kepada tim integrasi target. 3. Periksa ketercapaian (menyusun daftar periksa serah terima dari tahap sil menuju pengujian integrasi hil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah seluruh 25 skenario SIL lulus tanpa deviasi berlebih, kode dikirim untuk uji latensi interrupt di target hardware (Buku 56). Latihan: sebutkan 2 hal yang mustahil diverifikasi pada komputer desktop (Indikator jawaban: pastikan mencakup waktu eksekusi nyata (wcet) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menegaskan pagar cakupan buku sesuai awal dokumen.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan verifikasi inti sebelum masuk ke code generation Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira kode yang berjalan cepat di prosesor PC pasti memenuhi batas waktu $1\text{ ms}$ di mikrokontroler kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pembangkitan Kode Otomatis (Automatic Code Generation) — Pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep mengubah model controller diskrit menjadi kode C/C++ terstruktur secara otomatis beserta praktik terbaiknya.</p>
  <details>
  <summary><h3>A. Perbedaan kode prototipe vs kode produksi tertanam</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa tidak semua keluaran code generator langsung layak masuk ke produk komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan karakteristik kode untuk eksperimen cepat terhadap kode produksi yang deterministik.</p>
  <h4>Poin bahasan</h4><p>Determinisme waktu; bebas alokasi memori dinamis (`malloc`/`free`); keterbacaan untuk tinjauan kode.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kode tertanam: seluruh buffer dan variabel state dialokasikan secara statis pada saat kompilasi [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat determinisme waktu sebagai masukan kerja. 2. Pilih pengaturan generator yang memprioritaskan efisiensi RAM/ROM dan menghasilkan komentar tautan ke blok model asal. 3. Periksa ketercapaian (membedakan karakteristik kode untuk eksperimen cepat terhadap kode produksi yang deterministik) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kode produksi mengunci panjang array lookup table tetap 16 elemen, bukan memakai alokasi dinamis. Latihan: sebutkan dua risiko penggunaan `malloc()` dalam loop kendali waktu nyata (Indikator jawaban: pastikan mencakup determinisme waktu secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar netral vendor; pemrograman mikrokontroler mendalam ada di rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar aturan pemodelan ramah-kode pada subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu tombol 'Generate Code' otomatis menghasilkan kode produksi tanpa peninjauan.</p>
  </details>
  <details>
  <summary><h3>B. Gaya pemodelan ramah kode (modeling guidelines for codegen)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari konstruksi diagram blok yang menghasilkan kode boros atau tidak dapat dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan empat aturan pemodelan agar kode C hasil generate bersih dan mudah dirawat.</p>
  <h4>Poin bahasan</h4><p>Penamaan sinyal baku; tipe data eksplisit; pemisahan konstanta kalibrasi; hindari blok khusus simulasi (seperti scope/display) di dalam DUT.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap konstanta tunabel sebaiknya diberi label parameter eksplisit agar muncul sebagai variabel terpisah di file header [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat penamaan sinyal baku sebagai masukan kerja. 2. Jalankan pemeriksaan aturan pemodelan (model advisor) sebelum setiap proses pembangkitan kode. 3. Periksa ketercapaian (menerapkan empat aturan pemodelan agar kode c hasil generate bersih dan mudah dirawat) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memberi nama sinyal `v_ref_mps` menghasilkan variabel C yang mudah dikenali insinyur penguji daripada `rtb_Sum1`. Latihan: sebutkan dampak menyisipkan blok pembaca berkas teks di dalam subsistem controller (Indikator jawaban: pastikan mencakup penamaan sinyal baku secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengikat pada satu daftar periksa vendor tertentu.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kualitas hasil SIL pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis logika rumit dalam skrip interpretatif yang tidak didukung code generator.</p>
  </details>
  <details>
  <summary><h3>C. Keterlacakan dua arah antara blok model dan baris kode C</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan penelusuran error saat proses debugging atau audit keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi komentar metadata penghubung dari baris kode C kembali ke ID blok model dan kebutuhan.</p>
  <h4>Poin bahasan</h4><p>Traceability comments; peta nama file; laporan penggunaan RAM/stack.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai penuh: `REQ-ID` &harr; Blok Model &harr; Baris Kode C &harr; Kasus Uji [S3, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat traceability comments sebagai masukan kerja. 2. Aktifkan opsi penyertaan komentar keterlacakan dan tautan HTML pada keluaran code generator. 3. Periksa ketercapaian (menjelaskan fungsi komentar metadata penghubung dari baris kode c kembali ke id blok model dan kebutuhan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris kode `out = err * Kp;` memiliki komentar di atasnya yang merujuk ke blok `PID_Pos/Gain_P` dan `REQ-P-002`. Latihan: mengapa keterlacakan ini krusial saat audit eksternal? (Indikator jawaban: pastikan mencakup traceability comments secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan dan keterlacakan laporan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan RTM dari Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah kode hasil generate secara manual sehingga tautan ke model asal langsung rusak.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran waktu eksekusi CPU (WCET) dan penggunaan memori</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kode hasil generate muat dan selesai tepat waktu pada prosesor target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persen beban CPU dari nilai Worst-Case Execution Time (WCET) dan periode sampling $T_s$.</p>
  <h4>Poin bahasan</h4><p>WCET; RAM statis dan stack; Flash/ROM; margin cadangan CPU.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban CPU (%) $= (\text{WCET} / T_s) \times 100\%$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat wcet sebagai masukan kerja. 2. Targetkan beban CPU total tidak melebihi 70%–80% agar masih tersedia ruang aman bagi komunikasi dan penanganan interupsi. 3. Periksa ketercapaian (menghitung persen beban cpu dari nilai worst-case execution time (wcet) dan periode sampling $t_s$) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $T_s = 1.000\ \mu\text{s}$ ($1\text{ ms}$) dan $\text{WCET} = 450\ \mu\text{s}$, beban CPU adalah $45\%$ dengan sisa margin $55\%$. Latihan: hitung beban CPU jika WCET naik menjadi $850\ \mu\text{s}$ (kunci: $85\%$, berisiko melebihi margin aman).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran fisik langsung dengan osiloskop/timer berada di Buku 56 dan rumpun Sistem Tertanam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan periode sampling Bab 7A ke realisasi fisik.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecukupan CPU hanya dari waktu eksekusi rata-rata tanpa melihat skenario terburuk (WCET).</p>
  </details>
  <details>
  <summary><h3>E. Disiplin dilarang menyunting kode hasil generate secara manual</h3></summary>
  <p><strong>Catatan:</strong> Menjaga model tetap menjadi sumber kebenaran tunggal selama umur produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur perbaikan tertutup ketika ditemukan bug pada kode C hasil generate.</p>
  <h4>Poin bahasan</h4><p>Aturan golden rule: ubah model &rarr; generate ulang &rarr; jalankan regresi MIL/SIL; larangan hotfix langsung di C.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika file kode C disunting tangan, sinkronisasi RTM dan validitas MIL otomatis batal [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat aturan golden rule: ubah model &rarr sebagai masukan kerja. 2. Otomatiskan pemeriksaan checksum atau folder read-only bagi keluaran kode hasil generate. 3. Periksa ketercapaian (menerapkan alur perbaikan tertutup ketika ditemukan bug pada kode c hasil generate) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika ditemukan tanda negatif terbalik saat uji SIL, insinyur memperbaiki blok Summer di model dan meng-generate ulang kode. Latihan: sebutkan dua masalah jangka panjang bila hotfix dilakukan langsung di berkas C (Indikator jawaban: pastikan mencakup aturan golden rule: ubah model &rarr secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Prinsip tata kelola utama MBD.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan code generation sebelum co-simulation Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki bug secara cepat di file C menjelang deadline lalu lupa memasukkannya kembali ke model.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Co-Simulation Multidomain</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan beberapa model dari alat simulasi domain berbeda (mekanik, hidrolik, elektrik, kendali) agar saling bertukar sinyal secara sinkron.</p>
  <details>
  <summary><h3>A. Kapan co-simulation dibutuhkan dibandingkan model tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memilih strategi integrasi yang tepat saat tim berbeda memakai perangkat lunak berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kelebihan dan kelemahan simulasi monolitik (satu alat) terhadap co-simulation (multi-alat).</p>
  <h4>Poin bahasan</h4><p>Kebutuhan keahlian domain khusus; perlindungan hak kekayaan intelektual (black-box model); beban sinkronisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Co-simulation dipilih saat subsistem terlalu rumit disatukan dalam satu alat atau berasal dari pemasok berbeda [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kebutuhan keahlian domain khusus sebagai masukan kerja. 2. Jika sistem masih sederhana dan seluruh tim memakai alat yang sama, utamakan model tunggal monolitik karena jauh lebih stabil. 3. Periksa ketercapaian (membandingkan kelebihan dan kelemahan simulasi monolitik (satu alat) terhadap co-simulation (multi-alat)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim pemasok motor mengirim model tertutup berbasis FMU sementara tim pabrik menjalankan model kendali di lingkungan MBD sendiri. Latihan: sebutkan satu risiko utama dari co-simulation dibandingkan model tunggal (Indikator jawaban: pastikan mencakup kebutuhan keahlian domain khusus secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konsep multidomain.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan antarmuka standar pada subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan co-simulation lintas 3 alat berat untuk sistem pegas-massa sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Kopling sinyal, langkah komunikasi (macro-step), dan stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan pertukaran data antar-solver berbeda yang berjalan pada laju masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio langkah internal (micro-step) terhadap langkah komunikasi (macro-step).</p>
  <h4>Poin bahasan</h4><p>Communication step size ($H$); internal micro-step ($h$); ekstrapolasi/hold sinyal; risiko ketidakstabilan kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio langkah: $N_{\text{sub}} = H / h$, umumnya bernilai bulat (misal 5 hingga 20) [S1, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat communication step size ($h$) sebagai masukan kerja. 2. Mulai dari langkah komunikasi $H$ yang kecil (sekitar $1/10$ dari konstanta waktu tercepat antarmuka) lalu uji konvergensi. 3. Periksa ketercapaian (menghitung rasio langkah internal (micro-step) terhadap langkah komunikasi (macro-step)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika langkah komunikasi $H = 10\text{ ms}$ dan solver mekanik internal memakai $h = 0{,}5\text{ ms}$, maka solver mekanik menempuh $20$ langkah internal tiap satu pertukaran data. Latihan: hitung jumlah langkah internal bila $H = 4\text{ ms}$ dan $h = 0{,}5\text{ ms}$ (Kunci: $8$ langkah internal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Gauss-Seidel/Jacobi tingkat lanjut secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke sistem kaku Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Memilih langkah komunikasi $H$ terlalu besar hingga energi tidak kekal dan simulasi berosilasi liar.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar standar netral pertukaran model (FMI / FMU)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara membungkus model menjadi berkas standar lintas platform tanpa membuka kode sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan mode FMU Model Exchange (ME) dan FMU Co-Simulation (CS).</p>
  <h4>Poin bahasan</h4><p>Functional Mock-up Interface (FMI); Functional Mock-up Unit (FMU); mode ME (tanpa solver) vs CS (dengan solver internal).</p>
  <h4>Definisi &amp; notasi</h4><p>FMU-CS membawa solver internalnya sendiri; FMU-ME menyediakan persamaan untuk dipecahkan solver lingkungan induk [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat functional mock-up interface (fmi) sebagai masukan kerja. 2. Pastikan kompatibilitas arsitektur OS (64-bit) dan versi FMI (2.0/3.0) disepakati antar-tim sebelum ekspor berkas. 3. Periksa ketercapaian (menjelaskan perbedaan mode fmu model exchange (me) dan fmu co-simulation (cs)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok aktuator mengekspor FMU-CS agar tim sistem dapat langsung mensimulasikan tanpa menyetel solver kaku internal aktuator. Latihan: mode FMU mana yang lebih sederhana diintegrasikan oleh tim pengguna? (Indikator jawaban: pastikan mencakup functional mock-up interface (fmi) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi API C internal FMI secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghilangkan ketergantungan pada satu vendor tunggal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan konsistensi satuan antarmuka saat mengimpor FMU dari tim lain.</p>
  </details>
  <details>
  <summary><h3>D. Konsistensi energi dan konvensi tanda di batas domain</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan fatal akibat arah gaya, torsi, atau aliran daya yang saling berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kontrak konvensi tanda (daya masuk/keluar) pada antarmuka dua subsistem.</p>
  <h4>Poin bahasan</h4><p>Pasangan variabel usaha-aliran (effort-flow): torsi-kecepatan, gaya-kecepatan, tegangan-arus, tekanan-debit.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya sesaat antarmuka: $P(t) = e(t) \cdot f(t)$ (torsi $\times$ kecepatan sudut atau tegangan $\times$ arus) [S5, Bab 6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat pasangan variabel usaha-aliran (effort-flow): torsi-kecepatan, gaya-kecepatan, tegangan-arus, tekanan-debit sebagai masukan kerja. 2. Uji dengan memasukkan input positif sederhana dan pastikan arah gerakan serta tanda daya sesuai hukum fisika. 3. Periksa ketercapaian (memverifikasi kontrak konvensi tanda (daya masuk/keluar) pada antarmuka dua subsistem) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor mengirim torsi positif namun beban mengartikannya sebagai torsi pengereman menyebabkan sistem membeku atau berputar terbalik. Latihan: sebutkan pasangan effort-flow untuk antarmuka hidrolik (Indikator jawaban: pastikan mencakup pasangan variabel usaha-aliran (effort-flow): torsi-kecepatan, gaya-kecepatan, tegangan-arus, tekanan-debit secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan konsep dasar bond graph tanpa notasi grafis rumit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi antarmuka sinyal pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah hanya ada di gain kontroler padahal tanda torsi di batas co-simulation terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Pemecahan masalah sinkronisasi dan performa co-simulation</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat simulasi multidomain dan menangani kesalahan komunikasi antar-alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga langkah diagnostik ketika co-simulation melambat atau tidak stabil.</p>
  <h4>Poin bahasan</h4><p>Logging variabel antarmuka; pemotongan langkah komunikasi; penggantian model lambat dengan surrogate/tabel sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi bottleneck: ukur waktu komputasi per subsistem untuk menemukan blok paling lambat [S1, Bab 14].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat logging variabel antarmuka sebagai masukan kerja. 2. Sederhanakan dinamika internal subsistem yang tidak berpengaruh pada antarmuka utama selama studi kendali sistem. 3. Periksa ketercapaian (menerapkan tiga langkah diagnostik ketika co-simulation melambat atau tidak stabil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti model hidrolik 3D berat menjadi tabel kurva tekanan-debit selama uji logika mesin memangkas waktu simulasi dari 20 menit ke 15 detik. Latihan: sebutkan 2 penyebab umum error saat memulai co-simulation (Indikator jawaban: pastikan mencakup logging variabel antarmuka secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan co-simulation multidomain.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke kolaborasi lintas tim pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan seluruh model detail dari semua departemen bersamaan pada setiap uji kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Alur Kerja Kolaborasi Lintas Tim dan Integrasi Sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengelola kerja paralel insinyur mekanik, elektrik, dan kendali di sekitar satu model referensi bersama.</p>
  <details>
  <summary><h3>A. Pembagian kepemilikan model (model ownership) per subsistem</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konflik suntingan ketika banyak insinyur memperbarui proyek MBD secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan matriks pemilik subsistem dan aturan tinjauan perubahan.</p>
  <h4>Poin bahasan</h4><p>Single owner per module; antarmuka terkunci (frozen interface); tinjauan sejawat (peer review).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap berkas subsistem memiliki tepat satu penanggung jawab teknis yang menyetujui perubahan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat single owner per module sebagai masukan kerja. 2. Pisahkan setiap subsistem besar menjadi berkas referensi independen agar dua tim dapat bekerja paralel tanpa menimpa file satu sama lain. 3. Periksa ketercapaian (menetapkan matriks pemilik subsistem dan aturan tinjauan perubahan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim mekanik memegang model rangka & beban, tim elektrik memegang driver motor, dan tim kendali memegang blok PID serta FSM. Latihan: sebutkan risiko jika dua insinyur menyunting satu file model biner yang sama (Indikator jawaban: pastikan mencakup single owner per module secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur organisasi perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kontrol versi pada Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh tim mengubah file utama tunggal tanpa aturan kepemilikan.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi bertahap (incremental integration) vs big-bang</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan waktu pelacakan bug dengan menyatukan subsistem satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan integrasi subsistem dari yang paling sederhana ke sistem lengkap.</p>
  <h4>Poin bahasan</h4><p>Smoke test tiap subsistem; dummy stub untuk modul belum selesai; penggabungan bertahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan aman: uji unit &rarr; gabung 2 subsistem + uji antarmuka &rarr; tambah subsistem berikutnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat smoke test tiap subsistem sebagai masukan kerja. 2. Sediakan blok tiruan sederhana (mock/stub) agar tim kendali tetap dapat bekerja meski model plant detail belum rampung. 3. Periksa ketercapaian (menyusun urutan integrasi subsistem dari yang paling sederhana ke sistem lengkap) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat model mekanisme lengan belum selesai, tim kendali memakai model beban inersia sederhana sebagai stub sementara. Latihan: sebutkan 2 kerugian pendekatan integrasi 'big-bang' di akhir proyek (Indikator jawaban: pastikan mencakup smoke test tiap subsistem secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh proyek mekatronika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain modular Bab 5F dengan pengujian Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menunggu semua subsistem 100% sempurna baru menggabungkannya pertama kali.</p>
  </details>
  <details>
  <summary><h3>C. Standar penamaan berkas, sinyal, parameter, dan satuan</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan salah tafsir antar-disiplin mekanik, elektrik, dan perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat konvensi penamaan sinyal singkat yang mencakup besaran, lokasi, dan satuan.</p>
  <h4>Poin bahasan</h4><p>Format nama `besaran_lokasi_satuan`; aturan satuan SI konsisten di dalam model; glosarium proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh pola baku: `torque_motor_Nm`, `vel_cart_mps`, `temp_oven_degC` [S1, S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat format nama `besaran_lokasi_satuan` sebagai masukan kerja. 2. Cantumkan satu tabel glosarium variabel bersama di folder akar proyek agar semua tim memakai istilah identik. 3. Periksa ketercapaian (membuat konvensi penamaan sinyal singkat yang mencakup besaran, lokasi, dan satuan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim mekanik memakai `mm` sementara tim kendali memakai `m` menghasilkan galat faktor 1.000 jika satuan tidak tertulis di nama sinyal. Latihan: perbaiki nama sinyal generik `speed1` menjadi nama baku bersatuan (Indikator jawaban: pastikan mencakup format nama `besaran_lokasi_satuan` secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menekan kesalahan paling umum pada integrasi lintas disiplin.</p>
  <h4>Keterkaitan</h4><p>Ditegakkan lewat tinjauan desain pada subbab 15D.</p>
  <h4>Kesalahan umum</h4><p>Memakai singkatan pribadi seperti `v1`, `out_x`, atau `tmp` tanpa satuan.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa tinjauan desain model (model review checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap cacat asumsi, logika, dan antarmuka lewat peninjauan sejawat singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan sesi peer review 30 menit memakai daftar periksa enam poin.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian dengan REQ; validitas satuan; ketiadaan loop aljabar; batas saturasi; cakupan uji; komentar asumsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Lulus tinjauan bila seluruh temuan kritis (severity High) ditutup sebelum rilis baseline [S2, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kesesuaian dengan req sebagai masukan kerja. 2. Catat temuan dengan lokasi blok persisnya dan pemilik perbaikan agar mudah diverifikasi ulang. 3. Periksa ketercapaian (menjalankan sesi peer review 30 menit memakai daftar periksa enam poin) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peninjau menemukan sinyal arus batas tidak memiliki blok saturasi sehingga berpotensi melebihi rating kabel saat transien. Latihan: sebutkan 3 pertanyaan paling tajam saat meninjau model controller (Indikator jawaban: pastikan mencakup kesesuaian dengan req secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan manusia melengkapi alat otomatis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas sebelum masuk gerbang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melakukan tinjauan hanya lewat tampilan slide PowerPoint tanpa membuka model dan data ujinya.</p>
  </details>
  <details>
  <summary><h3>E. Rapat sinkronisasi antarmuka dan pengelolaan ketergantungan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal kerja paralel tetap selaras ketika terjadi perubahan spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun agenda ringkas peninjauan perubahan antarmuka mingguan.</p>
  <h4>Poin bahasan</h4><p>Status antarmuka (draft, review, frozen); risiko jadwal; tindak lanjut propagasi RTM.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: perubahan antarmuka berstatus 'frozen' wajib melalui persetujuan kedua pihak pemilik subsistem [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat status antarmuka (draft, review, frozen) sebagai masukan kerja. 2. Gunakan papan ketergantungan sederhana agar tim langsung tahu modul mana yang tertahan akibat menunggu data. 3. Periksa ketercapaian (menyusun agenda ringkas peninjauan perubahan antarmuka mingguan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan rasio gearbox dari 1:10 menjadi 1:15 langsung ditandai untuk penyesuaian parameter inersia dan gain controller. Latihan: sebutkan 2 dampak jika perubahan rasio gearbox tidak dikomunikasikan (Indikator jawaban: pastikan mencakup status antarmuka (draft, review, frozen) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada koordinasi teknis ringan.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan proyek ke kesiapan verifikasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap email panjang sepihak sudah cukup sebagai pemberitahuan perubahan antarmuka.</p>
  </details>
  <details>
  <summary><h3>F. Menyiapkan paket dokumentasi serah terima proyek MBD</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh bukti spesifikasi, model, dan hasil uji dalam satu bundel rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan lima komponen paket rilis MBD.</p>
  <h4>Poin bahasan</h4><p>Dokumen kebutuhan & RTM; berkas model + parameter; model card validasi; laporan MIL/SIL; catatan batasan diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket rilis dinyatakan lengkap jika dapat dibangun dan dijalankan ulang oleh insinyur lain tanpa bantuan lisan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat dokumen kebutuhan & rtm sebagai masukan kerja. 2. Uji coba dengan mengkloning paket ke folder bersih baru untuk memastikan tidak ada tautan berkas lokal yang putus. 3. Periksa ketercapaian (memeriksa kelengkapan lima komponen paket rilis mbd) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu file parameter yang tertinggal di folder `Downloads` pribadi membuat seluruh skrip gagal saat dibuka tim lain. Latihan: sebutkan 3 file yang wajib ikut diuji pada folder bersih (Indikator jawaban: pastikan mencakup dokumen kebutuhan & rtm secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup alur kerja kolaboratif.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan penjaminan mutu menyeluruh di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan satu file model utama tanpa dokumen asumsi dan hasil verifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Verifikasi Berkelanjutan, Regression Testing, dan Penjaminan Mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah pengujian sesekali di akhir proyek menjadi jaring pengaman otomatis yang berjalan di setiap perubahan model.</p>
  <details>
  <summary><h3>A. Pengujian regresi terotomatisasi (continuous verification)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada orkestrasi eksekusi otomatis berbasis commit atau perubahan pada repositori tim (smoke test vs full suite lintas cabang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur uji regresi harian/per-commit untuk model plant dan controller.</p>
  <h4>Poin bahasan</h4><p>Eksekusi otomatis headless; penyimpanan log hasil; notifikasi cepat bila ada regresi gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: setiap perubahan pada model utama wajib melewati suite regresi MIL sebelum digabung [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat eksekusi otomatis headless sebagai masukan kerja. 2. Kelompokkan uji cepat (smoke test 1–2 menit) untuk setiap perubahan kecil dan suite penuh untuk rilis mingguan. 3. Periksa ketercapaian (menyusun alur uji regresi harian/per-commit untuk model plant dan controller) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: commit perbaikan mode darurat di cabang fitur memicu server CI menjalankan smoke test; kegagalan `REQ-P-001` langsung menghentikan penggabungan ke cabang utama hari itu juga. Latihan: sebutkan keuntungan memisahkan smoke test dari full regression pada server tim (Kunci: umpan balik cepat dalam hitungan menit untuk setiap commit sekaligus menjaga cakupan penuh sebelum rilis).</p>
  <h4>Batas Cakupan</h4><p>Konsep umum tanpa mengikat ke satu vendor server CI.</p>
  <h4>Keterkaitan</h4><p>Memperluas otomasi uji dari Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjalankan ulang skenario yang baru diubah sambil berasumsi bagian lain pasti aman.</p>
  </details>
  <details>
  <summary><h3>B. Mencatat metrik mutu proyek MBD (pass rate, defect trend)</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan pengembangan secara objektif dari minggu ke minggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kelulusan uji, cakupan RTM, dan laju penutupan temuan cacat.</p>
  <h4>Poin bahasan</h4><p>Test pass rate (%); RTM coverage (%); open critical defects; tren perubahan jumlah cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria rilis dasar: 100% uji keselamatan lulus, cakupan RTM 100%, nol cacat kritis terbuka [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat test pass rate (%) sebagai masukan kerja. 2. Sajikan metrik pada grafik tren sederhana agar pimpinan teknik tahu apakah kualitas menuju stabil atau memburuk. 3. Periksa ketercapaian (menghitung rasio kelulusan uji, cakupan rtm, dan laju penutupan temuan cacat) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan cacat terbuka dari 12 ke 0 dalam 3 minggu bersamaan dengan pass rate 100% menandakan kesiapan rilis. Latihan: hitung pass rate jika 23 dari 25 kasus uji lulus (kunci: $92\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya metrik rekayasa praktis tingkat proyek.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengambilan keputusan gerbang rilis Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya melacak jumlah jam kerja tanpa pernah mengukur rasio kelulusan uji atau cakupan kebutuhan.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi tingkat keparahan temuan simulasi (severity triage)</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan perbaikan bug agar waktu tim tidak habis untuk masalah kosmetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan temuan gagal uji ke tingkat Kritis, Mayor, Minor, dan Kosmetik.</p>
  <h4>Poin bahasan</h4><p>Kritis (risiko cedera/kerusakan mesin); Mayor (fungsi utama gagal); Minor (di luar batas kecil/workaround ada); Kosmetik (tampilan/label).</p>
  <h4>Definisi &amp; notasi</h4><p>Temuan Kritis menghentikan rilis ke SIL/HIL hingga akar masalah ditutup dan diverifikasi ulang [S3, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kritis (risiko cedera/kerusakan mesin) sebagai masukan kerja. 2. Tentukan tindakan sementara (mitigasi) hanya untuk temuan Minor yang disetujui tertulis sebelum rilis. 3. Periksa ketercapaian (mengklasifikasikan temuan gagal uji ke tingkat kritis, mayor, minor, dan kosmetik) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan berhenti saat sinyal E-stop ditekan diklasifikasikan Kritis; label satuan yang kurang rapi pada grafik diklasifikasikan Kosmetik. Latihan: tentukan severity untuk overshoot 2% di atas spesifikasi pada aplikasi non-kritis (Indikator jawaban: pastikan mencakup kritis (risiko cedera/kerusakan mesin) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Membantu disiplin triase tim.</p>
  <h4>Keterkaitan</h4><p>Berintegrasi dengan pelaporan bug di repositori.</p>
  <h4>Kesalahan umum</h4><p>Menangani semua temuan dengan prioritas sama rata sehingga bug keselamatan tertunda.</p>
  </details>
  <details>
  <summary><h3>D. Uji keacakan terbatas (fuzzing/robustness input) sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan model controller terhadap masukan sensor yang aneh atau di luar batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji ketahanan untuk nilai `NaN`, lonjakan tajam, dan durasi sinyal macet.</p>
  <h4>Poin bahasan</h4><p>Injeksi input di luar jangkauan; lonjakan spike singkat; sinyal beku; pembalikan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip defensive modeling: keluaran controller wajib tetap berada pada batas aman meski input rusak [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat injeksi input di luar jangkauan sebagai masukan kerja. 2. Pastikan ada blok validator/clamp input di pintu masuk bus sensor controller agar kesalahan tidak menyebar ke dalam integrator. 3. Periksa ketercapaian (merancang uji ketahanan untuk nilai `nan`, lonjakan tajam, dan durasi sinyal macet) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sensor kecepatan tiba-tiba mengirim angka 9999 akibat gangguan kabel, blok validasi menahan nilai terakhir yang sah atau masuk mode aman. Latihan: sebutkan 2 uji input ekstrem untuk controller suhu (Indikator jawaban: pastikan mencakup injeksi input di luar jangkauan secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan praktis ringan tanpa alat formal proving berat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 50 dengan konsep fail-safe sensor Buku 48.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan input sensor selalu mulus dan berada dalam rentang kerja normal.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan verifikasi desktop sebelum menuju rig pengujian fisik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan checklist final sebelum kode/model keluar dari lingkungan komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi lima syarat kelulusan verifikasi desktop (MIL dan SIL).</p>
  <h4>Poin bahasan</h4><p>MIL lulus 100%; SIL back-to-back lulus; analisis statis bersih; RTM lengkap; paket serah terima siap.</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang keluar desktop: seluruh bukti tersimpan permanen dan terikat pada satu nomor versi baseline [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat mil lulus 100% sebagai masukan kerja. 2. Simpan snapshot laporan penutupan sebagai arsip permanen proyek agar mudah dirujuk jika muncul masalah di pengujian fisik. 3. Periksa ketercapaian (memverifikasi lima syarat kelulusan verifikasi desktop (mil dan sil)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh laporan MIL, SIL, dan RTM versi 1.0 dibundel menjadi satu arsip terverifikasi sebelum diserahkan ke tim HIL (Buku 56). Latihan: sebutkan 2 alasan mengapa uji fisik tidak boleh dimulai bila gerbang ini belum lulus (Indikator jawaban: pastikan mencakup mil lulus 100% secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup fase verifikasi desktop.</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan arsitektur menuju HIL/integrasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membawa kode yang masih gagal di SIL ke rig fisik dengan harapan 'nanti disesuaikan langsung di mesin'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Transisi dari MIL/SIL ke Pengujian Integrasi Fisik (Pengantar Menuju HIL)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan jembatan konseptual dari verifikasi desktop menuju pengujian perangkat keras nyata yang dibahas tuntas di Buku 56 dan Buku 68.</p>
  <details>
  <summary><h3>A. Perbedaan mendasar SIL, PIL, dan HIL secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi tiga tahap pengujian berjenjang setelah MIL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa yang dijalankan sebagai perangkat keras fisik dan apa yang tetap berupa simulasi pada tiap tahap.</p>
  <h4>Poin bahasan</h4><p>SIL (kode di PC); PIL (kode di prosesor target); HIL (ECU/PLC nyata terhubung ke simulator plant real-time).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan risiko menurun: MIL &rarr; SIL &rarr; PIL &rarr; HIL &rarr; Uji Mesin Penuh [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat sil (kode di pc) sebagai masukan kerja. 2. Jangan melompat langsung dari MIL ke uji mesin berdaya besar tanpa melewati pemeriksaan kode dan waktu eksekusi. 3. Periksa ketercapaian (menjelaskan apa yang dijalankan sebagai perangkat keras fisik dan apa yang tetap berupa simulasi pada tiap tahap) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada mesin robot industri, logika pergerakan diuji di MIL/SIL terlebih dahulu sebelum dikaitkan ke kartu I/O rig HIL (Buku 56). Latihan: sebutkan satu perbedaan kunci antara SIL dan PIL (Indikator jawaban: pastikan mencakup sil (kode di pc) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Hanya pemetaan konsep; implementasi HIL fisik dirujuk ke Buku 56 dan 68.</p>
  <h4>Keterkaitan</h4><p>Menegaskan posisi Buku 50 dalam rangkaian cabang Kontrol Mekatronika dan Robotika.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengujian di PC (SIL) sudah cukup membuktikan perilaku real-time pada prosesor tertanam.</p>
  </details>
  <details>
  <summary><h3>B. Menyiapkan model plant agar mampu berjalan real-time (ringkasan)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan model agar siap dieksekusi tepat waktu di simulator HIL pada tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi perubahan kunci agar model plant desktop kompatibel dengan eksekusi real-time.</p>
  <h4>Poin bahasan</h4><p>Penggunaan fixed-step solver; penghilangan loop aljabar; penyederhanaan dinamika terlalu cepat; determinisme waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat dasar real-time: waktu komputasi satu langkah model wajib lebih kecil dari periode langkah $\Delta t$ [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat penggunaan fixed-step solver sebagai masukan kerja. 2. Lakukan uji awal konversi plant ke fixed-step di desktop guna melihat apakah akurasi tetap terjaga sebelum diserahkan ke tim HIL. 3. Periksa ketercapaian (mengidentifikasi perubahan kunci agar model plant desktop kompatibel dengan eksekusi real-time) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model motor yang memakai solver variable-step di desktop wajib dikonfirmasi tetap stabil pada fixed-step $0{,}1\text{ ms}$ untuk rig HIL. Latihan: sebutkan 2 penyebab model plant gagal berjalan real-time (Indikator jawaban: pastikan mencakup penggunaan fixed-step solver secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur FPGA atau kartu I/O HIL.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali pemilihan solver Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan warning loop aljabar tetap ada hingga model ditolak saat dikompilasi ke sistem real-time.</p>
  </details>
  <details>
  <summary><h3>C. Mapping sinyal logika model ke pin I/O fisik target</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani antarmuka bus bersih pada model controller ke terminal listrik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel pemetaan sinyal model controller terhadap jenis sinyal I/O fisik (AI, AO, DI, DO, CAN).</p>
  <h4>Poin bahasan</h4><p>Nama sinyal model; satuan; rentang fisik; tipe I/O target; skala konversi; nilai fail-safe.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan 100% port masuk dan keluar controller memiliki pasangan kanal fisik atau pesan bus yang jelas [S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat nama sinyal model sebagai masukan kerja. 2. Jaga inti logika controller tetap murni dalam satuan SI; letakkan seluruh pemetaan pin dan skala pada lapisan wrapper I/O. 3. Periksa ketercapaian (membuat tabel pemetaan sinyal model controller terhadap jenis sinyal i/o fisik (ai, ao, di, do, can)) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal `vel_ref_mps` dipetakan ke output analog `AO-01` ($0\text{–}10\text{ V}$) dengan batas aman $0\text{ V}$ saat fault. Latihan: daftar 4 kolom wajib pada tabel pemetaan I/O (Indikator jawaban: pastikan mencakup nama sinyal model secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengkabelan fisik dan proteksi listrik panel berada di Buku 56 dan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Meneruskan antarmuka bus bersih dari Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nomor pin register mikrokontroler langsung ke dalam diagram blok algoritma kendali.</p>
  </details>
  <details>
  <summary><h3>D. Strategi penyelarasan data uji simulasi vs data uji mesin</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kembali skenario uji MIL/SIL untuk membandingkan langsung hasil mesin nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format rekaman data uji fisik agar dapat ditumpuk di atas grafik hasil simulasi.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi waktu pemicu (trigger); penyesuaian laju sampling; metrik galat sim-to-real.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih sim-to-real dihitung sebagai $e_{\text{s2r}}(t) = y_{\text{fisik}}(t) - y_{\text{sim}}(t)$ pada profil input identik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat sinkronisasi waktu pemicu (trigger) sebagai masukan kerja. 2. Gunakan perbedaan besar pada kurva sim-to-real untuk memperbarui parameter model plant (kembali ke Bab 10). 3. Periksa ketercapaian (menyusun format rekaman data uji fisik agar dapat ditumpuk di atas grafik hasil simulasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah uji mesin nyata menunjukkan waktu naik 20% lebih lambat, tim memperbarui koefisien gesekan di model plant untuk siklus perbaikan berikutnya. Latihan: sebutkan manfaat umpan balik data fisik ke model (Indikator jawaban: pastikan mencakup sinkronisasi waktu pemicu (trigger) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup lingkaran penuh V-Model Bab 2.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke validasi model Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan model MBD usang di arsip setelah prototipe mesin pertama berhasil berjalan.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan integrasi ke Buku 56 dan Buku 68</h3></summary>
  <p><strong>Catatan:</strong> Menutup batas transisi dengan peta lanjutan yang jelas bagi pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik lanjutan yang dipelajari pada buku tetangga di cabang ini.</p>
  <h4>Poin bahasan</h4><p>Hardware-in-the-Loop (HIL) dan pengujian integrasi (Buku 56 dan Buku 68); pemrograman embedded detail (Buku 59–67).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur belajar seri: Buku 50 (MBD, MIL/SIL) &rarr; Buku 56/68 (HIL &amp; pengujian integrasi) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat hardware-in-the-loop (hil) dan pengujian integrasi (buku 56 dan buku 68) sebagai masukan kerja. 2. Gunakan arsip model dan RTM yang sudah rapi dari Buku 50 sebagai bahan baku langsung saat membuka proyek rig HIL. 3. Periksa ketercapaian (mengidentifikasi topik lanjutan yang dipelajari pada buku tetangga di cabang ini) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim yang telah menuntaskan MIL/SIL sesuai Buku 50 dapat langsung masuk ke pengujian injeksi fault listrik di rig HIL Buku 56. Latihan: sebutkan dua aset dari Buku 50 yang langsung dipakai di Buku 56 (Indikator jawaban: pastikan mencakup hardware-in-the-loop (hil) dan pengujian integrasi (buku 56 dan buku 68) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjaga kesinambungan seri tanpa tumpang tindih.</p>
  <h4>Keterkaitan</h4><p>Menuju evaluasi kritis batasan MBD pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengulang pembuatan arsitektur pengujian dari nol ketika berpindah ke tahap integrasi fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Batasan, Risiko, dan Kegagalan Umum Model-Based Design</h2></summary>

<p><strong>Catatan:</strong> Bab ini menilai secara jujur di mana MBD dapat gagal memberikan manfaat dan cara memitigasi risiko utamanya.</p>
  <details>
  <summary><h3>A. Garbage In, Garbage Out: bahaya model plant tidak akurat</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa simulasi sempurna di atas model keliru menghasilkan desain gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi gejala ketidakcocokan antara prediksi simulasi dan kenyataan lapangan.</p>
  <h4>Poin bahasan</h4><p>Asumsi fisika meleset; parameter katalog tidak sesuai nyata; mengabaikan gesekan atau kelenturan struktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko terbesar MBD adalah keyakinan semu dari grafik simulasi yang halus tetapi tidak tervalidasi [S1, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat asumsi fisika meleset sebagai masukan kerja. 2. Wajibkan selalu validasi eksperimen (Bab 10) minimal pada satu prototipe awal sebelum membekukan parameter kendali akhir. 3. Periksa ketercapaian (mengidentifikasi gejala ketidakcocokan antara prediksi simulasi dan kenyataan lapangan) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model lengan robot yang diasumsikan kaku meleset jauh di pabrik karena gearbox memiliki kelenturan dan backlash signifikan. Latihan: sebutkan dua cara mendeteksi model plant yang terlalu optimistis (Indikator jawaban: pastikan mencakup asumsi fisika meleset secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menekankan sikap rekayasa kritis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke validasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui desain akhir produksi murni berdasarkan simulasi tanpa pernah menguji sampel fisik.</p>
  </details>
  <details>
  <summary><h3>B. Kompleksitas berlebih dan model bloat (over-modeling)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembengkakan waktu simulasi dan perawatan akibat memasukkan detail tak relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tanda model yang terlalu rumit dibanding tujuan keputusannya.</p>
  <h4>Poin bahasan</h4><p>Waktu simulasi terlalu lama; ratusan parameter tak terukur; sulit di-debug oleh insinyur baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip parsimoni: tambahkan kompleksitas hanya bila terbukti mengubah keputusan desain secara bermakna [S4, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat waktu simulasi terlalu lama sebagai masukan kerja. 2. Tinjau ulang setiap blok detail dan tanyakan: 'jika blok ini disederhanakan, apakah keputusan memilih motor atau gain berubah?'. 3. Periksa ketercapaian (mengenali tanda model yang terlalu rumit dibanding tujuan keputusannya) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memodelkan dinamika thermal internal kabel untuk uji logika start-stop konveyor hanya memperlambat simulasi tanpa nilai tambah. Latihan: sebutkan dua indikator model mulai mengalami over-modeling (Indikator jawaban: pastikan mencakup waktu simulasi terlalu lama secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Sejalan dengan abstraksi pada Bab 4E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan kerapian Bab 5F.</p>
  <h4>Kesalahan umum</h4><p>Berusaha membuat 'kembaran digital sempurna' sejak hari pertama proyek.</p>
  </details>
  <details>
  <summary><h3>C. Beban kurva belajar, lisensi alat, dan ketergantungan vendor</h3></summary>
  <p><strong>Catatan:</strong> Memahami tantangan organisasi dan biaya saat tim baru mulai mengadopsi MBD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi risiko ketergantungan alat (vendor lock-in) dan strategi mitigasinya.</p>
  <h4>Poin bahasan</h4><p>Biaya perangkat lunak dan pelatihan; waktu adopsi awal; kebutuhan format pertukaran netral (FMI, teks, PDF).</p>
  <h4>Definisi &amp; notasi</h4><p>Mitigasi vendor lock-in: simpan spesifikasi, parameter, dan skrip uji dalam format terbuka serta gunakan standar pertukaran seperti FMI [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat biaya perangkat lunak dan pelatihan sebagai masukan kerja. 2. Mulai adopsi MBD dari satu proyek percontohan (pilot project) berukuran kecil–menengah sebelum menggulirkannya ke seluruh pabrik. 3. Periksa ketercapaian (mengevaluasi risiko ketergantungan alat (vendor lock-in) dan strategi mitigasinya) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan tabel parameter pada berkas teks/JSON dan laporan RTM pada CSV membuat pengetahuan proyek tetap aman meski alat berubah. Latihan: sebutkan satu risiko bila seluruh logika bisnis terkunci pada format biner tertutup (Indikator jawaban: pastikan mencakup biaya perangkat lunak dan pelatihan secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pandangan strategis netral vendor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keputusan kelayakan pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Memulai proyek kritis berdeadline ketat sekaligus sebagai proyek belajar pertama MBD.</p>
  </details>
  <details>
  <summary><h3>D. Kesenjangan antara tim model dan tim perangkat keras/produksi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah isolasi ketika insinyur simulasi dan teknisi lapangan tidak saling berkomunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga langkah sederhana agar model tetap relevan bagi tim mekanik dan teknisi.</p>
  <h4>Poin bahasan</h4><p>Bahasa bersama antar-disiplin; tinjauan model berbasis skenario nyata; umpan balik cepat dari lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolaborasi efektif terjadi saat temuan di bengkel segera dicatat sebagai kasus uji baru pada harness MIL [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat bahasa bersama antar-disiplin sebagai masukan kerja. 2. Undang perwakilan tim operasi atau teknisi lapangan dalam tinjauan kasus uji kegagalan (fault test) di Bab 11B. 3. Periksa ketercapaian (menerapkan tiga langkah sederhana agar model tetap relevan bagi tim mekanik dan teknisi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi lapangan mengingatkan bahwa operator sering menekan tombol start-stop berulang dengan cepat; tim langsung menambahkan uji ketahanan tersebut ke MIL. Latihan: sebutkan dua manfaat melibatkan teknisi dalam tinjauan model (Indikator jawaban: pastikan mencakup bahasa bersama antar-disiplin secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Melengkapi tata kelola tim pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengarah pada studi kasus nyata Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tim MBD bekerja tertutup lalu melempar berkas kode jadi ke tim lapangan di akhir proyek.</p>
  </details>
  <details>
  <summary><h3>E. Strategi keluar aman saat MBD tidak memadai</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui cara menggabungkan kekuatan MBD dengan pengujian eksperimen langsung secara pragmatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan suatu bagian sistem lebih tepat diselesaikan dengan uji bangku langsung dibanding simulasi.</p>
  <h4>Poin bahasan</h4><p>Fenomena sulit dimodelkan (gesekan kompleks, fluida dua fasa acak, keausan tak terduga); pendekatan hibrida.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pragmatis: simulasikan bagian yang dipahami baik, uji langsung bagian yang ketidakpastian fisiknya tinggi [S1, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat fenomena sulit dimodelkan (gesekan kompleks, fluida dua fasa acak, keausan tak terduga) sebagai masukan kerja. 2. Dokumentasikan komponen mana yang diverifikasi melalui simulasi dan mana yang wajib melalui uji fisik eksperimen. 3. Periksa ketercapaian (menentukan kapan suatu bagian sistem lebih tepat diselesaikan dengan uji bangku langsung dibanding simulasi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: algoritma urutan gerak konveyor diverifikasi penuh lewat MIL/SIL, sedangkan gaya gesek karet pada paket lembap ditentukan lewat uji bangku fisik. Latihan: pilih satu contoh sistem yang lebih cocok memakai pendekatan hibrida (Indikator jawaban: pastikan mencakup fenomena sulit dimodelkan (gesekan kompleks, fluida dua fasa acak, keausan tak terduga) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan risiko secara seimbang.</p>
  <h4>Keterkaitan</h4><p>Membuka studi kasus terpadu Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menunda eksperimen fisik selama berbulan-bulan demi mencari persamaan teoretis yang mustahil akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 1: MBD Penggerak Pintu Otomatis (Spesifikasi ke MIL)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan Bab 1 hingga Bab 11 secara utuh pada sistem pintu geser otomatis bermotor yang memiliki batas gaya jepit keselamatan.</p>
  <details>
  <summary><h3>A. Perumusan kebutuhan terukur dan batas keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kebutuhan umum pintu otomatis menjadi spesifikasi kuantitatif ber-ID unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis daftar kebutuhan fungsional, kinerja, dan keselamatan untuk pintu bermotor $m = 40\text{ kg}$.</p>
  <h4>Poin bahasan</h4><p>Kecepatan nominal $v_{\max} = 0{,}5\text{ m/s}$; batas gaya dorong $F_{\max} = 150\text{ N}$; energi kinetik maks saat operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik: $E_k = \frac{1}{2} m v^2 = 0{,}5 \times 40 \times 0{,}5^2 = 5{,}0\text{ J}$ [S3, S5].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kecepatan nominal $v_{\max} = 0{,}5\text{ m/s}$ sebagai masukan kerja. 2. Tulis minimal empat ID kebutuhan (`REQ-F-01` buka/tutup otomatis, `REQ-P-01` $v_{\max} \le 0{,}5\text{ m/s}$, `REQ-S-01` batas gaya $150\text{ N}$, `REQ-S-02` balik arah saat halangan). 3. Periksa ketercapaian (menulis daftar kebutuhan fungsional, kinerja, dan keselamatan untuk pintu bermotor $m = 40\text{ kg}$) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila `REQ-S-02` mewajibkan deteksi halangan dalam waktu kurang dari 0,1 s, maka skrip uji MIL akan menyuntikkan lonjakan beban gaya pada $t = 3\text{ s}$. Latihan: hitung energi kinetik jika kecepatan dinaikkan menjadi $0{,}8\text{ m/s}$ (kunci: $12{,}8\text{ J}$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus rekayasa ilustratif netral vendor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3A–C.</p>
  <h4>Kesalahan umum</h4><p>Menulis spesifikasi tanpa batas kecepatan atau kriteria deteksi halangan yang terukur.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan plant mekanik pintu dan motor penggerak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun subsistem plant pintu geser dengan massa, gesekan rel, dan batas torsi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai persamaan gerak pintu ke diagram blok dengan blok saturasi gaya.</p>
  <h4>Poin bahasan</h4><p>Massa daun pintu $40\text{ kg}$; gesekan viskos rel; kopling sabuk/ulir; batas gaya dorong maksimum $150\text{ N}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan: $m\ddot{x} + c\dot{x} = F_{\text{motor}} - F_{\text{halangan}}$, dengan $|F_{\text{motor}}| \le 150\text{ N}$ dan konstanta penggerak $K_f = 30\text{ N/A}$ sehingga arus maksimum ekuivalen $I_{\text{limit}} = F_{\text{max}} / K_f = 5{,}0\text{ A}$ [S5, Bab 4; S8, Bab 9].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat massa daun pintu $40\text{ kg}$ sebagai masukan kerja. 2. Pisahkan blok plant fisik dari blok sensor posisi dan limit switch agar siap menerima uji kegagalan. 3. Periksa ketercapaian (merangkai persamaan gerak pintu ke diagram blok dengan blok saturasi gaya) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batas gaya $150\text{ N}$ ($K_f = 30\text{ N/A} \implies I_{\text{limit}} = 5{,}0\text{ A}$), pulsa halangan $F_{\text{halangan}} = 200\text{ N}$ selama $0{,}3\text{ s}$ memicu saturasi gaya dan lonjakan arus di atas ambang. Latihan: hitung $I_{\text{limit}}$ bila batas gaya dinaikkan ke $180\text{ N}$ dengan $K_f = 30\text{ N/A}$ (Kunci: $6{,}0\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Model 1-DOF sederhana tanpa kelenturan sabuk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4A, 4B, dan 4D.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan pintu bergerak tanpa gesekan dan tanpa batas gaya maksimum motor.</p>
  </details>
  <details>
  <summary><h3>C. Desain arsitektur controller: FSM + pengendali kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan mode operasi pintu dari hukum kendali kecepatan gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lima state utama FSM (`CLOSED`, `OPENING`, `OPEN`, `CLOSING`, `REVERSE`) beserta kondisi transisi.</p>
  <h4>Poin bahasan</h4><p>Kondisi buka dari sensor gerak; batas ujung limit switch; deteksi arus berlebih (halangan) memicu `REVERSE`.</p>
  <h4>Definisi &amp; notasi</h4><p>Guard transisi keselamatan: jika `state == CLOSING && current_A >= 5.0` (berasal dari $I_{\text{limit}} = 150\text{ N} / 30\text{ N/A} = 5{,}0\text{ A}$), segera pindah ke `REVERSE` [S6, Bab 3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat kondisi buka dari sensor gerak sebagai masukan kerja. 2. Pastikan aksi masuk ke state `REVERSE` mereset integrator kecepatan agar pintu segera mundur halus tanpa tersendat. 3. Periksa ketercapaian (merancang lima state utama fsm (`closed`, `opening`, `open`, `closing`, `reverse`) beserta kondisi transisi) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pintu hampir menutup dan arus motor menyentuh $5{,}2\text{ A}$ ($\ge 5{,}0\text{ A}$), guard FSM memicu `REVERSE` untuk membuka penuh. Latihan: sebutkan kondisi transisi aman dari `OPEN` kembali ke `CLOSING` (Kunci: timer jeda terbuka habis dan sinyal sensor halangan/gerak tidak aktif).</p>
  <h4>Batas Cakupan</h4><p>Logika sederhana untuk kejelasan studi kasus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 6A–C.</p>
  <h4>Kesalahan umum</h4><p>Membuat transisi balik arah tanpa mereset akumulator integral kendali.</p>
  </details>
  <details>
  <summary><h3>D. Pelaksanaan rangkaian uji MIL dan evaluasi RTM</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan seluruh kebutuhan `REQ` pintu otomatis lulus di simulasi desktop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan kasus uji normal, batas kecepatan, dan injeksi halangan serta merekam status RTM.</p>
  <h4>Poin bahasan</h4><p>Skenario uji buka/tutup penuh; uji halangan tengah jalan; uji putus sensor gerak; uji batas kecepatan sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan RTM target: 100% kebutuhan terhubung ke pernyataan assertion boolean otomatis [S3, S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat skenario uji buka/tutup penuh sebagai masukan kerja. 2. Catat hasil `PASS/FAIL`, nilai puncak energi kinetik, dan waktu tanggap balik arah ke tabel RTM. 3. Periksa ketercapaian (menjalankan kasus uji normal, batas kecepatan, dan injeksi halangan serta merekam status rtm) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: skenario halangan menunjukkan pintu berhenti dan berbalik arah dalam $0{,}08\text{ s}$ dengan gaya puncak $148\text{ N}$ (LULUS `REQ-S-01` dan `REQ-S-02`). Latihan: sebutkan 1 kasus uji batas yang wajib ditambahkan untuk limit switch (Indikator jawaban: pastikan mencakup skenario uji buka/tutup penuh secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Penutupan MIL untuk kasus pintu otomatis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kelanjutan menuju kasus kedua Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa keberhasilan pintu hanya lewat animasi visual tanpa mengecek puncak gaya jepit.</p>
  </details>
  <details>
  <summary><h3>E. Pembelajaran utama dan catatan batas untuk prototipe fisik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum apa yang sudah terbuktikan oleh MIL dan apa yang masih wajib diuji di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tiga item verifikasi fisik wajib pasca-MIL pada pintu otomatis.</p>
  <h4>Poin bahasan</h4><p>Validasi gesekan rel nyata saat dingin/berdebu; uji akurasi sensor arus; uji durabilitas sabuk dan limit switch.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bukti: MIL membuktikan logika benar di atas model ideal; uji fisik memvalidasi keselamatan mekanis akhir [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat validasi gesekan rel nyata saat dingin/berdebu sebagai masukan kerja. 2. Sertakan catatan batas ini pada laporan rilis agar tim uji mekanik langsung memfokuskan pengujian di lapangan. 3. Periksa ketercapaian (menyusun tiga item verifikasi fisik wajib pasca-mil pada pintu otomatis) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila gesekan rel naik drastis akibat debu, ambang arus deteksi halangan perlu disetel ulang di lapangan agar pintu tidak membalik sendiri. Latihan: sebutkan satu parameter yang paling berisiko berubah saat pintu dipasang di luar ruangan (Indikator jawaban: pastikan mencakup validasi gesekan rel nyata saat dingin/berdebu secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke Studi Kasus 2 (Bab 20) yang mencakup SIL dan code generation.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelulusan MIL langsung menggantikan pengujian keselamatan fisik pintu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus 2: Integrasi Konveyor Cerdas hingga SIL dan Kesiapan Uji</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merampungkan seluruh siklus MBD hingga pembangkitan kode otomatis, uji back-to-back SIL, dan daftar periksa kompetensi akhir buku.</p>
  <details>
  <summary><h3>A. Spesifikasi waktu henti darurat dan sinkronisasi konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat kinerja pengereman dan ketertelusuran kebutuhan sistem konveyor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung waktu henti ($t_{\text{stop}}$) dan jarak henti ($s_{\text{stop}}$) dari kecepatan awal dan perlambatan konstan.</p>
  <h4>Poin bahasan</h4><p>Kecepatan kerja $v = 0{,}8\text{ m/s}$; perlambatan pengereman $a = -2{,}0\text{ m/s}^2$; periode sampling $T_s = 10\text{ ms}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kinematika dasar: $t_{\text{stop}} = v / |a| = 0{,}8 / 2{,}0 = 0{,}40\text{ s}$; jarak henti murni $s_{\text{stop}} = v^2 / (2|a|) = 0{,}64 / 4{,}0 = 0{,}160\text{ m} = 160{,}0\text{ mm}$ [S5, Bab 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan kecepatan maksimum $v$ dan perlambatan pengereman $a$ konveyor. 2. Hitung $s_{\text{total}} = s_{\text{stop}} + v \cdot t_{\text{delay}}$ termasuk tunda sensor dan sampling. 3. Daftarkan batas jarak henti aman (misal $\le 180\text{ mm}$) sebagai ID kebutuhan `REQ-S-10` di RTM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan tunda deteksi $10\text{ ms}$, tambahan jarak luncur adalah $0{,}8 \times 0{,}01 = 8{,}0\text{ mm}$ sehingga total $168{,}0\text{ mm}$ (lulus $\le 180\text{ mm}$). Latihan: hitung jarak henti total jika tunda deteksi naik ke $40\text{ ms}$ (Kunci: $160{,}0 + 32{,}0 = 192{,}0\text{ mm}$, gagal batas $180\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif netral vendor.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3A, 7A, dan 8B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan jarak luncur akibat tunda komunikasi saat menghitung batas henti aman.</p>
  </details>
  <details>
  <summary><h3>B. Pembangkitan kode C diskrit dari model controller konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip code generation bersih dari subsistem controller yang telah lulus MIL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa tiga syarat pra-generate dan memverifikasi struktur antarmuka fungsi C.</p>
  <h4>Poin bahasan</h4><p>Tipe data `float32` eksplisit; tanpa alokasi memori dinamis; bus input/output rapi; komentar keterlacakan aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola eksekusi periodik: `ConvCtrl_Init()` sekali saat start, lalu `ConvCtrl_Step(&in, &out)` setiap $10\text{ ms}$ [S1, S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat tipe data `float32` eksplisit sebagai masukan kerja. 2. Arsipkan laporan penggunaan RAM/stack dan checksum berkas kode hasil generate bersama baseline model. 3. Periksa ketercapaian (memeriksa tiga syarat pra-generate dan memverifikasi struktur antarmuka fungsi c) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: parameter batas perlambatan disimpan sebagai konstanta kalibrasi terpisah agar mudah diubah tanpa mengedit logika FSM. Latihan: sebutkan alasan mengapa tidak boleh mengedit file `ConvCtrl.c` secara manual (Indikator jawaban: pastikan mencakup tipe data `float32` eksplisit secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Pengantar siap-pakai tanpa mengikat ke sintaks satu vendor tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 13A–E secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tipe data campuran `double` dan `int` tanpa konversi eksplisit.</p>
  </details>
  <details>
  <summary><h3>C. Uji back-to-back MIL vs SIL dan analisis statis kode</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesetaraan perilaku antara model konveyor dan kode C terkompilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan seluruh suite skenario konveyor pada mode SIL dan mengevaluasi selisih sinyal.</p>
  <h4>Poin bahasan</h4><p>Uji start-up, perubahan beban, E-stop, dan sensor macet; toleransi kesetaraan kecepatan $\varepsilon = 0{,}002\text{ m/s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil lulus jika $\max |v_{\text{MIL}} - v_{\text{SIL}}| \le 0{,}002\text{ m/s}$ dan analisis statis bebas temuan kritis [S7].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat uji start-up, perubahan beban, e-stop, dan sensor macet sebagai masukan kerja. 2. Tinjau setiap peringatan kompilator dan pastikan seluruh skenario uji otomatis mencatat status `PASS` pada tabel RTM. 3. Periksa ketercapaian (menjalankan seluruh suite skenario konveyor pada mode sil dan mengevaluasi selisih sinyal) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih maksimum kecepatan akibat pembulatan `float32` tercatat $0{,}0003\text{ m/s}$, jauh di bawah batas $0{,}002\text{ m/s}$ sehingga SIL dinyatakan LULUS. Latihan: apa tindakan pertama jika selisih tiba-tiba melompat ke $0{,}05\text{ m/s}$? (Indikator jawaban: pastikan mencakup uji start-up, perubahan beban, e-stop, dan sensor macet secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menutup verifikasi desktop sebelum perangkat keras target.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 12A–D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjalankan uji start-up normal pada SIL dan melewatkan uji E-stop.</p>
  </details>
  <details>
  <summary><h3>D. Tabel pemetaan I/O dan serah terima ke tahap HIL (Buku 56)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan seluruh dokumentasi transisi bagi tim integrasi perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan paket rilis konveyor yang siap memasuki pengujian HIL.</p>
  <h4>Poin bahasan</h4><p>Tabel pemetaan sinyal (`v_cmd_mps`, `e_stop`, `fault_flag`); berkas kode C; model card; laporan MIL/SIL; RTM lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh 100% port model memiliki pasangan kanal I/O fisik/bus dengan nilai fail-safe eksplisit [S2, S8].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat tabel pemetaan sinyal (`v_cmd_mps`, `e_stop`, `fault_flag`) sebagai masukan kerja. 2. Lakukan uji buka ulang paket di folder bersih sebelum diserahkan kepada tim pengujian rig HIL. 3. Periksa ketercapaian (menyusun ringkasan paket rilis konveyor yang siap memasuki pengujian hil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal `e_stop` dipetakan ke input digital berlogika NC (`DI-01`) sehingga kabel putus otomatis memicu pengereman aman. Latihan: sebutkan 3 dokumen wajib pada paket serah terima (Indikator jawaban: pastikan mencakup tabel pemetaan sinyal (`v_cmd_mps`, `e_stop`, `fault_flag`) secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menjaga pagar tegas Buku 50 terhadap Buku 56 dan Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 15F dan Bab 17C–E.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan file kode tanpa tabel pemetaan satuan dan nilai default aman.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi risiko tersisa dan rencana uji bangku fisik</h3></summary>
  <p><strong>Catatan:</strong> Mencatat asumsi simulasi yang wajib dikonfirmasi pada konveyor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar risiko sim-to-real paling kritis pada mesin konveyor.</p>
  <h4>Poin bahasan</h4><p>Selip sabuk saat paket basah; variasi tegangan catu daya; latensi aktual jaringan bus; panas motor saat start-stop padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar risiko terbuka: setiap asumsi utama model plant dipasangkan dengan satu uji fisik verifikasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat selip sabuk saat paket basah sebagai masukan kerja. 2. Jadwalkan uji langkah fisik pertama pada kecepatan rendah (25%) sebelum menaikkan ke 100% kecepatan produksi. 3. Periksa ketercapaian (menyusun daftar risiko sim-to-real paling kritis pada mesin konveyor) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji awal tanpa beban pada 0,12 m/s memastikan arah motor, encoder, dan E-stop benar sebelum beban penuh dipasang. Latihan: sebutkan satu parameter yang paling mungkin berbeda dari simulasi saat pengujian basah (Indikator jawaban: pastikan mencakup selip sabuk saat paket basah secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Menggabungkan kejujuran batas MBD dari Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 50 ke praktik pengujian mesin nyata.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan konveyor baru pada 100% kecepatan produksi saat uji perdana.</p>
  </details>
  <details>
  <summary><h3>F. Checklist kompetensi akhir pembaca Buku 50</h3></summary>
  <p><strong>Catatan:</strong> Memberikan evaluasi diri menyeluruh atas penguasaan 20 bab Model-Based Design.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi delapan kompetensi inti MBD dari spesifikasi hingga SIL.</p>
  <h4>Poin bahasan</h4><p>Menulis kebutuhan terukur & RTM; memodelkan plant multidomain; memilih solver stabil; memisahkan controller/FSM; diskritisasi & ZOH; validasi data nyata; eksekusi MIL/SIL & codegen; kesadaran batas & transisi ke HIL.</p>
  <h4>Definisi &amp; notasi</h4><p>Target akhir: mampu memimpin satu siklus MBD terverifikasi penuh untuk subsistem mesin cerdas tanpa cacat prosedural kritis [S1, S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dan catat menulis kebutuhan terukur & rtm sebagai masukan kerja. 2. Gunakan daftar centang ini untuk meninjau proyek percontohan pertama tim Anda secara menyeluruh. 3. Periksa ketercapaian (memverifikasi delapan kompetensi inti mbd dari spesifikasi hingga sil) sebelum meneruskan ke tahap terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur pemula merampungkan satu modul penggerak 1-sumbu lengkap dari kebutuhan `REQ` hingga laporan back-to-back SIL. Latihan: identifikasi dua kompetensi yang paling perlu ditingkatkan di tim Anda saat ini (Indikator jawaban: pastikan mencakup menulis kebutuhan terukur & rtm secara terukur dan spesifik).</p>
  <h4>Batas Cakupan</h4><p>Penutup sintesis tanpa mengulang isi panjang bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 50 dan mengarahkan pembaca ke buku lanjutan dalam rumpun Sistem Mekatronika dan Integrasi Mesin Cerdas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menguasai satu perangkat lunak visual otomatis berarti sudah memahami disiplin rekayasa MBD.</p>
  </details>
</details>
