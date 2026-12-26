<h1>Studi Kasus Bahan Magnetik: Memilih Inti Transformator</h1>

<h2>Identitas &amp; Batas Cakupan</h2>
<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> Elektromagnetisme | <strong>Rumpun:</strong> Elektromagnetisme dalam Bahan Dielektrik dan Magnetik | <strong>Buku:</strong> 17 (No. 72)</p>
<p><strong>Batas Cakupan:</strong> Studi integrasi: perbandingan inti (silikon steel, ferit, amorphous, nanokristalin); perhitungan kerugian pada frekuensi 50/60 Hz dan switching (100 kHz); trade-off biaya-kinerja; ringkasan cabang EM dalam bahan. <strong>TIDAK</strong> membahas desain transformator penuh (bidang 04 KELISTRIKAN), <strong>tidak</strong> membahas fisika bahan secara mendetail (milik Buku 13 (Elektromagnetisme) dan Buku 14 (Elektromagnetisme)).</p>
<p><strong>Konvensi Satuan &amp; Gaya:</strong> Seluruh besaran memakai sistem satuan SI (B dalam tesla [T], H dalam A/m, Φ dalam weber [Wb], kerapatan daya rugi inti dalam W/m<sup>3</sup> atau W/kg, resistivitas ρ dalam Ω·m) dengan format angka baku Indonesia (titik sebagai pemisah ribuan dan koma sebagai pemisah desimal).</p>

<h2>Daftar Bab Buku 17</h2>
<ol>
<li>Bab 1: Peta Seleksi Inti Transformator dan Fluks Bersama</li>
<li>Bab 2: Persamaan Faraday dan Ukuran Penampang Inti Magnetik</li>
<li>Bab 3: Sifat Kunci Bahan Magnetik Lunak: Saturasi, Permeabilitas, dan Koersivitas</li>
<li>Bab 4: Rangkaian Magnetik, Reluktansi, dan Peran Celah Udara</li>
<li>Bab 5: Rugi Histeresis dan Hukum Empiris Steinmetz</li>
<li>Bab 6: Arus Eddy Klasik, Laminasi, dan Kedalaman Kulit (Skin Depth)</li>
<li>Bab 7: Pemisahan Rugi Inti Bertotti: Histeresis, Eddy Klasik, dan Rugi Anomali</li>
<li>Bab 8: Baja Silikon (GOES dan NOES): Tulang Punggung 50/60 Hz</li>
<li>Bab 9: Ferit Lunak (MnZn dan NiZn): Penguasa Frekuensi Tinggi</li>
<li>Bab 10: Logam Amorf (Metglas): Rugi Tanpa Beban Ultra-Rendah</li>
<li>Bab 11: Bahan Nanokristalin (Finemet): Permeabilitas Tinggi dan Rugi Rendah</li>
<li>Bab 12: Studi Komparatif Perhitungan Rugi Inti pada 50 Hz dan 60 Hz</li>
<li>Bab 13: Studi Komparatif Perhitungan Rugi Inti pada Frekuensi Switching 100 kHz</li>
<li>Bab 14: Karakterisasi dan Pengukuran Rugi Inti: Kerangka Epstein IEC 60404-2</li>
<li>Bab 15: Pengaruh Temperatur, Titik Curie, dan Efek Bias DC</li>
<li>Bab 16: Trade-Off Biaya, Kinerja, dan Total Owning Cost (TCO)</li>
<li>Bab 17: Strategi Keputusan Lintas Aplikasi: Distribusi, SMPS, dan Choke EMI</li>
<li>Bab 18: Ringkasan Integrasi Cabang Elektromagnetisme dalam Bahan</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Seleksi Inti Transformator dan Fluks Bersama</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan mengapa pemilihan bahan inti magnetik ditentukan oleh pasangan frekuensi kerja, kerapatan fluks maksimum, dan target efisiensi, bukan sekadar permeabilitas tertinggi.</p>
  <details>
  <summary><h3>A. Fungsi Inti Magnetik Lunak sebagai Pemandu Fluks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran fisik inti feromagnetik dalam memusatkan garis medan magnet antara belitan primer dan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi fluks magnetik yang terarah di dalam inti dibanding jalur udara berdasarkan rasio permeabilitas.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Introduction to Magnetic Materials (2nd ed.), Wiley-IEEE Press, Bab 13. | Pemusatan fluks Φ bersama; kontras permeabilitas relatif μ<sub>r</sub> inti (1.000–50.000) terhadap udara (μ<sub>r</sub> = 1); hubungan tegangan induksi ideal terhadap jumlah lilitan V<sub>s</sub>/V<sub>p</sub> = N<sub>s</sub>/N<sub>p</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ fluks magnetik (Wb); μ<sub>0</sub> = 4π × 10<sup>−7</sup> H/m; μ<sub>r</sub> permeabilitas relatif; N<sub>p</sub>, N<sub>s</sub> jumlah lilitan primer dan sekunder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan rangkaian magnetik tanpa kebocoran, V<sub>s</sub>/V<sub>p</sub> = N<sub>s</sub>/N<sub>p</sub> dan rasio kerapatan fluks inti terhadap udara untuk H yang sama adalah B<sub>inti</sub>/B<sub>udara</sub> = μ<sub>r</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kuat medan eksitasi H = 50 A/m, fluks di udara hanya B<sub>udara</sub> = 4π × 10<sup>−7</sup> × 50 ≈ 62,8 μT, sedangkan di dalam inti baja silikon dengan μ<sub>r</sub> = 2.000 mencapai B<sub>inti</sub> ≈ 0,126 T (2.000 kali lebih kuat). Latihan: hitung B<sub>inti</sub> jika digunakan inti nanokristalin dengan μ<sub>r</sub> = 25.000 pada H = 20 A/m.</p>
  <h4>Batas Cakupan</h4><p>Faktor kopling k &lt; 1 akibat fluks bocor dan teknik lilitan interleaving dibahas pada Bidang 04 (Kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual bagi penurunan hukum Faraday pada Bab 2 dan peta bahan pada Bab 8–11.</p>
  <h4>Kesalahan umum</h4><p>Mengira inti magnetik menambah energi listrik ke transformator; inti hanya memandu dan memusatkan fluks energi dari primer ke sekunder.</p>
  </details>
  <details>
  <summary><h3>B. Empat Keluarga Bahan Inti Utama dalam Studi Kasus Ini</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan spektrum empat keluarga bahan inti pembanding beserta ciri fisiknya secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan baja silikon, ferit, logam amorf, dan nanokristalin ke dalam pita frekuensi kerja alaminya.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Tinjauan empat kandidat: baja silikon (GOES/NOES), ferit lunak (MnZn/NiZn), paduan logam amorf (basis Fe seperti Metglas), dan nanokristalin (basis Fe-Cu-Nb-Si seperti Finemet); perbedaan struktur mikro (kristal besar, keramik oksida, kaca logam tak beraturan, butir nanometer).</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>s</sub> kerapatan fluks saturasi (T); ρ resistivitas listrik (Ω·m); f<sub>kerja</sub> rentang frekuensi operasi (Hz atau kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan bahan dengan matriks dua sumbu awal: (1) tinggi B<sub>s</sub> (&gt; 1,2 T) untuk daya frekuensi rendah; (2) tinggi ρ (&gt; 1 Ω·m) atau ketebalan pita ultra-tipis (&lt; 30 μm) untuk menekan arus eddy pada frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kontras ekstrem: baja silikon memiliki B<sub>s</sub> ≈ 2,0 T tetapi ρ ≈ 5 × 10<sup>−7</sup> Ω·m, sedangkan ferit MnZn memiliki B<sub>s</sub> ≈ 0,40–0,50 T tetapi ρ ≈ 1–10 Ω·m (lebih dari dua juta kali lebih resistif). Latihan: susun urutan keempat bahan dari nilai ρ terendah ke tertinggi berdasarkan peta sifat.</p>
  <h4>Batas Cakupan</h4><p>Fisika domain magnetik mikroskopik dan sintesis metalurgi dibahas terpisah di Buku 13 dan Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta referensi sebelum pendalaman masing-masing bahan pada Bab 8, 9, 10, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu bahan inti unggul di semua frekuensi; bahan B<sub>s</sub> tertinggi justru gagal parah pada frekuensi switching tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Pemilihan Inti Tidak Boleh Hanya Berdasarkan Permeabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya mengoptimalkan μ<sub>r</sub> saja tanpa memperhitungkan saturasi, rugi inti, dan stabilitas suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi operasi ketika bahan berpermeabilitas lebih rendah justru menghasilkan efisiensi total lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 12. | Trade-off antara permeabilitas tinggi, batas saturasi B<sub>s</sub>, rugi daya inti P<sub>v</sub> (W/m<sup>3</sup>), dan kestabilan mekanis/termal; mengapa B<sub>op</sub> aman selalu jauh di bawah B<sub>s</sub> (biasanya 60–80% B<sub>s</sub> pada 50 Hz dan jauh lebih rendah pada 100 kHz).</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>op</sub> kerapatan fluks puncak operasi (T); B<sub>s</sub> fluks saturasi (T); P<sub>v</sub> kerapatan daya rugi inti (W/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga gerbang syarat sekaligus: (1) B<sub>op</sub> &lt; B<sub>s</sub>(T<sub>maks</sub>) agar tidak saturasi; (2) P<sub>v</sub>(f, B<sub>op</sub>) di bawah batas termal; (3) biaya dan kemudahan fabrikasi sepadan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 kHz, inti ferit MnZn ber-μ<sub>r</sub> ≈ 2.000 dengan B<sub>op</sub> = 0,20 T mampu bekerja dengan rugi khas ≈ 400 kW/m<sup>3</sup> (83 W/kg), jauh mengungguli baja silikon konvensional yang arus eddy-nya melonjak ribuan kali meski μ<sub>r</sub>-nya serupa. Latihan: hitung margin saturasi persentase jika ferit ber-B<sub>s</sub> = 0,45 T dioperasikan pada B<sub>op</sub> = 0,20 T.</p>
  <h4>Batas Cakupan</h4><p>Analisis rangkaian magnetik dengan kurva B–H non-linear elemen hingga (FEA) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengawali pola pikir multi-kriteria yang diperdalam dalam analisis trade-off biaya-kinerja Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memilih bahan berdasarkan μ<sub>r</sub> maksimum katalog pada 1 kHz dan menganggapnya otomatis terbaik untuk 50 Hz maupun 100 kHz.</p>
  </details>
  <details>
  <summary><h3>D. Dua Rezim Frekuensi Acuan: 50/60 Hz versus 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dua titik uji standar yang menjadi tulang punggung perhitungan komparatif sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan laju perubahan fluks dB/dt saat frekuensi meningkat dari jaringan listrik 50 Hz ke konverter switching 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 1–2. | Perbedaan rasio frekuensi 2.000 kali lipat antara jala-jala listrik 50 Hz dan catu daya switching 100 kHz; dampaknya terhadap hukum Faraday (ε = −N A<sub>e</sub> dB/dt) dan pertumbuhan rugi arus eddy (∝ f<sup>2</sup>).</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>1</sub> = 50 Hz (atau 60 Hz); f<sub>2</sub> = 100 kHz; ω = 2πf frekuensi sudut (rad/s); dB/dt laju perubahan fluks puncak (T/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fluks sinusoidal B(t) = B<sub>m</sub> sin(2πft), laju perubahan puncak adalah (dB/dt)<sub>maks</sub> = 2π f B<sub>m</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 Hz dengan B<sub>m</sub> = 1,5 T, diperoleh (dB/dt)<sub>maks</sub> = 2π × 50 × 1,5 ≈ 471,2 T/s. Sebaliknya pada 100 kHz dengan B<sub>m</sub> = 0,20 T, (dB/dt)<sub>maks</sub> = 2π × 10<sup>5</sup> × 0,20 ≈ 125.664 T/s (266,7 kali lebih cepat). Latihan: hitung rasio (dB/dt)<sub>maks</sub> antara 60 Hz (B<sub>m</sub> = 1,4 T) dan 100 kHz (B<sub>m</sub> = 0,15 T).</p>
  <h4>Batas Cakupan</h4><p>Gelombang persegi atau segitiga dengan harmonik tinggi (PWM/flyback) diperkenalkan secara konseptual pada Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Menetapkan pasangan angka uji yang akan dihitung secara berdampingan pada Bab 12 (50/60 Hz) dan Bab 13 (100 kHz).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi inti pada 100 kHz hanya 2.000 kali rugi pada 50 Hz karena sebanding f; komponen arus eddy meningkat sebanding f<sup>2</sup> (4 juta kali bila B<sub>m</sub> dan ketebalan tetap).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Batas Cakupan Fisika versus Rekayasa Kelistrikan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara studi kasus bahan magnetik fisika ini dengan desain transformator penuh di Bidang 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter yang menjadi tanggung jawab pemilihan bahan fisika dari keputusan konstruksi rekayasa daya.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Introduction to Magnetic Materials (2nd ed.), Wiley-IEEE Press, Bab 13. | Parameter fisika bahan: B<sub>s</sub>, μ<sub>r</sub>, H<sub>c</sub>, ρ, T<sub>c</sub>, kurva B–H, rugi P<sub>v</sub>(f, B<sub>m</sub>); parameter rekayasa penuh yang diserahkan ke Bidang 04: desain isolasi tegangan tinggi, belitan lilitan kawat Litz/tembaga, pendinginan oli/kipas, dan proteksi hubung singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>v</sub> rugi inti spesifik bahan (W/m<sup>3</sup>); P<sub>cu</sub> rugi tembaga belitan (Bidang 04); η efisiensi sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist pemilahan cakupan: jika besaran hanya bergantung pada jenis/struktur bahan magnetik dan frekuensi medan, bahas di sini; jika menyangkut ukuran kawat, isolasi IEC listrik, atau topologi konverter, rujuk ke Bidang 04.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai batas numerik jelas: menghitung daya rugi inti P<sub>inti</sub> = P<sub>v</sub> × V<sub>e</sub> untuk volume inti V<sub>e</sub> = 50 cm<sup>3</sup> (5 × 10<sup>−5</sup> m<sup>3</sup>) pada P<sub>v</sub> = 400 kW/m<sup>3</sup> memberi P<sub>inti</sub> = 20,0 W (masuk cakupan fisika ini). Penentuan ukuran heatsink aluminium atau kecepatan kipas pendingin diserahkan ke rekayasa kelistrikan/mesin. Latihan: klasifikasikan 4 besaran (T<sub>c</sub>, jarak rambat isolasi, ketebalan laminasi, jenis resin vakum) ke dalam cakupan Fisika vs Bidang 04.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus desain kawat tembaga, jarak isolasi kV, ataupun kontrol PWM konverter.</p>
  <h4>Keterkaitan</h4><p>Memagari seluruh 18 bab agar tetap fokus sebagai studi kasus fisika terintegrasi bahan magnetik.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan penurunan hukum fisika bahan (domain magnetik, energi anisotropi) ke dalam buku studi kasus pemilihan inti; teori mikroskopik tetap merujuk Buku 13–14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Faraday dan Ukuran Penampang Inti Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan langsung antara frekuensi operasi, batas saturasi fluks bahan, dan luas penampang inti Ae yang dibutuhkan.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan Tegangan RMS Sinusoidal 4,44</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor konstanta 4,44 dari hukum induksi Faraday untuk eksitasi fluks sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai rumus V<sub>rms</sub> = 4,44 f N A<sub>e</sub> B<sub>m</sub> untuk menghubungkan tegangan dengan parameter inti.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 1. | Hukum Faraday ε(t) = −N dΦ/dt; fluks seragam Φ(t) = A<sub>e</sub> B<sub>m</sub> sin(2πft); tegangan puncak V<sub>p</sub> = 2π f N A<sub>e</sub> B<sub>m</sub>; pembagian dengan √2 untuk memperoleh faktor 2π/√2 = π√2 ≈ 4,4429.</p>
  <h4>Definisi &amp; notasi</h4><p>V<sub>rms</sub> tegangan efektif (V); f frekuensi (Hz); N jumlah lilitan; A<sub>e</sub> luas penampang efektif inti (m<sup>2</sup>); B<sub>m</sub> kerapatan fluks puncak (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan V<sub>rms</sub> = (2π/√2) f N A<sub>e</sub> B<sub>m</sub> ≈ 4,44 f N A<sub>e</sub> B<sub>m</sub>. Untuk mencari luas penampang minimum yang mencegah saturasi, susun ulang menjadi A<sub>e</sub> = V<sub>rms</sub> / (4,44 f N B<sub>m</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V<sub>rms</sub> = 230 V, f = 50 Hz, N = 230 lilitan, dan B<sub>m</sub> = 1,50 T (baja silikon), diperlukan A<sub>e</sub> = 230 / (4,44 × 50 × 230 × 1,50) ≈ 3,003 × 10<sup>−3</sup> m<sup>2</sup> (30,03 cm<sup>2</sup>). Latihan: hitung A<sub>e</sub> apabila frekuensi diubah menjadi 60 Hz dengan parameter lainnya tetap.</p>
  <h4>Batas Cakupan</h4><p>Rumus 4,44 hanya berlaku untuk gelombang sinusoidal murni; untuk gelombang persegi faktornya berubah menjadi 4,00.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin hitung utama yang menunjukkan mengapa ukuran transformator menyusut drastis pada 100 kHz (subbab C).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai B<sub>rms</sub> (bukan B<sub>m</sub> puncak) atau tegangan puncak V<sub>p</sub> ke dalam persamaan 4,44 sehingga menghasilkan kesalahan faktor √2.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Tumpukan (Stacking Factor) pada Inti Laminasi dan Pita</h3></summary>
  <p><strong>Catatan:</strong> Membedakan luas geometris luar inti A<sub>g</sub> dari luas penampang magnetik efektif A<sub>e</sub> akibat lapisan isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas penampang efektif dan fluks puncak aktual setelah memasukkan faktor tumpukan k<sub>s</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 3. | Lapisan oksida/insulator antar-lembaran baja silikon atau pita amorf untuk memutus arus eddy; definisi faktor tumpukan k<sub>s</sub> = A<sub>e</sub>/A<sub>g</sub>; nilai tipikal k<sub>s</sub>: baja silikon laminasi (0,95–0,97), pita amorf/nanokristalin (0,75–0,86), dan ferit padat sinter (1,00).</p>
  <h4>Definisi &amp; notasi</h4><p>A<sub>g</sub> luas penampang geometris bruto (m<sup>2</sup>); A<sub>e</sub> = k<sub>s</sub> A<sub>g</sub> luas penampang magnetik efektif (m<sup>2</sup>); k<sub>s</sub> faktor tumpukan (0 &lt; k<sub>s</sub> ≤ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A<sub>e</sub> = k<sub>s</sub> A<sub>g</sub> terlebih dahulu sebelum memasukkan ke persamaan Faraday. Jika A<sub>e</sub> diabaikan, kerapatan fluks sebenarnya naik sebesar B<sub>aktual</sub> = B<sub>hitung</sub> / k<sub>s</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti amorf memiliki luas geometris A<sub>g</sub> = 40,0 cm<sup>2</sup> dengan k<sub>s</sub> = 0,82, sehingga luas efektif magnetiknya hanya A<sub>e</sub> = 32,8 cm<sup>2</sup>. Bila dirancang untuk B<sub>m</sub> = 1,30 T pada A<sub>g</sub>, maka fluks aktualnya melonjak menjadi 1,30 / 0,82 ≈ 1,59 T (memasuki ambang saturasi Metglas). Latihan: bandingkan A<sub>g</sub> minimum untuk baja silikon (k<sub>s</sub> = 0,96) vs amorf (k<sub>s</sub> = 0,82) guna mencapai A<sub>e</sub> = 30,0 cm<sup>2</sup>.</p>
  <h4>Batas Cakupan</h4><p>Proses pelapisan fosfat/silikat laminasi dan teknik penggulungan pita toroidal merupakan ranah manufaktur material.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi persamaan Faraday subbab A agar realistis untuk perbandingan langsung GOES, amorf, dan ferit pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan A<sub>e</sub> dengan A<sub>g</sub> untuk inti gulungan pita amorf tipis; mengabaikan 15–25% ruang kosong isolasi dapat mendorong inti ke saturasi.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Frekuensi dan B<sub>s</sub> terhadap Volume Inti</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa ferit tidak praktis di 50 Hz namun sangat ringkas di 100 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rasio luas penampang inti yang diperlukan oleh GOES, amorf, ferit, dan nanokristalin pada dua frekuensi acuan.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 12. | Hubungan invers A<sub>e</sub> ∝ 1/(f B<sub>m</sub>); konsekuensi B<sub>m</sub> rendah ferit (0,35 T) pada 50 Hz terhadap ukuran fisik yang membengkak; penyusutan luas penampang ribuan kali saat frekuensi naik ke 100 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>V<sub>e</sub> volume efektif inti (m<sup>3</sup>); f frekuensi (Hz); B<sub>m</sub> fluks kerja maksimum (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada V<sub>rms</sub> dan N yang sama, rasio luas penampang dua inti memenuhi A<sub>e2</sub>/A<sub>e1</sub> = (f<sub>1</sub> B<sub>m1</sub>) / (f<sub>2</sub> B<sub>m2</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V<sub>rms</sub> = 230 V dan N = 230 lilitan: pada 50 Hz, GOES (B<sub>m</sub> = 1,50 T) butuh A<sub>e</sub> = 30,03 cm<sup>2</sup>, amorf (1,30 T) butuh 34,65 cm<sup>2</sup>, sedangkan ferit (0,35 T) melonjak ke 128,70 cm<sup>2</sup> (4,3× lebih besar). Namun pada 100 kHz, ferit (0,20 T) hanya butuh A<sub>e</sub> = 0,113 cm<sup>2</sup> dan nanokristalin (0,40 T) hanya 0,056 cm<sup>2</sup>. Latihan: hitung rasio penyusutan luas penampang dari GOES 50 Hz ke ferit 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Batas daya total transformator tetap ditentukan pula oleh luas jendela belitan A<sub>w</sub> (hasil kali area product A<sub>p</sub> = A<sub>e</sub> A<sub>w</sub> dibahas singkat di subbab D).</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi desain antara bab teori (Bab 2) dan studi kasus komparatif frekuensi rendah vs tinggi (Bab 12–13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ferit selalu membuat transformator lebih kecil pada frekuensi apa pun; pada 50 Hz, transformator ferit justru jauh lebih besar dan berat dari baja silikon.</p>
  </details>
  <details>
  <summary><h3>D. Produk Luas (Area Product A<sub>p</sub>) sebagai Indikator Kapasitas Daya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konseptual bagaimana kapasitas daya transformator dikendalikan oleh perkalian luas inti dan luas jendela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan kapasitas daya P<sub>t</sub> bila frekuensi dinaikkan atau bahan inti diganti ke B<sub>m</sub> lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 5. | Konsep produk luas A<sub>p</sub> = A<sub>e</sub> A<sub>w</sub>; proporsionalitas kapasitas daya semu P<sub>t</sub> ∝ K<sub>f</sub> f B<sub>m</sub> J A<sub>e</sub> A<sub>w</sub>; mengapa peningkatan frekuensi dan fluks kerja secara langsung meningkatkan kerapatan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>A<sub>p</sub> = A<sub>e</sub> A<sub>w</sub> area product (m<sup>4</sup> atau cm<sup>4</sup>); A<sub>w</sub> luas jendela belitan (m<sup>2</sup>); K<sub>f</sub> faktor bentuk gelombang (4,44 sinus; 4,00 persegi); J kerapatan arus konduktor (A/m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menganggap K<sub>f</sub>, J, dan faktor isi jendela konstan, bandingkan daya semu dua rancangan menggunakan rasio P<sub>2</sub>/P<sub>1</sub> = (f<sub>2</sub> B<sub>m2</sub> A<sub>p2</sub>) / (f<sub>1</sub> B<sub>m1</sub> A<sub>p1</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika inti switching pada 100 kHz diganti dari ferit (B<sub>m</sub> = 0,20 T) ke nanokristalin (B<sub>m</sub> = 0,40 T) dengan geometri A<sub>p</sub> dan batas rugi yang memungkinkan, rasio produk f·B<sub>m</sub> naik 2 kali lipat sehingga potensi daya transformator naik hingga 2× (atau A<sub>p</sub> dapat diperkecil sekitar setengahnya). Latihan: hitung rasio kapasitas daya pada A<sub>p</sub> sama antara GOES 50 Hz (1,5 T) dan ferit 100 kHz (0,2 T).</p>
  <h4>Batas Cakupan</h4><p>Penurunan rinci faktor pengisian jendela K<sub>u</sub> dan pemilihan penampang kawat tembaga berada di cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks makro mengapa evaluasi inti tidak cukup membandingkan P<sub>v</sub> pada B<sub>m</sub> sama, melainkan harus memperhitungkan volume yang dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rugi per kilogram ferit dan baja silikon tanpa memperhitungkan perbedaan volume dan massa inti yang dibutuhkan untuk tegangan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Gelombang Persegi versus Sinusoidal pada Faktor Bentuk K<sub>f</sub></h3></summary>
  <p><strong>Catatan:</strong> Mengulas penyesuaian persamaan tegangan Faraday ketika transformator bekerja dalam konverter daya switching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti faktor K<sub>f</sub> dari 4,44 (sinus) ke 4,00 (gelombang persegi 50% duty cycle) untuk menghitung B<sub>m</sub> aktual.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 1 & Bab 14. | Konsekuensi eksitasi tegangan persegi V<sub>p</sub> bipolar simetris: fluks berbentuk segitiga linear dΦ/dt = V<sub>p</sub>/N; penurunan faktor K<sub>f</sub> = 4,00 (V<sub>rms</sub> = 4,00 f N A<sub>e</sub> B<sub>m</sub>); dampak perbedaan 10% antara 4,44 dan 4,00 terhadap puncak fluks B<sub>m</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>K<sub>f</sub> faktor bentuk gelombang (4,44 sinus; 4,00 persegi simetris); D rasio siklus kerja (duty cycle).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang persegi bipolar simetris (D = 0,5): V<sub>rms</sub> = V<sub>p</sub> = 4,00 f N A<sub>e</sub> B<sub>m</sub>. Sehingga B<sub>m</sub> = V<sub>p</sub> / (4 f N A<sub>e</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah transformator switching 100 kHz dengan N = 20, A<sub>e</sub> = 1,0 cm<sup>2</sup> (10<sup>−4</sup> m<sup>2</sup>), dan V<sub>rms</sub> = 100 V menghasilkan B<sub>m</sub> = 100 / (4,44 × 10<sup>5</sup> × 20 × 10<sup>−4</sup>) ≈ 0,113 T pada eksitasi sinus, namun naik menjadi 100 / (4,00 × 10<sup>5</sup> × 20 × 10<sup>−4</sup>) = 0,125 T pada gelombang persegi simetris (+11% lebih dekat ke saturasi). Latihan: hitung B<sub>m</sub> jika duty cycle hanya 0,35 dengan V<sub>on</sub> = 100 V.</p>
  <h4>Batas Cakupan</h4><p>Topologi konverter DC-DC spesifik (push-pull, half-bridge, flyback) dibahas dalam elektronika daya Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman eksitasi sinusoidal subbab A sebelum masuk ke perhitungan kerugian switching non-sinusoidal di Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 4,44 pada transformator konverter gelombang persegi; hal tersebut meremehkan B<sub>m</sub> aktual sebesar 11% dan berisiko memicu saturasi inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat Kunci Bahan Magnetik Lunak: Saturasi, Permeabilitas, dan Koersivitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum parameter makroskopik utama pada kurva B–H dan bagaimana tiap parameter membatasi kinerja inti transformator tanpa mengulang fisika domain Buku 14.</p>
  <details>
  <summary><h3>A. Kurva B–H, Fluks Saturasi B<sub>s</sub>, dan Titik Lutut (Knee)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali anatomi kurva magnetisasi awal dari wilayah linear menuju titik saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus magnetisasi ketika titik operasi melampaui lutut kurva B–H menuju saturasi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Introduction to Magnetic Materials (2nd ed.), Wiley-IEEE Press, Bab 9 & Bab 13. | Hubungan B = μ<sub>0</sub>(H + M); kemiringan awal yang curam akibat μ<sub>r</sub> besar; definisi B<sub>s</sub> saat semua momen magnetik sejajar (M = M<sub>s</sub>); bahaya operasi di atas titik lutut (peningkatan arus magnetisasi eksponensial).</p>
  <h4>Definisi &amp; notasi</h4><p>B kerapatan fluks magnetik (T); H kuat medan magnetik (A/m); M magnetisasi (A/m); B<sub>s</sub> kerapatan fluks saturasi (T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan B(H) = μ<sub>0</sub> μ<sub>r</sub>(H) H. Ketika bahan jenuh (M konstan ≈ M<sub>s</sub>), kemiringan diferensial dB/dH turun drastis mendekati μ<sub>0</sub> (seperti udara).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti baja silikon memiliki H = 40 A/m pada B = 1,2 T (μ<sub>r</sub> ≈ 23.873), namun saat didorong ke B = 1,85 T di atas lutut saturasi, H yang dibutuhkan bisa melonjak hingga 1.000 A/m (μ<sub>r</sub> efektif turun ke ≈ 1.472, artinya arus eksitasi naik 25 kali lipat). Latihan: hitung nilai μ<sub>r</sub> efektif untuk kedua titik tersebut menggunakan μ<sub>r</sub> = B/(μ<sub>0</sub>H).</p>
  <h4>Batas Cakupan</h4><p>Penurunan energi anisotropi magnetokristalin dan pertukaran kuantum dirujuk ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan grafik datasheet inti baja silikon, ferit, amorf, dan nanokristalin pada Bab 8–11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap μ<sub>r</sub> bernilai konstan sepanjang kurva B–H; kenyataannya μ<sub>r</sub> sangat bergantung pada nilai B dan anjlok tajam di dekat B<sub>s</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Permeabilitas Awal, Maksimum, dan Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga definisi permeabilitas yang kerap muncul di lembar data pabrikan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis permeabilitas yang tepat untuk transformator daya versus sensor arus medan lemah.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 2 & Bab 4. | Definisi permeabilitas awal μ<sub>i</sub> (kemiringan di H → 0), permeabilitas maksimum μ<sub>maks</sub> (kemiringan garis dari asal yang menyinggung lutut kurva), dan permeabilitas diferensial/inkremental μ<sub>d</sub> = (1/μ<sub>0</sub>) dB/dH.</p>
  <h4>Definisi &amp; notasi</h4><p>μ<sub>i</sub> permeabilitas relatif awal; μ<sub>maks</sub> permeabilitas relatif maksimum; μ<sub>d</sub> permeabilitas relatif diferensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio μ<sub>r</sub> = B/(μ<sub>0</sub>H) untuk permeabilitas amplitudo; gunakan dB/(μ<sub>0</sub>dH) untuk respons sinyal kecil di sekitar titik bias DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu ferit memiliki B = 0,02 T pada H = 8 A/m, permeabilitas awalnya μ<sub>i</sub> = 0,02 / (4π × 10<sup>−7</sup> × 8) ≈ 1.989. Jika pada B = 0,25 T dibutuhkan H = 50 A/m, permeabilitas amplitudonya μ<sub>a</sub> ≈ 3.979. Latihan: hitung nilai μ<sub>d</sub> apabila kenaikan medan ΔH = 5 A/m menghasilkan kenaikan fluks ΔB = 0,012 T.</p>
  <h4>Batas Cakupan</h4><p>Hukum Rayleigh untuk medan sangat lemah dirujuk singkat tanpa penurunan statistik domain.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa angka μ<sub>r</sub> katalog berbeda-beda tergantung metode uji dan level B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai μ<sub>maks</sub> untuk menghitung induktansi transformator pada sinyal kecil di dekat nol; gunakan μ<sub>i</sub> untuk medan lemah.</p>
  </details>
  <details>
  <summary><h3>C. Koersivitas H<sub>c</sub> dan Lebar Loop Histeresis</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan rendahnya koersivitas H<sub>c</sub> langsung dengan tipisnya loop B–H dan kecilnya energi rugi per siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan luas loop histeresis B–H dan energi disipasi per siklus dari pasangan H<sub>c</sub> dan B<sub>m</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Introduction to Magnetic Materials (2nd ed.), Wiley-IEEE Press, Bab 9 & Bab 13. | Perbedaan bahan magnetik lunak (H<sub>c</sub> &lt; 1.000 A/m, bahkan &lt; 1 A/m pada nanokristalin) vs magnet permanen keras (H<sub>c</sub> &gt; 10<sup>5</sup> A/m); kaitan luas loop ∮ H dB dengan energi panas per m<sup>3</sup> per siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>H<sub>c</sub> gaya koersif (A/m); B<sub>r</sub> remanensi (T); w<sub>h</sub> = ∮ H dB rapat energi rugi histeresis per siklus (J/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi kasar loop berbentuk persegi panjang ideal, w<sub>h</sub> ≈ 4 H<sub>c</sub> B<sub>m</sub> (sedangkan bentuk oval/realistis biasanya lebih kecil, sekitar 2,5–3,5 H<sub>c</sub> B<sub>m</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk logam amorf dengan H<sub>c</sub> = 4 A/m dan B<sub>m</sub> = 1,30 T, estimasi atas energi per siklus adalah w<sub>h</sub> ≈ 4 × 4 × 1,30 = 20,8 J/m<sup>3</sup>, sehingga pada f = 50 Hz daya rugi histeresisnya sekitar 1,04 kW/m<sup>3</sup> (~0,14 W/kg). Bandingkan dengan baja magnet keras (H<sub>c</sub> = 10.000 A/m) yang akan membuang megawatt per m<sup>3</sup>. Latihan: hitung taksiran daya rugi histeresis pada 50 Hz untuk baja silikon dengan H<sub>c</sub> = 25 A/m dan B<sub>m</sub> = 1,50 T.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme hambatan dinding domain (pinning) penyebab H<sub>c</sub> dibahas lebih dalam di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi fisik di balik hukum empiris Steinmetz pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan ber-remanensi B<sub>r</sub> tinggi otomatis berugi histeresis tinggi; yang menentukan luas loop dan rugi utama adalah lebar H<sub>c</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Resistivitas Listrik ρ dan Perannya pada Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa resistivitas listrik menjadi penentu kedua terpenting di atas 1 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbandingan arus eddy awal antar-dua bahan dengan resistivitas ρ berbeda pada dimensi dan frekuensi yang sama.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Introduction to Magnetic Materials (2nd ed.), Wiley-IEEE Press, Bab 13. | Kontras resistivitas listrik antara logam paduan (0,4–1,4 × 10<sup>−6</sup> Ω·m) versus keramik oksida ferit (10<sup>−1</sup>–10<sup>6</sup> Ω·m); hukum Ohm lokal J = E/ρ yang langsung menekan arus eddy saat ρ membesar.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ resistivitas listrik (Ω·m); σ = 1/ρ konduktivitas listrik (S/m); J kerapatan arus eddy (A/m<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada geometri dan frekuensi tetap, daya rugi arus eddy berbanding terbalik dengan resistivitas: P<sub>e</sub> ∝ 1/ρ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ferit MnZn (ρ ≈ 2,0 Ω·m) dibandingkan baja silikon (ρ ≈ 5 × 10<sup>−7</sup> Ω·m) memiliki resistivitas 4,0 × 10<sup>6</sup> kali lebih besar. Jika kedua bahan dicetak dalam bentuk balok padat berukuran sama, rugi arus eddy pada ferit 4 juta kali lebih kecil. Latihan: hitung rasio pengurangan rugi arus eddy klasik ketika baja silikon biasa (ρ = 5 × 10<sup>−7</sup> Ω·m) diganti pita amorf (ρ = 1,3 × 10<sup>−6</sup> Ω·m) pada ketebalan sama.</p>
  <h4>Batas Cakupan</h4><p>Sifat dielektrik dan rugi kapasitif ferit NiZn pada frekuensi MHz di luar fokus 50 Hz–100 kHz buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke penurunan kedalaman kulit dan arus eddy klasik pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira ferit sama sekali tidak bisa mengalirkan arus eddy; pada frekuensi puluhan megahertz atau ukuran inti sangat tebal, arus eddy dan arus perpindahan tetap muncul.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Angka Sifat Empat Bahan Inti Utama</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu tabel referensi kuantitatif pembanding yang dipakai konsisten pada bab-bab selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menguji kesesuaian nilai tipikal B<sub>s</sub>, H<sub>c</sub>, ρ, ketebalan d, dan densitas massa ρ<sub>m</sub> bagi keempat bahan inti.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2; Jiles, D. (2015), CRC Press, Bab 12. | Data komparatif representatif: GOES (B<sub>s</sub> ≈ 2,0 T, ρ ≈ 5,0 × 10<sup>−7</sup> Ω·m, d = 0,23–0,35 mm, ρ<sub>m</sub> ≈ 7.650 kg/m<sup>3</sup>); Amorf Fe (B<sub>s</sub> ≈ 1,56 T, ρ ≈ 1,3 × 10<sup>−6</sup> Ω·m, d ≈ 25 μm, ρ<sub>m</sub> ≈ 7.180 kg/m<sup>3</sup>); Nanokristalin (B<sub>s</sub> ≈ 1,2–1,3 T, ρ ≈ 1,2 × 10<sup>−6</sup> Ω·m, d ≈ 20 μm, ρ<sub>m</sub> ≈ 7.300 kg/m<sup>3</sup>); Ferit MnZn (B<sub>s</sub> ≈ 0,40–0,50 T, ρ ≈ 1–10 Ω·m, padat, ρ<sub>m</sub> ≈ 4.800 kg/m<sup>3</sup>).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ<sub>m</sub> massa jenis (kg/m<sup>3</sup>); P<sub>kg</sub> = P<sub>v</sub> / ρ<sub>m</sub> rugi inti per satuan massa (W/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan konversi P<sub>v</sub> (W/m<sup>3</sup>) = ρ<sub>m</sub> (kg/m<sup>3</sup>) × P<sub>kg</sub> (W/kg) agar perbandingan antara datasheet baja (W/kg) dan datasheet ferit (kW/m<sup>3</sup>) setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika datasheet ferit MnZn (ρ<sub>m</sub> = 4.800 kg/m<sup>3</sup>) mencantumkan rugi P<sub>v</sub> = 400 kW/m<sup>3</sup> pada 100 kHz dan 200 mT, nilainya setara dengan P<sub>kg</sub> = 400.000 / 4.800 ≈ 83,3 W/kg. Sebaliknya, GOES dengan P<sub>kg</sub> = 1,0 W/kg pada 50 Hz (ρ<sub>m</sub> = 7.650 kg/m<sup>3</sup>) setara dengan P<sub>v</sub> = 7,65 kW/m<sup>3</sup>. Latihan: konversikan rugi inti amorf 0,25 W/kg (ρ<sub>m</sub> = 7.180 kg/m<sup>3</sup>) menjadi satuan kW/m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Nilai angka merupakan nilai representatif kelas bahan komersial (bervariasi tipis antar-pabrikan dan suhu uji).</p>
  <h4>Keterkaitan</h4><p>Menjadi kamus angka utama bagi studi kasus Bab 8–13 dan perbandingan TCO Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka 1,0 W/kg (baja silikon) secara langsung dengan angka 400 kW/m<sup>3</sup> (ferit) tanpa menyamakan satuan massa atau volume.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rangkaian Magnetik, Reluktansi, dan Peran Celah Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analogi hukum Ohm magnetik untuk memahami pengaruh panjang lintasan, sambungan inti, dan celah udara terhadap permeabilitas efektif.</p>
  <details>
  <summary><h3>A. Hukum Hopkinson dan Reluktansi Rangkaian Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan antara gaya gerak magnetik (MMF), fluks Φ, dan reluktansi inti ℛ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus eksitasi yang diperlukan untuk membangkitkan kerapatan fluks tertentu pada inti toroidal.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 2. | Analogi rangkaian listrik (V ↔ ℱ = NI, I ↔ Φ, R ↔ ℛ); rumus reluktansi ℛ = l<sub>e</sub>/(μ<sub>0</sub> μ<sub>r</sub> A<sub>e</sub>); pemanfaatan panjang lintasan efektif l<sub>e</sub> untuk mengurangi arus magnetisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ℱ = NI gaya gerak magnetik (A-t atau A); Φ = B A<sub>e</sub> fluks (Wb); ℛ reluktansi (A/Wb atau H<sup>−1</sup>); l<sub>e</sub> panjang lintasan magnetik efektif (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan hukum Hopkinson ℱ = N I = Φ ℛ = B l<sub>e</sub> / (μ<sub>0</sub> μ<sub>r</sub>). Arus magnetisasi puncak menjadi I<sub>m</sub> = B l<sub>e</sub> / (μ<sub>0</sub> μ<sub>r</sub> N).</p>
  <h4>Contoh &amp; latihan</h4><p>Inti toroidal dengan l<sub>e</sub> = 0,20 m, A<sub>e</sub> = 4,0 × 10<sup>−4</sup> m<sup>2</sup>, dan μ<sub>r</sub> = 2.000 memiliki reluktansi ℛ = 0,20 / (4π × 10<sup>−7</sup> × 2.000 × 4,0 × 10<sup>−4</sup>) ≈ 198.944 A/Wb. Untuk menghasilkan B = 1,0 T (Φ = 4,0 × 10<sup>−4</sup> Wb) dengan N = 100 lilitan, diperlukan arus I<sub>m</sub> ≈ 0,796 A. Latihan: hitung ulang ℛ dan I<sub>m</sub> jika inti diganti nanokristalin dengan μ<sub>r</sub> = 20.000.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan satu dimensi mengasumsikan fluks seragam dan mengabaikan efek pinggiran (fringing) di sudut inti.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan dampak celah udara pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti berbentuk E–I tertutup tidak memiliki reluktansi tambahan pada permukaan sambungan; celah mikroskopis tetap menurunkan μ<sub>e</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Celah Udara (Air Gap) terhadap Permeabilitas Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana celah udara sangat tipis dapat mendominasi reluktansi total seluruh inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung permeabilitas efektif μ<sub>e</sub> inti bercelah udara dari panjang lintasan l<sub>e</sub>, tebal celah l<sub>g</sub>, dan μ<sub>r</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 3 & Bab 8. | Reluktansi seri ℛ<sub>tot</sub> = ℛ<sub>inti</sub> + ℛ<sub>celah</sub>; mengapa celah 1 mm pada inti μ<sub>r</sub> = 2.000 setara dengan menambah panjang lintasan besi sejauh 2 meter; penurunan permeabilitas efektif μ<sub>e</sub> = μ<sub>r</sub> / (1 + μ<sub>r</sub> l<sub>g</sub>/l<sub>e</sub>).</p>
  <h4>Definisi &amp; notasi</h4><p>l<sub>g</sub> panjang celah udara total (m); l<sub>e</sub> panjang lintasan inti (m); μ<sub>e</sub> permeabilitas relatif efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio reluktansi ℛ<sub>celah</sub>/ℛ<sub>inti</sub> = μ<sub>r</sub> (l<sub>g</sub>/l<sub>e</sub>), lalu hitung permeabilitas efektif μ<sub>e</sub> = μ<sub>r</sub> / (1 + μ<sub>r</sub> l<sub>g</sub>/l<sub>e</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk inti l<sub>e</sub> = 0,20 m, μ<sub>r</sub> = 2.000, dan celah udara kecil l<sub>g</sub> = 1,0 mm (0,001 m): ℛ<sub>celah</sub> = 0,001 / (4π × 10<sup>−7</sup> × 4,0 × 10<sup>−4</sup>) ≈ 1.989.437 A/Wb, tepat 10,0 kali lebih besar dari ℛ<sub>inti</sub> (198.944 A/Wb). Permeabilitas efektifnya anjlok dari 2.000 menjadi μ<sub>e</sub> = 2.000 / 11 ≈ 181,8. Latihan: hitung panjang celah udara l<sub>g</sub> yang membuat μ<sub>e</sub> tepat separuh dari μ<sub>r</sub>.</p>
  <h4>Batas Cakupan</h4><p>Efek pelepasan fluks pinggir (fringing factor) pada celah udara besar dibahas pada buku desain induktor (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa kualitas perakitan inti (toroid tanpa celah vs inti tumpuk E–I) sangat memengaruhi keunggulan bahan ber-μ<sub>r</sub> tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti dengan celah udara kecil memiliki permeabilitas efektif mendekati bahan murni; justru 90% reluktansi dapat terkonsentrasi di celah 1 mm.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Celah Udara Tidak Selalu Buruk: Linearisasi dan Penyimpanan Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran fisika celah udara pada transformator flyback dan induktor DC meski tidak diinginkan pada transformator daya murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi magnetik yang tersimpan di dalam celah udara versus di dalam bahan inti.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 8. | Perbandingan kerapatan energi magnetik u<sub>B</sub> = B<sup>2</sup>/(2μ<sub>0</sub> μ<sub>r</sub>) di inti vs B<sup>2</sup>/(2μ<sub>0</sub>) di udara; mengapa transformator daya murni (forward/distribusi) menghindari celah udara sedangkan induktor/flyback sengaja memakai celah untuk menyimpan energi tanpa saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>u<sub>B</sub> kerapatan energi magnetik (J/m<sup>3</sup>); E<sub>g</sub> energi di celah udara (J); E<sub>c</sub> energi di dalam inti (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio energi yang tersimpan di celah udara terhadap inti untuk fluks seri yang sama adalah E<sub>g</sub>/E<sub>c</sub> = μ<sub>r</sub> (l<sub>g</sub>/l<sub>e</sub>) = ℛ<sub>celah</sub>/ℛ<sub>inti</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inti B = 0,30 T dengan A<sub>e</sub> = 4,0 cm<sup>2</sup>, l<sub>e</sub> = 0,20 m, l<sub>g</sub> = 1,0 mm, dan μ<sub>r</sub> = 2.000: energi di celah udara E<sub>g</sub> = (0,30<sup>2</sup> / (2 × 4π × 10<sup>−7</sup>)) × (4 × 10<sup>−4</sup> × 10<sup>−3</sup>) ≈ 14,32 mJ, sedangkan energi di seluruh badan inti besi hanya 1,43 mJ (10× lebih kecil). Latihan: hitung arus DC maksimum yang dapat disimpan sebelum B mencapai 0,30 T untuk N = 50 lilitan.</p>
  <h4>Batas Cakupan</h4><p>Desain induktor daya bercelah dan inti serbuk terdistribusi (MPP/Sendust) tidak diperdalam dalam studi kasus transformator ini.</p>
  <h4>Keterkaitan</h4><p>Memberi nuansa pemisahan penting antara transformator transfer-energi langsung dan induktor penyimpan-energi (relevan pada Bab 15C).</p>
  <h4>Kesalahan umum</h4><p>Mengira energi pada induktor bercelah tersimpan di dalam logam feritnya; sebagian besar energi justru tersimpan di ruang udara celah tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Induktansi Magnetisasi L<sub>m</sub> dan Reaktansi Tanpa Beban</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri inti dan reluktansi langsung dengan induktansi magnetisasi sisi primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung induktansi L<sub>m</sub> = N<sup>2</sup>/ℛ dan arus tanpa beban I<sub>m</sub> pada transformator ideal.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 2 & Bab 12. | Definisi induktansi L<sub>m</sub> = N<sup>2</sup>/ℛ = μ<sub>0</sub> μ<sub>e</sub> N<sup>2</sup> A<sub>e</sub>/l<sub>e</sub>; arti fisik arus magnetisasi reaktif I<sub>m</sub> = V<sub>rms</sub>/(2π f L<sub>m</sub>) yang harus tetap kecil agar tidak memboroskan rugi tembaga I<sup>2</sup>R.</p>
  <h4>Definisi &amp; notasi</h4><p>L<sub>m</sub> induktansi magnetisasi (H); X<sub>m</sub> = 2πfL<sub>m</sub> reaktansi magnetisasi (Ω); I<sub>m</sub> arus magnetisasi rms (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung L<sub>m</sub> = N<sup>2</sup>/ℛ, kemudian tentukan arus tanpa beban reaktif I<sub>m</sub> = V<sub>rms</sub> / (2π f L<sub>m</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 200 lilitan pada inti bereluktansi ℛ = 198.944 A/Wb, diperoleh L<sub>m</sub> = 200<sup>2</sup> / 198.944 ≈ 0,201 H. Pada tegangan 230 V dan frekuensi 50 Hz, reaktansinya X<sub>m</sub> = 2π × 50 × 0,201 ≈ 63,16 Ω sehingga arus magnetisasi I<sub>m</sub> ≈ 3,64 A. Latihan: hitung penurunan I<sub>m</sub> jika inti diganti bahan ber-μ<sub>r</sub> 10 kali lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Model rangkaian ekivalen penuh (induktansi bocor L<sub>l</sub>, kapasitansi parasitik) dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa pemilihan bahan ber-μ<sub>r</sub> tinggi sangat berguna mengurangi arus eksitasi pada transformator arus (CT) dan distribusi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arus tanpa beban total I<sub>0</sub> dengan arus magnetisasi reaktif I<sub>m</sub>; nyatanya I<sub>0</sub> juga memuat komponen aktif penyuplai rugi inti I<sub>c</sub>.</p>
  </details>
  <details>
  <summary><h3>E. Geometri Inti Standar: Toroid, E–I, C-Core, dan Planar</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bagaimana bentuk fisik inti memengaruhi ketersediaan bahan, celah efektif, dan kemudahan gulung kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan geometri inti terbaik untuk masing-masing keluarga bahan (GOES, amorf, ferit, nanokristalin).</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 3. | Toroid tanpa celah (memaksimalkan μ<sub>r</sub> nanokristalin &amp; amorf, namun sulit digulung); inti tumpuk E–I (standar baja silikon laminasi 50/60 Hz); inti C-core / wound core (pita amorf untuk transformator distribusi); inti E/PQ/RM dan planar (cetakan sinter ferit 100 kHz).</p>
  <h4>Definisi &amp; notasi</h4><p>Toroid (cincin tertutup); E–I laminasi; C-core pita gulung; Planar ferrite.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan sifat mekanis bahan dengan bentuk: bahan pita sangat tipis (amorf/nano) → digulung menjadi toroid atau C-core; baja lembaran → dipotong E–I atau wound core; keramik getas (ferit) → dicetak &amp; disinter ke E/PQ/RM/planar.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh, inti toroid nanokristalin ber-μ<sub>r</sub> = 30.000 harus dipakai tanpa memotong inti; pemotongan untuk memasukkan belitan menjadi dua C-core dengan celah efektif 0,05 mm saja pada l<sub>e</sub> = 0,20 m langsung memangkas μ<sub>e</sub> menjadi 30.000 / (1 + 30.000 × 0,00005/0,20) ≈ 3.529 (turun hampir 9 kali lipat). Latihan: hitung μ<sub>e</sub> untuk GOES (μ<sub>r</sub> = 2.000) dengan celah sambungan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Teknologi cetak injeksi serbuk magnetik dan proses anil medan magnet tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka makroskopik Bab 1–4 sebelum memasuki inti pemodelan rugi daya pada Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bentuk inti tersedia untuk setiap bahan; baja silikon tidak umum dicetak jadi inti E sinter, dan ferit tidak tersedia dalam bentuk gulungan pita lentur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rugi Histeresis dan Hukum Empiris Steinmetz</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rugi energi akibat pembalikan domain magnetik yang tak reversibel serta penerapan hukum empiris Steinmetz untuk skala frekuensi dan fluks.</p>
  <details>
  <summary><h3>A. Asal Fisis Rugi Histeresis sebagai Luas Loop B–H</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konversi energi medan menjadi panas tiap kali inti menyelesaikan satu siklus magnetisasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya rugi histeresis dari data luas loop B–H dan frekuensi operasi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Steinmetz, C. P. (1892), Trans. AIEE 9, 3–64; Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 9. | Kerja magnetisasi per satuan volume ∫ H dB; ketidakterbalikan gerak dinding domain yang menghasilkan loop tertutup pada siklus penuh; ketergantungan linear daya rugi histeresis terhadap frekuensi P<sub>h</sub> = f ∮ H dB.</p>
  <h4>Definisi &amp; notasi</h4><p>w<sub>h</sub> = ∮ H dB energi rugi per siklus per volume (J/m<sup>3</sup>); P<sub>h</sub> = f w<sub>h</sub> daya rugi histeresis per volume (W/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika luas loop terukur w<sub>h</sub> diketahui dalam J/m<sup>3</sup>, kalikan langsung dengan frekuensi f (Hz) untuk memperoleh rapat daya panas P<sub>h</sub> = f w<sub>h</sub> (W/m<sup>3</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sampel baja silikon memiliki luas loop kuasi-statis w<sub>h</sub> = 95 J/m<sup>3</sup> pada B<sub>m</sub> = 1,50 T. Pada 50 Hz, rugi histeresisnya P<sub>h</sub> = 50 × 95 = 4.750 W/m<sup>3</sup> (atau 4.750 / 7.650 ≈ 0,621 W/kg). Pada 60 Hz, naik menjadi 60 × 95 = 5.700 W/m<sup>3</sup> (0,745 W/kg). Latihan: hitung energi panas total selama 1 jam pada volume inti 0,02 m<sup>3</sup> yang bekerja di 50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Dinamika kuantum spin dan energi tukar domain dibahas di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis sebelum perumusan hukum empiris pangkat Steinmetz pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi histeresis berbanding lurus dengan f<sup>2</sup>; hanya daya arus eddy klasik yang sebanding f<sup>2</sup>, sedangkan rugi histeresis murni sebanding linear f<sup>1</sup>.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Empiris Steinmetz Klasik (Eksponen 1,6) dan Bentuk Umum</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perumusan historis Steinmetz 1892 dan bentuk modern persamaan Steinmetz (SE) untuk berbagai bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan Steinmetz P<sub>v</sub> = k f<sup>α</sup> B<sub>m</sub><sup>β</sup> untuk memprediksi rugi inti dari satu titik referensi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Steinmetz, C. P. (1892), Trans. AIEE 9, 3–64; McLyman, C. W. T. (2011), CRC Press, Bab 2. | Eksponen klasik Steinmetz 1892 untuk histeresis besi (w<sub>h</sub> = η B<sub>m</sub><sup>1,6</sup>); generalisasi modern P<sub>v</sub> = k f<sup>α</sup> B<sub>m</sub><sup>β</sup> yang merangkum rugi total; nilai tipikal α (1,2–1,8 untuk ferit/GOES) dan β (1,6–2,7).</p>
  <h4>Definisi &amp; notasi</h4><p>k koefisien Steinmetz bahan; α eksponen frekuensi; β eksponen fluks puncak; P<sub>v</sub> rapat daya rugi (W/m<sup>3</sup> atau kW/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk rasio tanpa harus mengingat satuan rumit konstanta k: P<sub>v2</sub> / P<sub>v1</sub> = (f<sub>2</sub>/f<sub>1</sub>)<sup>α</sup> (B<sub>m2</sub>/B<sub>m1</sub>)<sup>β</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti baja silikon memiliki rugi 1,00 W/kg pada 50 Hz dan 1,50 T. Jika diasumsikan α = 1,60 dan β = 2,00, menaikkan frekuensi ke 60 Hz pada B<sub>m</sub> tetap menghasilkan P<sub>2</sub> = 1,00 × (60/50)<sup>1,60</sup> ≈ 1,339 W/kg (+33,9%). Latihan: hitung rugi yang terjadi pada 50 Hz jika B<sub>m</sub> diturunkan dari 1,50 T menjadi 1,20 T (β = 2,00).</p>
  <h4>Batas Cakupan</h4><p>Parameter k, α, β hanya valid di rentang sempit f, B<sub>m</sub>, dan suhu T tempat pencocokan kurva dilakukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat kalkulasi cepat pada perbandingan 50/60 Hz (Bab 12) dan 100 kHz (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memakai eksponen klasik 1,6 mentah-mentah untuk memprediksi ferit modern pada 100 kHz; nilai β ferit daya umumnya 2,3–2,7.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas Kuat terhadap Fluks Puncak B<sub>m</sub></h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menurunkan B<sub>m</sub> sedikit saja dapat memangkas rugi inti secara drastis karena eksponen β yang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya rugi inti akibat penurunan B<sub>m</sub> sebesar 20–50% pada bahan ferit ber-β tinggi.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 5. | Konsekuensi eksponen β = 2,4–2,6 pada ferit MnZn daya (N87/3C90); trade-off termal versus ukuran inti (menambah lilitan N untuk menekan B<sub>m</sub> memangkas rugi inti tetapi menaikkan rugi tembaga).</p>
  <h4>Definisi &amp; notasi</h4><p>β eksponen kerapatan fluks Steinmetz; faktor penghematan P<sub>2</sub>/P<sub>1</sub> = (B<sub>m2</sub>/B<sub>m1</sub>)<sup>β</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio perubahan rugi ΔP<sub>v</sub>/P<sub>v</sub> = (B<sub>m2</sub>/B<sub>m1</sub>)<sup>β</sup> − 1 untuk perubahan fluks puncak pada frekuensi tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ferit MnZn kelas N87 (β = 2,4) yang memiliki P<sub>v</sub> = 400,0 kW/m<sup>3</sup> pada 100 kHz dan 200 mT, menurunkan fluks operasi menjadi setengahnya (100 mT) memangkas rugi menjadi P<sub>v</sub> = 400,0 × (0,1/0,2)<sup>2,4</sup> ≈ 75,8 kW/m<sup>3</sup> (turun 81,1%). Latihan: hitung besar P<sub>v</sub> jika B<sub>m</sub> diturunkan dari 200 mT ke 150 mT dengan β = 2,4.</p>
  <h4>Batas Cakupan</h4><p>Batas rugi tembaga optimum (saat P<sub>inti</sub> ≈ P<sub>cu</sub>) berada di ranah optimasi desain transformator Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa transformator 100 kHz selalu dioperasikan jauh di bawah B<sub>s</sub> (0,1–0,2 T dibanding B<sub>s</sub> ≈ 0,45 T).</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas B<sub>op</sub> pada 100 kHz ditentukan oleh saturasi B<sub>s</sub>; sebenarnya pada frekuensi tinggi, batas B<sub>op</sub> ditentukan oleh panas rugi inti.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Persamaan Steinmetz untuk Gelombang Non-Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa persamaan Steinmetz klasik meleset pada konverter PWM gelombang persegi dan memperkenalkan konsep iGSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali syarat validitas SE klasik dan prinsip dasar *improved Generalized Steinmetz Equation* (iGSE).</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630; McLyman, C. W. T. (2011), CRC Press, Bab 2. | Masalah SE klasik: hanya terkalibrasi untuk eksitasi sinusoidal murni; penyimpangan saat duty cycle D ≠ 0,5 (gelombang trapesium/segitiga/PWM dengan dB/dt tinggi); gagasan iGSE yang mengintegralkan |dB/dt|<sup>α</sup> sepanjang satu periode T.</p>
  <h4>Definisi &amp; notasi</h4><p>SE (Steinmetz Equation); iGSE (improved Generalized Steinmetz Equation); dB/dt laju perubahan fluks sesaat (T/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan SE klasik hanya untuk gelombang sinus (dan aproksimasi awal gelombang persegi 50%). Untuk duty cycle ekstrem D &lt; 0,25 atau fluks bercampur bias DC, tandai bahwa koreksi iGSE wajib digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada duty cycle D = 0,20 dengan tegangan tetap dan B<sub>m</sub> puncak sama, laju perubahan fluks naik sebesar 0,5/0,2 = 2,5 kali dibanding gelombang simetris D = 0,50. Jika α ≈ 1,5, faktor lonjakan rugi sesaat dapat meningkat secara signifikan meski frekuensi dasarnya tetap 100 kHz. Latihan: sebutkan dua bentuk gelombang di konverter daya switching yang tidak akurat bila dihitung dengan SE klasik.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh konstanta integral k<sub>i</sub> dalam algoritma iGSE tidak dihitung detail; dirujuk sebagai pengayaan literatur.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman eksitasi gelombang persegi dari Bab 2E dan mengawali analisis rugi switching Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan grafik rugi sinus katalog langsung pada konverter flyback duty-cycle rendah tanpa koreksi bentuk gelombang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Faktor Fisik Penentu Rugi Histeresis Terendah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rugi histeresis bawaan keempat keluarga bahan dari sisi struktur kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa struktur amorf dan nanokristalin memiliki rugi histeresis jauh lebih rendah dibanding baja silikon konvensional.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; Jiles, D. (2015), CRC Press, Bab 12. | Peran anisotropi magnetokristalin K<sub>1</sub> dan cacat kisi terhadap hambatan dinding domain; mengapa penghilangan batas butir (amorf) atau perataan anisotropi butir skala nanometer (nanokristalin) menekan H<sub>c</sub> ke orde 1–4 A/m.</p>
  <h4>Definisi &amp; notasi</h4><p>K<sub>1</sub> konstanta anisotropi magnetokristalin (J/m<sup>3</sup>); λ<sub>s</sub> magnetostriksi saturasi (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan bahan menurut kecenderungan koersivitas H<sub>c</sub> rendah untuk daya 50 Hz–10 kHz: nanokristalin (~0,5–2 A/m) &lt; logam amorf (~2–5 A/m) &lt; baja silikon GOES (~6–25 A/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika energi histeresis berbanding lurus dengan H<sub>c</sub> pada B<sub>m</sub> = 1,2 T, penurunan H<sub>c</sub> dari 15 A/m (GOES tipikal) menjadi 3 A/m (logam amorf) memangkas komponen rugi histeresis sebesar faktor 15/3 = 5,0 kali (turun 80%). Latihan: hitung rasio penghematan daya histeresis apabila inti memakai nanokristalin ber-H<sub>c</sub> = 1,0 A/m dibanding GOES ber-H<sub>c</sub> = 15 A/m.</p>
  <h4>Batas Cakupan</h4><p>Teori random anisotropy model Herzer pada nanokristalin diringkas kualitatif saja (detail fisika di Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menutup bab rugi histeresis dan menjadi pasangan bagi bab rugi arus eddy klasik pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja silikon GOES bebas rugi histeresis karena butirnya terarah; teksturnya hanya memudahkan magnetisasi pada satu sumbu gulung (rolling direction).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Arus Eddy Klasik, Laminasi, dan Kedalaman Kulit (Skin Depth)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus arus eddy klasik pada pelat/pita inti, mengapa ketebalan laminasi adalah senjata utama menekan rugi f kuadrat, dan efek pelisutan medan pada frekuensi tinggi.</p>
  <details>
  <summary><h3>A. Mekanisme Arus Eddy di Dalam Inti Konduktif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hukum Faraday–Lenz di dalam volume inti logam yang membangkitkan arus pusar pemanas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar rugi arus eddy klasik per volume dan per massa pada inti pelat tipis.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630. | Fluks bolak-balik dB/dt menginduksi medan listrik melingkar E di dalam inti logam; arus pusar J = E/ρ menimbulkan rugi Joule P = ρ J<sup>2</sup>; penurunan rumus pelat tipis (asumsi ketebalan d ≪ δ): P<sub>e</sub> = (π<sup>2</sup> d<sup>2</sup> f<sup>2</sup> B<sub>m</sub><sup>2</sup>) / (6 ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>d ketebalan satu lembaran laminasi/pita (m); f frekuensi (Hz); B<sub>m</sub> kerapatan fluks puncak (T); ρ resistivitas (Ω·m); P<sub>e</sub> rugi arus eddy klasik (W/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan P<sub>e</sub> = (π<sup>2</sup> d<sup>2</sup> f<sup>2</sup> B<sub>m</sub><sup>2</sup>) / (6 ρ) untuk fluks sinusoidal sejajar bidang pelat dengan penetrasi penuh (d ≪ δ). Bagi dengan massa jenis ρ<sub>m</sub> untuk memperoleh W/kg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk baja silikon GOES (ρ = 5,0 × 10<sup>−7</sup> Ω·m, ρ<sub>m</sub> = 7.650 kg/m<sup>3</sup>) pada 50 Hz dan 1,50 T: dengan ketebalan d = 0,50 mm, P<sub>e</sub> = 4.626,4 W/m<sup>3</sup> (0,605 W/kg); sedangkan dengan d = 0,23 mm, P<sub>e</sub> turun menjadi 978,9 W/m<sup>3</sup> (0,128 W/kg) — turun 4,73 kali. Latihan: hitung P<sub>e</sub> (W/kg) untuk d = 0,35 mm dan d = 0,27 mm pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Rumus tidak valid apabila d mendekati atau melampaui kedalaman kulit δ (efek perisai fluks diulas pada subbab C).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis utama pemilihan ketebalan laminasi baja silikon (Bab 8) dan pita amorf (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai ketebalan total tumpukan inti sebagai d dalam rumus; yang dipakai adalah ketebalan satu lembar laminasi yang terisolasi.</p>
  </details>
  <details>
  <summary><h3>B. Efek Ketebalan Laminasi: Skala Kuadratik d<sup>2</sup></h3></summary>
  <p><strong>Catatan:</strong> Menekankan keunggulan memotong inti logam menjadi lembaran atau pita sangat tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio pengurangan rugi eddy klasik akibat penipisan laminasi tanpa mengubah bahan maupun volume total.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Alasan fisika mengapa membagi balok tebal D menjadi N lembar tipis d = D/N memangkas rugi eddy sebesar faktor N<sup>2</sup> (karena luas loop arus menyusut sekaligus hambatan lintasan naik); konsekuensi praktis pada biaya produksi dan faktor tumpukan k<sub>s</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>N jumlah lembaran terisolasi; d = D/N tebal per lembar (m); k<sub>s</sub> faktor tumpukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dua bahan identik diuji pada f dan B<sub>m</sub> yang sama, rasio rugi eddy klasik memenuhi P<sub>e2</sub>/P<sub>e1</sub> = (d<sub>2</sub>/d<sub>1</sub>)<sup>2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Membelah inti logam setebal 1,0 mm menjadi 40 lembar pita amorf setebal 25 μm (dengan asumsi resistivitas sama) menurunkan rugi arus eddy klasik sebesar 40<sup>2</sup> = 1.600 kali lipat. Untuk pita amorf Metglas (d = 25 μm, ρ = 1,3 × 10<sup>−6</sup> Ω·m, ρ<sub>m</sub> = 7.180 kg/m<sup>3</sup>) pada 50 Hz dan 1,30 T, P<sub>e</sub> klasik hanya ≈ 0,0005 W/kg. Latihan: hitung P<sub>e</sub> pita amorf tersebut jika frekuensi dinaikkan ke 100 kHz pada B<sub>m</sub> = 0,20 T.</p>
  <h4>Batas Cakupan</h4><p>Rugi akibat korsleting antar-laminasi (burr saat pemotongan stamping) tidak dimodelkan secara analitik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tuntas mengapa pita amorf 25 μm dan nanokristalin 20 μm dibuat ultra-tipis melalui pendinginan cepat (melt spinning).</p>
  <h4>Kesalahan umum</h4><p>Mengira membagi inti menjadi dua lembar saja hanya mengurangi rugi arus eddy setengahnya; karena sebanding d<sup>2</sup>, membagi dua memangkas rugi menjadi seperempatnya (turun 75%).</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman Kulit (Skin Depth δ) pada Bahan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fluks magnetik gagal menembus bagian tengah inti ketika frekuensi meningkat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman kulit δ pada 50 Hz dan 100 kHz untuk keempat keluarga bahan inti.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 4 & Bab 12. | Definisi kedalaman kulit elektromagnetik δ = √(ρ / (π f μ<sub>0</sub> μ<sub>r</sub>)); mengapa permeabilitas tinggi μ<sub>r</sub> pada logam magnetik memperpendek δ secara dramatis dibanding tembaga; konsekuensi ketika d &gt; 2δ (inti bagian dalam menjadi beban mati tanpa membawa fluks).</p>
  <h4>Definisi &amp; notasi</h4><p>δ kedalaman kulit (m atau mm); ρ resistivitas (Ω·m); f frekuensi (Hz); μ<sub>r</sub> permeabilitas relatif efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ = √(ρ / (π f μ<sub>0</sub> μ<sub>r</sub>)). Bandingkan δ terhadap setengah ketebalan lembar d/2 untuk memverifikasi apakah fluks menembus penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 Hz: GOES (ρ = 5×10<sup>−7</sup>, μ<sub>r</sub> = 2.000) → δ = 1,125 mm; Amorf (1,3×10<sup>−6</sup>, 10.000) → δ = 0,812 mm; Nano (1,2×10<sup>−6</sup>, 30.000) → δ = 0,450 mm; Ferit MnZn (1,0, 2.000) → δ = 1.591,5 mm. Pada 100 kHz: GOES → 0,0252 mm (25,2 μm); Amorf → 0,0181 mm (18,1 μm); Nano → 0,0101 mm (10,1 μm); sedangkan Ferit MnZn tetap sangat tebal di 35,59 mm. Latihan: hitung δ bagi GOES pada 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai μ<sub>r</sub> bersifat non-linear sehingga δ dihitung sebagai estimasi orde besar menggunakan nilai μ<sub>r</sub> efektif kerja.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti fisika langsung mengapa balok baja silikon tidak bisa bekerja pada 100 kHz bahkan selain alasan rugi panas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan μ<sub>r</sub> = 1 saat menghitung kedalaman kulit bahan feromagnetik; permeabilitas besar memperkecil δ sebesar faktor √μ<sub>r</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Ledakan Rugi Arus Eddy pada 100 kHz: Pita Logam versus Ferit</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung mengapa ferit padat tetap mengungguli pita logam tipis pada rugi eddy klasik di 100 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung P<sub>e</sub> klasik pada 100 kHz dan 0,20 T untuk pita amorf 25 μm dibanding pelat ferit MnZn 10 mm.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Persaingan antara menipiskan ketebalan d (strategi logam) vs memperbesar resistivitas ρ (strategi keramik ferit); hasil hitung bahwa bahkan pada ketebalan 10 mm, ferit memiliki rugi eddy klasik lebih rendah dari pita amorf 25 μm di 100 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>d ketebalan efektif penampang fluks (m); ρ resistivitas (Ω·m); P<sub>e</sub> (W/kg atau kW/m<sup>3</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio angka kelayakan d<sup>2</sup>/ρ untuk dua bahan: semakin kecil d<sup>2</sup>/ρ, semakin rendah rugi eddy klasiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 kHz dan B<sub>m</sub> = 0,20 T: pita amorf (d = 25 μm, ρ = 1,3×10<sup>−6</sup> Ω·m, ρ<sub>m</sub> = 7.180 kg/m<sup>3</sup>) mengalami P<sub>e</sub> = 316,3 kW/m<sup>3</sup> (44,06 W/kg). Sementara inti ferit MnZn tebal d = 10 mm (ρ = 2,0 Ω·m, ρ<sub>m</sub> = 4.800 kg/m<sup>3</sup>) hanya mengalami P<sub>e</sub> = 32,9 kW/m<sup>3</sup> (6,85 W/kg) — 6,4× lebih rendah per kg. Latihan: hitung ketebalan maksimum pita logam (ρ = 1,3×10<sup>−6</sup> Ω·m) agar P<sub>e</sub>-nya setara dengan ferit MnZn d = 10 mm.</p>
  <h4>Batas Cakupan</h4><p>Pada pita sangat tipis mendekati δ (misalnya 25 μm di 100 kHz), distribusi medan mulai tidak seragam sehingga rumus d ≪ δ dipakai sebagai batas atas orde besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuat untuk studi kasus switching 100 kHz di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena pita amorf sangat tipis (25 μm), rugi arus eddy-nya otomatis lebih rendah daripada ferit tebal 10 mm pada 100 kHz.</p>
  </details>
  <details>
  <summary><h3>E. Efek Geometri Penampang: Pelat Datar versus Kawat Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa faktor pembagi geometris dalam rumus rugi eddy klasik berubah untuk bentuk inti bulat (kawat/serbuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konstanta pembagi pelat tipis (6) dari silinder padat (16) dan bola serbuk (20).</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630. | Perbandingan rumus eddy klasik pelat d: π<sup>2</sup> d<sup>2</sup> f<sup>2</sup> B<sub>m</sub><sup>2</sup>/(6ρ); silinder diameter D: π<sup>2</sup> D<sup>2</sup> f<sup>2</sup> B<sub>m</sub><sup>2</sup>/(16ρ); serta bola diameter D (inti serbuk besi): π<sup>2</sup> D<sup>2</sup> f<sup>2</sup> B<sub>m</sub><sup>2</sup>/(20ρ).</p>
  <h4>Definisi &amp; notasi</h4><p>d tebal pelat (m); D diameter silinder atau partikel bola (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih konstanta geometris yang sesuai (6 pelat, 16 silinder, 20 bola) sebelum menghitung P<sub>e</sub> untuk perbandingan inti laminasi vs serbuk magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk partikel bola serbuk besi berdiameter D = 50 μm (ρ = 1,0 × 10<sup>−7</sup> Ω·m) pada 100 kHz dan 0,10 T, diperoleh P<sub>e</sub> = (π<sup>2</sup> × (50×10<sup>−6</sup>)<sup>2</sup> × 10<sup>10</sup> × 0,01) / (20 × 10<sup>−7</sup>) ≈ 1.233,7 kW/m<sup>3</sup>. Latihan: hitung ulang jika ukuran partikel diperkecil menjadi D = 10 μm.</p>
  <h4>Batas Cakupan</h4><p>Inti serbuk besi dan komposit magnetik lunak (SMC) hanya dibahas sepintas sebagai pembanding geometris.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pemahaman rumus arus eddy klasik sebelum memasuki pemodelan tiga komponen Bertotti pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta pembagi 6 (pelat datar) untuk memprediksi rugi inti serbuk bulat atau kawat melingkar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemisahan Rugi Inti Bertotti: Histeresis, Eddy Klasik, dan Rugi Anomali</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan teori pemisahan daya rugi tiga suku Giorgio Bertotti (1988) yang menjelaskan mengapa rugi terukur selalu melampaui jumlah histeresis ditambah eddy klasik.</p>
  <details>
  <summary><h3>A. Persamaan Tiga Suku Bertotti: P<sub>tot</sub> = P<sub>h</sub> + P<sub>c</sub> + P<sub>e</sub></h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dekomposisi modern rugi daya per siklus pada bahan feromagnetik lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi persen masing-masing komponen (histeresis, eddy klasik, excess/anomali) dari data uji multi-frekuensi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630. | Penulisan standar Bertotti: P<sub>tot</sub>/f = w<sub>h</sub> + k<sub>c</sub> f + k<sub>e</sub> √f; kaitan daya total P<sub>tot</sub> = k<sub>h</sub> f B<sub>m</sub><sup>β</sup> + k<sub>c</sub> f<sup>2</sup> B<sub>m</sub><sup>2</sup> + k<sub>e</sub> f<sup>1,5</sup> B<sub>m</sub><sup>1,5</sup>; makna fisik suku ketiga (rugi berlebih/anomali).</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>h</sub> rugi histeresis (∝ f); P<sub>c</sub> rugi arus eddy klasik (∝ f<sup>2</sup>); P<sub>e</sub> atau P<sub>exc</sub> rugi excess/anomali (∝ f<sup>1,5</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi daya rugi total dengan frekuensi menjadi energi per siklus: w<sub>tot</sub>(f) = P<sub>tot</sub>/f = w<sub>h</sub> + c<sub>1</sub> f + c<sub>2</sub> √f. Pada grafik w<sub>tot</sub>/f terhadap f, perpotongan sumbu y (f → 0) memberi rugi histeresis kuasi-statis w<sub>h</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sampel baja silikon diuji pada B<sub>m</sub> = 1,50 T menghasilkan w<sub>h</sub> = 12,0 mJ/kg, k<sub>c</sub> = 0,040 mJ·s/kg, dan k<sub>e</sub> = 0,80 mJ·s<sup>1/2</sup>/kg. Pada f = 50 Hz: P<sub>h</sub> = 0,600 W/kg, P<sub>c</sub> = 0,100 W/kg, dan P<sub>exc</sub> = 0,80 × 50<sup>1,5</sup> / 1.000 ≈ 0,283 W/kg → P<sub>tot</sub> = 0,983 W/kg (porsi anomali mencapai 28,8%). Latihan: hitung P<sub>h</sub>, P<sub>c</sub>, dan P<sub>exc</sub> pada f = 200 Hz dan lihat komponen mana yang paling dominan.</p>
  <h4>Batas Cakupan</h4><p>Teori statistik objek magnetik aktif (n<sub>0</sub>, V<sub>0</sub>) Bertotti dibahas konseptual pada subbab B tanpa penurunan stokastik rumit.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 5 (histeresis) dan Bab 6 (eddy klasik) serta menjawab selisih besar antara teori klasik dan pengukuran IEC 60404-2 (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan seluruh selisih antara rugi terukur dan eddy klasik sebagai rugi histeresis; pada GOES modern, rugi anomali bisa mencapai 30–50% dari rugi total.</p>
  </details>
  <details>
  <summary><h3>B. Asal Fisis Rugi Anomali (Excess Loss) dari Gerak Dinding Domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa arus eddy mikroskopis di sekitar dinding domain bergerak menghasilkan rugi lebih besar dari asumsi fluks seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan ukuran domain magnetik besar pada GOES terhadap tingginya proporsi rugi anomali.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630; Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Kelemahan asumsi arus eddy klasik (mengira magnetisasi berubah seragam di seluruh penampang); kenyataannya perubahan fluks terkonsentrasi lokal pada dinding domain yang bergerak cepat; munculnya arus eddy lokal berskala d<sub>domain</sub> dan dependensi f<sup>1,5</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p>d<sub>dom</sub> lebar domain magnetik (m); G = 0,1356 konstanta tak berdimensi Bertotti; V<sub>0</sub> parameter statistik distribusi medan koersif lokal (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model statistik Bertotti, rugi berlebih memenuhi P<sub>exc</sub> = 8 √(σ G S V<sub>0</sub>) (B<sub>m</sub> f)<sup>1,5</sup>, di mana S = luas penampang laminasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lebar domain baja silikon GOES yang sangat besar (orde mm) diperhalus dengan teknik *laser scribing* sehingga jumlah dinding domain aktif meningkat, nilai V<sub>0</sub>/d<sub>dom</sub> berubah sehingga rugi anomali turun 10–15% pada 50 Hz. Sebagai contoh numerik, penurunan P<sub>exc</sub> sebesar 15% dari 0,30 W/kg memangkas rugi total dari 1,00 W/kg menjadi 0,955 W/kg. Latihan: jelaskan mengapa peningkatan resistivitas σ<sup>−1</sup> menurunkan baik P<sub>c</sub> maupun P<sub>exc</sub> namun dengan pangkat yang berbeda (σ vs √σ).</p>
  <h4>Batas Cakupan</h4><p>Teknologi laser domain refinement pada pabrik baja listrik dibahas ringkas pada Bab 8C.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan paradoks mengapa baja GOES dengan butir besar memiliki rugi histeresis sangat rendah namun proporsi rugi anomali relatif besar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi anomali adalah kesalahan eksperimen atau kebocoran fluks; ini adalah efek fisika riil akibat gerakan tak seragam dinding domain.</p>
  </details>
  <details>
  <summary><h3>C. Cara Menentukan Koefisien Bertotti dari Tiga Titik Uji</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur regresi aljabar sederhana untuk memisahkan koefisien w<sub>h</sub>, k<sub>c</sub>, dan k<sub>e</sub> dari pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem persamaan linear tiga variabel untuk mengidentifikasi parameter Bertotti dari tiga frekuensi uji.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630. | Transformasi variabel x = √f sehingga w<sub>tot</sub>/f = w<sub>h</sub> + k<sub>e</sub> x + k<sub>c</sub> x<sup>2</sup> menjadi persamaan kuadrat murni terhadap x; keuntungan uji minimal 4–5 frekuensi untuk mengurangi derau ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>x = √f (Hz<sup>1/2</sup>); w<sub>tot</sub>/f (J/m<sup>3</sup> atau J/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur rugi P<sub>tot</sub> pada B<sub>m</sub> tetap di tiga frekuensi berbeda (misalnya f = 25, 100, dan 225 Hz). Hitung y = P<sub>tot</sub>/f dan x = √f, lalu selesaikan sistem linear y<sub>i</sub> = w<sub>h</sub> + k<sub>e</sub> x<sub>i</sub> + k<sub>c</sub> x<sub>i</sub><sup>2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Data uji sampel baja silikon pada B<sub>m</sub> = 1,50 T: di 25 Hz (x=5) → y = 17,0 mJ/kg; di 100 Hz (x=10) → y = 24,0 mJ/kg; di 225 Hz (x=15) → y = 33,0 mJ/kg. Selisih pertama Δy = 7,0 dan 9,0; selisih kedua Δ<sup>2</sup>y = 2,0 = 2 k<sub>c</sub> (5<sup>2</sup>) → k<sub>c</sub> = 0,040 mJ·s/kg. Substitusi balik memberi k<sub>e</sub> = 0,80 mJ·s<sup>1/2</sup>/kg dan w<sub>h</sub> = 12,0 mJ/kg. Latihan: prediksi daya rugi total sampel tersebut pada f = 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pencocokan parameter di atas mengasumsikan nilai V<sub>0</sub> konstan pada rentang frekuensi yang diuji.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pengujian kerangka Epstein IEC 60404-2 pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan kurva langsung terhadap sumbu f secara linear (tanpa suku √f); metode garis lurus lama menghasilkan nilai intersep w<sub>h</sub> yang terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Porsi Rugi Sepanjang Spektrum Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan secara numerik bagaimana dominasi berpindah dari P<sub>h</sub> → P<sub>exc</sub> → P<sub>c</sub> saat frekuensi meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan frekuensi transisi ketika rugi arus eddy klasik mulai melampaui rugi histeresis.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988), IEEE Trans. Magn. 24(1), 621–630. | Frekuensi rendah (&lt; 60 Hz): histeresis mendominasi; frekuensi menengah (100–1.000 Hz): anomali dan eddy klasik tumbuh pesat; frekuensi tinggi (&gt; 10 kHz): eddy klasik mendominasi total pada inti logam.</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>t</sub> frekuensi persilangan (crossover) saat P<sub>c</sub>(f<sub>t</sub>) = P<sub>h</sub>(f<sub>t</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan k<sub>c</sub> f<sub>t</sub> = w<sub>h</sub> → f<sub>t</sub> = w<sub>h</sub> / k<sub>c</sub> untuk menemukan titik ketika rugi arus eddy klasik menyamai rugi histeresis.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari parameter subbab A (w<sub>h</sub> = 12,0 mJ/kg, k<sub>c</sub> = 0,040 mJ·s/kg), persilangan P<sub>c</sub> = P<sub>h</sub> terjadi di f<sub>t</sub> = 12,0 / 0,040 = 300 Hz. Pada 50 Hz, P<sub>h</sub> masih 6× lebih besar dari P<sub>c</sub>, namun pada 600 Hz, P<sub>c</sub> berbalik menjadi 2× lebih besar dari P<sub>h</sub>. Latihan: hitung frekuensi persilangan jika ketebalan laminasi dikurangi setengahnya (k<sub>c</sub> turun 4× menjadi 0,010).</p>
  <h4>Batas Cakupan</h4><p>Model tidak mencakup resonansi dinding domain dan rugi feromagnetik (FMR) pada orde MHz–GHz.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tajam mengapa strategi pengurangan rugi di 50 Hz (turunkan H<sub>c</sub>) berbeda dari strategi di 100 kHz (naikkan ρ dan tipiskan d).</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan ketebalan laminasi jauh di bawah 0,1 mm akan memangkas rugi inti 50 Hz hingga mendekati nol; pada 50 Hz, porsi terbesar masih histeresis.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Residu pada Ferit: Pengaruh Frekuensi MHz dan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dekomposisi rugi pada keramik ferit lunak terhadap baja logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sifat dominasi rugi histeresis pada ferit daya di bawah 100 kHz vs rugi eddy/residu di atas 500 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Pada ferit MnZn di bawah 100 kHz, resistivitas tinggi menekan P<sub>c</sub> sehingga rugi histeresis mendominasi; di atas 500 kHz–1 MHz, rugi arus eddy dan rugi residu (geseran fase resonansi dinding domain &amp; spin) meningkat pesat.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>res</sub> rugi residu pada ferit; f<sub>res</sub> batas frekuensi resonansi Snoek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva produk μ<sub>i</sub> × f (batas Snoek): untuk menaikkan batas frekuensi operasi ferit, pilih bahan dengan μ<sub>i</sub> lebih rendah (misalnya dari MnZn ke NiZn).</p>
  <h4>Contoh &amp; latihan</h4><p>Ferit MnZn dengan μ<sub>i</sub> = 2.500 memiliki rugi khas ≈ 400 kW/m<sup>3</sup> pada 100 kHz, 200 mT. Jika dipaksakan ke 500 kHz dengan B<sub>m</sub> tetap 200 mT (α ≈ 1,5), rugi melonjak faktor 5<sup>1,5</sup> ≈ 11,2 kali menjadi ≈ 4.472 kW/m<sup>3</sup> (berisiko *thermal runaway*). Latihan: hitung B<sub>m</sub> maksimum agar P<sub>v</sub> di 500 kHz tetap ≈ 400 kW/m<sup>3</sup> (β = 2,4).</p>
  <h4>Batas Cakupan</h4><p>Rugi ferit pada pita radio/RF di atas 10 MHz (induktor chip NiZn) tidak dianalisis rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan langsung menuju pembahasan mendalam masing-masing bahan inti pada Bab 8–11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ferit bebas rugi arus eddy dan panas di segala frekuensi; pada ratusan kilohertz hingga megahertz, rugi residu dan dielektrik melonjak tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Baja Silikon (GOES dan NOES): Tulang Punggung 50/60 Hz</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alasan penambahan silikon (~3% Si) pada baja listrik, perbedaan Grain-Oriented (GOES) vs Non-Oriented (NOES), serta spesifikasi ketebalan laminasi komersial.</p>
  <details>
  <summary><h3>A. Efek Metalurgi Penambahan 3% Silikon pada Besi Murni</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan elektromagnetik dan batas mekanis penambahan silikon pada baja listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan resistivitas dan penurunan rugi arus eddy akibat penambahan ~3% Si dibandingkan besi murni.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Empat manfaat silikon (3–3,5% berat): (1) menaikkan resistivitas ρ ~4–5× (dari ~10 ke ~50 × 10<sup>−8</sup> Ω·m); (2) menurunkan anisotropi magnetokristalin K<sub>1</sub>; (3) memangkas magnetostriksi λ<sub>s</sub>; (4) menghilangkan transformasi fasa α–γ sehingga anil suhu tinggi aman. Batas getas mekanis di atas 3,5–4% Si.</p>
  <h4>Definisi &amp; notasi</h4><p>wt% Si persentase massa silikon; ρ resistivitas listrik (Ω·m); λ<sub>s</sub> magnetostriksi (ppm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio rugi eddy klasik besi murni terhadap baja silikon 3% Si: P<sub>e,FeSi</sub>/P<sub>e,Fe</sub> = ρ<sub>Fe</sub>/ρ<sub>FeSi</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan 3% Si menaikkan resistivitas dari ρ<sub>Fe</sub> ≈ 1,0 × 10<sup>−7</sup> Ω·m menjadi ρ<sub>FeSi</sub> ≈ 5,0 × 10<sup>−7</sup> Ω·m, sehingga pada ketebalan laminasi dan frekuensi yang sama, rugi arus eddy klasik langsung turun menjadi 1/5 atau 20% saja (penghematan 80%). Latihan: hitung penurunan B<sub>s</sub> relatif dari besi murni (2,15 T) ke baja silikon 3% (2,00 T).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan baja silikon 6,5% Si berproses CVD tidak diperdalam karena merupakan ranah metalurgi khusus.</p>
  <h4>Keterkaitan</h4><p>Memberi alasan kuat mengapa industri transformator 50/60 Hz memilih paduan Fe–3%Si, bukan besi murni.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah silikon lebih dari 6% pada baja biasa selalu lebih baik; di atas 3,5% Si, baja menjadi terlalu getas untuk digiling dingin (cold-rolling).</p>
  </details>
  <details>
  <summary><h3>B. GOES versus NOES: Mengapa Transformator Wajib Memakai GOES</h3></summary>
  <p><strong>Catatan:</strong> Membedakan baja listrik berorientasi butir (GOES) untuk fluks satu arah dari baja tak berorientasi (NOES) untuk medan putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih GOES atau NOES berdasarkan arah lintasan fluks di dalam peralatan listrik.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; Jiles, D. (2015), CRC Press, Bab 12. | Tekstur Goss {110}&lt;001&gt; pada GOES yang menyelaraskan sumbu mudah magnetisasi [001] sepanjang arah gulung lembaran; perbedaan rugi inti dan permeabilitas arah sejajar vs tegak lurus gulung; mengapa motor berputar memakai NOES sedangkan kaki transformator memakai GOES.</p>
  <h4>Definisi &amp; notasi</h4><p>GOES (Grain-Oriented Electrical Steel); NOES (Non-Oriented Electrical Steel); sumbu [001] (easy axis kristal BCC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan orientasi fluks: bila fluks mengalir searah lintasan tetap (transformator daya/distribusi) → pilih GOES; bila arah fluks berputar 360° (stator/rotor motor) → pilih NOES.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 Hz dan 1,50 T, GOES bermutu baik (ketebalan 0,27 mm) menghasilkan rugi inti sekitar 0,85–1,00 W/kg di sepanjang arah gulung, sedangkan NOES setebal 0,50 mm mencapai sekitar 2,5–3,5 W/kg (sekitar 3× lebih boros). Latihan: jelaskan kerugian besar apa yang terjadi bila fluks transformator dipaksa mengalir 90° melintang terhadap arah gulung GOES.</p>
  <h4>Batas Cakupan</h4><p>Proses anil rekristalisasi sekunder untuk membentuk tekstur Goss dirujuk ke literatur metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan desain sambungan sudut *mitered/step-lap* pada inti transformator distribusi 50/60 Hz.</p>
  <h4>Kesalahan umum</h4><p>Menganggap GOES lebih unggul di segala sudut; pada sudut 90° terhadap arah gulung, permeabilitas GOES justru lebih buruk dibanding NOES.</p>
  </details>
  <details>
  <summary><h3>C. Grade Ketebalan Laminasi GOES: 0,35 mm, 0,30 mm, 0,27 mm, dan 0,23 mm</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kode ketebalan standar GOES dengan penurunan rugi total pada 50 Hz dan 1,70 T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan penghematan energi tahunan saat menaikkan kelas baja silikon dari 0,35 mm ke 0,23 mm.</p>
  <h4>Poin bahasan</h4><p>Sumber: IEC 60404-2 (1996+A1:2008); Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Standar grade komersial (misalnya M-series / CG / Hi-B 0,23–0,35 mm); proporsi pengurangan rugi eddy klasik akibat penipisan; teknik *laser scribing* untuk memperhalus domain magnetik pada grade Hi-B.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>1,7/50</sub> rugi inti spesifik pada B<sub>m</sub> = 1,70 T dan f = 50 Hz (W/kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penghematan rugi tahunan ΔE = (P<sub>lama</sub> − P<sub>baru</sub>) × m<sub>inti</sub> × 8.760 jam/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti transformator distribusi bermassa m<sub>inti</sub> = 250 kg yang beroperasi kontinu 8.760 jam/tahun: peningkatan dari baja 0,35 mm (~1,40 W/kg → 350 W) ke baja Hi-B 0,23 mm (~0,85 W/kg → 212,5 W) memangkas rugi tanpa beban sebesar 137,5 W, setara penghematan energi 1.204,5 kWh per tahun. Latihan: hitung total penghematan energi selama 20 tahun masa pakai transformator tersebut.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi nomenklatur merek pabrikan hanya dicontohkan secara umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan angka nyata bagi analisis Total Owning Cost (TCO) pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan ketebalan dari 0,35 mm ke 0,23 mm menurunkan rugi total sebesar rasio (0,23/0,35)<sup>2</sup> = 43%; hanya komponen eddy klasik yang turun sebanding d<sup>2</sup>, sedangkan histeresis relatif tetap.</p>
  </details>
  <details>
  <summary><h3>D. Magnetostriksi dan Asal Bunyi Dengung 100/120 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena dengung akustik transformator daya dari peregangan kristal akibat fluks bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi fundamental dengung akustik transformator 50 Hz dan 60 Hz.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 5 & Bab 12. | Efek magnetostriksi: perubahan panjang inti seiring kuadrat fluks (Δl/l ∝ B<sup>2</sup>); karena panjang memuncak dua kali setiap satu siklus penuh (+B<sub>m</sub> dan −B<sub>m</sub>), frekuensi dengung dasar adalah tepat 2f (100 Hz pada jala-jala 50 Hz, 120 Hz pada 60 Hz).</p>
  <h4>Definisi &amp; notasi</h4><p>λ<sub>s</sub> magnetostriksi saturasi (μm/m atau ppm); f<sub>dengung</sub> = 2f frekuensi dasar getaran mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung amplitudo perubahan panjang inti Δl = λ<sub>s</sub> · l<sub>inti</sub> pada puncak fluks dan frekuensi dengung dasar f<sub>dengung</sub> = 2f.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kaki inti transformator setinggi l = 1,50 m dengan magnetostriksi operasi λ ≈ 1,0 ppm (10<sup>−6</sup>), inti meregang dan menyusut sebesar Δl = 1,50 × 10<sup>−6</sup> m (1,5 μm) sebanyak 100 kali setiap detik pada sistem 50 Hz (120 kali/detik pada 60 Hz). Latihan: hitung perubahan panjang yang sama jika inti dibuat dari logam amorf Fe ber-λ<sub>s</sub> ≈ 27 ppm.</p>
  <h4>Batas Cakupan</h4><p>Teknik peredaman akustik tangki oli dan desain penjepit mekanis (clamping) dibahas pada rekayasa mesin/kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Memberi parameter tambahan penting ketika membandingkan GOES, amorf (λ<sub>s</sub> besar), dan nanokristalin (λ<sub>s</sub> ≈ 0).</p>
  <h4>Kesalahan umum</h4><p>Mengira dengung transformator 50 Hz berfrekuensi 50 Hz; karena efeknya simetris terhadap polaritas ±B, dengung dasarnya berfrekuensi tepat 100 Hz.</p>
  </details>
  <details>
  <summary><h3>E. Batas Frekuensi Praktis Baja Silikon</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langit-langit frekuensi di mana baja silikon mulai ditinggalkan menuju amorf, nanokristalin, atau ferit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan rugi arus eddy klasik GOES 0,23 mm saat frekuensi dinaikkan dari 50 Hz ke 400 Hz dan 10 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Mengapa GOES tetap merajai 50/60 Hz hingga transformator daya kelas ratusan MVA; penggunaan GOES tipis 0,10 mm pada aviasi 400 Hz; mengapa pada ≥ 20 kHz, GOES kolaps akibat eddy dan skin depth &lt; 60 μm.</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>aviasi</sub> = 400 Hz; P<sub>e</sub> (W/kg); δ (μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skala P<sub>e</sub>(f) = P<sub>e</sub>(50) × (f/50)<sup>2</sup> pada B<sub>m</sub> tetap untuk memantau titik kolaps termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B<sub>m</sub> = 1,0 T, GOES 0,23 mm memiliki P<sub>e</sub> ≈ 0,057 W/kg di 50 Hz. Di 400 Hz (rasio 8×), P<sub>e</sub> melonjak 64× menjadi 3,64 W/kg (masih dapat dipakai jika ditipiskan ke 0,10 mm). Namun di 10 kHz (rasio 200×), P<sub>e</sub> meledak 40.000× menjadi 2.275 W/kg. Latihan: hitung P<sub>e</sub> baja silikon 0,10 mm pada 400 Hz dan 1,0 T.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi transformator audio pita 20 Hz–20 kHz berlevel sinyal sangat kecil (mT) memakai baja silikon khusus atau permalloy.</p>
  <h4>Keterkaitan</h4><p>Menutup profil GOES dan membuka perbandingan kontras dengan keramik ferit pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyangka baja silikon sama sekali tidak dapat beroperasi di 400 Hz; dengan ketebalan 0,05–0,10 mm, GOES tipis masih lazim dipakai di sistem listrik penerbangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ferit Lunak (MnZn dan NiZn): Penguasa Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alasan keramik oksida ferit menjadi pilihan utama catu daya switching (SMPS) 100 kHz meski memiliki fluks saturasi jauh di bawah logam.</p>
  <details>
  <summary><h3>A. Struktur Keramik Spinel dan Resistivitas Ultra-Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan utama ferit berupa resistivitas listrik jutaan kali lebih besar dari logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengapa arus eddy tertekan drastis pada ferit MnZn maupun NiZn tanpa memerlukan laminasi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 6 & Bab 13. | Formula umum MO·Fe<sub>2</sub>O<sub>3</sub> (ferimagnetik); resistivitas MnZn (0,1–10 Ω·m) untuk puluhan–ratusan kHz dan NiZn (10<sup>4</sup>–10<sup>6</sup> Ω·m) untuk MHz; proses sinter keramik yang memungkinkan pencetakan inti padat tanpa lembaran isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>MnZn (mangan–seng ferit); NiZn (nikel–seng ferit); ρ resistivitas (Ω·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai ρ ferit terhadap baja silikon (5 × 10<sup>−7</sup> Ω·m) dan evaluasi ketebalan kulit δ pada frekuensi kerja target.</p>
  <h4>Contoh &amp; latihan</h4><p>Ferit MnZn dengan ρ = 2,0 Ω·m pada f = 100 kHz dan μ<sub>r</sub> = 2.000 memiliki kedalaman kulit δ = √(2,0 / (π × 10<sup>5</sup> × 4π × 10<sup>−7</sup> × 2.000)) ≈ 50,3 mm (lebih tebal dari inti SMPS biasa sehingga fluks menembus penuh). Latihan: hitung δ untuk ferit NiZn (ρ = 10<sup>5</sup> Ω·m, μ<sub>r</sub> = 100) pada frekuensi 10 MHz.</p>
  <h4>Batas Cakupan</h4><p>Penurunan teori pertukaran super-exchange ferrimagnetik Néel dirujuk ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap strategi penipisan pita baja silikon (Bab 8) dan amorf (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ferrimagnetisme ferit dengan non-magnetik; ferit memiliki momen bersih kuat meski lebih rendah dari feromagnetik besi murni.</p>
  </details>
  <details>
  <summary><h3>B. Batas Saturasi Rendah B<sub>s</sub> dan Konsekuensinya pada 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kelemahan utama ferit yakni B<sub>s</sub> hanya sekitar 0,35–0,50 T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio volume dan massa antara inti ferit dan inti baja silikon jika keduanya dipaksa bekerja pada 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Nilai B<sub>s</sub> tipikal ferit MnZn pada 25 °C (~0,45–0,50 T) yang menyusut ke ~0,35–0,40 T pada suhu operasi panas 100 °C; konsekuensi luas penampang A<sub>e</sub> yang membengkak lebih dari 4 kali lipat dibanding GOES di 50 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>s</sub>(25 °C) vs B<sub>s</sub>(100 °C); ρ<sub>m</sub> = 4.800 kg/m<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tegangan dan jumlah lilitan yang sama di 50 Hz, hitung rasio penampang A<sub>e,ferit</sub> / A<sub>e,GOES</sub> = B<sub>m,GOES</sub> / B<sub>m,ferit</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 Hz, dengan B<sub>m,GOES</sub> = 1,50 T dan B<sub>m,ferit</sub> = 0,35 T (aman di 100 °C), rasio penampangnya adalah 1,50 / 0,35 ≈ 4,29×. Bila volume kasar inti menskala dengan A<sub>e</sub><sup>3/2</sup>, maka volume ferit membengkak ≈ 4,29<sup>1,5</sup> ≈ 8,9× dan massanya tetap ≈ 5,6× lebih berat dari baja silikon. Latihan: hitung rasio luas penampang jika dibandingkan dengan logam amorf (B<sub>m</sub> = 1,30 T).</p>
  <h4>Batas Cakupan</h4><p>Kesesuaian ferit pada transformator daya 50 Hz hanya muncul pada aplikasi isolasi tegangan tinggi sinyal mikro (daya sangat kecil).</p>
  <h4>Keterkaitan</h4><p>Menjawab langsung mengapa tidak ada transformator distribusi PLN berinti ferit.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka B<sub>s</sub> ferit pada suhu ruang (0,50 T) untuk desain; suhu operasi 100 °C memangkas B<sub>s</sub> sekitar 20%.</p>
  </details>
  <details>
  <summary><h3>C. Titik Rugi Minimum Ferit Daya di Sekitar Suhu 80–100 °C</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku unik kurva rugi inti ferit MnZn yang justru turun dulu saat dipanaskan dari 25 °C ke 100 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih titik suhu operasi optimal ferit daya dan mengenali bahaya *thermal runaway* di atas 120 °C.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2; Jiles, D. (2015), CRC Press, Bab 12. | Desain komposisi MnZn sehingga konstanta anisotropi magnetokristalin K<sub>1</sub> melewati nol di sekitar 80–100 °C; munculnya lembah rugi minimum P<sub>v</sub>(T); mengapa melewati batas 110–120 °C membalik kemiringan dP<sub>v</sub>/dT &gt; 0 sehingga memicu umpan balik panas positif (*thermal runaway*).</p>
  <h4>Definisi &amp; notasi</h4><p>T<sub>min</sub> suhu rugi minimum (80–100 °C); dP<sub>v</sub>/dT kemiringan kurva rugi terhadap temperatur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa grafik P<sub>v</sub> vs T pada datasheet ferit: pastikan suhu kerja mantap inti berada dekat T<sub>min</sub> (≤ 100 °C) agar kenaikan suhu kecil justru menstabilkan rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah grade ferit MnZn daya (kelas N87) memiliki rugi sekitar 500 kW/m<sup>3</sup> pada 25 °C, turun ke titik minimum ≈ 400 kW/m<sup>3</sup> di 100 °C, lalu naik kembali melampaui 480 kW/m<sup>3</sup> di 120 °C (pada 100 kHz, 200 mT). Pengoperasian stabil di 90–100 °C menghemat rugi inti sekitar 20%. Latihan: jelaskan risiko yang terjadi apabila suhu inti naik ke 130 °C di dalam casing tertutup tanpa ventilasi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan resistansi termal konveksi/radiasi R<sub>th</sub> casing dan heatsink dibahas secara ringkas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman stabilitas termal sebelum perbandingan lintas-bahan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi inti ferit paling rendah pada suhu ruang dingin 25 °C; pada ferit daya MnZn modern, suhu terbaiknya justru di sekitar 80–100 °C.</p>
  </details>
  <details>
  <summary><h3>D. MnZn versus NiZn: Menentukan Batas Pita Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua sub-kelas ferit utama agar pemilihan tidak keliru di sekitar 1 MHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih MnZn atau NiZn berdasarkan frekuensi kerja dan kebutuhan resistivitas/impedansi.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | MnZn: μ<sub>i</sub> tinggi (1.000–10.000), B<sub>s</sub> lebih tinggi (0,4–0,5 T), ρ moderat (0,1–10 Ω·m), ideal untuk 20 kHz–500 kHz (transformator SMPS); NiZn: μ<sub>i</sub> lebih rendah (15–1.500), B<sub>s</sub> lebih rendah (0,25–0,38 T), ρ sangat tinggi (10<sup>4</sup>–10<sup>6</sup> Ω·m), ideal untuk 1 MHz–100 MHz (choke EMI, antena RF).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk Snoek μ<sub>i</sub> × f<sub>r</sub> (konstanta perkiraan batas frekuensi resonansi ferimagnetik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ambang praktis: untuk transformator daya switching 20–500 kHz → pilih MnZn; untuk filter derau/EMI di atas 1–2 MHz → pilih NiZn.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah inti memiliki produk Snoek ≈ 5 × 10<sup>9</sup> Hz: ferit MnZn (μ<sub>i</sub> = 2.500) mulai kehilangan permeabilitas dan naik rugi di sekitar f<sub>r</sub> ≈ 2,0 MHz, sedangkan ferit NiZn (μ<sub>i</sub> = 100) dapat bekerja tenang hingga f<sub>r</sub> ≈ 50 MHz. Latihan: tentukan sub-kelas ferit yang tepat untuk catu daya laptop 100 kHz versus manik ferit peredam interferensi 50 MHz.</p>
  <h4>Batas Cakupan</h4><p>Ferit heksagonal untuk pita gelombang mikro GHz berada di luar lingkup studi kasus transformator.</p>
  <h4>Keterkaitan</h4><p>Mempertegas peta aplikasi ferit sekaligus mencegah kesalahan penerapan NiZn di SMPS 100 kHz.</p>
  <h4>Kesalahan umum</h4><p>Memakai inti ferit NiZn ber-μ<sub>i</sub> rendah untuk transformator switching 100 kHz; arus magnetisasi akan melonjak dan B<sub>s</sub> terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Mekanis Keramik: Getas dan Sensitif Tegangan Termal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kendala mekanis nyata ferit pada perakitan dan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dampak retak mikro dan celah tak sengaja pada inti ferit akibat benturan atau lem.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 3. | Sifat keramik getas (mudah patah bila jatuh atau dijepit terlalu kencang); efek tekanan mekanis (magnetostriksi) yang mengubah μ<sub>i</sub>; mengapa permukaan sambungan inti E/PQ wajib digerinda halus (ground face) agar tidak tercipta celah parasitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keramik sinter; ground face; celah parasitik (μm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efek celah udara parasitik 20 μm (akibat lem tebal) pada inti MnZn (l<sub>e</sub> = 0,08 m, μ<sub>r</sub> = 2.000): μ<sub>e</sub> = 2.000 / (1 + 2.000 × 2×10<sup>−5</sup> / 0,08) = 2.000 / 1,5 ≈ 1.333 (turun 33%).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti PQ35/35 (l<sub>e</sub> ≈ 0,088 m, μ<sub>r</sub> = 2.200) yang permukaannya kemasukan serpihan debu setebal 0,04 mm mengalami penurunan permeabilitas efektif menjadi μ<sub>e</sub> = 2.200 / (1 + 2.200 × 0,00004/0,088) = 2.200 / 2,0 = 1.100 (separuh hilang). Latihan: hitung penurunan μ<sub>e</sub> apabila celah kotoran bertambah menjadi 0,10 mm.</p>
  <h4>Batas Cakupan</h4><p>Standar pengemasan tahan guncangan mekanis berada di ranah rekayasa produksi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori celah udara Bab 4B dengan realitas perakitan inti ferit di industri.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan perekat epoksi tebal di permukaan sambungan inti E ferit tanpa mengendalikan ketebalan; hal itu menciptakan celah udara tak diinginkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Logam Amorf (Metglas): Rugi Tanpa Beban Ultra-Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas paduan kaca logam berbasis besi (seperti Metglas 2605SA1) yang memangkas rugi tanpa beban 50/60 Hz secara dramatis dibandingkan baja silikon GOES.</p>
  <details>
  <summary><h3>A. Struktur Tak Kristalin dan Pita Tipis 25 μm</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pendinginan super cepat menghasilkan pita logam tanpa batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengapa kombinasi ketiadaan anisotropi kristal dan ketebalan 25 μm memangkas rugi inti di 50/60 Hz.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; McLyman, C. W. T. (2011), CRC Press, Bab 2. | Proses *melt spinning* (laju pendinginan ~10<sup>6</sup> K/s); ketiadaan struktur kristal periodik yang menghilangkan anisotropi magnetokristalin K<sub>1</sub>; resistivitas ~2,6× lebih tinggi dari GOES (1,3 × 10<sup>−6</sup> Ω·m vs 5 × 10<sup>−7</sup> Ω·m); ketebalan pita ultra-tipis ~25 μm.</p>
  <h4>Definisi &amp; notasi</h4><p>d = 25 μm; ρ = 1,3 × 10<sup>−6</sup> Ω·m; B<sub>s</sub> ≈ 1,56 T; ρ<sub>m</sub> ≈ 7.180 kg/m<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio penurunan rugi arus eddy klasik relatif terhadap GOES 0,23 mm: (d<sub>a</sub>/d<sub>g</sub>)<sup>2</sup> × (ρ<sub>g</sub>/ρ<sub>a</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan d<sub>a</sub> = 0,025 mm, d<sub>g</sub> = 0,23 mm, ρ<sub>g</sub> = 5×10<sup>−7</sup> Ω·m, dan ρ<sub>a</sub> = 1,3×10<sup>−6</sup> Ω·m, rasio rugi eddy klasik amorf terhadap GOES pada B<sub>m</sub> dan f sama adalah (0,025/0,23)<sup>2</sup> × (5/13) ≈ 0,0045 (hanya 0,45%, turun lebih dari 220 kali!). Latihan: hitung P<sub>e</sub> klasik amorf pada 60 Hz dan 1,30 T.</p>
  <h4>Batas Cakupan</h4><p>Fisika kaca logam dan kinetika kristalisasi termal dibahas dalam cabang ilmu material (di luar cakupan ini).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan bahan setelah GOES (Bab 8) dan ferit (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira logam amorf memiliki B<sub>s</sub> setinggi baja silikon; B<sub>s</sub> amorf Fe (~1,56 T) sekitar 22% lebih rendah dari GOES (~2,0 T).</p>
  </details>
  <details>
  <summary><h3>B. Saturasi Lebih Rendah B<sub>s</sub> ≈ 1,56 T dan Faktor Tumpukan k<sub>s</sub> ≈ 0,82</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kompensasi ukuran inti yang muncul ketika beralih dari GOES ke logam amorf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan luas penampang geometris bruto A<sub>g</sub> inti amorf dibandingkan GOES untuk tegangan yang sama.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2–3. | Batas operasi praktis B<sub>m,amorf</sub> ≈ 1,30–1,35 T (vs 1,60–1,70 T pada GOES); faktor tumpukan lebih rendah k<sub>s</sub> ≈ 0,80–0,85 (vs 0,96 pada GOES) akibat pita yang sangat tipis dan permukaan sedikit bergelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>k<sub>s</sub> faktor tumpukan; A<sub>g</sub> = A<sub>e</sub>/k<sub>s</sub> luas geometris bruto.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio luas geometris bruto: A<sub>g,amorf</sub> / A<sub>g,GOES</sub> = (B<sub>m,GOES</sub> k<sub>s,GOES</sub>) / (B<sub>m,amorf</sub> k<sub>s,amorf</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tegangan dan N sama pada 50 Hz: jika GOES beroperasi di 1,60 T (k<sub>s</sub> = 0,96) dan amorf di 1,30 T (k<sub>s</sub> = 0,82), maka A<sub>g,amorf</sub> / A<sub>g,GOES</sub> = (1,60 × 0,96) / (1,30 × 0,82) ≈ 1,44 (luas penampang bruto inti amorf 44% lebih besar!). Latihan: hitung A<sub>g</sub> masing-masing jika dibutuhkan fluks puncak Φ<sub>m</sub> = 4,5 mWb.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi desain tangki oli untuk menampung inti lebih besar berada di ranah rekayasa mesin/kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi keunggulan rugi rendah amorf dengan realitas dimensi fisik dalam analisis trade-off Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan k<sub>s</sub> saat membandingkan ukuran fisik transformator GOES dan amorf.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan Rugi Tanpa Beban 70–80% Lebih Rendah di 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penghematan rugi inti amorf pada jaringan distribusi yang menyala 24 jam sehari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan daya dan energi tahunan ketika inti distribusi GOES diganti inti amorf.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Rugi spesifik amorf Fe pada 50 Hz dan 1,30 T (~0,18–0,25 W/kg) dibandingkan GOES standar pada 1,50–1,70 T (~0,85–1,10 W/kg); dampak masif pada jaringan distribusi pedesaan/perkotaan yang rata-rata berbeban rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>0</sub> rugi tanpa beban (no-load loss, W); load factor rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung P<sub>0</sub> = P<sub>kg</sub> × m<sub>inti</sub> untuk masing-masing bahan, lalu kalikan selisihnya dengan 8.760 jam/tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transformator distribusi 100 kVA, penggunaan inti amorf menurunkan rugi tanpa beban dari ≈ 210 W (GOES) menjadi ≈ 55 W (selisih 155 W, turun 73,8%). Selama 1 tahun kontinu (8.760 jam), energi yang dihemat mencapai 1.357,8 kWh per unit transformator! Latihan: hitung total penghematan listrik untuk 1.000 unit transformator distribusi selama 20 tahun.</p>
  <h4>Batas Cakupan</h4><p>Biaya modal awal dan tarif listrik dibahas terpadu pada analisis TCO Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan numerik utama rekomendasi transformator distribusi efisien pada Bab 16 dan Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti amorf hanya unggul saat transformator berbeban penuh 100%; rugi inti tetap terjadi sepanjang hari meski beban nol.</p>
  </details>
  <details>
  <summary><h3>D. Magnetostriksi Tinggi λ<sub>s</sub> ≈ 27 ppm dan Kepekaan Tegangan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua tantangan mekanis utama pita amorf berbasis besi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan regangan magnetostriksi pita amorf terhadap baja silikon dan mengidentifikasi risiko getaran akustik.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 5 & Bab 12. | Nilai λ<sub>s</sub> ≈ 27 ppm (jauh di atas ~1 ppm GOES); peningkatan kebisingan dengung 100/120 Hz; kerapuhan pita setelah anil magnetik dan penurunan sifat magnetik bila pita ditekuk atau dijepit terlalu ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>λ<sub>s</sub> magnetostriksi saturasi (ppm); Δl/l regangan relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung regangan linear maksimum pada kaki inti: Δl = λ<sub>s</sub> · l<sub>inti</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur inti sepanjang l = 1,0 m, magnetostriksi amorf (27 ppm) menghasilkan perubahan panjang sebesar 27 μm tiap setengah siklus (bandingkan hanya ≈ 1 μm pada GOES Hi-B!). Hal ini menjelaskan mengapa inti amorf membutuhkan konstruksi penopang bebas tegangan (*stress-free mounting*). Latihan: hitung perubahan panjang yang terjadi pada inti amorf berdiameter rerata 0,30 m.</p>
  <h4>Batas Cakupan</h4><p>Desain peredam suara tangki trafo dan metode penyangga mekanis berada di ranah rekayasa mesin.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan keunggulan magnetostriksi mendekati nol pada bahan nanokristalin (Bab 11C).</p>
  <h4>Kesalahan umum</h4><p>Mengira baja amorf memiliki dengung suara paling senyap karena rugi intinya paling kecil; magnetostriksinya justru tinggi sehingga rentan berdengung.</p>
  </details>
  <details>
  <summary><h3>E. Kinerja Amorf pada Frekuensi Menengah (1–50 kHz)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan celah pasar alami paduan amorf antara baja silikon (50 Hz) dan ferit (100 kHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa inti amorf tetap kompetitif pada rentang 1–20 kHz namun mulai tersaingi ferit di ≥ 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Keunggulan B<sub>s</sub> jauh di atas ferit (1,56 T vs 0,45 T) pada inverter surya, las frekuensi menengah, dan transformator kereta api (1–20 kHz); kenaikan cepat rugi eddy pita 25 μm saat mendekati 100 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>v</sub> (kW/m<sup>3</sup>); f<sub>transisi</sub> = 20–50 kHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rugi amorf vs ferit pada frekuensi menengah: bila f ≤ 20 kHz dan B<sub>m</sub> &gt; 0,4 T diperlukan, amorf unggul jauh; bila f ≥ 100 kHz, periksa lonjakan P<sub>e</sub> klasik terhadap ferit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 20 kHz dan B<sub>m</sub> = 0,20 T, rugi eddy klasik pita amorf (d = 25 μm, ρ = 1,3×10<sup>−6</sup> Ω·m) hanya ≈ 12,65 kW/m<sup>3</sup> (1,76 W/kg). Namun di 100 kHz (5× lebih tinggi), P<sub>e</sub> klasik melonjak 25× menjadi 316,3 kW/m<sup>3</sup> (44,06 W/kg)! Latihan: hitung P<sub>e</sub> klasik pita amorf pada 50 kHz dan 0,20 T.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan pita amorf berbasis kobalt (Co-based, λ<sub>s</sub> ≈ 0) hanya disebut sebagai varian mahal untuk sensor khusus.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung ke bahan nanokristalin sebagai evolusi pita logam frekuensi tinggi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai pita amorf berbasis besi untuk catu daya switching 100–500 kHz hanya karena rugi 50 Hz-nya sangat rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bahan Nanokristalin (Finemet): Permeabilitas Tinggi dan Rugi Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas paduan nanokristalin (seperti Finemet Fe-Cu-Nb-Si-B) yang menggabungkan B<sub>s</sub> tinggi (~1,2–1,3 T), magnetostriksi mendekati nol, serta permeabilitas luar biasa tinggi.</p>
  <details>
  <summary><h3>A. Pembentukan Butir Nanometer dari Pita Amorf melalui Anil Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas bagaimana struktur dua fasa (butir 10–15 nm di dalam matriks amorf) tercipta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran Cu dan Nb dalam membentuk butir α-FeSi berskala nanometer dan menjustifikasi penurunan H<sub>c</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; Jiles, D. (2015), CRC Press, Bab 12. | Pemanasan terkendali pita amorf Fe-Cu-Nb-Si-B di sekitar 540–550 °C; Cu bertindak sebagai pusat nukleasi dan Nb menghambat pertumbuhan butir sehingga diameter D ≈ 10–15 nm; efek perataan anisotropi acak (*random anisotropy*) yang melenyapkan H<sub>c</sub> hingga &lt; 1 A/m.</p>
  <h4>Definisi &amp; notasi</h4><p>D diameter butir (~10–15 nm); L<sub>ex</sub> panjang pertukaran magnetik (~35 nm); H<sub>c</sub> koersivitas (&lt; 1 A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pelunakan magnetik ekstrem adalah D &lt; L<sub>ex</sub>, sehingga anisotropi efektif turun tajam menurut hukum daya enam Herzer: ⟨K⟩ ∝ D<sup>6</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diameter butir berhasil diperkecil dari 20 nm menjadi 10 nm (rasio 0,5), berdasarkan skala D<sup>6</sup> anisotropi efektif ⟨K⟩ menyusut sebesar (0,5)<sup>6</sup> = 1/64 (turun 98,4%). Hasilnya, nanokristalin mencapai μ<sub>r</sub> ≈ 20.000–100.000 dengan H<sub>c</sub> &lt; 1 A/m. Latihan: hitung rasio perubahan ⟨K⟩ jika butir tumbuh sedikit dari 10 nm ke 15 nm.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh model statistik *random anisotropy* Herzer menjadi ranah Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi evolusi fisis dari struktur kaca logam murni (Bab 10) menuju kombinasi terbaik logam lunak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap istilah 'nanokristalin' berarti seluruh bahan berisi kristal padat seperti baja biasa; ia adalah nanokomposit butir kristal di dalam matriks amorf.</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi B<sub>s</sub> ≈ 1,2–1,3 T dan Permeabilitas Hingga 100.000</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa bahan nanokristalin mengungguli ferit dalam B<sub>s</sub> maupun μ<sub>r</sub> pada transformator presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan jumlah lilitan N atau luas inti A<sub>e</sub> saat mengganti ferit (0,4 T) dengan nanokristalin (1,2 T).</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Nilai B<sub>s</sub> ≈ 1,2–1,3 T (sekitar 3× lipat ferit MnZn); permeabilitas relatif terukur 20.000–100.000 pada 10 kHz; stabilitas μ<sub>r</sub> terhadap temperatur jauh lebih rata dibanding ferit.</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>s</sub> ≈ 1,25 T; μ<sub>r</sub> = 20.000–100.000; d ≈ 18–22 μm; ρ ≈ 1,2 × 10<sup>−6</sup> Ω·m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tegangan dan frekuensi sama, rasio pengurangan jumlah lilitan atau penampang inti memenuhi (N A<sub>e</sub>)<sub>nano</sub> / (N A<sub>e</sub>)<sub>ferit</sub> = B<sub>m,ferit</sub> / B<sub>m,nano</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transformator daya menengah 20 kHz, jika ferit dibatasi pada B<sub>m</sub> = 0,25 T dan nanokristalin bekerja di B<sub>m</sub> = 0,60 T, maka produk N·A<sub>e</sub> dapat dipangkas menjadi 0,25/0,60 ≈ 41,7% (hemat ukuran atau lilitan hingga 58,3%). Latihan: hitung luas penampang A<sub>e</sub> pada 100 kHz, 230 V, N = 230 untuk nanokristalin (B<sub>m</sub> = 0,40 T) vs ferit (B<sub>m</sub> = 0,20 T).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan bentuk loop B–H (bulat, datar, atau persegi) melalui anil medan magnet transversal/longitudinal dirujuk ke katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat B<sub>s</sub> tinggi dengan potensi miniaturisasi transformator switching daya besar (Bab 13 dan 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira karena B<sub>s</sub> nanokristalin 1,25 T, bahan ini selalu dapat dipakai penuh di 1,0 T pada 100 kHz; batas rugi panas tetap menahan B<sub>op</sub> di bawah 0,3–0,4 T.</p>
  </details>
  <details>
  <summary><h3>C. Magnetostriksi Mendekati Nol (λ<sub>s</sub> &lt; 2–5 ppm)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan akustik dan mekanis besar nanokristalin dibanding logam amorf Fe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan regangan mekanis dan sensitivitas tekanan inti nanokristalin dibandingkan Metglas.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Kompensasi tanda magnetostriksi: fasa butir α-FeSi bernilai negatif (λ<sub>s</sub> &lt; 0) sementara matriks amorf bernilai positif (λ<sub>s</sub> &gt; 0), sehingga totalnya saling meniadakan menuju ≈ 0–2 ppm; hilangnya dengung suara dan sensitivitas jepitan.</p>
  <h4>Definisi &amp; notasi</h4><p>λ<sub>s,total</sub> = v<sub>k</sub> λ<sub>s,k</sub> + (1 − v<sub>k</sub>) λ<sub>s,a</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung regangan linear Δl = λ<sub>s</sub> · l<sub>inti</sub> untuk inti sepanjang l<sub>inti</sub> guna membandingkan potensi kebisingan akustik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan fraksi volume kristal v<sub>k</sub> ≈ 0,70, λ<sub>s,k</sub> ≈ −6 ppm, dan λ<sub>s,a</sub> ≈ +15 ppm, diperoleh nilai neto λ<sub>s,total</sub> = 0,70(−6) + 0,30(15) = +0,3 ppm (turun 90× dibanding logam amorf Fe +27 ppm!). Pada inti sepanjang 0,50 m, regangannya hanya 0,15 μm. Latihan: hitung fraksi v<sub>k</sub> agar λ<sub>s,total</sub> bernilai tepat nol.</p>
  <h4>Batas Cakupan</h4><p>Variasi kecil λ<sub>s</sub> akibat perubahan suhu anil tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjawab kelemahan dengung suara logam amorf pada Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh pita logam hasil *melt spinning* pasti ber-magnetostriksi tinggi; hanya pita amorf berbasis besi murni yang tinggi, sedangkan nanokristalin hampir nol.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Ekstrem untuk Choke Mode Bersama (CMC) dan Trafo Arus (CT)</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan dua aplikasi unggulan tempat nanokristalin hampir tak tertandingi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung induktansi lilitan tunggal (A<sub>L</sub>) choke mode bersama nanokristalin dibandingkan ferit MnZn.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 23. | Nilai A<sub>L</sub> sangat besar akibat μ<sub>r</sub> = 30.000–80.000 sehingga jumlah lilitan tembaga untuk mencapai impedansi target menyusut drastis (memangkas rugi tembaga dan kapasitansi parasitik); aplikasi di inverter EV, PV, dan proteksi RCCB.</p>
  <h4>Definisi &amp; notasi</h4><p>A<sub>L</sub> = L/N<sup>2</sup> = μ<sub>0</sub> μ<sub>r</sub> A<sub>e</sub>/l<sub>e</sub> faktor induktansi inti (nH/lilitan<sup>2</sup> atau μH/lilitan<sup>2</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah lilitan N = √(L<sub>target</sub> / A<sub>L</sub>) untuk membandingkan ukuran kawat dan panjang tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah toroid (A<sub>e</sub> = 1,0 cm<sup>2</sup>, l<sub>e</sub> = 0,08 m): ferit (μ<sub>r</sub> = 2.000) memberi A<sub>L</sub> = 3,14 μH/N<sup>2</sup>, sedangkan nanokristalin (μ<sub>r</sub> = 40.000) memberi A<sub>L</sub> = 62,8 μH/N<sup>2</sup> (20× lebih besar!). Untuk mencapai L = 10 mH, ferit butuh N ≈ 56 lilitan, sedangkan nanokristalin cukup N ≈ 13 lilitan! Latihan: hitung rasio pengurangan rugi tembaga I<sup>2</sup>R akibat pengurangan lilitan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Impedansi frekuensi tinggi di atas 10 MHz tetap dipengaruhi kapasitansi antar-lilitan (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus aplikasi nyata pada Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Mengira inti nanokristalin ber-μ<sub>r</sub> tinggi baik untuk induktor penyimpanan energi DC; tanpa celah udara, μ<sub>r</sub> 40.000 akan langsung jenuh oleh arus DC sangat kecil.</p>
  </details>
  <details>
  <summary><h3>E. Hambatan Biaya dan Kerapuhan Pasca-Anil</h3></summary>
  <p><strong>Catatan:</strong> Menilai keterbatasan komersial utama bahan nanokristalin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan alasan ekonomi mengapa ferit masih mendominasi SMPS murah dan GOES masih mendominasi trafo PLN.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 5. | Harga pita per kg yang lebih tinggi akibat unsur paduan Nb/Cu dan proses anil presisi; sifat mekanis sangat rapuh setelah proses kristalisasi nano sehingga hampir selalu dijual dalam wadah plastik pelindung (plastic core box).</p>
  <h4>Definisi &amp; notasi</h4><p>Core box pelindung; biaya per kg relatif (indeks harga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya per satuan performa (Rp/W atau Rp/mH) dan bukan hanya harga per kg bahan mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika harga bahan mentah nanokristalin 4× ferit per kg, tetapi memungkinkan pengurangan volume inti hingga 50% sekaligus memangkas panjang kawat tembaga sebesar 75% (kasus CMC), total biaya perakitan modul bisa mendekati impas atau lebih murah. Latihan: hitung rasio biaya bahan baku total jika inti ferit bermassa 100 g (Rp 15.000) dibandingkan inti nanokristalin 40 g (Rp 60.000/100 g).</p>
  <h4>Batas Cakupan</h4><p>Fluktuasi harga komoditas niobium (Nb) dan tembaga (Cu) global tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menutup profil keempat bahan (Bab 8–11) dan membuka sesi perhitungan rugi berdampingan pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Memilih nanokristalin hanya untuk adaptor ponsel 20 W berharga murah; biaya material dan casingnya membuat ferit MnZn tetap tak terkalahkan di segmen konsumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Komparatif Perhitungan Rugi Inti pada 50 Hz dan 60 Hz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh rumus Bab 2–7 untuk mengadu keempat keluarga bahan secara langsung pada frekuensi jaringan listrik 50 Hz dan 60 Hz.</p>
  <details>
  <summary><h3>A. Parameter Desain Acuan: Transformator Distribusi 100 kVA, 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu skenario jaringan listrik yang seragam agar perbandingan empat inti bersifat adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas penampang efektif A<sub>e</sub> dan bruto A<sub>g</sub> keempat bahan pada V<sub>rms</sub> = 230 V, f = 50 Hz, N = 230.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 1–3. | Definisi kondisi uji tetap: V<sub>rms</sub> = 230 V, N = 230 (1 V/lilitan), f = 50 Hz; batas operasi aman B<sub>m</sub> masing-masing bahan (GOES 1,50 T; Amorf 1,30 T; Nano 1,00 T; Ferit 0,35 T); pemasukan faktor tumpukan k<sub>s</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>V/N = 1,0 V/lilitan; A<sub>e</sub> = 1/(4,44 f B<sub>m</sub>); A<sub>g</sub> = A<sub>e</sub>/k<sub>s</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A<sub>e</sub> dan A<sub>g</sub> = A<sub>e</sub>/k<sub>s</sub> untuk keempat kandidat pada satu tabel kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V/N = 1,0 V/lilitan dan f = 50 Hz: GOES (B<sub>m</sub> = 1,50 T, k<sub>s</sub> = 0,96) → A<sub>e</sub> = 30,03 cm<sup>2</sup>, A<sub>g</sub> = 31,28 cm<sup>2</sup>; Amorf (1,30 T, 0,82) → A<sub>e</sub> = 34,65 cm<sup>2</sup>, A<sub>g</sub> = 42,26 cm<sup>2</sup>; Nano (1,00 T, 0,80) → A<sub>e</sub> = 45,05 cm<sup>2</sup>, A<sub>g</sub> = 56,31 cm<sup>2</sup>; Ferit (0,35 T, 1,00) → A<sub>e</sub> = 128,70 cm<sup>2</sup>. Latihan: hitung ulang seluruh nilai A<sub>e</sub> untuk sistem jaringan 60 Hz.</p>
  <h4>Batas Cakupan</h4><p>Desain belitan tegangan menengah 20 kV dan isolasi minyak tidak dihitung (cakupan Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjadi data dasar perhitungan rugi total watt pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai B<sub>m</sub> semua bahan menjadi 1,50 T di 50 Hz; ferit dan nanokristalin akan mengalami saturasi parah pada fluks tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi Rugi GOES versus Amorf pada 50 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara berdampingan rugi histeresis, eddy klasik, dan anomali bagi dua pesaing utama distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total daya rugi inti dalam watt dan memverifikasi penghematan 70–75% oleh inti amorf.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Perhitungan menggunakan data representatif: GOES 0,27 mm (P<sub>1,5/50</sub> ≈ 0,85 W/kg) vs Amorf Metglas 25 μm (P<sub>1,3/50</sub> ≈ 0,20 W/kg); kontribusi massa inti akibat selisih A<sub>g</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>m<sub>inti</sub> massa inti (kg); P<sub>tot</sub> = m<sub>inti</sub> × P<sub>kg</sub> (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan massa inti masing-masing bahan dengan nilai rugi spesifik P<sub>kg</sub> pada titik B<sub>m</sub> operasi sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika transformator distribusi 100 kVA memakai inti GOES bermassa 240 kg (0,88 W/kg → P<sub>0</sub> ≈ 211 W) dibandingkan inti amorf bermassa 275 kg (0,20 W/kg karena ukuran lebih besar sedikit → P<sub>0</sub> ≈ 55 W), rugi tanpa beban tetap turun drastis sebesar 156 W (turun 73,9%). Latihan: hitung nilai rugi tanpa beban jika digunakan GOES Hi-B 0,23 mm (0,75 W/kg, 240 kg).</p>
  <h4>Batas Cakupan</h4><p>Nilai massa inti nyata bervariasi menurut topologi 1-fasa vs 3-fasa dan bentuk shell vs core.</p>
  <h4>Keterkaitan</h4><p>Menjadi angka masukan langsung perhitungan TCO 20 tahun pada Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sedikit pertambahan massa inti amorf akibat B<sub>m</sub> dan k<sub>s</sub> lebih rendah ketika membandingkan P<sub>0</sub>.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Ferit dan Nanokristalin Tersingkir di 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif alasan ekonomi dan fisik ketiadaan ferit/nanokristalin di trafo distribusi PLN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penalti volume dan biaya yang membuat ferit dan nanokristalin tidak kompetitif di 50 Hz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 5. | Ferit: volume membengkak &gt; 4–8× lipat karena B<sub>m</sub> = 0,35 T serta rapuh dalam ukuran ratusan kilogram; Nanokristalin: rugi memang sangat rendah (~0,10 W/kg), tetapi B<sub>m</sub> lebih rendah dari GOES dan harga per kg berkali-kali lipat lebih mahal untuk ratusan kg.</p>
  <h4>Definisi &amp; notasi</h4><p>V<sub>rel</sub> rasio volume inti; biaya bahan per kVA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil kali (A<sub>e</sub>/A<sub>e,GOES</sub>)<sup>1,5</sup> untuk mengestimasi rasio volume kasar dan harga bahan baku relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fluks yang sama di 50 Hz, inti ferit butuh A<sub>e</sub> 4,29× lebih besar dari GOES (estimasi volume kasar 4,29<sup>1,5</sup> ≈ 8,9× dan massa ≈ 5,6×). Bila GOES bermassa 240 kg, versi feritnya akan bermassa sekitar 1.340 kg—mustahil dipasang di tiang listrik! Latihan: hitung estimasi massa inti nanokristalin (ρ<sub>m</sub> = 7.300 kg/m<sup>3</sup>) jika B<sub>m</sub> = 1,00 T dan k<sub>s</sub> = 0,80 dibanding GOES.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian berlaku untuk transformator arus (CT) pengukuran presisi 50 Hz yang berdaya sangat kecil (VA) di mana nanokristalin justru unggul.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keputusan tegas untuk rezim frekuensi rendah 50/60 Hz.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena nanokristalin memiliki rugi W/kg paling rendah, ia otomatis menjadi pilihan terbaik untuk transformator gardu induk 100 MVA.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Performa Jaringan 50 Hz ke 60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dua skenario berbeda saat transformator 50 Hz dipindahkan ke jaringan listrik 60 Hz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan rugi inti antara skenario tegangan tetap (B<sub>m</sub> turun) dan skenario V/f tetap (B<sub>m</sub> tetap).</p>
  <h4>Poin bahasan</h4><p>Sumber: Steinmetz, C. P. (1892), Trans. AIEE 9, 3–64; McLyman, C. W. T. (2011), CRC Press, Bab 1. | Skenario 1 (tegangan V tetap, f naik 20%): B<sub>m</sub> turun 1/1,2 = 0,833× sehingga rugi justru sedikit turun; Skenario 2 (rasio V/f tetap, B<sub>m</sub> tetap): rugi naik sebesar (60/50)<sup>α</sup> ≈ 1,34× (+34%).</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>1</sub> = 50 Hz; f<sub>2</sub> = 60 Hz; rasio V/f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Skenario 1 (V tetap), substitusi B<sub>m2</sub>/B<sub>m1</sub> = 50/60 ke persamaan Steinmetz: P<sub>2</sub>/P<sub>1</sub> = (1,2)<sup>α</sup> × (1/1,2)<sup>β</sup> = (1,2)<sup>α−β</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GOES dengan α = 1,60 dan β = 2,00: saat V tetap di 230 V dan f naik dari 50 Hz ke 60 Hz, B<sub>m</sub> turun dari 1,50 T menjadi 1,25 T sehingga rasio rugi menjadi (1,2)<sup>1,6−2,0</sup> = (1,2)<sup>−0,4</sup> ≈ 0,930 (turun 7,0%!). Sebaliknya, jika V dinaikkan 20% ke 276 V (B<sub>m</sub> tetap 1,50 T), rugi melonjak ke (1,2)<sup>1,6</sup> ≈ 1,339 (+33,9%). Latihan: hitung rasio rugi Skenario 1 untuk α = 1,5 dan β = 2,2.</p>
  <h4>Batas Cakupan</h4><p>Skenario kebalikan (trafo 60 Hz dipasang di 50 Hz pada tegangan sama) menaikkan B<sub>m</sub> sebesar 20% dan berisiko saturasi parah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pertanyaan klasik industri lintas negara 50 Hz (Indonesia/Eropa) versus 60 Hz (AS/Jepang barat).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi inti transformator 230 V pasti naik bila dipindahkan dari listrik 50 Hz ke 60 Hz; kenyataannya B<sub>m</sub> turun sehingga rugi inti biasanya justru berkurang.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi Kuantitatif Akhir Rezim 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan pemilihan bahan pada frekuensi daya jaringan ke dalam aturan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara GOES standar, GOES Hi-B, atau logam amorf berdasarkan beban tahunan dan batas biaya.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Ringkasan peringkat 50/60 Hz: (1) GOES Hi-B 0,23–0,27 mm untuk keseimbangan biaya-kinerja &amp; ukuran ringkas; (2) Logam amorf untuk rugi tanpa beban terendah dan penghematan energi jangka panjang; (3) NOES hanya untuk mesin berputar/motor.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>0</sub> rugi tanpa beban; ukuran fisik; kebisingan akustik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks skor keputusan 3×3 menggunakan bobot efisiensi tanpa beban, ukuran/massa, dan harga awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transformator distribusi 100 kVA perkotaan dengan jam operasi 8.760 jam/tahun dan beban rerata &lt; 40%, selisih 155 W (amorf vs GOES) menghasilkan penghematan Rp 2.036.700/tahun (tarif Rp 1.500/kWh), sehingga amorf layak menjadi pilihan utama bila ruang tangki memadai. Latihan: tentukan pilihan terbaik bila transformator hanya dipakai cadangan (standby) 50 jam/tahun.</p>
  <h4>Batas Cakupan</h4><p>Regulasi batas rugi tanpa beban nasional (SNI/IEC/DOE) bersifat spesifik yurisdiksi dan tidak dicantumkan angkanya di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus 50/60 Hz sebelum beralih penuh ke frekuensi switching 100 kHz pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu rekomendasi tunggal tanpa membedakan jam nyala (beban kontinu vs darurat/jarang pakai).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Komparatif Perhitungan Rugi Inti pada Frekuensi Switching 100 kHz</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadu keempat keluarga bahan pada rezim catu daya switching 100 kHz untuk melihat perbalikan peringkat total akibat arus eddy dan kedalaman kulit.</p>
  <details>
  <summary><h3>A. Parameter Desain Acuan: Konverter SMPS 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan skenario konverter daya switching yang seragam untuk menguji keempat bahan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung luas penampang A<sub>e</sub> dan daya rugi inti P<sub>inti</sub> = P<sub>v</sub> V<sub>e</sub> pada frekuensi 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 14. | Skenario acuan: konverter daya switching f = 100 kHz, eksitasi tegangan persegi/sinus dengan V<sub>e</sub> = 10 cm<sup>3</sup> (1,0 × 10<sup>−5</sup> m<sup>3</sup>) dan target fluks puncak B<sub>m</sub> = 0,20 T (ferit MnZn) atau 0,15–0,30 T (nanokristalin/amorf).</p>
  <h4>Definisi &amp; notasi</h4><p>V<sub>e</sub> volume efektif inti (m<sup>3</sup>); P<sub>v</sub> (kW/m<sup>3</sup>); P<sub>inti</sub> = P<sub>v</sub> V<sub>e</sub> (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total panas inti menggunakan P<sub>inti</sub> = P<sub>v</sub> × V<sub>e</sub>, lalu periksa batas disipasi permukaan (umumnya ≤ 100–200 kW/m<sup>3</sup> untuk pendinginan konveksi alami tanpa heatsink).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk inti ferit MnZn ETD39 (V<sub>e</sub> ≈ 11,5 cm<sup>3</sup> = 1,15 × 10<sup>−5</sup> m<sup>3</sup>) yang bekerja di 100 kHz dan B<sub>m</sub> = 0,15 T (P<sub>v</sub> ≈ 180 kW/m<sup>3</sup> pada 100 °C), daya rugi inti totalnya adalah P<sub>inti</sub> = 180.000 × 1,15 × 10<sup>−5</sup> ≈ 2,07 W (mudah dibuang oleh pendinginan udara!). Latihan: hitung P<sub>inti</sub> jika B<sub>m</sub> didorong ke 0,20 T (P<sub>v</sub> ≈ 400 kW/m<sup>3</sup>).</p>
  <h4>Batas Cakupan</h4><p>Optimasi topologi resonant (LLC) atau ZVS berada di cakupan elektronika daya Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap skenario 100 kVA / 50 Hz pada Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti switching kecil bisa menampung rugi puluhan watt; luas permukaannya yang kecil membuat P<sub>inti</sub> &gt; 5 W cepat memanaskan inti.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Langsung Ferit MnZn, Nanokristalin, Amorf, dan GOES di 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan orde besar rugi spesifik dan kedalaman kulit keempat bahan pada 100 kHz dan 0,20 T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan keempat bahan dari yang paling efisien hingga yang gagal total pada 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2; Cullity & Graham (2009), Bab 13. | GOES (gagal total: δ ≈ 25 μm, P<sub>e</sub> klasik ribuan kW/m<sup>3</sup>); Amorf Fe 25 μm (rugi eddy klasik tinggi ≈ 316 kW/m<sup>3</sup> ditambah histeresis → total tinggi); Nanokristalin 18–20 μm (kompetitif sangat rendah bila B<sub>m</sub> optimal, P<sub>v</sub> bisa &lt; 100–200 kW/m<sup>3</sup>); Ferit MnZn (standar industri ≈ 180–400 kW/m<sup>3</sup> pada 0,15–0,20 T, harga murah, cetak fleksibel).</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>v</sub> (kW/m<sup>3</sup>); δ (μm); B<sub>m</sub> = 0,20 T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rasio d/(2δ) untuk memastikan tidak terjadi pelisutan fluks parah, lalu bandingkan P<sub>v</sub> total pada batas suhu 100 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 kHz dan B<sub>m</sub> = 0,20 T: GOES 0,23 mm melampaui batas panas (P<sub>e</sub> klasik ≈ 2,28 × 10<sup>4</sup> kW/m<sup>3</sup>); pita amorf 25 μm menyumbang P<sub>e</sub> klasik ≈ 316 kW/m<sup>3</sup> (44 W/kg); sedangkan ferit MnZn padat d = 10 mm hanya menyumbang P<sub>e</sub> klasik ≈ 32,9 kW/m<sup>3</sup> (total ≈ 400 kW/m<sup>3</sup> termasuk histeresis). Latihan: hitung rasio pengurangan rugi eddy klasik antara GOES 0,23 mm dan ferit MnZn pada titik uji ini.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan angka total nanokristalin sangat sensitif terhadap ketebalan pita (14 μm vs 20 μm) dan suhu anil pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjawab tujuan utama buku: mengapa ferit dan nanokristalin menguasai 100 kHz sementara GOES tereliminasi total.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi eddy klasik pita amorf 25 μm pada 100 kHz cukup kecil untuk diabaikan; nyatanya nilainya sudah mencapai ratusan kW/m<sup>3</sup>.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Nanokristalin Bersinar pada Switching Daya Besar (10–50 kW)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ceruk khusus tempat nanokristalin sanggup mengalahkan ferit pada 100 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penyusutan volume inti transformator EV charger atau inverter 20 kW ketika beralih dari ferit ke nanokristalin.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 5. | Pada daya besar (puluhan kW), ukuran inti ferit menjadi berat, rapuh, dan rawan retak termal; keunggulan B<sub>s</sub> nanokristalin (~1,25 T vs 0,40 T ferit) memungkinkan B<sub>m</sub> operasi lebih tinggi (0,30–0,45 T) dan kestabilan suhu hingga 120–150 °C tanpa risiko *thermal runaway* ferit.</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>m,nano</sub> vs B<sub>m,ferit</sub>; T<sub>maks</sub> suhu kerja kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio penyusutan luas inti A<sub>e,nano</sub>/A<sub>e,ferit</sub> = B<sub>m,ferit</sub>/B<sub>m,nano</sub> pada frekuensi dan jumlah lilitan tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konverter DC-DC 20 kW berfrekuensi 50–100 kHz, jika ferit bekerja pada B<sub>m</sub> = 0,18 T dan nanokristalin pada B<sub>m</sub> = 0,36 T dengan batas panas serupa, luas penampang inti menyusut tepat separuhnya (50%) sehingga massa dan jejak papan jauh lebih ringkas. Latihan: hitung pengurangan persentase luas penampang jika B<sub>m,nano</sub> = 0,30 T dibanding B<sub>m,ferit</sub> = 0,18 T.</p>
  <h4>Batas Cakupan</h4><p>Desain pelat pendingin cair (liquid cold plate) pada pengisi daya EV berada di ranah rekayasa termal/mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta keputusan aplikasi daya menengah–tinggi pada Bab 17B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ferit selalu lebih murah di semua level daya; pada sistem daya besar, biaya menyusun beberapa inti ferit paralel + pelindung getaran bisa menyaingi 1 inti nanokristalin.</p>
  </details>
  <details>
  <summary><h3>D. Efek Harmonik Gelombang Persegi dan Duty Cycle</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak harmonik ganjil (3f, 5f, 7f) pada konverter switching terhadap kenaikan rugi inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung amplitudo harmonik ke-3 dan ke-5 gelombang persegi serta menjelaskan konsekuensinya pada rugi arus eddy.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 1–2. | Deret Fourier gelombang persegi simetris (V<sub>n</sub> = 4V<sub>p</sub>/(nπ) untuk n = 1, 3, 5, ...); fluks harmonik berkurang seperti 1/n<sup>2</sup> sehingga pengaruh eddy pada harmonik ke-n berskala (n f)<sup>2</sup> (B<sub>m</sub>/n<sup>2</sup>)<sup>2</sup> ∝ 1/n<sup>2</sup>; dampak duty cycle tak simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>n orde harmonik ganjil; B<sub>n</sub> = B<sub>1</sub>/n<sup>2</sup> amplitudo fluks harmonik ke-n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi relatif rugi eddy harmonik ke-n terhadap fundamental: P<sub>e,n</sub>/P<sub>e,1</sub> = n<sup>2</sup> × (1/n<sup>2</sup>)<sup>2</sup> = 1/n<sup>2</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gelombang persegi simetris (D = 0,50), harmonik ke-3 (300 kHz) menyumbang rugi eddy relatif 1/3<sup>2</sup> ≈ 11,1%, harmonik ke-5 (500 kHz) menyumbang 1/5<sup>2</sup> = 4,0%, dan harmonik ke-7 menyumbang ≈ 2,0%. Jumlah seluruh harmonik ganjil (Σ 1/n<sup>2</sup> = π<sup>2</sup>/8 ≈ 1,234) menaikkan rugi eddy sebesar +23,4% di atas gelombang sinus murni! Latihan: hitung persen tambahan bila hanya menghitung hingga harmonik ke-9.</p>
  <h4>Batas Cakupan</h4><p>Untuk gelombang segitiga/PWM duty cycle rendah, penurunan koreksi memakai iGSE dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali faktor bentuk K<sub>f</sub> = 4,00 (Bab 2E) dan batasan Steinmetz (Bab 5D) ke kasus nyata 100 kHz.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi inti gelombang persegi 100 kHz identik dengan gelombang sinus 100 kHz karena frekuensi fundamentalnya sama.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Angka Seleksi Rezim Switching 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Menutup perbandingan 100 kHz dengan aturan praktis pemilihan inti berbasis daya dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bahan terbaik antara ferit MnZn, nanokristalin, dan ferit NiZn pada aplikasi 100 kHz.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 14. | Peta keputusan cepat 100 kHz: (1) SMPS konsumen &lt; 1 kW → ferit MnZn (N87/3C90/PC40); (2) konverter industri/EV &gt; 5–10 kW → nanokristalin atau ferit daya rendah-rugi; (3) frekuensi &gt; 1 MHz → ferit NiZn.</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>out</sub> daya keluaran; P<sub>v</sub> (kW/m<sup>3</sup>); f<sub>sw</sub> = 100 kHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring kandidat berdasarkan tiga tahap: (1) f<sub>sw</sub> → eliminasi GOES; (2) daya &amp; volume → bandingkan ferit MnZn vs nanokristalin; (3) anggaran biaya &amp; bentuk inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk adaptor laptop 65 W @ 100 kHz (B<sub>m</sub> = 0,15 T, V<sub>e</sub> ≈ 3,0 cm<sup>3</sup>), inti ferit MnZn menghasilkan rugi hanya ≈ 0,54 W dengan biaya inti beberapa ribu rupiah saja—pilihan paling optimal. Latihan: evaluasilah mengapa mengganti inti adaptor 65 W tersebut dengan nanokristalin tidak layak secara ekonomis meski rugi intinya turun menjadi 0,30 W.</p>
  <h4>Batas Cakupan</h4><p>Perkembangan ferit planar PCB terintegrasi pada frekuensi &gt; 500 kHz disinggung singkat sebagai tren lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup duo bab komparatif (Bab 12 &amp; Bab 13) menuju validasi pengukuran laboratorium pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua konverter 100 kHz membutuhkan nanokristalin karena paling canggih; untuk daya kecil–menengah, ferit MnZn tetap jauh lebih rasional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Karakterisasi dan Pengukuran Rugi Inti: Kerangka Epstein IEC 60404-2</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas standar internasional pengukuran sifat magnetik lembaran baja listrik menggunakan kerangka Epstein (IEC 60404-2) dan prinsip pengukuran inti toroidal.</p>
  <details>
  <summary><h3>A. Konstruksi Kerangka Epstein Standar (IEC 60404-2)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali geometri baku alat uji baja listrik agar hasil uji antar-pabrik dapat dibandingkan secara adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa aktif m<sub>a</sub> spesimen dari massa total m dan panjang pita l sesuai IEC 60404-2.</p>
  <h4>Poin bahasan</h4><p>Sumber: IEC 60404-2 (1996+A1:2008), Magnetic materials — Part 2: Epstein frame. | Susunan empat kumparan persegi membentuk jalur tertutup; spesifikasi baku IEC 60404-2 (N<sub>1</sub> = N<sub>2</sub> = 700 lilitan, suhu ruang 23 ± 5 °C, batas frekuensi hingga 400 Hz); panjang lintasan magnetik efektif konvensional l<sub>m</sub> = 0,94 m.</p>
  <h4>Definisi &amp; notasi</h4><p>l<sub>m</sub> = 0,94 m panjang lintasan efektif baku; l panjang satu strip spesimen (m); m massa total strip (kg); m<sub>a</sub> = m · l<sub>m</sub> / (4 l) massa aktif magnetik (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus baku IEC 60404-2: m<sub>a</sub> = (l<sub>m</sub> / (4 l)) × m = (0,94 / (4 l)) × m. Daya rugi spesifik diperoleh dengan membagi daya wattmeter P<sub>c</sub> dengan m<sub>a</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika digunakan strip baja silikon standar berpanjang l = 0,305 m (305 mm) dengan massa total m = 1,00 kg, maka massa aktifnya adalah m<sub>a</sub> = (0,94 / (4 × 0,305)) × 1,00 ≈ 0,770 kg. Apabila wattmeter membaca rugi inti 0,77 W pada 50 Hz dan 1,50 T, maka rugi spesifiknya adalah P<sub>1,5/50</sub> = 0,77 / 0,770 = 1,00 W/kg. Latihan: hitung m<sub>a</sub> untuk strip sepanjang l = 0,280 m dan massa total 0,80 kg.</p>
  <h4>Batas Cakupan</h4><p>Detail rangkaian kompensasi induktansi timbal balik (mutual inductor) instrumen uji berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan metrologi eksperimen bagi angka P<sub>1,5/50</sub> dan P<sub>1,7/50</sub> yang dikutip pada Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membagi daya rugi wattmeter langsung dengan massa total spesimen m tanpa koreksi sudut tumpang-tindih (l<sub>m</sub>/4l); hal tersebut meremehkan rugi spesifik sebenarnya hingga 23%.</p>
  </details>
  <details>
  <summary><h3>B. Metode Pengukuran Dua-Kumparan pada Inti Toroidal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengukur loop B–H dan rugi inti untuk ferit, amorf, dan nanokristalin yang tidak bisa dipotong menjadi strip Epstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung H(t) dari arus primer dan B(t) dari integral tegangan sekunder pada uji toroidal.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 3; IEC 60404-2. | Prinsip kumparan eksitasi primer (pengukuran H(t) = N<sub>1</sub> I<sub>1</sub>(t)/l<sub>e</sub>) dan kumparan sensor sekunder tanpa beban (pengukuran B(t) = (1/(N<sub>2</sub> A<sub>e</sub>)) ∫ V<sub>2</sub>(t) dt); pentingnya menolak resistansi tembaga primer dari pembacaan daya.</p>
  <h4>Definisi &amp; notasi</h4><p>I<sub>1</sub>(t) arus primer (A); V<sub>2</sub>(t) tegangan sekunder tanpa beban (V); A<sub>e</sub> luas efektif (m<sup>2</sup>); l<sub>e</sub> panjang lintasan efektif (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya rugi inti rata-rata dengan mengintegralkan hasil kali arus primer dan tegangan sekunder: P<sub>inti</sub> = (N<sub>1</sub>/N<sub>2</sub>) × (1/T) ∫<sub>0</sub><sup>T</sup> I<sub>1</sub>(t) V<sub>2</sub>(t) dt. Metode ini otomatis membuang rugi I<sup>2</sup>R tembaga primer.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti ferit toroidal (N<sub>1</sub> = N<sub>2</sub> = 10, l<sub>e</sub> = 0,08 m, A<sub>e</sub> = 1,0 cm<sup>2</sup>) diuji pada 100 kHz. Arus puncak I<sub>1</sub> = 0,20 A menghasilkan H<sub>m</sub> = 10 × 0,20 / 0,08 = 25,0 A/m. Bila tegangan sekunder sinusoidal V<sub>2,rms</sub> = 4,44 V, maka fluks puncak terukur adalah B<sub>m</sub> = 4,44 / (4,44 × 10<sup>5</sup> × 10 × 10<sup>−4</sup>) = 0,10 T. Latihan: hitung besar P<sub>v</sub> bila daya aktif terbaca 0,80 W.</p>
  <h4>Batas Cakupan</h4><p>Efek pergeseran fase probe arus/tegangan (phase skew) pada frekuensi &gt; 100 kHz membutuhkan kalibrasi khusus laboratorium.</p>
  <h4>Keterkaitan</h4><p>Melengkapi standar IEC 60404-2 (baja laminasi) untuk mengkarakterisasi ferit, amorf, dan nanokristalin.</p>
  <h4>Kesalahan umum</h4><p>Mengukur daya input langsung pada sumber primer (I<sub>1</sub> V<sub>1</sub>) tanpa kumparan sensor sekunder; rugi tembaga belitan primer akan ikut terhitung sebagai rugi inti.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Bentuk Faktor Sinusoidal (Form Factor 1,111)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa standar pengujian mewajibkan tegangan sekunder dijaga tetap sinusoidal murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor bentuk (form factor) FF dan memeriksa validitas uji rugi inti.</p>
  <h4>Poin bahasan</h4><p>Sumber: IEC 60404-2 (1996+A1:2008). | Definisi faktor bentuk FF = V<sub>rms</sub> / V<sub>avg</sub> (nilai ideal sinus = π/(2√2) ≈ 1,1107); mengapa distorsi harmonik akibat saturasi menyebabkan FF menyimpang dan merusak akurasi uji rugi arus eddy.</p>
  <h4>Definisi &amp; notasi</h4><p>V<sub>rms</sub> tegangan efektif; V<sub>avg</sub> tegangan rata-rata ter-rectifikasi penuh; FF = V<sub>rms</sub>/V<sub>avg</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa toleransi IEC: pastikan FF berada dalam rentang 1,111 ± 1% (1,100 hingga 1,122) selama pengukuran rugi inti AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tegangan sekunder menunjukkan V<sub>rms</sub> = 11,4 V dan V<sub>avg</sub> = 10,0 V, maka FF = 1,140 (deviasi +2,6%, melampaui batas toleransi 1%). Uji tersebut tidak sah untuk sertifikasi kelas baja listrik karena harmonik terlalu besar. Latihan: hitung batas rentang V<sub>rms</sub> yang diperbolehkan jika V<sub>avg</sub> terukur tepat 15,0 V.</p>
  <h4>Batas Cakupan</h4><p>Algoritma umpan balik digital (digital waveform control) pembangkit daya uji di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori harmonik (Bab 13D) dengan prosedur jaminan mutu laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka rugi inti tanpa memeriksa apakah gelombang fluks B(t) masih sinusoidal; di dekat saturasi, distorsi fluks memalsukan angka P<sub>v</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Batas Frekuensi Pengukuran dan Standar Pembanding IEC 60404-10</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rentang validitas kerangka Epstein standar terhadap pengukuran frekuensi menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan pengujian harus beralih dari IEC 60404-2 (≤ 400 Hz) ke IEC 60404-10 atau calorimeter.</p>
  <h4>Poin bahasan</h4><p>Sumber: IEC 60404-2 (1996+A1:2008). | Kerangka Epstein IEC 60404-2 berlaku untuk DC hingga 400 Hz (50/60 Hz dan aviasi 400 Hz); untuk frekuensi lebih tinggi hingga beberapa kilohertz digunakan prosedur IEC 60404-10; untuk ratusan kHz dipakai uji toroidal impedansi/kalorimetri.</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>maks</sub> = 400 Hz (IEC 60404-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan frekuensi uji dengan standar pengukuran yang berlaku sebelum membandingkan lembar data antar-pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah strip baja listrik diuji pada 50 Hz (sah memakai IEC 60404-2) dan 400 Hz (batas atas IEC 60404-2). Jika pengujian berlanjut ke 100 kHz untuk membandingkan terhadap ferit MnZn, kerangka Epstein standar tidak lagi valid karena induktansi bocor lilitan 700 turn mendominasi impedansi; uji harus berpindah ke inti toroidal ber-lilitan sedikit (N = 5–20). Latihan: hitung reaktansi induktif X<sub>L</sub> = 2πfL bila L = 10 mH pada 50 Hz vs 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Detail isi standar IEC 60404-10 tidak dibahas per klausul.</p>
  <h4>Keterkaitan</h4><p>Memagari penerapan IEC 60404-2 agar tidak disalahgunakan pada pengujian switching 100 kHz.</p>
  <h4>Kesalahan umum</h4><p>Memakai kumparan 700 lilitan pada frekuensi 100 kHz; kapasitansi antar-lilitan akan memicu resonansi diri jauh di bawah 100 kHz.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Umum Membaca Datasheet Pabrikan Inti</h3></summary>
  <p><strong>Catatan:</strong> Memberikan checklist audit cepat sebelum memasukkan angka rugi katalog ke perhitungan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi 4 jebakan umum pada grafik rugi inti pabrikan (satuan, suhu, B<sub>m</sub> vs B<sub>pp</sub>, dan bentuk gelombang).</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2. | Jebakan satuan (W/kg vs kW/m<sup>3</sup> vs mW/cm<sup>3</sup>); jebakan B<sub>m</sub> puncak (ferit Eropa/AS) vs B<sub>pp</sub> puncak-ke-puncak (beberapa grafik Asia = 2 B<sub>m</sub>); jebakan suhu uji (25 °C vs 100 °C); jebakan sinus murni vs PWM.</p>
  <h4>Definisi &amp; notasi</h4><p>B<sub>pp</sub> = 2 B<sub>m</sub>; 1 mW/cm<sup>3</sup> = 1 kW/m<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum membandingkan dua grafik pabrikan, normalisasi keempat parameter: (1) satuan ke kW/m<sup>3</sup>; (2) amplitudo ke B<sub>m</sub> puncak; (3) suhu ke suhu operasi; (4) frekuensi sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katalog mencantumkan rugi 400 mW/cm<sup>3</sup> pada 100 kHz dan ΔB = 400 mT (puncak-ke-puncak). Setelah dinormalisasi: P<sub>v</sub> = 400 kW/m<sup>3</sup> dan B<sub>m</sub> = 400/2 = 200 mT (bukan 400 mT!). Jika dibaca keliru sebagai B<sub>m</sub> = 400 mT, desain akan salah jauh. Latihan: konversikan 120 mW/cm<sup>3</sup> menjadi W/kg bagi ferit bermassa jenis 4.800 kg/m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Toleransi produksi massal (±15–25% pada rugi ferit) dicatat sebagai batas ketidakpastian praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup bab karakterisasi dan menjadi jembatan menuju pengaruh lingkungan termal serta bias DC pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai ΔB (peak-to-peak) dengan B<sub>m</sub> (peak), yang menimbulkan kesalahan estimasi rugi sekitar 2<sup>2,4</sup> ≈ 5,3 kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengaruh Temperatur, Titik Curie, dan Efek Bias DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas termal keempat bahan inti berdasarkan temperatur Curie T<sub>c</sub>, risiko *thermal runaway*, serta degradasi permeabilitas akibat arus bias DC.</p>
  <details>
  <summary><h3>A. Temperatur Curie T<sub>c</sub> Keempat Bahan Inti</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas atas temperatur ketika bahan kehilangan sifat feromagnetik/ferimagnetiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan margin suhu operasi aman dari nilai T<sub>c</sub> masing-masing bahan.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 4 & Bab 13. | Perbandingan T<sub>c</sub> representatif: baja silikon GOES (~740–750 °C); nanokristalin Finemet (~570–600 °C); logam amorf Fe Metglas (~395–415 °C); ferit MnZn (~180–250 °C); ferit NiZn (~120–450 °C tergantung grade).</p>
  <h4>Definisi &amp; notasi</h4><p>T<sub>c</sub> temperatur Curie (°C atau K); T<sub>op,maks</sub> suhu kerja aman (selalu jauh di bawah T<sub>c</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung margin suhu ΔT<sub>Curie</sub> = T<sub>c</sub> − T<sub>op</sub>. Untuk operasi stabil daya penuh, umumnya dijaga T<sub>op</sub> ≤ 0,5–0,6 T<sub>c</sub> (dalam °C) agar B<sub>s</sub> tidak anjlok drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ferit MnZn dengan T<sub>c</sub> = 210 °C yang bekerja di T<sub>op</sub> = 100 °C memiliki margin 110 °C (B<sub>s</sub> sudah turun sekitar 20% dari suhu ruang). Sebaliknya, GOES (T<sub>c</sub> ≈ 745 °C) di 100 °C masih memiliki margin 645 °C sehingga B<sub>s</sub>-nya hampir tak berubah! Latihan: hitung margin suhu logam amorf (T<sub>c</sub> = 395 °C) pada suhu kerja transformator minyak 105 °C.</p>
  <h4>Batas Cakupan</h4><p>Penurunan hukum kritis magnetisasi spontan M<sub>s</sub>(T) ∝ (T<sub>c</sub> − T)<sup>β</sup> dirujuk ke Buku 14.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas ketahanan suhu ekstrem (otomotif, pengeboran minyak, inverter surya) pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahan inti tetap mempertahankan nilai B<sub>s</sub> suhu ruang hingga mendekati T<sub>c</sub>; penurunan B<sub>s</sub> sudah sangat terasa puluhan derajat di bawah T<sub>c</sub>.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Umpan Balik Panas (Thermal Runaway)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana inti yang sedikit terlalu panas bisa memanas sendiri tanpa henti hingga gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kenaikan suhu inti ΔT dari rugi inti P<sub>inti</sub> dan resistansi termal R<sub>th</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 6. | Persamaan kesetimbangan termal mantap ΔT = P<sub>inti</sub> · R<sub>th</sub>; kondisi stabil (dP<sub>inti</sub>/dT &lt; 1/R<sub>th</sub>) versus tidak stabil (dP<sub>inti</sub>/dT &gt; 1/R<sub>th</sub>); mengapa ferit MnZn di atas 110 °C sangat rentan mengalami *thermal runaway*.</p>
  <h4>Definisi &amp; notasi</h4><p>R<sub>th</sub> resistansi termal inti ke udara (°C/W); ΔT = T<sub>inti</sub> − T<sub>lingk</sub> (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suhu akhir inti T<sub>inti</sub> = T<sub>lingk</sub> + P<sub>inti</sub> · R<sub>th</sub>. Jika T<sub>inti</sub> melampaui T<sub>min</sub> kurva rugi ferit, iterasikan kembali dengan nilai P<sub>inti</sub>(T<sub>inti</sub>) yang lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti ferit memiliki R<sub>th</sub> = 12 °C/W di ruang T<sub>lingk</sub> = 45 °C. Jika rugi intinya P<sub>inti</sub> = 3,5 W, maka ΔT = 3,5 × 12 = 42 °C → T<sub>inti</sub> = 87 °C (aman di dekat lembah T<sub>min</sub>). Namun bila rugi naik menjadi 6,5 W, ΔT = 78 °C → T<sub>inti</sub> = 123 °C (melewati lembah minimum, rugi semakin membesar!). Latihan: hitung batas daya rugi maksimum agar T<sub>inti</sub> tidak melampaui 100 °C pada lingkungan 50 °C.</p>
  <h4>Batas Cakupan</h4><p>Analisis pindah panas radiasi dan konveksi paksa kipas dibahas pada rekayasa mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep titik rugi minimum ferit MnZn dari Bab 9C menjadi perhitungan stabilitas termal nyata.</p>
  <h4>Kesalahan umum</h4><p>Mendesain inti ferit untuk suhu ruang laboratorium 25 °C tanpa memperhitungkan suhu dalam kotak casing tertutup (50–60 °C).</p>
  </details>
  <details>
  <summary><h3>C. Efek Arus Bias DC pada Transformator dan Induktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa arus searah yang kecil sekalipun dapat melumpuhkan permeabilitas inti tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran titik operasi H<sub>dc</sub> akibat ketidakseimbangan arus DC primer.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 8 & Bab 14. | Ketidakseimbangan volt-detik pada konverter switching (atau harmonik genap di jaringan listrik); pergeseran pusat loop minor B–H menuju lutut saturasi; mengapa inti ber-μ<sub>r</sub> tinggi (nanokristalin/amorf tanpa celah) jauh lebih peka terhadap bias DC daripada inti bercelah udara.</p>
  <h4>Definisi &amp; notasi</h4><p>H<sub>dc</sub> = N I<sub>dc</sub> / l<sub>e</sub> medan bias DC (A/m); ΔB ayunan fluks AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung H<sub>dc</sub> = N I<sub>dc</sub> / l<sub>e</sub> dan periksa apakah B<sub>dc</sub> + B<sub>m,ac</sub> masih berada di bawah B<sub>s</sub>(T<sub>op</sub>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti nanokristalin tertutup (l<sub>e</sub> = 0,10 m, μ<sub>r</sub> = 30.000) dengan N = 20 lilitan hanya kemasukan arus bias DC kecil I<sub>dc</sub> = 0,05 A (50 mA). Medan biasnya H<sub>dc</sub> = 20 × 0,05 / 0,10 = 10 A/m, menghasilkan B<sub>dc</sub> = 4π × 10<sup>−7</sup> × 30.000 × 10 ≈ 0,377 T (hampir 30% saturasi!). Latihan: hitung H<sub>dc</sub> dan B<sub>dc</sub> untuk inti ferit MnZn (μ<sub>r</sub> = 2.000) pada kondisi arus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Teknik rangkaian pemblokir DC (kapasitor seri) pada konverter half-bridge dibahas di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali manfaat celah udara (Bab 4C) sebagai benteng penahan saturasi DC.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena nilai rata-rata tegangan adalah nol, maka arus DC di primer pasti nol; toleransi waktu nyala sakelar semikonduktor kerap memicu bias DC kecil.</p>
  </details>
  <details>
  <summary><h3>D. Loop Minor B–H dan Lonjakan Rugi Inti Akibat Bias DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa rugi inti meningkat meski amplitudo AC ΔB tetap sama saat ada bias DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan kenaikan rugi inti ketika titik kerja digeser ke daerah lengkung B–H.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 9; McLyman (2011), Bab 2. | Perbedaan loop simetris (pusat di 0,0) vs loop minor asimetris di dekat lutut saturasi; kenaikan H<sub>c</sub> lokal dan peningkatan eksponen β efektif; perlunya kurva derating pada lembar data pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔB = B<sub>maks</sub> − B<sub>min</sub>; H<sub>dc</sub> bias DC (A/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pendekatan awal, bila inti tanpa celah mengalami bias DC hingga B<sub>dc</sub> &gt; 0,5 B<sub>s</sub>, terapkan faktor pengali rugi tambahan (umumnya 1,3–2,0× tergantung bahan dan kurva pabrikan).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika inti ferit di 100 kHz memiliki rugi dasar P<sub>v</sub> = 200 kW/m<sup>3</sup> pada B<sub>m</sub> = 0,15 T (tanpa bias DC), lalu terkena bias DC yang mendongkrak rugi sebesar faktor 1,5×, rugi aktual naik menjadi 300 kW/m<sup>3</sup> (+100 kW/m<sup>3</sup> tambahan panas!). Latihan: hitung kenaikan suhu tambahan apabila volume inti 10 cm<sup>3</sup> dan R<sub>th</sub> = 15 °C/W.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran loop minor asimetris memerlukan catu daya uji bipolar khusus di laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa transformator arus (CT) dan inverter surya sering dilengkapi koreksi komponen DC.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan grafik rugi simetris katalog langsung untuk menghitung rugi inti induktor filter DC yang memiliki arus riak kecil di atas bias DC besar.</p>
  </details>
  <details>
  <summary><h3>E. Penuaan Termal (Thermal Aging) Bahan Baja Silikon dan Amorf</h3></summary>
  <p><strong>Catatan:</strong> Mengulas perubahan jangka panjang rugi inti akibat pengendapan kotoran karbon/nitrogen pada suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan kestabilan jangka panjang keempat bahan terhadap penuaan termal.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Penuaan magnetik klasik baja listrik (presipitasi karbida/nitrida yang menahan dinding domain); kestabilan luar biasa ferit sinter anorganik; perlindungan lapisan inert dan suhu batas anil ulang pita amorf/nanokristalin.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penuaan termal (°C); persen kenaikan rugi umur panjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah T<sub>op</sub> selalu di bawah batas kelas isolasi termal dan batas stabilitas struktural bahan (sekitar 120–150 °C untuk pita amorf ber-resin, 150 °C+ untuk baja/ferit).</p>
  <h4>Contoh &amp; latihan</h4><p>Baja silikon modern dengan kadar karbon sangat rendah (&lt; 0,003 wt% C) mengalami penuaan kurang dari 1–2% selama puluhan tahun. Sebaliknya, jika pita amorf dipanaskan melampaui 300 °C terus-menerus, proses kristalisasi tak terkendali dapat merusak sifat lunaknya secara permanen (kenaikan rugi berkali-kali lipat). Latihan: sebutkan bahan mana yang paling tahan panas jika transformator harus bekerja di lingkungan sumur minyak 180 °C.</p>
  <h4>Batas Cakupan</h4><p>Kinetika Arrhenius penuaan minyak isolasi kertas transformator berada di cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek keandalan fisik sebelum memasuki analisis ekonomi siklus hidup (TCO) pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti amorf dapat dipanaskan ulang seperti baja untuk menghilangkan tegangan mekanis tanpa risiko kristalisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Trade-Off Biaya, Kinerja, dan Total Owning Cost (TCO)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan angka rugi fisika Bab 12–13 dengan ekonomi siklus hidup untuk menunjukkan kapan bahan inti mahal justru jauh lebih menguntungkan.</p>
  <details>
  <summary><h3>A. Konsep Biaya Awal versus Biaya Kepemilikan Total (TCO)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan harga beli awal inti transformator (CAPEX) dari biaya energi rugi sepanjang umur pakai (OPEX).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung TCO sederhana selama masa pakai N tahun dari harga awal dan daya rugi tanpa beban.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 5. | Mengapa transformator jaringan listrik beroperasi 8.760 jam/tahun selama 20–30 tahun; definisi TCO = C<sub>awal</sub> + C<sub>energi,rugi</sub>; perbandingan sederhana indeks harga bahan baku (GOES = 1,0; ferit MnZn ≈ 0,8–1,5; amorf ≈ 1,8–2,5; nanokristalin ≈ 3,5–6,0).</p>
  <h4>Definisi &amp; notasi</h4><p>TCO (Total Cost of Ownership); C<sub>awal</sub> biaya beli/investasi (Rp); P<sub>0</sub> rugi tanpa beban (W); T<sub>umur</sub> masa pakai (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perhitungan sederhana tanpa diskonto bunga: C<sub>rugi</sub> = (P<sub>0</sub>/1.000) × 8.760 × T<sub>umur</sub> × tarif_listrik. Lalu TCO = C<sub>awal</sub> + C<sub>rugi</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi dasar pada tarif Rp 1.500/kWh selama 20 tahun kontinu (175.200 jam): setiap 1 W rugi tanpa beban menghabiskan energi 175,2 kWh, setara biaya Rp 262.800 per watt! Dengan demikian, membuang 100 W terus-menerus selama 20 tahun menelan biaya Rp 26.280.000. Latihan: hitung nilai rupiah per watt selama 25 tahun pada tarif Rp 1.700/kWh.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan nilai waktu uang (*net present value* / faktor kapitalisasi A dan B) dibahas pada subbab C secara ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan parameter fisika rugi W/kg dengan realitas keputusan investasi industri.</p>
  <h4>Kesalahan umum</h4><p>Memilih inti transformator distribusi semata-mata dari harga beli termurah di katalog tanpa menghitung biaya listrik rugi selama 20 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus TCO 20 Tahun: Trafo Distribusi 100 kVA (GOES vs Amorf)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara lengkap titik impas (*payback period*) ketika inti baja silikon GOES diganti logam amorf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi yang dihemat, nilai rupiah 20 tahun, dan lama balik modal selisih harga inti amorf.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; McLyman (2011), Bab 5. | Perbandingan angka nyata Bab 12B: GOES (P<sub>0</sub> = 210 W) vs Amorf (P<sub>0</sub> = 55 W), selisih 155 W; asumsi selisih harga beli awal unit amorf terhadap GOES; perhitungan titik impas dalam tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP<sub>0</sub> = 155 W; payback period = ΔC<sub>awal</sub> / penghematan_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penghematan energi per tahun ΔE<sub>thn</sub> = (ΔP<sub>0</sub>/1.000) × 8.760 kWh, kalikan tarif listrik, lalu bagi ΔC<sub>awal</sub> dengan angka tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih rugi tanpa beban 155 W antara GOES (210 W) dan amorf (55 W) menghemat 1.357,8 kWh/tahun (27.156 kWh selama 20 tahun). Pada tarif Rp 1.500/kWh, penghematan tahunannya ≈ Rp 2.036.700 (total 20 tahun = Rp 40.734.000!). Jika harga trafo amorf Rp 12.000.000 lebih mahal dari GOES, maka balik modal terjadi dalam 12.000.000 / 2.036.700 ≈ 5,9 tahun (sisa 14 tahun menjadi penghematan bersih!). Latihan: hitung payback period jika tarif listrik naik ke Rp 2.000/kWh.</p>
  <h4>Batas Cakupan</h4><p>Asumsi beban dan tarif konstan dipakai untuk kejelasan edukatif; inflasi tarif dan biaya perawatan tidak dimasukkan.</p>
  <h4>Keterkaitan</h4><p>Mengkuantifikasi langsung kesimpulan rekomendasi Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penghematan energi hanya berlaku bila transformator terhubung ke jaringan sepanjang hari (bukan generator darurat).</p>
  </details>
  <details>
  <summary><h3>C. Konsep Kapitalisasi Rugi dan Faktor Nilai Sekarang (NPV)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus baku utilitas listrik yang membobot rugi hari ini versus 20 tahun mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai sekarang (NPV) aliran penghematan rugi tahunan memakai tingkat diskonto r.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 5. | Perbedaan uang Rp 1 juta saat ini vs 20 tahun lagi; rumus faktor anuitas nilai sekarang PVAF = [1 − (1 + r)<sup>−N</sup>] / r; bagaimana tingkat bunga tinggi memperpendek ketertarikan pada investasi inti mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>r tingkat diskonto tahunan (desimal); N umur pakai (tahun); PVAF faktor anuitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai sekarang total penghematan rugi: NPV<sub>rugi</sub> = penghematan_tahunan × [1 − (1 + r)<sup>−N</sup>] / r.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan penghematan tahunan Rp 2.036.700 (subbab B), umur pakai N = 20 tahun, dan tingkat diskonto r = 8% (0,08), faktor anuitasnya PVAF = (1 − 1,08<sup>−20</sup>)/0,08 ≈ 9,818. Maka NPV penghematan rugi ≈ Rp 19.996.000 (tetap melampaui premi harga Rp 12.000.000!). Latihan: hitung ulang NPV jika tingkat diskonto naik menjadi r = 15%.</p>
  <h4>Batas Cakupan</h4><p>Kebijakan subsidi energi dan insentif pajak efisiensi nasional tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam analisis TCO sederhana subbab A–B menjadi standar evaluasi investasi rekayasa daya.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penjumlahan langsung biaya 20 tahun tanpa diskonto dengan nilai sekarang investasi (NPV); nilai riil uang masa depan selalu lebih kecil.</p>
  </details>
  <details>
  <summary><h3>D. Trade-Off Volume, Massa, dan Biaya Tembaga di 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa biaya sistem total di 100 kHz tidak hanya ditentukan harga inti tetapi juga panjang kawat tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak kenaikan B<sub>m</sub> dari ferit ke nanokristalin terhadap penghematan kawat tembaga.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 5. | Hubungan antara ukuran penampang A<sub>e</sub>, panjang lilitan rata-rata (MLT), dan massa tembaga; kapan bahan inti mahal (nanokristalin) mampu menurunkan biaya total sistem karena mengurangi lilitan N, heatsink, dan kotak casing.</p>
  <h4>Definisi &amp; notasi</h4><p>MLT (mean length per turn, m); m<sub>cu</sub> massa kawat tembaga (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya sistem parsial: C<sub>sistem</sub> = C<sub>inti</sub> + C<sub>tembaga</sub> + C<sub>pendingin</sub>, bukan hanya C<sub>inti</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada choke mode bersama (CMC) 10 mH (Bab 11D), inti ferit memerlukan 56 lilitan sementara inti nanokristalin cukup 13 lilitan (panjang kawat tembaga berkurang sekitar 77%!). Jika harga tembaga menghemat Rp 25.000 dan inti nanokristalin lebih mahal Rp 20.000, total biaya bahan justru lebih murah Rp 5.000. Latihan: hitung ulang selisih biaya total apabila harga kawat tembaga naik 40%.</p>
  <h4>Batas Cakupan</h4><p>Biaya tenaga kerja perakitan gulung manual vs mesin otomatis tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan paradoks ekonomi di mana bahan berharga 4× lebih mahal per kg bisa menghasilkan produk akhir yang lebih murah.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga bahan inti mentah tanpa ikut menghitung penghematan tembaga, ukuran PCB, dan pendingin.</p>
  </details>
  <details>
  <summary><h3>E. Jejak Karbon Operasional dari Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan fisika bahan inti langsung dengan dampak lingkungan emisi CO<sub>2</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan emisi CO<sub>2</sub> selama masa pakai transformator akibat pemilihan inti rugi rendah.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13. | Kaitan langsung kWh yang terbuang akibat rugi tanpa beban terhadap emisi pembangkit listrik; faktor emisi jaringan tipikal (~0,7–0,8 kg CO<sub>2</sub>/kWh untuk jaringan berbasis bahan bakar fosil); kontribusi efisiensi inti terhadap target dekarbonisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>EF faktor emisi listrik (kg CO<sub>2</sub>/kWh); emisi_20y = ΔE<sub>20y</sub> × EF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan total energi listrik yang dihemat selama masa pakai ΔE<sub>20y</sub> (kWh) dengan faktor emisi jaringan EF.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan penghematan 27.156 kWh selama 20 tahun per unit trafo distribusi 100 kVA (amorf vs GOES, subbab B) dan asumsi faktor emisi EF = 0,75 kg CO<sub>2</sub>/kWh, satu unit trafo mencegah emisi 20.367 kg CO<sub>2</sub> (~20,4 ton CO<sub>2</sub>!). Untuk 1.000 unit, penghematannya mencapai 20.400 ton CO<sub>2</sub>. Latihan: hitung pengurangan emisi CO<sub>2</sub> tahunan untuk satu unit transformator tersebut.</p>
  <h4>Batas Cakupan</h4><p>Emisi manufaktur baja/amorf (*embodied carbon*) berbeda antar-pabrik sehingga tidak dihitung rinci dalam studi kasus ini.</p>
  <h4>Keterkaitan</h4><p>Menutup dimensi evaluasi biaya–kinerja–keberlanjutan sebelum masuk ke sintesis keputusan lintas aplikasi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira rugi tanpa beban puluhan watt hanya berdampak kecil pada tagihan listrik; dikalikan jutaan transformator di dunia, emisi karbonnya sangat masif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Strategi Keputusan Lintas Aplikasi: Distribusi, SMPS, dan Choke EMI</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip dan angka dari Bab 1–16 ke lima skenario aplikasi nyata agar pembaca dapat langsung memakai diagram alur keputusan pemilihan inti.</p>
  <details>
  <summary><h3>A. Kasus 1: Transformator Distribusi Jala-Jala 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan alur pemilihan inti terbaik untuk sistem listrik gardu dan tiang distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan pilihan antara GOES 0,27 mm, GOES Hi-B 0,23 mm, dan logam amorf beserta justifikasi kuantitatifnya.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; McLyman (2011), Bab 5. | Dominasi operasi kontinu 24/7 dengan beban parsial; prioritas utama: B<sub>s</sub> tinggi, rugi tanpa beban P<sub>0</sub> rendah, dan TCO 20–30 tahun; kapan memilih GOES (ruang terbatas, standar biaya awal rendah) vs logam amorf (efisiensi maksimum, rugi tanpa beban −74%).</p>
  <h4>Definisi &amp; notasi</h4><p>P<sub>0</sub> (W); B<sub>m</sub> (1,3–1,7 T); umur pakai 20–30 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan tiga langkah: (1) kunci f = 50/60 Hz → GOES atau amorf; (2) periksa faktor beban dan jam nyala; (3) uji TCO 20 tahun dengan tarif lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jaringan perumahan dengan faktor beban rata-rata 35% dan jam nyala 8.760 jam/tahun, amorf menghemat 155 W (Rp 40,7 juta selama 20 tahun). Sebaliknya untuk trafo genset darurat yang hanya aktif 20 jam/tahun, GOES standar 0,30 mm jauh lebih hemat karena penghematan listriknya hanya ≈ 3,1 kWh/tahun (Rp 4.650/tahun). Latihan: tentukan bahan inti bagi trafo pembangkit surya yang aktif 10 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Rincian isolasi minyak nabati/mineral dan standar konstruksi gardu dibahas pada Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8, Bab 10, Bab 12, dan Bab 16 menjadi satu keputusan praktis.</p>
  <h4>Kesalahan umum</h4><p>Memasang transformator berinti ferit di tiang listrik distribusi 50 Hz atau memaksa inti amorf pada trafo cadangan darurat yang jarang dinyalakan.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Transformator Catu Daya Switching (SMPS) 100 kHz</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pemilihan inti untuk adaptor konsumen, server, dan konverter EV berfrekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih ferit MnZn atau nanokristalin berdasarkan daya keluaran dan batas suhu ruang kerja.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 14. | Dominasi frekuensi 50–300 kHz; pada daya rendah–menengah (&lt; 1 kW) ferit MnZn tak tertandingi karena murah, mudah dicetak bentuk PQ/ETD/planar, dan rugi rendah di 80–100 °C; pada daya besar (&gt; 10 kW) nanokristalin menawarkan B<sub>s</sub> 3× lebih besar dan tahan suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>f<sub>sw</sub> = 100 kHz; B<sub>m</sub> = 0,10–0,20 T (ferit) vs 0,30–0,40 T (nanokristalin).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring berdasar daya: P &lt; 1 kW → Ferit MnZn; 1–10 kW → evaluasi ferit rugi rendah vs nanokristalin; P &gt; 10 kW dan ruang ketat → nanokristalin unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konverter PFC/LLC server 3 kW @ 100 kHz dengan target ruang sangat tipis, ferit MnZn kelas rendah-rugi (P<sub>v</sub> ≈ 300 kW/m<sup>3</sup> pada 100 °C, 200 mT) cukup dengan 2 inti PQ terangkai seri, menghasilkan rugi inti sekitar 5–6 W total (0,2% dari daya keluaran!). Latihan: bandingkan jumlah lilitan yang dibutuhkan jika sebuah konverter 15 kW memakai ferit (B<sub>m</sub> = 0,18 T) vs nanokristalin (B<sub>m</sub> = 0,36 T) pada A<sub>e</sub> sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kapasitansi antar-belitan dan snubber MOSFET berada di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9, Bab 11, dan Bab 13B–C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan B<sub>s</sub> ferit pada suhu kerja 100 °C saat merancang SMPS berdaya penuh.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Choke Mode Bersama (CMC) dan Filter EMI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bahan ber-μ<sub>r</sub> ultra-tinggi (nanokristalin dan ferit NiZn) mendominasi peredaman derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nanokristalin (10 kHz–10 MHz) atau ferit NiZn (1–100 MHz) berdasarkan spektrum gangguan EMI.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 23. | Sifat arus mode bersama (fluks beban normal saling meniadakan sehingga tidak menjenuhkan inti!); kebebasan memakai inti toroid tertutup ber-μ<sub>r</sub> = 40.000; keunggulan nanokristalin untuk redaman pita lebar rendah–menengah vs NiZn untuk pita MHz.</p>
  <h4>Definisi &amp; notasi</h4><p>I<sub>cm</sub> arus mode bersama; L<sub>cm</sub> induktansi mode bersama (mH); μ<sub>r</sub> = 10.000–50.000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih inti ber-μ<sub>r</sub> tertinggi yang masih efektif di frekuensi gangguan target agar N lilitan sekecil mungkin (meminimalkan kapasitansi parasitik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inverter surya yang mengganggu di frekuensi 150 kHz–5 MHz, satu toroid nanokristalin (μ<sub>r</sub> = 40.000, A<sub>L</sub> = 62,8 μH/N<sup>2</sup>) hanya butuh 13 lilitan untuk L<sub>cm</sub> = 10 mH, dibandingkan ferit MnZn (μ<sub>r</sub> = 2.000) yang butuh 56 lilitan. Hasilnya, kapasitansi parasitik jauh lebih kecil sehingga redaman tetap tajam hingga beberapa megahertz! Latihan: tentukan bahan inti yang tepat jika gangguan EMI terkonsentrasi di frekuensi 50–100 MHz.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan standar emisi CISPR/FCC dibahas pada pengujian kelistrikan (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan keunggulan unik nanokristalin dari Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Memakai inti bercelah udara untuk choke mode bersama; arus beban diferensial sudah saling meniadakan sehingga celah justru merusak nilai μ<sub>e</sub>.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Transformator Arus (CT) Pengukuran dan Proteksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebutuhan linearitas dan galat fase ultra-rendah pada sensor arus AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa permeabilitas awal μ<sub>i</sub> tinggi nanokristalin menghasilkan akurasi kelas 0,2 jauh lebih baik dari GOES.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 13; McLyman (2011), Bab 16. | Prinsip CT: arus eksitasi inti I<sub>m</sub> menjadi sumber utama galat rasio dan galat sudut fase; keunggulan nanokristalin (H<sub>c</sub> &lt; 1 A/m, μ<sub>i</sub> &gt; 40.000) untuk CT meter energi presisi tinggi dan pemutus arus bocor (RCCB).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat rasio ε<sub>I</sub> ≈ I<sub>m</sub>/I<sub>s</sub>; δ<sub>φ</sub> galat sudut fase (menit busur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk meminimalkan galat rasio pengukuran, perkecil arus magnetisasi I<sub>m</sub> = V<sub>beban</sub> / (2π f L<sub>m</sub>) dengan memaksimalkan μ<sub>r</sub> inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada CT 50 Hz dengan beban 1 Ω dan arus sekunder 5 A (V<sub>beban</sub> = 5 V): jika inti GOES (μ<sub>r</sub> = 2.000) memberi arus magnetisasi I<sub>m</sub> = 50 mA (galat 1,0%), maka mengganti ke inti nanokristalin (μ<sub>r</sub> = 40.000) menekan I<sub>m</sub> menjadi 2,5 mA saja (galat turun drastis ke 0,05%!). Latihan: hitung perbandingan sudut galat fase jika beban sekunder diperbesar menjadi 2 Ω.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi akurasi IEC 61869 untuk transformator instrumen berada di cakupan Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kasus langka di frekuensi 50 Hz tempat nanokristalin mengalahkan GOES secara telak karena daya yang ditransfer sangat kecil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti ber-B<sub>s</sub> tertinggi otomatis paling akurat untuk CT pengukuran arus kecil; sebenarnya yang menentukan presisi adalah μ<sub>i</sub> tertinggi di medan lemah.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Alur Keputusan Universal Pemilihan Inti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh buku menjadi algoritma empat gerbang yang mudah dipakai di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan diagram alur 4 gerbang untuk menentukan satu bahan inti terbaik bagi spesifikasi baru mana pun.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), Transformer and Inductor Design Handbook (4th ed.), CRC Press, Bab 2 & Bab 5. | Gerbang 1: Frekuensi kerja f (≤ 400 Hz vs 1–50 kHz vs 50 kHz–1 MHz vs &gt; 1 MHz); Gerbang 2: Bias DC atau penyimpanan energi (celah udara/serbuk vs inti tertutup); Gerbang 3: Daya, batas suhu T<sub>op</sub>, dan B<sub>m</sub>; Gerbang 4: Evaluasi TCO dan biaya sistem total.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan 4 gerbang (f → DC bias → T<sub>op</sub>/P<sub>out</sub> → TCO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan gerbang 1–4 secara berurutan tanpa melompati tahap untuk mengeliminasi bahan yang tidak kompatibel secara fisika sebelum menghitung biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kasus cepat: *transformator pengisi daya cepat EV 22 kW, f = 100 kHz, tanpa bias DC, ruang ketat, T<sub>lingk</sub> = 60 °C*. Gerbang 1 → eliminasi GOES; Gerbang 2 → tanpa celah; Gerbang 3 → daya tinggi dan ruang ketat mengunggulkan nanokristalin terhadap ferit standar; Gerbang 4 → cek penghematan ruang dan pendingin vs harga inti. Latihan: jalankan 4 gerbang yang sama untuk adaptor lampu LED 12 W @ 65 kHz.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus bahan suhu ekstrem (&gt; 200 °C, paduan CoFe/Hiperco) berada di luar empat bahan utama studi kasus ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak sintesis praktis sebelum bab penutup yang merangkum seluruh cabang Elektromagnetisme dalam Bahan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memulai pemilihan inti dari daftar harga bahan mentah (Gerbang 4) sebelum memeriksa frekuensi dan batas fisika (Gerbang 1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ringkasan Integrasi Cabang Elektromagnetisme dalam Bahan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rumpun Elektromagnetisme dalam Bahan Dielektrik dan Magnetik — menyatukan respons dielektrik, magnetik lunak/keras, superkonduktor, satuan SI, dan verifikasi numerik.</p>
  <details>
  <summary><h3>A. Peta Besar Hubungan Konstitutif dalam Bahan: D–E–P dan B–H–M</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan respons bahan listrik (dielektrik) dan magnetik dalam satu simetri konseptual Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pasangan persamaan konstitutif D = ε<sub>0</sub>E + P dan B = μ<sub>0</sub>(H + M) beserta besaran kerentanannya.</p>
  <h4>Poin bahasan</h4><p>Sumber: Jiles, D. (2015), Introduction to Magnetism and Magnetic Materials (3rd ed.), CRC Press, Bab 2; Cullity & Graham (2009), Bab 1. | Tinjauan menyeluruh rumpun bahan: polarisasi listrik P = ε<sub>0</sub> χ<sub>e</sub> E (dielektrik/isolator) versus magnetisasi M = χ<sub>m</sub> H (diamagnet, paramagnet, feromagnet, ferimagnet, superkonduktor); peran ε<sub>r</sub> dan μ<sub>r</sub> dalam modifikasi kecepatan cahaya v = c/√(ε<sub>r</sub> μ<sub>r</sub>) dan impedansi gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>D = ε<sub>0</sub> ε<sub>r</sub> E (C/m<sup>2</sup>); B = μ<sub>0</sub> μ<sub>r</sub> H (T); χ<sub>e</sub> suseptibilitas listrik; χ<sub>m</sub> suseptibilitas magnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai suseptibilitas khas: dielektrik (χ<sub>e</sub> = 1–10<sup>3</sup>), diamagnet biasa (χ<sub>m</sub> ≈ −10<sup>−5</sup>), superkonduktor (χ<sub>m</sub> = −1), paramagnet (χ<sub>m</sub> ≈ +10<sup>−5</sup>), dan bahan inti feromagnetik (χ<sub>m</sub> = 10<sup>3</sup>–10<sup>5</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah inti ferit MnZn dengan μ<sub>r</sub> = 2.000 dan permitivitas relatif ε<sub>r</sub> ≈ 10<sup>5</sup> (pada frekuensi rendah) memiliki kecepatan rambat gelombang elektromagnetik di dalam intinya sebesar v = 3×10<sup>8</sup> / √(2.000 × 10<sup>5</sup>) ≈ 21,2 km/s (lebih dari 14.000× lebih lambat dari ruang hampa!). Latihan: hitung impedansi gelombang intrinsik η = √(μ/ε) dibandingkan ruang hampa η<sub>0</sub> ≈ 377 Ω.</p>
  <h4>Batas Cakupan</h4><p>Rincian mekanisme polarisasi dipol dielektrik merujuk kembali ke buku dielektrik pada rumpun yang sama.</p>
  <h4>Keterkaitan</h4><p>Menyatukan benang merah konseptual seluruh buku di dalam Rumpun Elektromagnetisme dalam Bahan Dielektrik dan Magnetik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan penulisan tanda pada hubungan konstitutif SI antara listrik (P ditambahkan ke ε<sub>0</sub>E) dan magnetik (M berada di dalam kurung μ<sub>0</sub>(H + M)).</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Respons Magnetik: dari Diamagnetisme ke Feromagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh kelas bahan magnetik yang telah dipelajari lintas buku rumpun ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memposisikan superkonduktor (Buku 15), magnet permanen, dan empat inti transformator (Buku 17) pada satu peta spektrum χ<sub>m</sub>.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Bab 1 & Bab 13. | Pengelompokan utuh berdasarkan orde χ<sub>m</sub> dan sifat histeresis: (1) superkonduktor (χ<sub>m</sub> = −1, pengusiran fluks); (2) dia/paramagnet (lemah, linear); (3) magnet lunak/inti transformator (χ<sub>m</sub> besar, H<sub>c</sub> kecil); (4) magnet permanen keras (H<sub>c</sub> sangat besar, loop lebar).</p>
  <h4>Definisi &amp; notasi</h4><p>χ<sub>m</sub> = M/H; H<sub>c</sub> koersivitas (A/m); luas loop B–H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua sumbu klasifikasi (tanda/besaran χ<sub>m</sub> dan lebar koersivitas H<sub>c</sub>) untuk menempatkan setiap bahan ke fungsinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kontras ekstrem: superkonduktor mengusir medan sempurna (χ<sub>m</sub> = −1, Buku 15), inti transformator nanokristalin menarik dan membalik fluks dengan hambatan minimal (χ<sub>m</sub> ≈ 40.000, H<sub>c</sub> &lt; 1 A/m, Buku 17), sementara magnet permanen NdFeB mengunci medan kuat permanen (H<sub>c</sub> &gt; 10<sup>6</sup> A/m). Latihan: hitung perbandingan orde kerentanan antara nanokristalin dan diamagnet bismut (χ<sub>m</sub> ≈ −1,6 × 10<sup>−4</sup>).</p>
  <h4>Batas Cakupan</h4><p>Kajian spin kuantum bahan antiferomagnetik dan multiferroik berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara eksplisit Buku 17 dengan Buku 15 (Superkonduktor) dan Buku 13–14 dalam satu rumpun utuh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti feromagnetik transformator harus 'menyimpan' magnetisme permanen; justru inti transformator wajib bersifat lunak agar cepat demagnetisasi tiap setengah siklus.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Satuan SI versus Gaussian-cgs pada Bahan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga pembaca agar tidak keliru faktor 4π saat membaca buku teks klasik atau jurnal lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi B, H, dan kerapatan rugi daya antara sistem SI dan sistem cgs/Oersted/Gauss.</p>
  <h4>Poin bahasan</h4><p>Sumber: Cullity, B. D., & Graham, C. D. (2009), Wiley-IEEE Press, Lampiran Satuan; Jiles (2015), Bab 2. | Hubungan kunci: 1 T = 10<sup>4</sup> G (Gauss); 1 A/m = 4π × 10<sup>−3</sup> Oe (Oersted), sehingga 1 Oe ≈ 79,58 A/m; B = μ<sub>0</sub>(H + M) [SI] vs B = H + 4πM [cgs]; energi per volume 1 J/m<sup>3</sup> = 10 erg/cm<sup>3</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p>T vs G; A/m vs Oe; W/m<sup>3</sup> vs mW/cm<sup>3</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan nilai Tesla dengan 10<sup>4</sup> untuk memperoleh Gauss; bagi nilai A/m dengan 79,577 untuk memperoleh Oersted.</p>
  <h4>Contoh &amp; latihan</h4><p>Medan koersif GOES sebesar H<sub>c</sub> = 20 A/m setara dengan 20 / 79,577 ≈ 0,251 Oe. Kerapatan fluks saturasi ferit B<sub>s</sub> = 0,45 T setara dengan 4.500 G. Demikian pula rugi inti 400 kW/m<sup>3</sup> sama persis dengan 400 mW/cm<sup>3</sup>. Latihan: konversikan B<sub>s</sub> baja silikon (2,00 T) ke Gauss dan H<sub>c</sub> nanokristalin (0,8 A/m) ke Oersted.</p>
  <h4>Batas Cakupan</h4><p>Satuan imperial lama (W/lb dan lines/in<sup>2</sup>) hanya disinggung sebagai catatan literatur katalog Amerika lawas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman normalisasi grafik datasheet pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1 W/kg sama nilainya di semua bahan tanpa mengalikan densitas massa jenis ρ<sub>m</sub> masing-masing bahan.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Induk Perbandingan Empat Bahan Inti Transformator</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan satu matriks referensi puncak yang merangkum seluruh data kuantitatif dari Bab 1–17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi keempat bahan inti secara cepat pada 8 parameter utama.</p>
  <h4>Poin bahasan</h4><p>Sumber: McLyman, C. W. T. (2011), CRC Press, Bab 2; Cullity & Graham (2009), Bab 13. | Perbandingan terpadu GOES, Ferit MnZn, Logam Amorf Fe, dan Nanokristalin pada: B<sub>s</sub> (T), μ<sub>r</sub>, H<sub>c</sub> (A/m), ρ (Ω·m), ketebalan d, T<sub>c</sub> (°C), frekuensi optimum, serta magnetostriksi λ<sub>s</sub> (ppm).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 4 bahan × 8 parameter fisik &amp; operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks sebagai lembar cek tunggal sebelum menjalankan perhitungan rinci Faraday (Bab 2), Bertotti (Bab 7), dan TCO (Bab 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan cepat: GOES (B<sub>s</sub> ≈ 2,0 T, ρ ≈ 5×10<sup>−7</sup> Ω·m, T<sub>c</sub> ≈ 745 °C, 50/60 Hz); Amorf Fe (1,56 T, 1,3×10<sup>−6</sup> Ω·m, 395 °C, 50 Hz–20 kHz, λ<sub>s</sub> ≈ 27 ppm); Nanokristalin (1,25 T, 1,2×10<sup>−6</sup> Ω·m, 570 °C, 10–100 kHz &amp; CT/CMC, λ<sub>s</sub> &lt; 2 ppm); Ferit MnZn (0,45 T, 1–10 Ω·m, 210 °C, 20–500 kHz). Latihan: pilih pasangan dua bahan terbaik untuk pita frekuensi 50 Hz, 10 kHz, dan 100 kHz.</p>
  <h4>Batas Cakupan</h4><p>Nilai angka adalah nilai representatif kelas bahan komersial dan wajib diverifikasi terhadap datasheet aktual saat produksi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh data terpisah dari Bab 3, Bab 8–11, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu bahan sebagai pemenang mutlak tanpa melihat frekuensi operasi.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Besar: Menjembatani Fisika Dasar ke Rekayasa Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana hukum Maxwell dan fisika bahan langsung melahirkan efisiensi listrik global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai rantai sebab-akibat dari sifat mikroskopik bahan hingga penghematan energi dan emisi karbon.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti (1988); Cullity & Graham (2009); Jiles (2015); McLyman (2011). | Alur kausal lengkap: struktur mikro/domain (Buku 13–14) → sifat makroskopik B<sub>s</sub>, μ<sub>r</sub>, H<sub>c</sub>, ρ (Bab 3) → hukum Faraday &amp; mekanisme rugi Steinmetz/Bertotti (Bab 2, 5–7) → seleksi bahan 50 Hz vs 100 kHz (Bab 8–13) → verifikasi Epstein &amp; TCO/emisi CO<sub>2</sub> (Bab 14–17).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai fisika → model rugi → pemilihan bahan → dampak energi &amp; TCO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap keputusan rekayasa dengan empat pertanyaan penutup: apa f dan B<sub>m</sub>-nya; berapa P<sub>h</sub> + P<sub>c</sub> + P<sub>exc</sub>-nya; apakah aman terhadap T<sub>c</sub> dan bias DC; serta berapa TCO 20 tahunnya?</p>
  <h4>Contoh &amp; latihan</h4><p>Rekap kunci numerik buku: GOES 50 Hz (1,5 T) → A<sub>e</sub> = 30,03 cm<sup>2</sup> vs ferit 50 Hz → 128,70 cm<sup>2</sup>; di 100 kHz, ferit hanya 0,113 cm<sup>2</sup> dengan δ = 35,6 mm; penghematan 155 W amorf vs GOES menghasilkan 27.156 kWh (Rp 40,7 juta dan ~20,4 ton CO<sub>2</sub>) per trafo 100 kVA selama 20 tahun. Latihan sintesis: tuliskan esai 1 halaman mengenai peran fisika bahan magnetik dalam transisi energi listrik dunia.</p>
  <h4>Batas Cakupan</h4><p>Rangkuman ini bersifat integratif dan tidak menggantikan standar desain keselamatan instalasi listrik Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Menutup narasi utama seluruh 18 bab sebelum panduan verifikasi numerik Python di subbab F.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan teori elektromagnetisme di kelas dari kalkulasi nyata energi dan biaya di industri.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Numerik Berbasis Skema Python untuk Perhitungan Rugi Inti</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan komputasi ringan bagi pembaca untuk menguji rumus Faraday, skin depth, eddy klasik, dan TCO secara mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skrip Python singkat untuk membandingkan P<sub>e</sub> klasik, δ, dan A<sub>e</sub> lintas keempat bahan pada frekuensi berapa pun.</p>
  <h4>Poin bahasan</h4><p>Sumber: Bertotti, G. (1988); McLyman, C. W. T. (2011), CRC Press, Bab 2. | Struktur skrip Python verifikasi: (1) definisi konstanta μ<sub>0</sub> dan kamus sifat keempat bahan; (2) fungsi `hitung_Ae(Vrms, f, N, Bm)`; (3) fungsi `hitung_skin_depth(rho, f, mur)`; (4) fungsi `hitung_eddy_klasik(d, f, Bm, rho, densitas)`; (5) uji silang nilai 50 Hz, 60 Hz, dan 100 kHz.</p>
  <h4>Definisi &amp; notasi</h4><p>Array parameter bahan, deviasi relatif &lt; 0,1% terhadap tabel buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah algoritma: definisikan grid frekuensi `f_list = [50, 60, 400, 10000, 100000]`, iterasikan seluruh bahan, cetak rasio d/(2δ) untuk memberi tanda peringatan pelisutan kulit bila d &gt; 2δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh hasil pemeriksaan numerik untuk GOES d = 0,23 mm (ρ = 5×10<sup>−7</sup> Ω·m, μ<sub>r</sub> = 2.000, ρ<sub>m</sub> = 7.650 kg/m<sup>3</sup>) pada 50 Hz, 1,50 T: δ = 1,125 mm (rasio d/(2δ) = 0,102 ≪ 1, penetrasi penuh!) dan P<sub>e</sub> = 0,128 W/kg. Pada 100 kHz, δ menyusut menjadi 0,0252 mm (d/(2δ) = 4,56 &gt; 1, pelisutan parah!). Latihan: tambahkan fungsi `hitung_tco(P0_a, P0_b, selisih_harga, tarif, tahun)` untuk memplot titik impas terhadap tarif listrik Rp 1.000–Rp 2.500/kWh.</p>
  <h4>Batas Cakupan</h4><p>Skrip verifikasi analitik ini tidak menggantikan simulasi medan elektromagnetik elemen hingga (FEA 2D/3D) untuk desain geometri sudut inti.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 17 dengan keterampilan verifikasi komputasional mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rumus pelat tipis P<sub>e</sub> = π<sup>2</sup>d<sup>2</sup>f<sup>2</sup>B<sub>m</sub><sup>2</sup>/(6ρ) tanpa terlebih dulu memeriksa apakah syarat d &lt; 2δ masih terpenuhi.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Bertotti, G. (1988).</strong> "General properties of power losses in soft ferromagnetic materials." <em>IEEE Transactions on Magnetics</em>, 24(1), 621–630. DOI: <a href="http://dx.doi.org/10.1109/20.43994">10.1109/20.43994</a>.</li>
  <li><strong>Cullity, B. D., &amp; Graham, C. D. (2009).</strong> <em>Introduction to Magnetic Materials</em> (2nd ed.). Wiley-IEEE Press. ISBN: 978-0-471-47741-9 / 978-0-470-38631-6. URL: <a href="https://www.wiley.com/en-us/shop/general-introductory-materials-science/introduction-to-magnetic-materials-2nd-edition-p-9780471477419">Wiley</a>.</li>
  <li><strong>IEC 60404-2 (1996+A1:2008).</strong> <em>Magnetic materials — Part 2: Methods of measurement of the magnetic properties of electrical steel strip and sheet by means of an Epstein frame</em>. International Electrotechnical Commission. URL: <a href="https://cdn.standards.iteh.ai/samples/16972/d809dcd040e043339ad6173768907aaa/IEC-60404-2-1996-AMD1-2008-CSV.pdf">iTeh Standards Preview</a>.</li>
  <li><strong>Jiles, D. (2015).</strong> <em>Introduction to Magnetism and Magnetic Materials</em> (3rd ed.). CRC Press. ISBN: 978-1-4822-3890-7 / 978-1-4822-3887-7. URL: <a href="https://books.google.com/books/about/Introduction_to_Magnetism_and_Magnetic_M.html?id=z-UmEAAAQBAJ">Google Books</a>.</li>
  <li><strong>McLyman, C. W. T. (2011).</strong> <em>Transformer and Inductor Design Handbook</em> (4th ed.). CRC Press. ISBN: 978-1-4398-3687-3. URL: <a href="https://www.routledge.com/Transformer-and-Inductor-Design-Handbook/McLyman/p/book/9781439836873">Routledge / CRC Press</a>.</li>
  <li><strong>Steinmetz, C. P. (1892).</strong> "On the law of hysteresis." <em>Transactions of the American Institute of Electrical Engineers</em>, 9, 3–64. URL: <a href="https://edlab.wdfiles.com/local--files/pionering-papers/Steinmetz_1892.pdf">Arsip Klasik (PDF)</a>.</li>
</ol>
