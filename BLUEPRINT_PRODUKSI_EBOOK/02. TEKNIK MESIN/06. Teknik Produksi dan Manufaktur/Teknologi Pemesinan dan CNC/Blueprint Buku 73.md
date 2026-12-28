<h1>Sebelum CNC: Mesin Konvensional yang Masih Penting</h1>

<h2>Daftar Bab Buku 73</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan bahasan pada pengoperasian, keselamatan, setup, parameter dasar, metrologi bengkel, perawatan, pengasahan pahat HSS/karbida, karakteristik material, perencanaan routing sheet, ekonomi bengkel kecil, dan DFM untuk mesin perkakas konvensional (bubut, frais, bor, gerinda datar, sekrap, dan gergaji pita). Analisis fisika gaya potong dan umur pahat Taylor dibahas di Buku 74.</p>

<p><strong>Rujukan Utama:</strong> Knight, W. A. &amp; Boothroyd, G. (2005) <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed., CRC Press); Kalpakjian, S. &amp; Schmid, S. R. (2023) <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units, Pearson); Groover, M. P. (2010) <em>Fundamentals of Modern Manufacturing</em> (4th ed., John Wiley &amp; Sons).</p>

<details>
<summary><h2>Bab 1: Mengapa Mesin Konvensional Tetap Relevan di Era CNC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mengapa Mesin Konvensional Tetap Relevan di Era CNC melalui rangkaian materi: Peta perbandingan mesin konvensional versus mesin CNC, Peran mesin manual dalam pelatihan insting operator pemesinan, Klasifikasi gerakan potong utama dan gerak makan (generating motions), Perbedaan mesin manual murni dan mesin dengan Digital Readout (DRO), Keekonomian titik impas batch kecil: bengkel perawatan dan perkakas.</p>

  <details>
  <summary><h3>A. Peta perbandingan mesin konvensional versus mesin CNC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan keunggulan biaya, fleksibilitas, dan waktu setel antara mesin manual dan CNC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan biaya, fleksibilitas, dan waktu setel antara mesin manual dan CNC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta perbandingan mesin konvensional versus mesin CNC.</li><li>Alur verifikasi teknis: Bandingkan waktu pemrograman CAM dan setup terhadap waktu potong aktual; kemudian Pilih mesin dengan total waktu selesai tercepat.</li><li>Langkah penentuan akhir: Pilih mesin dengan total waktu selesai tercepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin konvensional (bubut manual, frais manual, bor tiang, gerinda datar) tetap tak tergantikan untuk pekerjaan perbaikan darurat, komponen tunggal (one-off), modifikasi cepat, dan pelatihan dasar keterampilan pemesinan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu pemrograman CAM dan setup terhadap waktu potong aktual; 2. Tentukan apakah komponen berjumlah satuan atau batch berulang; 3. Pilih mesin dengan total waktu selesai tercepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu poros rusak perlu dibuat ulang segera: mesin manual butuh $15\text{ menit}$ setel + $25\text{ menit}$ potong ($40\text{ menit}$), sedangkan CNC butuh $45\text{ menit}$ gambar/CAM/setel + $10\text{ menit}$ potong ($55\text{ menit}$). Mana lebih cepat untuk $1$ unit? <em>Kunci singkat:</em> Mesin manual lebih cepat $15\text{ menit}$. <em>Latihan:</em> Pada jumlah unit berapa CNC mulai lebih cepat?</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi pada pemilihan strategis mesin manual vs CNC tanpa menguraikan pemrograman G-code lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Peran mesin manual dalam pelatihan insting operator pemesinan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa membuat satu baut perbaikan darurat di mesin CNC 5-sumbu saat bubut manual di sebelahnya kosong.</p>

  </details>

  <details>
  <summary><h3>B. Peran mesin manual dalam pelatihan insting operator pemesinan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana umpan balik tangan langsung membangun kepekaan terhadap gaya potong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana umpan balik tangan langsung membangun kepekaan terhadap gaya potong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peran mesin manual dalam pelatihan insting operator pemesinan.</li><li>Alur verifikasi teknis: Latih urutan pembacaan vernier dial dan penguncian meja; kemudian Hubungkan rasa getaran dengan pengaturan kecepatan spindel.</li><li>Langkah penentuan akhir: Hubungkan rasa getaran dengan pengaturan kecepatan spindel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mesin konvensional, operator merasakan langsung getaran pahat, beban pemakanan, bunyi potong, serta pembentukan serpihan melalui roda tangan (handwheel) sebelum beralih ke otomasi tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Latih urutan pembacaan vernier dial dan penguncian meja; 2. Kenali perubahan bunyi ketika pahat mulai tumpul atau pemakanan terlalu besar; 3. Hubungkan rasa getaran dengan pengaturan kecepatan spindel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda tangan sumbu lintang bubut memiliki $100$ garis skala untuk gerak maju $2{,}0\text{ mm}$ per putaran. Berapa nilai per satu garis skala? <em>Kunci singkat:</em> $2{,}0 / 100 = 0{,}02\text{ mm}$ (setara pengurangan diameter $0{,}04\text{ mm}$ bila skala langsung). <em>Latihan:</em> Berapa garis harus diputar untuk memajukan pahat $0{,}30\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas nilai pedagogis mesin manual tanpa membahas kurikulum sekolah vokasi nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta perbandingan mesin konvensional versus mesin CNC</em> dengan penerapan di <em>Klasifikasi gerakan potong utama dan gerak makan (generating motions)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan operator langsung ke CNC tanpa paham arti arah sumbu, backlash, dan tanda bahaya suara pahat.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi gerakan potong utama dan gerak makan (generating motions)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengelompokkan mesin perkakas berdasarkan kombinasi gerak putar dan translasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan mesin perkakas berdasarkan kombinasi gerak putar dan translasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi gerakan potong utama dan gerak makan (generating motions).</li><li>Alur verifikasi teknis: Tentukan elemen mana yang berputar pada masing-masing mesin; kemudian Verifikasi arah gaya reaksi terhadap pencekaman benda kerja.</li><li>Titik kendali utama: bubut memutar benda kerja, frais memutar pahat, sedangkan sekrap menggerakkan pahat bolak-balik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemesinan membuang material melalui kombinasi gerak potong primer (kecepatan potong $v_c$) dan gerak pemakanan sekunder ($f$); bubut memutar benda kerja, frais memutar pahat, sedangkan sekrap menggerakkan pahat bolak-balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan elemen mana yang berputar pada masing-masing mesin; 2. Identifikasi sumbu arah pemakanan memanjang dan melintang; 3. Verifikasi arah gaya reaksi terhadap pencekaman benda kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Benda kerja diameter $D = 50\text{ mm}$ berputar $n = 600\text{ rpm}$ di mesin bubut. Hitung kecepatan potong permukaan $v_c = \pi D n / 1000$. <em>Kunci singkat:</em> $v_c = (\pi \times 50 \times 600) / 1000 \approx 94{,}2\text{ m/menit}$. <em>Latihan:</em> Hitung $v_c$ jika diameter benda menjadi $80\text{ mm}$ pada rpm sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinematika dasar mesin perkakas tanpa membahas gaya geser ortogonal rinci (Buku 74).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Peran mesin manual dalam pelatihan insting operator pemesinan</em> agar siap dipakai pada analisis <em>Perbedaan mesin manual murni dan mesin dengan Digital Readout (DRO)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai rpm sama untuk diameter besar dan kecil sehingga kecepatan potong melampaui batas pahat.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan mesin manual murni dan mesin dengan Digital Readout (DRO)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi peningkatan akurasi posisi ketika layar pembaca digital dipasang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi peningkatan akurasi posisi ketika layar pembaca digital dipasang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan mesin manual murni dan mesin dengan Digital Readout (DRO).</li><li>Alur verifikasi teknis: Nolkan titik referensi (datum) tepi benda memakai edge finder; kemudian Gunakan fungsi bolt-hole circle DRO untuk pengeboran melingkar cepat.</li><li>Langkah penentuan akhir: Gunakan fungsi bolt-hole circle DRO untuk pengeboran melingkar cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DRO membaca posisi meja secara langsung dari skala linier optik atau magnetik, menghilangkan kesalahan baca skala nonius dan meniadakan dampak kelonggaran ulir (backlash) pada pengukuran posisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nolkan titik referensi (datum) tepi benda memakai edge finder; 2. Baca koordinat absolut/inkremental langsung di layar DRO; 3. Gunakan fungsi bolt-hole circle DRO untuk pengeboran melingkar cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Posisi aktual meja meleset $0{,}15\text{ mm}$ akibat backlash sekrup saat membalik arah. Bagaimana DRO mengubah kesalahan ini? <em>Kunci singkat:</em> Pembacaan langsung skala linier menampilkan posisi meja aktual sehingga operator tetap berhenti di angka target tepat. <em>Latihan:</em> Sebutkan $1$ batas DRO yang masih harus dikendalikan manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manfaat praktis DRO pada mesin konvensional tanpa membahas kendali servo loop tertutup CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Klasifikasi gerakan potong utama dan gerak makan (generating motions)</em> utuh, parameter di sini diteruskan ke <em>Keekonomian titik impas batch kecil: bengkel perawatan dan perkakas</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap DRO menggerakkan meja secara otomatis padahal operator tetap memutar roda tangan manual.</p>

  </details>

  <details>
  <summary><h3>E. Keekonomian titik impas batch kecil: bengkel perawatan dan perkakas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung ambang jumlah komponen di mana bengkel manual lebih hemat dari CNC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang jumlah komponen di mana bengkel manual lebih hemat dari CNC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keekonomian titik impas batch kecil: bengkel perawatan dan perkakas.</li><li>Alur verifikasi teknis: Hitung total biaya tetap setup/program dan biaya variabel waktu potong per unit; kemudian Temukan titik impas $Q^*$.</li><li>Langkah penentuan akhir: Temukan titik impas $Q^*$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bengkel perawatan (maintenance shop), pembuatan jig/fixture satuan, dan bengkel die mengandalkan biaya investasi rendah serta kecepatan respon mesin manual untuk menekan biaya per unit pada batch kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya tetap setup/program dan biaya variabel waktu potong per unit; 2. Bandingkan biaya total $TC = C_s + Q \cdot C_v$ antara manual dan CNC; 3. Temukan titik impas $Q^*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setup manual Rp 50.000 (Rp 40.000/unit) dan setup CNC Rp 250.000 (Rp 15.000/unit). Berapa titik impas jumlah unit $Q^*$? <em>Kunci singkat:</em> $50.000 + 40.000 Q = 250.000 + 15.000 Q \Rightarrow Q^* = 200.000 / 25.000 = 8\text{ unit}$. <em>Latihan:</em> Untuk pesanan $5$ unit, berapa penghematan memilih mesin manual?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model titik impas sederhana tanpa membahas penyusutan pajak mesin industri.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbedaan mesin manual murni dan mesin dengan Digital Readout (DRO)</em> dan mendasari keputusan pada <em>Risiko terbelit (entanglement), pakaian kerja, dan perlindungan mata</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya waktu pemrograman dan simulasi saat membandingkan penawaran komponen tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Keselamatan Bengkel dan Persiapan Kerja Mesin Manual</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Keselamatan Bengkel dan Persiapan Kerja Mesin Manual melalui rangkaian materi: Risiko terbelit (entanglement), pakaian kerja, dan perlindungan mata, Aturan wajib kunci chuck (chuck key) dan pelepasan serpihan aman, Inspeksi harian mesin: pelumasan jalan meja, rem, dan emergency stop, Pencegahan kebakaran minyak potong dan penanganan debu logam reaktif, Penataan pencahayaan lokal, alas anti-lelah, dan sirkulasi cairan pendingin.</p>

  <details>
  <summary><h3>A. Risiko terbelit (entanglement), pakaian kerja, dan perlindungan mata</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kecelakaan fatal akibat bagian tubuh atau kain tersangkut spindel berputar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kecelakaan fatal akibat bagian tubuh atau kain tersangkut spindel berputar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Risiko terbelit (entanglement), pakaian kerja, dan perlindungan mata.</li><li>Alur verifikasi teknis: Periksa kelengkapan pakaian kerja ketat dan ikat rambut panjang ke belakang; kemudian Pasang pelindung serpih (chip guard) transparan.</li><li>Titik kendali utama: kacamata pelindung sisi (safety glasses) wajib dipakai setiap saat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mesin bubut, frais, dan bor, dilarang memakai sarung tangan, dasi, perhiasan, lengan baju longgar, atau rambut terurai; kacamata pelindung sisi (safety glasses) wajib dipakai setiap saat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kelengkapan pakaian kerja ketat dan ikat rambut panjang ke belakang; 2. Lepas cincin, jam tangan, dan sarung tangan sebelum menyentuh tombol mesin; 3. Pasang pelindung serpih (chip guard) transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros bubut berputar $1.000\text{ rpm}$ dengan diameter $50\text{ mm}$ memiliki keliling $0{,}157\text{ m}$. Berapa meter kain ditarik dalam $1\text{ detik}$ jika tersangkut? <em>Kunci singkat:</em> $(1000 / 60) \times 0{,}157 \approx 2{,}62\text{ m/detik}$ (jauh lebih cepat dari refleks manusia). <em>Latihan:</em> Mengapa sarung tangan justru memperparah bahaya di mesin berputar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada keselamatan mesin perkakas berputar tanpa membahas bahaya kimia pengecatan.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keekonomian titik impas batch kecil: bengkel perawatan dan perkakas</em>, uraian ini membuka jalan menuju <em>Aturan wajib kunci chuck (chuck key) dan pelepasan serpihan aman</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sarung tangan kain saat membersihkan beram dari benda kerja yang masih berputar di chuck.</p>

  </details>

  <details>
  <summary><h3>B. Aturan wajib kunci chuck (chuck key) dan pelepasan serpihan aman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghilangkan proyektil berbahaya akibat lupa mencabut kunci chuck sebelum start.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan proyektil berbahaya akibat lupa mencabut kunci chuck sebelum start.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Aturan wajib kunci chuck (chuck key) dan pelepasan serpihan aman.</li><li>Alur verifikasi teknis: Gunakan kunci chuck berpegas otomatis bila tersedia; kemudian Gunakan kait/sikat beram saat mesin sudah berhenti total.</li><li>Titik kendali utama: selalu gunakan aturan 'tangan tak pernah meninggalkan kunci chuck' dan gunakan sikat untuk membuang beram.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kunci chuck yang tertinggal di rahang akan terlempar dengan energi kinetik besar begitu spindel berputar; selalu gunakan aturan 'tangan tak pernah meninggalkan kunci chuck' dan gunakan sikat untuk membuang beram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kunci chuck berpegas otomatis bila tersedia; 2. Cabut dan taruh kunci chuck di rak khusus segera setelah mengencangkan benda; 3. Gunakan kait/sikat beram saat mesin sudah berhenti total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci chuck bermassa $0{,}8\text{ kg}$ terlempar dari radius $0{,}12\text{ m}$ pada $500\text{ rpm}$ ($v \approx 6{,}28\text{ m/s}$). Hitung energi kinetiknya ($\frac{1}{2}mv^2$). <em>Kunci singkat:</em> $0{,}5 \times 0{,}8 \times (6{,}28)^2 \approx 15{,}8\text{ J}$ (cukup mematahkan kaca mata atau melukai kepala). <em>Latihan:</em> Berapa energi jika putaran $1.000\text{ rpm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin pencegahan kecelakaan bengkel tanpa membahas prosedur medis darurat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Risiko terbelit (entanglement), pakaian kerja, dan perlindungan mata</em> dengan penerapan di <em>Inspeksi harian mesin: pelumasan jalan meja, rem, dan emergency stop</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik gulungan beram panjang tajam (bird's nest) dengan tangan telanjang saat spindel masih jalan.</p>

  </details>

  <details>
  <summary><h3>C. Inspeksi harian mesin: pelumasan jalan meja, rem, dan emergency stop</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan fungsi keselamatan dan pelumasan mesin sehat sebelum pemotongan dimulai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan fungsi keselamatan dan pelumasan mesin sehat sebelum pemotongan dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Inspeksi harian mesin: pelumasan jalan meja, rem, dan emergency stop.</li><li>Alur verifikasi teknis: Periksa kaca pengintai oli pada headstock dan pompa manual lintasan; kemudian Uji tombol berhenti darurat pada kecepatan rendah tanpa benda kerja.</li><li>Langkah penentuan akhir: Uji tombol berhenti darurat pada kecepatan rendah tanpa benda kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menghidupkan beban, periksa level oli gearbox, pompa pelumas lintasan meja (way oil), fungsi tombol emergency stop, dan kekencangan seluruh tuas pengunci.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kaca pengintai oli pada headstock dan pompa manual lintasan; 2. Pompa oli lintasan $2\text{–}3$ kali dan gerakkan meja perlahan; 3. Uji tombol berhenti darurat pada kecepatan rendah tanpa benda kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jadwal pemeliharaan mewajibkan pemeriksaan harian $3\text{ menit}$ sebelum shift ($250$ hari kerja/tahun). Berapa jam total waktu pencegahan per tahun? <em>Kunci singkat:</em> $3 \times 250 / 60 = 12{,}5\text{ jam/tahun}$. <em>Latihan:</em> Mengapa kekurangan way oil mempercepat keausan dan merusak akurasi lintasan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas cek awal operator tanpa menguraikan perbaikan overhaul bantalan spindel.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Aturan wajib kunci chuck (chuck key) dan pelepasan serpihan aman</em> agar siap dipakai pada analisis <em>Pencegahan kebakaran minyak potong dan penanganan debu logam reaktif</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memutar spindel kecepatan maksimum pagi hari saat oli lintasan meja masih kering.</p>

  </details>

  <details>
  <summary><h3>D. Pencegahan kebakaran minyak potong dan penanganan debu logam reaktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengelola risiko panas dan percikan api saat pemesinan paduan khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelola risiko panas dan percikan api saat pemesinan paduan khusus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencegahan kebakaran minyak potong dan penanganan debu logam reaktif.</li><li>Alur verifikasi teknis: Gunakan pahat tajam untuk menekan suhu potong dan menghindari percikan; kemudian Pastikan lokasi alat pemadam sesuai jenis logam yang dikerjakan.</li><li>Titik kendali utama: sediakan alat pemadam kelas D khusus logam dan jangan pernah menyemprot air ke api magnesium.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan kering pada magnesium atau titanium menghasilkan serpihan dan debu sangat mudah terbakar; sediakan alat pemadam kelas D khusus logam dan jangan pernah menyemprot air ke api magnesium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pahat tajam untuk menekan suhu potong dan menghindari percikan; 2. Bersihkan tumpukan serpihan kering secara rutin ke wadah logam tertutup; 3. Pastikan lokasi alat pemadam sesuai jenis logam yang dikerjakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Area pemesinan baja karbon biasa memakai pemadam ABC, sedangkan area magnesium wajib memakai kelas D. Mengapa air dilarang pada kebakaran magnesium? <em>Kunci singkat:</em> Air bereaksi eksotermis dengan magnesium panas menghasilkan gas hidrogen mudah meledak. <em>Latihan:</em> Sebutkan $1$ langkah pencegahan agar suhu serpihan tidak menyala.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pencegahan bahaya api bengkel tanpa membahas rekayasa sistem sprinkler gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Inspeksi harian mesin: pelumasan jalan meja, rem, dan emergency stop</em> utuh, parameter di sini diteruskan ke <em>Penataan pencahayaan lokal, alas anti-lelah, dan sirkulasi cairan pendingin</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur serpihan halus aluminium/magnesium basah oli dalam satu tempat sampah kayu terbuka.</p>

  </details>

  <details>
  <summary><h3>E. Penataan pencahayaan lokal, alas anti-lelah, dan sirkulasi cairan pendingin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kenyamanan penglihatan dan kestabilan postur operator saat kerja presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kenyamanan penglihatan dan kestabilan postur operator saat kerja presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penataan pencahayaan lokal, alas anti-lelah, dan sirkulasi cairan pendingin.</li><li>Alur verifikasi teknis: Atur lampu LED lokal terfokus ke zona potong tanpa menyilaukan mata; kemudian Pastikan aliran nozzle pendingin mengarah tepat ke ujung potong pahat.</li><li>Titik kendali utama: alas karet anti-lelah dan pembersihan tumpahan oli mencegah terpeleset.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencahayaan lokal terarah (bebas efek stroboskopik terhadap putaran spindel) memudahkan pembacaan skala nonius; alas karet anti-lelah dan pembersihan tumpahan oli mencegah terpeleset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur lampu LED lokal terfokus ke zona potong tanpa menyilaukan mata; 2. Periksa kondisi lantai sekitar mesin dari ceceran coolant; 3. Pastikan aliran nozzle pendingin mengarah tepat ke ujung potong pahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target pencahayaan ruang mesin presisi umum adalah $500\text{ lux}$. Jika lampu meja lama hanya memberi $200\text{ lux}$, berapa persen kekurangan pencahayaan yang perlu ditambah? <em>Kunci singkat:</em> $(500 - 200)/500 = 60\%$ kurang terang ($+300\text{ lux}$ dibutuhkan). <em>Latihan:</em> Apa risiko visual bila memakai lampu berosilasi tanpa driver DC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ergonomi fisik area kerja tanpa membahas pengukuran audiometri klinik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pencegahan kebakaran minyak potong dan penanganan debu logam reaktif</em> dan mendasari keputusan pada <em>Komponen utama: headstock, bed, carriage, tailstock, dan leadscrew</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan genangan emulsi pendingin licin di sekitar pedal rem kaki mesin bubut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Anatomi dan Prinsip Kerja Mesin Bubut (Center Lathe)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Anatomi dan Prinsip Kerja Mesin Bubut (Center Lathe) melalui rangkaian materi: Komponen utama: headstock, bed, carriage, tailstock, dan leadscrew, Perbedaan 3-jaw self-centering chuck, 4-jaw independent, dan collet, Penyangga benda panjang: live center, steady rest, dan follower rest, Pemilihan kecepatan spindel ($n$), pemakanan ($f$), dan kedalaman potong ($a_p$), Penyetelan ketinggian pahat tepat di garis senter spindel.</p>

  <details>
  <summary><h3>A. Komponen utama: headstock, bed, carriage, tailstock, dan leadscrew</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali fungsi mekanis setiap sub-rakitan mesin bubut sejajar konvensional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi mekanis setiap sub-rakitan mesin bubut sejajar konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Komponen utama: headstock, bed, carriage, tailstock, dan leadscrew.</li><li>Alur verifikasi teknis: Petakan fungsi tiap tuas pemilih kecepatan spindel dan feed rate di headstock; kemudian Pastikan alur V-bed bebas serpihan kasar.</li><li>Titik kendali utama: headstock menampung spindel dan gearbox.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bed besi cor menjadi tulang punggung penuntun presisi; headstock menampung spindel dan gearbox; carriage membawa pahat sepanjang sumbu Z dan X; tailstock menopang ujung benda panjang; leadscrew menggerakkan pemotongan ulir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan fungsi tiap tuas pemilih kecepatan spindel dan feed rate di headstock; 2. Bedakan penggunaan feed rod (bubut rata) dan leadscrew (bubut ulir); 3. Pastikan alur V-bed bebas serpihan kasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros panjang $600\text{ mm}$ berdiameter $30\text{ mm}$ memiliki rasio $L/D = 20$. Apakah aman dibubut tanpa tumpuan tailstock? <em>Kunci singkat:</em> Tidak; rasio $L/D > 3\text{–}4$ wajib ditopang center tailstock (dan steady rest bila sangat lentur). <em>Latihan:</em> Hitung rasio $L/D$ untuk poros panjang $120\text{ mm}$ diameter $40\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur mesin bubut manual tanpa membahas konstruksi turret CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penataan pencahayaan lokal, alas anti-lelah, dan sirkulasi cairan pendingin</em>, uraian ini membuka jalan menuju <em>Perbedaan 3-jaw self-centering chuck, 4-jaw independent, dan collet</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai leadscrew berulir presisi untuk seluruh pembubutan biasa sehingga alur ulirnya cepat aus.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan 3-jaw self-centering chuck, 4-jaw independent, dan collet</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih sistem pencekam paling akurat dan tepat bagi bentuk benda kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem pencekam paling akurat dan tepat bagi bentuk benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan 3-jaw self-centering chuck, 4-jaw independent, dan collet.</li><li>Alur verifikasi teknis: Cocokkan profil penampang benda dengan jenis chuck; kemudian Pastikan panjang pencekaman minimal $1{,}5$ kali diameter untuk benda cantilever pendek.</li><li>Titik kendali utama: 4-jaw chuck mampu menjepit benda kotak atau tidak simetris serta disetel run-out sangat kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>3-jaw chuck cepat menjepit benda bulat/heksagonal secara otomatis dengan konsentrisitas sedang; 4-jaw chuck mampu menjepit benda kotak atau tidak simetris serta disetel run-out sangat kecil; collet memberi presisi tertinggi untuk batang halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan profil penampang benda dengan jenis chuck; 2. Lakukan pengetesan run-out dengan dial indicator pada pekerjaan presisi; 3. Pastikan panjang pencekaman minimal $1{,}5$ kali diameter untuk benda cantilever pendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4-jaw chuck, dial indicator membaca posisi jarum maksimum $+0{,}10\text{ mm}$ dan minimum $-0{,}10\text{ mm}$. Berapa Total Indicator Reading (TIR) dan berapa jarak rahang yang harus digeser? <em>Kunci singkat:</em> $TIR = 0{,}20\text{ mm}$; rahang perlu menggeser benda sebesar setengahnya yaitu $0{,}10\text{ mm}$. <em>Latihan:</em> Jika $TIR = 0{,}06\text{ mm}$, berapa besar koreksi geser sumbu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alat cekam bubut standar tanpa membahas chuck hidrolik tekanan tinggi CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Komponen utama: headstock, bed, carriage, tailstock, dan leadscrew</em> dengan penerapan di <em>Penyangga benda panjang: live center, steady rest, dan follower rest</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit benda kerja berdinding tipis sangat keras pada 3-jaw chuck sehingga hasil lubang menjadi segitiga (lobing).</p>

  </details>

  <details>
  <summary><h3>C. Penyangga benda panjang: live center, steady rest, dan follower rest</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah lendutan dan getaran saat membubut poros panjang ramping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah lendutan dan getaran saat membubut poros panjang ramping.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyangga benda panjang: live center, steady rest, dan follower rest.</li><li>Alur verifikasi teknis: Buat lubang senter (center drill) presisi pada ujung benda kerja; kemudian Lumasi permukaan tumpu bila memakai rahang kuningan/perunggu.</li><li>Titik kendali utama: steady rest dipasang diam di atas bed menopang tengah poros.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Live center berputar mengikuti benda tanpa gesekan panas; steady rest dipasang diam di atas bed menopang tengah poros; follower rest menempel pada saddle bergerak tepat di belakang pahat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat lubang senter (center drill) presisi pada ujung benda kerja; 2. Atur tiga rahang penyangga steady rest secara lembut tanpa menekan melenceng; 3. Lumasi permukaan tumpu bila memakai rahang kuningan/perunggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros baja cantilever diameter $20\text{ mm}$ dibubut tanpa tumpuan. Mengapa jika panjang menjulur ($L$) digandakan, lendutan ujung ($\delta \propto L^3$) melonjak drastis? <em>Kunci singkat:</em> $2^3 = 8$ kali lebih lentur sehingga ukuran jadi tirus (membesar di ujung). <em>Latihan:</em> Berapa kali lebih kaku jika ditopang center di ujung?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alat tumpu bubut tanpa menghitung tegangan lentur elemen mesin rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perbedaan 3-jaw self-centering chuck, 4-jaw independent, dan collet</em> agar siap dipakai pada analisis <em>Pemilihan kecepatan spindel ($n$), pemakanan ($f$), dan kedalaman potong ($a_p$)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencangkan dead center tanpa pelumas sehingga ujung benda kerja terbakar dan memuai.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan kecepatan spindel ($n$), pemakanan ($f$), dan kedalaman potong ($a_p$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung setelan tuas kecepatan dan pemakanan sesuai diameter serta jenis material.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung setelan tuas kecepatan dan pemakanan sesuai diameter serta jenis material.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemilihan kecepatan spindel ($n$), pemakanan ($f$), dan kedalaman potong ($a_p$).</li><li>Alur verifikasi teknis: Cari rentang $v_c$ aman untuk pasangan material benda dan pahat; kemudian Hitung waktu potong $t_m = L / (f \cdot n)$.</li><li>Titik kendali utama: pembubutan kasar memakai $a_p$ dan $f$ besar, sedangkan finishing memakai $v_c$ tinggi serta $f$ kecil untuk kekasaran halus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan spindel diturunkan dari kecepatan potong rekomendasi ($v_c$): $n = 1000 v_c / (\pi D)$; pembubutan kasar memakai $a_p$ dan $f$ besar, sedangkan finishing memakai $v_c$ tinggi serta $f$ kecil untuk kekasaran halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari rentang $v_c$ aman untuk pasangan material benda dan pahat; 2. Hitung rpm teoritis lalu pilih angka gigi gearbox terdekat yang tersedia; 3. Hitung waktu potong $t_m = L / (f \cdot n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membubut baja lunak $D = 40\text{ mm}$ memakai pahat karbida ($v_c = 120\text{ m/menit}$). Hitung $n$ dan waktu potong untuk panjang $L = 200\text{ mm}$ pada $f = 0{,}20\text{ mm/put}$. <em>Kunci singkat:</em> $n = 120.000 / (\pi \times 40) \approx 955\text{ rpm}$; $t_m = 200 / (0{,}20 \times 955) \approx 1{,}05\text{ menit}$. <em>Latihan:</em> Hitung $t_m$ bila $n$ disetel di gigi $800\text{ rpm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengaturan parameter praktis bubut tanpa membahas kurva umur pahat Taylor (Buku 74).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penyangga benda panjang: live center, steady rest, dan follower rest</em> utuh, parameter di sini diteruskan ke <em>Penyetelan ketinggian pahat tepat di garis senter spindel</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pemakanan terlalu lambat pada baja tahan karat austenitik sehingga terjadi pengerasan kerja permukaan.</p>

  </details>

  <details>
  <summary><h3>E. Penyetelan ketinggian pahat tepat di garis senter spindel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga sudut rake dan relief efektif pahat bekerja akurat saat memotong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga sudut rake dan relief efektif pahat bekerja akurat saat memotong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyetelan ketinggian pahat tepat di garis senter spindel.</li><li>Alur verifikasi teknis: Letakkan pahat pada toolpost dan dekatkan ujungnya ke ujung center tailstock; kemudian Lakukan uji facing tipis untuk memastikan tidak ada tonjolan tengah.</li><li>Titik kendali utama: jika terlalu rendah, tersisa tonjolan kecil (nub) saat facing dan sudut rake efektif menurun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ujung pahat terlalu tinggi di atas senter, sisi relief belakang bergesekan dengan benda; jika terlalu rendah, tersisa tonjolan kecil (nub) saat facing dan sudut rake efektif menurun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan pahat pada toolpost dan dekatkan ujungnya ke ujung center tailstock; 2. Atur pelat ganjal (shim) atau baut quick-change toolpost sampai sejajar garis senter; 3. Lakukan uji facing tipis untuk memastikan tidak ada tonjolan tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ujung pahat terpasang $1{,}0\text{ mm}$ di bawah senter saat membubut rata facing, berapa diameter tonjolan kecil (nub) yang tersisa di pusat? <em>Kunci singkat:</em> Sekitar $2 \times 1{,}0 = 2{,}0\text{ mm}$ pada titik tengah. <em>Latihan:</em> Apa gejala suara yang muncul bila pahat dipasang terlalu tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyetelan ketinggian pahat bubut tanpa membahas pengasahan sudut gerinda pahat.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemilihan kecepatan spindel ($n$), pemakanan ($f$), dan kedalaman potong ($a_p$)</em> dan mendasari keputusan pada <em>Pembubutan rata silinder (turning) dan muka (facing)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk terlalu banyak ganjal tipis tak rata di bawah pahat sehingga kekakuan jepitan turun dan pahat bergetar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Operasi Inti Mesin Bubut: Rata, Facing, Tirus, dan Ulir</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi Inti Mesin Bubut: Rata, Facing, Tirus, dan Ulir melalui rangkaian materi: Pembubutan rata silinder (turning) dan muka (facing), Pembubutan dalam (boring), alur (grooving), dan pemotongan (parting-off), Pembubutan tirus (taper turning) dengan compound rest dan tailstock offset, Pembuatan ulir tunggal metrik dengan leadscrew dan dial penunjuk ulir, Pengkartelan (knurling) dan penghalusan tepi tajam (deburring).</p>

  <details>
  <summary><h3>A. Pembubutan rata silinder (turning) dan muka (facing)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghasilkan permukaan silinder sejajar dan bidang ujung tegak lurus sumbu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan permukaan silinder sejajar dan bidang ujung tegak lurus sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembubutan rata silinder (turning) dan muka (facing).</li><li>Alur verifikasi teknis: Lakukan facing ujung terlebih dulu sebagai datum panjang; kemudian Ambil potongan akhir tanpa mengubah posisi ganjal.</li><li>Titik kendali utama: turning bertahap mengurangi diameter luar dengan menyisakan kelonggaran finishing $0{,}2\text{–}0{,}5\text{ mm}$ sebelum ukuran akhir dicapai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Facing meratakan ujung dan menetapkan titik nol panjang; turning bertahap mengurangi diameter luar dengan menyisakan kelonggaran finishing $0{,}2\text{–}0{,}5\text{ mm}$ sebelum ukuran akhir dicapai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan facing ujung terlebih dulu sebagai datum panjang; 2. Lakukan potongan awal ringan, ukur diameter dengan mikrometer untuk menghitung sisa material; 3. Ambil potongan akhir tanpa mengubah posisi ganjal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diameter awal $D_0 = 50{,}0\text{ mm}$ ingin dibubut menjadi $D_f = 42{,}0\text{ mm}$ dengan kedalaman potong maksimum $a_p = 2{,}0\text{ mm}$ (radial). Berapa jumlah lintasan kasar yang dibutuhkan? <em>Kunci singkat:</em> Pengurangan radial $= (50-42)/2 = 4{,}0\text{ mm}$; butuh $4{,}0 / 2{,}0 = 2$ lintasan. <em>Latihan:</em> Jika $a_p$ dibatasi $1{,}5\text{ mm}$, berapa lintasan diperlukan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas operasi silinder dasar tanpa membahas interpolasi lengkung radius CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyetelan ketinggian pahat tepat di garis senter spindel</em>, uraian ini membuka jalan menuju <em>Pembubutan dalam (boring), alur (grooving), dan pemotongan (parting-off)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memutar roda tangan tepat ke angka akhir tanpa pernah mengukur potongan uji terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Pembubutan dalam (boring), alur (grooving), dan pemotongan (parting-off)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperbesar lubang, membuat alur O-ring/snap ring, dan memotong benda kerja dengan aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbesar lubang, membuat alur O-ring/snap ring, dan memotong benda kerja dengan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembubutan dalam (boring), alur (grooving), dan pemotongan (parting-off).</li><li>Alur verifikasi teknis: Bor lubang awal terlebih dulu sebelum masuk boring bar; kemudian Saat parting-off, dilarang menahan benda di antara chuck dan center tailstock.</li><li>Titik kendali utama: parting-off menuntut kecepatan potong rendah, pahat tegak lurus sumbu, dan pengaliran pelumas penuh guna mencegah pahat terjepit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Boring bar memiliki jangkauan menjulur sehingga rawan lendutan; parting-off menuntut kecepatan potong rendah, pahat tegak lurus sumbu, dan pengaliran pelumas penuh guna mencegah pahat terjepit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bor lubang awal terlebih dulu sebelum masuk boring bar; 2. Pilih boring bar berdiameter sebesar mungkin yang masih muat bebas di lubang; 3. Saat parting-off, dilarang menahan benda di antara chuck dan center tailstock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Boring bar diameter $16\text{ mm}$ menjulur sejauh $96\text{ mm}$ ($L/D = 6$). Apa dampak praktis terhadap kedalaman potong $a_p$ yang diizinkan? <em>Kunci singkat:</em> Sangat rawan getar (chatter) sehingga $a_p$ harus dikecilkan (misal $0{,}2\text{–}0{,}5\text{ mm}$). <em>Latihan:</em> Bagaimana cara memangkas lendutan dengan memilih material boring bar lain?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas operasi dalam dan potong manual tanpa membahas parameter insert khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pembubutan rata silinder (turning) dan muka (facing)</em> dengan penerapan di <em>Pembubutan tirus (taper turning) dengan compound rest dan tailstock offset</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan parting-off pada benda yang masih dijepit kedua ujungnya sehingga benda terjepit patah melukai pahat.</p>

  </details>

  <details>
  <summary><h3>C. Pembubutan tirus (taper turning) dengan compound rest dan tailstock offset</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung sudut putar compound rest atau jarak geser tailstock untuk profil tirus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut putar compound rest atau jarak geser tailstock untuk profil tirus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembubutan tirus (taper turning) dengan compound rest dan tailstock offset.</li><li>Alur verifikasi teknis: Ukur diameter besar $D$, diameter kecil $d$, dan panjang tirus $L$; kemudian Putar roda tangan compound rest dengan laju halus dan seragam.</li><li>Titik kendali utama: tirus panjang landai dibuat dengan menggeser tailstock secara lateral.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tirus pendek bersudut curam dibuat dengan memiringkan compound rest pada sudut setengah tirus $\alpha = \arctan((D-d)/(2L))$; tirus panjang landai dibuat dengan menggeser tailstock secara lateral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur diameter besar $D$, diameter kecil $d$, dan panjang tirus $L$; 2. Hitung $\tan(\alpha) = (D-d)/(2L)$ dan putar skala compound rest; 3. Putar roda tangan compound rest dengan laju halus dan seragam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tirus pendek memiliki $D = 40\text{ mm}$, $d = 28\text{ mm}$, dan $L = 30\text{ mm}$. Hitung sudut setengah tirus $\alpha$. <em>Kunci singkat:</em> $\tan(\alpha) = (40-28)/(2\times 30) = 12/60 = 0{,}20 \Rightarrow \alpha \approx 11{,}3^\circ$. <em>Latihan:</em> Berapa sudut jika panjang $L$ diperpanjang menjadi $60\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas geometri tirus manual tanpa membahas sistem pengukur taper ring gauge lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pembubutan dalam (boring), alur (grooving), dan pemotongan (parting-off)</em> agar siap dipakai pada analisis <em>Pembuatan ulir tunggal metrik dengan leadscrew dan dial penunjuk ulir</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $(D-d)/L$ tanpa membagi dua sehingga sudut tirus menjadi dua kali lipat curam.</p>

  </details>

  <details>
  <summary><h3>D. Pembuatan ulir tunggal metrik dengan leadscrew dan dial penunjuk ulir</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatur kombinasi roda gigi pengganti dan sinkronisasi setengah mur (half-nut).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur kombinasi roda gigi pengganti dan sinkronisasi setengah mur (half-nut).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembuatan ulir tunggal metrik dengan leadscrew dan dial penunjuk ulir.</li><li>Alur verifikasi teknis: Cocokkan tabel kisar pada gearbox headstock dengan target $P$; kemudian Tarik pahat keluar di akhir langkah tanpa membuka half-nut jika kisar tidak habis dibagi.</li><li>Titik kendali utama: beberapa lintasan bertahap dilakukan sampai kedalaman ulir penuh ($0{,}6134 P$ untuk ulir luar).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan ulir metrik di bubut imperial/metrik mengunci perbandingan putaran spindel terhadap leadscrew sesuai kisar (pitch $P$); beberapa lintasan bertahap dilakukan sampai kedalaman ulir penuh ($0{,}6134 P$ untuk ulir luar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan tabel kisar pada gearbox headstock dengan target $P$; 2. Miringkan compound rest $29^\circ\text{–}30^\circ$ untuk pemotongan sisi tunggal yang bersih; 3. Tarik pahat keluar di akhir langkah tanpa membuka half-nut jika kisar tidak habis dibagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ulir metrik M16x2 ($P = 2{,}0\text{ mm}$) memiliki perkiraan tinggi kedalaman ulir potong luar $h = 0{,}6134 P$. Hitung $h$. <em>Kunci singkat:</em> $h = 0{,}6134 \times 2{,}0 \approx 1{,}23\text{ mm}$ (radial). <em>Latihan:</em> Berapa kedalaman radial untuk ulir M10x1,5?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembubutan ulir tunggal konvensional tanpa membahas siklus threading CNC G76.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pembubutan tirus (taper turning) dengan compound rest dan tailstock offset</em> utuh, parameter di sini diteruskan ke <em>Pengkartelan (knurling) dan penghalusan tepi tajam (deburring)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tuas half-nut pada ulir metrik di mesin leadscrew inci tanpa membalik arah putaran sehingga alur ulir silang rusak.</p>

  </details>

  <details>
  <summary><h3>E. Pengkartelan (knurling) dan penghalusan tepi tajam (deburring)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membentuk tekstur pegangan anti-selip dan menghilangkan geram tajam sebelum dilepas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk tekstur pegangan anti-selip dan menghilangkan geram tajam sebelum dilepas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengkartelan (knurling) dan penghalusan tepi tajam (deburring).</li><li>Alur verifikasi teknis: Gunakan kecepatan spindel sekitar $1/4\text{ hingga }1/3$ dari pembubutan normal; kemudian Lakukan deburring sudut tajam dengan kikir halus secara hati-hati.</li><li>Titik kendali utama: kecepatan spindel harus sangat rendah dengan pelumasan melimpah agar pola tidak ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Knurling adalah proses pembentukan tekan dingin (bukan pemotongan serpih) menggunakan roda berpola berlian/lurus; kecepatan spindel harus sangat rendah dengan pelumasan melimpah agar pola tidak ganda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kecepatan spindel sekitar $1/4\text{ hingga }1/3$ dari pembubutan normal; 2. Tekan roda knurl tegak lurus permukaan dengan cukup mantap agar jejak pertama dalam dan jelas; 3. Lakukan deburring sudut tajam dengan kikir halus secara hati-hati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diameter luar sebelum dikartel $D = 25{,}0\text{ mm}$ biasanya membesar sekitar $0{,}2\text{–}0{,}4\text{ mm}$ setelah knurling karena desakan logam. Berapa perkiraan diameter akhir? <em>Kunci singkat:</em> Sekitar $25{,}2\text{–}25{,}4\text{ mm}$. <em>Latihan:</em> Mengapa kecepatan terlalu tinggi saat knurling menyebabkan pola kabur berbayang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas knurling konvensional tanpa membahas pembentukan gigi ulir rol (thread rolling).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pembuatan ulir tunggal metrik dengan leadscrew dan dial penunjuk ulir</em> dan mendasari keputusan pada <em>Perbandingan mesin frais vertikal (knee mill) dan horizontal</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kikir di atas benda berputar dengan posisi tangan melintasi chuck sehingga rawan tersangkut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Anatomi dan Prinsip Kerja Mesin Frais (Milling Machine)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Anatomi dan Prinsip Kerja Mesin Frais (Milling Machine) melalui rangkaian materi: Perbandingan mesin frais vertikal (knee mill) dan horizontal, Jenis pisau frais: face mill, end mill, slot drill, dan side milling cutter, Pencekaman benda kerja: ragum presisi, parallel block, dan klem langkah, Perbedaan Climb Milling (searah) versus Conventional Milling (berlawanan), Penentuan titik datum nol dengan edge finder dan tramming kepala frais.</p>

  <details>
  <summary><h3>A. Perbandingan mesin frais vertikal (knee mill) dan horizontal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih orientasi spindel terbaik untuk pekerjaan bidang datar, kantong, dan alur pasak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih orientasi spindel terbaik untuk pekerjaan bidang datar, kantong, dan alur pasak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan mesin frais vertikal (knee mill) dan horizontal.</li><li>Alur verifikasi teknis: Identifikasi geometri fitur (kantong/lubang vs alur panjang dalam/roda gigi); kemudian Pastikan arah sumbu X, Y, dan Z meja dikenali benar.</li><li>Titik kendali utama: frais horizontal menggunakan arbor panjang dan pisau frais samping untuk celah dalam serta beban berat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frais vertikal (tipe Bridgeport) unggul untuk pembuatan kantong (pocket), profil, dan pengeboran presisi dengan end mill; frais horizontal menggunakan arbor panjang dan pisau frais samping untuk celah dalam serta beban berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi geometri fitur (kantong/lubang vs alur panjang dalam/roda gigi); 2. Evaluasi kekakuan arbor terhadap kedalaman potong; 3. Pastikan arah sumbu X, Y, dan Z meja dikenali benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin frais vertikal, meja naik-turun menopang benda bermassa $80\text{ kg}$. Mengapa gaya pemotongan berat cenderung mendorong lebih baik saat arbor horizontal didukung overarm? <em>Kunci singkat:</em> Kedua ujung arbor ditopang kaku sehingga lendutan alat jauh lebih kecil pada potongan lebar. <em>Latihan:</em> Sebutkan $2$ fitur yang jauh lebih mudah dibuat pada frais vertikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan jenis mesin frais konvensional tanpa membahas machining center 5-sumbu CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengkartelan (knurling) dan penghalusan tepi tajam (deburring)</em>, uraian ini membuka jalan menuju <em>Jenis pisau frais: face mill, end mill, slot drill, dan side milling cutter</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai end mill sangat panjang menjulur pada frais vertikal saat memotong baja keras sehingga bergetar hebat.</p>

  </details>

  <details>
  <summary><h3>B. Jenis pisau frais: face mill, end mill, slot drill, dan side milling cutter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih jumlah mata potong (flute) dan tipe geometri sesuai material kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah mata potong (flute) dan tipe geometri sesuai material kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Jenis pisau frais: face mill, end mill, slot drill, dan side milling cutter.</li><li>Alur verifikasi teknis: Cocokkan diameter pisau terhadap lebar bidang atau radius sudut kantong; kemudian Pastikan pisau dapat memotong ke bawah (center-cutting) bila digunakan untuk plunging.</li><li>Titik kendali utama: end mill $2\text{–}3$ flute memberi ruang serpih lega untuk aluminium.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Face mill digunakan untuk meratakan permukaan lebar; end mill $2\text{–}3$ flute memberi ruang serpih lega untuk aluminium; end mill $4\text{–}6$ flute lebih kaku dan halus untuk baja karbon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan diameter pisau terhadap lebar bidang atau radius sudut kantong; 2. Pilih jumlah flute rendah untuk bahan lunak lengket dan banyak untuk bahan keras; 3. Pastikan pisau dapat memotong ke bawah (center-cutting) bila digunakan untuk plunging.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>End mill $4$ flute berdiameter $12\text{ mm}$ berjalan pada $n = 1.500\text{ rpm}$ dengan pemakanan per gigi $f_z = 0{,}05\text{ mm/gigi}$. Hitung laju pemakanan meja ($v_f = f_z \cdot z \cdot n$). <em>Kunci singkat:</em> $v_f = 0{,}05 \times 4 \times 1500 = 300\text{ mm/menit}$. <em>Latihan:</em> Hitung $v_f$ bila diganti end mill $2$ flute pada $n$ dan $f_z$ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan pisau frais standar tanpa membahas geometri pelapisan PVD lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perbandingan mesin frais vertikal (knee mill) dan horizontal</em> dengan penerapan di <em>Pencekaman benda kerja: ragum presisi, parallel block, dan klem langkah</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan end mill non-center-cutting untuk mengebor lurus ke bawah sehingga ujung tengah pisau patah.</p>

  </details>

  <details>
  <summary><h3>C. Pencekaman benda kerja: ragum presisi, parallel block, dan klem langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjamin kerataan posisi benda kerja agar tidak terangkat atau bergeser saat difrais.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin kerataan posisi benda kerja agar tidak terangkat atau bergeser saat difrais.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencekaman benda kerja: ragum presisi, parallel block, dan klem langkah.</li><li>Alur verifikasi teknis: Bersihkan tatal di alas meja dan rahang ragum sebelum memasang; kemudian Untuk benda besar di luar ragum, pakai step clamp dengan baut T dekat benda.</li><li>Titik kendali utama: parallel block mengangkat benda sedikit di atas alas ragum untuk memberi jarak bebas tembus bor dan kerataan bawah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ragum frais wajib disejajarkan terhadap sumbu X meja (tramming) memakai dial indicator; parallel block mengangkat benda sedikit di atas alas ragum untuk memberi jarak bebas tembus bor dan kerataan bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan tatal di alas meja dan rahang ragum sebelum memasang; 2. Ketuk benda ringan memakai palu lunak agar duduk rapat di atas parallel block; 3. Untuk benda besar di luar ragum, pakai step clamp dengan baut T dekat benda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika menjepit benda besar dengan step clamp, jarak dari baut ke benda $30\text{ mm}$ dan jarak dari baut ke blok penopang belakang $90\text{ mm}$. Berapa persen gaya baut menekan benda? <em>Kunci singkat:</em> $90 / (30 + 90) = 75\%$ gaya menekan benda (prinsip tuas). <em>Latihan:</em> Mengapa blok belakang harus sedikit lebih tinggi atau sejajar dengan benda?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik pencekaman meja frais tanpa membahas perancangan jig hidrolik produksi massal.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Jenis pisau frais: face mill, end mill, slot drill, dan side milling cutter</em> agar siap dipakai pada analisis <em>Perbedaan Climb Milling (searah) versus Conventional Milling (berlawanan)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan ragum miring $0{,}2\text{ mm}$ sepanjang $100\text{ mm}$ sehingga seluruh alur yang difrais ikut miring.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Climb Milling (searah) versus Conventional Milling (berlawanan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami pengaruh backlash ulir meja saat memilih arah pemakanan di mesin manual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pengaruh backlash ulir meja saat memilih arah pemakanan di mesin manual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbedaan Climb Milling (searah) versus Conventional Milling (berlawanan).</li><li>Alur verifikasi teknis: Periksa besar backlash sekrup meja X/Y mesin manual sebelum memilih arah potong; kemudian Gunakan climb ringan hanya bila meja terkunci atau memiliki ballscrew.</li><li>Titik kendali utama: pada mesin manual dengan backlash besar, conventional milling lebih aman karena melawan celah ulir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada climb milling, gigi masuk pada ketebalan serpih maksimum dan menghasilkan permukaan halus, namun gaya potong cenderung menarik meja ke depan; pada mesin manual dengan backlash besar, conventional milling lebih aman karena melawan celah ulir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa besar backlash sekrup meja X/Y mesin manual sebelum memilih arah potong; 2. Gunakan conventional milling untuk pemotongan kasar di mesin manual berulir trapesium; 3. Gunakan climb ringan hanya bila meja terkunci atau memiliki ballscrew.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah meja frais manual memiliki kelonggaran backlash $0{,}25\text{ mm}$. Apa yang terjadi bila gigi pahat masuk tiba-tiba pada mode climb milling? <em>Kunci singkat:</em> Benda kerja tertarik mendadak sejauh $0{,}25\text{ mm}$ menyebabkan potongan sangat dalam dan berisiko mematahkan end mill. <em>Latihan:</em> Kapan climb milling sangat disarankan pada mesin frais baru/CNC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada interaksi backlash meja frais tanpa membahas dinamika chatter frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pencekaman benda kerja: ragum presisi, parallel block, dan klem langkah</em> utuh, parameter di sini diteruskan ke <em>Penentuan titik datum nol dengan edge finder dan tramming kepala frais</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan climb milling berat pada mesin frais tua tanpa pengunci meja sehingga benda tertarik merusak pisau.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan titik datum nol dengan edge finder dan tramming kepala frais</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan posisi nol sumbu X/Y akurat dan memastikan spindel tegak lurus meja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan posisi nol sumbu X/Y akurat dan memastikan spindel tegak lurus meja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan titik datum nol dengan edge finder dan tramming kepala frais.</li><li>Alur verifikasi teknis: Pasang dial indicator di spindel, putar lingkaran lebar pada meja untuk mengecek tramming X dan Y; kemudian Tambahkan jari-jari tip ($r = D_{tip}/2$) untuk koordinat tepi.</li><li>Titik kendali utama: edge finder mencari tepi benda hingga ketelitian $\pm 0{,}01\text{ mm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tramming memastikan sumbu spindel tegak lurus sempurna ($90^\circ$) terhadap permukaan meja agar hasil face milling tidak meninggalkan pola undakan (step); edge finder mencari tepi benda hingga ketelitian $\pm 0{,}01\text{ mm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang dial indicator di spindel, putar lingkaran lebar pada meja untuk mengecek tramming X dan Y; 2. Sentuhkan edge finder berputar perlahan ke tepi benda sampai ujungnya meloncat (kick-out); 3. Tambahkan jari-jari tip ($r = D_{tip}/2$) untuk koordinat tepi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Edge finder berujung diameter $10{,}0\text{ mm}$ meloncat tepat di sisi kiri benda pada pembacaan DRO $X = 0{,}00\text{ mm}$. Jika jari-jari tip $5{,}0\text{ mm}$, berapa pergeseran menuju tepat di atas tepi benda? <em>Kunci singkat:</em> Geser $+5{,}00\text{ mm}$ ke arah benda lalu nolkan sumbu X. <em>Latihan:</em> Jika memakai ujung berdiameter $6{,}0\text{ mm}$, berapa besar pergeserannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik setup dasar frais tanpa membahas kalibrasi laser interferometer sumbu mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbedaan Climb Milling (searah) versus Conventional Milling (berlawanan)</em> dan mendasari keputusan pada <em>Perataan permukaan (face milling) dan perhitungan waktu potong</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan setengah diameter tip edge finder sehingga seluruh lubang melenceng tepat $5\text{ mm}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Operasi Frais Lanjut: Indexing, Dividing Head, dan Alur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi Frais Lanjut: Indexing, Dividing Head, dan Alur melalui rangkaian materi: Perataan permukaan (face milling) dan perhitungan waktu potong, Pembuatan alur pasak (keyway), kantong (pocket), dan profil langkah, Prinsip dividing head (kepala pembagi) rasio 40:1 untuk indeksing langsung, Penggunaan rotary table untuk pembuatan busur dan pola lubang melingkar, Pembuatan alur roda gigi lurus dasar di mesin frais.</p>

  <details>
  <summary><h3>A. Perataan permukaan (face milling) dan perhitungan waktu potong</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih lebar potongan dan jumlah lintasan untuk meratakan pelat lebar secara efisien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih lebar potongan dan jumlah lintasan untuk meratakan pelat lebar secara efisien.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perataan permukaan (face milling) dan perhitungan waktu potong.</li><li>Alur verifikasi teknis: Hitung kecepatan spindel $n$ dan laju pemakanan $v_f$; kemudian Hitung waktu potong $t_m = (L + L_a) / v_f$.</li><li>Langkah penentuan akhir: Hitung waktu potong $t_m = (L + L_a) / v_f$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi ideal diameter face mill sedikit lebih lebar dari permukaan ($\sim 1{,}2\text{ hingga }1{,}4$ kali lebar benda) dengan sedikit offset dari senter untuk menjaga ketebalan serpih masuk optimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kecepatan spindel $n$ dan laju pemakanan $v_f$; 2. Tambahkan jarak masuk dan keluar pahat ($L_a \approx D/2$) pada panjang kerja; 3. Hitung waktu potong $t_m = (L + L_a) / v_f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Face mill $D = 80\text{ mm}$ meratakan balok panjang $L = 240\text{ mm}$ pada laju $v_f = 280\text{ mm/menit}$ dengan pendekatan total $L_a = 40\text{ mm}$. Hitung waktu potong $1$ lintasan. <em>Kunci singkat:</em> $t_m = (240 + 40) / 280 = 1{,}0\text{ menit}$. <em>Latihan:</em> Berapa total waktu jika butuh $3$ lintasan kedalaman?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung waktu lintasan face milling tunggal tanpa membahas optimasi lintasan CAM trochoidal.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan titik datum nol dengan edge finder dan tramming kepala frais</em>, uraian ini membuka jalan menuju <em>Pembuatan alur pasak (keyway), kantong (pocket), dan profil langkah</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai face mill persis sama lebarnya dengan benda tepat di tengah sehingga muncul geram tipis menempel di dua tepi.</p>

  </details>

  <details>
  <summary><h3>B. Pembuatan alur pasak (keyway), kantong (pocket), dan profil langkah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghasilkan dimensi lebar alur pasak tepat tanpa merusak ukuran toleransi H9/P9.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan dimensi lebar alur pasak tepat tanpa merusak ukuran toleransi H9/P9.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembuatan alur pasak (keyway), kantong (pocket), dan profil langkah.</li><li>Alur verifikasi teknis: Temukan senter poros secara akurat menggunakan edge finder di kedua sisi; kemudian Ukur lebar alur menggunakan pin gauge atau jangka sorong presisi.</li><li>Langkah penentuan akhir: Ukur lebar alur menggunakan pin gauge atau jangka sorong presisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur pasak dibuat dengan slot drill $2$ flute seukuran atau sedikit lebih kecil dari lebar alur, lalu diselesaikan dengan lintasan samping ringan agar tidak melebar akibat lendutan pisau.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan senter poros secara akurat menggunakan edge finder di kedua sisi; 2. Lakukan pemotongan bertahap arah kedalaman (tidak langsung dalam penuh); 3. Ukur lebar alur menggunakan pin gauge atau jangka sorong presisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros diameter $40{,}0\text{ mm}$ membutuhkan alur pasak lebar $12{,}0\text{ mm}$ di tepat tengah. Jika edge finder $10\text{ mm}$ menyentuh tepi luar poros, berapa jarak geser ke senter? <em>Kunci singkat:</em> $R_{poros} + r_{tip} = 20 + 5 = 25{,}0\text{ mm}$. <em>Latihan:</em> Jika memakai edge finder $6\text{ mm}$, berapa jarak gesernya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembuatan alur pasak manual tanpa membahas broaching produksi massal.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perataan permukaan (face milling) dan perhitungan waktu potong</em> dengan penerapan di <em>Prinsip dividing head (kepala pembagi) rasio 40:1 untuk indeksing langsung</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong alur pasak penuh sedalam $4\text{ mm}$ sekaligus dengan end mill tipis sehingga pisau miring dan alur melebar.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip dividing head (kepala pembagi) rasio 40:1 untuk indeksing langsung</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung putaran engkol kepala pembagi untuk membagi keliling lingkaran sama rata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung putaran engkol kepala pembagi untuk membagi keliling lingkaran sama rata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip dividing head (kepala pembagi) rasio 40:1 untuk indeksing langsung.</li><li>Alur verifikasi teknis: Tentukan jumlah pembagian sudut/gigi yang dibutuhkan ($N$); kemudian Putar searah terus untuk menghindari kesalahan backlash.</li><li>Titik kendali utama: rumus indeksing sederhana adalah $T = 40 / N$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dividing head standar memiliki roda gigi cacing rasio $40:1$, artinya $40$ putaran penuh engkol memutar benda kerja tepat $1$ putaran ($360^\circ$); rumus indeksing sederhana adalah $T = 40 / N$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah pembagian sudut/gigi yang dibutuhkan ($N$); 2. Hitung $T = 40 / N$ dan ubah pecahan menjadi lubang pada pelat pembagi (index plate); 3. Putar searah terus untuk menghindari kesalahan backlash.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ingin membuat kepala baut segi enam ($N = 6$) pada dividing head $40:1$. Berapa putaran engkol per sisi? <em>Kunci singkat:</em> $T = 40 / 6 = 6\frac{2}{3}$ putaran (yaitu $6$ putaran penuh ditambah $12$ lubang pada piringan $18$ lubang). <em>Latihan:</em> Hitung $T$ untuk pembagian $N = 8$ sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pada indeksing sederhana dividing head tanpa membahas indeksing diferensial rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pembuatan alur pasak (keyway), kantong (pocket), dan profil langkah</em> agar siap dipakai pada analisis <em>Penggunaan rotary table untuk pembuatan busur dan pola lubang melingkar</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati satu lubang lalu memutar balik sedikit tanpa mengulangi setengah putaran penuh ke depan untuk membuang backlash.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan rotary table untuk pembuatan busur dan pola lubang melingkar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca sudut skala vernier meja putar saat memfrais slot melengkung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca sudut skala vernier meja putar saat memfrais slot melengkung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penggunaan rotary table untuk pembuatan busur dan pola lubang melingkar.</li><li>Alur verifikasi teknis: Sentrikan sumbu meja putar tepat di bawah spindel frais menggunakan dial indicator; kemudian Putar engkol meja secara perlahan dan kunci setelah mencapai sudut tujuan.</li><li>Langkah penentuan akhir: Putar engkol meja secara perlahan dan kunci setelah mencapai sudut tujuan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotary table memutar benda kerja secara vertikal atau horizontal dengan rasio cacing umumnya $90:1$ (satu putaran penuh engkol memutar meja sebesar $4^\circ$), ideal untuk slot baut melingkar dan busur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sentrikan sumbu meja putar tepat di bawah spindel frais menggunakan dial indicator; 2. Geser meja X sebesar radius lingkaran target; 3. Putar engkol meja secara perlahan dan kunci setelah mencapai sudut tujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rotary table berasio $90:1$ perlu memutar benda sejauh $30^\circ$. Berapa putaran penuh engkol yang diperlukan? <em>Kunci singkat:</em> Tiap $1$ putaran $= 4^\circ$; butuh $30 / 4 = 7{,}5$ putaran engkol. <em>Latihan:</em> Berapa putaran engkol untuk sudut $45^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas operasi rotary table manual tanpa membahas sumbu ke-4 bermotor CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Prinsip dividing head (kepala pembagi) rasio 40:1 untuk indeksing langsung</em> utuh, parameter di sini diteruskan ke <em>Pembuatan alur roda gigi lurus dasar di mesin frais</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengunci meja putar setelah mencapai sudut sehingga benda kerja berputar bebas saat gaya potong masuk.</p>

  </details>

  <details>
  <summary><h3>E. Pembuatan alur roda gigi lurus dasar di mesin frais</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami keterbatasan metode frais pembagian gigi versus proses hobbing industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keterbatasan metode frais pembagian gigi versus proses hobbing industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembuatan alur roda gigi lurus dasar di mesin frais.</li><li>Alur verifikasi teknis: Tentukan modul $m$ dan jumlah gigi $z$ roda gigi yang ditiru; kemudian Atur kedalaman potong penuh ($h = 2{,}25 m$) dan indeks per gigi.</li><li>Langkah penentuan akhir: Atur kedalaman potong penuh ($h = 2{,}25 m$) dan indeks per gigi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan roda gigi tunggal perbaikan dapat dilakukan di mesin frais menggunakan pisau involute module cutter bernomor sesuai jumlah gigi dan dividing head, meski lebih lambat dari mesin hobbing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan modul $m$ dan jumlah gigi $z$ roda gigi yang ditiru; 2. Pilih nomor pisau cutter involute sesuai rentang $z$; 3. Atur kedalaman potong penuh ($h = 2{,}25 m$) dan indeks per gigi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda gigi lurus memiliki modul $m = 2{,}0\text{ mm}$ dan $z = 20$ gigi. Hitung diameter pitch ($d = m \cdot z$) dan kedalaman alur ($h = 2{,}25 m$). <em>Kunci singkat:</em> $d = 40{,}0\text{ mm}$; $h = 4{,}5\text{ mm}$. <em>Latihan:</em> Berapa putaran engkol dividing head ($40:1$) per gigi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dasar pembuatan roda gigi perbaikan tunggal tanpa membahas analisis beban gigi AGMA.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penggunaan rotary table untuk pembuatan busur dan pola lubang melingkar</em> dan mendasari keputusan pada <em>Pemilihan jenis mesin bor: meja, tiang (column), dan radial drill</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nomor cutter involute yang salah rentang gigi sehingga profil gigi saling mengunci keras.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Mesin Bor (Drilling), Reaming, Tapping, dan Counterboring</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mesin Bor (Drilling), Reaming, Tapping, dan Counterboring melalui rangkaian materi: Pemilihan jenis mesin bor: meja, tiang (column), dan radial drill, Geometri mata bor twist drill dan pemilihan sudut puncak, Reaming untuk lubang presisi toleransi H7 dan permukaan halus, Pembuatan ulir dalam (tapping) manual dan perhitungan ukuran bor awal, Operasi countersinking, counterboring, dan spotfacing.</p>

  <details>
  <summary><h3>A. Pemilihan jenis mesin bor: meja, tiang (column), dan radial drill</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyesuaikan ukuran dan bobot benda kerja terhadap jenis mesin bor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan ukuran dan bobot benda kerja terhadap jenis mesin bor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemilihan jenis mesin bor: meja, tiang (column), dan radial drill.</li><li>Alur verifikasi teknis: Ukur ukuran maksimum benda dan jarak lubang dari tepi luar; kemudian Kunci meja dan lengan ayun kuat sebelum pemotongan.</li><li>Titik kendali utama: bor tiang untuk pekerjaan sedang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bor meja cocok untuk komponen kecil presisi; bor tiang untuk pekerjaan sedang; radial drill memiliki lengan ayun yang bergerak menuju lubang sehingga sangat praktis untuk pelat baja atau rangka besar berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ukuran maksimum benda dan jarak lubang dari tepi luar; 2. Periksa kapasitas diameter bor maksimum dan torsi spindel; 3. Kunci meja dan lengan ayun kuat sebelum pemotongan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lubang berdiameter $25\text{ mm}$ akan dibor pada rangka baja seberat $500\text{ kg}$. Mesin mana yang paling praktis? <em>Kunci singkat:</em> Radial drill agar benda berat tetap diam di meja lantai sementara kepala bor yang digeser. <em>Latihan:</em> Mengapa benda kecil tipis harus selalu dijepit ragum di meja bor?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan jenis mesin bor konvensional tanpa membahas unit bor otomatis CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pembuatan alur roda gigi lurus dasar di mesin frais</em>, uraian ini membuka jalan menuju <em>Geometri mata bor twist drill dan pemilihan sudut puncak</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memegang pelat tipis hanya dengan tangan kiri saat mata bor menembus keluar sehingga pelat terputar melukai tangan.</p>

  </details>

  <details>
  <summary><h3>B. Geometri mata bor twist drill dan pemilihan sudut puncak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih sudut puncak mata bor dan laju putaran sesuai kekerasan logam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sudut puncak mata bor dan laju putaran sesuai kekerasan logam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Geometri mata bor twist drill dan pemilihan sudut puncak.</li><li>Alur verifikasi teknis: Buat titik pusat dengan center punch lalu awali dengan center drill; kemudian Angkat mata bor berkala (pecking) untuk membuang beram.</li><li>Titik kendali utama: sudut lebih tumpul $135^\circ$ split-point dipakai untuk baja keras/stainless agar lebih kuat dan mencegah meleset (walking).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mata bor standar bersudut puncak $118^\circ$ cocok untuk baja lunak; sudut lebih tumpul $135^\circ$ split-point dipakai untuk baja keras/stainless agar lebih kuat dan mencegah meleset (walking); sudut lancip $90^\circ$ untuk kuningan/plastik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat titik pusat dengan center punch lalu awali dengan center drill; 2. Pilih $v_c$ lebih rendah dari pembubutan karena ujung pahat bekerja dalam ruang sempit; 3. Angkat mata bor berkala (pecking) untuk membuang beram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengebor baja lunak dengan mata bor HSS $D = 10\text{ mm}$ ($v_c = 25\text{ m/menit}$). Hitung kecepatan spindel $n$. <em>Kunci singkat:</em> $n = 25.000 / (\pi \times 10) \approx 796\text{ rpm}$. <em>Latihan:</em> Berapa $n$ untuk mata bor $20\text{ mm}$ pada $v_c$ sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas geometri dan parameter twist drill standar tanpa membahas gun drilling lubang sangat dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pemilihan jenis mesin bor: meja, tiang (column), dan radial drill</em> dengan penerapan di <em>Reaming untuk lubang presisi toleransi H7 dan permukaan halus</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengebor diameter $20\text{ mm}$ tanpa lubang awal (pilot hole) pada mesin bor kecil sehingga motor terhenti.</p>

  </details>

  <details>
  <summary><h3>C. Reaming untuk lubang presisi toleransi H7 dan permukaan halus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghasilkan kebulatan dan kekasaran lubang tinggi menggunakan pisau reamer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan kebulatan dan kekasaran lubang tinggi menggunakan pisau reamer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Reaming untuk lubang presisi toleransi H7 dan permukaan halus.</li><li>Alur verifikasi teknis: Bor lubang awal lebih kecil sebesar kelonggaran reaming (misal $9{,}8\text{ mm}$ untuk target $10{,}0\text{ mm}$); kemudian Tarik reamer keluar saat tetap berputar searah.</li><li>Titik kendali utama: reaming memotong lapisan tipis sisa ($0{,}2\text{–}0{,}5\text{ mm}$) pada kecepatan rendah sekitar separuh rpm bor tanpa pernah memutar mundur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bor twist jarang menghasilkan lubang tepat bulat dan presisi; reaming memotong lapisan tipis sisa ($0{,}2\text{–}0{,}5\text{ mm}$) pada kecepatan rendah sekitar separuh rpm bor tanpa pernah memutar mundur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bor lubang awal lebih kecil sebesar kelonggaran reaming (misal $9{,}8\text{ mm}$ untuk target $10{,}0\text{ mm}$); 2. Turunkan kecepatan spindel ke $\sim 50\%$ dan gunakan pelumas melimpah; 3. Tarik reamer keluar saat tetap berputar searah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Target lubang presisi $12{,}0\text{ mm}$ H7 membutuhkan reamer $12{,}00\text{ mm}$. Jika kelonggaran diameter yang disarankan $0{,}3\text{ mm}$, berapa ukuran mata bor pendahulunya? <em>Kunci singkat:</em> $12{,}0 - 0{,}3 = 11{,}7\text{ mm}$. <em>Latihan:</em> Apa akibatnya jika putaran spindel dibalik saat menarik reamer keluar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik reaming manual tanpa membahas honing silinder mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Geometri mata bor twist drill dan pemilihan sudut puncak</em> agar siap dipakai pada analisis <em>Pembuatan ulir dalam (tapping) manual dan perhitungan ukuran bor awal</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisakan kelonggaran terlalu besar ($>1\text{ mm}$) untuk reamer sehingga mata potong patah atau lubang melebar.</p>

  </details>

  <details>
  <summary><h3>D. Pembuatan ulir dalam (tapping) manual dan perhitungan ukuran bor awal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung diameter lubang tap drill dan mengendalikan pematahan serpihan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung diameter lubang tap drill dan mengendalikan pematahan serpihan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembuatan ulir dalam (tapping) manual dan perhitungan ukuran bor awal.</li><li>Alur verifikasi teknis: Hitung ukuran bor awal $D - P$ dan bor lubang tegak lurus; kemudian Putar maju setengah putaran lalu balik seperempat putaran untuk mematahkan beram.</li><li>Titik kendali utama: gunakan urutan taper, plug, dan bottoming tap secara bertahap dan putar mundur seperempat putaran untuk mematahkan serpih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ulir metrik standar, ukuran bor awal didekati dengan rumus cepat $D_{bor} = D_{nominal} - P$; gunakan urutan taper, plug, dan bottoming tap secara bertahap dan putar mundur seperempat putaran untuk mematahkan serpih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran bor awal $D - P$ dan bor lubang tegak lurus; 2. Lakukan chamfer kecil di mulut lubang agar tap mudah masuk lurus; 3. Putar maju setengah putaran lalu balik seperempat putaran untuk mematahkan beram.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ukuran mata bor awal untuk ulir dalam metrik M10x1,5 dan M12x1,75. <em>Kunci singkat:</em> M10: $10 - 1{,}5 = 8{,}5\text{ mm}$; M12: $12 - 1{,}75 = 10{,}25\text{ mm}$. <em>Latihan:</em> Hitung diameter bor awal untuk ulir halus M16x1,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tapping manual bengkel tanpa membahas roll forming tap produksi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Reaming untuk lubang presisi toleransi H7 dan permukaan halus</em> utuh, parameter di sini diteruskan ke <em>Operasi countersinking, counterboring, dan spotfacing</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa tap sampai patah di dalam lubang buntu karena tidak pernah memutar mundur untuk membuang beram.</p>

  </details>

  <details>
  <summary><h3>E. Operasi countersinking, counterboring, dan spotfacing</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membentuk dudukan rata bagi kepala baut tanam, baut L (socket head), dan ring.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk dudukan rata bagi kepala baut tanam, baut L (socket head), dan ring.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Operasi countersinking, counterboring, dan spotfacing.</li><li>Alur verifikasi teknis: Gunakan pilot pin pemandu agar lubang dudukan tetap konsentris; kemudian Periksa kedalaman memakai sampel baut asli sebelum produksi berlanjut.</li><li>Titik kendali utama: counterboring membuat rongga silinder berundak untuk baut L.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Countersinking membuat tirus $90^\circ$ (metrik) untuk baut kepala benam; counterboring membuat rongga silinder berundak untuk baut L; spotfacing hanya meratakan dudukan kasar hasil cor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pilot pin pemandu agar lubang dudukan tetap konsentris; 2. Turunkan kecepatan potong untuk mencegah getaran (chatter); 3. Periksa kedalaman memakai sampel baut asli sebelum produksi berlanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baut L M8 memiliki diameter kepala $13\text{ mm}$ dan tinggi kepala $8\text{ mm}$. Berapa dimensi counterbore minimum agar kepala baut masuk rata di bawah permukaan? <em>Kunci singkat:</em> Diameter $\sim 14\text{ mm}$ dan kedalaman $\ge 8{,}5\text{ mm}$. <em>Latihan:</em> Mengapa sudut countersink baut metrik standar adalah $90^\circ$ sedangkan inci umumnya $82^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas operasi pelengkap lubang standar tanpa membahas perancangan sambungan baut prategang.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pembuatan ulir dalam (tapping) manual dan perhitungan ukuran bor awal</em> dan mendasari keputusan pada <em>Prinsip penggerindaan datar (surface grinding) untuk presisi mikrometer</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kecepatan bor tinggi pada countersink lebar sehingga muncul pola gelombang bergerigi di permukaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Mesin Gerinda (Grinding), Sekrap, dan Gergaji Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mesin Gerinda (Grinding), Sekrap, dan Gergaji Daya melalui rangkaian materi: Prinsip penggerindaan datar (surface grinding) untuk presisi mikrometer, Pemilihan batu gerinda, ring test, dan dressing roda abrasif, Mesin sekrap (shaper) dan perannya untuk alur pasak dalam khusus, Pemotongan bahan awal: gergaji pita (horizontal bandsaw) dan power hacksaw, Penandaan benda (layout), kikir tangan, dan deburring akhir.</p>

  <details>
  <summary><h3>A. Prinsip penggerindaan datar (surface grinding) untuk presisi mikrometer</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghasilkan kerataan dan kekasaran cermin pada baja keras pasca-perlakuan panas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan kerataan dan kekasaran cermin pada baja keras pasca-perlakuan panas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Prinsip penggerindaan datar (surface grinding) untuk presisi mikrometer.</li><li>Alur verifikasi teknis: Ikat benda feromagnetik rapat di atas meja magnet (magnetic chuck); kemudian Gunakan pendingin penuh guna mencegah luka bakar termal (grinding burn).</li><li>Langkah penentuan akhir: Gunakan pendingin penuh guna mencegah luka bakar termal (grinding burn).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggerindaan memakai ribuan butir abrasif sebagai mata potong mikro untuk menyelesaikan komponen keras ($>50\text{ HRC}$) dengan kedalaman sangat kecil ($0{,}005\text{–}0{,}025\text{ mm}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ikat benda feromagnetik rapat di atas meja magnet (magnetic chuck); 2. Turunkan batu gerinda bertahap hingga menyentuh ringan (spark-out); 3. Gunakan pendingin penuh guna mencegah luka bakar termal (grinding burn).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu blok perkakas keras perlu diratakan $0{,}20\text{ mm}$ dengan kedalaman potong $0{,}02\text{ mm}$ per lintasan. Berapa jumlah lintasan yang dibutuhkan sebelum spark-out akhir? <em>Kunci singkat:</em> $0{,}20 / 0{,}02 = 10$ lintasan. <em>Latihan:</em> Apa fungsi lintasan spark-out tanpa penurunan kepala roda?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada prinsip dasar gerinda datar tanpa membahas lapping optik presisi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Operasi countersinking, counterboring, dan spotfacing</em>, uraian ini membuka jalan menuju <em>Pemilihan batu gerinda, ring test, dan dressing roda abrasif</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kedalaman potong terlalu besar sehingga permukaan baja berubah warna biru hangus dan kehilangan kekerasan.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan batu gerinda, ring test, dan dressing roda abrasif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa keretakan batu gerinda sebelum dipasang dan meremajakan ketajaman butir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keretakan batu gerinda sebelum dipasang dan meremajakan ketajaman butir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemilihan batu gerinda, ring test, dan dressing roda abrasif.</li><li>Alur verifikasi teknis: Lakukan ring test sebelum memasang roda baru; kemudian Gunakan diamond dresser untuk meratakan dan membersihkan butir yang tersumbat logam.</li><li>Langkah penentuan akhir: Gunakan diamond dresser untuk meratakan dan membersihkan butir yang tersumbat logam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ring test (mengetuk batu dengan gagang kayu ringan) mendeteksi retak internal yang tak terlihat: suara nyaring berarti sehat, suara tumpul berarti retak dan wajib dibuang. Dressing mengembalikan bentuk serta membuka butir tajam baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan ring test sebelum memasang roda baru; 2. Pastikan rpm spindel tidak melampaui rating kecepatan maksimum label roda; 3. Gunakan diamond dresser untuk meratakan dan membersihkan butir yang tersumbat logam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda gerinda berdiameter $200\text{ mm}$ memiliki batas kecepatan permukaan $30\text{ m/s}$ ($1.800\text{ m/menit}$). Berapa batas rpm maksimumnya? <em>Kunci singkat:</em> $n = 1.800.000 / (\pi \times 200) \approx 2.865\text{ rpm}$. <em>Latihan:</em> Bolehkah roda tersebut dipasang pada mesin $3.000\text{ rpm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keselamatan dan perawatan roda gerinda tanpa membahas kode kimia resin bond rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip penggerindaan datar (surface grinding) untuk presisi mikrometer</em> dengan penerapan di <em>Mesin sekrap (shaper) dan perannya untuk alur pasak dalam khusus</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suara tumpul saat ring test atau menggerinda sisi samping roda tipis sehingga roda pecah meledak.</p>

  </details>

  <details>
  <summary><h3>C. Mesin sekrap (shaper) dan perannya untuk alur pasak dalam khusus</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mekanisme langkah bolak-balik cepat balik untuk pemotongan lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mekanisme langkah bolak-balik cepat balik untuk pemotongan lurus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Mesin sekrap (shaper) dan perannya untuk alur pasak dalam khusus.</li><li>Alur verifikasi teknis: Atur panjang langkah $L_s$ sekitar $20\text{–}30\text{ mm}$ lebih panjang dari benda kerja; kemudian Naikkan kedalaman potong perlahan tiap langkah.</li><li>Langkah penentuan akhir: Naikkan kedalaman potong perlahan tiap langkah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski jarang dipakai di produksi modern, mesin sekrap sangat berguna membuat alur pasak dalam (internal keyway) di dalam roda gigi dan bos kopling menggunakan pahat tunggal tanpa mesin broach mahal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur panjang langkah $L_s$ sekitar $20\text{–}30\text{ mm}$ lebih panjang dari benda kerja; 2. Pastikan posisi clapper box terangkat bersih saat langkah balik; 3. Naikkan kedalaman potong perlahan tiap langkah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panjang benda kerja $80\text{ mm}$ dengan tambahan ruang pendekatan $25\text{ mm}$. Berapa panjang total langkah ram sekrap yang disetel? <em>Kunci singkat:</em> $80 + 25 = 105\text{ mm}$. <em>Latihan:</em> Mengapa kecepatan langkah balik sekrap dirancang lebih cepat daripada langkah potong?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi praktis sekrap perbaikan tanpa membahas analisis mekanisme quick-return kinematika.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemilihan batu gerinda, ring test, dan dressing roda abrasif</em> agar siap dipakai pada analisis <em>Pemotongan bahan awal: gergaji pita (horizontal bandsaw) dan power hacksaw</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel panjang langkah terlalu sempit sehingga pahat tidak sempat keluar bebas dari alur sebelum kembali.</p>

  </details>

  <details>
  <summary><h3>D. Pemotongan bahan awal: gergaji pita (horizontal bandsaw) dan power hacksaw</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memotong batang baja dengan kerf tipis dan sudut tegak lurus siap masuk bubut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong batang baja dengan kerf tipis dan sudut tegak lurus siap masuk bubut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemotongan bahan awal: gergaji pita (horizontal bandsaw) dan power hacksaw.</li><li>Alur verifikasi teknis: Ukur ketebalan/diameter batang dan pilih TPI bilah yang tepat; kemudian Gunakan stopper panjang bila memotong beberapa batang sama panjang.</li><li>Titik kendali utama: pilih jumlah gigi per inci (TPI) agar minimal $3$ gigi selalu menempel benda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gergaji pita memotong jauh lebih cepat dan lurus daripada gergaji tangan serta menyisakan sedikit kelonggaran facing ($1\text{–}3\text{ mm}$); pilih jumlah gigi per inci (TPI) agar minimal $3$ gigi selalu menempel benda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ketebalan/diameter batang dan pilih TPI bilah yang tepat; 2. Beri tekanan turun hidrolik sedang serta cairan pendingin; 3. Gunakan stopper panjang bila memotong beberapa batang sama panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memotong baja tebal $12\text{ mm}$ ($\sim 0{,}47\text{ inci}$), agar minimal $3$ gigi selalu menggigit, berapa minimum TPI yang dibutuhkan? <em>Kunci singkat:</em> $3 / 0{,}47 \approx 6{,}4\text{ TPI}$ (pilih bilah $8\text{–}10\text{ TPI}$). <em>Latihan:</em> Apa yang terjadi bila memotong pipa tipis $2\text{ mm}$ memakai bilah kasar $4\text{ TPI}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemotongan bahan awal bengkel tanpa membahas plasma atau waterjet cutting.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Mesin sekrap (shaper) dan perannya untuk alur pasak dalam khusus</em> utuh, parameter di sini diteruskan ke <em>Penandaan benda (layout), kikir tangan, dan deburring akhir</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong tanpa mengunci ragum kuat sehingga bilah gergaji pita terjepit patah di tengah potongan.</p>

  </details>

  <details>
  <summary><h3>E. Penandaan benda (layout), kikir tangan, dan deburring akhir</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyiapkan garis potong visual akurat dan menghapus sudut tajam sisa pemesinan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan garis potong visual akurat dan menghapus sudut tajam sisa pemesinan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penandaan benda (layout), kikir tangan, dan deburring akhir.</li><li>Alur verifikasi teknis: Olesi permukaan dengan tinta layout tipis dan biarkan kering; kemudian Haluskan seluruh tepi tajam hasil mesin sebelum masuk perakitan.</li><li>Langkah penentuan akhir: Haluskan seluruh tepi tajam hasil mesin sebelum masuk perakitan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum pengeboran atau frais manual, pengolesan tinta biru (layout dye), penggoresan (scriber) memakai height gauge, dan penitikan center punch mencegah salah posisi lubang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Olesi permukaan dengan tinta layout tipis dan biarkan kering; 2. Gores garis datum menggunakan height gauge di atas meja rata granit; 3. Haluskan seluruh tepi tajam hasil mesin sebelum masuk perakitan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu bagian butuh $3$ menit deburring manual namun dikerjakan $100$ unit, berapa jam kerja total yang diperlukan? <em>Kunci singkat:</em> $300\text{ menit} = 5{,}0\text{ jam}$. <em>Latihan:</em> Mengapa deburring wajib dilakukan sebelum pengukuran mikrometer?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keterampilan dasar finishing manual tanpa membahas proses tumbling massal.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemotongan bahan awal: gergaji pita (horizontal bandsaw) dan power hacksaw</em> dan mendasari keputusan pada <em>Pembacaan jangka sorong (caliper), mikrometer luar, dan mikrometer dalam</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tinta dan menggores garis datum memakai jangka sorong presisi sehingga rahang ukur cepat tumpul.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metrologi Bengkel dan Pengendalian Akurasi Manual</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Metrologi Bengkel dan Pengendalian Akurasi Manual melalui rangkaian materi: Pembacaan jangka sorong (caliper), mikrometer luar, dan mikrometer dalam, Penggunaan dial indicator dan dial test indicator (DTI) untuk run-out, Sistem suaian ISO: poros, lubang, clearance, dan interference fit, Pengaruh suhu termal terhadap ketelitian ukuran logam, Penanganan kesalahan backlash dan teknik pendekatan satu arah.</p>

  <details>
  <summary><h3>A. Pembacaan jangka sorong (caliper), mikrometer luar, dan mikrometer dalam</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih alat ukur dengan resolusi tepat sesuai toleransi gambar teknik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat ukur dengan resolusi tepat sesuai toleransi gambar teknik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembacaan jangka sorong (caliper), mikrometer luar, dan mikrometer dalam.</li><li>Alur verifikasi teknis: Bersihkan permukaan ukur dan anvil dari serpihan sebelum mengukur; kemudian Catat posisi nol alat setiap awal sesi kerja.</li><li>Langkah penentuan akhir: Catat posisi nol alat setiap awal sesi kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan sepuluh persen (10:1) menyarankan resolusi alat ukur sepuluh kali lebih halus dari rentang toleransi: jangka sorong ($0{,}02\text{–}0{,}05\text{ mm}$) untuk toleransi kasar, mikrometer ($0{,}01\text{–}0{,}001\text{ mm}$) untuk suaian poros/lubang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan permukaan ukur dan anvil dari serpihan sebelum mengukur; 2. Gunakan ratchet stop pada mikrometer agar tekanan jepit konsisten; 3. Catat posisi nol alat setiap awal sesi kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambar teknik meminta diameter poros $25{,}00 \pm 0{,}02\text{ mm}$ (rentang toleransi $0{,}04\text{ mm}$). Alat ukur mana yang lebih layak: jangka sorong resolusi $0{,}05\text{ mm}$ atau mikrometer $0{,}001\text{ mm}$? <em>Kunci singkat:</em> Mikrometer ($0{,}001\text{ mm}$), karena jauh di bawah sepersepuluh toleransi ($0{,}004\text{ mm}$). <em>Latihan:</em> Hitung rasio toleransi terhadap resolusi jika memakai mikrometer $0{,}01\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas alat ukur tangan bengkel tanpa membahas kalibrasi CMM otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penandaan benda (layout), kikir tangan, dan deburring akhir</em>, uraian ini membuka jalan menuju <em>Penggunaan dial indicator dan dial test indicator (DTI) untuk run-out</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan rahang jangka sorong keras-keras pada bahan lunak sehingga terbaca lebih kecil dari ukuran aktual.</p>

  </details>

  <details>
  <summary><h3>B. Penggunaan dial indicator dan dial test indicator (DTI) untuk run-out</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa keselarasan ragum, kesejajaran poros, dan konsentrisitas chuck.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keselarasan ragum, kesejajaran poros, dan konsentrisitas chuck.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penggunaan dial indicator dan dial test indicator (DTI) untuk run-out.</li><li>Alur verifikasi teknis: Pasang dudukan magnetik pada permukaan baja kokoh dan pendekkan lengan agar kaku; kemudian Putar benda kerja satu putaran penuh perlahan dan catat nilai TIR.</li><li>Titik kendali utama: sudut pemasangan probe DTI yang terlalu miring membutuhkan faktor koreksi kosinus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dial indicator mengukur penyimpangan garis lurus atau kebulatan relatif dalam satuan $0{,}01\text{ mm}$ atau $0{,}001\text{ mm}$; sudut pemasangan probe DTI yang terlalu miring membutuhkan faktor koreksi kosinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang dudukan magnetik pada permukaan baja kokoh dan pendekkan lengan agar kaku; 2. Preload jarum setengah putaran sebelum membaca; 3. Putar benda kerja satu putaran penuh perlahan dan catat nilai TIR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengukur lubang, jarum dial indicator bergerak dari $-0{,}03\text{ mm}$ ke $+0{,}05\text{ mm}$. Berapa nilai Total Indicator Reading (TIR)? <em>Kunci singkat:</em> $0{,}05 - (-0{,}03) = 0{,}08\text{ mm}$. <em>Latihan:</em> Mengapa lengan dudukan magnet yang panjang menyebabkan pembacaan tidak akurat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas inspeksi keselarasan di mesin tanpa membahas teori kesalahan metrologi ISO.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pembacaan jangka sorong (caliper), mikrometer luar, dan mikrometer dalam</em> dengan penerapan di <em>Sistem suaian ISO: poros, lubang, clearance, dan interference fit</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan probe DTI membentuk sudut tajam terhadap permukaan ukur sehingga memicu kesalahan kosinus.</p>

  </details>

  <details>
  <summary><h3>C. Sistem suaian ISO: poros, lubang, clearance, dan interference fit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami arti praktis kode toleransi seperti H7/g6 dan H7/p6 di mesin manual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arti praktis kode toleransi seperti H7/g6 dan H7/p6 di mesin manual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sistem suaian ISO: poros, lubang, clearance, dan interference fit.</li><li>Alur verifikasi teknis: Identifikasi fungsi pasangan komponen (bergerak, geser presisi, atau tekan mati); kemudian Jaga suhu benda stabil ($\sim 20^\circ\text{C}$) saat mengukur akhir.</li><li>Titik kendali utama: suaian sesak (interference fit, misal H7/p6) mengunci bantalan atau bos secara kuat menggunakan press hidrolik atau pemuaian panas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suaian longgar (clearance fit, misal H7/g6) memungkinkan poros berputar atau meluncur mudah; suaian sesak (interference fit, misal H7/p6) mengunci bantalan atau bos secara kuat menggunakan press hidrolik atau pemuaian panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi fungsi pasangan komponen (bergerak, geser presisi, atau tekan mati); 2. Ukur aktual diameter lubang lebih dulu, lalu sesuaikan target bubut poros; 3. Jaga suhu benda stabil ($\sim 20^\circ\text{C}$) saat mengukur akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lubang aktual terukur $20{,}01\text{ mm}$. Untuk suaian longgar minimum $0{,}02\text{ mm}$ dan maksimum $0{,}05\text{ mm}$, berapa rentang diameter poros yang diizinkan? <em>Kunci singkat:</em> $19{,}96\text{ mm}$ hingga $19{,}99\text{ mm}$. <em>Latihan:</em> Jika diinginkan suaian sesak $0{,}03\text{ mm}$, berapa target diameter poros?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemahaman dasar suaian tanpa menghafal seluruh tabel ISO 286.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penggunaan dial indicator dan dial test indicator (DTI) untuk run-out</em> agar siap dipakai pada analisis <em>Pengaruh suhu termal terhadap ketelitian ukuran logam</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur poros yang masih panas sehabis dibubut lalu kaget ukurannya menyusut melenceng saat dingin.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh suhu termal terhadap ketelitian ukuran logam</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperkirakan pemuaian panjang logam akibat panas pemotongan atau suhu ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan pemuaian panjang logam akibat panas pemotongan atau suhu ruang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh suhu termal terhadap ketelitian ukuran logam.</li><li>Alur verifikasi teknis: Beri jeda pendinginan sebelum melakukan potongan finishing akhir dan pengukuran; kemudian Jaga benda kerja tidak tergenggam tangan terlalu lama saat diukur.</li><li>Titik kendali utama: poros aluminium atau baja panjang yang panas akibat pembubutan kasar akan mengecil signifikan saat dingin ke suhu standar $20^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logam memuai saat panas ($\Delta L = L \cdot \alpha \cdot \Delta T$); poros aluminium atau baja panjang yang panas akibat pembubutan kasar akan mengecil signifikan saat dingin ke suhu standar $20^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri jeda pendinginan sebelum melakukan potongan finishing akhir dan pengukuran; 2. Ketahui koefisien muai linier ($\alpha$ baja $\sim 12 \times 10^{-6}/^\circ\text{C}$, aluminium $\sim 23 \times 10^{-6}/^\circ\text{C}$); 3. Jaga benda kerja tidak tergenggam tangan terlalu lama saat diukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros aluminium panjang $200\text{ mm}$ diukur pada suhu $40^\circ\text{C}$ ($\Delta T = 20^\circ\text{C}$). Berapa perkiraan penyusutan panjang saat mendingin ke $20^\circ\text{C}$? <em>Kunci singkat:</em> $200 \times 23 \times 10^{-6} \times 20 = 0{,}092\text{ mm}$. <em>Latihan:</em> Berapa penyusutan untuk poros baja pada ukuran dan suhu sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas koreksi termal praktis di bengkel tanpa membahas kompensasi termal spindel CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sistem suaian ISO: poros, lubang, clearance, dan interference fit</em> utuh, parameter di sini diteruskan ke <em>Penanganan kesalahan backlash dan teknik pendekatan satu arah</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung toleransi ketat $\pm 0{,}01\text{ mm}$ pada komponen aluminium yang masih hangat akibat gesekan pahat.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan kesalahan backlash dan teknik pendekatan satu arah</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghilangkan selisih posisi akibat celah ulir meja saat bekerja tanpa DRO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan selisih posisi akibat celah ulir meja saat bekerja tanpa DRO.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penanganan kesalahan backlash dan teknik pendekatan satu arah.</li><li>Alur verifikasi teknis: Ukur besar backlash tiap sumbu memakai dial indicator; kemudian Bila melewati angka target, putar balik minimal setengah putaran lalu maju lagi ke angka tepat.</li><li>Titik kendali utama: solusinya adalah selalu mendekati garis target dari arah yang sama (bila kelewatan, mundur penuh lalu maju kembali).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mesin manual berulir trapesium selalu memiliki jarak mati saat arah putaran roda tangan dibalik; solusinya adalah selalu mendekati garis target dari arah yang sama (bila kelewatan, mundur penuh lalu maju kembali).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur besar backlash tiap sumbu memakai dial indicator; 2. Rencanakan urutan langkah pemotongan dalam satu arah konsisten; 3. Bila melewati angka target, putar balik minimal setengah putaran lalu maju lagi ke angka tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin bubut memiliki backlash $0{,}15\text{ mm}$ di cross-slide. Operator kelebihan memutar $0{,}04\text{ mm}$ lalu memutar balik $0{,}04\text{ mm}$. Apakah posisi pahat sudah mundur $0{,}04\text{ mm}$? <em>Kunci singkat:</em> Belum; pahat belum bergerak sama sekali karena masih berada di dalam zona mati $0{,}15\text{ mm}$. <em>Latihan:</em> Berapa putaran mundur minimal sebelum kembali maju ke target?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik kompensasi manual mekanis tanpa membahas penyetelan preload mur bola CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengaruh suhu termal terhadap ketelitian ukuran logam</em> dan mendasari keputusan pada <em>Penyetelan gibs (celah lintasan meja) dan pelumasan teratur</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memutar balik sedikit skala nonius lalu langsung memotong sehingga ukuran meleset sebesar nilai backlash.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemeliharaan, Troubleshooting, dan Perawatan Mesin Manual</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemeliharaan, Troubleshooting, dan Perawatan Mesin Manual melalui rangkaian materi: Penyetelan gibs (celah lintasan meja) dan pelumasan teratur, Mengatasi getaran (chatter) saat membubut atau memfrais, Diagnosa tirus tak diinginkan saat membubut poros panjang, Perawatan cairan pendingin (coolant) dan pencegahan bau bakteri, Penilaian kesehatan pahat HSS vs karbida dan keputusan asah ulang.</p>

  <details>
  <summary><h3>A. Penyetelan gibs (celah lintasan meja) dan pelumasan teratur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga meja tetap meluncur mulus tanpa goyangan saat menerima gaya potong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga meja tetap meluncur mulus tanpa goyangan saat menerima gaya potong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyetelan gibs (celah lintasan meja) dan pelumasan teratur.</li><li>Alur verifikasi teknis: Bersihkan tatal dan sisa oli kering pada permukaan lintasan; kemudian Pompa oli lintasan (way oil) setiap awal shift.</li><li>Langkah penentuan akhir: Pompa oli lintasan (way oil) setiap awal shift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan meja (dovetail) memiliki strip pengunci tirus/baut (gibs) yang harus disetel tidak terlalu longgar (menyebabkan getar dan miring) dan tidak terlalu ketat (membuat roda tangan berat dan cepat aus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan tatal dan sisa oli kering pada permukaan lintasan; 2. Kencangkan baut gibs bertahap sembari merasakan hambatan putar roda tangan di seluruh rentang gerak; 3. Pompa oli lintasan (way oil) setiap awal shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika roda tangan terasa ringan di tengah meja namun sangat berat di kedua ujung, apa indikasi kondisi bed mesin? <em>Kunci singkat:</em> Keausan bed tidak merata (paling aus di area tengah yang paling sering dipakai). <em>Latihan:</em> Mengapa oli lintasan memiliki aditif lengket (tackifier) berbeda dari oli hidrolik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perawatan mekanis ringan operator tanpa menguraikan pengikisan ulang (scraping) bed.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penanganan kesalahan backlash dan teknik pendekatan satu arah</em>, uraian ini membuka jalan menuju <em>Mengatasi getaran (chatter) saat membubut atau memfrais</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel gibs sampai meja sangat keras diputar hanya agar tidak goyang sehingga permukaan bed cepat tergerus.</p>

  </details>

  <details>
  <summary><h3>B. Mengatasi getaran (chatter) saat membubut atau memfrais</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendiagnosis penyebab getaran resonansi dan memilih langkah koreksi cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis penyebab getaran resonansi dan memilih langkah koreksi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Mengatasi getaran (chatter) saat membubut atau memfrais.</li><li>Alur verifikasi teknis: Perpendek jarak julur pahat dan benda kerja; kemudian Turunkan kecepatan spindel atau naikkan sedikit laju pemakanan untuk keluar dari frekuensi resonansi.</li><li>Titik kendali utama: umumnya dipicu oleh benda kerja atau pahat terlalu menjulur, kekakuan jepitan rendah, atau putaran resonansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Chatter meninggalkan pola riak bergaris di permukaan benda, merusak ujung pahat, dan membisingkan ruangan; umumnya dipicu oleh benda kerja atau pahat terlalu menjulur, kekakuan jepitan rendah, atau putaran resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perpendek jarak julur pahat dan benda kerja; 2. Periksa kekencangan toolpost, ragum, dan gibs meja; 3. Turunkan kecepatan spindel atau naikkan sedikit laju pemakanan untuk keluar dari frekuensi resonansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panjang julur pahat diperpendek dari $80\text{ mm}$ menjadi $40\text{ mm}$. Berapa kali kekakuan lentur ($k \propto 1/L^3$) meningkat? <em>Kunci singkat:</em> $2^3 = 8$ kali lebih kaku sehingga getaran mereda drastis. <em>Latihan:</em> Apa risiko jika justru menurunkan laju pemakanan sangat kecil saat terjadi chatter?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas troubleshooting getaran praktis di lantai kerja tanpa membahas diagram stability lobe.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Penyetelan gibs (celah lintasan meja) dan pelumasan teratur</em> dengan penerapan di <em>Diagnosa tirus tak diinginkan saat membubut poros panjang</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan chatter berlangsung terus pada lintasan finishing sehingga permukaan menjadi bergelombang.</p>

  </details>

  <details>
  <summary><h3>C. Diagnosa tirus tak diinginkan saat membubut poros panjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan penyebab kelengkungan tailstock, lendutan benda, atau keausan bed.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyebab kelengkungan tailstock, lendutan benda, atau keausan bed.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Diagnosa tirus tak diinginkan saat membubut poros panjang.</li><li>Alur verifikasi teknis: Ukur diameter di kedua ujung poros pada jarak tetap; kemudian Ulangi pemotongan uji ringan sampai kedua ujung sama.</li><li>Titik kendali utama: lakukan koreksi dengan test bar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hasil bubutan lebih besar di dekat tailstock daripada di dekat chuck, kemungkinan besar sumbu tailstock bergeser menjauhi pahat atau terjadi lendutan poros ramping; lakukan koreksi dengan test bar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur diameter di kedua ujung poros pada jarak tetap; 2. Bila selisih konsisten, geser baut penyetel lateral tailstock setengah selisih diameter; 3. Ulangi pemotongan uji ringan sampai kedua ujung sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros sepanjang $250\text{ mm}$ terukur $D_{chuck} = 30{,}00\text{ mm}$ dan $D_{tailstock} = 30{,}10\text{ mm}$. Berapa jarak geser lateral tailstock ke arah pahat? <em>Kunci singkat:</em> Setengah selisih diameter, yaitu $0{,}05\text{ mm}$. <em>Latihan:</em> Jika $D_{tailstock} = 29{,}94\text{ mm}$, ke arah mana tailstock harus digeser?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalibrasi lurus sederhana operator tanpa membahas penyetelan level fondasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Mengatasi getaran (chatter) saat membubut atau memfrais</em> agar siap dipakai pada analisis <em>Perawatan cairan pendingin (coolant) dan pencegahan bau bakteri</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggeser tailstock sebelum memeriksa apakah ujung pahat sudah aus selama pemotongan panjang.</p>

  </details>

  <details>
  <summary><h3>D. Perawatan cairan pendingin (coolant) dan pencegahan bau bakteri</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga konsentrasi emulsi stabil agar mencegah karat mesin dan iritasi kulit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga konsentrasi emulsi stabil agar mencegah karat mesin dan iritasi kulit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perawatan cairan pendingin (coolant) dan pencegahan bau bakteri.</li><li>Alur verifikasi teknis: Periksa konsentrasi coolant mingguan dengan refraktometer (target tipikal $5\text{–}8\%$); kemudian Ganti dan cuci bak saat berbau asam.</li><li>Titik kendali utama: terlalu pekat menyebabkan iritasi kulit dan boros biaya. Pantau konsentrasi memakai refraktometer dan bersihkan minyak tramp oil mengapung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Coolant emulsi yang terlalu encer memicu karat pada bed besi cor; terlalu pekat menyebabkan iritasi kulit dan boros biaya. Pantau konsentrasi memakai refraktometer dan bersihkan minyak tramp oil mengapung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa konsentrasi coolant mingguan dengan refraktometer (target tipikal $5\text{–}8\%$); 2. Singkirkan minyak pelumas mengapung (oil skimmer) agar udara tetap masuk; 3. Ganti dan cuci bak saat berbau asam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bak pendingin $100\text{ L}$ menunjukkan konsentrasi $3\%$ padahal target $6\%$. Berapa liter konsentrat murni perlu ditambah untuk mendekati target? <em>Kunci singkat:</em> Sekitar $3\text{ L}$ konsentrat (lebih tepatnya $(6-3)/(100-6) \times 100 \approx 3{,}2\text{ L}$). <em>Latihan:</em> Mengapa air harus ditambah lebih dulu sebelum konsentrat saat mencampur baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemeliharaan cairan potong bengkel tanpa membahas sistem filtrasi terpusat pabrik besar.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Diagnosa tirus tak diinginkan saat membubut poros panjang</em> utuh, parameter di sini diteruskan ke <em>Penilaian kesehatan pahat HSS vs karbida dan keputusan asah ulang</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan konsentrat langsung di atas minyak mengapung tanpa memeriksa pembacaan refraktometer.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian kesehatan pahat HSS vs karbida dan keputusan asah ulang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali tanda keausan sisi potong dan kapan pahat wajib diganti atau diasah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda keausan sisi potong dan kapan pahat wajib diganti atau diasah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penilaian kesehatan pahat HSS vs karbida dan keputusan asah ulang.</li><li>Alur verifikasi teknis: Periksa sisi potong dan radius hidung menggunakan kaca pembesar; kemudian Putar/ganti sisi insert karbida yang sudah aus.</li><li>Titik kendali utama: mengasah tepat waktu jauh lebih hemat daripada membiarkan pahat pecah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suara makin kasar, permukaan benda memburam, gaya putar tangan membesar, atau muncul percikan api menandakan pahat tumpul; mengasah tepat waktu jauh lebih hemat daripada membiarkan pahat pecah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sisi potong dan radius hidung menggunakan kaca pembesar; 2. Asah pahat HSS perlahan di batu gerinda dengan pendinginan celup air agar tidak gosong; 3. Putar/ganti sisi insert karbida yang sudah aus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu insert karbida segitiga memiliki $3$ sisi potong (atau $6$ bila dua muka). Jika satu sisi bertahan $45\text{ menit}$ potong dan harga insert Rp 90.000, berapa biaya pahat per jam potong untuk $3$ sisi? <em>Kunci singkat:</em> Total umur $= 135\text{ menit}$ ($2{,}25\text{ jam}$); biaya $= 90.000 / 2{,}25 = \text{Rp } 40.000/\text{jam}$. <em>Latihan:</em> Berapa biaya per jam jika insert $6$ sisi berharga sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tanda praktis penggantian pahat tanpa menurunkan kurva umur pahat Taylor (Buku 74).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perawatan cairan pendingin (coolant) dan pencegahan bau bakteri</em> dan mendasari keputusan pada <em>Studi kasus 1: Perencanaan proses bubut poros bertingkat (stepped shaft)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencelupkan ujung pahat karbida panas membara langsung ke air dingin sehingga langsung retak kejut termal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi Kasus Bengkel: Poros Step dan Braket Frais</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Bengkel: Poros Step dan Braket Frais melalui rangkaian materi: Studi kasus 1: Perencanaan proses bubut poros bertingkat (stepped shaft), Studi kasus 2: Pembuatan bos perunggu (bushing) presisi dan alur oli, Studi kasus 3: Braket siku aluminium dengan lubang melingkar di mesin frais, Studi kasus 4: Estimasi waktu total pekerjaan perbaikan satu unit, Transisi dari lembar kerja manual ke pemahaman otomasi CNC.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Perencanaan proses bubut poros bertingkat (stepped shaft)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun urutan kerja efisien dari batang mentah hingga dimensi jadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja efisien dari batang mentah hingga dimensi jadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 1: Perencanaan proses bubut poros bertingkat (stepped shaft).</li><li>Alur verifikasi teknis: Potong bahan awal dengan kelonggaran $+3\text{ mm}$; kemudian Bubut kasar semua tingkat sisakan $0{,}3\text{ mm}$, baru selesaikan finishing sambil diukur mikrometer.</li><li>Langkah penentuan akhir: Bubut kasar semua tingkat sisakan $0{,}3\text{ mm}$, baru selesaikan finishing sambil diukur mikrometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Poros bertingkat dengan suaian bantalan menuntut datum ujung rapi, pembubutan kasar seimbang dari kedua ujung atau ditopang center, serta penyelesaian finishing berurutan agar konsentrisitas terjaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong bahan awal dengan kelonggaran $+3\text{ mm}$; 2. Lakukan facing kedua ujung dan bor lubang senter; 3. Bubut kasar semua tingkat sisakan $0{,}3\text{ mm}$, baru selesaikan finishing sambil diukur mikrometer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang awal $D = 45\text{ mm}$ panjang $160\text{ mm}$ memiliki ukuran jadi terpanjang $155\text{ mm}$. Berapa sisa panjang untuk facing tiap ujung? <em>Kunci singkat:</em> Total kelonggaran $5\text{ mm}$ ($2{,}5\text{ mm}$ per ujung). <em>Latihan:</em> Mengapa semua tahapan kasar diselesaikan sebelum melakukan satu pun ukuran finishing?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada lembar kerja proses bubut manual tanpa membahas simulasi CAM.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penilaian kesehatan pahat HSS vs karbida dan keputusan asah ulang</em>, uraian ini membuka jalan menuju <em>Studi kasus 2: Pembuatan bos perunggu (bushing) presisi dan alur oli</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyelesaikan diameter toleransi ketat di satu sisi sebelum melepas dan membalik benda kerja.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Pembuatan bos perunggu (bushing) presisi dan alur oli</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memadukan bubut luar, boring, dan reaming dalam satu pencekaman konsentris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan bubut luar, boring, dan reaming dalam satu pencekaman konsentris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 2: Pembuatan bos perunggu (bushing) presisi dan alur oli.</li><li>Alur verifikasi teknis: Facing ujung, bor lubang awal, dan boring/reaming lubang dalam; kemudian Potong lepas (parting-off) lalu balik dengan soft jaw untuk facing belakang.</li><li>Titik kendali utama: kerjakan keduanya dalam satu kali jepit bila memungkinkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrisitas antara diameter luar (press fit ke housing) dan lubang dalam (clearance fit ke poros) sangat krusial agar poros berputar bebas; kerjakan keduanya dalam satu kali jepit bila memungkinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Facing ujung, bor lubang awal, dan boring/reaming lubang dalam; 2. Bubut diameter luar dan chamfer tepi; 3. Potong lepas (parting-off) lalu balik dengan soft jaw untuk facing belakang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bos perunggu berdiameter dalam $20{,}00\text{ mm}$ dan luar $28{,}00\text{ mm}$ memiliki tebal dinding nominal $4{,}0\text{ mm}$. Jika konsentrisitas meleset $0{,}15\text{ mm}$, berapa selisih dinding tertipis dan tertebal? <em>Kunci singkat:</em> Tertipis $3{,}85\text{ mm}$, tertebal $4{,}15\text{ mm}$ (selisih $0{,}30\text{ mm}$). <em>Latihan:</em> Bagaimana cara meminimalkan kesalahan ini?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas urutan pemesinan bushing tunggal tanpa membahas desain tribologi pelumas hidrodinamik.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Studi kasus 1: Perencanaan proses bubut poros bertingkat (stepped shaft)</em> dengan penerapan di <em>Studi kasus 3: Braket siku aluminium dengan lubang melingkar di mesin frais</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit dinding tipis bos terlalu kencang sehingga lubang menjadi oval begitu dilepas dari rahang.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Braket siku aluminium dengan lubang melingkar di mesin frais</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan operasi face milling, pembuatan alur, dan bolt-hole circle DRO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan operasi face milling, pembuatan alur, dan bolt-hole circle DRO.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 3: Braket siku aluminium dengan lubang melingkar di mesin frais.</li><li>Alur verifikasi teknis: Frais rata $2$ sisi acuan pertama agar tegak lurus sempurna; kemudian Gunakan edge finder untuk mengeset senter lalu bor $4$ atau $6$ lubang memakai koordinat DRO.</li><li>Langkah penentuan akhir: Gunakan edge finder untuk mengeset senter lalu bor $4$ atau $6$ lubang memakai koordinat DRO.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membuat blok siku presisi dimulai dari enam sisi saling tegak lurus (squaring the stock) sehingga setiap referensi pengukuran tepi berikutnya konsisten dan bebas miring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Frais rata $2$ sisi acuan pertama agar tegak lurus sempurna; 2. Haluskan sisi lain sejajar acuan; 3. Gunakan edge finder untuk mengeset senter lalu bor $4$ atau $6$ lubang memakai koordinat DRO.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat lubang pada lingkaran diameter $PCD = 80\text{ mm}$ pada sudut $45^\circ, 135^\circ, 225^\circ, 315^\circ$. Hitung koordinat $(X, Y)$ lubang kuadran pertama. <em>Kunci singkat:</em> $R = 40\text{ mm}$; $X = Y = 40 \cos(45^\circ) \approx 28{,}28\text{ mm}$. <em>Latihan:</em> Berapa koordinat lubang ke-3 ($225^\circ$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemetaan koordinat lubang manual tanpa membahas siklus pengeboran CNC G81.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Studi kasus 2: Pembuatan bos perunggu (bushing) presisi dan alur oli</em> agar siap dipakai pada analisis <em>Studi kasus 4: Estimasi waktu total pekerjaan perbaikan satu unit</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengebor langsung ke permukaan mentah balok cor tanpa meratakan sisi datum terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Estimasi waktu total pekerjaan perbaikan satu unit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung total waktu bengkel (setel, potong, inspeksi, dan deburring) secara realistis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total waktu bengkel (setel, potong, inspeksi, dan deburring) secara realistis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 4: Estimasi waktu total pekerjaan perbaikan satu unit.</li><li>Alur verifikasi teknis: Taksir waktu baca gambar dan siapkan bahan/alat; kemudian Tambahkan kelonggaran inspeksi dan deburring sebesar $15\text{–}20\%$.</li><li>Titik kendali utama: waktu setel ragum, pencarian alat, pengukuran berulang, dan deburring mendominasi sisa jam kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bengkel konvensional, waktu pemotongan aktual sering hanya $30\text{–}40\%$ dari total waktu pekerjaan; waktu setel ragum, pencarian alat, pengukuran berulang, dan deburring mendominasi sisa jam kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir waktu baca gambar dan siapkan bahan/alat; 2. Jumlahkan waktu setel, waktu potong ($t_m$), dan waktu ganti pahat; 3. Tambahkan kelonggaran inspeksi dan deburring sebesar $15\text{–}20\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pekerjaan membutuhkan $20\text{ menit}$ setel, $30\text{ menit}$ potong, $10\text{ menit}$ ukur, dan $10\text{ menit}$ deburring. Jika tarif bengkel Rp 180.000/jam, berapa biaya jasanya? <em>Kunci singkat:</em> Total $70\text{ menit}$ ($1{,}17\text{ jam}$); biaya $= 1{,}17 \times 180.000 \approx \text{Rp } 210.000$. <em>Latihan:</em> Berapa persen porsi waktu potong murni terhadap total waktu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas taksiran waktu sederhana bengkel tanpa membahas perangkat lunak ERP estimasi biaya.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Studi kasus 3: Braket siku aluminium dengan lubang melingkar di mesin frais</em> utuh, parameter di sini diteruskan ke <em>Transisi dari lembar kerja manual ke pemahaman otomasi CNC</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penawaran harga hanya dari rumus waktu potong $t_m$ sehingga bengkel merugi pada waktu setel.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari lembar kerja manual ke pemahaman otomasi CNC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan setiap langkah manual dengan perintah dasar di mesin CNC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan setiap langkah manual dengan perintah dasar di mesin CNC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Transisi dari lembar kerja manual ke pemahaman otomasi CNC.</li><li>Alur verifikasi teknis: Petakan setiap gerakan roda tangan menjadi perpindahan koordinat $(X, Y, Z)$; kemudian Identifikasi operasi berulang mana yang siap dipindahkan ke CNC.</li><li>Langkah penentuan akhir: Identifikasi operasi berulang mana yang siap dipindahkan ke CNC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat titik nol (datum), pemilihan pahat, kecepatan spindel, arah gerak, dan offset panjang yang dipelajari di mesin manual persis sama dengan konsep G54, T01, S/F, G01, dan G43 pada mesin CNC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan setiap gerakan roda tangan menjadi perpindahan koordinat $(X, Y, Z)$; 2. Catat urutan operasi sebagai alur proses standar; 3. Identifikasi operasi berulang mana yang siap dipindahkan ke CNC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang operator menyusun tabel langkah gerak lurus dari $(0,0)$ ke $(50,0)$ lalu ke $(50,30)$, perintah CNC dasar mana yang setara? <em>Kunci singkat:</em> Gerak interpolasi linier terkendali (G01) dengan laju pemakanan (F). <em>Latihan:</em> Mengapa pemahaman backlash dan rigiditas manual tetap berguna saat memprogram CNC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjembatani mesin manual ke dasar CNC tanpa membahas pengoperasian panel kontrol FANUC rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Studi kasus 4: Estimasi waktu total pekerjaan perbaikan satu unit</em> dan mendasari keputusan pada <em>Matriks pemilihan proses bubut, frais, bor, gerinda, dan sekrap</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mesin CNC dapat memperbaiki secara otomatis kesalahan pemilihan pahat atau urutan pencekaman yang buruk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Rangkuman Kapabilitas Mesin Konvensional dan Daftar Periksa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rangkuman Kapabilitas Mesin Konvensional dan Daftar Periksa melalui rangkaian materi: Matriks pemilihan proses bubut, frais, bor, gerinda, dan sekrap, Standar kerapian dan serah terima mesin antar-operator shift, Daftar periksa kesiapan pembacaan gambar teknik sebelum memotong, Persiapan mental dan logika perhitungan menuju fisika pemotongan, Penutup buku dan evaluasi penguasaan keterampilan konvensional.</p>

  <details>
  <summary><h3>A. Matriks pemilihan proses bubut, frais, bor, gerinda, dan sekrap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan fitur geometri komponen dengan jenis mesin manual paling tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan fitur geometri komponen dengan jenis mesin manual paling tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Matriks pemilihan proses bubut, frais, bor, gerinda, dan sekrap.</li><li>Alur verifikasi teknis: Identifikasi geometri utama komponen (simetri putar vs prismatik); kemudian Tetapkan urutan mesin primer dan sekunder.</li><li>Titik kendali utama: bidang datar, kantong, dan pola lubang di frais.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Poros dan ulir silinder cocok di bubut; bidang datar, kantong, dan pola lubang di frais; lubang tunggal dan tap di bor; baja keras presisi tinggi di gerinda; alur pasak dalam tunggal di sekrap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi geometri utama komponen (simetri putar vs prismatik); 2. Periksa tingkat kekerasan dan toleransi permukaan; 3. Tetapkan urutan mesin primer dan sekunder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda gigi keras ($60\text{ HRC}$) mengalami sedikit distorsi pada lubang dalam pasca-pengerasan. Proses mana yang paling tepat untuk memulihkan presisi? <em>Kunci singkat:</em> Penggerindaan dalam (internal grinding), bukan pahat bubut HSS biasa. <em>Latihan:</em> Mesin mana yang dipilih untuk membuat alur pasak pada bos baja lunak tunggal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis pilihan mesin konvensional tanpa membahas proses non-konvensional EDM atau laser.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Transisi dari lembar kerja manual ke pemahaman otomasi CNC</em>, uraian ini membuka jalan menuju <em>Standar kerapian dan serah terima mesin antar-operator shift</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membubut baja yang sudah dikeraskan penuh memakai pahat HSS standar sehingga ujung pahat langsung lumer.</p>

  </details>

  <details>
  <summary><h3>B. Standar kerapian dan serah terima mesin antar-operator shift</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga mesin selalu bersih, terlumasi, dan siap pakai untuk pengguna berikutnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga mesin selalu bersih, terlumasi, dan siap pakai untuk pengguna berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Standar kerapian dan serah terima mesin antar-operator shift.</li><li>Alur verifikasi teknis: Matikan daya utama sebelum pembersihan akhir; kemudian Laporkan setiap bunyi aneh, kebocoran, atau pahat patah.</li><li>Langkah penentuan akhir: Laporkan setiap bunyi aneh, kebocoran, atau pahat patah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selesai bekerja, seluruh beram wajib disapu bersih dari bed dan T-slot, peralatan ukur dikembalikan ke kotak kering beroli tipis, dan kondisi tidak normal dicatat di buku log mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan daya utama sebelum pembersihan akhir; 2. Sapu beram dengan sikat dan lap lintasan dengan kain bersih lalu beri oli tipis; 3. Laporkan setiap bunyi aneh, kebocoran, atau pahat patah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembersihan akhir memakan $10\text{ menit/shift}$ namun mencegah $1$ jam pencarian alat dan pembersihan beram kering minggu depan, berapa efisiensi waktu bersihnya? <em>Kunci singkat:</em> Hemat dan memperpanjang umur lintasan meja secara signifikan. <em>Latihan:</em> Mengapa dilarang meniup beram memakai pistol udara bertekanan tinggi ke arah mesin?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin serah terima bengkel tanpa membahas audit mutu eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Matriks pemilihan proses bubut, frais, bor, gerinda, dan sekrap</em> dengan penerapan di <em>Daftar periksa kesiapan pembacaan gambar teknik sebelum memotong</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Meniup beram halus dengan udara tekan sehingga serpihan terdorong masuk ke sela bantalan dan lintasan bed.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa kesiapan pembacaan gambar teknik sebelum memotong</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan seluruh informasi kritis gambar dipahami sebelum bahan mentah disentuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan seluruh informasi kritis gambar dipahami sebelum bahan mentah disentuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Daftar periksa kesiapan pembacaan gambar teknik sebelum memotong.</li><li>Alur verifikasi teknis: Tandai seluruh dimensi kritis bertoleransi ketat dengan stabilo; kemudian Rencanakan urutan ukur dan alat ukur yang dibutuhkan.</li><li>Langkah penentuan akhir: Rencanakan urutan ukur dan alat ukur yang dibutuhkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menyalakan mesin, periksa satuan (mm vs inci), datum referensi, toleransi paling ketat, jenis material, persyaratan kekasaran permukaan ($R_a$), serta kelonggaran untuk proses lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai seluruh dimensi kritis bertoleransi ketat dengan stabilo; 2. Verifikasi ukuran bahan mentah cukup untuk seluruh ukuran dan jepitan; 3. Rencanakan urutan ukur dan alat ukur yang dibutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gambar memakai ukuran inci ($1{,}00\text{ in}$) namun operator membubut $1{,}00\text{ mm}$ atau salah konversi. Berapa nilai exact $1{,}50\text{ inci}$ dalam milimeter? <em>Kunci singkat:</em> $1{,}50 \times 25{,}4 = 38{,}1\text{ mm}$. <em>Latihan:</em> Konversikan toleransi $\pm 0{,}005\text{ inci}$ ke milimeter.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas verifikasi gambar kerja dasar tanpa membahas interpretasi simbol GD&T lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Standar kerapian dan serah terima mesin antar-operator shift</em> agar siap dipakai pada analisis <em>Persiapan mental dan logika perhitungan menuju fisika pemotongan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mulai memotong batang mahal sebelum menyadari adanya catatan 'heat treat sebelum gerinda akhir' di sudut gambar.</p>

  </details>

  <details>
  <summary><h3>D. Persiapan mental dan logika perhitungan menuju fisika pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyadari bahwa setiap keputusan parameter di mesin manual diatur oleh fisika potong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyadari bahwa setiap keputusan parameter di mesin manual diatur oleh fisika potong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persiapan mental dan logika perhitungan menuju fisika pemotongan.</li><li>Alur verifikasi teknis: Catat pasangan parameter ($v_c, f, a_p$) yang terbukti berhasil pada catatan kerja pribadi; kemudian Bandingkan pengamatan lapangan dengan teori.</li><li>Langkah penentuan akhir: Bandingkan pengamatan lapangan dengan teori.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan spindel, sudut rake pahat, pembentukan serpih, gaya tekan, panas di zona potong, dan umur pahat semuanya tunduk pada prinsip mekanika yang dianalisis secara mendalam pada Buku 74.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat pasangan parameter ($v_c, f, a_p$) yang terbukti berhasil pada catatan kerja pribadi; 2. Amati warna dan bentuk serpihan (perak, emas, biru) sebagai umpan balik suhu potong; 3. Bandingkan pengamatan lapangan dengan teori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Serpihan baja karbon keluar berwarna biru gelap disertai bunyi berat. Apa arti fisis sederhana dari warna tersebut? <em>Kunci singkat:</em> Suhu potong sangat tinggi (zona sekitar $300\text{–}350^\circ\text{C}$ atau lebih pada permukaan serpih), menandakan laju potong tinggi atau pahat mulai tumpul. <em>Latihan:</em> Sebutkan $2$ langkah cepat menurunkan suhu zona potong.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup bab ini menjembatani praktik bengkel manual menuju analisis teori di Buku 74.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Daftar periksa kesiapan pembacaan gambar teknik sebelum memotong</em> utuh, parameter di sini diteruskan ke <em>Penutup buku dan evaluasi penguasaan keterampilan konvensional</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan hafalan angka rpm tunggal tanpa memahami bagaimana material dan geometri pahat mengubah gaya potong.</p>

  </details>

  <details>
  <summary><h3>E. Penutup buku dan evaluasi penguasaan keterampilan konvensional</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum pencapaian kompetensi inti pengoperasian mesin perkakas konvensional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum pencapaian kompetensi inti pengoperasian mesin perkakas konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup buku dan evaluasi penguasaan keterampilan konvensional.</li><li>Alur verifikasi teknis: Tinjau ulang seluruh ceklis keselamatan dan pengoperasian di setiap mesin; kemudian Dokumentasikan pencapaian toleransi dan waktu siklus.</li><li>Langkah penentuan akhir: Dokumentasikan pencapaian toleransi dan waktu siklus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator yang menguasai keselamatan, bubut, frais, bor, gerinda, dan metrologi bengkel memiliki fondasi kuat baik untuk pekerjaan perbaikan presisi maupun untuk memahami fisika pemotongan dan CNC tingkat lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang seluruh ceklis keselamatan dan pengoperasian di setiap mesin; 2. Lakukan uji proyek gabungan sederhana (misal poros bertingkat + alur pasak); 3. Dokumentasikan pencapaian toleransi dan waktu siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji kompetensi proyek gabungan, target dimensi adalah $30{,}00 \pm 0{,}03\text{ mm}$ dan terukur $29{,}98\text{ mm}$ serta $30{,}01\text{ mm}$ di dua titik. Apakah komponen lulus? <em>Kunci singkat:</em> Lulus, karena keduanya berada dalam rentang $29{,}97\text{–}30{,}03\text{ mm}$. <em>Latihan:</em> Berapa ovalitas terukur dari dua pembacaan tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 73 dan mengantarkan pembaca ke Buku 74 (*Fisika Pemotongan*).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Persiapan mental dan logika perhitungan menuju fisika pemotongan</em> dan mendasari keputusan pada <em>Sudut-sudut dasar pahat potong tunggal (rake, relief, dan cutting edge)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melangkah ke proyek presisi tinggi sebelum menguasai keterampilan dasar keamanan, datum, dan pengukuran mikrometer.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pengasahan Pahat HSS dan Pengenalan Insert Karbida</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengasahan Pahat HSS dan Pengenalan Insert Karbida melalui rangkaian materi: Sudut-sudut dasar pahat potong tunggal (rake, relief, dan cutting edge), Teknik mengasah pahat bubut HSS di batu gerinda meja, Kode identifikasi ISO insert karbida (CNMG, WNMG, CCMT), Penggunaan chipbreaker untuk mencegah serpihan panjang berbahaya, Pengendalian penyimpanan dan pengelolaan stok pahat bengkel.</p>

  <details>
  <summary><h3>A. Sudut-sudut dasar pahat potong tunggal (rake, relief, dan cutting edge)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi fungsi setiap sudut pahat dalam mempermudah pelepasan serpih dan mencegah gesekan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi fungsi setiap sudut pahat dalam mempermudah pelepasan serpih dan mencegah gesekan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sudut-sudut dasar pahat potong tunggal (rake, relief, dan cutting edge).</li><li>Alur verifikasi teknis: Posisikan pahat terhadap bidang referensi gambar sudut; kemudian Pastikan sudut relief cukup ($6^\circ\text{–}12^\circ$) agar tidak menggosok.</li><li>Titik kendali utama: sudut relief/clearance mencegah sisi pahat menggosok permukaan jadi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut rake positif meringankan gaya potong dan menghasilkan serpih lancar pada bahan lunak; sudut relief/clearance mencegah sisi pahat menggosok permukaan jadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Posisikan pahat terhadap bidang referensi gambar sudut; 2. Pilih sudut rake lebih besar untuk aluminium dan lebih kecil/negatif untuk baja keras; 3. Pastikan sudut relief cukup ($6^\circ\text{–}12^\circ$) agar tidak menggosok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pahat memiliki sudut rake $\gamma = 12^\circ$ dan sudut relief $\alpha = 8^\circ$. Berapa besar sudut baji (wedge angle $\beta$) pahat tersebut? <em>Kunci singkat:</em> $\beta = 90^\circ - (12^\circ + 8^\circ) = 70^\circ$. <em>Latihan:</em> Berapa sudut baji jika rake diperkecil menjadi $5^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas geometri dasar pahat bubut manual tanpa membahas analisis gaya ortogonal (Buku 74).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penutup buku dan evaluasi penguasaan keterampilan konvensional</em>, uraian ini membuka jalan menuju <em>Teknik mengasah pahat bubut HSS di batu gerinda meja</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasah sudut relief terlalu besar sehingga ujung baji pahat menjadi terlalu tipis dan cepat sompal.</p>

  </details>

  <details>
  <summary><h3>B. Teknik mengasah pahat bubut HSS di batu gerinda meja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membentuk ulang sisi potong tajam pahat HSS dengan urutan bidang yang tepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk ulang sisi potong tajam pahat HSS dengan urutan bidang yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Teknik mengasah pahat bubut HSS di batu gerinda meja.</li><li>Alur verifikasi teknis: Gunakan kacamata pelindung dan atur celah tool rest maksimal $2\text{ mm}$; kemudian Haluskan ujung radius hidung (nose radius) memakai batu asah minyak.</li><li>Langkah penentuan akhir: Haluskan ujung radius hidung (nose radius) memakai batu asah minyak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengasahan dilakukan bertahap: relief depan, relief samping, baru bidang rake atas sambil sering mencelupkan batang ke air pendingin agar kekerasan HSS tidak hilang akibat panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kacamata pelindung dan atur celah tool rest maksimal $2\text{ mm}$; 2. Gerakkan pahat merata melintasi lebar roda agar batu tidak beralur; 3. Haluskan ujung radius hidung (nose radius) memakai batu asah minyak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Radius hidung pahat ($r_\varepsilon$) sebesar $0{,}4\text{ mm}$ dengan pemakanan $f = 0{,}16\text{ mm/put}$ menghasilkan perkiraan kekasaran teoritis $R_t \approx f^2 / (8 r_\varepsilon)$. Hitung $R_t$. <em>Kunci singkat:</em> $(0{,}16)^2 / (8 \times 0{,}4) = 0{,}0256 / 3{,}2 = 0{,}008\text{ mm} = 8\,\mu\text{m}$. <em>Latihan:</em> Berapa $R_t$ bila $f$ diturunkan ke $0{,}08\text{ mm/put}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas praktik asah manual HSS tanpa membahas gerinda CNC pahat multi-sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Sudut-sudut dasar pahat potong tunggal (rake, relief, dan cutting edge)</em> dengan penerapan di <em>Kode identifikasi ISO insert karbida (CNMG, WNMG, CCMT)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pahat HSS memerah terbakar saat mengasah sehingga kekerasan langsung turun permanen.</p>

  </details>

  <details>
  <summary><h3>C. Kode identifikasi ISO insert karbida (CNMG, WNMG, CCMT)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca bentuk, sudut bebas, ukuran, dan radius hidung pada kode insert.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca bentuk, sudut bebas, ukuran, dan radius hidung pada kode insert.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kode identifikasi ISO insert karbida (CNMG, WNMG, CCMT).</li><li>Alur verifikasi teknis: Pastikan bentuk dan sudut relief insert cocok dengan dudukan toolholder; kemudian Cocokkan grade warna ISO (P baja, M stainless, K besi cor).</li><li>Langkah penentuan akhir: Cocokkan grade warna ISO (P baja, M stainless, K besi cor).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode ISO insert seperti CNMG 120408 merangkum informasi geometri: bentuk belah ketupat $80^\circ$ (C), sudut relief $0^\circ$ (N), toleransi (M), lubang/chipbreaker (G), panjang sisi $12\text{ mm}$, tebal $4{,}76\text{ mm}$, dan radius $0{,}8\text{ mm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan bentuk dan sudut relief insert cocok dengan dudukan toolholder; 2. Pilih radius hidung kecil ($0{,}4$) untuk finishing dan besar ($0{,}8\text{–}1{,}2$) untuk kasar; 3. Cocokkan grade warna ISO (P baja, M stainless, K besi cor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Insert CCMT 09T304 memiliki angka akhir '04'. Berapa besar radius hidung pahatnya? <em>Kunci singkat:</em> $0{,}4\text{ mm}$. <em>Latihan:</em> Berapa radius hidung pada insert berkode CNMG 120412?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembacaan kode insert dasar tanpa membahas pelapisan CVD/PVD kimia lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Teknik mengasah pahat bubut HSS di batu gerinda meja</em> agar siap dipakai pada analisis <em>Penggunaan chipbreaker untuk mencegah serpihan panjang berbahaya</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang insert sudut relief $0^\circ$ (N) ke dalam toolholder yang dirancang untuk insert $7^\circ$ (C).</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan chipbreaker untuk mencegah serpihan panjang berbahaya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih pematah serpih agar tatal patah rapi pendek dan aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pematah serpih agar tatal patah rapi pendek dan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penggunaan chipbreaker untuk mencegah serpihan panjang berbahaya.</li><li>Alur verifikasi teknis: Cocokkan rentang kedalaman potong $a_p$ dan pemakanan $f$ dengan rekomendasi kotak insert; kemudian Pantau kerapian bentuk tatal secara rutin.</li><li>Titik kendali utama: alur chipbreaker menekuk serpihan kuat hingga patah menjadi koma atau potongan C pendek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja ulet sering menghasilkan serpihan pita panjang panas yang melilit chuck dan melukai tangan; alur chipbreaker menekuk serpihan kuat hingga patah menjadi koma atau potongan C pendek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan rentang kedalaman potong $a_p$ dan pemakanan $f$ dengan rekomendasi kotak insert; 2. Bila serpihan masih panjang, naikkan sedikit $f$ atau $a_p$ agar menekan chipbreaker; 3. Pantau kerapian bentuk tatal secara rutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang aman pematah serpih insert finishing tertulis $f = 0{,}10\text{–}0{,}25\text{ mm/put}$. Jika operator memakai $f = 0{,}05\text{ mm/put}$, apa gejala serpihnya? <em>Kunci singkat:</em> Serpihan tidak menekan alur chipbreaker sehingga keluar panjang seperti kawat kusut. <em>Latihan:</em> Berapa kenaikan $f$ minimum untuk masuk zona patah serpih?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi praktis pematah serpih tanpa membahas pemodelan kelengkungan serpih.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kode identifikasi ISO insert karbida (CNMG, WNMG, CCMT)</em> utuh, parameter di sini diteruskan ke <em>Pengendalian penyimpanan dan pengelolaan stok pahat bengkel</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menurunkan pemakanan sekecil mungkin saat melihat serpih panjang padahal justru memperparah kondisi.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian penyimpanan dan pengelolaan stok pahat bengkel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga pahat tetap tajam, mudah ditemukan, dan tidak rusak terbentur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga pahat tetap tajam, mudah ditemukan, dan tidak rusak terbentur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengendalian penyimpanan dan pengelolaan stok pahat bengkel.</li><li>Alur verifikasi teknis: Simpan setiap mata bor dan reamer dalam rak berlubang berlabel; kemudian Catat stok minimum ukuran paling sering dipakai.</li><li>Titik kendali utama: label nomor dan diameter mempercepat persiapan kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pisau frais, reamer, dan insert karbida sangat getas sehingga wajib disimpan dalam sekat plastik/kayu terpisah tanpa saling berbenturan; label nomor dan diameter mempercepat persiapan kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan setiap mata bor dan reamer dalam rak berlubang berlabel; 2. Pisahkan insert baru dari insert aus untuk daur ulang karbida; 3. Catat stok minimum ukuran paling sering dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengumpulan insert karbida bekas untuk dijual daur ulang menghasilkan Rp 300.000/kg. Jika bengkel mengumpulkan $5\text{ kg/tahun}$, berapa nilai pemulihannya? <em>Kunci singkat:</em> $5 \times 300.000 = \text{Rp } 1{,}5\text{ juta/tahun}$. <em>Latihan:</em> Mengapa pisau HSS yang masih utuh sebaiknya diasah ulang dibanding dibuang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penataan lemari pahat bengkel tanpa membahas sistem dispensing vending CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penggunaan chipbreaker untuk mencegah serpihan panjang berbahaya</em> dan mendasari keputusan pada <em>Pemesinan baja karbon rendah dan sedang (mild/medium carbon steel)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh end mill tajam secara acak di dalam satu laci besi sehingga tepi potong saling merusak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Karakteristik Pemesinan Berbagai Material Teknik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Karakteristik Pemesinan Berbagai Material Teknik melalui rangkaian materi: Pemesinan baja karbon rendah dan sedang (mild/medium carbon steel), Pemesinan paduan aluminium dan pencegahan penempelan tatal, Pemesinan baja tahan karat austenitik (AISI 304/316), Pemesinan besi cor kelabu (cast iron) dan pengelolaan debu grafit, Pemesinan kuningan, perunggu, dan plastik teknik (POM/nylon).</p>

  <details>
  <summary><h3>A. Pemesinan baja karbon rendah dan sedang (mild/medium carbon steel)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyesuaikan kecepatan potong dan cairan pendingin untuk baja struktural umum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan kecepatan potong dan cairan pendingin untuk baja struktural umum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan baja karbon rendah dan sedang (mild/medium carbon steel).</li><li>Alur verifikasi teknis: Pilih insert grade ISO P untuk baja karbon; kemudian Gunakan coolant emulsi guna menjaga umur pahat.</li><li>Titik kendali utama: memakai $v_c$ cukup tinggi dengan pahat tajam menekan BUE.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja karbon rendah seperti ST37 atau AISI 1020 bersifat ulet dan cenderung membentuk built-up edge (BUE) pada kecepatan rendah; memakai $v_c$ cukup tinggi dengan pahat tajam menekan BUE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih insert grade ISO P untuk baja karbon; 2. Gunakan kecepatan potong sesuai panduan agar permukaan tidak kasar; 3. Gunakan coolant emulsi guna menjaga umur pahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membubut baja AISI 1020 ($v_c = 150\text{ m/menit}$) pada diameter $30\text{ mm}$. Hitung rpm yang dibutuhkan. <em>Kunci singkat:</em> $n = 150.000 / (\pi \times 30) \approx 1.592\text{ rpm}$. <em>Latihan:</em> Berapa rpm untuk diameter $60\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas panduan pemesinan praktis baja karbon tanpa menguraikan diagram besi-karbon.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengendalian penyimpanan dan pengelolaan stok pahat bengkel</em>, uraian ini membuka jalan menuju <em>Pemesinan paduan aluminium dan pencegahan penempelan tatal</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membubut baja lunak terlalu pelan sehingga serpih menempel di ujung pahat dan merobek permukaan akhir.</p>

  </details>

  <details>
  <summary><h3>B. Pemesinan paduan aluminium dan pencegahan penempelan tatal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih pahat tajam berlapis dipoles dan kecepatan tinggi untuk aluminium.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pahat tajam berlapis dipoles dan kecepatan tinggi untuk aluminium.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan paduan aluminium dan pencegahan penempelan tatal.</li><li>Alur verifikasi teknis: Gunakan end mill $2\text{–}3$ flute tajam tanpa lapisan AlTiN (reaktif terhadap Al); kemudian Pastikan pembuangan serpih dari kantong lancar.</li><li>Titik kendali utama: gunakan sudut rake besar dan ruang flute lega.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aluminium lunak sangat mudah dipotong pada kecepatan tinggi, namun mudah menempel (galling) pada pahat tumpul atau berlapis kasar; gunakan sudut rake besar dan ruang flute lega.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan end mill $2\text{–}3$ flute tajam tanpa lapisan AlTiN (reaktif terhadap Al); 2. Jalankan putaran tinggi dengan aliran coolant atau kabut udara bersih; 3. Pastikan pembuangan serpih dari kantong lancar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aluminium dipotong pada $v_c = 240\text{ m/menit}$ memakai end mill $D = 12\text{ mm}$. Hitung rpm teoritis. <em>Kunci singkat:</em> $n = 240.000 / (\pi \times 12) \approx 6.366\text{ rpm}$. <em>Latihan:</em> Jika mesin manual maksimal $3.000\text{ rpm}$, berapa kecepatan potong aktualnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas teknik praktis pemesinan aluminium tanpa membahas metalurgi perlakuan panas T6.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pemesinan baja karbon rendah dan sedang (mild/medium carbon steel)</em> dengan penerapan di <em>Pemesinan baja tahan karat austenitik (AISI 304/316)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai end mill $6$ flute baja pada aluminium sehingga ruang serpih langsung mampet dan pisau patah.</p>

  </details>

  <details>
  <summary><h3>C. Pemesinan baja tahan karat austenitik (AISI 304/316)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi sifat pengerasan kerja (work hardening) dan panas tinggi stainless.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi sifat pengerasan kerja (work hardening) dan panas tinggi stainless.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan baja tahan karat austenitik (AISI 304/316).</li><li>Alur verifikasi teknis: Gunakan kecepatan potong lebih rendah dengan pemakanan tegas ($f$ tidak terlalu kecil); kemudian Gunakan coolant melimpah dan mesin kaku.</li><li>Titik kendali utama: jika pahat sempat menggosok tanpa memotong, permukaan mengeras mendadak dan merusak mata potong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja tahan karat menghantarkan panas buruk sehingga panas terkumpul di ujung pahat; jika pahat sempat menggosok tanpa memotong, permukaan mengeras mendadak dan merusak mata potong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kecepatan potong lebih rendah dengan pemakanan tegas ($f$ tidak terlalu kecil); 2. Jangan pernah berhenti memotong di tempat (dwell) saat spindel berputar; 3. Gunakan coolant melimpah dan mesin kaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kecepatan potong stainless AISI 304 ($v_c = 70\text{ m/menit}$) umumnya hanya separuh baja karbon. Hitung rpm untuk diameter $50\text{ mm}$. <em>Kunci singkat:</em> $n = 70.000 / (\pi \times 50) \approx 446\text{ rpm}$. <em>Latihan:</em> Mengapa menghentikan feed sejenak di dalam alur stainless membuat pemotongan berikutnya sangat sulit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perilaku bengkel stainless tanpa membahas ketahanan korosi intergranular.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemesinan paduan aluminium dan pencegahan penempelan tatal</em> agar siap dipakai pada analisis <em>Pemesinan besi cor kelabu (cast iron) dan pengelolaan debu grafit</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggosokkan pahat tumpul ringan berkali-kali pada AISI 304 sehingga terbentuk kulit keras sulit dibubut.</p>

  </details>

  <details>
  <summary><h3>D. Pemesinan besi cor kelabu (cast iron) dan pengelolaan debu grafit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan pemotongan kering yang bersih dan alat pelindung debu halus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemotongan kering yang bersih dan alat pelindung debu halus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan besi cor kelabu (cast iron) dan pengelolaan debu grafit.</li><li>Alur verifikasi teknis: Lakukan pemotongan kering memakai pahat grade ISO K; kemudian Gunakan masker debu dan pengisap lokal bila produksi intens.</li><li>Langkah penentuan akhir: Gunakan masker debu dan pengisap lokal bila produksi intens.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serpihan besi cor kelabu terputus pendek akibat kandungan grafit sehingga mudah dipotong kering tanpa cairan pendingin, namun menghasilkan debu hitam abrasif yang mengotori lintasan meja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan pemotongan kering memakai pahat grade ISO K; 2. Lindungi lintasan meja dengan penutup kain dan segera bersihkan debu pasca-kerja; 3. Gunakan masker debu dan pengisap lokal bila produksi intens.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Besi cor kelabu dipotong pada $v_c = 90\text{ m/menit}$ dengan diameter $90\text{ mm}$. Hitung rpm spindel. <em>Kunci singkat:</em> $n = 90.000 / (\pi \times 90) \approx 318\text{ rpm}$. <em>Latihan:</em> Mengapa coolant jarang dipakai pada besi cor kelabu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas praktik pemesinan besi cor tanpa membahas proses pengecoran pasir.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pemesinan baja tahan karat austenitik (AISI 304/316)</em> utuh, parameter di sini diteruskan ke <em>Pemesinan kuningan, perunggu, dan plastik teknik (POM/nylon)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur debu besi cor dengan oli coolant kental sehingga membentuk pasta amplas yang menggerus bed mesin.</p>

  </details>

  <details>
  <summary><h3>E. Pemesinan kuningan, perunggu, dan plastik teknik (POM/nylon)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatur sudut rake nol/negatif pada kuningan dan pendinginan angin pada plastik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur sudut rake nol/negatif pada kuningan dan pendinginan angin pada plastik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan kuningan, perunggu, dan plastik teknik (POM/nylon).</li><li>Alur verifikasi teknis: Kurangi sudut rake positif pahat atau bor saat memotong kuningan; kemudian Gunakan hembusan udara dingin untuk membuang serpih plastik.</li><li>Titik kendali utama: plastik teknik mudah melentur dan meleleh bila suhu tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuningan mudah ditarik (grabbing) masuk ke pahat ber-rake positif besar sehingga sering memakai sudut rake nol; plastik teknik mudah melentur dan meleleh bila suhu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangi sudut rake positif pahat atau bor saat memotong kuningan; 2. Gunakan pahat sangat tajam dengan jepitan ringan pada plastik teknik; 3. Gunakan hembusan udara dingin untuk membuang serpih plastik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batang nylon diameter $40\text{ mm}$ melentur jika ditekan keras dan memuai akibat panas. Berapa nilai koefisien muai linier plastik ($\sim 80\text{–}100 \times 10^{-6}/^\circ\text{C}$) dibanding baja ($12 \times 10^{-6}$)? <em>Kunci singkat:</em> Sekitar $7\text{ hingga }8$ kali lebih besar sehingga toleransi plastik lebih longgar. <em>Latihan:</em> Mengapa ragum tidak boleh dijepit penuh tenaga pada selongsong plastik tipis?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas panduan praktis pemesinan non-besi tanpa membahas sifat polimer termoplastik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemesinan besi cor kelabu (cast iron) dan pengelolaan debu grafit</em> dan mendasari keputusan pada <em>Menyusun urutan kerja dari gambar teknik ke lembar proses</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai mata bor tajam ber-rake tinggi tanpa modifikasi pada pelat kuningan sehingga benda terangkat memutar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perencanaan Urutan Operasi (Routing Sheet) Bengkel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Perencanaan Urutan Operasi (Routing Sheet) Bengkel melalui rangkaian materi: Menyusun urutan kerja dari gambar teknik ke lembar proses, Menghitung waktu mesin dasar untuk bubut, frais, dan bor, Penentuan kelonggaran material (stock allowance) untuk proses bertahap, Penggunaan lembar periksa inspeksi pertama (First Article Inspection), Pengarsipan catatan parameter berhasil untuk pekerjaan berulang.</p>

  <details>
  <summary><h3>A. Menyusun urutan kerja dari gambar teknik ke lembar proses</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menulis rencana operasi langkah demi langkah yang mudah diikuti operator lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis rencana operasi langkah demi langkah yang mudah diikuti operator lain.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Menyusun urutan kerja dari gambar teknik ke lembar proses.</li><li>Alur verifikasi teknis: Tentukan datum utama dan urutan mesin dari paling kasar hingga paling presisi; kemudian Cantumkan titik ukur wajib sebelum benda dilepas dari chuck.</li><li>Langkah penentuan akhir: Cantumkan titik ukur wajib sebelum benda dilepas dari chuck.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Routing sheet mencatat nomor operasi, mesin tujuan, alat cekam, pahat, parameter ($n, f, a_p$), dan alat ukur pada setiap tahap sehingga hasil konsisten tidak tergantung siapa yang mengerjakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan datum utama dan urutan mesin dari paling kasar hingga paling presisi; 2. Kelompokkan sebanyak mungkin fitur dalam satu pencekaman; 3. Cantumkan titik ukur wajib sebelum benda dilepas dari chuck.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penggabungan operasi mengurangi jumlah pencekaman dari $3$ menjadi $2$ kali dengan waktu setel $10\text{ menit/kali}$, berapa penghematan untuk batch $15$ unit? <em>Kunci singkat:</em> $15 \times 10 = 150\text{ menit}$ ($2{,}5\text{ jam}$). <em>Latihan:</em> Apa manfaat tambahan pengurangan pencekaman selain waktu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penyusunan routing sheet manual tanpa membahas sistem CAPP otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemesinan kuningan, perunggu, dan plastik teknik (POM/nylon)</em>, uraian ini membuka jalan menuju <em>Menghitung waktu mesin dasar untuk bubut, frais, dan bor</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas benda kerja dari chuck sebelum mengukur lubang presisi sehingga hampir mustahil disetel ulang konsentris.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung waktu mesin dasar untuk bubut, frais, dan bor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperkirakan durasi pemotongan murni menggunakan panjang lintasan dan laju makan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan durasi pemotongan murni menggunakan panjang lintasan dan laju makan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Menghitung waktu mesin dasar untuk bubut, frais, dan bor.</li><li>Alur verifikasi teknis: Hitung panjang lintasan total termasuk pendekatan awal dan keluar alat; kemudian Bagi panjang dengan laju lalu kalikan jumlah lintasan.</li><li>Titik kendali utama: kalikan dengan jumlah lintasan kedalaman yang dibutuhkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus umum waktu potong adalah $t_m = L_{total} / v_f$, di mana $v_f = f \cdot n$ pada bubut/bor dan $v_f = f_z \cdot z \cdot n$ pada frais; kalikan dengan jumlah lintasan kedalaman yang dibutuhkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang lintasan total termasuk pendekatan awal dan keluar alat; 2. Hitung laju pemakanan linear $v_f$ dalam $\text{mm/menit}$; 3. Bagi panjang dengan laju lalu kalikan jumlah lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengeboran lubang tembus $L = 30\text{ mm}$ dengan pendekatan $5\text{ mm}$, $n = 600\text{ rpm}$, dan $f = 0{,}15\text{ mm/put}$. Hitung waktu bor. <em>Kunci singkat:</em> $v_f = 90\text{ mm/menit}$; $t_m = 35 / 90 \approx 0{,}39\text{ menit}$ ($23{,}3\text{ detik}$). <em>Latihan:</em> Hitung waktu bila mengebor $6$ lubang identik ditambah $10\text{ detik}$ pindah posisi per lubang.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi durasi dasar manual tanpa membahas akselerasi sumbu cepat CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Menyusun urutan kerja dari gambar teknik ke lembar proses</em> dengan penerapan di <em>Penentuan kelonggaran material (stock allowance) untuk proses bertahap</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan jumlah lintasan kasar dan finishing saat mengestimasi waktu bubut poros bertingkat.</p>

  </details>

  <details>
  <summary><h3>C. Penentuan kelonggaran material (stock allowance) untuk proses bertahap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan ukuran awal bahan baku agar cukup untuk facing, kasar, dan gerinda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ukuran awal bahan baku agar cukup untuk facing, kasar, dan gerinda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan kelonggaran material (stock allowance) untuk proses bertahap.</li><li>Alur verifikasi teknis: Tambahkan $1\text{–}3\text{ mm}$ per sisi untuk facing/turning kasar; kemudian Sisakan $0{,}15\text{–}0{,}30\text{ mm}$ bila ada proses gerinda pasca-heat treat.</li><li>Titik kendali utama: terlalu banyak membuang waktu potong dan uang bahan baku.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terlalu sedikit kelonggaran berisiko permukaan cacat/miring tidak bersih; terlalu banyak membuang waktu potong dan uang bahan baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan $1\text{–}3\text{ mm}$ per sisi untuk facing/turning kasar; 2. Sisakan $0{,}2\text{–}0{,}5\text{ mm}$ untuk finishing; 3. Sisakan $0{,}15\text{–}0{,}30\text{ mm}$ bila ada proses gerinda pasca-heat treat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros jadi diameter $38{,}0\text{ mm}$ digerinda setelah dikeraskan dengan sisa $0{,}25\text{ mm}$ per sisi (radial). Berapa target diameter sebelum masuk perlakuan panas? <em>Kunci singkat:</em> $38{,}0 + 2(0{,}25) = 38{,}5\text{ mm}$. <em>Latihan:</em> Mengapa ukuran awal batang baja mentah yang dibeli paling cocok diameter $42\text{ mm}$ atau $45\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penentuan kelonggaran standar bengkel tanpa menghitung distorsi metalurgi perlakuan panas.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Menghitung waktu mesin dasar untuk bubut, frais, dan bor</em> agar siap dipakai pada analisis <em>Penggunaan lembar periksa inspeksi pertama (First Article Inspection)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membubut tepat ke ukuran akhir $38{,}00\text{ mm}$ sebelum dikirim ke perlakuan panas sehingga tak ada sisa untuk gerinda.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan lembar periksa inspeksi pertama (First Article Inspection)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi seluruh dimensi penting unit pertama sebelum lanjut memotong batch.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi seluruh dimensi penting unit pertama sebelum lanjut memotong batch.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penggunaan lembar periksa inspeksi pertama (First Article Inspection).</li><li>Alur verifikasi teknis: Ukur seluruh fitur bertoleransi ketat pada komponen ke-1; kemudian Koreksi offset bila ada deviasi sebelum memotong unit ke-2.</li><li>Langkah penentuan akhir: Koreksi offset bila ada deviasi sebelum memotong unit ke-2.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melakukan inspeksi menyeluruh pada unit pertama memastikan tidak ada salah baca gambar atau salah nol DRO yang dapat mengulang cacat yang sama pada seluruh unit batch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur seluruh fitur bertoleransi ketat pada komponen ke-1; 2. Catat nilai aktual tepat di samping nilai nominal gambar; 3. Koreksi offset bila ada deviasi sebelum memotong unit ke-2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batch berisi $20$ komponen seharga Rp 100.000/unit. Jika pemeriksaan awal $10\text{ menit}$ mencegah salah baca $1\text{ mm}$ pada semua unit, berapa kerugian yang dihindari? <em>Kunci singkat:</em> Rp 2.000.000 nilai bahan dan jam kerja diselamatkan. <em>Latihan:</em> Siapa idealnya yang menandatangani verifikasi unit pertama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas inspeksi artikel pertama sederhana tanpa membahas dokumen penuh AS9102 dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penentuan kelonggaran material (stock allowance) untuk proses bertahap</em> utuh, parameter di sini diteruskan ke <em>Pengarsipan catatan parameter berhasil untuk pekerjaan berulang</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memotong seluruh batch kecil tanpa melakukan pengukuran verifikasi menyeluruh pada benda pertama.</p>

  </details>

  <details>
  <summary><h3>E. Pengarsipan catatan parameter berhasil untuk pekerjaan berulang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membangun basis pengetahuan internal bengkel agar setup ulang jauh lebih cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun basis pengetahuan internal bengkel agar setup ulang jauh lebih cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengarsipan catatan parameter berhasil untuk pekerjaan berulang.</li><li>Alur verifikasi teknis: Beri kode folder atau map sesuai nomor gambar komponen; kemudian Perbarui catatan bila ditemukan metode lebih baik.</li><li>Langkah penentuan akhir: Perbarui catatan bila ditemukan metode lebih baik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan foto setup pencekaman, kode pahat, kecepatan spindel, dan catatan khusus tiap komponen membuat teknisi mana pun dapat memproduksi ulang pesanan lama dalam separuh waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri kode folder atau map sesuai nomor gambar komponen; 2. Simpan catatan ukuran chuck, lokasi parallel block, dan trik pencegahan getar; 3. Perbarui catatan bila ditemukan metode lebih baik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu setup pesanan ulang turun dari $40\text{ menit}$ menjadi $18\text{ menit}$ berkat foto setup tersimpan ($5$ kali order ulang/tahun). Berapa menit dihemat per tahun? <em>Kunci singkat:</em> $5 \times 22 = 110\text{ menit/tahun}$ per satu jenis part. <em>Latihan:</em> Mengapa foto posisi klem jauh lebih jelas daripada deskripsi teks panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dokumentasi praktik baik bengkel tanpa membahas sistem manajemen PLM.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penggunaan lembar periksa inspeksi pertama (First Article Inspection)</em> dan mendasari keputusan pada <em>Perhitungan tarif mesin per jam (machine hour rate)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan ingatan satu juru mesin senior tanpa catatan tertulis saat menerima pesanan ulang tahunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Ekonomi Bengkel Kecil dan Pengelolaan Pekerjaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ekonomi Bengkel Kecil dan Pengelolaan Pekerjaan melalui rangkaian materi: Perhitungan tarif mesin per jam (machine hour rate), Perbandingan biaya beli komponen standar vs buat sendiri (make or buy), Pengelolaan antrean kerja dan janji tenggat realistis, Mengukur produktivitas melalui rasio jam terpakai vs jam terjual, Keputusan peremajaan mesin tua vs perbaikan menyeluruh (rebuild).</p>

  <details>
  <summary><h3>A. Perhitungan tarif mesin per jam (machine hour rate)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung biaya operasional riil per jam untuk menentukan harga jasa yang sehat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya operasional riil per jam untuk menentukan harga jasa yang sehat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan tarif mesin per jam (machine hour rate).</li><li>Alur verifikasi teknis: Jumlahkan seluruh biaya tetap bulanan mesin dan upah operator; kemudian Tambahkan biaya variabel listrik, pahat, dan target margin.</li><li>Langkah penentuan akhir: Tambahkan biaya variabel listrik, pahat, dan target margin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tarif jam mesin mencakup biaya penyusutan alat, sewa ruang, listrik, cairan pendingin, perawatan, upah operator, serta margin keuntungan yang wajar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan seluruh biaya tetap bulanan mesin dan upah operator; 2. Bagi dengan jam produktif nyata per bulan (bukan $100\%$ jam hadir); 3. Tambahkan biaya variabel listrik, pahat, dan target margin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya tetap mesin + operator Rp 15 juta/bulan, jam produktif efektif $120\text{ jam/bulan}$, dan biaya pahat/listrik Rp 25.000/jam. Berapa biaya pokok per jam mesin? <em>Kunci singkat:</em> $(15.000.000 / 120) + 25.000 = 125.000 + 25.000 = \text{Rp } 150.000/\text{jam}$. <em>Latihan:</em> Berapa tarif jual per jam bila diinginkan margin $25\%$ di atas pokok?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur biaya bengkel praktis tanpa membahas akuntansi pajak korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengarsipan catatan parameter berhasil untuk pekerjaan berulang</em>, uraian ini membuka jalan menuju <em>Perbandingan biaya beli komponen standar vs buat sendiri (make or buy)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan tarif jasa hanya berdasarkan upah harian operator tanpa memperhitungkan biaya mesin, listrik, dan pahat.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan biaya beli komponen standar vs buat sendiri (make or buy)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memutuskan secara objektif kapan lebih murah membeli suku cadang jadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan secara objektif kapan lebih murah membeli suku cadang jadi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perbandingan biaya beli komponen standar vs buat sendiri (make or buy).</li><li>Alur verifikasi teknis: Cek harga dan ketersediaan suku cadang standar di katalog; kemudian Pertimbangkan waktu tunggu darurat bila stok luar habis.</li><li>Titik kendali utama: simpan kapasitas mesin bengkel untuk komponen kustom bernilai tambah tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Poros polos, baut standar, pasak, dan bushing katalog jauh lebih murah dibeli jadi dari pemasok massal; simpan kapasitas mesin bengkel untuk komponen kustom bernilai tambah tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek harga dan ketersediaan suku cadang standar di katalog; 2. Bandingkan dengan total biaya bahan + jam mesin + setup pembuatan sendiri; 3. Pertimbangkan waktu tunggu darurat bila stok luar habis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuat $1$ bushing sederhana sendiri butuh Rp 25.000 bahan + $0{,}5\text{ jam}$ mesin (Rp 90.000) = Rp 115.000; harga katalog Rp 40.000/pcs. Berapa penghematan jika membeli $10$ pcs? <em>Kunci singkat:</em> $10 \times (115.000 - 40.000) = \text{Rp } 750.000$. <em>Latihan:</em> Kapan tetap masuk akal membuat bushing sendiri meski lebih mahal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas analisis keputusan buat-beli sederhana tanpa membahas manajemen kontrak pemasok.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perhitungan tarif mesin per jam (machine hour rate)</em> dengan penerapan di <em>Pengelolaan antrean kerja dan janji tenggat realistis</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan jam mesin presisi mahal untuk membuat baut atau ring datar biasa yang tersedia di toko teknik.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan antrean kerja dan janji tenggat realistis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kepercayaan pelanggan dengan memperhitungkan beban kerja seluruh mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kepercayaan pelanggan dengan memperhitungkan beban kerja seluruh mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengelolaan antrean kerja dan janji tenggat realistis.</li><li>Alur verifikasi teknis: Tampilkan papan antrean sederhana per mesin (bubut, frais, gerinda); kemudian Tambahkan margin waktu tunggu $20\%$ sebelum memberi janji kirim.</li><li>Langkah penentuan akhir: Tambahkan margin waktu tunggu $20\%$ sebelum memberi janji kirim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjanjikan tanggal selesai tanpa memeriksa antrean aktif mesin dan waktu tunggu bahan baku menyebabkan keterlambatan berulang dan stres operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan papan antrean sederhana per mesin (bubut, frais, gerinda); 2. Jumlahkan total estimasi jam kerja yang sudah dipesan; 3. Tambahkan margin waktu tunggu $20\%$ sebelum memberi janji kirim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin bubut sudah terisi $14\text{ jam}$ antrean aktif untuk kapasitas $7\text{ jam/hari}$. Jika masuk order baru $5\text{ jam}$ hari ini, berapa hari kerja hingga selesai? <em>Kunci singkat:</em> Total $19\text{ jam} / 7 \approx 2{,}71 \rightarrow 3\text{ hari kerja}$. <em>Latihan:</em> Bagaimana jika bahan baku baru tiba besok pagi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penjadwalan papan visual bengkel kecil tanpa membahas ERP penjadwalan otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perbandingan biaya beli komponen standar vs buat sendiri (make or buy)</em> agar siap dipakai pada analisis <em>Mengukur produktivitas melalui rasio jam terpakai vs jam terjual</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima seluruh order mendadak dengan janji 'besok pasti jadi' tanpa mengecek antrean mesin.</p>

  </details>

  <details>
  <summary><h3>D. Mengukur produktivitas melalui rasio jam terpakai vs jam terjual</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi kehilangan waktu akibat pengerjaan ulang, tunggu alat, dan salah baca.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kehilangan waktu akibat pengerjaan ulang, tunggu alat, dan salah baca.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Mengukur produktivitas melalui rasio jam terpakai vs jam terjual.</li><li>Alur verifikasi teknis: Catat jam aktual pengerjaan per nomor order pada kartu kerja; kemudian Investigasi pekerjaan yang melampaui estimasi $>20\%$.</li><li>Langkah penentuan akhir: Investigasi pekerjaan yang melampaui estimasi $>20\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika estimasi awal $4\text{ jam}$ tetapi aktual memakan $6\text{ jam}$, selisih $2\text{ jam}$ mengungkap masalah yang harus ditinjau ulang: estimasi terlalu sempit, alat tumpul, atau metode kerja lambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jam aktual pengerjaan per nomor order pada kartu kerja; 2. Bandingkan dengan jam estimasi penawaran tiap akhir minggu; 3. Investigasi pekerjaan yang melampaui estimasi $>20\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $160\text{ jam}$ hadir operator bulan ini, tercatat $120\text{ jam}$ produktif pada order pelanggan. Berapa tingkat utilisasi jam terjualnya? <em>Kunci singkat:</em> $120 / 160 = 75\%$. <em>Latihan:</em> Jika $10\text{ jam}$ hilang karena mencari alat, berapa utilisasi baru bila masalah itu diselesaikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik efisiensi bengkel tanpa membahas sistem bonus karyawan.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengelolaan antrean kerja dan janji tenggat realistis</em> utuh, parameter di sini diteruskan ke <em>Keputusan peremajaan mesin tua vs perbaikan menyeluruh (rebuild)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mencatat jam aktual setelah pekerjaan selesai sehingga kesalahan estimasi harga terulang terus.</p>

  </details>

  <details>
  <summary><h3>E. Keputusan peremajaan mesin tua vs perbaikan menyeluruh (rebuild)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai kelayakan investasi antara memperbaiki mesin lama atau membeli unit baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan investasi antara memperbaiki mesin lama atau membeli unit baru.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keputusan peremajaan mesin tua vs perbaikan menyeluruh (rebuild).</li><li>Alur verifikasi teknis: Hitung total biaya suku cadang, jasa perbaikan, dan downtime selama perbaikan; kemudian Bandingkan dengan biaya beli mesin baru atau bekas berkualitas.</li><li>Langkah penentuan akhir: Bandingkan dengan biaya beli mesin baru atau bekas berkualitas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika biaya perbaikan besar (bantalan spindel, gearbox, ulir meja) sudah mendekati separuh harga mesin baru berfitur DRO dan akurasi terjamin, peremajaan sering kali lebih masuk akal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya suku cadang, jasa perbaikan, dan downtime selama perbaikan; 2. Perkirakan sisa umur pakai dan akurasi pasca-perbaikan; 3. Bandingkan dengan biaya beli mesin baru atau bekas berkualitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya overhaul mesin frais tua Rp 75 juta (perkiraan tahan $3$ tahun); mesin baru ber-DRO Rp 160 juta (tahan $>10$ tahun). Bandingkan biaya per tahun sederhana. <em>Kunci singkat:</em> Overhaul $\approx \text{Rp } 25\text{ juta/tahun}$; baru $\approx \text{Rp } 16\text{ juta/tahun}$ (mesin baru jauh lebih ekonomis jangka panjang). <em>Latihan:</em> Faktor non-biaya apa lagi yang menguntungkan mesin baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan biaya tahunan sederhana tanpa membahas leasing atau bunga kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Mengukur produktivitas melalui rasio jam terpakai vs jam terjual</em> dan mendasari keputusan pada <em>Desain radius dalam kantong (internal corner radii) pada frais</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menyuntikkan biaya perbaikan kecil berulang ke mesin yang bed-nya sudah aus melengkung parah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Panduan Praktik Desain Ramah Mesin Konvensional (DFM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Panduan Praktik Desain Ramah Mesin Konvensional (DFM) melalui rangkaian materi: Desain radius dalam kantong (internal corner radii) pada frais, Standarisasi ukuran lubang dan ulir mengikuti stok mata bor/tap, Memberi kelonggaran akses pahat dan ruang pelepasan ulir (undercut), Pemberian toleransi proporsional terhadap fungsi rakitan, Penyesuaian ukuran jadi terhadap stok batang dan pelat pasar.</p>

  <details>
  <summary><h3>A. Desain radius dalam kantong (internal corner radii) pada frais</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari permintaan sudut dalam siku tajam yang mustahil dibuat end mill putar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari permintaan sudut dalam siku tajam yang mustahil dibuat end mill putar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Desain radius dalam kantong (internal corner radii) pada frais.</li><li>Alur verifikasi teknis: Tentukan radius dalam sesuai ukuran end mill standar terdekat; kemudian Hindari meminta sudut siku tajam kecuali memakai relief dogbone.</li><li>Titik kendali utama: memberi radius lebih besar ($>1{,}5\,r_{min}$) memungkinkan pisau lebih kaku dan murah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pisau frais berbentuk silinder sehingga setiap kantong selalu memiliki radius sudut dalam minimal sama dengan radius pisau; memberi radius lebih besar ($>1{,}5\,r_{min}$) memungkinkan pisau lebih kaku dan murah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan radius dalam sesuai ukuran end mill standar terdekat; 2. Jaga rasio kedalaman kantong terhadap diameter pisau $\le 3\text{–}4$; 3. Hindari meminta sudut siku tajam kecuali memakai relief dogbone.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kantong sedalam $30\text{ mm}$ meminta sudut dalam $R = 1\text{ mm}$ (butuh end mill $D = 2\text{ mm}$, $L/D = 15$!). Apa perbaikan DFM yang tepat? <em>Kunci singkat:</em> Perbesar radius sudut minimal ke $R = 5\text{ mm}$ agar bisa memakai end mill $D = 10\text{ mm}$ ($L/D = 3$) yang kaku. <em>Latihan:</em> Apa fungsi relief 'dogbone' bila komponen kotak harus masuk rapat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kaidah desain kantong frais tanpa membahas proses EDM sudut tajam.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keputusan peremajaan mesin tua vs perbaikan menyeluruh (rebuild)</em>, uraian ini membuka jalan menuju <em>Standarisasi ukuran lubang dan ulir mengikuti stok mata bor/tap</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar kantong dalam dengan sudut dalam tajam $90^\circ$ sehingga biaya produksi melompat tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Standarisasi ukuran lubang dan ulir mengikuti stok mata bor/tap</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghemat biaya dan waktu ganti pahat dengan menyeragamkan dimensi fitur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghemat biaya dan waktu ganti pahat dengan menyeragamkan dimensi fitur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Standarisasi ukuran lubang dan ulir mengikuti stok mata bor/tap.</li><li>Alur verifikasi teknis: Periksa daftar ukuran baut dan lubang dalam satu rakitan; kemudian Gunakan diameter bor standar metrik bulat.</li><li>Langkah penentuan akhir: Gunakan diameter bor standar metrik bulat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai beberapa ukuran baut sama (misal semua M8) dan ukuran lubang standar katalog menghindarkan bengkel membeli reamer atau mata bor khusus berharga mahal untuk satu unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa daftar ukuran baut dan lubang dalam satu rakitan; 2. Kurangi variasi ukuran yang tak esensial; 3. Gunakan diameter bor standar metrik bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Merancang pelat dengan $4$ ukuran baut berbeda (M5, M6, M8, M10) membutuhkan $4$ bor awal, $4$ chamfer, dan $4$ tap ($12$ kali ganti alat). Jika disederhanakan menjadi M8 saja, berapa penghematan jumlah ganti alat? <em>Kunci singkat:</em> Turun menjadi $3$ alat (hemat $9$ kali ganti alat = $75\%$). <em>Latihan:</em> Kapan ukuran baut berbeda memang wajib dipertahankan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efisiensi desain lubang tanpa membahas perhitungan tegangan geser sambungan baut.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Desain radius dalam kantong (internal corner radii) pada frais</em> dengan penerapan di <em>Memberi kelonggaran akses pahat dan ruang pelepasan ulir (undercut)</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan diameter lubang non-standar (misal $10{,}37\text{ mm}$) tanpa alasan fungsional yang jelas.</p>

  </details>

  <details>
  <summary><h3>C. Memberi kelonggaran akses pahat dan ruang pelepasan ulir (undercut)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan pahat bubut atau frais mampu menjangkau fitur tanpa menabrak bahu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan pahat bubut atau frais mampu menjangkau fitur tanpa menabrak bahu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Memberi kelonggaran akses pahat dan ruang pelepasan ulir (undercut).</li><li>Alur verifikasi teknis: Tambahkan alur undercut selebar minimal $1{,}5\text{–}2{,}0\,P$ di ujung ulir; kemudian Hindari lubang berundak yang terhalang dinding tinggi.</li><li>Langkah penentuan akhir: Hindari lubang berundak yang terhalang dinding tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan ulir yang berakhir tepat di bahu vertikal membutuhkan alur bebas (thread relief groove) agar pahat berhenti aman dan mur dapat masuk rapat hingga ke dasar bahu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan alur undercut selebar minimal $1{,}5\text{–}2{,}0\,P$ di ujung ulir; 2. Periksa jarak bebas batang toolholder saat memotong sisi dalam; 3. Hindari lubang berundak yang terhalang dinding tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ulir luar M20x2,5 berakhir di bahu vertikal. Berapa lebar minimal alur bebas (thread relief) yang disarankan? <em>Kunci singkat:</em> Sekitar $1{,}5\text{–}2{,}0 \times 2{,}5 = 3{,}75\text{–}5{,}0\text{ mm}$. <em>Latihan:</em> Berapa diameter dasar alur tersebut relatif terhadap diameter minor ulir?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas akses geometris perkakas tanpa membahas standar DIN 76 rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Standarisasi ukuran lubang dan ulir mengikuti stok mata bor/tap</em> agar siap dipakai pada analisis <em>Pemberian toleransi proporsional terhadap fungsi rakitan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar ulir penuh menempel persis ke bahu tajam tanpa ruang berhenti sehingga ulir akhir cacat dan mur macet.</p>

  </details>

  <details>
  <summary><h3>D. Pemberian toleransi proporsional terhadap fungsi rakitan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari toleransi sangat ketat yang tidak dibutuhkan pada permukaan bebas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari toleransi sangat ketat yang tidak dibutuhkan pada permukaan bebas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemberian toleransi proporsional terhadap fungsi rakitan.</li><li>Alur verifikasi teknis: Berikan toleransi ketat hanya pada permukaan pasangan (suaian bantalan, pin lokasi); kemudian Diskusikan kelayakan tiap toleransi $<0{,}02\text{ mm}$ dengan teknisi.</li><li>Langkah penentuan akhir: Diskusikan kelayakan tiap toleransi $<0{,}02\text{ mm}$ dengan teknisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memperketat toleransi dari $\pm 0{,}1\text{ mm}$ menjadi $\pm 0{,}01\text{ mm}$ dapat melipatgandakan biaya pemesinan karena memerlukan tambahan operasi gerinda, kontrol suhu, dan inspeksi berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan toleransi ketat hanya pada permukaan pasangan (suaian bantalan, pin lokasi); 2. Gunakan toleransi umum standar (misal ISO 2768-m) untuk panjang dan tepi luar bebas; 3. Diskusikan kelayakan tiap toleransi $<0{,}02\text{ mm}$ dengan teknisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah braket memiliki $12$ dimensi, tetapi hanya $2$ lubang bantalan yang menuntut $\pm 0{,}01\text{ mm}$. Jika perancang memasang $\pm 0{,}01\text{ mm}$ di semua dimensi, berapa persen dimensi yang sebenarnya berlebihan (over-toleranced)? <em>Kunci singkat:</em> $10 / 12 \approx 83{,}3\%$. <em>Latihan:</em> Apa risiko langsungnya terhadap harga penawaran bengkel?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip kewajaran toleransi DFM tanpa membahas stack-up toleransi statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Memberi kelonggaran akses pahat dan ruang pelepasan ulir (undercut)</em> utuh, parameter di sini diteruskan ke <em>Penyesuaian ukuran jadi terhadap stok batang dan pelat pasar</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin blok toleransi ketat seragam untuk seluruh permukaan luar yang hanya berhadapan dengan udara.</p>

  </details>

  <details>
  <summary><h3>E. Penyesuaian ukuran jadi terhadap stok batang dan pelat pasar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari pemborosan waktu bubut atau frais akibat sedikit selisih ukuran stok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pemborosan waktu bubut atau frais akibat sedikit selisih ukuran stok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penyesuaian ukuran jadi terhadap stok batang dan pelat pasar.</li><li>Alur verifikasi teknis: Cek katalog ukuran standar stok baja/aluminium lokal; kemudian Pertahankan ukuran stok apa adanya untuk permukaan yang tak kritis.</li><li>Titik kendali utama: merancang menjadi $18\text{ mm}$ memungkinkan perataan bersih dari stok $20\text{ mm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Merancang tebal pelat jadi tepat $20\text{ mm}$ ketika stok pasar adalah $20\text{ mm}$ tak memberi ruang untuk perataan (facing); merancang menjadi $18\text{ mm}$ memungkinkan perataan bersih dari stok $20\text{ mm}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek katalog ukuran standar stok baja/aluminium lokal; 2. Kurangi $1\text{–}2\text{ mm}$ dari dimensi standar bila permukaan harus dimesin bersih; 3. Pertahankan ukuran stok apa adanya untuk permukaan yang tak kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stok batang aluminium tersedia diameter $25\text{ mm}$, $30\text{ mm}$, dan $40\text{ mm}$. Jika desain meminta poros diameter $30{,}5\text{ mm}$, ukuran stok mana yang terpaksa dibeli? <em>Kunci singkat:</em> Stok $40\text{ mm}$ (harus membubut habis $9{,}5\text{ mm}$ diameter menjadi beram!). <em>Latihan:</em> Jika ukuran diubah ke $28\text{ mm}$, berapa penghematan massa bahan per meter panjang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keselarasan ukuran terhadap katalog bahan tanpa membahas prosedur pengadaan stok.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemberian toleransi proporsional terhadap fungsi rakitan</em> dan mendasari keputusan pada <em>Protokol kerja standar harian dari baca gambar hingga produk lolos</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain diameter poros $0{,}2\text{ mm}$ di atas ukuran standar batang sehingga hampir separuh bahan terbuang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Integrasi Mesin Manual dan Penutup Buku</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Daftar Periksa Integrasi Mesin Manual dan Penutup Buku melalui rangkaian materi: Protokol kerja standar harian dari baca gambar hingga produk lolos, Evaluasi mandiri keterampilan operator lintas 5 mesin inti, Daftar periksa kesiapan perawatan preventif bulanan bengkel, Panduan singkat troubleshooting gabungan saat ukuran meleset, Penutup Buku 73 dan jembatan menuju analisis Fisika Pemotongan, Penentuan prioritas peningkatan kompetensi bengkel dari manual ke CAM.</p>

  <details>
  <summary><h3>A. Protokol kerja standar harian dari baca gambar hingga produk lolos</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan seluruh tahapan kerja bengkel ke dalam satu daftar periksa ringkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh tahapan kerja bengkel ke dalam satu daftar periksa ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Protokol kerja standar harian dari baca gambar hingga produk lolos.</li><li>Alur verifikasi teknis: Tempelkan daftar periksa singkat di dekat kotak alat tiap mesin; kemudian Evaluasi kekurangan bila ada komponen gagal toleransi.</li><li>Langkah penentuan akhir: Evaluasi kekurangan bila ada komponen gagal toleransi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan disiplin mencakup: tinjau gambar, cek stok, inspeksi mesin & K3, pilih pencekam & pahat, atur datum/parameter, lakukan uji potong awal, ukur produk akhir, deburring, dan bersihkan mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempelkan daftar periksa singkat di dekat kotak alat tiap mesin; 2. Centang setiap langkah kunci terutama sebelum menyalakan spindel; 3. Evaluasi kekurangan bila ada komponen gagal toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10$ langkah protokol harian, melewatkan langkah mana yang paling sering memicu kecelakaan fisik fatal? <em>Kunci singkat:</em> Pemeriksaan cabut kunci chuck, K3 pakaian/sarung tangan, dan penguncian benda kerja. <em>Latihan:</em> Langkah mana yang paling sering memicu scrap berulang pada batch?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum protokol operasional terpadu lintas Bab 1 hingga Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penyesuaian ukuran jadi terhadap stok batang dan pelat pasar</em>, uraian ini membuka jalan menuju <em>Evaluasi mandiri keterampilan operator lintas 5 mesin inti</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan datum dan uji potong pertama demi merasa cepat selesai.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi mandiri keterampilan operator lintas 5 mesin inti</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur tingkat kesiapan praktisi di bubut, frais, bor, gerinda, dan metrologi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur tingkat kesiapan praktisi di bubut, frais, bor, gerinda, dan metrologi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Evaluasi mandiri keterampilan operator lintas 5 mesin inti.</li><li>Alur verifikasi teknis: Nilai keterampilan pada lima kategori mesin inti plus K3 dan ukur; kemudian Uji langsung lewat komponen contoh bertoleransi nyata.</li><li>Langkah penentuan akhir: Uji langsung lewat komponen contoh bertoleransi nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keterampilan empat tingkat (pengenalan, dengan pengawasan, mandiri, pengajar) membantu bengkel merencanakan pelatihan silang dan menjaga mutu konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai keterampilan pada lima kategori mesin inti plus K3 dan ukur; 2. Tandai area yang membutuhkan jam praktik tambahan; 3. Uji langsung lewat komponen contoh bertoleransi nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang operator menguasai $4$ dari $5$ area inti secara mandiri ($80\%$). Jika ditargetkan $100\%$ dalam $1$ bulan, berapa jam praktik fokus disarankan untuk $1$ mesin terakhir (misal gerinda datar)? <em>Kunci singkat:</em> Sekitar $10\text{–}20\text{ jam}$ praktik terbimbing dengan benda uji nyata. <em>Latihan:</em> Mengapa kemampuan baca mikrometer wajib dikuasai di semua tingkat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemetaan kompetensi bengkel tanpa membahas standar sertifikasi resmi profesi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Protokol kerja standar harian dari baca gambar hingga produk lolos</em> dengan penerapan di <em>Daftar periksa kesiapan perawatan preventif bulanan bengkel</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan operator pemula menjalankan mesin gerinda batu besar tanpa pengawasan langsung instruktur.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa kesiapan perawatan preventif bulanan bengkel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan pemeliharaan gibs, oli, coolant, dan kalibrasi alat ukur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan pemeliharaan gibs, oli, coolant, dan kalibrasi alat ukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Daftar periksa kesiapan perawatan preventif bulanan bengkel.</li><li>Alur verifikasi teknis: Periksa kondisi oli gearbox dan bersihkan saringan pompa coolant; kemudian Verifikasi titik nol mikrometer dan dial indicator memakai gauge block.</li><li>Langkah penentuan akhir: Verifikasi titik nol mikrometer dan dial indicator memakai gauge block.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal singkat bulanan menjaga mesin manual tua tetap mampu menghasilkan presisi $\pm 0{,}02\text{ mm}$ selama puluhan tahun pemakaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi oli gearbox dan bersihkan saringan pompa coolant; 2. Cek kelurusan tailstock, tramming frais, dan gibs meja; 3. Verifikasi titik nol mikrometer dan dial indicator memakai gauge block.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu set bengkel memiliki $4$ mesin; jika inspeksi bulanan memakan $1\text{ jam/mesin}$, berapa jam pemeliharaan terencana per tahun? <em>Kunci singkat:</em> $4 \times 1 \times 12 = 48\text{ jam/tahun}$. <em>Latihan:</em> Mengapa kalibrasi alat ukur wajib dilakukan dengan gauge block standar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ceklis perawatan berkala bengkel kecil tanpa membahas TPM lini otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi mandiri keterampilan operator lintas 5 mesin inti</em> agar siap dipakai pada analisis <em>Panduan singkat troubleshooting gabungan saat ukuran meleset</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunda penggantian coolant busuk dan pengencangan gibs hingga mesin mulai menghasilkan produk cacat.</p>

  </details>

  <details>
  <summary><h3>D. Panduan singkat troubleshooting gabungan saat ukuran meleset</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun alur diagnosis cepat dari alat ukur hingga kekakuan mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur diagnosis cepat dari alat ukur hingga kekakuan mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Panduan singkat troubleshooting gabungan saat ukuran meleset.</li><li>Alur verifikasi teknis: Uji ulang nol mikrometer sebelum menyalahkan mesin; kemudian Periksa tanda keausan atau pergeseran pahat pada toolpost.</li><li>Langkah penentuan akhir: Periksa tanda keausan atau pergeseran pahat pada toolpost.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika ukuran tiba-tiba meleset, periksa secara berurutan: apakah alat ukur nol dan bersih, apakah benda panas, apakah pahat aus, apakah pencekam bergeser, dan apakah backlash meja terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji ulang nol mikrometer sebelum menyalahkan mesin; 2. Cek suhu benda kerja dan kebersihan permukaan kontak; 3. Periksa tanda keausan atau pergeseran pahat pada toolpost.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator mendapati diameter poros selalu $0{,}05\text{ mm}$ terlalu besar di semua titik, padahal sebelumnya tepat. Jika mikrometer dicek ke nol menunjukkan $+0{,}05\text{ mm}$, apa akar masalahnya? <em>Kunci singkat:</em> Kesalahan nol alat ukur (zero error) sebesar $+0{,}05\text{ mm}$, bukan kesalahan mesin. <em>Latihan:</em> Apa risiko jika operator langsung memotong tambahan $0{,}05\text{ mm}$ sebelum memeriksa mikrometer?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis diagnosis cepat tanpa menguraikan teori metrologi statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Daftar periksa kesiapan perawatan preventif bulanan bengkel</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 73 dan jembatan menuju analisis Fisika Pemotongan</em>. <em>Sumber:</em> Kalpakjian, S., &amp; Schmid, S. R. (2023). <em>Manufacturing Engineering and Technology</em> (8th ed., SI Units). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar headstock atau mengubah setelan mesin sebelum mengecek kebersihan dan nol alat ukur.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 73 dan jembatan menuju analisis Fisika Pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum posisi mesin konvensional dan mengantarkan pembaca ke Buku 74.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum posisi mesin konvensional dan mengantarkan pembaca ke Buku 74.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup Buku 73 dan jembatan menuju analisis Fisika Pemotongan.</li><li>Alur verifikasi teknis: Refleksikan keterkaitan antara rasa mekanis di roda tangan dan rumus gaya potong; kemudian Lanjutkan ke studi analisis pemotongan ortogonal.</li><li>Langkah penentuan akhir: Lanjutkan ke studi analisis pemotongan ortogonal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memahami cara kerja, setup, dan keterbatasan mesin konvensional, langkah berikutnya adalah menyelami fisika di ujung pahat (geometri sudut, gaya potong, daya, suhu, dan umur pahat) di Buku 74.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksikan keterkaitan antara rasa mekanis di roda tangan dan rumus gaya potong; 2. Bawa daftar parameter teruji bengkel sebagai pembanding data teoritis; 3. Lanjutkan ke studi analisis pemotongan ortogonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada buku ini telah dipelajari bubut, frais, bor, dan gerinda. Jika daya mesin bubut dibatasi $3\text{ kW}$, besaran fisis apa yang membatasi kedalaman potong maksimum? <em>Kunci singkat:</em> Perkalian gaya potong utama ($F_c$) dengan kecepatan potong ($v_c$), yang akan dihitung eksak di Buku 74. <em>Latihan:</em> Sebutkan $2$ manfaat mengetahui gaya potong saat merancang pencekaman manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 73 dan membuka jalan menuju Buku 74 (*Fisika Pemotongan*).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Panduan singkat troubleshooting gabungan saat ukuran meleset</em> dan mendasari keputusan pada <em>Penentuan prioritas peningkatan kompetensi bengkel dari manual ke CAM</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas daya motor spindel saat memperbesar kedalaman potong pada mesin tua.</p>

  </details>

  <details>
  <summary><h3>F. Penentuan prioritas peningkatan kompetensi bengkel dari manual ke CAM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun rencana transisi bertahap bagi operator menuju mesin CNC tanpa kehilangan insting manual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana transisi bertahap bagi operator menuju mesin CNC tanpa kehilangan insting manual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan prioritas peningkatan kompetensi bengkel dari manual ke CAM.</li><li>Alur verifikasi teknis: Kuasai seluruh operasi dasar manual dan metrologi mikrometer; kemudian Latih simulasi lintasan pahat sebelum mencoba pada benda logam nyata.</li><li>Langkah penentuan akhir: Latih simulasi lintasan pahat sebelum mencoba pada benda logam nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator yang kuat di bubut/frais manual jauh lebih cepat menguasai CAM dan mesin CNC karena sudah memahami makna datum, kekakuan jepitan, serta respon fisik beban potong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuasai seluruh operasi dasar manual dan metrologi mikrometer; 2. Pelajari pembacaan kode G dan M sederhana untuk gerak linier/busur; 3. Latih simulasi lintasan pahat sebelum mencoba pada benda logam nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bengkel menganggarkan $40\text{ jam}$ pelatihan untuk $4$ operator ($10\text{ jam}$ manual lanjut dan $30\text{ jam}$ dasar CNC). Berapa total jam pelatihan bengkel? <em>Kunci singkat:</em> $4 \times 40 = 160\text{ jam-orang}$. <em>Latihan:</em> Keterampilan manual apa yang paling membantu mencegah tabrakan (crash) saat setup CNC pertama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 73 dan membuka transisi kompetensi menuju Fisika Pemotongan (Buku 74) dan CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 73 dan jembatan menuju analisis Fisika Pemotongan</em> ke tahap perancangan akhir. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat ke pemrograman CNC kompleks sebelum mampu memverifikasi datum dan toleransi secara manual.</p>

  </details>

</details>
