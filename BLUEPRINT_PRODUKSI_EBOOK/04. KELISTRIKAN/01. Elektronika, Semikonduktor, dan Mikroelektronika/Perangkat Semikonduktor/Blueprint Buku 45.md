<h1>Thyristor: SCR, TRIAC, dan DIAC</h1>

<h2>Daftar Bab Buku 45</h2>

<p><strong>Batas Cakupan:</strong> PNPN structure; SCR triggering; latching current; TRIAC (bidirectional); DIAC (trigger); aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

<p><strong>Sumber Utama:</strong> <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>; <a href="https://www.st.com/resource/en/datasheet/tn1625.pdf">STMicroelectronics TN1625/TYN616/TYN816</a>; <a href="https://www.ween-semi.com/products/thyristors-triacs/scrs/363">WeEn Semiconductors BT151-800R</a>; <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>; <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>; <a href="https://www.mouser.com/datasheet/2/308/1/mcr100_d-1193347.pdf">onsemi MCR100 Series</a>.</p>

<details>
<summary><h2>Bab 1: Pengantar Keluarga Thyristor dan Posisi dalam Elektronika Daya</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka memetakan keluarga thyristor dasar (SCR, TRIAC, DIAC), membedakan karakter sakelar terkunci (latching) dari transistor linier/switching, serta menetapkan konteks kontrol daya AC industri dan rumah tangga.</p>

  <details>
  <summary><h3>A. Definisi Thyristor dan Sifat Sakelar Terkunci (Latching)</h3></summary>
  <p><strong>Catatan:</strong> Mulai dari istilah asal thyristor (thyratron + transistor) untuk menekankan operasi bistabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami bahwa thyristor adalah sakelar semikonduktor empat lapisan yang mengunci diri setelah dipicu dan hanya padam bila arus utama turun di bawah arus penahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Keluarga thyristor inti pada buku ini: SCR (searah), TRIAC (dua arah), dan DIAC (dioda pemicu simetris tanpa gate).</li>
<li>Perbedaan fundamental dari BJT, MOSFET, dan IGBT: gate hanya menentukan momen penyalaan (turn-on), bukan mempertahankan status ON.</li>
<li>Nilai tipikal daya SCR TYN612: IT(RMS) = 12 A, VDRM/VRRM = 600 V pada kemasan TO-220AB.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Thyristor adalah perangkat semikonduktor bistabil berbasis struktur PNPN yang memiliki dua keadaan stabil: memblokir (OFF, impedansi tinggi) dan menghantar (ON, jatuh tegangan rendah sekitar 0,85–1,6 V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>P(ON) = VT × IT untuk estimasi cepat rugi konduksi sesaat pada kondisi menghantar.</li><li>I_T &gt; I_L diperlukan saat pulsa gate dilepas agar kondisi ON bertahan (terkunci).</li><li>Pemadaman terjadi apabila I_T &lt; I_H selama durasi melebihi waktu pemulihan t_q.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SCR TYN612 memiliki VTM maksimum 1,6 V pada arus puncak 24 A sesaat (tp = 380 µs). Hitung disipasi daya sesaat selama pulsa tersebut. [Jawaban: P = 1,6 V × 24 A = 38,4 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi Bab 2 (struktur PNPN) dan Bab 4 (karakteristik V-I).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal gate SCR harus terus-menerus dipertahankan seperti basis BJT atau gate MOSFET agar perangkat tetap menyala.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan SCR, TRIAC, dan DIAC dalam Sistem Daya AC</h3></summary>
  <p><strong>Catatan:</strong> Sajikan tabel ringkas arah konduksi, jumlah terminal, dan peran rangkaian masing-masing perangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih anggota keluarga thyristor yang tepat berdasarkan polaritas arus beban dan kebutuhan pemicuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>SCR: 3 terminal (Anode A, Cathode K, Gate G), konduksi satu arah (unidirectional), cocok untuk penyearah terkendali dan proteksi crowbar.</li>
<li>TRIAC: 3 terminal (A1/MT1, A2/MT2, Gate G), konduksi dua arah (bidirectional) sehingga mengendalikan kedua setengah siklus AC.</li>
<li>DIAC: 2 terminal (A1, A2 atau MT1, MT2) tanpa gate; menyala simetris saat tegangan melampaui breakover voltage VBO (misal DB3: 28–36 V).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah konduksi menyatakan polaritas arus utama yang dapat dihantarkan: searah (kuadran I saja pada SCR) atau dua arah (kuadran I dan III pada TRIAC/DIAC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih SCR jika beban membutuhkan penyearahan setengah/penuh atau arus besar dengan imunitas dV/dt tinggi.</li><li>Pilih TRIAC jika beban AC satu fasa dikontrol fasa atau ON/OFF langsung hingga kelas puluhan ampere (contoh BTA16: 16 A RMS).</li><li>Pasangkan DIAC secara seri dengan gate TRIAC untuk menghasilkan pulsa pemicu simetris yang tajam.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan 220 V RMS 50 Hz, berapa kali tegangan melewati nol per detik sehingga memberi kesempatan komutasi alami pada TRIAC? [Jawaban: 2 × 50 Hz = 100 kali per detik (setiap 10 ms)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengantar dengan Bab 11 (TRIAC) dan Bab 15 (DIAC).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu SCR tunggal di jalur AC langsung tanpa jembatan dioda atau antiparalel sehingga setengah siklus negatif hilang.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Thyristor Tetap Unggul untuk Kontrol Daya AC</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan ketangguhan arus lonjakan (surge), biaya per ampere, dan kesederhanaan kontrol fasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan alasan rekayasa di balik penggunaan luas SCR dan TRIAC dibandingkan MOSFET/IGBT pada beban AC frekuensi jala-jala.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kemampuan lonjakan arus (ITSM) sangat tinggi dibanding ukuran silikon: BTA16 (16 A RMS) menahan 160 A selama satu siklus 20 ms.</li>
<li>Jatuh tegangan konduksi rendah dan stabil (Vt0 sekitar 0,85 V, Rd = 25–30 mΩ) meminimalkan rugi konduksi.</li>
<li>Komutasi alami pada zero-crossing AC jala-jala menghilangkan kebutuhan rangkaian driver gate berkecepatan tinggi.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lonjakan arus didefinisikan sebagai perbandingan arus puncak non-repetitif ITSM terhadap arus nominal RMS IT(RMS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rasio surge = ITSM / IT(RMS).</li><li>I2t fusing = 0,5 × ITSM^2 × t_p untuk pendekatan pulsa setengah sinus.</li><li>Bandingkan tegangan puncak jala-jala Vpk = √2 × VRMS terhadap VDRM dengan margin minimal 2×.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio lonjakan arus ITSM/IT(RMS) untuk TRIAC BTA16 (ITSM = 160 A, IT(RMS) = 16 A). [Jawaban: 160 A / 16 A = 10 kali arus nominal]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan Bab 10 (I2t dan surge) serta Bab 18 (proteksi sekring cepat).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rating ITSM sebagai batas arus operasi kontinu dalam perhitungan heatsink atau kabel.</p>

  </details>

  <details>
  <summary><h3>D. Konvensi Terminal, Kemasan Industri, dan Penandaan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Kenalkan kemasan TO-92, TO-220AB, TO-220AB insulated, DPAK, D2PAK, dan DO-35.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi terminal Anode, Cathode, A1, A2, dan Gate serta memahami isolasi tab pada kemasan standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>MCR100-8 (0,8 A sensitive SCR) umumnya dikemas dalam TO-92 untuk pemicuan langsung mikrokontroler.</li>
<li>TYN612 (12 A SCR) tersedia pada TO-220AB, DPAK, D2PAK, dan IPAK dengan tab terhubung ke Anode.</li>
<li>BTA16 menggunakan tab terisolasi keramik internal berating 2500 VRMS (UL1557 file E81734), sedangkan BTB16 memiliki tab tidak terisolasi yang terhubung ke A2.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi tab adalah ketahanan tegangan dielektrik antara badan logam pendingin (tab) dan terminal daya utama di dalam kemasan komponen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa kode BTA (terisolasi) vs BTB (tidak terisolasi) sebelum memasang ke heatsink bersama tanpa isolator mika.</li><li>Pada TO-220AB SCR TYN612, susunan kaki standar dari depan (kiri ke kanan): K - A - G.</li><li>Pada TO-220AB TRIAC BTA16, susunan kaki standar dari depan (kiri ke kanan): A1 - A2 - G.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah heatsink dipasang bersama dua BTA16 tanpa pad isolator. Berapa batas tegangan isolasi tab BTA16 menurut datasheet STMicroelectronics DS2114? [Jawaban: 2500 VRMS (terisolasi internal)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung praktik perakitan pada Bab 5, Bab 11, dan Bab 20 (manajemen termal).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar kemasan BTB16 ke heatsink BTA16 yang terhubung ke sasis/ground sehingga menimbulkan hubung singkat fasa ke tanah.</p>

  </details>

  <details>
  <summary><h3>E. Peta Aplikasi Kontrol Daya AC dari Rumah Tangga hingga Industri</h3></summary>
  <p><strong>Catatan:</strong> Kelompokkan aplikasi menjadi kontrol fasa (phase angle) dan pensaklaran ON/OFF (integral cycle/zero-crossing).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami perbedaan prinsip antara peredupan fasa untuk lampu/motor dan pensaklaran zero-crossing untuk pemanas resistif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kontrol sudut fasa (phase angle): menunda penyalaan sebesar sudut α pada setiap setengah siklus untuk mengatur daya efektif (contoh dimmer lampu, kendali kecepatan motor universal).</li>
<li>Kontrol ON/OFF (zero-crossing / burst firing): menyambung dan memutus beban tepat saat tegangan mendekati nol untuk meminimalkan interferensi elektromagnetik (EMI).</li>
<li>Aplikasi proteksi: rangkaian crowbar tegangan lebih (TYN612/BT151-800R) yang segera memicu sekring jika tegangan rel DC melampaui batas.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut penyalaan α adalah jeda fasa (0°–180° atau 0–π radian) sejak zero-crossing tegangan AC hingga thyristor mulai menghantar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Sudut konduksi θ = 180° − α.</li><li>Untuk beban resistif murni dengan kontrol fasa simetris, V_RMS(beban) = V_s × √[(π − α + 0,5 sin 2α) / π].</li><li>Pada α = 0°, daya beban 100%; pada α = 90°, daya beban tepat 50%.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan AC 230 V RMS beban resistif, berapa tegangan efektif beban jika sudut penyalaan α = 90° (π/2 rad)? [Jawaban: 230 × √((π/2 + 0)/π) = 230 × √0,5 = 162,6 V RMS]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar bagi Bab 16 (RC phase shift) dan Bab 17 (aplikasi kontrol daya AC).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kontrol sudut fasa tanpa filter EMI pada pemanas resistif berdaya besar padahal burst firing zero-crossing jauh lebih bersih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fisika dan Struktur Empat Lapisan PNPN</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah struktur semikonduktor PNPN yang membentuk tiga sambungan P-N (J1, J2, J3) dan menjelaskan bagaimana lapisan-lapisan tersebut menciptakan blokir maju, blokir mundur, serta konduksi regeneratif.</p>

  <details>
  <summary><h3>A. Susunan Lapisan P1-N1-P2-N2 dan Profil Doping</h3></summary>
  <p><strong>Catatan:</strong> Uraikan ketebalan relatif dan konsentrasi doping tiap lapisan silikon dari Anode hingga Cathode.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan urutan lapisan P1-N1-P2-N2 beserta posisi terminal Anode, Cathode, dan Gate.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Anode (A) terhubung ke lapisan P1 yang di-doping tinggi (P+).</li>
<li>Lapisan N1 berfungsi sebagai daerah drift lebar dengan doping rendah (N−) untuk menahan tegangan blokir tinggi (600–1000 V pada TYN612/TYN812/TYN1012).</li>
<li>Lapisan P2 (gate) di-doping sedang, sedangkan Cathode (K) pada lapisan N2 di-doping sangat tinggi (N+).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur PNPN adalah tumpukan empat wilayah semikonduktor bergantian tipe-P dan tipe-N yang membentuk tiga sambungan internal secara seri: J1 (P1-N1), J2 (N1-P2), dan J3 (P2-N2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Total sambungan = 3 (J1, J2, J3) pada 4 lapisan (P1-N1-P2-N2).</li><li>Lebar lapisan N1 meningkat sebanding dengan kebutuhan tegangan blokir VDRM/VRRM.</li><li>Terminal Gate selalu diakses dari lapisan P2 yang berada dekat Cathode N2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada struktur P1-N1-P2-N2, jika tegangan Anode dibuat positif terhadap Cathode, tentukan status bias ketiga sambungan J1, J2, dan J3. [Jawaban: J1 bias maju, J2 bias mundur (menahan tegangan), J3 bias maju]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis model dua transistor pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan terminal Gate ke lapisan N1 dalam skema dasar SCR konvensional sehingga salah memprediksi polaritas pemicuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme Blokir Maju (Forward Blocking) pada Sambungan J2</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pembentukan daerah deplesi di J2 yang menahan sebagian besar tegangan VAK positif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti bahwa meskipun J1 dan J3 bias maju, arus bocor IDRM tetap sangat kecil karena J2 berada dalam bias mundur.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada kondisi VAK &gt; 0 tanpa arus gate, J2 terbias mundur dan melebar ke lapisan N1 yang ber-doping ringan.</li>
<li>Hanya arus bocor pembawa minoritas (IDRM) yang mengalir melintasi J2 sebelum terjadi pemicuan atau breakover.</li>
<li>Pada TYN612, IDRM maksimum pada Tj = 125 °C dibatasi pada kisaran miliampere rendah.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Forward blocking adalah keadaan impedansi tinggi saat VAK &gt; 0 di bawah VBO dan gate belum dipicu, sehingga seluruh tegangan jatuh hampir seluruhnya di sambungan J2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>VAK ≈ VJ2 karena tegangan maju J1 dan J3 jauh lebih kecil dibanding tegangan blokir.</li><li>Arus bocor meningkat tajam seiring kenaikan suhu sambungan Tj.</li><li>Panjang daerah deplesi W proporsional terhadap √(VAK / ND).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan jatuh maju J1 dan J3 masing-masing hanya 0,3 V pada arus bocor kecil sementara VAK = 310 V, berapakah tegangan yang ditahan sambungan tengah J2? [Jawaban: VJ2 = 310 − 0,3 − 0,3 = 309,4 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas VDRM pada Bab 4 dan pemicuan termal pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bias maju pada dua sambungan luar otomatis membuat arus besar mengalir dari Anode ke Cathode.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme Blokir Mundur (Reverse Blocking) pada J1 dan J3</h3></summary>
  <p><strong>Catatan:</strong> Analisis mengapa sambungan J1 menjadi penahan utama tegangan balik dibanding J3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan struktur PNPN menahan tegangan negatif tinggi VRRM pada polaritas Anode-Cathode terbalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika VAK &lt; 0, sambungan J2 terbias maju sedangkan J1 dan J3 terbias mundur.</li>
<li>Sambungan J3 (P2-N2+) memiliki doping tinggi di kedua sisi sehingga tegangan tembusnya rendah (sekitar 5–20 V; VRGM TYN612 dibatasi 5 V).</li>
<li>Oleh karena itu, sambungan J1 (P1+-N1−) dirancang untuk menahan hampir seluruh tegangan blokir mundur VRRM (600–1000 V).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reverse blocking adalah keadaan impedansi tinggi saat VAK &lt; 0 (Anode negatif terhadap Cathode) hingga batas VRRM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>VRRM ≤ V_breakdown(J1).</li><li>Jaga tegangan mundur gate-cathode |V_GK| &lt; VRGM (5 V maksimum pada TYN612).</li><li>Arus bocor balik maksimum disebut IRRM (2 mA maksimum pada Tj = 125 °C untuk TYN612).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada TYN612, batas IRRM pada Tj = 125 °C dan tegangan blokir 600 V adalah 2 mA. Hitung daya rugi bocor balik maksimum sesaat pada puncak 600 V. [Jawaban: P = 600 V × 0,002 A = 1,2 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan perlindungan gate dari tegangan balik pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan tegangan negatif tinggi (&gt;5 V) pada gate ke katoda SCR yang dapat merusak sambungan J3.</p>

  </details>

  <details>
  <summary><h3>D. Injeksi Pembawa Muatan dan Keadaan Konduksi Penuh</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan perubahan status J2 dari bias mundur menjadi bias maju saat thyristor jenuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa jatuh tegangan total ON-state hanya sebesar satu sambungan PN ditambah tegangan saturasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat arus gate membanjiri lapisan P2 dengan hole, elektron diinjeksi dari N2 melintasi J3 lalu berdifusi ke J2 dan disapu medan listrik menuju N1.</li>
<li>Elektron yang masuk ke N1 memicu injeksi hole tambahan dari P1 melintasi J1 yang kembali ke P2, membentuk siklus penguatan mandiri.</li>
<li>Ketika ketiga sambungan J1, J2, dan J3 semuanya bias maju, tegangan maju total VTM ≈ VJ1 − VJ2 + VJ3 ≈ Vt0 + IT × Rd.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan ON (konduksi penuh) terjadi ketika ketiga sambungan berada dalam bias maju sehingga resistansi diferensial jatuh drastis menjadi beberapa puluh miliohm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>V_T(IT) = V_t0 + R_d × I_T.</li><li>Untuk TYN612 pada Tj = 125 °C: V_t0 = 0,85 V max, R_d = 30 mΩ max.</li><li>Untuk BTA16 pada Tj = 125 °C: V_t0 = 0,85 V max, R_d = 25 mΩ max.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan model linear maksimum TYN612 (Vt0 = 0,85 V, Rd = 30 mΩ) pada Tj = 125 °C, hitung VTM ketika arus puncak IT = 20 A. [Jawaban: VTM = 0,85 V + (0,030 Ω × 20 A) = 1,45 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan disipasi daya konduksi di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan tegangan maju ketiga sambungan (3 × 0,7 V = 2,1 V) tanpa memperhitungkan polaritas berlawanan sambungan J2.</p>

  </details>

  <details>
  <summary><h3>E. Peran Cathode Shorts dalam Meningkatkan Imunitas dV/dt</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan secara intuitif bagaimana hubung singkat mikro antara N2 dan P2 membuang arus kapasitif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami kompromi antara sensitivitas gate (IGT) dan kekebalan terhadap pemicuan palsu dV/dt.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kapasitansi sambungan J2 menghasilkan arus perpindahan i_C = C_J2 × dV/dt ketika tegangan naik cepat.</li>
<li>Cathode shorts adalah jalur resistif paralel yang mengarahkan arus kapasitif dari P2 langsung ke metallisasi Cathode tanpa melintasi sambungan J3.</li>
<li>SCR sensitif (MCR100-8, IGT kecil) memiliki sedikit cathode shorts sehingga imunitas dV/dt lebih rendah (20 V/µs min @ 110 °C) dibanding SCR standar TYN612 (200 V/µs min @ 125 °C).</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/308/1/mcr100_d-1193347.pdf">onsemi MCR100 Series</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cathode shorts adalah struktur metalisasi yang menghubungkan sebagian wilayah P2 langsung ke Cathode sehingga bertindak seperti resistor internal RGK terintegrasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>i_C = C_J2 × (dV/dt).</li><li>Arus bocor tidak menyalakan J3 selama i_C × R_short &lt; 0,6 V.</li><li>Menambah resistor eksternal RGK (misal 220 Ω–1 kΩ) meniru efek cathode shorts untuk SCR gerbang sensitif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitansi sambungan J2 adalah 50 pF dan tegangan naik pada laju 200 V/µs, hitung arus perpindahan kapasitif yang muncul. [Jawaban: i_C = 50e-12 F × 200e6 V/s = 10 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan Bab 8 (pemicuan dV/dt) dan Bab 13 (TRIAC snubberless).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa SCR dengan IGT paling kecil selalu lebih baik, tanpa menyadari kerentanan dV/dt-nya terhadap derau jala-jala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Model Analog Dua Transistor (PNP-NPN) dan Umpan Balik Regeneratif</h2></summary>

<p><em>Konteks bab:</em> Bab ini membelah struktur PNPN menjadi pasangan komplementer transistor PNP (Q1) dan NPN (Q2) untuk menurunkan syarat penguncian regeneratif secara matematis.</p>

  <details>
  <summary><h3>A. Pemisahan Struktur PNPN Menjadi Transistor Q1 (PNP) dan Q2 (NPN)</h3></summary>
  <p><strong>Catatan:</strong> Buat pemetaan tegas setiap lapisan silikon terhadap emitor, basis, dan kolektor Q1 dan Q2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar rangkaian ekuivalen dua transistor untuk SCR dari struktur empat lapisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Q1 (PNP): Emitor = P1 (Anode), Basis = N1, Kolektor = P2 (Gate).</li>
<li>Q2 (NPN): Emitor = N2 (Cathode), Basis = P2 (Gate), Kolektor = N1.</li>
<li>Basis Q1 terhubung langsung ke kolektor Q2, dan basis Q2 terhubung langsung ke kolektor Q1 membentuk loop umpan balik positif.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model dua transistor merepresentasikan interaksi arus pembawa minoritas dalam PNPN sebagai dua transistor BJT komplementer yang saling mengunci.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_B1 = I_C2 dan I_B2 = I_C1 + I_G.</li><li>I_E1 = I_A (arus Anode) dan I_E2 = I_K = I_A + I_G (arus Cathode).</li><li>Total arus yang melintasi batas pemisah: I_A = I_C1 + I_C2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dua transistor yang sedang menghantar dengan IA = 500 mA dan pulsa gate IG = 15 mA, berapakah besar arus Cathode IK? [Jawaban: IK = IA + IG = 515 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan penurunan persamaan arus Anode di Subbab 3.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik posisi terminal emitor dan kolektor sehingga tidak melihat hubungan langsung basis-kolektor silang.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan Persamaan Arus Anode dengan Parameter Alpha (α1, α2)</h3></summary>
  <p><strong>Catatan:</strong> Turunkan rumus klasik I_A secara aljabar langkah demi langkah termasuk arus bocor I_CBO1 dan I_CBO2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan dan menafsirkan ekspresi arus Anode thyristor sebagai fungsi penguatan arus common-base α.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Untuk Q1: I_C1 = α1 × I_A + I_CBO1.</li>
<li>Untuk Q2: I_C2 = α2 × (I_A + I_G) + I_CBO2.</li>
<li>Substitusi I_A = I_C1 + I_C2 menghasilkan persamaan kunci thyristor: I_A = [α2 × I_G + I_CBO1 + I_CBO2] / [1 − (α1 + α2)].</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter α (penguatan arus common-base) menyatakan rasio arus kolektor terhadap arus emitor (α = β / (β + 1)), yang nilainya bergantung kuat pada kerapatan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_C1 = α1 I_A + I_CBO1.</li><li>I_C2 = α2 (I_A + I_G) + I_CBO2.</li><li>I_A = (α2 I_G + I_CBO1 + I_CBO2) / (1 − α1 − α2).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada kondisi blokir α1 = 0,30, α2 = 0,40, IG = 0, dan total arus bocor (ICBO1 + ICBO2) = 15 µA, hitung arus Anode IA. [Jawaban: IA = 15 µA / (1 − 0,70) = 50 µA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menjelaskan syarat penyalaan regeneratif pada Subbab 3.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap α1 dan α2 bernilai konstan padahal keduanya meningkat seiring kenaikan arus emitor.</p>

  </details>

  <details>
  <summary><h3>C. Syarat Umpan Balik Regeneratif: (α1 + α2) → 1</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan secara kuantitatif mengapa penyebut persamaan menuju nol memicu transisi cepat ke keadaan ON.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami titik kritis terjadinya latch-up dan kaitannya dengan nilai penguatan β1 × β2 ≥ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat jumlah α1 + α2 sangat kecil di bawah 1, arus Anode tetap rendah (mode blokir).</li>
<li>Begitu injeksi gate atau kenaikan suhu menaikkan arus hingga α1 + α2 mendekati 1, penyebut 1 − (α1 + α2) mendekati nol sehingga I_A melonjak menuju batas beban eksternal.</li>
<li>Secara ekuivalen dalam parameter β (common-emitter), syarat regeneratif α1 + α2 ≥ 1 tepat setara dengan β1 × β2 ≥ 1.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umpan balik regeneratif adalah kondisi penguatan loop tertutup sama dengan atau lebih besar dari satu sehingga kedua transistor saling mendorong ke saturasi penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Kondisi penyalaan: α1 + α2 = 1.</li><li>Substitusi α = β/(1+β) menghasilkan: β1/(1+β1) + β2/(1+β2) = 1 ↔ β1 × β2 = 1.</li><li>Setelah menyala, arus hanya dibatasi oleh impedansi rangkaian beban luar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika transistor PNP Q1 memiliki β1 = 0,4, berapakah β2 minimum yang diperlukan agar terjadi kondisi regeneratif β1 × β2 = 1? [Jawaban: β2 = 1 / 0,4 = 2,5]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori model dua transistor dengan I_L dan I_H pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa kedua transistor harus memiliki β besar seperti BJT sinyal kecil; padahal cukup β1 × β2 ≥ 1.</p>

  </details>

  <details>
  <summary><h3>D. Ketergantungan Alpha terhadap Arus Emitor dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan profil kenaikan α(I) pada silikon karena efek rekombinasi daerah deplesi pada arus rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti alasan arus gate kecil tidak langsung memicu perangkat, serta alasan suhu tinggi menurunkan IGT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada arus sangat rendah, rekombinasi pembawa muatan di daerah deplesi membuat α1 + α2 jauh di bawah 1.</li>
<li>Injeksi arus gate menaikkan arus emitor Q2 sehingga α2 melonjak dan memulai efek domino.</li>
<li>Kenaikan suhu sambungan Tj memperbesar arus bocor ICBO sekaligus menaikkan α, sehingga menurunkan kebutuhan IGT dan tegangan blokir efektif.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva α(I) adalah fungsi monoton naik terhadap arus emitor yang melampaui ambang rekombinasi hingga mencapai nilai saturasi maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pada Tj tinggi: I_GT(Tj) &lt; I_GT(25 °C).</li><li>Pada Tj rendah (misal −40 °C): I_GT meningkat signifikan sehingga rangkaian driver harus dirancang untuk kondisi terdingin.</li><li>Imunitas dV/dt juga turun ketika Tj naik menuju 125 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah driver gate SCR hanya mampu menyediakan arus 12 mA untuk TYN612 (IGT max = 15 mA pada 25 °C). Apa risiko saat suhu lingkungan turun ke 0 °C? [Jawaban: Risiko gagal memicu (misfire) karena IGT meningkat di suhu dingin dan margin arus driver sudah negatif]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan perancangan driver gate yang andal pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang arus driver gate hanya pas dengan nilai tipikal IGT pada 25 °C tanpa memperhitungkan suhu minimum operasi.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi Arus Latching dan Holding dari Sudut Pandang Dua Transistor</h3></summary>
  <p><strong>Catatan:</strong> Gunakan loop β1·β2 untuk membedakan proses transisi naik (latching) dan transisi turun (holding).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa arus pengunci IL selalu lebih besar daripada arus penahan IH.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat menyala (gate dilepas), seluruh wilayah die silikon harus sudah mencapai kerapatan arus kritis sehingga β1·β2 ≥ 1 tanpa bantuan IG.</li>
<li>Oleh sebab itu, IL selalu berada di atas IH (pada TYN612: IL max = 60 mA, IH max = 30 mA — tepat rasio 2:1).</li>
<li>Saat memadam, arus Anode harus diturunkan hingga di bawah IH agar α1 + α2 kembali jatuh di bawah 1 dan kedua transistor keluar dari saturasi.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimetri antara IL (saat penyalaan) dan IH (saat pemadaman) berasal dari kondisi muatan tersimpan dan penyebaran plasma konduksi di seluruh luas penampang silikon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Secara umum pada datasheet: I_L ≈ 1,5× hingga 2× I_H.</li><li>Pada TYN612: I_H max = 30 mA, I_L max = 60 mA.</li><li>Pada TYN612T (sensitif): I_H max = 15 mA, I_L max = 30 mA.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan margin arus beban minimum terhadap IL untuk TYN612 (IL max = 60 mA) jika beban lampu LED hanya menarik 45 mA pada puncak setengah siklus. [Jawaban: 45 mA &lt; 60 mA, sehingga SCR berisiko gagal mengunci saat pulsa gate berakhir]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis rinci di Bab 7 (Arus Pengunci dan Penahan).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tipikal IH sebagai batas arus beban saat memicu SCR dengan pulsa sempit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Karakteristik Arus-Tegangan (V-I) Statis Thyristor</h2></summary>

<p><em>Konteks bab:</em> Bab ini memetakan seluruh region kurva V-I statis SCR pada kuadran I dan III beserta seluruh parameter datasheet kritis seperti VDRM, VRRM, VBO, IH, IL, dan VTM.</p>

  <details>
  <summary><h3>A. Anatomi Lengkap Kurva V-I pada Kuadran I (Maju)</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi wilayah forward blocking, titik breakover, daerah resistansi negatif, dan forward conduction.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menggambar ulang kurva karakteristik maju thyristor untuk berbagai nilai arus gate.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada IG = 0, arus tetap kecil hingga tegangan mencapai forward breakover voltage VBO.</li>
<li>Setelah VBO terlampaui, tegangan jatuh tajam melintasi daerah resistansi negatif menuju cabang konduksi maju (VTM ≈ 0,85–1,6 V).</li>
<li>Pemberian arus gate IG &gt; 0 menurunkan tegangan breakover secara progresif hingga thyristor langsung meluncur ke mode konduksi pada tegangan rendah.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva V-I maju menghubungkan arus Anode IA terhadap tegangan VAK positif untuk parameter arus gate IG tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Semakin besar IG, semakin kecil tegangan VBO efektif.</li><li>Garis beban eksternal memotong cabang ON pada titik kerja (VTM, I_operasi).</li><li>Selama di cabang ON, kemiringan dV/dI ≈ R_d (30 mΩ untuk TYN612).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada datasheet TYN612, tegangan VTM maksimum adalah 1,6 V pada ITM = 24 A dan tp = 380 µs. Hitung resistansi tampak VTM/ITM pada titik tersebut. [Jawaban: 1,6 V / 24 A = 66,7 mΩ]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis titik kerja beban pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa tegangan VTM terus naik tajam secara linier dari nol sebelum mencapai ambang Vt0.</p>

  </details>

  <details>
  <summary><h3>B. Anatomi Kurva V-I pada Kuadran III (Mundur)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan perilaku reverse blocking dan bahaya avalanche breakdown pada VBR.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa SCR tidak dirancang untuk menghantar di kuadran III dan konsekuensi melampaui VRRM.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di kuadran III (VAK &lt; 0), arus bocor balik IRRM tetap sangat kecil hingga mendekati reverse breakdown voltage VBR.</li>
<li>Melampaui VBR menyebabkan avalanche breakdown yang memanaskan sambungan J1 dengan sangat cepat karena tegangan tetap tinggi saat arus melonjak.</li>
<li>Batas tegangan puncak repetitif yang diizinkan ditetapkan di bawah VBR sebagai VRRM (600 V pada TYN612, 800 V pada BT151-800R).</li>
<li>Sumber: <a href="https://www.ween-semi.com/products/thyristors-triacs/scrs/363">WeEn Semiconductors BT151-800R</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reverse blocking adalah operasi di kuadran III di mana thyristor berfungsi seperti dioda terbias mundur dengan batas puncak berulang VRRM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>VRRM ≤ V_BR dengan margin desain aman.</li><li>VRSM (non-repetitive peak reverse voltage) biasanya VDRM/VRRM + 100 V untuk pulsa singkat 10 ms.</li><li>Pemberian arus gate positif saat VAK &lt; 0 menaikkan arus bocor balik dan rugi daya termal!</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BT151-800R (VRRM = 800 V) beroperasi pada jaringan AC 230 V RMS (Vpk = 325 V). Hitung faktor keamanan tegangan blokir terhadap puncak sinus nominal. [Jawaban: 800 V / 325 V = 2,46×]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan rating tegangan dan MOV pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memberi pulsa gate positif pada SCR saat berada di setengah siklus negatif yang memperbesar disipasi bocor balik.</p>

  </details>

  <details>
  <summary><h3>C. Parameter Tegangan Kritis: VDRM, VRRM, VDSM, VRSM, dan VBO</h3></summary>
  <p><strong>Catatan:</strong> Definisikan setiap singkatan tegangan maksimum di datasheet agar pembaca tidak tertukar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas tegangan repetitif dan non-repetitif dalam dokumen pabrikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>VDRM: Repetitive peak off-state voltage (tegangan blokir maju berulang maksimum, misal 600/800/1000 V pada seri TYNx12).</li>
<li>VRRM: Repetitive peak reverse voltage (tegangan blokir mundur berulang maksimum).</li>
<li>VDSM/VRSM: Non-repetitive surge peak off-state/reverse voltage (transien satu kali tp = 10 ms; pada BTA16 = VDRM/VRRM + 100 V).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan repetitif adalah tegangan puncak yang boleh diterima setiap siklus jala-jala tanpa degradasi, sedangkan tegangan non-repetitif hanya untuk lonjakan jarang berdurasi milidetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>BTA16-600B: VDRM = VRRM = 600 V, VDSM = VRSM = 700 V (tp = 10 ms).</li><li>BTA16-800B: VDRM = VRRM = 800 V, VDSM = VRSM = 900 V (tp = 10 ms).</li><li>Pilih VDRM ≥ 2 × Vpk nominal untuk memberi ruang transien jala-jala dan pemutusan induktif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jaringan AC tiga fasa 400 V RMS antar-fasa, berapa tegangan puncak Vpk dan berapa kelas VDRM minimum yang aman dengan faktor 2×? [Jawaban: Vpk = 400 × √2 = 565,7 V; VDRM minimum aman ≥ 1131 V (pilih kelas 1200 V)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung seleksi komponen di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai RMS jala-jala (220 V) langsung sebagai patokan VDRM tanpa mengalikan √2 (311 V) dan faktor keamanan.</p>

  </details>

  <details>
  <summary><h3>D. Parameter Arus Nominal: IT(RMS), IT(AV), ITSM, dan Hubungan Sudut Konduksi</h3></summary>
  <p><strong>Catatan:</strong> Bedakan rating arus efektif dan arus rata-rata terutama untuk SCR yang bekerja setengah siklus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi antara arus rata-rata dan arus RMS pada berbagai sudut konduksi SCR.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada gelombang setengah sinus 180° (penyearah setengah gelombang), rasio faktor bentuk (form factor) adalah IT(RMS) / IT(AV) = π/2 ≈ 1,57.</li>
<li>Datasheet TYN612 menegaskan hubungan ini: IT(RMS) = 12 A dan IT(AV) = 8 A pada Tc = 105 °C (12 / 8 = 1,5).</li>
<li>Pada WeEn BT151-800R, tercantum IT(RMS) = 12 A dan IT(AV) = 7,5 A (12 / 7,5 = 1,60).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor bentuk F adalah rasio antara nilai arus RMS (penentu rugi resistif Rd·I^2) dan nilai arus rata-rata (penentu rugi ambang Vt0·I).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gelombang setengah sinus 180°: I_RMS = 1,57 × I_AV.</li><li>Daya konduksi rata-rata: P_AV = V_t0 × I_AV + R_d × I_RMS^2.</li><li>Kurva derating suhu kasus Tc wajib diperiksa ketika sudut konduksi mengecil (&lt;180°).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah TYN612 menghantarkan arus setengah sinus dengan IT(AV) = 6 A. Hitung estimasi IT(RMS) dan daya konduksi rata-rata pada Tj = 125 °C (Vt0 = 0,85 V, Rd = 30 mΩ). [Jawaban: IT(RMS) = 1,57 × 6 = 9,42 A; P_AV = 0,85×6 + 0,030×9,42^2 = 5,10 + 2,66 = 7,76 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk desain heatsink dan verifikasi suhu sambungan di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi konduksi hanya memakai IT(AV) untuk komponen kuadratik Rd×I^2 sehingga meremehkan panas saat sudut konduksi sempit.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Suhu Sambungan (Tj) terhadap Seluruh Kurva V-I</h3></summary>
  <p><strong>Catatan:</strong> Rangkum pergeseran batas VDRM, IDRM, VTM, IGT, dan IH dari −40 °C hingga +125 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi performa terburuk (worst-case) SCR baik di suhu ruang dingin maupun mendekati batas Tj maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat Tj naik menuju 125 °C: arus bocor IDRM/IRRM meningkat eksponensial, IGT dan IH turun, serta imunitas dV/dt berkurang.</li>
<li>Saat Tj turun ke −40 °C: IGT dan IH naik sehingga membutuhkan arus pemicu gate yang lebih besar.</li>
<li>Batas operasi suhu sambungan Tj: TYN612 dan BTA16 adalah −40..+125 °C; beberapa varian MCR100-8 dibatasi +110 °C.</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/308/1/mcr100_d-1193347.pdf">onsemi MCR100 Series</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi worst-case suhu memastikan rangkaian mampu menyala pada suhu terdingin (Tj min) dan tidak mengalami salah pemicuan atau thermal runaway pada suhu terpanas (Tj max).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Uji pemicuan pada Tj min (IGT tertinggi, VGT tertinggi).</li><li>Uji kebocoran, VDRM, dV/dt, dan suhu panas pada Tj max.</li><li>Jaga Tj operasi ≤ 80–90% dari Tj max untuk keandalan umur panjang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika TYN612 beroperasi dengan disipasi 7,5 W dan Rth(j-c) = 1,3 °C/W pada suhu kasus Tc = 100 °C, berapakah suhu sambungan Tj? [Jawaban: Tj = 100 + (7,5 × 1,3) = 109,75 °C (aman di bawah 125 °C)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perhitungan manajemen termal menyeluruh di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas suhu sambungan maksimum MCR100-8 (+110 °C) dan menyamakannya dengan perangkat industri (+125 °C).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: SCR (Silicon Controlled Rectifier): Konstruksi, Simbol, dan Pinout</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas ragam kelas SCR dari sensitive-gate daya kecil hingga standar daya menengah, konstruksi fisik, serta tata letak PCB dan pemasangan mekanik.</p>

  <details>
  <summary><h3>A. Simbol Skematik, Arah Arus Konvensional, dan Polaritas Pin</h3></summary>
  <p><strong>Catatan:</strong> Biasakan konvensi penamaan A (Anode), K (Cathode), G (Gate) serta arah panah gerbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membaca dan menggambar simbol SCR dengan benar tanpa tertukar dengan dioda atau TRIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Simbol SCR berupa dioda penyearah yang dilengkapi elektroda Gate bercabang dari sisi Cathode.</li>
<li>Arus konvensional utama selalu mengalir dari Anode menuju Cathode ketika perangkat menyala.</li>
<li>Arus pemicu gate positif mengalir masuk ke terminal Gate dan keluar melalui terminal Cathode.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop kendali gate didefinisikan oleh tegangan VGK dan arus IG yang selalu diukur relatif terhadap terminal Cathode (bukan ground beban apabila SCR dipasang di sisi tinggi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>V_GK = V_G − V_K.</li><li>Arah pemicuan normal: I_G &gt; 0 (masuk ke Gate, keluar ke Cathode).</li><li>Pastikan sumber pulsa gate memiliki jalur balik ke Cathode.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika terminal Cathode SCR berada pada potensial +12 V saat digunakan sebagai sakelar sisi tinggi (high-side), berapa tegangan gate terhadap ground yang dibutuhkan untuk menghasilkan VGT = 1,3 V? [Jawaban: VG = 12 V + 1,3 V = 13,3 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan isolator gate pada Bab 6 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran mikrokontroler 5 V berreferensi ground langsung ke gate SCR sisi tinggi yang katodanya mengambang.</p>

  </details>

  <details>
  <summary><h3>B. Kelas Sensitive-Gate SCR (MCR100-8) vs Standard SCR (TYN612, TN1625)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kebutuhan arus gate, imunitas dV/dt, dan skenario pemakaian masing-masing kelas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih antara SCR gerbang sensitif untuk sinyal logika langsung dan SCR standar untuk lingkungan bising.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>MCR100-8 (sensitive-gate): IT(RMS) = 0,8 A (@ 80 °C), VDRM = 600 V, ITSM = 10 A, dV/dt = 20 V/µs min (@ 110 °C), kemasan TO-92.</li>
<li>TYN612 (standard 12 A): IT(RMS) = 12 A, VDRM = 600 V, IGT max = 15 mA, dV/dt = 200 V/µs min (@ 125 °C), kemasan TO-220AB.</li>
<li>TN1625 / TYN616 (standard 16 A): IT(RMS) = 16 A, VDRM = 600–1000 V, IGT max = 25 mA, kemasan TO-220AB / D2PAK.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tn1625.pdf">STMicroelectronics TN1625/TYN616/TYN816</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SCR sensitive-gate dirancang dengan arus IGT sangat rendah (&lt; 1 mA) agar dapat dipicu langsung dari pin mikrokontroler atau rangkaian RCCB, dengan konsekuensi kekebalan dV/dt lebih kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan sensitive-gate SCR pada rangkaian daya rendah atau detektor arus bocor dengan resistor RGK pengaman.</li><li>Gunakan standard SCR (12–16 A) pada kontrol motor, power tools, dan crowbar industri.</li><li>Periksa arus puncak driver jika beralih dari TYN612T (5 mA) ke TYN612 (15 mA) atau TN1625 (25 mA).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kemampuan arus RMS dan imunitas dV/dt antara MCR100-8 (0,8 A; 20 V/µs) dan TYN612 (12 A; 200 V/µs). [Jawaban: TYN612 memiliki kapasitas arus 15× lebih besar dan imunitas dV/dt 10× lebih tinggi]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbandingan perangkat ke aplikasi di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti TYN612 pada rangkaian motor bising dengan SCR sensitif tanpa menambahkan resistor RGK dan snubber R-C.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi Internal Chip Silikon dan Kemasan TO-220AB / D2PAK</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan jalur pembuangan panas dari silikon ke tab tembaga dan perbedaan resistansi termal kemasan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami dampak pilihan kemasan SMD vs through-hole terhadap Rth(j-a) dan kapasitas arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada TYN612, Rth(j-c) DC seragam sebesar 1,3 °C/W untuk kemasan D2PAK, DPAK, IPAK, dan TO-220AB.</li>
<li>Perbedaan besar terjadi pada Rth(j-a): D2PAK = 45 °C/W (pad 1 cm^2), TO-220AB = 60 °C/W, DPAK = 70 °C/W (pad 0,5 cm^2), IPAK = 100 °C/W.</li>
<li>Semakin kecil Rth(j-a), semakin besar daya yang dapat dibuang tanpa heatsink eksternal.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal junction-to-case Rth(j-c) mengukur hambatan panas dari die silikon ke tab luar, sedangkan Rth(j-a) mengukur hambatan dari silikon ke udara sekitar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>ΔT_ja = P_loss × Rth(j-a).</li><li>Untuk P_loss = 1 W pada Ta = 25 °C: D2PAK naik 45 °C (Tj = 70 °C), TO-220AB naik 60 °C (Tj = 85 °C).</li><li>Untuk P_loss &gt; 2 W, umumnya diperlukan heatsink tambahan pada TO-220AB.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung suhu sambungan Tj maksimum untuk TYN612 kemasan IPAK (Rth(j-a) = 100 °C/W) jika membuang daya 0,8 W pada suhu ruang Ta = 40 °C. [Jawaban: Tj = 40 + (0,8 × 100) = 120 °C (mendekati batas 125 °C)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada Bab 20 tentang perancangan heatsink.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai Rth(j-c) = 1,3 °C/W untuk menghitung suhu perangkat yang berdiri bebas di udara tanpa heatsink.</p>

  </details>

  <details>
  <summary><h3>D. Kesesuaian Pad PCB, Jarak Rayapan (Creepage), dan Jalur Gate</h3></summary>
  <p><strong>Catatan:</strong> Berikan aturan tata letak PCB tegangan tinggi jala-jala untuk menjaga keselamatan dan imunitas derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang PCB untuk SCR 230 V AC dengan jarak isolasi aman dan jalur gate yang bebas derau.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pisahkan jejak tembaga Anode tegangan tinggi dari jejak logika tegangan rendah dengan jarak rayapan (creepage) yang memadai.</li>
<li>Jaga jalur antara resistor gate, RGK, dan pin Gate/Cathode sependek mungkin untuk meminimalkan induktansi parasitik dan kopling EMI.</li>
<li>Lebar jalur tembaga arus utama (12 A) harus dihitung agar kenaikan suhu jalur tetap rendah.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak rayapan (creepage) adalah lintasan terpendek sepanjang permukaan isolator PCB di antara dua konduktor bertegangan tinggi berbeda potensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Minimalkan luas loop sinyal G–K pada tata letak PCB.</li><li>Tempatkan resistor pulldown RGK sedekat mungkin dengan kaki Gate dan Cathode.</li><li>Gunakan slot udara (isolation milling) jika ruang antar-pad sempit di lingkungan lembap.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan AC 230 V RMS dengan tegangan puncak 325 V, jika aturan konservatif jarak udara/rayapan adalah 3 mm untuk lingkungan dalam ruang, berapakah perkiraan tegangan per milimeter? [Jawaban: 325 V / 3 mm ≈ 108,3 V/mm]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan tata letak optotriac di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Merutekan jejak sinyal gate berdekatan sejajar panjang dengan kabel beban AC arus tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Konfigurasi Antiparalel Dua SCR untuk Beban AC Daya Besar</h3></summary>
  <p><strong>Catatan:</strong> Perkenalkan pasangan dua SCR antiparalel sebagai alternatif tangguh dibanding satu TRIAC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami kapan dua SCR antiparalel dipilih menggantikan satu TRIAC pada arus besar atau beban induktif berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dua SCR dihubungkan antiparalel (Anode SCR1 ke Cathode SCR2 dan sebaliknya) menghantarkan setengah siklus positif dan negatif secara terpisah.</li>
<li>Keunggulan utama: waktu pemulihan dan imunitas dV/dt jauh lebih tinggi karena tiap SCR memiliki jeda istirahat satu setengah siklus penuh (10 ms pada 50 Hz).</li>
<li>Kerugian: membutuhkan dua rangkaian pemicu gate terisolasi (karena katoda keduanya berada pada potensial berbeda).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tn1625.pdf">STMicroelectronics TN1625/TYN616/TYN816</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi antiparalel adalah pemasangan dua SCR dengan polaritas berlawanan secara paralel untuk menangani arus AC dua arah dengan ketangguhan komutasi setingkat SCR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Arus efektif gabungan RMS: I_AC(RMS) = √2 × I_SCR(RMS) bila kedua SCR membagi siklus merata.</li><li>Untuk dua SCR TYN612 (12 A RMS), arus AC maksimum teoritis mencapai ~17 A RMS pada sudut penuh.</li><li>Gunakan transformator pulsa atau dua optocoupler terpisah untuk isolasi kedua gate.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua SCR TYN612 (12 A RMS per perangkat) dirangkai antiparalel pada beban AC simetris, berapakah arus AC RMS maksimum teoritis gabungan? [Jawaban: √2 × 12 A ≈ 16,97 A RMS]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan perbandingan sebelum masuk ke TRIAC tunggal di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan kedua terminal gate SCR antiparalel secara langsung tanpa isolasi sehingga menimbulkan hubung singkat melalui sambungan gate-katoda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme Pemicuan Gate SCR (IGT, VGT, VGD, dan Pulsa)</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah parameter pemicuan gerbang SCR, perhitungan resistor gate, batas daya gate PG(AV)/IGM, serta teknik pemicuan pulsa dan proteksi gate.</p>

  <details>
  <summary><h3>A. Karakteristik Gerbang: IGT, VGT, dan VGD</h3></summary>
  <p><strong>Catatan:</strong> Baca ketiga parameter gerbang paling mendasar langsung dari tabel karakteristik datasheet TYN612.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arus dan tegangan pemicu minimum agar penyalaan selalu pasti sekaligus batas tegangan non-pemicu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IGT maksimum (VD = 12 V, RL = 33 Ω, Tj = 25 °C): 15 mA untuk TYNx12 standar, 5 mA untuk TYNx12T.</li>
<li>VGT maksimum pada kondisi yang sama: 1,3 V untuk seluruh seri TYNx12.</li>
<li>VGD minimum (non-triggering gate voltage, VD = VDRM, RL = 3,3 kΩ, Tj = 125 °C): 0,2 V — batas derau maksimum yang dijamin tidak memicu SCR.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>VGT dan IGT adalah nilai ambang untuk memastikan SCR menyala, sedangkan VGD adalah batas atas tegangan derau yang aman saat SCR harus tetap padam pada suhu maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat menyala pasti: I_G ≥ 2 × I_GT(max) (direkomendasikan untuk menjamin dI/dt aman dan margin suhu dingin).</li><li>Syarat tetap padam: V_noise(GK) &lt; V_GD (0,2 V pada 125 °C).</li><li>Pada TYN612, batas dI/dt 50 A/µs ditentukan pada kondisi I_G = 2 × I_GT dan t_r ≤ 100 ns.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk TYN612 standar (IGT max = 15 mA, VGT max = 1,3 V), berapakah arus pemicu desain aman yang direkomendasikan saat suhu dingin atau agar memenuhi syarat rating dI/dt? [Jawaban: 2 × 15 mA = 30 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung resistor seri gate pada Subbab 6.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan VGD (0,2 V) sehingga tegangan derau kecil 0,3 V pada jalur ground memicu SCR pada suhu kerja panas.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Resistor Seri Pembatas Arus Gate (RG)</h3></summary>
  <p><strong>Catatan:</strong> Terapkan hukum Kirchhoff tegangan pada loop sumber pemicu, RG, dan sambungan G-K.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung nilai dan rating daya resistor RG secara presisi tanpa melampaui IGM atau PG(AV).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan jatuh pada resistor seri RG adalah V_src − V_GT (kurangi tegangan jatuh dioda/transistor driver jika ada).</li>
<li>Pastikan arus tetap berada di bawah IGM puncak (4 A tp = 20 µs untuk TYN612) dan daya rata-rata di bawah PG(AV) = 1 W.</li>
<li>Untuk pemicuan DC terus-menerus, daya resistor RG = I_G^2 × R_G harus dipilih dengan derating minimal 2×.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor gate RG membatasi arus pemicu ke nilai aman yang cukup untuk menyalakan SCR dengan cepat sekaligus melindungi sumber driver dan sambungan G-K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>R_G = (V_src − V_GT) / I_G.</li><li>P_RG = (V_src − V_GT) × I_G × duty_cycle.</li><li>P_G(SCR) = V_GT × I_G × duty_cycle ≤ P_G(AV).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai resistor RG untuk memicu TYN612 (VGT = 1,3 V) dari sumber DC 5 V dengan target arus gate IG = 30 mA. [Jawaban: RG = (5 − 1,3) / 0,030 = 123,3 Ω (pilih standar 120 Ω → IG = 30,8 mA)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain driver pulsa di Subbab 6.3 dan optotriac di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran sumber tegangan 5 V atau 12 V langsung ke gate SCR tanpa resistor pembatas arus.</p>

  </details>

  <details>
  <summary><h3>C. Pemicuan Pulsa Tunggal vs Rangkaian Pulsa (Pulse Train)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan rugi daya gate, keandalan penguncian beban induktif, dan ukuran transformator pulsa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa pemicuan pulse train jauh lebih andal daripada pulsa tunggal sempit pada beban induktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pulsa tunggal sempit (misal 5–20 µs) dapat gagal mengunci SCR pada beban induktif karena arus beban naik lambat dan belum melampaui IL saat pulsa berakhir.</li>
<li>Pemicuan pulse train (deretan pulsa berfrekuensi 5–20 kHz selama interval konduksi) menjaga peluang penguncian ulang tanpa memanaskan gate secara kontinu.</li>
<li>Penggunaan pulsa dengan duty cycle D menurunkan disipasi daya rata-rata gate sebesar faktor D dibanding DC kontinu.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pulse train adalah rangkaian pulsa berulang dengan frekuensi tinggi dan duty cycle kecil yang dikirim selama jendela penyalaan thyristor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>P_G(AV) = V_GT × I_G(peak) × D.</li><li>T_on(pulsa) harus melampaui waktu penyalaan gate t_gt (tipikal 1–2 µs).</li><li>Pastikan lebar selubung (envelope) pulsa cukup lama agar arus beban induktif mencapai I_L.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika SCR TYN612 dipicu dengan pulsa IG = 100 mA (VGT = 1,3 V) menggunakan pulse train duty cycle 10%, hitung daya rata-rata gate PG(AV). [Jawaban: PG(AV) = 1,3 V × 0,1 A × 0,10 = 13 mW (jauh di bawah batas 1 W)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan perilaku beban induktif pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pulsa pemicu tunggal 2 µs untuk menyalakan motor atau solenoid besar yang konstanta waktu L/R-nya mencapai milidetik.</p>

  </details>

  <details>
  <summary><h3>D. Resistor Gate-Cathode (RGK) untuk Stabilisasi dan Proteksi Derau</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan fungsi RGK sebagai jalur pembuangan arus bocor ICBO/kapasitif agar tidak menyalakan J3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai RGK optimal untuk meningkatkan dV/dt tanpa menyerap terlalu banyak arus pemicu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada datasheet TYN612/TN1215, penambahan RGK = 220 Ω hingga 1 kΩ meningkatkan kekebalan dV/dt dan menstabilkan suhu.</li>
<li>Arus bocor I_leak akan mengalir melewati RGK alih-alih masuk ke basis Q2 selama I_leak × R_GK &lt; V_GT.</li>
<li>Namun resistor RGK juga menyedot sebagian arus driver sebesar V_GT / R_GK yang wajib ditambahkan ke anggaran arus sumber.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RGK adalah resistor shunt eksternal yang dipasang tepat di antara kaki Gate dan Cathode untuk menurunkan sensitivitas palsu terhadap arus bocor dan transien tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_driver(total) = I_GT(target) + (V_GT / R_GK).</li><li>Tegangan bocor statis V_noise = I_leak × R_GK &lt; V_GD (0,2 V).</li><li>Nilai tipikal: 100 Ω–1 kΩ untuk SCR gerbang sensitif; 220 Ω–1 kΩ untuk SCR standar di lingkungan bising.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SCR dipasang resistor RGK = 330 Ω dengan VGT = 1,3 V. Berapa arus tambahan yang harus disediakan oleh driver gate melalui RGK saat memicu? [Jawaban: I_RGK = 1,3 V / 330 Ω = 3,94 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan bahasan cathode shorts (Subbab 2.5) dan pemicuan dV/dt (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang RGK terlalu kecil (misal 10 Ω) sehingga hampir seluruh arus driver terbuang ke RGK dan SCR tidak mau menyala.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi Gate terhadap Tegangan Balik (VRGM) dan Lonjakan Energi</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan pemasangan dioda antiparalel dan dioda seri untuk mencegah kerusakan sambungan G-K.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami batas VRGM (5 V) dan cara melindungi gate pada sirkuit pemicu AC atau transformator.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas tegangan balik puncak gate maksimum VRGM pada seri TN1215/TYNx12 adalah hanya 5 V.</li>
<li>Tegangan negatif berlebih pada gate merusak sambungan P2-N2 secara permanen (avalanche breakdown).</li>
<li>Proteksi standar: pasang dioda seri untuk memblokir tegangan negatif dari sumber pemicu atau dioda klem (clamp) antiparalel dari Cathode ke Gate.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>VRGM adalah tegangan mundur maksimum yang diizinkan di antara terminal Gate dan Cathode (V_K &gt; V_G) tanpa merusak struktur persimpangan gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang dioda kecil (misal 1N4148) seri di jalur gate untuk memblokir polaritas negatif.</li><li>Tambahkan dioda clamp paralel dengan RGK (anoda ke K, katoda ke G) agar |V_GK| terkunci ~0,7 V.</li><li>Periksa induktansi jalur balik gate agar tidak timbul undershoot ringing &gt; 5 V saat pemadaman pulsa.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rangkaian driver pulsa transformator menghasilkan osilasi balik −12 V di kaki gate TYN612 tanpa dioda proteksi, apa yang terjadi terhadap batas VRGM? [Jawaban: −12 V melampaui batas VRGM 5 V lebih dari dua kali lipat dan dapat merusak sambungan gate-katoda]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain driver AC dan transformator pulsa.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gate SCR terhubung ke tegangan AC tanpa dioda seri/clamp karena menganggap batas VRGM sama besarnya dengan VRRM.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Arus Pengunci (IL), Arus Penahan (IH), dan Kondisi Penguncian</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah secara mendalam dua ambang arus kritis yang menentukan apakah SCR berhasil terkunci saat dipicu dan kapan SCR kembali memblokir.</p>

  <details>
  <summary><h3>A. Definisi Operasional Latching Current (IL)</h3></summary>
  <p><strong>Catatan:</strong> Bedakan IL sebagai syarat transisi dari keadaan OFF ke ON saat pulsa gate dilepaskan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah rangkaian beban mencapai IL sebelum lebar pulsa gate habis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Latching current (IL) adalah arus Anode minimum yang harus dicapai sebelum sinyal gate dihilangkan agar SCR tetap menyala.</li>
<li>Datasheet TYN612 (IG = 1,2×IGT, Tj = 25 °C): IL max = 60 mA (TYNx12) dan 30 mA (TYNx12T).</li>
<li>Pada BTA16 standar (DS2114): IL max = 60 mA di kuadran I/III/IV dan 120 mA di kuadran II.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IL adalah ambang arus penguncian dinamis saat perpindahan status dari forward blocking menuju konduksi penuh yang bertahan mandiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat terkunci: I_A(t = t_pulse) ≥ I_L(max).</li><li>Pada suhu dingin, nilai IL dapat meningkat signifikan dibanding 25 °C.</li><li>Gunakan margin ≥ 1,5× terhadap IL max saat merancang beban minimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk BTA16-600B yang dipicu di kuadran II (IL max = 120 mA), apakah beban dengan arus awal 95 mA saat pulsa gate berakhir akan terkunci dengan pasti? [Jawaban: Tidak pasti/berisiko gagal mengunci karena 95 mA &lt; 120 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis beban induktif pada Subbab 7.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap SCR tetap terkunci begitu tegangan gate sempat naik meskipun arus Anode masih mendekati nol.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Operasional Holding Current (IH)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan IH sebagai syarat batas bawah untuk mempertahankan status ON sebelum padam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan dengan tegas kapan harus memakai IL dan kapan harus memakai IH dalam desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Holding current (IH) adalah arus Anode minimum yang menjaga SCR tetap berada di kondisi ON setelah perangkat terkunci.</li>
<li>Datasheet TYN612 (IT = 500 mA, gate open, Tj = 25 °C): IH max = 30 mA (TYNx12) dan 15 mA (TYNx12T).</li>
<li>Pada BTA16 standar (DS2114): IH max = 50 mA.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IH adalah ambang arus penahan statis saat SCR bergerak dari status ON kembali ke forward blocking ketika arus utama turun perlahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>SCR padam bila I_A &lt; I_H selama waktu lebih lama dari t_q.</li><li>Untuk beban resistif kecil, gunakan resistor bleed paralel jika arus beban mendekati I_H.</li><li>Pada suhu tinggi (125 °C), IH turun sehingga SCR bertahan hidup pada arus yang lebih kecil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SCR TYN612 menyuplai arus ke beban yang secara bertahap diturunkan dari 1 A menuju nol. Pada arus berapa paling tinggi SCR dipastikan akan padam (gate terbuka, Tj = 25 °C)? [Jawaban: Pasti padam ketika arus turun di bawah kisaran 30 mA atau lebih rendah lagi sesuai nilai aktual unit tersebut]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan pemadaman alami di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai IH sebagai syarat penyalaan saat memakai pulsa pemicu sempit sehingga SCR berkedip atau padam sesaat.</p>

  </details>

  <details>
  <summary><h3>C. Masalah Penguncian pada Beban Induktif (L/R Time Constant)</h3></summary>
  <p><strong>Catatan:</strong> Hitung secara matematis kenaikan arus i(t) pada beban R-L untuk menentukan lebar pulsa gate minimum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung durasi pulsa pemicu minimum agar arus beban induktif melampaui IL.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada beban induktif seri R-L, arus tidak dapat melompat seketika saat SCR dipicu; ia naik eksponensial mengikuti konstanta waktu τ = L/R.</li>
<li>Jika lebar pulsa gate t_p lebih pendek dari waktu yang dibutuhkan arus mencapai IL, SCR akan langsung padam lagi begitu pulsa berakhir.</li>
<li>Solusi rekayasa: perlebar pulsa gate, gunakan pulse train, atau tambahkan resistor paralel (bleeder) yang menarik arus &gt; IL secara instan.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu penguncian minimum t_latch adalah durasi yang dibutuhkan arus beban R-L untuk tumbuh dari nol hingga mencapai nilai IL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>i(t) = (V / R) × (1 − e^(−t × R / L)).</li><li>Untuk aproksimasi linier saat t &lt;&lt; L/R: i(t) ≈ (V / L) × t → t_latch ≈ (L × I_L) / V.</li><li>Tambahkan margin keamanan minimal 2× pada lebar pulsa gate t_p.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah TYN612 (IL max = 60 mA) memicu kumparan solenoid L = 200 mH dari sumber DC 24 V. Hitung perkiraan lebar pulsa gate minimum agar arus mencapai 60 mA (abaikan R awal). [Jawaban: t_latch = (0,2 H × 0,06 A) / 24 V = 0,0005 s = 500 µs (gunakan pulsa ≥ 1 ms)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan bahasan pulse train pada Subbab 6.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap beban induktif besar tetap bisa dipicu dengan pulsa 10 µs hanya karena tegangan suplai tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Desain Resistor Bleeder untuk Beban Daya Sangat Kecil</h3></summary>
  <p><strong>Catatan:</strong> Hitung resistor paralel beban ketika kontrol fasa atau lampu LED menghasilkan arus di bawah IL.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendesain bleeder resistor agar dimmer atau relai SCR tetap stabil pada beban ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistor bleeder dipasang paralel dengan beban untuk menyediakan arus tambahan melampaui IL pada awal penyalaan.</li>
<li>Contoh nyata: lampu malam atau LED 3 W pada 230 V hanya menarik ~13 mA, jauh di bawah IL TYN612/BTA16 (60 mA).</li>
<li>Disipasi daya bleeder P = V_RMS^2 / R_bleeder harus dihitung cermat agar tidak memanas berlebihan.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor bleeder adalah beban dummy resistif yang memastikan arus total SCR/TRIAC selalu berada di atas IL (saat penyalaan) dan IH (saat konduksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_bleeder ≥ I_L − I_beban(min).</li><li>R_bleeder ≤ V_min_penyalaan / I_bleeder.</li><li>P_bleeder = V_RMS^2 / R_bleeder.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tegangan instan penyalaan 100 V, sebuah rangkaian membutuhkan arus tambahan 40 mA melalui resistor bleeder agar melewati IL. Berapa nilai resistor maksimum yang dibutuhkan? [Jawaban: R_bleeder = 100 V / 0,040 A = 2500 Ω (pilih 2,2 kΩ)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk studi kasus dimmer beban kecil di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor bleeder tanpa menghitung daya V_RMS^2/R sehingga resistor 0,25 W terbakar pada tegangan 230 V AC.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Resistor RGK terhadap Peningkatan IL dan IH</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan mengapa memperkecil RGK membuat nilai IL dan IH efektif naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami kompromi saat menggunakan RGK untuk meredam derau sekaligus menjaga kemampuan mengunci.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Karena RGK membuang sebagian arus dari lapisan P2 langsung ke Cathode, dibutuhkan arus Anode lebih besar agar α1 + α2 tetap mencapai 1.</li>
<li>Datasheet seri TN12/TYN12 menyertakan kurva variasi IL dan IH terhadap RGK yang meningkat tajam ketika RGK turun di bawah 1 kΩ.</li>
<li>Efek ini dapat dimanfaatkan bila beban membutuhkan SCR lebih cepat padam, tetapi harus diantisipasi pada beban berarus kecil.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran ambang penguncian oleh RGK adalah fenomena naiknya nilai efektif I_L dan I_H akibat pembagian arus pemicu basis Q2 oleh resistor shunt eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>R_GK kecil → dV/dt immunity tinggi, tetapi I_GT, I_L, dan I_H ikut meningkat.</li><li>R_GK besar (gate open) → sensitivitas tertinggi (I_L &amp; I_H terendah), tetapi imunitas dV/dt minimum.</li><li>Periksa grafik datasheet untuk nilai RGK &lt; 1 kΩ.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemasangan RGK = 220 Ω meningkatkan IL efektif SCR dari 30 mA menjadi 45 mA, berapa persen kenaikan arus pengunci yang terjadi? [Jawaban: ((45 − 30) / 30) × 100% = 50%]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 6 (RGK) dengan Bab 7 (IL dan IH).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan RGK 100 Ω untuk meredam gangguan EMI tanpa mengecek kembali kecukupan arus beban terhadap IL baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Metode Penyalaan Lain dan Pemicuan Tidak Diinginkan (dV/dt, Termal, Cahaya)</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas cara SCR dapat menyala tanpa perintah gate—baik yang disengaja (cahaya pada photothyristor) maupun kegagalan yang harus dicegah (dV/dt, VBO, suhu).</p>

  <details>
  <summary><h3>A. Mekanisme Pemicuan Palsu dV/dt dan Arus Kapasitif</h3></summary>
  <p><strong>Catatan:</strong> Turunkan arus i = C_J2 × dV/dt dan dampaknya terhadap stabilitas blokir maju.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami penyebab paling umum SCR menyala sendiri di lingkungan industri yang penuh transien.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setiap sambungan PN bias mundur memiliki kapasitansi parasitik C_J2.</li>
<li>Kenaikan tegangan cepat (misal dari sakelar kontak mekanik atau kilat jala-jala) mendorong arus kapasitif i_C = C_J2 × dV/dt masuk ke basis Q2 (lapisan P2).</li>
<li>Jika i_C mencapai tingkat setara IGT, SCR langsung menyala sendiri tanpa sinyal gate.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rating dV/dt (satuan V/µs) adalah laju kenaikan tegangan blokir maju maksimum yang masih dapat ditahan thyristor pada suhu Tj max tanpa mengalami pemicuan palsu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>i_C = C_J2 × (dV/dt).</li><li>Pada TYN612 (gate open, Tj = 125 °C, VD = 67% VDRM): dV/dt min = 200 V/µs.</li><li>Pada TYN612T (sensitif): dV/dt min = 40 V/µs.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah transien tegangan melonjak dari 0 V menjadi 400 V dalam waktu 1,5 µs melintasi TYN612. Hitung laju dV/dt dan bandingkan dengan rating TYN612 (200 V/µs) serta TYN612T (40 V/µs). [Jawaban: dV/dt = 400 / 1,5 = 266,7 V/µs; melampaui batas kedua perangkat sehingga berisiko false triggering]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar desain rangkaian snubber R-C pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai dV/dt suhu kamar (25 °C) untuk desain panas padahal nilai datasheet terburuk selalu diuji pada Tj = 125 °C.</p>

  </details>

  <details>
  <summary><h3>B. Pemicuan Tegangan Berlebih (Forward Breakover VBO)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan avalanche multiplication di sambungan J2 ketika VAK melampaui VBO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami perbedaan antara breakover yang merusak (tak terkendali) dan penyalaan terkendali melalui gate.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jika tegangan VAK dinaikkan melewati batas VBO dengan gate terbuka, elektron di J2 mengalami avalanche multiplication dan langsung menyalakan SCR.</li>
<li>Berbeda dengan penyalaan gate yang terfokus rapi, breakover dapat menimbulkan arus lonjakan lokal (hot spot) yang merusak chip bila tidak dibatasi impedansi luar.</li>
<li>Selalu jaga tegangan operasi dan transien jauh di bawah VDRM menggunakan varistor (MOV) atau penekanan transien.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Forward breakover adalah penyalaan paksa akibat medan listrik di sambungan J2 mencapai ambang ionisasi avalanche.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>V_BO &gt; V_DRM pada semua SCR komersial.</li><li>Pada DIAC (DB3/DB4), fenomena breakover ini justru dimanfaatkan secara sengaja dan dirancang aman secara termal.</li><li>Pada SCR daya, V_BO tidak boleh digunakan sebagai metode pemicuan rutin.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Vpeak jaringan 230 V AC sesekali melonjak menjadi 650 V akibat beban induktif diputus, apakah SCR TYN612 (VDRM = 600 V) aman dari breakover? [Jawaban: Tidak aman karena 650 V &gt; 600 V; diperlukan komponen proteksi MOV atau kelas tegangan 800–1000 V (TYN812/TYN1012)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan bahasan DIAC di Bab 15 dan MOV di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap SCR yang terpicu oleh breakover akan otomatis mati ketika tegangan kembali ke level nominal 230 V.</p>

  </details>

  <details>
  <summary><h3>C. Pemicuan Termal (Thermal Triggering) dan Efek Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Kaitkan kenaikan arus bocor ICBO secara eksponensial terhadap penurunan ambang penyalaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti mengapa SCR yang terlalu panas gagal memblokir dan terus menghantar tanpa kendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus bocor sambungan J2 (ICBO) kira-kira berlipat ganda setiap kenaikan suhu sekitar 10 °C pada silikon.</li>
<li>Ketika arus bocor internal mendekati tingkat ambang IGT yang sudah turun karena panas, SCR menyala sendiri.</li>
<li>Dalam kondisi AC, perangkat tampak gagal padam (always ON) meski sinyal gate telah dihentikan.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemicuan termal adalah kehilangan kemampuan blokir maju akibat arus bocor internal pada suhu sambungan melampaui ambang penyalaan diri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_leak(T2) ≈ I_leak(T1) × 2^((T2 − T1) / 10).</li><li>Pastikan Tj operasi selalu di bawah Tj max (125 °C untuk TYN612/BTA16).</li><li>Hitung kenaikan suhu dari arus bocor IDRM pada suhu tinggi agar tidak terjadi thermal runaway.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus bocor suatu SCR pada 25 °C adalah 5 µA, perkirakan arus bocornya secara kasar pada suhu sambungan 105 °C (aturan kelipatan dua tiap 10 °C). [Jawaban: Selisih 80 °C = 8× doubling → 5 µA × 2^8 = 1280 µA = 1,28 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya heatsink memadai pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan perangkat bekerja tanpa pendingin saat suhu casing terasa tidak nyaman disentuh (&gt;60–70 °C) di ruangan tertutup.</p>

  </details>

  <details>
  <summary><h3>D. Pemicuan Cahaya (Light-Activated SCR / LASCR &amp; Optotriac)</h3></summary>
  <p><strong>Catatan:</strong> Kenalkan konsep penyalaan optik tanpa kontak listrik langsung untuk isolasi tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami dasar fisika pasangan foton-elektron yang juga menjadi prinsip optotriac isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Foton cahaya dengan energi cukup (hν &gt; Eg silikon ≈ 1,1 eV) menembus jendela optik ke lapisan P2/J2 dan membangkitkan pasangan elektron-hole.</li>
<li>Arus foto ini bertindak identik dengan arus gate eksternal untuk memicu kondisi regeneratif.</li>
<li>Aplikasi paling luas dalam kontrol daya AC modern adalah optotriac (seperti seri MOC302x/MOC304x) yang mengisolasi mikrokontroler dari jala-jala 230 V.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemicuan optik adalah metode penyalaan thyristor menggunakan radiasi foton (biasanya inframerah dari LED internal) sehingga menjamin isolasi galvanik penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Energi foton: E = h × c / λ ≥ 1,1 eV (λ ≤ ~1100 nm untuk silikon).</li><li>LED inframerah 850–940 nm ideal untuk memicu struktur silikon.</li><li>Isolasi optik khas optotriac mencapai 5000–7500 V peak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi foton inframerah dengan panjang gelombang λ = 940 nm (h = 6,626e-34 J·s, c = 3e8 m/s, 1 eV = 1,602e-19 J). [Jawaban: E = (6,626e-34 × 3e8) / (940e-9 × 1,602e-19) = 1,32 eV (&gt; 1,1 eV celah pita silikon)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi Bab 19 (Isolasi Optik dan Optotriac).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap isolasi optik membuat jalur gate tidak lagi memerlukan pembatas arus ke perangkat daya utama.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Pencegahan False Triggering di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Sajikan panduan praktis berlapis untuk mengamankan SCR dari semua sumber pemicuan palsu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membawa pulang checklist siap pakai untuk men-debug SCR yang menyala sendiri di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pasang snubber R-C paralel A-K untuk membatasi laju dV/dt dari pensaklaran beban.</li>
<li>Tambahkan varistor (MOV) paralel A-K atau jaringan suplai untuk memotong lonjakan tegangan sebelum menyentuh VDRM.</li>
<li>Pasang RGK (220 Ω–1 kΩ) dan kapasitor filter kecil (10–100 nF bila perlu) pada jalur gate-katoda untuk membuang derau HF.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mitigasi false triggering menggabungkan perlindungan di sisi tegangan utama (snubber, MOV), sisi gate (RGK, layout pendek), dan sisi termal (heatsink).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa V_transien &lt; V_DRM (atasi dengan MOV).</li><li>Periksa dV/dt &lt; rating Tj max (atasi dengan snubber R-C).</li><li>Periksa V_noise(GK) &lt; V_GD = 0,2 V (atasi dengan RGK &amp; layout pendek).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kontrol pemanas SCR tiba-tiba menyala sendiri hanya setiap kali kompresor AC di ruangan sebelah mulai start. Sebutkan penyebab paling mungkin dan dua solusi utama. [Jawaban: Transien tegangan dan dV/dt tinggi dari start kompresor; solusi utama adalah snubber R-C paralel A-K, MOV pelindung lonjakan, serta resistor RGK pada gate]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8 dengan Bab 18 (Proteksi).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menaikkan nilai IGT perangkat tanpa memasang snubber atau MOV saat berhadapan dengan derau induktif ekstrem.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Komutasi dan Pemadaman SCR (Natural vs Paksa, Waktu Turn-Off tq)</h2></summary>

<p><em>Konteks bab:</em> Karena gate SCR tidak dapat mematikan perangkat, bab ini membahas mekanisme pemadaman alami pada arus AC serta prinsip komutasi paksa pada arus DC dan batas waktu tq.</p>

  <details>
  <summary><h3>A. Alasan Gate Tidak Dapat Memadamkan SCR Standar</h3></summary>
  <p><strong>Catatan:</strong> Gunakan analogi muatan tersimpan di P2 dan N1 serta loop umpan balik tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti mengapa melepas atau menolkan tegangan gate tidak berefek pada SCR yang sudah terkunci.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Begitu plasma konduksi memenuhi seluruh penampang silikon, arus pembawa minoritas dari Q1 dan Q2 jauh melampaui arus yang dapat ditarik keluar melalui elektroda gate.</li>
<li>Meskipun gate di-groundkan atau diberi bias balik kecil, umpan balik regeneratif tetap terjaga oleh arus Anode itu sendiri.</li>
<li>Satu-satunya cara memadamkan SCR standar adalah memutus atau menurunkan arus Anode di bawah IH selama waktu lebih lama dari tq.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi adalah proses menghentikan arus konduksi thyristor dan memulihkan kemampuan blokir majunya tanpa merusak perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat padam: I_A &lt; I_H selama t ≥ t_q.</li><li>Pada kondisi arus searah murni (DC), dibutuhkan rangkaian tambahan untuk memaksa I_A → 0.</li><li>Catatan cakupan: varian thyristor yang dapat dipadamkan lewat gate tidak dibahas dalam buku ini.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah SCR TYN612 sedang menghantarkan 5 A dari sumber DC 12 V lalu kaki gate langsung dihubungkan ke ground (Cathode), berapa arus Anode sesaat sesudahnya? [Jawaban: Tetap 5 A (SCR tidak padam)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep komutasi alami (Subbab 9.2) dan komutasi paksa (Subbab 9.3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mematikan SCR dengan menarik kaki gate ke tegangan negatif berlebih hingga melampaui batas VRGM 5 V.</p>

  </details>

  <details>
  <summary><h3>B. Komutasi Alami (Line / Natural Commutation) pada Tegangan AC</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan peran zero-crossing jaringan jala-jala 50/60 Hz dalam memadamkan SCR secara otomatis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan titik padam SCR pada beban resistif dan keterlambatan padam pada beban induktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada beban resistif murni AC, arus turun tepat bersama tegangan menuju nol pada sudut 180° (10 ms pada 50 Hz).</li>
<li>Setengah siklus negatif berikutnya memberikan bias balik alami selama 10 ms penuh — ratusan kali lebih panjang dari tq — sehingga SCR pulih sempurna.</li>
<li>Pada beban induktif AC, arus tertinggal terhadap tegangan sehingga SCR tetap menghantar melewati titik 180° hingga energi induktor habis.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi alami adalah pemadaman thyristor tanpa rangkaian bantu khusus karena polaritas tegangan sumber AC berbalik arah sendiri setiap setengah siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Frekuensi 50 Hz → durasi satu setengah siklus = 10 ms; frekuensi 60 Hz → 8,33 ms.</li><li>Pada beban induktif, sudut padam β &gt; 180° (terdapat ekor tegangan negatif di beban).</li><li>Dioda freewheeling paralel beban induktif DC mencegah energi induktor memperpanjang konduksi tanpa batas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan AC 50 Hz, berapa milidetik durasi bias balik maksimum yang tersedia untuk memadamkan SCR penyearah setengah gelombang beban resistif? [Jawaban: 1 / (2 × 50 Hz) = 0,010 s = 10 ms]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan kontrol fasa beban induktif di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan arus beban motor/kumparan langsung nol tepat saat tegangan sinus melewati titik 180°.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip Komutasi Paksa (Forced Commutation) untuk Rangkaian DC</h3></summary>
  <p><strong>Catatan:</strong> Uraikan konsep pemadaman arus DC dengan kapasitor komutasi atau sakelar shunt paralel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami ide dasar memaksa arus Anode turun nol atau menerapkan bias balik sesaat pada aplikasi DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada sistem DC (seperti rangkaian pengujian crowbar atau konverter DC klasik), sumber tidak pernah melewati nol.</li>
<li>Komutasi shunt mekanis atau elektronik: menutup jalur paralel berimpedansi lebih rendah untuk mengalihkan arus dari SCR sehingga IA &lt; IH.</li>
<li>Komutasi kapasitor bermuatan: melepas tegangan balik dari kapasitor pra-isi melintasi A-K SCR untuk segera menghentikan arus dan memberi bias balik selama t &gt; tq.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi paksa adalah metode menghentikan aliran arus SCR pada sumber DC dengan mengalihkan arus atau menyuntikkan tegangan balik sementara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Waktu bias balik dari kapasitor komutasi: t_off ≈ (C × V_C) / I_beban.</li><li>Syarat berhasil padam: t_off &gt; t_q.</li><li>Untuk banyak aplikasi DC baru (bukan crowbar), perangkat transistor daya sering lebih sederhana daripada komutasi paksa SCR.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kapasitor komutasi 10 µF diisi tegangan balik 24 V untuk memadamkan beban DC 2 A. Perkirakan durasi waktu padam t_off yang tersedia. [Jawaban: t_off ≈ (10e-6 × 24) / 2 = 120 µs]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep reset crowbar dan batas waktu tq pada Subbab 9.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor komutasi terlalu kecil sehingga waktu bias balik lebih pendek dari tq dan SCR kembali menyala.</p>

  </details>

  <details>
  <summary><h3>D. Waktu Pemulihan Turn-Off (tq) dan Risiko Re-triggering</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan dua tahap tq: waktu pemulihan balik trr dan waktu rekombinasi gr.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan tegangan maju tidak boleh segera dipasang kembali sesaat setelah arus mencapai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tahap 1 (t_rr): menghilangkan muatan berlebih dari sambungan J1 dan J3.</li>
<li>Tahap 2 (t_gr): menunggu rekombinasi muatan minoritas yang tersimpan di lapisan tengah N1 (yang melingkupi J2).</li>
<li>Jika tegangan maju diterapkan kembali sebelum tq selesai, muatan tersisa langsung memicu ulang SCR (re-triggering) meski gate terbuka.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turn-off time tq adalah interval minimum dari saat arus Anode turun nol hingga tegangan maju VDRM dapat diterapkan kembali tanpa membuat SCR menyala ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>t_q = t_rr + t_gr.</li><li>SCR standar jala-jala memiliki tq tipikal puluhan hingga ratusan mikrodetik (sangat cukup untuk 50/60 Hz).</li><li>Suhu Tj tinggi memperpanjang tq karena rekombinasi pembawa melambat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SCR memiliki tq = 100 µs. Berapakah frekuensi gelombang persegi bipolar maksimum teoritis yang masih memungkinkan perangkat memiliki margin pemulihan minimal 2× per setengah siklus? [Jawaban: Setengah siklus ≥ 200 µs → periode ≥ 400 µs → f_max ≤ 2,5 kHz]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas frekuensi SCR dengan batas komutasi TRIAC di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengoperasikan SCR standar jala-jala (50/60 Hz) sebagai sakelar inverter PWM berfrekuensi 20 kHz.</p>

  </details>

  <details>
  <summary><h3>E. Pemadaman pada Rangkaian Proteksi Crowbar</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bagaimana rangkaian crowbar DC memicu sekring hingga putus lalu mereset sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang dan menganalisis alur pemadaman sistem crowbar tegangan lebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika tegangan catu daya DC melampaui ambang zener, SCR (seperti TYN612 atau BT151-800R) dipicu untuk langsung meng-hubung-singkatkan rel daya.</li>
<li>Arus hubung singkat lonjakan yang melampaui rating sekring (I2t sekring &lt; I2t SCR) memutuskan sekring dengan cepat untuk melindungi beban sensitif.</li>
<li>Setelah sekring putus, arus Anode jatuh ke nol sehingga SCR kembali ke kondisi blokir saat sekring diganti.</li>
<li>Sumber: <a href="https://www.ween-semi.com/products/thyristors-triacs/scrs/363">WeEn Semiconductors BT151-800R</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian crowbar adalah proteksi tegangan lebih aktif yang sengaja memutus sekring hulu menggunakan hubung singkat SCR cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat koordinasi: I2t(sekring) &lt; I2t(SCR).</li><li>Pada TYN612: I2t maksimum = 98 A^2s (tp = 10 ms).</li><li>Pastikan tegangan ambang zener berada di atas tegangan operasi normal + toleransi riak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian crowbar memakai TYN612 (I2t = 98 A^2s pada 10 ms). Apakah sekring cepat dengan rating lebur total I2t = 35 A^2s akan melindungi SCR dengan benar? [Jawaban: Ya, karena 35 A^2s &lt; 98 A^2s sehingga sekring putus lebih dahulu sebelum SCR rusak]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke perhitungan I2t dan koordinasi sekring pada Bab 10 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sekring lambat (slow-blow) dengan I2t lebih besar dari SCR sehingga SCR meledak lebih dulu saat crowbar bekerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Dinamika Switching SCR, Rating dI/dt, Surge ITSM, dan I²t</h2></summary>

<p><em>Konteks bab:</em> Bab terakhir bagian SCR ini membedah batasan dinamis saat transisi penyalaan, efek penyebaran plasma lokal, lonjakan arus hubung singkat, dan perhitungan I²t.</p>

  <details>
  <summary><h3>A. Waktu Turn-On Gate (tgt): Delay Time (td) dan Rise Time (tr)</h3></summary>
  <p><strong>Catatan:</strong> Bedakan durasi tunggu awal td dari laju penurunan tegangan VAK selama tr.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami profil transien arus dan tegangan saat SCR baru menerima pulsa gate.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Delay time (td): selang waktu sejak pulsa gate mencapai 10% hingga arus Anode mulai naik mencapai 10% nilai akhir.</li>
<li>Rise time (tr): selang waktu saat arus Anode naik dari 10% ke 90% sementara tegangan jatuh dari 90% ke 10%.</li>
<li>Total turn-on time tgt = td + tr (umumnya 1–3 µs pada SCR daya menengah).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Turn-on time tgt adalah total waktu transisi dinamis SCR dari kondisi blokir penuh menuju konduksi penuh sejak pulsa gate diterapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>t_gt = t_d + t_r.</li><li>Arus gate yang lebih kuat (≥ 2× IGT) dengan rise time cepat (≤ 100 ns) memperpendek td.</li><li>Rugi daya switching terkonsentrasi tinggi selama interval t_r saat arus dan tegangan keduanya masih besar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika SCR memiliki td = 0,8 µs dan tr = 1,4 µs, berapakah waktu penyalaan total tgt? [Jawaban: tgt = 0,8 + 1,4 = 2,2 µs]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan syarat pengujian dI/dt datasheet.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai arus gate tepat pas ambang IGT yang memperpanjang delay time dan memperbesar panas lokal awal.</p>

  </details>

  <details>
  <summary><h3>B. Batas Kritis Laju Kenaikan Arus (dI/dt) dan Fenomena Hot Spot</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan penyebaran plasma konduksi dari area dekat gate ke seluruh luas die silikon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa arus beban tidak boleh naik melampaui 50 A/µs pada TYN612 dan BTA16.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada saat awal penyalaan, hanya area sempit di dekat sambungan gate yang menghantar arus.</li>
<li>Plasma konduksi menyebar menyamping dengan kecepatan terbatas (~0,1 mm/µs). Jika arus naik terlalu cepat, kerapatan arus di area sempit tersebut melelehkan silikon (hot spot).</li>
<li>Nilai batas kritis dI/dt untuk TYN612 (F = 60 Hz, Tj = 125 °C) dan BTA16 (F = 120 Hz, Tj = 125 °C) keduanya sebesar 50 A/µs.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Critical dI/dt adalah laju kenaikan arus Anode maksimum sesaat setelah penyalaan yang tidak menyebabkan kerusakan termal lokal di dekat gerbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>dI/dt = V_pk / L_seri.</li><li>L_min = V_pk / (dI/dt)_max.</li><li>Induktansi seri kecil (di-dt choke berupa inti ferit beberapa mikrohenry) efektif membatasi laju arus kapasitor snubber atau beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan AC 230 V RMS (Vpk = 325 V), hitung induktansi seri minimum L_min agar laju dI/dt saat penyalaan di puncak gelombang tidak melampaui 50 A/µs. [Jawaban: L_min = 325 V / 50 A/µs = 6,5 µH]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pemasangan resistor seri pada snubber R-C di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor paralel langsung melintasi A-K tanpa resistor seri sehingga debit kapasitor memicu dI/dt ekstrem yang membakar area gate.</p>

  </details>

  <details>
  <summary><h3>C. Rating Surge Non-Repetitif (ITSM) Satu Siklus</h3></summary>
  <p><strong>Catatan:</strong> Bedakan pulsa 50 Hz (10 ms setengah siklus / 20 ms penuh) dan 60 Hz (8,3 ms setengah siklus).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membaca batas ITSM datasheet dengan tepat untuk berbagai kondisi gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>TYN612: ITSM = 145 A pada tp = 8,3 ms (60 Hz setengah siklus), Tj awal = 25 °C.</li>
<li>BTA16: ITSM = 160 A pada tp = 20 ms (50 Hz siklus penuh), Tj awal = 25 °C.</li>
<li>BT151-800R: ITSM = 120 A; MCR100-8: ITSM = 10 A.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ITSM adalah arus puncak non-repetitif sesaat yang dapat ditahan thyristor dalam kondisi darurat (jarang terjadi) tanpa kehilangan integritas mekanis atau termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jangan memakai ITSM untuk operasi periodik (misal arus start motor berulang tiap menit).</li><li>Periksa grafik ITSM vs jumlah siklus pada datasheet: nilai puncak turun drastis bila berlangsung &gt;1 siklus.</li><li>Pada Tj awal 125 °C, ketahanan ITSM lebih kecil dibanding angka datasheet 25 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ITSM TYN612 (145 A) terhadap arus inrush puncak 120 A yang terjadi sesaat ketika lampu filamen dingin dinyalakan. Berapa margin sisa ITSM? [Jawaban: 145 A − 120 A = 25 A (margin 17,2%, tetapi periksa grafik repetitif bila sering dinyalakan)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi perhitungan I2t di Subbab 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi pengujian Tj awal = 25 °C saat menilai apakah perangkat panas (Tj = 110 °C) sanggup menahan lonjakan hubung singkat.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Nilai Lebur I²t dan Koordinasi Sekring Cepat</h3></summary>
  <p><strong>Catatan:</strong> Gunakan rumus integrasi energi panas adiabatik untuk mencocokkan kurva sekring dengan SCR.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi termal I2t dari ITSM untuk memilih sekring semikonduktor yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Selama pulsa hubung singkat sangat singkat (&lt;10 ms), panas tidak sempat keluar ke heatsink (adiabatik); seluruh energi I^2t diserap die silikon.</li>
<li>Datasheet TYN612 mencantumkan nilai fusing I^2t = 98 A^2s pada tp = 10 ms dan Tj = 25 °C.</li>
<li>Aturan proteksi mutlak: I^2t total clearence sekring harus lebih kecil dari I^2t perangkat.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter I2t adalah integral kuadrat arus terhadap waktu yang berbanding lurus dengan energi panas Joule pada sambungan atau elemen sekring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk pulsa setengah sinus durasi t_p: I^2t = 0,5 × I_TSM^2 × t_p.</li><li>Contoh cek TYN612 pada tp = 10 ms (ITSM ≈ 140 A): 0,5 × 140^2 × 0,010 = 98 A^2s.</li><li>Pilih sekring kelas aR / gR (semiconductor fast-acting fuse) dengan I^2t_clearing &lt; I^2t_SCR.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung perkiraan nilai I2t untuk pulsa setengah sinus 10 ms dengan arus puncak ITSM = 160 A. [Jawaban: I2t = 0,5 × 160^2 × 0,010 = 128 A^2s]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 18 (Proteksi Sekring Cepat).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pemutus sirkuit MCB rumah tangga (respons puluhan milidetik) untuk melindungi SCR dari hubung singkat keras.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung Efek Arus Start Motor dan Inrush Beban Kapasitif/Filamen</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan prosedur mengevaluasi lonjakan start terhadap kurva ITSM multi-siklus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai keamanan SCR pada beban dengan lonjakan arus awal 5–10× arus nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Lampu filamen tungsten dingin memiliki resistansi sekitar 1/10 dari kondisi panas sehingga menarik lonjakan arus awal besar selama beberapa siklus pertama.</li>
<li>Motor listrik menarik arus locked-rotor 5–8× arus nominal selama ratusan milidetik hingga rotor berputar.</li>
<li>Gunakan kurva derating ITSM vs jumlah siklus N pada datasheet, atau terapkan soft-start (ramping sudut α perlahan dari 150° menuju 0°).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soft-start adalah teknik menaikkan sudut konduksi secara bertahap pada beberapa siklus AC pertama untuk meredam lonjakan inrush.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_inrush(filamen) ≈ 8–10 × I_nominal.</li><li>Cek grafik I_TSM(N) pada N = 5 hingga 50 siklus untuk beban start motor.</li><li>Bila inrush melampaui kurva, naikkan kelas arus SCR atau aktifkan soft-start.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lampu halogen 1000 W pada 230 V AC memiliki arus nominal panas 4,35 A. Jika lonjakan filamen dingin mencapai 8× arus nominal (nilai puncak √2 kali), berapakah arus puncak lonjakan sesaat? [Jawaban: I_pk = 8 × 4,35 × √2 ≈ 49,2 A (aman di bawah ITSM 145 A TYN612)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan dinamika lonjakan dengan studi kasus dimmer lampu dan motor di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih SCR 5 A untuk lampu halogen 1000 W hanya karena arus nominal panasnya 4,35 A tanpa mengecek lonjakan dingin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: TRIAC: Struktur Lima Lapisan Dua Arah dan Terminal A1-A2-G</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan TRIAC (Triode for Alternating Current) sebagai sakelar AC dua arah terintegrasi, membedah struktur fisiknya, konvensi terminal A1/A2/G, dan karakteristik V-I simetris.</p>

  <details>
  <summary><h3>A. Dari Dua SCR Antiparalel Menuju Satu Chip TRIAC</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan penyatuan struktur PNPN dan NPNP dalam satu die silikon dengan satu terminal gate bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami arsitektur dasar TRIAC yang menyederhanakan rangkaian kontrol AC dibanding dua SCR terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>TRIAC setara secara fungsional dengan dua SCR antiparalel terintegrasi dengan satu elektroda gate bersama.</li>
<li>Terminal utama tidak lagi dinamai Anode/Cathode melainkan Main Terminal 1 / A1 (referensi gate) dan Main Terminal 2 / A2.</li>
<li>BTA16 (16 A RMS, 600/800 V) mengemas fungsi dua arah ini dalam satu kemasan TO-220AB tunggal.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TRIAC adalah thyristor tiga terminal (A1, A2, G) yang mampu memblokir dan menghantarkan arus pada kedua polaritas tegangan AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Polaritas tegangan utama selalu diukur sebagai V_A2 − V_A1.</li><li>Polaritas tegangan gate selalu diukur relatif terhadap A1: V_G − V_A1.</li><li>Hanya dibutuhkan satu rangkaian pemicu gate untuk mengendalikan siklus penuh 360° AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pin referensi untuk menghitung tegangan gate TRIAC selalu A1 (MT1) dan bukan A2 (MT2)? [Jawaban: Karena struktur gate secara fisik berada di sebelah wilayah A1/MT1 sehingga VGT dan IGT bekerja melalui sambungan G–A1]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kelanjutan langsung dari perbandingan SCR antiparalel pada Subbab 5.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi kaki A1 dan A2 pada papan PCB karena mengira TRIAC simetris sepenuhnya seperti resistor.</p>

  </details>

  <details>
  <summary><h3>B. Struktur Lima Lapisan Silikon (N1-P1-N2-P2-N3/N4)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana daerah N3 dan N4 yang ditanam di dekat permukaan membentuk jalur konduksi kedua arah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana arus mengalir ke atas maupun ke bawah dalam satu keping silikon TRIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jalur vertikal utama berisi empat lapisan aktif secara bergantian: P1-N1-P2-N2 untuk satu arah dan N4-P2-N1-P1 untuk arah sebaliknya.</li>
<li>Wilayah gate menyentuh baik lapisan P2 maupun daerah doping N3 secara bersamaan (remote/junction gate).</li>
<li>Kombinasi kontak ganda ini memungkinkan pemicuan dengan arus gate positif maupun negatif.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur lima lapisan pada TRIAC menggabungkan dua susunan PNPN berlawanan dalam satu substrat drift N1 bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Saat V_A2 &gt; V_A1: struktur aktif menyerupai SCR P1-N1-P2-N2.</li><li>Saat V_A2 &lt; V_A1: struktur aktif menyerupai SCR P2-N1-P1-N4.</li><li>Kedua jalur berbagi lapisan drift tengah N1 sehingga tidak terisolasi satu sama lain saat komutasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa dampak berbagi lapisan drift N1 bersama terhadap kinerja komutasi TRIAC dibanding dua SCR terpisah? [Jawaban: Muatan sisa di N1 dari setengah siklus sebelumnya menurunkan kemampuan blokir dV/dt saat polaritas AC berbalik (komutasi lebih sulit)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan (dV/dt)c pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan imunitas komutasi induktif TRIAC standar otomatis setinggi dua SCR diskrit terpisah.</p>

  </details>

  <details>
  <summary><h3>C. Konvensi Terminal A1, A2, G dan Kemasan TO-220AB Ins. vs Non-Ins.</h3></summary>
  <p><strong>Catatan:</strong> Tegaskan perbedaan kode BTA (tab terisolasi) dan BTB (tab terhubung ke A2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian kemasan TRIAC yang aman untuk pemasangan heatsink bersama atau sasis logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BTA16: kemasan TO-220AB Insulated dengan bantalan keramik internal berating 2500 VRMS (UL1557 file E81734).</li>
<li>BTB16: kemasan TO-220AB tidak terisolasi (tab logam terhubung langsung ke terminal A2 bertegangan jala-jala).</li>
<li>Konsekuensi termal: Rth(j-c) AC BTA16 adalah 2,1 °C/W, lebih besar dari BTB16 sebesar 1,2 °C/W.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Insulated tab berarti isolasi listrik dielektrik terintegrasi di dalam kemasan antara tab mounting logam dan terminal daya utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Susunan kaki standar depan (kiri → kanan) TO-220AB BTA16/BTB16: 1 = A1, 2 = A2, 3 = G.</li><li>BTA16: Tc max pada 16 A RMS = 86 °C (karena Rth(j-c) 2,1 °C/W).</li><li>BTB16: Tc max pada 16 A RMS = 100 °C (karena Rth(j-c) 1,2 °C/W).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih kenaikan suhu junction-to-case (ΔT_jc) antara BTA16 (2,1 °C/W) dan BTB16 (1,2 °C/W) saat keduanya membuang daya 12 W. [Jawaban: ΔT_jc BTA16 = 25,2 °C; ΔT_jc BTB16 = 14,4 °C; selisih = 10,8 °C lebih panas pada BTA16]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perhitungan heatsink Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang BTB16 langsung ke heatsink aluminium yang dapat disentuh pengguna tanpa pad isolator mika.</p>

  </details>

  <details>
  <summary><h3>D. Karakteristik V-I Simetris pada Kuadran I dan Kuadran III</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan bentuk kurva maju kuadran I dan kurva mundur kuadran III pada TRIAC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca parameter VDRM, VT, V_t0, R_d, dan IH untuk kedua setengah siklus AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Berbeda dari SCR, kurva V-I TRIAC bersifat simetris di kuadran I (V_A2 &gt; V_A1, I &gt; 0) dan kuadran III (V_A2 &lt; V_A1, I &lt; 0).</li>
<li>Datasheet BTA16 menyatakan parameter VT max = 1,55 V (ITM = 22,5 A, tp = 380 µs, Tj = 25 °C) berlaku untuk kedua polaritas.</li>
<li>Model linear Tj = 125 °C untuk BTA16: Vt0 = 0,85 V max, Rd = 25 mΩ max.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri V-I berarti TRIAC memiliki tegangan blokir VDRM yang sama dan jatuh tegangan konduksi VT yang sama di kedua arah arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk beban AC sinus penuh (360°): I_AV(setengah siklus) = I_RMS × (2√2 / π) ≈ 0,90 × I_RMS.</li><li>P_AV(TRIAC) = V_t0 × (0,90 × I_RMS) + R_d × I_RMS^2.</li><li>Tidak ada istilah VRRM terpisah yang berbeda karena kedua arah adalah kondisi blokir/konduksi aktif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung disipasi daya konduksi rata-rata BTA16 pada beban AC sinus penuh 10 A RMS dengan Vt0 = 0,85 V dan Rd = 25 mΩ (Tj = 125 °C). [Jawaban: P_AV = 0,85 × (0,90 × 10) + 0,025 × 10^2 = 7,65 + 2,50 = 10,15 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung kenaikan suhu casing dan heatsink pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi konduksi TRIAC memakai faktor 0,45×I_RMS (rumus satu setengah siklus) sehingga meremehkan panas menjadi setengahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batasan Frekuensi Operasi TRIAC (50/60 Hz vs 400 Hz)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan mengapa TRIAC komersial dirancang optimal untuk jala-jala frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan TRIAC jarang dipakai di atas beberapa ratus hertz.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Waktu komutasi dan pembuangan muatan tersimpan di lapisan N1 membatasi laju pergantian polaritas TRIAC.</li>
<li>Sebagian besar TRIAC standar seperti BTA16 dikarakterisasi pada 50–60 Hz (dan sebagian tipe khusus avionik pada 400 Hz).</li>
<li>Pada frekuensi tinggi, waktu jeda zero-crossing menjadi terlalu pendek sehingga laju (dV/dt)c memicu penyalaan ulang tak terkendali.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas frekuensi TRIAC ditentukan oleh kombinasi waktu rekomendasi pembawa minoritas di lapisan N1 bersama dan laju kenaikan tegangan balik komutasi (dV/dt)c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pada 50 Hz: periode T = 20 ms, waktu tiap setengah siklus = 10 ms.</li><li>Pada 60 Hz: periode T = 16,67 ms, waktu tiap setengah siklus = 8,33 ms.</li><li>Pada 400 Hz: periode T = 2,5 ms (membutuhkan TRIAC tipe khusus komutasi cepat).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi 400 Hz dibandingkan 50 Hz, berapa kali lebih besar laju perubahan arus dI/dt di titik zero-crossing untuk arus RMS yang sama? [Jawaban: 400 Hz / 50 Hz = 8 kali lebih besar]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis (dI/dt)c dan (dV/dt)c pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai BTA16 standar untuk mengendalikan keluaran inverter AC berfrekuensi tinggi (misal 2–10 kHz).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Empat Kuadran Operasi TRIAC (Q I, Q II, Q III, Q IV)</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengklasifikasikan keempat mode pemicuan TRIAC berdasarkan polaritas A2 dan Gate terhadap A1, serta menjelaskan alasan efisiensi dan sensitivitas tiap kuadran.</p>

  <details>
  <summary><h3>A. Definisi Empat Kuadran Pemicuan (I+, II−, III−, IV+)</h3></summary>
  <p><strong>Catatan:</strong> Buat matriks polaritas tegangan A2-A1 dan polaritas arus gate IG-A1 untuk Q I hingga Q IV.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung menentukan kuadran kerja sebuah rangkaian TRIAC dari skematik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kuadran I (Q I / I+): A2 positif terhadap A1, Gate positif (IG &gt; 0).</li>
<li>Kuadran II (Q II / II−): A2 positif terhadap A1, Gate negatif (IG &lt; 0).</li>
<li>Kuadran III (Q III / III−): A2 negatif terhadap A1, Gate negatif (IG &lt; 0).</li>
<li>Kuadran IV (Q IV / IV+): A2 negatif terhadap A1, Gate positif (IG &gt; 0).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran operasi TRIAC didefinisikan oleh pasangan tanda (polaritas V_A2-A1, polaritas I_G): I (+,+), II (+,−), III (−,−), IV (−,+).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa polaritas tegangan V_A2 − V_A1 terlebih dahulu.</li><li>Periksa arah arus gate (masuk ke G = +, keluar dari G = −).</li><li>Catat kuadran tertinggi yang digunakan saat membaca IGT(max) pada datasheet.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika TRIAC dipicu dengan arus gate yang selalu ditarik ke negatif (−IG) oleh mikrokontroler selama satu siklus AC penuh, kuadran mana saja yang digunakan? [Jawaban: Kuadran II (+,−) pada setengah siklus positif dan Kuadran III (−,−) pada setengah siklus negatif]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perancangan pemicu paling efisien di Subbab 12.3–12.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melabeli kuadran II dan IV terbalik karena membandingkan gate terhadap A2 alih-alih A1.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Kuadran I dan Kuadran III (Mode Sensitivitas Tinggi)</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan kesamaan polaritas antara A2 dan Gate pada Q I (+,+) dan Q III (−,−).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti mengapa pasangan Q I &amp; Q III paling mudah dipicu dan paling sering dipakai bersama DIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada Q I, arus gate positif langsung menstimulasi lapisan P2-N2 seperti SCR klasik.</li>
<li>Pada Q III, arus gate negatif menginjeksi pembawa melalui remote gate N3 secara efisien.</li>
<li>Pada BTA16-600B standar, IGT maksimum Q I dan Q III sama besar yaitu 50 mA (serta IL = 60 mA max).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode polaritas sejenis (Q I dan Q III) terjadi ketika polaritas sinyal gate selalu mengikuti polaritas tegangan utama A2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rangkaian DIAC-TRIAC secara alami hanya bekerja di Q I dan Q III.</li><li>Rangkaian optotriac (MOC302x/304x) yang disuplai dari A2 juga hanya bekerja di Q I dan Q III.</li><li>Arus driver yang dibutuhkan di Q I &amp; Q III jauh lebih seragam dan rendah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah dimmer AC menggunakan DIAC DB3 dan TRIAC BTA16-600B. Kuadran mana yang dioperasikan saat siklus AC positif dan negatif? [Jawaban: Q I saat positif dan Q III saat negatif]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan Bab 16 (DIAC) dan Bab 19 (Optotriac).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rangkaian optotriac AC yang mengambil daya dari A2 bekerja di kuadran IV.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Kuadran II dan Mengapa Ia Aman untuk Drive DC Negatif</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan aliran muatan pada Q II (+,−) serta kenaikan arus pengunci IL yang lebih tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan banyak rangkaian mikrokontroler memilih menarik arus keluar dari gate (sinking / −IG).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada Q II (A2 positif, G negatif), TRIAC tetap menyala dengan IGT yang sama dengan Q I dan Q III (50 mA max pada BTA16-600B).</li>
<li>Namun arus pengunci IL di Q II dua kali lebih besar daripada kuadran lain: BTA16-600B mencatat IL max = 120 mA di Q II (vs 60 mA di Q I, III, IV).</li>
<li>Menggunakan catu DC negatif pada mikrokontroler (A1 ke +5 V / VDD, gate ditarik ke 0 V lewat NPN/MCU) membuat TRIAC selalu bekerja di Q II dan Q III.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode sinking gate (Q II &amp; Q III) menempatkan terminal A1 pada potensial positif suplai DC dan menarik arus keluar dari terminal gate untuk memicu kedua setengah siklus AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Keunggulan Q II &amp; Q III: menghindari Q IV yang paling tidak sensitif.</li><li>Periksa batas IL khusus kuadran II (120 mA pada BTA16 standar) saat beban berarus kecil.</li><li>Kompatibel penuh dengan TRIAC 3-kuadran Snubberless (BTA16-BW/CW/SW).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa desain kontrol AC berbiaya rendah dengan catu non-isolasi sering menghubungkan terminal A1 TRIAC ke +5 V suplai mikrokontroler? [Jawaban: Agar pin MCU yang menarik ke ground menghasilkan arus gate negatif sehingga memicu Q II dan Q III sekaligus menghindari Q IV yang lemah]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Relevan langsung dengan Bab 13 (TRIAC 3-kuadran).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor driver pas untuk 60 mA pada Q II tanpa memperhatikan bahwa IL Q II mencapai 120 mA.</p>

  </details>

  <details>
  <summary><h3>D. Masalah Kuadran IV (A2 Negatif, Gate Positif) yang Harus Dihindari</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan IGT dan keterbatasan fisik pemicuan Q IV terhadap Q I–III.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan hampir semua panduan desain pabrikan menyarankan menghindari kuadran IV.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada BTA16-600B standar, IGT maksimum di Q IV melompat menjadi 100 mA — tepat dua kali lipat Q I–III (50 mA).</li>
<li>Selain lebih boros arus, Q IV memiliki keterlambatan penyalaan lebih besar dan batas dI/dt efektif lebih lemah.</li>
<li>Pada TRIAC Snubberless dan Logic-Level generasi baru (BTA16-BW, T1610, BTA16-SW), pabrikan secara eksplisit meniadakan spesifikasi pemicuan Q IV (hanya 3 kuadran: Q I, Q II, Q III).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran IV (V_A2 &lt; V_A1, I_G &gt; 0) adalah mode pemicuan paling tidak sensitif dan paling rentan gagal pada TRIAC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan BTA16-600B: IGT(Q I–III) = 50 mA vs IGT(Q IV) = 100 mA.</li><li>Pada TRIAC Snubberless (3Q): Q IV tidak dijamin menyala.</li><li>Solusi: gunakan driver optotriac (selalu Q I &amp; Q III) atau catu negatif DC (selalu Q II &amp; Q III).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang desainer menghubungkan A1 ke ground MCU (0 V) dan memicu BTA16-600B dengan pulsa +5 V, berapa arus gate minimum yang harus dirancang agar setengah siklus negatif tidak gagal menyala? [Jawaban: Minimal 100 mA (sesuai batas IGT max Q IV), dua kali lebih besar daripada memakai Q II–III]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan desain 3-kuadran di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti TRIAC standar 4Q dengan TRIAC Snubberless 3Q (BTA16-600BW) pada rangkaian driver positif sehingga setengah siklus negatif hilang.</p>

  </details>

  <details>
  <summary><h3>E. Rangkuman Perbandingan Parameter BTA16 Antar Kuadran</h3></summary>
  <p><strong>Catatan:</strong> Susun ringkasan numerik IGT, VGT, IH, dan IL langsung dari tabel DS2114 Rev 11.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memiliki referensi cepat siap pakai saat membaca datasheet TRIAC keluarga STMicroelectronics.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BTA16-600B (standar 4Q): IGT max = 50 mA (Q I–III), 100 mA (Q IV); IL max = 60 mA (Q I, III, IV), 120 mA (Q II); IH max = 50 mA.</li>
<li>VGT max = 1,3 V dan VGD min = 0,2 V (Tj = 125 °C) berlaku seragam untuk semua kuadran.</li>
<li>BTA16-600BW (Snubberless 3Q): IGT max = 50 mA (Q I–III saja); dV/dt min = 1000 V/µs vs 400 V/µs pada varian standar.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kuadran datasheet adalah acuan wajib sebelum menetapkan nilai resistor seri gate dan memilih varian standar atau snubberless.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi tiga syarat: kuadran aktif tersedia, I_G ≥ I_GT(max), dan I_beban ≥ I_L(max).</li><li>Pastikan tegangan gate tidak melebihi batas V_GT/I_GM (4 A pada 20 µs).</li><li>Cek apakah V_T dan R_d sesuai pada kedua polaritas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari data DS2114, berapa rasio kenaikan imunitas dV/dt statis dari BTA16-600B (400 V/µs) ke BTA16-600BW (1000 V/µs)? [Jawaban: 1000 / 400 = 2,5 kali lebih kebal]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju Bab 13 (Standar vs Snubberless).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh akhiran B, BW, C, CW, dan SW pada seri BTA16 memiliki spesifikasi arus gate dan dV/dt yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: TRIAC Standar vs Snubberless (3Q) dan Logic-Level</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah evolusi konstruksi TRIAC modern: perbedaan antara seri 4-kuadran standar, 3-kuadran Snubberless untuk beban induktif, dan seri logic-level.</p>

  <details>
  <summary><h3>A. Karakteristik TRIAC Standar 4-Kuadran (BTA16-B / C)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan kapan seri standar 4Q masih relevan dan batas dV/dt statisnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fitur dan keterbatasan TRIAC standar saat diuji pada beban resistif dan induktif ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BTA16-600C/800C: IGT = 25 mA (Q I–III), dV/dt = 200 V/µs min, (dV/dt)c = 5 V/µs min (@ (dI/dt)c = 7 A/ms).</li>
<li>BTA16-600B/800B: IGT = 50 mA (Q I–III), 100 mA (Q IV), dV/dt = 400 V/µs min, (dV/dt)c = 10 V/µs min.</li>
<li>Mendukung pemicuan Q IV bila dibutuhkan oleh desain warisan, tetapi umumnya tetap memerlukan snubber R-C pada beban induktif.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TRIAC standar (4Q) mendukung semua empat kuadran pemicuan namun memiliki pemisahan struktur internal yang lebih rendah antara daerah konduksi positif dan negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Beban resistif murni (pemanas, lampu pijar): varian standar B/C sudah memadai.</li><li>Beban induktif (motor universal, solenoid, trafo): tambahkan snubber R-C atau beralih ke varian Snubberless.</li><li>Periksa akhiran huruf setelah tegangan (B vs BW, C vs CW).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan (dV/dt)c minimum pada Tj = 125 °C antara BTA16-600C (5 V/µs) dan BTA16-600B (10 V/µs). [Jawaban: Varian B memiliki ketahanan komutasi dua kali lipat varian C (10 / 5 = 2×)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pemahaman terhadap inovasi Snubberless di Subbab 13.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai BTA16-600C tanpa snubber untuk motor pompa air hanya karena arus nominalnya mencukupi 16 A.</p>

  </details>

  <details>
  <summary><h3>B. Teknologi Snubberless / Alternistor (3Q: BTA16-BW / CW)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pemisahan dua sel SCR secara fisik di dalam die yang menghilangkan kebutuhan snubber pada beban induktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan TRIAC Snubberless menjadi standar industri untuk motor dan beban induktif berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Istilah Snubberless (merek STMicroelectronics) atau Alternistor/Hi-Com merujuk pada desain 3-kuadran di mana dua struktur SCR dipisahkan secara internal sehingga meminimalkan injeksi muatan silang saat komutasi.</li>
<li>BTA16-600BW/800BW (T1650): IGT = 50 mA (Q I–III), dV/dt statis = 1000 V/µs min, (dI/dt)c = 8,5 A/ms min tanpa snubber pada Tj = 125 °C.</li>
<li>T1635 / BTA16-CW: IGT = 35 mA (Q I–III), dV/dt statis = 500 V/µs min.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TRIAC Snubberless (3Q) adalah TRIAC berkinerja komutasi tinggi yang sengaja menghilangkan operasi Q IV demi ketahanan dV/dt dan (dI/dt)c yang jauh lebih unggul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Wajib beroperasi di Q I, Q II, atau Q III saja.</li><li>Mampu memadamkan beban induktif hingga (dI/dt)c = 8,5 A/ms tanpa bantuan snubber eksternal.</li><li>Cocok langsung sebagai pengganti optotriac + beban motor perkakas dan mesin cuci.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin cuci menggunakan TRIAC 16 A pada motor induktif. Mengapa BTA16-600BW (Snubberless) lebih direkomendasikan daripada BTA16-600B? [Jawaban: Karena BTA16-600BW memiliki dV/dt statis 1000 V/µs (vs 400 V/µs) dan kemampuan komutasi (dI/dt)c = 8,5 A/ms tanpa memerlukan snubber R-C eksternal]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan Bab 14 (Komutasi Beban Induktif).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap label 'Snubberless' berarti komponen juga kebal terhadap lonjakan tegangan di atas VDRM sehingga menghapus MOV pelindung.</p>

  </details>

  <details>
  <summary><h3>C. TRIAC Logic-Level (T1610 / BTA16-SW) untuk Antarmuka Langsung MCU</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi manfaat IGT = 10 mA dibandingkan penurunan imunitas dV/dt pada 40 V/µs.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai untung rugi menghubungkan TRIAC logic-level langsung ke mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>T1610 / BTA16-SW / BTB16-SW: IGT max = 10 mA pada Q I–III (sangat hemat untuk driver langsung).</li>
<li>Kompromi penting: imunitas dV/dt statis turun tajam menjadi hanya 40 V/µs min pada Tj = 125 °C (1/25 dari BTA16-BW).</li>
<li>Sangat penting tetap menggunakan Q II dan Q III (A1 ke +5 V) serta menghindari catu non-isolasi di area yang bisa disentuh pengguna.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TRIAC logic-level adalah varian 3-kuadran berarus gerbang rendah (≤ 10 mA) yang dirancang khusus agar bisa dipicu langsung dari pin logika TTL/CMOS atau mikrokontroler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>I_GT max = 10 mA (Q I–III).</li><li>dV/dt min = 40 V/µs (gate open, Tj = 125 °C).</li><li>Untuk beban induktif atau jalur bising, tetap tambahkan snubber R-C meski bertipe SW.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung resistor seri gate untuk memicu T1610 (IGT max = 10 mA, VGT max = 1,3 V) dari logika 5 V menggunakan arus desain 15 mA (dalam batas arus pin MCU tertentu). [Jawaban: R = (5 − 1,3) / 0,015 = 246,7 Ω (pilih 240 Ω)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan trade-off dengan SCR sensitif MCR100-8 (Subbab 5.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh antarmuka debugging USB pada mikrokontroler yang A1-nya terhubung langsung ke jala-jala AC 230 V tanpa isolator.</p>

  </details>

  <details>
  <summary><h3>D. Panduan Migrasi dari BTA16 Standar ke Snubberless</h3></summary>
  <p><strong>Catatan:</strong> Berikan langkah pemeriksaan wajib sebelum melakukan substitusi komponen di papan produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti komponen lama dengan varian Snubberless tanpa memicu kerusakan baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pastikan skema lama tidak pernah menggunakan kuadran IV (cek polaritas drive gate saat V_A2 negatif).</li>
<li>Bandingkan IGT baru vs lama: jika naik dari 25 mA (C) ke 35 mA (CW) atau 50 mA (BW), periksa kecukupan arus driver dan daya resistor seri.</li>
<li>Uji ulang perilaku komutasi di suhu maksimum kasus Tc sebelum menghapus jaringan snubber lama.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi aman memerlukan verifikasi kompatibilitas kuadran, arus gate, rating tegangan, rating isolasi tab, dan impedansi termal Rth(j-c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek akhiran BTA (insulated 2500 VRMS) vs BTB (non-insulated).</li><li>Cek kelas tegangan: 600 V vs 800 V.</li><li>Cek batas arus driver ≥ I_GT(max) baru × margin.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian lama memakai BTA16-600C (IGT = 25 mA) yang dipicu optotriac MOC3021 pada Q I dan Q III. Apakah aman diganti langsung dengan BTA16-600BW (IGT = 50 mA)? [Jawaban: Periksa dulu resistor gate optotriac agar arus puncak gate cukup menyediakan 50 mA; kuadrannya aman karena Q I &amp; Q III didukung]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 19 (Optotriac) dan Bab 20 (Seleksi).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penggantian drop-in tanpa menghitung ulang resistor gate dan memeriksa apakah Q IV aktif.</p>

  </details>

  <details>
  <summary><h3>E. Membaca Kode Penamaan Part Number TRIAC Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Urai arti tiap blok huruf dan angka pada kode BTA16-600BW dan T1635-800G.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kode produk di katalog komponen secara instan tanpa salah pesan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BTA = insulated tab (2500 VRMS); BTB = non-insulated tab.</li>
<li>16 = arus nominal 16 A RMS; 600 / 800 = tegangan blokir VDRM dalam volt.</li>
<li>C = 25 mA 4Q; B = 50 mA 4Q; SW = 10 mA 3Q; CW = 35 mA 3Q; BW = 50 mA 3Q (Snubberless).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode part number mengompresi informasi isolasi kemasan, arus RMS, tegangan blokir, sensitivitas gate, dan teknologi kuadran ke dalam satu string pendek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>BTA [arus] - [tegangan] [sensitivitas + W untuk Snubberless].</li><li>T [arus 2 digit] [IGT 2 digit] - [tegangan] [kemasan, misal G = D2PAK].</li><li>Selalu konfirmasi versi dokumen datasheet terbaru (contoh DS2114 Rev 11).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Terjemahkan spesifikasi lengkap dari kode komponen BTA16-800BW menurut DS2114. [Jawaban: TRIAC tab terisolasi (2500 VRMS), arus 16 A RMS, tegangan blokir 800 V, IGT 50 mA, varian Snubberless 3 kuadran]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan praktis saat pengadaan komponen produksi di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencari kata kunci 'BTA16' saat membeli stok sehingga mendapat campuran acak varian 600C, 600B, dan 800BW.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Komutasi TRIAC pada Beban Induktif dan Parameter (dV/dt)c / (dI/dt)c</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengupas masalah paling menantang dalam penggunaan TRIAC: kegagalan memadam pada beban induktif akibat pergeseran fasa arus dan tegangan loncatan balik.</p>

  <details>
  <summary><h3>A. Pergeseran Fasa Beban Induktif dan Momen Zero-Crossing Arus</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kondisi tegangan saat arus turun nol antara beban resistif dan beban induktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa tegangan AC tiba-tiba melompat melintasi TRIAC tepat saat arus induktif mencapai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada beban resistif, saat arus nol maka tegangan sumber juga nol (dV/dt rendah).</li>
<li>Pada beban induktif (sudut fasa φ), ketika arus mencapai nol maka tegangan sumber sudah berada pada nilai tinggi sebesar Vpk × sin(φ) dengan polaritas berlawanan!</li>
<li>Begitu TRIAC padam, tegangan beban yang semula nol langsung melompat menuju tegangan sumber tersebut dalam hitungan mikrodetik.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut pergeseran fasa φ adalah sudut keterlambatan arus terhadap tegangan pada beban induktif (cos φ = power factor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tegangan loncatan balik saat padam: ΔV = V_pk × sin(φ).</li><li>Untuk motor dengan cos φ = 0,8 → sin φ = 0,6 → pada 230 V RMS (Vpk = 325 V), loncatan mencapai ~195 V!</li><li>Laju loncatan ini menjadi ujian langsung terhadap batas (dV/dt)c TRIAC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan 230 V RMS (Vpk = 325 V), sebuah motor AC memiliki faktor daya cos φ = 0,6 (sehingga sin φ = 0,8). Berapakah tegangan sumber sesaat tepat ketika arus motor melintasi nol? [Jawaban: 325 V × 0,8 = 260 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis bagi (dV/dt)c pada Subbab 14.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa tegangan jala-jala selalu bernilai nol saat TRIAC memadamkan beban motor.</p>

  </details>

  <details>
  <summary><h3>B. Parameter Komutasi Kritis: (dV/dt)c dan (dI/dt)c</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan cara membaca pasangan nilai (dI/dt)c dan (dV/dt)c pada datasheet BTA16.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dI/dt zero-crossing dari arus beban untuk menilai apakah TRIAC akan gagal padam.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat arus sinus turun melintasi nol, kemiringannya sebesar (dI/dt)_zero = ω × I_pk = 2πf × √2 × I_RMS.</li>
<li>Semakin curam (dI/dt)c sebelum nol, semakin banyak muatan minoritas tersisa di silikon sehingga batas (dV/dt)c yang sanggup ditahan semakin kecil.</li>
<li>BTA16-600B standar: (dV/dt)c min = 10 V/µs pada (dI/dt)c = 7 A/ms; sedangkan BTA16-600BW Snubberless: (dI/dt)c min = 8,5 A/ms tanpa snubber pada Tj = 125 °C.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter (dV/dt)c adalah laju kenaikan tegangan maksimum yang masih dapat ditahan TRIAC tepat saat berubah polaritas dari menghantar ke memblokir pada laju penurunan arus (dI/dt)c tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pada 50 Hz: (dI/dt)c [A/ms] = 0,444 × I_RMS [A].</li><li>Pada 60 Hz: (dI/dt)c [A/ms] = 0,533 × I_RMS [A].</li><li>Kegagalan memenuhi salah satu batas membuat TRIAC langsung menyala kembali (latching fail / full ON).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung laju penurunan arus (dI/dt)c di titik zero-crossing untuk beban motor 12 A RMS pada jaringan 50 Hz. [Jawaban: (dI/dt)c = 2π × 50 × √2 × 12 = 5331 A/s = 5,33 A/ms (di bawah batas 7 A/ms BTA16-B dan 8,5 A/ms BTA16-BW)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk desain snubber pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan laju loncatan tegangan komutasi terhadap nilai dV/dt statis (400 V/µs) alih-alih nilai komutasi (dV/dt)c (10 V/µs).</p>

  </details>

  <details>
  <summary><h3>C. Gejala Kegagalan Komutasi (Loss of Control / Half-Wave Runaway)</h3></summary>
  <p><strong>Catatan:</strong> Deskripsikan tanda visual pada osiloskop ketika TRIAC gagal padam di salah satu atau kedua setengah siklus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendiagnosis kegagalan komutasi hanya dengan melihat bentuk gelombang beban atau suara motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bila hanya satu polaritas gagal komutasi, beban menerima gelombang asimetris (seperti penyearah setengah gelombang) yang mengandung komponen DC berbahaya bagi transformator.</li>
<li>Bila kedua polaritas gagal, TRIAC terkunci pada daya penuh 100% dan tidak merespons pengaturan sudut fasa.</li>
<li>Kegagalan sering baru muncul setelah perangkat memanas selama beberapa menit karena (dV/dt)c turun drastis saat Tj mendekati 125 °C.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi gagal adalah ketidakmampuan TRIAC memulihkan keadaan blokir saat arus induktif mencapai nol sehingga beban langsung terhubung penuh atau asimetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa asimetri arus dengan osiloskop saat suhu kasus mendekati stabil panas.</li><li>Tambahkan komponen DC blocking/perbaiki snubber bila muncul dengungan keras pada transformator.</li><li>Pastikan pengujian dilakukan pada Tj tinggi (gunakan pemanas uji bila perlu).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kontrol transformator 230 V bekerja normal selama 2 menit pertama, lalu tiba-tiba mengeluarkan suara dengungan keras dan tegangan keluaran melonjak penuh. Apa dugaan penyebab utamanya? [Jawaban: Kegagalan komutasi akibat naiknya suhu sambungan Tj yang menurunkan batas (dV/dt)c TRIAC]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis suhu (Bab 20) dengan snubber (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rangkaian aman hanya setelah pengujian 10 detik pada suhu ruang dingin 25 °C.</p>

  </details>

  <details>
  <summary><h3>D. Peran Rangkaian Snubber R-C dalam Membatasi (dV/dt)c</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan mekanisme redaman laju lompatan tegangan oleh resistor seri Rs dan kapasitor Cs.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi awal Rs dan Cs untuk menurunkan (dV/dt)c di bawah 10 V/µs.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Snubber R-C yang dipasang paralel dengan A1-A2 memberikan jalur arus sisa induktif sehingga memperlambat lonjakan tegangan saat TRIAC padam.</li>
<li>Tanpa resistor seri Rs, kapasitor Cs akan mengosongkan muatannya langsung ke TRIAC saat menyala dan merusak perangkat akibat dI/dt ekstrem.</li>
<li>Nilai awal klasik jala-jala 230 V: Cs = 100 nF (rating X2 275 VAC / ≥ 400 V DC) dan Rs = 39–100 Ω (daya ≥ 1–2 W).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jaringan snubber R-C adalah peredam seri resistor-kapasitor yang membatasi laju kenaikan tegangan (dV/dt)c sekaligus meredam osilasi induktansi beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Arus debit puncak saat TRIAC menyala: I_discharge = V_pk / R_s.</li><li>Daya disipasi rata-rata pada Rs di frekuensi f: P_Rs ≈ C_s × V_RMS^2 × f.</li><li>Untuk beban resistif murni dengan kontrol fasa, pastikan arus bocor kapasitif 2πf·Cs·VRMS tidak menghangatkan beban kecil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah snubber memakai Cs = 100 nF dan Rs = 47 Ω pada jaringan 230 V AC 50 Hz. Hitung perkiraan arus debit puncak saat TRIAC menyala di puncak 325 V dan disipasi rata-rata di Rs. [Jawaban: I_pk = 325 / 47 = 6,9 A; P_Rs ≈ 100e-9 × 230^2 × 50 ≈ 0,26 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam secara lengkap dalam Bab 18 (Proteksi).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor biasa non-X2 (misal keramik 50 V atau Mylar 100 V) pada jaringan jala-jala 230 V AC.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan Kapan Memakai Snubberless vs Snubber Eksternal vs Antiparalel SCR</h3></summary>
  <p><strong>Catatan:</strong> Buat pohon keputusan praktis berdasarkan arus beban, faktor daya, dan tingkat bising jala-jala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung memutuskan topologi sakelar AC terbaik sejak awal perancangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Beban resistif (&lt;16 A): BTA16 standar (B/C) tanpa snubber sudah memadai.</li>
<li>Beban induktif kecil–menengah (motor perkakas, pompa, kipas &lt;16 A): BTA16-BW/CW Snubberless (tambahkan MOV untuk lonjakan tegangan).</li>
<li>Beban induktif sangat berat (&gt;16 A, cos φ sangat rendah, atau lingkungan industri bising): dua SCR antiparalel + snubber R-C.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan topologi sakelar AC menyeimbangkan biaya BOM, ukuran PCB, keandalan komutasi, dan batas arus/daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek arus RMS: ≤ 16 A → TRIAC; &gt; 16 A atau induktif berat → pertimbangkan 2× SCR antiparalel.</li><li>Cek (dI/dt)c = 0,444 × I_RMS (50 Hz) terhadap datasheet.</li><li>Tambahkan snubber R-C bila faktor daya &lt; 0,7 atau terdapat derau pensaklaran berat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengendalikan kompresor induktif 12 A RMS (50 Hz, cos φ = 0,55), topologi mana dari ketiga pilihan di atas yang paling aman dengan tetap hemat ruang PCB? [Jawaban: BTA16-800BW Snubberless ditambah MOV pelindung dan opsi snubber R-C sebagai cadangan ruang PCB]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan bagian SCR (Bab 5) dan TRIAC (Bab 11–14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus footprint snubber R-C dari PCB prototipe sebelum pengujian beban induktif aktual selesai dilakukan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: DIAC: Struktur Symmetrical Trigger Diode dan Kurva Negatif-Resistif</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas DIAC (Diode for Alternating Current) sebagai perangkat pemicu simetris dua terminal berbasis fenomena breakover yang sangat ideal untuk menggerakkan gate TRIAC.</p>

  <details>
  <summary><h3>A. Konstruksi Simetris Dua Terminal Tanpa Gate</h3></summary>
  <p><strong>Catatan:</strong> Gambarkan struktur PNP / PNPN simetris tiga-lapisan atau lima-lapisan tanpa elektroda gate.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa DIAC bersifat nonpolar (simetris) dan dapat dipasang bolak-balik pada PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>DIAC hanya memiliki dua terminal identik (tidak ada anoda maupun katoda tetap).</li>
<li>Secara fisik mirip dua dioda breakover atau transistor bipolar tanpa basis yang identik pada kedua arah.</li>
<li>STMicroelectronics DB3 dan DB4 umumnya dikemas dalam DO-35 kaca aksial, sedangkan SMDB3 dalam kemasan SMD.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DIAC adalah sakelar tegangan dua arah yang tetap memblokir hingga tegangan melintasi kedua kakinya mencapai breakover voltage VBO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pemasangan kaki DIAC bolak-balik tidak memengaruhi fungsi rangkaian.</li><li>Simetri breakover datasheet DB3/DB4: |V_BO1 − V_BO2| ≤ 3 V.</li><li>Digunakan hampir eksklusif sebagai elemen pemicu, bukan sakelar beban utama.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah DIAC DB3 memiliki breakover positif V_BO1 = 31,5 V, berapakah rentang V_BO2 negatif yang dijamin oleh batas simetri |V_BO1 − V_BO2| ≤ 3 V? [Jawaban: 28,5 V hingga 34,5 V (dan tetap berada dalam rentang 28–36 V)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan rangkaian kontrol fasa simetris di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari gelang katoda pada kemasan DO-35 DIAC DB3 dan mengira salah pasang polaritas menyebabkan dimmer tidak bekerja.</p>

  </details>

  <details>
  <summary><h3>B. Kurva V-I Negatif-Resistif dan Tegangan Breakover (VBO)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan fenomena snapback tegangan sebesar ΔV ketika arus melampaui IBO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca parameter VBO, IBO, dan ΔV langsung dari datasheet DB3/DB4/SMDB3.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat tegangan naik di bawah VBO, arus bocor IBO tetap sangat kecil (≤ 50 µA untuk DB3/DB4; ≤ 10 µA untuk SMDB3).</li>
<li>Tepat saat VBO tercapai (DB3: 28/32/36 V; DB4: 35/40/45 V; SMDB3: 28/32/36 V), tegangan jatuh cepat sebesar ΔV (5 V min pada DB3/DB4; 10 V min pada SMDB3).</li>
<li>Wilayah kemiringan negatif ini menyebabkan kapasitor pemicu melepas energi secara tiba-tiba dalam bentuk pulsa arus tajam.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi diferensial negatif adalah sifat di mana kenaikan arus justru disertai penurunan tegangan terminal secara cepat (dV/dI &lt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>DB3: V_BO = 32 V tipikal (rentang 28–36 V), ΔV ≥ 5 V.</li><li>DB4: V_BO = 40 V tipikal (rentang 35–45 V), ΔV ≥ 5 V.</li><li>SMDB3: V_BO = 32 V tipikal (rentang 28–36 V), ΔV ≥ 10 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapakah tegangan minimum sesaat di atas DB3 (tipikal VBO = 32 V, ΔV = 5 V) tepat setelah peristiwa breakover terjadi? [Jawaban: 32 V − 5 V = 27 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pembentukan pulsa pemicu tajam pada Subbab 15.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan perilaku breakover DIAC dengan dioda Zener biasa yang tegangannya tetap datar konstan.</p>

  </details>

  <details>
  <summary><h3>C. Energi Pulsa Keluaran (VO, IP, tr) dan Rating ITRM</h3></summary>
  <p><strong>Catatan:</strong> Uraikan parameter keluaran pulsa DIAC saat mengosongkan kapasitor C = 10 nF melalui beban 20 Ω.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi apakah sebuah DIAC mampu menghasilkan pulsa cukup kuat untuk memicu TRIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Datasheet DB3/DB4 (pengujian C = 10 nF, R = 20 Ω): tegangan keluaran pulsa VO ≥ 5 V (SMDB3 ≥ 10 V).</li>
<li>Arus puncak pulsa IP ≥ 0,30 A untuk DB3/DB4 (≥ 1 A untuk SMDB3) dengan waktu naik sangat cepat tr ≤ 2 µs (≤ 0,5 µs untuk SMDB3).</li>
<li>Arus puncak berulang maksimum ITRM = 2,00 A (DB3/DB4) dan 1,00 A (SMDB3) pada tp = 20 µs, F = 120 Hz.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan pulsa DIAC ditentukan oleh tegangan jatuh snapback (VO), arus puncak (IP), dan waktu naik (tr) yang melampaui ambang IGT/VGT gate TRIAC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan V_O(DIAC) &gt; V_GT(TRIAC) dan I_P(DIAC) &gt; I_GT(TRIAC).</li><li>Pastikan arus debit kapasitor tidak melampaui rating I_TRM = 2,00 A pada DB3.</li><li>Untuk TRIAC ber-IGT 50 mA (BTA16-B/BW), DB3 memberikan IP ≥ 300 mA — margin 6× lebih tinggi!</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan arus pulsa minimum DIAC DB3 (IP ≥ 0,30 A) terhadap kebutuhan arus gate BTA16-600B pada Q I dan Q III (IGT max = 50 mA). [Jawaban: Rasio margin = 300 mA / 50 mA = 6× lipat]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan performa DB3 ke perhitungan kapasitor dimmer di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor terlalu besar (misal 1 µF) tanpa resistor pembatas sehingga arus debit melampaui ITRM 2 A dan merusak DIAC.</p>

  </details>

  <details>
  <summary><h3>D. Keunggulan DB3 vs DB4 vs SMDB3 dalam Desain Praktis</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan ketiganya berdasarkan VBO, ΔV, ukuran kemasan, dan sensitivitas bocor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih varian DIAC paling sesuai untuk rangkaian dimmer atau ballast elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>DB3 (32 V typ, ΔV ≥ 5 V, DO-35): pilihan paling umum di dunia untuk dimmer lampu dan kendali kipas.</li>
<li>DB4 (40 V typ, ΔV ≥ 5 V, DO-35): memberikan energi pulsa sedikit lebih tinggi karena tegangan muatan kapasitor lebih tinggi sebelum tembus.</li>
<li>SMDB3 (32 V typ, ΔV ≥ 10 V, SMD): memiliki arus bocor IBO jauh lebih kecil (≤ 10 µA) dan rise time lebih tajam (≤ 0,5 µs).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan varian DIAC mempertimbangkan tegangan breakover, rasio snapback ΔV, dan format perakitan PCB (through-hole vs SMD).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Energi tersimpan kapasitor sesaat sebelum breakover: E = 0,5 × C × V_BO^2.</li><li>Bandingkan DB4 vs DB3 dengan C sama: (40/32)^2 = 1,56× energi pulsa lebih besar.</li><li>Seluruh seri beroperasi pada Tj = −40 hingga +125 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitor pemicu bernilai C = 100 nF, hitung energi yang tersimpan tepat sebelum DIAC breakover pada DB3 (32 V) dan pada DB4 (40 V). [Jawaban: E(DB3) = 0,5 × 100e-9 × 32^2 = 51,2 µJ; E(DB4) = 0,5 × 100e-9 × 40^2 = 80,0 µJ]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada perancangan RC phase shift di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti DB3 dengan DB4 pada dimmer yang sudah dikalibrasi tanpa menggeser ulang rentang potensiometer.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa DIAC Menghilangkan Asimetri dan Efek Histeresis Dimmer</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan pemicuan TRIAC langsung lewat resistor-kapasitor vs penambahan DIAC di seri gate.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan praktis mengapa dimmer lampu selalu menyertakan DIAC meski harganya murah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tanpa DIAC, gate TRIAC sendiri memiliki variasi VGT/IGT positif dan negatif yang tidak simetris serta arus bocor lambat yang menyebabkan lampu berkedip.</li>
<li>Dengan DIAC, pengisian kapasitor berlangsung terisolasi dari gate TRIAC (karena IBO ≤ 50 µA) hingga tepat mencapai VBO (~32 V).</li>
<li>Begitu tembus, pulsa arus tajam memicu TRIAC secara pasti di kedua polaritas dengan tingkat simetri |V_BO1 − V_BO2| ≤ 3 V.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi ambang adalah fungsi DIAC menahan arus muat kapasitor tetap di luar gate hingga tegangan siap melepaskan satu pulsa tegas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tanpa DIAC: penyalaan lambat, daya hilang di gate, dan rentan kedipan.</li><li>Dengan DIAC: tepi pulsa tajam (tr ≤ 2 µs), simetri baik, dan rugi gate minimal.</li><li>Simetri tinggi mencegah komponen arus DC berbahaya pada beban transformator.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Apa yang terjadi jika DIAC pada rangkaian dimmer dilepas dan diganti kabel jumper langsung ke gate TRIAC? [Jawaban: Tegangan kapasitor langsung dijepit ~1,3 V oleh sambungan G–A1 sehingga pergeseran fasa rusak, dimmer berkedip/tidak terkontrol, dan daya gate membesar]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar ideal untuk Bab 16 (Rangkaian Pemicu DIAC-TRIAC).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira DIAC hanya berfungsi sebagai resistor tambahan untuk membatasi arus ke gate.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Jaringan R-C Pergeseran Fasa dan Rangkaian Pemicu DIAC-TRIAC</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah secara matematis bagaimana potensiometer, resistor tetap, dan kapasitor menggeser fasa sinyal pemicu dari 0° hingga hampir 180° untuk dimmer AC.</p>

  <details>
  <summary><h3>A. Analisis Jaringan Pengisian R-C pada Tegangan Sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan konstanta waktu τ = R × C dan keterlambatan fasa tegangan kapasitor Vc terhadap tegangan jala-jala Vs.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara kasar rentang resistansi potensiometer untuk menghasilkan kontrol fasa penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada dimmer standar satu tingkat, kapasitor C diisi melalui seri resistor tetap R_min dan potensiometer R_var dari tegangan AC.</li>
<li>Ketika R_var dinaikkan, waktu yang dibutuhkan Vc mencapai VBO DIAC (32 V) semakin lama sehingga sudut penyalaan α membesar dan lampu meredup.</li>
<li>Ketika R_var diperkecil hingga nol, resistor tetap R_min melindungi potensiometer dan DIAC dari arus berlebih.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran fasa R-C adalah keterlambatan waktu tegangan kapasitor terhadap gelombang jala-jala akibat konstanta waktu τ = R × C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Dalam pendekatan sinusoidal tunak: φ = arctan(ω × R × C) dengan ω = 2πf.</li><li>Sudut penyalaan α selalu membesar saat τ = R × C diperbesar.</li><li>Umumnya gunakan C = 47 nF hingga 100 nF (rating ≥ 250 V) dengan potensiometer 250 kΩ hingga 500 kΩ.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan 50 Hz (ω = 314,16 rad/s), hitung reaktansi kapasitif Xc dari kapasitor C = 100 nF. [Jawaban: Xc = 1 / (314,16 × 100e-9) = 31.831 Ω ≈ 31,8 kΩ]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk merancang rangkaian dimmer penuh di Subbab 16.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kapasitor elektrolitik berpolaritas pada rangkaian pemicu AC yang akan segera rusak oleh setengah siklus negatif.</p>

  </details>

  <details>
  <summary><h3>B. Skematik Lengkap Dimmer R-C Tunggal dengan DIAC DB3 dan TRIAC BTA16</h3></summary>
  <p><strong>Catatan:</strong> Telusuri jalur arus saat pengisian kapasitor, saat DIAC tembus, dan saat TRIAC mengambil alih arus beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan merakit sendiri satu rangkaian dimmer AC fungsional lengkap dari awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rangkaian utama: Sumber AC → Beban → A2 TRIAC; A1 TRIAC → Netral.</li>
<li>Cabang pemicu dipasang paralel melintasi A2–A1: R_min + R_var mengisi kapasitor C yang terhubung ke A1.</li>
<li>Titik tengah R–C dihubungkan melalui DIAC DB3 ke terminal Gate TRIAC.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimmer R-C tunggal adalah topologi pergeseran fasa paling sederhana yang hanya membutuhkan 4–5 komponen aktif/pasif di luar beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>R_min tipikal: 3,3 kΩ–10 kΩ (daya ≥ 0,5 W).</li><li>R_var tipikal: 250 kΩ–500 kΩ linear.</li><li>Begitu TRIAC menyala, tegangan A2–A1 jatuh ke ~1,5 V sehingga pengisian C berhenti hingga zero-crossing berikutnya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat R_var disetel 0 Ω dan R_min = 4,7 kΩ pada jaringan 230 V AC (Vpk = 325 V), berapakah arus puncak maksimum yang mengalir melalui R_min saat mulai mengisi C? [Jawaban: I_pk ≈ 325 V / 4700 Ω = 69,1 mA]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis masalah snap-on di Subbab 16.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang potensiometer tanpa R_min seri sehingga saat diputar ke minimum potensiometer langsung terbakar arus jala-jala.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena Histeresis (Snap-On Effect) dan Solusi Jaringan R-C Ganda</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan mengapa dimmer sederhana sering mati saat diredupkan lalu tiba-tiba menyala agak terang saat dinaikkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengerti asal-usul efek snap-on dan cara menghilangkannya memakai dua tingkat R-C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada dimmer satu tingkat, ketika kapasitor meluap di setengah siklus positif namun belum menyentuh 32 V, tegangan sisa di C masih tersisa untuk setengah siklus berikutnya.</li>
<li>Saat tegangan mulai cukup memicu, pelepasan muatan C mereset kondisi awal sehingga sudut α melompat tiba-tiba ke posisi lebih terang (histeresis/snap-on).</li>
<li>Solusi standar industri: gunakan dua jaringan R-C berurutan (double time constant) sehingga kapasitor kedua diisi ulang dari kapasitor pertama dan menekan lonjakan histeresis.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek snap-on (histeresis dimmer) adalah lompatan kecerahan mendadak ketika lampu dinaikkan dari posisi mati total akibat asimetri reset muatan kapasitor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Konfigurasi R-C ganda menambah satu resistor (misal 10–15 kΩ) dan satu kapasitor (47–100 nF) sebelum DIAC.</li><li>Kapasitor pertama berfungsi memulihkan tegangan sisa kapasitor kedua segera setelah pemicuan.</li><li>Alternatif populer: tambah resistor pelepasan atau dioda klem pada jaringan kontrol.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa banyak tambahan komponen pasif dasar yang diperlukan untuk mengubah dimmer R-C tunggal menjadi R-C ganda anti-histeresis? [Jawaban: 1 resistor dan 1 kapasitor tambahan (total 2 R-C berurutan)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan dalam desain dimmer lampu komersial di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar TRIAC BTA16 berkali-kali karena mengira efek snap-on disebabkan komponen rusak.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan Rating Daya dan Tegangan Potensiometer serta Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Hitung arus RMS dan daya disipasi cabang R-C untuk memastikan keandalan jangka panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih komponen pasif dengan margin tegangan dan panas yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kapasitor C harus memiliki rating tegangan minimal 250 V DC/film polipropilen (atau kelas X2 bila terhubung langsung ke jala-jala).</li>
<li>Ketika TRIAC dalam kondisi OFF penuh (lampu mati), cabang R-C menerima tegangan penuh 230 V RMS.</li>
<li>Daya disipasi total di cabang R_min + R_var selalu paling kecil bila potensiometer berimpedansi besar, tetapi batas minimum pada R_min saat α kecil tetap harus dihitung.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/db3.pdf">STMicroelectronics DB3/DB4/SMDB3 (DS2125 Rev 3)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin rating komponen memastikan potensiometer dan kapasitor tidak overheat saat knob diputar ke kecerahan maksimum maupun minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pada R_var = 500 kΩ: P_max ≈ 230^2 / 500.000 ≈ 0,106 W (aman untuk potensiometer 0,25–0,5 W).</li><li>Pada R_min = 4,7 kΩ jika V_RMS sesaat 30 V sebelum tembus (siklus pendek): P_Rmin &lt;&lt; 0,5 W.</li><li>Pilih potensiometer dengan poros plastik terisolasi penuh untuk keselamatan pengguna!</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung daya disipasi kontinu pada resistor R_var = 250 kΩ bila diasumsikan menerima tegangan 230 V RMS secara penuh. [Jawaban: P = 230^2 / 250.000 = 0,212 W (gunakan potensiometer minimal 0,5 W untuk margin aman)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan aspek keselamatan isolasi mekanis di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai potensiometer logam tanpa isolasi poros di kotak dimmer rumah tangga 230 V AC.</p>

  </details>

  <details>
  <summary><h3>E. Prosedur Pengujian Aman Dimmer DIAC-TRIAC di Meja Lab</h3></summary>
  <p><strong>Catatan:</strong> Susun langkah uji bertahap memakai lampu pijar seri (dim bulb tester) dan probe diferensial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji prototipe kontrol daya AC secara aman tanpa merusak osiloskop atau terkena sengatan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Selalu gunakan transformator isolasi atau probe diferensial tegangan tinggi ketika mengamati gelombang jaringan 230 V AC dengan osiloskop.</li>
<li>Gunakan beban uji resistif berupa lampu pijar terlebih dahulu sebelum menghubungkan beban motor induktif.</li>
<li>Periksa simetri sudut penyalaan antara setengah siklus positif dan negatif pada layar osiloskop.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian terisolasi mencegah jalur ground osiloskop menimbulkan hubung singkat fasa ke tanah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Langkah 1: verifikasi nilai R_min, polaritas pin A1/A2/G, dan isolasi poros.</li><li>Langkah 2: uji daya melalui lampu pijar seri / MCB terbatas.</li><li>Langkah 3: ukur V_A2-A1 dan tegangan beban dengan probe diferensial.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa menghubungkan klip ground probe osiloskop biasa ke terminal A1 TRIAC pada rangkaian dimmer 230 V AC sangat berbahaya? [Jawaban: Karena terminal ground osiloskop terhubung ke bumi (earth) PLN sehingga menyambungkannya ke titik bertegangan jala-jala langsung memicu hubung singkat berbahaya]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengamankan seluruh proses eksperimen di Bab 17–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mencabut kaki ground steker osiloskop sudah cukup aman tanpa memakai probe diferensial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi Kontrol Daya AC: Dimmer, Kendali Pemanas, dan Motor Universal</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerjemahkan teori SCR, TRIAC, dan DIAC ke dalam empat aplikasi utama industri dan konsumen beserta perhitungan daya efektif.</p>

  <details>
  <summary><h3>A. Dimmer Lampu Pijar dan Halogen dengan Kontrol Sudut Fasa</h3></summary>
  <p><strong>Catatan:</strong> Hitung hubungan sudut α terhadap tegangan efektif VRMS dan daya rata-rata lampu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi daya keluaran dimmer pada sembarang sudut penyalaan α.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Daya efektif beban resistif: P(α) = P_full × [1 − (α / π) + (sin(2α) / (2π))].</li>
<li>Pada α = 0° (0 rad): P = 100%; pada α = 60° (π/3 rad): P = 80,4%; pada α = 90° (π/2 rad): P = 50%.</li>
<li>Pada α = 120° (2π/3 rad): P = 19,6%; pada α = 180° (π rad): P = 0%.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol sudut fasa mengatur energi per setengah siklus dengan menunda waktu penyalaan α sejak zero-crossing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>P(α) / P_full = (π − α + 0,5 × sin 2α) / π (dengan α dalam radian).</li><li>V_RMS(α) = V_s × √[P(α) / P_full].</li><li>Perlu filter EMI (induktor L + kapasitor X2) karena lompatan arus cepat di sudut α = 90° menghasilkan derau RF kuat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lampu halogen 500 W dikendalikan pada sudut penyalaan α = 60° (π/3 rad, sin 120° = 0,866). Hitung daya efektif lampu tersebut. [Jawaban: P = 500 × (1 − 1/3 + 0,866/(2π)) = 500 × (0,667 + 0,138) ≈ 402 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus sudut α pada Subbab 1.5 ke kinerja nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa menyetel sudut penyalaan α = 60° berarti daya lampu turun tepat 1/3 menjadi 333 W (mengabaikan bentuk gelombang sinus).</p>

  </details>

  <details>
  <summary><h3>B. Kendali Pemanas Resistif: Burst Firing (Zero-Crossing) vs Phase Control</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kinerja EMI, kedipan, dan kontrol suhu pada pemanas watt besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih mode kontrol pemanas terbaik untuk menjaga kebersihan jaringan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pemanas listrik memiliki inersia termal besar (detik hingga menit), sehingga tidak perlu diatur setiap setengah siklus.</li>
<li>Burst firing (integral cycle control) menyalakan dan mematikan TRIAC tepat di zero-crossing selama beberapa siklus penuh sesuai duty cycle.</li>
<li>Keunggulan mutlak burst firing: arus selalu berubah halus dari nol sehingga EMI nyaris nol tanpa perlu filter induktor besar.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Burst firing adalah modulasi daya berbasis siklus penuh (ON selama M siklus, OFF selama N siklus) dengan pensaklaran yang selalu terjadi di zero-crossing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Duty cycle D = M / (M + N).</li><li>Daya rata-rata: P_avg = D × P_nominal.</li><li>Contoh: M = 3 siklus ON, N = 7 siklus OFF pada periode 10 siklus (0,2 s @ 50 Hz) → daya 30%.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah elemen pemanas 2000 W dikendalikan dengan mode burst firing 50 Hz: menyala 4 siklus penuh lalu padam 6 siklus penuh secara berulang. Hitung daya rata-rata dan periode pengulangannya. [Jawaban: Duty = 4/10 = 40%; P_avg = 800 W; periode = 10 × 20 ms = 200 ms]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Diimplementasikan dengan sangat mudah memakai optotriac zero-crossing MOC304x di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kontrol sudut fasa ber-EMI tinggi pada pemanas oven 3000 W padahal burst firing zero-crossing jauh lebih bersih dan murah.</p>

  </details>

  <details>
  <summary><h3>C. Kendali Kecepatan Motor Universal (Bor, Blender, Vacuum Cleaner)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan alasan motor universal cocok dengan kontrol fasa TRIAC namun memerlukan varian Snubberless.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami kebutuhan snubber dan rating margin pada motor bersikat (brushed AC motor).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Motor universal (seri DC/AC) mengubah kecepatan secara mulus ketika tegangan RMS dikurangi lewat kontrol fasa TRIAC.</li>
<li>Karena sifat induktif kumparan jangkar dan lonjakan bunga api sikat karbon, gunakan TRIAC Snubberless (BTA16-600BW/800BW) dan MOV pelindung.</li>
<li>Beban motor AC induksi (kipas/pompa kapasitor) kurang cocok dengan kontrol fasa ekstrem di bawah 50% kecepatan karena risiko overheat stator.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Motor universal adalah motor komutator bersikat yang dapat bekerja baik pada sumber AC maupun DC sehingga kecepatan dapat diatur dengan mengubah tegangan efektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih kelas tegangan TRIAC ≥ 600–800 V untuk menahan lonjakan komutator.</li><li>Gunakan BTA16-BW/CW (3Q Snubberless) untuk menghindari kegagalan komutasi (dV/dt)c.</li><li>Tambahkan snubber cadangan bila diperlukan untuk menekan percikan sikat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bor tangan 1200 W pada 230 V AC memiliki arus nominal ~5,2 A. Dengan asumsi arus lonjakan awal (inrush/locked rotor) 6× nominal, apakah BTA16-800BW (ITSM = 160 A) memadai? [Jawaban: Puncak arus lonjakan = 6 × 5,2 × √2 ≈ 44,1 A (jauh di bawah ITSM 160 A; sangat memadai)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keunggulan BTA16-BW dari Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan perilaku kendali kecepatan motor universal dengan motor induksi sangkar tupai tanpa memperhatikan torsi dan pendinginan kipas internal.</p>

  </details>

  <details>
  <summary><h3>D. Solid State Relay (SSR) Berbasis TRIAC untuk Beban AC</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan SSR TRIAC dengan relai elektromekanis dalam hal umur pakai, kecepatan, dan rugi panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami struktur internal SSR AC dan kewajiban memperhatikan heatsink dibanding relai mekanis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>SSR AC menggabungkan isolasi optotriac (MOC302x/304x) dengan TRIAC daya (seperti BTA16) atau dua SCR antiparalel.</li>
<li>Tidak ada kontak mekanik yang aus atau memercikkan api, sehingga umur siklus mencapai jutaan kali.</li>
<li>Kekurangan utama: jatuh tegangan konduksi VT ≈ 1,2–1,55 V menghasilkan panas kontinu yang menuntut heatsink pada arus &gt; 2–3 A.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solid State Relay (SSR) adalah sakelar isolasi elektronik tanpa bagian bergerak yang menggantikan relai elektromekanis untuk pensaklaran AC cepat dan sunyi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Estimasi panas SSR 10 A RMS: P ≈ 10 A × 1,2 V ≈ 12 W.</li><li>Selalu pasang MOV di keluaran SSR untuk mencegah kerusakan oleh lonjakan tegangan.</li><li>Perhatikan arus bocor OFF (melalui snubber internal SSR) yang bisa membuat lampu neon/LED kecil berkedip samar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah SSR berbasis TRIAC BTA16 mengalirkan beban 8 A RMS secara kontinu. Menggunakan VT efektif rata-rata sekitar 1,2 V, berapa daya panas yang harus dibuang SSR ke heatsink? [Jawaban: P ≈ 8 × 1,2 = 9,6 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke Bab 19 (Optotriac) dan Bab 20 (Termal).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti relai mekanis 10 A dengan SSR 10 A di kotak tertutup tanpa memasang heatsink karena mengira SSR tidak panas.</p>

  </details>

  <details>
  <summary><h3>E. Rangkaian Soft-Start dan Proteksi Crowbar Berbasis SCR</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan dua aplikasi unggulan SCR: soft-start penyearah terkendali dan crowbar pelindung tegangan lebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara SCR dan TRIAC pada desain catu daya dan proteksi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Soft-start AC/DC: SCR menaikkan sudut konduksi perlahan dari kecil ke penuh untuk mengisi kapasitor bank besar tanpa lonjakan arus.</li>
<li>Crowbar DC: TYN612 atau BT151-800R dipicu zener/IC pengawas untuk langsung memutus sekring jika regulator linier mengalami kegagalan hubung singkat.</li>
<li>Margin tegangan crowbar: pilih V_trigger sekitar 15–20% di atas tegangan DC nominal (misal 14,5 V untuk rel 12 V).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Crowbar SCR adalah rangkaian keselamatan aktif yang mengorbankan sekring cepat untuk melindungi beban mahal dari lonjakan tegangan catu daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat sekring: I^2t(sekring) &lt; I^2t(SCR) (TYN612 = 98 A^2s pada 10 ms).</li><li>Tambahkan filter R-C kecil pada pemicu gate crowbar agar tidak salah terpicu oleh riak sesaat.</li><li>Pastikan arus puncak crowbar cukup besar untuk memutus sekring dalam &lt; 10 ms.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah catu daya 12 V DC dilindungi crowbar TYN612. Pilih tegangan tembus dioda zener pemicu agar tidak salah memicu pada 12,6 V namun pasti aktif di bawah 15,5 V (dengan VGT ≈ 0,8–1,3 V). [Jawaban: V_zener = 13,3 V hingga 13,8 V (13,3 + 1,3 = 14,6 V → memicu aman di bawah 15,5 V)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan pemadaman crowbar pada Subbab 9.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang crowbar tanpa sekring hulu yang sesuai sehingga seluruh catu daya terbakar saat crowbar aktif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proteksi SCR dan TRIAC: Snubber R-C, MOV, dan Sekring Cepat</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyusun arsitektur proteksi menyeluruh bagi thyristor terhadap tiga ancaman utama: transien dV/dt, lonjakan tegangan VDRM, dan arus hubung singkat I²t.</p>

  <details>
  <summary><h3>A. Prosedur Perancangan Snubber R-C dari Awal</h3></summary>
  <p><strong>Catatan:</strong> Berikan metode langkah demi langkah menghitung nilai Cs dan Rs berdasarkan impedansi beban dan batas dV/dt.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat merancang jaringan snubber terukur alih-alih sekadar menebak angka komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kapasitor Cs dipilih untuk memperlambat laju lompatan tegangan pada beban induktif: dV/dt ≈ 0,632 × V_pk / (R_s × C_s) saat R_s mendominasi.</li>
<li>Resistor Rs dipilih untuk meredam osilasi L-C (faktor redaman ζ = 0,5 hingga 1,0) serta membatasi arus debit kapasitor saat TRIAC menyala.</li>
<li>Untuk aplikasi 230 V AC 50 Hz umum, titik awal teruji adalah Cs = 100 nF (X2) dan Rs = 39–100 Ω (1–2 W).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Snubber R-C teredam kritis mencegah lonjakan tegangan osilatif (ringing) dan membatasi (dV/dt)c sekaligus menjaga arus debit awal tetap aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung impedansi beban/induktansi parasitik L dan pilih ζ ≈ 0,7.</li><li>R_s ≈ 2 × ζ × √(L / C_s).</li><li>Cek daya resistor: P_Rs ≈ C_s × V_RMS^2 × f (tambahkan margin 2×–4× untuk pulsa kontrol fasa).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan nilai snubber Cs = 47 nF dan Rs = 100 Ω pada tegangan puncak 325 V, hitung perkiraan batas awal laju tegangan V_pk / (R_s × C_s). [Jawaban: τ = 100 × 47e-9 = 4,7 µs; laju awal ≈ 325 / 4,7 = 69,1 V/µs (lebih dari cukup untuk statis 400 V/µs)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep dV/dt pada Bab 8 dan (dV/dt)c pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rating daya impuls (pulse rating) resistor Rs sehingga resistor film karbon kecil pecah saat sering terpapar lonjakan.</p>

  </details>

  <details>
  <summary><h3>B. Proteksi Lonjakan Tegangan dengan MOV (Metal Oxide Varistor)</h3></summary>
  <p><strong>Catatan:</strong> Ajarkan cara memilih tegangan kerja MOV terhadap VRMS, clamping voltage, dan VDRM thyristor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang MOV yang benar tanpa membuat MOV cepat menua atau membiarkan tegangan menembus VDRM.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>MOV bertindak sebagai impedansi sangat tinggi saat tegangan normal, namun langsung menjepit (clamp) energi lonjakan petir atau transien induktif.</li>
<li>Untuk jaringan 230 V RMS, umumnya dipilih MOV dengan rating 275 VAC (V_dc ≈ 350 V, V_varistor ≈ 430 V) atau 300 VAC.</li>
<li>Pastikan tegangan klem puncak MOV pada arus lonjakan desain berada di bawah batas VDSM/VRSM thyristor (misal BTA16-800B memiliki VDSM = 900 V).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MOV adalah komponen proteksi tegangan lebih non-linier berbasis keramik seng oksida yang dipasang paralel melintasi jaringan masukan AC atau terminal A1–A2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat 1: V_MOV(AC RMS) ≥ 1,15 × V_jala-jala (untuk 230 V → pilih 275–300 VAC).</li><li>Syarat 2: V_clamp(MOV) &lt; V_DSM/V_RSM thyristor.</li><li>Pasang sekring hulu agar bila MOV gagal hubung singkat di akhir umurnya tidak memicu kebakaran.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jaringan 230 V RMS menggunakan MOV 275 VAC dengan clamping voltage ~710 V pada pulsa lonjakan 8/20 µs, apakah lebih aman memasangkannya dengan BTA16-600BW (VDSM = 700 V) atau BTA16-800BW (VDSM = 900 V)? [Jawaban: BTA16-800BW jauh lebih aman karena VDSM 900 V berada di atas clamping voltage 710 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan pemilihan kelas tegangan 600 V vs 800 V pada Bab 4 dan 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang MOV 275 VAC paralel dengan BTA16-600B dengan asumsi MOV pasti menjaga tegangan di bawah 600 V saat lonjakan besar.</p>

  </details>

  <details>
  <summary><h3>C. Koordinasi Sekring Semikonduktor Cepat (Kelas aR / gR)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kurva lebur MCB, sekring kaca lambat, dan sekring semikonduktor cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kurva koordinasi I2t sekring terhadap batas datasheet SCR/TRIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Thyristor hanya mampu bertahan dari hubung singkat selama hitungan milidetik; MCB rumah tangga terlalu lambat untuk menyelamatkannya.</li>
<li>Gunakan sekring semikonduktor ultra-cepat (kelas aR/gR) yang memiliki nilai total clearing I2t lebih kecil daripada I2t thyristor.</li>
<li>Untuk TYN612 (I2t = 98 A^2s pada 10 ms), sekring pelindung harus memiliki I2t total clearing ≤ 60–80 A^2s.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinasi sekring adalah pencocokan karakteristik energi lebur sekring terhadap ketahanan termal adiabatik die silikon thyristor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Syarat proteksi mutlak: I^2t_clearing(sekring) &lt; I^2t_limit(thyristor).</li><li>Syarat operasi normal: arus nominal sekring ≥ 1,25 × I_RMS(beban maksimum).</li><li>Periksa rating tegangan pemutusan sekring (≥ tegangan puncak jaringan AC).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem memakai BTA16 (ITSM = 160 A @ 20 ms siklus penuh). Jika pada setengah siklus 10 ms diambil batas konservatif I2t ≈ 110 A^2s, sekring manakah yang melindungi: Sekring A (I2t = 180 A^2s) atau Sekring B (I2t = 55 A^2s)? [Jawaban: Sekring B (55 A^2s &lt; 110 A^2s)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menerapkan rumus I2t dari Subbab 10.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sekring kaca standar 10 A pasti menyelamatkan TRIAC 16 A saat terjadi hubung singkat beban.</p>

  </details>

  <details>
  <summary><h3>D. Filter EMI (Induktor L + Kapasitor X2) pada Dimmer Kontrol Fasa</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan skema filter L-C derau terkonduksi yang menekan harmonisa frekuensi radio.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami kebutuhan filter EMI pada dimmer kontrol fasa untuk lulus uji gangguan elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika TRIAC menyala mendadak di tengah gelombang (α = 90°), arus melonjak sangat cepat dari nol ke beberapa ampere dalam 1–2 µs.</li>
<li>Transisi tajam ini memancarkan gangguan elektromagnetik (EMI) ke radio AM/FM dan peralatan audio sekitar.</li>
<li>Filter standar: induktor seri inti serbuk besi/toroid (100 µH–1 mH) ditambah kapasitor X2 (47–220 nF) melintasi jalur jala-jala masukan.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter EMI adalah jaringan low-pass pasif yang membatasi laju perubahan arus di sisi jala-jala sekaligus menyerap lonjakan frekuensi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>L_choke membatasi dI/dt awal saat penyalaan sekaligus bekerja sama dengan C_X2 meredam derau HF.</li><li>Frekuensi potong filter: f_c = 1 / (2π√(L × C)).</li><li>Pilih induktor dengan arus jenuh (I_sat) di atas arus puncak beban penuh.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi potong f_c dari filter EMI dengan L = 470 µH dan C_X2 = 100 nF. [Jawaban: f_c = 1 / (2π × √(470e-6 × 100e-9)) ≈ 23,2 kHz]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan aplikasi dimmer (Bab 17.1) dan batas dI/dt (Bab 10.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kapasitor X2 tanpa induktor seri sehingga lonjakan jala-jala dan derau tidak teredam efektif.</p>

  </details>

  <details>
  <summary><h3>E. Arsitektur Proteksi Terpadu untuk Modul Kontrol AC Industri</h3></summary>
  <p><strong>Catatan:</strong> Gabungkan sekring cepat, MOV, filter EMI, snubber R-C, dan RGK dalam satu blok diagram teks terurut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memiliki cetak biru proteksi standar sebelum menuju produksi massal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Urutan perlindungan dari input jala-jala ke beban: Sekring Cepat → MOV → Filter EMI (L + C_X2) → TRIAC/SCR (dengan Snubber R-C paralel &amp; RGK di gate) → Beban.</li>
<li>Setiap lapisan menangani kategori gangguan yang berbeda (hubung singkat, lonjakan tegangan, derau RF, dV/dt komutasi, derau gate).</li>
<li>Dokumentasikan setiap rating komponen pelindung sebagai bagian dari checklist lulus uji keandalan.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proteksi berlapis (defense in depth) mencegah satu jenis transien merusak komponen daya utama maupun menimbulkan bahaya kebakaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>1. Sekring aR/gR → I^2t hubung singkat.</li><li>2. MOV → tegangan puncak transien &gt; V_DRM.</li><li>3. Snubber R-C + RGK → dV/dt dan (dV/dt)c serta derau gerbang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa sekring cepat wajib diletakkan SEBELUM MOV pada urutan dari jala-jala menuju TRIAC? [Jawaban: Agar saat MOV mengalami kegagalan hubung singkat akibat lonjakan besar atau penuaan, sekring cepat segera memutus arus sebelum MOV memanas dan terbakar]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab proteksi sebelum masuk ke isolasi optik (Bab 19).</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan MOV di sisi hulu sebelum sekring sehingga kegagalan hubung singkat MOV langsung berhadapan dengan arus hubung singkat PLN.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Isolasi Optik (Optotriac MOC302x/304x), Zero-Crossing vs Random-Phase</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas antarmuka modern paling aman antara mikrokontroler tegangan rendah (3,3 V / 5 V) dan thyristor jala-jala AC 230 V menggunakan optotriac terisolasi.</p>

  <details>
  <summary><h3>A. Prinsip Kerja dan Isolasi Galvanik Optotriac</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan struktur LED inframerah + detektor phototriac internal dalam kemasan DIP-6 / SMD-6.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami bagaimana optotriac memberi isolasi ribuan volt sambil tetap kecil dan murah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di dalam optotriac terdapat LED inframerah (sisi masukan tegangan rendah) yang dipisahkan penghalang dielektrik bening dari chip phototriac tegangan tinggi (sisi keluaran AC).</li>
<li>Optotriac tidak dirancang untuk memikul arus beban penuh (rating arus kontinu umumnya ≤ 100 mA), melainkan khusus untuk memicu gate TRIAC daya seperti BTA16.</li>
<li>Keunggulan mutlak: mikrokontroler terisolasi penuh secara galvanik sehingga aman untuk pemrograman USB dan sentuhan pengguna.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optotriac adalah perangkat isolator optik yang menggunakan phototriac dua arah sebagai sakelar pemicu terisolasi bagi thyristor daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Sisi masukan: resistor seri R_LED = (V_MCU − V_F) / I_FT.</li><li>Sisi keluaran: terhubung di antara A2 (melalui resistor pembatas R_gate) dan Gate TRIAC daya.</li><li>Selalu bekerja di kuadran I dan III (menghindari kuadran IV).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah optotriac membutuhkan arus LED I_F = 10 mA (V_F = 1,2 V) untuk menyala pasti dari mikrokontroler 3,3 V. Hitung resistor seri R_LED. [Jawaban: R_LED = (3,3 − 1,2) / 0,010 = 210 Ω (pilih standar 200 Ω atau 220 Ω)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep pemicuan cahaya dari Subbab 8.4 ke rangkaian produksi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban pemanas atau lampu 200 W langsung melewati pin keluaran optotriac tanpa TRIAC daya eksternal.</p>

  </details>

  <details>
  <summary><h3>B. Optotriac Random-Phase (MOC302x) untuk Kontrol Sudut Fasa</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan fungsi seri random-phase yang dapat menyala pada sudut fasa α mana saja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengetahui kapan harus memilih MOC302x untuk dimmer digital berbasis mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Seri random-phase (contoh MOC3021, rating 400 V; atau seri 600 V seperti MOC305x untuk jala-jala 230 V yang lebih tangguh) langsung menghantar begitu LED dinyalakan.</li>
<li>Sangat dibutuhkan untuk kontrol sudut fasa (dimmer lampu atau kontrol kecepatan motor digital) karena penyalaan harus bisa ditunda hingga sudut α tertentu.</li>
<li>Memerlukan detektor zero-crossing eksternal pada sisi masukan mikrokontroler agar MCU mengetahui kapan mulai menghitung penundaan sudut α.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optotriac random-phase adalah isolator pemicu tanpa sirkuit inhibisi tegangan sehingga mampu menyalakan TRIAC daya pada titik mana pun di sepanjang setengah siklus AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan untuk dimmer PWM/phase-angle digital dan kontrol motor universal.</li><li>Cocok dipasangkan dengan TRIAC 600/800 V (BTA16-600BW/800BW).</li><li>Perhatikan batas arus puncak lonjakan optotriac (ITSM opto biasanya ~1 A pada pulsa sangat singkat).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kontrol sudut fasa lampu pada jaringan 230 V AC 50 Hz (1 setengah siklus = 10 ms), berapa jeda waktu tunda t_delay dari zero-crossing untuk menghasilkan sudut α = 108°? [Jawaban: t_delay = (108 / 180) × 10 ms = 6,0 ms]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk kontrol fasa mikrokontroler di Subbab 19.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai optotriac zero-crossing (MOC3041) pada rangkaian dimmer kontrol fasa sehingga lampu hanya bisa menyala 100% atau mati total.</p>

  </details>

  <details>
  <summary><h3>C. Optotriac Zero-Crossing (MOC304x) untuk Pensaklaran Bersih (SSR)</h3></summary>
  <p><strong>Catatan:</strong> Uraikan sirkuit zero-cross detector internal yang menahan penyalaan sampai tegangan jala-jala dekat nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami keunggulan dramatis seri MOC304x/306x dalam menghilangkan EMI pada beban pemanas dan SSR.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Optotriac zero-crossing (contoh MOC3041 rating 400 V; MOC3061 rating 600 V) memiliki sirkuit inhibit internal yang mencegah penyalaan apabila |V_AC| melebihi ~15–20 V.</li>
<li>Meskipun LED dihidupkan secara acak di tengah gelombang, optotriac menunggu hingga zero-crossing berikutnya baru memicu TRIAC daya.</li>
<li>Hasilnya: pensaklaran ON/OFF dan burst firing sangat bersih tanpa lonjakan EMI.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optotriac zero-crossing adalah isolator pemicu terpadu yang otomatis menyinkronkan penyalaan TRIAC daya tepat pada area sekitar tegangan nol jala-jala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ideal untuk pemanas resistif, oven, lampu ON/OFF, dan SSR standar.</li><li>Tidak dapat dipakai untuk kontrol sudut fasa (dimmer).</li><li>Pilih varian 600 V (MOC306x) untuk margin keamanan lebih tinggi di jaringan 230–240 V AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan 230 V AC 50 Hz, berapa waktu tunggu maksimum setelah LED optotriac zero-crossing diaktifkan hingga TRIAC daya benar-benar menyala? [Jawaban: Maksimum mendekati 1 setengah siklus penuh ≈ 10 ms]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan strategi burst firing dari Subbab 17.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal LED harus dipulsa singkat 10 µs di sembarang waktu; jika pulsa berakhir sebelum zero-crossing tiba, optotriac zero-crossing tidak pernah menyala.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Resistor Gate Antara Optotriac dan TRIAC Daya</h3></summary>
  <p><strong>Catatan:</strong> Hitung nilai R_gate dari tegangan puncak jala-jala dan batas arus puncak optotriac (~1 A).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung R_gate dengan benar agar optotriac tidak terbakar sekaligus TRIAC cepat menyala.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Resistor seri R_gate membatasi arus lonjakan dari A2 melalui optotriac ke gate TRIAC sesaat ketika optotriac menyala pada tegangan tinggi (khususnya random-phase).</li>
<li>Syarat atas keamanan opto: V_pk / R_gate &lt; I_TSM(optotriac) (biasanya 1 A).</li>
<li>Contoh 230 V RMS (V_pk = 325 V): R_gate = 325 V / 1 A = 325 Ω → pilih standar 330 Ω hingga 390 Ω.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor gate optotriac melindungi phototriac internal dari arus puncak saat dipicu di tengah gelombang sekaligus memastikan arus minimum gate TRIAC terpenuhi di awal siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>R_gate(min) = V_pk / I_TSM(opto).</li><li>Untuk zero-crossing (tegangan aktif ~20 V), R_gate dapat dipilih 180–360 Ω.</li><li>Tambahkan resistor pulldown RGK = 330 Ω–1 kΩ antara Gate dan A1 TRIAC untuk mencegah pemicuan palsu oleh arus bocor optotriac.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan V_pk = 325 V dan R_gate = 360 Ω, hitung arus lonjakan puncak maksimum ke gate TRIAC dan tegangan minimum A2 yang diperlukan untuk mencapai IGT = 50 mA (VGT = 1,3 V). [Jawaban: I_pk = 325 / 360 = 0,90 A (&lt; 1 A); V_min = 1,3 + (0,05 × 360) = 19,3 V]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk merakit blok SSR di Subbab 17.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan R_gate sehingga arus puncak dari jala-jala 230 V langsung menghancurkan optotriac pada percobaan pertama.</p>

  </details>

  <details>
  <summary><h3>E. Rangkaian Detektor Zero-Crossing untuk Sinkronisasi Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan cara memberi tahu mikrokontroler posisi zero-crossing AC secara terisolasi lewat optocoupler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memahami arsitektur lengkap dimmer digital terisolasi dari input AC hingga output TRIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Untuk kontrol fasa digital, mikrokontroler membutuhkan sinyal interupsi setiap kali tegangan AC melintasi nol (100 pulsa/detik pada 50 Hz).</li>
<li>Rangkaian klasik memakai jembatan dioda kecil diikuti resistor daya seri (atau dua LED antiparalel di optocoupler AC-input seperti PC814/H11AA1).</li>
<li>Saat tegangan jala-jala berada di dekat nol, LED padam dan output kolektor terbuka optocoupler menghasilkan pulsa naik ke pin interupsi MCU.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Detektor zero-crossing terisolasi mengubah gelombang AC tegangan tinggi menjadi pulsa logika tegangan rendah yang sinkron setiap 10 ms (50 Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pada 50 Hz, jarak antar pulsa zero-crossing tepat 10 ms (10.000 µs).</li><li>Disipasi daya resistor penurun tegangan: P = V_RMS^2 / R (gunakan 2–3 resistor seri untuk membagi tegangan kerja).</li><li>Tambahkan sedikit kalibrasi offset mikrodetik karena lebar pulsa zero-crossing sedikit bergeser oleh V_F LED.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua resistor seri masing-masing 22 kΩ (total 44 kΩ) dihubungkan dari jaringan 230 V AC ke optocoupler AC-input (V_F ≈ 1,2 V). Hitung arus RMS dan daya disipasi tiap resistor. [Jawaban: I_RMS ≈ 230 / 44.000 = 5,23 mA; P per resistor = (0,00523)^2 × 22.000 = 0,60 W (gunakan minimal 1 W per resistor)]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman antarmuka mikrokontroler dan thyristor.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu resistor 1/4 W biasa langsung pada jaringan 230 V AC sehingga resistor berasap dan gagal tegangan tembus.</p>

  </details>

  <details>
  <summary><h3>F. Menangani Beban Induktif dan Jarak Isolasi pada PCB Optotriac</h3></summary>
  <p><strong>Catatan:</strong> Berikan aturan tata letak celah udara (slot) di bawah badan DIP-6/SMD-6 optotriac.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan isolasi galvanik papan PCB setara dengan rating kemasan optotriac.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jarak pin antar sisi tegangan rendah (pin 1–3) dan sisi tegangan tinggi (pin 4–6) pada DIP-6 standar sekitar 7,6 mm.</li>
<li>Jangan pernah merutekan jalur tembaga tegangan rendah atau ground plane di kolong badan optotriac!</li>
<li>Untuk beban induktif, tambahkan snubber R-C paralel TRIAC utama serta snubber kecil opsional melintasi keluaran optotriac bila diperlukan datasheet.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integritas isolasi PCB menjamin tidak ada kebocoran atau percikan busur listrik antara area logika pengguna dan area jala-jala AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pertahankan keep-out zone bebas tembaga minimal selebar jarak antar sisi optotriac.</li><li>Gunakan slot fisik (milling) pada PCB bila lingkungan berdebu atau lembap.</li><li>Uji jarak rayapan (creepage) sesuai standar keselamatan IEC yang berlaku pada produk akhir.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan uji lonjakan isolasi adalah 2500 VRMS (puncak ~3535 V) melintasi jarak bersih 7 mm di udara kering, berapakah perkiraan medan listrik rata-rata? [Jawaban: 3535 V / 7 mm ≈ 505 V/mm]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan aturan layout dari Subbab 5.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan bidang tembaga ground plane (GND) mengisi penuh area di bawah kaki optotriac sehingga merusak seluruh isolasi galvanik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Manajemen Termal, Pemilihan Komponen dari Datasheet, dan Studi Kasus Lengkap</h2></summary>

<p><em>Konteks bab:</em> Bab penutup menyatukan seluruh parameter daya, rugi konduksi, resistansi termal, dan panduan seleksi praktis melalui perhitungan heatsink dan satu studi kasus desain utuh.</p>

  <details>
  <summary><h3>A. Perhitungan Rugi Daya Konduksi pada SCR dan TRIAC</h3></summary>
  <p><strong>Catatan:</strong> Gunakan model linear ambang (Vt0 + Rd·I) dari datasheet STMicroelectronics untuk menghitung panas akurat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung disipasi daya rata-rata SCR maupun TRIAC untuk berbagai bentuk arus beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Untuk SCR (setengah siklus 180°, contoh TYN612 @ Tj = 125 °C: Vt0 = 0,85 V, Rd = 30 mΩ): P_AV = Vt0 × I_AV + Rd × I_RMS^2.</li>
<li>Untuk TRIAC (siklus penuh AC, contoh BTA16 @ Tj = 125 °C: Vt0 = 0,85 V, Rd = 25 mΩ): I_AV_rect = 0,90 × I_RMS → P_AV = Vt0 × (0,90 × I_RMS) + Rd × I_RMS^2.</li>
<li>Model linear dua parameter ini jauh lebih akurat dibanding sekadar mengalikan VT_max tetap dengan arus RMS.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model rugi konduksi piecewise-linear memisahkan rugi jatuh tegangan tetap (Vt0 × I_AV) dan rugi resistif (Rd × I_RMS^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>SCR setengah sinus: I_AV = 0,637 × I_RMS (konduksi 180°).</li><li>TRIAC sinus penuh: I_AV_eq = 0,90 × I_RMS.</li><li>Rugi total: P_total ≈ P_konduksi + P_gate + P_switching (pada 50/60 Hz P_switching relatif kecil).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rugi daya konduksi maksimum BTA16 pada arus AC sinus penuh 12 A RMS menggunakan Vt0 = 0,85 V dan Rd = 25 mΩ. [Jawaban: P_AV = 0,85 × (0,90 × 12) + 0,025 × 12^2 = 9,18 + 3,60 = 12,78 W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan wajib bagi perhitungan heatsink di Subbab 20.2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi konduksi BTA16 pada 12 A RMS tanpa memperhitungkan suku kuadratik Rd×I^2.</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian Termal Ekuivalen dan Perhitungan Heatsink</h3></summary>
  <p><strong>Catatan:</strong> Susun penjumlahan resistansi termal seri Rth(j-c) + Rth(c-s) + Rth(s-a) untuk menentukan ukuran heatsink.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai Rth(s-a) maksimum heatsink yang dibutuhkan agar Tj tetap aman di bawah 125 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model termal tunak: T_j = T_a + P_loss × [R_th(j-c) + R_th(c-s) + R_th(s-a)].</li>
<li>Untuk BTA16 (tab terisolasi tanpa pad isolator tambahan): Rth(j-c) = 2,1 °C/W, Rth(c-s) pasta termal ≈ 0,5 °C/W.</li>
<li>Untuk BTB16 (jika memakai pad isolator mika): Rth(j-c) = 1,2 °C/W, namun Rth(c-s) dengan mika naik menjadi ~1,0–1,5 °C/W.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal heatsink Rth(s-a) menyatakan kenaikan suhu heatsink per watt daya yang dibuang ke udara sekitar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>R_th(s-a)_max = [(T_j_target − T_a_max) / P_loss] − R_th(j-c) − R_th(c-s).</li><li>Tetapkan T_j_target ≤ 110 °C (memberi margin 15 °C dari T_j_max 125 °C).</li><li>Selalu hitung memakai suhu lingkungan maksimum T_a_max di dalam kotak/enclosure (bukan 25 °C).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BTA16 membuang daya 12,8 W di dalam kotak tertutup dengan suhu udara dalam Ta = 45 °C. Target Tj ≤ 115 °C, Rth(j-c) = 2,1 °C/W, Rth(c-s) = 0,5 °C/W. Berapakah Rth(s-a) maksimum heatsink? [Jawaban: R_th(s-a) = ((115 − 45) / 12,8) − 2,1 − 0,5 = 5,47 − 2,6 = 2,87 °C/W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan data kemasan dari Bab 5.3 dan 11.3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai suhu ruang 25 °C saat merancang heatsink untuk modul yang dipasang di dalam kotak plastik tertutup tanpa kipas.</p>

  </details>

  <details>
  <summary><h3>C. Checklist Pemilihan Komponen SCR/TRIAC dari Datasheet</h3></summary>
  <p><strong>Catatan:</strong> Rangkum 8 parameter utama yang wajib diverifikasi sebelum mengunci nomor komponen di BOM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memiliki daftar periksa sistematis agar tidak ada spesifikasi penting yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1) VDRM/VRRM ≥ 2 × V_pk nominal; 2) IT(RMS) &amp; kurva derating suhu Tc; 3) ITSM &amp; I2t vs arus start/sekring.</li>
<li>4) IGT, VGT &amp; VGD (sesuaikan dengan driver &amp; kuadran); 5) IL &amp; IH (cek kecukupan beban minimum); 6) dV/dt statis.</li>
<li>7) (dV/dt)c &amp; (dI/dt)c untuk TRIAC beban induktif; 8) Rth(j-c) dan kebutuhan isolasi tab (BTA vs BTB).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seleksi komponen berbasis datasheet mengunci kecocokan listrik, dinamika switching, proteksi, dan termal pada skenario terburuk (worst-case).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Lakukan pengecekan suhu dingin untuk pemicuan (IGT, IL).</li><li>Lakukan pengecekan suhu panas untuk kebocoran, dV/dt, (dV/dt)c, dan Tj max.</li><li>Pastikan ketersediaan stok industri dan kesesuaian footprint PCB.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 8 parameter checklist di atas, parameter manakah yang paling menentukan apakah TRIAC mampu dipadamkan pada beban motor induktif 50 Hz tanpa snubber? [Jawaban: (dV/dt)c dan (dI/dt)c pada Tj = 125 °C]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi teknis dari Bab 1 hingga Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih thyristor hanya dari dua angka di katalog distributor: tegangan (V) dan arus (A).</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus Utuh: Pengendali Kecepatan Motor Universal 10 A 230 V AC</h3></summary>
  <p><strong>Catatan:</strong> Kerjakan rancangan ujung ke ujung lengkap: seleksi TRIAC, proteksi, driver optotriac, dan heatsink.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca melihat langsung alur kerja rekayasa lengkap dari spesifikasi kebutuhan hingga daftar BOM akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: jala-jala 230 V AC 50 Hz, motor universal 10 A RMS (cos φ ≈ 0,8), kontrol sudut fasa dari mikrokontroler 3,3 V.</li>
<li>Pilihan komponen daya: BTA16-800BW (16 A RMS, 800 V, Snubberless 3Q, tab terisolasi 2500 VRMS, dV/dt = 1000 V/µs).</li>
<li>Proteksi &amp; antarmuka: Sekring cepat aR, MOV 275–300 VAC, filter EMI (L + C_X2), optotriac random-phase MOC3052 (600 V) + R_gate 360 Ω, serta ruang cadangan snubber R-C (100 nF X2 + 47 Ω 2 W).</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus terpadu mendemonstrasikan bagaimana seluruh batasan listrik, komutasi, proteksi, dan termal bertemu dalam satu keputusan desain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek (dI/dt)c = 0,444 × 10 A = 4,44 A/ms (&lt; 8,5 A/ms BTA16-800BW — lulus!).</li><li>Cek rugi daya: P_AV = 0,85 × (0,90 × 10) + 0,025 × 10^2 = 7,65 + 2,50 = 10,15 W.</li><li>Cek heatsink (Ta = 45 °C, Tj ≤ 115 °C): Rth(s-a) ≤ ((115−45)/10,15) − 2,1 − 0,5 = 4,30 °C/W.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi kasus motor 10 A ini, jika suhu dalam kotak naik menjadi Ta = 55 °C, berapakah nilai Rth(s-a) maksimum heatsink yang baru (Tj tetap ≤ 115 °C)? [Jawaban: ((115 − 55) / 10,15) − 2,1 − 0,5 = 5,91 − 2,6 = 3,31 °C/W]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan semua persamaan penting Bab 10, 14, 18, 19, dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kenaikan suhu ambient internal kotak saat menghitung ukuran heatsink akhir.</p>

  </details>

  <details>
  <summary><h3>E. Diagnosa Kegagalan Umum (Troubleshooting Matrix) di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Petakan gejala kerusakan nyata (selalu ON, selalu OFF, separuh gelombang, overheat) ke akar penyebab.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memiliki panduan cepat untuk memperbaiki rangkaian SCR/TRIAC/DIAC yang bermasalah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gejala selalu ON (tidak bisa padam): kegagalan hubung singkat A1-A2 akibat lonjakan/arus lebih, kegagalan komutasi (dV/dt)c, atau pemicuan palsu dV/dt / termal.</li>
<li>Gejala selalu OFF (tidak mau menyala): R_gate putus, arus driver &lt; IGT, beban &lt; IL, atau salah menggunakan kuadran IV pada TRIAC 3Q.</li>
<li>Gejala setengah gelombang saja: salah satu kuadran gagal menyala (umumnya Q IV pada 3Q) atau salah satu setengah siklus asimetris.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/t1610.pdf">STMicroelectronics T1610/T1635/T1650/BTA16/BTB16 (DS2114 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Troubleshooting sistematis memisahkan masalah menjadi tiga domain: rangkaian pemicu gate, kondisi beban/komutasi, dan batas termal/tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Uji resistansi ohmmeter A1–A2/A–K dalam kondisi lepas daya untuk memeriksa short permanen.</li><li>Ukur tegangan pemicu gate dan arus beban minimum dengan osiloskop terisolasi.</li><li>Periksa suhu casing Tc saat beban penuh beroperasi stabil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kontrol lampu baru yang memakai BTA16-600BW hanya menghasilkan kecerahan maksimum sekitar setengahnya dan lampu berkedip kasar. Dugaan kesalahan paling mungkin adalah? [Jawaban: Salah satu setengah siklus hilang — kemungkinan driver memicu kuadran IV yang tidak didukung oleh TRIAC 3-kuadran BTA16-600BW]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum kesalahan umum dari seluruh buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti TRIAC yang rusak dengan unit baru tanpa mencari akar masalah (misal absence of MOV atau kegagalan snubber) sehingga unit baru ikut rusak.</p>

  </details>

  <details>
  <summary><h3>F. Rangkuman Keluarga Thyristor Dasar dan Persiapan Topik Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan posisi SCR, TRIAC, dan DIAC secara menyeluruh dalam ekosistem elektronika daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menguasai sepenuhnya siklus pemilihan, perancangan, proteksi, dan debugging SCR, TRIAC, serta DIAC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>SCR (MCR100-8, TYN612, BT151-800R, TN1625): penyearah terkendali, proteksi crowbar, dan pasangan antiparalel berketangguhan tinggi.</li>
<li>TRIAC (BTA16/BTB16/T1610): sakelar kontrol fasa &amp; ON/OFF AC satu fasa paling ringkas (utamakan 3Q Snubberless untuk beban induktif).</li>
<li>DIAC (DB3/DB4/SMDB3): elemen pemicu simetris nonpolar berbasis breakover untuk menghasilkan pulsa tajam ke gate TRIAC.</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/tyn1012.pdf">STMicroelectronics TN1215/TYN612/TYN812/TYN1012 (DocID7475 Rev 11)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan struktur PNPN, model dua transistor, mekanisme latching/holding, komutasi AC, dan proteksi berlapis menjadi bekal penuh untuk merancang sistem kontrol daya AC andal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek kepatuhan batas cakupan: GTO dibahas terpisah pada bidang 04 KELISTRIKAN, rumpun Elektronika Daya.</li><li>Gunakan selalu parameter worst-case dari datasheet pabrikan resmi.</li><li>Terapkan verifikasi termal dan isolasi keselamatan sebelum pengujian penuh pada jaringan AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebutkan tepat satu perangkat terbaik dari buku ini untuk masing-masing fungsi: (a) proteksi crowbar 12 A DC, (b) kendali motor universal 10 A AC tanpa snubber, (c) pemicu simetris dimmer 32 V. [Jawaban: (a) SCR TYN612 (atau BT151-800R); (b) TRIAC BTA16-800BW Snubberless; (c) DIAC DB3]</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup struktur PNPN, pemicuan SCR, arus pengunci, TRIAC dua arah, DIAC pemicu, dan aplikasi kontrol daya AC. TIDAK membahas GTO (dibahas di bidang 04 KELISTRIKAN, rumpun Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Blueprint Buku 45 dan membuka pintu menuju studi lanjutan di rumpun Elektronika Daya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas desain tegangan atau arus komponen sinyal kecil langsung ke lingkungan jala-jala AC 230 V tanpa isolasi dan margin keselamatan.</p>

  </details>

</details>
