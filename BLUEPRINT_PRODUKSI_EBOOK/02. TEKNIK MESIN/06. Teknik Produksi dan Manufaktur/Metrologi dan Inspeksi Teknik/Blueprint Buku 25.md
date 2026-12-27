<h1>Blueprint Buku 25 — Permukaan Bicara: Roughness dan Profilometri</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Teknik Produksi dan Manufaktur<br>
<strong>Rumpun:</strong> Metrologi dan Inspeksi Teknik<br>
<strong>Nomor / Berkas:</strong> Buku 25 — <code>Blueprint Buku 25.md</code><br>
<strong>Judul:</strong> Permukaan Bicara: Roughness dan Profilometri<br>
<strong>Target Pembaca:</strong> Inspektur mutu, insinyur manufaktur, perancang mekanik, teknisi laboratorium permukaan, dan mahasiswa teknik mesin.<br>
<strong>Ringkasan Struktur:</strong> 18 bab, 91 subbab (variasi 5–6 subbab per bab; masing-masing memuat 7 label Brief wajib dan 1 label opsional <em>Kesalahan umum</em> berurutan).</p>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas karakterisasi dan pengukuran tekstur permukaan profil 2D sesuai transisi standar ISO 4287/4288/1302 menuju ISO 21920-1/2/3:2021: pemisahan <em>form</em>, <em>waviness</em>, dan <em>roughness</em>, filter Gaussian vs 2RC, cutoff ($\lambda_c$, $\lambda_s$) dan panjang evaluasi, parameter amplitudo ($R_a, R_q, R_z, R_t$), parameter bentuk dan fungsional ($R_{sk}, R_{ku}, R_{mr}/R_k, R_{Sm}$), profilometer kontak (<em>skid</em> vs <em>skidless</em>), pengantar profilometri optik non-kontak (WLI dan <em>focus variation</em>), simbol gambar teknik dan aturan 16% vs <em>max rule</em>, rentang tipikal proses manufaktur, diagnosis cacat pemesinan dari grafik profil, pengukuran fitur sulit, laporan tertelusur, serta kalibrasi spesimen ISO 5436-1. TIDAK membahas fisika tribologi dan keausan mendalam (milik rumpun Tribologi), TIDAK membahas toleransi dimensi/fit (milik Buku 26), TIDAK membahas GD&amp;T makro (milik Buku 27), serta TIDAK membahas inspeksi visual cacat las (milik Buku 49).</p>

<details>
<summary><h2>Bab 1: Mengapa Kekasaran Permukaan Menentukan Fungsi Komponen</h2></summary>
<p><strong>Catatan:</strong> Membuka gambaran besar bagaimana tekstur permukaan memengaruhi keausan, penyegelan, kelelahan, dan biaya pemesinan.</p>
  <details>
  <summary><h3>A. Pengertian Tekstur Permukaan dalam Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kesalahan bentuk, gelombang (waviness), dan kekasaran (roughness).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan tiga skala geometri permukaan: form, waviness, dan roughness.</p>
  <h4>Poin bahasan</h4><p>Form error (bentuk makro); waviness (gelombang sedang akibat getaran mesin); roughness (kekasaran mikro akibat jejak pahat).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tekstur permukaan</em>: penyimpangan berulang atau acak dari permukaan geometris ideal setelah kesalahan bentuk makro dipisahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan filter <em>cutoff</em> ($\lambda_c$ dan $\lambda_s$) untuk memisahkan masing-masing komponen dari profil mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan poros bubut memiliki jejak alur pahat spiral (roughness) di atas gelombang tipis akibat getaran spindle (waviness). Latihan: sebutkan penyebab fisik utama dari masing-masing tiga skala geometri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika tribologi dan keausan mendalam (milik rumpun Tribologi).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi pemrosesan profil Bab 2–4. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan kesalahan kelurusan mesin dengan angka kekasaran $R_a$.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Roughness dengan Fungsi: Gesekan, Seal, dan Cat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa permukaan yang lebih halus tidak selalu lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arah nilai kekasaran yang sesuai untuk bantalan, silinder mesin, dan pelapisan cat.</p>
  <h4>Poin bahasan</h4><p>Permukaan terlalu kasar (aus cepat, kebocoran); terlalu halus (sulit menahan pelumas/cat tidak menempel).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Functional surface</em>: permukaan yang tekstur mikronya dirancang khusus sesuai mekanisme kerja kontak atau pelapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip: dinding silinder memerlukan alur <em>honing</em> halus agar oli tertahan; dudukan <em>oil seal</em> memerlukan $R_a$ rendah tanpa goresan melintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros silinder yang dipoles terlalu licin ($R_a < 0{,}05\,\mu\text{m}$) dapat menyebabkan <em>dry friction</em> dan kegagalan pelumasan. Latihan: sebutkan 1 komponen yang butuh permukaan sedikit kasar dan 1 yang butuh sangat halus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kimia pelumas.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan metrologi permukaan dengan biaya manufaktur Bab 17. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memasang spesifikasi $R_a=0{,}2\,\mu\text{m}$ pada seluruh bagian gambar teknik tanpa alasan fungsional.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Arah Jejak Permukaan (Lay) dan Arah Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa arah geser stylus menentukan hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pola <em>lay</em> paralel, tegak lurus, silang, melingkar, dan radial.</p>
  <h4>Poin bahasan</h4><p>Arah <em>lay</em> dominan; aturan wajib mengukur <strong>tegak lurus</strong> terhadap arah jejak pahat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lay</em>: arah pola utama bekas proses manufaktur pada permukaan benda kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur selalu melintang (<em>across</em>) arah alur pahat agar seluruh puncak dan lembah tertangkap; ukur di beberapa arah pada permukaan isotropik (sandblast/cor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan <em>brushed stainless</em> memberi bacaan $R_a$ jauh lebih kecil bila diukur sejajar serat dibanding tegak lurus serat. Latihan: tentukan arah ukur yang benar untuk poros bubut dan permukaan gerinda datar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas karakterisasi tekstur 3D areal (ISO 25178) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat SOP pengukuran Bab 6. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggeser stylus sejajar alur pahat sehingga membaca permukaan seolah-olah sangat halus.</p>
  </details>
  <details>
  <summary><h3>D. Transisi Standar ISO 4287 Menuju ISO 21920-2:2021</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pembaruan besar standar profil permukaan internasional sejak Desember 2021.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tiga perubahan utama ISO 21920 dibandingkan seri lama ISO 4287/4288/1302.</p>
  <h4>Poin bahasan</h4><p>Penerbitan ISO 21920 (Bagian 1, 2, 3) pada Desember 2021; pembalikan urutan filter S-filter &amp; F-operation; evaluasi satu panjang penuh.</p>
  <h4>Definisi &amp; notasi</h4><p><em>ISO 21920-2:2021</em>: standar internasional terbaru yang menggantikan ISO 4287 untuk definisi parameter tekstur permukaan profil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan utama: (1) pembalikan urutan filter $\lambda_s$ dan penghapusan bentuk (F); (2) sebagian besar parameter dihitung pada seluruh panjang evaluasi, kecuali parameter puncak–lembah ($R_p, R_v, R_z$) yang tetap per bagian (<em>section length</em>); (3) aturan default ISO 21920-1 berubah dari 16% rule menjadi <em>max rule</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: angka $R_q$ hampir tidak berubah, namun $R_{{sk}}$ dan $R_z$ dapat sedikit bergeser ketika software pindah dari ISO 4287 ke ISO 21920. Latihan: sebutkan mengapa kedua standar harus dibedakan pada gambar teknik.</p>
  <h4>Batas Cakupan</h4><p>Gambar lama masih banyak menggunakan ISO 1302/4287 sehingga kedua sistem perlu dipahami.</p>
  <h4>Keterkaitan</h4><p>Benang merah pemutakhiran standar di seluruh Bab 2–10. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil ukur software ISO 4287 dan ISO 21920 pasti sama persis tanpa mengecek pengaturan.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 25 dalam Rumpun Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas cakupan terhadap Buku 22, 23, 24, 26, dan inspeksi las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan apa yang dibahas di Buku 25 vs buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Fokus Buku 25: parameter $R_a, R_z, R_t$, filter, profilometer kontak/optik, simbol gambar, dan interpretasi praktis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas disiplin</em>: menjaga fokus buku tetap pada pengukuran profil 2D permukaan manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 23 untuk ketidakpastian umum, Buku 24 untuk blok ukur/interferometri panjang, Buku 26 untuk toleransi dimensi/fit, dan Buku 49 untuk cacat las visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur kekasaran dudukan seal masuk Buku 25, sedangkan memeriksa kedataran makro dudukan tersebut masuk GD&amp;T (Buku 27). Latihan: klasifikasikan tiga masalah inspeksi permukaan ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tribologi keausan lanjut maupun desain geometri komponen.</p>
  <h4>Keterkaitan</h4><p>Membuka kerangka 18 bab Buku 25. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencari tabel toleransi lubang-poros ISO 286 di dalam buku roughness.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Memahami Profil Mentah, Primary, Waviness, dan Roughness</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana satu lintasan stylus diubah secara matematis menjadi tiga profil terpisah.</p>
  <details>
  <summary><h3>A. Tahapan Pemrosesan Sinyal dari Traced Profile ke R-Profile</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan penyaringan digital dari data mentah sensor hingga angka $R_a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan alur F-operation, $\lambda_s$ filter, dan $\lambda_c$ filter.</p>
  <h4>Poin bahasan</h4><p>Traced profile → penghapusan bentuk (F) &amp; filter noise ($\lambda_s$) → Primary (P) → filter ($\lambda_c$) → Roughness (R) &amp; Waviness (W).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Primary profile (P)</em>: profil hasil penghapusan bentuk nominal dan derau frekuensi sangat tinggi sebelum dipisahkan menjadi R dan W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di ISO 4287: F dulu baru $\lambda_s$. Di ISO 21920-2: $\lambda_s$ dulu baru F untuk menyesuaikan praktik modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur poros silinder memerlukan penghapusan lengkung silinder (F-operation) agar tidak dianggap sebagai waviness raksasa. Latihan: sebutkan fungsi masing-masing $\lambda_s$ dan $\lambda_c$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma FFT/filter Gaussian secara pembuktian matematis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 3 tentang pemilihan cutoff $\lambda_c$. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Membaca angka kekasaran dari profil yang belum dihilangkan kelengkungan bentuk dasarnya.</p>
  </details>
  <details>
  <summary><h3>B. Peran Garis Rata-Rata (Mean Line) dalam Perhitungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan garis acuan tempat puncak positif dan lembah negatif diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan letak <em>mean line</em> pada grafik profil.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan luas daerah di atas dan di bawah garis rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Mean line</em>: garis referensi hasil filter Gaussian yang membagi profil kekasaran sehingga luas puncak di atas sama dengan luas lembah di bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua koordinat tinggi $Z(x)$ pada perhitungan $R_a, R_q, R_z$ diukur tegak lurus terhadap garis rata-rata ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran kemiringan pemasangan benda (tilt) dihilangkan otomatis oleh garis rata-rata. Latihan: gambarkan kurva sinus sederhana dan tarik garis rata-ratanya.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari garis referensi <em>least squares</em> makro untuk kelurusan.</p>
  <h4>Keterkaitan</h4><p>Dasar rumus Bab 4. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis bawah lembah terdalam adalah garis nol perhitungan $R_a$.</p>
  </details>
  <details>
  <summary><h3>C. Filter Gaussian vs Filter 2RC Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan standar modern beralih ke filter Gaussian bebas distorsi fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut kelemahan filter analog lama (2RC) pada alur dalam.</p>
  <h4>Poin bahasan</h4><p>Filter 2RC (pergeseran fasa); filter Gaussian ISO 16610-21 (tanpa pergeseran fasa, simetris).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Filter Gaussian</em>: filter standar masa kini yang memisahkan kekasaran dan gelombang tanpa menggeser posisi puncak/lembah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan alat ukur portabel disetel ke filter <em>Gauss</em> (bukan 2RC) kecuali kontrak lama secara khusus mewajibkan 2RC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada permukaan beralur dalam seperti <em>honing</em>, filter 2RC mendistorsi bentuk tepi lembah sehingga nilai $R_{pk}$ meleset. Latihan: sebutkan 1 konsekuensi membandingkan alat 2RC dengan alat Gauss.</p>
  <h4>Batas Cakupan</h4><p>Persamaan bobot konvolusi Gaussian berada di ISO 16610-21.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontrol pengaturan alat Bab 6. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka $R_z$ dari vendor yang memakai filter berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Sampling Length ($l_r$), Evaluation Length ($l_n$), dan Traverse Length</h3></summary>
  <p><strong>Catatan:</strong> Membedakan panjang total gerak jarum dari panjang data yang benar-benar dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi panjang akselerasi/deselerasi sebelum dan sesudah $l_n$.</p>
  <h4>Poin bahasan</h4><p>Panjang total (<em>traverse</em>) = panjang pra-jalan + $l_n$ ($5\times l_r$) + panjang pasca-jalan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Evaluation length</em> ($l_n$): panjang lintasan aktif yang datanya digunakan untuk menghitung parameter kekasaran (standar default $= 5 \times \lambda_c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada profil $\lambda_c = 0{,}8\,\text{mm}$: $l_n = 5\times 0{,}8 = 4{,}0\,\text{mm}$; total gerak jarum sekitar $4{,}8$–$5{,}6\,\text{mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika permukaan uji hanya sepanjang $3\,\text{mm}$, Anda tidak dapat memakai $\lambda_c=0{,}8\,\text{mm}$ penuh ($l_n=4\,\text{mm}$) tanpa penyesuaian. Latihan: hitung $l_n$ untuk $\lambda_c=0{,}25\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi fitur pendek mengikuti ketentuan khusus ISO 21920-3.</p>
  <h4>Keterkaitan</h4><p>Langsung menentukan apakah benda sempit bisa diukur (Bab 6). Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengukur di dekat tepi sudut sehingga stylus sempat turun dari benda pada zona evaluasi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Hubungan P, W, dan R dengan Cacat Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ketiga profil secara bersamaan untuk mendiagnosis mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjuk apakah masalah muncul dari pahat aus (R) atau getaran spindle (W).</p>
  <h4>Poin bahasan</h4><p>R naik → pahat tumpul/kecepatan potong salah; W naik → getaran/bantalan aus/pencekaman lemah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Diagnosis profil bertingkat</em>: membaca grafik P, W, dan R bersama-sama alih-alih hanya melihat satu angka $R_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek grafik $W$ bila dua benda memiliki $R_a$ sama namun berbunyi bising saat dirakit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi presisi memiliki $R_a$ memenuhi gambar, namun grafik $W$ menunjukkan gelombang periodik akibat getaran mesin gerinda. Latihan: pasangkan dua gejala mesin dengan profil yang terdampak.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran mendalam berada di rumpun Perawatan Prediktif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrologi permukaan dengan perbaikan proses CNC. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat angka akhir di layar lalu membuang grafik profil mentah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Parameter Kekasaran Amplitudo: Ra, Rq, Rz, dan Rt</h2></summary>
<p><strong>Catatan:</strong> Membedakan secara tegas arti fisik dan rumus empat parameter amplitudo paling penting.</p>
  <details>
  <summary><h3>A. Ra (Arithmetic Average Roughness): Kelebihan dan Kebutaannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa $R_a$ populer tetapi menyembunyikan goresan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_a$ dari seri data diskrit sederhana dan menjelaskan keterbatasannya.</p>
  <h4>Poin bahasan</h4><p>Rumus integral dan diskrit $R_a = \frac{1}{l}\int_0^l |Z(x)|\,dx$; sifat rata-rata absolut.</p>
  <h4>Definisi &amp; notasi</h4><p><em>$R_a$</em>: rata-rata aritmetik nilai mutlak simpangan profil kekasaran terhadap garis rata-rata sepanjang panjang evaluasi (dalam $\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus diskrit: $R_a = \frac{1}{N}\sum_{i=1}^N |Z_i|$. Mudah stabil dan konsisten, tetapi tidak peka terhadap satu puncak tajam atau goresan dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima titik $|Z_i| = 0{,}4; 0{,}6; 0{,}2; 0{,}8; 0{,}5\,\mu\text{m}$ memberi $R_a = 0{,}50\,\mu\text{m}$. Dua permukaan berbeda bentuk (gergaji vs kotak) dapat memiliki $R_a$ persis sama! Latihan: hitung $R_a$ untuk $0{,}2; 0{,}3; 0{,}1; 2{,}0; 0{,}4\,\mu\text{m}$ dan amati efek satu lonjakan.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan $R_a$ tetap sah sebagai kontrol proses umum.</p>
  <h4>Keterkaitan</h4><p>Fondasi perbandingan terhadap $R_z$ di Subbab C. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan $R_a$ sendirian untuk permukaan penyegelan kritis tanpa mengecek $R_z$.</p>
  </details>
  <details>
  <summary><h3>B. Rq (Root Mean Square Roughness)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan parameter deviasi kuadrat yang lebih sensitif terhadap puncak–lembah ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_q$ dan menjelaskan mengapa $R_q \ge R_a$.</p>
  <h4>Poin bahasan</h4><p>Rumus $R_q = \sqrt{\frac{1}{l}\int_0^l Z(x)^2\,dx}$; hubungan tipikal $R_q \approx 1{,}11\,R_a$ pada profil sinus.</p>
  <h4>Definisi &amp; notasi</h4><p><em>$R_q$</em>: simpangan baku tinggi profil terhadap garis rata-rata; sering dipakai di industri optik dan elektronik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena nilai dikuadratkan sebelum dirata-rata, satu goresan besar menaikkan $R_q$ jauh lebih kuat daripada $R_a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data Subbab A ($0{,}4; 0{,}6; 0{,}2; 0{,}8; 0{,}5$), $R_q = \sqrt{(0{,}16+0{,}36+0{,}04+0{,}64+0{,}25)/5}=0{,}539\,\mu\text{m}$ ($>0{,}50$). Latihan: hitung $R_q$ untuk data lonjakan $0{,}2; 0{,}3; 0{,}1; 2{,}0; 0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Di ASME lama terkadang disebut RMS.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan stabilitas parameter pada transisi ISO 21920. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira $R_a$ dan $R_q$ dapat dipakai bergantian tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Rz (Maximum Height of Profile): Definisi ISO vs RzJIS</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan puncak-ke-lembah rata-rata lima segmen dari definisi lama 10 titik Jepang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_z = \frac{1}{5}\sum (R_{p,i} + R_{v,i})$ dan membedakannya dari $R_{z\text{JIS}}$.</p>
  <h4>Poin bahasan</h4><p>Definisi ISO/ASME: $R_z = R_p + R_v$ dirata-rata atas 5 panjang sampling; definisi lama 10 titik (<em>RzJIS</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>$R_z$ (ISO 21920-2 / 4287)</em>: rata-rata tinggi puncak tertinggi ke lembah terdalam dari lima segmen berturutan (dalam $\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: pada tiap segmen $i=1..5$ hitung $R_{z,i} = R_{p,i} + R_{v,i}$, lalu $R_z = \frac{1}{5}\sum R_{z,i}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima segmen memberi $R_{z,i} = 3{,}2; 3{,}6; 3{,}0; 3{,}8; 3{,}4\,\mu\text{m}$ → $R_z = 3{,}40\,\mu\text{m}$. Peringatan: gambar lama Jepang bisa memakai <em>RzJIS</em> (5 puncak tertinggi + 5 lembah terdalam) yang angkanya berbeda! Latihan: hitung $R_z$ dari pasangan $(R_p, R_v)$ tiga segmen.</p>
  <h4>Batas Cakupan</h4><p>JANGAN menerima atau menolak barang memakai konversi kasar $R_z \approx 4$–$7 \times R_a$.</p>
  <h4>Keterkaitan</h4><p>Parameter wajib untuk kontrol kebocoran seal &amp; kelelahan. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan $R_z$ ISO dengan $R_{z\text{JIS}}$ atau DIN lama.</p>
  </details>
  <details>
  <summary><h3>D. Rt (Total Height of Profile) dan Sensitivitas Terhadap Cacat Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ukuran rentang puncak tertinggi ke lembah terdalam di seluruh panjang evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan $R_t$ dari $R_z$ dan memahami mengapa $R_t \ge R_z$.</p>
  <h4>Poin bahasan</h4><p>Definisi $R_t = R_{p,\text{max}} + R_{v,\text{max}}$ sepanjang seluruh $l_n$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>$R_t$</em>: jarak vertikal maksimum antara satu titik tertinggi dan satu titik terendah di keseluruhan panjang evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu berlaku $R_t \ge R_z \ge R_q \ge R_a$ pada profil normal. Satu goresan debu cukup membuat $R_t$ melonjak tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika segmen 3 memiliki satu cekungan dalam ($R_{z,3}=9{,}0\,\mu\text{m}$) sementara empat segmen lain $3{,}0\,\mu\text{m}$, maka $R_z=4{,}2\,\mu\text{m}$ namun $R_t \ge 9{,}0\,\mu\text{m}$. Latihan: jelaskan kapan $R_t$ lebih tepat dipakai daripada $R_z$.</p>
  <h4>Batas Cakupan</h4><p>Perlu pemeriksaan visual agar tidak salah menolak akibat partikel kotoran.</p>
  <h4>Keterkaitan</h4><p>Deteksi cacat tunggal paling sensitif. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_t$ pada permukaan cor kasar tanpa pembersihan ketat.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Tidak Ada Konversi Eksak Ra ke Rz</h3></summary>
  <p><strong>Catatan:</strong> Mencegah praktik berbahaya menaksir $R_z$ dari hasil ukur $R_a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa rasio $R_z/R_a$ bisa berkisar antara 3 hingga lebih dari 10.</p>
  <h4>Poin bahasan</h4><p>Rasio teoritis: profil sinus ($3{,}14$), profil bubut ideal ($\approx 4$), profil goresan tajam/acakan ($>7$–$10$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Bahaya konversi empiris</em>: aturan $R_z \approx 4$–$7\,R_a$ hanya untuk estimasi perencanaan awal, BUKAN dasar inspeksi lulus-tolak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika gambar teknik menulis $R_z$, wajib ukur dan laporkan $R_z$ langsung dari alat ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasok mengonversi $R_a=0{,}8\,\mu\text{m}$ menjadi $R_z=4{,}0\,\mu\text{m}$ padahal goresan nyata memberi $R_z=7{,}5\,\mu\text{m}$ — seal bocor saat uji tekan! Latihan: sebutkan tindakan benar saat pelanggan dan pemasok berbeda pendapat soal nilai $R_z$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku sebagai aturan jempol awal desain.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan disiplin inspeksi. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyetujui kiriman barang berdasar tabel konversi $R_a$-ke-$R_z$ dari internet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Parameter Bentuk &amp; Kurva Abbott-Firestone (Rsk, Rku, Rmr)</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana bentuk puncak–lembah memengaruhi pelumasan dan ketahanan aus.</p>
  <details>
  <summary><h3>A. Rsk (Skewness): Puncak Tajam vs Lembah Penahan Oli</h3></summary>
  <p><strong>Catatan:</strong> Membedakan permukaan negatif (dataran tinggi + lembah) dari positif (banyak puncak runcing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan tanda $R_{{sk}} < 0$, $R_{{sk}} = 0$, dan $R_{{sk}} > 0$.</p>
  <h4>Poin bahasan</h4><p>Rumus momen ketiga ter-normalisasi; $R_{{sk}} < 0$ unggul untuk pelumasan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skewness ($R_{{sk}}$)</em>: ukuran asimetri distribusi tinggi profil terhadap garis rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Permukaan <em>plateau-honed</em> memiliki $R_{{sk}} < 0$ (banyak dataran penopang beban + lembah penyimpan oli).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua liner silinder ber-$R_a$ sama ($0{,}5\,\mu\text{m}$) menunjukkan usia pakai jauh berbeda karena salah satunya ber-$R_{{sk}}=+0{,}8$ (cepat aus). Latihan: pilih tanda $R_{{sk}}$ ideal untuk bantalan luncur.</p>
  <h4>Batas Cakupan</h4><p>Nilai sangat peka terhadap filter ISO 4287 vs 21920.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterbatasan $R_a$ di Bab 3A. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai negatif/positif saat membaca $R_{{sk}}$.</p>
  </details>
  <details>
  <summary><h3>B. Rku (Kurtosis): Ketajaman Puncak Profil</h3></summary>
  <p><strong>Catatan:</strong> Mengenali apakah distribusi tinggi profil landai ($<3$) atau runcing ekstrem ($>3$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai $R_{{ku}}=3$ (Gaussian) dari $R_{{ku}}>3$ (runcing/tajam).</p>
  <h4>Poin bahasan</h4><p>Momen keempat ter-normalisasi; sensitivitas terhadap goresan mikro.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kurtosis ($R_{{ku}}$)</em>: indikator ketajaman (<em>spikiness</em>) distribusi puncak dan lembah profil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai $R_{{ku}}=3$ mencerminkan permukaan gerinda normal; $R_{{ku}}>5$ sering menandakan cacat goresan tajam atau geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lonjakan $R_{{ku}}$ dari $3{,}1$ ke $7{,}4$ pada batch baru langsung memberi sinyal pahat mulai retak mikro. Latihan: tafsirkan kombinasi $R_{{sk}}=-1{,}0$ dan $R_{{ku}}=4{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis statistik momen umum (Bidang 01).</p>
  <h4>Keterkaitan</h4><p>Pasangan diagnostik $R_{{sk}}$ untuk kontrol mutu. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Memakai $R_{{ku}}$ pada panjang evaluasi terlalu pendek.</p>
  </details>
  <details>
  <summary><h3>C. Kurva Abbott-Firestone (Material Ratio Curve / Rmr)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan persentase material padat pada setiap kedalaman potongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca persentase kontak tumpuan (<em>bearing ratio</em>) pada kedalaman tertentu.</p>
  <h4>Poin bahasan</h4><p>Sumbu vertikal (kedalaman $c$); sumbu horizontal (persentase material $R_{{mr}}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kurva BAC / Rmr</em>: profil kumulatif yang mensimulasikan seberapa cepat area kontak bertambah saat permukaan mulai aus (<em>running-in</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi 3 zona utama: puncak ($R_{pk}$), inti ($R_k$), dan lembah ($R_{vk}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan <em>honing</em> silinder ideal memiliki $R_{pk}$ kecil (minim aus awal), $R_k$ stabil, dan $R_{vk}$ cukup (penahan oli). Latihan: sketsa kurva Rmr berbentuk huruf 'S' miring.</p>
  <h4>Batas Cakupan</h4><p>Detail parameter $R_k$ diatur pada ISO 21920-2 (sebelumnya ISO 13565-2).</p>
  <h4>Keterkaitan</h4><p>Sangat populer pada industri otomotif. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Hanya meminta $R_a$ pada gambar dinding silinder mesin modern.</p>
  </details>
  <details>
  <summary><h3>D. Parameter Spasi (RSm) untuk Permukaan Periodik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur jarak rata-rata antar-puncak alur pahat atau tekstur berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil periodik (bubut) dari acak (gerinda).</p>
  <h4>Poin bahasan</h4><p>Lebar elemen profil $X_{si}$; rata-rata $R_{{Sm}}$ (dalam $\mu\text{m}$ atau mm).</p>
  <h4>Definisi &amp; notasi</h4><p><em>$R_{{Sm}}$</em>: jarak horizontal rata-rata antar-elemen profil (satuan panjang) yang mencerminkan <em>feed rate</em> pahat bubut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada proses bubut ideal, $R_{{Sm}}$ hampir sama dengan laju pemakanan (<em>feed</em>) per putaran ($f$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bubut dengan feed $0{,}15\,\text{mm/rev}$ menghasilkan $R_{{Sm}}\approx 150\,\mu\text{m}$. Latihan: hitung perkiraan $R_{{Sm}}$ untuk feed $0{,}20\,\text{mm/rev}$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan cutoff profil periodik memakai $R_{{Sm}}$, bukan $R_a$ (Bab 5B).</p>
  <h4>Keterkaitan</h4><p>Kunci penentuan filter ISO 4288/21920-3. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel cutoff $R_a$ pada permukaan bubut beralur lebar periodik.</p>
  </details>
  <details>
  <summary><h3>E. Memilih 1–2 Parameter Pendamping Ra yang Tepat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari daftar 15 parameter yang membingungkan operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan kebutuhan fungsi dengan kombinasi parameter minimum.</p>
  <h4>Poin bahasan</h4><p>Seal → $R_a + R_z$; bantalan oli → $R_a + R_{{sk}}/R_{vk}$; kontrol bubut → $R_a + R_{{Sm}}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Spesifikasi ramping</em>: memilih pasangan parameter paling sedikit yang benar-benar menangkap risiko kegagalan fungsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mencantumkan parameter yang tidak memiliki korelasi fungsional atau tidak mampu diukur oleh alat pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti $R_a$ tunggal pada dudukan seal menjadi kombinasi $R_a$ + $R_z$ menekan klaim bocor secara drastis. Latihan: pilih dua parameter tepat untuk permukaan optik reflektor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Menutup blok parameter sebelum pemilihan cutoff Bab 5. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan seluruh daftar parameter software ke satu gambar teknik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemilihan Cutoff ($\lambda_c$) dan Panjang Evaluasi</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan cara memilih filter cutoff sesuai ISO 4288 / ISO 21920-3 agar angka ukur sah dan dapat dibandingkan.</p>
  <details>
  <summary><h3>A. Tabel Cutoff Default untuk Profil Non-Periodik (Gerinda, Cor)</h3></summary>
  <p><strong>Catatan:</strong> Memilih $\lambda_c$ berdasarkan rentang perkiraan $R_a$ dan $R_z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan nilai $R_a$ perkiraan ke cutoff standar $0{,}25; 0{,}8; 2{,}5; 8\,\text{mm}$.</p>
  <h4>Poin bahasan</h4><p>Contoh standar: $R_a \le 0{,}02 \to 0{,}08$; $0{,}02$–$0{,}1 \to 0{,}25$; $0{,}1$–$2 \to 0{,}8$; $2$–$10 \to 2{,}5\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cutoff ($\lambda_c$)</em>: batas panjang gelombang yang memisahkan kekasaran (lebih pendek) dari waviness (lebih panjang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: bila hasil ukur jatuh di luar rentang cutoff awal yang dipilih, ulangi pengukuran memakai cutoff sesuai tabel!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengira benda halus ($0{,}8\,\text{mm}$), ternyata terbaca $R_a=3{,}2\,\mu\text{m}$ → wajib ulang pakai $\lambda_c=2{,}5\,\text{mm}$ ($l_n=12{,}5\,\text{mm}$). Latihan: tentukan $\lambda_c$ dan $l_n$ untuk permukaan target $R_a=1{,}2\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak transisi dirujuk langsung pada ISO 21920-3.</p>
  <h4>Keterkaitan</h4><p>Dasar pengaturan wajib sebelum menekan tombol Start. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan alat ukur terus di setelan default $\lambda_c=0{,}8\,\text{mm}$ untuk semua benda dari cermin hingga coran kasar.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Cutoff untuk Profil Periodik (Bubut, Frais)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jarak spasi $R_{{Sm}}$ alih-alih $R_a$ untuk permukaan berpola teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih $\lambda_c$ untuk alur pahat teratur.</p>
  <h4>Poin bahasan</h4><p>Rentang $R_{{Sm}}$ (contoh: $0{,}13$–$0{,}4\,\text{mm} \to \lambda_c=0{,}8\,\text{mm}$; $0{,}4$–$1{,}3\,\text{mm} \to \lambda_c=2{,}5\,\text{mm}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Profil periodik</em>: permukaan dengan pengulangan alur seragam seperti bekas proses bubut atau frais ujung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan panduan $R_{{Sm}}$ agar filter tidak secara keliru memotong alur pahat asli sebagai waviness.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alur bubut kasar dengan $R_{{Sm}}=0{,}6\,\text{mm}$ wajib memakai $\lambda_c=2{,}5\,\text{mm}$. Latihan: sebutkan dampak bila memakai $\lambda_c=0{,}25\,\text{mm}$ pada permukaan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Cek manual ISO 21920-3 untuk kasus batas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali parameter Bab 4D. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai cutoff terlalu kecil sehingga $R_a$ terbaca tampak jauh lebih halus dari sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Filter $\lambda_s$ dan Pengaruh Radius Ujung Stylus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas resolusi horizontal instrumen kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi radius stylus ($2\,\mu\text{m}$ atau $5\,\mu\text{m}$) dan $\lambda_s$ ($2{,}5$ atau $8\,\mu\text{m}$).</p>
  <h4>Poin bahasan</h4><p>Stylus ujung intan $2\,\mu\text{m}$ (permukaan sangat halus) vs $5\,\mu\text{m}$ (umum); efek penyaringan mekanis ujung jarum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cutoff pendek ($\lambda_s$)</em>: filter yang membuang derau elektronik frekuensi sangat tinggi dan menyeragamkan respons ujung stylus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan radius stylus cukup kecil untuk masuk ke lembah profil tanpa mengambang di puncak (<em>bridging</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stylus $5\,\mu\text{m}$ pada permukaan halus berpori sempit dapat menghasilkan nilai $R_a$ sedikit lebih rendah dibanding stylus $2\,\mu\text{m}$. Latihan: sebutkan kombinasi standar untuk $\lambda_c=0{,}8\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Ujung stylus retak/aus harus segera diganti.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan alat kontak Bab 6. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengukur permukaan halus dengan ujung stylus yang sudah tumpul akibat jatuh.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Mengukur Fitur Sangat Pendek (< 4 mm)</h3></summary>
  <p><strong>Catatan:</strong> Menangani alur O-ring atau bahu poros sempit yang tidak muat 5× cutoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih cutoff lebih kecil atau mengurangi jumlah segmen dengan catatan eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pengurangan jumlah segmen dari 5 menjadi 3 atau penurunan $\lambda_c$ sesuai kesepakatan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kompromi panjang evaluasi</em>: penyesuaian terdokumentasi ketika geometri komponen tidak memungkinkan panjang evaluasi standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat perubahan cutoff dan jumlah segmen secara jelas di laporan agar kedua pihak memakai metode identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lebar landasan seal hanya $2{,}2\,\text{mm}$ → gunakan $\lambda_c=0{,}25\,\text{mm}$ ($l_n=1{,}25\,\text{mm}$) atau metode optik non-kontak. Latihan: usulkan solusi pengukuran untuk bahu poros lebar $1{,}8\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Perubahan standar wajib disetujui pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kendala umum komponen kecil di bengkel. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan stylus jatuh ke udara di tepi benda lalu tetap memakai angka tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pengaturan Filter Sebelum Uji Banding</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan 4 setelan utama antara pemasok dan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah 90% sengketa kekasaran dengan menyamakan parameter ukur.</p>
  <h4>Poin bahasan</h4><p>Cek: (1) Standar (ISO 4287 vs 21920); (2) Filter (Gauss vs 2RC); (3) $\lambda_c$ dan $\lambda_s$; (4) Jumlah segmen / $l_n$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kontrak setelan profilometer</em>: kesepakatan tertulis 4 angka pengaturan alat agar dua pabrik memperoleh hasil sepadan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika supplier dan pelanggan berbeda hasil, ukur ulang <em>benda yang sama</em> menggunakan keempat setelan yang disamakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih $R_z$ sebesar $1{,}8\,\mu\text{m}$ antara dua pabrik langsung hilang saat keduanya sama-sama memakai Gauss $\lambda_c=0{,}8\,\text{mm}$. Latihan: susun satu baris spesifikasi filter untuk dicetak di lembar QC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi internal software.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan panduan resolusi sengketa. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung menolak kiriman pemasok sebelum memeriksa setelan cutoff masing-masing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Profilometer Kontak (Stylus Tester): Prinsip dan Praktik</h2></summary>
<p><strong>Catatan:</strong> Memandu penggunaan alat ukur kekasaran kontak tipe skid dan skidless di bengkel maupun laboratorium.</p>
  <details>
  <summary><h3>A. Arsitektur Stylus Tester: Skid vs Skidless</h3></summary>
  <p><strong>Catatan:</strong> Membedakan alat portabel bengkel (<em>skid</em>) dari sistem laboratorium ber-datum lurus (<em>skidless</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kapan tipe <em>skid</em> cukup dan kapan <em>skidless</em> wajib dipakai.</p>
  <h4>Poin bahasan</h4><p>Tipe <em>skid</em> (bantalan luncur ikut menyentuh benda, hanya ukur R); tipe <em>skidless</em> (referensi presisi internal, mampu ukur P, W, R, dan bentuk).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Skid</em>: sepatu pelindung di dekat jarum yang bertindak sebagai datum mekanik mengikuti gelombang makro permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tipe <em>skid</em> untuk kontrol cepat $R_a/R_z$ di bengkel; gunakan <em>skidless</em> bila butuh profil $W$, lengkungan, atau permukaan beralur dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profilometer portabel ber-<em>skid</em> sangat tangguh dibawa ke samping mesin bubut untuk cek cepat $R_a$. Latihan: sebutkan satu jenis permukaan yang tidak cocok diukur tipe <em>skid</em>.</p>
  <h4>Batas Cakupan</h4><p>Skid tidak dapat dipakai untuk fitur melengkung tajam.</p>
  <h4>Keterkaitan</h4><p>Dasar pemilihan instrumen QC. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai alat ber-<em>skid</em> untuk menilai waviness atau kebulatan.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Pengukuran Aman dan Pencegahan Getaran</h3></summary>
  <p><strong>Catatan:</strong> Langkah operasional dari pembersihan benda hingga pembacaan grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 6 langkah ukur standar tanpa merusak ujung intan.</p>
  <h4>Poin bahasan</h4><p>Bersihkan minyak/geram → posisikan tegak lurus <em>lay</em> → ratakan sumbu <em>pick-up</em> → cek kecepatan ukur → jalankan → simpan grafik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Alignment pick-up</em>: menjaga badan probe sejajar permukaan uji agar jarum tidak mentok batas atas atau bawah rentang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jauhkan pengujian dari meja mesin yang sedang menyala atau benturan lantai; letakkan benda pada V-block kokoh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran pompa kecil di dekat meja uji dapat menambah $+0{,}3\,\mu\text{m}$ palsu pada $R_a$ permukaan cermin. Latihan: buat checklist 5 baris untuk stasiun uji roughness.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggantian modul elektronik internal.</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi langsung Bab 1C dan Bab 5. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan benda silinder di atas meja tanpa V-block sehingga bergulir saat ditarik stylus.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi dengan Spesimen Acuan (Reference Specimen)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan profilometer menggunakan blok acuan bergelombang sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah bacaan alat masih dalam batas $\pm 5\%$–$10\%$ dari nilai spesimen.</p>
  <h4>Poin bahasan</h4><p>Spesimen acuan kaca/logam (ISO 5436-1 Tipe C); cek nilai $R_a$ dan $R_z$ tersertifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Spesimen acuan periodik</em>: artefak bergelombang teratur (misal $R_a=2{,}97\,\mu\text{m}$) untuk cek cepat kondisi ujung stylus dan sensitivitas transduser.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan verifikasi di awal setiap shift dengan minimal 3 kali lintasan di area berbeda spesimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila bacaan pada spesimen $2{,}97\,\mu\text{m}$ tiba-tiba turun ke $2{,}45\,\mu\text{m}$, ujung intan kemungkinan besar kotor atau patah. Latihan: hitung persen deviasi jika terbaca $2{,}88\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi laboratorium terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Mendeteksi kerusakan jarum lebih dini. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Memakai benda kerja bekas sebagai acuan kalibrasi.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Goresan Stylus pada Material Lunak</h3></summary>
  <p><strong>Catatan:</strong> Melindungi permukaan aluminium halus, tembaga, atau plastik optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali risiko gaya tekan stylus ($0{,}7$–$4\,\text{mN}$) pada material lunak.</p>
  <h4>Poin bahasan</h4><p>Gaya kontak jarum; jejak mikroskopis (<em>burnishing</em>) pada permukaan sangat lunak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Deformasi permukaan lunak</em>: kondisi ketika jarum intan menoreh parit mikro pada sampel sehingga hasil baca tidak lagi asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alat ber-gaya rendah ($0{,}75\,\text{mN}$) atau beralih ke metode optik non-kontak (Bab 7) untuk optik/polimer lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa akrilik yang diukur profilometer kontak meninggalkan garis goresan permanen yang merusak fungsi optiknya. Latihan: sebutkan dua material yang sebaiknya diukur non-kontak.</p>
  <h4>Batas Cakupan</h4><p>Batas kekerasan spesifik dirujuk ke manual OEM.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke profilometri optik Bab 7. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menarik stylus di atas cermin emas atau plastik optik tanpa izin rekayasa.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Jumlah Pengukuran &amp; Lokasi Sampel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan pengambilan sampel multi-titik agar mewakili seluruh permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah lintasan minimum (umumnya 3 posisi berbeda).</p>
  <h4>Poin bahasan</h4><p>Distribusi 3 titik (awal, tengah, akhir) atau 3 sudut ($120^{\circ}$) pada poros silinder.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Representativitas sampel</em>: memastikan satu titik halus kebetulan tidak menutupi bagian lain yang terlalu kasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan nilai rata-rata dan nilai maksimum (terutama di bawah aturan <em>max rule</em> ISO 21920-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu poros memiliki $R_a = 0{,}6; 0{,}7; 1{,}4\,\mu\text{m}$ — variasi ini menandakan getaran pahat di ujung bebas poros. Latihan: tentukan 3 titik ukur untuk permukaan blok silinder.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan sampel statistik lot produk berada di SPC/AQL.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi aturan 16% vs max rule Bab 9. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur 1 titik lalu langsung menandatangani sertifikat lulus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Profilometri Optik Non-Kontak (Sekilas &amp; Pemilihan)</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan teknologi modern berbasis cahaya untuk benda lunak, mikro, atau berkecepatan tinggi.</p>
  <details>
  <summary><h3>A. Prinsip White Light Interferometry (WLI)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur peta permukaan 3D tanpa menyentuh benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan kecepatan dan peta 3D WLI dibanding stylus tunggal.</p>
  <h4>Poin bahasan</h4><p>Interferensi cahaya putih; pemindaian vertikal (<em>scanning</em>); resolusi sub-nanometer.</p>
  <h4>Definisi &amp; notasi</h4><p><em>WLI</em>: teknik optik yang menemukan puncak koherensi cahaya putih di tiap piksel kamera untuk membentuk peta tinggi 3D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sangat ideal untuk permukaan optik, semikonduktor, dan komponen medis yang tidak boleh tergores.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: inspeksi implan sendi titanium memeriksa kekasaran seluruh area dalam hitungan detik tanpa goresan. Latihan: sebutkan dua keuntungan utama WLI dibanding stylus kontak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan citra 3D penuh (ISO 25178).</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif modern dari Bab 6. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira alat optik selalu akurat pada permukaan miring curam atau sangat transparan.</p>
  </details>
  <details>
  <summary><h3>B. Konfokal Kromatik dan Focus Variation</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan opsi non-kontak untuk permukaan kasar atau curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan aplikasi <em>focus variation</em> untuk pahat potong dan cetakan.</p>
  <h4>Poin bahasan</h4><p>Kamera resolusi tinggi; kedalaman fokus sempit; kemampuan menangkap sudut kemiringan besar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Focus variation</em>: metode optik yang memanfaatkan ketajaman fokus di tiap piksel untuk merekonstruksi topografi permukaan kasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mampu mengukur geometri tepi pahat karbida yang mustahil diukur oleh WLI klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit keausan mata pahat frais menggunakan peta 3D <em>focus variation</em>. Latihan: bandingkan WLI vs <em>focus variation</em> untuk benda logam matte gelap.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi lensa objektif dirujuk ke manual instrumen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta pilihan alat Bab 7D. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Memilih alat optik hanya berdasarkan harga tanpa menguji reflektivitas sampel nyata.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Hasil Optik Bisa Berbeda dari Hasil Stylus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan saat dua metode menghasilkan angka berbeda pada benda sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut faktor kemiringan, pantulan, dan filter piksel.</p>
  <h4>Poin bahasan</h4><p>Perbedaan radius kontak (stylus $2\,\mu\text{m}$ vs spot cahaya); <em>optical artifacts</em> pada tepi tajam; minyak residu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Diskrepansi kontak vs optik</em>: perbedaan alami karena stylus menyaring secara mekanik sedangkan cahaya berinteraksi dengan sifat pantul material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bersihkan lapisan oli tipis karena oli transparan membingungkan pantulan cahaya interferometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: goresan mikro yang terpantul ganda pada sensor optik membuat nilai $R_z$ tampak lebih tinggi dari bacaan stylus. Latihan: sebutkan dua langkah verifikasi bila hasil optik dan stylus berselisih.</p>
  <h4>Batas Cakupan</h4><p>Gunakan satu metode yang sama dalam satu kontrak pelanggan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan resolve sengketa Bab 5E. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengganti pengujian stylus kontrak ke optik tanpa uji korelasi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Pemilihan: Kontak vs Optik Non-Kontak</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih teknologi yang tepat guna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan biaya, kecepatan, risiko gores, dan ukuran benda.</p>
  <h4>Poin bahasan</h4><p>Kriteria: kekerasan sampel, kompleksitas geometri, throughput, dan anggaran.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Keputusan instrumen permukaan</em>: memilih stylus untuk bengkel umum dan optik untuk benda mikro/lunak/3D bernilai tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pabrik pemesinan umum biasanya memulai dari stylus portabel lalu menambah optik hanya untuk lini kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bengkel CNC komponen baja cukup memakai stylus tester; laboratorium lensa kamera wajib memakai WLI. Latihan: tentukan pilihan alat untuk tiga produk berbeda.</p>
  <h4>Batas Cakupan</h4><p>Analisis finansial penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk pembacaan simbol gambar. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Membeli sistem optik mahal padahal 95% produk hanya membutuhkan cek cepat $R_a$ baja.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik Aman Pemakaian Alat Optik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan hasil peta 3D dari debu dan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut 3 syarat ruang kerja untuk profilometer optik.</p>
  <h4>Poin bahasan</h4><p>Isolasi getaran, kebersihan permukaan sampel, dan kalibrasi pembesaran lensa.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gerbang uji optik</em>: pembersihan udara kering dan kalibrasi <em>step height</em> sebelum perekaman data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek fokus dan pencahayaan agar tidak terjadi piksel jenuh (<em>oversaturated</em>) atau kosong (<em>dropout</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan baja yang berminyak memicu 30% <em>dropout</em> piksel yang merusak perhitungan $R_a$. Latihan: buat daftar 3 cek awal sebelum pemindaian optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup servis optik internal.</p>
  <h4>Keterkaitan</h4><p>Menjaga mutu data non-kontak. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Langsung memindai sampel yang masih basah oleh cairan pendingin (<em>coolant</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Membaca Simbol Roughness pada Gambar Teknik (ISO 1302 &amp; ISO 21920-1)</h2></summary>
<p><strong>Catatan:</strong> Mengajarkan tata bahasa notasi kekasaran permukaan di gambar teknik lama maupun baru.</p>
  <details>
  <summary><h3>A. Tiga Simbol Dasar Proses Pembuatan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simbol terbuka, bergaris datar, dan berlingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan ketiga simbol dasar pada gambar teknik.</p>
  <h4>Poin bahasan</h4><p>Terbuka (proses bebas); garis datar menutup segitiga (wajib buang material: bubut/gerinda); lingkaran dalam V (dilarang buang material: cor/roll).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Simbol proses permukaan</em>: instruksi visual ringkas yang membatasi metode manufaktur yang boleh dipakai untuk mencapai tekstur tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ada lingkaran di dalam V, permukaan harus dibiarkan asli hasil cetakan/rolling tanpa digerinda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simbol tertutup bergaris dengan tulisan <code>Ra 0,8</code> berarti wajib dikerjakan lewat pemesinan hingga maksimal $0{,}8\,\mu\text{m}$. Latihan: gambar dan beri arti ketiga simbol dasar.</p>
  <h4>Batas Cakupan</h4><p>Detail penuh posisi teks dirujuk ke standar ISO 21920-1.</p>
  <h4>Keterkaitan</h4><p>Jembatan utama antara desain (CAD) dan produksi. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menggerinda permukaan yang bertanda lingkaran (dilarang buang material).</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Simbol Baru ISO 21920-1 vs Simbol Lama ISO 1302</h3></summary>
  <p><strong>Catatan:</strong> Mengenali penanda simbol yang menunjukkan aturan standar mana yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan notasi lama dari modifikasi simbol ISO 21920-1.</p>
  <h4>Poin bahasan</h4><p>Penambahan elemen identifikasi standar pada kaki panjang simbol; urutan penulisan filter &amp; parameter.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Transisi notasi gambar</em>: memahami bahwa gambar bertanda ISO 21920 dibaca dengan aturan baru, sedangkan simbol lama dibaca di bawah ISO 1302.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa blok judul (<em>title block</em>) gambar untuk memastikan edisi standar GPS yang diacu proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu simbol lama bertulis <code>Ra 1,6</code> secara implisit menggunakan cutoff default dan aturan 16%; simbol baru ISO 21920 menggunakan <em>max rule</em>. Latihan: sebutkan lokasi informasi standar rujukan pada gambar kerja.</p>
  <h4>Batas Cakupan</h4><p>Jangan mengubah notasi pelanggan tanpa persetujuan ECN.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 1D. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan catatan kaki standar pada blok judul gambar.</p>
  </details>
  <details>
  <summary><h3>C. Membaca Batas Atas (U), Batas Bawah (L), dan Arah Lay</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan notasi spesifikasi lengkap termasuk batasan rentang dan pola goresan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca simbol <code>U Ra 0,8</code> / <code>L Ra 0,4</code> dan simbol <em>lay</em> (<code>=</code>, <code>⊥</code>, <code>X</code>, <code>M</code>, <code>C</code>, <code>R</code>).</p>
  <h4>Poin bahasan</h4><p>Kode arah <em>lay</em>: <code>=</code> (sejajar), <code>⊥</code> (tegak lurus), <code>X</code> (silang), <code>C</code> (konsentris), <code>R</code> (radial).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Spesifikasi dua sisi</em>: menetapkan batas bawah dan atas sekaligus bila permukaan tidak boleh terlalu kasar maupun terlalu licin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisikan simbol arah <em>lay</em> di sebelah kanan bawah kaki segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simbol <code>X</code> pada dinding silinder menandakan pola <em>cross-hatch</em> hasil proses <em>honing</em>. Latihan: terjemahkan notasi <code>⊥ U Rz 6,3</code> dalam satu kalimat Bahasa Indonesia jelas.</p>
  <h4>Batas Cakupan</h4><p>Detail lengkap kode filter dirujuk ke ISO 21920-1.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah baca arah ukur Bab 1C. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memasang arah ukur sejajar garis saat gambar meminta kontrol melintang.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Umum (General Roughness) di Blok Judul</h3></summary>
  <p><strong>Catatan:</strong> Memahami tekstur standar untuk seluruh permukaan yang tidak diberi simbol khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca notasi 'dalam kurung' yang berlaku bagi sisa permukaan benda.</p>
  <h4>Poin bahasan</h4><p>Notasi sudut kanan atas/blok judul untuk kekasaran umum.</p>
  <h4>Definisi &amp; notasi</h4><p><em>General callout</em>: aturan penghematan gambar yang menetapkan kekasaran default (misal <code>Ra 3,2</code>) bagi semua permukaan tanpa simbol lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari simbol di atas blok judul sebelum mengira suatu permukaan 'tidak memiliki syarat kekasaran'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hanya 3 permukaan kritis yang diberi simbol khusus <code>Ra 0,4</code>, sementara seluruh sisi luar lainnya tunduk pada aturan umum <code>Ra 3,2</code>. Latihan: sebutkan keuntungan desain menggunakan <em>general callout</em>.</p>
  <h4>Batas Cakupan</h4><p>Jangan sampai ada dua aturan umum bertentangan di lembar yang sama.</p>
  <h4>Keterkaitan</h4><p>Mencegah biaya pemesinan berlebih. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap permukaan tanpa panah simbol boleh dibiarkan kasar tak terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Membaca 3 Contoh Notasi Gambar Nyata</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan terjemahan notasi gambar menjadi instruksi kerja QC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan alat, arah ukur, filter, dan batas lulus dari satu simbol lengkap.</p>
  <h4>Poin bahasan</h4><p>Ekstrak: metode manufaktur, arah <em>lay</em>, parameter, cutoff, dan batas angka.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lembar penerjemah simbol</em>: mengubah kode ringkas desainer menjadi lembar kerja operator tanpa salah tafsir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi jenis simbol (tertutup, terbuka, lingkaran); (2) catat metode manufaktur dan arah <em>lay</em>; (3) salin parameter ($R_a$/$R_z$), nilai cutoff $\lambda_c$, dan jumlah panjang sampel; (4) terapkan aturan keputusan (default 16% vs maks).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: diberikan tiga simbol simulasi (gerinda datar, bubut poros, dan permukaan cor), tulis masing-masing instruksi inspeksi lengkapnya.</p>
  <h4>Batas Cakupan</h4><p>Selalu konfirmasi bila ada simbol ambigu sebelum produksi massal.</p>
  <h4>Keterkaitan</h4><p>Menutup blok gambar teknik sebelum masuk aturan keputusan Bab 9. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menebak arti simbol langka tanpa membuka standar rujukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aturan Keputusan Lulus-Tolak: Aturan 16% vs Max Rule</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan perbedaan besar aturan penerimaan default antara standar lama (ISO 1302) dan baru (ISO 21920-1).</p>
  <details>
  <summary><h3>A. Aturan 16% (ISO 1302 / ISO 4288 Lama)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana hingga 1 dari 6 nilai ukur dulu masih diizinkan melewati batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur kerja pengambilan 3–6 titik pada aturan 16%.</p>
  <h4>Poin bahasan</h4><p>Bila nilai pertama $\le 70\%$ batas → langsung lulus; bila $>100\%$ → cek ulang 5 titik lain, maks 1 boleh lewat batas.</p>
  <h4>Definisi &amp; notasi</h4><p><em>16% rule</em>: aturan penerimaan statistik lama yang mentoleransi sekitar 16% (seperenam) pengukuran melebihi batas atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika batas $R_a = 1{,}6\,\mu\text{m}$ dan bacaan awal di bawah $1{,}12\,\mu\text{m}$ ($70\%$), benda bisa segera diterima; bila di dekat batas, ambil lebih banyak bacaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 6 pengukuran menghasilkan $1{,}4; 1{,}5; 1{,}5; 1{,}7; 1{,}4; 1{,}5\,\mu\text{m}$ — lulus di bawah aturan 16% karena hanya 1 dari 6 yang melewati $1{,}6$. Latihan: tentukan status jika 2 dari 6 titik melewati batas.</p>
  <h4>Batas Cakupan</h4><p>Tidak lagi menjadi aturan default pada gambar ISO 21920-1 baru.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perbedaan keputusan lama vs baru Bab 1D. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan 16% secara diam-diam pada gambar bertanda <em>max rule</em>.</p>
  </details>
  <details>
  <summary><h3>B. Max Rule sebagai Default Baru ISO 21920-1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa tidak satu pun nilai terukur boleh melewati batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan implikasi praktis <em>max rule</em> terhadap variabilitas proses manufaktur.</p>
  <h4>Poin bahasan</h4><p>Nol toleransi pelampauan pada seluruh titik yang diukur; ketatnya kontrol proses.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Max rule</em>: aturan penerimaan ketat tempat setiap pengukuran individu wajib memenuhi batas tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada contoh Subbab A ($1{,}4; 1{,}5; 1{,}5; 1{,}7; 1{,}4; 1{,}5$), benda yang dulu lulus di bawah aturan 16% kini <strong>ditolak</strong> di bawah <em>max rule</em>!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan gambar pelanggan dari ISO 1302 ke ISO 21920 menuntut tim produksi menurunkan rata-rata proses agar titik tertinggi pun tetap aman di bawah batas. Latihan: hitung berapa margin proses ideal bila standar memakai <em>max rule</em>.</p>
  <h4>Batas Cakupan</h4><p>Aturan 16% masih bisa dipakai bila tertulis eksplisit di gambar baru.</p>
  <h4>Keterkaitan</h4><p>Inti pembaruan kendali mutu ISO 21920. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau nilai rata-rata $R_a$ di SPC sementara nilai maksimum melampaui batas.</p>
  </details>
  <details>
  <summary><h3>C. Mengintegrasikan Ketidakpastian Ukur (ISO 14253-1)</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa pengukuran kekasaran juga memiliki ketidakpastian sekitar 5%–15%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan zona aman sederhana di dekat batas spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Sumber $U$ roughness: spesimen kalibrasi, gaya/keausan stylus, filter, dan variasi lokal permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian kekasaran</em>: rentang wajar hasil ukur profilometer yang umumnya jauh lebih besar secara persentase dibanding mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah batas gambar masih jauh di atas bacaan terburuk ditambah margin $U$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target $R_a \le 0{,}8\,\mu\text{m}$ dengan $U\approx 0{,}08\,\mu\text{m}$ menuntut kehati-hatian ekstra pada bacaan $0{,}74$–$0{,}80\,\mu\text{m}$. Latihan: sebutkan dua faktor terbesar penyumbang $U$ profilometer.</p>
  <h4>Batas Cakupan</h4><p>Rincian hukum <em>guard band</em> berada di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 25 kembali ke Buku 23. Sumber: [S3] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap layar digital '0,79 µm' menjamin pasti di bawah '0,80 µm'.</p>
  </details>
  <details>
  <summary><h3>D. Menangani Variasi Ekstrem Antar-Lokasi di Satu Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah perbedaan bacaan menandakan cacat lokal atau variasi wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan goresan fisik acak dari ketidakstabilan pemesinan.</p>
  <h4>Poin bahasan</h4><p>Uji ulang di dekat lokasi tertinggi; inspeksi visual dengan kaca pembesar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Investigasi titik panas</em>: memverifikasi apakah angka lonjakan berasal dari serbuk kotoran atau cacat permukaan permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan area dengan kapas/pelarut lalu ukur ulang tepat di sampingnya (bukan di jalur bekas goresan pertama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu titik $R_z=12\,\mu\text{m}$ turun menjadi $3{,}5\,\mu\text{m}$ setelah sisa geram tipis dibersihkan. Latihan: buat alur 3 langkah saat menemukan satu bacaan ekstrem tinggi.</p>
  <h4>Batas Cakupan</h4><p>Jangan menghapus bacaan tinggi tanpa bukti visual penyebab.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejujuran data inspeksi. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Terus mengukur ulang di titik berbeda hingga mendapat angka kecil lalu hanya melaporkan yang kecil.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Aturan Lama vs Baru</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel ringkas untuk pelatihan inspektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih aturan sesuai simbol gambar dalam 10 detik.</p>
  <h4>Poin bahasan</h4><p>Bandingkan: dokumen acuan, jumlah bacaan, titik lolos, dan risiko penolakan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kartu rujukan keputusan</em>: ringkasan visual perbedaan ISO 1302 (16% rule) dan ISO 21920-1 (max rule).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan salinan pada workstation profilometer agar tidak terjadi salah penerapan antar-shift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator shift malam langsung memeriksa penanda standar pada gambar sebelum memutuskan lot poros kritis. Latihan: buat 2 pertanyaan cepat untuk mengecek kepatuhan aturan di pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hukum kontrak.</p>
  <h4>Keterkaitan</h4><p>Menutup blok standar &amp; keputusan Bab 9. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan satu aturan tunggal ke semua gambar pelanggan tanpa memeriksa standar acuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hubungan Proses Manufaktur dengan Rentang Roughness Tipikal</h2></summary>
<p><strong>Catatan:</strong> Memberi peta realistis kekasaran yang dapat dicapai setiap proses dari pengecoran hingga lapping.</p>
  <details>
  <summary><h3>A. Proses Tanpa Pemesinan: Cor Pasir, Tempa, dan Die Casting</h3></summary>
  <p><strong>Catatan:</strong> Memahami keterbatasan tekstur awal proses pembentukan primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rentang $R_a$ wajar untuk pengecoran pasir vs <em>die casting</em>.</p>
  <h4>Poin bahasan</h4><p>Cor pasir ($R_a \approx 12{,}5$–$25\,\mu\text{m}$); tempa/roll ($3{,}2$–$12{,}5\,\mu\text{m}$); <em>die casting</em> ($0{,}8$–$3{,}2\,\mu\text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tekstur bawaan cetakan</em>: batas kekasaran minimum yang ditentukan langsung oleh bahan cetakan dan pendinginan logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan meminta $R_a=0{,}8\,\mu\text{m}$ langsung dari cor pasir tanpa menambahkan operasi pemesinan lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumah gearbox cor pasir memerlukan tahap <em>milling</em> pada permukaan dudukan paking. Latihan: pilih proses paling ekonomis untuk permukaan bracket kasar $R_a\le 6{,}3\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Parameter pengecoran rinci berada di rumpun Pengecoran.</p>
  <h4>Keterkaitan</h4><p>Membantu perancang menghindari spesifikasi mustahil. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan tuntutan halus pada sisi komponen yang dinyatakan tidak dibubut.</p>
  </details>
  <details>
  <summary><h3>B. Pemesinan Konvensional: Bubut, Frais, dan Bor</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan laju pemakanan ($f$) dan radius ujung pahat ($r_\varepsilon$) dengan kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung estimasi teoritis kekasaran bubut $R_t \approx f^2/(8r_\varepsilon)$.</p>
  <h4>Poin bahasan</h4><p>Rumus kinematis bubut: $R_t \approx \frac{f^2}{8 r_\varepsilon}$ dan $R_a \approx \frac{f^2}{32 r_\varepsilon}$ (satuan sama).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kekasaran teoritis kinematis</em>: batas terbaik akibat geometri lintasan pahat sebelum ditambah efek getaran dan <em>built-up edge</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperhalus hasil bubut, kurangi feed $f$ atau perbesar radius hidung insert $r_\varepsilon$ (efek kuadrat pada $f$ sangat kuat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f=0{,}20\,\text{mm/rev}$, $r_\varepsilon=0{,}8\,\text{mm}$ memberi $R_t\approx 0{,}04/6{,}4=0{,}00625\,\text{mm}=6{,}25\,\mu\text{m}$ ($R_a\approx 1{,}56\,\mu\text{m}$). Latihan: hitung dampak menurunkan feed menjadi $0{,}10\,\text{mm/rev}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai nyata di bengkel umumnya lebih kasar akibat getaran dan keausan pahat.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung rumus desain manufaktur. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan kecepatan spindle tanpa menurunkan laju feed saat mencari hasil halus.</p>
  </details>
  <details>
  <summary><h3>C. Proses Finishing: Gerinda (Grinding), Honing, dan Lapping</h3></summary>
  <p><strong>Catatan:</strong> Memetakan capaian kelas mikro-meter hingga sub-mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih proses <em>finishing</em> yang tepat untuk target $R_a$ di bawah $0{,}8\,\mu\text{m}$.</p>
  <h4>Poin bahasan</h4><p>Gerinda ($0{,}1$–$1{,}6\,\mu\text{m}$); <em>honing</em> ($0{,}05$–$0{,}4\,\mu\text{m}$); <em>lapping/polishing</em> ($0{,}01$–$0{,}1\,\mu\text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Biaya eksponensial finishing</em>: setiap penurunan satu tingkat kelas kekasaran membutuhkan waktu dan biaya proses berlipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan gerinda untuk poros presisi, <em>honing</em> untuk lubang silinder oli, dan <em>lapping</em> untuk blok ukur/seal mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti spesifikasi dari $R_a=0{,}8$ ke $R_a=0{,}2\,\mu\text{m}$ memaksa penambahan operasi gerinda/polishing mahal. Latihan: urutkan ketiga proses berdasarkan biaya dan kehalusan.</p>
  <h4>Batas Cakupan</h4><p>Rincian mesin gerinda berada di rumpun Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain dengan biaya produksi Bab 17. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menuntut hasil <em>lapping</em> pada komponen mesin yang hanya butuh pembubutan biasa.</p>
  </details>
  <details>
  <summary><h3>D. Proses Non-Konvensional dan Additive Manufacturing (3D Print)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali karakteristik khas permukaan EDM dan logam cetak 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa permukaan <em>sand-cast</em> dan <em>powder bed</em> 3D print bersifat isotropik kasar.</p>
  <h4>Poin bahasan</h4><p>EDM (pola kawah acak, $R_a \approx 0{,}8$–$6{,}3\,\mu\text{m}$); 3D print logam DMLS/SLM (partikel serbuk menempel, $6$–$15\,\mu\text{m}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tekstur isotropik acak</em>: permukaan tanpa arah <em>lay</em> tunggal sehingga perlu diukur dari beberapa arah sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagian permukaan fungsional komponen cetak 3D hampir selalu memerlukan proses pasca (<em>post-machining</em> atau <em>electropolishing</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang oli internal hasil DMLS tetap kasar dan memicu kehilangan tekanan jika tidak dibersihkan. Latihan: sebutkan perbedaan tekstur EDM vs bubut pada nilai $R_a$ sama.</p>
  <h4>Batas Cakupan</h4><p>Proses AM rinci berada di Buku 14/Additive Manufacturing.</p>
  <h4>Keterkaitan</h4><p>Menjaga buku tetap relevan dengan manufaktur modern. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan permukaan hasil 3D print langsung siap dipakai sebagai dudukan bearing.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemilihan Proses Berdasarkan Target Ra</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kelas proses dalam satu tabel cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek kelayakan manufaktur suatu gambar teknik dalam 15 detik.</p>
  <h4>Poin bahasan</h4><p>Rentang praktis: cor → frais/bubut → gerinda → honing → lapping.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uji manufakturabilitas tekstur</em>: pemeriksaan cepat apakah gambar dapat dibuat oleh mesin yang dimiliki pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konfirmasikan target $R_a$ dan $R_z$ terhadap kemampuan proses aktual sebelum menyetujui penawaran proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim produksi menolak target $R_a=0{,}1\,\mu\text{m}$ pada mesin bubut konvensional dan menyarankan penambahan proses gerinda. Latihan: cek tiga target gambar terhadap fasilitas pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan simulasi pemotongan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju interpretasi praktis &amp; studi kasus. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menerima target kekasaran ekstrem tanpa memverifikasi ketersediaan mesin <em>finishing</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Interpretasi Grafik Profil dan Diagnosis Cacat Pemesinan</h2></summary>
<p><strong>Catatan:</strong> Mengajarkan cara membaca bentuk grafik R-profile seperti dokter membaca EKG untuk menemukan masalah mesin.</p>
  <details>
  <summary><h3>A. Mengenali Tanda Pahat Tumpul atau Retak pada Profil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan puncak seragam tajam dari profil berbulu robek (<em>tearing</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melihat gejala keausan pahat dari bentuk grafik sebelum barang keluar batas.</p>
  <h4>Poin bahasan</h4><p>Profil simetris teratur (pahat sehat) vs puncak tak beraturan tajam (<em>built-up edge</em> / tearing).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sidik jari profil</em>: ciri visual grafik kekasaran yang mengidentifikasi kesehatan proses pemotongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek secara berkala: bila $R_z$ naik cepat sementara $R_a$ naik lambat, curigai tepi pahat mulai gompal mikro.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik poros bubut menunjukkan gerigi runcing di satu sisi alur — indikasi pahat sudah saatnya diganti insert. Latihan: gambarkan bentuk profil ideal vs profil <em>tearing</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sensor getaran mesin.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemakaian profilometer Bab 6. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mencetak angka $R_a$ lalu membuang grafik profilnya.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi Chatter dan Getaran dari Profil W</h3></summary>
  <p><strong>Catatan:</strong> Menangkap gelombang periodik panjang yang merusak kualitas akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan panjang gelombang <em>chatter</em> dari jarak <em>feed</em> pahat.</p>
  <h4>Poin bahasan</h4><p>Jarak puncak gelombang mm vs feed sub-mm; tanda <em>rigidity</em> pencekaman lemah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pola chatter</em>: osilasi periodik pada grafik $W$ akibat getaran antara pahat dan benda kerja selama pemesinan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur panjang gelombang di grafik $W$ untuk mencocokkannya dengan frekuensi putaran spindle atau baut pencekam longgar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: munculnya gelombang setiap $1{,}8\,\text{mm}$ menunjukkan resonansi dudukan pahat yang terlalu panjang (<em>overhang</em>). Latihan: sebutkan 2 tindakan mekanis untuk menghilangkan <em>chatter</em>.</p>
  <h4>Batas Cakupan</h4><p>Analisis modal getaran lanjut di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 2E. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Memperhalus <em>feed</em> saat masalah sebenarnya adalah getaran pencekaman.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Goresan Acak (Scratch) vs Porositas Material</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan cacat penanganan (benturan) dari cacat metalurgi (pori coran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca lembah dalam terisolasi pada profil.</p>
  <h4>Poin bahasan</h4><p>Goresan (satu lembah bertepi terangkat naik akibat dorongan material) vs porositas (lubang turun tajam tanpa tepi naik).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ciri tepi lembah</em>: puncak di kedua sisi lembah (<em>pile-up</em>) menandakan goresan mekanis saat proses atau transportasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kaca pembesar 10× bersama grafik profil untuk memastikan penyebab fisik cacat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen yang sudah bagus saat keluar CNC berubah ditolak akibat goresan saat ditumpuk tanpa penyekat di keranjang. Latihan: bedakan cara memperbaiki goresan vs porositas.</p>
  <h4>Batas Cakupan</h4><p>Analisis metalografi porositas berada di Bidang Material.</p>
  <h4>Keterkaitan</h4><p>Membantu menemukan akar masalah scrap. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan operator CNC atas goresan yang terjadi di bagian pengemasan.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Visual Cepat di Bengkel dengan Roughness Comparator</h3></summary>
  <p><strong>Catatan:</strong> Memakai pelat pembanding raba (<em>tactile comparator</em>) sebagai saringan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai komparator visual-raba untuk inspeksi kasar non-kritis tanpa menggantikan alat.</p>
  <h4>Poin bahasan</h4><p>Set pelat contoh bubut, frais, gerinda ($0{,}4$–$12{,}5\,\mu\text{m}$); uji gosok kuku ringan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tactile comparator</em>: pelat acuan fisik berbagai proses manufaktur untuk taksiran cepat operator di samping mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bandingkan proses yang sama (bubut vs bubut, bukan bubut vs gerinda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator mengecek cepat hasil awal bubut kasar dengan kuku pada pelat pembanding sebelum memanggil tim QC dengan profilometer. Latihan: sebutkan batas kapan komparator raba tidak boleh dipakai.</p>
  <h4>Batas Cakupan</h4><p>Dilarang dipakai untuk putusan lulus-tolak resmi fitur kritis.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kecepatan umpan balik di lantai pabrik. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menjadikan gesekan kuku operator sebagai bukti inspeksi akhir pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kartu Diagnosis Profil untuk Operator</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan 4 pola grafik utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan grafik anomali ke 1 tindakan korektif cepat.</p>
  <h4>Poin bahasan</h4><p>4 pola: teratur (OK), gerigi tajam (ganti pahat), gelombang lebar (cek getaran), lembah dalam tunggal (cek goresan/pori).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Panduan visual saku</em>: alat bantu komunikasi langsung antara ruang QC dan operator mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan satu kartu cetak berwarna di papan informasi tiap sel CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator segera tahu bahwa naiknya $W$ menuntut pemeriksaan kekencangan <em>chuck</em>, bukan penggantian insert baru. Latihan: buat 1 baris tambahan untuk pola khas proses di pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah rumus baru.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum studi kasus terpadu. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim laporan angka mentah ke operator tanpa konteks grafik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Inspeksi Permukaan Berlubang, Beralur, dan Melengkung</h2></summary>
<p><strong>Catatan:</strong> Mengatasi tantangan geometri nyata yang membuat stylus standar sulit bekerja.</p>
  <details>
  <summary><h3>A. Mengukur Kekasaran di Dalam Lubang Dalam (Bore)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ekstensi probe dan memastikan kelurusan sumbu gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih stylus pemanjang (<em>deep-bore probe</em>) dan mencegah gesekan dinding.</p>
  <h4>Poin bahasan</h4><p>Diameter lubang minimum; panjang jangkauan; kelurusan terhadap sumbu silinder.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Deep-bore stylus</em>: jarum berbatang panjang ramping untuk masuk ke silinder hidrolik atau lubang bantalan dalam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur penyangga agar badan probe tidak menyentuh mulut lubang saat bergerak maju–mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur dinding dalam pipa hidrolik $\varnothing 30\,\text{mm}$ sedalam $150\,\text{mm}$ membutuhkan lengan ekstensi kaku dengan dukungan V-block. Latihan: sebutkan dua risiko bila probe sedikit miring di dalam lubang.</p>
  <h4>Batas Cakupan</h4><p>Lubang terlalu sempit ($<3\,\text{mm}$) memerlukan replika silikon atau optik.</p>
  <h4>Keterkaitan</h4><p>Memperluas penerapan Bab 6. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksa memasukkan probe standar tebal ke lubang sempit hingga jarum patah.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Replika Silikon untuk Area Tak Terjangkau</h3></summary>
  <p><strong>Catatan:</strong> Mencetak negatif tekstur permukaan dengan resin elastomer presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alur cetak replika dan kapan wajib mengukur langsung.</p>
  <h4>Poin bahasan</h4><p>Senyawa replika resolusi sub-mikrometer; orientasi cermin (<em>inversi</em> puncak menjadi lembah).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Replica compound</em>: bahan cetak dua komponen yang menyalin tekstur mikro area dalam gigi, turbin, atau lubang sempit untuk diukur di luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat: pada replika, nilai $R_a$ tetap hampir sama tetapi nilai $R_p$ dan $R_v$ (serta tanda $R_{{sk}}$) tertukar terbalik!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengukur akar gigi roda gigi besar yang tidak muat di meja profilometer menggunakan replika silikon presisi. Latihan: jelaskan efek inversi replika terhadap nilai $R_{{sk}}$.</p>
  <h4>Batas Cakupan</h4><p>Validasi akurasi terhadap permukaan datar sejenis sebelum diandalkan penuh.</p>
  <h4>Keterkaitan</h4><p>Solusi kreatif untuk komponen raksasa. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda $R_{{sk}}$ saat menganalisis hasil ukur replika.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Poros Kecil dan Permukaan Cembung (Form Removal)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan pengaruh kelengkungan silinder saat mengukur arah melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pengukuran aksial (lurus, bebas lengkung) dari melingkar (perlu filter bentuk).</p>
  <h4>Poin bahasan</h4><p>Ukur aksial di sepanjang puncak poros (paling mudah &amp; stabil); gunakan <em>skidless</em> + F-operation untuk melingkar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pengukuran melingkar</em>: lintasan mengikuti busur silinder yang hanya akurat bila profil kelengkungan dihilangkan software.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila <em>lay</em> melingkar akibat bubut, pengukuran aksial (tegak lurus <em>lay</em>) sekaligus bebas dari kelengkungan silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada poros $\varnothing 8\,\text{mm}$, pengukuran aksial memberi hasil stabil tanpa perlu <em>skidless</em> khusus. Latihan: tentukan posisi V-block dan arah geser untuk poros $\varnothing 12\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebulatan (<em>roundness tester</em>) khusus.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali Bab 1C dan Bab 2A. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Menarik stylus melintasi diameter poros kecil tanpa kompensasi bentuk.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur Gigi Roda Gigi dan Permukaan Miring</h3></summary>
  <p><strong>Catatan:</strong> Menjaga sudut kontak jarum tetap tegak lurus terhadap bidang miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan meja miring (<em>tilting stage</em>) agar lintasan stylus lurus.</p>
  <h4>Poin bahasan</h4><p>Penyetelan kemiringan meja; batas sudut maksimum probe standar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Penyejajaran bidang miring</em>: menyamakan sudut permukaan benda kerja terhadap arah gerak motor <em>drive unit</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan memiringkan benda terlalu ekstrem karena ujung jarum bisa menabrak bahu samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan <em>chamfer</em> $45^{\circ}$ wajib ditopang blok sudut $45^{\circ}$ sebelum diukur profilometernya. Latihan: gambarkan posisi blok penyangga untuk sudut $30^{\circ}$.</p>
  <h4>Batas Cakupan</h4><p>Geometri involut gigi penuh berada di Metrologi Roda Gigi.</p>
  <h4>Keterkaitan</h4><p>Menjamin pembacaan akurat di permukaan non-horizontal. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jarum menggesek bidang miring curam hingga melewati batas gerak vertikal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sebelum Mengukur Benda Berbentuk Rumit</h3></summary>
  <p><strong>Catatan:</strong> Mencegah patahnya ujung intan mahal akibat tabrakan bahu benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan uji gerak kering (<em>dry run</em>) sebelum menurunkan jarum.</p>
  <h4>Poin bahasan</h4><p>Cek ruang bebas depan–belakang, tinggi bahu, panjang <em>traverse</em>, dan sudut kemiringan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dry run clearance</em>: memeriksa jalur gerak penuh probe secara visual agar tidak menabrak dinding di ujung lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi panjang <em>traverse</em> atau pakai stylus tipe <em>recess</em> jika ada dinding pembatas di ujung area ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabrakan stylus terhadap bahu poros setinggi $5\,\text{mm}$ langsung mematahkan jarum senilai jutaan rupiah. Latihan: susun 4 poin cek sebelum menekan Start.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup servis drive unit.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselamatan instrumen di Bab 12. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol Start sambil melihat ponsel tanpa mengecek ruang bebas ujung lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Menghindari Kesalahan Umum Pengukuran Kekasaran</h2></summary>
<p><strong>Catatan:</strong> Merangkum 5 jebakan terbesar yang paling sering menyebabkan angka $R_a/R_z$ meleset di pabrik.</p>
  <details>
  <summary><h3>A. Jebakan 1: Mengukur Tanpa Membersihkan Minyak dan Debu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak partikel $5\,\mu\text{m}$ pada target $R_a=0{,}4\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan pelarut pembersih aman dan kain bebas serat.</p>
  <h4>Poin bahasan</h4><p>Efek lonjakan palsu $R_z$ dan $R_t$ akibat debu bengkel; sisa coolant.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kontaminasi mikro</em>: kotoran asing di permukaan yang terbaca sebagai puncak raksasa oleh ujung intan maupun cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semprot/usap lembut dengan isopropil alkohol dan keringkan udara bersih sebelum pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu butir pasir halus menggeser $R_z$ dari $2{,}8\,\mu\text{m}$ menjadi $11{,}4\,\mu\text{m}$. Latihan: sebutkan dua kesalahan pembersihan yang justru menggores permukaan.</p>
  <h4>Batas Cakupan</h4><p>Jangan pakai sikat kawat atau ampelas.</p>
  <h4>Keterkaitan</h4><p>Dasar higienitas pengukuran. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengukur sampel yang baru dicabut dari mesin CNC penuh serpihan.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan 2: Salah Memilih Cutoff ($\lambda_c$) dan Filter</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kembali efek drastis pemotongan sinyal yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara kualitatif mengapa cutoff terlalu kecil menurunkan $R_a$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\lambda_c=0{,}25$ vs $0{,}8$ vs $2{,}5\,\text{mm}$ pada benda sama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Over-filtering</em>: penggunaan cutoff terlalu pendek yang membuang alur kekasaran asli menjadi waviness.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek kecocokan hasil ukur terhadap tabel ISO 4288/21920-3 setelah bacaan pertama muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: benda kasar ber-$R_a$ asli $3{,}0\,\mu\text{m}$ bisa terbaca $1{,}8\,\mu\text{m}$ jika diukur memakai $\lambda_c=0{,}25\,\text{mm}$. Latihan: jelaskan kapan Anda wajib mengulang ukur dengan cutoff lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Rujuk penuh Bab 5.</p>
  <h4>Keterkaitan</h4><p>Mencegah sengketa paling umum antar-pabrik. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai tombol preset sama untuk seluruh proyek sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>C. Jebakan 3: Arah Ukur Sejajar Lay</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kembali aturan emas pengukuran melintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan seberapa jauh perbedaan hasil sejajar vs tegak lurus <em>lay</em>.</p>
  <h4>Poin bahasan</h4><p>Bisa berbeda faktor 2–5× pada permukaan <em>brushed</em> atau bubut.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kesalahan orientasi lintasan</em>: kekeliruan yang hampir selalu menghasilkan angka tampak terlalu halus secara semu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan arah <em>lay</em> secara visual dengan cahaya miring sebelum menempatkan <em>drive unit</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat <em>stainless brushed</em> terbaca $R_a=0{,}3\,\mu\text{m}$ sejajar serat dan $1{,}2\,\mu\text{m}$ melintang serat! Latihan: identifikasi arah ukur benar pada permukaan frais.</p>
  <h4>Batas Cakupan</h4><p>Untuk isotropik, ukur di minimal 2 arah silang ($90^{\circ}$).</p>
  <h4>Keterkaitan</h4><p>Pengulangan praktis Bab 1C. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan probe memanjang mengikuti garis paling mudah tanpa melihat arah serat.</p>
  </details>
  <details>
  <summary><h3>D. Jebakan 4: Mengandalkan Rasio Konversi Ra–Rz</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ulang bahaya menyimpulkan $R_z$ dari angka $R_a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak keputusan lulus-tolak berbasis konversi kasar.</p>
  <h4>Poin bahasan</h4><p>Variasi rasio $R_z/R_a$ dari 3 hingga 10+ sesuai bentuk profil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ilusi konversi tunggal</em>: kesalahpahaman bahwa rasio $R_z/R_a=4$ bersifat universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur langsung parameter yang tertulis pada gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit pelanggan langsung menolak laporan yang menulis kolom '$R_z$ (estimasi $5\times R_a$)'. Latihan: tulis satu kalimat koreksi profesional saat diminta menaksir $R_z$ tanpa alat.</p>
  <h4>Batas Cakupan</h4><p>Rujuk penuh Bab 3E.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas laporan mutu. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai tabel konversi internet untuk meloloskan dudukan seal.</p>
  </details>
  <details>
  <summary><h3>E. Jebakan 5: Mengabaikan Kalibrasi dan Kondisi Ujung Intan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembacaan bias halus akibat jarum tumpul/aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala stylus aus dari penurunan tren bacaan pada spesimen acuan.</p>
  <h4>Poin bahasan</h4><p>Uji spesimen harian; inspeksi visual mikroskop; penggantian probe berkala.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Degradasi ujung stylus</em>: pembulatan radius intan dari $2\,\mu\text{m}$ menjadi $10\,\mu\text{m}$ yang menghaluskan lembah sempit secara semu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika nilai cek spesimen acuan turun konsisten melewati $-5\%$, periksa ujung intan di bawah mikroskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alat yang lama tidak dicek meloloskan puluhan komponen kasar akibat ujung jarumnya sudah datar. Latihan: sebutkan interval cek spesimen yang realistis di lini 2 shift.</p>
  <h4>Batas Cakupan</h4><p>Rujuk Bab 6C.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan disiplin pemeliharaan alat. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap alat digital selalu akurat selama masih menyala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Penyusunan Laporan Kekasaran dan Dokumentasi Audit</h2></summary>
<p><strong>Catatan:</strong> Menyeragamkan isi laporan uji kekasaran agar dapat diaudit pelanggan internasional.</p>
  <details>
  <summary><h3>A. Elemen Wajib Laporan Pengukuran Roughness</h3></summary>
  <p><strong>Catatan:</strong> Mendaftar seluruh metadata penting selain angka $R_a$ dan $R_z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelengkapan 8 informasi wajib pada satu lembar laporan.</p>
  <h4>Poin bahasan</h4><p>ID alat &amp; stylus, standar (ISO 4287/21920), filter (Gauss/2RC), $\lambda_c/\lambda_s$, $l_n$, arah ukur, lokasi titik, dan grafik profil.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Laporan lengkap tertelusur</em>: dokumen hasil ukur yang dapat direplikasi oleh pihak ketiga dengan hasil sepadan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan selalu foto posisi pengukuran pada benda kerja bila geometrinya rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan mencantumkan <code>ISO 21920-2 | Gauss | λc=0,8 mm | ln=4,0 mm | Stylus 2 µm</code>. Latihan: audit laporan lama pabrik Anda terhadap 8 elemen tersebut.</p>
  <h4>Batas Cakupan</h4><p>Format kop dokumen mengikuti SOP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Mendukung audit ISO 9001/IATF 16949. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'Ra = 0,8 OK' di buku catatan tanpa metadata filter.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Grafik R-Profile dan Kurva Rmr secara Bersih</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memahami kualitas permukaan dalam sekejap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih skala vertikal/horizontal yang proporsional tanpa mendistorsi tampilan.</p>
  <h4>Poin bahasan</h4><p>Skala sumbu $Z$ ($\mu$m) vs $X$ (mm); hindari <em>auto-scale</em> menipu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Konsistensi skala grafik</em>: menampilkan dua perbandingan grafik dengan skala sumbu yang sama agar perbedaan visual jujur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan garis batas toleransi bila menampilkan tren beberapa sampel produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua grafik yang tampak sama ternyata yang satu berskala $\pm 2\,\mu\text{m}$ dan satunya $\pm 10\,\mu\text{m}$. Latihan: sebutkan dampak membandingkan dua grafik berskala berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain UI perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Memperkuat komunikasi teknis Bab 11. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan grafik <em>zoom-in</em> tanpa menuliskan skala sumbu vertikal.</p>
  </details>
  <details>
  <summary><h3>C. Mengarsipkan Data Mentah untuk Analisis Tren Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan file digital mentah (<code>.sdf</code>, <code>.sur</code>, <code>.csv</code>) selain cetakan PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat arsip mentah saat standar berganti (misal ISO 4287 → 21920).</p>
  <h4>Poin bahasan</h4><p>Format file terbuka/baku; penamaan file konsisten (<code>Lot_Part_Titik_Tgl</code>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Arsip profil mentah</em>: memungkinkan perhitungan ulang parameter baru (seperti $R_{{sk}}$ atau aturan ISO 21920) tanpa mengukur ulang barang lama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cadangkan data mentah setiap minggu ke server mutu perusahaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat pelanggan menanyakan nilai $R_z$ padahal tahun lalu hanya $R_a$ yang dicetak, file mentah memungkinkan ekstraksi seketika. Latihan: rancang pola penamaan file standar 4 bagian.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan retensi arsip mengikuti kontrak pelanggan.</p>
  <h4>Keterkaitan</h4><p>Melindungi perusahaan dari permintaan data retrospektif. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Hanya menyimpan foto layar ponsel dari alat portabel.</p>
  </details>
  <details>
  <summary><h3>D. Menulis Pernyataan Ketidaksesuaian yang Objektif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan NCR (<em>Non-Conformance Report</em>) berbasis bukti profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis temuan cacat kekasaran secara jelas, ringkas, dan dapat ditindaklanjuti.</p>
  <h4>Poin bahasan</h4><p>Cantumkan lokasi titik, nilai terukur vs batas, aturan (16% vs max), serta dugaan visual (misal <em>tearing</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>NCR berbasis profil</em>: laporan masalah yang langsung membantu tim produksi menemukan akar gangguan mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan grafik profil bersama foto makro permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Sisi dudukan seal B melampaui max rule ISO 21920 ($R_z=7{,}8 > 6{,}3\,\mu\text{m}$); grafik menunjukkan pola <em>tearing</em> konsisten dengan pahat tumpul.' Latihan: perbaiki kalimat kabur 'Permukaan jelek/kasar'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup disposisi komersial/scrap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan QC dengan perbaikan cepat di produksi. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis laporan penolakan tanpa menyertakan angka dan lokasi pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Tinjauan Akhir Sebelum Rilis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi kualitas setiap laporan yang keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau 5 titik akhir sebelum menandatangani laporan.</p>
  <h4>Poin bahasan</h4><p>Cek satuan ($\mu$m), pembulatan konsisten, kelengkapan metadata filter, status kalibrasi alat, dan kesimpulan aturan keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gerbang rilis laporan</em>: pemeriksaan 30 detik yang mencegah kesalahan tulis merusak reputasi laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda tangan digital atau cap verifikasi penanggung jawab.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan salah ketik '0,8 mm' yang seharusnya '0,8 µm' sebelum laporan dikirim ke pelanggan. Latihan: periksa satu draf laporan yang memiliki dua kesalahan satuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi manajer mutu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum studi kasus terpadu. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim file ekspor mentah tanpa memeriksa apakah satuan berubah ke <em>microinch</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terpadu: Evaluasi Tiga Permukaan Kritis</h2></summary>
<p><strong>Catatan:</strong> Menjalankan analisis lengkap mulai dari gambar teknik hingga keputusan produksi pada tiga aplikasi industri.</p>
  <details>
  <summary><h3>A. Kasus 1: Poros Dudukan Oil Seal (Fokus Kebocoran)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa poros memenuhi $R_a \le 0{,}4\,\mu\text{m}$ tetap mengalami kebocoran oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis peran goresan melintang dan perlunya tambahan kontrol $R_z$ dan arah <em>lay</em>.</p>
  <h4>Poin bahasan</h4><p>Data: $R_a=0{,}35\,\mu\text{m}$, $R_z=4{,}2\,\mu\text{m}$ (melebihi target), alur spiral mikro (<em>lead</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kebocoran spiral seal</em>: alur pahat berbentuk ulir halus yang memompa oli keluar saat poros berputar meski $R_a$ terlihat halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi: beralih ke <em>plunge grinding</em> (tanpa alur spiral) dan tambahkan kontrol $R_z \le 2{,}0\,\mu\text{m}$ serta arah <em>lay</em> melingkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: sebutkan mengapa $R_a$ gagal menangkap alur spiral dalam kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Detail desain bibir seal berada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 1B, 3C, dan 8C. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Terus menghaluskan $R_a$ tanpa memeriksa adanya alur spiral atau $R_z$.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Dinding Silinder Mesin (Honing Plateau)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kombinasi $R_a$, $R_{{sk}}$, dan kurva Rmr untuk retensi pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan <em>honing</em> sehat ($R_{{sk}} < 0$) dari yang terlalu runcing.</p>
  <h4>Poin bahasan</h4><p>Data: $R_a=0{,}45\,\mu\text{m}$, $R_{{sk}}=-0{,}9$, pola <em>cross-hatch</em> $45^{\circ}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Plateau honing</em>: proses dua tahap yang memotong puncak tajam tetapi mempertahankan lembah penahan oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil ukur wajib mencantumkan kurva Rmr agar keausan awal (<em>break-in</em>) terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua lot sama-sama ber-$R_a=0{,}45\,\mu\text{m}$, lot ber-$R_{{sk}}=-0{,}9$ lulus uji ketahanan sedangkan lot ber-$R_{{sk}}=+0{,}3$ aus cepat. Latihan: sebutkan dua parameter pendamping $R_a$ untuk silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sudut <em>cross-hatch</em> optik penuh.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4A–C. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau $R_a$ tunggal pada operasi <em>honing</em> kritis.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Sengketa Hasil Ukur Pemasok–Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan selisih bacaan $R_a=1{,}2$ (pemasok) vs $R_a=1{,}9\,\mu\text{m}$ (pelanggan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit perbedaan filter, arah ukur, dan aturan standar kedua pihak.</p>
  <h4>Poin bahasan</h4><p>Pemasok: $\lambda_c=0{,}25\,\text{mm}$ (2RC); Pelanggan: $\lambda_c=0{,}8\,\text{mm}$ (Gauss, ISO 21920).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Investigasi beda setelan</em>: menyamakan 4 setelan utama Bab 5E sebelum mengulang pengujian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah disamakan ke Gauss $\lambda_c=0{,}8\,\text{mm}$, kedua alat sama-sama membaca $1{,}8$–$1{,}9\,\mu\text{m}$ — sengketa selesai dalam 15 menit!</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: sebutkan mengapa setelan $\lambda_c=0{,}25\,\text{mm}$ memberi angka lebih rendah pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klaim denda komersial.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5E dan Bab 9. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti vendor tanpa pernah mengecek perbedaan setelan filter.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Komponen Medis Plastik Lunak (Pilihan Non-Kontak)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kegagalan uji profilometer kontak yang menggores permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan metode ukur ke optik WLI dan menetapkan validasi ulang.</p>
  <h4>Poin bahasan</h4><p>Risiko gores stylus intan; kebutuhan inspeksi bebas kontaminasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Peralihan ke non-kontak</em>: langkah aman ketika metode kontak merusak fungsi optik atau higienitas produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan perbedaan prinsip ukur dan sepakati batas terima baru bersama pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa implan plastik diuji dengan WLI 3D sehingga permukaan tetap mulus tanpa goresan. Latihan: sebutkan satu hal penting sebelum membandingkan data WLI ke stylus lama.</p>
  <h4>Batas Cakupan</h4><p>Persyaratan regulasi medis berada di standar ISO 13485.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 6D dan Bab 7. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji stylus pada komponen optik akhir sebelum dikirim.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran Strategis dari Keempat Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menarik kesimpulan operasional bagi tim QC dan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut 3 kebiasaan terbaik dari seluruh studi kasus.</p>
  <h4>Poin bahasan</h4><p>Selaraskan parameter dengan fungsi; samakan setelan filter; simpan grafik profil dan data mentah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tiga kebiasaan unggulan</em>: pegangan ringkas yang mencegah sebagian besar masalah tekstur di pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan saat meninjau desain produk baru maupun saat menangani keluhan pelanggan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaluasi dini spesifikasi gambar mencegah pemborosan biaya puluhan juta akibat alur spiral atau salah filter. Latihan: pilih satu kebiasaan yang paling perlu diperbaiki di lini Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Menjembatani ke manajemen biaya Bab 16. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Melihat angka $R_a$ terpisah dari fungsi nyata komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Mengelola Biaya Manufaktur vs Tuntutan Kekasaran</h2></summary>
<p><strong>Catatan:</strong> Membantu desainer dan manajer menghindari biaya membengkak akibat spesifikasi terlalu halus (<em>over-specifying</em>).</p>
  <details>
  <summary><h3>A. Kurva Biaya Relatif Terhadap Kelas Kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa biaya melonjak tajam di bawah $R_a=0{,}8\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan trade-off antara biaya <em>machining</em> dan kebutuhan fungsi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan waktu siklus, kebutuhan mesin gerinda/lapping, dan kenaikan <em>scrap rate</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Over-specifying roughness</em>: menetapkan nilai $R_a$ jauh lebih halus daripada yang dibutuhkan fungsi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap simbol ketat pada gambar: tanyakan 'Apa akibatnya bila ini dilonggarkan satu tingkat (misal $0{,}4 \to 0{,}8\,\mu\text{m}$)?'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melonggarkan sisi non-kritis penutup aluminium dari $R_a=0{,}8$ ke $3{,}2\,\mu\text{m}$ memangkas waktu frais hampir separuh! Latihan: identifikasi 2 permukaan di produk Anda yang mungkin terlalu ketat.</p>
  <h4>Batas Cakupan</h4><p>Estimasi biaya eksak bergantung tarif mesin setempat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 dengan keputusan bisnis. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menyalin simbol halus dari gambar lama ke seluruh fitur produk baru.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Spesifikasi Realistis pada Tahap DFM</h3></summary>
  <p><strong>Catatan:</strong> Melibatkan tim QC dan produksi sejak tinjauan desain (<em>Design for Manufacturability</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelayakan pencapaian proses dan alat ukur saat gambar masih draf.</p>
  <h4>Poin bahasan</h4><p>Cek: kemampuan mesin, metode ukur yang tersedia, dan biaya inspeksi per pcs.</p>
  <h4>Definisi &amp; notasi</h4><p><em>DFM tekstur permukaan</em>: tinjauan silang desainer–produksi–QC sebelum gambar dirilis ke lantai pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah merilis simbol $R_a$ baru tanpa memastikan alat ukur pabrik mampu mengukurnya di lokasi fitur tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti simbol di dalam alur sempit $1\,\text{mm}$ yang tak terjangkau stylus menjadi catatan proses terkendali. Latihan: buat 3 pertanyaan checklist DFM tekstur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas DFM perakitan mekanis.</p>
  <h4>Keterkaitan</h4><p>Mencegah masalah produksi sejak hulu. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Merilis gambar ke produksi tanpa pernah dicek tim QC.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Anggaran Pengadaan Profilometer</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara unit portabel bengkel, benchtop lab, dan sistem optik 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadankan kebutuhan produksi dengan kelas investasi alat.</p>
  <h4>Poin bahasan</h4><p>Portabel (~Rp puluhan juta); <em>skidless benchtop</em> (~ratusan juta); optik WLI 3D (~miliaran).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tingkat kematangan alat permukaan</em>: membeli kapasitas ukur sesuai kompleksitas aktual, bukan fitur tertinggi yang tidak dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari satu unit portabel handal beserta spesimen acuan; tambah unit <em>skidless</em> hanya bila produk memerlukan analisis $W$ atau <em>plateau</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik fabrikasi umum cukup memakai portabel ber-filter Gauss; pemasok otomotif presisi butuh unit <em>skidless</em> untuk analisis kurva Rmr. Latihan: pilih jenis alat ideal untuk skala perusahaan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyebut merek atau harga vendor spesifik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7D. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Membeli alat 3D canggih yang operatornya belum siap mengoperasikan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Penghematan dari Pengurangan Waktu Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan menempatkan unit portabel langsung di samping sel mesin CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai manfaat <em>in-line inspection</em> dibanding menunggu antrean di ruang QC.</p>
  <h4>Poin bahasan</h4><p>Penurunan waktu tunggu mesin (<em>downtime</em> tunggu persetujuan <em>first-piece</em>); deteksi dini pahat aus.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Inspeksi dekat sumber</em>: memindahkan cek cepat $R_a$ ke operator mesin dengan kontrol spesimen berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Latih operator 15 menit mengenai kebersihan, arah ukur, dan batas peringatan sebelum unit diserahkan ke sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu tunggu persetujuan sampel pertama turun dari 45 menit menjadi 3 menit! Latihan: hitung jam mesin yang dihemat per bulan di satu lini.</p>
  <h4>Batas Cakupan</h4><p>Keputusan penolakan akhir tetap terintegrasi sistem mutu.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan efisiensi operasi pabrik. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk semua sampel dari 20 mesin CNC ke satu profilometer di ruang QC jauh.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Efisiensi Spesifikasi Gambar</h3></summary>
  <p><strong>Catatan:</strong> Meninjau satu produk jadi untuk peluang penghematan tanpa menurunkan mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 3 jenis permukaan: fungsional kritis, antarmuka sedang, dan kosmetik/bebas.</p>
  <h4>Poin bahasan</h4><p>Stratifikasi: kritis (ketat + parameter ganda), sedang (default), bebas (cor/kasar ekonomis).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stratifikasi tekstur</em>: memastikan biaya hanya dibelanjakan pada permukaan yang benar-benar memberi nilai kepada pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan tahunan pada produk volume tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengelompokkan ulang simbol gambar satu rumah pompa menghemat 12% waktu pemesinan per unit. Latihan: klasifikasikan 4 sisi satu benda kerja ke dalam tiga kategori.</p>
  <h4>Batas Cakupan</h4><p>Setiap perubahan spesifikasi tetap wajib melalui persetujuan ECN pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek ekonomi Bab 16. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan sisi luar estetika sama ketatnya dengan dudukan <em>oil seal</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kalibrasi, Verifikasi Antara, dan Ketertelusuran Profilometer</h2></summary>
<p><strong>Catatan:</strong> Menjaga keakuratan jangka panjang profilometer kontak dan optik agar tetap sah dalam audit mutu.</p>
  <details>
  <summary><h3>A. Penggunaan Spesimen Acuan ISO 5436-1 (Tipe A, C, D)</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi masing-masing tipe artefak kalibrasi kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan spesimen langkah tinggi (<em>step height</em>, Tipe A) dari sinusoidal (Tipe C) dan acak (Tipe D).</p>
  <h4>Poin bahasan</h4><p>Tipe A (kalibrasi pembesaran vertikal); Tipe C (uji filter &amp; $R_a/R_z$ periodik); Tipe D (uji <em>stylus</em> &amp; profil acak).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Artefak ISO 5436-1</em>: standar fisik bertanda tersertifikasi untuk menguji aspek berbeda dari kinerja profilometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk cek harian bengkel umumnya cukup satu spesimen Tipe C (contoh $R_a\approx 3\,\mu\text{m}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hasil pada Tipe A meleset $8\%$, berarti faktor skala vertikal (amplifikasi sensor) perlu dikalibrasi ulang. Latihan: cocokkan ketiga tipe artefak dengan fungsinya.</p>
  <h4>Batas Cakupan</h4><p>Rincian sertifikasi laboratorium berada di ISO 5436.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6C. Sumber: [S1] Digital Surf (2023).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu pelat acuan goresan parah bertahun-tahun tanpa pernah dikalibrasi ulang.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Log Kendali Harian Spesimen Acuan</h3></summary>
  <p><strong>Catatan:</strong> Melacak <em>drift</em> dan keausan ujung stylus dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat batas kendali sederhana ($\pm 5\%$ hingga $\pm 10\%$) di spreadsheet.</p>
  <h4>Poin bahasan</h4><p>Rekam tanggal, operator, nilai $R_a/R_z$, dan status hijau/merah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Tren kondisi jarum</em>: grafik sederhana yang menangkap penurunan bertahap pembacaan sebelum stylus benar-benar gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila nilai keluar batas kendali, bersihkan spesimen dan ulangi 3×; jika tetap meleset, karantina probe dan periksa di bawah mikroskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tren turun dari $2{,}97 \to 2{,}92 \to 2{,}84 \to 2{,}71\,\mu\text{m}$ dalam 3 bulan memberi peringatan jelas sebelum audit pelanggan. Latihan: buat format 5 kolom log kendali harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi eksternal tahunan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keandalan jangka panjang alat. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka spesimen sama persis tanpa benar-benar mengukur.</p>
  </details>
  <details>
  <summary><h3>C. Inspeksi Mikroskopis dan Penggantian Ujung Stylus</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kerusakan fisik ujung intan radius $2$–$5\,\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah ujung intan masih tajam atau sudah datar/retak.</p>
  <h4>Poin bahasan</h4><p>Pengamatan mikroskop $200\times$–$500\times$; hindari kontak langsung dengan jari.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ujung intan aus (<em>chipped/flat</em>)</em>: cacat mekanis paling mahal yang langsung merusak akurasi seluruh data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan cadangan minimal 1 buah <em>pick-up/stylus</em> di kotak anti-getar bila profilometer kritis bagi pengiriman barang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penggantian <em>stylus</em> segera setelah terlihat gompal di mikroskop menghindari penarikan lot besar. Latihan: sebutkan 2 tanda peringatan awal ujung intan mulai rusak.</p>
  <h4>Batas Cakupan</h4><p>Pemasangan mengikuti torsi/prosedur aman OEM.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemecahan masalah Bab 13E. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Terus memakai stylus yang pernah terbentur keras tanpa mengecek di mikroskop.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Sertifikat Kalibrasi Profilometer Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan parameter wajib saat vendor mengembalikan alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek status <em>as-found/as-left</em>, nilai $U$, $k$, dan lingkup ISO/IEC 17025.</p>
  <h4>Poin bahasan</h4><p>Cek akurasi vertikal ($P_t/d$), $R_a$, $R_z$, kecepatan gerak, serta kondisi suhu lab.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Audit sertifikat profilometer</em>: memastikan layanan kalibrasi benar-benar menguji kinerja pengukuran, bukan sekadar cek fungsi tombol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan juga kondisi ujung stylus (radius terukur) pada laporan vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sertifikat yang melampirkan hasil <em>before/after</em> koreksi skala vertikal langsung siap dipakai untuk analisis OOT (Buku 23). Latihan: daftar 4 item wajib di sertifikat profilometer.</p>
  <h4>Batas Cakupan</h4><p>Aturan umum audit sertifikat dirujuk ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjamin keterlacakan SI penuh. Sumber: [S3] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menerima sertifikat bertuliskan 'Functional Check OK' tanpa angka.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Jadwal Pemeliharaan Profilometer</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rutinitas harian, bulanan, dan tahunan yang ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi tanggung jawab antara operator dan tim QC.</p>
  <h4>Poin bahasan</h4><p>Harian (bersihkan &amp; cek spesimen); Bulanan (tinjau log &amp; mikroskop stylus); Tahunan (kalibrasi eksternal).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Siklus rawat instrumen</em>: jadwal pencegahan sederhana yang menjaga masa pakai alat bertahun-tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan alat di kotak pelindung saat tidak dipakai dan jauh dari kabut oli CNC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: disiplin menutup pelindung ujung jarum setiap selesai shift memangkas insiden patah jarum hingga nol. Latihan: tempelkan jadwal 3 baris tersebut di lemari QC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemeliharaan mesin CNC (rumpun RCM).</p>
  <h4>Keterkaitan</h4><p>Menutup blok manajemen mutu alat. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menunggu alat rusak total baru menghubungi layanan servis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Implementasi dan Transisi ke Buku Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup yang merangkum langkah aksi 90 hari serta peta keterkaitan ke Buku 26 (Toleransi &amp; Fit) dan Buku 27 (GD&amp;T).</p>
  <details>
  <summary><h3>A. Bulan 1: Audit Simbol Gambar dan Setelan Alat</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan semua mesin profilometer pada satu standar filter yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginventarisasi standar gambar aktif (ISO 1302 vs 21920) dan menyetel alat ke filter Gauss.</p>
  <h4>Poin bahasan</h4><p>Audit 10 gambar produk utama; kunci pengaturan filter &amp; $\lambda_c$; siapkan spesimen acuan harian.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline tekstur pabrik</em>: kejelasan standar yang dipakai sebelum memulai pelatihan luas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa juga apakah masih ada gambar yang menggunakan simbol lama <em>RzJIS</em> tanpa catatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit Bulan 1 sering menemukan dua alat di pabrik yang memakai setelan filter berbeda (2RC vs Gauss). Latihan: audit 3 gambar produk utama minggu ini.</p>
  <h4>Batas Cakupan</h4><p>Jangan mengubah gambar pelanggan secara sepihak.</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi Bab 1D, 5, dan 8. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung mencetak SOP baru tanpa mengecek setelan alat eksisting.</p>
  </details>
  <details>
  <summary><h3>B. Bulan 2: Pelatihan Praktik dan Standarisasi Laporan</h3></summary>
  <p><strong>Catatan:</strong> Melatih operator mengukur melintang <em>lay</em>, membersihkan benda, dan membaca 4 pola grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan sesi praktik 1 jam dan merilis template laporan 8 elemen.</p>
  <h4>Poin bahasan</h4><p>Checklist kebersihan, arah ukur, dry run, dan template laporan lengkap PDF + data mentah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kompetensi lapangan</em>: memastikan setiap shift menghasilkan angka sepadan tanpa ketergantungan pada 1 orang senior.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang kartu rujukan visual 4 pola grafik (Bab 11E) di tiap stasiun ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator baru segera dapat mengenali <em>tearing</em> akibat pahat tumpul dari grafik profil. Latihan: susun agenda pelatihan 60 menit untuk tim QC.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan sertifikasi resmi metrologi.</p>
  <h4>Keterkaitan</h4><p>Operasionalisasi Bab 6, 11, dan 14. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan dokumen PDF tebal tanpa demonstrasi praktik langsung.</p>
  </details>
  <details>
  <summary><h3>C. Bulan 3: Tinjauan DFM dan Verifikasi Lintas Shift</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi peluang penghematan biaya <em>over-specifying</em> dan konsistensi hasil antar-operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan satu tinjauan silang pada 3 gambar kritis dan uji banding internal.</p>
  <h4>Poin bahasan</h4><p>Pilih 1 benda uji → ukur oleh 2 operator berbeda → bandingkan $R_a$ &amp; $R_z$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi triwulan pertama</em>: memastikan sistem pengukuran kekasaran berjalan konsisten dan bebas sengketa internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindak lanjuti perbedaan $>10\%$ dengan menyamakan titik ukur dan gaya penempatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil uji banding menunjukkan dua shift kini memperoleh selisih $<4\%$ pada benda yang sama. Latihan: rancang ringkasan capaian 90 hari untuk manajemen.</p>
  <h4>Batas Cakupan</h4><p>Studi ANOVA penuh diserahkan ke Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus implementasi praktis. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemantauan setelah bulan pertama selesai.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Saku Rumus &amp; Cutoff Cepat Buku 25</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan rumus inti ($R_a, R_q, R_z, R_t$, bubut) dan aturan 16% vs <em>max rule</em> dalam 1 lembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk tabel konversi cutoff dan definisi parameter dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Rumus $R_a, R_q, R_z$, rumus bubut $f^2/(8r_\varepsilon)$, dan cutoff $0{,}25 / 0{,}8 / 2{,}5\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kartu saku profilometri</em>: pegangan cepat harian di ruang inspeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat: tidak ada konversi eksak $R_a$ ke $R_z$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f=0{,}15\,\text{mm/rev}$, $r_\varepsilon=0{,}8\,\text{mm}$, $R_t\approx 3{,}5\,\mu\text{m}$. Latihan: cetak kartu saku satu halaman.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi batas akhir selalu kembali ke standar resmi ISO 21920.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan cutoff tanpa mengecek rentang aktual.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Resolusi Sengketa Kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Menutup risiko konflik pemasok–pelanggan dengan protokol 5 langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memandu pertemuan teknis penyelesaian beda hasil ukur $R_a/R_z$.</p>
  <h4>Poin bahasan</h4><p>Langkah: ukur benda sama → samakan standar (4287/21920) → samakan Gauss/2RC → samakan $\lambda_c/\lambda_s$ → cek arah <em>lay</em> &amp; stylus.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Protokol damai sengketa</em>: urutan objektif mencari penyebab perbedaan tanpa saling menyalahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila tetap berbeda setelah kelima langkah sama, kirimkan sampel ke laboratorium terakreditasi pihak ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: protokol 5 langkah menyelesaikan mayoritas perselisihan sebelum mencapai tahap retur lot. Latihan: simpan protokol ini pada SOP penerimaan barang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan prosedur hukum kontrak.</p>
  <h4>Keterkaitan</h4><p>Pengulangan kuat Bab 5E &amp; 15C. Sumber: [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung menolak seluruh truk kiriman karena beda angka di dua alat berbeda setelan.</p>
  </details>
  <details>
  <summary><h3>F. Transisi ke Buku 26 (Toleransi &amp; Fit) dan Buku 27 (GD&amp;T)</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke dimensi perakitan dan toleransi geometris setelah menguasai tekstur permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku lanjutan sesuai tantangan gambar teknik mereka.</p>
  <h4>Poin bahasan</h4><p>Buku 26 (toleransi ukuran &amp; suaian lubang-poros ISO 286); Buku 27 (kerataan, kebulatan, posisi GD&amp;T); Buku 28 (CMM).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Peta kompetensi lanjutan</em>: menyatukan ketiga pilar kualitas gambar — tekstur (Buku 25), ukuran (Buku 26), dan bentuk/posisi (Buku 27).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 26 untuk memahami mengapa poros $\varnothing 30\,\text{h6}$ harus dipasangkan dengan lubang $\text{H7}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur yang menguasai ketiganya dapat membaca satu gambar teknik presisi dari ujung ke ujung tanpa celah. Latihan: tentukan satu topik prioritas belajar berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang materi buku tetangga.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 25. Sumber: [S1] Digital Surf (2023); [S2] TFON (2026).</p>
  <h4>Kesalahan umum</h4><p>Mencari tabel suaian poros–lubang di dalam buku kekasaran permukaan.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Digital Surf / François Blateyron (2023) — <em>What are the differences between ISO 4287 and ISO 21920?</em> (<a href="https://www.digitalsurf.com/blog/what-are-the-differences-between-iso-4287-and-iso-21920/">https://www.digitalsurf.com/blog/what-are-the-differences-between-iso-4287-and-iso-21920/</a>).</li>
<li><strong>[S2]</strong> TFON Engineering Team (2026) — <em>Ra vs Rz Surface Roughness Explained With Values</em>, merujuk ISO 21920-1/2/3, ISO 4287/4288/1302, dan ASME B46.1 (<a href="https://tfon.com.tr/en/knowledge-base/surface-roughness-ra-rz">https://tfon.com.tr/en/knowledge-base/surface-roughness-ra-rz</a>).</li>
<li><strong>[S3]</strong> JCGM / BIPM (2008, koreksi minor 2010) — <em>JCGM 100:2008: Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM)</em> (<a href="https://www.bipm.org/en/doi/10.59161/jcgm100-2008e">DOI: 10.59161/JCGM100-2008E</a>).</li>
</ol>
