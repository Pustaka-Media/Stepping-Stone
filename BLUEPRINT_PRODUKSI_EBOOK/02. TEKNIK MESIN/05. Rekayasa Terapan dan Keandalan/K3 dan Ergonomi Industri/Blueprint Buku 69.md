<h1>Mesin yang Aman: Pengaman, Interlock, dan LOTO</h1>

<h2>Daftar Bab Buku 69</h2>

<p><strong>Batas Cakupan:</strong> Keselamatan mesin di tempat kerja: jenis pengaman (<em>fixed guard</em>, <em>interlocking guard</em>, <em>adjustable guard</em>, <em>self-adjusting guard</em>, dan <em>presence-sensing</em>); <em>guard interlock</em>, <em>trapped-key</em>, dan <em>emergency stop</em> secara konsep; fungsi keselamatan mesin sebagai standar (pengantar konseptual ISO 12100:2010, ISO 13849-1:2023, ISO 14120, dan jarak aman ISO 13855:2024 — pemilik perhitungan rinci PL/SIL berada di rumpun PLC, SCADA, dan Otomasi Pabrik); prosedur LOTO (<em>lockout/tagout</em>) dan pengendalian energi tersimpan berdasarkan OSHA 29 CFR 1910.147 serta Permenaker RI Nomor 38 Tahun 2016; dan gambaran singkat keselamatan sel robot (detail penuh berada di rumpun Robotika dan Sistem Robot Cerdas). TIDAK membahas perhitungan <em>performance level</em> (PL) dan SIL secara mendalam, pemrograman <em>safety PLC</em>, desain pengaman khusus di luar cakupan seri ini, maupun toksikologi kimia (Buku 65), antropometri kerja (Buku 66), dan angkat-angkut manual (Buku 67).</p>

<details>
<summary><h2>Bab 1: Peta Risiko Mekanis dan Kerangka Keselamatan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan jenis bahaya mekanis pada mesin industri, hierarki pengendalian tiga langkah menurut ISO 12100:2010, kewajiban dasar pengamanan titik operasi dalam OSHA 29 CFR 1910.212, serta kedudukan regulasi nasional Permenaker RI Nomor 38 Tahun 2016.</p>
  <details>
  <summary><h3>A. Taksonomi Bahaya Mekanis di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A pada taksonomi bahaya mekanis di lantai produksi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik operasi, titik jepit masuk (ingoing nip points), bagian berputar, gerak bolak-balik, serta serpihan atau percikan terbang pada mesin perkakas.</p>
  <h4>Poin bahasan</h4><p>Bahaya mekanis mencakup titik operasi pada mesin pres, mesin frais, gergaji daya, rol pembentuk, serta komponen transmisi seperti poros, puli, dan roda gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik operasi (point of operation): zona tempat perkakas memotong, membentuk, atau memproses benda kerja. Ingoing nip point: celah menyempit di antara dua benda bergerak berlawanan atau satu benda bergerak menuju elemen diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemetaan zona bahaya per siklus mesin: catat jenis gerak (rotasi, translasi, geser, tumbuk), arah putaran, energi kinetik, dan akses tubuh operator pada mode normal maupun saat pembersihan macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin frais vertikal, titik operasi berada di kontak mata frais dengan benda kerja, sedangkan pada konveyor rol, nip point berada di pertemuan sabuk dan puli penggerak. Latihan: susun daftar 4 titik bahaya pada satu mesin bubut dan klasifikasikan jenis geraknya.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengklasifikasikan bahaya mekanis untuk kebutuhan pengamanan fisik dan LOTO; tidak menghitung kekuatan rangka struktur atau analisis getaran poros.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi Bab 1B (penilaian risiko) dan Bab 2 (metode tiga langkah). Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya mesin baru yang wajib diamankan; padahal OSHA 1910.212 tidak memiliki klausul pengecualian usia mesin (no grandfather clause).</p>
  </details>
  <details>
  <summary><h3>B. Metode Pengurangan Risiko Tiga Langkah ISO 12100</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B pada metode pengurangan risiko tiga langkah iso 12100 dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan wajib pengurangan risiko mesin dari desain aman inheren menuju pengamanan teknis hingga informasi penggunaan.</p>
  <h4>Poin bahasan</h4><p>Urutan langkah tidak boleh dibalik: Langkah 1 desain aman inheren, Langkah 2 safeguarding dan tindakan protektif pelengkap, Langkah 3 informasi penggunaan (rambu, sinyal, panduan, LOTO untuk risiko sisa).</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko (R) merupakan fungsi dari keparahan cedera (S) dan probabilitas kejadian yang diurai menjadi frekuensi paparan (F), peluang kejadian berbahaya (O), serta kemungkinan penghindaran (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi penghilangan titik jepit atau pembatasan gaya secara mekanis. 2) Jika risiko belum dapat diterima, terapkan fixed guard, interlock, atau tirai cahaya. 3) Tambahkan rambu, prosedur LOTO, dan pelatihan khusus risiko sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penjepit pneumatik, mengecilkan celah agar jari tidak masuk merupakan Langkah 1; memasang penutup tetap merupakan Langkah 2; menempelkan stiker awas terjepit merupakan Langkah 3. Latihan: urutkan 5 usulan perbaikan pada mesin potong kertas sesuai tiga langkah ISO 12100.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung probabilitas kegagalan perangkat kendali (PL/SIL); perhitungan tersebut berada di rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan bahaya Bab 1A menuju pemilihan jenis pengaman pada Bab 3–7. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasang stiker peringatan atau tombol berhenti darurat tanpa mengupayakan desain aman inheren dan pengaman fisik.</p>
  </details>
  <details>
  <summary><h3>C. Kewajiban Umum Pengamanan Mesin Menurut OSHA 1910.212</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C pada kewajiban umum pengamanan mesin menurut osha 1910.212 dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan persyaratan dasar perlindungan operator dan pekerja di sekitar mesin berdasarkan Subpart O OSHA.</p>
  <h4>Poin bahasan</h4><p>Cakupan ayat 1910.212(a)(1)–(5) meliputi berbagai metode pengamanan, syarat tidak menimbulkan bahaya baru, titik operasi, interlock drum berputar, serta pelindung bilah kipas di bawah 7 kaki (2,13 m).</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed anchoring (1910.212(b)): mesin stasioner wajib dijangkar kuat agar tidak bergeser. Bukaan maksimum pelindung bilah kipas di bawah 7 kaki adalah 1/2 inci (12,7 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap mesin stasioner dengan 4 butir: apakah titik operasi tertutup, apakah pengaman terpasang kokoh tanpa tepi tajam baru, apakah drum berputar ber-interlock, dan apakah dudukan mesin terjangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Alat bantu tangan seperti push stick pada gergaji meja hanya bersifat pelengkap (1910.212(a)(3)(iii)), bukan pengganti pengaman titik operasi. Latihan: nilai kepatuhan sebuah kipas lantai berjarak 1,5 m dari lantai dengan bukaan kasa 20 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip umum lintas mesin; spesifikasi rinci mesin press mekanis atau gerinda khusus tidak diuraikan penuh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Bab 3 (fixed guard) dan Bab 19 (audit kepatuhan). Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan tongkat pendorong (push stick) sebagai alasan untuk melepas pelindung bilah gergaji.</p>
  </details>
  <details>
  <summary><h3>D. Kerangka Hukum Nasional: Permenaker RI Nomor 38 Tahun 2016</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D pada kerangka hukum nasional: permenaker ri nomor 38 tahun 2016 dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami lingkup K3 Pesawat Tenaga dan Produksi di Indonesia sebagai payung hukum pengamanan mesin pabrik.</p>
  <h4>Poin bahasan</h4><p>Permenaker 38/2016 berlaku sejak 27 Desember 2016 (BN.2016/No.1989), mencabut PER.04/MEN/1985, dan dicabut sebagian oleh Permenaker No. 11 Tahun 2026 (Pasal 1 angka 2, 137, 138, dan 143).</p>
  <h4>Definisi &amp; notasi</h4><p>Pesawat Tenaga dan Produksi (PTP): pesawat atau alat tetap maupun berpindah yang digunakan untuk membangkitkan atau memindahkan daya/tenaga dan memproses bahan produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa legalitas mesin produksi melalui 4 verifikasi: kesesuaian alat pengaman, sertifikasi/riksa uji berkala, kompetensi operator/teknisi berlisensi, serta dokumentasi buku catatan pengoperasian.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin perkakas dan mesin produksi di bengkel manufaktur Indonesia wajib memenuhi syarat pengaman mekanis Permenaker 38/2016 sebelum dioperasikan. Latihan: sebutkan dua regulasi yang dicabut oleh Permenaker 38/2016 dan status perubahannya pada 2026.</p>
  <h4>Batas Cakupan</h4><p>Membahas kewajiban teknis tingkat fasilitas industri; tidak membahas sanksi pidana ketenagakerjaan secara rinci atau litigasi hukum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif internasional OSHA dan ISO serta diringkas kembali pada Bab 19A. Sumber: Kemnaker RI (2016).</p>
  <h4>Kesalahan umum</h4><p>Masih merujuk PER.04/MEN/1985 dalam dokumen SOP pabrik padahal sudah dicabut sejak Desember 2016.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Siklus Hidup Mesin dan Titik Intervensi Berbahaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E pada pemetaan siklus hidup mesin dan titik intervensi berbahaya dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fase di luar operasi normal tempat mayoritas kecelakaan mesin terjadi.</p>
  <h4>Poin bahasan</h4><p>Fase siklus hidup mencakup operasi normal, penyetelan (setup), pergantian cetakan (changeover), pembersihan, pelepasan macet (jam clearing), perawatan, dan penghentian akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode normal vs. mode intervensi: saat operasi normal pengaman tertutup; saat setup, jam clearing, dan perawatan, pekerja berisiko masuk ke zona energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks tugas × bahaya untuk seluruh 7 fase siklus hidup. Tandai setiap tugas yang membutuhkan pembukaan pengaman untuk menentukan kebutuhan interlock atau LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pengemas, pelepasan produk tersangkut terjadi 6 kali per shift; kondisi ini menuntut pintu ber-interlock yang nyaman diakses daripada sekrup tetap yang memicu pekerja memintas pengaman. Latihan: petakan 3 tugas perawatan rutin yang memerlukan LOTO penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang jadwal perawatan preventif TPM; manajemen keandalan mesin berada di rumpun Manajemen Aset dan Rekayasa Pabrik.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas antara penggunaan pengaman operasional (Bab 3–10) dan LOTO (Bab 11–16). Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai risiko saat mesin berjalan normal tanpa memperhitungkan saat operator membersihkan sisa bahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Dasar Penilaian Risiko Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur praktis penilaian risiko mesin: penentuan batas mesin, identifikasi bahaya per tugas, estimasi keparahan dan peluang, prioritas tindakan, dokumentasi register risiko, serta pemicu tinjauan ulang.</p>
  <details>
  <summary><h3>A. Penentuan Batas Penggunaan, Ruang, dan Waktu Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A pada penentuan batas penggunaan, ruang, dan waktu mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan batasan operasional, spasial, dan temporal sebelum mengidentifikasi bahaya pada satu unit mesin.</p>
  <h4>Poin bahasan</h4><p>Batas penggunaan meliputi penggunaan yang dimaksudkan (intended use) dan penyalahgunaan yang dapat diduga (reasonably foreseeable misuse); batas ruang mencakup jejak mesin dan jalur material; batas waktu mencakup umur komponen pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ruang aman = dimensi fisik mesin + ruang gerak operator + zona jangkauan lengan/alat bantu + ruang evakuasi pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan 4 parameter: kapasitas maksimum material, profil pengguna (operator, teknisi, kontraktor), lingkungan kerja (debu, basah, panas), dan batas waktu siklus komponen aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin press hidrolik, penyalahgunaan yang dapat diduga adalah memasukkan dua benda kerja kecil sekaligus untuk mempercepat target. Latihan: tulis batas penggunaan, ruang, dan waktu untuk satu mesin gerinda duduk bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis reliabilitas statistik MTTFd atau kurva bathtub komponen elektronik.</p>
  <h4>Keterkaitan</h4><p>Menjadi input wajib untuk identifikasi bahaya di Bab 2B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan skenario penyalahgunaan ringan yang sering dilakukan operator saat mengejar kuota produksi.</p>
  </details>
  <details>
  <summary><h3>B. Inventarisasi Sumber Energi Berbahaya pada Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B pada inventarisasi sumber energi berbahaya pada mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftar seluruh jenis energi aktif dan energi tersimpan yang mampu melukai pekerja bila terlepas tak terduga.</p>
  <h4>Poin bahasan</h4><p>Kategori energi mencakup listrik, mekanis (putaran/pegas/gravitasi), hidrolik, pneumatik, termal, kimia, dan radiasi/lainnya sesuai cakupan OSHA 1910.147.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi tersimpan (stored/residual energy): tekanan tersisa pada akumulator hidrolik atau tangki udara, tegangan kapasitor, pegas terkompresi, serta beban gantung gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri jalur energi dari panel utama hingga aktuator ujung (titik kerja). Tandai setiap katup isolasi, sakelar pemutus, dan titik pembuangan tekanan (bleed valve).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin cetak injeksi memiliki sedikitnya tiga sumber energi: listrik 380 V pemanas dan motor, tekanan hidrolik 140 bar, serta energi gravitasi pada pintu pelindung berat. Latihan: susun daftar energi aktif dan tersimpan pada kompresor udara industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan perhitungan tegangan busur api listrik (arc flash); bahaya listrik tegangan tinggi dimiliki Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan dasar penyusunan lembar LOTO per mesin pada Bab 12. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Mematikan sakelar utama listrik namun lupa melepaskan tekanan udara pneumatik tersimpan di silinder.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Keparahan, Frekuensi, Peluang, dan Penghindaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C pada estimasi keparahan, frekuensi, peluang, dan penghindaran dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai tingkat risiko awal secara terstruktur tanpa menebak skor tunggal secara subjektif.</p>
  <h4>Poin bahasan</h4><p>Keparahan (S) menilai dampak cedera (ringan/sementara hingga amputasi/fatal). Probabilitas dipecah menjadi frekuensi/durasi paparan (F), peluang kejadian berbahaya (O), dan kemampuan menghindar (A).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor risiko awal (R₀) dibandingkan terhadap ambang penerimaan fasilitas sebelum dan sesudah penerapan pengaman (risiko sisa Rᵣ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri peringkat S, F, O, dan A pada skala konsisten fasilitas (misal 1–4), catat alasan faktual setiap pilihan angka, lalu hitung prioritas pengendalian berdasarkan dampak tertinggi terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rol penggulung cepat berkecepatan permukaan tinggi tanpa rem, peluang penghindaran rendah (A tinggi) dan keparahan amputasi berat (S maksimum) sehingga membutuhkan pengaman fisik dan henti cepat. Latihan: bandingkan dua skenario paparan dengan S sama tetapi F berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan grafik penetapan PLr rinci untuk sirkuit keselamatan; ranah tersebut ada pada standar fungsi keselamatan kendali.</p>
  <h4>Keterkaitan</h4><p>Memandu penetapan jenis pengaman yang proporsional pada Bab 3–8. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan nilai keparahan cedera karena alasan &#x27;operator sudah berpengalaman&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Register Risiko Mesin yang Dapat Diaudit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D pada menyusun register risiko mesin yang dapat diaudit dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel register risiko tugas-berbasis yang menghubungkan temuan bahaya ke tindakan mitigasi dan penanggung jawab.</p>
  <h4>Poin bahasan</h4><p>Kolom inti register: ID tugas, fase siklus hidup, deskripsi bahaya, risiko awal, tindakan Langkah 1/2/3, risiko sisa, standar acuan, pemilik tindakan, dan tenggat waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Status tindak lanjut menggunakan label terukur: Terbuka, Dalam Tindakan, Menunggu Verifikasi, Ditutup dengan Bukti Foto/Uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Satu baris untuk satu kombinasi tugas–bahaya. 2) Lampirkan foto titik bahaya sebelum dan sesudah. 3) Rekam verifikasi lapangan oleh pengawas K3 dan perwakilan operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: Tugas &#x27;membersihkan gulungan kertas&#x27;, Bahaya &#x27;terjepit nip point&#x27;, Mitigasi &#x27;tutup celah dengan fixed guard berjarak aman&#x27;, Bukti &#x27;foto terpasang + uji jangkauan&#x27;. Latihan: isi 3 baris register risiko untuk mesin gergaji pita.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen risiko korporat atau integrasi ERP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2C dengan audit berkala pada Bab 19. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menulis kolom mitigasi hanya dengan kalimat kabur seperti &#x27;pekerja harap berhati-hati&#x27;.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Risiko Sisa dan Batas Keterterimaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E pada evaluasi risiko sisa dan batas keterterimaan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah risiko sisa setelah pengaman cukup rendah untuk operasi atau memerlukan kontrol tambahan.</p>
  <h4>Poin bahasan</h4><p>Risiko sisa (residual risk) adalah risiko yang tetap ada setelah Langkah 1 dan 2 dijalankan secara optimal dan diinformasikan melalui Langkah 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria penutupan risiko sisa: tidak ada jalan pintas pengaman, prosedur darurat/LOTO tersedia, dan pelatihan khusus terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kembali skenario tugas menggunakan pengaman terpasang: tanyakan apakah masih ada cara tangan atau pakaian masuk, apakah energi tersimpan bisa terlepas, dan apakah alarm jelas terdengar di kebisingan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suara alarm start-up tenggelam oleh kebisingan 88 dBA, tambahkan suar visual (strobe light) sebagai informasi penggunaan tambahan. Latihan: evaluasi risiko sisa pada mesin las titik yang telah dilengkapi pelindung percikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ambang batas kebisingan atau pencahayaan tempat kerja secara rinci (milik buku ergonomi fisik/lingkungan kerja).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat sebelum penandatanganan serah terima mesin baru pada Bab 18. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menutup baris risiko sebagai selesai meski pengaman belum diuji saat kondisi operasi penuh.</p>
  </details>
  <details>
  <summary><h3>F. Pemicu Tinjauan Ulang Penilaian Risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2F pada pemicu tinjauan ulang penilaian risiko dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kejadian wajib yang mengharuskan penilaian risiko mesin dibuka kembali.</p>
  <h4>Poin bahasan</h4><p>Pemicu meliputi modifikasi mesin, perubahan penggunaan, kecelakaan atau hampir celaka (near miss), kegagalan berulang perangkat pengaman, perubahan standar/regulasi, dan tinjauan periodik 12–36 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan perubahan (management of change): retrofitting konveyor, mengganti pelindung, memintas interlock, atau mengubah kendali otomatis membuka kembali dokumen risiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan pemicu tinjauan ulang pada formulir modifikasi mesin. Setiap near miss kontak dengan bagian bergerak wajib memicu pemeriksaan fisik pengaman dalam 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan sensor fotoelektrik baru pada lini pengemasan mengharuskan pengukuran ulang waktu henti dan jarak aman sesuai ISO 13855:2024. Latihan: identifikasi 3 perubahan kecil bengkel yang sebenarnya memicu tinjauan ulang risiko.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang prosedur investigasi akar masalah (RCA) menyeluruh; cukup menentukan pemicu peninjauan pengaman mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menjadi dasar inspeksi berkala Bab 19B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penilaian risiko sekali buat berlaku seumur hidup mesin meski sudah banyak modifikasi lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pengaman Tetap (Fixed Guard) dan Pemilihan Konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaman tetap sebagai perlindungan paling sederhana dan andal menurut ISO 14120 dan OSHA 1910.212, mencakup jenis, pengikat tahan-lepas, bukaan, jarak aman, dan ergonomi pembersihan.</p>
  <details>
  <summary><h3>A. Jenis Pengaman Tetap: Enclosing, Distance, dan Perimeter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A pada jenis pengaman tetap: enclosing, distance, dan perimeter dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga bentuk pengaman tetap sesuai tingkat isolasi dan frekuensi akses.</p>
  <h4>Poin bahasan</h4><p>Fixed enclosing guard menutup penuh zona bahaya dari seluruh sisi; fixed distance guard mencegah jangkauan tanpa menutup rapat (seperti pagar); perimeter fencing membatasi sel mesin besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan berbasis frekuensi akses: pengaman tetap dipilih bila akses rutin jarang dan dapat dijadwalkan sebagai pekerjaan perawatan memakai perkakas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Prioritaskan enclosing guard untuk serpihan/percikan. 2) Gunakan distance guard jika aliran panas atau pemantauan visual penuh dibutuhkan. 3) Pasang perimeter fence untuk area gerak luas berpenumpang banyak.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup sabuk-V motor listrik memakai enclosing guard baja berlubang kecil agar motor tetap dingin namun jari tak dapat masuk. Latihan: tentukan jenis fixed guard paling tepat untuk area transmisi rantai konveyor sepanjang 6 meter.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain perancah atau pagar pengaman gedung bertingkat (Bidang 10 Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Menjabarkan pilihan utama Langkah 2 dari Bab 1B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Memasang pengaman tetap pada pintu yang harus dibuka 20 kali per shift sehingga memicu operator melepas bautnya.</p>
  </details>
  <details>
  <summary><h3>B. Persyaratan Pengikat Tahan-Lepas dan Perkakas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B pada persyaratan pengikat tahan-lepas dan perkakas dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pengaman tetap hanya dapat dibuka menggunakan perkakas dan tidak mudah hilang saat dilepas.</p>
  <h4>Poin bahasan</h4><p>Menurut prinsip ISO 14120, fixed guard diikat dengan sekrup, mur, atau pengelasan sehingga tidak bisa dibuka tanpa alat bantu atau merusak pengikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengikat captive (captive fasteners): baut yang tetap menempel di pelat pengaman saat dilonggarkan agar tidak jatuh atau tertinggal di lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang penggunaan baut kupu-kupu (wing nut), kait tangan, atau engsel tanpa kunci pada pengaman tetap. Gunakan baut kepala heksagon atau Torx pengaman yang menempel di rangka.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti mur kupu-kupu pada penutup gearbox dengan baut heksagon captive M8 mencegah operator melepas pelindung dengan tangan kosong saat mesin hidup. Latihan: audit 3 mesin di bengkel dan identifikasi pengikat yang bisa dibuka tanpa alat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kekuatan tarik atau torsi pengencangan baut berdasarkan standar struktur baja.</p>
  <h4>Keterkaitan</h4><p>Menjaga keutuhan pengaman tetap sebelum membahas pengaman bergerak pada Bab 4. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selotip, kawat ikat, atau sekrup yang hanya terpasang satu buah dari empat lubang.</p>
  </details>
  <details>
  <summary><h3>C. Geometri Bukaan dan Jarak Aman Jangkauan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C pada geometri bukaan dan jarak aman jangkauan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pekerja menjangkau melewati, di bawah, di sekeliling, atau melalui bukaan pengaman tetap.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis perlindungan: tidak boleh ada celah over, under, around, or through menuju titik bahaya; referensi dimensi geometris merujuk ISO 13857 untuk jarak jangkauan.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh batas spesifik kipas: OSHA 1910.212(a)(5) mensyaratkan bukaan maksimum 1/2 inci (12,7 mm) untuk bilah kipas di bawah ketinggian 7 kaki (2,13 m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur celah antara sisi bawah pagar dan lantai, serta lebar kisi-kisi pelindung. Verifikasi apakah jari, tangan, atau lengan dapat menyentuh elemen bergerak melalui celah tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kisi pelindung memiliki bukaan 25 mm tetapi terletak hanya 30 mm dari roda gigi berputar, jari operator dapat tetap terjepit. Latihan: periksa apakah kipas buang berkisi 15 mm di ketinggian 1,8 m memenuhi OSHA 1910.212(a)(5).</p>
  <h4>Batas Cakupan</h4><p>Tidak mereproduksi seluruh tabel dimensi antropometri lengkap ISO 13857 yang berhak cipta; merujuk prinsip geometris dan nilai terbuka OSHA.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar verifikasi fisik pada lembar inspeksi Bab 19B. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memasang pagar depan tinggi namun membiarkan sisi belakang atau samping mesin terbuka lebar.</p>
  </details>
  <details>
  <summary><h3>D. Material Pengaman, Ketahanan Benturan, dan Visibilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D pada material pengaman, ketahanan benturan, dan visibilitas dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bahan pengaman yang kuat menahan proyektil sekaligus tetap menjaga visibilitas titik operasi.</p>
  <h4>Poin bahasan</h4><p>Material umum: baja karbon berlapis cat, baja tahan karat (area pangan/basah), kasa kawat las, serta polikarbonat transparan untuk jendela inspeksi titik operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria tidak menimbulkan bahaya baru (OSHA 1910.212(a)(2)): permukaan halus tanpa duri logam (burr), sudut tumpul, serta tidak menggetarkan bagian mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan ketebalan dan kekuatan bahan dengan bahaya serpihan atau pecahnya mata potong. Pastikan jendela transparan tahan gores dan cairan pendingin agar tidak memburam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jendela polikarbonat pada pintu mesin bubut harus diganti berkala jika sudah retak rambut atau buram akibat cairan coolant, agar operator tidak terdorong membuka pintu untuk mengintip. Latihan: bandingkan keunggulan kasa kawat vs. polikarbonat pada mesin gerinda.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan pengujian tembak proyektil laboratorium untuk sertifikasi CE/UKCA.</p>
  <h4>Keterkaitan</h4><p>Menunjang faktor ergonomi visual yang diperdalam pada Bab 3E. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memakai akrilik getas biasa yang mudah pecah berhamburan sebagai pengganti polikarbonat tahan benturan.</p>
  </details>
  <details>
  <summary><h3>E. Desain Pengaman Tetap untuk Kemudahan Perawatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E pada desain pengaman tetap untuk kemudahan perawatan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah budaya melepas pengaman akibat desain yang menghambat inspeksi, pelumasan, atau pembersihan.</p>
  <h4>Poin bahasan</h4><p>Akses pelumasan jarak jauh (pipa ekstensi nipple grease), lubang intip transparan, serta bobot pelat mudah diangkat (&lt;15–20 kg) menjaga pengaman tetap terpasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator keberhasilan desain: teknisi dapat mengecek kondisi sabuk atau menambah pelumas tanpa membongkar penuh pelindung utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan titik pelumasan dan pengukur tekanan di luar garis pengaman. Bagi penutup besar menjadi panel modular yang ringan dengan pegangan ergonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penutup konveyor berbobot 35 kg dengan 16 baut di posisi sulit, teknisi cenderung enggan memasangnya kembali usai perawatan. Latihan: ajukan dua modifikasi agar pelumasan bantalan mesin tetap aman tanpa melepas guard.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak ruang ganti atau desain meja kerja duduk (milik Buku 66).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pengaman tetap dan menjadi transisi ke pengaman bergerak Bab 4. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan disiplin operator ketika pengaman tetap yang terlalu sulit dipasang kembali justru menjadi akar masalah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengaman Bergerak, Dapat Disesuaikan, dan Penyesuaian Otomatis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaman yang memungkinkan akses rutin atau benda kerja berukuran variatif: movable guard, adjustable guard, dan self-adjusting guard beserta batas keamanan penggunaannya.</p>
  <details>
  <summary><h3>A. Pengaman Bergerak (Movable Guard) dan Kapan Memilihnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A pada pengaman bergerak (movable guard) dan kapan memilihnya dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penggunaan pengaman berengsel atau geser yang terhubung ke sistem interlock.</p>
  <h4>Poin bahasan</h4><p>Movable guard dapat dibuka tanpa perkakas dan wajib digunakan jika akses rutin dibutuhkan sehingga pembongkaran fixed guard tidak praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat dasar: setiap pengaman bergerak menuju zona bahaya aktif wajib dilengkapi interlock atau interlock dengan pengunci (guard locking).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan frekuensi akses harian: bila lebih dari sekali per shift untuk penggantian bahan atau pembersihan, pertimbangkan movable guard ber-interlock.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu geser penutup ruang pemotongan mesin CNC adalah movable guard karena operator harus menukar benda kerja setiap siklus. Latihan: pilih fixed atau movable guard untuk penutup sabuk motor vs. pintu pengisian hopper pengemas.</p>
  <h4>Batas Cakupan</h4><p>Detail sirkuit dan jenis sakelar interlock diuraikan khusus di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kriteria frekuensi akses dari Bab 3A. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memasang pintu berengsel tanpa sakelar interlock sehingga mesin tetap berputar saat pintu dibuka.</p>
  </details>
  <details>
  <summary><h3>B. Pengaman yang Dapat Disesuaikan (Adjustable Guard)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B pada pengaman yang dapat disesuaikan (adjustable guard) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penerapan dan risiko manusia pada pengaman yang disetel manual sesuai ukuran benda kerja.</p>
  <h4>Poin bahasan</h4><p>Adjustable guard mengakomodasi ukuran material berbeda (misalnya lebar bilah gergaji pita atau ketebalan kayu), namun bergantung pada penyetelan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelemahan utama: jika operator lupa menurunkan atau menyetel ulang pelindung ke ukuran benda kerja terkecil, celah berbahaya langsung terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan penanda skala ukuran jelas, pengunci cepat bebas-selip, dan instruksi penyetelan visual di dekat kenop pengatur. Periksa ulang posisi setiap pergantian ukuran bahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bor tiang atau gergaji pita, pelindung bilah harus diturunkan hingga mendekati permukaan benda kerja sehingga tidak ada gigi gergaji terbuka di atas bahan. Latihan: rancang daftar periksa 4 titik sebelum memotong material baru pada gergaji pita.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perlunya pelindung tetap untuk transmisi penggerak di bagian belakang mesin.</p>
  <h4>Keterkaitan</h4><p>Berdampingan dengan pengaman penyesuaian otomatis pada Bab 4C. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelindung disetel di posisi paling atas terus-menerus meski selalu memotong pelat tipis.</p>
  </details>
  <details>
  <summary><h3>C. Pengaman Penyesuaian Otomatis (Self-Adjusting Guard)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C pada pengaman penyesuaian otomatis (self-adjusting guard) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cara kerja pengaman berpegas atau gravitasi yang bergerak mengikuti masuknya material.</p>
  <h4>Poin bahasan</h4><p>Self-adjusting guard tertutup saat diam, terbuka sebatas dimensi material saat didorong masuk, lalu kembali menutup segera setelah pemotongan selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme balik: gaya pegas atau pemberat gravitasi wajib dijaga bebas dari serbuk gergaji/lem agar penutup tidak macet di posisi terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji fungsi balik setiap awal shift dengan mengangkat penuh pelindung lalu melepasnya; penutup harus kembali menutup tanpa tersangkut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik adalah penutup bawah pada gergaji bundar portabel (circular saw) yang menutup otomatis saat gergaji diangkat dari kayu. Latihan: sebutkan dua penyebab macetnya self-adjusting guard pada bengkel kayu dan cara mencegahnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan konstanta pegas torsi secara matematis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum pengaman titik operasi dari Bab 4B. Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Mengganjal pelindung otomatis dengan paku atau tali agar selalu terbuka demi mempercepat potongan.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi Pengaman Fisik dengan Alat Bantu Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D pada kombinasi pengaman fisik dengan alat bantu kerja dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas sah penggunaan push stick, penjepit, dan jig pemegang benda kerja.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.212(a)(3)(iii), alat bantu tangan khusus untuk menempatkan dan melepas material bersifat pelengkap pengaman, bukan pengganti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak aman tangan terhadap zona potong dijaga konsisten dengan panjang gagang pendorong dan penahan ujung (heel notch).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alat bantu berbahan lunak (kayu/plastik) bila ada risiko menyentuh bilah berputar agar tidak menimbulkan serpihan logam berbahaya saat tersangkut.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator gergaji meja memakai push stick saat lebar sisa papan kurang dari sekitar 150 mm, sembari menjaga tudung pelindung tetap terpasang. Latihan: jelaskan mengapa push stick saja tidak lolos inspeksi OSHA 1910.212.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ergonomi bentuk pegangan perkakas tangan (milik Buku 66).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kepatuhan terhadap Bab 1C (OSHA 1910.212). Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menghapus guard fisik di meja kerja hanya karena operator sudah dibekali sarung tangan atau push stick.</p>
  </details>
  <details>
  <summary><h3>E. Ergonomi Bukaan, Pemberat, dan Pencegahan Penjepitan Guard</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E pada ergonomi bukaan, pemberat, dan pencegahan penjepitan guard dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pengaman bergerak itu sendiri aman saat dibuka dan ditutup berulang kali.</p>
  <h4>Poin bahasan</h4><p>Pintu pelindung besar memerlukan pegangan ergonomis, pegas gas (gas strut) atau pengimbang berat, serta stopper mekanis agar tidak membanting jari operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bahaya sekunder (OSHA 1910.212(a)(2)): engsel, rel geser, dan tepi pintu tidak boleh menjadi titik jepit baru bagi tangan pekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji gaya tarik/angkat pintu pada beberapa sudut bukaan dan pastikan pintu tidak dapat menutup mendadak bila tekanan pneumatik atau gas strut melemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu geser vertikal berat dilengkapi penahan mekanis (mechanical catch) saat di posisi terbuka agar tidak jatuh menimpa kepala/bahu teknisi. Latihan: identifikasi dua titik jepit sekunder pada pintu geser rel baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain pintu gedung tahan api.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menghubungkan langsung ke interlock pada Bab 5. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memasang pintu engsel berat tanpa peredam jatuh atau pengunci posisi terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Interlock Pengaman dan Penguncian Pengaman (Guard Locking)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konsep fungsional sakelar interlock pintu, perbedaan interlock tanpa kunci vs. dengan pengunci (guard locking), pencegahan manipulasi (bypass), serta aturan restart aman.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Interlocking Guard</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A pada prinsip kerja interlocking guard dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan logika antara posisi pintu pengaman dan perintah penghentian bahaya mesin.</p>
  <h4>Poin bahasan</h4><p>Interlock memastikan bagian berbahaya mesin tidak dapat dijalankan saat pintu terbuka, dan membuka pintu saat mesin berjalan langsung memicu perintah berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua syarat inti: (1) fungsi keselamatan bekerja sebelum pekerja menjangkau bahaya; (2) menutup kembali pintu tidak boleh langsung menghidupkan mesin secara otomatis (kecuali desain kontrol khusus yang aman).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji fungsi interlock secara periodik: buka pintu saat mesin dalam kondisi aman/uji, verifikasi perintah berhenti aktif, lalu tutup pintu dan pastikan tombol start manual masih diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada drum pencampur berputar, OSHA 1910.212(a)(4) mewajibkan selubung ber-interlock dengan penggerak sehingga drum mustahil berputar bila tutup terbuka. Latihan: bedakan efek menutup pintu pada mesin yang memakai restart manual vs. otomatis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman ladder diagram pada safety PLC (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep movable guard dari Bab 4A. Sumber: OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sakelar interlock ke input biasa PLC non-keselamatan tanpa pengamanan kontak.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Wajib Memakai Guard Locking (Pengunci Pintu)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B pada kapan wajib memakai guard locking (pengunci pintu) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perbedaan situasi antara interlock biasa dan interlock dengan penguncian pintu.</p>
  <h4>Poin bahasan</h4><p>Guard locking diperlukan ketika waktu henti (run-down time) mesin lebih lama daripada waktu pekerja membuka pintu dan menjangkau zona bahaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: bandingkan waktu inersia berhenti (t_stop) dengan waktu tempuh akses tangan (t_access). Jika t_stop &gt; t_access, gunakan guard locking (mis. solenoid/motor lock).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur waktu putar sisa hingga berhenti penuh setelah pintu dibuka. 2) Perkirakan jarak tempuh operator ke elemen berputar. 3) Pilih jenis pengunci (power-to-lock vs. power-to-unlock) sesuai kebutuhan keselamatan dan evakuasi darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin sentrifus berputar dengan waktu melambat 18 detik tidak aman memakai interlock biasa; pintu wajib terkunci sampai sensor kecepatan nol memastikan drum diam. Latihan: tentukan apakah mesin gerinda berinersia 12 detik membutuhkan guard locking.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang sirkuit pengendali solenoid internal atau pemilihan kategori PLr.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pengukuran waktu henti pada Bab 6B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memilih pengunci power-to-lock tanpa pelepasan darurat dari dalam sel mesin yang dapat dimasuki tubuh penuh.</p>
  </details>
  <details>
  <summary><h3>C. Jenis Sakelar Interlock: Mekanis, Magnetik, dan RFID Terkode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C pada jenis sakelar interlock: mekanis, magnetik, dan rfid terkode dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik keandalan dan ketahanan manipulasi berbagai keluarga sakelar interlock.</p>
  <h4>Poin bahasan</h4><p>Sakelar lidah mekanis (tongue switch) rentan aus dan mudah dipicu objek asing; sensor magnetik non-kontak tahan debu/basah; sensor RFID terkode memiliki tingkat pengkodean tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pembukaan positif (positive opening action) pada kontak mekanis memastikan kontak memutus secara paksa bahkan bila kontak mengalami las ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tingkat perlindungan selungkup (IP rating) dengan kondisi pabrik (cuci air bertekanan, debu logam konduktif, atau minyak pemotongan).</p>
  <h4>Contoh &amp; latihan</h4><p>Di area pengelasan robotik penuh percikan dan debu besi, sakelar lidah mekanis sering tersumbat serpihan; sensor non-kontak terkode tinggi mengurangi gangguan dan manipulasi. Latihan: bandingkan risiko bypass pada sakelar lidah vs. RFID terkode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol komunikasi fieldbus keselamatan seperti CIP Safety atau PROFIsafe.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pencegahan manipulasi interlock pada Bab 5D. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memasang sakelar limit biasa tanpa fungsi positive opening sebagai satu-satunya interlock pintu.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Manipulasi dan Pemintasan (Defeat/Bypass) Interlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D pada pencegahan manipulasi dan pemintasan (defeat/bypass) interlock dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi motivasi pekerja memintas interlock dan langkah rekayasa pencegahannya.</p>
  <h4>Poin bahasan</h4><p>Pemintasan sering dipicu oleh pintu yang lambat, lokasi akses buruk, atau insentif produksi yang menghambat prosedur aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi anti-bypass (prinsip ISO 14119): sembunyikan/posisikan sulit dijangkau tanpa alat, gunakan aktuator terkode unik, pasang baut satu arah/tahan-bongkar, serta perbaiki desain proses agar nyaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap pintu ber-interlock: cari tanda selotip, magnet cadangan, kunci cadangan yang diikat permanen di dekat pintu, atau bekas pengganjal plastik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan aktuator cadangan terikat kabel di pintu mesin adalah indikator kuat kegagalan desain akses maupun pengawasan. Latihan: rumuskan 3 solusi desain (bukan hanya sanksi) untuk menghentikan kebiasaan pekerja mengganjal interlock.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tindakan disiplin ketenagakerjaan atau sanksi HRD.</p>
  <h4>Keterkaitan</h4><p>Meneruskan perhatian ergonomi pengaman dari Bab 3E dan Bab 4E. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menempelkan peringatan &#x27;Dilarang Bypass&#x27; sambil membiarkan mesin mengalami macet berulang tanpa perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Kunci Terperangkap (Trapped-Key Interlock)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E pada sistem kunci terperangkap (trapped-key interlock) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami metode penguncian mekanis berurutan yang memastikan mesin mati sebelum pintu sel terbuka.</p>
  <h4>Poin bahasan</h4><p>Trapped-key interlock memakai urutan pemindahan kunci fisik: kunci harus dicabut dari sakelar isolasi (mematikan daya) agar bisa membuka kunci pintu sel, dan terperangkap di pintu selama terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan utama: tidak bergantung pada catu daya listrik untuk mengunci urutan langkah aman, cocok untuk lingkungan ekstrem atau sel besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan urutan pelepasan kunci pada papan skema: 1) Matikan isolasi daya, 2) Putar &amp; cabut kunci primer, 3) Masukkan ke mekanisme kunci tunda/pintu, 4) Masuk sel dengan membawa kunci personal.</p>
  <h4>Contoh &amp; latihan</h4><p>Di sel pemrosesan pallet besar, membawa kunci personal ke dalam area memastikan operator tidak terkunci di dalam sementara rekan lain menyalakan mesin. Latihan: gambarkan alur 4 langkah trapped-key untuk 1 sakelar daya dan 2 pintu akses.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem manajemen kunci akses gedung kantor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual menuju isolasi energi LOTO pada Bab 11–14. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menyediakan kunci duplikat yang mudah diambil di kotak panel tanpa otorisasi ketat.</p>
  </details>
  <details>
  <summary><h3>F. Reset Manual, Deteksi Fault, dan Kesalahan Umum Interlock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5F pada reset manual, deteksi fault, dan kesalahan umum interlock dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan logika reset setelah pintu pengaman ditutup dan mendeteksi kegagalan kabel atau kontak.</p>
  <h4>Poin bahasan</h4><p>Fungsi reset manual di luar zona bahaya mencegah mesin hidup kembali sendiri saat pekerja lain masih berada di dalam sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan jalur ganda (dual-channel concept) membantu mendeteksi kabel putus atau hubung singkat tunggal pada pintu berisiko tinggi (detail kalkulasi PL/SIL di luar buku ini).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tombol reset diletakkan di lokasi yang memberi pandangan jelas ke seluruh zona bahaya. Lakukan uji fungsi setiap akhir perawatan atau pergantian komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tombol reset dipasang di sisi luar dinding pejal tanpa jendela atau cermin pandang, operator bisa mereset mesin saat teknisi masih berada di dalam. Latihan: tulis checklist uji interlock 5 butir usai perbaikan pintu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan perhitungan MTTFd, DCavg, atau CCF ≥ 65 poin (milik rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan berlanjut ke perangkat pendeteksi keberadaan pada Bab 6. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan fungsi reset otomatis aktif di pintu akses tubuh penuh (whole-body access).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perangkat Pendeteksi Keberadaan dan Jarak Aman ISO 13855</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tirai cahaya keselamatan (safety light curtain), pemindai laser, keset peka tekanan, serta perhitungan jarak aman minimum berdasarkan rumus ISO 13855:2024.</p>
  <details>
  <summary><h3>A. Jenis Perangkat Pendeteksi Keberadaan (Presence-Sensing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A pada jenis perangkat pendeteksi keberadaan (presence-sensing) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih perangkat elektronik tanpa penghalang fisik sesuai jenis akses dan lingkungan pabrik.</p>
  <h4>Poin bahasan</h4><p>Jenis utama: safety light curtain (jari/tangan/tubuh), safety laser scanner (area lantai sel), pressure-sensitive mat (keset lantai), serta light grid multi-sinar untuk perimeter.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi deteksi (d): 14 mm untuk jari, 25–30 mm untuk tangan, 40 mm untuk lengan, serta 50–70 mm atau lebih untuk tubuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah ada debu tebal, uap minyak, atau percikan las yang mengganggu sensor optik sebelum menetapkan tirai cahaya sebagai pengaman primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun pemuatan operator pada sel pengelasan robotik sering memakai tirai cahaya resolusi 25–30 mm agar operator leluasa memasukkan benda kerja tanpa membuka pintu. Latihan: pilih jenis sensor paling sesuai untuk area lantai basah berlumpur vs. sel perakitan bersih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi elektrikal IEC 61496 di tingkat desain pabrikan sensor.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelengkap movable guard dari Bab 4 dan Bab 5. Sumber: OSHA (1910.212); ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Memakai sensor fotoelektrik standar otomasi (non-safety) sebagai pengganti light curtain berperingkat keselamatan.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Jarak Aman Minimum ISO 13855:2024</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B pada rumus jarak aman minimum iso 13855:2024 dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak pemasangan minimum antara bidang deteksi sensor optik dan titik bahaya terdekat.</p>
  <h4>Poin bahasan</h4><p>Rumus utama ISO 13855:2024 (edisi ke-3, berlaku November 2024): S = (K × T) + C, dengan batas minimum S ≥ 100 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>S = jarak aman minimum (mm); K = kecepatan pendekatan (2.000 mm/s untuk tangan/jari atau 1.600 mm/s untuk tubuh/bila S ≥ 500 mm); T = t₁ + t₂ = waktu respons sensor + waktu henti mesin (s); C = jarak penetrasi (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ukur waktu respons sensor (t₁) dari datasheet dan waktu henti mesin (t₂) memakai alat ukur waktu henti. 2) Tentukan C = 8(d − 14) mm untuk d ≤ 40 mm (≥ 0), atau 850 mm untuk 40 &lt; d ≤ 70 mm. 3) Hitung S. 4) Jika S ≥ 500 mm pada kasus K = 2.000, hitung ulang dengan K = 1.600 mm/s; bila hasil baru ≤ 500 mm, tetapkan S = 500 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1 (jari, d = 14 mm): t₁ = 0,010 s, t₂ = 0,100 s → T = 0,110 s; C = 8(14−14) = 0 mm; S = 2.000 × 0,110 + 0 = 220 mm (&lt; 500 mm, tetap). Contoh 2 (tangan, d = 25 mm): t₁ = 0,012 s, t₂ = 0,120 s → T = 0,132 s; C = 8(25−14) = 88 mm; S = 2.000 × 0,132 + 88 = 352 mm. Latihan: hitung S untuk d = 30 mm, t₁ = 0,015 s, t₂ = 0,140 s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi perhitungan vertikal standar; konfigurasi miring kompleks merujuk manual pabrikan dan ISO 13855:2024 penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi input krusial bagi pemasangan tirai cahaya di Bab 6D dan uji verifikasi Bab 18. Sumber: ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan jarak aman secara kira-kira atau hanya mengukur dari ujung kotak aluminium bukan sumbu sinar optik.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Rekalkulasi K = 1.600 mm/s dan Pendekatan Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C pada aturan rekalkulasi k = 1.600 mm/s dan pendekatan horizontal dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan perhitungan ulang ketika jarak hasil melebihi 500 mm serta orientasi deteksi sejajar lantai.</p>
  <h4>Poin bahasan</h4><p>Pada kasus d ≤ 40 mm, bila hasil awal dengan K = 2.000 mencapai S ≥ 500 mm, standar mewajibkan perhitungan ulang satu kali dengan K = 1.600 mm/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pemasangan horizontal (pendekatan sejajar): C = 1.200 − 0,4 × H (minimum 850 mm), dengan H adalah tinggi bidang deteksi dari lantai (mm) dan K = 1.600 mm/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orientasi bidang deteksi: vertikal (tegak lurus arah jalan), horizontal (sejajar arah jalan), atau melompati bagian atas (C_RO dari tinggi bahaya dan tinggi sinar teratas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rekalkulasi (d = 25 mm, t₁ = 0,012 s, t₂ = 0,250 s): T = 0,262 s, C = 88 mm. Pass 1: 2.000 × 0,262 + 88 = 612 mm (≥ 500 mm). Pass 2: 1.600 × 0,262 + 88 = 507 mm → maka S = 507 mm. Contoh horizontal (t₁ = 0,0105 s, t₂ = 0,100 s, H = 200 mm): C = 1.200 − 80 = 1.120 mm; S = 1.600 × 0,1105 + 1.120 = 1.296,8 mm. Latihan: hitung ulang bila t₂ naik menjadi 0,300 s pada contoh horizontal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi pemindai seluler pada kendaraan otomatis (AGV/AMR).</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus dasar Bab 6B untuk kondisi mesin berinersia besar. Sumber: ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di angka pass 1 (612 mm) atau langsung mengambil angka 500 mm tanpa menghitung ulang pada K = 1.600 mm/s.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Menembus di Bawah, Melompati, atau Berdiri di Zona Mati</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D pada pencegahan menembus di bawah, melompati, atau berdiri di zona mati dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kegagalan perlindungan akibat ruang kosong di sekitar bidang deteksi tirai cahaya.</p>
  <h4>Poin bahasan</h4><p>Jika pekerja dapat berjalan melewati sinar lalu berdiri di antara tirai cahaya dan mesin (area blind zone/reach-over), mesin bisa hidup saat pekerja masih di dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum: tambahkan penghalang fisik samping/belakang, posisikan tinggi bidang sinar bawah/atas sesuai batas jangkauan, atau gunakan laser scanner lantai/reset manual luar sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga jalur bypass fisik: celah bawah lantai, atas tirai cahaya, serta celah samping kanan/kiri antara rangka sensor dan bodi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sel besar, bila tirai cahaya dipasang 1.000 mm dari titik operasi tanpa pengaman tambahan, pekerja bisa melangkah masuk dan berdiri di belakang tirai sehingga perlu sensor lantai tambahan. Latihan: rancang langkah pencegahan agar operator tidak berdiri di zona mati sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi radar keselamatan 3D tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan konsep Reset Manual pada Bab 5F. Sumber: ISO 13855:2024; ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan celah 35 cm di antara kolom tirai cahaya dan dinding pagar samping.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Waktu Henti (Stopping Time) dan Pemantauan Rem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E pada pengukuran waktu henti (stopping time) dan pemantauan rem dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pentingnya pengukuran waktu henti nyata mesin secara berkala sebagai bagian dari validasi jarak aman.</p>
  <h4>Poin bahasan</h4><p>Seiring keausan kampas rem kopling mekanis atau katup hidrolik, waktu henti t₂ akan memanjang sehingga jarak aman S lama menjadi tidak memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan 1 ms waktu respons atau henti mesin pada K = 2.000 mm/s menambah jarak aman sebesar 2 mm (2.000 × 0,001 = 2 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan stop-time analyzer terkalibrasi pada kondisi operasi normal maupun beban maksimum. Catat waktu henti dasar saat komisioning dan jadwalkan pengukuran ulang rutin (mis. tahunan).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rem mesin press aus sehingga t₂ naik dari 120 ms menjadi 190 ms (+70 ms), jarak aman yang dibutuhkan bertambah 140 mm (untuk K = 2.000 mm/s). Latihan: hitung tambahan jarak aman minimum bila t₂ memanjang 45 ms pada K = 2.000 mm/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain mekanis kopling-rem atau perbaikan hidrolik internal.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis utama inspeksi berkala di Bab 19B. Sumber: ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan perkiraan brosur mesin baru untuk menentukan t₂ tanpa pernah mengukur langsung di lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Tombol Henti Darurat (Emergency Stop) dan Kendali Dua Tangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan posisi tepat tombol henti darurat sebagai langkah pelengkap (bukan pengaman utama), kategori henti, serta prinsip kendali dua tangan (two-hand control).</p>
  <details>
  <summary><h3>A. Fungsi dan Batas Peran Emergency Stop (E-Stop)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A pada fungsi dan batas peran emergency stop (e-stop) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan tombol henti darurat sebagai tindakan protektif pelengkap sesuai ISO 12100 dan prinsip ISO 13850.</p>
  <h4>Poin bahasan</h4><p>E-Stop dipakai untuk menghentikan mesin secepat mungkin saat bahaya tak terduga atau keadaan darurat sudah mulai terjadi, bukan sebagai pelindung rutin terhadap titik operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri fisik baku: kepala jamur (mushroom head) warna merah dengan latar belakang kuning, mekanisme penguncian mekanis (latching) yang memerlukan reset manual sebelum restart.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan E-Stop di setiap stasiun operator, titik masuk sel, dan sepanjang konveyor panjang (atau gunakan tali tarik/pull-cord switch) agar mudah dijangkau tanpa terhalang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menekan E-Stop tidak serta-merta menghilangkan energi tersimpan seperti tekanan pneumatik atau panas elemen pemanas. Latihan: sebutkan dua alasan mengapa E-Stop tidak boleh menggantikan fixed guard atau LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode elektrikal warna kabel panel secara penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat urutan tiga langkah pada Bab 1B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan tombol E-Stop sebagai tombol stop normal harian saat mengakhiri shift atau mengambil barang.</p>
  </details>
  <details>
  <summary><h3>B. Kategori Henti 0, 1, dan 2 Secara Konseptual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B pada kategori henti 0, 1, dan 2 secara konseptual dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pilihan respons berhenti mesin agar tidak menciptakan bahaya sekunder akibat pelepasan mendadak.</p>
  <h4>Poin bahasan</h4><p>Kategori 0: pemutusan daya langsung ke aktuator (uncontrolled stop). Kategori 1: penghentian terkendali dengan daya dipertahankan selama pengereman lalu diputus (controlled stop). Kategori 2: penghentian terkendali dengan daya tetap aktif (bukan untuk E-Stop).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan kategori tergantung massa inersia, kebutuhan pengereman aktif, dan risiko gravitasi saat daya diputus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan skenario dengan kategori: bila beban jatuh bebas berbahaya saat daya mati, gunakan rem mekanis pegas (fail-safe) atau Kategori 1 sebelum pemutusan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin spindel berkecepatan sangat tinggi, Kategori 1 memperlambat putaran secara aktif dengan drive sebelum memutus kontaktor agar berhenti lebih cepat dibanding meluncur bebas. Latihan: jelaskan mengapa Kategori 2 tidak memenuhi syarat E-Stop.</p>
  <h4>Batas Cakupan</h4><p>Tidak mendalami algoritma pengereman regeneratif pada variable frequency drive (VFD).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spesifikasi kebutuhan henti Bab 5B dan Bab 6E. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memutus daya seketika pada mesin beban gantung berat tanpa rem penahan gagal-aman (fail-safe brake).</p>
  </details>
  <details>
  <summary><h3>C. Sakelar Tali Tarik (Pull-Cord / Rope Pull Switch) di Konveyor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C pada sakelar tali tarik (pull-cord / rope pull switch) di konveyor dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan henti darurat sepanjang jalur transportasi material terbuka yang tidak praktis diisi ratusan tombol.</p>
  <h4>Poin bahasan</h4><p>Pull-cord switch menggunakan kawat baja bertegang yang membentang di sisi jalur konveyor; menarik kawat atau putusnya kawat langsung memicu henti darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penempatan: kawat harus dapat diraih operator dari posisi kerja normal maupun berjalan di sepanjang jalur konveyor, serta memakai indikator reset lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketegangan kawat setiap minggu menggunakan indikator posisi di kotak sakelar agar tidak kendor (gagal terpicu) atau terlalu kencang (sering trip palsu).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konveyor batu bara atau pengemasan sepanjang 40 m, sakelar tali tarik di sepanjang sisi pejalan kaki memungkinkan pekerja menghentikan sabuk dari titik mana pun. Latihan: buat 3 poin pengecekan mingguan pull-cord switch.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sabuk konveyor atau rol penegang material.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi E-Stop dari Bab 7A. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menutup kawat tarik di balik tumpukan palet atau kotak sehingga sulit dijangkau saat darurat.</p>
  </details>
  <details>
  <summary><h3>D. Kendali Dua Tangan (Two-Hand Control) dan Prinsip Sinkronisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D pada kendali dua tangan (two-hand control) dan prinsip sinkronisasi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kedua tangan operator berada di luar titik operasi selama fase berbahaya siklus mesin.</p>
  <h4>Poin bahasan</h4><p>Two-hand control mewajibkan kedua tombol ditekan hampir bersamaan (sinkron, umumnya selisih waktu kecil mis. ≤ 0,5 detik) dan ditahan selama gerakan menutup berbahaya berlangsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Fitur anti-tie-down mencegah pekerja mengganjal satu tombol agar mesin bisa dioperasikan dengan satu tangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Letakkan kedua tombol dengan penghalang pemisah agar tidak bisa ditekan satu tangan atau siku. 2) Pastikan tombol ditempatkan pada jarak aman yang dihitung memakai prinsip ISO 13855 (umumnya K = 1.600 mm/s untuk pendekatan dua tangan).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin press hidrolik kecil satu operator, kendali dua tangan melindungi operator sendiri, tetapi tidak melindungi rekan kedua yang berdiri di sisi samping mesin. Latihan: identifikasi dua cara umum operator mengakali two-hand control dan pencegahannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak panel HMI kompleks untuk lini otomatis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan jarak aman Bab 6B pada aplikasi mekanis tekan. Sumber: OSHA (1910.212); ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menganggap two-hand control aman bagi dua pekerja sekaligus di satu mesin tanpa pengaman tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Pengawasan Visual dan Ergonomi Penempatan Tombol Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E pada pengawasan visual dan ergonomi penempatan tombol keselamatan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kejelasan identifikasi warna, bentuk, dan orientasi seluruh tombol keselamatan di sekitar mesin.</p>
  <h4>Poin bahasan</h4><p>Tombol darurat harus tidak terhalang, berjarak jangkau nyaman, bebas kerak oli/debu yang membuat macet, dan terpisah secara fisik dari tombol start/siklus normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelabelan ringkas berbahasa Indonesia yang jelas pada pelat kuning di sekeliling E-Stop mempercepat pengenalan saat panik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memasang kerah pelindung (shroud) terlalu tinggi di sekeliling E-Stop yang menyulitkan pemukulan telapak tangan saat darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tombol start hijau dan tombol reset biru berada berdampingan rapat dengan E-Stop tanpa jarak visual, risiko salah tekan saat situasi darurat meningkat. Latihan: audit letak E-Stop pada satu panel kendali bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kognitif antarmuka layar sentuh (milik Buku 68).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan beralih ke gambaran umum keselamatan sel terintegrasi Bab 8. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menutupi tombol E-Stop dengan kotak kaca terkunci sehingga memperlambat waktu reaksi darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keselamatan Sistem Mesin Terintegrasi dan Pengantar Sel Robot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas interaksi keselamatan antar-mesin dalam satu lini produksi, mode kerja terbatas (jog/teach), serta gambaran singkat keselamatan sel robot sebelum menyerahkan detail penuh ke rumpun robotika.</p>
  <details>
  <summary><h3>A. Zona Antarmuka dan Bahaya Terjepit Antar-Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A pada zona antarmuka dan bahaya terjepit antar-mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bahaya yang muncul di titik pertemuan dua mesin berurutan yang masing-masing sudah aman sendiri.</p>
  <h4>Poin bahasan</h4><p>Bahaya antarmuka muncul di konveyor transfer, lengan pemindah otomatis, serta celah penumpuk palet yang menyempit saat kedua unit bergerak bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip batas sistem: mesin A + mesin B + perangkat transfer dinilai sebagai satu kesatuan terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi gabungan saat kedua mesin menyala sinkron; cari celah geser baru atau benda kerja jatuh yang dapat mengundang pekerja masuk tanpa LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua konveyor yang disambung membentuk celah gunting jika rol ujung keduanya tidak dilengkapi pelat pengisi (filler plate). Latihan: gambarkan 2 contoh bahaya baru yang timbul saat dua mesin terpisah dihubungkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur jaringan SCADA atau PLC induk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemetaan batas ruang dari Bab 2A pada tingkat lini. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membeli dua mesin bersertifikat aman secara terpisah namun lupa menilai risiko titik sambungannya.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki Penghentian Lini dan Propagasi Sinyal Darurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B pada hierarki penghentian lini dan propagasi sinyal darurat dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah menekan satu E-Stop menghentikan satu mesin saja atau seluruh zona sel yang saling bergantung.</p>
  <h4>Poin bahasan</h4><p>Zona E-Stop (stop span) harus dirancang agar menghentikan satu unit tidak menciptakan tumpukan benda jatuh, tekanan berlebih, atau ledakan uap pada unit lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar pengelompokan jelas: batas fisik setiap zona E-Stop ditandai warna garis lantai atau papan zona yang seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks sebab–akibat (cause-and-effect matrix) ringkas antara setiap tombol E-Stop/pintu dan aktuator yang harus berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mesin pengisi botol di tengah lini berhenti darurat, konveyor masuk di hulunya juga harus berhenti agar botol tidak bertumpuk dan pecah ke lantai. Latihan: susun matriks henti sederhana untuk lini 3 mesin seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak memprogram blok logika E-Stop di perangkat lunak PLC.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep kategori henti dari Bab 7B. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua konveyor lini berhenti tanpa memikirkan bahaya penumpukan panas atau material.</p>
  </details>
  <details>
  <summary><h3>C. Mode Operasi Terbatas: Setup, Jogging, dan Kecepatan Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C pada mode operasi terbatas: setup, jogging, dan kecepatan aman dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami aturan keselamatan saat pekerja harus masuk atau mengamati dekat zona berbahaya untuk penyetelan.</p>
  <h4>Poin bahasan</h4><p>Saat pengaman harus dibuka sementara untuk penyetelan atau ajar (teach), energi/kecepatan wajib dibatasi melalui kombinasi tombol pengaktif tiga posisi (enabling device) dan gerak hold-to-run.</p>
  <h4>Definisi &amp; notasi</h4><p>Hold-to-run: mesin hanya bergerak selama tombol ditekan terus dan langsung berhenti jika dilepas (atau ditekan penuh panik pada 3-position enabling switch).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan mode penyetelan memakai sakelar kunci pemilih mode agar tidak dapat dipindah sembarangan oleh operator tak berwenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama pelurusan cetakan pada mesin otomatis, kecepatan linier dibatasi rendah dan teknisi harus menahan tombol hold-to-run agar gerakan langsung berhenti bila tersandung. Latihan: jelaskan perbedaan posisi tengah vs. posisi tekan penuh pada enabling switch tiga posisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi parameter drive safe-limited-speed (SLS).</p>
  <h4>Keterkaitan</h4><p>Menjembatani kondisi antara operasi normal dan perawatan LOTO. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pekerjaan penyetelan jarak dekat dengan kecepatan produksi penuh sambil mengganjal pintu.</p>
  </details>
  <details>
  <summary><h3>D. Gambaran Umum Keselamatan Sel Robot Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D pada gambaran umum keselamatan sel robot industri dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep perimeter, pintu ber-interlock, dan zona kolaboratif pada sel robot secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Sel robot tradisional memisahkan manusia dan robot dengan pagar perimeter tetap (fixed fencing) dan pintu ber-interlock, sedangkan aplikasi kolaboratif mengandalkan pembatasan daya/gaya dan sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak jangkauan maksimum (maximum envelope) robot ditambah panjang benda kerja menentukan radius batas aman pagar perimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi agar tidak ada ruang sempit antara bodi robot dan tiang pagar yang bisa menjepit tubuh teknisi saat melakukan teaching di dalam sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan stopper mekanis pada sumbu dasar robot membatasi area gerak sehingga ruang sel tetap aman meski terjadi kesalahan program. Latihan: sebutkan 3 lapis pengaman minimum yang wajib ada pada sel pengelasan robotik tertutup.</p>
  <h4>Batas Cakupan</h4><p>Detail rekayasa robot sel, kinematika, dan standar ISO 10218/TS 15066 diserahkan ke rumpun Robotika dan Sistem Robot Cerdas.</p>
  <h4>Keterkaitan</h4><p>Memenuhi arahan Batas Cakupan di bagian awal buku. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sebuah robot aman sebagai &#x27;cobot&#x27; tanpa menilai bahaya benda kerja tajam yang digenggamnya.</p>
  </details>
  <details>
  <summary><h3>E. Penandaan Batas Zona Aman di Lantai Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E pada penandaan batas zona aman di lantai kerja dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan marka visual, garis lantai, dan simbol peringatan untuk memperkuat kesadaran spasial pekerja.</p>
  <h4>Poin bahasan</h4><p>Marka lantai membedakan jalur pejalan kaki aman, zona henti darurat, area penyimpanan sementara, serta arah bukaan pintu pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Langkah 3 ISO 12100: marka lantai berfungsi memperkuat pengaman fisik, bukan menggantikan pagar pada bahaya mekanis berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan garis lantai tidak pudar oleh minyak/forklift dan sejalan dengan posisi panel reset maupun titik berkumpul darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Area sapuan pintu berengsel diberi garis lengkung lantai agar tidak pernah terhalang palet yang dapat mengunci jalan keluar pekerja. Latihan: inspeksi satu sel mesin dan catat 2 area garis lantai yang hilang atau terhalang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perencanaan ergonomi jalur logistik gudang menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pengaman operasional (Bab 1–8) dan bersiap masuk ke standar fungsional serta LOTO. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan garis kuning di lantai sebagai pengganti pagar fisik pada zona gerak cepat berbahaya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengantar Fungsi Keselamatan Mesin dan SRP/CS</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara konseptual hubungan ISO 12100 dan ISO 13849-1:2023 untuk bagian sistem kendali terkait keselamatan (SRP/CS) tanpa masuk ke perhitungan matematis PL/SIL.</p>
  <details>
  <summary><h3>A. Kedudukan ISO 13849-1:2023 dalam Ekosistem Standar Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A pada kedudukan iso 13849-1:2023 dalam ekosistem standar mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran standar Tipe A, Tipe B, dan Tipe C dalam merancang serta mengaudit mesin pabrik.</p>
  <h4>Poin bahasan</h4><p>ISO 12100 adalah standar Tipe A (prinsip umum penilaian risiko). ISO 13849-1:2023, ISO 13855:2024, ISO 13857, ISO 14119, dan ISO 14120 adalah standar Tipe B (aspek pengaman umum). Standar Tipe C mengatur mesin spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>SRP/CS (Safety-Related Parts of Control Systems): bagian sistem kendali yang merespons sinyal keselamatan dan mencapai kondisi aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengaudit mesin baru, periksa standar mana yang dirujuk pabrikan pada dokumen spesifikasi teknis dan buku panduan operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin press memakai ISO 12100 untuk penilaian risiko, ISO 14120 untuk pagar tetap, dan ISO 13849-1:2023 untuk memastikan sirkuit interlock pintu cukup andal. Latihan: kelompokkan 4 standar ISO di atas ke dalam Tipe A atau Tipe B.</p>
  <h4>Batas Cakupan</h4><p>Pemilik perhitungan rinci PL/SIL dan pemrograman safety PLC adalah rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan rujukan standar yang muncul pada Bab 1–8. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu standar tunggal seperti ISO 12100 sudah memuat ukuran celah kisi dan rumus jarak light curtain.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Performance Level (PL a–e) secara Kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B pada konsep performance level (pl a–e) secara kualitatif dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arti tingkatan keandalan fungsi keselamatan tanpa melakukan komputasi probabilistik.</p>
  <h4>Poin bahasan</h4><p>ISO 13849-1 mendefinisikan lima tingkat kinerja dari PL a (keandalan paling rendah, untuk risiko kecil) hingga PL e (keandalan paling tinggi, untuk risiko fatal/irreversibel).</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan PL yang dibutuhkan (PLr) secara kualitatif merujuk pada keparahan cedera (S1/S2), frekuensi paparan (F1/F2), dan peluang penghindaran (P1/P2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemahaman PLr untuk menanyakan spesifikasi pengaman ke vendor mesin: apakah komponen pengganti yang dibeli memiliki peringkat setara dengan bawaan pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sakelar interlock pintu mesin press yang cedera beratnya fatal (S2) rusak, menggantinya dengan sakelar murah tak bersertifikasi akan menjatuhkan tingkat keselamatan mesin. Latihan: sebutkan 3 variabel kualitatif pembentuk PLr.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai numerik PFHd atau memakai perangkat lunak SISTEMA; dibahas di rumpun Kontrol Mekatronika dan Robotika.</p>
  <h4>Keterkaitan</h4><p>Membantu teknisi lapangan membaca label teknis komponen keselamatan. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Mengganti relai keselamatan (safety relay) yang rusak dengan relai kontrol standar demi menghemat biaya.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Kategori Arsitektur B sampai 4 Secara Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C pada konsep kategori arsitektur b sampai 4 secara ringkas dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa sebagian pintu keselamatan memakai dua kabel/saluran paralel bukan satu.</p>
  <h4>Poin bahasan</h4><p>Arsitektur saluran tunggal (single-channel) gagal berbahaya bila satu kontak macet/mengelas; arsitektur saluran ganda (dual-channel) dengan pemantauan memungkinkan deteksi kegagalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah kunci: redundansi (dua jalur terpisah), diagnostik (deteksi kesalahan otomatis), dan fail-safe (kembali ke kondisi aman saat daya putus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat inspeksi panel, jangan menjumper salah satu kanal sakelar ganda atau menggabungkan kabel dua kanal ke satu terminal karena menghilangkan fungsi deteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu pengaman ber-relay keselamatan, pengelasan satu kontak tidak langsung membiarkan mesin menyala saat pintu dibuka pada arsitektur saluran ganda terpantau. Latihan: jelaskan bahaya melakukan jumper pada satu saluran pintu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan skema kelistrikan EPLAN atau pengujian injeksi arus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5F tentang deteksi kesalahan interlock. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Melakukan bypass satu saluran karena dianggap mesin masih berjalan normal.</p>
  </details>
  <details>
  <summary><h3>D. Spesifikasi Fungsi Keselamatan (SRS) Sederhana di Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D pada spesifikasi fungsi keselamatan (srs) sederhana di pabrik dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui isi dokumen spesifikasi keselamatan praktis untuk komunikasi antara tim K3, produksi, dan vendor.</p>
  <h4>Poin bahasan</h4><p>SRS merangkum setiap fungsi keselamatan: pemicu (pintu/sensor/tombol), kondisi aman yang dituju, kategori henti (0/1), waktu respons maksimum, dan perilaku reset.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumen SRS mencegah kesalahpahaman saat memesan mesin baru atau memodifikasi panel lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi 5 kolom minimum SRS sebelum menandatangani pesanan pembelian mesin otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris SRS: &#x27;Pemicu: Pintu A dibuka → Kondisi aman: motor pengaduk berhenti → Kategori henti: 1 → Reset: manual luar sel&#x27;. Latihan: tulis satu baris SRS sederhana untuk tirai cahaya stasiun perakitan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuat berkas CRC checksum program safety PLC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2D (register risiko) ke proses serah terima mesin Bab 18. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memesan mesin baru hanya dengan klausul &#x27;lengkap dengan standar K3&#x27; tanpa menulis SRS fungsional.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Validasi dan Larangan Modifikasi Tanpa Otorisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E pada dokumentasi validasi dan larangan modifikasi tanpa otorisasi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keaslian setelan dan dokumen teknis sistem kendali keselamatan selama masa pakai mesin.</p>
  <h4>Poin bahasan</h4><p>Paket dokumen penting mencakup skema listrik/pneumatik terbaru (as-built), daftar komponen keselamatan, hasil uji fungsi FAT/SAT, serta panduan perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip kendali perubahan: mengunci akses parameter panel keselamatan dan menyimpan catatan setiap penggantian suku cadang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah ada perbedaan antara skema cetak di pintu panel dan kabel nyata di lapangan sebelum melakukan troubleshooting.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kecelakaan perawatan terjadi karena teknisi hanya melihat skema lama yang belum mencatat perubahan sakelar interlock tiga tahun lalu. Latihan: sebutkan 3 dokumen minimum yang wajib tersedia di berkas teknis satu mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi UKCA/CE legal di Eropa secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan standar fungsi keselamatan dan bersiap masuk ke LOTO. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Membuang manual asli mesin atau menghapus nomor identifikasi kabel saat penggantian komponen.</p>
  </details>
  <details>
  <summary><h3>F. Jembatan dari Pengaman Operasional Menuju Energi Terkendali (LOTO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9F pada jembatan dari pengaman operasional menuju energi terkendali (loto) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan pengaman pintu/interlock sudah TIDAK cukup sehingga LOTO penuh mutlak diperlukan.</p>
  <h4>Poin bahasan</h4><p>Operasi normal dilindungi pengaman (OSHA 1910.212); aktivitas servis, perbaikan, dan perawatan tempat pekerja berisiko terpapar start-up tak terduga wajib memakai LOTO (OSHA 1910.147).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas: interlock atau tombol E-Stop bukanlah perangkat isolasi energi untuk pekerjaan perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bagan keputusan sederhana: jika tugas memerlukan masuk tubuh ke zona bahaya atau melepas pengaman tetap untuk servis, selalu jalankan LOTO penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi yang mengganti pisau potong dengan hanya mengandalkan pintu interlock terbuka terancam bila rekan lain menutup pintu atau kabel sakelar mengalami gangguan. Latihan: klasifikasikan 4 tugas ke kelompok &#x27;cukup interlock&#x27; atau &#x27;wajib LOTO&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghilangkan pengecualian minor servicing sangat sempit dari OSHA 1910.147 tanpa verifikasi tertulis ketat.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung bagi Bab 10–16 (LOTO). Sumber: OSHA (1989); OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tombol stop panel atau pintu interlock sama amannya dengan gembok LOTO di pemutus daya utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengamanan Mesin Spesifik Bengkel Manufaktur Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas contoh penerapan prinsip pengamanan titik operasi dan bagian berputar pada lima kelompok mesin paling umum di bengkel teknik mesin.</p>
  <details>
  <summary><h3>A. Mesin Bubut dan Risiko Terbelit (Entanglement)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A pada mesin bubut dan risiko terbelit (entanglement) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi titik bahaya lilitan pada chuck, benda kerja berputar, serta poros pembawa.</p>
  <h4>Poin bahasan</h4><p>Bahaya dominan mesin bubut: pakaian longgar, rambut panjang, perhiasan, atau sarung tangan kain yang tertarik masuk ke putaran benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengaman utama: chuck guard ber-interlock, perisai percikan geser (carriage shield), dan pelindung poros ulir penuntun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan larangan ketat memakai sarung tangan saat memegang benda dekat rahang chuck berputar; gunakan alat kait kawat untuk menarik tatal panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kecelakaan serius sering terjadi ketika operator mencoba mengamplas poros berputar sambil memakai sarung tangan katun. Latihan: sebutkan 3 perangkat pengaman fisik wajib pada mesin bubut konvensional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter pemakanan atau kecepatan potong permesinan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip OSHA 1910.212(a)(1) dari Bab 1C. Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Memakai sarung tangan kerja saat mendekati benda kerja berputar untuk menghindari panas atau serpihan tajam.</p>
  </details>
  <details>
  <summary><h3>B. Mesin Frais dan Mesin Bor Tiang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B pada mesin frais dan mesin bor tiang dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi bahaya mata potong berputar, serpihan terbang, serta benda kerja yang terlempar akibat penjepitan lemah.</p>
  <h4>Poin bahasan</h4><p>Pengaman titik operasi pada mesin frais dan bor mencakup pelindung mata potong dapat disetel/transparan dan penjepitan kuat benda kerja di ragum/meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip tambahan: kunci ragum (chuck key) selalu dicabut segera dari cekam sebelum motor dihidupkan; gunakan pegas chuck key bila memungkinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan serpihan menggunakan kuas dan pengait logam, bukan tangan telanjang atau meniupnya langsung dengan udara tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Melemparnya pelat tipis tak terjepit dari meja bor tiang berisiko memotong tangan operator lebih sering daripada sentuhan mata bor itu sendiri. Latihan: susun daftar 4 pemeriksaan keselamatan pra-operasi mesin bor tiang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengoperasian CNC G-code.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pengaturan adjustable guard pada Bab 4B. Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Memegang pelat logam tipis dengan tangan kiri sambil mengebor dengan tangan kanan.</p>
  </details>
  <details>
  <summary><h3>C. Mesin Gerinda Duduk dan Risiko Pecah Roda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C pada mesin gerinda duduk dan risiko pecah roda dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak penyetelan work rest dan pelindung lidah (tongue guard) pada mesin gerinda bangku.</p>
  <h4>Poin bahasan</h4><p>Pengaman utama roda gerinda: selubung baja kokoh, work rest (tumpuan benda kerja), tongue guard (penahan serpihan atas), dan kaca perisai mata.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penyetelan praktis yang umum diuji: work rest sedekat mungkin dengan batu (maks. 1/8 inci / 3 mm) dan tongue guard di bagian atas (maks. 1/4 inci / 6 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan ring test ringan (ketukan untuk mendengar suara jernih tanpa bunyi retak) sebelum memasang batu gerinda baru; jangan gunakan batu yang pernah terjatuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Celah work rest 10 mm yang terlalu lebar menyebabkan benda kerja terseret masuk di antara tumpuan dan batu lalu memecahkan roda gerinda. Latihan: evaluasi kepatuhan mesin gerinda dengan celah work rest 5 mm dan tongue guard 9 mm.</p>
  <h4>Batas Cakupan</h4><p>Detail spesifikasi ketebalan flensa mesin gerinda khusus merujuk manual standar mesin terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh praktis pengaman dapat disetel dari Bab 4B. Sumber: OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Menggerinda pada sisi samping roda gerinda datar yang tidak dirancang menerima beban lateral.</p>
  </details>
  <details>
  <summary><h3>D. Mesin Press Mekanis, Hidrolik, dan Geser (Shear)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D pada mesin press mekanis, hidrolik, dan geser (shear) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengendalikan bahaya titik operasi berdampak fatal (amputasi/remuk) pada mesin potong dan tekan.</p>
  <h4>Poin bahasan</h4><p>Mesin seperti guillotine cutter, shears, dan power presses tercantum langsung dalam OSHA 1910.212(a)(3)(iv) sebagai mesin yang lazim wajib berpelindung titik operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode umum: fixed barrier guard, light curtain berjarak aman (ISO 13855), atau two-hand control.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat pergantian cetakan (die changeover) atau pembersihan di bawah ram atas, wajib gunakan balok penahan mekanis (safety block/die block) yang terhubung ke prosedur LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengandalkan tekanan oli hidrolik semata untuk menahan ram atas tetap di udara saat teknisi memasukkan tangan sangat berbahaya jika selang pecah. Latihan: pilih kombinasi pengaman untuk mesin shear pelat berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gaya tekan hidraulik atau desain cetakan progresif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 (light curtain), Bab 7D (two-hand control), dan Bab 13 (energi gravitasi LOTO). Sumber: OSHA (1910.212); OSHA (1989); ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menahan posisi ram hanya dengan tombol stop panel saat mengganti pisau potong.</p>
  </details>
  <details>
  <summary><h3>E. Transmisi Daya: Sabuk, Puli, Rantai, dan Roda Gigi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E pada transmisi daya: sabuk, puli, rantai, dan roda gigi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup semua sumber nip point dan belitan pada elemen pemindah daya berputar.</p>
  <h4>Poin bahasan</h4><p>Seluruh sabuk-V, puli, rantai, sproket, roda gigi, dan kopling berputar di area jangkauan pekerja wajib ditutup pengaman tetap (enclosing guard).</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa bagian belakang dan sisi bawah puli yang sering terlewat saat fabrikasi pelindung lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penandaan arah putaran di luar pelindung dan pastikan baut pengaman terpasang lengkap kembali usai pemeriksaan ketegangan sabuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Ujung poros berpasak yang menonjol keluar dari bantalan sangat rawan mengait pakaian kerja meski putarannya tampak lambat. Latihan: audit 2 unit kompresor atau pompa di pabrik terhadap kelengkapan tutup sabuk belakang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung daya transmisi sabuk atau rasio gigi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan prinsip fixed guard Bab 3 secara langsung. Sumber: OSHA (1910.212); Kemnaker RI (2016).</p>
  <h4>Kesalahan umum</h4><p>Hanya menutup sisi depan sabuk-V menghadap lorong, sementara sisi belakang menuju dinding dibiarkan terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dasar-Dasar Lockout/Tagout (LOTO) dan Program Kendali Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan OSHA 29 CFR 1910.147 sebagai standar kendali energi berbahaya saat servis dan perawatan: cakupan, pembagian peran pekerja, serta pilihan lockout dibanding tagout.</p>
  <details>
  <summary><h3>A. Cakupan dan Tujuan Standar OSHA 29 CFR 1910.147</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A pada cakupan dan tujuan standar osha 29 cfr 1910.147 dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan prosedur LOTO wajib diterapkan dan perbedaan tugas servis/perawatan dibanding operasi normal.</p>
  <h4>Poin bahasan</h4><p>OSHA 1910.147 (berlaku 2 Januari 1990) melindungi pekerja dari energisasi tak terduga, start-up mendadak, atau pelepasan energi tersimpan saat servis dan perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga elemen program wajib: (1) prosedur kendali energi tertulis, (2) pelatihan pekerja, dan (3) inspeksi periodik tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan LOTO setiap kali pekerja harus melepas/memintas pengaman atau meletakkan bagian tubuh di titik operasi maupun jalur gerak mesin saat perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Membersihkan tinta di rol mesin cetak, mengganti bilah potong, atau menyetel sakelar batas di dalam panel masuk cakupan servis/perawatan wajib LOTO. Latihan: bedakan satu contoh tugas normal vs. tugas wajib LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar kelistrikan tegangan tinggi khusus di luar kendali energi mekanis/industri umum.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemisahan yang diperkenalkan pada Bab 9F. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Mengira LOTO hanya berlaku untuk pekerjaan listrik, bukan perbaikan hidrolik, pneumatik, atau mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Peran Pekerja: Authorized, Affected, dan Other</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B pada tiga peran pekerja: authorized, affected, dan other dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tanggung jawab dan tingkat pelatihan bagi tiga kategori pekerja dalam program LOTO.</p>
  <h4>Poin bahasan</h4><p>Authorized employee: pekerja yang secara resmi mengunci/melabeli mesin dan melaksanakan servis. Affected employee: operator yang mengoperasikan mesin atau bekerja di area servis. Other employee: pekerja lain yang mungkin lewat di area.</p>
  <h4>Definisi &amp; notasi</h4><p>Larangan tegas (1910.147(c)(8)): pemasangan dan pelepasan perangkat lockout/tagout hanya boleh dilakukan oleh authorized employee terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nama seluruh authorized employee dalam daftar otorisasi fasilitas; latih ulang bila terjadi perubahan tugas, mesin baru, prosedur baru, atau ketidaksesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator produksi yang tidak diberi otorisasi dilarang melepas gembok teknisi listrik meski pekerjaan tampak sudah selesai. Latihan: tentukan kategori peran bagi teknisi HVAC, operator bubut, dan staf kebersihan lorong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur organisasi manajemen SDM pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kewajiban notifikasi pada Bab 12 dan pelatihan Bab 17. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Meminjamkan gembok LOTO pribadi kepada pekerja baru yang belum dilatih sebagai authorized employee.</p>
  </details>
  <details>
  <summary><h3>C. Lockout vs. Tagout: Hierarki dan Keterbatasan Tagout</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C pada lockout vs. tagout: hierarki dan keterbatasan tagout dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penguncian fisik (lockout) selalu lebih utama dibanding label peringatan semata (tagout).</p>
  <h4>Poin bahasan</h4><p>Jika perangkat isolasi energi mampu dikunci (lockable), standar mewajibkan penggunaan lockout. Tagout hanya diizinkan bila perangkat fisik tidak dapat dikunci atau fasilitas membuktikan perlindungan setara penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan eksplisit OSHA 1910.147(c)(7)(ii)(E): label tag dapat menimbulkan rasa aman palsu (false sense of security) karena tidak menghalangi pemutaran sakelar secara fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat audit mesin lama, rencanakan modifikasi/retrofit tuas pemutus daya yang tidak memiliki lubang gembok agar menjadi lockable.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin produksi tua dengan sakelar putar tertutup tanpa pengait gembok, program wajib menambahkan penutup pengunci sakelar sementara sebelum meretrofit pemutus baru. Latihan: sebutkan 2 alasan utama mengapa tagout saja lebih lemah dari lockout.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan katalog gembok merek tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan perangkat keras LOTO pada Bab 14. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menggantungkan label &#x27;Jangan Dinyalakan&#x27; tanpa memasang gembok pada pemutus daya yang sebenarnya memiliki lubang kunci.</p>
  </details>
  <details>
  <summary><h3>D. Elemen Wajib Prosedur Kendali Energi Spesifik-Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D pada elemen wajib prosedur kendali energi spesifik-mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun isi minimum lembar prosedur LOTO tertulis per unit mesin.</p>
  <h4>Poin bahasan</h4><p>Dokumen prosedur wajib mencantumkan: pernyataan penggunaan, langkah shutdown/isolasi/penguncian/pelepasan energi tersimpan, langkah pelepasan/transfer LOTO, serta cara verifikasi efektivitas isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari prosedur generik satu lembar untuk seluruh pabrik bila mesin memiliki banyak sumber energi (listrik + hidrolik + pneumatik + gravitasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan foto berwarna lokasi sakelar/katup isolasi pada lembar prosedur yang dilaminasi dan ditempel langsung di badan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pemotong laser memerlukan prosedur spesifik karena memiliki daya listrik utama, gas bantu bertekanan, dan unit pendingin terpisah. Latihan: tulis kerangka 4 komponen prosedur LOTO untuk mesin kompresor piston.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual perawatan internal pabrikan mesin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan format kerja bagi langkah operasional Bab 12. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan lembar prosedur LOTO hanya di lemari manajer K3 sehingga tidak pernah dibaca teknisi di lantai.</p>
  </details>
  <details>
  <summary><h3>E. Kewajiban Pemberitahuan (Notification) ke Pekerja Terdampak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E pada kewajiban pemberitahuan (notification) ke pekerja terdampak dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan komunikasi sebelum penerapan dan sesudah pelepasan LOTO agar tidak terjadi salah pengoperasian.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.147(c)(9), affected employees wajib diberi tahu sebelum perangkat LOTO dipasang dan setelah dilepas kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Komunikasi ganda: lisan langsung di lokasi mesin dan catatan pada buku serah terima shift/papan status pemeliharaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi siapa saja operator yang sedang menangani lini tersebut sebelum memutus energi agar tidak menghentikan proses darurat secara membahayakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memutus pasokan udara tekan sentral tanpa memberi tahu operator pengepres di jalur cabang dapat menyebabkan silinder penjepit melepaskan benda kerja secara mendadak. Latihan: tulis kalimat notifikasi standar sebelum dan sesudah LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pesan darurat radio pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur pelaksanaan langkah LOTO Bab 12. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan tombol OFF dan menggembok mesin sementara operator lain masih bekerja di sisi belakang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Enam Langkah Penerapan LOTO dan Pelepasan Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah urutan baku penerapan LOTO (persiapan hingga verifikasi zero energy state) serta empat langkah pelepasan aman kembali ke produksi berdasarkan OSHA 1910.147(d) dan (e).</p>
  <details>
  <summary><h3>A. Langkah 1 &amp; 2: Persiapan dan Mematikan Mesin (Shutdown)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A pada langkah 1 &amp; 2: persiapan dan mematikan mesin (shutdown) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis/besaran energi sebelum menghentikan mesin dengan urutan normal.</p>
  <h4>Poin bahasan</h4><p>Persiapan mengharuskan authorized employee mengetahui jenis dan besaran energi, bahayanya, serta cara pengendaliannya. Shutdown dilakukan mengikuti prosedur penghentian normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan benar mencegah kerusakan peralatan maupun hentakan tekanan mendadak yang berbahaya bagi pekerja di dekatnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa lembar prosedur spesifik mesin, beri tahu affected employees, lalu tekan tombol stop normal dan tunggu putaran/gerak berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Mematikan mesin ekstruder panas dengan langsung memutus pemutus arus utama tanpa pendinginan bisa menyebabkan tekanan uap tersisa tinggi. Latihan: urutkan tindakan persiapan sebelum menekan tombol shutdown pada mesin bubut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur darurat pemadaman kebakaran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan inventarisasi energi dari Bab 2B dan notifikasi Bab 11E. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Langsung menarik sakelar pemutus beban utama (main disconnect) saat motor masih menarik arus penuh.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 3 &amp; 4: Isolasi Sumber Energi dan Pemasangan LOTO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B pada langkah 3 &amp; 4: isolasi sumber energi dan pemasangan loto dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus seluruh titik isolasi energi fisik dan mengamankannya dengan gembok/tag pribadi.</p>
  <h4>Poin bahasan</h4><p>Perangkat isolasi energi (energy isolating device) adalah sakelar pemutus, pemutus sirkuit, katup saluran, atau blok mekanis — BUKAN tombol push-button atau selektor kendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu orang = satu gembok = satu kunci (hanya satu kunci per gembok dipegang oleh pemiliknya sendiri).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan sakelar/katup ke posisi OFF/AMAN/TERTUTUP, lalu pasang gembok pribadi atau hasp multi-lubang sehingga tuas tidak dapat dipindahkan kembali ke posisi ON.</p>
  <h4>Contoh &amp; latihan</h4><p>Tombol Emergency Stop hanya memutus sirkuit kendali; teknisi tetap wajib mengunci sakelar pemutus utama (circuit breaker/disconnect switch). Latihan: sebutkan dua contoh perangkat yang bukan energy isolating device.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata cara isolasi listrik tegangan menengah (MV/HV switching).</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke pelepasan energi tersimpan pada Bab 13. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Memasang gembok hanya pada tombol berhenti panel atau meminjamkan kunci cadangan ke supervisor.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 5: Pengendalian dan Pelepasan Energi Tersimpan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C pada langkah 5: pengendalian dan pelepasan energi tersimpan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan atau mengunci secara fisik sisa energi setelah pemutus utama dikunci.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.147(d)(5), seluruh energi tersimpan atau residual yang berpotensi berbahaya wajib dibuang, diputus, ditahan, atau diamankan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tindakan tipikal: membuka bleed valve pneumatik, membuang tekanan akumulator hidrolik, mengganjal beban gravitasi (cribbing/safety block), melepaskan tegangan pegas, serta menunggu pendinginan termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika energi dapat terakumulasi kembali (misal kebocoran katup perlahan), lakukan pemantauan berkala selama pekerjaan berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem hidrolik, meski pompa mati dan tergembok, oli bertekanan di akumulator tetap bisa menggerakkan silinder saat selang dibuka. Latihan: sebutkan 3 bentuk energi tersimpan yang wajib dikendalikan sebelum memperbaiki mesin press.</p>
  <h4>Batas Cakupan</h4><p>Diuraikan lebih rinci berdasarkan tipe energi pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjamin keamanan sebelum uji verifikasi Bab 12D. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Melepas fitting selang hidrolik segera setelah mematikan listrik tanpa mengecek jarum pengukur tekanan nol.</p>
  </details>
  <details>
  <summary><h3>D. Langkah 6: Verifikasi Isolasi (&#x27;Try Out&#x27; / Zero Energy State)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D pada langkah 6: verifikasi isolasi (&#x27;try out&#x27; / zero energy state) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara nyata bahwa mesin tidak dapat menyala kembali sebelum tangan masuk ke zona bahaya.</p>
  <h4>Poin bahasan</h4><p>Sesuai 1910.147(d)(6), authorized employee wajib memverifikasi isolasi dan de-energisasi efektif sebelum memulai servis.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip &#x27;Test–Try&#x27;: pastikan semua orang aman dari mesin, lalu coba tekan tombol START atau operasikan kontrol normal; mesin wajib tetap diam total. Kemudian kembalikan kontrol ke posisi OFF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk panel listrik, gunakan alat uji tegangan terverifikasi (metode uji hidup–uji mati–uji hidup / live-dead-live) oleh personel berkompeten.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin yang tidak berbunyi belum tentu terisolasi; salah membaca label pemutus arus (misal mengunci mesin B saat akan memperbaiki mesin A) akan langsung terungkap saat uji tekan tombol START. Latihan: tulis alasan mengapa tombol START wajib dikembalikan ke OFF setelah uji coba gagal nyala.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi teknisi listrik untuk pengukuran tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Merupakan langkah paling kritis penentu keberhasilan seluruh Bab 12. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar pelindung setelah memasang gembok tanpa pernah mencoba tombol START untuk menguji isolasi.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Pelepasan LOTO (Release from Lockout/Tagout)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E pada prosedur pelepasan loto (release from lockout/tagout) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengembalikan mesin ke status operasi secara tertib tanpa meninggalkan perkakas atau pekerja di dalam.</p>
  <h4>Poin bahasan</h4><p>Empat langkah pelepasan (1910.147(e)): (1) pasang kembali pengaman, inspeksi mesin, bersihkan perkakas tak perlu; (2) pastikan semua pekerja berada di posisi aman; (3) lepas gembok/tag oleh pemiliknya; (4) beri tahu affected employees mesin siap dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan pelepasan menjamin tidak ada kunci yang terlepas saat rekan lain masih berada di area berputar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan penyisiran visual menyeluruh (walk-around) di sekeliling mesin dan cek kembali hitungan perkakas tangan sebelum membuka gembok terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Meninggalkan kunci pas di dalam penutup kopling saat start-up dapat melontarkannya menembus pelindung dan melukai operator. Latihan: urutkan 4 langkah pelepasan LOTO secara benar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelepasan paksa saat pemilik gembok tidak di tempat (dibahas khusus di Bab 15C).</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penuh LOTO satu orang satu mesin. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan operator langsung menyalakan mesin sebelum penutup sabuk pengaman dipasang kembali.</p>
  </details>
  <details>
  <summary><h3>F. Penghentian Sementara untuk Uji Coba dan Reposisi (Testing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12F pada penghentian sementara untuk uji coba dan reposisi (testing) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur prosedur aman ketika mesin perlu diberi daya sesaat selama servis untuk pengujian atau reposisi.</p>
  <h4>Poin bahasan</h4><p>OSHA 1910.147(f)(1) mengizinkan pelepasan sementara LOTO dengan urutan ketat: bersihkan perkakas, jauhkan pekerja, lepas LOTO, nyalakan untuk uji/reposisi, lalu matikan dan pasang ulang LOTO bila servis berlanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji coba berenergi wajib dilakukan dengan jarak aman dan pengawasan penuh tanpa pekerja berada di titik jepit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh teknisi mengetahui kapan daya akan diberikan sementara dan kembali diputus sebelum menyentuh ulang bagian bergerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menyetel sensor posisi silinder pneumatik, teknisi sering perlu menggerakkan mesin sekali lalu mematikan dan mengunci kembali untuk mengencangkan braket. Latihan: sebutkan 5 langkah urutan aman pelepasan sementara LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membenarkan pekerjaan perawatan rutin dilakukan dalam keadaan berenergi penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prosedur pelepasan Bab 12E dengan kasus khusus Bab 15. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyetel komponen mekanis dengan tangan sambil daya tetap aktif agar tidak repot memasang ulang gembok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengendalian Energi Tersimpan Spesifik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode isolasi dan verifikasi energi nol untuk lima kelompok energi tersimpan utama di pabrik teknik mesin: hidrolik, pneumatik, mekanis/pegas/gravitasi, termal, dan listrik residual.</p>
  <details>
  <summary><h3>A. Energi Hidrolik dan Akumulator Bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A pada energi hidrolik dan akumulator bertekanan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan fluida bertekanan tinggi yang mampu menembus kulit (hydraulic injection) atau menggerakkan silinder.</p>
  <h4>Poin bahasan</h4><p>Sumber sisa utama: akumulator bertekanan nitrogen/oli, jalur tertutup antara katup pengarah dan silinder beban, serta saluran balik tersumbat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur dasar: tutup katup isolasi, buka katup buang (bleed/dump valve), turunkan beban ke posisi mati/ganjal mekanis, lalu baca pengukur tekanan hingga 0 bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memeriksa kebocoran selang hidrolik bertekanan menggunakan telapak tangan; gunakan potongan karton atau pelat kayu tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada tekanan sisa 50 bar, semburan jarum oli melalui lubang kecil sanggup menembus sarung tangan dan kulit. Latihan: sebutkan 3 langkah mengosongkan energi sisa dari sirkuit silinder hidrolik vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian katup proporsional hidrolik.</p>
  <h4>Keterkaitan</h4><p>Memperinci Langkah 5 LOTO pada Bab 12C. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tekanan pompa saja sementara katup penahan beban (check valve) masih mengunci tekanan tinggi di silinder.</p>
  </details>
  <details>
  <summary><h3>B. Energi Pneumatik dan Tangki Udara Terkompresi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B pada energi pneumatik dan tangki udara terkompresi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi udara tekan pada jalur cabang mesin dan mengosongkan sisa tekanan dari silinder serta tangki kecil.</p>
  <h4>Poin bahasan</h4><p>Gunakan katup isolasi ber-exhaust (lockout dump valve) yang sekaligus membuang udara sisi hilir (downstream) ke atmosfer saat ditutup dan dikunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi suara desisan berhenti penuh dan indikator tekanan pada FRL (Filter-Regulator-Lubricator) menunjukkan 0 bar/psi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sumbat telinga saat membuang volume udara besar melalui lubang buang cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder udara ganda yang tampak diam dapat tiba-tiba menggeser lengan penjepit jika salah satu saluran masih menyimpan udara bertekanan 6 bar. Latihan: mengapa katup bola biasa tanpa lubang buang (bleed port) kurang aman untuk isolasi pneumatik?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efisiensi kompresor atau perawatan pengering udara sentral.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan pneumatik bagi bahasan hidrolik Bab 13A. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menutup suplai udara dari pipa utama pabrik tanpa membuang udara sisa yang terperangkap di sisi mesin.</p>
  </details>
  <details>
  <summary><h3>C. Energi Mekanis: Gravitasi, Pegas, dan Momentum Putar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C pada energi mekanis: gravitasi, pegas, dan momentum putar dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan bahaya gerak fisik tanpa sumber listrik maupun fluida akibat berat sendiri atau tegangan pegas.</p>
  <h4>Poin bahasan</h4><p>Metode pengendalian: ganjal mekanis bersertifikasi (safety blocks, wedges, pin pengunci), menurunkan bagian terangkat ke lantai dasar, dan menunggu roda gila (flywheel) berhenti penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep keamanan: balok penahan wajib mampu menahan seluruh beban statis ditambah faktor keamanan, serta dipasang dengan penahan agar tak terpeleset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri warna kontras terang (misal kuning/merah) pada safety block dan pasang kabel interlock opsional sehingga mesin tak dapat menyala bila balok masih terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pintu tungku atau ram press berbobot 2 ton tetap dapat jatuh fatal meski seluruh kabel listrik sudah dicabut dan digembok. Latihan: identifikasi 2 contoh komponen mesin berenergi pegas berbahaya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas tekuk kolom baja secara struktural.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kewajiban blok/penahan pada Bab 10D dan Bab 12C. Sumber: OSHA (1989); OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Memakai potongan kayu palet rapuh atau pipa bekas untuk mengganjal ram press berat.</p>
  </details>
  <details>
  <summary><h3>D. Energi Termal, Uap, dan Cairan Panas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D pada energi termal, uap, dan cairan panas dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi teknisi dari luka bakar akibat panas laten pada cetakan, pipa uap, dan oli termal.</p>
  <h4>Poin bahasan</h4><p>Suhu sisa tidak hilang seketika saat pemanas dimatikan; isolasi ganda (double block and bleed) atau pelat buta (blind flange) sering dibutuhkan pada pipa uap bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator verifikasi: termometer inframerah non-kontak menunjukkan suhu permukaan aman sebelum kontak kulit, disertai APD tahan panas bila mendesak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup katup isolasi uap, buka drain kondensat, pastikan tekanan uap nol, dan jadwalkan waktu pendinginan realistis dalam rencana kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencabut flensa pipa oli pemanas pada suhu 180 °C tanpa menunggu pendinginan dan pembuangan dapat memicu luka bakar luas maupun penyalaan uap oli. Latihan: sebutkan dua metode verifikasi energi termal aman.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ketel uap (boiler) bertekanan tinggi atau pengolahan limbah kimia (Bidang 09).</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan cakupan energi non-listrik dalam OSHA 1910.147. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar gasket pipa setelah tuas uap ditutup tanpa memeriksa sisa uap dan kondensat panas.</p>
  </details>
  <details>
  <summary><h3>E. Energi Listrik Residual (Kapasitor dan Catu Daya Ganda)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E pada energi listrik residual (kapasitor dan catu daya ganda) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahaya tegangan tersisa pada kapasitor besar, inverter (VFD), serta sumber daya cadangan seperti UPS.</p>
  <h4>Poin bahasan</h4><p>Bank kapasitor pada VFD dapat menyimpan tegangan DC berbahaya selama beberapa menit setelah pemutus arus utama dimatikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tunggu waktu pelepasan pabrikan (bleed-down time), lalu ukur tegangan menggunakan multimeter terkalibrasi oleh personel listrik berkualifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah mesin memiliki lebih dari satu suplai daya (daya motor 380 V dan daya kontrol 220 V / UPS terpisah).</p>
  <h4>Contoh &amp; latihan</h4><p>Mematikan MCB daya utama motor tidak otomatis mematikan rangkaian kontrol 24 V atau tegangan balik dari sensor eksternal. Latihan: sebutkan 3 langkah dasar memastikan energi listrik nol pada panel berpenggerak VFD.</p>
  <h4>Batas Cakupan</h4><p>Analisis keselamatan kerja listrik rinci dan jarak batas arc flash berada di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar energi Bab 2B dan uji coba Bab 12D. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Membuka dan menyentuh terminal bus DC inverter segera setelah lampu indikator depan terlihat redup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perangkat Keras Lockout/Tagout dan Persyaratan Mutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat teknis OSHA 1910.147(c)(5) untuk gembok, pengait hasp, tag peringatan, pengunci katup/pemutus arus, serta kotak kunci kelompok (lockbox).</p>
  <details>
  <summary><h3>A. Lima Syarat Baku Perangkat LOTO (OSHA 1910.147(c)(5))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A pada lima syarat baku perangkat loto (osha 1910.147(c)(5)) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh perangkat pengunci dan label memenuhi standar kekuatan, keseragaman, dan identifikasi.</p>
  <h4>Poin bahasan</h4><p>Syarat wajib: (1) singularly identified (khusus LOTO, tidak dipakai hal lain), (2) durable (tahan lingkungan), (3) standardized (seragam warna/bentuk/ukuran/format), (4) substantial (kuat), (5) identifiable (jelas pemiliknya).</p>
  <h4>Definisi &amp; notasi</h4><p>Gembok LOTO harus cukup kuat sehingga tidak bisa dilepas tanpa tenaga berlebihan atau alat pemotong khusus seperti pemotong baut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan gembok LOTO (mis. merah untuk mekanik, kuning untuk listrik, biru untuk operator) dari gembok loker, gudang, atau kotak perkakas.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai gembok gudang warna perak dengan kunci master bersama untuk mengunci sakelar mesin melanggar prinsip singularly identified dan kepemilikan tunggal. Latihan: nilai 4 kriteria OSHA pada satu gembok plastik komposit LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengujian laboratorium UL/ANSI bahan plastik.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat teknis pelaksanaan aturan Bab 11C. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Memakai gembok yang juga memiliki kunci duplikat yang digantung di paku ruang pengawas.</p>
  </details>
  <details>
  <summary><h3>B. Persyaratan Fisik dan Teks Label Peringatan (Tagout)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B pada persyaratan fisik dan teks label peringatan (tagout) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun standar kekuatan tali pengikat dan pesan larangan yang jelas pada label tagout.</p>
  <h4>Poin bahasan</h4><p>Tag harus tahan cuaca/basah/lingkungan korosif dan mencantumkan legenda larangan tegas seperti: &#x27;JANGAN DIJALANKAN&#x27;, &#x27;JANGAN DIBUKA&#x27;, &#x27;JANGAN DITUTUP&#x27;, &#x27;JANGAN DIENERGISASI&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengikat tagout harus berjenis sekali pakai yang tidak mudah terlepas sendiri (min. tahan tarik setara pengikat nilon kuat sesuai standar fasilitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan nama pemilik, departemen/nomor kontak, tanggal pemasangan, dan alasan singkat perbaikan pada permukaan tag yang tahan luntur minyak.</p>
  <h4>Contoh &amp; latihan</h4><p>Tag kertas biasa yang diikat tali rafia mudah sobek oleh kipas pendingin atau luntur oleh cairan pemotong (coolant) dalam satu jam. Latihan: tulis contoh format label tagout berbahasa Indonesia baku yang memenuhi OSHA 1910.147(c)(5)(iii).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup label bahan kimia GHS (milik Buku 65).</p>
  <h4>Keterkaitan</h4><p>Menjaga kejelasan informasi bagi affected employees Bab 11E. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menulis label menggunakan spidol biasa yang langsung terhapus saat terkena uap atau pelumas.</p>
  </details>
  <details>
  <summary><h3>C. Adaptor Pengunci: Breaker, Steker, dan Berbagai Jenis Katup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C pada adaptor pengunci: breaker, steker, dan berbagai jenis katup dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat pengunci khusus agar tuas sakelar, steker listrik, dan roda katup benar-benar terkunci aman.</p>
  <h4>Poin bahasan</h4><p>Jenis perangkat: universal circuit breaker lockout, plug lockout box (untuk mesin bersteker/cord-and-plug), gate valve clam-shell cover, ball valve lockout, dan cable lockout serbaguna.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peralatan cord-and-plug di bawah kendali eksklusif satu pekerja, OSHA memberi ketentuan khusus selama steker tidak terlepas dari pandangan/kendali langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan kotak LOTO portabel lengkap bagi tim perawatan agar mereka selalu membawa pengunci yang cocok dengan ukuran katup dan sakelar pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Gembok yang digantung langsung pada lubang kecil di ujung tuas katup bola sering masih bisa digeser setengah terbuka; penutup pengunci katup bola mencegah putaran fisik penuh. Latihan: pilih adaptor pengunci untuk mesin las bersteker 3 fasa dan katup gerbang (gate valve) pipa 4 inci.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instalasi pipa industri atau perhitungan laju aliran katup.</p>
  <h4>Keterkaitan</h4><p>Memastikan Langkah 3 dan 4 Bab 12B dapat dijalankan di semua tipe energi. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Mengikat tuas katup hanya dengan tali kawat tipis tanpa alat pengunci katup.</p>
  </details>
  <details>
  <summary><h3>D. Hasp Multi-Lubang dan Kotak Kunci Kelompok (Group Lockbox)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D pada hasp multi-lubang dan kotak kunci kelompok (group lockbox) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani banyak pekerja pada satu mesin atau satu pekerja pada banyak titik isolasi energi.</p>
  <h4>Poin bahasan</h4><p>Lockout hasp memperluas satu lubang sakelar agar dapat dipasang hingga 6 gembok atau lebih. Group lockbox menyimpan kunci isolasi utama di dalam kotak terkunci yang diamankan oleh gembok masing-masing anggota tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keamanan: kotak tidak dapat dibuka selama masih ada satu saja gembok pekerja terpasang di bagian luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan kunci operasi kelompok untuk mengunci semua titik isolasi. 2) Masukkan semua kunci itu ke dalam lockbox. 3) Verifikasi isolasi. 4) Setiap pekerja memasang gembok pribadinya di luar kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat overhaul besar lini pengemasan oleh 10 teknisi dengan 8 sakelar isolasi, memakai lockbox membutuhkan 1 gembok pribadi per orang di kotak, bukan 80 gembok berserakan di panel. Latihan: jelaskan keuntungan efisiensi dan keamanan lockbox dibanding 8 hasp bertumpuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan otorisasi izin kerja (permit-to-work) ruang terbatas.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat keras utama untuk prosedur kelompok Bab 15A. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kunci ke lockbox sebelum proses verifikasi zero energy state selesai dilaksanakan.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan, Penggantian, dan Inventaris Stasiun LOTO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E pada pemeliharaan, penggantian, dan inventaris stasiun loto dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketersediaan, keutuhan, dan kerapian perangkat LOTO agar teknisi tidak terdorong mengambil jalan pintas.</p>
  <h4>Poin bahasan</h4><p>Stasiun LOTO dinding (shadow board) memudahkan pengawasan visual gembok yang sedang terpakai dan perangkat yang hilang atau rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Gembok retak, silinder macet, atau label rusak wajib segera ditarik dan diganti baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inventarisasi bulanan di setiap stasiun LOTO area produksi dan catat nomor seri gembok aktif milik tiap authorized employee.</p>
  <h4>Contoh &amp; latihan</h4><p>Kekurangan adaptor pengunci katup kecil sering menjadi alasan utama mengapa teknisi hanya mengandalkan tagout pada katup tersebut. Latihan: susun daftar perlengkapan minimum untuk satu stasiun LOTO bengkel pemesinan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengadaan aset pabrik secara finansial.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan perangkat keras dan masuk ke situasi LOTO khusus Bab 15. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan gembok yang sudah macet dan sulit dibuka tetap berada di papan stasiun hingga mengganggu jadwal perawatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Situasi Khusus LOTO: Kelompok, Pergantian Shift, dan Kontraktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengendalian energi pada pekerjaan tim lintas divisi, estafet antar-shift, pelepasan gembok pekerja yang tidak di tempat, serta koordinasi kontraktor luar sesuai OSHA 1910.147(f).</p>
  <details>
  <summary><h3>A. LOTO Kelompok (Group Lockout/Tagout): Tipe A dan Tipe B</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A pada loto kelompok (group lockout/tagout): tipe a dan tipe b dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin perlindungan tiap pekerja dalam kru perawatan setara dengan penguncian pribadi tunggal.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.147(f)(3): Tipe A menuntut setiap pekerja memasang gembok pribadi langsung pada tiap perangkat isolasi; Tipe B memakai satu koordinator yang mengunci titik isolasi lalu tiap pekerja menggembok lockbox.</p>
  <h4>Definisi &amp; notasi</h4><p>Wajib ada satu authorized employee utama yang memikul tanggung jawab koordinasi keseluruhan urutan aman kelompok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap pekerja dalam kru tetap wajib melakukan atau menyaksikan sendiri verifikasi energi nol sebelum mulai menyentuh mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang magang atau teknisi mekanik tidak boleh bekerja &#x27;menumpang&#x27; pada gembok milik rekan listriknya; gembok pribadinya wajib ikut terpasang. Latihan: bandingkan risiko bila satu pekerja lupa memasang gembok di skenario Tipe A vs. Tipe B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen konflik tim lintas fungsi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perangkat keras lockbox dari Bab 14D. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ketua tim memasang satu gembok &#x27;mewakili 5 orang&#x27; tanpa gembok pribadi masing-masing.</p>
  </details>
  <details>
  <summary><h3>B. Pergantian Shift dan Estafet Gembok Tanpa Celah Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B pada pergantian shift dan estafet gembok tanpa celah energi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada jeda sesaat pun ketika mesin tidak terkunci saat pergantian shift perawatan.</p>
  <h4>Poin bahasan</h4><p>Aturan inti OSHA 1910.147(f)(4): petugas shift masuk memasang gembok pribadinya terlebih dahulu sebelum petugas shift keluar melepas gemboknya (atau gunakan gembok transisi khusus shift).</p>
  <h4>Definisi &amp; notasi</h4><p>Jeda penguncian 10 detik saat istirahat ganti shift sudah cukup untuk memicu kecelakaan start-up tak terduga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan serah terima tertulis mengenai status energi tersimpan, komponen yang sudah dibongkar, dan posisi semua perangkat LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perbaikan mesin press yang berlangsung 2 hari, teknisi shift pagi datang, memasang gemboknya di hasp/lockbox, memverifikasi kondisi, barulah teknisi shift malam melepas gemboknya. Latihan: tulis urutan 4 langkah serah terima LOTO antar-shift.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jadwal kerja lembur atau perhitungan upah shift.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol kelompok dari Bab 15A. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Melepas gembok di akhir shift malam karena berpikir shift pagi akan datang memasangnya kembali setengah jam lagi.</p>
  </details>
  <details>
  <summary><h3>C. Pelepasan Paksa Gembok Saat Pemilik Tidak Ada di Fasilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C pada pelepasan paksa gembok saat pemilik tidak ada di fasilitas dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan prosedur ketat darurat bila gembok LOTO tertinggal padahal pemiliknya sudah pulang atau tidak dapat dijangkau.</p>
  <h4>Poin bahasan</h4><p>Prosedur pengecualian wajib OSHA 1910.147(e)(3) mencakup 3 langkah terverifikasi: (1) pastikan pemilik gembok tidak berada di fasilitas; (2) lakukan semua upaya wajar untuk menghubunginya dan memberi tahu; (3) beri tahu kembali pemilik tersebut sebelum ia kembali bekerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemotongan gembok hanya boleh disetujui oleh pejabat manajemen/K3 berwenang setelah inspeksi fisik menyeluruh memastikan mesin aman dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kejadian pemotongan gembok pada formulir khusus lengkap dengan bukti upaya telepon/pesan, foto kondisi mesin, dan tanda tangan persetujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memotong gembok semata-mata karena rekan lupa membawanya tanpa mengecek loker, toilet, atau sisi dalam mesin berisiko fatal jika pemiliknya ternyata sedang beristirahat atau bekerja di balik dinding mesin. Latihan: susun 4 syarat wajib sebelum supervisor boleh memotong gembok tertinggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sanksi ketenagakerjaan bagi pelanggar aturan kunci.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengecualian terkendali dari aturan &#x27;hanya pemilik melepas kunci&#x27; Bab 11B. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan kunci cadangan di laci supervisor agar mudah membuka gembok tanpa prosedur resmi.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi LOTO dengan Kontraktor Luar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D pada koordinasi loto dengan kontraktor luar dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah miskomunikasi energi antara teknisi internal pabrik dan tim vendor/kontraktor servis.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.147(f)(2), pemberi kerja internal dan kontraktor wajib saling menginformasikan program kendali energi masing-masing sebelum pekerjaan dimulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar penguncian yang lebih ketat wajib diterapkan bersama; semua pekerja kontraktor ikut menaruh gembok pribadi pada titik isolasi/lockbox.</p>
  <h4>Rumus &amp; prosedur</h4><p>Adakan rapat keselamatan pra-kerja (pre-job safety briefing) singkat di lokasi mesin untuk memetakan setiap pemutus daya dan katup bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Vendor perawatan pendingin dari luar yang tidak tahu adanya sakelar sekunder internal pabrik rawan tersengat atau terjepit jika tidak didampingi authorized employee lokal. Latihan: sebutkan 3 butir wajib dalam rapat pra-kerja LOTO kontraktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul asuransi atau perjanjian kontrak bisnis vendor.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kewajiban notifikasi Bab 11E pada pihak eksternal. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan kontraktor bekerja dengan hanya memakai tanda &#x27;Sedang Diservis Vendor&#x27; tanpa gembok pribadi.</p>
  </details>
  <details>
  <summary><h3>E. Pekerjaan Jarak Jauh, Jalur Panjang, dan Pipa Lintas Ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E pada pekerjaan jarak jauh, jalur panjang, dan pipa lintas ruang dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi tantangan penguncian pada konveyor antar-gedung, pompa transfer, dan sistem energi terdistribusi.</p>
  <h4>Poin bahasan</h4><p>Pada sistem berjarak jauh, titik isolasi berada di ruang panel yang tidak terlihat dari tempat servis sehingga label tag identifikasi unik per mesin sangat krusial.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kode penomoran permanen (mis. MCC-P2-CB14) yang seragam pada panel listrik, pipa, bodi mesin, dan lembar prosedur LOTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi ganda melalui radio/telepon sebelum mencoba uji tekan START bila pemutus arus berjarak ratusan meter dari area kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah mengunci pompa cadangan P-102B sementara teknisi membongkar pompa P-102A di lantai lain adalah kesalahan klasik yang bisa dicegah dengan label jelas dan uji coba verifikasi. Latihan: buat sistem penomoran tag sederhana untuk 2 mesin pompa sejajar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur SCADA pemantauan jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menyiapkan langkah audit kepatuhan Bab 16–19. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penamaan panel hanya dengan tulisan spidol tidak permanen seperti &#x27;Motor Baru&#x27; atau &#x27;Pompa Lama&#x27;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penerapan Praktis LOTO pada Kasus Pemeliharaan Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima skenario studi kasus singkat di bengkel manufaktur untuk melatih penerapan gabungan pengaman mesin dan LOTO dari identifikasi energi hingga pelepasan aman.</p>
  <details>
  <summary><h3>A. Kasus 1: Penggantian Sabuk-V pada Motor Kipas Buang Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A pada kasus 1: penggantian sabuk-v pada motor kipas buang industri dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan LOTO enam langkah pada peralatan berenergi listrik dan putaran inersia sederhana.</p>
  <h4>Poin bahasan</h4><p>Bahaya: start-up tak terduga motor, jepitan jari di puli saat menggeser sabuk, serta putaran balik akibat aliran angin alami (windmilling).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi: matikan sakelar normal → kunci disconnect switch MCC → tunggu kipas diam → tahan bilah bila berputar karena aliran angin → uji tombol START → ganti sabuk → pasang ulang guard → lepas LOTO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tutup belakang pengaman sabuk ikut terpasang kencang sebelum uji coba operasi kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas buang besar di atap atau cerobong, angin dari luar dapat memutar bilah meski listrik sudah dikunci sehingga perlu penahan mekanis ringan. Latihan: lengkapi urutan pelepasan aman 4 langkah untuk kasus penggantian sabuk-V ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan tegangan tali sabuk-V secara mekanika.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10E dan Bab 12 secara terpadu. Sumber: OSHA (1989); OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Mengganti sabuk hanya dengan mematikan tombol OFF hijau/merah di kotak panel lokal tanpa menggembok pemutus arus.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Pembersihan Macet di Mesin Pengemas Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B pada kasus 2: pembersihan macet di mesin pengemas otomatis dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas antara pelepasan macet ber-interlock dan servis wajib LOTO penuh.</p>
  <h4>Poin bahasan</h4><p>Bila membersihkan sisa kardus hanya membuka pintu ringan tanpa melepas pengaman tetap atau masuk area berenergi tersimpan tinggi, interlock terverifikasi dapat digunakan sesuai prosedur fasilitas. Bila macet parah membutuhkan pembongkaran atau masuk tubuh penuh, wajib LOTO.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi teridentifikasi: listrik penggerak, udara tekan pendorong (6 bar), dan elemen pemanas penyegel (190 °C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan alat pengait panjang agar operator dapat menarik kemasan macet tanpa memasukkan tangan terlalu dekat dengan pemotong.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin pengemas mengalami macet 15 kali per shift, perbaikan akar penyebab mekanis di jalur masuk jauh lebih efektif daripada melatih ulang pekerja agar bersabar menunggu LOTO. Latihan: identifikasi energi tersimpan mana yang paling sering terlewat pada mesin pengemas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik downtime OEE produksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 (interlock) dan Bab 12 (LOTO). Sumber: OSHA (1989); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tangan di celah samping melewati tirai cahaya untuk menyambar kardus tersangkut sambil mesin tetap siaga.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Perbaikan Silinder Hidrolik pada Mesin Press</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C pada kasus 3: perbaikan silinder hidrolik pada mesin press dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pengendalian energi ganda: listrik, tekanan hidrolik tersisa, dan beban gravitasi ram.</p>
  <h4>Poin bahasan</h4><p>Titik kritis: meski motor pompa listrik dikunci, ram atas berpotensi turun akibat kebocoran seal internal dan oli di akumulator masih bertekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan pengamanan: turunkan ram ke dasar atau pasang safety block mekanis → kunci pemutus listrik pompa → buang tekanan akumulator hingga pengukur menunjukkan 0 bar → verifikasi energi nol → lepas selang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib gunakan safety block khusus bersertifikasi yang ditaruh di bawah ram sebelum tangan masuk ruang cetakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan safety block adalah kontrol fisik terhadap gravitasi yang tetap melindungi pekerja meskipun katup hidrolik bocor perlahan sepanjang hari. Latihan: susun 3 syarat verifikasi sebelum melepas baut tutup silinder hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi dinding silinder hidrolik.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 13A dan Bab 13C secara langsung. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Membongkar selang bertekanan saat ram masih tertahan di udara hanya mengandalkan tekanan oli.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Perawatan Konveyor Panjang oleh Dua Kru Shift</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D pada kasus 4: perawatan konveyor panjang oleh dua kru shift dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan LOTO kelompok memakai lockbox dengan prosedur pergantian shift tanpa celah.</p>
  <h4>Poin bahasan</h4><p>Dua tim mekanik dan listrik bekerja sepanjang 30 m konveyor dari shift pagi ke shift sore, disertai sakelar utama di ruang MCC terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur: satu koordinator utama mengunci disconnect MCC dan katup rem pneumatik → kunci dimasukkan ke lockbox di dekat pintu masuk area → tiap anggota tim memasang gembok pribadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat pergantian shift, gembok shift baru dipasang di lockbox terlebih dahulu sebelum gembok shift lama dilepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Keberadaan pull-cord switch di konveyor tidak boleh dijadikan tempat penguncian; isolasi wajib berada di pemutus daya utama. Latihan: jelaskan tindakan wajib jika ada 1 pekerja shift pagi yang gemboknya tertinggal dan ia sudah pulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan proyek pemeliharaan tahunan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14D dan Bab 15A–15C. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyuruh koordinator satu orang melepas gemboknya sendiri untuk semua orang demi mempercepat uji coba sore.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Inspeksi Berkala di Dalam Sel Robot Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E pada kasus 5: inspeksi berkala di dalam sel robot pengelasan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan protokol masuk sel robot ber-interlock/trapped-key dengan LOTO untuk pemeliharaan nozzle.</p>
  <h4>Poin bahasan</h4><p>Bahaya di dalam sel: gerakan cepat lengan robot, busur listrik las, percikan panas, serta gas pelindung (argon/CO₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pembersihan/penggantian komponen di dalam sel, isolasi daya penggerak robot dan daya sumber las sesuai prosedur LOTO/trapped-key dan pastikan gas pelindung ditutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menutup kembali pintu sel dan menyalakan robot, lakukan penyisiran visual seluruh sudut sel untuk memastikan tidak ada teknisi tertinggal di zona gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci trapped-key yang dibawa masuk ke saku teknisi memberi jaminan fisik bahwa tidak ada orang lain dapat menutup pintu dan menekan reset di luar sel. Latihan: sebutkan 3 energi tambahan di sel pengelasan robotik selain gerak mekanis.</p>
  <h4>Batas Cakupan</h4><p>Detail standar sel robot penuh diserahkan ke rumpun Robotika dan Sistem Robot Cerdas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5E (trapped-key) dan Bab 8D (sel robot). Sumber: OSHA (1989); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Masuk ke sel robot hanya dengan menekan tombol E-Stop luar sambil membiarkan pintu tetap dapat ditutup rekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pelatihan, Kompetensi, dan Budaya Anti-Bypass</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kurikulum pelatihan keselamatan mesin dan LOTO berdasarkan OSHA 1910.147(c)(7), pemicu pelatihan ulang, evaluasi kompetensi praktik, dan penguatan budaya pelaporan bahaya.</p>
  <details>
  <summary><h3>A. Materi Wajib Pelatihan Authorized, Affected, dan Other</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A pada materi wajib pelatihan authorized, affected, dan other dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kedalaman kurikulum pelatihan sesuai tingkat paparan energi tiap pekerja.</p>
  <h4>Poin bahasan</h4><p>Authorized employee wajib dilatih mengenali energi berbahaya, jenis/besaran energi di tempat kerja, metode isolasi, serta cara verifikasi efektivitas kontrol. Affected employee memahami tujuan dan larangan mengganggu LOTO. Other employee memahami aturan dasar larangan menghidupkan mesin terkunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan pelatihan wajib mencantumkan nama peserta, tanggal, materi, nama pelatih, dan bukti evaluasi kompetensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan mesin nyata di lantai pabrik (bukan hanya presentasi kelas) untuk memperagakan lokasi katup, hasp, dan uji tekan START.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pekerja tahu teori enam langkah LOTO di kelas, tetapi kesulitan menemukan katup bleed pneumatik tersembunyi di bawah rangka mesin. Latihan: tulis 3 perbedaan pokok materi pelatihan authorized vs. affected employee.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang modul e-learning interaktif atau LMS perusahaan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembagian peran dari Bab 11B. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan satu video singkat 15 menit untuk semua karyawan termasuk teknisi perawatan baru.</p>
  </details>
  <details>
  <summary><h3>B. Pemicu Pelatihan Ulang (Retraining) Wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B pada pemicu pelatihan ulang (retraining) wajib dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi yang mengharuskan pekerja segera mengikuti penyegaran pelatihan LOTO dan pengaman mesin.</p>
  <h4>Poin bahasan</h4><p>Sesuai OSHA 1910.147(c)(7)(iii), pelatihan ulang wajib dilakukan bila: (1) ada perubahan tugas kerja, (2) mesin/proses baru menimbulkan bahaya baru, (3) ada perubahan prosedur kendali energi, atau (4) inspeksi menemukan ketidaksesuaian.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelatihan ulang bertujuan memulihkan kompetensi dan menghilangkan kebiasaan jalan pintas sebelum kecelakaan terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan tanda centang verifikasi pelatihan LOTO sebagai prasyarat sebelum teknisi diizinkan bekerja pada lini baru yang baru diinstal.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila inspeksi tahunan menemukan teknisi lupa memverifikasi uji tombol START sebelum membongkar guard, pelatihan ulang segera wajib diberikan dan dicatat. Latihan: sebutkan 3 pemicu pelatihan ulang tanpa menunggu insiden cedera.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi profesi eksternal jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan temuan audit Bab 19B ke perbaikan kompetensi. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menunggu terjadinya kecelakaan amputasi barulah mengulang sosialisasi keselamatan mesin.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Praktik (Hands-On Demonstration)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C pada uji kompetensi praktik (hands-on demonstration) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesiapan teknisi baru secara objektif melalui peragaan langsung prosedur LOTO.</p>
  <h4>Poin bahasan</h4><p>Lembar uji praktik memeriksa: membaca prosedur spesifik, notifikasi, shutdown normal, isolasi semua energi, pemasangan gembok pribadi, pembuangan sisa energi, uji tekan START, serta pelepasan aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: 100% langkah kritis (isolasi, pelepasan energi tersimpan, verifikasi energi nol) berhasil dilakukan tanpa bantuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji praktik bersama pengawas K3 berpengalaman menggunakan dua skenario mesin berbeda (satu berenergi sederhana, satu berenergi ganda).</p>
  <h4>Contoh &amp; latihan</h4><p>Ujian pilihan ganda di kertas belum membuktikan pekerja mampu mengoperasikan adaptor pengunci katup bola atau lockbox dengan benar. Latihan: buat checklist penilaian praktik 5 poin utama untuk menguji teknisi baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas psikometri penilaian tes tertulis (Bidang 12).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kualitas pelaksanaan Bab 17A. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Memberikan izin kerja authorized employee hanya karena peserta sudah lulus ujian tertulis di atas kertas.</p>
  </details>
  <details>
  <summary><h3>D. Membangun Budaya Kerja Tanpa Jalan Pintas (Anti-Bypass)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D pada membangun budaya kerja tanpa jalan pintas (anti-bypass) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendorong pekerja melaporkan pengaman rusak atau akses sulit tanpa rasa takut disalahkan.</p>
  <h4>Poin bahasan</h4><p>Pemintasan pengaman hampir selalu berakar dari konflik antara target kecepatan produksi dan kenyamanan akses fisik mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Saluran pelaporan terbuka: setiap pekerja berhak menghentikan mesin (stop-work authority) saat menemukan guard hilang, interlock rusak, atau prosedur LOTO tidak memungkinkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindak lanjuti laporan pengaman rusak secara cepat (SLA jelas) agar pekerja percaya bahwa melapor menghasilkan perbaikan nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah pintu interlock sering macet dan laporan operator diabaikan selama dua bulan, risiko pintu tersebut diganjal meningkat drastis. Latihan: usulkan dua langkah manajemen untuk menurunkan godaan memintas pengaman di lini sibuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas survei iklim organisasi secara psikologis mendalam.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan pencegahan manipulasi desain pada Bab 5D. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1910.212).</p>
  <h4>Kesalahan umum</h4><p>Memberikan bonus kecepatan produksi tanpa diimbangi pengawasan integritas pengaman mesin.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi Visual di Area Mesin (Rambu dan Panduan Singkat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E pada komunikasi visual di area mesin (rambu dan panduan singkat) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan informasi keselamatan mesin yang ringkas, jelas, dan mudah terbaca di dekat titik kerja.</p>
  <h4>Poin bahasan</h4><p>Rambu visual utama meliputi kewajiban memakai pelindung mata/telinga, bahaya terjepit/terbelit, lokasi E-Stop, titik LOTO bernomor, serta instruksi pelepasan macet aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Rambu Langkah 3 ISO 12100 harus memakai simbol baku, kontras tinggi, dan Bahasa Indonesia yang mudah dipahami semua pekerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan kartu panduan LOTO ringkas bergambar di sisi pintu panel agar mudah dirujuk ulang saat servis berlangsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Piktogram bahaya titik jepit yang pudar oleh cipratan oli kehilangan fungsinya; bersihkan atau ganti berkala dalam jadwal inspeksi bulanan. Latihan: evaluasi keterbacaan 3 rambu keselamatan pada satu mesin produksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pembuatan label transportasi logistik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek informasi penggunaan dari Bab 1B dan Bab 8E. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Menempel terlalu banyak paragraf kecil penuh teks yang tidak pernah dibaca operator di dekat mesin bising.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Komisioning, Uji Terima, dan Serah Terima Mesin Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan verifikasi keselamatan mesin baru atau hasil modifikasi sebelum resmi diserahkan ke tim produksi melalui daftar periksa FAT, SAT, dan validasi LOTO.</p>
  <details>
  <summary><h3>A. Verifikasi Pra-Pengiriman (FAT) di Lokasi Pembuat Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A pada verifikasi pra-pengiriman (fat) di lokasi pembuat mesin dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap kekurangan pengaman fisik dan interlock sejak mesin masih berada di bengkel pabrikan.</p>
  <h4>Poin bahasan</h4><p>FAT (Factory Acceptance Test) jauh lebih murah untuk memperbaiki posisi pagar, bukaan celah, atau kategori henti dibanding membongkar ulang setelah mesin tertanam di lantai pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus FAT keselamatan: kesesuaian daftar gambar pengaman, kekuatan pengikat fixed guard, pengujian setiap pintu interlock dan E-Stop, serta kelengkapan manual berbahasa Indonesia/Inggris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak pengiriman sementara (conditional hold) bila ditemukan celah pengaman menuju titik operasi atau interlock belum berfungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukur ulang jarak aman tirai cahaya saat FAT memastikan bingkai rangka sensor tidak perlu dipotong ulang di pabrik pembeli. Latihan: susun 4 butir pemeriksaan wajib keselamatan mesin saat menghadiri FAT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji performa kapasitas produksi/kecepatan output.</p>
  <h4>Keterkaitan</h4><p>Menggunakan spesifikasi SRS dari Bab 9D sebagai tolok ukur verifikasi. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan FAT hanya untuk mengecek output benda jadi tanpa menguji satu pun tombol E-Stop atau interlock.</p>
  </details>
  <details>
  <summary><h3>B. Uji Terima di Lokasi (SAT) Setelah Pemasangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B pada uji terima di lokasi (sat) setelah pemasangan dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi pengaman mesin dalam kondisi operasi nyata setelah disambungkan ke listrik, udara, dan lini sebelah.</p>
  <h4>Poin bahasan</h4><p>SAT (Site Acceptance Test) memeriksa penjangkaran mesin (anchoring OSHA 1910.212(b)), pemasangan pagar perimeter sekitar titik sambung konveyor, serta pengukuran waktu henti (t₂) aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi ulang jarak aman ISO 13855:2024 memakai hasil pengukuran t₂ di lokasi sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji seluruh kondisi kegagalan ringan: buka setiap pintu saat siklus jalan, tekan tiap E-Stop dan pull-cord, serta pastikan reset tidak menghidupkan mesin dari dalam sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah mesin dihubungkan ke konveyor masuk buatan lokal, celah titik jepit baru sering muncul dan wajib segera ditutup sebelum serah terima. Latihan: buat checklist SAT 5 butir khusus pengaman fisik dan LOTO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kesesuaian instalasi listrik gedung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan bahasan antarmuka mesin Bab 8A dan waktu henti Bab 6E. Sumber: OSHA (1910.212); ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan produksi penuh setelah pemasangan tanpa pernah menguji fungsi rem dan waktu henti aktual.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Lapangan Prosedur LOTO Mesin Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C pada validasi lapangan prosedur loto mesin baru dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji langsung apakah lembar prosedur LOTO mesin baru mudah dijalankan dan seluruh titik isolasi benar-benar bisa digembok.</p>
  <h4>Poin bahasan</h4><p>Setiap sakelar pemutus listrik, katup pneumatik, dan katup hidrolik harus dites secara fisik dengan memasang gembok dan adaptor standar pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu katup ternyata belum memiliki pengait gembok atau pemutus arus terletak terlalu tinggi tak terjangkau, perbaiki sebelum mesin beroperasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap titik isolasi dengan label bernomor permanen yang cocok persis dengan foto di lembar prosedur LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Melakukan simulasi pemutusan dan uji tekan START membuktikan tidak ada sumber daya silang tak tercatat (hidden cross-feed) dari panel tetangga. Latihan: tulis 3 hal yang wajib dicek saat memvalidasi titik isolasi LOTO pada mesin baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan riksa uji legal oleh pengawas/PJK3 sesuai Permenaker 38/2016.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar dokumentasi Bab 11D sebelum serah terima produksi. Sumber: OSHA (1989); Kemnaker RI (2016).</p>
  <h4>Kesalahan umum</h4><p>Menulis prosedur LOTO mesin baru hanya dari meja kantor tanpa pernah mencobanya langsung di panel mesin.</p>
  </details>
  <details>
  <summary><h3>D. Riksa Uji K3 Pesawat Tenaga dan Produksi di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D pada riksa uji k3 pesawat tenaga dan produksi di indonesia dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keterkaitan pengujian internal pabrik dengan kewajiban riksa uji regulasi nasional.</p>
  <h4>Poin bahasan</h4><p>Di Indonesia, pengoperasian Pesawat Tenaga dan Produksi mengikuti Permenaker Nomor 38 Tahun 2016 (mencakup pemeriksaan awal sebelum digunakan dan pemeriksaan berkala).</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan dokumentasi meliputi gambar rencana/konstruksi, spesifikasi teknis, hasil uji tidak merusak/uji fungsi bila relevan, serta lisensi operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koordinasikan jadwal riksa uji dengan ahli K3 atau instansi berwenang sebelum tanggal peluncuran lini produksi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyimpan rapi hasil SAT, daftar periksa pengaman, dan dokumen LOTO memperlancar proses riksa uji kepatuhan Permenaker 38/2016. Latihan: sebutkan perbedaan antara inspeksi mingguan internal dan riksa uji awal regulasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya retribusi atau proses administrasi perizinan daerah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D dengan kepatuhan penutup Bab 19A. Sumber: Kemnaker RI (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan mesin produksi baru secara komersial sebelum pemeriksaan kelayakan pengaman awal tuntas.</p>
  </details>
  <details>
  <summary><h3>E. Berita Acara Serah Terima dan Pembekalan Awal Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E pada berita acara serah terima dan pembekalan awal operator dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup fase instalasi secara tertib dengan memastikan operator dan teknisi terlatih sebelum mengambil alih mesin.</p>
  <h4>Poin bahasan</h4><p>Dokumen serah terima mencatat: daftar temuan minor tersisa beserta tenggatnya, kelengkapan buku panduan, penugasan operator berlisensi, serta konfirmasi pelatihan LOTO.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip penahanan (no-go): tidak ada operasi produksi komersial bila terdapat cacat pengaman kategori kritis terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Adakan orientasi singkat bersama perwakilan produksi, perawatan, dan K3 di depan mesin untuk menyepakati lokasi E-Stop, titik LOTO, dan batas zona aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Serah terima formal mencegah saling lempar tanggung jawab ketika ditemukan pengaman yang belum lengkap dua minggu setelah lini berjalan. Latihan: sebutkan 3 syarat kritis yang wajib &#x27;lulus&#x27; sebelum berita acara serah terima ditandatangani.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas garansi komersial pembelian mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan berlanjut ke audit serta perbaikan berkelanjutan Bab 19. Sumber: ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; OSHA (1989); Kemnaker RI (2016).</p>
  <h4>Kesalahan umum</h4><p>Menandatangani berita acara serah terima meski masih ada sakelar interlock yang belum terhubung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit Kepatuhan, Inspeksi Berkala, dan Perbaikan Berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum penyelarasan regulasi Indonesia dan internasional, kewajiban inspeksi periodik tahunan LOTO, daftar periksa audit lantai pabrik, penanganan temuan, serta studi sintesis buku.</p>
  <details>
  <summary><h3>A. Sintesis Kepatuhan: Permenaker 38/2016, OSHA, dan Seri ISO</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19A pada sintesis kepatuhan: permenaker 38/2016, osha, dan seri iso dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana standar nasional dan rujukan internasional saling melengkapi dalam satu sistem manajemen keselamatan mesin.</p>
  <h4>Poin bahasan</h4><p>Permenaker RI No. 38/2016 memberikan kewajiban hukum lokal PTP di Indonesia; OSHA 29 CFR 1910.212 &amp; 1910.147 memberi rincian praktik pengamanan mesin dan LOTO; seri ISO (12100, 13849-1:2023, 13855:2024, 14120) menyediakan metode rekayasa penilaian risiko dan jarak aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhatikan pembaruan regulasi: Permenaker 38/2016 mencabut PER.04/MEN/1985 dan telah dicabut sebagian oleh Permenaker No. 11 Tahun 2026 (Pasal 1 angka 2, 137, 138, dan 143).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun satu daftar periksa gabungan tingkat pabrik agar tim K3 dan perawatan tidak bekerja memakai tiga dokumen terpisah yang saling bertabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat standar internal fasilitas melebihi syarat minimum hukum (misal mewajibkan gembok lockout untuk mesin baru sekaligus mengukur t₂ tahunan), standar yang lebih ketat yang dipakai. Latihan: pasangkan setiap masalah lapangan (pengaman titik operasi, LOTO, jarak light curtain, legalitas PTP) ke standar acuan utamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konsultasi hukum litigasi atau audit sistem manajemen ISO 45001 penuh.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan kerangka regulasi dari Bab 1, Bab 9, dan Bab 11. Sumber: Kemnaker RI (2016); OSHA (1989); OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memenuhi satu sertifikasi ISO saja otomatis menggugurkan kewajiban riksa uji Permenaker 38/2016 di Indonesia.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi Periodik Tahunan Program LOTO (OSHA 1910.147(c)(6))</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19B pada inspeksi periodik tahunan program loto (osha 1910.147(c)(6)) dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit tahunan resmi prosedur kendali energi beserta wawancara kompetensi authorized employee.</p>
  <h4>Poin bahasan</h4><p>OSHA 1910.147(c)(6) mewajibkan inspeksi periodik minimal setahun sekali oleh authorized employee selain orang yang sedang menjalankan prosedur yang diamati.</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan ganda: memastikan prosedur tertulis masih akurat terhadap kondisi mesin aktual sekaligus memastikan pekerja mematuhi setiap langkah tanpa jalan pintas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan tanggal inspeksi, nama mesin/prosedur, nama pekerja yang diamati, serta nama inspektur beserta daftar koreksi bila ada deviasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengawas yang jarang memeriksa lapangan sering terkejut saat mengetahui sebuah mesin telah dimodifikasi dengan katup udara baru yang belum masuk lembar LOTO tahun lalu. Latihan: sebutkan 3 unsur yang wajib tercantum dalam catatan inspeksi periodik LOTO tahunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keuangan atau akuntansi aset.</p>
  <h4>Keterkaitan</h4><p>Menjadi mekanisme pengendali utama agar seluruh program Bab 11–16 tetap hidup. Sumber: OSHA (1989).</p>
  <h4>Kesalahan umum</h4><p>Menunjuk pekerja memeriksa prosedurnya sendiri di atas meja tanpa pengamatan langsung di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Inspeksi Rutin Pengaman Mesin di Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19C pada daftar periksa inspeksi rutin pengaman mesin di lantai pabrik dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rutinitas inspeksi singkat harian/mingguan dan inspeksi mendalam triwulanan/tahunan.</p>
  <h4>Poin bahasan</h4><p>Item wajib harian/mingguan: keutuhan pengaman tetap dan bautnya, tidak ada tanda bypass interlock, fungsi E-Stop/pull-cord, visibilitas jendela polikarbonat, dan kerapian garis lantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Item wajib tahunan: pengukuran ulang waktu henti t₂ (ISO 13855:2024), pengujian jarak bukaan celah, serta verifikasi kekokohan penjangkaran mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kode status warna sederhana (Hijau = aman beroperasi, Kuning = butuh perbaikan terjadwal non-kritis, Merah = hentikan mesin/pasang label bahaya).</p>
  <h4>Contoh &amp; latihan</h4><p>Menemukan sekrup hilang pada penutup sabuk atau magnet lepas dekat pintu interlock harus langsung memicu perbaikan pada hari yang sama. Latihan: susun 6 butir checklist inspeksi mingguan untuk lini mesin bubut dan gerinda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan inspeksi keandalan getaran atau pelumasan prediktif (Manajemen Aset).</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan temuan dari Bab 3–7 dan Bab 10. Sumber: OSHA (1910.212); ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan inspeksi hanya rutinitas centang kotak hijau (tick-box exercise) tanpa benar-benar membuka dan menguji fungsi pengaman.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan Temuan, Indikator Kinerja, dan Eskalasi Risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19D pada penanganan temuan, indikator kinerja, dan eskalasi risiko dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hasil audit menjadi tindakan perbaikan nyata dengan ukuran kinerja proaktif (leading indicators).</p>
  <h4>Poin bahasan</h4><p>Leading indicators keselamatan mesin: % pengaman terverifikasi utuh tepat waktu, % kepatuhan inspeksi tahunan LOTO, jumlah near miss kontak mesin yang ditindaklanjuti, dan waktu tutup perbaikan pengaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas perbaikan mengikuti keparahan risiko: temuan titik operasi terbuka atau bypass interlock diberi prioritas tinggi dengan kontrol sementara hingga modifikasi permanen selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Adakan rapat tinjauan bulanan antara K3, perawatan, dan kepala produksi untuk memantau daftar temuan pengaman terbuka yang melewati tenggat.</p>
  <h4>Contoh &amp; latihan</h4><p>Melacak persentase perbaikan interlock yang selesai tepat waktu jauh lebih bermakna untuk mencegah cedera daripada sekadar merayakan nol kecelakaan di tahun lalu. Latihan: rancang 2 leading indicator dan 1 target terukur untuk program pengaman mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indikator bisnis keuangan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil inspeksi Bab 19B–19C ke siklus perbaikan berkelanjutan. Sumber: OSHA (1989); OSHA (1910.212); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan angka kecelakaan masa lalu (lagging indicator) sebagai bukti bahwa semua mesin sudah aman.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Sintesis: Audit Menyeluruh Satu Sel Mesin Produksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19E pada studi kasus sintesis: audit menyeluruh satu sel mesin produksi dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan seluruh prinsip dari Bab 1 hingga Bab 19 dalam satu contoh evaluasi sel mesin.</p>
  <h4>Poin bahasan</h4><p>Skenario sel: 1 mesin press hidrolik ber-light curtain (d = 25 mm, t₁ = 0,012 s, t₂ = 0,120 s → S = 352 mm), 1 konveyor keluar berpagar tetap, dan 1 pintu akses perawatan belakang ber-interlock.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi menyeluruh memeriksa: jarak aman tirai cahaya, pengikat captive pagar tetap, verifikasi reset manual pintu belakang, penjangkaran mesin, label titik LOTO listrik+hidrolik+gravitasi, serta uji kompetensi operator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temuan simulasi: (a) t₂ naik menjadi 0,250 s sehingga S wajib diperbesar ke 507 mm (rekalkulasi K = 1.600 mm/s); (b) belum ada safety block ram; (c) baut pagar belakang tinggal 2 dari 4. Susun rencana penutupan 30 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ini membuktikan keterkaitan antara rumus ISO 13855:2024, integritas fisik OSHA 1910.212, dan kendali energi OSHA 1910.147 di satu mesin nyata. Latihan: tentukan tindakan perbaikan segera mana yang harus selesai sebelum mesin diizinkan jalan besok pagi.</p>
  <h4>Batas Cakupan</h4><p>Bukan contoh desain ulang rangka struktur atau perhitungan PLr elektronik.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan seluruh isi buku sebelum rujukan pustaka di Bab 19F. Sumber: OSHA (1989); OSHA (1910.212); Kemnaker RI (2016); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui operasi kembali sebelum jarak aman tirai cahaya disesuaikan atau safety block disediakan.</p>
  </details>
  <details>
  <summary><h3>F. Peta Rujukan Utama dan Transisi ke Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 19F pada peta rujukan utama dan transisi ke buku tetangga dalam praktik keselamatan mesin industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup buku dengan daftar singkat sumber primer terverifikasi dan batas serah terima topik ke buku lain dalam seri K3 dan Ergonomi Industri.</p>
  <h4>Poin bahasan</h4><p>Rujukan primer buku: OSHA 29 CFR 1910.147 (LOTO), OSHA 29 CFR 1910.212 (machine guarding), Permenaker RI No. 38 Tahun 2016 (K3 PTP), ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120, dan ISO 13855:2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta estafet seri: pengendalian bahan kimia/SDS berada pada Buku 65; antropometri dan tata letak kerja pada Buku 66; angkat-angkut manual (MMH/NIOSH) pada Buku 67; ergonomi kognitif pada Buku 68; serta perhitungan rinci PL/SIL dan safety PLC pada rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tautan sumber primer pada bagian Rujukan Utama Terverifikasi untuk memeriksa pembaruan regulasi terbaru sebelum menyusun SOP pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa secara berkala status pencabutan sebagian Permenaker 38/2016 oleh regulasi ketenagakerjaan mutakhir agar dokumen kepatuhan tidak kedaluwarsa. Latihan: tentukan buku mana dalam seri yang tepat dirujuk untuk tiga kasus berikut: kebocoran toluena, desain tinggi meja perakitan, dan risiko nyeri punggung angkat beban.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas pembahasan ke disiplin pengolahan limbah B3 (Bidang 09) atau rehabilitasi medis cedera.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab dan 100 subbab Buku 69. Sumber: OSHA (1989); OSHA (1910.212); Kemnaker RI (2016); ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120; ISO 13855:2024.</p>
  <h4>Kesalahan umum</h4><p>Mengutip regulasi lama atau mengaburkan batas antara LOTO mekanis dan perhitungan keamanan perangkat lunak PLC.</p>
  </details>
</details>

<h2>Rujukan Utama Terverifikasi</h2>
<ul>
  <li><strong>OSHA (1989).</strong> 29 CFR 1910.147 — The Control of Hazardous Energy (Lockout/Tagout), 54 FR 36644–36696 (berlaku 2 Januari 1990). https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147</li>
  <li><strong>OSHA (1910.212).</strong> 29 CFR 1910.212 — General Requirements for All Machines (Subpart O: Machinery and Machine Guarding). https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.212</li>
  <li><strong>Kemnaker RI (2016).</strong> Peraturan Menteri Ketenagakerjaan RI Nomor 38 Tahun 2016 tentang Keselamatan dan Kesehatan Kerja Pesawat Tenaga dan Produksi (BN.2016/No.1989, berlaku 27 Desember 2016; mencabut PER.04/MEN/1985; dicabut sebagian oleh Permenaker No. 11 Tahun 2026 pada Pasal 1 angka 2, 137, 138, dan 143). https://peraturan.bpk.go.id/Details/146207/permenaker-no-38-tahun-2016</li>
  <li><strong>ISO 12100:2010 / ISO 13849-1:2023 / ISO 14120.</strong> Pedoman penilaian risiko tiga langkah (inherently safe design, safeguarding, information for use) serta prinsip konstruksi pengaman mesin dan SRP/CS (rujukan sekunder teknis: Fabrico, 2026; Mask Controls, 2026). https://www.fabrico.io/blog/machinery-risk-assessment-iso-12100/</li>
  <li><strong>ISO 13855:2024.</strong> Safety of Machinery — Positioning of Safeguards with Respect to the Approach Speeds of Parts of the Human Body, edisi ke-3 (berlaku November 2024), rumus jarak aman S = (K × T) + C (rujukan teknis: Industrial Safety Sensor, 2026; Keyence Safety Knowledge). https://industrialsafetysensor.com/blog/safety-light-curtain-distance-calculation/</li>
</ul>
