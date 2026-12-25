<h1>Analisis Kegagalan: Metode Sistematis dari Lapangan ke Laboratorium</h1>

<h2>Daftar Bab Buku 56</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 — Teknik Mesin | Cabang: Material dan Metalurgi | Rumpun: Pengujian Material dan Analisis Kegagalan | Kode Berkas: <code>Blueprint Buku 56.md</code> (No. 299)</p>

<p><strong>Batas Cakupan:</strong> Alur investigasi delapan tahap: dokumentasi → bukti → pengujian → hipotesis → verifikasi → kesimpulan → rekomendasi → pelaporan; peran FMEA sebagai acuan awal (FMEA dan FMECA mendalam ada di Buku 14 pada cabang Material dan Metalurgi / Rekayasa Terapan dan Keandalan); pengantar pohon kegagalan (<em>Fault Tree Analysis</em> / FTA berdasarkan IEC 61025:2006 dan NUREG-0492); serta metode analisis laboratorium dalam investigasi (urutan uji tak merusak sebelum uji merusak, fraktografi makro/mikro SEM-EDS, analisis kimia, metalografi, uji mekanik, ketangguhan patah/lelah/mulur, dan analisis korosi/deposit). Pengamanan bukti, <em>chain of custody</em>, wawancara, <em>sequence of events</em>, dan format laporan investigasi dasar dirujuk ke Buku 13 — <em>Jejak di Tempat Kejadian: Investigasi Kegagalan Terstruktur</em> (Rekayasa Terapan dan Keandalan). Pembagian peran: buku ini merupakan pemerinci teknis yang menyempit dengan acuan utama Buku 13. Buku ini TIDAK membahas FMEA/FMECA mendalam (milik Buku 14) serta TIDAK membahas litigasi maupun aspek hukum.</p>

<p><strong>Ringkasan Struktur:</strong> 19 bab, 102 subbab (variasi 5–6 subbab per bab). Seluruh subbab mengikuti hierarki toggle HTML terlipat dengan 8 label Brief berurutan (7 wajib + 1 opsional <em>Kesalahan umum</em>) dan sitasi sumber primer yang dapat ditelusuri.</p>

<details>
<summary><h2>Bab 1: Ruang Lingkup dan Alur Delapan Tahap Investigasi Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan definisi kegagalan komponen mekanik, posisi Buku 56 terhadap Buku 13 dan Buku 14, serta kerangka alur investigasi delapan tahap dari lapangan ke laboratorium.</p>

  <details>
  <summary><h3>A. Definisi Kegagalan Komponen dan Klasifikasi Layanan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan fungsional penuh, degradasi kinerja, dan ketidakpatuhan spesifikasi manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kriteria teknis apakah sebuah komponen benar-benar gagal berdasarkan standar evaluasi komponen fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga definisi operasional kegagalan menurut Wulpi & Miller: (1) komponen tidak dapat beroperasi sama sekali; (2) tetap beroperasi tetapi tidak memenuhi fungsi desain; (3) mengalami deteriorasi berat sehingga tidak andal atau tidak aman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori modus kegagalan: distorsi plastis, patah ulet, patah getas, patah lelah, korosi, keausan, dan mulur. Notasi indeks kondisi layanan: beban aktual F_akt dibanding kapasitas desain F_des.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi empat langkah: (1) catat fungsi yang hilang terhadap spesifikasi gambar; (2) verifikasi rasio beban F_akt/F_des; (3) identifikasi apakah kerusakan terjadi pada fase desain, manufaktur, atau operasi; (4) pisahkan akibat sekunder dari kerusakan pemicu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros pompa sentrifugal bekerja pada beban aktual F_akt = 12 kN terhadap kapasitas desain F_des = 15 kN (rasio F_akt/F_des = 0,80), namun tetap mengalami defleksi permanen 1,8 mm melampaui batas toleransi segel mekanik sehingga bocor meskipun tidak patah; ini termasuk kegagalan fungsi tipe (2). Latihan: klasifikasikan tiga kasus (baut kepala terpotong, roda gigi pitting berat, katup macet akibat kerak) ke dalam definisi tipe (1)–(3) beserta kategori modus awalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas klasifikasi teknis kegagalan fisik komponen mekanik; aspek klaim garansi, litigasi produk, dan tanggung jawab hukum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum menyusun alur investigasi pada subbab 1B dan pengumpulan data lapangan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kegagalan semata-mata dengan komponen yang patah dua, padahal degradasi keausan atau korosi juga menghentikan fungsi sistem.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>B. Peta Delapan Tahap Investigasi dari Lapangan ke Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan urutan baku dokumentasi, bukti, pengujian, hipotesis, verifikasi, kesimpulan, rekomendasi, dan pelaporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bagan kerja delapan tahap yang dapat ditelusuri sehingga tidak ada bukti destruktif yang hilang sebelum waktunya.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 dokumentasi; Tahap 2 pengumpulan & pengamanan bukti; Tahap 3 pengujian berurutan; Tahap 4 perumusan hipotesis; Tahap 5 verifikasi; Tahap 6 kesimpulan; Tahap 7 rekomendasi; Tahap 8 pelaporan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi gerbang tahap: G_k (k = 1..8) menandai keluaran wajib sebelum lanjut ke tahap k+1; prinsip satu arah untuk uji merusak (destruktif selalu setelah uji tak merusak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja berurutan: G_1 (foto & riwayat operasi) → G_2 (seleksi sampel gagal & pembanding) → G_3 (NDT → makro → mikro → kimia → mekanik) → G_4 (hipotesis alternatif) → G_5 (uji konfirmasi) → G_6 (akar masalah) → G_7 (tindakan korektif) → G_8 (laporan teknis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus patahnya batang penghubung kompresor, teknisi menahan pemotongan metalografi (Tahap 3 akhir) sampai foto makro permukaan patah dan pemeriksaan partikel magnetik selesai. Latihan: urutkan delapan aktivitas acak investigasi pipa retak ke dalam matriks G_1–G_8 dan tentukan gerbang penahan jika data operasi belum tersedia.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci teknik wawancara saksi atau chain of custody forensik secara mendalam karena keduanya dirujuk ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta induk bagi seluruh struktur Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung dari foto ponsel ke uji tarik tanpa merencanakan matriks pengujian sehingga bukti permukaan patah rusak permanen.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

  <details>
  <summary><h3>C. Pembagian Peran: Buku 56 vs. Buku 13 dan Buku 14</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas disiplin agar tidak terjadi tumpang tindih dengan seri Rekayasa Terapan dan Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan analis wajib merujuk Buku 13 (investigasi lapangan & forensik dasar) dan Buku 14 (FMEA/FMECA mendalam).</p>
  <h4>Poin bahasan</h4>
  <p>Buku 13 menangani pengamanan TKP, chain of custody, wawancara, sequence of events, dan format laporan investigasi dasar. Buku 14 menangani FMEA/FMECA sistematis. Buku 56 memperinci transisi teknis dari lapangan ke laboratorium dan interpretasi bukti material.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks batas rujukan: R_13 (dokumen lapangan/bukti awal), R_14 (indeks risiko RPN/AP dari FMEA), R_56 (protokol uji laboratorium, fraktografi, metalografi, dan verifikasi mekanisme).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan routing investigasi: bila pertanyaan menyangkut siapa dan kapan prosedur operasi berubah, rujuk R_13; bila menyangkut pemeringkatan risiko kegagalan desain lintas sistem, rujuk R_14; bila menyangkut mekanisme patah dan validasi sifat material, kerjakan melalui R_56.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menganalisis patah lelah poros turbin, kronologi getaran dicatat sebagai input dari protokol Buku 13, sedangkan evaluasi striasi SEM, ukuran butir ASTM E112, dan kekerasan HV dilaksanakan dalam lingkup Buku 56. Latihan: pisahkan enam kebutuhan investigasi kegagalan boiler ke kolom R_13, R_14, atau R_56.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini tidak mengulang prosedur penyusunan formulir chain of custody lengkap maupun perhitungan FMECA multi-subsistem.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pendahuluan Bab 1 dengan peran FMEA sebagai acuan awal pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konteks rujukan lintas buku sehingga laporan laboratorium berdiri sendiri tanpa korelasi riwayat layanan.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Empat Pertanyaan Kunci Investigasi Akar Masalah Teknis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kerangka pertanyaan evaluasi ASM Handbook Vol. 11 untuk mencegah bias konfirmasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan pertanyaan uji terhadap desain, manufaktur, perawatan/inspeksi, dan kondisi pemakaian aktual.</p>
  <h4>Poin bahasan</h4>
  <p>Empat dimensi akar masalah: (1) lingkungan operasi vs. asumsi desain; (2) kesesuaian proses manufaktur terhadap spesifikasi; (3) kecukupan inspeksi & perawatan; (4) kesesuaian pengoperasian dan pelatihan operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelengkapan bukti D_i ∈ {0, 1, 2} untuk tiap dimensi i = 1..4 (0 = tanpa data, 1 = indikasi parsial, 2 = terkonfirmasi dokumen/uji).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit bias: sebelum menetapkan akar masalah tunggal, analis wajib menjawab keempat pertanyaan ASM dengan bukti faktual dan mencatat sekurang-kurangnya dua penjelasan alternatif untuk diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah pegas katup patah setelah 4.200 jam; alih-alih langsung menyalahkan kualitas baja, analis memeriksa apakah frekuensi resonansi aktual melampaui batas desain (dimensi 1) dan apakah ada cacat gores permukaan dari perakitan (dimensi 2). Latihan: buat matriks empat pertanyaan lengkap dengan data lab yang dibutuhkan untuk kasus retak las pipa uap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evaluasi budaya organisasi atau faktor psikologi manusia secara mendalam; fokus pada bukti rekayasa dan material.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan logika menuju Bab 9 (pembentukan dan pemeringkatan hipotesis).</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru menerima hipotesis pertama yang tampak jelas (premature closure) sebelum keempat dimensi diperiksa.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Prinsip Pengawetan Bukti Kritis dan Keselamatan Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menekankan perlindungan permukaan patah dan kontrol bahaya sebelum benda uji memasuki laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aturan perlindungan permukaan fraktur dan mitigasi bahaya sisa bahan kimia, tekanan, atau serpihan tajam.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga prinsip Wulpi: (1) lacak asal retak tanpa merusak permukaan; (2) jangan menyatukan kembali dua belah permukaan patah tanpa pelindung; (3) cegah korosi pasca-kegagalan dan kontaminasi jari. Aspek K3: residu media korosif, pelarut etsa, debu logam halus, dan tegangan sisa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kategori perlindungan P_1 (bungkus kering + desikan), P_2 (kertas bebas asam/pelindung tepi tanpa minyak aditif yang mengganggu EDS), P_3 (wadah kaku anti-benturan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur terima sampel aman: (1) periksa SDS residu proses; (2) dekontaminasi luar hanya setelah sampel deposit diambil; (3) keringkan dengan udara kering hangat bila basah; (4) simpan di desikator atau kantong tertutup berdesikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyatukan kembali kedua belahan patah poros baja karbon akan menggesek puncak striasi mikro sehingga pengukuran jarak striasi pada SEM tidak lagi akurat. Latihan: susun daftar periksa kemasan aman untuk dua belahan impeler pompa yang terpapar air laut dan minyak pelumas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan standar K3 pabrik atau prosedur tanggap darurat kimia lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung tahapan penanganan fisik sampel di laboratorium pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoleskan minyak anti-karat biasa langsung ke permukaan patah yang akan dianalisis komposisi depositnya melalui EDS.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>F. Indikator Kualitas Investigasi dan Batas Bukti</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria kecukupan bukti agar kesimpulan laboratorium dapat dipertanggungjawabkan secara teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan temuan terkonfirmasi, indikasi kuat, dan hipotesis belum terjawab ketika bukti fisik tidak lengkap.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki bukti: bukti langsung (pengamatan fraktografi/uji terstandar pada komponen gagal), bukti pembanding (komponen serupa yang masih baik atau spesifikasi), dan bukti operasional (log suhu, tekanan, beban).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keyakinan teknis dibedakan dalam tiga tingkat kualitatif: Terkonfirmasi (bukti langsung + uji verifikasi konsisten), Mungkin/Indikatif (bukti parsial tanpa kontradiksi), dan Tidak Dapat Ditentukan (bukti rusak/hilang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kalibrasi kesimpulan: setiap klaim kausal pada draf laporan dipasangkan dengan ID bukti fisik/data; bila ada celah data (misalnya tidak ada log tekanan saat insiden), nyatakan batas kesimpulan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila permukaan patah telah teroksidasi berat akibat terendam dua minggu pasca-kejadian, mekanisme inisiasi awal mungkin tidak dapat dipastikan dari SEM dan harus dilaporkan sebagai "tidak dapat ditentukan secara konklusif". Latihan: nilai tingkat keyakinan teknis tiga pernyataan kausal pada kasus bocornya tabung penukar panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan skala probabilitas hukum atau istilah pembuktian pengadilan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar mutu lintas bab hingga penyusunan kesimpulan Bab 17 dan pelaporan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan kesimpulan tunggal yang pasti meskipun sampel pembanding atau permukaan asal retak sudah hilang.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Tahap Dokumentasi Lapangan dan Akuisisi Data Layanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperinci informasi teknis, spesifikasi desain, dan kondisi operasi yang wajib diperoleh dari lapangan sebelum pengujian laboratorium dirancang.</p>

  <details>
  <summary><h3>A. Pengumpulan Gambar Teknik, Spesifikasi Material, dan Sertifikat Mill</h3></summary>
  <p><strong>Catatan:</strong> Memastikan garis dasar (baseline) desain dan material tersedia untuk pembandingan hasil uji laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginventarisasi dokumen desain dan sertifikat material yang menentukan batas keberterimaan komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Dokumen dasar: gambar kerja lengkap dengan toleransi dan fillet, nomor standar material (ASTM/AISI/JIS/EN), sertifikat uji pabrik (Mill Test Certificate/MTC), spesifikasi perlakuan panas, serta catatan pelapisan permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter baseline: kekuatan luluh minimum S_y,min, kekuatan tarik S_u,min, kekerasan target HRC/HBW, dan kekasaran permukaan R_a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit dokumen awal: (1) bandingkan kode material di gambar dengan kode pada MTC; (2) catat revisi gambar yang berlaku saat komponen diproduksi; (3) identifikasi area konsentrasi tegangan desain (lubang oli, alur pasak, ulir, radius fillet).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros penggerak tergambar menggunakan AISI 4140 dengan kekerasan 28–32 HRC dan radius fillet minimum 2,5 mm; data ini menjadi ambang pembanding uji kimia dan profil kekerasan Bab 12–13. Latihan: buat daftar 8 atribut wajib pada lembar baseline untuk bejana tekan berbahan SA-516 Gr. 70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamanan keaslian dokumen dan wawancara personel mengacu ke protokol Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi masukan dokumen untuk pemeriksaan visual awal di Bab 4 dan uji pembanding Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sampel tanpa memperoleh spesifikasi revisi gambar terbaru sehingga hasil kekerasan salah dinilai sebagai penyimpangan.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

  <details>
  <summary><h3>B. Rekonstruksi Riwayat Operasi, Siklus Beban, dan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerusakan fisik dengan histori termal, mekanik, dan kimia selama masa layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak parameter beban puncak, jumlah siklus, suhu kerja, dan media proses dari log pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter layanan kritis: total jam operasi, jumlah siklus start-stop, riwayat beban kejut/overtorque, rentang suhu operasi, pH dan kandungan klorida/sulfida fluida, serta getaran terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi siklus lelah kasar: N_layanan = f · t_op (dengan f frekuensi putaran/siklus dalam Hz dan t_op total durasi kerja dalam detik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah akuisisi: (1) unduh tren log SCADA/PLC 30 hari sebelum kejadian; (2) bandingkan beban rata-rata dan puncak terhadap batas rating desain; (3) catat peristiwa anomali seperti trip, lonjakan tekanan, atau pemadaman darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pompa yang berputar pada 1.480 rpm (24,67 Hz) selama 1.200 jam (4,32 × 10^6 s) telah mengalami sekitar 1,07 × 10^8 siklus tegangan; angka ini mengarahkan fokus ke rezim lelah siklus tinggi (HCF). Latihan: hitung perkiraan siklus beban kipas 960 rpm yang beroperasi 18 bulan dengan faktor kerja 80%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sinyal getaran FFT lanjutan atau pemodelan dinamika fluida komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama penentuan rezim uji mekanik (Bab 13–14) dan analisis korosi (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat tanggal pemasangan tanpa menghitung jumlah siklus start-stop atau fluktuasi suhu.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Catatan Manufaktur, Perawatan, dan Perubahan Tanpa Dokumentasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi modifikasi lapangan, las perbaikan, atau substitusi komponen yang memicu cacat tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri riwayat pengerjaan ulang, penggantian pelumas, dan perbaikan las sepanjang umur komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber variasi: prosedur pengelasan (WPS/PQR), perlakuan panas pasca-las (PWHT), perubahan merek pelumas atau inhibitor korosi, serta pemesinan ulang permukaan aus (build-up welding/grinding).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator deviasi perawatan: selisih interval perawatan aktual terhadap rekomendasi OEM Δt_pm = t_akt − t_oem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur telusur: (1) periksa log CMMS/work order 24 bulan terakhir; (2) cari tanda las perbaikan lokal, stempel identifikasi keras di zona tegangan tinggi, atau bekas gerinda yang tidak ada di gambar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila interval perawatan bantalan OEM t_oem = 3.000 jam tetapi aktual dijalankan t_akt = 4.500 jam (Δt_pm = +1.500 jam), degradasi pelumas dan las titik perbaikan darurat pada selongsong segel sering menimbulkan martensit getas lokal di HAZ yang memicu retak lelah. Latihan: identifikasi lima potensi cacat manufaktur atau perawatan yang harus ditanyakan untuk kasus retaknya rumah bantalan baja cor.</p>
  <h4>Batas Cakupan</h4>
  <p>Wawancara mendalam kepada operator dan teknisi dirujuk ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi dimensi manufaktur dan perawatan pada Bab 1D serta Bab 12 (metalografi HAZ).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbaikan darurat masa lalu karena tidak tercantum dalam gambar teknik asli.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6; ASTM G1 (rujukan silang pembersihan korosi).</em></p>
  </details>

  <details>
  <summary><h3>D. Protokol Fotografi Teknis dan Sketsa Posisi In-Situ</h3></summary>
  <p><strong>Catatan:</strong> Merekam konteks posisi komponen sebelum dibongkar agar orientasi beban dan arah retak tidak hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan rangkaian foto berkalibrasi skala dan sketsa arah orientasi dari pandangan jauh hingga makro.</p>
  <h4>Poin bahasan</h4>
  <p>Jenis foto teknis: pandangan umum (lokasi terhadap sistem), pandangan menengah (hubungan dengan komponen tetangga dan jejak benturan), dan foto jarak dekat dengan skala milimeter serta kartu identitas sampel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pencahayaan miring (oblique lighting) sudut 15°–30° terhadap bidang retak untuk menonjolkan tekstur beach marks dan garis chevron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dokumentasi foto: (1) sertakan penggaris/skala dalam bidang fokus yang sama; (2) catat arah atas/bawah, hulu/hilir, dan arah putaran dengan penanda permanen di luar zona retak; (3) ambil foto berpasangan dengan dan tanpa lampu kilat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: foto tutup flens pipa yang masih terpasang memperlihatkan bahwa baut nomor 3 dan 4 patah lebih dahulu karena tidak ada deformasi lentur searah pada baut lainnya. Latihan: rancang rencana pengambilan 10 bidikan foto berurutan untuk kasus patahnya lengan ayun konveyor.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik kamera forensik untuk pembuktian pengadilan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan referensi orientasi spasial bagi pemeriksaan makroskopis Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil foto jarak dekat tanpa skala referensi dan tanpa mencatat orientasi asal komponen di mesin.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>E. Korelasi Awal Kondisi Komponen Sekitar dan Sisa Produk</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerusakan primer penyebab kejadian dari kerusakan sekunder akibat komponen lain yang hancur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat kondisi komponen pasangan (bantalan, pasak, segel, mur) serta endapan atau serpihan yang menyertainya.</p>
  <h4>Poin bahasan</h4>
  <p>Sisa produk bernilai diagnostik: serpihan logam di saringan oli, kerak mineral di dinding pipa, residu jelaga, atau perubahan warna temper oksida pada baja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema pemetaan orientasi: tandai posisi serpihan atau endapan pada diagram sistem untuk membedakan endapan primer (lama) vs. puing sekunder.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengumpulan pendukung: (1) ambil foto dan sampel minyak/fluida dari bagian bawah wadah; (2) kumpulkan komponen pasangan yang ikut rusak namun tandai terpisah; (3) pisahkan komponen utuh yang tidak gagal sebagai calon sampel pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keberadaan bola bantalan yang berwarna biru temper (sekitar 300 °C) dan serpihan tembaga sangkar di bak oli menunjukkan kegagalan pelumasan bantalan terjadi sebelum poros patah. Latihan: susun tabel pemisahan bukti primer vs. sekunder untuk insiden pecahnya kopling gigi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kimia kuantitatif endapan dan oli dibahas khusus pada Bab 11 dan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan pengumpulan bukti sekunder ke Bab 3 (seleksi dan penerimaan laboratorium).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang baut patah, ring aus, atau filter oli karena hanya mengira komponen utama yang perlu dikirim ke lab.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pengambilan Sampel, Pemotongan Awal, dan Penanganan Bukti Fisik di Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci tata cara pemotongan tanpa merusak zona retak, seleksi sampel pembanding, pencucian hati-hati, serta administrasi teknis di laboratorium material.</p>

  <details>
  <summary><h3>A. Seleksi Sampel Gagal dan Sampel Pembanding (Reference Sample)</h3></summary>
  <p><strong>Catatan:</strong> Memilih potongan yang representatif sekaligus menyediakan tolok ukur struktur mikro dan sifat mekanik normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan lokasi pengambilan sampel dari zona gagal, zona jauh dari retak, dan komponen baru/serupa yang tidak gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga jenis spesimen: (1) spesimen kegagalan (berisi asal retak dan permukaan patah); (2) spesimen jauh dari retak pada komponen yang sama (kondisi bulk); (3) spesimen pembanding eksternal (lot berbeda atau baru).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Label unik laboratorium: kode [ID-Kasus]-[G/B/P]-[Orientasi], dengan G = gagal, B = bulk jauh retak, P = pembanding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) identifikasi area asal retak; (2) pastikan sampel B berada minimal 3–5 kali ketebalan atau diameter jauh dari zona deformasi plastis/HAZ retak; (3) dokumentasikan lokasi potong pada foto sebelum pemotongan dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pipa boiler bocor sepanjang 40 mm, ambil satu cincin berisi lubang bocor (G), satu cincin berjarak 500 mm pada sisi seberang api (B), dan satu potongan pipa cadangan spesifikasi sama (P). Latihan: rancang skema penandaan spesimen G/B/P untuk retak pada akar gigi roda gigi payung.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketentuan chain of custody administratif rinci dirujuk ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung uji pembanding metalografi (Bab 12), uji mekanik (Bab 13), dan verifikasi (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil sepotong kecil tepat di dekat retak tanpa menyisakan material bulk untuk uji tarik atau kimia.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Teknik Pemotongan Awal Tanpa Mengubah Struktur Mikro atau Fraktur</h3></summary>
  <p><strong>Catatan:</strong> Mencegah panas berlebih, getaran, dan kontaminasi selama pemisahan bagian besar menuju meja laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode pemotongan mekanik dingin dengan pendinginan cukup untuk menghindari perubahan metalurgi dan korosi baru.</p>
  <h4>Poin bahasan</h4>
  <p>Metode potong direkomendasikan: gergaji pita atau gergaji tangan berpendingin secukupnya, abrasive cut-off wheel dengan aliran pendingin kontinyu, atau wire EDM untuk geometri kompleks. Hindari pemotongan oksi-asetilen atau plasma dekat zona uji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak aman termal pemotongan panas (jika terpaksa untuk potongan sangat besar): minimal 50–100 mm dari permukaan patah atau zona yang akan diamati, dengan catatan jelas pada peta pemotongan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemotongan: (1) bungkus rapat permukaan patah dengan kain kasa kering dan selotip pelindung; (2) potong bagian jauh terlebih dahulu dengan pendingin; (3) segera keringkan potongan dengan udara kering tekan rendah dan simpan di desikator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemotongan poros AISI 4340 menggunakan gerinda potong kering memicu tempering ulang lokal dan membentuk martensit putih (white layer) setebal ratusan mikrometer yang menyesatkan interpretasi metalografi. Latihan: pilih metode pemotongan dan jarak aman untuk mengambil segmen patah dari balok baja selebar 200 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Preparasi akhir pemotongan halus untuk cetakan resin metalografi dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat keamanan bukti sebelum pemeriksaan mikroskopis Bab 10 dan metalografi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan obor potong plasma dekat asal retak demi menghemat waktu pembongkaran di lapangan.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International; ASTM E3 (preparasi spesimen metalografi).</em></p>
  </details>

  <details>
  <summary><h3>C. Pembersihan Permukaan Patah: Kapan Membersihkan dan Kapan Menahan</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kebutuhan kejernihan citra fraktografi terhadap pelestarian produk korosi dan deposit diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan urutan pembersihan bertahap dari tanpa pencucian hingga pembersihan ultrasonik selektif.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat pembersihan: T0 (tanpa pencucian, langsung amati dan ambil deposit EDS/XRD), T1 (tiupan udara kering/kuas lembut), T2 (pelarut organik ringan seperti aseton/alkohol untuk minyak), T3 (pembersihan ultrasonik dengan larutan penghilang karat terhambat/inhibited acid atau replika asetat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringatan kimia: asam penghambat (misalnya larutan berbasis HCl + hexamethylenetetramine pada kasus baja tertentu sesuai rujukan ASTM G1) wajib dipakai hati-hati agar tidak mengikis fitur striasi asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bertahap: (1) ambil foto dan analisis EDS deposit sebelum T2/T3; (2) bersihkan satu bagian uji kecil terlebih dahulu jika permukaan sangat berkarat; (3) simpan bilasan pelarut jika diduga mengandung partikel asing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: endapan kerak sulfat dan klorida pada retak korosi tegangan baja tahan karat harus difoto dan dipetakan EDS pada kondisi T0 sebelum dibersihkan untuk pengamatan bentuk retak intergranular. Latihan: tentukan urutan T0–T3 untuk permukaan patah baut yang tertutup gemuk hitam dan sedikit karat merah.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab 3C berfokus pada tata terima dan keputusan tahan-vs-bersihkan (T0–T2, pelarut organik ringan); evaluasi pencucian kimia kerak korosi keras mengacu ASTM G1 dibahas khusus pada subbab 15E.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan keakuratan fraktografi SEM-EDS di Bab 10 dan analisis deposit Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencelupkan seluruh permukaan patah ke asam pembersih kuat sebelum mengambil sampel deposit korosi.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Ulang Fisik di Laboratorium dan Peta Retak</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kondisi bukti yang tiba di laboratorium dibanding dokumentasi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat dimensi aktual, tanda benturan pasca-pengiriman, dan memetakan seluruh retak sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter terima lab: berat/dimensi makro, keberadaan korosi baru (flash rust), kecocokan jumlah kepingan, serta posisi setiap retak primer dan sekunder terhadap fitur geometri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta retak dua dimensi dengan titik koordinat asal lokal (x_0, y_0) untuk memudahkan rujukan antar-analis (fraktografi vs. metalografi vs. uji kekerasan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur terima: (1) buka kemasan di atas alas bersih sambil memfoto kondisi pembungkus; (2) bandingkan dengan foto lapangan; (3) beri nomor urut retak (R1, R2, ...) menggunakan spidol di sisi non-fraktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat poros tiba di lab ditemukan goresan terang baru pada tepi patah akibat gesekan dalam kotak kardus; temuan ini dicatat agar tidak dikira bukti benturan saat operasi. Latihan: buat templat peta retak koordinat untuk sebuah flens pipa berlubang 8 baut dengan dua retak radial.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum segel bukti ditangani oleh protokol Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kesinambungan data saat beralih ke pemeriksaan visual makro Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat kerusakan mekanik akibat pengiriman sehingga dianggap sebagai bukti mekanisme gagal.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

  <details>
  <summary><h3>E. Perencanaan Matriks Uji Laboratorium dan Pengendalian Sampel Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan informasi teknis ketika jumlah potongan gagal sangat terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel keputusan uji yang memetakan setiap pertanyaan teknis ke metode uji, lokasi spesimen, dan status merusak/tidak merusak.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks uji memuat kolom: Pertanyaan Teknis | Hipotesis | Metode Uji/Standar | Lokasi Spesimen | Destruktif (Y/T) | Urutan Prioritas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan alokasi: sisakan minimal 10%–20% volume material kritis atau arsip foto/replika permukaan patah sebelum seluruh material habis dipotong untuk uji tarik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan matriks: (1) daftarkan semua hipotesis awal; (2) petakan uji NDT sebelum uji merusak; (3) pastikan dua disiplin berbeda (misalnya lab kimia dan lab mekanik) tidak mengklaim potongan yang sama tanpa koordinasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila potongan pelat hanya berukuran 80 × 80 mm, uji tarik standar ASTM E8 ukuran penuh tidak memungkinkan; analis beralih ke spesimen subsize E8 dan pemetaan mikrohardness ASTM E384. Latihan: susun matriks uji 6 baris dengan urutan prioritas untuk sebuah bilah turbin kecil yang patah di pangkalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur rinci tiap standar pengujian mekanik dan NDT dibahas di Bab 5, 6, 12, 13, dan 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dokumen pengendali sebelum memasuki Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memotong seluruh area asal retak untuk uji kimia OES sehingga tidak ada sampel tersisa untuk SEM.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pemeriksaan Visual Makro dan Identifikasi Awal Modus Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali analis untuk membaca topografi makroskopis permukaan patah, konsentrasi tegangan geometri, dan jejak kerusakan lingkungan dengan mata telanjang maupun stereomikroskop.</p>

  <details>
  <summary><h3>A. Ciri Makroskopis Patah Ulet vs. Patah Getas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme beban lebih (overload) berdasarkan deformasi plastis dan tekstur permukaan patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyempitan penampang, bibir geser (shear lips), dan pola chevron pada komponen logam.</p>
  <h4>Poin bahasan</h4>
  <p>Patah ulet (ductile): deformasi plastis besar, pengurangan penampang (necking), warna kusam berserat, dan shear lip 45° di tepi. Patah getas (brittle): deformasi minim, bidang patah datar tegak lurus tegangan tarik utama, permukaan mengilap/berkilau (granular/crystalline), dan pola chevron yang menunjuk kembali ke titik asal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi makro sudut bidang patah θ terhadap sumbu tarik utama: θ ≈ 90° (pembelahan/tarik getas atau lelah) dan θ ≈ 45° (geser/shear lip).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi makro: (1) amati perubahan dimensi makro di sekitar patahan; (2) periksa keberadaan dan lebar shear lip; (3) telusuri garis radial atau chevron berlawanan arah pancar untuk menemukan origin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang tarik baja lunak menunjukkan pengurangan luas penampang 58% dan permukaan cup-and-cone khas patah ulet; sebaliknya, pelat baja karbon dingin pada −20 °C menunjukkan bidang datar tanpa necking dengan tanda chevron mengarah ke takik las. Latihan: klasifikasikan empat skema patahan makro berdasarkan sudut bidang dan ada/tidaknya deformasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfirmasi mekanisme mikroskopis (dimple vs. cleavage facet) dilaksanakan pada Bab 10 melalui SEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penentuan hipotesis awal beban lebih vs. lelah di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai patahan tanpa memperhatikan suhu layanan sehingga patah getas di bawah suhu transisi disalahartikan sebagai cacat kimia.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>B. Pengenalan Awal Patah Lelah: Beach Marks dan Ratchet Marks</h3></summary>
  <p><strong>Catatan:</strong> Membaca tanda progresi retak siklik pada komponen berputar dan berbeban berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali beach marks (progression marks), zona rambat halus, zona final fracture kasar, dan ratchet marks.</p>
  <h4>Poin bahasan</h4>
  <p>Beach marks: pita konsentris hasil perubahan amplitudo beban atau penghentian sementara operasi. Ratchet marks: undakan pendek di tepi luar yang menandakan banyak titik inisiasi retak hampir bersamaan akibat konsentrasi tegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas zona lelah terhadap luas penampang total f_A = A_lelah / A_total sebagai indikator kasar tingkat tegangan nominal (f_A besar ≈ tegangan nominal rendah; f_A kecil ≈ tegangan nominal tinggi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur baca lelah makro: (1) identifikasi area paling halus (zona awal) vs. paling kasar (patah akhir); (2) hitung jumlah ratchet marks; (3) bandingkan bentuk tepi final fracture terhadap buku peta beban (tarik-tekan, lentur satu arah, lentur balik, atau lentur putar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada poros lentur putar diameter 50 mm, zona lelah halus mencakup sekitar 70% luas penampang sebelum patah akhir ulet eksentris di 30% sisanya; ini mengindikasikan tegangan nominal relatif rendah tetapi konsentrasi tegangan tinggi. Latihan: tafsirkan kondisi beban dan tingkat tegangan nominal dari dua sketsa patahan poros yang berbeda f_A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran spasi striasi mikroskopis untuk estimasi laju retak dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda makro ke verifikasi beban siklus Bab 2 dan fraktografi SEM Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua pita melingkar sebagai beach marks lelah, padahal endapan korosi atau garis henti pengecoran juga bisa terlihat serupa.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International. Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>C. Evaluasi Konsentrasi Tegangan Geometri dan Kondisi Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Mencatat fitur desain atau cacat permukaan yang berperan sebagai pemrakarsa retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan titik asal retak dengan takik, lubang, alur pasak, ulir, stempel keras, atau bekas pemesinan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsentrasi tegangan geometris (K_t): meningkat tajam bila radius fillet mengecil atau terdapat goresan melintang terhadap arah tegangan utama. Cacat non-desain: bekas arc strike, tanda stempel nomor seri, gouge alat bantu, atau korosi sumuran (pitting).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi faktor konsentrasi tegangan teoretis K_t = σ_max / σ_nom (tergantung rasio r/d dan D/d pada poros bertingkat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi tepi origin: (1) ukur radius fillet aktual dengan radius gauge atau proyektor profil; (2) periksa bekas pahat melingkar pada leher poros; (3) cek kesesuaian sudut dan ketajaman alur pasak terhadap gambar kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah poros bertingkat (referensi benang merah Studi Kasus 1 Bab 19D) memiliki spesifikasi radius fillet 3,0 mm, namun pengukuran stereomikroskop menunjukkan radius hanya 0,5 mm; bila tegangan nominal σ_nom = 120 MPa dan kenaikan geometri memicu K_t = 2,6, tegangan puncak lokal menjadi σ_max = 2,6 × 120 = 312 MPa. Latihan: urutkan potensi lokasi konsentrasi tegangan tertinggi pada gambar poros dengan ulir, lubang oli radial, dan alur pasak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan elemen hingga (FEA) rinci untuk menghitung K_t lokal berada di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke analisis desain dalam verifikasi Bab 16 dan rekomendasi desain Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengamati permukaan patah tanpa memeriksa profil permukaan luar tepat di sebelah titik inisiasi.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Makro dengan Stereomikroskop (Perbesaran 5×–50×)</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah resolusi antara mata telanjang dan mikroskop elektron (SEM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan stereomikroskop pencahayaan oblique untuk memverifikasi tanda awal retak, warna oksida, dan retak sekunder.</p>
  <h4>Poin bahasan</h4>
  <p>Stereomikroskop menyediakan citra tiga dimensi (depth of field besar) yang ideal untuk melacak langkah pembelahan, goresan pasca-patah (rubbing/smearing), perubahan warna temper termal, serta keberadaan retak sekunder dekat tepi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang perbesaran kerja makro-mikro: 5×–50× dengan lampu serat optik dua lengan (angle control) dan perekam kamera terkalibrasi skala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengamatan: (1) mulai dari perbesaran terendah (5×–10×) untuk memetakan seluruh permukaan; (2) putar sudut datang cahaya untuk memperjelas bayangan ratchet/beach marks; (3) naikkan ke 30×–50× hanya pada zona origin dan anomali warna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melalui perbesaran 25× terlihat satu lubang korosi sumuran berdiameter 0,3 mm tepat di pusat garis radial poros baja tahan karat, menjelaskan mengapa lelah bermula di luar radius fillet utama. Latihan: jelaskan keunggulan stereomikroskop dibanding mikroskop metalografi optik biasa saat mengamati permukaan patah kasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan komposisi elemen mikroskopis memerlukan SEM-EDS pada Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat pemilihan lokasi potongan kecil yang akan dimasukkan ke bilik vakum SEM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbesaran tinggi sejak awal sehingga analis tersesat dan gagal melihat arah propagasi retak global.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>E. Pengamatan Tanda Korosi, Keausan, dan Degradasi Termal Makro</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jejak kerusakan non-patah yang sering berinteraksi dengan mekanisme fraktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan jenis korosi visual, pola keausan permukaan kontak, dan perubahan warna oksida akibat panas.</p>
  <h4>Poin bahasan</h4>
  <p>Indikasi visual lingkungan: korosi merata, pitting, crevice, penumpukan karat berlapis, keausan abrasif beralur sejajar, adhesif/galling, pitting lelah kontak pada roda gigi, serta perubahan warna oksida baja (kuning jerami ≈220 °C, biru ≈300 °C).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keselamatan interpretasi: suhu temper warna oksida bersifat indikatif dan dipengaruhi oleh durasi paparan serta komposisi paduan baja (misalnya kandungan Cr/Si).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi awal: (1) petakan batas area aus atau korosi terhadap zona kontak normal; (2) catat arah alur goresan relatif terhadap arah gerak; (3) periksa apakah retak berujung di dasar pit korosi atau di tepi zona panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin dalam bantalan rol menunjukkan pita warna kebiruan dan serpihan permukaan mengelupas (spalling), yang mengarah ke kurangnya pelumasan dan panas gesek berlebih sebelum macet. Latihan: bedakan ciri visual antara keausan abrasif tiga-benda dan spalling lelah kontak pada permukaan gigi roda gigi.</p>
  <h4>Batas Cakupan</h4>
  <p>Karakterisasi kimia kerak dan laju korosi dibahas lebih lanjut pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi masukan hipotesis ke Bab 9 dan memilih uji deposit Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan suhu eksposur eksak hanya dari foto warna oksida tanpa mempertimbangkan durasi dan jenis paduan.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>F. Pengujian Makroetsa dan Replikasi Permukaan Awal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pola aliran butir, segregasi, dan geometri zona las pada skala makro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaplikasikan etsa makro (seperti acuan ASTM E381 untuk baja) atau replika asetat ketika komponen tidak boleh dipotong kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Makroetsa mengungkap pita segregasi, porositas tengah ingot, aliran butir tempa (forging flow lines), serta penetrasi dan zona terpengaruh panas (HAZ) pada sambungan las. Replikasi permukaan merekam retak dan morfologi tanpa memindahkan komponen besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Acuan standar makroetsa baja: ASTM E381 (Macroetch Testing Steel Bars, Billets, Blooms, and Forgings).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ringkas: (1) ratakan permukaan uji dengan amplas sedang; (2) aplikasikan reagen etsa sesuai paduan di lemari asam dengan APD lengkap; (3) bilas, keringkan, dan foto segera dengan skala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: makroetsa penampang las pipa memperlihatkan kurangnya penetrasi akar (incomplete penetration) setinggi 2,1 mm yang bertepatan dengan asal retak lelah melingkar. Latihan: sebutkan tiga fitur internal yang dapat terbaca melalui makroetsa pada komponen baja tempa dibandingkan hasil foto permukaan biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan spesimen mikroskopis halus (amplas grit 1200/polishing) dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan makroskopis lapangan-lab dengan metalografi mikro Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan makroetsa sebelum dokumentasi foto permukaan patah asli selesai, sehingga fitur halus rusak.</p>
  <p><em>Sumber: ASTM E381 (Macroetch Testing Steel Bars, Billets, Blooms, and Forgings); Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Strategi Urutan Pengujian: Nondestructive Testing (NDT) Sebelum Uji Merusak</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan logika penjadwalan pengujian tak merusak (NDT) untuk mendeteksi cacat tersembunyi tanpa mengubah integritas bukti fisik.</p>

  <details>
  <summary><h3>A. Prinsip Non-Destruktif Terlebih Dahulu dalam Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan sampel dan menemukan cacat sekunder yang belum terbuka ke permukaan patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa NDT mendahului pemotongan metalografi, uji kimia merusak, dan uji mekanik.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki sifat uji: tak merusak (VT, PT, MT, UT, RT, ET) → semi-merusak/mikro (uji kekerasan mikro, replika, EDS permukaan) → merusak (pemotongan metalografi, tarik, impak, kimia OES).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan metode NDT: jenis material (feromagnetik vs. non-feromagnetik), posisi cacat (permukaan vs. bawah permukaan/internal), geometri, dan kekasaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) periksa sifat magnetik material; (2) petakan zona tegangan tinggi tempat retak sekunder berpotensi muncul; (3) pilih minimal satu metode permukaan dan bila perlu satu metode volumetrik sebelum memotong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum memotong poros baja AISI 4140 yang patah pada jurnal A, uji partikel magnetik pada jurnal B mengungkap dua retak rambut sepanjang 8 mm yang memastikan masalah bukan insiden tunggal. Latihan: buat matriks keputusan NDT (PT/MT/UT/RT) untuk tiga komponen: pipa aluminium, poros baja tempa, dan sambungan las pelat baja tebal 30 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria keberterimaan cacat produksi mengacu pada kode konstruksi terkait (misalnya ASME), bukan pada standar pemeriksaan NDT.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi payung pemilihan teknik rinci PT/MT pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan uji penetrant sebelum membersihkan lapisan cat atau langsung memotong komponen tanpa mengecek retak sekunder di zona tetangga.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant), ASTM E709 & E1444 (magnetic particle), ASME Section V Artikel 6–8, dan ISO 9934-1. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Deteksi Cacat Internal dengan Ultrasonic Testing (UT)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rambatan gelombang suara frekuensi tinggi untuk memetakan cacat volumetrik dan kedalaman retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip pulse-echo, seleksi transduser, dan batas pembacaan pada sambungan las serta coran.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip UT: gelombang ultrasonik dipancarkan ke material; diskontinuitas memantulkan sinyal kembali ke transduser sehingga posisi dan kedalaman dapat dihitung dari waktu tempuh (time-of-flight).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus jarak tempuh satu arah: d = (v · t) / 2, dengan v kecepatan rambat gelombang dalam material (m/s), t waktu tempuh pulang-pergi (s), dan d kedalaman cacat (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ringkas: (1) kalibrasi blok standar material sejenis; (2) oleskan kouplan akustik yang tidak mengganggu analisis kimia; (3) lakukan pemindaian lurus untuk ketebalan dan sudut untuk las.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada baja karbon dengan kecepatan gelombang longitudinal sekitar v = 5.900 m/s, jika gema cacat muncul pada waktu t = 8,5 × 10^-6 s, kedalaman cacat d = (5.900 × 8,5 × 10^-6)/2 ≈ 0,0251 m (25,1 mm). Latihan: hitung kedalaman cacat pada pelat baja bila waktu tempuh pulang-pergi tercatat 12,0 μs.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pelatihan sertifikasi operator UT (misalnya ASNT Level II).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi NDT permukaan Bab 6 dan memandu titik pemotongan akurat untuk metalografi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lapisan kasar atau kerak lepas yang melemahkan kopling akustik sehingga cacat dalam luput terdeteksi.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Pemeriksaan Volumetrik Radiografi (RT) dan CT Industri</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan porositas, inklusi besar, dan geometri internal sebelum komponen dibongkar atau dipotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan radiografi sinar-X/gamma atau CT scan memberikan nilai tambah tertinggi dalam investigasi.</p>
  <h4>Poin bahasan</h4>
  <p>Radiografi menghasilkan proyeksi dua dimensi atenuasi sinar-X/gamma berdasarkan perbedaan densitas dan ketebalan; CT (computed tomography) merekonstruksi volume tiga dimensi cacat internal dan rakitan tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum atenuasi Beer-Lambert sederhana: I = I_0 · e^(−μ x), dengan μ koefisien atenuasi linear material dan x tebal lintasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan: (1) evaluasi kesesuaian ketebalan dan geometri komponen; (2) pastikan kontrol radiasi oleh personel berwenang; (3) gunakan RT untuk rakitan tertutup (seperti katup berpelindung atau PCB) sebelum dibongkar fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumah katup baja cor yang bocor dipindai RT terlebih dahulu dan menunjukkan rongga penyusutan (shrinkage cavity) sepanjang 18 mm; sebagai ilustrasi hukum atenuasi, pada μ = 0,04 mm⁻¹ dan tebal dinding x = 25 mm, fraksi intensitas tembus I/I_0 = e^(−0,04 × 25) = e^(−1) ≈ 0,368 (36,8%). Latihan: bandingkan keunggulan UT vs. RT untuk mendeteksi retak planar sempit yang sejajar arah berkas sinar.</p>
  <h4>Batas Cakupan</h4>
  <p>Keselamatan radiasi pengion dan perizinan regulasi lokal wajib diikuti di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemilihan lokasi irisan metalografi Bab 12 tanpa merusak bukti secara acak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan radiografi tunggal untuk memastikan tidak ada retak planar yang orientasinya tegak lurus berkas sinar.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Metode Eddy Current (ET) untuk Retak Permukaan Konduktif</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi retak permukaan dan penipisan dinding lokal pada material konduktif termasuk non-feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip induksi elektromagnetik untuk tabung penukar panas, baja tahan karat, dan paduan aluminium.</p>
  <h4>Poin bahasan</h4>
  <p>Eddy current memanfaatkan kumparan berarus bolak-balik yang membangkitkan arus pusar; retak atau korosi mengubah jalur arus sehingga menggeser impedansi kumparan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman kulit (skin depth) standar: δ = 1 / √(π · f · μ · σ), dengan f frekuensi uji (Hz), μ permeabilitas magnetik (H/m), dan σ konduktivitas listrik (S/m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi: (1) kalibrasi dengan tabung/pelat pembanding cacat standar (EDM notch); (2) pilih frekuensi sesuai kedalaman target; (3) petakan sinyal impedansi pada penukar panas untuk memilih tabung yang perlu ditarik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada baja tahan karat austenitik non-magnetik (μ ≈ μ_0 = 4π × 10⁻⁷ H/m, σ ≈ 1,4 × 10⁶ S/m) dengan frekuensi uji f = 10 kHz, kedalaman kulit δ = 1/√(π × 10⁴ × 4π × 10⁻⁷ × 1,4 × 10⁶) ≈ 4,25 mm; menaikkan frekuensi f menjadi 100 kHz memperkecil δ hingga sekitar 1,35 mm untuk retak sangat dangkal. Latihan: jelaskan efek kenaikan konduktivitas listrik terhadap kedalaman penetrasi arus pusar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat digunakan pada material isolator seperti polimer atau keramik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi NDT permukaan Bab 6 khususnya pada paduan non-feromagnetik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menilai cacat dalam pelat feromagnetik tebal memakai frekuensi tinggi tanpa mempertimbangkan efek kulit yang dangkal.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi Peta Indikasi NDT dan Batas Resolusi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sinyal NDT menjadi koordinat fisik yang dapat diuji silang di laboratorium destruktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan indikasi relevan, non-relevan, dan palsu serta mencatat parameter batas deteksi peralatan.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kategori indikasi NDT: relevan (disebabkan diskontinuitas nyata), non-relevan (fitur desain seperti perubahan penampang atau alur ulir), dan palsu (kesalahan proses/kouplan/kontaminasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan wajib laporan NDT: jenis alat, standar acuan, nomor blok kalibrasi, sensitivitas/frekuensi, tanggal uji, dan koordinat indikasi relatif terhadap datum komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi ke uji merusak: (1) tandai lokasi indikasi relevan langsung di permukaan komponen di luar jalur potong; (2) foto peta indikasi; (3) rujuk koordinat saat merancang pemotongan spesimen metalografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis sinyal kuat sepanjang alur ulir pada baut diuji ulang dan diklasifikasikan sebagai indikasi non-relevan geometri sebelum memotong ulir untuk memastikan ketiadaan retak lelah mikro. Latihan: buat templat tabel log indikasi NDT yang memuat kolom status relevan/non-relevan dan rencana verifikasi lanjutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas penerimaan industri (accept/reject) selalu ditentukan oleh kode produk/konstruksi terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan pelaksanaan teknis PT serta MT pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan komponen bebas retak hanya dari satu metode NDT tanpa mencatat batas deteksi minimum atau orientasi cacat.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant), ASTM E709 & E1444 (magnetic particle), ASME Section V Artikel 6–8, dan ISO 9934-1.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pemeriksaan Permukaan dengan Liquid Penetrant dan Magnetic Particle</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci penerapan standar ASTM E165/E1417 dan ASTM E709/E1444 pada sampel investigasi untuk mengungkap retak rambut yang tidak tampak oleh mata telanjang.</p>

  <details>
  <summary><h3>A. Prinsip dan Pemilihan Metode Liquid Penetrant Testing (PT)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi diskontinuitas yang terbuka ke permukaan pada material non-pori, baik feromagnetik maupun non-feromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih sistem penetrant tampak (visible) atau fluoresen sesuai tingkat sensitivitas yang dibutuhkan dalam investigasi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip PT: cairan penetrant masuk ke dalam celah permukaan melalui aksi kapilaritas; setelah penetrant berlebih dibersihkan, developer menarik cairan kembali keluar sehingga tampak sebagai indikasi lebih lebar dari retak aslinya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar acuan: ASTM E165 (praktik umum), ASTM E1417 (aplikasi kedirgantaraan/kritis), ASME Section V Artikel 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan enam langkah PT: (1) pembersihan awal bebas residu minyak/cat; (2) aplikasi penetrant dan dwell time; (3) penghilangan penetrant berlebih tanpa mencuci keluar isi retak; (4) pengeringan; (5) aplikasi developer; (6) inspeksi di bawah pencahayaan terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mendeteksi retak korosi tegangan mikroskopis pada pipa baja tahan karat austenitik 316L (non-feromagnetik), PT fluoresen di bawah sinar UV dipilih dibanding MT yang tidak efektif pada baja non-magnetik. Latihan: sebutkan alasan mengapa PT tidak boleh dilakukan sebelum analisis kimia deposit organik yang menempel di retak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat mendeteksi cacat bawah permukaan atau pada material berpori tinggi seperti keramik belum tersinter atau coran sangat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kerangka NDT umum Bab 5 dan disandingkan dengan MT pada subbab 6B–6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyemprotkan cairan pembersih langsung ke permukaan komponen saat tahap removal sehingga penetrant di dalam retak ikut terbilas.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant testing); ASME BPVC Section V Artikel 6.</em></p>
  </details>

  <details>
  <summary><h3>B. Kontrol Pencahayaan, Dwell Time, dan Pencucian pada PT</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi sensitivitas uji penetrant agar retak sangat halus tetap muncul jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur waktu diam penetrant, suhu permukaan, serta intensitas cahaya tampak atau UV-A selama pembacaan.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter kritis: suhu benda uji (biasanya sekitar 5–52 °C untuk penetrant standar; sesuaikan TDS produk), dwell time minimum sesuai jenis cacat dan material, serta pencahayaan (min. 1.076 lux / 100 fc untuk visible pada praktik umum).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan risiko kontaminasi: residu penetrant mengandung sulfur/halogen tertentu dapat memengaruhi analisis korosi atau pengelasan ulang jika tidak dibersihkan sempurna setelah uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kendali mutu: (1) verifikasi temperatur komponen dengan termometer kontak; (2) catat dwell time penetrant dan waktu pengembangan (development time); (3) foto indikasi segera pada rentang waktu pengamatan agar tidak meluber (bleed-out berlebih).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: retak lelah sangat rapat pada aluminium tempa membutuhkan dwell time penetrant lebih panjang daripada retak lebar pada sambungan las; jika dibaca terlalu cepat, indikasi belum muncul. Latihan: buat daftar periksa kendali 6 parameter sebelum inspeksi PT pada impeler baja tahan karat.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada lembar data teknis (TDS) pabrikan penetrant dan spesifikasi standar pengujian aktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung ketepatan interpretasi indikasi pada subbab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengamati indikasi fluoresen di ruangan terang sehingga retak halus tenggelam oleh cahaya sekitar.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant testing); ASME BPVC Section V Artikel 6.</em></p>
  </details>

  <details>
  <summary><h3>C. Prinsip Magnetic Particle Testing (MT) pada Material Feromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi retak permukaan dan sedikit di bawah permukaan pada baja karbon dan baja paduan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pembentukan kebocoran fluks magnetik (magnetic flux leakage) dan pemilihan arah medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Saat komponen feromagnetik dimagnetisasi, diskontinuitas yang memotong garis fluks menciptakan kebocoran fluks yang menarik partikel besi halus menjadi indikasi nyata. Sensitivitas tertinggi saat cacat tegak lurus (90°) terhadap garis medan magnet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar acuan: ASTM E709 (panduan umum), ASTM E1444/E1444M (aplikasi kritis), ASME Section V Artikel 7, dan ISO 9934-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dasar: (1) bersihkan permukaan dari kerak tebal/grease; (2) aplikasikan magnetisasi dalam minimal dua arah saling tegak lurus; (3) taburkan partikel kering atau semprotkan suspensi basah; (4) catat dan foto indikasi; (5) demagnetisasi jika komponen akan diuji lebih lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada poros roda gigi reduktor baja AISI 4340, magnetisasi melingkar (circular) ideal untuk retak memanjang sejajar sumbu, sedangkan magnetisasi longitudinal (dengan yoke atau koil) ideal untuk retak melingkar/radial. Latihan: tentukan orientasi yoke magnetisasi untuk mendeteksi retak melintang pada kaki las fillet.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk material feromagnetik; baja tahan karat austenitik, aluminium, dan tembaga tidak dapat diuji MT.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik utama deteksi retak sekunder poros dan roda gigi sebelum metalografi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan magnetisasi hanya satu arah sehingga retak yang sejajar garis fluks magnet tidak menghasilkan indikasi.</p>
  <p><em>Sumber: ASTM E709 & E1444/E1444M (magnetic particle testing); ASME BPVC Section V Artikel 7; ISO 9934-1.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemilihan Partikel Kering vs. Suspensi Basah Fluoresen pada MT</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan media partikel dengan kondisi permukaan, geometri, dan ukuran cacat target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan metode dry powder, wet visible, dan wet fluorescent untuk investigasi lapangan maupun laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Dry powder: cocok untuk permukaan kasar, las belum digerinda, dan suhu lebih tinggi; baik untuk cacat bawah permukaan dangkal. Wet visible/fluorescent: mobilitas partikel jauh lebih baik untuk mendeteksi retak permukaan sangat halus di laboratorium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat pencahayaan ASTM E709: minimal 100 foot-candles (sekitar 1.076 lux; min. 50 fc / 500 lux bila disepakati) untuk non-fluoresen tampak, dan lingkungan gelap terukur UV untuk fluoresen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) periksa kekasaran permukaan R_a; (2) gunakan kontras putih di bawah partikel hitam basah bila menguji di bengkel terang; (3) gunakan partikel basah fluoresen di kamar gelap lab untuk memaksimalkan deteksi retak rambut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memeriksa akar gigi roda gigi yang halus guna mencari awal retak lelah mikroskopis, suspensi basah fluoresen memberi kontras jauh lebih tajam dibanding serbuk kering. Latihan: susun tabel pemilihan metode PT/MT (dry vs. wet) untuk tiga kondisi: las kasar di lapangan, poros halus di lab, dan tabung aluminium.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem magnetisasi head-shot arus besar industri produksi massal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tahap dokumentasi dan transisi indikasi pada subbab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai serbuk kering pada permukaan basah berminyak sehingga partikel menggumpal dan menyamarkan retak.</p>
  <p><em>Sumber: ASTM E709 & E1444/E1444M (magnetic particle testing); ASME BPVC Section V Artikel 7; ISO 9934-1.</em></p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Indikasi dan Transisi dari NDT ke Pengujian Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tafsir indikasi permukaan sebelum menetapkan titik potong spesimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan posisi indikasi secara permanen dan memastikannya tidak disebabkan goresan palsu atau bekas las dangkal.</p>
  <h4>Poin bahasan</h4>
  <p>Peralatan transfer: skala foto, selotip pengangkat indikasi (untuk MT kering), penanda cat tahan pelarut di luar zona uji, dan peta koordinat indikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status verifikasi: indikasi terkonfirmasi ulang (re-test lulus), indikasi terhubung ke fitur visual stereomikroskop, atau indikasi palsu/bawah batas resolusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: (1) verifikasi ulang indikasi dengan pembesaran 10×–20× stereomikroskop; (2) bersihkan sisa partikel/penetrant sebelum sampel masuk ke SEM-EDS; (3) potong penampang melintang tepat melalui titik indikasi relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: indikasi MT sepanjang 14 mm di zona HAZ terverifikasi pada pembesaran 20× sebagai retak dingin melintang, kemudian dipotong tegak lurus garis retak untuk pemeriksaan metalografi Bab 12. Latihan: jelaskan risiko kontaminasi EDS apabila residu suspensi MT atau developer PT tidak dibersihkan sebelum analisis kimia.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan jadwal inspeksi ulang berkala aset pabrik (dibahas pada program keandalan terpisah).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian NDT permukaan dan membuka tahap analisis risiko/hipotesis Bab 7–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memotong bagian tanpa memfoto atau memetakan posisi indikasi terhadap datum geometri.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant), ASTM E709 & E1444 (magnetic particle), ASME Section V Artikel 6–8, dan ISO 9934-1. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Peran FMEA sebagai Acuan Awal dalam Analisis Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memposisikan FMEA secara terbatas sebagai peta acuan awal dan alat triase hipotesis laboratorium, tanpa menduplikasi FMEA/FMECA mendalam milik Buku 14.</p>

  <details>
  <summary><h3>A. Kedudukan FMEA sebagai Peta Acuan dalam Investigasi Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dokumen FMEA yang sudah ada untuk mengarahkan prioritas pemeriksaan tanpa membangun ulang sistem FMECA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara membaca daftar modus kegagalan dan efek sistem dari FMEA sebagai input triase investigasi.</p>
  <h4>Poin bahasan</h4>
  <p>FMEA (Failure Mode and Effects Analysis) menyimpan riwayat antisipasi desain/proses terhadap fungsi, modus kegagalan potensial, efek, penyebab awal, dan kontrol inspeksi. Dalam investigasi laboratorium, FMEA berfungsi sebagai daftar periksa awal (checklist), bukan bukti penyebab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan tegas: metodologi lengkap penyusunan DFMEA, PFMEA, dan FMECA kuantitatif berada di Buku 14 (Rekayasa Terapan dan Keandalan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemanfaatan: (1) peroleh lembar FMEA komponen jika tersedia; (2) cocokkan gejala fisik lapangan dengan daftar failure mode; (3) tandai apakah modus kegagalan yang terjadi sudah diprediksi atau merupakan modus baru yang belum tercatat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika rumah pompa retak, FMEA desain hanya mencantumkan korosi dinding dan keausan segel, tetapi tidak mencantumkan kelelahan getaran akibat resonansi pipa; ini menunjukkan celah asumsi desain untuk diuji di Bab 9. Latihan: identifikasi tiga manfaat dan dua risiko apabila analis hanya mengandalkan FMEA lama saat melakukan investigasi.</p>
  <h4>Batas Cakupan</h4>
  <p>TIDAK membahas tata cara memfasilitasi workshop FMEA, tabel rating lengkap, atau perhitungan FMECA multi-level (milik Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data dokumen Bab 2 dengan pemetaan hipotesis terstruktur Bab 8–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penyebab teratas dalam FMEA otomatis menjadi akar masalah kegagalan tanpa pembuktian fisik laboratorium.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Menghubungkan Modus Kegagalan FMEA dengan Bukti Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan istilah fungsional FMEA ke indikator terukur di meja pengujian material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan setiap penyebab potensial pada FMEA ke satu atau lebih uji konfirmasi laboratorium (fraktografi, kimia, mekanik, NDT).</p>
  <h4>Poin bahasan</h4>
  <p>Jembatan istilah: deskripsi FMEA "poros patah akibat beban lebih" diterjemahkan menjadi tanda makroskopis patah ulet/getas (Bab 4), rasio f_A = 0, dan uji tarik/kekerasan untuk memastikan S_y aktual memenuhi spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi tautan bukti: FM_i → Hipotesis H_i → Uji Verifikasi U_i (didukung atau digugurkan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) ambil 3–5 baris FMEA paling relevan dengan komponen gagal; (2) tulis indikator fisik pembeda untuk tiap baris; (3) tambahkan minimal satu hipotesis baru di luar FMEA untuk menghindari bias jangkar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk baris FMEA "kebocoran tabung penukar panas akibat pitting klorida", uji pembedanya adalah SEM-EDS deposit dalam pit (deteksi Cl) dan metalografi penampang lubang untuk membedakannya dari erosi-korosi. Latihan: buat tabel tautan FM → H → U untuk tiga modus kegagalan roda gigi industri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah atau menerbitkan revisi resmi DFMEA/PFMEA pabrik; pembaruan formal mengikuti tahap rekomendasi Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input untuk penyusunan matriks pemeringkatan hipotesis di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin istilah FMEA yang kabur seperti "kualitas buruk" tanpa menerjemahkannya ke parameter material terukur.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Membaca Indikator Prioritas (S, O, D) Secara Kritis dalam Triase</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti umum tingkat keparahan, kejadian, dan deteksi untuk mengkritisi celah kontrol inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai mengapa modus kegagalan tetap lolos meskipun nilai deteksi atau kontrol pencegahan tercatat dalam FMEA.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam FMEA klasik, risiko dievaluasi melalui Severity (S), Occurrence (O), dan Detection (D). Dalam investigasi pasca-kegagalan, fokus utama bukan menghitung ulang RPN, melainkan memeriksa apakah kontrol deteksi (D) yang diasumsikan benar-benar berjalan di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji realitas kontrol: bandingkan metode inspeksi tertulis di FMEA (misalnya UT berkala 6 bulan) dengan log inspeksi aktual di Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) verifikasi apakah jadwal inspeksi aktual sesuai asumsi D; (2) cek apakah modus kegagalan terjadi di luar rentang kemampuan alat deteksi (misalnya retak mikro di bawah resolusi alat); (3) catat temuan sebagai bahan rekomendasi Bab 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah baut kritis tetap gagal lelah meskipun FMEA mencatat inspeksi visual berkala sebagai kontrol deteksi; pemeriksaan menunjukkan retak bermula di dasar ulir tersembunyi sehingga inspeksi visual mustahil mendeteksinya. Latihan: evaluasi dua celah kontrol deteksi potensial pada sistem pipa berinsulasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus Action Priority (AP) AIAG-VDA terbaru atau detail kalibrasi skala S-O-D (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan umpan balik dari temuan laboratorium ke rekomendasi perbaikan kontrol di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skor RPN tinggi sebagai pengganti bukti fisik dari laboratorium.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Mengidentifikasi Modus Kegagalan yang Hilang dari FMEA</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi interaksi lingkungan, transien operasi, atau kombinasi mekanisme yang luput dalam dokumen desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat kesenjangan cakupan FMEA saat bukti laboratorium memperlihatkan mekanisme ganda atau tak terduga.</p>
  <h4>Poin bahasan</h4>
  <p>Celah umum FMEA: interaksi dua mekanisme (misalnya korosi-lelah atau hydrogen embrittlement), kondisi transien start-up/shut-down, modifikasi lapangan tanpa evaluasi perubahan (MOC), serta kegagalan akibat pembersihan/perawatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi umpan balik: Baru (belum ada di FMEA), Frekuensi Salah (terjadi lebih cepat dari estimasi O), atau Deteksi Gagal (kontrol D tidak efektif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencatatan: (1) setelah bukti lab terkumpul di Bab 10–15, bandingkan mekanisme nyata terhadap FMEA awal; (2) klasifikasikan jenis celah; (3) cantumkan sebagai catatan umpan balik singkat bagi tim pemilik FMEA (Buku 14).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: analisis metalografi dan kimia deposit menunjukkan retak korosi di bawah insulasi (CUI/Cl-SCC) pada pipa baja tahan karat; mekanisme lingkungan ini tidak tercantum sama sekali dalam FMEA mekanik awal. Latihan: identifikasi dua mekanisme interaksi lingkungan yang sering terlewat dalam FMEA pompa sentrifugal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ulang sistem reliabilitas pasca-umpan balik berada di luar cakupan Buku 56.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu keluaran strategis dalam rekomendasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mekanisme baru yang ditemukan di SEM hanya karena tidak muncul pada dokumen FMEA.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>E. Batas Penggunaan FMEA vs. Pohon Kegagalan (FTA) dalam Investigasi</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat bantu logika yang tepat antara pendekatan bottom-up (FMEA) dan top-down (FTA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kegunaan FMEA yang berorientasi komponen terhadap FTA yang berorientasi peristiwa puncak kegagalan.</p>
  <h4>Poin bahasan</h4>
  <p>FMEA bersifat bottom-up (dimulai dari satu komponen/fungsi ke efek sistem). FTA bersifat top-down (dimulai dari satu peristiwa kegagalan puncak yang nyata lalu ditelusuri kombinasi penyebab logisnya menggunakan gerbang AND/OR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: gunakan FMEA untuk triase cepat daftar risiko komponen tunggal; gunakan FTA ketika insiden melibatkan kombinasi beberapa kondisi mekanik, material, dan operasional secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: (1) gunakan FMEA hanya sebagai daftar referensi awal; (2) segera beralih ke struktur top-down FTA (Bab 8) ketika terdapat lebih dari satu jalur penyebab atau keterlibatan kondisi operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pecahnya bejana tekan membutuhkan kombinasi cacat las bawah permukaan, lonjakan tekanan di atas MAWP, dan macetnya katup pelepas; kombinasi gerbang AND ini tidak tertangkap jelas oleh FMEA tunggal sehingga memerlukan FTA di Bab 8. Latihan: tentukan apakah kasus baut tunggal patah lelah vs. kecelakaan pecahnya kompresor multi-tahap lebih cocok dimulai dengan FMEA atau FTA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan analisis FMECA penuh maupun simulasi Monte Carlo keandalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan langsung mengantar pembaca ke pengantar Fault Tree Analysis pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan format tabel FMEA untuk menjelaskan urutan waktu atau kombinasi sebab-akibat simultan (AND gate).</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492). Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengantar Pohon Kegagalan (Fault Tree Analysis) untuk Hipotesis Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konstruksi FTA tingkat pengantar berdasarkan IEC 61025:2006 dan NUREG-0492 untuk memetakan jalur penyebab teknis kegagalan fisik secara sistematis.</p>

  <details>
  <summary><h3>A. Konsep Top-Down FTA dan Perumusan Peristiwa Puncak (Top Event)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan peristiwa kegagalan puncak yang spesifik, terukur, dan berbasis fakta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aturan dasar NUREG-0492 untuk menentukan batas sistem dan menghindari kalimat peristiwa puncak yang kabur.</p>
  <h4>Poin bahasan</h4>
  <p>Top event adalah kegagalan tunggal yang sedang diinvestigasi. Aturan Ground Rule I NUREG-0492 menuntut setiap kotak peristiwa menyatakan APA kegagalannya dan KAPAN/DI MANA terjadinya secara tepat dan dapat diuji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh format: bukan "kecelakaan pompa", melainkan "poros pompa P-102 patah total di fillet jurnal sisi penggerak pada beban operasi normal".</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal: (1) nyatakan top event dengan presisi fisik; (2) tetapkan batas peralatan dan mode operasi (start-up, steady-state, shut-down); (3) catat kondisi yang dianggap sudah diketahui sebagai asumsi batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kasus kebocoran pipa uap, top event dirumuskan sebagai "dinding siku pipa elbow 6 inci bocor menembus tebal dinding pada tekanan 18 bar". Latihan: perbaiki tiga pernyataan top event kabur ("baut rusak", "mesin mati", "tangki gagal") menjadi pernyataan yang teruji.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar FTA ini tidak membahas pemodelan probabilistik penuh perangkat lunak atau analisis keandalan pabrik nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal pembangunan cabang pohon kegagalan pada subbab 8B–8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Merumuskan top event terlalu luas sehingga pohon membengkak tak terkendali dan tidak fokus pada bukti laboratorium.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492).</em></p>
  </details>

  <details>
  <summary><h3>B. Simbol Standar dan Aturan Gerbang Logika (AND, OR)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simbol standar IEC 61025:2006 dan aturan konstruksi NUREG-0492 agar pohon mudah dibaca tim lintas disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan gerbang OR, gerbang AND, basic event, undeveloped event, dan aturan No Gate-to-Gate.</p>
  <h4>Poin bahasan</h4>
  <p>Gerbang OR: peristiwa keluaran terjadi bila salah satu masukan terjadi. Gerbang AND: keluaran hanya terjadi bila seluruh masukan terjadi bersamaan. Simbol lingkaran = basic event (akar yang dapat diuji/diatasi); belah ketupat = undeveloped event (dihentikan sementara dengan alasan jelas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Complete-the-Gate & No Gate-to-Gate: definisikan seluruh masukan satu gerbang sebelum turun lebih dalam, dan jangan menghubungkan dua gerbang secara langsung tanpa kotak peristiwa perantara bernama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konstruksi cabang: (1) tanyakan penyebab langsung (immediate cause) dari top event; (2) tentukan apakah penyebab tersebut bersifat alternatif (OR) atau simultan (AND); (3) tulis peristiwa perantara sebagai pernyataan kesalahan terukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: "patah getas komponen baja" terjadi lewat gerbang AND antara tiga masukan: (1) keberadaan cacat/takik tajam; (2) tegangan tarik lokal melebihi ambang kritis; dan (3) ketangguhan patah material rendah pada suhu kerja. Latihan: gambar struktur gerbang AND/OR tingkat 1 dan 2 untuk "retak lelah poros berputar".</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gerbang dinamis lanjutan (priority-AND, voting gate, spare gate) di luar kebutuhan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan bahasa visual untuk memetakan hipotesis alternatif pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan gerbang OR langsung ke gerbang AND tanpa kotak peristiwa antara, atau mencampur hubungan sebab-akibat yang kabur.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492).</em></p>
  </details>

  <details>
  <summary><h3>C. Mencari Minimal Cut Sets (MCS) untuk Mengidentifikasi Jalur Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pohon kegagalan secara aljabar Boolean guna menemukan kombinasi penyebab terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan urutan minimal cut set dan mengenali single point of failure (MCS orde satu).</p>
  <h4>Poin bahasan</h4>
  <p>Minimal cut set (MCS) adalah kombinasi terkecil basic event yang apabila seluruhnya terjadi akan memicu top event. MCS beranggotakan satu peristiwa disebut single point of failure.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi Boolean dasar: OR berarti penjumlahan logis (+), AND berarti perkalian logis (·). Gunakan hukum absorbsi (A + A·B = A) dan idempoten (A·A = A) untuk menyederhanakan persamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mencari MCS: (1) tulis persamaan Boolean dari top event turun ke basic event; (2) kembangkan perkalian tanda kurung; (3) hilangkan duplikat dan superset; (4) urutkan MCS berdasarkan jumlah anggotanya (orde 1, orde 2, dst.).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika T = (E1 + E2) · E3, maka T = E1·E3 + E2·E3 sehingga diperoleh dua MCS orde dua: {E1, E3} dan {E2, E3}. Artinya, menghilangkan E3 menutup kedua jalur kegagalan sekaligus. Latihan: tentukan semua minimal cut set dari T = A + B · (C + A).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pohon sangat besar dengan puluhan basic event, perhitungan manual perlu digantikan perangkat lunak khusus di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu tim investigasi memprioritaskan cabang mana yang paling mendesak diuji di laboratorium (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua basic event memiliki bobot yang sama tanpa memeriksa apakah peristiwa itu muncul di setiap minimal cut set.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492).</em></p>
  </details>

  <details>
  <summary><h3>D. Menautkan Basic Event FTA dengan Pengujian Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pohon kegagalan dari diagram abstrak menjadi rencana verifikasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menandai setiap basic event sebagai terbukti (TRUE), gugur (FALSE), atau belum teruji (UNKNOWN) berdasarkan hasil lab.</p>
  <h4>Poin bahasan</h4>
  <p>Status bukti basic event: TRUE (didukung bukti fisik/data terukur), FALSE (dibantah bukti laboratorium atau riwayat operasi terverifikasi), UNKNOWN (data tidak tersedia atau uji belum selesai).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi logika cabang: bila satu masukan gerbang AND bernilai FALSE, seluruh cabang AND tersebut gugur; bila satu masukan gerbang OR bernilai TRUE, jalur penyebab tersebut terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemangkasan pohon: (1) isi rencana uji di samping tiap basic event (misalnya "kekerasan di luar spek" → uji Rockwell ASTM E18); (2) perbarui status TRUE/FALSE setelah hasil lab keluar; (3) telusuri jalur MCS yang seluruh anggotanya bernilai TRUE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cabang AND "tegangan korosi retak" terdiri dari material rentan (baja tahan karat 304 tersensitisasi → TRUE dari metalografi), media korosif (ion Cl− → TRUE dari EDS deposit), dan tegangan tarik sisa (TRUE dari geometri las); ketiga status TRUE mengonfirmasi cabang tersebut. Latihan: evaluasi dua jalur alternatif pada pohon kegagalan bila salah satu basic event pada gerbang AND terbantahkan oleh hasil OES.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan angka laju kegagalan basis data industri kecuali tersedia sumber primer yang terverifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung kerangka FTA Bab 8 dengan pemeringkatan hipotesis Bab 9 dan verifikasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus cabang yang tampak "tidak mungkin" secara intuisi tanpa menandainya dengan bukti objektif FALSE.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492). Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Pengantar Kuantifikasi Probabilitas Sederhana dan Batas Data</h3></summary>
  <p><strong>Catatan:</strong> Memahami aturan perkalian/penjumlahan probabilitas dasar tanpa memaksakan angka tanpa sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat independensi peristiwa dan batasan data saat FTA dipakai secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua peristiwa independen A dan B: P(A AND B) = P(A) · P(B); P(A OR B) = P(A) + P(B) − P(A)·P(B) (aproksimasi rare-event: P(A) + P(B) bila nilai sangat kecil).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringatan data: angka probabilitas wajib bersumber dari catatan perawatan/uji aktual atau basis data keandalan tepercaya; jangan memasukkan angka tebakan dalam laporan investigasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek kelayakan kuantifikasi: (1) periksa apakah tersedia data kegagalan historis valid; (2) periksa adanya common cause failure (penyebab bersama) yang mematahkan asumsi independensi; (3) bila data tidak memadai, cukup lakukan analisis kualitatif berbasis MCS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebagai ilustrasi dua peristiwa independen dengan P(A) = 0,02 dan P(B) = 0,05, maka P(A AND B) = 0,02 × 0,05 = 0,001 dan P(A OR B) = 0,02 + 0,05 − 0,001 = 0,069; namun bila keduanya dipicu penyebab bersama seperti salah pemasangan segel setelah overhaul, asumsi independensi gugur sehingga rumus P(A)·P(B) terlalu optimistis. Latihan: jelaskan mengapa analisis kualitatif status TRUE/FALSE lebih akurat daripada probabilitas tebakan pada investigasi komponen tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi penuh FTA dengan distribusi Weibull atau laju gagal dinamis tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek kesadaran batas data sebelum masuk ke pemodelan hipotesis Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua probabilitas untuk kejadian yang sebenarnya disebabkan satu pemicu bersama (common cause).</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492).</em></p>
  </details>

  <details>
  <summary><h3>F. Studi Mini: Penyusunan FTA untuk Retak Patah Baut Flens</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh prinsip Bab 8 pada satu kasus mekanik nyata secara ringkas dari atas ke bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit top event, gerbang AND/OR, basic event, dan rencana verifikasi laboratorium pada baut flens.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus ringkas: baut pengikat flens pipa tekanan patah dua saat start-up setelah perbaikan gasket. Top event: "baut flens M24 posisi #4 patah total saat pengujian tekanan hidrostatik".</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang OR tingkat 1: (a) patah beban lebih tunggal; (b) patah lelah pra-eksisting yang mencapai ukuran kritis; (c) patah getas akibat material/lingkungan (misalnya hydrogen embrittlement).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bedah mini: (1) bangun cabang OR tingkat 1; (2) pecah setiap cabang dengan gerbang AND kebutuhan fisik; (3) hubungkan setiap basic event ke bab uji laboratorium (Bab 10 fraktografi, Bab 11 kimia, Bab 12 metalografi, Bab 13 mekanik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh keluaran: jika SEM menemukan dimple merata tanpa striasi dan uji torsi menunjukkan pengencangan berlebih, maka cabang (a) aktif dan cabang (b) gugur. Latihan: tambahkan satu cabang basic event untuk potensi cacat ulir manufaktur dan tentukan metode verifikasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus integrasi lengkap dari lapangan ke laporan akhir dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebagai landasan langsung Bab 9 (pembentukan dan pemeringkatan hipotesis).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur kerusakan baut sekunder (yang ikut patah karena beban bergeser) sebagai penyebab primer tanpa memeriksa urutan kejadian.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492). Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pembentukan dan Pemeringkatan Hipotesis Mekanisme Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan cara mengubah observasi awal Bab 4–8 menjadi daftar hipotesis bersaing yang dapat diuji dan digugurkan secara objektif di laboratorium.</p>

  <details>
  <summary><h3>A. Merumuskan Hipotesis Alternatif untuk Mencegah Bias Konfirmasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan analis menguji minimal dua atau tiga penjelasan bersaing sejak awal tahap laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pernyataan hipotesis yang spesifik, falsifiable (dapat dibantah), dan terkait mekanisme material nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Hipotesis teknis yang baik memuat: (1) mekanisme utama (misalnya lelah lentur, SCC, overload getas); (2) lokasi inisiasi; (3) faktor pemicu dominan (desain, material, proses, atau operasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur kalimat uji: "Jika hipotesis H_k benar, maka pengujian U_j harus menunjukkan bukti fisik X_kj."</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur generasi hipotesis: (1) daftarkan seluruh mekanisme yang konsisten dengan foto makro Bab 4; (2) sertakan hipotesis desain, manufaktur, dan lingkungan secara berimbang; (3) definisikan bukti pembantah (disconfirming evidence) untuk tiap hipotesis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada poros patah dekat alur pasak, hipotesis bersaing meliputi H1 (lelah akibat konsentrasi tegangan fillet tajam), H2 (lelah akibat beban lentur berlebih/misalignment), dan H3 (cacat metalurgi seperti inklusi memanjang/dekarburisasi permukaan). Latihan: rumuskan tiga hipotesis yang dapat dibantah untuk kasus retaknya impeler pompa bertekanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan psikologi kognitif bias tidak diperdalam; fokus pada mekanisme kendali teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keluaran makro Bab 4, NDT Bab 5–6, dan FTA Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun hipotesis tunggal yang tidak dapat diuji atau hanya menulis "kualitas material rendah" tanpa parameter terukur.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Matriks Keputusan Hipotesis–Bukti (Diagnostic Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kecocokan setiap bukti terhadap hipotesis yang bersaing secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks silang baris-hipotesis vs. kolom-uji untuk melacak dukungan dan kontradiksi secara kuantitatif-kualitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Skala evaluasi matriks: (+) konsisten/mendukung, (0) netral/tidak membedakan, (−) bertentangan/menggugurkan, (?) belum diuji.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan eliminasi: satu tanda (−) dari bukti fisik tervalidasi memiliki bobot lebih besar untuk menggugurkan hipotesis daripada beberapa tanda (+) yang bersifat tidak langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemutakhiran matriks: (1) isi kolom berdasarkan uji yang telah selesai; (2) tandai uji pembeda paling tajam (discriminating test) yang menghasilkan (+) pada satu hipotesis dan (−) pada hipotesis lain; (3) perbarui matriks setiap kali data lab baru masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengamatan striasi SEM memberi tanda (+) pada lelah dan (−) pada patah beban lebih tunggal; uji kekerasan yang memenuhi spesifikasi memberi tanda (−) pada hipotesis salah perlakuan panas. Latihan: susun matriks 3 hipotesis × 5 pengujian untuk sebuah pegas suspensi yang patah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan pembobotan probabilitas Bayesian formal karena jumlah data sampel tunggal biasanya terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat kerja hidup selama pelaksanaan Bab 10 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bukti yang bertentangan (−) karena sudah terlanjur condong ke hipotesis favorit.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Memilih Uji Pembeda Paling Efisien untuk Sampel Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan pengujian agar informasi tertinggi diperoleh sebelum sampel habis terpakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan prioritas uji laboratorium berdasarkan daya beda, sifat merusak, dan biaya/waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Daya beda tinggi: uji yang langsung memisahkan dua hipotesis bersaing. Urutan ideal selalu mendahulukan uji non-destruktif dan permukaan (stereomikroskop, PT/MT, SEM-EDS) sebelum pemotongan metalografi atau uji tarik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: pilih uji U_j dengan rasio (daya beda / risiko kerusakan bukti) tertinggi terlebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penjadwalan: (1) kelompokkan hipotesis menjadi pasangan yang bersaing; (2) identifikasi bukti unik pembeda; (3) masukkan ke jadwal berurutan dan sisakan cadangan sampel untuk uji ulang bila hasil awal ambigu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membedakan patah getas akibat baja terlalu keras vs. suhu kerja terlalu rendah, uji kekerasan Rockwell cepat pada sisi komponen (minim merusak) langsung memberi petunjuk kuat sebelum memotong spesimen impak Charpy. Latihan: urutkan lima pengujian (OES, SEM, Rockwell, Charpy, metalografi) berdasarkan urutan paling aman bagi sampel kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pertimbangan biaya komersial laboratorium berada di luar ruang lingkup teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan kembali matriks pengujian Bab 3E sebelum masuk ke analisis mikro Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji tarik atau OES paling awal yang menghancurkan bagian penampang retak.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>D. Menangani Mekanisme Kegagalan Ganda dan Berurutan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa banyak kegagalan nyata melibatkan lebih dari satu mekanisme yang bekerja bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan mekanisme inisiasi, mekanisme propagasi, dan mekanisme patah akhir pada komponen yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai mekanisme umum: pitting korosi → inisiasi lelah (corrosion-fatigue) → patah akhir ulet (overload); atau retak las dingin → pertumbuhan subkritis → patah getas cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi urutan mekanisme: M_1 (inisiasi) → M_2 (propagasi) → M_3 (final fracture), dengan tiap tahap diverifikasi di zona berbeda pada permukaan patah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan zona: (1) bagi permukaan patah ke tiga wilayah (origin, mid-propagation, final zone); (2) periksa masing-masing dengan stereomikroskop/SEM; (3) rangkai kronologi mekanisme berdasarkan kesinambungan tanda fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bilah kipas baja tahan karat ditemukan pit korosi di origin (M_1), striasi lelah di wilayah tengah sepanjang 12 mm (M_2), dan dimple memanjang di zona patah akhir (M_3). Latihan: rangkai skema M_1 → M_2 → M_3 yang masuk akal untuk pipa baja terpapar H2S yang akhirnya pecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan laju pertumbuhan retak multi-sumbu numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan strategi pemilihan lokasi pengamatan SEM di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya mekanisme final fracture (overload) dan mengabaikan mekanisme inisiasi/propagasi yang jauh lebih penting untuk pencegahan.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Titik Tahan (Hold Point) Revisi Hipotesis Sebelum Uji Destruktif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan evaluasi tim singkat sebelum spesimen utama dipotong atau dihancurkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh bukti permukaan telah terekam dan tidak ada pertanyaan makro yang tertinggal.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa hold point: (1) foto makro beresolusi tinggi dan skala sudah tersimpan; (2) hasil NDT permukaan sudah dipetakan; (3) sampel deposit T0 untuk analisis kimia sudah diamankan; (4) citra SEM di origin sudah diambil jika permukaan masih bersih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persetujuan pemotongan hanya diberikan setelah keempat item bernilai "Selesai" atau ada justifikasi tertulis jika salah satu tidak dapat dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur review: (1) tinjau matriks hipotesis saat ini; (2) tandai garis potong pada foto cetak komponen; (3) pastikan pemotongan juga menghasilkan potongan pembanding bulk (sampel B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat review hold point ditemukan bahwa belum ada foto tepi luar dekat origin; pemotongan ditunda satu jam untuk merekam goresan perakitan yang ternyata penting sebagai bukti inisiasi. Latihan: buat daftar periksa hold point 6 butir untuk sampel sambungan las bejana tekan sebelum dipotong menjadi spesimen metalografi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sistem otorisasi mutu ISO/IEC 17025 internal laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang penutup fase hipotesis sebelum memasuki fraktografi mendalam Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pemotongan destruktif saat permukaan patah belum difoto atau deposit korosi belum diambil.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Fraktografi Makro dan Mikro: Dari Pola Makroskopis ke SEM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode utama pemeriksaan permukaan patah menggunakan Scanning Electron Microscope (SEM) untuk memastikan mekanisme mikroskopis di zona inisiasi, propagasi, dan patah akhir.</p>

  <details>
  <summary><h3>A. Prinsip Kerja SEM dan Pemilihan Detektor SE vs. BSE</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan informasi topografi dan kontras komposisi pada permukaan patah yang kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih tegangan akselerasi, jarak kerja, serta detektor Secondary Electron (SE) atau Backscattered Electron (BSE).</p>
  <h4>Poin bahasan</h4>
  <p>Detektor SE menonjolkan topografi tajam (ideal untuk dimple, cleavage facet, dan striasi lelah). Detektor BSE menghasilkan kontras nomor atom Z (area unsur berat tampak lebih terang, ideal untuk menemukan inklusi non-logam, fase kedua, atau kontaminasi lokal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter khas SEM logam: tegangan akselerasi 15–20 kV untuk keseimbangan resolusi dan eksitasi sinar-X EDS; working distance disesuaikan kebutuhan depth of field dan posisi detektor EDS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyiapan: (1) pastikan sampel kering, bersih dari minyak, dan konduktif; (2) untuk sampel polimer/oksida isolator, gunakan mode low-vacuum atau pelapisan tipis karbon/emas sesuai kebutuhan EDS; (3) mulai pemindaian pada perbesaran rendah (20×–50×) untuk mencocokkan lokasi dengan foto stereomikroskop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan mengalihkan detektor dari SE ke BSE pada titik asal retak poros baja, partikel inklusi oksida gelap tampak jelas kontrasnya terhadap matriks baja terang dan dapat langsung diarahkan ke analisis EDS. Latihan: jelaskan kapan analis harus beralih dari mode SE ke BSE saat memeriksa permukaan patah yang mengandung endapan korosi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail fisika lensa elektron maupun teknik mikroskopi transmisi (TEM).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kelanjutan langsung stereomikroskop Bab 4 dan berdampingan dengan EDS Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengamati sampel yang masih basah atau berminyak di bilik vakum tinggi sehingga mengganggu resolusi dan mengontaminasi kolom SEM.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>B. Fitur Mikroskopis Patah Ulet (Microvoid Coalescence / Dimples)</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi beban lebih ulet dan membaca arah gaya lokal dari kemiringan dimple.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan equiaxed dimples, shear dimples, dan tearing dimples pada logam rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Dimple terbentuk oleh nukleasi, pertumbuhan, dan penggabungan rongga mikro (microvoids) di sekitar inklusi atau partikel fase kedua. Equiaxed dimple menandakan tegangan tarik murni; elongated/parabolic dimple menandakan geser atau robek (mode II/III).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan berpasangan akibat geser, arah bukaan parabola dimple saling berlawanan arah antara dua belahan patah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur baca: (1) identifikasi keseragaman ukuran dan bentuk dimple di zona tengah vs. tepi shear lip; (2) perhatikan keberadaan partikel inklusi di dasar dimple (indikator kebersihan baja); (3) cocokkan arah parabola dengan orientasi gaya makro.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: zona patah akhir pelat baja menunjukkan equiaxed dimple halus berukuran 2–5 μm di bagian tengah dan elongated dimple terarah di tepi shear lip, memastikan daktilitas material baik dan patah akhir disebabkan beban lebih. Latihan: bedakan interpretasi pembebanan dari tiga pola bentuk dimple (bulat simetris, parabola searah, dan sangat dangkal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan numerik pertumbuhan rongga Gurson-Tvergaard-Needleman.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan kontras untuk membedakan zona overload dari zona lelah dan getas pada subbab 10C–10D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan patah ulet akibat kegagalan desain hanya karena melihat dimple di zona final fracture tanpa memeriksa origin.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>C. Fitur Mikroskopis Patah Getas: Cleavage dan Intergranular</h3></summary>
  <p><strong>Catatan:</strong> Membedakan patah transgranular pembelahan dari pemisahan batas butir yang dipicu penggetasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi river patterns, cleavage facets, serta permukaan halus berfaset batas butir (rock-candy).</p>
  <h4>Poin bahasan</h4>
  <p>Transgranular cleavage: permukaan berfaset datar melintasi butir disertai pola sungai (river patterns) yang menyatu searah rambat retak. Intergranular fracture: retak merambat sepanjang batas butir sehingga tampak bentuk polihedral tiga dimensi seperti gula batu (rock-candy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemicu umum intergranular: temper embrittlement, hydrogen embrittlement, stress corrosion cracking (SCC), liquid metal embrittlement, atau presipitasi karbida batas butir (sensitisasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diferensiasi: (1) periksa perbesaran 500×–2.000× di dekat origin; (2) cari apakah faset mengikuti batas butir polihedral atau memotong butir dengan langkah sungai; (3) jika intergranular, rencanakan metalografi etsa batas butir (Bab 12) dan analisis kimia batas/deposit (Bab 11/15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baut baja kekuatan tinggi berlapis seng yang patah tertunda menunjukkan permukaan intergranular bersih dengan retak rambut sekunder sepanjang batas butir (crow feet/hairline marks), mengarah kuat ke hydrogen embrittlement. Latihan: susun daftar uji lanjutan bila SEM menemukan pola intergranular murni pada baja tahan karat austenitik.</p>
  <h4>Batas Cakupan</h4>
  <p>Konfirmasi segresi unsur penggetas tingkat atom memerlukan teknik khusus seperti Auger Electron Spectroscopy di luar lingkup rutin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pengujian kimia (Bab 11), metalografi (Bab 12), dan analisis lingkungan (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira faset halus akibat keausan gesek pasca-patah sebagai cleavage facet sejati.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>D. Identifikasi Striasi Lelah dan Estimasi Kasar Laju Rambat Retak</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi mekanisme lelah secara definitif dan memperkirakan jumlah siklus propagasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan striasi lelah sejati dari pola tiruan serta menghitung hubungan spasi striasi terhadap da/dN.</p>
  <h4>Poin bahasan</h4>
  <p>Striasi lelah adalah garis mikroskopis sejajar yang umumnya mewakili satu siklus pembebanan pada logam ulet/sedang. Arah rambat retak lokal tegak lurus terhadap garis striasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi orde besar laju rambat: da/dN ≈ s_striasi (μm/siklus) pada rezim Paris; nilai bervariasi terhadap panjang retak a dan rentang faktor intensitas tegangan ΔK.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengukuran: (1) pastikan garis teratur, tidak saling memotong tajam seperti pearlite lamellae atau slip bands; (2) ukur jarak rata-rata melintasi 10–20 striasi pada lokasi berjarak diketahui dari origin; (3) dokumentasikan perbesaran dan skala secara presisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 10 interval antar-striasi (11 puncak garis berturutan) berjarak total 4,0 μm pada zona pertengahan retak, spasi per siklus s = 4,0 / 10 = 0,4 μm/siklus; ini konsisten dengan laju rambat lelah tahap II. Jika dihitung di beberapa jarak dari origin, analis dapat memperkirakan orde jumlah siklus propagasi. Latihan: jelaskan mengapa estimasi jumlah siklus total dari striasi tidak selalu sama dengan total jam operasi komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak semua logam (terutama baja sangat keras dan besi cor) selalu memperlihatkan striasi yang jelas di SEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda makro beach marks (Bab 4) dengan mekanika retak lelah (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah komponen bukan gagal lelah semata-mata karena striasi tidak ditemukan pada sampel baja keras atau sampel yang tergesek.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>E. Artefak Permukaan Patah: Rubbing, Smearing, dan Oksidasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan interpretasi akibat kerusakan mekanis atau kimia setelah permukaan patah terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali area rata tergesek, pengolesan logam (smearing), dan kerak oksida yang menutupi fitur asli.</p>
  <h4>Poin bahasan</h4>
  <p>Pada komponen berbeban bolak-balik (seperti lelah lentur atau torsi), kedua belahan retak saling menumbuk sehingga zona awal menjadi halus mengkilap dan kehilangan striasi. Demikian pula oksidasi pasca-kegagalan menutup detail mikro.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan evaluasi: cari kantong tersembunyi (recessed pockets) atau tepi retak sekunder yang tidak tergesek untuk masih menemukan bukti mikroskopis asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi: (1) catat lokasi zona tergesek pada peta SEM; (2) jangan menilai zona datar tergosok sebagai cleavage getas; (3) gunakan perbesaran bertahap untuk memisahkan kerak oksida pecah (mud-crack pattern) dari struktur logam dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pola retakan seperti lumpur kering (mud-crack) pada permukaan pipa panas adalah karakteristik kerak oksida atau deposit yang retak, bukan retak getas logam dasar. Latihan: uraikan langkah verifikasi bila 80% zona origin sudah tergesek akibat siklus penutupan retak.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik rekonstruksi fraktur digital tingkat lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin validitas bukti sebelum diteruskan ke verifikasi matriks hipotesis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur pola retakan kerak oksida sebagai indikasi patah getas atau melaporkan smearing sebagai fatigue striations.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>F. Pemetaan Lokasi Origin dan Dokumentasi Peta Citra SEM</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rangkaian citra yang dapat ditelusuri dari skala milimeter hingga mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan piramida foto SEM (low → medium → high mag) dengan kotak penunjuk area pada setiap tingkat perbesaran.</p>
  <h4>Poin bahasan</h4>
  <p>Standar dokumentasi: setiap gambar SEM menyertakan informasi detektor (SE/BSE), tegangan (kV), perbesaran, scale bar, dan posisi relatif terhadap tepi komponen atau datum peta retak Bab 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Piramida gambar tiga tingkat minimum: T1 (50×–100× konteks origin), T2 (300×–800× transisi mekanisme), T3 (1.500×–5.000× fitur penentu seperti striasi, dimple, atau retak batas butir).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perekaman: (1) gambar kotak penanda zona pada citra T1 untuk lokasi T2; (2) pastikan fokus tajam dan kontras tidak terpotong (clipping); (3) beri nama berkas yang mencantumkan ID sampel, zona, dan perbesaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seri citra terpadu menunjukkan asal retak di sudut tajam alur pasak (T1, 50×), beberapa garis ratchet dan pita awal (T2, 300×), serta striasi jelas berjarak sekitar 0,3 μm (T3, 2.500×). Latihan: rancang daftar keterangan gambar (caption) teknis lengkap untuk tiga citra piramida SEM.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengarsipan gambar laboratorium jangka panjang mengikuti prosedur mutu institusi masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi utama saat menyusun bagian bukti laporan teknis di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan satu foto perbesaran 5.000× yang terisolasi tanpa foto konteks sehingga pembaca tidak tahu di mana lokasi foto tersebut.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Analisis Kimia Lokal dan Bulk dalam Investigasi Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan strategi pemilihan teknik analisis kimia untuk memverifikasi kesesuaian paduan logam, komposisi inklusi mikro, dan kontaminan lokal tanpa membuang sampel secara prematur.</p>

  <details>
  <summary><h3>A. Verifikasi Komposisi Bulk dengan OES dan XRF</h3></summary>
  <p><strong>Catatan:</strong> Memastikan material komponen benar-benar sesuai dengan spesifikasi gambar kerja dan MTC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara Optical Emission Spectroscopy (OES) yang lebih akurat untuk unsur ringan (seperti C) dan X-Ray Fluorescence (XRF) yang tak merusak.</p>
  <h4>Poin bahasan</h4>
  <p>OES menguapkan permukaan sampel dengan percikan busur listrik sehingga mampu membaca karbon (C), fosfor (P), dan sulfur (S) secara presisi pada baja. XRF genggam bersifat tak merusak untuk penyortiran cepat (PMI/Positive Material Identification) tetapi umumnya tidak mengukur karbon atau boron secara akurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi evaluasi kesesuaian: Δx_i = x_akt,i − x_spek,i terhadap rentang min–maks standar paduan (misalnya AISI, ASTM, JIS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) lakukan XRF tak merusak terlebih dahulu di permukaan bersih jauh dari zona fraktur; (2) bila verifikasi karbon/unsur ringan diperlukan, jadwalkan OES di sampel bulk (sampel B) setelah tahap NDT dan fraktografi selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen pompa seharusnya menggunakan baja tahan karat 316L (mengandung Mo 2–3%), namun XRF cepat mendeteksi Mo < 0,1% sehingga mengarah ke salah material (mix-up menjadi tipe 304) yang memicu korosi pitting klorida. Latihan: tentukan pilihan antara XRF dan OES untuk memeriksa apakah sebuah baja pegas mengalami kekurangan karbon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode spektrometri massa plasma induktif (ICP-MS) untuk jejak ultrarendah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi verifikasi spesifikasi baseline Bab 2 dan mendukung analisis kegagalan korosi Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai XRF genggam untuk mengklaim kadar karbon baja memenuhi standar grade "L" (rendah karbon ≤ 0,03%).</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis Kimia Lokal dengan SEM-EDS: Kekuatan dan Batasnya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi komposisi elemen mikroskopis pada inklusi, deposit korosi, dan area kontaminasi di permukaan patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara kerja EDS, kedalaman interaksi berkas elektron, serta tumpang tindih puncak spektrum.</p>
  <h4>Poin bahasan</h4>
  <p>Energy-Dispersive X-Ray Spectroscopy (EDS) mendeteksi sinar-X karakteristik unsur dari volume interaksi berorde sekitar 1–3 μm (tergantung kV dan densitas). EDS bersifat semikuantitatif pada permukaan kasar dan memiliki batas kepekaan rendah untuk unsur sangat ringan (Li, Be, B, C, N, O).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya puncak tumpang tindih (peak overlap) umum: misalnya puncak Mo Lα berdekatan dengan S Kα, serta Ti Kα dengan Ba Lα.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengambilan spektrum: (1) ambil spektrum area kontrol (logam dasar bersih) sebagai pembanding; (2) gunakan spot analysis dan elemental mapping di lokasi inklusi/pit; (3) periksa secara manual potensi tumpang tindih puncak sebelum menamai unsur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dasar retak baja tahan karat terdeteksi puncak S/Cl lokal yang signifikan dibanding area logam dasar bersih, memperkuat hipotesis korosi terlokalisasi/SCC. Latihan: jelaskan mengapa persentase berat karbon dari SEM-EDS pada permukaan kasar tidak boleh dipakai untuk menentukan grade baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kuantitatif akurat unsur ringan atau fasa tipis memerlukan WDS, XPS, atau OES di luar rutinitas EDS.</p>
  <h4>Keterkaitan</h4>
  <p>Berdampingan langsung dengan citra SEM Bab 10 dan karakterisasi kerak Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca otomatis hasil semikuantitatif persen berat EDS dari permukaan patah miring seolah-olah sama akuratnya dengan OES.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>C. Identifikasi Fasa Kristal dan Produk Korosi dengan XRD</h3></summary>
  <p><strong>Catatan:</strong> Menentukan senyawa kristal spesifik (bukan sekadar unsur) dalam kerak, endapan, dan lapisan oksida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan oksida besi magnetit (Fe3O4), hematit (Fe2O3), atau sulfida besi (FeS) untuk menelusuri kondisi operasi.</p>
  <h4>Poin bahasan</h4>
  <p>EDS hanya memberi tahu bahwa ada unsur Fe dan O (atau Fe dan S). X-Ray Diffraction (XRD) membaca pola difraksi kristal untuk mengidentifikasi senyawa spesifik seperti Fe3O4 (kondisi reduksi/suhu tinggi) vs. γ-FeOOH (karat basah atmosferik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Bragg sebagai dasar baca puncak: n λ = 2 d sin θ, dengan d jarak antar-bidang kristal dan θ sudut difraksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ringkas: (1) kerok deposit secara hati-hati dari area kritis dengan alat bersih non-kontaminasi; (2) haluskan menjadi serbuk homogen; (3) bandingkan puncak difraktogram terhadap basis data standar kristalografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada XRD sinar-X Cu Kα (λ = 0,154 nm) orde n = 1, puncak difraksi pada sudut θ = 21,5° menghasilkan jarak bidang kristal d = 0,154 / (2 sin 21,5°) ≈ 0,210 nm; pencocokan pola puncak semacam ini mengidentifikasi senyawa spesifik seperti FeS (mackinawite/pyrrhotite) pada kerak pipa minyak yang mengarahkan ke korosi sour/H2S. Latihan: jelaskan perbedaan nilai diagnostik antara mengetahui "ada unsur S" (dari EDS) vs. mengetahui "senyawa CaSO4 atau FeS" (dari XRD).</p>
  <h4>Batas Cakupan</h4>
  <p>Senyawa amorf non-kristalin tidak menghasilkan puncak difraksi tajam pada XRD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan krusial menuju diagnosis lingkungan kimia Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mekanisme korosi hanya dari warna karat merah-cokelat tanpa memeriksa senyawa pembentuknya.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Analisis Material Organik dan Polimer dengan FTIR</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jenis polimer, degradasi oksidasi, atau kontaminan pelumas pada kegagalan non-logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan spektroskopi inframerah (FTIR) untuk membandingkan sampel gagal terhadap referensi polimer murni.</p>
  <h4>Poin bahasan</h4>
  <p>Fourier-Transform Infrared Spectroscopy (FTIR) mendeteksi ikatan kimia gugus fungsi organik (misalnya C=O, O–H, C–H, C–F) melalui serapan radiasi inframerah. Pita karbonil baru sering menandakan degradasi termal atau oksidatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mode ATR (Attenuated Total Reflectance) memungkinkan pengukuran cepat pada permukaan seal, gasket, atau selubung kabel tanpa pelarutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) ukur spektrum sampel gagal di dekat retak dan di area utuh; (2) bandingkan dengan pustaka spektrum standar polimer; (3) cari puncak asing akibat bahan kimia pembersih atau degradasi pelumas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gasket elastomer EPDM yang mengeras dan retak menunjukkan puncak serapan kontaminan hidrokarbon asing, mengonfirmasi ketidakcocokan kimia dengan fluida proses. Latihan: sebutkan dua kasus kegagalan komponen mekanik campuran logam-polimer yang membutuhkan FTIR.</p>
  <h4>Batas Cakupan</h4>
  <p>FTIR tidak digunakan untuk menentukan komposisi paduan logam.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis residu pelumas atau segel polimer sebelum merumuskan akar masalah Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sampel elastomer yang kotor oleh jelaga/debu tanpa pembersihan terkontrol sehingga spektrum terdistorsi.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Uji Kimia Pendukung dan Integrasi Sertifikat Komposisi</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi kecocokan antara seluruh uji kimia (OES, XRF, EDS, XRD) dengan sertifikat material awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan hasil uji kimia aktual terhadap spesifikasi standar untuk mendeteksi deviasi atau pengotor.</p>
  <h4>Poin bahasan</h4>
  <p>Unsur pengotor kritis dalam baja: sulfur (S) dan fosfor (P) tinggi meningkatkan kerentanan retak panas las dan patah getas; hidrogen terlarut memicu hydrogen embrittlement; tembaga/timah berlebih memengaruhi sifat pengerjaan panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format perbandingan: Unsur | Spek Min–Maks (%) | MTC (%) | Uji Aktual (%) | Status (Sesuai/Menyimpang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rekonsiliasi: (1) pastikan laboratorium yang menguji memiliki kalibrasi standar tertelusur; (2) pisahkan ketidakpastian alat dari deviasi proses nyata; (3) bila terdapat penyimpangan kritis, verifikasi apakah berdampak pada struktur mikro Bab 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baja struktural yang memenuhi kandungan karbon dan mangan tetapi memiliki kadar S = 0,065% (melampaui batas 0,035%) menunjukkan banyak inklusi MnS memanjang pada metalografi dan menurunkan ketangguhan impak arah melintang. Latihan: susun tabel rekonsiliasi kimia 5 unsur utama untuk memeriksa apakah poros gagal sesuai dengan baja AISI 4140.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail metode kimia basah klasik atau ekstraksi gas panas penuh untuk H/O/N.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan langsung mengantar pemeriksaan struktur mikro Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kadar unsur jejak (P, S) ketika unsur paduan utama (Cr, Ni, Mo) sudah cocok.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Preparasi dan Evaluasi Metalografi (ASTM E3, E112, E45)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci preparasi spesimen potongan melintang dan evaluasi mikroskopik kuantitatif untuk mengungkap riwayat termal, cacat manufaktur, inklusi, dan jalur retak.</p>

  <details>
  <summary><h3>A. Pemilihan Bidang Potong dan Preparasi Spesimen (ASTM E3)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penampang metalografi memotong tepat fitur kritis tanpa membulatkan tepi (edge rounding).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan tahapan sectioning, mounting, grinding, polishing, dan etsa sesuai panduan ASTM E3.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan preparasi ASTM E3: (1) pemotongan presisi berpendingin; (2) mounting (hot compression atau cold epoxy resin untuk melindungi tepi retak dan oksida); (3) pengamplasan bertingkat (SiC grit kasar ke halus); (4) pemolesan kain abrasif berlian/alumina hingga cermin bebas gores; (5) etsa kimia selektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip penting: periksa kondisi "as-polished" (sebelum etsa) terlebih dahulu untuk mengamati inklusi non-logam, porositas, retak halus, dan lapisan oksida tanpa terganggu batas butir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemotongan kritis: potong tegak lurus terhadap bidang permukaan retak pada lokasi origin, dan tambahkan satu spesimen melintang dari zona bulk (sampel B) sebagai pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memeriksa dekarburisasi permukaan atau kedalaman pengerasan induksi pada gigi roda gigi, gunakan cold mounting dengan pengisi penahan tepi agar profil tepi tetap datar sempurna di mikroskop. Latihan: jelaskan mengapa hot compression mounting bertekanan/bersuhu tinggi tidak disarankan untuk sampel polimer atau baja dengan kerak rapuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan lembar keselamatan kerja reagen etsa asam kuat di laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kualitas gambar mikro untuk subbab 12B–12F.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengamatan as-polished sehingga inklusi kecil terlepas atau tertutup hasil etsa berlebih.</p>
  <p><em>Sumber: ASTM E3 (Standard Guide for Preparation of Metallographic Specimens).</em></p>
  </details>

  <details>
  <summary><h3>B. Pemilihan Reagen Etsa dan Identifikasi Fasa Mikro</h3></summary>
  <p><strong>Catatan:</strong> Menampakkan batas butir, struktur fasa, dan perubahan perlakuan panas secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih reagen etsa yang cocok untuk baja karbon, baja tahan karat, aluminium, maupun paduan tembaga.</p>
  <h4>Poin bahasan</h4>
  <p>Reagen etsa umum: Nital (2%–5% HNO3 dalam etanol) untuk ferit/perlit/martensit baja karbon; Picral (asam pikrat dalam etanol) untuk detail sementit/karbida; Glyceregia atau etsa elektrolitik oksalat untuk baja tahan karat austenitik; reagen Keller untuk paduan aluminium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keamanan: etsa kimia wajib dilakukan di dalam lemari asam (fume hood) dengan pelindung mata/wajah dan pembuangan limbah sesuai regulasi B3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur etsa: (1) uji waktu etsa singkat secara bertahap (misalnya 3–10 detik untuk Nital 2%); (2) bilas segera dengan etanol/air dan keringkan dengan udara hangat agar tidak timbul noda air; (3) ulangi bila kurang jelas (under-etched) dan poles ulang bila over-etched.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: etsa elektrolitik asam oksalat pada baja tahan karat 304 memperlihatkan pola parit ("ditch structure") sepanjang batas butir yang mengonfirmasi sensitisasi presipitasi karbida kromium (penyebab korosi intergranular). Latihan: tentukan reagen etsa awal untuk tiga sampel: baja SA-516, pipa SS 316L, dan poros aluminium 6061.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan asam kuat seperti HF memerlukan pelatihan keselamatan khusus di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pengukuran ukuran butir (12C) dan evaluasi HAZ/cacat las (12E).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Nital 2% pada baja tahan karat austenitik dan menyimpulkan struktur tidak memiliki batas butir.</p>
  <p><em>Sumber: ASTM E3 (preparasi & etsa metalografi); ASM Handbook Volume 11 (2021).</em></p>
  </details>

  <details>
  <summary><h3>C. Pengukuran Ukuran Butir Rata-Rata (ASTM E112)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ukuran butir secara terstandar untuk menilai potensi overheating atau ketangguhan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan nomor ukuran butir ASTM G melalui metode perbandingan atau metode intersep Heyn.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan ASTM E112: N_A = 2^(G − 1), dengan N_A jumlah butir per inci persegi pada perbesaran 100×. Nilai G lebih besar berarti butir lebih halus (misalnya G = 10 sangat halus; G = 2 kasar).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak mekanik (hubungan Hall-Petch): butir lebih halus umumnya meningkatkan kekuatan luluh sekaligus memperbaiki ketangguhan patah dan ketahanan lelah pada baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dasar: (1) pilih minimal 3–5 bidang pandang representatif pada spesimen teretsa jelas; (2) ukur garis potong/intersep batas butir pada perbesaran diketahui; (3) laporkan nilai G rata-rata beserta ketidakpastian/sebarannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila baja tempa yang seharusnya berbutir halus G = 8 (N_A = 2^(8−1) = 128 butir/in² pada 100×) justru menunjukkan G = 2 (N_A = 2^(2−1) = 2 butir/in² pada 100×), penurunan kerapatan butir yang drastis ini mengindikasikan overheating saat pemanasan tempa atau perlakuan panas. Latihan: hitung jumlah butir per inci persegi pada 100× untuk nilai G = 5 dan G = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi ukuran butir terbesar lokal (ALA grain size) mengacu pada ASTM E930.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur mikro dengan hasil uji tarik/impak Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan visual dua foto dengan perbesaran berbeda tanpa kalibrasi skala ASTM E112.</p>
  <p><em>Sumber: ASTM E112 (Standard Test Methods for Determining Average Grain Size); ASTM E930 (ALA grain size).</em></p>
  </details>

  <details>
  <summary><h3>D. Evaluasi Kebersihan Baja dan Kandungan Inklusi (ASTM E45)</h3></summary>
  <p><strong>Catatan:</strong> Menilai ukuran, bentuk, dan distribusi inklusi non-logam yang sering memicu retak lelah atau lamellar tearing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan tipe inklusi (sulfida, alumina, silikat, oksida globular) pada kondisi belum dietsa.</p>
  <h4>Poin bahasan</h4>
  <p>Empat tipe inklusi ASTM E45: Tipe A (sulfida, memanjang lunak), Tipe B (alumina, rangkaian diskontinyu), Tipe C (silikat, memanjang plastis), dan Tipe D (oksida globular). Masing-masing dinilai untuk seri tipis (thin) dan tebal (heavy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan selalu dilakukan pada kondisi as-polished (100×) agar batas inklusi tidak terdistorsi oleh etsa asam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) pindai sampel penampang sejajar arah pengerolan/tempa; (2) catat tingkat keparahan inklusi terburuk dan bandingkan dengan sampel pembanding; (3) konfirmasi komposisi inklusi pemicu retak di asal patah dengan SEM-EDS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros baja bantalan yang retak dini memperlihatkan rangkaian inklusi oksida Tipe B tepat di bawah jalur kontak beban Hertzian; kombinasi metalografi dan EDS mengonfirmasi inklusi alumina getas sebagai pemrakarsa retak. Latihan: jelaskan mengapa arah penampang longitudinal wajib dipakai saat mengevaluasi inklusi Tipe A (MnS).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar batas keberterimaan tingkat inklusi ditetapkan oleh spesifikasi material pelanggan atau standar produk.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan fraktografi inklusi BSE-EDS di Bab 10–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memotong penampang melintang tegak lurus arah pengerolan sehingga bentuk memanjang inklusi tidak terlihat.</p>
  <p><em>Sumber: ASTM E45 (Standard Test Methods for Determining the Inclusion Content of Steel).</em></p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan Jalur Retak Sekunder dan Zona Terpengaruh Panas (HAZ)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur rambat retak transgranular vs. intergranular serta cacat las atau perlakuan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi percabangan retak sekunder, struktur mikro di sekitar las, serta lapisan keras/dekarburisasi permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri diagnostik penampang retak: retak transgranular lurus (umumnya lelah/cleavage), retak intergranular bercabang halus (umumnya SCC/sensitisasi/HIC), serta retak tumpul berisi oksida tebal (korosi-lelah atau oksidasi suhu tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi HAZ dan cacat permukaan: ukur ketebalan lapisan dekarburisasi (hilangnya karbon permukaan yang menurunkan ketahanan lelah), kedalaman case hardening, atau adanya martensit tak ditemper di HAZ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: (1) ikuti jalur retak sekunder dari permukaan luar hingga ujung retak (crack tip); (2) catat apakah retak bercabang dan mengikuti batas butir; (3) dokumentasikan peralihan struktur dari logam las → HAZ → logam induk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pipa baja tahan karat ditemukan retak bercabang halus seperti petir yang memotong batas butir dan berawal dari permukaan dalam; pola transgranular bercabang di daerah klorida menguatkan diagnosis chloride stress corrosion cracking (Cl-SCC). Latihan: bandingkan ciri ujung retak sekunder pada patah lelah murni vs. SCC.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian mekanik lokal pada HAZ dibahas menggunakan mikrohardness Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung kuat antara bukti fraktografi Bab 10 dan pengujian kekerasan profil Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan retak sekunder kecil di sekitar retak utama padahal ujung retaknya masih utuh dan bebas gesekan.</p>
  <p><em>Sumber: ASTM E3 (preparasi metalografi); ASM Handbook Volume 11 (2021), DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>F. Pengukuran Fraksi Fasa (ASTM E562) dan Deteksi Degradasi Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi perubahan fasa akibat suhu layanan tinggi atau perlakuan panas tidak tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode hitung titik manual (point count) dan mengenali sferoidisasi, grafitisasi, atau fasa sigma.</p>
  <h4>Poin bahasan</h4>
  <p>Degradasi termal umum baja karbon/paduan: sferoidisasi perlit menjadi karbida bulat (menurunkan kekuatan), pertumbuhan butir, atau presipitasi fasa rapuh sigma pada baja tahan karat dupleks/austenitik pada eksposur termal lama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi fraksi volume metode titik ASTM E562: V_V ≈ P_P = P_α / P_total, dengan P_α jumlah titik kisi yang jatuh di fasa α dan P_total jumlah total titik kisi uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kuantifikasi: (1) terapkan kisi uji teratur di atas beberapa bidang pandang metalografi acak; (2) hitung titik pada fasa target (misalnya ferit vs. austenit pada baja dupleks); (3) laporkan rata-rata dan interval kepercayaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pengujian hitung titik kisi 25 titik di 10 bidang pandang (P_total = 250 titik), bila 110 titik jatuh pada fasa ferit (P_α = 110), estimasi fraksi volume ferit V_V ≈ 110/250 = 44%; metode yang sama membantu membandingkan rasio fasa normal vs. perlit ter-sferoidisasi di sisi api tabung boiler. Latihan: bila kisi 25 titik digunakan pada 10 bidang pandang dan rata-rata 11 titik jatuh pada ferit, hitung estimasi fraksi volume ferit (%) pada sampel.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis citra digital otomatis dapat dipakai bila sudah terkalibrasi dan diverifikasi terhadap metode manual ASTM E562.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan bukti perubahan struktur mikro yang menjelaskan penurunan sifat mekanik di Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai rasio ferit/austenit baja dupleks hanya dari satu foto tunggal secara taksiran visual.</p>
  <p><em>Sumber: ASTM E562 (Standard Test Method for Determining Volume Fraction by Systematic Manual Point Count).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pengujian Mekanik Destruktif: Tarik, Kekerasan, dan Impak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan prosedur pengujian mekanik standar untuk memverifikasi apakah komponen gagal memiliki sifat kekuatan, kekerasan, dan ketangguhan sesuai spesifikasi.</p>

  <details>
  <summary><h3>A. Pengujian Tarik Uniaksial (ASTM E8 / E8M & ISO 6892-1)</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh parameter kekuatan luluh, kekuatan tarik, dan keuletan material dari sampel bulk atau pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan spesimen standar atau subsize serta menafsirkan kurva tegangan-regangan rekayasa.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter keluaran utama: yield strength (S_y, offset 0,2%), ultimate tensile strength (S_u), persentase perpanjangan (%EL), dan pengurangan luas penampang (%RA).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tegangan dan regangan rekayasa: σ = F / A_0; ε = (L − L_0) / L_0. Pengurangan luas: %RA = [(A_0 − A_f) / A_0] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur investigasi: (1) ambil spesimen tarik dari zona jauh retak (sampel B) sejajar arah layanan/orientasi spesifikasi; (2) pakai spesimen subsize E8 bila dimensi terbatas dan catat rasio panjang ukur; (3) bandingkan langsung terhadap nilai minimum standar dan MTC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada spesimen tarik berdiameter awal d_0 = 10,0 mm (A_0 = π × 10²/4 ≈ 78,54 mm²), beban offset 0,2% sebesar F = 48 kN menghasilkan kekuatan luluh σ_y = 48.000 / 78,54 ≈ 611 MPa; jika baut grade tertentu mensyaratkan S_u ≥ 830 MPa namun aktual hanya 640 MPa dengan %EL tinggi, ini mengonfirmasi kesalahan perlakuan panas (terlalu lunak). Latihan: hitung tegangan luluh rekayasa bila gaya offset 0,2% sebesar 48 kN bekerja pada spesimen berdiameter awal 10,0 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat dilakukan langsung pada area tepat di permukaan patah yang sudah terdeformasi plastis berat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti metalografi Bab 12 dan menjadi dasar evaluasi batas beban desain Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil spesimen tarik melintang terhadap arah serat padahal spesifikasi standar hanya berlaku untuk arah longitudinal.</p>
  <p><em>Sumber: ASTM E8/E8M & ISO 6892-1 (pengujian tarik material logam).</em></p>
  </details>

  <details>
  <summary><h3>B. Pengujian Kekerasan Makro: Rockwell (ASTM E18) dan Brinell (ASTM E10)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketahanan material terhadap indentasi untuk memverifikasi kesuksesan perlakuan panas secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih skala kekerasan yang tepat (HRC, HRB, HBW) dan menghindari efek tepi maupun ketebalan minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Brinell (ASTM E10) menggunakan bola berdiameter besar sehingga ideal untuk material heterogen/berbutir kasar seperti besi cor atau tempa besar. Rockwell (ASTM E18) cepat dan praktis untuk komponen baja perlakuan panas (HRC) maupun logam lunak (HRB).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi perkiraan (hanya untuk baja karbon/paduan rendah sebagai panduan kasar, bukan substitusi uji tarik resmi): S_u (MPa) ≈ 3,45 × HBW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kontrol mutu: (1) verifikasi blok kalibrasi standar sebelum pengujian; (2) pastikan permukaan datar, paralel, dan bebas kerak/dekarburisasi; (3) jaga jarak pusat antar-indentasi serta jarak ke tepi sesuai standar agar hasil tidak bias.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batang transmisi berbahan baja karbon-paduan dengan spesifikasi 28–32 HRC terukur rata-rata 44 HRC di seluruh penampang sehingga sangat rentan patah getas; sebagai skrining cepat HBW pada baja rendah-menengah, bacaan 220 HBW mengestimasi S_u ≈ 3,45 × 220 ≈ 759 MPa (bukan pengganti uji tarik resmi). Latihan: sebutkan alasan mengapa pengujian HBW tidak cocok untuk pelat baja tipis setebal 1,5 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi kekerasan lintas skala (misalnya HRC ke HBW) mengacu pada tabel ASTM E140 dan bersifat aproksimatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan skrining cepat yang melengkapi pemetaan mikrohardness Bab 13C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji Rockwell langsung pada permukaan silinder poros kecil tanpa koreksi kelengkungan atau tanpa meratakan dudukan.</p>
  <p><em>Sumber: ASTM E18 (Rockwell), ASTM E10 (Brinell), dan ASTM E140 (tabel konversi kekerasan logam).</em></p>
  </details>

  <details>
  <summary><h3>C. Pemetaan Mikrohardness Vickers/Knoop (ASTM E384)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur gradien kekerasan lokal pada zona tipis seperti HAZ las, lapisan pengerasan, atau tepi retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kurva profil kekerasan terhadap kedalaman atau lintasan melintang sambungan las.</p>
  <h4>Poin bahasan</h4>
  <p>ASTM E384 menggunakan beban uji sangat kecil (umumnya 10 gf hingga 1.000 gf) dengan jejak piramida Vickers (HV) atau Knoop (HK). Beban kecil memungkinkan pengukuran beberapa puluh mikrometer dari tepi permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aplikasi kunci investigasi: menentukan effective case depth (kedalaman pengerasan efektif, misalnya hingga 50 HRC ≈ 513 HV), memeriksa white layer akibat gerinda, dan mendeteksi puncak keras HAZ yang rawan retak hidrogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lintasan (traverse): (1) poles sampel metalografi bebas gores; (2) tentukan jarak antar-titik minimal 2,5–3 kali panjang diagonal jejak; (3) buat grafik HV terhadap jarak (mm) dari tepi atau garis fusi las.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: profil mikrohardness melintang las pipa menunjukkan logam induk 165 HV, logam las 195 HV, dan puncak lokal di CGHAZ mencapai 410 HV; kekerasan tinggi ini membuktikan pendinginan terlalu cepat tanpa preheat memadai. Latihan: jelaskan keunggulan indentor Knoop dibanding Vickers saat mengukur lapisan nitridasi tipis.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila beban terlalu rendah (<100 gf), ukuran indentasi sangat sensitif terhadap preparasi permukaan dan ketidakpastian optik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pengamatan visual HAZ Bab 12E dengan batas kerentanan retak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang jarak titik uji terlalu rapat sehingga zona deformasi plastis antar-jejak saling memengaruhi dan menaikkan nilai HV palsu.</p>
  <p><em>Sumber: ASTM E384 (Standard Test Method for Microindentation Hardness of Materials).</em></p>
  </details>

  <details>
  <summary><h3>D. Uji Impak Charpy V-Notch (ASTM E23) dan Suhu Transisi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ketangguhan impak material pada laju regangan tinggi dan variasi suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur energi serap patahan (Joule) dan mengidentifikasi suhu transisi ulet-ke-getas (DBTT).</p>
  <h4>Poin bahasan</h4>
  <p>Uji Charpy mengukur energi yang diserap spesimen bertakik V saat dihantam pendulum pada suhu tertentu. Pada baja feritik, penurunan suhu memicu perubahan tajam dari patah ulet (energi tinggi) ke patah getas (energi rendah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga metrik ASTM E23: energi terserap (J), persentase permukaan patah berserat/shear (% shear), dan ekspansi lateral (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur investigasi: (1) uji minimal tiga spesimen pada suhu layanan saat kegagalan; (2) bila memungkinkan, buat kurva transisi pada rentang suhu (misalnya −40 °C hingga +40 °C); (3) periksa kesesuaian orientasi takik terhadap arah pengerolan (L-T vs. T-L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baja pelat tangki penyimpanan yang beroperasi pada 0 °C mencatat energi Charpy rata-rata hanya 9 J (seharusnya ≥ 27 J), mengonfirmasi ketangguhan impak sangat rendah saat terpapar beban kejut ringan. Latihan: mengapa pengujian Charpy wajib dilakukan pada suhu kerja insiden alih-alih hanya pada suhu ruang 23 °C?</p>
  <h4>Batas Cakupan</h4>
  <p>Energi Charpy tidak dapat langsung dimasukkan ke persamaan mekanika retak linear-elastis untuk menghitung ukuran retak kritis tanpa korelasi khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke ketangguhan patah kuantitatif (K_IC/J) di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai spesimen subsize tanpa mencatat bahwa nilai energi serap tidak sebanding langsung secara linear dengan spesimen penuh 10×10 mm.</p>
  <p><em>Sumber: ASTM E23 (Standard Test Methods for Notched Bar Impact Testing of Metallic Materials).</em></p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi Uji Mekanik dengan Anisotropi dan Arah Pengerolan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil uji mekanik tidak disalahartikan akibat arah potong spesimen atau kondisi termal lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi perbedaan kekuatan dan ketangguhan arah memanjang (L) vs. melintang (T) serta arah tebal (S).</p>
  <h4>Poin bahasan</h4>
  <p>Produk tempa dan pelat canai memiliki anisotropi sifat mekanik karena orientasi butir dan inklusi memanjang. Ketangguhan impak dan daktilitas pada arah pendek-melintang (through-thickness/S) biasanya paling rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kehati-hatian: jangan membandingkan nilai uji tarik arah melintang langsung terhadap persyaratan arah memanjang tanpa verifikasi standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur validasi data: (1) catat orientasi potong tiap spesimen relatif terhadap geometri asli; (2) bandingkan hasil minimal dua spesimen bila ukuran material cukup; (3) periksa apakah nilai rendah berasal dari cacat mikro lokal (porositas/inklusi) di penampang uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel tarik dari pelat tebal 60 mm mengalami kegagalan awal di arah Z (melintang tebal) dengan %RA hanya 8% akibat lamellar tearing dari pita inklusi MnS, padahal arah L memenuhi standar. Latihan: uraikan dampak pemilihan arah potong spesimen terhadap interpretasi kegagalan sambungan las T-joint.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian mekanik multi-aksial khusus berada di luar lingkup rutin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data sifat material valid untuk verifikasi desain dan mekanika patah Bab 14 & 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu lot baja gagal spesifikasi hanya dari satu nilai uji yang diambil dari zona retak sekunder tak terdeteksi.</p>
  <p><em>Sumber: ASTM E8/E8M & ASTM E23; ASM Handbook Volume 11 (2021).</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Evaluasi Ketangguhan Patah, Lelah, dan Mulur pada Sampel Gagal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan parameter mekanika retak kuantitatif untuk mengevaluasi ukuran cacat kritis, laju rambat lelah, dan umur sisa akibat beban siklik maupun suhu tinggi.</p>

  <details>
  <summary><h3>A. Konsep Faktor Intensitas Tegangan (K) dan Ketangguhan Patah (K_IC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapan suatu retak atau cacat terdeteksi akan merambat cepat secara katastropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan persamaan linear-elastis K_I terhadap tegangan nominal, ukuran retak, dan faktor geometri.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor intensitas tegangan mode I (bukaan tarik): K_I = Y · σ · √(π a), dengan Y faktor geometri tak berdimensi, σ tegangan nominal terapan (MPa), dan a panjang retak (untuk retak tepi) atau setengah panjang retak (untuk retak dalam, dalam meter).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi patah getas tidak stabil: K_I ≥ K_IC (diukur melalui standar ASTM E399 pada kondisi regangan bidang). Untuk material sangat ulet, gunakan pendekatan elasto-plastis J-integral (ASTM E1820).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi kritis: (1) ukur kedalaman retak pra-eksisting a_c dari foto fraktografi Bab 4/10; (2) tentukan Y sesuai tabel geometri standar; (3) bandingkan K_I yang dihasilkan terhadap K_IC tipikal material.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat baja memiliki K_IC = 55 MPa√m, tegangan kerja σ = 250 MPa, dan retak tepi Y = 1,12. Panjang retak kritis a_c = (1/π) · [K_IC / (Y σ)]² = (1/π) · [55 / (1,12 × 250)]² ≈ 0,0123 m (12,3 mm). Latihan: hitung panjang retak kritis jika tegangan kerja naik menjadi 350 MPa pada material yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan K_IC hanya valid bila zona plastis di ujung retak sangat kecil dan syarat plane strain ASTM E399 terpenuhi: ketebalan B dan panjang retak a ≥ 2,5 (K_IC / S_y)².</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran zona lelah makro (Bab 4) dengan validasi desain (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor Y = 1,0 untuk semua jenis retak atau memasukkan diameter komponen sebagai panjang retak.</p>
  <p><em>Sumber: ASTM E399 (Linear-Elastic Plane-Strain Fracture Toughness KIC of Metallic Materials).</em></p>
  </details>

  <details>
  <summary><h3>B. Analisis Lelah Siklik dan Hukum Paris pada Propagasi Retak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana cacat mikro bertumbuh dari ukuran tak terdeteksi hingga ukuran kritis a_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan rentang tegangan Δσ, ambang ΔK_th, dan persamaan Paris da/dN.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Paris untuk rezim propagasi stabil (tahap II): da/dN = C · (ΔK)^m, dengan ΔK = Y · Δσ · √(π a), serta C dan m adalah konstanta material (acuan uji ISO 12108 / ASTM E647).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang batas tak merambat: bila ΔK < ΔK_th, retak secara teoretis tidak tumbuh pada siklus normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi order-of-magnitude: (1) gunakan data spasi striasi Bab 10D sebagai estimasi lokal da/dN; (2) bandingkan apakah beban siklus layanan (Bab 2B) cukup besar untuk melewati ΔK_th dari ukuran cacat awal a_0 (misalnya pit korosi atau inklusi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk baja struktural khas (ilustrasi m ≈ 3), menaikkan amplitudo tegangan nominal sebesar 20% meningkatkan laju rambat retak da/dN sekitar (1,2)^3 ≈ 1,73 kali lebih cepat—memangkas umur propagasi secara signifikan. Latihan: hitung faktor percepatan laju rambat retak bila Δσ meningkat 1,5 kali dengan asumsi m = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta C dan m spesifik sangat dipengaruhi oleh rasio tegangan R, frekuensi, dan korosivitas lingkungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi verifikasi kuantitatif terhadap hipotesis beban berlebih siklik di Bab 9 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan hukum Paris pada rezim mendekati patah cepat (tahap III) atau mengabaikan pengaruh korosi pada ΔK_th.</p>
  <p><em>Sumber: ISO 12108 & ASTM E647 (pengukuran laju rambat retak lelah).</em></p>
  </details>

  <details>
  <summary><h3>C. Evaluasi Ketangguhan Patah Elasto-Plastis (J-Integral / CTOD)</h3></summary>
  <p><strong>Catatan:</strong> Menangani komponen ulet dan penampang tipis yang melanggar syarat linear-elastis ASTM E399.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui kapan beralih ke standar ASTM E1820 (J-integral atau CTOD) dalam investigasi pipa dan bejana tekan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika plastisitas di ujung retak besar (misalnya baja pipa saluran atau bejana tekan tipis), uji K_IC menghasilkan hasil tidak valid. ASTM E1820 menggunakan parameter J-integral atau Crack-Tip Opening Displacement (CTOD) untuk mengukur ketahanan terhadap awal sobekan ulet.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: bila spesimen gagal menunjukkan necking atau deformasi besar sebelum patah, gunakan pendekatan EPFM (J/CTOD), bukan LEFM (K_IC).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan: (1) periksa ketebalan komponen B dan rasio S_y/E; (2) evaluasi apakah syarat validitas plane strain terpenuhi; (3) bila tidak, rekomendasikan uji CTOD/J atau penilaian kelaikan operasi berbasis standar FFS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa penyalur gas berdinding 12 mm berbahan API 5L X65 yang sangat ulet tidak dapat dinilai secara konservatif-akurat dengan ASTM E399 sederhana sehingga standar industri mengandalkan pengujian CTOD/J sesuai ASTM E1820. Latihan: jelaskan dua alasan fisik mengapa pelat tipis memiliki ketangguhan patah tampak lebih tinggi daripada pelat tebal dari baja yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur perhitungan integrasi kurva J-R lengkap dilakukan oleh laboratorium mekanika patah terspesialisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi patah akhir pada Bab 13D dan studi kelayakan perbaikan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus K_IC pada baja karbon lunak berdinding tipis lalu menyimpulkan cacat sangat berbahaya atau sangat aman tanpa verifikasi plastisitas.</p>
  <p><em>Sumber: ASTM E1820 (Standard Test Method for Measurement of Fracture Toughness — J-Integral/CTOD).</em></p>
  </details>

  <details>
  <summary><h3>D. Mekanisme Mulur (Creep) dan Pengujian Stress-Rupture (ASTM E139)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kegagalan komponen suhu tinggi yang terpapar tegangan konstan dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri mikro rongga mulur (creep voids) dan kurva tiga tahap mulur (primer, sekunder, tersier).</p>
  <h4>Poin bahasan</h4>
  <p>Mulur signifikan umumnya terjadi pada suhu homolog T / T_m ≥ 0,4 (dalam Kelvin). Pada baja karbon/paduan pipa boiler, rongga mikro berawal di batas butir lalu menyatu menjadi retak intergranular dan patah fish-mouth atau brittle-like.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter uji ASTM E139: tegangan konstan, suhu uji (K atau °C), laju mulur minimum (keadaan tunak), dan waktu hingga patah (time-to-rupture, t_r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur investigasi suhu tinggi: (1) cocokkan suhu layanan Bab 2B dengan batas desain material; (2) cari tanda penggembungan pipa (bulging) dan oksidasi tebal; (3) periksa keberadaan creep voids atau microcracks sepanjang batas butir pada metalografi Bab 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung superheater boiler yang membengkak dengan bibir patah tipis atau retak melingkar disertai kerak uap tebal di sisi dalam menunjukkan indikasi kuat overheat dan deformasi mulur jangka panjang. Latihan: sebutkan perbedaan makroskopis antara pipa pecah akibat lonjakan tekanan sesaat (short-term overheat) vs. mulur jangka panjang (long-term creep).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan umur sisa berbasis parameter Larson-Miller memerlukan data statistik pabrikan paduan yang tervalidasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda degradasi termal Bab 12F dengan rekomendasi batas suhu operasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sifat mekanik pipa boiler hanya dengan uji tarik suhu ruang tanpa menyadari kekuatan luluh turun drastis pada suhu 550 °C.</p>
  <p><em>Sumber: ASTM E139 (Creep, Creep-Rupture, and Stress-Rupture Tests of Metallic Materials); ASM Handbook Volume 11 (2021).</em></p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Estimasi Umur Sisa dan Validasi Asumsi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas laporan ketika sifat material diambil dari literatur karena spesimen uji patah tidak tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan ketidakpastian pada perhitungan K_I, da/dN, atau t_r secara jujur melalui analisis sensitivitas rentang.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber ketidakpastian utama: nilai K_IC aktual lot material, besaran tegangan sisa pengelasan, variasi beban transien di lapangan, dan asumsi bentuk retak semi-eliptik ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Praktik baik: laporkan rentang hasil (batas bawah–atas) berdasarkan variasi ±20% pada parameter paling sensitif, bukan satu angka presisi palsu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit angka: (1) daftar semua input yang terukur langsung vs. asumsi literatur; (2) uji ulang persamaan kritis dengan nilai konservatif; (3) nyatakan tegas apakah hasil dipakai sebagai bukti konfirmasi mekanisme atau sekadar uji kewajaran (sanity check).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika panjang retak kritis dihitung memakai K_IC tipikal literatur 50–70 MPa√m, laporkan bahwa retak kritis berada di rentang kira-kira 10–20 mm, bukan "tepat 14,32 mm". Latihan: susun tabel sumber data (Terukur vs. Literatur) untuk perhitungan K_I poros gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan evaluasi kelaikan operasi formal (Fitness-For-Service seperti API 579/ASME FFS-1).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi kuantitatif Bab 16 sebelum penyusunan kesimpulan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan satu angka umur sisa jam operasi yang tampak presisi padahal input beban puncak lapangan hanyalah perkiraan.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Korosi, Endapan, dan Produk Reaksi Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperinci pemeriksaan laboratorium terhadap mekanisme korosi lokal, korosi berbantuan tegangan, serta karakterisasi endapan untuk menghubungkan kimia proses dengan kerusakan fisik.</p>

  <details>
  <summary><h3>A. Membedakan Korosi Merata, Pitting, dan Crevice di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Mengukur laju penipisan atau kedalaman serangan lokal pada penampang metalografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi geometri lubang korosi, endapan penutup, serta faktor lingkungan pemicunya.</p>
  <h4>Poin bahasan</h4>
  <p>Korosi merata mengurangi ketebalan dinding secara homogen. Pitting menghasilkan lubang dalam yang sempit (sering tersembunyi di bawah endapan atau lapisan pasif pecah pada baja tahan karat/aluminium). Crevice terjadi di celah sempit (bawah gasket, baut, atau deposit).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keparahan lokal (pitting factor): PF = d_max / d_avg, dengan d_max kedalaman pit terdalam dan d_avg penipisan ketebalan rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) ambil sampel penampang melintang tepat memotong lubang terdalam; (2) ukur d_max di bawah mikroskop terkalibrasi; (3) analisis residu di dasar pit dengan SEM-EDS (cari konsentrasi Cl−, S, atau bakteri) sebelum dicuci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa pendingin baja tahan karat 304 hanya mengalami penipisan rata-rata d_avg = 0,25 mm, tetapi satu pit di bawah kerak mencapai kedalaman d_max = 3,2 mm sehingga PF = 3,2 / 0,25 = 12,8 (> 10) dan menembus dinding hingga bocor. Latihan: sebutkan perbedaan lokasi fisik yang membantu membedakan korosi crevice vs. pitting terbuka pada sambungan flens.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran laju korosi elektrokimia jangka panjang berada di luar lingkup analisis pasca-kegagalan tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tanda makro Bab 4E dengan temuan kimia EDS/XRD Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membersihkan dasar pit dengan sikat kawat sebelum menganalisis unsur korosif pemicu di dalamnya.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Investigasi Stress Corrosion Cracking (SCC) dan Hydrogen Embrittlement</h3></summary>
  <p><strong>Catatan:</strong> Membedakan retak berbantuan lingkungan akibat kombinasi tegangan tarik, material rentan, dan media spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencocokkan tiga syarat SCC serta memeriksa pola percabangan retak di penampang metalografi.</p>
  <h4>Poin bahasan</h4>
  <p>Segitiga SCC menuntut tiga faktor hadir serentak: (1) material rentan; (2) lingkungan korosif spesifik (misalnya Cl− untuk baja tahan karat austenitik, NH3 untuk kuningan, OH−/NO3− untuk baja karbon); (3) tegangan tarik (operasi atau tegangan sisa las).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembeda morfologi klasik: pada Cl-SCC baja tahan karat 304/316 sering tampak retak transgranular bercabang halus; pada baja tersensitisasi retak dapat bersifat intergranular. Pada hydrogen embrittlement baja kekuatan tinggi, retak cenderung intergranular bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian tiga kaki: (1) buktikan jenis paduan (OES/XRF); (2) buktikan media korosif (EDS/XRD deposit + analisis air proses); (3) buktikan keberadaan sumber tegangan tarik (tegangan desain atau sisa las tanpa PWHT).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bejana tekan baja tahan karat berinsulasi lembap ditemukan retak bercabang halus di bawah zona isolasi yang mengonfirmasi Chloride SCC dari pelindian klorida insulasi pada suhu ~60–100 °C. Latihan: susun daftar bukti lab yang wajib ada sebelum menyimpulkan sebuah patah baut disebabkan hydrogen embrittlement.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji simulasi SCC laboratorium (slow strain rate testing) memerlukan protokol standar terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan verifikasi matriks hipotesis Bab 9 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim SCC tanpa dapat menunjukkan kehadiran spesies korosif spesifik atau sumber tegangan tarik.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>C. Korosi Erosi, Kavitasi, dan Aliran Fluida Berkecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerusakan mekanik-kimia akibat aliran dari korosi statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola alur terarah, cekungan tapal kuda (horseshoe pits), dan tekstur sarang lebah kavitasi.</p>
  <h4>Poin bahasan</h4>
  <p>Erosi-korosi terjadi saat kecepatan fluida tinggi mengikis lapisan oksida pelindung sehingga logam segar terus terkorosi; ciri khasnya adalah alur halus searah aliran dan cekungan tajam mengarah ke hulu. Kavitasi memunculkan lubang tajam kasar mirip spons di zona tekanan rendah tempat gelembung uap kolaps.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona rawan: siku pipa (elbow), percabangan T, reduksi diameter, nosel kontrol, dan sisi hisap/ujung bilah impeler.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: (1) catat arah aliran fluida pada foto orientasi; (2) ukur ketebalan sisa di sisi luar vs. sisi dalam tikungan; (3) bandingkan apakah terdapat endapan protektif atau logam terbuka terang mengilap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: siku pipa umpan boiler mengalami penipisan tajam hanya di bagian luar lengkungan (extrados) disertai alur mengilap searah aliran, membedakannya dari pitting statis. Latihan: bandingkan lokasi tipikal dan tampilan makro antara erosi-korosi dan kavitasi pada pompa sentrifugal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan hidraulika NPSH dan simulasi CFD dibahas terpisah dari pengujian material.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas bukti mekanisme aliran sebelum merumuskan rekomendasi modifikasi proses Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan pemilihan material semata tanpa memeriksa apakah kecepatan fluida atau tekanan hisap melewati batas desain.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan Indikasi Korosi Mikrobiologis (MIC)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda awal korosi akibat aktivitas bakteri pereduksi sulfat atau besi di sistem air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tuberkel, bau sulfida, senyawa besi sulfida (FeS), serta bentuk pit berteras (undercutting).</p>
  <h4>Poin bahasan</h4>
  <p>Bakteri pereduksi sulfat (SRB) dan bakteri oksidasi besi dapat membentuk biofilm lokal di sistem air pendingin berkecepatan rendah atau stagnan. Ciri visual mencakup gundukan endapan (tuberkel) dan pit melebar di bawah permukaan (subsurface cavities).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penanda pendukung lab: deteksi belerang tinggi/FeS di kerak (EDS/XRD), pH lokal rendah, dan evaluasi mikrobiologi air segar (sebaiknya diambil saat insiden sebelum mengering).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penanganan bukti: (1) foto tuberkel utuh sebelum dipecah; (2) ambil sampel kerak basah dan air proses dalam wadah steril untuk uji biologi terpisah; (3) lakukan pemetaan penampang pit untuk mencari bentuk botol/undercutting.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa pemadam kebakaran baja karbon yang jarang dialiri air mengalami kebocoran lokal di dasar pipa dengan gundukan karat hitam berbau belerang dan senyawa FeS terdeteksi XRD, mengarahkan ke dugaan MIC. Latihan: mengapa analisis hanya pada kerak kering lama sering gagal memastikan keterlibatan MIC secara konklusif?</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi genetik spesies bakteri memerlukan pengujian mikrobiologi molekuler di luar lab metalurgi standar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab 5E mengatur format peta koordinat lintas seluruh metode NDT (UT/RT/ET/PT/MT) beserta batas deteksi alat, sedangkan subbab 6E memperinci verifikasi ulang indikasi PT/MT dan pembersihan residu sebelum SEM-EDS.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan MIC secara otomatis hanya karena menemukan karat hitam di lingkungan basah.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Pembersihan Produk Korosi Terkendali (Rujukan ASTM G1)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kerak secara bertahap untuk mengekspos profil lubang korosi atau permukaan patah asli tanpa mengikis logam dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode pembersihan mekanik lunak vs. kimia terhambat sesuai jenis logam.</p>
  <h4>Poin bahasan</h4>
  <p>Acuan umum pembersihan sampel korosi mengikuti panduan ASTM G1: gunakan metode mekanik non-abrasif terlebih dahulu, diikuti larutan kimia terhambat spesifik paduan bila kerak terlalu keras (setelah seluruh sampel deposit T0 diamankan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keselamatan: selalu simpan bagian kecil yang tidak dibersihkan sebagai arsip referensi bila terjadi keraguan efek etsa larutan pembersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aman: (1) pastikan dokumentasi foto dan sampling deposit EDS/XRD selesai; (2) uji pembersihan pada interval pendek; (3) periksa di stereomikroskop setiap siklus apakah fitur asli mulai tampak tanpa tanda etsa buatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembersihan bertahap pada dinding pipa baja karbon menggunakan kuas nilon lalu pencelupan singkat larutan penghilang karat terhambat berhasil mengungkap garis retak melingkar yang sebelumnya tertutup kerak tebal. Latihan: sebutkan dua risiko apabila spesimen tembaga atau aluminium dicuci dengan larutan asam yang dirancang untuk baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan lembar data keselamatan (SDS) bahan kimia pembersih.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prosedur awal pembersihan Bab 3C dengan kualitas pencitraan akhir Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai amplas atau sikat baja keras untuk membersihkan sampel korosi sehingga profil pit dan striasi musnah.</p>
  <p><em>Sumber: ASTM G1 (Standard Practice for Preparing, Cleaning, and Evaluating Corrosion Test Specimens); ASM Handbook Volume 11 (2021).</em></p>
  </details>

  <details>
  <summary><h3>F. Korelasi Analisis Air Proses, Endapan, dan Rezim Operasi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan temuan laboratorium dengan kimia fluida pabrik untuk mengonfirmasi sumber kontaminan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rasio unsur pada deposit internal terhadap hasil uji air atau pelumas pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh korelasi: tingginya Ca/Mg/Si dalam kerak boiler mengarah ke kegagalan unit pelunak air (softener), sedangkan tingginya Na/Cl mengarah ke kebocoran air laut di kondensor atau carryover dari proses pencucian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data pembanding penting: pH, konduktivitas, kadar oksigen terlarut (DO), kekerasan total, klorida (Cl−), sulfat (SO4²−), dan temperatur logam dinding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rekonsiliasi: (1) sandingkan spektrum EDS/XRD endapan dengan laporan analisis fluida harian selama periode operasi; (2) cari apakah lonjakan kontaminan bertepatan dengan keluhan atau trip sistem; (3) gunakan sebagai bahan konfirmasi akhir Bab 16–17.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerak tebal kaya CaCO3 dan SiO2 di sisi dalam pipa superheater menurunkan perpindahan panas, menyebabkan suhu logam dinding melonjak melampaui batas baja paduan hingga mengalami mulur lokal. Latihan: simpulkan sumber potensial kerusakan bila endapan pada dinding dalam tabung penukar panas didominasi tembaga dan seng.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang formula kimia pengolahan air pabrik secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pengujian laboratorium (Bab 10–15) dan mempersiapkan tahap verifikasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis kerak pipa tanpa pernah meminta data riwayat kualitas air atau pelumas proses.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tahap Verifikasi: Uji Pembanding, Replikasi, dan Validasi Kuantitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan tahap kelima alur investigasi, yaitu menguji ulang konsistensi hipotesis terpilih terhadap komponen pembanding, perhitungan mekanika, dan replikasi kondisi gagal.</p>

  <details>
  <summary><h3>A. Perbandingan Langsung Sampel Gagal (G) vs. Bulk (B) vs. Pembanding (P)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penyimpangan sifat yang ditemukan benar-benar menjadi pemicu, bukan sifat bawaan seluruh lot produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyandingkan data kimia, struktur mikro, dan sifat mekanik ketiga kelompok spesimen secara simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan wajib memuat kolom parameter (komposisi, G ASTM E112, inklusi E45, HV/HRC, S_y/S_u, energi Charpy) untuk sampel G, B, P, dan spesifikasi standar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pola diagnostik: (1) G menyimpang tetapi B/P sesuai → kerusakan lokal saat operasi/las/perbaikan; (2) G & B menyimpang tetapi P sesuai → cacat lot/perlakuan panas komponen; (3) G, B, & P semua menyimpang → masalah spesifikasi atau proses manufaktur sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) pastikan ketiga sampel diuji pada alat dan kondisi yang sama; (2) catat apakah deviasi melampaui ketidakpastian ukur; (3) tentukan cakupan populasi terdampak berdasarkan pola diagnostik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa boiler yang gagal memiliki kekerasan 295 HV dan perlit tersferoidisasi di sisi api (G), sedangkan sisi seberang (B) dan pipa cadangan (P) normal 155 HV; pola (1) memastikan overheating lokal selama layanan, bukan kesalahan pabrik. Latihan: tafsirkan implikasi populasi bila sampel G dan B keduanya memiliki kadar karbon 0,18% padahal spek meminta 0,40%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penarikan kesimpulan statistik lot besar membutuhkan rencana sampling penerimaan terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan sampel G, B, P yang sudah dipilih sejak Bab 3A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan seluruh pabrik pembuat material hanya dari satu sampel gagal tanpa membandingkan dengan sampel cadangan.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Verifikasi Silang Antara Fraktografi, Metalografi, dan Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan ketiga disiplin pengujian menceritakan satu kisah fisik yang saling mendukung tanpa kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan uji konsistensi silang (triangulasi bukti) sebelum mengesahkan akar masalah teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh konsistensi kuat: fraktografi SEM menunjukkan striasi lelah dari sudut fillet (Bab 10), metalografi mengonfirmasi tidak ada cacat inklusi besar dan butir normal (Bab 12), uji kekerasan dan kimia sesuai spesifikasi (Bab 11, 13), serta pengukuran dimensi menemukan radius fillet jauh lebih kecil dari gambar (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konflik: bila dua metode berbeda menghasilkan kesimpulan bertentangan (misalnya SEM menyatakan getas intergranular tetapi uji kekerasan lunak), hentikan penutupan dan periksa kemungkinan artefak atau mekanisme lingkungan (SCC/HE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur triangulasi: (1) kumpulkan ringkasan 1 kalimat dari tiap disiplin uji; (2) tandai keselarasan (+) dan kontradiksi (−); (3) jadwalkan uji tambahan atau tinjauan ulang sampel arsip bila masih terdapat tanda (−).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika uji Charpy menunjukkan ketangguhan sangat baik (80 J pada suhu layanan) tetapi SEM terlihat datar seperti getas, periksa kembali apakah permukaan datar tersebut sebenarnya akibat gesekan pasca-patah (rubbing) atau patah getas suhu transisi lokal di HAZ las. Latihan: selesaikan satu skenario kontradiksi antara hasil XRF sesuai spek dan hasil kekerasan jauh di atas spek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan peer review internal oleh senior failure analyst.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Bab 10–15 menuju penutupan matriks hipotesis Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya data yang mendukung kesimpulan sementara dan mengabaikan temuan lab lain yang bertentangan.</p>
  <p><em>Sumber: Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>C. Verifikasi Kuantitatif Tegangan, Beban, dan Batas Desain</h3></summary>
  <p><strong>Catatan:</strong> Menguji kewajaran fisika apakah beban operasi aktual mampu menghasilkan mekanisme kegagalan yang terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan pemeriksaan kasar (back-of-the-envelope) terhadap tegangan nominal, K_t, dan umur lelah.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus pemeriksaan cepat poros/batang: tegangan lentur σ = M c / I, tegangan geser torsi τ = T r / J, serta tegangan puncak lokal kira-kira σ_max ≈ K_t · σ_nom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan σ_max terhadap batas lelah terkoreksi (endurance limit) untuk lelah siklus tinggi, atau terhadap S_y/S_u untuk beban lebih tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek kewajaran: (1) hitung beban layanan nominal dari data Bab 2B; (2) masukkan dimensi aktual terukur (bukan sekadar gambar nominal); (3) periksa apakah kegagalan dapat terjadi secara realistis tanpa harus mengandaikan beban fiktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada poros pejal diameter d = 40 mm (c = 20 mm, I = π d⁴/64 ≈ 1,257 × 10⁻⁷ m⁴, J = π d⁴/32 ≈ 2,513 × 10⁻⁷ m⁴) yang menerima momen lentur M = 600 N·m dan torsi T = 500 N·m, tegangan nominal adalah σ = Mc/I ≈ 95,5 MPa dan τ = Tr/J ≈ 39,8 MPa; penyimpangan fillet yang menaikkan K_t membuat tegangan puncak lokal melampaui batas lelah dalam hitungan bulan. Latihan: hitung rasio kenaikan tegangan lokal bila sebuah poros mengalami kenaikan K_t dari 1,6 menjadi 2,8 pada momen lentur konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dinamika kompleks atau FEA non-linear dilakukan sebagai dukungan eksternal bila diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis mekanika retak Bab 14 untuk menguatkan kesimpulan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan "cacat desain" tanpa melakukan perhitungan pembebanan untuk membuktikan tegangan memang melebihi kapasitas.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>D. Pengujian Replikasi atau Simulasi Terkendali Bila Diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Mereproduksi modus kegagalan di laboratorium ketika penyebab masih ambigu atau memiliki dampak keselamatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang uji replikasi sederhana (misalnya uji lentur terkendali, uji rendam korosi singkat, atau uji torsi baut).</p>
  <h4>Poin bahasan</h4>
  <p>Tujuan uji replikasi: membuktikan bahwa kombinasi faktor yang dihipotesiskan (misalnya suhu tertentu + pengencangan berlebih + media kimia) benar-benar menghasilkan morfologi patah atau retak serupa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan sumber daya: replikasi hanya dilakukan bila biaya dan waktu sebanding dengan risiko pengulangan kegagalan di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain replikasi: (1) isolasi 1–2 variabel kunci dari hipotesis aktif; (2) gunakan sampel pembanding dari material identik; (3) bandingkan penampakan patah hasil replikasi terhadap foto SEM komponen gagal asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kasus retak baut akibat pelapisan seng dan penggetasan hidrogen, uji beban tetap (sustained load test) pada sampel baut lot yang sama yang belum gagal dapat mengonfirmasi apakah batch tersebut masih membawa risiko patah tertunda. Latihan: rancang eksperimen replikasi sederhana untuk menguji apakah pelumas terdegradasi memicu keausan adhesif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian sertifikasi komponen skala penuh mengikuti standar produk tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan tingkat keyakinan tertinggi sebelum masuk ke perumusan kesimpulan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji replikasi tanpa mengontrol suhu atau media sehingga hasilnya tidak dapat dibandingkan dengan kondisi layanan.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Audit Akhir Celah Data dan Batasan Verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan secara transparan hal-hal yang tidak dapat diverifikasi beserta dampaknya pada kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan fakta yang telah terverifikasi penuh dari asumsi atau keterbatasan sampel yang tersisa.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori celah umum: tidak ada log operasi saat kejadian, tidak ada sampel pembanding (P), permukaan origin teroksidasi berat/hilang, atau data sifat mekanik hanya tersedia untuk suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap celah diberi catatan dampak (rendah/sedang/tinggi) terhadap keyakinan penentuan akar masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit: (1) tinjau ulang seluruh item pada matriks diagnostic Bab 9B; (2) pastikan semua klaim kesimpulan memiliki dukungan langsung atau dijelaskan batasnya; (3) siapkan poin transparansi tersebut untuk bagian "Keterbatasan Analisis" pada laporan Bab 19.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tidak ada sertifikat MTC asli, catat bahwa verifikasi kesesuaian kimia dilakukan langsung terhadap standar ASTM relevan, bukan terhadap nilai pabrikan lot awal. Latihan: identifikasi tiga keterbatasan teknis realistis dalam investigasi komponen yang dikirim ke lab tanpa histori operasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dimaksudkan untuk menutupi kegagalan investigasi, melainkan menjaga integritas ilmiah laporan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap verifikasi (Tahap 5) dan mengantar ke kesimpulan teknis (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan keterbatasan data atau menambal celah dengan pernyataan asumsi yang ditulis seolah-olah fakta pasti.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Sintesis Akar Masalah Teknis dan Penyusunan Kesimpulan Berbasis Bukti</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci tahap keenam alur investigasi untuk menyusun rantai sebab-akibat yang tegas, membedakan penyebab langsung vs. akar masalah, serta menghindari lompatan logika.</p>

  <details>
  <summary><h3>A. Membedakan Modus Kegagalan, Mekanisme, Penyebab Langsung, dan Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan terminologi baku agar kesimpulan teknis jelas bagi insinyur maupun pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan empat tingkat penjelasan kegagalan dari gejala fisik hingga faktor pengendali.</p>
  <h4>Poin bahasan</h4>
  <p>Empat lapis definisi: (1) Modus = apa yang terlihat (patah dua, bocor, macet); (2) Mekanisme = proses fisik/kimia (lelah lentur, Cl-SCC, mulur); (3) Penyebab langsung = pemicu lokal (radius fillet terlalu kecil, overheating lokal); (4) Akar masalah (root cause) = kondisi dasar yang jika dihilangkan mencegah kejadian berulang (kontrol inspeksi pemesinan fillet tidak ada, kegagalan softener air).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai ringkas: Akar Masalah → Penyebab Langsung → Mekanisme → Modus Kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sintesis: (1) susun keempat lapis secara berurutan; (2) uji dengan pertanyaan "jika faktor ini dihilangkan, apakah kegagalan masih mungkin terjadi?"; (3) pastikan akar masalah tidak melampaui bukti teknis yang dikumpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modus = poros pompa patah; Mekanisme = patah lelah lentur putar; Penyebab langsung = radius fillet 0,5 mm (spek 3,0 mm) dengan goresan pahat kasar; Akar masalah teknis = ketiadaan verifikasi dimensi radius fillet pasca-pemesinan ulang. Latihan: uraikan empat lapis tersebut untuk kasus kebocoran pipa boiler akibat kerak CaCO3.</p>
  <h4>Batas Cakupan</h4>
  <p>Akar masalah sistem manajemen atau budaya organisasi mendalam dibahas sebagai ranah Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis hasil Bab 4 hingga Bab 16 menjadi satu struktur kesimpulan koheren.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada kalimat "kegagalan disebabkan oleh fatigue" tanpa menjelaskan faktor pemicu dan akar masalah teknisnya.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Menutup Pohon Kegagalan (FTA) dan Matriks Hipotesis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit mengapa satu hipotesis diterima sementara seluruh alternatif lainnya gugur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keterlacakan penuh dari setiap pernyataan kesimpulan ke bukti uji dan status cabang FTA.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat penutupan: seluruh hipotesis alternatif pada Bab 9 memiliki alasan berbasis bukti untuk ditolak (−) atau dinyatakan sebagai faktor kontributor sekunder; minimal cut set aktif pada FTA Bab 8 seluruh elemennya terverifikasi TRUE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembeda peran faktor: Faktor Primer (harus ada agar kegagalan terjadi) vs. Faktor Kontributor (mempercepat atau memperparah kerusakan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur finalisasi: (1) perbarui tabel matriks hipotesis dengan seluruh data akhir; (2) tandai cabang FTA yang gugur; (3) rangkum bukti kunci pendukung dan pembantah untuk tiap alternatif utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hipotesis salah material (H3) gugur karena OES sesuai AISI 4140 dan kekerasan sesuai spek; hipotesis patah beban lebih tunggal (H2) gugur karena ditemukan striasi lelah SEM; hipotesis lelah dari takik fillet tajam (H1) aktif penuh karena dikonfirmasi dimensi, makro, dan mikro. Latihan: tulis paragraf penutupan ringkas yang menolak dua hipotesis alternatif berdasarkan bukti terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan penilaian hukum atau penentuan pihak yang bersalah secara kontrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke struktur logika FTA Bab 8 dan Diagnostic Matrix Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan satu kesimpulan tanpa pernah menjelaskan mengapa hipotesis alternatif ditolak.</p>
  <p><em>Sumber: IEC 61025:2006, Fault tree analysis (FTA), dan U.S. NRC (1981), Fault Tree Handbook (NUREG-0492). Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Menyusun Pernyataan Kesimpulan Bernuansa dan Berbasis Tingkat Keyakinan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kekuatan bahasa kesimpulan dengan kelengkapan bukti yang benar-benar ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai diksi teknis akurat (terkonfirmasi, konsisten dengan, mengindikasikan, tidak dapat dipastikan).</p>
  <h4>Poin bahasan</h4>
  <p>Padanan bahasa teknis: gunakan "disebabkan oleh / terkonfirmasi" hanya bila bukti langsung dan uji verifikasi lengkap; gunakan "konsisten dengan / sangat mungkin" bila bukti kuat namun ada celah kecil (misalnya data log operasi parsial); gunakan "tidak dapat ditentukan secara konklusif" bila bukti origin hilang/rusak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hindari kata absolut tak berdasar ("pasti selalu", "dijamin tidak pernah") dan tuduhan personal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji bahasa: (1) baca setiap kalimat kesimpulan; (2) periksa apakah bukti langsung untuk kalimat itu tercantum di bagian hasil uji; (3) sesuaikan tingkat keyakinan bila terdapat keterbatasan sampel atau histori.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila permukaan patah sudah teroksidasi sedang tetapi metalografi menunjukkan retak sekunder transgranular bercabang dan deposit kaya Cl−, tulis "bukti fisik dan kimia sangat konsisten dengan mekanisme Cl-SCC", bukan mengklaim tidak ada kemungkinan faktor lain. Latihan: perbaiki tiga kalimat kesimpulan yang terlalu melebih-lebihkan bukti menjadi kalimat teknis yang terkalibrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan istilah pembuktian hukum ("beyond reasonable doubt").</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung standar objektivitas laporan akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan yang jauh melampaui data yang berhasil diukur di laboratorium.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Menilai Risiko Keterulangan pada Komponen Serupa (Fleet Risk)</h3></summary>
  <p><strong>Catatan:</strong> Membantu tim teknis mengetahui apakah insiden bersifat terisolasi atau mengancam unit lain yang sejenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan pola diagnostik Bab 16A (G vs. B vs. P) dengan potensi paparan komponen lain di pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Jika penyebabnya adalah kesalahan desain, salah material satu lot, atau kimia air sistem bersama, maka seluruh unit serupa berisiko mengalami kegagalan serupa (fleet/systemic risk).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi risiko sebaran: Terisolasi (1 unit, misalnya cacat perakitan lokal), Kelompok Lot (unit dari batch material/las sama), atau Sistemik (seluruh aset dengan kondisi operasi/desain identik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) identifikasi unit kembar yang memiliki material, pemasok, dan kondisi kerja serupa; (2) cocokkan dengan pola diagnostik Bab 16A; (3) rumuskan rekomendasi inspeksi terarah untuk Bab 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena retak lelah dipicu ukuran radius fillet gambar yang memang terlalu kecil pada desain awal, semua 12 poros pompa dari seri desain yang sama diklasifikasikan berisiko sistemik dan perlu dijadwalkan pemeriksaan UT/MT. Latihan: tentukan klasifikasi sebaran risiko bila kegagalan disebabkan salah satu baut pengikat terkena las titik darurat saat perbaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan aktuaria atau pemodelan keuangan penghentian pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan prioritas langsung untuk penyusunan rekomendasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap masalah selesai hanya setelah mengganti satu komponen rusak tanpa mengecek unit kembarnya.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Penyusunan Ringkasan Teknis Urutan Kejadian Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Merangkai kronologi fisika yang mudah dipahami pembaca teknis maupun non-metalurgi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan fase inisiasi, propagasi, patah akhir, dan dampak sekunder ke dalam satu paragraf berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan naratif standar: (1) kondisi awal/cacat atau paparan lingkungan; (2) awal retak/degradasi (inisiasi); (3) pertumbuhan subkritis selama layanan (propagasi); (4) kegagalan akhir saat beban melebihi sisa penampang; (5) kerusakan sekunder yang menyertainya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan batas: kronologi waktu kalender lengkap dan rekonsiliasi wawancara operator tetap mengacu pada dokumen Buku 13.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penulisan: (1) batasi 5–7 kalimat padat berbasis fakta; (2) rujuk label gambar/tabel kunci di setiap tahapan; (3) pastikan tidak ada istilah baru yang belum dijelaskan di bab hasil uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ringkasan poros patah diawali oleh pemesinan ulang fillet bawah standar (0,5 mm), dilanjutkan inisiasi retak lelah multipel di sudut tajam (ratchet marks), propagasi stabil hingga ~70% luas penampang (striasi SEM), lalu patah akhir ulet eksentris pada beban normal. Latihan: susun narasi 5 langkah untuk kasus kebocoran pipa akibat erosi-korosi di tikungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bagian ringkasan eksekutif lengkap laporan akhir Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai bahan baku langsung perumusan rekomendasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur urutan sebab dan akibat atau menulis kembali seluruh detail teknis laboratorium ke dalam paragraf kesimpulan.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Perumusan Rekomendasi Teknis dan Pengendalian Pencegahan Ulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan akar masalah teknis Bab 17 menjadi tindakan korektif dan preventif yang spesifik, terukur, realistis, dan terhubung kembali ke kontrol inspeksi.</p>

  <details>
  <summary><h3>A. Merancang Rekomendasi Berdasarkan Hierarki Pengendalian Teknis</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan perbaikan desain dan material yang menghilangkan penyebab dibanding sekadar menambah inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan tindakan korektif ke kategori desain, material, proses manufaktur, operasi, dan inspeksi/NDT.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan efektivitas rekayasa: (1) eliminasi pemicu lewat revisi desain/geometri; (2) substitusi material tahan mekanisme terkait; (3) perbaikan kontrol proses (las, perlakuan panas, pemesinan); (4) penyesuaian batas operasi/kimia fluida; (5) peningkatan inspeksi deteksi (NDT berkala).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rekomendasi memuat: Aksi Spesifik | Target Akar Masalah | Prioritas (Jangka Pendek/Menengah/Panjang) | Kriteria Verifikasi Berhasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) hubungkan satu rekomendasi langsung ke setiap minimal cut set aktif atau penyebab primer; (2) pisahkan tindakan segera (containment untuk unit kembar) dari perbaikan permanen; (3) pastikan tidak menciptakan modus kegagalan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk poros patah akibat fillet tajam, perbaikan segera = inspeksi MT seluruh poros serupa; perbaikan permanen = ubah gambar kerja memperbesar radius fillet dari 0,5 mm ke ≥ 3,0 mm dengan pemeriksaan profil wajib dan kekasaran R_a ≤ 1,6 μm. Latihan: susun tiga rekomendasi berjenjang (containment, permanen, verifikasi) untuk kegagalan Cl-SCC pada pipa berinsulasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan anggaran biaya, penjadwalan kontraktor, atau kebijakan SDM perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan temuan risiko keterulangan Bab 17D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya merekomendasikan "ganti dengan baja yang lebih kuat" tanpa menyadari material lebih kuat bisa lebih rapuh terhadap retak getas atau SCC.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Rekomendasi Perbaikan Desain, Geometri, dan Pemilihan Material</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi konsentrasi tegangan atau kerentanan lingkungan pada tingkat spesifikasi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan perubahan praktis seperti radius fillet, pelapisan permukaan, atau penggantian paduan tahan korosi.</p>
  <h4>Poin bahasan</h4>
  <p>Opsi desain mekanik: pembesaran radius fillet, pelepasan beban kejut (relief groove), peningkatan kekasaran permukaan (polishing/shot peening untuk meningkatkan tegangan sisa tekan pada zona lelah). Opsi material: peningkatan paduan (misalnya 304 ke 316L/dupleks untuk lingkungan Cl− terbatas sesuai evaluasi biaya-manfaat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kehati-hatian: setiap substitusi material wajib memverifikasi kecocokan ekspansi termal, kemampuan las, dan perilaku galvanik terhadap komponen pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji kelayakan rekomendasi: (1) nyatakan jelas mekanisme apa yang ditargetkan; (2) periksa efek samping potensial (misalnya penggantian ke baja tahan karat dupleks memerlukan kontrol rasio ferit/austenit ketat); (3) rujuk standar desain yang relevan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti pipa baja tahan karat 304 yang retak akibat Cl-SCC dengan baja 316L dalam kondisi klorida tinggi dan suhu > 80 °C sering tidak cukup menyelesaikan masalah; pilihan rekayasa lebih tepat ialah menghapus sumber klorida/insulasi basah atau memakai paduan tahan Cl-SCC. Latihan: sebutkan satu efek samping yang harus diperiksa saat mengganti poros baja paduan dengan baja ber-kekerasan lebih tinggi untuk mencegah aus.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain detail komponen dan kalkulasi ulang kode bejana tekan dilakukan oleh tim rekayasa desain.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil uji Bab 13–15 dengan langkah pencegahan jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan rekomendasi generik seperti "perbaiki desain poros" tanpa menyebut parameter ukuran, toleransi, atau hasil uji yang dituju.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International.</em></p>
  </details>

  <details>
  <summary><h3>C. Rekomendasi Kontrol Proses Manufaktur, Pengelasan, dan Perlakuan Panas</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah cacat tersembunyi yang berasal dari pabrik atau bengkel perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kontrol spesifik pada WPS/PQR, preheat, PWHT, pembersihan akhir, serta verifikasi kekerasan.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh kontrol proses: preheat dan kontrol interpass untuk menekan puncak kekerasan HAZ; PWHT untuk menurunkan tegangan sisa las (pencegah SCC/HE); baking hidrogen pasca-pelapisan seng pada baut kekuatan tinggi; larangan stempel keras/arc strike di zona tegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi penerimaan bengkel: sertifikat MTC valid, uji PMI (XRF) untuk mencegah mix-up material, dan uji kekerasan/NDT pasca-perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perumusan: (1) tautkan rekomendasi ke cacat metalografi atau kimia Bab 11–12; (2) tuliskan parameter terukur atau rujukan standar yang bisa diaudit; (3) cantumkan titik tahan inspeksi (hold point) di proses manufaktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mencegah puncak kekerasan 410 HV pada CGHAZ pipa, rekomendasikan peninjauan ulang WPS dengan preheat sesuai ketebalan dan verifikasi uji kekerasan kualifikasi prosedur. Latihan: buat dua kontrol proses terukur untuk mencegah retak hydrogen embrittlement pada batch baut kekuatan tinggi berlapis elektroplating.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis ulang dokumen WPS/PQR produksi secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah manufaktur yang terdeteksi pada evaluasi dimensi ke-2 ASM (Bab 1D) dan Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyarankan pelatihan umum tanpa menambahkan titik inspeksi objektif (hold point) yang terukur.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Rekomendasi Penyesuaian Strategi Inspeksi dan Pemantauan NDT</h3></summary>
  <p><strong>Catatan:</strong> Mengubah temuan celah deteksi (Bab 7C) menjadi peningkatan rencana inspeksi berbasis lokasi dan mekanisme nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan metode NDT, lokasi tepat pemeriksaan, dan pertimbangan interval untuk unit serupa.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip inspeksi terarah: inspeksi hanya efektif bila metode mampu mendeteksi mekanisme dominan di lokasi spesifik (misalnya UT sudut atau MT basah fluoresen pada akar ulir/fillet untuk retak lelah, bukan sekadar inspeksi visual jarak jauh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran rekomendasi: Lokasi Kritis | Mekanisme Target | Metode NDT Tepat | Batas Tindak Lanjut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyusunan: (1) gunakan peta indikasi NDT Bab 5–6 dan posisi origin Bab 10; (2) perbaiki metode yang terbukti gagal mendeteksi cacat pada kasus ini; (3) nyatakan interval awal untuk dievaluasi kembali berdasarkan laju pertumbuhan cacat atau data pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti inspeksi visual permukaan luar dengan pemindaian UT ketebalan berkala di bagian extrados siku pipa mengatasi risiko kebocoran mendadak akibat erosi-korosi. Latihan: pilih metode NDT yang paling sesuai untuk memantau retak korosi tegangan di bawah insulasi (CUI/Cl-SCC) pada pipa baja tahan karat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penetapan interval berbasis Risk-Based Inspection (RBI) resmi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan umpan balik konkret bagi tim pemeliharaan dan pemilik dokumen FMEA (Buku 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyarankan "tingkatkan frekuensi inspeksi visual" padahal retak tumbuh dari sisi dalam pipa yang tidak terlihat dari luar.</p>
  <p><em>Sumber: ASTM E165 & E1417 (liquid penetrant), ASTM E709 & E1444 (magnetic particle), ASME Section V Artikel 6–8, dan ISO 9934-1.</em></p>
  </details>

  <details>
  <summary><h3>E. Umpan Balik ke Dokumen FMEA dan Pembelajaran Desain</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil investigasi memperkaya pengetahuan keandalan organisasi tanpa menduplikasi kerja Buku 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun catatan perubahan singkat (FMEA feedback note) untuk modus kegagalan baru atau kontrol deteksi yang gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga jenis masukan ke pemilik FMEA: (1) tambahkan modus kegagalan baru yang sebelumnya absen; (2) sesuaikan penilaian kontrol deteksi yang terbukti tidak efektif di lapangan; (3) perbarui standar pemeliharaan/MOC agar perubahan di lapangan tidak mengabaikan risiko material.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format ringkas umpan balik: Komponen | Modus Terbukti | Celah FMEA Lama | Bukti Lab Rujukan (ID Laporan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan loop: (1) ekstrak temuan Bab 7D dan Bab 17; (2) susun tabel umpan balik 1 halaman di lampiran laporan; (3) serahkan kepada tim keandalan/desain untuk diproses sesuai metodologi Buku 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan umpan balik menyatakan bahwa bantalan motor ber-VFD mengalami electrical fluting—sehingga pemilik FMEA motor perlu menambahkan mekanisme tersebut dan mengevaluasi kontrol shaft grounding ring. Latihan: buat satu baris tabel umpan balik FMEA untuk kasus kebocoran gasket akibat dekomposisi termal polimer.</p>
  <h4>Batas Cakupan</h4>
  <p>Revisi lengkap tabel DFMEA/PFMEA atau perhitungan RPN/AP tetap menjadi cakupan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tahap rekomendasi (Tahap 7) dan membuka penyusunan laporan akhir Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan laporan investigasi di arsip laboratorium tanpa meneruskan pembaruan ke dokumen desain atau FMEA.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pelaporan Teknis Laboratorium dan Integrasi Studi Kasus Lapangan-ke-Lab</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merumuskan struktur laporan teknis laboratorium yang jelas dan memandu integrasi seluruh delapan tahap melalui dua studi kasus menyeluruh.</p>

  <details>
  <summary><h3>A. Struktur Laporan Teknis Laboratorium Investigasi Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti, analisis, keterbatasan, kesimpulan, dan rekomendasi secara terstruktur bagi pembaca teknis maupun manajerial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan bagian laporan laboratorium yang kompatibel dengan kerangka investigasi dasar Buku 13.</p>
  <h4>Poin bahasan</h4>
  <p>Bagian inti laporan: (1) Ringkasan Eksekutif (maks. 1 halaman); (2) Latar Belakang & Data Layanan; (3) Identitas Sampel & Protokol Pengujian; (4) Hasil Pengujian (Visual, NDT, Fraktografi, Kimia, Metalografi, Mekanik); (5) Analisis & Diskusi Hipotesis; (6) Keterbatasan Analisis; (7) Kesimpulan Teknis; (8) Rekomendasi; (9) Lampiran Foto/Data Mentah/Spektrum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan kompatibilitas: format laporan investigasi kejadian lengkap dan dokumentasi chain of custody administratif mengikuti Buku 13; bagian laporan ini merupakan lampiran/dokumen teknis laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penulisan: (1) pisahkan fakta terukur (bagian 4) dari interpretasi/diskusi (bagian 5); (2) setiap gambar dan tabel wajib memiliki nomor, skala, dan rujukan di dalam teks; (3) tulis ringkasan eksekutif paling akhir agar selaras penuh dengan isi laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bagian 4 ditulis "kekerasan rata-rata di CGHAZ terukur 410 HV (5 titik)", sedangkan interpretasi "mengindikasikan pendinginan terlalu cepat tanpa preheat memadai" ditempatkan di bagian 5. Latihan: susun kerangka daftar isi laporan teknis untuk kasus patahnya pegas katup beserta lampiran data mentah apa saja yang wajib disertakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup format dokumen ahli hukum (expert witness report) untuk persidangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak keluaran tahap 8 alur investigasi Buku 56.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur opini atau spekulasi langsung di dalam bagian hasil pengukuran laboratorium.</p>
  <p><em>Sumber: ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>B. Penyajian Tabel, Skala Foto, dan Keterlacakan Bukti dalam Laporan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap klaim teknis dapat diverifikasi ulang oleh peninjau independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan standar penyajian data mentah, ketidakpastian ukur, dan penomoran bukti lintas bagian.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen wajib tiap bukti visual: nomor gambar unik, nama spesimen (G/B/P), posisi lokasi relatif terhadap origin, metode/detektor (macro, optik, SE/BSE), perbesaran, dan bilah skala (scale bar). Untuk angka uji: sertakan satuan SI, standar pengujian (misalnya ASTM E8/E18), dan jumlah pengulangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterlacakan: setiap kalimat di Kesimpulan dan Rekomendasi dapat dirujuk balik ke nomor Gambar/Tabel tertentu (misalnya "lihat Gambar 12 dan Tabel 4").</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kendali mutu penyuntingan: (1) periksa konsistensi satuan (MPa, mm, °C, HV); (2) cek apakah nomor gambar di teks cocok dengan caption; (3) verifikasi bahwa nilai spektrum EDS dan tabel kimia sesuai tanpa salah salin angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menuliskan "Gambar 7b — Citra SEM-SE di zona propagasi tengah (12 mm dari origin), 2.500×, skala 10 μm, menunjukkan striasi lelah teratur" memungkinkan pembaca menilai kesahihan bukti seketika. Latihan: evaluasi tiga kekurangan penyajian pada contoh caption "Foto retak poros diperbesar" dan tulis ulang menjadi caption teknis lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Format grafis tata letak penerbitan komersial berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat validitas laporan sebelum diserahkan untuk tinjauan sejawat (subbab 19C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan scale bar dari foto SEM atau memotong bagian tepi tabel sehingga satuan tidak terlihat.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>C. Tinjauan Sejawat (Peer Review) dan Audit Bias Sebelum Rilis Laporan</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kelemahan logika, kesalahan angka, atau bahasa berlebihan sebelum laporan final diterbitkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan pemeriksaan independen oleh analis lain menggunakan daftar periksa mutu teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus tinjauan sejawat: (1) apakah seluruh hipotesis alternatif telah dibahas adil; (2) apakah ada klaim kesimpulan tanpa bukti di bagian hasil; (3) apakah rekomendasi menjawab akar masalah; (4) apakah ada kontradiksi antar-disiplin pengujian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pertanyaan emas reviewer: "Apa bukti terkuat yang bisa membantah kesimpulan ini?", "Apakah semua sampel yang ada sudah dijelaskan?", dan "Apakah pembaca di luar lab bisa memahami alasannya?".</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur review: (1) bagikan draf lengkap dan matriks hipotesis ke reviewer yang tidak terlibat langsung saat pemotongan; (2) tanggapi setiap catatan teknis secara tertulis; (3) arsipkan revisi final dengan nomor dokumen dan tanggal rilis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: reviewer menemukan bahwa kesimpulan menyebut "kegagalan dipercepat suhu tinggi" padahal laporan tidak mencantumkan hasil metalografi sferoidisasi atau bukti suhu log operasi; pernyataan tersebut kemudian diperbaiki atau dilengkapi data uji. Latihan: susun daftar periksa 6 butir peer review teknis untuk laporan investigasi kegagalan korosi pipa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem akreditasi ISO/IEC 17025 secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas keluaran akhir sebelum dibahas dalam studi kasus integrasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Merilis laporan investigasi kegagalan bernilai keselamatan tinggi tanpa tinjauan kedua dari analis independen.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus Integrasi 1: Patah Lelah Poros Pompa Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penerapan lengkap alur 8 tahap dari dokumentasi lapangan hingga rekomendasi pada komponen mekanik berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengikuti keputusan uji langkah demi langkah untuk membuktikan peran radius fillet tajam dan kondisi operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: poros pompa baja AISI 4140 patah setelah ~4.200 jam operasi pada jurnal sisi penggerak. Tahap 1–2: foto in-situ dan baseline spek (28–32 HRC, radius fillet 3,0 mm). Tahap 3: NDT MT menemukan retak rambut sekunder; makro menunjukkan zona lelah halus ~65% luas dengan ratchet marks multipel; SEM-SE menampilkan striasi jelas; OES dan kekerasan sesuai spek (30 HRC); pengukuran profil menunjukkan radius fillet aktual 0,6 mm dengan goresan pahat kasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan FTA & Hipotesis: H1 (salah material) gugur oleh OES/HRC; H2 (overload tunggal) gugur oleh striasi lelah; H3 (inisiasi lelah akibat K_t fillet bawah spek) terkonfirmasi penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penutupan kasus: (1) kaitkan setiap bukti ke gambar/tabel; (2) nyatakan keterbatasan bila log getaran puncak sesaat tidak lengkap; (3) susun rekomendasi inspeksi MT seluruh poros kembar dan revisi prosedur inspeksi pemesinan fillet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh perhitungan pendukung: kenaikan K_t akibat penyimpangan radius fillet dari 3,0 mm ke 0,6 mm menaikkan tegangan puncak lokal drastis di atas batas lelah material meskipun beban nominal pompa normal. Latihan: identifikasikan satu pengujian tambahan yang perlu dilakukan bila permukaan patah poros tersebut terlanjur tertutup karat tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka skenario berfungsi sebagai latihan pedagogis sintesis metode, bukan klaim statistik populasi pompa industri tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan materi Bab 1–6, 8–13, dan 16–18 ke dalam satu contoh utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke kesimpulan "fatigue" di awal tanpa memverifikasi apakah material sebenarnya memenuhi spesifikasi AISI 4140.</p>
  <p><em>Sumber: Wulpi, D. J. & Miller, B. A. (2013), Understanding How Components Fail (3rd ed.), ASM International. Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952.</em></p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Integrasi 2: Kebocoran Tabung Penukar Panas Akibat Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alur 8 tahap pada kegagalan berbantuan lingkungan dengan koordinasi pengujian kimia, metalografi, dan deposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pitting klorida, Cl-SCC, dan korosi erosi pada tabung baja tahan karat.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: kebocoran lokal pada tabung penukar panas baja tahan karat 304L berinsulasi lembap. Tahap 1–2: kumpulkan riwayat air pendingin, suhu dinding (~75 °C), dan kondisi insulasi basah. Tahap 3: PT fluoresen memetakan retak rambut luar; sampel deposit diambil pada kondisi T0 sebelum pembersihan; SEM-EDS mendeteksi puncak Cl signifikan; metalografi menunjukkan retak transgranular bercabang halus dari permukaan luar tanpa penipisan dinding merata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian tiga kaki SCC: material rentan (304L terkonfirmasi XRF/OES), lingkungan (ion Cl− dari pelindian insulasi basah terkonfirmasi EDS & analisis air), tegangan tarik (tegangan sisa pembentukan/las + operasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penutupan kasus: (1) jelaskan mengapa hipotesis erosi-korosi dan korosi merata gugur; (2) catat celah data bila riwayat kelembapan insulasi hanya tercatat 6 bulan terakhir; (3) rekomendasikan penggantian insulasi bebas klorida/jacketing kedap air serta pemetaan PT/ET pada tabung tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh keputusan uji: mengambil sampel deposit T0 sebelum mencuci tabung adalah kunci utama; jika langsung dicuci air, puncak Cl− yang menjadi bukti pemicu SCC bisa hilang terlarut. Latihan: buat diagram pohon kegagalan (FTA) ringkas untuk kebocoran tabung ini menggunakan gerbang AND tiga kaki SCC.</p>
  <h4>Batas Cakupan</h4>
  <p>Skenario adalah ilustrasi penerapan prosedur analisis gabungan untuk pembelajaran.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5–6, 8, 10–12, 15, dan 17–18 dalam konteks kegagalan lingkungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim tabung bocor karena "kualitas baja tahan karat jelek" tanpa memeriksa interaksi insulasi basah dan suhu kerja.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. Brooks, C. R., & Choudhury, A. (2002), Failure Analysis of Engineering Materials, McGraw-Hill, ISBN 978-0-07-135758-6.</em></p>
  </details>

  <details>
  <summary><h3>F. Ringkasan Penguasaan Kompetensi dan Daftar Periksa Lintas Tahap</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat bantu audit mandiri bagi analis sebelum menutup setiap proyek investigasi kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonsolidasikan delapan gerbang mutu (G1–G8) menjadi daftar periksa operasional satu halaman.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa akhir meliputi: dokumentasi lapangan berorientasi, pengamanan permukaan fraktur, urutan NDT sebelum destruktif, peta sampel G/B/P, perumusan hipotesis alternatif/FTA, triangulasi fraktografi-kimia-metalografi-mekanik, pernyataan batas bukti, serta rekomendasi spesifik yang dapat ditindaklanjuti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status kelengkapan tiap gerbang: Terpenuhi / Terpenuhi dengan Catatan Keterbatasan / Belum Terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan buku & praktik: (1) gunakan daftar periksa ini pada setiap investigasi nyata; (2) catat setiap pelajaran teknis sebagai arsip internal tim; (3) rujuk kembali Buku 13 untuk kebutuhan lapangan lanjutan dan Buku 14 untuk pembaruan FMEA/FMECA sistem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penerapan: analis memeriksa item G3 (NDT sebelum potong) dan G5 (triangulasi bukti) sebelum mempresentasikan hasil kepada tim pemeliharaan pabrik. Latihan: gunakan daftar periksa 8 gerbang untuk mengevaluasi satu laporan investigasi kegagalan publik (atau kasus historis di tempat kerja) dan identifikasi dua tahap yang paling sering terlewat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan sertifikasi kompetensi profesi resmi; berfungsi sebagai panduan praktik rekayasa terstruktur.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 56 dan mengembalikan tautan kerja sama ke Buku 13 serta Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap investigasi selesai begitu laporan PDF dikirim tanpa memastikan arsip sampel dan umpan balik FMEA telah ditindaklanjuti.</p>
  <p><em>Sumber: Miller, B. A., Shipley, R. J., Parrington, R. J., & Dennies, D. P. (Eds.) (2021), ASM Handbook Volume 11: Failure Analysis and Prevention, ASM International, DOI: 10.31399/asm.hb.v11.9781627082952. ASTM E2332-04 (Withdrawn 2004, acuan historis), Standard Practice for Investigation and Analysis of Physical Component Failures, ASTM International.</em></p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan berikut merupakan standar resmi, buku pegangan peer-reviewed, dan pedoman primer yang diverifikasi dan digunakan lintas bab dalam Blueprint Buku 56.</p>
<ul>
  <li>Miller, B. A., Shipley, R. J., Parrington, R. J., &amp; Dennies, D. P. (Eds.) (2021). <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em>. ASM International. ISBN 978-1-62708-293-8 (eISBN 978-1-62708-295-2). DOI: <code>https://doi.org/10.31399/asm.hb.v11.9781627082952</code>.</li>
  <li>Wulpi, D. J., &amp; Miller, B. A. (2013). <em>Understanding How Components Fail</em> (3rd ed.). ASM International.</li>
  <li>Brooks, C. R., &amp; Choudhury, A. (2002). <em>Failure Analysis of Engineering Materials</em>. McGraw-Hill. ISBN 978-0-07-135758-6.</li>
  <li>ASTM International (2004). <em>ASTM E2332-04: Standard Practice for Investigation and Analysis of Physical Component Failures</em> (status: <strong>Withdrawn 2004</strong>, dirujuk sebagai acuan kerangka historis).</li>
  <li>International Electrotechnical Commission (2006). <em>IEC 61025:2006 — Fault tree analysis (FTA)</em>.</li>
  <li>U.S. Nuclear Regulatory Commission (1981). <em>Fault Tree Handbook (NUREG-0492)</em>.</li>
  <li>ASTM International — Standar Pengujian Tak Merusak (NDT): <em>ASTM E165</em> &amp; <em>E1417</em> (liquid penetrant), <em>ASTM E709</em> &amp; <em>E1444/E1444M</em> (magnetic particle), serta rujukan <em>ASME BPVC Section V (Artikel 6–8)</em> dan <em>ISO 9934-1</em>.</li>
  <li>ASTM International — Standar Metalografi &amp; Uji Mekanik: <em>ASTM E3</em> (preparasi metalografi), <em>ASTM E112</em> (ukuran butir rata-rata), <em>ASTM E45</em> (inklusi baja), <em>ASTM E562</em> (hitung titik ferit), <em>ASTM E381</em> (makroetsa baja), <em>ASTM E8/E8M</em> / <em>ISO 6892-1</em> (uji tarik), <em>ASTM E18</em> (Rockwell), <em>ASTM E10</em> (Brinell), <em>ASTM E384</em> (mikroindentasi Vickers/Knoop), <em>ASTM E23</em> (impak Charpy), <em>ASTM E399</em> &amp; <em>E1820</em> (ketangguhan patah), <em>ISO 12108</em> (laju rambat retak lelah), dan <em>ASTM E139</em> (uji mulur), <em>ASTM E140</em> (tabel konversi kekerasan logam), <em>ASTM E930</em> (estimasi ukuran butir terbesar ALA), dan <em>ASTM E647</em> (pengukuran laju rambat retak lelah).</li>
  <li>ASTM International — Standar Pendukung Korosi: <em>ASTM G1</em> (acuan pembersihan dan evaluasi spesimen korosi).</li>
</ul>
</details>
