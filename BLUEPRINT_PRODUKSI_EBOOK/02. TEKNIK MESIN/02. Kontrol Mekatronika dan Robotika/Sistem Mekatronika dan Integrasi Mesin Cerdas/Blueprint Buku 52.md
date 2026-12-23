<h1>Embedded Intelligence: Edge AI di Mesin</h1>

<h2>Daftar Bab Buku 52</h2>

<p><strong>Batas Cakupan:</strong> Embedded intelligence di mesin: komputasi di tepi (edge computing); inferensi model kecil di mikrokontroler/mikroprosesor (TinyML tingkat pengantar); adaptive tuning pengantar; deteksi anomali sederhana (threshold-statistik) di mesin; keterbatasan sumber daya (memori, daya, latensi); integrasi dengan sensor data; arsitektur hybrid cloud-edge. Machine learning untuk persepsi dan grasping robot ada di Buku 35 (Kontrol Mekatronika dan Robotika); di sini inferensi model kecil di kontroler mesin. Tidak membahas machine learning dan deep learning mendalam (milik cabang Kecerdasan Artifisial dan Pembelajaran Mesin di bidang 08 Ilmu Komputer), tidak membahas pemrograman embedded rinci (milik rumpun Sistem Tertanam dan Mikrokontroler), dan tidak membahas MLOps dan model lifecycle produksi (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Konsep Embedded Intelligence dan Edge Computing pada Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran komputasi tepi di dalam kontroler mesin, pembedaannya dari cloud, serta batas cakupan buku terhadap ilmu komputer.</p>
  <details>
  <summary><h3>A. Definisi Embedded Intelligence dan Edge Computing</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi embedded intelligence dan edge computing dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perpindahan pemrosesan data cerdas dari server pusat ke kontroler fisik dekat sensor mesin.</p>
  <h4>Poin bahasan</h4><p>Arsitektur edge vs fog vs cloud, latensi lokal, ketahanan saat jaringan putus, serta efisiensi bandwidth (Warden &amp; Situnayake, 2019, Ch. 1; Bolton, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Edge inference: eksekusi model terlatih langsung di perangkat tertanam tanpa mengirim data mentah ke server luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tiga alasan utama memilih edge: (1) batas latensi (ms vs s), (2) biaya kirim data mentah, (3) ketersediaan saat internet mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor getaran motor mengirim 10 kHz × 2 byte = 20 KB/s (1,73 GB/hari). Dengan edge computing, hanya ringkasan status 10 byte/menit dikirim (14,4 KB/hari, hemat 99,999%). Latihan: Hitung volume data mentah 30 hari dari 10 motor serupa. Kunci: 1,73 × 10 × 30 = 519 GB/bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur server cloud besar atau jaringan 5G industri.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh buku dan menjadi dasar perbandingan hybrid cloud-edge pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh gelombang mentah akselerometer ke cloud untuk keputusan henti darurat yang menuntut waktu kurang dari 50 ms.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Kecerdasan Mesin: Aturan, Statistik, hingga TinyML</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spektrum kecerdasan mesin: aturan, statistik, hingga tinyml dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendekatan ambang batas tetap, statistik sederhana, dan model pembelajaran kecil sesuai kerumitan masalah.</p>
  <h4>Poin bahasan</h4><p>Hierarki metode: rule-based threshold → statistik moving z-score/EWMA → regresi/pohon keputusan kecil → neural network terkuantisasi (TinyML) (Warden &amp; Situnayake, 2019, Ch. 1-2).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip parsimoni: pilih metode paling sederhana yang memenuhi target akurasi deteksi dan batas memori MCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bertahap: coba threshold tetap dulu, naik ke statistik jika drift tinggi, dan gunakan TinyML hanya bila pola bersifat multi-dimensi kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mendeteksi pemanas overheat di atas 85 °C cukup memakai if-else threshold (4 byte RAM). Mendeteksi keausan bantalan dari spektrum getaran 3 sumbu cocok memakai model TinyML kecil (~30 KB flash). Latihan: Sebutkan 1 kelemahan jika memakai deep learning untuk tugas threshold suhu sederhana. Kunci: Boros memori, sulit diaudit saat gagal, dan perlu data latih besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan teori backpropagation atau desain arsitektur deep learning mendalam (bidang 08).</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan metode di Bab 4 (deteksi anomali) dan Bab 6 (TinyML).</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai jaringan saraf tiruan pada masalah satu ambang batas fisika sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Posisi Buku 52 di Rumpun Mekatronika dan Mesin Cerdas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada posisi buku 52 di rumpun mekatronika dan mesin cerdas dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan pembagian materi dengan Buku 35 (ML robot), Buku 49-51 (integrasi loop), dan rumpun Sistem Tertanam.</p>
  <h4>Poin bahasan</h4><p>Kaitan Buku 52 (inferensi kecil &amp; deteksi anomali mesin) dengan buku tetangga tanpa tumpang tindih (Alciatore, 2019, Ch. 11; Bolton, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Scope boundary: fokus pada keputusan tingkat kontroler mesin (1D/sinyal sensor), bukan persepsi citra 3D robot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk Bidang 08 (Ilmu Komputer) untuk pelatihan model skala besar dan MLOps produksi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pendeteksian bantalan pompa retak dari sinyal getaran pada MCU masuk ke Buku 52; segmentasi citra kamera untuk memilih apel jatuh di robot masuk ke Buku 35. Latihan: Ke mana pembahasan manajemen CI/CD siklus hidup model (MLOps) dialihkan? Kunci: Di luar cakupan seri ini.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas pembahasan tetap di ranah mekatronika terapan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta seri dari Buku 49 dan Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan klaster GPU server atau pelatihan model besar yang tak relevan dengan MCU.</p>
  </details>
  <details>
  <summary><h3>D. Peran Inferensi Lokal terhadap Keselamatan dan Determinisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada peran inferensi lokal terhadap keselamatan dan determinisme dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan modul cerdas di tepi tidak pernah menimpa atau menghalangi jalur keselamatan perangkat keras independen.</p>
  <h4>Poin bahasan</h4><p>Pemisahan peran: saran pemeliharaan / adaptive trim oleh AI vs batas keras E-stop / limit switch oleh perangkat keras (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Supervisory intelligence: modul AI hanya mengoptimalkan atau memberi alarm dini, bukan memegang wewenang keselamatan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi keluaran model dengan clamp aman dan fallback ke kontrol PID/manual klasik saat keyakinan (confidence) model rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model prediktif boleh menyarankan penurunan kecepatan konveyor 20% saat getaran naik, tetapi jika getaran melampaui batas kritis keras, relay keselamatan tetap memutus daya tanpa menunggu hasil AI. Latihan: Mengapa model statistik/ML tidak boleh menjadi satu-satunya pengendali E-stop? Kunci: Karena bersifat probabilistik dan berpotensi salah klasifikasi (false negative).</p>
  <h4>Batas Cakupan</h4><p>Detail keselamatan fungsional PL/SIL tetap berada di Buku 22 PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prinsip fail-safe pada Bab 9 dan studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan keluaran model mentah langsung menulis perintah torsi 100% ke driver tanpa pembatas keras.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Dasar Implementasi Edge Intelligence di Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur kerja dasar implementasi edge intelligence di mesin dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan tahapan berurutan dari pengumpulan data sensor mesin hingga deployment model kecil dan pemantauan.</p>
  <h4>Poin bahasan</h4><p>Tujuh tahap: (1) definisi target, (2) akuisisi data bersih, (3) ekstraksi fitur, (4) pemilihan model ringan, (5) kuantisasi, (6) deployment &amp; uji waktu nyata, (7) pemantauan drift (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Dataset representatif: rekaman kondisi normal, beban puncak, dan kondisi awal kerusakan di lingkungan mesin asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan minimal 50% waktu proyek untuk kualitas data sensor dan pengujian lapangan di luar meja lab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengumpulkan 20 menit rekaman getaran motor normal pada 3 tingkat beban dan 10 menit rekaman bantalan aus sudah cukup untuk menguji model deteksi anomali awal. Latihan: Apa dampak jika data normal hanya direkam pada beban kosong? Kunci: Saat beban penuh datang, model akan memicu false alarm karena pola getaran berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi MLOps otomatis.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan bab 2 sampai bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melatih model dari dataset publik generik lalu langsung memasangnya di mesin pabrik berbeda tanpa kalibrasi data lokal.</p>
  </details>
  <details>
  <summary><h3>F. Contoh Nyata Aplikasi Embedded Intelligence pada Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada contoh nyata aplikasi embedded intelligence pada industri dalam cakupan Bab 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas manfaat terukur penerapan edge AI ringan pada pompa, motor listrik, konveyor, dan kompresor.</p>
  <h4>Poin bahasan</h4><p>Studi ringkas kasus deteksi kavitasi pompa, ketidakseimbangan kipas, keausan mata pahat CNC, dan kebocoran udara terkompresi (Fraden, 2016, Ch. 2; Warden &amp; Situnayake, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi dini: peringatan beberapa jam hingga minggu sebelum kegagalan fungsi total (unplanned downtime).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai ekonomis sederhana: bandingkan biaya modul sensor/MCU terhadap nilai kerugian per jam berhenti mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor getaran + MCU Rp450.000 pada motor blower yang downtime-nya bernilai Rp5 juta/jam akan impas jika mencegah satu saja gangguan berdurasi 6 menit dalam setahun. Latihan: Hitung nilai kerugian jika gangguan 3 jam dapat dicegah. Kunci: Rp15 juta.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan kelas aplikasi sebelum pendalaman teknis.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca ke integrasi sensor data pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim akurasi prediksi kerusakan 100% pada presentasi tanpa data validasi lapangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Integrasi Data Sensor untuk Komputasi Tepi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara mengambil, menyaring, memotong jendela waktu (windowing), dan menyiapkan data sensor mesin agar bermakna bagi model ringan.</p>
  <details>
  <summary><h3>A. Pemilihan Kanal Sensor dan Laju Sampling yang Efisien</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan kanal sensor dan laju sampling yang efisien dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kombinasi sensor (arus, getaran, suhu, tekanan) dan laju baca minimum yang tetap menangkap tanda kegagalan.</p>
  <h4>Poin bahasan</h4><p>Prinsip Nyquist untuk fitur frekuensi (misal getaran bantalan vs suhu lambat) serta efisiensi daya sampling (Fraden, 2016, Ch. 2; Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Nyquist f_N = f_s / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan laju sampling berbeda sesuai fisika kanal (multi-rate): getaran 1-4 kHz, arus 200-500 Hz, suhu 1 Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menangkap harmonisa ketidakseimbangan rotor 50 Hz (hingga harmonisa ke-5 = 250 Hz), laju sampling minimum 500 Hz (aman pakai 1 kHz). Latihan: Apakah suhu bodi motor perlu disampling 1 kHz? Kunci: Tidak perlu; suhu berubah lambat sehingga 0,5-2 Hz sudah memadai dan menghemat CPU.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain elektronik sensor.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rantai sensor Buku 51 ke prapemrosesan fitur.</p>
  <h4>Kesalahan umum</h4><p>Menyampel semua jenis sensor pada frekuensi maksimum yang sama sehingga RAM cepat penuh oleh data suhu kembar.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi Waktu, Stempel Waktu, dan Penanganan Data Hilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sinkronisasi waktu, stempel waktu, dan penanganan data hilang dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga keselarasan waktu antar-sensor saat beberapa kanal digabungkan sebagai satu vektor masukan model.</p>
  <h4>Poin bahasan</h4><p>Penggunaan timer monotonik mikrodetik, penandaan nilai korup/NaN, dan pengabaian jendela cacat (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Window sinkron: kumpulan sampel dari semua sensor dalam rentang waktu [t_0, t_0 + W] yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memberi input nol (0,0) saat sensor gagal dibaca; tandai flag VALID=false agar model tidak mengira beban tiba-tiba nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sensor arus gagal 1 kali akibat noise SPI, interpolasi linier dipakai jika hanya 1 sampel hilang; bila lebih dari 3 sampel beruntun hilang, batalkan inferensi jendela tersebut dan picu peringatan SENSOR_ERR. Latihan: Mengapa mengganti data suhu putus dengan 0 °C merusak detektor anomali? Kunci: Lonjakan turun ke 0 °C tampak seperti anomali ekstrem palsu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi NTP/PTP antar-gedung.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas input bagi Bab 3 (ekstraksi fitur).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data arus sekarang dengan data getaran dari 2 detik lalu akibat buffering tak sinkron.</p>
  </details>
  <details>
  <summary><h3>C. Windowing Sinyal: Ukuran Jendela dan Overlap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada windowing sinyal: ukuran jendela dan overlap dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih panjang jendela waktu dan tumpang tindih (overlap) agar respons deteksi cepat namun estimasi statistik stabil.</p>
  <h4>Poin bahasan</h4><p>Kompromi ukuran jendela W: jendela terlalu pendek bising secara statistik, jendela terlalu panjang memperlambat alarm (Warden &amp; Situnayake, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah geser (stride/hop): H = W · (1 - overlap); waktu pembaruan keputusan = H detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan overlap 50% pada deteksi getaran/arus agar transisi kerusakan di perbatasan jendela tetap tertangkap utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada f_s = 1.000 Hz, jendela N = 500 sampel berdurasi 0,50 s. Dengan overlap 50% (hop 250 sampel), keputusan anomali diperbarui setiap 0,25 s. Latihan: Berapa ukuran buffer float32 untuk 1 kanal jendela 500 sampel? Kunci: 500 × 4 byte = 2.000 byte (≈2 KB RAM).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi wavelet kontinu penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar ekstraksi fitur waktu dan frekuensi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai jendela 10 detik untuk melindungi pisau CNC patah yang merusak benda kerja dalam 0,5 detik.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi dan Skalabilitas Fitur di Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada normalisasi dan skalabilitas fitur di mikrokontroler dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetarakan rentang angka antar-sensor (misal suhu 80 °C vs getaran 0,02 g) agar fitur kecil tidak tertelan fitur besar.</p>
  <h4>Poin bahasan</h4><p>Standardisasi Z-score (x-μ)/σ dan normalisasi min-max menggunakan parameter konstan hasil kalibrasi (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Z-score: z = (x - μ) / σ; pastikan σ lebih dari 0 (tambah ε kecil misal 10⁻⁶ untuk mencegah bagi nol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung μ dan σ dari data normal saat pelatihan, simpan sebagai konstanta tetap (const) di flash MCU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Getaran normal memiliki μ = 0,15 g dan σ = 0,03 g. Nilai baru 0,24 g menghasilkan z = (0,24-0,15)/0,03 = +3,0 (sinyal penyimpangan kuat). Latihan: Berapa z-score bila bacaan 0,18 g? Kunci: +1,0 (masih dalam rentang normal).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup penskalaan sederhana ringan CPU.</p>
  <h4>Keterkaitan</h4><p>Diperlukan langsung oleh Bab 4 (deteksi anomali) dan Bab 6 (TinyML).</p>
  <h4>Kesalahan umum</h4><p>Menghitung ulang μ dan σ dari satu jendela kecil yang sedang rusak sehingga kerusakan tampak normal.</p>
  </details>
  <details>
  <summary><h3>E. Pembersihan Outlier Acak dan Debouncing Alarm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembersihan outlier acak dan debouncing alarm dalam cakupan Bab 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah satu lonjakan noise listrik singkat memicu alarm palsu dan menghentikan mesin produksi.</p>
  <h4>Poin bahasan</h4><p>Filter median 3-5 titik, logika konfirmasi M-dari-N jendela berturut-turut, dan histeresis reset alarm (Bolton, 2019, Ch. 3.4; Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>M-dari-N alarm: nyalakan peringatan hanya jika minimal M dari N jendela terakhir dinyatakan anomali (misal 3 dari 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur waktu konfirmasi lebih pendek untuk risiko merusak cepat dan lebih panjang untuk peringatan perawatan lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu ketukan palu teknisi di rangka mesin menyebabkan lonjakan getaran sesaat 1 jendela. Dengan aturan 3-dari-5 jendela, lonjakan tunggal diabaikan sehingga tidak ada alarm palsu. Latihan: Jika 1 jendela diperbarui setiap 0,25 s, berapa waktu tunda minimum aturan 3-dari-3? Kunci: 0,75 s.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 sebelum masuk ke ekstraksi fitur di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Mengurangi false positive di Bab 4 dan Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Langsung mematikan mesin pada 1 sampel ekstrem tunggal tanpa verifikasi berulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ekstraksi Fitur Ringan pada Domain Waktu dan Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan ringkas yang memadatkan ratusan sampel sensor mentah menjadi beberapa angka deskriptif hemat memori.</p>
  <details>
  <summary><h3>A. Fitur Statistik Domain Waktu: Mean, RMS, Variance, dan Peak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fitur statistik domain waktu: mean, rms, variance, dan peak dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besaran energi dan simpangan sinyal dalam satu lintasan loop (single-pass) tanpa menyimpan riwayat panjang.</p>
  <h4>Poin bahasan</h4><p>Rumus rata-rata, RMS energi getaran/arus, nilai puncak, dan varians bergulir (Fraden, 2016, Ch. 2; Warden &amp; Situnayake, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>RMS = √[(1/N) Σ x_i²]; Peak = max(|x_i|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinyal ber-offset DC (seperti arus motor), kurangkan rata-rata dulu bila ingin mengukur energi riak getaran murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Empat sampel getaran [0,1; -0,2; 0,3; -0,2] g → Σx² = 0,01+0,04+0,09+0,04 = 0,18 → RMS = √(0,18/4) = 0,212 g dan Peak = 0,30 g. Latihan: Jika seluruh amplitudo sinyal naik dua kali lipat, berapa RMS dan Peak barunya? Kunci: RMS = 0,424 g dan Peak = 0,60 g.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik orde tinggi yang tidak sensitif untuk data kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan utama detektor anomali Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung RMS pada sinyal yang masih tercampur bias gravitasi 1 g akselerometer tanpa menghilangkan komponen DC.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Bentuk Sinyal: Crest Factor dan Kurtosis Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rasio bentuk sinyal: crest factor dan kurtosis ringkas dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi munculnya dentuman singkat tajam (impuls kerusakan bantalan) sebelum nilai RMS total naik drastis.</p>
  <h4>Poin bahasan</h4><p>Definisi crest factor (Peak/RMS) dan kepekaan kurtosis terhadap lonjakan impuls (Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Crest Factor: CF = Peak / RMS (untuk sinus murni CF = √2 ≈ 1,414).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila CF melonjak jauh di atas baseline (misal dari 1,5 menjadi 4,0) padahal RMS masih normal, curigai cacat permukaan awal pada bantalan atau gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal getaran normal memiliki Peak = 0,30 g dan RMS = 0,20 g (CF = 1,5). Muncul retak kecil sehingga Peak melonjak ke 0,80 g namun RMS baru 0,22 g → CF = 3,64 (+143%!). Latihan: Mengapa CF efektif untuk deteksi dini? Kunci: Karena impuls singkat sangat menaikkan nilai puncak jauh sebelum energi rata-rata RMS berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas envelope demodulation tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fitur energi pada Subbab 3A.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan nol saat mesin benar-benar diam (RMS ≈ 0) tanpa pengaman ambang minimum.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Frekuensi Hemat: FFT Kecil dan Algoritma Goertzel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada analisis frekuensi hemat: fft kecil dan algoritma goertzel dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil energi pada frekuensi khusus (seperti kecepatan putar 1× RPM atau jala-jala 50 Hz) tanpa beban FFT besar.</p>
  <h4>Poin bahasan</h4><p>Kompleksitas FFT N·log2(N) dibanding Goertzel O(N) untuk melacak beberapa frekuensi target saja (Alciatore, 2019, Ch. 8; Warden &amp; Situnayake, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi frekuensi FFT: Δf = f_s / N (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan algoritma Goertzel saat Anda hanya peduli pada 1-4 pita frekuensi tertentu agar RAM dan siklus CPU jauh lebih hemat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada f_s = 1.000 Hz dan N = 256 sampel, resolusi bin FFT adalah Δf = 1.000/256 = 3,91 Hz. Untuk motor 1.800 rpm (30 Hz), energi ketidakseimbangan terkonsentrasi di bin ke-8 (≈31,3 Hz). Latihan: Berapa N yang diperlukan pada f_s = 1.000 Hz untuk mendapat resolusi sekitar 1 Hz? Kunci: N = 1.024 sampel (jendela ≈1,02 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan aljabar radix-2 Cooley-Tukey.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam klasifikasi suara/getaran pada Bab 6 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jendela waktu sangat singkat tanpa menyadari resolusi frekuensi menjadi terlalu lebar untuk memisahkan harmonisa.</p>
  </details>
  <details>
  <summary><h3>D. Energi Pita Frekuensi (Spectral Band Energy) sebagai Fitur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada energi pita frekuensi (spectral band energy) sebagai fitur dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan energi spektrum ke dalam 3-5 pita lebar agar input model stabil terhadap fluktuasi kecil RPM.</p>
  <h4>Poin bahasan</h4><p>Pita frekuensi rendah (ketidakseimbangan), menengah (misalignment/roda gigi), dan tinggi (gesekan/bantalan) (Warden &amp; Situnayake, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pita B_k = Σ |X[m]|² untuk bin m di dalam rentang pita k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompresi fitur: ubah 128 bin FFT mentah menjadi hanya 4-6 fitur energi pita sehingga ukuran model menyusut drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spektrum 128 bin (0-500 Hz) diringkas menjadi 4 pita: 0-50 Hz, 50-150 Hz, 150-300 Hz, dan 300-500 Hz. Jumlah masukan model turun dari 128 menjadi hanya 4 angka (-96,9%). Latihan: Mengapa energi pita lebih tahan pergeseran kecil kecepatan motor dibanding satu bin tunggal? Kunci: Karena sedikit pergeseran RPM tetap jatuh di dalam rentang pita yang sama.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan fitur hemat daya di MCU.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung model TinyML di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh 512 bin FFT mentah ke MCU RAM kecil sehingga model menjadi bengkak dan mudah overfitting.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Beban Komputasi Ekstraksi Fitur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi beban komputasi ekstraksi fitur dalam cakupan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran siklus CPU dan RAM yang dipakai tahap fitur agar tidak mengganggu loop kontrol utama.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya hitung RMS (≈2N operasi), Goertzel (≈3N per frekuensi), dan FFT real-valued pada MCU ARM Cortex-M (Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase CPU fitur: U_feat = (t_ekstraksi / t_hop) × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga total waktu ekstraksi fitur + inferensi ≤ 10-20% waktu hop agar tugas kontrol waktu nyata tidak terdampak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jendela hop t_hop = 250 ms, ekstraksi 5 fitur waktu dan 1 FFT 256 titik di MCU 80 MHz memakan waktu 1,8 ms → U_feat = 1,8/250 = 0,72% CPU (sangat ringan!). Latihan: Jika hop diperpendek menjadi 10 ms dan FFT besar memakan 4 ms, berapa U_feat? Kunci: 40% (terlalu besar untuk tugas pemantauan latar).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3 sebelum membahas deteksi anomali Bab 4.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan anggaran sumber daya Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur waktu inferensi model jaringan saraf sambil melupakan waktu perhitungan FFT di depannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Deteksi Anomali Sederhana Berbasis Threshold dan Statistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan metode deteksi penyimpangan ringan, transparan, dan tidak memerlukan dataset kerusakan besar untuk mulai bekerja.</p>
  <details>
  <summary><h3>A. Threshold Statis dan Dinamis Berdasarkan Kondisi Beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada threshold statis dan dinamis berdasarkan kondisi beban dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas alarm tetap yang sederhana dari batas adaptif yang mengikuti mode kecepatan atau beban mesin.</p>
  <h4>Poin bahasan</h4><p>Ambang tunggal, ambang berlapis (peringatan vs kritis), serta lookup-table batas berdasarkan RPM/arus (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 1.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Threshold dinamis: batas atas y_max(v) = a + b · v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan histeresis reset (misal aktif di 80 °C, padam di 75 °C) agar alarm tidak berkedip cepat di sekitar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Getaran motor kipas normal adalah 0,10 g pada 600 rpm dan 0,30 g pada 1.800 rpm. Memakai satu batas tetap 0,25 g memicu alarm palsu saat kecepatan tinggi; memakai batas dinamis per kecepatan (0,18 g dan 0,42 g) akurat di seluruh mode. Latihan: Tentukan suhu reset ideal jika alarm aktif pada 85 °C dengan histeresis 6 °C. Kunci: 79 °C.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup metode batas fisik &amp; statistik ringan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fitur Bab 3 menuju skor statistik di Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu threshold global pada mesin multi-kecepatan sehingga alarm selalu berisik di mode cepat.</p>
  </details>
  <details>
  <summary><h3>B. Deteksi Anomali Z-Score dan Pita 3-Sigma</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada deteksi anomali z-score dan pita 3-sigma dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa jauh kondisi mesin saat ini menyimpang dari rata-rata kondisi normal dalam satuan standar deviasi.</p>
  <h4>Poin bahasan</h4><p>Rumus Z-score, aturan empiris 3-sigma (99,7% data normal), serta deteksi satu sisi vs dua sisi (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Anomali ditandai bila |z| lebih dari k (umumnya k = 3 untuk peringatan, k = 4 untuk alarm kuat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring data pemanasan awal (warm-up) sebelum menghitung baseline μ dan σ agar rentang normal tidak melebar berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus normal mesin pada beban tunak memiliki μ = 2,00 A dan σ = 0,08 A. Pita 3σ = [1,76; 2,24] A. Saat arus naik ke 2,36 A, nilai z = (2,36-2,00)/0,08 = +4,5 (anomali kuat!). Latihan: Jika σ terlalu kecil (0,01 A) akibat mesin baru diuji 1 menit, apa risikonya? Kunci: Perubahan beban kecil saja memicu banyak alarm palsu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi statistik berekor berat non-parametrik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fitur ter-normalisasi dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan batas 2σ (sekitar 5% false alarm) pada sistem yang menghasilkan 100 keputusan per menit.</p>
  </details>
  <details>
  <summary><h3>C. Pemantauan Pergeseran Lambat: EWMA dan CUSUM Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemantauan pergeseran lambat: ewma dan cusum ringkas dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap keausan perlahan atau drift kecil yang belum menembus ambang batas 3σ tunggal.</p>
  <h4>Poin bahasan</h4><p>Exponentially Weighted Moving Average (EWMA) dan akumulasi selisih CUSUM untuk deteksi perubahan mean kecil (Bolton, 2019, Ch. 6.7).</p>
  <h4>Definisi &amp; notasi</h4><p>EWMA: s_t = λ·x_t + (1-λ)·s_{t-1}, dengan 0,05 ≤ λ ≤ 0,25.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan CUSUM satu sisi: S_t = max(0, S_{t-1} + (x_t - μ_0 - k_ref)); picu peringatan bila S_t mencapai atau melewati ambang H (S_t ≥ H).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus normal μ_0 = 2,00 A, k_ref = 0,05 A, ambang H = 0,50 A. Bila arus naik tipis ke 2,15 A (di bawah batas 3σ 2,24 A!), setiap siklus S bertambah +0,10 A sehingga tepat di siklus ke-5 alarm drift berbunyi! Latihan: Berapa siklus yang dibutuhkan jika arus hanya naik ke 2,10 A? Kunci: Tambahan +0,05/siklus → 10 siklus.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar ringkas; rancangan peta kendali statistik penuh berada di rumpun Pengendalian Kualitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi lonjakan cepat Subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan reset nilai S_t setelah pemeliharaan/penggantian suku cadang selesai.</p>
  </details>
  <details>
  <summary><h3>D. Jarak Mahalanobis atau Multi-Sensor Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jarak mahalanobis atau multi-sensor sederhana dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kombinasi tidak wajar antar dua sensor walau masing-masing sensor masih berada dalam batas normal sendiri-sendiri.</p>
  <h4>Poin bahasan</h4><p>Gagasan korelasi suhu-arus atau tekanan-aliran, serta deteksi penyimpangan titik dari awan operasi normal 2D (Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor anomali gabungan sederhana (Euclidean terstandardisasi): D = √(z_1² + z_2² + ... + z_p²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skor D saat kondisi gagal muncul sebagai kombinasi (misal arus naik tinggi tetapi suhu tetap sangat rendah/sensor putus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban tinggi, normalnya arus tinggi (z_I = +2) disertai suhu tinggi (z_T = +2). Jika z_I = +2,5 tetapi z_T = -2,0, secara terpisah keduanya masih di bawah ±3, namun selisih gabungan menunjukkan ketidakwajaran pendingin atau sensor suhu lepas. Latihan: Hitung skor D untuk (z_1 = 3, z_2 = 4). Kunci: √(9+16) = 5,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi matriks kovarians besar untuk puluhan dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju model klasifikasi ringan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memantau setiap sensor secara terpisah saja sehingga kegagalan hubungan antar-variabel terlewat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Akurasi Deteksi: False Alarm vs Missed Detection</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi akurasi deteksi: false alarm vs missed detection dalam cakupan Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kualitas detektor anomali menggunakan precision, recall, dan biaya nyata dari setiap jenis kesalahan.</p>
  <h4>Poin bahasan</h4><p>Trade-off sensitivitas ambang: ambang terlalu ketat menaikkan false positive; ambang terlalu longgar menaikkan false negative (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Precision = TP/(TP+FP); Recall = TP/(TP+FN).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk proteksi mesin mahal, utamakan recall tinggi sambil meredam false alarm memakai logika konfirmasi M-dari-N (Bab 2E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 20 kejadian anomali nyata, sistem mendeteksi 18 (TP=18, FN=2) dan mengeluarkan 6 alarm palsu (FP=6). Maka Recall = 18/20 = 90% dan Precision = 18/24 = 75%. Latihan: Jika ambang diperketat sehingga TP=20, FN=0, dan FP=30, berapakah Recall dan Precision barunya? Kunci: Recall 100%, Precision 40% (operator mulai jenuh mengabaikan alarm).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum membahas keterbatasan sumber daya perangkat keras di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai metrik evaluasi di seluruh studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan detektor anomali hanya dari persentase 'akurasi total' saat 99% data adalah normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keterbatasan Sumber Daya: Memori, Daya, dan Latensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantisasi batas keras mikrokontroler (Flash, SRAM, siklus CPU, dan daya baterai) sebelum merancang atau memilih model TinyML.</p>
  <details>
  <summary><h3>A. Anggaran Memori Flash dan SRAM pada Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran memori flash dan sram pada mikrokontroler dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bobot model, buffer sensor, arena tensor, dan stack RTOS muat dengan nyaman di memori cip.</p>
  <h4>Poin bahasan</h4><p>Pemisahan Flash (kode + bobot tetap) vs SRAM (buffer fitur + aktivasi sementara), serta batas cadangan aman ≥25% (Warden &amp; Situnayake, 2019, Ch. 2 &amp; Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan RAM total = RAM_firmware + RAM_buffer_sensor + RAM_tensor_arena.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan margin keamanan SRAM agar tidak terjadi stack overflow saat interrupt bersarang terjadi bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MCU memiliki 256 KB Flash dan 64 KB SRAM. Firmware + driver sudah memakai 140 KB Flash dan 28 KB SRAM. Sisa anggaran untuk model (jika cadangan 25% dihitung dari sisa ruang bebas) maksimal ~87 KB Flash dan ~27 KB SRAM; bila cadangan 25% dihitung dari total memori (seperti di Bab 12C), sisa aman adalah 52 KB Flash dan 20 KB SRAM. Latihan: Jika model membutuhkan 40 KB RAM arena, apakah muat? Kunci: Tidak muat (28+40 = 68 KB melebihi 64 KB).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen memori eksternal SDRAM/PSRAM Linux.</p>
  <h4>Keterkaitan</h4><p>Menjadi kendala keras utama bagi pemilihan ukuran model di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek ukuran berkas bobot `.tflite` di Flash dan lupa menghitung SRAM aktivasi sementara.</p>
  </details>
  <details>
  <summary><h3>B. Kuantisasi Model: Float32 ke Int8 dan Dampaknya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kuantisasi model: float32 ke int8 dan dampaknya dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memangkas ukuran model hingga 4× dan mempercepat inferensi di MCU tanpa FPU melalui kuantisasi bilangan bulat 8-bit.</p>
  <h4>Poin bahasan</h4><p>Pemetaan nilai float x ke int8 q lewat skala S dan titik nol Z, serta trade-off penyusutan akurasi kecil (~0,5-2%) (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dekuantisasi: x ≈ S · (q - Z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji ulang akurasi model int8 pada dataset validasi nyata sebelum menggantikan versi float32.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model 40.000 parameter dalam float32 memakan 160 KB Flash; setelah kuantisasi int8 ukurannya menyusut menjadi 40 KB Flash (-75%) dan perkalian integer berjalan 3-4× lebih cepat. Latihan: Hitung ukuran RAM buffer 1.000 sampel bila diubah dari float32 menjadi int16. Kunci: Dari 4.000 byte turun ke 2.000 byte (-50%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas quantization-aware training tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan penerapan Bab 6 pada MCU berbiaya rendah.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kuantisasi int8 memakai data kalibrasi acak sehingga rentang sinyal asli terpotong.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran Latensi Inferensi dan Batas Waktu Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran latensi inferensi dan batas waktu nyata dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin satu eksekusi inferensi selesai jauh sebelum sampel atau jendela berikutnya datang.</p>
  <h4>Poin bahasan</h4><p>Total latensi keputusan = t_window + t_feature + t_inference + t_action, serta penggunaan profiling siklus timer hardware (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan determinisme: t_eksekusi_terburuk (WCET) ≤ periode_hop × 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu inferensi nyata di target MCU (bukan di PC pengembang!) menggunakan timer DWT/hardware.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jendela hop berlangsung setiap 50 ms. Ekstraksi fitur butuh 3 ms dan inferensi int8 butuh 8 ms → total 11 ms (22% dari hop, sangat aman). Latihan: Jika model yang lebih besar butuh 62 ms pada hop 50 ms, apa yang terjadi? Kunci: Jendela menumpuk (overrun) dan keputusan terlambat semakin jauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi akselerator NPU khusus.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 4 (latensi loop) di Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kecepatan inferensi di laptop x86 lalu berasumsi MCU 120 MHz hanya sedikit lebih lambat.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Daya dan Umur Baterai untuk Node Sensor Nirkabel</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran daya dan umur baterai untuk node sensor nirkabel dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konsumsi energi gabungan antara tidur dalam (deep sleep), bangun baca sensor, inferensi, dan transmisi radio.</p>
  <h4>Poin bahasan</h4><p>Arus rata-rata siklus tidur-bangun serta perbandingan energi kirim radio vs energi hitung lokal (Warden &amp; Situnayake, 2019, Ch. 1; Alciatore, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus rata-rata: I_avg = (Σ I_i · t_i) / Σ t_i; umur baterai (jam) ≈ Kapasitas_mAh / I_avg_mA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi durasi radio aktif dengan mengirim hanya hasil klasifikasi (1-4 byte) atau hanya saat anomali terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Node baterai 2.000 mAh menghabiskan rata-rata 0,05 mA saat tidur (99% waktu), dan saat inferensi+radio rata-rata menyumbang 0,35 mA → I_avg = 0,40 mA. Umur baterai ≈ 2.000 / 0,40 = 5.000 jam (≈208 hari). Latihan: Jika radio terus aktif mengirim data mentah sehingga I_avg naik ke 4,0 mA, berapa umur baterainya? Kunci: 500 jam (≈21 hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian energy harvesting getaran/surya.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan argumen efisiensi cloud vs edge dari Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Mengira CPU idle tanpa mode sleep sudah hemat daya padahal tetap menarik belasan miliampere.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Optimasi Bertingkat Saat Sumber Daya Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi optimasi bertingkat saat sumber daya tidak cukup dalam cakupan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan urutan penyederhanaan model dan pipeline sebelum memutuskan mengganti MCU ke kelas lebih mahal.</p>
  <h4>Poin bahasan</h4><p>Urutan 5 langkah hemat: (1) turunkan f_s seperlunya, (2) kurangi jumlah fitur, (3) kuantisasi int8, (4) pangkas ukuran/lapisan model, (5) naikkan kelas MCU (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off biaya BOM vs waktu rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila produk hanya dibuat 1-5 unit khusus, menaikkan kelas MCU Rp30.000 sering lebih ekonomis daripada mengoptimasi kode berminggu-minggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 10.000 unit massal, menghemat Rp25.000 per MCU lewat kuantisasi int8 dan pengurangan fitur menghemat Rp250 juta total. Untuk 2 unit riset, memakai MCU lebih besar menghemat 2 minggu kerja. Latihan: Tentukan langkah optimasi pertama bila model int8 masih kebesaran 2× di RAM. Kunci: Kurangi jumlah fitur/ukuran jendela atau pangkas jumlah neuron per lapisan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum masuk ke TinyML pengantar di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesadaran batas perangkat keras pada seluruh Bab 6-16.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan berminggu-minggu memeras kode pada prototipe tunggal bernilai ratusan juta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: TinyML Tingkat Pengantar di Kontroler Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kelas model kecil (pohon keputusan, regresi ringan, dan jaringan saraf mungil) yang praktis dijalankan di mikrokontroler.</p>
  <details>
  <summary><h3>A. Model Klasik Super Ringan: Regresi Linier dan Pohon Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada model klasik super ringan: regresi linier dan pohon keputusan dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model interpretatif berukuran kurang dari beberapa kilobyte yang sangat cepat dan mudah diaudit insinyur mesin.</p>
  <h4>Poin bahasan</h4><p>Konversi persamaan linier atau aturan if-else decision tree/random forest kecil menjadi kode C murni (Warden &amp; Situnayake, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Regresi linier: ŷ = w_0 + w_1·x_1 + ... + w_p·x_p (hanya p perkalian dan p penjumlahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan kedalaman terbatas (depth ≤ 5) agar perilaku setiap cabang tetap dapat diverifikasi manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model deteksi panas bearing memakai regresi 3 fitur (arus, RPM, suhu ruang) hanya butuh 4 angka float (16 byte Flash) dan selesai dalam kurang dari 1 μs. Latihan: Berapa maksimal jumlah simpul daun (leaves) pada pohon biner ber-kedalaman 4? Kunci: 2⁴ = 16 daun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pelatihan gradient boosting kompleks (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Menjadi opsi pertama sebelum beralih ke jaringan saraf tiruan pada Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pohon keputusan cepat hanya karena tren neural network lebih populer.</p>
  </details>
  <details>
  <summary><h3>B. Jaringan Saraf Mungil (MLP &amp; 1D-CNN Ringkas) untuk Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jaringan saraf mungil (mlp &amp; 1d-cnn ringkas) untuk sinyal dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal struktur arsitektur neural paling kecil yang sanggup memproses fitur spektral atau urutan singkat sinyal sensor.</p>
  <h4>Poin bahasan</h4><p>Peran lapisan dense kecil (MLP) untuk fitur tabular dan 1D-CNN mungil untuk pola getaran/arus langsung (Warden &amp; Situnayake, 2019, Ch. 7 &amp; Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parameter 1 lapisan dense: P = (n_in + 1) × n_out.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah parameter dan perkalian-akumulasi (MAC) sebelum mulai melatih model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MLP dengan 6 fitur input, 16 neuron tersembunyi, dan 3 kelas output (normal, aus, macet) memiliki (6+1)×16 + (16+1)×3 = 112 + 51 = 163 parameter (hanya 163 byte dalam int8!). Latihan: Hitung jumlah parameter bila lapisan tersembunyi diperbesar menjadi 64 neuron. Kunci: (7×64) + (65×3) = 448 + 195 = 643 parameter.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Vision Transformer atau model bahasa besar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung anggaran memori Bab 5A-5B.</p>
  <h4>Kesalahan umum</h4><p>Memakai lapisan tersembunyi 512 neuron untuk hanya 6 fitur masukan sehingga langsung overfitting.</p>
  </details>
  <details>
  <summary><h3>C. Autoencoder Kecil untuk Deteksi Anomali Tanpa Label Rusak</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada autoencoder kecil untuk deteksi anomali tanpa label rusak dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempelajari cara melatih model mungil hanya dari data operasi normal dan memakai galat rekonstruksi sebagai skor anomali.</p>
  <h4>Poin bahasan</h4><p>Konsep encoder-bottleneck-decoder, perhitungan MSE rekonstruksi, dan penetapan ambang alarm (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Reconstruction error: E = (1/p) Σ (x_i - x̂_i)².</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ambang anomali dari persentil ke-99 galat rekonstruksi pada data normal validasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Autoencoder dilatih pada 5 fitur pompa normal dengan MSE normal ≤0,02. Saat muncul kavitasi, pola fitur berubah dan model gagal merekonstruksi (MSE melonjak ke 0,18 → 9× ambang!). Latihan: Mengapa autoencoder cocok untuk mesin baru yang belum pernah rusak? Kunci: Karena pelatihan hanya membutuhkan rekaman data operasi sehat.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; teori autoencoder variasional berada di Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi anomali statistik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan autoencoder mengenali jenis kerusakan spesifik padahal ia hanya menandai 'berbeda dari normal'.</p>
  </details>
  <details>
  <summary><h3>D. Alur Deployment: Ekspor Model ke Runtime MCU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur deployment: ekspor model ke runtime mcu dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami proses mengubah model terlatih menjadi array byte C++ dan menjalankannya secara deterministik tanpa sistem operasi berat.</p>
  <h4>Poin bahasan</h4><p>Konsep runtime ringan (seperti TensorFlow Lite Micro atau kode C statis), alokasi arena statis (tanpa malloc), dan uji paritas hasil (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Static allocation: seluruh memori model dipesan di waktu kompilasi agar bebas fragmentasi heap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji paritas: masukkan 10 vektor uji yang sama ke model PC dan ke MCU; pastikan selisih keluaran kurang dari 1-2%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil probabilitas kelas 'aus' di PC adalah 0,842; di MCU int8 terbaca 0,836 (selisih 0,006, lulus uji paritas). Latihan: Mengapa alokasi dinamis `malloc()` dihindari dalam loop mesin jangka panjang? Kunci: Berisiko fragmentasi memori dan kegagalan alokasi acak setelah mesin menyala berminggu-minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan API pemrograman firmware spesifik satu vendor MCU.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan offline dengan implementasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai model di mesin tanpa menguji kesamaan angka output antara PC dan mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Memilih Statistik Sederhana vs TinyML</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan memilih statistik sederhana vs tinyml dalam cakupan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan matriks perbandingan cepat agar desainer memilih teknologi paling tepat guna dan hemat perawatan.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemilihan berdasarkan jumlah sensor, keterpisahan pola, jumlah data berlabel, dan beban komputasi (Warden &amp; Situnayake, 2019, Ch. 2; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas: pilih statistik jika ≤2 variabel dan batas jelas; pilih TinyML jika ≥3 fitur berinteraksi non-linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan alasan pemilihan agar tim penerus memahami mengapa kompleksitas model ditambahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemantauan suhu oli hidrolik memakai EWMA (10 baris kode, mudah dijelaskan ke teknisi). Klasifikasi 4 suara kerusakan gearbox memakai 1D-CNN/MLP kecil (lebih akurat memisahkan pola spektrum). Latihan: Mana yang lebih mudah diaudit saat terjadi alarm palsu? Kunci: Model threshold/statistik atau pohon keputusan dangkal.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum masuk ke adaptive tuning di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan keputusan studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Memilih model black-box rumit saat aturan fisika jelas sudah memberi akurasi 98%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Adaptive Tuning Tingkat Pengantar pada Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyesuaikan parameter kontrol secara terbatas dan aman saat beban, gesekan, atau suhu mesin berubah.</p>
  <details>
  <summary><h3>A. Gain Scheduling Berdasarkan Kondisi Operasi Terukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada gain scheduling berdasarkan kondisi operasi terukur dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan beberapa set parameter PID teruji ke rentang kecepatan, massa, atau diameter gulungan mesin.</p>
  <h4>Poin bahasan</h4><p>Tabel jadwal gain (lookup table) berbasis variabel penjadwal terukur (RPM, berat, jari-jari) dan interpolasi linier antar-titik (Åström &amp; Murray, 2021, Ch. 11; Ogata, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Gain scheduling: penyesuaian otomatis K_p, K_i, K_d sesuai titik kerja diketahui tanpa optimasi online berisiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kestabilan di setiap titik ekstrem dan transisi halus antar-wilayah jadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin penggulung memakai K_p = 1,2 saat diameter penuh (R = 0,25 m), K_p = 0,6 saat menengah (R = 0,15 m), dan K_p = 0,25 saat hampir habis (R = 0,05 m). Latihan: Dengan interpolasi linier, berapa K_p pada R = 0,20 m? Kunci: 0,90.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori Linear Parameter-Varying (LPV) lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengalaman studi kasus mesin cetak Buku 51.</p>
  <h4>Kesalahan umum</h4><p>Mengganti gain secara melompat kasar tanpa interpolasi sehingga muncul sentakan arus saat melewati batas.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Otomatis Skala Beban (Load-Aware Trim)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyesuaian otomatis skala beban (load-aware trim) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai estimasi torsi/arus saat akselerasi untuk memperkirakan massa beban baru dan menyesuaikan feedforward.</p>
  <h4>Poin bahasan</h4><p>Estimasi inersia kasar dari rasio torsi rata-rata terhadap percepatan saat langkah awal gerak (Åström &amp; Murray, 2021, Ch. 11; Bolton, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi massa efektif: m̂ = (F_ukur - F_gesek) / a_aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi pembaruan m̂ dalam rentang fisik masuk akal [m_min, m_max] dan saring dengan rata-rata bergerak lambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan angkat mengangkat kotak baru; gaya ukur saat akselerasi 2 m/s² adalah 34 N dengan gesekan 4 N → m̂ = (34-4)/2 = 15 kg. Feedforward disesuaikan otomatis untuk menghemat overshoot. Latihan: Apa bahaya jika pembagian dilakukan saat percepatan mendekati nol (jelajah konstan)? Kunci: Pembagian dengan angka sangat kecil memicu lonjakan estimasi liar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Recursive Least Squares (RLS) matriks penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integrasi sensor Bab 2 dengan adaptasi kontrol.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui parameter feedforward dari satu sampel akselerasi bising tanpa batas atas/bawah.</p>
  </details>
  <details>
  <summary><h3>C. Kompensasi Drift Termal dan Gesekan Secara Perlahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kompensasi drift termal dan gesekan secara perlahan dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan offset nol atau batas daya awal seiring pemanasan ruang mesin agar performa tetap konsisten sepanjang giliran kerja.</p>
  <h4>Poin bahasan</h4><p>Koreksi offset otomatis (auto-zero) saat mesin benar-benar diam dan kalibrasi ulang gesekan statis lambat (Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Auto-zero: hanya dijalankan saat status FSM = IDLE_STABLE dan tidak ada beban luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan batas pergeseran maksimum per jam agar kerusakan sensor tidak tersamarkan sebagai 'drift normal'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Load cell timbangan mengalami drift +15 g saat suhu ruang naik 10 °C. Saat konveyor kosong selama 3 s di status IDLE, auto-zero memulihkan nol ke ±1 g. Jika drift mendadak lebih dari 200 g, picu FAULT_SENSOR. Latihan: Mengapa auto-zero tidak boleh berjalan saat ada barang di atas timbangan? Kunci: Berat barang tersebut akan terhapus dan terbaca nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup koreksi lambat dalam batas aman.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemantauan EWMA Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan auto-zero menelan kebocoran atau kerusakan fisik perlahan hingga melampaui batas aman.</p>
  </details>
  <details>
  <summary><h3>D. Batas Aman Adaptasi (Safety Guardrails)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas aman adaptasi (safety guardrails) dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang pagar pembatas keras agar proses adaptive tuning tidak pernah membawa mesin ke kondisi osilasi atau kelebihan arus.</p>
  <h4>Poin bahasan</h4><p>Batas min/max parameter PID, deteksi osilasi darurat, dan tombol kembali cepat ke parameter default (golden fallback) (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter clamping: K_min ≤ K_adapt ≤ K_max (misal ±30% dari nilai nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Apabila variance error naik 2× setelah penyesuaian adaptif, batalkan pembaruan dan kembalikan ke nilai golden baseline.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gain nominal K_p = 2,0 dijaga dalam rentang adaptif [1,4; 2,6]. Ketika muncul osilasi 10 Hz selama 0,5 s, sistem langsung mengunci kembali K_p = 2,0 dan memberi peringatan ADAPT_ABORT. Latihan: Berapa batas persen ±30% dari K_i nominal 0,50? Kunci: [0,35; 0,65].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori robust adaptive control Lyapunov penuh.</p>
  <h4>Keterkaitan</h4><p>Menegakkan prinsip keselamatan Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan algoritma adaptif mengubah gain tanpa batas atas sehingga satu gangguan besar memicu ledakan osilasi.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Adaptive Tuning Pengantar Layak Dipakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kapan adaptive tuning pengantar layak dipakai dalam cakupan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keseimbangan manfaat versus risiko pemeliharaan saat menambahkan penyesuaian parameter otomatis.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemilihan: variasi beban/lingkungan lebih dari 30%, waktu henti tuning manual mahal, serta tersedia fallback stabil (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika beban selalu tetap dalam ±10%, kontrol PID statis teruji biasanya lebih andal dan mudah dirawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari gain scheduling statis sebelum mempertimbangkan adaptasi online.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konveyor paket dengan massa 1-25 kg cocok memakai load-aware trim. Oven uji skala kecil berbeban seragam cukup memakai PI statis. Latihan: Sebutkan 1 keuntungan besar gain scheduling dibanding adaptasi online. Kunci: Perilakunya deterministik dan dapat diuji di seluruh titik kerja sebelum produksi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum membahas deteksi drift dan validasi di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan keputusan studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambah kompleksitas adaptasi online pada mesin yang masalah aslinya hanyalah baut kendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Arsitektur Hybrid Cloud-Edge untuk Mesin Cerdas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pembagian tugas optimal antara pemrosesan waktu nyata di tepi mesin dan analitik jangka panjang di cloud.</p>
  <details>
  <summary><h3>A. Pembagian Beban Kerja: Apa di Edge dan Apa di Cloud</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembagian beban kerja: apa di edge dan apa di cloud dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tanggung jawab yang tepat: keputusan milidetik di edge, pelatihan ulang dan tren armada di cloud.</p>
  <h4>Poin bahasan</h4><p>Fungsi edge (inferensi, alarm lokal, kontrol aman) vs fungsi cloud (dasbor armada, histori tahunan, pelatihan model baru) (Warden &amp; Situnayake, 2019, Ch. 1; Bolton, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip lokal-otonom: mesin wajib tetap bekerja aman dan mendeteksi anomali dasar meski koneksi cloud putus berhari-hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim hanya fitur ringkas, skor anomali, dan cuplikan pendek saat peristiwa penting terjadi (event-triggered upload).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiap 60 detik, edge mengirim 120 byte JSON ringkas (RMS getaran, suhu, arus, skor anomali). Saat anomali terdeteksi, ia mengunggah 2 detik gelombang mentah (4 KB) untuk analisis pakar di cloud. Latihan: Bandingkan pemakaian kuota seluler per bulan untuk pengiriman ringkas 120 byte/menit. Kunci: 120 × 60 × 24 × 30 ≈ 5,18 MB/bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur AWS/GCP/Azure cloud secara teknis.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan Bab 1A.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan mesin berhenti beroperasi hanya karena kabel jaringan LAN pabrik terputus.</p>
  </details>
  <details>
  <summary><h3>B. Buffering Lokal Saat Koneksi Terputus (Store-and-Forward)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada buffering lokal saat koneksi terputus (store-and-forward) dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hilangnya rekaman tren kerusakan penting selama jaringan internet atau Wi-Fi pabrik sedang mati.</p>
  <h4>Poin bahasan</h4><p>Penggunaan ring buffer di Flash/SD card lokal, stempel waktu sinkron, dan pengiriman ulang berurutan saat online (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas offline: T_offline = Ruang_buffer_byte / Laju_data_byte_per_detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kebijakan timpa data tertua (FIFO ring buffer) bila ruang penuh agar rekaman terbaru selalu terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ruang buffer lokal 1 MB menampung ringkasan 120 byte/menit selama 1.048.576 / 120 = 8.738 menit (≈6,07 hari offline penuh tanpa kehilangan data!). Latihan: Berapa lama daya tahan offline jika laju naik menjadi 10× lipat? Kunci: ≈14,6 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol MQTT broker penuh.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketahanan operasional di lingkungan industri.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data langsung ke memori utama tanpa batas sehingga disk/flash penuh dan menghentikan firmware.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan Model dan Parameter ke Mesin Secara Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembaruan model dan parameter ke mesin secara aman dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep pembaruan bobot model ringan di tepi dengan mekanisme verifikasi integritas dan rollback.</p>
  <h4>Poin bahasan</h4><p>Validasi checksum/hash sebelum aktivasi, partisi ganda A/B, serta uji coba terbatas (canary) sebelum rilis massal (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Rollback otomatis: kembali ke versi model lama jika versi baru gagal melewati uji kesehatan awal di mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah memperbarui model saat mesin sedang berada pada status RUN berbeban berbahaya; tunggu status IDLE aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model deteksi anomali baru diunggah ke slot B saat mesin IDLE, diverifikasi checksum SHA-256-nya, lalu dijalankan berdampingan (shadow mode) selama 1 jam sebelum menggantikan slot A. Latihan: Apa manfaat shadow mode sebelum mengaktifkan model baru penuh? Kunci: Membandingkan alarm model baru terhadap model lama tanpa mengganggu operasi produksi.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak membahas pipeline MLOps produksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung keamanan siklus pembaruan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menimpa langsung berkas model aktif saat daya rentan padam tanpa salinan cadangan.</p>
  </details>
  <details>
  <summary><h3>D. Privasi, Keamanan Dasar, dan Validasi Data Lintas Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada privasi, keamanan dasar, dan validasi data lintas jaringan dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamankan saluran komunikasi antara mesin tepi dan server agar data atau parameter tidak mudah dimanipulasi.</p>
  <h4>Poin bahasan</h4><p>Prinsip dasar komunikasi terenkripsi (TLS), autentikasi perangkat, serta validasi batas angka pesan yang diterima edge (Alciatore, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Zero-trust input: setiap perintah batas/parameter yang datang dari jaringan wajib dicek ulang rentang amannya oleh MCU.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan jaringan operasional mesin (OT) dari jaringan internet umum (IT) menggunakan gateway atau firewall.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Server mengirim pembaruan ambang getaran baru 999 g akibat salah ketik; kode edge menolak nilai tersebut karena melebihi batas fisik konfigurasi (maks 5 g). Latihan: Sebutkan 1 alasan mengapa enkripsi dasar penting pada laporan mesin. Kunci: Mencegah penyadapan atau pemalsuan status kesehatan mesin di jaringan bersama.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan keamanan siber OT/ICS IEC 62443 penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur hybrid di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerima perintah remote langsung untuk mengubah gain PID tanpa validasi rentang maupun status aman.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Arsitektur Hybrid untuk Armada Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan arsitektur hybrid untuk armada mesin dalam cakupan Bab 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan cetak biru ringkas komunikasi satu hingga puluhan mesin yang memakai kombinasi edge dan cloud.</p>
  <h4>Poin bahasan</h4><p>Diagram alir data sensor → edge MCU → gateway pabrik → cloud analitik → umpan balik operator/pemeliharaan (Bolton, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan laju: 1.000 Hz (loop lokal), 4 Hz (deteksi edge), 0,02 Hz (telemetri cloud).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan kontrak format data (nama field, satuan SI, versi skema) antara edge dan cloud.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu gateway pabrik mengumpulkan telemetri dari 20 mesin pompa lewat RS-485/Ethernet lokal dan mengunggah ringkasan terpadu tiap menit ke dasbor pusat. Latihan: Mengapa satu gateway lebih rapi daripada memberi modem seluler ke tiap pompa? Kunci: Hemat biaya kartu/modem, lebih mudah diamankan di satu titik, dan memudahkan manajemen pembaruan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum membahas ketahanan dan manajemen galat model di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada studi kasus armada pompa di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan langsung puluhan mikrokontroler mesin ke internet publik tanpa gateway atau pengamanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Keandalan, Drift Data, dan Kegagalan Model di Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa model yang akurat di laboratorium bisa menurun performanya di pabrik dan cara mendeteksinya sejak dini.</p>
  <details>
  <summary><h3>A. Memahami Data Drift dan Concept Drift pada Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada memahami data drift dan concept drift pada mesin dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pergeseran wajar akibat musim/suhu/keausan komponen dari perubahan perilaku mendadak akibat perbaikan mesin.</p>
  <h4>Poin bahasan</h4><p>Data drift (distribusi input bergeser), concept drift (hubungan input-status berubah), serta pengaruh penggantian suku cadang (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline drift: kenaikan perlahan rata-rata fitur normal (misal suhu ruang naik dari 22 °C ke 34 °C di musim kemarau).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak rata-rata harian setiap fitur utama dan bandingkan dengan distribusi saat pelatihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah teknisi mengganti belt konveyor baru yang lebih kaku, frekuensi getaran normal bergeser dari 45 Hz ke 52 Hz sehingga model lama berbunyi terus (false alarm). Latihan: Tindakan apa yang wajib dilakukan setelah servis besar mesin? Kunci: Catat peristiwa perawatan dan lakukan kalibrasi ulang baseline data normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma domain adaptation deep learning.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep EWMA Bab 4C ke pemantauan model.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan model tanpa pemantauan distribusi input bertahun-tahun lalu heran mengapa alarm palsu membanjir.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Kepercayaan (Confidence) dan Mode Ragu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada indikator kepercayaan (confidence) dan mode ragu dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah model mengambil keputusan tegas saat pola data masukan berada di luar pengalaman pelatihannya.</p>
  <h4>Poin bahasan</h4><p>Pembacaan margin probabilitas kelas teratas vs kedua, serta status UNKNOWN/UNCERTAIN saat masukan ekstrem (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang keyakinan: terima keputusan otomatis hanya jika probabilitas maksimum p_max ≥ 0,70 (contoh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila output jatuh di zona ragu (0,40-0,70), catat sebagai sampel untuk ditinjau manusia alih-alih langsung memicu aksi keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model 3 kelas memberi keluaran [normal: 0,42; aus: 0,38; macet: 0,20]. Nilai p_max hanya 0,42 sehingga status ditandai 'TIDAK YAKIN / TINJAU' dan sistem kembali ke aturan batas aman klasik. Latihan: Apa dampak jika kita selalu memakai kelas `argmax` tanpa ambang kepercayaan? Kunci: Kondisi baru yang belum pernah dikenal dipaksa masuk ke salah satu label secara menyesatkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik Bayesian neural networks berat.</p>
  <h4>Keterkaitan</h4><p>Menopang prinsip fail-safe Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai keluaran softmax 0,95 otomatis menjamin kepastian 95% pada data di luar distribusi.</p>
  </details>
  <details>
  <summary><h3>C. Fallback Otomatis ke Kontrol dan Proteksi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fallback otomatis ke kontrol dan proteksi klasik dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang mekanisme pengalihan mulus dari logika cerdas ke aturan deterministik klasik saat modul AI gagal.</p>
  <h4>Poin bahasan</h4><p>Heartbeat pemantau tugas AI, batas keras fisik independen, serta perpindahan status ke mode SAFE_CLASSIC (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Graceful fallback: saat modul inferensi timeout/crash, kontrol PID dan threshold batas keras tetap bekerja tanpa henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji jalur fallback secara rutin dalam prosedur FAT dengan sengaja menghentikan sementara tugas AI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tugas TinyML gagal selesai dalam batas 50 ms atau mengembalikan NaN, watchdog tugas AI mematikan keluaran AI dan mempertahankan kontrol PI klasik dengan alarm AI_OFFLINE. Latihan: Sebutkan 1 hal yang wajib tetap aktif meski mode AI_OFFLINE menyala. Kunci: Threshold batas keras (overcurrent, overheat, E-stop).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas redundansi server dual-cluster.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D dengan keandalan operasional.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan seluruh lini produksi hanya karena fitur prediktif pemeliharaan mengalami galat memori.</p>
  </details>
  <details>
  <summary><h3>D. Mengatasi Ketidakseimbangan Data (Normal 99% vs Rusak 1%)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengatasi ketidakseimbangan data (normal 99% vs rusak 1%) dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa akurasi tinggi bisa menipu dan cara menyusun data validasi yang adil untuk mesin industri.</p>
  <h4>Poin bahasan</h4><p>Oversampling data kerusakan jarang, fokus pada Precision-Recall, serta uji menggunakan kejadian kegagalan terpisah per mesin (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Base rate bias: jika 99% data normal, model bodoh yang selalu menjawab 'normal' tetap mendapat akurasi 99% namun gagal 100% mendeteksi rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan data latih dan uji berdasarkan hari atau unit mesin yang berbeda (bukan diacak antar-jendela bersebelahan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data uji diacak dari rekaman 1 menit yang sama memberi akurasi 99,5% (data leakage!). Saat diuji pada rekaman hari berikutnya, akurasi nyata turun menjadi 78%. Latihan: Metrik apa yang lebih jujur daripada akurasi saat kerusakan hanya 1% data? Kunci: Recall (sensitivitas tangkap rusak), Precision, atau skor F1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas GAN sintetis data rusak mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 4E dengan praktik validasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Membagi data deret waktu berurutan secara acak sehingga jendela yang hampir identik bocor ke set latih dan set uji.</p>
  </details>
  <details>
  <summary><h3>E. Bias Lingkungan Uji Lab vs Kondisi Pabrik Sebenarnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bias lingkungan uji lab vs kondisi pabrik sebenarnya dalam cakupan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan getaran lantai, suhu, dan interferensi listrik yang menyebabkan performa lapangan jatuh.</p>
  <h4>Poin bahasan</h4><p>Validasi lintas kondisi: beban ringan-penuh, suhu pagi-siang, mesin tetangga menyala, dan variasi tegangan suplai (Fraden, 2016, Ch. 2; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain shift: perbedaan sifat sinyal antara meja laboratorium tenang dan lantai produksi sesungguhnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan fase pengamatan pasif (shadow run) di pabrik asli minimal 1-2 minggu sebelum mengaktifkan alarm produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model suara motor yang dilatih di ruang sunyi menghasilkan 40 false alarm/hari di pabrik karena suara mesin press di sebelahnya ikut masuk ke mikrofon. Latihan: Mengapa akselerometer kontak bodi sering lebih unggul dari mikrofon udara di pabrik bising? Kunci: Lebih kebal terhadap suara ruangan dari mesin tetangga.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum masuk ke verifikasi &amp; pengujian di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penting bagi semua studi kasus Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem siap pakai hanya dari rekaman 5 menit di ruang laboratorium sepi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengujian dan Validasi Embedded Intelligence di Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan metode pengujian terstruktur untuk membuktikan ketepatan deteksi, batas memori/waktu, dan keamanan fallback pada target MCU.</p>
  <details>
  <summary><h3>A. Uji Paritas Offline-ke-Perangkat (Host vs Target MCU)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji paritas offline-ke-perangkat (host vs target mcu) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil perhitungan fitur dan inferensi model di mikrokontroler identik dengan acuan di komputer.</p>
  <h4>Poin bahasan</h4><p>Pemberian 20-50 vektor uji tetap (golden vectors) melalui UART/debug ke MCU dan perbandingan selisih keluaran (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat kuantisasi maksimum: ε_max = max |y_PC - y_MCU|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan kriteria lulus paritas (misal ε_max ≤ 0,02 untuk skor probabilitas 0-1 dan kecocokan label ≥ 98%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji 50 sampel pada MLP deteksi anomali menunjukkan 49/50 label identik (98%) dan ε_max = 0,014 (lulus). Satu sampel berbeda berada dekat batas keputusan 0,50. Latihan: Apa penyebab paling umum bila hasil PC dan MCU berbeda jauh? Kunci: Salah urutan normalisasi μ/σ, bug casting tipe data int8/float, atau salah panjang jendela FFT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas framework unit test perangkat lunak lengkap.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan proses deployment Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Memercayai bahwa kode kompilasi tanpa error otomatis menghasilkan hitungan matematika yang sama dengan skrip Python.</p>
  </details>
  <details>
  <summary><h3>B. Profiling Nyata: Waktu Eksekusi, Stack, dan Puncak Memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada profiling nyata: waktu eksekusi, stack, dan puncak memori dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur pemakaian sumber daya aktual pada kondisi beban terburuk agar tidak terjadi overrun atau crash tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran DWT cycle counter, pola watermark stack, dan uji bersamaan dengan interupsi kontrol motor/komunikasi (Alciatore, 2019, Ch. 7; Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Stack high-water mark: titik pemakaian stack maksimum sepanjang uji jalan penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Targetkan sisa ruang stack bebas ≥ 25% dan waktu inferensi terburuk ≤ 50% batas periode hop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MCU 100 MHz, 120.000 siklus DWT setara 1,2 ms. Uji 10.000 inferensi mencatat rata-rata 1,18 ms dan puncak 1,35 ms (aman pada hop 50 ms). Sisa stack bebas 32%. Latihan: Jika waktu rata-rata 12 ms namun puncak 55 ms pada hop 50 ms, apa yang harus diperiksa? Kunci: Interupsi lain yang menyela atau konflik akses bus memori.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profiler perangkat keras trace ETM mahal.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi anggaran Bab 5A-5C secara empiris.</p>
  <h4>Kesalahan umum</h4><p>Mengecek pemakaian RAM hanya dari laporan statis compiler tanpa mengukur puncak stack saat runtime.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketahanan (Stress Test) dan Simulasi Gangguan Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada uji ketahanan (stress test) dan simulasi gangguan sensor dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi perilaku sistem saat sensor diberi noise tinggi, sinyal datar/putus, atau paket komunikasi hilang.</p>
  <h4>Poin bahasan</h4><p>Injeksi sinyal ekstrem (NaN, 0 konstan, lonjakan maksimum) untuk memastikan filter, debouncer, dan fallback bekerja aman (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario wajib: (1) sensor lepas, (2) nilai mentok atas/bawah, (3) getaran kejut eksternal, (4) restart daya mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada skenario gangguan yang membuat tugas AI memicu reset MCU atau mematikan loop kontrol utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat sinyal getaran diputus (bacaan 0,000 konstan), sistem menandai SENSOR_FAULT dalam 0,5 s, menghentikan inferensi, dan tetap menjaga alarm batas suhu fisik aktif. Latihan: Mengapa uji 'restart daya mendadak' penting untuk model/data di memori Flash? Kunci: Memastikan log atau baseline tidak korup saat daya mati di tengah penulisan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian EMC/ESD ruang terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi prinsip Bab 9B-9C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji model memakai file CSV bersih tanpa pernah menyuntikkan gangguan sensor nyata.</p>
  </details>
  <details>
  <summary><h3>D. Shadow Mode di Lapangan Sebelum Alarm Diaktifkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada shadow mode di lapangan sebelum alarm diaktifkan dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan model diam-diam di mesin produksi asli untuk mengukur tingkat alarm palsu nyata tanpa mengganggu operator.</p>
  <h4>Poin bahasan</h4><p>Pencatatan keputusan AI secara paralel dengan sistem lama selama 1-2 minggu dan peninjauan log bersama teknisi lapangan (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>False alarm rate lapangan: jumlah peringatan palsu per 100 jam operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan alarm langsung ke operator hanya bila tingkat false alarm sudah turun di bawah target yang disepakati (misal ≤1/minggu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di minggu pertama shadow mode, muncul 12 alarm palsu tepat setiap jam 12:00 saat kompresor pusat menyala. Tim menyesuaikan filter pita frekuensi dan konfirmasi 4-dari-5 jendela; minggu kedua alarm palsu turun menjadi 0. Latihan: Mengapa shadow mode jauh lebih murah daripada langsung menyalakan auto-stop? Kunci: Tidak ada produksi yang terhenti sia-sia akibat alarm palsu saat kalibrasi awal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas platform A/B testing web.</p>
  <h4>Keterkaitan</h4><p>Menutup celah bias lab-ke-pabrik Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan auto-stop produksi di hari pertama tanpa pernah memantau pola alarm di lingkungan asli.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Kartu Model Ringkas (Machine Model Card)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dokumentasi kartu model ringkas (machine model card) dalam cakupan Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat batas kemampuan, sensor yang dipakai, kondisi operasi sah, dan metrik uji agar pengguna memahami batas alat.</p>
  <h4>Poin bahasan</h4><p>Isi 1 halaman: tujuan deteksi, daftar fitur/satuan, rentang RPM/suhu sah, ukuran Flash/SRAM, hasil recall/precision, dan tanggal kalibrasi ulang (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Model card: identitas teknis sederhana yang melekat pada satu versi firmware mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui model card setiap kali ada revisi bobot, perubahan sensor, atau penyesuaian ambang alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model card mencatat 'hanya valid untuk pompa sentrifugal 1.400-1.500 rpm, suhu fluida 20-60 °C; recall anomali 92%, false alarm ≤0,5/minggu'. Latihan: Mengapa mencatat rentang RPM sah itu krusial? Kunci: Agar teknisi tidak salah memasang firmware tersebut pada pompa ber-kecepatan 3.000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum integrasi penuh di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjamin keterlacakan dokumentasi sesuai VDI 2206.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan model terlatih tanpa catatan parameter normalisasi, versi data, dan batas kondisi operasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Integrasi dengan Kontroler Mesin dan Sistem Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyatuan hasil inferensi edge dengan antarmuka HMI operator, kode galat, dan alur tindak lanjut pemeliharaan.</p>
  <details>
  <summary><h3>A. Merancang Keluaran yang Mudah Dipahami Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada merancang keluaran yang mudah dipahami operator dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan skor probabilitas abstrak menjadi pesan status, kode warna, dan tindakan praktis bagi teknisi.</p>
  <h4>Poin bahasan</h4><p>Peta status 4 tingkat (Hijau: Normal, Kuning: Pantau/Drift, Oranye: Jadwalkan Servis, Merah: Bahaya Keras) (Alciatore, 2019, Ch. 11; Bolton, 2019, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Actionable alert: peringatan yang menyebut lokasi, tingkat keparahan, dan langkah pemeriksaan pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menampilkan angka probabilitas mentah seperti '0,731' tanpa konteks kepada operator lini produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pesan 'Anomali: 0,88' diganti menjadi 'PERINGATAN: Getaran bantalan depan naik +45% (3 hari tren). Jadwalkan pelumasan / cek kelonggaran.' Latihan: Sebutkan 1 informasi waktu yang membantu teknisi menilai urgensi. Kunci: Durasi atau jumlah jendela berturut-turut sejak tren anomali dimulai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain grafis UI/UX aplikasi web.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keluaran Bab 4 dan Bab 6 ke aksi manusia nyata.</p>
  <h4>Kesalahan umum</h4><p>Membanjiri layar HMI dengan puluhan alarm teknis samar sehingga operator mematikan seluruh suara peringatan.</p>
  </details>
  <details>
  <summary><h3>B. Protokol Ringkas Pengiriman Status ke PLC/SCADA atau Gateway</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada protokol ringkas pengiriman status ke plc/scada atau gateway dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan struktur paket data kompak antara node edge MCU dan kontroler utama mesin atau SCADA.</p>
  <h4>Poin bahasan</h4><p>Peta register Modbus RTU/TCP atau bingkai CAN (status byte, skor anomali 0-100%, kode galat, CRC) (Bolton, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesehatan 0-100: mudah dipetakan ke register integer 16-bit tanpa konflik format float antar-perangkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan penghitung detak jantung (heartbeat counter) yang naik tiap siklus agar PLC tahu bila node edge macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Paket 8 byte berisi: Heartbeat (1 B), Status (1 B), Skor Anomali 0-100 (1 B), RMS Getaran uint16 (2 B), Suhu uint16 (2 B), CRC (1 B). Latihan: Jika heartbeat berhenti berubah selama 3 s, status apa yang harus ditampilkan PLC? Kunci: NODE_EDGE_OFFLINE (peringatan non-kritis, kontrol utama tetap aman).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server SCADA pabrik penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8A dengan sistem otomasi eksisting.</p>
  <h4>Kesalahan umum</h4><p>Mengirim string teks panjang lewat Modbus RTU lambat padahal cukup 4 register numerik.</p>
  </details>
  <details>
  <summary><h3>C. Pencatatan Peristiwa dan Siklus Umpan Balik Teknisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pencatatan peristiwa dan siklus umpan balik teknisi dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat mekanisme sederhana agar teknisi dapat menandai apakah suatu alarm benar kerusakan atau alarm palsu.</p>
  <h4>Poin bahasan</h4><p>Penambahan tombol atau catatan kode hasil inspeksi (Valid / Palsu / Servis Selesai) untuk meningkatkan dataset versi berikutnya (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Closed-loop data improvement: setiap alarm nyata yang terverifikasi memperkaya mutu data kalibrasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan pilihan alasan cepat (misal: bantalan aus, baut kendur, beban tidak normal, alarm palsu) agar pencatatan tidak merepotkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam 3 bulan, tercatat 5 peringatan oranye; 4 terkonfirmasi baut dudukan motor kendor dan 1 akibat suara mesin sebelah. Rasio ketepatan lapangan nyata = 80%. Latihan: Apa langkah tepat setelah 1 alarm palsu akibat suara luar dicatat? Kunci: Tambahkan rekaman tersebut sebagai kelas normal pada pembaruan dataset berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem CMMS penuh.</p>
  <h4>Keterkaitan</h4><p>Membantu meminimalkan data drift Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menghapus log alarm setiap kali mesin di-restart sehingga pola gangguan berulang tak pernah dipelajari.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan Biaya Total Kepemilikan (TCO) Node Edge AI</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pertimbangan biaya total kepemilikan (tco) node edge ai dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah penghematan waktu henti dan perawatan sebanding dengan biaya perangkat keras, integrasi, dan perawatan model.</p>
  <h4>Poin bahasan</h4><p>Perhitungan sederhana biaya node (sensor + MCU + instalasi) dibanding penghematan downtime tahunan (Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Payback period = Biaya_investasi / Penghematan_bulanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prioritaskan pemasangan edge intelligence pertama kali pada mesin bottleneck (paling sering berhenti dan paling mahal downtime-nya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Investasi pemasangan sensor getaran + edge MCU untuk 1 mesin kritis Rp3,5 juta. Jika mengurangi downtime 2 jam/tahun senilai Rp10 juta/tahun, payback ≈ 4,2 bulan. Latihan: Apakah layak memasang sistem Rp3,5 juta pada kipas murah seharga Rp300 ribu yang mudah diganti 5 menit? Kunci: Tidak layak secara ekonomi; cukup perawatan ganti berkala.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis akuntansi NPV/IRR penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi nilai ekonomis Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor mahal di semua mesin tanpa mempertimbangkan dampak finansial kerusakan tiap mesin.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Integrasi Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa kesiapan integrasi sistem dalam cakupan Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh komponen fisik, perangkat lunak, HMI, dan prosedur tindak lanjut selaras sebelum aktivasi.</p>
  <h4>Poin bahasan</h4><p>Verifikasi 6 butir: paritas model, WCET &amp; stack aman, fallback teruji, shadow mode selesai, label HMI jelas, model card tersimpan (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Readiness gate: izin formal mengaktifkan peringatan edge AI pada operasi produksi harian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan simulasi singkat dengan operator mengenai arti warna status dan langkah saat alarm oranye muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keenam butir lulus verifikasi; operator memahami bahwa status kuning berarti jadwal cek pada pergantian shift, bukan tekan E-stop panik. Latihan: Siapa yang wajib diberitahu saat ambang deteksi diubah? Kunci: Operator lini, teknisi pemeliharaan, dan penanggung jawab dokumen model card.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum masuk ke latihan terhitung dan studi kasus di Bab 12-16.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh konsep Bab 1-10 menjadi kesiapan produksi.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan sistem cerdas baru di lantai produksi tanpa memberi pengarahan singkat kepada operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terhitung Edge Intelligence dan Sumber Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan anggaran memori, kuantisasi int8, EWMA/Z-score, dan energi baterai yang dibutuhkan sebelum menyusun studi kasus.</p>
  <details>
  <summary><h3>A. Latihan Menghitung Ukuran Data, RAM Buffer, dan Kuota Cloud</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan menghitung ukuran data, ram buffer, dan kuota cloud dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan memori serta bandwidth antara streaming data mentah dan pengiriman fitur edge.</p>
  <h4>Poin bahasan</h4><p>Konversi frekuensi sampling, ukuran tipe data, dan durasi jendela ke byte/KB/MB (Warden &amp; Situnayake, 2019, Ch. 1; Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran buffer = kanal × f_s × durasi_s × byte_per_sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio kompresi = Data_mentah / Data_ringkasan_edge.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 3 kanal getaran (int16, 2 byte) pada 2 kHz menghasilkan 12.000 byte/s (1,04 GB/hari). Jika dikirim hanya 8 fitur float32 setiap 10 s (32 byte/10 s = 276 KB/hari), rasio penghematan lebih dari 3.700×. Latihan: Hitung ukuran RAM buffer untuk jendela 0,5 s dari 3 kanal int16 tersebut. Kunci: 3 × 2.000 × 0,5 × 2 = 6.000 byte (≈5,86 KB).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup overhead paket TCP/TLS secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 1A dan Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah kanal sensor (sumbu X, Y, Z) saat menghitung RAM buffer.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Deteksi Anomali Z-Score dan CUSUM Manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan deteksi anomali z-score dan cusum manual dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan langkah hitung manual skor Z dan akumulasi CUSUM pada deret data arus pompa singkat.</p>
  <h4>Poin bahasan</h4><p>Perhitungan μ, σ, z_i, dan S_t untuk membedakan lonjakan sesaat dari pergeseran lambat (Fraden, 2016, Ch. 2; Bolton, 2019, Ch. 6.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Z = (x - μ)/σ; S_t = max(0, S_{t-1} + (x_t - μ - k_ref)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kapan ambang |z| lebih dari 3 terlampaui dan kapan CUSUM S_t melewati H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus normal μ = 5,0 A, σ = 0,2 A, k_ref = 0,1 A, H = 0,6 A. Deret baru: [5,2; 5,3; 5,3; 5,4] A. Z-score berturut-turut: [+1,0; +1,5; +1,5; +2,0] (belum ada yang menembus 3σ!). Namun CUSUM: S_1=0,1; S_2=0,3; S_3=0,5; S_4=0,8 → ALARM DRIFT di titik ke-4! Latihan: Hitung S_5 jika nilai ke-5 kembali normal 5,0 A. Kunci: max(0, 0,8 + (5,0 - 5,0 - 0,1)) = 0,7 A.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemahaman mekanisme satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 4B-4C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CUSUM tidak bekerja hanya karena nilai sesaat masih di bawah 3σ.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Estimasi Parameter, Flash, dan SRAM Model MLP Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan estimasi parameter, flash, dan sram model mlp kecil dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelayakan pemasangan jaringan saraf mungil ke mikrokontroler kelas menengah (64 KB SRAM, 256 KB Flash).</p>
  <h4>Poin bahasan</h4><p>Jumlah parameter dense layer, ukuran bobot float32 vs int8, serta margin SRAM 25% (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>P = Σ (n_in,l + 1) × n_out,l.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan P dengan 4 byte untuk float32 atau 1 byte untuk int8, lalu tambahkan overhead runtime (~10-20 KB).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: MLP 8 → 24 → 12 → 3 memiliki (9×24) + (25×12) + (13×3) = 216 + 300 + 39 = 555 parameter (555 byte bobot int8, hanya ~0,2% Flash 256 KB!). Latihan: Jika ada tambahan buffer 4 KB dan overhead runtime 15 KB, apakah total SRAM masih muat bila firmware dasar 25 KB dari 64 KB? Kunci: 25 + 4 + 15 = 44 KB (sisa 20 KB / 31%, sangat aman!).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan estimasi memori CNN 2D besar.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5A-5B dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya ukuran array bobot lalu lupa menambahkan overhead arena runtime.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menghitung Precision, Recall, dan Biaya Salah Alarm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan menghitung precision, recall, dan biaya salah alarm dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi dua kandidat ambang detektor anomali menggunakan jumlah TP, FP, FN, dan estimasi biaya pabrik.</p>
  <h4>Poin bahasan</h4><p>Perhitungan Precision, Recall, dan perbandingan biaya downtime vs inspeksi manual sia-sia (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total = (FP × C_inspeksi) + (FN × C_rusak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih ambang dengan biaya total terendah, bukan semata angka akurasi tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: C_inspeksi = Rp200 ribu, C_rusak = Rp10 juta. Ambang A (TP=9, FN=1, FP=10) → biaya = 2 juta + 10 juta = Rp12 juta. Ambang B (TP=10, FN=0, FP=25) → biaya = 5 juta + 0 = Rp5 juta (Ambang B jauh lebih hemat!). Latihan: Hitung Recall kedua ambang. Kunci: Ambang A = 90%; Ambang B = 100%.</p>
  <h4>Batas Cakupan</h4><p>Sederhana untuk perbandingan dua pilihan ambang.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Memilih ambang yang meminimalkan jumlah alarm palsu walau membiarkan kerusakan bernilai puluhan juta lolos.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Anggaran Arus Rata-Rata Node Sensor Baterai</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada latihan anggaran arus rata-rata node sensor baterai dalam cakupan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan umur baterai node pemantau getaran nirkabel pada skenario tidur-bangun periodik.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan muatan aktif (sampling + FFT + inferensi + kirim) dan arus tidur (deep sleep) dalam satu siklus 60 s (Warden &amp; Situnayake, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg = (Σ I_i · t_i) / T_siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor derating kapasitas baterai ~80% untuk variasi suhu dan penuaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siklus 60 s: tidur 59,8 s @ 0,02 mA (1,196 mA·s); aktif hitung 0,15 s @ 15 mA (2,25 mA·s); kirim radio 0,05 s @ 40 mA (2,0 mA·s). Total 5,446 mA·s / 60 s → I_avg = 0,091 mA. Dengan baterai 2.400 mAh (efektif 1.920 mAh), umur ≈ 21.100 jam (≈2,4 tahun). Latihan: Bagian mana yang menyumbang arus terbesar meski waktunya sangat singkat? Kunci: Aktif hitung (41%) dan radio (37%) jauh melampaui tidur (22%).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum masuk ke studi kasus penuh Bab 13-16.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arus tidur karena tampak sangat kecil (20 μA) pada siklus yang berlangsung bertahun-tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Kasus 1: Deteksi Keausan Bantalan Motor Listrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan alur penuh dari pemasangan akselerometer hingga klasifikasi TinyML ringan pada motor pompa industri.</p>
  <details>
  <summary><h3>A. Karakteristik Getaran Normal vs Bantalan Aus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada karakteristik getaran normal vs bantalan aus dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan perubahan sinyal RMS, Crest Factor, dan energi pita tinggi saat bola bantalan mulai mengelupas.</p>
  <h4>Poin bahasan</h4><p>Pola impuls getaran frekuensi tinggi (300-1.000 Hz) saat retak mikro bantalan muncul sebelum panas badan motor naik (Fraden, 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kondisi target: Normal, Kurang Pelumas/Aus Awal, dan Cacat Parah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemasangan baut langsung (stud mount) untuk menangkap getaran di atas 500 Hz secara bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Motor 1.500 rpm (25 Hz) dalam keadaan sehat memiliki RMS 0,18 g dan CF 1,6. Saat aus awal, RMS naik tipis ke 0,22 g namun CF melonjak ke 3,4 dan energi pita 300-500 Hz naik 3×. Latihan: Mengapa menempel akselerometer dengan selotip busa dua sisi merusak data? Kunci: Busa bertindak sebagai peredam getaran frekuensi tinggi sehingga sinyal cacat hilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus frekuensi cacat BPFO/BPFI bantalan secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Membuka studi kasus utama pertama pada Bab 13-16.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau suhu permukaan motor sehingga bantalan sudah hancur sebelum alarm panas berbunyi.</p>
  </details>
  <details>
  <summary><h3>B. Pipeline Akuisisi, Windowing, dan Ekstraksi 6 Fitur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pipeline akuisisi, windowing, dan ekstraksi 6 fitur dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan laju sampling 2 kHz, jendela 512 sampel, overlap 50%, dan 6 fitur hemat CPU.</p>
  <h4>Poin bahasan</h4><p>Fitur terpilih: RMS, Peak, Crest Factor, energi pita 1 (0-100 Hz), pita 2 (100-350 Hz), pita 3 (350-800 Hz) (Warden &amp; Situnayake, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Hop waktu: 256 sampel pada 2 kHz = 128 ms antar-keputusan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan parameter μ dan σ tiap fitur dari 2 jam rekaman operasi sehat pada tiga tingkat beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: RAM buffer 512 sampel int16 (1.024 byte) + buffer FFT 512 float (2.048 byte) total hanya 3 KB SRAM. Latihan: Berapa resolusi frekuensi bin FFT 512 sampel pada 2.000 Hz? Kunci: 2.000 / 512 = 3,91 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan 1 sumbu radial akselerometer.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2C dan Bab 3A-3D.</p>
  <h4>Kesalahan umum</h4><p>Tidak memvalidasi arah pemasangan sumbu sensitif sensor sehingga getaran radial tidak terekam optimal.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Model: Autoencoder vs MLP Int8</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan model: autoencoder vs mlp int8 dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keduanya untuk situasi data kerusakan langka (hanya sehat) vs data 3 kelas berlabel tersedia.</p>
  <h4>Poin bahasan</h4><p>Ukuran memori, waktu inferensi, dan akurasi klasifikasi kedua model pada MCU 120 MHz (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>MLP int8 (6 → 16 → 8 → 3): (7×16)+(17×8)+(9×3) = 275 parameter (275 byte bobot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Autoencoder di awal instalasi (saat belum ada riwayat rusak), lalu naik ke MLP bila label kerusakan sudah terkumpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Autoencoder awal berhasil menangkap 91% anomali tanpa contoh rusak. Setelah 3 kejadian bantalan aus tercatat, MLP 275 parameter membedakan 'aus awal' vs 'parah' dengan recall 96% dalam 0,15 ms. Latihan: Berapa kali lebih cepat inferensi 0,15 ms dibanding waktu hop 128 ms? Kunci: 853 kali lebih cepat (utilisasi hanya 0,12%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur CNN 2D spektrogram berat.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6B-6C.</p>
  <h4>Kesalahan umum</h4><p>Menunda pemasangan sistem pemantauan selama 2 tahun hanya karena menunggu data kerusakan terkumpul banyak.</p>
  </details>
  <details>
  <summary><h3>D. Debouncing Alarm dan Integrasi ke Jadwal Servis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada debouncing alarm dan integrasi ke jadwal servis dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari alarm palsu akibat getaran lantai atau start-stop pompa melalui aturan konfirmasi dan batas mode.</p>
  <h4>Poin bahasan</h4><p>Nonaktifkan inferensi saat status STARTUP (5 detik pertama) dan gunakan konfirmasi 8-dari-10 jendela (1,28 s) (Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>State gating: jalankan deteksi anomali hanya ketika RPM pompa berada di pita kerja tunak 1.400-1.550 rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teruskan skor kesehatan ke PLC dalam 1 register Modbus uint16 (0-100).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa state gating, arus start pompa memicu alarm palsu setiap pagi. Setelah gating aktif di atas 1.400 rpm selama minimal 5 s, alarm palsu turun dari 7/minggu menjadi 0. Latihan: Jika hop = 0,128 s, berapa durasi minimum untuk 8 jendela berturut-turut? Kunci: ≈1,02 s.</p>
  <h4>Batas Cakupan</h4><p>Menutup aspek teknis integrasi lantai pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2E dan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi model kondisi tunak pada fase transien start-up atau berhenti.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Shadow Mode dan Metrik Keberhasilan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada validasi shadow mode dan metrik keberhasilan dalam cakupan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan hasil pengamatan 14 hari pada motor produksi nyata sebelum mengaktifkan peringatan otomatis.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi TP/FP/FN, waktu deteksi awal sebelum suhu naik, dan verifikasi bebas gangguan pada kontrol utama (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Lead time peringatan: selisih waktu antara alarm pertama AI dan batas trip suhu/arus keras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan hasil uji paritas dan batas RPM sah di dalam Machine Model Card.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji 14 hari, sistem memberi peringatan oranye 36 jam sebelum bantalan mulai mengeluarkan suara decit keras dan suhu naik 18 °C, dengan 0 alarm palsu. Latihan: Apakah hasil tersebut memenuhi kriteria aktivasi produksi? Kunci: Ya, terbukti memberi lead time berharga tanpa mengganggu operasi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Keterkaitan</h4><p>Menuju studi kasus deteksi kavitasi pompa pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan hanya dari akurasi file CSV uji di laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 2: Deteksi Kavitasi dan Beban Tidak Normal Pompa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas deteksi anomali ringan berbasis kombinasi dua sensor (tekanan masuk dan arus motor) pada pompa sentrifugal.</p>
  <details>
  <summary><h3>A. Fisika Sederhana Kavitasi dan Gejala pada Arus-Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada fisika sederhana kavitasi dan gejala pada arus-tekanan dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola penurunan tekanan isap yang disertai getaran arus dan penurunan daya dorong pompa.</p>
  <h4>Poin bahasan</h4><p>Ciri kavitasi: tekanan isap turun mendekati tekanan uap, arus motor berfluktuasi turun-naik, dan efisiensi aliran anjlok (Fraden, 2016, Ch. 11; Bolton, 2019, Ch. 2.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Korelasi multi-sensor: gejala kavitasi jauh lebih jelas saat membaca P_isap + I_motor bersamaan dibanding satu sensor saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan deteksi kombinasi dua dimensi agar perubahan katup normal tidak dikira kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada operasi normal, I = 10,0 A dan P_isap = 1,2 bar. Saat kavitasi ringan, I berayun 8,8-10,5 A (varians naik 4×) sementara P_isap jatuh ke 0,3 bar. Latihan: Mengapa memantau rata-rata arus saja sering gagal menangkap kavitasi? Kunci: Karena nilai rata-rata arus bisa tampak normal meski variansnya melonjak drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan hidrodinamika NPSH penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan deteksi multi-sensor Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendeteksi kavitasi hanya dari batas bawah arus sederhana sehingga aliran sepi dikira kavitasi.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi Fitur Arus dan Tekanan pada Laju 200 Hz</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ekstraksi fitur arus dan tekanan pada laju 200 hz dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadatkan sinyal 200 Hz menjadi 4 fitur statistik ringan yang berjalan di MCU murah tanpa FPU.</p>
  <h4>Poin bahasan</h4><p>Fitur: mean tekanan, varians tekanan, RMS arus, dan deviasi standar arus per jendela 1 detik (200 sampel) (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Beban RAM: 2 kanal × 200 sampel × 2 byte (int16) = 800 byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan EWMA pada setiap fitur untuk meredam riak sesaat akibat buka-tutup keran cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komputasi 4 fitur dari 200 sampel integer memakan waktu kurang dari 0,08 ms di MCU 48 MHz (utilisasi kurang dari 0,01% CPU!). Latihan: Berapa ukuran jendela 2 detik pada laju 200 Hz untuk 2 kanal int16? Kunci: 2 × 400 × 2 = 1.600 byte.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor hidrofon ultrasonik mahal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2A dan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor tekanan ber-filter mekanik terlalu kental sehingga fluktuasi kavitasi terhapus.</p>
  </details>
  <details>
  <summary><h3>C. Detektor Statistik Gabungan (Mahalanobis Ringkas / Euclidean Z)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada detektor statistik gabungan (mahalanobis ringkas / euclidean z) dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun aturan skor D multi-sensor yang jelas, dapat diaudit, dan tidak butuh pelatihan jaringan saraf.</p>
  <h4>Poin bahasan</h4><p>Perhitungan skor D dari 4 fitur ter-normalisasi ditambah aturan arah fisik (P_isap turun AND σ_arus naik) (Warden &amp; Situnayake, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor gabungan: D = √(z_P² + z_σP² + z_I² + z_σI²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasikan skor statistik dengan syarat tanda fisika agar anomali jenis lain (misal beban penuh normal) tidak salah dilabel kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat z_P = -3,2, z_σP = +2,5, z_I = -1,0, z_σI = +2,8 → D = √(10,24+6,25+1+7,84) = 5,03 (melampaui batas D = 4,0) dan syarat P turun terpenuhi → alarm KAVITASI. Latihan: Hitung D jika semua z bernilai +1,0. Kunci: √4 = 2,0 (normal).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretabilitas tinggi di lapangan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4B dan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus syarat arah fisika sehingga tekanan isap terlalu tinggi juga memicu label kavitasi.</p>
  </details>
  <details>
  <summary><h3>D. Aksi Perlindungan Otomatis Bertahap (Soft Derating)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada aksi perlindungan otomatis bertahap (soft derating) dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi kecepatan inverter pompa secara bertahap saat kavitasi ringan agar impeler tidak rusak oleh gelembung.</p>
  <h4>Poin bahasan</h4><p>Tiga tingkat respons: Peringatan operator → Turunkan kecepatan VFD 15% → Henti aman jika bertahan lebih dari 30 s (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis pemulihan: naikkan kecepatan kembali secara perlahan (ramp 1%/s) hanya setelah skor D turun di bawah 2,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan katup proteksi kering (low-level float switch) tetap aktif secara perangkat keras di tangki sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kavitasi ringan muncul; VFD menurunkan frekuensi dari 50 Hz ke 42,5 Hz (-15%), tekanan isap membaik ke 0,8 bar, dan skor D turun dari 5,0 ke 2,1 tanpa menghentikan pasokan air pabrik. Latihan: Berapa waktu pemulihan ramp jika kecepatan naik dari 42,5 Hz ke 50 Hz pada laju 0,5 Hz/s? Kunci: 15 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain inverter VFD.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip degradasi anggun dari Buku 49 dan Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mematikan dan menyalakan ulang pompa seketika (short-cycling) setiap kali skor anomali menyentuh ambang sesaat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Hasil Deteksi dan Penghematan Energi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada evaluasi hasil deteksi dan penghematan energi dalam cakupan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pengurangan alarm palsu serta peningkatan umur segel dan impeler pompa.</p>
  <h4>Poin bahasan</h4><p>Pembandingan recall deteksi kavitasi terhadap uji pencekikan katup isap terkendali (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Target: Recall ≥ 95% pada uji pencekikan katup, false alarm ≤ 1/bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tanggal setiap alarm dan korelasikan dengan inspeksi permukaan impeler saat servis tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 10 kali simulasi pencekikan katup isap, 10 berhasil terdeteksi dalam rata-rata 3,2 s (Recall 100%) dengan 0 false alarm saat operasi buka keran keluar biasa. Latihan: Mengapa pengujian cekik katup isap hanya boleh dilakukan singkat? Kunci: Untuk mencegah kerusakan permanen impeler dan segel mekanis selama pengujian.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 2.</p>
  <h4>Keterkaitan</h4><p>Menuju studi kasus adaptive tuning di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai ambang deteksi tunggal untuk semua ukuran pompa tanpa kalibrasi lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 3: Adaptive Tuning Sederhana pada Konveyor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan gain scheduling dan load-aware feedforward trim untuk menjaga kecepatan konveyor tetap tenang pada variasi beban besar.</p>
  <details>
  <summary><h3>A. Masalah Variasi Beban 10× pada Konveyor Logistik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada masalah variasi beban 10× pada konveyor logistik dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa satu set PID tetap terasa lamban pada beban berat namun bergetar kasar pada beban kosong.</p>
  <h4>Poin bahasan</h4><p>Pengaruh perubahan inersia/massa beban dari 2 kg hingga 25 kg terhadap respons loop kecepatan konveyor (Åström &amp; Murray, 2021, Ch. 11; Bolton, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio perubahan massa total efektif (sabuk + barang): misal dari 12 kg (kosong) ke 37 kg (penuh) → 3,1×.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam arus percepatan start-stop pada 3 kelas beban (ringan, sedang, berat) sebagai data pemetaan jadwal gain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PID yang ditala untuk 37 kg menimbulkan overshoot 18% dan getaran sabuk saat konveyor kosong. Sebaliknya, PID beban kosong membutuhkan 1,2 s untuk pulih saat beban 25 kg masuk. Latihan: Mengapa variasi beban 3× perlu penyesuaian parameter? Kunci: Karena konstanta waktu dan rasio redaman sistem berubah signifikan sebanding dengan massa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi jalur multi-konveyor.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7A-7B.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu set gain sangat tinggi pada semua beban hingga sabuk bergetar keras saat kosong.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Kelas Beban dari Arus Motor Saat Akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi kelas beban dari arus motor saat akselerasi dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan arus driver bawaan (tanpa timbangan mahal!) untuk memperkirakan apakah beban konveyor ringan, sedang, atau berat.</p>
  <h4>Poin bahasan</h4><p>Persamaan keseimbangan torsi saat ramp akselerasi konstan: I_avg ≈ I_gesek + (J_eff / K_t) · α (Bolton, 2019, Ch. 9.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi 3 zona sederhana: Ringan (I kurang dari 2,2 A), Sedang (2,2-3,4 A), Berat (I lebih dari 3,4 A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata arus hanya di jendela akselerasi tengah (hindari 50 ms pertama akibat lonjakan induktif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat akselerasi 0,5 m/s², beban kosong menarik rata-rata 1,8 A, sedang menarik 2,8 A, dan berat menarik 4,1 A. Cukup dengan 2 ambang pemisah, sistem mengenali kelas beban tanpa sensor load cell tambahan! Latihan: Apa syarat penting agar metode ini tetap akurat setelah 1 tahun? Kunci: Pastikan baseline I_gesek dikalibrasi ulang bila gesekan sabuk berubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi massa presisi tingkat gram.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7B dengan contoh murah.</p>
  <h4>Kesalahan umum</h4><p>Membaca satu titik arus puncak sesaat lalu salah mengira beban berat.</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi Gain Scheduling dan Guardrails Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpolasi gain scheduling dan guardrails aman dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah K_p, K_i, dan feedforward secara halus antar tiga kelas beban dengan pagar batas keamanan.</p>
  <h4>Poin bahasan</h4><p>Interpolasi linier antar-titik jadwal, pembatas perubahan gain maks ±5%/siklus, serta fallback golden baseline (Åström &amp; Murray, 2021, Ch. 11; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Clamp wajib: K_p ∈ [0,4; 1,2], K_i ∈ [0,2; 0,8], FF ∈ [0,7; 1,0].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan transisi gain hanya ketika laju error sedang kecil agar tidak menimbulkan lompatan torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat beban berpindah dari Sedang (K_p=0,7) ke Berat (K_p=1,0), gain dinaikkan bertahap dalam 6 siklus (30 ms) sehingga tidak ada bunyi hentakan di gearbox. Latihan: Berapa besar kenaikan K_p per siklus pada transisi 6 siklus tersebut? Kunci: (1,0-0,7)/6 = +0,05/siklus.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup 1 variabel penjadwal (kelas arus/massa).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7A dan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus batas clamp dengan harapan sistem beradaptasi 'lebih pintar'.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Anomali Terpadu: Saat Beban Ringan Tapi Arus Berat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada deteksi anomali terpadu: saat beban ringan tapi arus berat dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan estimasi arus dengan sensor optik beban (bila ada) untuk mengenali gesekan sabuk macet.</p>
  <h4>Poin bahasan</h4><p>Kombinasi fitur adaptasi dan deteksi anomali: sensor barang kosong namun arus akselerasi ≥4,0 A → peringatan sabuk seret (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator silang (cross-check): konsistensi antara jumlah barang masuk dan daya listrik terpakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan deteksi silang tersebut untuk memicu jadwal pelumasan sebelum motor kepanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sensor fotoelektrik mencatat 0 paket di atas konveyor, namun arus jalan kontinu naik dari 1,2 A menjadi 2,6 A → bukan beban berat, melainkan indikasi bantalan/sabuk seret! Latihan: Jika tidak ada sensor barang, bagaimana membedakan sabuk seret dari beban berat terus-menerus? Kunci: Dari kenaikan tren arus jangka panjang (EWMA) lintas shift kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi kamera hitung barang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4C dengan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan algoritma adaptif menaikkan gain untuk melawan sabuk yang macet tanpa memberi peringatan perawatan.</p>
  </details>
  <details>
  <summary><h3>E. Hasil Uji Banding PID Statis vs Load-Aware Trim</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hasil uji banding pid statis vs load-aware trim dalam cakupan Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan metrik overshoot, droop kecepatan, dan suhu driver pada uji campuran 50 siklus beban acak.</p>
  <h4>Poin bahasan</h4><p>Pengukuran objektif peningkatan stabilitas kecepatan dan penurunan arus puncak (Åström &amp; Murray, 2021, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik pembanding: overshoot rata-rata, waktu pulih droop, dan suhu driver tunak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan kedua profil (Statis dan Adaptif) untuk pengujian A/B yang adil di mesin sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji 50 siklus acak menunjukkan PID Statis memiliki overshoot 16% (beban ringan) dan waktu pulih 0,8 s (berat); Load-Aware Trim menurunkannya menjadi overshoot 5% dan waktu pulih 0,32 s. Latihan: Jika keuntungan performa hanya 2%, mana yang sebaiknya dipilih untuk produksi? Kunci: PID Statis (lebih sederhana dan minim risiko perawatan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 3.</p>
  <h4>Keterkaitan</h4><p>Menuju studi kasus arsitektur hybrid armada pompa di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menglaim adaptif selalu lebih unggul tanpa menjalankan uji banding pada beban campuran nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus 4: Pemantauan Armada Mesin Hybrid Cloud-Edge</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan arsitektur edge MCU, gateway pabrik, buffer offline, dan analitik armada untuk 15 unit kompresor udara.</p>
  <details>
  <summary><h3>A. Topologi Komunikasi 15 Kompresor ke Gateway Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada topologi komunikasi 15 kompresor ke gateway lokal dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan 15 node edge MCU lewat bus RS-485/Ethernet terisolasi ke satu gateway pabrik sebelum naik ke cloud.</p>
  <h4>Poin bahasan</h4><p>Pemisahan jaringan OT lokal (Modbus/MQTT lokal) dari jaringan internet luar serta manajemen keamanan satu pintu (Bolton, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiap node menjalankan inferensi anomali lokal mandiri (tidak menunggu perintah cloud).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan alamat node unik (ID 1-15) dan polling terjadwal agar tidak terjadi tabrakan bus RS-485.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polling 15 node (masing-masing 16 byte status) pada 9.600 bps butuh waktu total sekitar 15×0,03 s = 0,45 s (sangat ringan untuk pembaruan 1 Hz). Latihan: Jika salah satu node mati/lepas, apa yang harus dilakukan gateway? Kunci: Tandai node tersebut OFFLINE setelah timeout 200 ms lalu langsung lanjut polling node berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi routing VLAN korporasi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8A dan Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan langsung ke-15 mikrokontroler kompresor ke Wi-Fi publik pabrik tanpa gateway.</p>
  </details>
  <details>
  <summary><h3>B. Manajemen Buffer Offline dan Pengiriman Event-Triggered</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada manajemen buffer offline dan pengiriman event-triggered dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan riwayat anomali 15 kompresor tetap aman saat internet pabrik terputus selama akhir pekan.</p>
  <h4>Poin bahasan</h4><p>Ring buffer 16 MB pada gateway (menampung 7+ hari data ringkas seluruh armada) dan prioritas kirim alarm kritis lebih dulu (Alciatore, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Data normal: kirim 1 kali/menit (≈200 B/node); event anomali: kirim segera + cuplikan sinyal 4 KB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompresi batch saat pulih koneksi agar tidak membanjiri server atau menguras kuota data mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 15 node × 200 B/menit = 3.000 B/menit (4,32 MB/hari). Ruang buffer 16 MB mampu menyimpan offline penuh selama 3,7 hari (atau lebih dari 7 hari jika dikompresi 2×). Latihan: Berapa pemakaian kuota bulanan normal armada tersebut (tanpa anomali)? Kunci: 4,32 × 30 ≈ 130 MB/bulan (sangat hemat!).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain skema basis data time-series cloud.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data tanpa batas di kartu SD murah tanpa kebijakan rotasi FIFO hingga kartu rusak/penuh.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi Anomali Komparatif Antar-Unit (Fleet Benchmarking)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada deteksi anomali komparatif antar-unit (fleet benchmarking) dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan data gabungan di cloud untuk mendeteksi satu kompresor yang bekerja lebih keras dari kembarannya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan arus/suhu/jam kerja antar unit sejenis pada beban sama untuk menangkap degradasi lebih awal (Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Unit outlier armada: nilai arus atau suhu menyimpang ≥20% dari median armada pada tekanan kerja setara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi berdasarkan persentase beban (duty cycle) agar kompresor yang bekerja lebih sering tidak salah dituduh rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tekanan 7,0 bar, 14 kompresor beroperasi pada suhu oli 72-76 °C, sedangkan Unit #09 beroperasi di 89 °C → indikasi saringan oli atau pendingin kotor meski masih di bawah trip keras 95 °C! Latihan: Mengapa perbandingan antar-unit berguna di awal saat belum ada data rusak? Kunci: Unit sehat lain bertindak sebagai baseline nyata di lingkungan pabrik yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konsep analitik armada di sisi cloud.</p>
  <h4>Keterkaitan</h4><p>Melengkapi deteksi lokal edge pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan suhu mentah kompresor luar ruangan langsung dengan kompresor di ruang ber-AC.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Pembaruan Model Bertahap (Canary Update)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada strategi pembaruan model bertahap (canary update) dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengirim pembaruan bobot detektor ke 1-2 kompresor percobaan dulu sebelum disebarkan ke seluruh 15 unit.</p>
  <h4>Poin bahasan</h4><p>Urutan: upload ke slot B → cek SHA-256 → shadow mode 48 jam di 2 unit → rilis bertahap ke 13 unit lain (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat perluas rilis: 0 crash, 0 kenaikan false alarm, dan pemakaian WCET/RAM tetap aman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan tombol rollback 1-klik ke slot A bila perilaku model baru memburuk di lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model v1.2 diuji pada Unit #01 dan #02; karena tidak ada alarm palsu selama 48 jam dan konsumsi CPU turun 15%, pembaruan disetujui untuk Unit #03-#15 saat jadwal berhenti mingguan. Latihan: Mengapa pembaruan tidak boleh dikirim serentak ke semua 15 unit sekaligus saat jam produksi puncak? Kunci: Bila ada bug tersembunyi, seluruh 15 kompresor bisa terkena dampak bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak membahas pipeline MLOps otomatis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengirim pembaruan bobot langsung ke seluruh armada tanpa checksum atau cadangan slot lama.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Operasional dan Nilai Ekonomi Armada</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ringkasan operasional dan nilai ekonomi armada dalam cakupan Bab 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung manfaat gabungan pemantauan edge-cloud terhadap penurunan jadwal henti mendadak dan efisiensi energi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya perangkat keras + gateway + langganan cloud ringan dibanding penghematan 1 kali kerusakan besar (Shetty &amp; Kolk, 2011, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>ROI sederhana = (Penghematan - Biaya Total) / Biaya Total × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau laporan alarm palsu dan akurasi tiap kuartal untuk menjaga kepercayaan teknisi pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Total biaya 15 node + 1 gateway Rp22 juta/tahun. Mendeteksi 1 pendingin kotor dan 2 bantalan aus sebelum rusak total menghemat Rp75 juta biaya perbaikan/downtime → ROI ≈ 241% di tahun pertama. Latihan: Sebutkan 1 indikator non-finansial yang membuktikan sistem berhasil diadopsi tim. Kunci: Teknisi secara rutin membuka dan menindaklanjuti peringatan kuning/oranye sebelum kerusakan terjadi.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 4 studi kasus di Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan sintesis akhir di Bab 17-18.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan proyek hanya dari tampilnya grafik cantik di layar manajemen tanpa tindak lanjut perawatan nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum Penerapan Edge AI di Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering terjadi saat memasang kecerdasan tertanam pada mesin industri dan cara mencegahnya.</p>
  <details>
  <summary><h3>A. Mencoba Menyelamatkan Data Sensor Buruk dengan Model Rumit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mencoba menyelamatkan data sensor buruk dengan model rumit dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa noise parah, posisi sensor salah, dan sampling kurang tidak dapat diperbaiki oleh jaringan saraf lebih besar.</p>
  <h4>Poin bahasan</h4><p>Prinsip garbage in, garbage out pada sinyal getaran/arus mesin (Fraden, 2016, Ch. 2; Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji visual sinyal mentah: periksa spektrum dan bentuk gelombang sebelum melatih model apa pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaiki pemasangan baut sensor, pelindung kabel EMI, dan filter anti-aliasing lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti MLP menjadi CNN besar tidak menolong bila kabel sensor longgar dan terus memasukkan lonjakan listrik 3 V acak. Latihan: Langkah pertama apa sebelum menyalahkan arsitektur model saat akurasi macet di 65%? Kunci: Periksa ulang kualitas fisik data sensor, label, dan kestabilan pemasangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik data augmentation lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali disiplin Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan berminggu-minggu mencoba puluhan model sementara sensor masih menempel memakai lem panas.</p>
  </details>
  <details>
  <summary><h3>B. Melupakan Batas Real-Time dan Memori saat Transisi ke MCU</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada melupakan batas real-time dan memori saat transisi ke mcu dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jebakan merancang model di Python/PC tanpa mengecek ukuran SRAM, waktu FFT, dan kebutuhan stack.</p>
  <h4>Poin bahasan</h4><p>Kegagalan klasik: out-of-memory di runtime, stack overflow, dan deadline overrun yang mengacaukan loop kontrol (Warden &amp; Situnayake, 2019, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran wajib dihitung di awal (sebelum pelatihan akhir), bukan di akhir proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan profiling pada target MCU sebenarnya dengan seluruh interupsi kontrol aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model yang lancar berjalan di laptop dengan RAM 16 GB langsung crash di MCU 64 KB SRAM karena arena tensor meminta 80 KB. Latihan: Sebutkan 2 cara memangkas kebutuhan RAM tanpa mengganti cip. Kunci: Kurangi ukuran jendela/jumlah fitur dan gunakan kuantisasi int8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kompiler tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali Bab 5A-5C dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Melatih model terlalu besar terlebih dahulu lalu berharap bisa 'diperkecil belakangan'.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Perbedaan Uji Lab dan Kebisingan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada mengabaikan perbedaan uji lab dan kebisingan pabrik dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kegagalan deployment akibat data latih yang terlalu bersih dan homogen dibanding kondisi lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Pentingnya merekam data dari beberapa giliran kerja, suhu pagi/siang, dan mesin tetangga hidup (Warden &amp; Situnayake, 2019, Ch. 3; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi operasional normal wajib dimasukkan sebagai kelas sehat agar model tahan terhadap false alarm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan shadow mode minimal 1-2 minggu sebelum alarm dipasang ke operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kipas pendingin ruangan menyala jam 09:00 memicu frekuensi latar 100 Hz yang membuat model lab menandai anomali palsu setiap pagi. Latihan: Solusi sinyal apa yang paling tepat untuk kasus gangguan 100 Hz konstan? Kunci: Pita frekuensi target dipilih di luar 100 Hz atau rekam kondisi kipas menyala ke data normal.</p>
  <h4>Batas Cakupan</h4><p>Menutup aspek kesalahan teknis umum.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali pelajaran Bab 9E dan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan dari 100% akurasi data validasi yang diambil dari rekaman 1 menit yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Menghapus Kontrol Deterministik dan Proteksi Keras</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada menghapus kontrol deterministik dan proteksi keras dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahaya menyerahkan wewenang keselamatan atau kendali loop utama sepenuhnya kepada model probabilistik.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas antara advisory AI/adaptive trim dan perlindungan keras (E-stop, relief valve, overcurrent) (VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Golden rule: bila modul AI mati atau dicabut, mesin wajib tetap beroperasi aman dalam mode klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji jalur fallback secara nyata sebelum menyerahkan mesin ke produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghapus sekering atau batas arus keras karena 'model AI sudah bisa memprediksi arus lebih' berisiko kebakaran bila model mengalami error. Latihan: Sebutkan 1 fungsi mesin yang tidak boleh diserahkan ke model probabilistik. Kunci: E-stop / henti darurat / proteksi tekanan lebih mekanik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian standar keselamatan industri.</p>
  <h4>Keterkaitan</h4><p>Menegaskan prinsip utama Bab 1D dan Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kode kontrol PID cepat dan inferensi AI dalam satu loop tunggal tanpa pemisahan prioritas.</p>
  </details>
  <details>
  <summary><h3>E. Tidak Memiliki Strategi Pemantauan Drift dan Pembaruan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tidak memiliki strategi pemantauan drift dan pembaruan dalam cakupan Bab 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah model berubah menjadi 'sistem yang dimatikan operator' setelah 6 bulan akibat alarm palsu menumpuk.</p>
  <h4>Poin bahasan</h4><p>Pentingnya mencatat peristiwa servis besar, melacak distribusi fitur, dan menyediakan mekanisme umpan balik teknisi (Warden &amp; Situnayake, 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Degradasi kepercayaan: begitu operator menerima lebih dari beberapa alarm palsu berturut-turut, mereka cenderung mengabaikan alarm asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan tinjauan ringan tren alarm dan baseline fitur setiap kuartal atau setelah penggantian komponen utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pergantian sabuk konveyor, tidak ada yang memberi tahu sistem pemantau sehingga 20 alarm palsu muncul dalam 2 hari dan lampu peringatan dicabut operator. Latihan: Siapa yang idealnya mengonfirmasi validitas setiap peringatan oranye? Kunci: Teknisi pemeliharaan saat inspeksi lapangan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum sintesis akhir di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali Bab 9A dan Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan model AI seperti sekrup logam yang dipasang sekali lalu dilupakan selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Embedded Intelligence dan Jembatan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa lengkap implementasi edge intelligence di mesin serta menautkan referensi resmi dan jalur belajar lanjutan.</p>
  <details>
  <summary><h3>A. Daftar Periksa End-to-End Proyek Edge AI di Mesin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar periksa end-to-end proyek edge ai di mesin dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan 8 gerbang ringkas agar tim dapat melangkah dari masalah mesin nyata ke deployment tepi yang andal.</p>
  <h4>Poin bahasan</h4><p>Ringkasan alur: nilai ekonomi jelas, sensor tepat &amp; bersih, baseline statistik dulu, anggaran Flash/SRAM/WCET terukur, kuantisasi &amp; uji paritas, shadow mode, fallback klasik teruji, dan model card tersimpan (Warden &amp; Situnayake, 2019, Ch. 14; VDI 2206, 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Readiness checklist: semua item keselamatan dan sumber daya wajib hijau sebelum produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan tinjauan singkat bersama insinyur mekanik, elektrik, dan pemeliharaan sebelum mengaktifkan alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyek pemantauan pompa berhasil masuk produksi dalam 6 minggu karena memulai dari skor statistik multi-sensor yang jelas, baru naik ke model TinyML setelah data kerusakan terkumpul. Latihan: Tahap mana yang paling aman dilakukan lebih dulu sebelum mengaktifkan auto-stop? Kunci: Shadow mode dan peringatan kuning/oranye.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai sintesis praktis tanpa menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompati tahap shadow mode dan uji fallback klasik demi mempercepat jadwal demo.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Pemilihan Solusi: Aturan, Statistik, TinyML, atau Cloud</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada matriks pemilihan solusi: aturan, statistik, tinyml, atau cloud dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan tabel keputusan cepat untuk memetakan masalah mesin baru ke teknologi paling hemat dan tepat guna.</p>
  <h4>Poin bahasan</h4><p>Kriteria: jumlah kanal sensor, kecepatan respons dibutuhkan, ketersediaan label rusak, serta kemampuan MCU eksisting (Warden &amp; Situnayake, 2019, Ch. 2; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan paling sederhana yang memenuhi target akurasi dan waktu selalu menang dalam perawatan industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cloud hanya untuk analitik armada lambat, bukan untuk keputusan henti cepat di dalam loop mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengaman suhu → threshold keras; keausan lambat 1 kanal → EWMA/CUSUM; multi-sensor kavitasi → skor D multi-sensor; pola spektrum kompleks 3+ kelas → TinyML int8; tren 20 mesin → cloud hybrid. Latihan: Metode apa yang paling cocok untuk memantau retak dini bantalan dari getaran 3 sumbu di MCU 64 KB? Kunci: Ekstraksi fitur energi pita + Autoencoder/MLP int8.</p>
  <h4>Batas Cakupan</h4><p>Menyatukan seluruh rekomendasi keputusan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B, Bab 4, Bab 6, dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memilih arsitektur berbasis cloud untuk semua hal hanya karena tren pemasaran.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Pustaka Inti Buku 52</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada daftar pustaka inti buku 52 dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rujukan buku teks dan pedoman resmi yang terverifikasi untuk seluruh bahasan edge intelligence dan mekatronika.</p>
  <h4>Poin bahasan</h4><p>Rujukan utama: Warden &amp; Situnayake (2019), Alciatore (2019), Bolton (2019), Fraden (2016), Åström &amp; Murray (2021), Ogata (2010), Shetty &amp; Kolk (2011), dan VDI 2206 (2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan: setiap bab mengacu pada literatur mapan sesuai porsi mekanik, sensor, kontrol, atau TinyML.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Warden &amp; Situnayake untuk TinyML/kuantisasi, Fraden untuk sensor, serta Bolton/Alciatore untuk integrasi perangkat keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memperdalam alur kuantisasi int8 dan alokasi arena memori statis di MCU, rujuk Warden &amp; Situnayake (2019, Ch. 14). Latihan: Buku mana yang paling tepat untuk prinsip adaptive tuning dan gain scheduling? Kunci: Åström &amp; Murray (2021, Ch. 11).</p>
  <h4>Batas Cakupan</h4><p>Indeks referensi resmi tanpa menyalin isi sumber.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh kutipan di Bab 1-17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tutorial blog usang tanpa verifikasi batas RAM/WCET perangkat keras terkini.</p>
  </details>
  <details>
  <summary><h3>D. Jalur Belajar Lanjutan ke Bidang 08 dan Rumpun Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jalur belajar lanjutan ke bidang 08 dan rumpun tetangga dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ke mana pembaca harus melanjutkan apabila membutuhkan kemampuan AI/ML mendalam, pemrograman embedded rinci, atau keselamatan mesin.</p>
  <h4>Poin bahasan</h4><p>Peta lanjut: pelatihan deep learning &amp; MLOps → Bidang 08 (Ilmu Komputer); driver DMA/RTOS rinci → rumpun Sistem Tertanam; persepsi robot → Buku 35; keselamatan SIL/PL → Buku 22 PLC/SCADA (VDI 2206, 2021; Warden &amp; Situnayake, 2019, Ch. 1; Alciatore, 2019, Ch. 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi lintas bidang: insinyur mesin cerdas tidak harus membangun semua dari nol, tetapi mampu bekerja presisi bersama spesialis AI dan software.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kebutuhan spesifik proyek sebelum mendalami cabang teoretis tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika proyek berkembang dari deteksi getaran 1D menjadi inspeksi cacat visual kamera HD dengan ratusan kelas produk, alihkan arsitektur persepsi ke Bidang 08 atau Buku 35. Latihan: Ke rumpun mana pembahasan optimasi driver SPI DMA di ARM Cortex-M dirujuk? Kunci: Rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas akhir Buku 52.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan estafet belajar lintas bidang.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan batas tanggung jawab antara kontroler waktu nyata dan eksperimen riset ML server.</p>
  </details>
  <details>
  <summary><h3>E. Penutup: Kecerdasan yang Tepat Guna, Hemat Daya, dan Aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penutup: kecerdasan yang tepat guna, hemat daya, dan aman dalam cakupan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup buku dengan penekanan bahwa nilai embedded intelligence terletak pada keandalan operasional di lapangan nyata.</p>
  <h4>Poin bahasan</h4><p>Tiga ukuran keberhasilan akhir: (1) membantu mencegah downtime dengan alarm yang dipercaya teknisi, (2) hemat memori/daya/biaya, (3) selalu aman dalam kondisi gagal (VDI 2206, 2021; Warden &amp; Situnayake, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip akhir: sederhana, terukur, deterministik, dan mudah dirawat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari satu mesin paling kritis, buktikan nilai ekonominya lewat shadow mode, lalu perluas secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem deteksi dini pada 1 pompa utama yang berhasil menghemat Rp15 juta downtime dalam 6 bulan menjadi bukti kuat sebelum memasang node serupa pada seluruh armada pabrik. Latihan: Sebutkan 3 pilar evaluasi sebelum menyatakan proyek edge intelligence sukses. Kunci: Akurasi lapangan tinggi (minim alarm palsu), sumber daya MCU aman, dan fallback klasik selalu aktif.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 52 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan estafet 3 buku dalam ronde ini (Buku 49, Buku 51, dan Buku 52).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada demo laboratorium yang menarik tanpa menguji keandalan dan keamanan di lantai pabrik.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Alciatore, D. G. (2019). <em>Introduction to Mechatronics and Measurement Systems</em> (5th ed.). McGraw-Hill Education. ISBN 978-1-259-89234-9.</li>
  <li>Åström, K. J., &amp; Murray, R. M. (2021). <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed.). Princeton University Press. ISBN 978-0-691-19398-4.</li>
  <li>Bolton, W. (2019). <em>Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering</em> (7th ed.). Pearson Education Limited. ISBN 978-1-292-25097-7.</li>
  <li>Fraden, J. (2016). <em>Handbook of Modern Sensors: Physics, Designs, and Applications</em> (5th ed.). Springer. ISBN 978-3-319-19302-1.</li>
  <li>Ogata, K. (2010). <em>Modern Control Engineering</em> (5th ed.). Prentice Hall / Pearson. ISBN 978-0-13-615673-4.</li>
  <li>Shetty, D., &amp; Kolk, R. A. (2011). <em>Mechatronics System Design</em> (2nd ed.). Cengage Learning. ISBN 978-1-439-06198-5.</li>
  <li>VDI 2206. (2021). <em>Development of Mechatronic and Cyber-Physical Systems</em>. Verein Deutscher Ingenieure.</li>
  <li>Warden, P., &amp; Situnayake, D. (2019). <em>TinyML: Machine Learning with TensorFlow Lite on Arduino and Ultra-Low-Power Microcontrollers</em>. O'Reilly Media. ISBN 978-1-492-05204-3.</li>
</ul>
