<h1>Uji Sebelum Terbang: Verifikasi Firmware dan Rilis Sistem Tertanam</h1>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN &middot; <strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika &middot; <strong>Rumpun:</strong> Sistem Tertanam dan Mikrokontroler &middot; <strong>Buku:</strong> 68</p>
<p><strong>Deskripsi singkat:</strong> Blueprint produksi ebook ini membahas rekayasa verifikasi, pengujian otomatis, dan rilis firmware sistem tertanam secara menyeluruh: perbedaan verifikasi vs validasi, model V-shape dan RTM, implikasi keselamatan fungsional (IEC 61508-3), analisis statis dan MISRA C, unit testing C di PC host (Unity, Ceedling, CMock), cakupan kode (statement, branch, MC/DC), pengujian integrasi di papan target dan timing nyata, simulasi MIL/SIL/PIL dan Hardware-in-the-Loop (HIL) pengantar, otomasi CI firmware dan reproducible builds, Semantic Versioning 2.0.0, release checklist dan dual-bank OTA rollback, pelacakan isu lapangan dan regresi otomatis, fuzz testing &amp; sanitizer, uji produksi massal (EoL/BIST), dokumentasi Docs-as-Code, serta studi kasus end-to-end hingga rilis v1.0.0 dan hotfix v1.0.1.</p>
<p><strong>Target pembaca:</strong> Mahasiswa teknik mesin/mekatronika/elektro, pengembang firmware profesional, dan pimpinan teknis tim sistem tertanam.</p>
<p><strong>Prasyarat:</strong> Pemrograman C tertanam serta dasar interupsi/RTOS dan penggunaan papan pengembangan (Buku 63–65).</p>
<p><strong>Struktur:</strong> 18 bab &middot; 91 subbab (Bab 1 memiliki 6 subbab; Bab 2–18 masing-masing 5 subbab).</p>
<details>
<summary><h2>Daftar Bab Buku 68</h2></summary>
<ol>
<li>Bab 1: Peta Verifikasi Firmware dan Batas Cakupan</li>
<li>Bab 2: Analisis Statis, Peringatan Kompiler, dan Kode Aman</li>
<li>Bab 3: Unit Testing Kode C Tertanam dengan Unity</li>
<li>Bab 4: Otomasi Build Uji dan Mocking Perangkat Keras (Ceedling &amp; CMock)</li>
<li>Bab 5: Cakupan Kode: Statement, Branch, dan MC/DC</li>
<li>Bab 6: Pengujian Integrasi pada Papan Target (On-Target Testing)</li>
<li>Bab 7: Simulasi Model: MIL, SIL, dan PIL</li>
<li>Bab 8: Hardware-in-the-Loop (HIL) Pengantar untuk Kontrol &amp; Mekatronika</li>
<li>Bab 9: Otomasi Continuous Integration (CI) untuk Firmware</li>
<li>Bab 10: Versioning Firmware dan Semantic Versioning (SemVer 2.0.0)</li>
<li>Bab 11: Release Checklist, Integritas Biner, dan Pembaruan Aman (OTA)</li>
<li>Bab 12: Uji Regresi dan Pelacakan Isu Lapangan (Field Issue Tracking)</li>
<li>Bab 13: Fuzz Testing dan Pengujian Ketahanan Protokol</li>
<li>Bab 14: Pengujian Produksi Massal (End-of-Line / EoL Test)</li>
<li>Bab 15: Dokumentasi Verifikasi, Audit Trail, dan Keterlacakan</li>
<li>Bab 16: Studi Kasus End-to-End: Dari Commit Pertama hingga Rilis v1.0.0</li>
<li>Bab 17: Salah Tafsir Lazim dalam Verifikasi &amp; Rilis Firmware</li>
<li>Bab 18: Sintesis Rumpun Sistem Tertanam dan Arah Lanjutan</li>
</ol>
</details>
<details>
<summary><h2>Bab 1: Peta Verifikasi Firmware dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab 1 menetapkan perbedaan verifikasi versus validasi, memosisikan model V-shape pada sistem tertanam, dan menjaga batas cakupan terhadap Buku 63–65.</p>
  <details>
  <summary><h3>A. Verifikasi vs validasi pada sistem tertanam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertanyaan 'apakah firmware dibangun dengan benar?' dari 'apakah firmware yang dibangun tepat untuk kebutuhan pengguna?'. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1A, pembaca dapat memetakan setiap jenis uji (unit, integrasi, HIL, uji lapangan) ke kolom verifikasi atau validasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi: pemeriksaan terhadap spesifikasi teknis (static analysis, unit test, coverage, integrasi).</li>
    <li>Validasi: pembuktian kesesuaian perilaku sistem terhadap kebutuhan operasional nyata di lingkungan target.</li>
    <li>Prinsip pencegahan: bug yang tertangkap di meja pengembang (unit test) jauh lebih murah diperbaiki dibanding bug pasca-rilis di lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi: kesesuaian produk terhadap spesifikasi desain. Validasi: kesesuaian produk terhadap kebutuhan pengguna akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh persyaratan fungsional dan keselamatan. 2. Petakan tiap persyaratan ke metode uji verifikasi (host/target) dan uji validasi (HIL/lapangan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan fungsi kontrol PID menghitung keluaran tepat sesuai persamaan = verifikasi; membuktikan suhu oven tetap stabil pada beban pintu terbuka di pabrik = validasi. Latihan: masuk kategori mana uji batas tegangan baterai di ruang uji lingkungan? Jawab: validasi sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1A: konsep dasar V&amp;V; detail klasifikasi SIL berada di domain keselamatan fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka kerangka mutu seluruh Buku 68.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan pengujian selesai hanya karena kode lolos kompilasi tanpa memvalidasi skenario operasional nyata. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Model V-shape: keterlacakan persyaratan ke pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pasangan simetris antara tahap desain (kiri V) dan tahap pengujian (kanan V). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1B, pembaca dapat membuat matriks keterlacakan sederhana (Requirement Traceability Matrix / RTM) untuk modul firmware.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kiri: Persyaratan Sistem → Arsitektur → Desain Modul → Kode Sumber.</li>
    <li>Sisi kanan: Unit Test ↔ Desain Modul; Integrasi ↔ Arsitektur; Sistem/HIL ↔ Persyaratan Sistem.</li>
    <li>Setiap persyaratan wajib memiliki minimal satu kasus uji yang dapat ditelusuri (ID unik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>RTM (Requirement Traceability Matrix): tabel penghubung ID persyaratan terhadap ID desain dan ID kasus uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri ID unik tiap persyaratan (mis. REQ-01). 2. Kaitkan setiap kasus uji (TEST-01) ke ID persyaratan. 3. Pastikan tidak ada persyaratan tanpa pengujian (gap = 0%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: REQ-TEMP-01 (matikan pemanas bila suhu &gt; 95 °C) ditautkan ke TEST-UNIT-04 (uji batas 94,9 / 95,0 / 95,1 °C) dan TEST-HIL-02. Latihan: apa risiko jika 3 persyaratan tak memiliki kasus uji pada RTM? Jawab: celah verifikasi — fitur tersebut bisa gagal diam-diam di rilis akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1B: model V ringkas untuk firmware tertanam; bukan manajemen proyek waterfall penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 1A; menjadi fondasi Bab 2–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kasus uji acak tanpa menautkannya kembali ke persyaratan sistem yang ingin dibuktikan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 68 dalam rumpun Sistem Tertanam dan Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan terhadap Buku 63 (interupsi/RTA), Buku 64 (RTOS), Buku 65 (papan/debug), dan buku keselamatan fungsional. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1C, pembaca dapat membedakan fokus pengujian/rilis Buku 68 dari buku tetangga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus Buku 68: static analysis, unit test C (Unity/CMock), host vs target testing, coverage, SIL/PIL/HIL pengantar, CI firmware, SemVer, release checklist, regresi, dan field issue tracking.</li>
    <li>Keterkaitan: menerima dasar determinisme dari Buku 63, pola konkurensi dari Buku 64, dan alat ukur/probe dari Buku 65.</li>
    <li>Batas terhadap klasifikasi SIL formal: perhitungan PFD/PFH IEC 61508 hanya disinggung implikasinya bagi rigor pengujian firmware.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas seri: disiplin desain (63–65) → disiplin verifikasi, rilis, dan perawatan (68).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Buku 68 sebagai gerbang mutu akhir sebelum firmware didistribusikan ke perangkat produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cara memasang probe SWD = Buku 65; cara menulis tes otomatis fungsi driver SPI dengan mock di CI = Buku 68. Latihan: ke buku mana topik Semantic Versioning dan rollback OTA diarahkan? Jawab: Buku 68.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1C: peta cakupan seri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga seluruh Bab 2–18 bebas tumpang tindih.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang panduan lengkap dasar RTOS atau tata letak breadboard di dalam bab pengujian. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Piramida pengujian firmware: rasio host, target, dan HIL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proporsi ideal pengujian cepat di komputer host dibanding pengujian mahal di papan target dan HIL. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1D, pembaca dapat merancang strategi pengujian berjenjang yang cepat sekaligus realistis terhadap perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis bawah (terbanyak, tercepat): Unit test di PC host (Unity/Ceedling) untuk logika murni, parser, state machine.</li>
    <li>Lapis tengah: Uji integrasi pada papan target nyata (hardware-in-the-loop ringan / target test) untuk driver, timing, dan periferal.</li>
    <li>Lapis atas (sedikit, paling realistis): Uji sistem end-to-end &amp; HIL penuh dengan aktuator atau simulator plant.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Test pyramid: model alokasi usaha pengujian agar umpan balik cepat diperoleh di lapisan bawah berbiaya rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan logika bisnis dari register MCU (abstraksi HAL) agar &gt;= 70% logika dapat diuji di PC host. 2. Sisakan uji target/HIL untuk interaksi perangkat keras, waktu nyata, dan listrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 120 unit test parser Modbus berjalan 0,8 detik di host CI; 12 uji integrasi SPI berjalan 45 detik di papan target; 5 uji HIL berjalan 10 menit. Latihan: mengapa menaruh 100% pengujian hanya di uji manual lapangan sangat buruk? Jawab: lambat, sulit diulang, mahal, dan tidak mendeteksi regresi awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1D: proporsi konseptual; angka rasio menyesuaikan kompleksitas proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan unit testing di Bab 3 dan HIL di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu menguji logika matematika murni secara manual di papan target dengan LED kedip. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>E. Glosarium inti, metrik mutu, dan notasi buku</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan istilah cakupan kode, cacat, regresi, versi, dan artefak rilis di seluruh bab. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1E, pembaca dapat membaca laporan hasil uji otomatis dan indikator rilis dengan pemahaman seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit under test (UUT/SUT): modul atau fungsi C yang sedang diuji.</li>
    <li>Mock / Stub / Fake: pengganti buatan untuk periferal atau modul dependensi saat pengujian terisolasi.</li>
    <li>Statement, Branch, dan MC/DC coverage: tingkat cakupan struktur kode yang dieksekusi oleh rangkaian uji.</li>
    <li>SemVer (MAJOR.MINOR.PATCH) dan checksum SHA-256 untuk integritas biner rilis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>UUT: Unit Under Test. Test double: istilah payung untuk stub, fake, dan mock. Regression: munculnya kembali bug lama akibat perubahan kode baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan penamaan kasus uji deskriptif: test_&lt;modul&gt;_&lt;kondisi&gt;_&lt;hasil_diharapkan&gt;. 2. Catat versi biner dan hash commit di setiap laporan pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: test_pid_output_clamped_at_max_limit langsung jelas menguji batas saturasi PID. Latihan: apa beda utama antara Stub dan Mock? Jawab: Stub hanya mengembalikan nilai tetap agar uji bisa jalan; Mock juga memverifikasi urutan, jumlah, dan argumen pemanggilan fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1E: glosarium standar Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan terminologi Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua fungsi tiruan dengan istilah campur aduk sehingga tim bingung mana yang melakukan verifikasi interaksi. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
  <details>
  <summary><h3>F. Implikasi keselamatan fungsional (IEC 61508-3) pada rigor pengujian</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana kenaikan tingkat integritas keselamatan menaikkan tuntutan teknik verifikasi dan bukti cakupan kode. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 1F, pembaca dapat menjelaskan secara umum mengapa proyek kritis menuntut analisis statis, review formal, dan cakupan cabang/MC-DC lebih ketat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IEC 61508-3 memetakan teknik verifikasi perangkat lunak ke dalam tingkat SIL 1 hingga SIL 4.</li>
    <li>Semakin tinggi risiko kegagalan, semakin ketat kewajiban cakupan uji (statement → branch → MC/DC), analisis statis, dan kualifikasi alat bantu.</li>
    <li>Untuk produk non-sertifikasi sekalipun, menerapkan prinsip dasar SIL 1–2 sangat efektif menekan bug lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIL (Safety Integrity Level): ukuran keandalan fungsi keselamatan (1 = terendah hingga 4 = tertinggi); detail klasifikasi berada di buku keselamatan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tingkat risiko produk (rendah/sedang/kritis). 2. Sesuaikan standar minimum proyek (mis. 0 compiler warning, MISRA subset, unit test modul inti).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengendali lampu hias cukup dengan smoke test + unit test protokol dasar; pengendali pemanas industri wajib menambah boundary analysis, branch coverage, dan watchdog terverifikasi. Latihan: apakah lulus cakupan kode 100% otomatis menjamin software bebas bug logika? Jawab: Tidak, bila persyaratan atau nilai ekspektasi uji itu sendiri keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 1F: implikasi tingkat pengujian perangkat lunak saja; bukan panduan perhitungan PFD/PFH atau sertifikasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; mengantar ke analisis statis dan standar pengkodean di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap IEC 61508 hanya relevan untuk perusahaan raksasa dan mengabaikan seluruh prinsip verifikasi dasarnya. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Analisis Statis, Peringatan Kompiler, dan Kode Aman</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas lapisan pertahanan pertama sebelum kode bahkan dijalankan: pengaktifan compiler warnings ketat, static analyzer, dan pedoman MISRA C.</p>
  <details>
  <summary><h3>A. Peringatan kompiler ketat (-Wall -Wextra -Werror)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana flag kompiler GCC/Clang modern menangkap bug tipe, variabel tak terpakai, dan konversi berbahaya secara gratis. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2A, pembaca dapat menyusun profil flag kompiler ketat agar build otomatis gagal bila muncul peringatan baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Flag dasar wajib: -Wall -Wextra -Wshadow -Wconversion -Wstrict-prototypes.</li>
    <li>Memasang -Werror pada pipeline CI agar peringatan tidak menumpuk lalu diabaikan.</li>
    <li>Disiplin zero-warning policy: selesaikan peringatan saat kode baru ditulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>-Werror: flag kompiler yang memperlakukan setiap peringatan (warning) sebagai galat kompilasi (error).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan flag satu per satu pada kode lama, perbaiki temuan berisiko tinggi dulu. 2. Kunci -Werror pada build CI agar regresi peringatan dicegah otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: -Wconversion langsung menangkap bug uint16_t raw = 50000; int16_t s = raw; (meluap menjadi negatif!). Latihan: mengapa berbahaya membiarkan 200 warning menumpuk di output build? Jawab: peringatan baru yang benar-benar fatal akan tenggelam di antara ratusan pesan lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2A: praktik GCC/Clang umum; bukan konfigurasi optimizer spesifik chip.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1; melengkapi static analyzer di 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan cast eksplisit membabi buta hanya untuk membungkam warning tanpa memeriksa rentang nilainya. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>B. Static analysis: cppcheck, clang-tidy, dan pendeteksian bug tanpa eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara alat analisis statis melacak alur data (data flow) untuk menemukan null dereference, uninitialized variable, dan buffer overflow. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2B, pembaca dapat menafsirkan laporan temuan static analyzer dan membedakan true positive dari false positive.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis statis memeriksa seluruh cabang kode — termasuk jalur error langka yang sulit dipicu di pengujian meja.</li>
    <li>Alat populer sumber terbuka: cppcheck, clang-tidy, GCC -fanalyzer.</li>
    <li>Mengelola penyimpangan (suppression) dengan komentar alasan teknis spesifik, bukan mematikan aturan global.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>False positive: peringatan alat terhadap kode yang sebenarnya aman. True positive: temuan cacat nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan static analyzer otomatis di setiap commit/PR. 2. Prioritaskan perbaikan pada kategori High/Error (null pointer, overflow, divide-by-zero). 3. Dokumentasikan alasan bila memberi inline suppression.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cppcheck menangkap akses indeks arr[10] pada array berukuran 10 elemen di cabang penanganan error yang jarang dieksekusi. Latihan: mengapa analisis statis unggul menangkap bug di jalur error jarang? Jawab: karena tidak bergantung pada ketersediaan input uji runtime untuk mencapai cabang tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2B: alat analisis statis tingkat umum; alat tersertifikasi TÜV (QAC/Klocwork) hanya disebut sebagai rujukan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A; berlanjut ke pedoman MISRA C di 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan seluruh aturan analyzer hanya karena satu pesan false positive pada driver vendor. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>C. Penerapan selektif MISRA C untuk sistem tertanam</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara mengadopsi aturan bernilai tertinggi dari MISRA C (larangan perilaku tak terdefinisi, lebar tipe eksplisit, batas kompleksitas) secara pragmatis. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2C, pembaca dapat merumuskan subset aturan MISRA praktis bagi tim pengembang kecil–menengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tipe lebar pasti dari &lt;stdint.h&gt; (uint8_t, int32_t) alih-alih int/long yang bergantung arsitektur.</li>
    <li>Hindari undefined behavior: pergeseran bit melebihi lebar tipe, dereference pointer NULL, atau integer signed overflow.</li>
    <li>Kepatuhan formal MISRA mensyaratkan proses deviasi terdokumentasi (deviation permit).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Undefined behavior (UB): konstruk C yang hasilnya tidak dijamin standar sehingga kompiler bebas mengoptimasinya secara tak terduga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih 15–20 aturan bernilai tertinggi untuk modul inti. 2. Terapkan otomatis lewat static analyzer. 3. Wajibkan catatan deviasi bila menyimpang pada driver register perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengakses register memori via (volatile uint32_t *)0x40020000 adalah deviasi wajar pada layer HAL, namun tetap dilarang pada lapisan logika bisnis. Latihan: mengapa tipe uint32_t lebih aman daripada unsigned int pada firmware portabel? Jawab: karena lebar bitnya selalu pasti 32 bit di MCU 8-bit, 16-bit, maupun 32-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2C: ringkasan praktik adopsi MISRA; bukan salinan isi klausul resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip kode aman Buku 63 (Bab 1F).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim firmware '100% MISRA compliant' hanya karena lulus linter default tanpa dokumen deviasi resmi. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Metrik kompleksitas kode (Cyclomatic Complexity)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan angka kompleksitas siklomatik McCabe untuk mengenali fungsi raksasa yang sulit diuji dan rawan cacat. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2D, pembaca dapat menghitung kompleksitas siklomatik sederhana dan menentukan jumlah minimum test case cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus cepat: M = jumlah titik keputusan (if, else if, case, while, for, &amp;&amp;, ||) + 1.</li>
    <li>Batas praktis rekayasa: M &lt;= 10 mudah diuji; M &gt; 15–20 wajib dipecah menjadi fungsi lebih kecil.</li>
    <li>Semakin tinggi M, semakin banyak jalur eksekusi unik yang wajib diuji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cyclomatic complexity (M): ukuran jumlah jalur independen linier di dalam sebuah fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah percabangan dalam satu fungsi. 2. Tambahkan 1 untuk mendapatkan M. 3. Refaktor bila M melebihi ambang batas tim (umumnya 10–15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi berisi 2 buah if, 1 loop for, dan 1 operator &amp;&amp; memiliki M = 4 + 1 = 5 jalur independen minimum. Latihan: sebuah fungsi parser raksasa memiliki M = 42; apa tindakan paling tepat? Jawab: pecah menjadi sub-fungsi per perintah/state sebelum menulis unit test.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2D: metrik keterawatan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemecahan kode sebelum unit testing di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan menulis 50 unit test untuk satu fungsi M=40 alih-alih merefaktornya agar lebih sederhana. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Code review terstruktur untuk firmware tertanam</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan tinjauan rekan (peer review) yang fokus pada konkurensi, batas integer, memori, dan timing — bukan sekadar gaya spasi. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 2E, pembaca dapat menjalankan checklist code review 5 menit yang efektif pada setiap perubahan firmware.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya pemformatan otomatis (clang-format) menghilangkan perdebatan spasi/kurung kurawal saat review.</li>
    <li>Fokus manusia pada logika kritis: perlindungan volatile/mutex, penanganan timeout error, batas array, dan kesesuaian spesifikasi.</li>
    <li>Ukuran perubahan kecil (&lt; 300 baris) menghasilkan temuan cacat jauh lebih akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peer review: pemeriksaan kritis perubahan kode oleh insinyur lain sebelum digabungkan ke branch utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Otomatiskan formatting dengan clang-format. 2. Periksa tiap diff terhadap 4 pilar: keamanan memori, konkurensi, batas waktu, dan kecukupan tes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: reviewer langsung menangkap bahwa fungsi pembacaan sensor baru belum diberi timeout I2C meski sudah lulus uji meja normal. Latihan: mengapa Pull Request raksasa 3.000 baris menurunkan efektivitas code review? Jawab: kelelahan reviewer membuat bug kritis mudah lolos tak terlihat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 2E: praktik kolaborasi tim firmware.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; membuka pintu pengujian dinamis di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan sesi code review sebagai debat estetika penamaan variabel sambil melewatkan cek overflow buffer. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Unit Testing Kode C Tertanam dengan Unity</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mengajarkan teknik menulis pengujian unit otomatis berkecepatan tinggi di PC host memakai kerangka kerja ringan Unity.</p>
  <details>
  <summary><h3>A. Menulis kasus uji dasar dengan Unity (TEST_ASSERT_*)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan struktur berkas uji Unity: setUp(), tearDown(), fungsi test_*(), dan makro asersi numerik maupun memori. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3A, pembaca dapat menyusun suite uji Unity lengkap untuk modul matematika atau driver logika murni.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola AAA: Arrange (siapkan input/state), Act (panggil fungsi UUT), Assert (verifikasi keluaran).</li>
    <li>Makro asersi presisi: TEST_ASSERT_EQUAL_INT32, TEST_ASSERT_FLOAT_WITHIN, TEST_ASSERT_EQUAL_UINT8_ARRAY.</li>
    <li>setUp() mereset state sebelum tiap tes agar setiap kasus uji terisolasi penuh (independen).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TEST_ASSERT_FLOAT_WITHIN(delta, expected, actual): asersi kesamaan angka pecahan dengan toleransi galat delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat berkas test_&lt;modul&gt;.c. 2. Isi setUp() untuk mereset state awal. 3. Tulis satu skenario perilaku per fungsi test_*(). 4. Pastikan semua tes independen terhadap urutan eksekusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji konversi ADC 12-bit (0..4095) ke tegangan mV (0..3300 mV): TEST_ASSERT_EQUAL_UINT16(1650, adc_to_mv(2048)). Latihan: mengapa dilarang membandingkan dua float langsung dengan == tanpa delta? Jawab: karena kesalahan representasi biner titik-mengambang (mis. 0,1 + 0,2 != 0,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3A: kerangka kerja Unity standar untuk bahasa C.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 2; menjadi dasar otomasi build Ceedling di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan 10 skenario berbeda dalam satu fungsi uji panjang sehingga saat gagal sulit melacak bagian mana yang rusak. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
  <details>
  <summary><h3>B. Analisis nilai batas (boundary value analysis) dan kelas ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Merancang kasus uji paling tajam di sekitar titik transisi (min-1, min, max, max+1, nol, overflow). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3B, pembaca dapat memilih set input uji minimum yang memiliki peluang tertinggi menangkap bug off-by-one.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelas ekuivalensi: kelompok input yang seharusnya diproses dengan jalur logika sama.</li>
    <li>Nilai batas adalah lokasi klasik bug off-by-one (&lt; vs &lt;=, &gt; vs &gt;=).</li>
    <li>Selalu uji juga input tak valid (NULL pointer, panjang 0, nilai di atas maksimum).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>BVA (Boundary Value Analysis): teknik perancangan uji yang memfokuskan input tepat di batas bawah, batas atas, dan tetangga terdekatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi rentang valid [L, U]. 2. Uji minimal titik: L-1, L, titik tengah, U, U+1. 3. Tambahkan nilai ekstrem tipe data (0, UINT16_MAX).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi memvalidasi duty cycle PWM 0%–100% diuji pada input: -1, 0, 50, 100, 101. Latihan: bila buffer menerima panjang maksimum 16 byte, input panjang mana saja yang wajib diuji? Jawab: 0, 1, 15, 16, dan 17 byte.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3B: teknik perancangan black-box tingkat modul.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 3A; selaras dengan teknik IEC 61508-3 Annex B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu nilai 'manis' di tengah rentang (mis. suhu 25 °C) dan melewatkan titik batas 0 °C dan 100 °C. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Test-Driven Development (TDD) ringan untuk driver &amp; protokol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus Red–Green–Refactor untuk menulis parser bingkai dan state machine yang langsung mudah diuji sejak awal. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3C, pembaca dapat menerapkan TDD selektif pada modul logika kritis yang spesifikasinya sudah jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Red: tulis satu uji gagal yang mendefinisikan perilaku diharapkan.</li>
    <li>Green: tulis kode minimal agar uji lulus.</li>
    <li>Refactor: rapikan struktur kode tanpa merusak uji yang sudah hijau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>TDD: metodologi penulisan kode yang didahului oleh penulisan kasus uji otomatisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari kasus paling sederhana (mis. paket kosong/invalid). 2. Tambah kasus paket normal lalu checksum rusak. 3. Refaktor saat seluruh tes hijau.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membangun parser bingkai UART [0xAA][LEN][DATA][CRC] dengan TDD menghasilkan kode modular yang langsung teruji untuk header salah, panjang meluap, dan CRC gagal. Latihan: bagian firmware mana yang paling cocok memakai TDD? Jawab: algoritma murni, CRC, konversi sensor, filter, dan state machine.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3C: penerapan pragmatis TDD; tidak memaksakan TDD pada kode eksplorasi register baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong kualitas kode Bab 2 dan isolasi mock Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menulis mock sangat rumit untuk eksperimen cepat menyalakan LED pertama kali. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>D. Menguji kode berbasis waktu dan state machine tanpa delay nyata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik dependency injection untuk sumber waktu (get_tick_ms) agar uji timeout 10 menit selesai dalam 1 milidetik di host. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3D, pembaca dapat menguji logika debounce, retry, dan timeout panjang secara instan dan deterministik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganti panggilan langsung HAL_GetTick() dengan fungsi/callback yang dapat diganti stub fake_tick.</li>
    <li>Di dalam tes, majukan fake_tick secara manual (mis. 0 → 29 → 30 ms) lalu verifikasi transisi state.</li>
    <li>Hasil uji 100% deterministik (bebas flakiness waktu komputer host).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fake clock: sumber waktu tiruan terkendali yang memungkinkan pengujian logika waktu tanpa menunggu waktu dinding nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Abstraksikan pembacaan waktu lewat antarmuka clock_ms(). 2. Di unit test, naikkan nilai clock palsu tepat di sebelum dan sesudah ambang timeout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji timeout modem seluler 60.000 ms selesai &lt; 1 ms di PC host dengan menggeser fake_tick dari 59.999 ke 60.000 ms. Latihan: mengapa tes unit tidak boleh memanggil sleep(60) sungguhan? Jawab: memperlambat CI drastis dan rawan gagal acak (flaky) akibat beban OS host.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3D: pengujian logika waktu; akurasi clock kristal fisik tetap diuji di papan target.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan abstraksi HAL dari Bab 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menanam panggilan langsung millis() atau HAL_Delay() di dalam modul logika state machine. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
  <details>
  <summary><h3>E. Parameterized test untuk menyapu banyak kombinasi input</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dukungan pengujian berparameter di Unity/Ceedling agar tabel kasus uji tetap ringkas dan mudah dibaca. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 3E, pembaca dapat mengubah 10 fungsi uji yang hampir identik menjadi satu tabel kasus uji terstruktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah input–ekspektasi menjadi array struct TestCase.</li>
    <li>Cukup jalankan satu loop atau fitur TEST_RANGE pada Unity modern.</li>
    <li>Memudahkan penambahan kasus uji baru begitu bug lapangan ditemukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data-driven test: pemisahan data input/output dari logika verifikasi ke dalam tabel terstruktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan struct { input, expected } cases[]. 2. Iterasi seluruh tabel di dalam satu uji terfokus dengan pesan indeks bila gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel 12 pasangan (raw_adc, suhu_C) memverifikasi akurasi interpolasi linear sensor NTC di seluruh rentang -40 °C hingga +125 °C. Latihan: sebutkan 1 keuntungan utama data-driven test saat tim menemukan nilai batas baru yang gagal! Jawab: cukup menambah 1 baris data di tabel tanpa menduplikasi fungsi uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 3E: fitur pembersihan struktur tes Unity/Ceedling.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; mengantar ke mocking dependensi dan Ceedling di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel 20 fungsi uji yang hanya berbeda satu angka sehingga sulit dirawat. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Otomasi Build Uji dan Mocking Perangkat Keras (Ceedling &amp; CMock)</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menguraikan cara mengisolasi modul firmware dari register SPI/I2C/UART nyata memakai generasi mock otomatis CMock dan pengelola proyek Ceedling.</p>
  <details>
  <summary><h3>A. Arsitektur Ceedling: menyatukan Unity, CMock, dan plugin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran Ceedling sebagai pengatur kompilasi, penemu berkas uji, dan penghasil laporan coverage/CI. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4A, pembaca dapat memahami struktur direktori standar proyek Ceedling (src/, test/, project.yml).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ceedling mengotomasi pemanggilan Unity (runner), CMock (generator mock), dan compiler host (GCC).</li>
    <li>Berkas konfigurasi tunggal project.yml mengatur path, define makro, dan plugin (gcov, JUnit XML).</li>
    <li>Satu perintah `ceedling test:all` menjalankan seluruh suite uji secara konsisten.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ceedling: sistem build berbasis Ruby untuk pengujian unit otomatis proyek bahasa C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kode produksi (src/) dan kode uji (test/). 2. Daftarkan header include dan flag di project.yml. 3. Jalankan `ceedling test:all` di lokal maupun CI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek sensor suhu cukup memiliki src/temp.c, src/temp.h, test/test_temp.c, dan project.yml untuk segera mendapat runner uji penuh. Latihan: mengapa Ceedling sangat membantu pengujian firmware C dibanding menulis Makefile uji manual? Jawab: karena otomatis membangkitkan runner Unity dan berkas mock dari header.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4A: ekosistem Ceedling v1.x; CMake + CTest dapat menjadi alternatif serupa.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 3; mendasari pembuatan mock di 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur berkas test_*.c ke dalam berkas binary produksi sehingga membengkakkan ukuran Flash MCU. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>B. Cara kerja CMock: memalsukan driver I2C/SPI lewat header</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana cukup menulis `#include "mock_i2c.h"` membuat CMock membangkitkan fungsi expect dan return secara otomatis. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4B, pembaca dapat menguji skenario sukses, NACK, dan timeout sensor tanpa menyentuh kabel I2C fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CMock membaca prototipe fungsi pada berkas header (mis. i2c.h) dan membangkitkan fungsi tiruan *_ExpectAndReturn().</li>
    <li>Memungkinkan simulasi kondisi error yang sulit diciptakan di meja (kabel putus, CRC rusak, sensor sibuk).</li>
    <li>Otomatis gagal bila fungsi driver dipanggil di luar urutan atau dengan argumen yang salah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CMock: generator kode otomatis untuk function mocking dan stubbing pada bahasa C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sertakan `mock_&lt;nama_driver&gt;.h` di berkas uji. 2. Tetapkan ekspektasi panggilan dan nilai balik error/sukses sebelum memanggil fungsi UUT. 3. CMock otomatis memverifikasi kesesuaian di akhir tes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji driver sensor BME280 dengan `i2c_read_ExpectAndReturn(0x76, 0xD0, ..., HAL_TIMEOUT)` membuktikan modul mengembalikan status ERROR_OFFLINE dengan rapi. Latihan: mengapa mocking sangat kuat untuk menguji jalur pemulihan error? Jawab: karena kondisi kegagalan perangkat keras langka dapat disimulasikan 100% deterministik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4B: mocking antarmuka fungsi C; tidak menyimulasikan waktu listrik pin SDA/SCL.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4A; dibahas batasnya terhadap tes integrasi di 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan over-mocking terhadap detail implementasi internal sehingga tes rusak tiap kali fungsi di-refaktor kecil. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>C. Batas pengujian host: perbedaan endianness, alignment, dan ukuran tipe</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan jebakan halus ketika kode C lulus 100% di PC x86_64 namun berperilaku berbeda di MCU Arm Cortex-M. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4C, pembaca dapat mengenali 4 perbedaan utama host vs target yang wajib tetap diuji di papan fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran tipe int/long/pointer: 64-bit di PC vs 32-bit di Cortex-M (atau 16-bit di MCU kecil).</li>
    <li>Alignment memori: PC menoleransi akses unaligned, sedangkan beberapa MCU memicu HardFault.</li>
    <li>Endianness (urutan byte) dan sifat floating-point (double FPU vs software float).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Host-target mismatch: perbedaan arsitektur CPU antara komputer penguji (x86_64) dan mikrokontroler akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu gunakan tipe &lt;stdint.h&gt; (uint32_t, int16_t). 2. Uji ulang deserialisasi paket dan akses pointer pada target nyata atau emulator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: struct yang berisi uint8_t diikuti uint32_t dapat memiliki padding berbeda atau gagal bila di-cast langsung dari buffer byte unaligned di Cortex-M0. Latihan: mengapa memcpy() ke variabel lokal lebih aman daripada pointer cast langsung pada buffer protokol? Jawab: menghindari risiko unaligned access HardFault.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4C: kewaspadaan lintas arsitektur.</p>
  <h4>Keterkaitan</h4>
  <p>Menerangkan mengapa uji host tidak pernah boleh menggantikan uji target (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lulus 100% di Ceedling x86 berarti binary Flash di mikrokontroler pasti bebas crash. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>D. Plugin gcov dan generasi laporan JUnit XML untuk CI</h3></summary>
  <p><strong>Catatan:</strong> Mengonfigurasi plugin Ceedling agar mengeluarkan angka cakupan kode dan berkas XML yang terbaca GitHub Actions/Jenkins. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4D, pembaca dapat mengaktifkan plugin coverage dan membaca persentase baris yang belum pernah tersentuh tes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plugin gcov mengompilasi kode dengan instrumentasi cakupan lalu menghasilkan laporan teks/HTML.</li>
    <li>Plugin xml_tests_report mengekspor hasil PASS/FAIL ke format JUnit standar CI.</li>
    <li>Gunakan laporan ini sebagai umpan balik untuk menemukan cabang kode yang terlewat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>gcov: alat analisis cakupan kode bawaan toolchain GCC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan plugin gcov di project.yml. 2. Jalankan `ceedling gcov:all`. 3. Buka berkas HTML untuk melihat baris merah (belum tereksekusi) dan hijau (sudah diuji).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan gcov mengungkap bahwa modul regulator PWM baru memiliki 62% branch coverage karena jalur proteksi arus berlebih belum memiliki satu pun kasus uji. Latihan: baris kode berwarna merah pada laporan gcov berarti apa? Jawab: baris tersebut tidak pernah dijalankan oleh satu pun kasus uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4D: cakupan di komputer host; untuk cakupan target diperlukan instrumen tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju metrik cakupan formal di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan angka coverage 100% sebagai satu-satunya target sampai menulis tes kosong tanpa asersi nyata. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>E. Pengujian kode yang mengakses register perangkat keras langsung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik memisahkan pointer register fisik menjadi variabel struct RAM palsu saat kompilasi unit test host. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 4E, pembaca dapat menguji logika konfigurasi bitmask register tanpa menyentuh alamat absolut 0x400xxxxx yang crash di PC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada PC host, menulis ke alamat fisik 0x40020000 langsung memicu Segmentation Fault.</li>
    <li>Solusi: bungkus alamat dasar periferal di makro `#ifdef TEST` agar menunjuk ke struct statis di RAM saat uji host.</li>
    <li>Setelah fungsi driver dipanggil, periksa nilai bit register palsu tersebut dengan TEST_ASSERT_BITS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Register shadowing: pengalihan alamat register perangkat keras ke struktur memori biasa selama pengujian di host.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Abstraksikan base address periferal melalui makro/pointer yang dapat ditimpa saat build TEST. 2. Jalankan fungsi konfigurasi dan verifikasi tiap bit yang diharapkan aktif/nonaktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji fungsi set_pwm_enable() memastikan bit CEN pada timer-&gt;CR1 palsu berubah menjadi 1 tanpa menyentuh bit lain. Latihan: risiko apa bila makro TEST mengubah kode produksi terlalu jauh? Jawab: kode yang diuji menjadi berbeda dari kode produksi; batasi hanya pada pemetaan alamat dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 4E: trik pengujian driver tipis tingkat rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; mengantar ke cakupan kode formal di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai `#ifdef TEST` untuk menghapus blok validasi error di tengah fungsi sehingga bukan kode asli yang diuji. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Cakupan Kode: Statement, Branch, dan MC/DC</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membedah tiga tingkat kedalaman cakupan struktural yang dirujuk standar keselamatan IEC 61508-3 agar tim memahami makna sebenarnya dari angka persen coverage.</p>
  <details>
  <summary><h3>A. Statement coverage: metrik dasar dan titik butanya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan persentase baris kode yang pernah dieksekusi serta bukti mengapa statement 100% tetap bisa melewatkan cabang error. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5A, pembaca dapat menghitung statement coverage sederhana dan menunjukkan celah yang tak tertangkap olehnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Statement coverage mengukur rasio baris pernyataan yang tereksekusi dibagi total baris dapat-eksekusi.</li>
    <li>Kelemahan: pernyataan `if (cond) { aksi(); }` tanpa `else` mencapai 100% statement hanya dengan menguji `cond = true`!</li>
    <li>Jalur `cond = false` sama sekali tidak pernah diuji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statement coverage: (jumlah pernyataan tereksekusi / total pernyataan) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan statement coverage sebagai saringan awal minimal. 2. Selalu naikkan ke branch coverage untuk seluruh logika keputusan kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi membatasi nilai `if (val &gt; 100) val = 100;` mencapai 100% statement hanya dengan input 150, padahal input 50 (jalur false) belum pernah diuji. Latihan: mengapa 100% statement belum cukup untuk sistem kendali keselamatan? Jawab: karena tidak memaksa pengujian setiap arah cabang true dan false.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5A: definisi cakupan struktural dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 4D; menjadi pembanding langsung bagi branch coverage di 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membanggakan angka 100% statement coverage sebagai bukti bahwa seluruh logika percabangan sudah aman. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Branch / Decision coverage: menguji kedua arah setiap keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kewajiban memastikan setiap percabangan `if`, `while`, dan `switch` dieksekusi pada hasil BENAR maupun SALAH. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5B, pembaca dapat menentukan jumlah kasus uji minimum untuk mencapai 100% branch coverage sebuah fungsi kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap titik keputusan boolean wajib menghasilkan True minimal 1× dan False minimal 1×.</li>
    <li>Mencakup seluruh statement secara otomatis (100% branch ⇒ 100% statement).</li>
    <li>Menangkap bug pada cabang `else` implisit dan `default:` pada switch.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Branch coverage: rasio hasil keputusan boolean yang telah teruji terhadap total seluruh kemungkinan cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua percabangan (if/else/loop/case). 2. Tambahkan minimal 1 kasus True dan 1 kasus False untuk tiap titik keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi `if (suhu &gt; 90) alarm();`, wajib ada minimal 2 tes: suhu = 95 (True) dan suhu = 85 (False) untuk mencapai 100% branch coverage. Latihan: bila sebuah `switch` memiliki 3 `case` dan 1 `default`, berapa cabang minimum yang harus diuji? Jawab: 4 cabang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5B: cakupan keputusan tunggal; kondisi majemuk dengan &amp;&amp;/|| dibahas di 5C.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 5A; mengantar ke MC/DC di 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji cabang `default:` pada switch state machine sehingga input korup memicu perilaku liar. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Pengantar MC/DC (Modified Condition/Decision Coverage)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konsep inti MC/DC yang menuntut setiap sub-kondisi dalam ekspresi logika majemuk terbukti secara mandiri mengubah hasil akhir. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5C, pembaca dapat menyusun tabel kebenaran N+1 pasangan uji MC/DC untuk ekspresi `A &amp;&amp; B` maupun `A || B`.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk keputusan dengan N sub-kondisi independen, MC/DC biasanya hanya butuh N+1 kasus uji (jauh lebih ringkas daripada 2^N kombinasi penuh).</li>
    <li>Syarat: tiap sub-kondisi harus terbukti membalik hasil akhir sementara sub-kondisi lain dijaga konstan.</li>
    <li>Dirujuk ketat untuk fungsi keselamatan tinggi (SIL 3/4 pada IEC 61508-3 dan DAL A dirgantara).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MC/DC: setiap kondisi atomik dalam sebuah keputusan harus pernah bernilai True/False dan secara independen memengaruhi hasil keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sub-kondisi atomik (mis. A, B). 2. Buat pasangan kasus di mana hanya 1 variabel berubah dan keluaran ikut berubah. 3. Pastikan semua N variabel memiliki pasangan mandiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk `if (A &amp;&amp; B)`: (1) A=T, B=T → T; (2) A=F, B=T → F (membuktikan A mandiri); (3) A=T, B=F → F (membuktikan B mandiri). Hanya 3 tes (N+1 = 2+1)! Latihan: untuk `if (A || B)`, sebutkan 3 kombinasi uji MC/DC-nya! Jawab: (F,F→F), (T,F→T), dan (F,T→T).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5C: pengantar praktis MC/DC; kualifikasi alat otomatis MC/DC berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam 5B untuk sistem keselamatan kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap branch coverage 100% pada ekspresi `if (A &amp;&amp; B)` sudah otomatis memenuhi MC/DC hanya dengan (T,T) dan (F,F). (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Menangani kode mati (dead code) dan cabang defensif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membedakan kode mati yang harus dihapus dari cabang defensif pengaman yang sulit dipicu. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5D, pembaca dapat mengambil keputusan tepat saat laporan coverage menunjukkan cabang yang tak pernah tercapai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dead code: cabang yang secara matematis mustahil dieksekusi → hapus agar tidak membingungkan.</li>
    <li>Defensive code: cabang pengaman (`default:` darurat atau assert) untuk mencegah korupsi akibat EMI/bit-flip.</li>
    <li>Dokumentasikan alasan pengecualian secara resmi bila cabang defensif tidak bisa diuji secara normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unreachable code: instruksi yang tak memiliki jalur eksekusi sah dari entry point program.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi tiap baris tak tercapai di laporan coverage. 2. Bila bug atau sisa fitur lama → hapus. 3. Bila proteksi defensif → tulis tes fault injection atau catat justifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan `if (x &lt; 0)` pada variabel `uint32_t x` adalah kode mati mutlak yang harus dihapus. Latihan: mengapa menghapus dead code meningkatkan skor mutu dan keamanan? Jawab: memangkas permukaan bug dan menghilangkan kebingungan saat audit.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5D: kebersihan kode dalam proses verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 5A–5C sebelum membahas pengujian di papan target (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah batas validasi keamanan produksi hanya demi mendongkrak angka laporan coverage menjadi 100%. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Target cakupan kode pragmatis menurut tingkat risiko proyek</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel rekomendasi target coverage berdasarkan kelas risiko perangkat tertanam. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 5E, pembaca dapat menetapkan ambang coverage realistis di pipeline CI timnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prototipe / hobi: fokus pada fungsi inti &amp; parser komunikasi (statement &gt;= 60%).</li>
    <li>Produk komersial umum: modul logika inti mencapai statement &gt;= 80–90% dan branch &gt;= 75–85%.</li>
    <li>Kritis keselamatan (mengacu rigor IEC 61508-3): menuju 100% statement/branch dan MC/DC pada logika keputusan kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Coverage gate: ambang batas minimum cakupan kode otomatis yang ditetapkan pada pipeline CI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan modul menjadi Kritis (kontrol/safety) dan Pendukung (UI/log). 2. Tetapkan target lebih tinggi pada modul Kritis agar waktu tim efektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim menetapkan 90% branch coverage untuk driver kontrol motor dan proteksi, serta 60% untuk modul format menu layar LCD. Latihan: apakah bijak memaksa target 100% branch coverage pada kode auto-generated vendor HAL? Jawab: Tidak efisien; fokuskan energi pada kode buatan tim sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 5E: pedoman praktis manajemen mutu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; mengantar ke uji integrasi pada papan target di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan satu angka target kaku 100% ke seluruh kode termasuk kode boilerplate vendor sehingga tim kehabisan waktu. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Pengujian Integrasi pada Papan Target (On-Target Testing)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membawa pengujian dari komputer host ke mikrokontroler asli untuk memverifikasi driver fisik, waktu eksekusi, konsumsi memori, dan interaksi antar-modul.</p>
  <details>
  <summary><h3>A. Menyusun harness pengujian otomatis di atas papan target</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menjalankan runner Unity langsung di MCU dan membaca hasilnya lewat UART atau semihosting/RTT. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6A, pembaca dapat merancang build khusus uji target yang mengeluarkan status PASS/FAIL ke skrip komputer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Compile Unity + suite tes integrasi ke dalam binary target terpisah.</li>
    <li>Kirim hasil teks PASS/FAIL melalui antarmuka UART/RTT ke skrip Python di PC yang mengembalikan exit code 0/1.</li>
    <li>Dapat diintegrasikan ke self-hosted runner CI dengan satu papan uji tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>On-target test harness: kerangka eksekusi kasus uji otomatis langsung di silikon mikrokontroler akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan target build terpisah khusus tes (bebas logika aplikasi utama). 2. Rekam log UART sampai kata penanda ringkasan (`0 Failures`). 3. Gagal otomatis jika terjadi timeout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan STM32 menjalankan 15 uji loopback SPI/UART dalam 3 detik, mengirim ringkasan via USB-serial ke PC untuk verifikasi CI. Latihan: mengapa timeout wajib dipasang pada skrip pembaca UART di PC? Jawab: agar pipeline tidak menggantung selamanya jika MCU mengalami HardFault atau hang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6A: konsep integrasi target; tata cara flashing dan kabel probe dijelaskan di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 4–5; menanggulangi keterbatasan host 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan tes integrasi manual dengan mengamati kedipan LED hijau/merah tanpa catatan log otomatis. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
  <details>
  <summary><h3>B. Uji loopback periferal: UART, SPI, I2C, dan PWM→Input Capture</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik menguji driver perangkat keras secara mandiri dengan menghubungkan keluaran kembali ke masukan. (ThrowTheSwitch, 2025 — Unity).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6B, pembaca dapat merancang kabel jumper loopback sederhana untuk memverifikasi driver I/O di papan uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>UART TX → RX untuk menguji baud rate, ring buffer, dan penanganan bingkai.</li>
    <li>SPI MOSI → MISO untuk memverifikasi mode CPOL/CPHA dan DMA transfer.</li>
    <li>Pin PWM → pin Input Capture timer untuk memverifikasi frekuensi dan duty cycle terukur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loopback test: metode verifikasi driver mandiri dengan menyambungkan pin kirim langsung ke pin terima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang jumper loopback sesuai tegangan aman (3,3 V). 2. Kirim pola bit dikenal (mis. 0x55, 0xAA, acak). 3. Bandingkan data terima byte demi byte.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengirim blok 256 byte pola PRBS lewat SPI DMA loopback memastikan tidak ada byte hilang atau tertukar pada clock 18 MHz. Latihan: apa yang gagal teruji oleh loopback UART internal tanpa kabel? Jawab: jalur fisik pin PCB, transceiver eksternal RS-485, dan noise kabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6B: verifikasi driver tingkat papan pengembangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji mock CMock di Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan loopback pada dua pin keluaran push-pull yang saling berlawanan sehingga memicu arus pendek GPIO. (ThrowTheSwitch, 2025 — Unity).</p>
  </details>
  <details>
  <summary><h3>C. Pengujian anggaran memori: Flash, SRAM, stack, dan heap</h3></summary>
  <p><strong>Catatan:</strong> Memantau pertumbuhan ukuran biner (.text, .data, .bss) dan margin memori di setiap rilis build. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6C, pembaca dapat membaca keluaran `size` ELF dan mendeteksi pembengkakan kode lebih awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perintah `arm-none-eabi-size` menampilkan .text (kode Flash), .data (RAM terinisialisasi), dan .bss (RAM nol-awal).</li>
    <li>Tetapkan anggaran maksimum (mis. &lt;= 80% Flash dan &lt;= 70% SRAM) agar ada ruang untuk OTA/fitur baru.</li>
    <li>Verifikasi high-water mark stack di beban puncak pada target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>.text/.data/.bss: segmen utama memori dalam berkas ELF firmware.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan `arm-none-eabi-size firmware.elf` di akhir setiap build CI. 2. Bandingkan terhadap baseline sebelumnya; beri peringatan bila melonjak &gt; 5% tanpa alasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaruan pustaka formatting tak sengaja menarik modul float penuh sehingga segmen .text membengkak +28 KB. Latihan: segmen mana yang memakan ruang RAM maupun Flash sekaligus? Jawab: segmen .data (nilai awal disimpan di Flash lalu disalin ke RAM saat boot).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6C: pemantauan ukuran memori statis; pengelolaan runtime RTOS dibahas di Buku 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin metrik pada pipeline CI di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menyadari Flash penuh 100% tepat saat hendak menambahkan fitur perbaikan bug darurat di lapangan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran timing nyata: memverifikasi WCET dan deadline di target</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kembali metode pengukuran DWT/GPIO (Buku 63) sebagai bagian resmi suite pengujian verifikasi rilis. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6D, pembaca dapat membuktikan bahwa optimasi kompiler (-O2 vs -Os) tidak melanggar batas waktu kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Flag optimasi berbeda (-O0, -O2, -Os) menghasilkan durasi eksekusi sangat bervariasi.</li>
    <li>Selalu lakukan uji timing pada build rilis dengan level optimasi final yang sama.</li>
    <li>Catat nilai max (bukan rata-rata) sebagai batas kelulusan otomatis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Release-profile timing test: pengukuran waktu eksekusi pada binary dengan flag optimasi akhir produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kompilasi dengan flag rilis persis. 2. Rekam waktu eksekusi terburuk dengan DWT-&gt;CYCCNT atau logic analyzer. 3. Gagal bila melebihi batas anggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah fungsi kontrol berjalan 140 µs pada -O2, tetapi melambat menjadi 420 µs pada -O0. Latihan: mengapa berbahaya hanya mengukur timing di build debug (-O0)? Jawab: tidak mencerminkan performa maupun potensi bug optimasi pada binary produksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6D: verifikasi timing target; teori RTA penuh berada di Buku 63.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 63 Bab 4E ke alur rilis Buku 68.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji timing di mode debug lalu mengirimkan binary mode release ke pabrik tanpa verifikasi ulang. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Uji ketahanan tegangan, brown-out, dan restart berulang</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku firmware saat daya turun tiba-tiba, reset watchdog, atau ribuan siklus nyala–mati. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 6E, pembaca dapat merancang uji power-cycle otomatis guna mendeteksi korupsi konfigurasi flash/EEPROM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji power-loss di tengah penulisan parameter untuk memastikan perlindungan CRC/double-bank bekerja.</li>
    <li>Verifikasi bahwa brown-out detector (BOR) menahan MCU di reset sebelum tegangan masuk zona tidak stabil.</li>
    <li>Catat alasan reset (`RCC-&gt;CSR`) setelah tiap pemulihan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Power-cycle stress test: pemutusan dan penyambungan daya berulang secara otomatis untuk menguji ketahanan boot dan penyimpanan non-volatil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis data konfigurasi secara kontinu. 2. Putus daya secara acak lewat relay. 3. Setelah daya kembali, verifikasi tidak ada brick atau korupsi parameter permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimpan konfigurasi dengan dua sektor bergantian (A/B ping-pong + CRC32) menjaga setelan lama tetap utuh meski listrik padam saat menulis sektor baru. Latihan: apa akibat bila perangkat hanya punya 1 sektor parameter lalu listrik mati tepat setelah perintah erase? Jawab: seluruh parameter hilang dan perangkat gagal boot/kalibrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 6E: ketahanan perangkat lunak terhadap gangguan daya; pengujian sertifikasi EMC laboratorium di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; membuka pengantar simulasi SIL/PIL/HIL di Bab 7–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sistem selalu dimatikan lewat tombol 'shutdown' yang sopan oleh pengguna di lapangan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Simulasi Model: MIL, SIL, dan PIL</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mengenalkan tahapan simulasi sebelum perangkat keras lengkap tersedia: Model-in-the-Loop (MIL), Software-in-the-Loop (SIL), dan Processor-in-the-Loop (PIL).</p>
  <details>
  <summary><h3>A. Model-in-the-Loop (MIL): menguji algoritma kontrol terhadap model plant</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menguji persamaan kendali terhadap model fisika sederhana sebelum menulis satu baris kode C pun. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7A, pembaca dapat membedakan fungsi simulasi MIL dari pengujian firmware nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji stabilitas, overshoot, dan waktu tunak algoritma di lingkungan simulasi (Python/Simulink).</li>
    <li>Biaya iterasi sangat rendah; kesalahan desain konseptual tertangkap sebelum implementasi.</li>
    <li>Batas: model ideal sering mengabaikan kuantisasi ADC, delay sampling, dan noise sensor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plant model: representasi matematis sistem fisik yang dikendalikan (mis. motor DC, pemanas, tangki).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun model plant sederhana. 2. Uji respon tangga (step response) pengendali. 3. Simpan kurva referensi emas (golden reference) untuk dibandingkan pada tahap SIL/PIL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyimulasikan kendali suhu oven orde-1 dengan konstanta waktu 60 detik memastikan nilai Kp/Ki tak menyebabkan osilasi liar. Latihan: sebutkan 1 hal yang TIDAK terlihat pada simulasi MIL ideal! Jawab: keterbatasan aritmetika integer/fixed-point dan jitter interupsi MCU.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7A: pengantar MIL; penurunan matematis teori kendali berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 6; menjadi awal rangkaian MIL → SIL → PIL → HIL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem yang stabil di grafik ideal Python otomatis stabil saat dipindah ke MCU 16-bit. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Software-in-the-Loop (SIL): menjalankan kode C asli terhadap plant virtual</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pengujian kode C produksi yang dikompilasi di PC host dan dihubungkan ke simulator fisika. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7B, pembaca dapat menjelaskan keunggulan SIL untuk menguji aritmetika fixed-point, saturasi, dan anti-windup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode yang dijalankan benar-benar berkas C produksi (bukan skrip model terpisah).</li>
    <li>Menangkap bug pembulatan, overflow integer, dan kesalahan transisi mode otomatis.</li>
    <li>Dapat dijalankan ratusan skenario gangguan jauh lebih cepat daripada waktu nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SIL (Software-in-the-Loop): eksekusi kode C target di PC host yang berpasangan dengan model plant perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kompilasi modul kendali C menjadi library atau eksekusi host. 2. Pasangkan keluaran aktuator ke persamaan plant virtual langkah demi langkah. 3. Bandingkan hasil terhadap kurva emas MIL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kode pengendali motor C langsung dijalankan terhadap model beban inersia di Python; terungkap bug integer wrap-around saat error negatif ekstrem. Latihan: apa perbedaan terbesar antara MIL dan SIL? Jawab: MIL menguji model konseptual, SIL menguji kode sumber C sesungguhnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7B: konsep pengantar SIL tanpa tutorial Simulink berbayar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7A; diikuti oleh PIL di 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus ke dua bahasa berbeda (Python dan C) tanpa menguji kesesuaian numerik keduanya. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Processor-in-the-Loop (PIL): memverifikasi eksekusi di silikon asli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengujian blok kode C yang dikompilasi dengan cross-compiler target dan dieksekusi di CPU MCU asli tanpa aktuator fisik. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7C, pembaca dapat mengenali bug khusus arsitektur target (FPU/fixed-point, compiler flag, siklus CPU) melalui PIL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode berjalan di MCU asli; input sensor dikirim dari PC lewat UART/SWD dan keluaran dikembalikan ke PC.</li>
    <li>Menangkap perbedaan perilaku compiler target (arm-none-eabi-gcc) dibanding compiler PC (gcc x86).</li>
    <li>Memberikan angka konsumsi siklus CPU nyata tiap langkah kendali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PIL (Processor-in-the-Loop): eksekusi kode terkompilasi di inti prosesor target yang bertukar data langkah-per-langkah dengan simulator host.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun firmware pembungkus tipis di MCU penerima input via serial. 2. Jalankan tiap siklus komputasi dan ukur siklus DWT. 3. Bandingkan keluaran dengan hasil SIL (harus identik/dalam toleransi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji PIL mengungkap fungsi trigonometri pada MCU memakai library float lunak yang 15× lebih lambat dari perkiraan host. Latihan: apakah PIL menguji perilaku sinyal listrik pin PWM dan ADC? Jawab: Tidak — itu ranah HIL (Bab 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7C: pengantar PIL; bukan spesifikasi protokol komunikasi vendor tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani 7B ke HIL di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan perbandingan keluaran angka SIL vs PIL sebelum memasang kode ke mesin fisik mahal. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Back-to-back testing untuk mendeteksi regresi numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan metode membandingkan keluaran dua versi kode (mis. referensi vs optimalisasi/fixed-point) dengan input identik. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7D, pembaca dapat menetapkan toleransi galat numerik maksimum (epsilon) pada uji back-to-back.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input uji direkam atau dibangkitkan deterministik lalu diumpankan ke model lama dan implementasi baru.</li>
    <li>Hitung galat maksimum |y_new − y_ref| di seluruh jendela waktu.</li>
    <li>Wajib lulus galat &lt;= toleransi yang ditetapkan (mis. &lt; 0,1%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Back-to-back test: uji komparasi dua implementasi berbeda menggunakan deret input yang persis sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan deret input dan output referensi emas ke berkas CSV. 2. Jalankan implementasi baru dengan CSV yang sama. 3. Gagal otomatis bila galat melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah filter IIR dari float ke fixed-point Q15 diuji back-to-back terhadap float; galat maksimum 0,04% (&lt; batas 0,1%) → lulus. Latihan: kapan kita harus memeriksa ulang apakah referensi emas perlu diperbarui? Jawab: ketika spesifikasi algoritma memang sengaja diubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7D: teknik komparasi numerik tingkat modul.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi konsistensi MIL→SIL→PIL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan rumus matematika demi kecepatan tanpa memeriksa apakah akurasi keluarannya menyimpang. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Kapan simulasi cukup vs kapan wajib lanjut ke perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kriteria biaya–risiko untuk memilih kedalaman simulasi yang proporsional bagi proyek. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 7E, pembaca dapat memutuskan secara rasional apakah proyek membutuhkan MIL/SIL saja atau sampai HIL penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek sederhana murah: unit test host + target test sudah memadai.</li>
    <li>Proyek aktuator berdaya besar/berbahaya (drone, inverter, rem): SIL + HIL wajib sebelum menyalakan daya penuh.</li>
    <li>Prinsip utama: simulasi melengkapi, bukan menggantikan sepenuhnya pengujian fisik akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Risk-based testing: penyesuaian kedalaman simulasi dan uji terhadap konsekuensi kerusakan fisik atau keselamatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai potensi kerusakan fisik dan biaya prototipe. 2. Semakin tinggi risiko/biaya kerusakan, semakin lengkap rantai MIL→SIL→PIL→HIL yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merusak satu modul inverter 3-fasa 400 V karena bug dead-time jauh lebih mahal daripada membangun jig simulasi SIL/HIL sederhana. Latihan: sebutkan 1 alasan mengapa uji fisik akhir tetap tak tergantikan walau HIL sudah lulus! Jawab: efek EMI nyata, panas, keausan mekanik, dan perilaku sensor asli.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 7E: panduan keputusan strategis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; membuka bahasan HIL penuh di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji langsung firmware pertama pada mesin berdaya tinggi tanpa lapisan simulasi sebelumnya. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Hardware-in-the-Loop (HIL) Pengantar untuk Kontrol &amp; Mekatronika</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menjelaskan konsep HIL: menghubungkan papan kendali fisik lengkap (I/O, PWM, CAN, ADC) ke simulator plant waktu-nyata untuk menguji skenario normal dan berbahaya secara aman.</p>
  <details>
  <summary><h3>A. Arsitektur dasar rig HIL: DUT, simulator plant, dan antarmuka I/O</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga blok fisik penyusun meja uji Hardware-in-the-Loop. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8A, pembaca dapat menggambar diagram blok hubungan sinyal listrik antara papan pengontrol dan simulator plant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DUT (Device Under Test): mikrokontroler/ECU produksi asli lengkap dengan firmware rilis dan rangkaian I/O fisik.</li>
    <li>Simulator plant real-time: komputer waktu-nyata yang meniru perilaku listrik sensor dan respons fisik mesin.</li>
    <li>Antarmuka pengkondisi sinyal: mengubah keluaran PWM/relay DUT menjadi input analog/pulsa ke simulator dan sebaliknya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>DUT: perangkat elektronik produksi yang diuji. Real-time plant simulator: perangkat keras pemodel beban fisik yang wajib merespons dalam batas waktu ketat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan output aktuator DUT (PWM/GPIO/CAN) ke input simulator. 2. Hubungkan output simulator (tegangan ADC/encoder/suhu) ke input sensor DUT. 3. Jalankan skenario uji otomatis dari PC pengawas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan pengontrol pompa dihubungkan ke simulator yang meniru tekanan pipa; saat DUT membuka katup, simulator menaikkan tegangan sensor tekanan palsu secara realistis. Latihan: apa beda utama HIL dibanding PIL? Jawab: HIL menjalankan sinyal listrik I/O fisik asli (PWM, ADC, CAN, noise) secara waktu nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8A: konsep pengantar HIL untuk insinyur kontrol/mekatronika.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 7; menjadi fondasi skenario fault injection di 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut uji laptop mengirim JSON lewat UART ke MCU sebagai 'HIL penuh' padahal pin I/O fisik tidak terlibat. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Fault injection: menyimulasikan kerusakan berbahaya dengan aman</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekuatan terbesar HIL: menyimulasikan kabel putus, sensor macet, dan arus lebih tanpa merusak mesin asli. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8B, pembaca dapat menyusun 5 skenario fault injection penting untuk sebuah mesin otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensor stuck-at (nilai beku), open-circuit (putus), short-to-GND/VCC, dan drift lambat.</li>
    <li>Gangguan komunikasi: paket CAN hilang, checksum rusak, atau keterlambatan burst.</li>
    <li>Verifikasi waktu reaksi pengamanan menuju safe state.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fault injection: penyuntikan kondisi gangguan buatan secara terkendali untuk memverifikasi mekanisme proteksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar mode kegagalan sensor/aktuator teratas. 2. Program simulator/relay injeksi untuk memicu tiap gangguan. 3. Verifikasi DUT masuk safe state sesuai batas waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulator menyuntikkan sinyal suhu melonjak dari 40 °C ke 120 °C dalam 10 ms untuk membuktikan DUT memutus relay pemanas &lt; 50 ms. Latihan: mengapa fault injection lebih aman dilakukan di HIL daripada di mesin sungguhan? Jawab: tidak ada risiko kebakaran, cedera, atau kerusakan komponen mekanik mahal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8B: perancangan skenario uji gangguan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 8A; dilengkapi panduan membangun HIL murah di 8C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan skenario 'happy path' di rig HIL dan melewatkan uji kegagalan sensor. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Membangun HIL sederhana berbiaya rendah untuk tim kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa prinsip HIL tak harus menunggu sistem ratusan juta rupiah: MCU kedua/DAQ sederhana sudah sangat efektif. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8C, pembaca dapat merancang konsep jig uji otomatis berbasis dua papan (DUT + Tester MCU) dan skrip Python.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan papan kedua (Tester MCU) atau modul I/O USB untuk membangkitkan sinyal sensor dan membaca respons pin DUT.</li>
    <li>Kendalikan seluruh urutan uji dan pencatatan PASS/FAIL melalui skrip Python pytest.</li>
    <li>Cocok untuk uji regresi malam hari (nightly run) di meja laboratorium.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Low-cost HIL jig: rig uji otomatis skala bangku memakai mikrokontroler pendamping dan relay/DAC sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan 5–10 pin paling kritis pada DUT. 2. Rakit konektor harness ke Tester MCU. 3. Tulis skenario uji otomatis dalam skrip Python.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji pengontrol pintu otomatis memakai STM32 Tester yang memicu sensor halangan dan mengukur waktu pembalikan arah motor via input capture. Latihan: sebutkan keterbatasan utama HIL murah dibanding sistem komersial! Jawab: kurang mampu menyimulasikan dinamika daya listrik ratusan volt atau model fisika mikrodetik yang sangat kompleks.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8C: solusi praktis tim kecil; detail kabel &amp; probe ada di Buku 65.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadikan HIL dapat diakses tanpa anggaran laboratorium besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda seluruh pengujian otomatis sampai perusahaan membeli rig HIL komersial mahal. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi waktu dan validasi keterbatasan model HIL</h3></summary>
  <p><strong>Catatan:</strong> Membahas risiko selisih waktu langkah simulator (time-step) dan pentingnya mengkalibrasi model terhadap data mesin nyata. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8D, pembaca dapat mengevaluasi apakah langkah waktu simulator cukup cepat untuk dinamika DUT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Time-step simulator idealnya 10×–20× lebih cepat dari frekuensi switching/sampling DUT yang diuji.</li>
    <li>Validasi model: bandingkan respons mesin asli dengan simulator agar tak terjadi 'false confidence'.</li>
    <li>Dokumentasikan fenomena fisik yang TIDAK dimodelkan oleh HIL.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simulator step size: interval pembaruan persamaan plant pada rig HIL waktu-nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek periode kendali tercepat DUT (mis. 1 ms). 2. Targetkan step size simulator &lt;= 50–100 µs. 3. Kalibrasi ulang konstanta model memakai rekaman uji lapangan nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika DUT mencuplik tekanan tiap 10 ms tetapi simulator baru memperbarui nilai tiap 50 ms, DUT akan membaca data tangga kasar yang tak realistis. Latihan: mengapa model HIL yang salah bisa lebih berbahaya daripada tidak ada HIL? Jawab: karena menimbulkan rasa aman palsu padahal tidak mencerminkan perilaku fisik asli.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8D: prinsip kesahihan simulasi waktu nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali ke validasi akhir di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai hasil lulus HIL 100% tanpa satu pun uji verifikasi singkat di unit fisik sebenarnya. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Mengintegrasikan keluaran HIL ke bukti verifikasi rilis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan format laporan otomatis hasil pengujian HIL (log timestamp, grafik, hash firmware) yang siap diaudit. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 8E, pembaca dapat menetapkan isi minimum berkas bukti uji penerimaan sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap laporan HIL wajib mencantumkan: versi firmware + SHA-256, versi skrip uji, tanggal, suhu ruang, dan daftar PASS/FAIL tiap ID persyaratan.</li>
    <li>Simpan grafik respons transien penting untuk bukti visual.</li>
    <li>Arsipkan bersama artefak rilis biner (Bab 11).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verification evidence: rekaman objektif terarsip yang membuktikan firmware telah melewati pengujian yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Otomatiskan ekspor hasil HIL ke format XML/JSON/PDF. 2. Tautkan kembali ke matriks RTM (Bab 1B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arsip rilis v1.4.0 memuat biner .bin, checksum SHA-256, log pytest HIL (48/48 PASS), dan grafik uji fault suhu. Latihan: informasi kunci apa yang wajib dicatat agar hasil HIL bisa ditelusuri ke commit kode persisnya? Jawab: Git commit hash dan nomor versi + checksum biner DUT.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 8E: tata kelola bukti uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; mengantar ke otomasi CI firmware di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil uji hanya di tangkapan layar sementara tanpa mengaitkannya dengan hash biner yang diuji. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Otomasi Continuous Integration (CI) untuk Firmware</h2></summary>
<p><strong>Catatan:</strong> Bab 9 memaparkan cara merakit pipeline CI otomatis (build lintas arsitektur, peringatan nol, unit test, coverage, static analysis, dan pengecekan ukuran biner) di setiap perubahan kode.</p>
  <details>
  <summary><h3>A. Anatomi pipeline CI firmware: tahap cepat ke tahap lambat</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan langkah CI agar kegagalan ringan (format, kompilasi, unit test) langsung memberi umpan balik dalam hitungan menit. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9A, pembaca dapat merancang diagram alur pipeline CI 5 tahap untuk proyek C tertanam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: Format check (clang-format) &amp; static analysis (cppcheck).</li>
    <li>Tahap 2: Host unit test + coverage gate (Ceedling/gcov).</li>
    <li>Tahap 3: Cross-compile target (arm-none-eabi-gcc -Werror) &amp; cek ukuran memori.</li>
    <li>Tahap 4 (opsional): On-target / HIL nightly test pada self-hosted runner.</li>
    <li>Tahap 5: Kemas artefak rilis (.elf/.bin/.hex + SHA-256).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CI (Continuous Integration): praktik mengintegrasikan dan menguji perubahan kode secara otomatis pada setiap commit/push.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan job dari yang paling cepat dan sering gagal ke yang paling lama. 2. Hentikan pipeline lebih awal (fail-fast) bila tahap awal gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: commit yang melanggar -Werror langsung ditolak di menit ke-1 tanpa membuang waktu antrean runner papan HIL fisik. Latihan: mengapa tahap cross-compile tetap wajib dijalankan walau semua unit test host sudah lulus? Jawab: karena compiler target dan pustaka vendor bisa memunculkan error/warning yang tak muncul di PC host.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9A: arsitektur pipeline umum (GitHub Actions/GitLab CI).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2–6 menjadi gerbang mutu otomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya build debug di CI sehingga bug rilis (-O2) baru ketahuan saat rilis resmi. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>B. Build deterministik dan reproducible builds</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjamin bahwa membangun commit yang sama di komputer mana pun menghasilkan biner identik bit-demi-bit. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9B, pembaca dapat mengendalikan versi compiler, container Docker, dan makro timestamp agar build dapat direproduksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci versi toolchain (mis. image Docker berisi arm-none-eabi-gcc versi pasti dan Ruby/Ceedling tetap).</li>
    <li>Hindari makro __DATE__ dan __TIME__ di dalam kode produksi karena membuat checksum biner berubah tiap kompilasi.</li>
    <li>Sematkan Git commit hash sebagai identitas versi internal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reproducible build: proses kompilasi yang selalu menghasilkan file biner dan hash identik dari kode sumber dan environment yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan toolchain di Dockerfile terversi. 2. Hapus ketergantungan path absolut dan timestamp build di kode biner. 3. Uji dengan membangun dua kali di runner bersih dan bandingkan SHA-256.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membangun tag v2.1.0 hari ini dan 12 bulan lagi di container yang sama menghasilkan berkas SHA-256 identik 100%. Latihan: apa akibat menyisipkan makro __TIME__ di firmware? Jawab: checksum biner selalu berubah setiap kali dikompilasi ulang sehingga menyulitkan verifikasi reproducible build.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9B: praktik build hygiene; detail keamanan supply-chain SLSA berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 9A; menyokong arsip artefak di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan toolchain yang terinstal acak di laptop pribadi masing-masing insinyur ('works on my machine'). (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Matriks build: menguji Debug, Release, dan varian perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Mengatur CI agar memeriksa sekaligus konfigurasi Debug, Release, dan revisi papan (mis. PCB rev A vs rev B). (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9C, pembaca dapat mencegah build salah satu varian rusak diam-diam akibat perubahan pada kode bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan fitur build matrix pada CI untuk menjalankan kombinasi (profil × papan).</li>
    <li>Mendeteksi lebih awal konflik `#ifdef` yang terlupakan pada varian perangkat keras lama.</li>
    <li>Simpan batas memori terpisah untuk masing-masing varian MCU.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Build matrix: konfigurasi CI paralel yang menguji banyak kombinasi flag, profil, atau target sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua konfigurasi produksi yang masih dirawat. 2. Daftarkan sebagai matriks pada workflow CI. 3. Pastikan semua hijau sebelum merge.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perubahan kode driver untuk PCB Rev B memutus kompilasi PCB Rev A karena satu `#ifdef` kurang — langsung tertangkap otomatis oleh CI matrix. Latihan: mengapa berbahaya hanya membangun satu varian terbaru di CI? Jawab: unit lama di lapangan masih membutuhkan pembaruan bug yang tetap bisa dikompilasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9C: otomasi konfigurasi multi-varian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 9A–9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji kompilasi varian Release sampai hari peluncuran produk. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>D. Self-hosted runner dan keamanan kabel/daya papan uji otomatis</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara menghubungkan papan MCU fisik secara aman ke sistem CI internal untuk pengujian malam hari. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9D, pembaca dapat menyiapkan isolasi dasar runner papan uji agar tak terganggu antrean ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan lock/concurrency group agar dua job CI tidak mengakses port serial/SWD papan yang sama bersamaan.</li>
    <li>Tambahkan hub USB berdaya terkendali agar skrip CI dapat melakukan power-cycle bersih bila papan hang.</li>
    <li>Jalankan uji fisik berat di jadwal nightly jika terlalu lambat untuk setiap push.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Self-hosted runner: komputer laboratorium lokal yang menjalankan job CI langsung ke perangkat keras fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfigurasi `concurrency` agar satu papan uji hanya melayani 1 job pada satu waktu. 2. Buat skrip pembersih/reset papan sebelum dan sesudah pengujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua Pull Request bersamaan tidak saling menimpa Flash papan STM32 karena job kedua menunggu antrean lock sampai job pertama tuntas. Latihan: mengapa runner papan fisik sebaiknya ditempatkan di jaringan lokal terbatas? Jawab: melindungi perangkat keras fisik dari eksekusi kode tak tepercaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9D: pengoperasian dasar laboratorium CI.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6A/8C dengan CI otomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan eksekusi paralel dua pipeline flashing ke satu probe SWD yang sama. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan metrik tren mutu di CI</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara melacak tren ukuran Flash/RAM, jumlah warning, durasi uji, dan cakupan kode dari waktu ke waktu. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 9E, pembaca dapat menggunakan tren metrik untuk melihat penurunan kualitas lebih awal sebelum menjadi krisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan artefak laporan JSON kecil berisi ukuran .text/.data/.bss dan % coverage per commit.</li>
    <li>Tetapkan ambang peringatan dini (mis. RAM naik &gt; 5% atau coverage turun &gt; 2%).</li>
    <li>Tinjau grafik tren bulanan bersama tim.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Quality trend: rekaman historis metrik build dan verifikasi lintas rilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak angka ukuran memori dan coverage di akhir CI. 2. Bandingkan otomatis terhadap branch utama (`main`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tren menunjukkan sisa Flash menyusut 3 KB/minggu selama 6 minggu berturut-turut sehingga tim segera menjadwalkan optimasi sebelum penuh. Latihan: metrik tren mana yang paling cepat membocorkan penambahan library tak sengaja? Jawab: lonjakan tajam ukuran segmen .text (Flash).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 9E: metrik manajemen mutu perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; mengantar ke penomoran versi SemVer di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek lulus/gagal biner di CI tanpa mencatat pergeseran ukuran memori dan cakupan kode. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Versioning Firmware dan Semantic Versioning (SemVer 2.0.0)</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menjelaskan standar penomoran rilis firmware yang tegas menggunakan Semantic Versioning 2.0.0, tag Git, dan metadata build untuk pelacakan lapangan.</p>
  <details>
  <summary><h3>A. Aturan resmi SemVer 2.0.0: MAJOR.MINOR.PATCH</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arti ketiga angka versi terhadap kompatibilitas antarmuka protokol, format konfigurasi, dan perangkat keras. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10A, pembaca dapat menentukan angka versi berikutnya dengan benar untuk setiap jenis perubahan firmware.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MAJOR (X): naik bila ada perubahan tak kompatibel mundur (breaking change protokol, format memori kalibrasi, atau API publik).</li>
    <li>MINOR (Y): naik bila ada fitur baru yang kompatibel mundur (termasuk menandai deprecated).</li>
    <li>PATCH (Z): naik bila hanya perbaikan bug kompatibel mundur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SemVer 2.0.0: spesifikasi penomoran X.Y.Z tanpa angka nol di depan (contoh benar 1.10.0, bukan 1.010.0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai perubahan paling berisiko sejak rilis terakhir. 2. Naikkan hanya 1 tingkat tertinggi (saat MAJOR naik, reset MINOR &amp; PATCH ke 0; saat MINOR naik, reset PATCH ke 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rilis 1.4.2 mendapat perbaikan bug pembulatan sensor → 1.4.3. Jika ditambah perintah UART baru yang kompatibel → 1.5.0. Jika format bingkai UART diubah total → 2.0.0. Latihan: apa versi setelah 2.3.7 bila ada fitur baru kompatibel mundur? Jawab: 2.4.0.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10A: spesifikasi resmi SemVer 2.0.0.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 9; langsung dipakai dalam pengemasan rilis di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah angka versi sembarangan menurut selera pemasaran atau menimpa isi berkas biner pada nomor versi yang sudah dirilis. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
  <details>
  <summary><h3>B. Pra-rilis (alpha, beta, rc) dan metadata build</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan konvensi resmi menandai versi uji coba serta urutan prioritas (precedence) antar-versi. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10B, pembaca dapat mengurutkan versi pra-rilis dan menyematkan hash commit lewat tanda plus (+).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pra-rilis: tambahkan tanda hubung setelah PATCH (mis. 1.0.0-alpha.1 &lt; 1.0.0-beta.2 &lt; 1.0.0-rc.1 &lt; 1.0.0).</li>
    <li>Metadata build: tambahkan tanda plus (mis. 1.2.0+g8a4f2c) — diabaikan saat membandingkan urutan versi.</li>
    <li>Versi 0.y.z menandakan pengembangan awal di mana antarmuka belum dianggap stabil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pre-release identifier: penanda ketidakstabilan sebelum rilis resmi. Build metadata: informasi pelengkap pasca tanda +.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan -rc.1, -rc.2 untuk kandidat uji penerimaan akhir sebelum memotong tag rilis stabil. 2. Sematkan commit hash pendek pada metadata build.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh urutan benar: 1.0.0-alpha &lt; 1.0.0-alpha.1 &lt; 1.0.0-beta.2 &lt; 1.0.0-beta.11 &lt; 1.0.0-rc.1 &lt; 1.0.0. Latihan: mana yang lebih tinggi menurut SemVer: 1.2.0+001 atau 1.2.0+002? Jawab: Setara (metadata build diabaikan dalam presedensi).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10B: aturan presedensi SemVer 2.0.0.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10A; terhubung ke Git tag dan changelog di 10C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap versi 1.0.0-rc.1 memiliki presedensi lebih tinggi daripada 1.0.0. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
  <details>
  <summary><h3>C. Git tagging, cabang rilis, dan changelog bermakna</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara mengunci kode sumber tepat pada commit rilis menggunakan annotated tag dan mencatat perubahan bagi tim. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10C, pembaca dapat mengelola cabang pemeliharaan (hotfix) untuk versi lama yang masih terpasang di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan annotated tag (`git tag -a v1.2.0 -m ...`) agar informasi pembuat dan tanggal tersimpan permanen.</li>
    <li>Cabang rilis (release/v1.x) memungkinkan merilis hotfix 1.2.1 tanpa menarik fitur mentah dari branch pengembangan utama.</li>
    <li>Sediakan CHANGELOG.md terstruktur (Added, Changed, Fixed, Security, Known Issues).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Annotated tag: objek Git permanen bertanda tangan/pesan sebagai penanda resmi titik rilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bekukan fitur pada release candidate. 2. Setelah seluruh verifikasi lulus, buat annotated tag `vX.Y.Z`. 3. Bangun artefak final dari tag tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika pelanggan dengan v1.2.0 melapor bug kritis saat tim sudah mengembangkan v2.0, buat hotfix v1.2.1 di cabang release/v1.2 tanpa merusak pekerjaan v2.0. Latihan: mengapa tag yang sudah dipublikasikan tidak boleh dipindah ke commit lain? Jawab: merusak integritas dan keterlacakan biner yang sudah beredar.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10C: alur kerja Git praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menamai berkas biner `firmware_final_fix2_revisi_baru.bin` tanpa nomor versi maupun tag Git. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
  <details>
  <summary><h3>D. Kompatibilitas versi perangkat keras (HW Rev) dan firmware</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mencegah firmware untuk PCB Rev B dipasang secara tidak sengaja pada PCB Rev A yang memiliki pinout berbeda. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10D, pembaca dapat merancang pengecekan ID revisi papan (strap resistor/ADC) saat boot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri pengenal revisi perangkat keras (HW_REV) melalui pin strap atau tabel informasi pabrik (OTP/EEPROM).</li>
    <li>Sertakan target HW_REV yang didukung di dalam header manifest biner firmware.</li>
    <li>Bootloader wajib menolak memasang firmware bila HW_REV tidak cocok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hardware–firmware compatibility matrix: tabel pasangan versi PCB yang kompatibel dengan tiap rentang versi firmware.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan enum HW_REV pada perangkat keras sejak desain awal. 2. Periksa kecocokan di bootloader dan catat pada dokumentasi rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PCB Rev B membalik polaritas kontrol relay dibanding Rev A; manifest firmware Rev B ditandai `hw_id=0x02` sehingga ditolak otomatis oleh unit Rev A. Latihan: mengapa pengecekan kompatibilitas di sisi bootloader sangat penting pada sistem OTA? Jawab: mencegah pembaruan salah sasaran yang dapat melumpuhkan ratusan unit sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10D: koordinasi antarmuka HW–FW tingkat sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pengemasan aman di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan satu file biner tanpa penanda kompatibilitas perangkat keras untuk banyak revisi papan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Menyematkan informasi versi ke dalam biner (runtime &amp; binary header)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membuat perangkat dapat melaporkan versi persisnya lewat perintah serial maupun pembacaan langsung berkas .bin. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 10E, pembaca dapat menyertakan struct metadata tetap (versi, commit hash, HW_REV) di sektor flash tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taruh struct `fw_info_t` pada alamat tetap melalui linker script agar mudah dibaca bootloader maupun alat produksi.</li>
    <li>Laporkan versi lewat protokol diagnostik (`VER?` → `v1.4.2+g9c12ab hw=2`).</li>
    <li>Mempercepat triase keluhan pelanggan di lapangan secara drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Binary header/metadata: blok data tetap di dalam berkas firmware berisi versi, ukuran, CRC, dan tanda pengenal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan struct tetap ber-endianness jelas. 2. Tempatkan di bagian linker khusus. 3. Baca otomatis oleh skrip pengemasan rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi lapangan cukup mengirim perintah `VER?` untuk langsung mengetahui unit berjalan pada `v1.4.2+g9c12ab` dan tahu bug mana yang sudah tertambal. Latihan: mengapa menyertakan hash commit pendek bersama SemVer sangat berguna? Jawab: mengidentifikasi secara tunggal commit kode bila ada build uji coba bernomor PATCH sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 10E: struktur metadata biner dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; mengantar ke Release Checklist &amp; OTA di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan versi hanya pada label stiker casing fisik tanpa pernah menyematkannya ke dalam firmware. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Release Checklist, Integritas Biner, dan Pembaruan Aman (OTA)</h2></summary>
<p><strong>Catatan:</strong> Bab 11 memaparkan gerbang persetujuan rilis produksi, pemeriksaan integritas checksum/tanda tangan kriptografis, serta mekanisme rollback aman.</p>
  <details>
  <summary><h3>A. Release checklist wajib sebelum menyetujui biner produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh verifikasi Bab 2–10 ke dalam satu lembar gerbang rilis yang terukur dan dapat diaudit. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11A, pembaca dapat menjalankan review rilis objektif tanpa melompati pemeriksaan penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Build reproducible dari Git tag bersih, 0 error &amp; 0 warning (-Werror), static analysis bersih.</li>
    <li>Seluruh unit test, coverage gate, target test, dan skenario HIL lulus tanpa cacat kritis terbuka.</li>
    <li>Ukuran Flash/RAM, stack high-water mark, dan timing WCET berada dalam margin aman.</li>
    <li>Manifest artefak lengkap: .elf, .bin, .map, SHA-256, CHANGELOG, dan catatan kompatibilitas HW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Release gate: daftar periksa wajib dengan keputusan biner GO / NO-GO sebelum biner diserahkan ke produksi atau pengguna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa bukti aktual tiap baris checklist (bukan klaim lisan). 2. Tanda tangani persetujuan rilis bila semua syarat kritis terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rilis v2.0.0 ditahan sementara (NO-GO) karena berkas `.elf` dan `.map` belum diarsipkan bersama `.bin` sehingga crash dump masa depan tak bisa di-decode. Latihan: mengapa berkas `.elf` wajib ikut diarsipkan walau yang di-flash ke pabrik hanya `.bin`? Jawab: `.elf` menyimpan simbol debug untuk menerjemahkan alamat PC saat terjadi HardFault di lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11A: gerbang kualitas rilis perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 2–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah satu baris 'perbaikan kecil' setelah rilis lulus checklist tanpa menjalankan ulang rangkaian uji. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Checksum integritas (CRC32/SHA-256) dan pengenalan tanda tangan digital</h3></summary>
  <p><strong>Catatan:</strong> Membedakan deteksi kerusakan data akibat gangguan transmisi (CRC/SHA) dari autentikasi keaslian pembuat firmware (signature). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11B, pembaca dapat menjelaskan mengapa CRC32 saja tidak cukup melindungi produk terkoneksi internet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CRC32/SHA-256: memastikan biner tidak rusak selama transfer atau penyimpanan flash.</li>
    <li>Tanda tangan digital asimetris (mis. ECDSA/Ed25519): memastikan biner benar-benar berasal dari pengembang resmi.</li>
    <li>Bootloader memverifikasi hash + signature sebelum mengizinkan firmware baru berjalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Image verification: pemeriksaan keutuhan (integritas) dan keaslian (autentikasi) berkas firmware sebelum dieksekusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung hash SHA-256 dari biner final. 2. Tandatangani hash memakai kunci privat yang disimpan aman di luar repositori. 3. Sematkan kunci publik di bootloader perangkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: file .bin terpotong 100 byte saat unduhan OTA langsung ditolak oleh cek CRC32/SHA-256 sehingga unit tak mengalami brick. Latihan: bisakah penyerang memodifikasi biner dan menghitung ulang CRC32 sendiri? Jawab: Bisa — itulah mengapa tanda tangan digital kriptografis diperlukan untuk autentikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11B: konsep keamanan rilis tingkat pengantar; bukan implementasi kriptografi detail.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 10E; mendasari mekanisme pembaruan aman di 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan kunci privat penandatanganan firmware di dalam repositori Git publik atau bersama kode bootloader. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Strategi pembaruan dual-bank (A/B) dan rollback otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan desain pembaruan firmware tahan gagal listrik di mana kegagalan boot versi baru otomatis kembali ke versi lama yang sehat. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11C, pembaca dapat menghitung kebutuhan Flash untuk skema A/B dan merancang flag konfirmasi boot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Flash dibagi menjadi: Bootloader + Bank A (aktif) + Bank B (kandidat unduhan).</li>
    <li>Setelah firmware baru terunduh utuh ke Bank B, bootloader mencoba boot sekali dalam status 'trial/unconfirmed'.</li>
    <li>Jika aplikasi baru gagal memanggil konfirmasi sehat (mis. kena watchdog reset), bootloader otomatis kembali (rollback) ke Bank A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Atomic rollback: kemampuan perangkat pulih sendiri ke versi firmware sebelumnya yang terbukti stabil jika versi baru gagal boot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Alokasikan dua partisi aplikasi berukuran sama. 2. Hanya tandai versi baru permanen setelah uji mandiri internal (self-test) lulus pasca-boot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya padam saat pembaruan OTA baru mencapai 60% di Bank B → saat listrik menyala lagi, Bank A tetap 100% utuh dan mesin langsung bekerja normal. Latihan: berapa kapasitas Flash minimum yang dibutuhkan bila aplikasi sebesar 200 KB dan bootloader 32 KB memakai dual-bank? Jawab: 32 + 200 + 200 = 432 KB (pilih MCU &gt;= 512 KB).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11C: arsitektur konseptual bootloader/OTA.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke ketahanan daya Bab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menimpa langsung satu-satunya partisi aplikasi aktif saat mengunduh update sehingga putus jaringan membuat unit mati total. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Rollout bertahap (staged rollout) untuk armada perangkat IoT</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan praktik merilis pembaruan secara bertahap (1% → 10% → 50% → 100%) untuk membatasi dampak jika muncul bug tersembunyi. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11D, pembaca dapat menyusun rencana peluncuran bertahap beserta indikator penghentian darurat (abort criteria).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari armada uji internal (canary), lalu kelompok kecil pelanggan (pilot).</li>
    <li>Pantau tingkat kegagalan boot, jumlah reset watchdog, dan laporan error selama masa tunggu (bake time).</li>
    <li>Hentikan distribusi seketika bila metrik error melampaui ambang batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Staged rollout: penyebaran versi firmware baru secara bertingkat ke sebagian kecil populasi sebelum penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ukuran gelombang dan masa pantau (mis. 48–72 jam per tahap). 2. Tetapkan syarat otomatis pause rollout (mis. crash rate &gt; 0,5%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rilis v3.0.0 ke 5% unit menemukan bug langka pada revisi sensor tertentu; rollout langsung dihentikan sehingga 95% armada tetap aman. Latihan: mengapa penting menunggu bake time antar-gelombang? Jawab: agar bug yang baru muncul setelah puluhan jam operasi sempat terdeteksi sebelum seluruh unit terkena.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11D: strategi operasional rilis armada.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian rilis Bab 11; membuka bahasan regresi &amp; field issue di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendorong pembaruan otomatis langsung ke 100% pelanggan pada Jumat sore tanpa pemantauan. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
  <details>
  <summary><h3>E. Arsip artefak rilis dan pencatatan reproduksi jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan benda digital apa saja yang wajib disimpan permanen selama masa dukungan produk (5–10 tahun). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 11E, pembaca dapat menyusun struktur folder arsip rilis resmi perusahaan yang rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib diarsip: biner produksi (.bin/.hex), berkas simbol (.elf/.map), daftar hash SHA-256, konfigurasi build, hasil tes CI/HIL, dan CHANGELOG.</li>
    <li>Beri izin baca-saja (immutable) agar arsip lama tak sengaja tertimpa.</li>
    <li>Memungkinkan investigasi bug pelanggan bertahun-tahun setelah produk terjual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Release bundle: paket lengkap tak terubah berisi biner, simbol debug, bukti uji, dan metadata rilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan setiap release bundle di penyimpanan tercadangkan berpenamaan `produk-vX.Y.Z-hwR`. 2. Uji pembukaan kembali berkas arsip setidaknya sekali setahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelanggan pabrik melaporkan error pada unit buatan 2023 dengan firmware v1.1.0; insinyur langsung membuka arsip v1.1.0 beserta `.elf`-nya untuk mendiagnosis alamat HardFault. Latihan: mengapa hanya menyimpan file `.bin` tanpa `.elf` dan `.map` adalah kesalahan fatal? Jawab: tanpa simbol di `.elf`/`.map`, alamat memori crash tidak dapat diterjemahkan ke baris kode.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 11E: manajemen artefak perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; mengantar ke pengelolaan bug lapangan di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan biner produksi hanya tersimpan di folder Downloads laptop seorang insinyur. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Uji Regresi dan Pelacakan Isu Lapangan (Field Issue Tracking)</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mengajarkan cara mengubah setiap bug yang lolos ke lapangan menjadi pengetahuan permanen melalui reproduksi, regresi otomatis, dan klasifikasi keparahan.</p>
  <details>
  <summary><h3>A. Anatomi laporan bug lapangan yang dapat ditindaklanjuti</h3></summary>
  <p><strong>Catatan:</strong> Menyusun templat pencatatan keluhan teknis agar pengembang tidak terjebak pada laporan samar seperti 'mesin kadang error'. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12A, pembaca dapat merancang formulir laporan isu berisi 6 kolom esensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Versi firmware lengkap (SemVer + hash) dan revisi HW.</li>
    <li>Gejala spesifik, langkah reproduksi, frekuensi kejadian, dan kondisi lingkungan (suhu/tegangan/beban).</li>
    <li>Lampiran bukti: alasan reset, crash dump PC/LR, atau log serial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Actionable bug report: laporan cacat yang cukup lengkap bagi pengembang untuk mengulang dan melokalisasi masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan identitas versi &amp; HW. 2. Minta rekaman log atau langkah kejadian berurutan. 3. Pisahkan fakta teramati dari dugaan penyebab.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan baik menyebut `v1.4.2+g9c12ab, HW rev 2, reset watchdog terjadi 1× tiap ~6 jam saat suhu panel &gt; 55 °C, reset_reason=IWDG`. Latihan: sebutkan 1 informasi paling krusial yang wajib ditanyakan pertama kali saat menerima laporan bug lapangan! Jawab: nomor versi firmware dan revisi perangkat keras yang terpasang.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12A: tata kelola laporan bug teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 11; mendasari klasifikasi prioritas di 12B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani laporan bug langsung dengan menebak-nebak kode tanpa mencatat versi firmware unit yang bermasalah. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi keparahan (Severity) dan prioritas perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keparahan teknis (seberapa parah dampak bug) dari prioritas bisnis (seberapa cepat harus ditambal). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12B, pembaca dapat mengklasifikasikan daftar isu lapangan ke dalam kelas S1–S4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S1 (Kritis/Safety): membahayakan manusia, merusak perangkat, atau brick massal → hentikan rilis / hotfix segera.</li>
    <li>S2 (Tinggi): fungsi utama lumpuh tanpa solusi sementara (workaround).</li>
    <li>S3 (Sedang): fungsi terganggu tetapi ada workaround jelas.</li>
    <li>S4 (Rendah): cacat kosmetik atau pesan tampilan minor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Severity: tingkat keparahan dampak teknis. Priority: urutan pengerjaan perbaikan berdasarkan urgensi bisnis dan risiko.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai dampak keselamatan dan fungsi terlebih dahulu. 2. Semua isu S1 wajib memicu analisis akar masalah (root cause analysis) penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bug yang membuat proteksi arus lebih gagal pada kondisi ekstrem = S1; teks satuan di layar LCD salah ketik = S4. Latihan: bolehkah merilis versi baru dengan satu isu S1 yang masih berstatus terbuka? Jawab: Tidak pernah boleh.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12B: taksonomi triase isu lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 12A; mengantar ke pencegahan regresi di 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan perbaikan bug kosmetik S4 lebih dulu sementara isu stabilitas S2 terus tertunda. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Mengubah bug lapangan menjadi uji regresi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan emas kualitas: setiap bug yang diperbaiki wajib disertai satu kasus uji baru yang tadinya gagal lalu menjadi lulus. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12C, pembaca dapat memastikan bug yang sama tidak pernah hidup kembali di rilis masa depan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah: (1) tulis tes otomatis yang mereproduksi bug; (2) pastikan tes GAGAL pada kode lama; (3) perbaiki kode; (4) pastikan tes LULUS dan masuk permanen ke suite CI.</li>
    <li>Seiring waktu, suite regresi menjadi benteng pertahanan paling bernilai milik tim.</li>
    <li>Efektif mencegah munculnya kembali bug lama saat melakukan refactoring.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Regression test: kasus uji otomatis yang menjaga perilaku yang pernah diperbaiki agar tidak rusak kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isolasi skenario pemicu bug. 2. Tambahkan ke unit test host (pilihan utama) atau target/HIL test. 3. Tautkan ID tiket bug ke komentar nama tes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bug overflow konversi suhu pada -40 °C dilaporkan pelanggan → tambahkan test_temp_minus_40_no_overflow() ke suite Unity sehingga selamanya terjaga oleh CI. Latihan: mengapa penting membuktikan tes baru benar-benar GAGAL sebelum kode diperbaiki? Jawab: memastikan tes tersebut benar-benar menguji akar bugnya, bukan kebetulan selalu lulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12C: praktik rekayasa regresi perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali Bab 3 (Unity) dan Bab 9 (CI).</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki bug di lapangan secara terburu-buru tanpa menambahkan satu pun kasus uji regresi. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>D. Analisis akar masalah (5 Whys &amp; CAPA) untuk bug berulang</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pendekatan melacak bukan hanya baris kode yang salah, tetapi celah proses yang membiarkan bug itu lolos sampai ke pelanggan. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12D, pembaca dapat melakukan post-mortem singkat tanpa menyalahkan individu (blameless).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanyakan 'Mengapa?' berturut-turut hingga menemukan penyebab sistemik (mis. tidak ada uji batas, tidak ada timeout, CI tak memeriksa varian Release).</li>
    <li>Hasilkan tindakan korektif &amp; preventif (CAPA) yang konkret.</li>
    <li>Ubah proses (bukan sekadar pesan 'lain kali lebih hati-hati').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CAPA (Corrective and Preventive Action): perbaikan langsung terhadap masalah saat ini sekaligus pencegahan struktural agar tak terulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kronologi kejadian. 2. Gali penyebab teknis dan penyebab proses. 3. Tetapkan 1–2 perbaikan terukur pada CI/checklist/review.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bug stack overflow lolos karena configCHECK_FOR_STACK_OVERFLOW dimatikan di build produksi dan tak ada uji beban puncak → CAPA: aktifkan metode 2 + tambah skenario soak test di release gate. Latihan: mengapa 'lebih teliti saat coding' bukan tindakan preventif yang efektif? Jawab: tidak menambah jaring pengaman otomatis ketika insinyur kelelahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12D: analisis proses mutu perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan release gate Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan investigasi begitu satu baris patch berhasil tanpa memeriksa bagaimana bug itu bisa lolos verifikasi. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Mengelola hotfix dan komunikasi rilis perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur mengeluarkan patch cepat (PATCH SemVer) tanpa merusak kestabilan atau membingungkan pengguna. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 12E, pembaca dapat menyusun catatan rilis perbaikan (release note) yang ringkas dan jujur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terapkan perubahan sekecil mungkin di cabang rilis lama untuk menekan risiko regresi baru.</li>
    <li>Wajib tetap melewati seluruh rangkaian uji otomatis + uji regresi spesifik bug.</li>
    <li>Tulis release note jelas: gejala yang diperbaiki, siapa yang terdampak, dan instruksi upgrade.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hotfix: rilis perbaikan darurat bernomor PATCH yang dipisahkan dari pengembangan fitur baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cabangkan dari tag versi terdampak. 2. Terapkan patch minimal + tes regresi. 3. Rilis dengan nomor PATCH naik (+1) dan arsipkan artefak lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memperbaiki crash timeout I2C pada v1.4.2 menjadi v1.4.3 tanpa menyelipkan fitur Bluetooth yang belum matang dari v1.5.0. Latihan: bahaya apa bila menyelipkan fitur baru ke dalam rilis hotfix darurat? Jawab: memperbesar risiko memunculkan bug baru saat pelanggan hanya butuh perbaikan cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 12E: manajemen patch rilis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; mengantar ke topik khusus dan sintesis akhir Bab 13–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim hotfix darurat langsung dari laptop tanpa melewati pengujian otomatis CI. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Fuzz Testing dan Pengujian Ketahanan Protokol</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membahas pengujian input rusak, terpotong, atau acak (fuzzing) untuk memastikan parser serial, paket jaringan, dan antarmuka konfigurasi tak pernah crash.</p>
  <details>
  <summary><h3>A. Mengapa pengujian 'happy path' gagal menjaga parser komunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kerentanan umum parser biner/ASCII terhadap panjang palsu, karakter null, dan byte tak terduga akibat EMI. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13A, pembaca dapat menyebutkan 4 kelas input korup yang wajib dihadapi setiap parser tertanam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang payload 0 atau melebihi kapasitas buffer (buffer overflow).</li>
    <li>Pola byte terpotong di tengah paket lalu tiba-tiba disusul header paket baru.</li>
    <li>Checksum/CRC salah tetapi isi header terlihat valid.</li>
    <li>Pengiriman byte terus-menerus tanpa penanda akhir (end-of-frame).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defensive parsing: validasi ketat panjang, rentang, dan checksum sebelum memproses isi paket.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit setiap fungsi parser untuk pengecekan batas indeks buffer sebelum menulis. 2. Pastikan state machine selalu bisa kembali ke state HUNT_HEADER dari kondisi error.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paket header valid 0xAA dengan field LEN = 250 masuk ke buffer 32 byte; parser defensif langsung membuang paket dan mereset state tanpa menulis melewati batas array. Latihan: sebutkan 1 pemicu nyata byte korup pada lingkungan pabrik selain serangan siber! Jawab: derau elektromagnetik (EMI) dari inverter/motor atau kabel kendor.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13A: ketahanan parser protokol tertanam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian BVA di Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai field panjang (`len`) dari paket jaringan eksternal tanpa membandingkannya dengan ukuran buffer. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>B. Pengantar fuzz testing di komputer host</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menyuntikkan ribuan hingga jutaan urutan byte acak/termutasi ke parser C yang dikompilasi dengan AddressSanitizer (ASan). (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13B, pembaca dapat menangkap bug buffer overflow tersembunyi jauh lebih cepat daripada pengujian manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>AddressSanitizer (ASan) dan UndefinedBehaviorSanitizer (UBSan) menangkap akses keluar-batas memori seketika di host.</li>
    <li>Fuzzing sederhana (Python/libFuzzer) cukup membungkus fungsi `parse_bytes(const uint8_t*, size_t)`.</li>
    <li>Simpan input pemicu crash sebagai uji regresi permanen di Unity.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fuzzing: teknik pengujian otomatis dengan memberi input acak/termutasi massal guna memicu crash atau perilaku tak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kompilasi parser C dengan `-fsanitize=address,undefined`. 2. Umpankan 100.000 paket acak/termutasi dari skrip penguji. 3. Perbaiki setiap crash atau peringatan UBSan yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fuzzing 50.000 paket acak langsung menemukan bug off-by-one `idx &lt;= MAX_LEN` pada parser perintah AT dalam waktu &lt; 3 detik. Latihan: mengapa UBSan sangat berguna dipasangkan dengan unit test C? Jawab: karena langsung menangkap integer overflow, shift salah, dan null dereference yang kadang tak menimbulkan crash di host.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13B: fuzzing host tingkat pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 13A; terhubung ke keamanan rilis.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan uji fuzzing sekali lalu tidak menyimpan seed input yang pernah memicu crash sebagai regression test. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>C. Sanitizer memori (ASan &amp; UBSan) dalam suite uji CI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan mengaktifkan flag sanitizer otomatis pada build host CI tanpa menambah beban ke biner MCU. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13C, pembaca dapat membedakan sanitizer (berjalan di host) dari kode produksi MCU.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ASan mendeteksi use-after-free, stack/heap buffer overflow, dan memory leak pada build host.</li>
    <li>UBSan mendeteksi pembagian nol, shift bit ilegal, dan overflow integer bertanda.</li>
    <li>Nol biaya Flash/RAM pada mikrokontroler akhir karena hanya aktif saat uji host.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sanitizer: instrumentasi runtime kompiler GCC/Clang untuk mendeteksi cacat memori dan undefined behavior.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan target uji CI kedua dengan flag `-fsanitize=address,undefined -fno-omit-frame-pointer`. 2. Gagal otomatis bila sanitizer mencetak temuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membaca elemen ke-17 dari array 16 elemen yang 'kebetulan' tidak crash di tes normal langsung menghentikan tes dengan laporan baris tepat berkat ASan. Latihan: apakah ASan diaktifkan pada firmware final yang di-flash ke STM32F4? Jawab: Tidak, ASan berjalan pada pengujian di PC host.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13C: fitur GCC/Clang host.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pipeline CI Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira binary lulus tanpa sanitizer berarti bebas buffer overflow tersembunyi. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>D. Uji ketahanan antarmuka komunikasi fisik (noise &amp; kabel lepas)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pengujian parser logis dengan skenario gangguan fisik pada jalur UART/RS-485/CAN. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13D, pembaca dapat menyusun skenario cabut-pasang kabel dan lonjakan byte sampah di rig target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cabut kabel saat komunikasi aktif lalu sambung kembali: perangkat harus pulih otomatis tanpa reset manual.</li>
    <li>Uji banjir byte 0xFF/0x00 pada baud rate salah.</li>
    <li>Pastikan counter error diagnostik naik tanpa memicu interrupt storm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cable-pull test: pengujian ketahanan fisik dengan memutus dan menyambung ulang kabel sensor/bus saat mesin berjalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai transaksi normal. 2. Putus kabel 5 detik, sambung lagi. 3. Verifikasi data kembali normal dalam waktu &lt; timeout pemulihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencabut jalur RS-485 selama 10 detik saat uji target memastikan state machine beralih ke mode offline aman lalu otomatis sinkron ulang saat disambung. Latihan: gejala apa yang menandakan driver UART gagal pulih pasca noise fisik? Jawab: bit Overrun Error (ORE) tak dibersihkan sehingga berhenti menerima data selamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13D: pengujian ketahanan antarmuka dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian error komunikasi Buku 63 Bab 13D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mencabut kabel sensor satu kali pun sebelum perangkat dikirim ke lokasi pabrik. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Batas pengujian keamanan dasar untuk perangkat terkoneksi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kesadaran keamanan minimum (autentikasi update, penonaktifan debug SWD di produksi, input sanitization). (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 13E, pembaca dapat memeriksa 4 daftar keamanan dasar sebelum rilis produk IoT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nonaktifkan/kunci antarmuka debug SWD/JTAG (RDP/readout protection) pada unit produksi komersial.</li>
    <li>Jangan menyimpan kata sandi/kunci rahasia dalam teks polos di source code.</li>
    <li>Validasi seluruh perintah jaringan dan batasi hak akses.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Readout Protection (RDP): fitur perangkat keras MCU untuk mencegah pihak luar membaca isi Flash melalui probe SWD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan perlindungan baca Flash pada produksi massal (pastikan prosedur recovery pabrik tetap jelas). 2. Periksa tidak ada credential hardcoded.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengaktifkan RDP level 1 pada STM32 melindungi firmware rahasia perusahaan dari penyalinan mudah di lapangan. Latihan: risiko apa jika mengaktifkan kunci debug permanen (RDP level 2) tanpa pengujian matang? Jawab: unit tidak dapat di-debug atau di-flash ulang lewat SWD jika ditemukan bug kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 13E: pengenalan hygiene keamanan produksi; bukan uji penetrasi siber penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; mengantar ke uji pabrik (EoL) di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan perangkat IoT komersial ke pelanggan dengan port debug terbuka lebar dan password default di kode. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Pengujian Produksi Massal (End-of-Line / EoL Test)</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membedakan verifikasi desain (apakah rancangan benar?) dari pengujian pabrik (apakah setiap unit PCB hasil solder berfungsi bebas cacat manufaktur?).</p>
  <details>
  <summary><h3>A. Perbedaan verifikasi desain vs uji produksi massal (EoL)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa unit yang lulus desain tetap memerlukan tes cepat otomatis di akhir lini perakitan. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14A, pembaca dapat merancang sasaran uji EoL yang singkat (10–60 detik) untuk menangkap cacat perakitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi desain menguji algoritma dan batas kinerja; uji EoL menangkap solder dingin, komponen terbalik, atau jembatan timah.</li>
    <li>Waktu siklus EoL harus cepat agar biaya produksi per unit tetap rendah.</li>
    <li>Setiap unit wajib menghasilkan catatan lulus/gagal terhubung ke nomor seri (serial number).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EoL (End-of-Line) Test: pengujian otomatis fungsional akhir pada setiap unit jadi sebelum dikemas dan dikirim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fokus pada konektivitas semua pin, sensor, catu daya, dan memori. 2. Hindari soak test panjang di lini perakitan; pindahkan ke sampling acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji EoL 20 detik memeriksa arus diam, tegangan rel 3,3 V, ID WHO_AM_I sensor I2C, loopback UART, dan memori Flash. Latihan: cacat jenis apa yang paling sering ditangkap uji EoL namun tak muncul di simulasi SIL/HIL? Jawab: cacat manufaktur seperti pin IC tidak tersolder atau resistor bernilai salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14A: konsep uji manufaktur tingkat dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 13; melengkapi alur dari desain ke pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai seluruh rangkaian uji HIL 30 menit di lini perakitan sehingga produksi tersendat parah. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Prosedur built-in self-test (BIST) saat boot dan mode pabrik</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menanam rutinitas uji mandiri singkat di firmware untuk memeriksa kesehatan silikon dan periferal utama. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14B, pembaca dapat membedakan self-test boot normal (&lt; 50 ms) dari mode diagnostik pabrik penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>POST (Power-On Self-Test): cek integritas CRC Flash aplikasi, cek rel tegangan, dan respons sensor utama saat menyala.</li>
    <li>Mode uji pabrik: diaktifkan lewat pin strap/perintah khusus untuk menguji semua aktuator dan LED secara aman.</li>
    <li>Hasil uji dikirim dalam format JSON/teks terstruktur ke komputer operator pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>POST: pemeriksaan mandiri otomatis setiap kali perangkat dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan uji non-destruktif cepat (POST) dari uji aktuator gerak (hanya mode pabrik). 2. Kunci akses mode pabrik pada unit yang sudah dikirim bila berisiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat boot, POST memverifikasi CRC32 seluruh kode Flash dalam 12 ms dan membaca chip ID akselerometer sebelum mengizinkan motor berputar. Latihan: mengapa uji gerak penuh aktuator tidak boleh otomatis berjalan di setiap POST pelanggan? Jawab: dapat mengejutkan atau membahayakan operator ketika listrik tiba-tiba menyala kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14B: konsep BIST tingkat firmware.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 14A; selaras dengan konsep safe state Buku 63 Bab 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan unit yang sensor utamanya rusak saat boot tetap memasuki mode operasi normal tanpa peringatan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi pabrik, nomor seri unik, dan penyimpanan non-volatil</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara menyuntikkan nilai kalibrasi sensor dan nomor seri unik (UID) pada setiap papan saat pengujian akhir. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14C, pembaca dapat melindungi data kalibrasi pabrik agar tak ikut terhapus saat pembaruan firmware OTA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan sektor Flash untuk: Bootloader, Aplikasi, dan Data Kalibrasi/Identitas Pabrik.</li>
    <li>Lindungi blok kalibrasi dengan magic number, nomor versi format, dan CRC32.</li>
    <li>Catat mapping Serial Number ↔ HW_REV ↔ nilai kalibrasi di basis data produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Device provisioning: proses pemberian identitas unik, kunci keamanan, dan parameter kalibrasi ke setiap unit produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan area memori khusus yang tak tersentuh proses flash/OTA aplikasi. 2. Verifikasi baca ulang nilai setelah ditulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien offset sensor arus unik tiap papan disimpan di sektor kalibrasi ber-CRC32; saat firmware di-update dari v1.0 ke v2.0, offset tetap utuh. Latihan: akibat apa bila data kalibrasi pabrik digabung ke sektor yang sama dengan kode aplikasi? Jawab: setiap pembaruan firmware berisiko menghapus kalibrasi perangkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14C: tata kelola memori produksi dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke skema partisi Flash Bab 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Meng-hardcode nomor seri atau alamat perangkat unik di dalam berkas kode sumber C. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Stasiun pemrograman (flashing) dan verifikasi baca-ulang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah flashing aman di pabrik untuk memastikan biner produksi yang tepat masuk secara utuh. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14D, pembaca dapat menyusun SOP operator pabrik untuk memprogram dan memverifikasi SHA-256 biner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan berkas rilis resmi berversi lengkap beserta checksum terverifikasi.</li>
    <li>Selalu lakukan langkah 'erase → program → verify read-back'.</li>
    <li>Pasang pengaman jig agar konektor tak bisa dipasang terbalik (keyed connector).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Read-back verification: pembacaan kembali isi memori Flash yang baru ditulis untuk dibandingkan bit-demi-bit dengan berkas sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kecocokan SHA-256 file rilis sebelum memulai batch produksi. 2. Wajibkan verifikasi baca-ulang sukses sebelum menandai unit LULUS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skrip stasiun flashing otomatis menolak berjalan bila file .bin tak cocok dengan manifest Hash rilis v2.0.1. Latihan: mengapa berbahaya membiarkan operator pabrik memilih berkas biner secara manual lewat nama file? Jawab: rentan salah memilih versi lama atau biner debug.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14D: disiplin stasiun kerja manufaktur.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 11E (arsip artefak rilis).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah verifikasi baca-ulang Flash demi menghemat 2 detik per unit. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Keterlacakan lot produksi (batch traceability) saat terjadi recall</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pencatatan versi firmware + HW_REV + nomor seri membatasi cakupan penarikan unit jika ditemukan cacat batch. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 14E, pembaca dapat menjelaskan manfaat pencatatan lot saat menangani masalah kualitas massal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat untuk tiap nomor seri: tanggal uji, operator/stasiun, HW_REV, versi FW awal, dan hasil EoL.</li>
    <li>Bila ditemukan komponen cacat pada lot tertentu, perusahaan cukup mengisolasi batch terdampak (bukan menarik seluruh produk).</li>
    <li>Sangat berguna untuk klaim garansi dan kepatuhan regulasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Traceability log: basis data riwayat manufaktur per nomor seri unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekspor log EoL otomatis ke penyimpanan terpusat setelah tiap batch selesai. 2. Tautkan nomor seri unit dengan ID rilis firmware.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cacat regulator tegangan ditemukan hanya pada batch produksi minggu ke-14 (SN 2614001–2614250), sehingga hanya 250 unit itu yang perlu ditindaklanjuti. Latihan: data apa yang wajib terekam bila ingin mengetahui unit pelanggan mana yang masih memakai firmware v1.0.0? Jawab: log asosiasi Serial Number dengan versi firmware rilis awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 14E: konsep mutu manufaktur dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; mengantar ke kualitas dokumentasi &amp; audit di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menyimpan catatan hubungan antara nomor seri produk dan versi firmware yang di-flash di pabrik. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Dokumentasi Verifikasi, Audit Trail, dan Keterlacakan</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membahas penyusunan dokumentasi pengujian yang ringkas, selalu mutakhir (docs-as-code), dan mudah diaudit tanpa menumpuk berkas Word usang.</p>
  <details>
  <summary><h3>A. Prinsip Docs-as-Code: menyimpan dokumen uji bersama kode di Git</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keuntungan menulis rencana uji, RTM, dan checklist rilis dalam format Markdown/YAML di repositori yang sama dengan firmware. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15A, pembaca dapat memelihara sinkronisasi dokumen dan kode melalui satu commit yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan persyaratan dan perubahan kasus uji ditinjau bersama dalam satu Pull Request.</li>
    <li>Riwayat revisi lengkap otomatis tercatat di Git log.</li>
    <li>Bebas masalah dokumen `TestPlan_v3_FINAL_revisi2.docx` yang tidak sesuai kode aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Docs-as-Code: praktik menulis dan mengelola dokumentasi teknis dengan alat dan alur kerja pengembang (Git, Markdown, CI).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan spesifikasi uji dan checklist rilis di folder `docs/` dalam repositori firmware. 2. Wajibkan pembaruan dokumen bersamaan dengan perubahan fitur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat batas suhu alarm diubah dari 90 °C ke 95 °C, satu commit yang sama memperbarui kode C, unit test Unity, dan tabel persyaratan Markdown. Latihan: sebutkan 1 keunggulan utama menyimpan rencana uji dalam Git dibanding folder drive terpisah! Jawab: perubahan dokumen selalu sinkron dan terlacak terhadap commit kode persisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15A: disiplin dokumentasi rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1B (RTM) dan Bab 11 (release bundle).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis dokumen rencana pengujian sekali di awal proyek lalu membiarkannya usang selama 2 tahun. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Test Plan ringkas: menetapkan ruang lingkup dan kriteria lulus</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan 5 bagian wajib sebuah dokumen Test Plan agar efisien dan langsung dapat dijalankan tim. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15B, pembaca dapat menyusun kerangka Test Plan satu halaman untuk sebuah rilis firmware baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Ruang lingkup fitur baru &amp; modul terdampak.</li>
    <li>2. Lingkungan uji (versi HW, compiler, rig HIL).</li>
    <li>3. Daftar suite uji (unit, integrasi, regresi, HIL).</li>
    <li>4. Kriteria masuk (entry) dan kriteria keluar/lulus (exit criteria).</li>
    <li>5. Daftar pengecualian / risiko tersisa yang disetujui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Exit criteria: syarat terukur yang harus dipenuhi agar tahap pengujian resmi dinyatakan selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis Test Plan sebelum eksekusi uji besar dimulai. 2. Sepakati exit criteria bersama pimpinan teknis agar keputusan rilis tidak subjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh exit criteria: 0 isu S1/S2 terbuka, 100% unit test lulus, branch coverage inti &gt;= 85%, dan soak test 24 jam bebas reset watchdog. Latihan: mengapa exit criteria harus disepakati sebelum uji dimulai? Jawab: mencegah pergeseran standar secara emosional saat mendekati tenggat peluncuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15B: format dokumen pragmatis tim kecil–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 15A; melengkapi bukti laporan di 15C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daftar skenario uji tanpa exit criteria yang jelas sudah cukup sebagai Test Plan. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>C. Laporan Ringkasan Uji (Test Summary Report)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara merangkum ratusan keluaran XML/log menjadi satu laporan keputusan rilis yang mudah dibaca pemangku kepentingan. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15C, pembaca dapat menyusun ringkasan hasil uji objektif termasuk temuan yang masih ditunda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan identitas rilis (SemVer, Git tag, SHA-256), ringkasan angka PASS/FAIL/SKIP, % coverage, dan tren memori.</li>
    <li>Sertakan daftar bug yang sengaja ditunda (known issues) beserta dampaknya.</li>
    <li>Berikan rekomendasi tegas: LULUS RILIS atau TAHAN RILIS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Test Summary Report: dokumen ringkas penutup siklus verifikasi yang merangkum hasil dan rekomendasi rilis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak statistik langsung dari laporan otomatis CI/HIL (hindari menyalin manual rawan salah ketik). 2. Arsipkan bersama release bundle.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan v2.1.0 mencatat `Unit: 142/142 PASS | Coverage: 88% branch | HIL: 24/24 PASS | Known issue: 1 isu kosmetik S4`. Latihan: mengapa kasus uji berstatus SKIP wajib dilaporkan terpisah dari PASS? Jawab: agar tidak menutupi fitur yang belum benar-benar terverifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15C: format pelaporan verifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong keputusan GO/NO-GO di Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan tes yang gagal/di-skip dari ringkasan rilis demi tampak '100% hijau'. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Audit trail untuk perubahan persyaratan dan deviasi standar</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pencatatan alasan teknis ketika sebuah persyaratan diubah atau aturan static analysis dikecualikan. (MISRA, 2023).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15D, pembaca dapat mendokumentasikan deviasi dengan format jelas (aturan, lokasi, alasan, mitigasi, penyetuju).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap deviasi MISRA/static analysis atau pengurangan uji sementara wajib memiliki catatan alasan tertulis.</li>
    <li>Catat siapa yang menyetujui dan kapan akan ditinjau ulang.</li>
    <li>Mencegah 'pengecualian sementara' berubah menjadi cacat permanen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deviation record: catatan resmi alasan teknis di balik penyimpangan terkendali dari aturan atau persyaratan standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi 5 butir: Aturan/Syarat, Lokasi kode, Alasan teknis, Mitigasi pengganti, dan Tanggal peninjauan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deviasi akses pointer register absolut pada driver DMA dibatasi hanya di file `bsp_dma.c` dengan review 2 insinyur. Latihan: mengapa audit trail sangat bernilai ketika insinyur asli pindah proyek? Jawab: penerus memahami alasan rasional di balik keputusan desain sehingga tak merusaknya secara tidak sengaja.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15D: prinsip keterlacakan umum; bukan audit sertifikasi eksternal resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2C dan 15A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat pengecualian aturan secara lisan di chat tanpa jejak permanen di repositori. (MISRA, 2023).</p>
  </details>
  <details>
  <summary><h3>E. Menjaga dokumentasi tetap ramping dan bebas birokrasi berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memberikan keseimbangan agar proses verifikasi meningkatkan mutu nyata tanpa melumpuhkan kecepatan tim kecil. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 15E, pembaca dapat memangkas formulir tak bernilai dan memfokuskan energi pada artefak otomatis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Utamakan laporan yang dibangkitkan otomatis dari CI (XML, HTML coverage, size report).</li>
    <li>Tulis manual hanya keputusan manusia (Test Plan, Known Issues, Deviasi).</li>
    <li>Tinjau ulang proses dokumentasi setiap 6 bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lean verification: menjaga ketelitian bukti uji tinggi dengan meminimalkan beban penulisan manual yang berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanya pada setiap dokumen: siapa yang membacanya dan keputusan apa yang diambil darinya? 2. Otomatiskan pengumpulan angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daripada menyalin 150 hasil tes Unity ke tabel Excel tiap minggu, simpan langsung berkas HTML/XML keluaran CI ke release bundle. Latihan: sebutkan 1 tanda bahwa dokumentasi pengujian sudah terlalu birokratis! Jawab: tim menghabiskan lebih banyak waktu mengisi formulir duplikat dibanding menulis kasus uji nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15E: kebijaksanaan manajemen rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; mengantar ke studi kasus lengkap Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin-tempel log mentah ratusan halaman ke dokumen Word hanya agar terlihat 'lengkap'. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus End-to-End: Dari Commit Pertama hingga Rilis v1.0.0</h2></summary>
<p><strong>Catatan:</strong> Bab 16 merangkum keseluruhan Buku 68 lewat satu simulasi nyata pengontrol pemanas industri sejak pembangunan modul hingga peluncuran v1.0.0.</p>
  <details>
  <summary><h3>A. Menetapkan 5 persyaratan inti dan matriks RTM awal</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan persyaratan fungsional dan keselamatan utama proyek studi kasus pengontrol suhu industri. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16A, pembaca dapat menurunkan kasus uji langsung dari daftar persyaratan singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>REQ-01: kendali PID menjaga suhu ±2 °C pada setpoint 40–80 °C.</li>
    <li>REQ-02: matikan relay pemanas &lt; 50 ms bila suhu &gt;= 95 °C (over-temp cutoff).</li>
    <li>REQ-03: sensor terbuka/putus (error ADC) langsung masuk safe state OFF.</li>
    <li>REQ-04: simpan riwayat konfigurasi dengan CRC32 tahan putus daya.</li>
    <li>REQ-05: laporkan versi SemVer + commit hash via perintah UART `VER?`.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Case baseline: lima persyaratan terukur yang menjadi kontrak keberhasilan rilis v1.0.0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan setiap REQ ke unit test host, target test, dan uji HIL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: REQ-02 dipetakan ke test_cutoff_boundary() (Unity), uji injeksi tegangan tinggi (HIL), dan cek pull-down hardware (target). Latihan: mengapa REQ-03 wajib memiliki kasus uji mock error sekaligus uji cabut kabel fisik? Jawab: mock menguji logika cabang kode, cabut kabel menguji reaksi listrik fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16A: studi kasus pendidikan ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1–15 dalam satu proyek terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai penulisan firmware tanpa daftar persyaratan terukur yang bisa diuji lulus/gagal. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Membangun gerbang mutu lokal dan CI (Static + Unit + Coverage)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hasil aktual lapisan otomatis sebelum kode menyentuh papan uji. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16B, pembaca dapat menginterpretasikan metrik lulus lapisan CI pada proyek studi kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Static analysis (cppcheck + -Wall -Wextra -Werror): 0 error, 0 warning.</li>
    <li>Unit test host (Unity + CMock): 64/64 PASS dalam 0,4 detik (termasuk uji fake clock timeout dan boundary 94,9/95,0/95,1 °C).</li>
    <li>Cakupan kode modul kontrol inti: statement 96%, branch 92% (lulus gate &gt;= 85%).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CI verification snapshot: bukti angka otomatis yang mengizinkan kode masuk ke tahap uji papan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ketiga gerbang host hijau. 2. Lanjut ke cross-compile target dan pengecekan ukuran memori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ukuran memori build rilis (-O2): .text = 48 KB (37% dari 128 KB Flash), .data + .bss = 9 KB (28% dari 32 KB SRAM) → margin sangat lega. Latihan: bila branch coverage REQ-02 hanya 75% karena jalur error ADC belum diuji, apakah boleh lanjut ke rilis? Jawab: Tidak, tambahkan tes mock error ADC dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16B: angka simulasi realistis berbasis proyek kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16A; diikuti uji target &amp; HIL di 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke uji lapangan saat build host masih menyisakan peringatan compiler. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>C. Eksekusi uji target, timing, dan fault injection HIL</h3></summary>
  <p><strong>Catatan:</strong> Mencatat hasil pengujian fisik di papan target dan rig HIL murah terhadap seluruh 5 persyaratan. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16C, pembaca dapat memeriksa ketercapaian tenggat respons dan ketahanan fault pada kasus nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Timing DWT: durasi ISR kontrol maksimum = 18 µs (anggaran 100 µs, margin 82%).</li>
    <li>HIL Fault Injection: saat suhu palsu dilonjakkan ke 96 °C, pin relay jatuh ke LOW dalam 12 ms (syarat REQ-02 &lt; 50 ms → LULUS).</li>
    <li>Power-cycle test 100 siklus: parameter tetap utuh dengan CRC32 valid.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hardware verification log: bukti terukur perilaku waktu nyata dan keselamatan listrik DUT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam angka max dari semua pengujian fisik. 2. Masukkan kembali ke RTM untuk memastikan 5/5 REQ berstatus VERIFIED.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji cabut sensor menampilkan kode FAULT_SENSOR_OPEN dan mematikan pemanas dalam 15 ms tanpa reset macet. Latihan: apa yang terjadi jika pada uji HIL ternyata relay baru mati pada 68 ms? Jawab: Gagal memenuhi REQ-02 (&lt; 50 ms) → rilis ditahan untuk optimasi waktu respons.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16C: contoh verifikasi skala meja uji.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16B; mengantar ke pengemasan rilis di 16D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira uji power-cycle 1 kali saja sudah cukup membuktikan keamanan Flash. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Pengemasan rilis v1.0.0, tag Git, dan staged rollout</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan pemotongan tag resmi `v1.0.0`, pembuatan hash SHA-256, dan peluncuran bertahap ke 5 unit pilot. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16D, pembaca dapat mengeksekusi penutupan rilis yang bersih dan dapat dilacak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Release Checklist (11A): seluruh butir GO.</li>
    <li>Tag Git `v1.0.0` dibuat; bundle berisi `heater-v1.0.0-hw1.bin`, `.elf`, `.map`, `SHA256SUMS`, dan `TestSummary.md`.</li>
    <li>Uji pilot 5 unit lapangan selama 7 hari sebelum produksi gelombang penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilot deployment: peluncuran awal terkendali untuk memvalidasi kinerja di kondisi lingkungan pelanggan nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun ulang dari tag bersih di container Docker. 2. Arsipkan bundle read-only. 3. Pantau log selama periode pilot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perintah `VER?` pada unit pilot mengembalikan `v1.0.0+g4f2a9c hw=1` — sesuai persis dengan arsip rilis. Latihan: mengapa tag rilis dinamai `v1.0.0` dan bukan `v0.9.9`? Jawab: menandai antarmuka publik dan produk telah stabil serta lulus penuh seluruh verifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16D: prosedur rilis perdana.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 16C; diikuti simulasi bug pasca-rilis di 16E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodifikasi kode setelah tag `v1.0.0` dibuat tanpa menaikkan nomor versi ke `v1.0.1`. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
  <details>
  <summary><h3>E. Menangani isu pasca-rilis v1.0.1 (uji regresi penuh)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penutupan siklus: satu bug minor ditemukan pada unit pilot, diperbaiki, ditambahkan tes regresi, dan dirilis sebagai `v1.0.1`. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 16E, pembaca melihat gambaran utuh pemeliharaan firmware yang sehat dari commit ke lapangan dan kembali ke commit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit pilot melaporkan pembacaan ADC melonjak sesaat saat relay besar baru mati (noise induktif).</li>
    <li>Akar masalah: tidak ada filter median 3-sampel; tindakan: tambah filter ringan + uji regresi Unity dengan lonjakan spike buatan.</li>
    <li>Seluruh pipeline CI + HIL lulus → rilis hotfix `v1.0.1` sesuai SemVer PATCH.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop quality: siklus berkelanjutan di mana setiap temuan lapangan memperkuat pertahanan uji otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reproduksi lonjakan dalam unit test (GAGAL dulu). 2. Tambahkan perbaikan minimal (LULUS). 3. Naikkan versi PATCH ke `v1.0.1`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `test_adc_rejects_single_spike()` kini hidup permanen di suite Unity sehingga lonjakan sensor tunggal tak akan pernah lolos lagi. Latihan: mengapa rilis ini menaikkan angka PATCH (1.0.1), bukan MINOR (1.1.0)? Jawab: karena hanya perbaikan bug kompatibel mundur tanpa perubahan API atau fitur baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 16E: penutup studi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengantar ke salah tafsir umum dan penutup di Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah angka versi menjadi `v2.0.0` hanya karena perbaikan filter kecil. (Preston-Werner, 2013; SemVer 2.0.0).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Salah Tafsir Lazim dalam Verifikasi &amp; Rilis Firmware</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membongkar lima jebakan berpikir yang paling sering melemahkan kualitas produk sistem tertanam.</p>
  <details>
  <summary><h3>A. Mitos 1: 'Kode firmware terlalu dekat perangkat keras sehingga tak bisa di-unit-test'</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemisahan logika bisnis melalui HAL tipis dan CMock memungkinkan mayoritas firmware diuji sangat cepat di PC host. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17A, pembaca dapat memisahkan bagian yang bisa diuji di host dari bagian tipis yang wajib diuji di target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parser protokol, kalkulasi sensor, state machine, PID, dan timeout semuanya 100% bisa diuji di host.</li>
    <li>Hanya lapisan tipis sentuh-register yang membutuhkan tes di papan target.</li>
    <li>Pola ini juga membuat firmware jauh lebih portabel saat terjadi kelangkaan chip.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Testability by design: merancang batas modul sejak awal agar mudah diuji terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan logika keputusan keluar dari callback ISR/HAL vendor. 2. Uji logika tersebut di PC host memakai Unity.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 80% baris kode pengontrol pompa sebenarnya berisi logika state, filter, dan komunikasi — bukan akses register. Latihan: bagian mana yang tetap wajib diuji di papan fisik? Jawab: timing listrik, DMA/IRQ nyata, dan konfigurasi register periferal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17A: klarifikasi budaya rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1D, 3, dan 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis seluruh aplikasi di dalam fungsi `main.c` buatan generator vendor lalu mengeluh tidak bisa diuji otomatis. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>B. Mitos 2: 'Sudah dites manual oleh saya sendiri selama 10 menit dan jalan lancar'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kelemahan uji manual ad-hoc yang tidak dapat diulang, rentan lupa langkah, dan buta terhadap regresi. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17B, pembaca memahami nilai investasi jangka panjang pengujian otomatis dibanding klik manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji manual cenderung hanya menguji skenario yang diingat pengembang saat itu (sering hanya happy path).</li>
    <li>Saat proyek berumur 1 tahun dengan 20 fitur, mengulang uji manual penuh memakan berhari-hari.</li>
    <li>Uji otomatis berjalan sama persis ratusan kali tanpa rasa bosan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Repeatability: kepastian bahwa skenario uji dijalankan dengan input dan kriteria penilaian identik setiap waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah pengujian manual yang paling sering diulang menjadi skrip otomatis pertama tim Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu perintah `ceedling test:all` memverifikasi 100 skenario protokol dalam 1 detik dibandingkan 2 jam uji ketik manual di terminal serial. Latihan: kapan uji manual eksploratif tetap berguna? Jawab: saat mencari keanehan interaksi pengguna yang belum terpikirkan dalam skenario otomatis.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17B: edukasi manajemen pengujian.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan nilai CI Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan perubahan aman hanya karena fitur terakhir yang disentuh masih tampak berjalan. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>C. Mitos 3: 'Coverage 100% berarti firmware pasti bebas bug'</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan ilusi metrik cakupan kode ketika asersi lemah atau persyaratan itu sendiri keliru. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17C, pembaca dapat membedakan kode yang 'hanya dilewati tes' dari kode yang 'diverifikasi keluarannya'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi yang dipanggil tanpa `TEST_ASSERT` tetap menghasilkan 100% coverage walau hasilnya salah besar!</li>
    <li>Coverage tidak pernah mendeteksi persyaratan yang terlewat atau belum ditulis (missing requirement).</li>
    <li>Gunakan coverage untuk mencari kode belum teruji, bukan sebagai medali kesempurnaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Weak assertion: kasus uji yang hanya memastikan tidak crash tanpa memeriksa nilai keluaran yang tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kualitas asersi saat code review. 2. Pastikan tiap tes memiliki minimal satu asersi bermakna yang memverifikasi kontrak perilaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tes memanggil `hitung_tegangan(2048)` lalu hanya menulis `TEST_PASS()` menghasilkan 100% coverage tanpa menguji kebenaran matematika sedikit pun! Latihan: bug jenis apa yang tak pernah tertangkap oleh metrik coverage? Jawab: persyaratan yang lupa diimplementasikan (omission error).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17C: batasan intrinsik metrik coverage.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tes dangkal hanya untuk memuaskan angka KPI persentase coverage manajer. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Mitos 4: 'Uji regresi penuh hanya perlu dijalankan saat rilis besar'</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan risiko besar menumpuk perubahan selama berbulan-bulan sebelum mengujinya sekali di akhir. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17D, pembaca dapat melihat keunggulan menemukan bug dalam 5 menit pasca-commit dibanding 5 minggu kemudian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin lama jarak antara menulis kode dan menemukan bug, semakin sulit mengingat konteksnya.</li>
    <li>Menumpuk 50 perubahan sekaligus membuat pelacakan commit penyebab regresi menjadi mimpi buruk.</li>
    <li>Uji cepat per commit (CI) memotong biaya debugging drastis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integration hell: kekacauan ketika banyak perubahan besar yang tak teruji digabung bersamaan menjelang tenggat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan suite cepat (lint, build, host unit test) pada setiap push. 2. Jalankan suite lambat (soak test/HIL) secara terjadwal setiap malam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menemukan kerusakan fungsi CRC 2 menit setelah commit jauh lebih mudah daripada menebaknya di antara 80 commit saat minggu peluncuran. Latihan: mengapa uji HIL panjang tetap dijalankan harian (nightly) walau tak di tiap push? Jawab: agar umpan balik cepat tetap lancar namun regresi perangkat keras maksimal terlambat 1 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17D: praktik siklus umpan balik cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 9 dan 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menonaktifkan pipeline CI sementara 'supaya cepat merge' lalu lupa menyalakannya kembali. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>E. Mitos 5: 'Firmware sudah di-flash dan terkirim berarti pekerjaan selesai'</h3></summary>
  <p><strong>Catatan:</strong> Menekankan tanggung jawab siklus hidup produk penuh: telemetri lapangan, pembaruan aman, arsip simbol, dan dukungan patch. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 17E, pembaca memahami bahwa rilis v1.0.0 adalah awal masa operasional perangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk fisik hidup bertahun-tahun di lingkungan keras yang mungkin tak sepenuhnya terduga di lab.</li>
    <li>Menyiapkan rollback OTA, arsip `.elf`, dan pelacakan isu lapangan menghemat biaya kunjungan servis mahal.</li>
    <li>Kematangan tim tertanam tercermin dari ketenangan mereka saat harus menambal bug di ribuan unit aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lifecycle readiness: kesiapan teknis dan operasional mendukung perangkat setelah terjual ke pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum rilis pertama, pastikan arsip bundle lengkap, perintah `VER?` aktif, dan rencana hotfix jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika 100 unit pompa di lapangan butuh pembaruan parameter batas tekanan, perangkat yang sudah siap OTA dual-bank dapat diperbarui jarak jauh dengan aman tanpa mengirim teknisi ke lokasi. Latihan: apa artefak tunggal yang paling menyelamatkan tim saat unit pelanggan melapor HardFault 2 tahun pasca-rilis? Jawab: berkas `.elf` dan `.map` berpasangan dengan tag Git versi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 17E: filosofi rekayasa produk tertanam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; mengantar ke sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus cabang rilis dan artefak lama segera setelah produk gelombang pertama selesai dikirim. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Rumpun Sistem Tertanam dan Arah Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menutup Buku 68 sekaligus mengikat keseluruhan perjalanan teknis rumpun Sistem Tertanam dan Mikrokontroler (Buku 63–68).</p>
  <details>
  <summary><h3>A. Sintesis alur mutu end-to-end dalam satu halaman</h3></summary>
  <p><strong>Catatan:</strong> Merangkum enam lapis pertahanan mutu dari penulisan baris kode pertama sampai dukungan unit di lapangan. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18A, pembaca dapat menerapkan peta jalan verifikasi bertingkat sesuai skala proyeknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis 1: Analisis statis &amp; compiler -Werror.</li>
    <li>Lapis 2: Unit test host (Unity/CMock) + sanitizer + coverage.</li>
    <li>Lapis 3: Cross-compile reproducible &amp; anggaran Flash/RAM.</li>
    <li>Lapis 4: Uji integrasi target, timing DWT, dan HIL fault injection.</li>
    <li>Lapis 5: SemVer, Release Checklist, SHA-256/signature, dan dual-bank OTA.</li>
    <li>Lapis 6: EoL test pabrik, pelacakan isu lapangan, dan loop uji regresi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Defense in depth: berlapis-lapis gerbang verifikasi yang saling menutup celah masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari lapis 1–2 di proyek pertama. 2. Tambahkan lapis 3–6 bertahap seiring naiknya jumlah unit dan risiko produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim pemula cukup mulai dengan `-Werror` + 10 unit test Unity + Git tag SemVer — itu saja sudah memangkas separuh bug umum! Latihan: lapis mana yang paling cepat memberikan hasil dengan usaha terkecil untuk proyek lama tanpa tes? Jawab: Lapis 1 (compiler warning ketat &amp; static analyzer).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18A: rangkuman menyeluruh Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengadopsi seluruh 6 lapis sempurna sekaligus dalam 1 hari sehingga tim kewalahan dan berhenti. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>B. Peta adopsi bertahap 30–60–90 hari bagi tim firmware</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rencana migrasi realistis agar tim yang belum memiliki pengujian otomatis bisa bertransformasi mulus. (ThrowTheSwitch, 2025 — Ceedling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18B, pembaca memiliki jadwal aksi konkret untuk menaikkan kematangan mutu tim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hari 1–30: aktifkan Git tag SemVer, arsipkan `.elf/.map`, pasang static analyzer &amp; build CI dasar.</li>
    <li>Hari 31–60: isolasi 2–3 modul inti (parser/matematika) dan tulis unit test Unity/Ceedling pertamanya.</li>
    <li>Hari 61–90: tambahkan coverage gate, uji loopback target otomatis, dan release checklist formal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Incremental adoption: strategi peningkatan kualitas bertahap tanpa menghentikan pengembangan fitur berjalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu modul berisiko paling tinggi (paling sering rusak) sebagai target uji otomatis pertama. 2. Rayakan setiap bug yang tertangkap CI sebelum menyentuh papan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membungkus satu modul parser serial yang sering bermasalah ke dalam Ceedling langsung memberi manfaat nyata pada minggu pertama adopsi. Latihan: mengapa jangan menulis ulang seluruh kode lama hanya demi memasang unit test? Jawab: risiko memunculkan bug baru sangat tinggi; tambahkan tes pada kode yang baru diubah/diperbaiki.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18B: panduan praktis transformasi tim.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 18A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membekukan pengembangan produk selama 3 bulan penuh hanya untuk menulis dokumentasi dan tes retrospektif. (ThrowTheSwitch, 2025 — Ceedling).</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan utuh Buku 68 dengan Buku 63–67</h3></summary>
  <p><strong>Catatan:</strong> Mengikat benang merah seluruh seri Sistem Tertanam dan Mikrokontroler agar pembaca melihat satu gambar besar utuh. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18C, pembaca dapat menavigasi materi teknis lintas buku di rumpun ini tanpa kebingungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teori waktu &amp; interupsi (Buku 63) memberi angka WCET/deadline yang diverifikasi di target pada Buku 68.</li>
    <li>RTOS (Buku 64) memberi mekanisme runtime stats, cek stack, dan collective watchdog yang masuk ke checklist rilis Buku 68.</li>
    <li>Papan &amp; probe debug (Buku 65) menyediakan perangkat keras meja uji dan logic analyzer untuk validasi fisik Buku 68.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrated curriculum: keterhubungan saling menguatkan antara desain waktu, arsitektur OS, perangkat keras, dan verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan Buku 68 setiap kali proyek hasil Buku 63–67 bersiap masuk tahap pengujian akhir dan rilis produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: margin stack 25% dari Buku 64 (Bab 4D) menjadi salah satu kriteria exit resmi di Release Checklist Buku 68 (Bab 11A). Latihan: buku mana yang menjadi rujukan utama bila saat uji target DWT ditemukan jitter akibat interrupt storm? Jawab: Buku 63.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18C: pemetaan kurikulum seri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 68 ke seluruh rumpun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari pengujian dan rilis terpisah sama sekali dari pemahaman interupsi dan perangkat keras. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>D. Topik lanjutan: formal methods dan kualifikasi alat (tool qualification)</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran singkat batas teratas disiplin verifikasi pada industri dirgantara, nuklir, dan otomotif tingkat ASIL-D/SIL-4. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18D, pembaca tahu ke mana harus belajar lebih dalam jika kelak bekerja pada sistem ultra-kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formal verification: pembuktian matematis bahwa tidak pernah ada pembagian nol atau overflow (abstract interpretation / model checking).</li>
    <li>Tool qualification: membuktikan bahwa compiler, generator kode, atau alat uji sendiri bebas bug yang menyesatkan.</li>
    <li>Pemisahan tim independen antara penulis kode produksi dan penulis kasus uji (independence of verification).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formal methods: pembuktian berbasis logika matematika terhadap properti perangkat lunak tanpa sekadar sampel kasus uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali kapan regulasi proyek menuntut kualifikasi alat dan independensi verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: standar IEC 61508-3 dan Part 3-2:2024 memuat panduan teknik matematis dan logis untuk menetapkan sifat eksak perangkat lunak keselamatan tinggi. Latihan: mengapa verifikasi independen disyaratkan pada sistem keselamatan tertinggi? Jawab: mencegah bias penulis kode yang cenderung mengulang asumsi keliru saat menulis tesnya sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18D: wawasan pengantar tingkat atas; bukan kursus metode formal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan standar Buku 68.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim proyek siap dipakai di perangkat medis penopang hidup hanya dengan unit test hobi tanpa proses regulasi resmi. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
  <details>
  <summary><h3>E. Penutup: membangun budaya rekayasa sistem tertanam yang tenang</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan nilai profesional paling berharga dari verifikasi disiplin: rilis yang dapat diprediksi tanpa begadang panik. (IEC, 2010; IEC 61508-3:2010).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Usai 18E, pembaca membawa kebiasaan rekayasa perangkat tertanam yang rapi, terukur, dan berkelanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan sejati datang dari kepastian bahwa perubahan baru tidak merusak sistem lama.</li>
    <li>Mulai kecil, otomatiskan yang berulang, simpan simbol `.elf` selamanya, dan selalu ukur di perangkat keras nyata.</li>
    <li>Transisi mulus menuju rumpun berikutnya: Teori Sistem Kendali (Buku 69 dst.).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Engineering confidence: keyakinan terukur berbasis bukti pengujian otomatis dan pengukuran fisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan checklist minimum sejak proyek berikutnya. 2. Lanjutkan pendalaman perancangan kendali matematis di rumpun Teori Sistem Kendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penutup: seorang insinyur dapat memotong tag `v1.0.0` di sore hari dengan tenang karena static analysis, unit test, HIL, dan release checklist semuanya hijau berbasis bukti. Latihan: sebutkan 1 kebiasaan dari Buku 68 yang akan langsung Anda terapkan minggu ini! Jawab: aktifkan `-Werror`, simpan commit hash di versi firmware, atau tulis 1 unit test Unity pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 18E: penutup inspiratif-praktis Buku 68.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 68 dan rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira disiplin pengujian hanya memperlambat proyek padahal justru menghemat waktu debugging terbesar. (IEC, 2010; IEC 61508-3:2010).</p>
  </details>
</details>
<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>IEC. (2010). IEC 61508-3:2010 — Functional Safety of Electrical/Electronic/Programmable Electronic Safety-Related Systems, Part 3: Software Requirements. https://webstore.iec.ch/en/publication/5517</li>
  <li>Preston-Werner, T. (2013). Semantic Versioning 2.0.0 Specification. https://semver.org/</li>
  <li>ThrowTheSwitch. (2025). Ceedling &amp; Unity: Unit Testing and Build System for Embedded C Projects. https://github.com/throwtheswitch/ceedling</li>
  <li>ThrowTheSwitch. (2025). Unity Test: Simple Unit Testing for C. https://github.com/throwtheswitch/unity</li>
  <li>MISRA. (2023). MISRA C: Guidelines for the Use of the C Language in Critical Systems. https://misra.org.uk/</li>
</ul>
</details>
