<h1>Motor Listrik untuk Mesin: AC, BLDC, Servo, dan Stepper</h1>

<h2>Daftar Bab Buku 45</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memandu perancang mesin dan teknisi otomasi memahami pemilihan, perhitungan inersia, penggerak daya, pengkabelan, efisiensi, hingga commissioning motor AC induksi, DC sikat, BLDC, stepper, dan servo. Fokus pembahasan adalah aplikasi penggerak mesin industri berbasis standar IEC 60034-1 serta literatur penggerak baku; topik motor linear tubular, solenoid, dan rem magnetik dibahas pada Buku 46.</p>

<p><strong>Rujukan Utama:</strong> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>); Hughes &amp; Drury (2019), <em>Electric Motors and Drives</em> (5th ed., Newnes); Kenjo &amp; Sugawara (1994), <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed., Oxford University Press); Bolton (2019), <em>Mechatronics</em> (7th ed., Pearson).</p>

<details>
<summary><h2>Bab 1: Peta motor listrik dalam sistem mekatronika</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peta motor listrik dalam sistem mekatronika secara runtut melalui: Konversi energi elektromagnetik dan hukum Lorentz, Klasifikasi motor AC, DC sikat, BLDC, servo, dan stepper, Torsi, kecepatan sudut, daya mekanik, dan efisiensi, Kurva torsi-kecepatan dan batas kerja empat kuadran, Duty cycle S1–S9 menurut IEC 60034-1. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Konversi energi elektromagnetik dan hukum Lorentz</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau konversi energi elektromagnetik dan hukum lorentz dalam konteks peta motor listrik dalam sistem mekatronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip konversi daya listrik ke torsi mekanik melalui interaksi arus dan medan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai konversi energi elektromagnetik dan hukum lorentz.</li><li>Verifikasi teknis: hitung gaya tangensial $F = B I l \sin\theta$.</li><li>Pencegahan kekeliruan: mengabaikan sudut $\theta$ antara arah arus dan medan magnet sehingga torsi dihitung terlalu besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya Lorentz $F$ (N) pada konduktor berarus $I$ (A) sepanjang $l$ (m) di dalam kerapatan fluks $B$ (T).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya tangensial $F = B I l \sin\theta$; 2. Kalikan dengan lengan rotor $r$ untuk torsi $T = F r$; 3. Evaluasi daya mekanik $P_m = T \omega$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konduktor sepanjang $l=0{,}25$ m dialiri $I=12$ A tegak lurus medan $B=0{,}8$ T pada jari-jari rotor $r=0{,}06$ m. Hitung gaya dan torsi satu konduktor. <em>Kunci singkat:</em> $F=2{,}4$ N; $T=0{,}144$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan elemen hingga (FEA) distribusi fluks stator-rotor.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Klasifikasi motor AC, DC sikat, BLDC, servo, dan stepper</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sudut $\theta$ antara arah arus dan medan magnet sehingga torsi dihitung terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Klasifikasi motor AC, DC sikat, BLDC, servo, dan stepper</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau klasifikasi motor ac, dc sikat, bldc, servo, dan stepper dalam konteks peta motor listrik dalam sistem mekatronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lima keluarga motor penggerak mesin berdasarkan konstruksi, komutasi, dan pola beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai klasifikasi motor ac, dc sikat, bldc, servo, dan stepper.</li><li>Verifikasi teknis: petakan kebutuhan torsi-kecepatan kontinu dan puncak.</li><li>Pencegahan kekeliruan: memilih motor DC sikat untuk lingkungan eksplosif atau ruang bersih tanpa memperhitungkan percikan komutator.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi mekanik (sikat-komutator) versus komutasi elektronik (inverter tiga fasa) serta operasi loop terbuka dan tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan kebutuhan torsi-kecepatan kontinu dan puncak; 2. Cocokkan toleransi perawatan sikat dan debu karbon; 3. Tentukan perlu tidaknya sensor posisi rotor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin pengemas ruang bersih membutuhkan 4.000 rpm tanpa debu karbon dan posisi berhenti $\pm 0{,}1^\circ$. Pilih arsitektur motor yang sesuai. <em>Kunci singkat:</em> Motor servo/BLDC (komutasi elektronik, bebas sikat, loop tertutup).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas motor linear tubular atau motor reluktansi tersakelar (SRM).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi energi elektromagnetik dan hukum Lorentz</em>, subbab ini menjadi fondasi langsung untuk <em>Torsi, kecepatan sudut, daya mekanik, dan efisiensi</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih motor DC sikat untuk lingkungan eksplosif atau ruang bersih tanpa memperhitungkan percikan komutator.</p>

  </details>

  <details>
  <summary><h3>C. Torsi, kecepatan sudut, daya mekanik, dan efisiensi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau torsi, kecepatan sudut, daya mekanik, dan efisiensi dalam konteks peta motor listrik dalam sistem mekatronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi besaran daya mekanik, torsi, serta putaran dalam satuan SI secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai torsi, kecepatan sudut, daya mekanik, dan efisiensi.</li><li>Verifikasi teknis: ubah rpm ke rad/s memakai $\omega = 2\pi n/60$.</li><li>Pencegahan kekeliruan: mencampur satuan kW dengan N·m tanpa mengalikan faktor $1.000$ sehingga torsi meleset tiga orde.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya mekanik $P_m$ (W), torsi $T$ (N·m), kecepatan sudut $\omega = 2\pi n/60$ (rad/s), efisiensi $\eta = P_m/P_e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah rpm ke rad/s memakai $\omega = 2\pi n/60$; 2. Hitung torsi $T = P_m/\omega$ atau $T \approx 9{,}55\,P_m/n$; 3. Tentukan daya listrik masukan $P_e = P_m/\eta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros berputar $n=1.500$ rpm menghasilkan daya $P_m=3{,}0$ kW dengan efisiensi $\eta=0{,}88$. Hitung torsi dan daya listrik masukan. <em>Kunci singkat:</em> $T=19{,}1$ N·m; $P_e=3{,}41$ kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan rugi transmisi sabuk atau gearbox eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Klasifikasi motor AC, DC sikat, BLDC, servo, dan stepper</em>, subbab ini menjadi fondasi langsung untuk <em>Kurva torsi-kecepatan dan batas kerja empat kuadran</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan kW dengan N·m tanpa mengalikan faktor $1.000$ sehingga torsi meleset tiga orde.</p>

  </details>

  <details>
  <summary><h3>D. Kurva torsi-kecepatan dan batas kerja empat kuadran</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kurva torsi-kecepatan dan batas kerja empat kuadran dalam konteks peta motor listrik dalam sistem mekatronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca daerah operasi kontinu, puncak intermiten, dan regenerasi pada empat kuadran gerak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kurva torsi-kecepatan dan batas kerja empat kuadran.</li><li>Verifikasi teknis: tentukan tanda $T$ dan $\omega$ pada tiap segmen gerak.</li><li>Pencegahan kekeliruan: menyamakan torsi puncak katalog dengan torsi kontinu sehingga motor mengalami overheat saat siklus berat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran I/III (penggerak/motoring) dan Kuadran II/IV (pengereman regeneratif); kurva $T_{\text{kont}}(n)$ serta $T_{\text{puncak}}(n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tanda $T$ dan $\omega$ pada tiap segmen gerak; 2. Pastikan titik puncak berada di dalam selubung daya inverter; 3. Evaluasi energi regenerasi ke bus DC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hoist menurunkan beban 500 N pada kecepatan $0{,}8$ m/s (torsi menahan berlawanan arah putar). Tentukan kuadran kerja dan daya regeneratif ideal. <em>Kunci singkat:</em> Kuadran IV (regenerasi); $P=400$ W.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan rinci resistor pengereman dinamis (dynamic braking chopper).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Torsi, kecepatan sudut, daya mekanik, dan efisiensi</em>, subbab ini menjadi fondasi langsung untuk <em>Duty cycle S1–S9 menurut IEC 60034-1</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan torsi puncak katalog dengan torsi kontinu sehingga motor mengalami overheat saat siklus berat.</p>

  </details>

  <details>
  <summary><h3>E. Duty cycle S1–S9 menurut IEC 60034-1</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau duty cycle s1–s9 menurut iec 60034-1 dalam konteks peta motor listrik dalam sistem mekatronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelas siklus kerja IEC 60034-1 yang tepat agar ukuran rangka motor tidak terlalu besar atau kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai duty cycle s1–s9 menurut iec 60034-1.</li><li>Verifikasi teknis: catat durasi kerja beban $t_N$ dan jeda istirahat $t_R$.</li><li>Pencegahan kekeliruan: memilih motor S1 besar untuk mesin berjeda panjang sehingga biaya dan ukuran panel membengkak sia-sia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe duty S1 (kontinu), S2 (durasi pendek), S3 (intermiten periodik dengan faktor siklik $CDF = t_N/(t_N+t_R)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat durasi kerja beban $t_N$ dan jeda istirahat $t_R$; 2. Hitung rasio $CDF$; 3. Bandingkan pemanasan ekuivalen terhadap rating pelat nama S1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor press bekerja $t_N=15$ s lalu istirahat $t_R=45$ s berulang dalam siklus 60 s. Hitung faktor siklik dan jenis duty IEC. <em>Kunci singkat:</em> $CDF=25\%$; duty S3 25%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian kenaikan suhu di laboratorium pabrik motor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kurva torsi-kecepatan dan batas kerja empat kuadran</em>, subbab ini menjadi fondasi langsung untuk <em>Medan putar stator dan kecepatan sinkron</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih motor S1 besar untuk mesin berjeda panjang sehingga biaya dan ukuran panel membengkak sia-sia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Motor induksi AC tiga fasa untuk penggerak mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Motor induksi AC tiga fasa untuk penggerak mesin secara runtut melalui: Medan putar stator dan kecepatan sinkron, Slip, frekuensi rotor, dan torsi induksi, Karakteristik start, arus puncak, dan torsi breakdown, Metode starting DOL, star-delta, dan soft starter, Kendali VFD skalar V/f versus kendali vektor. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Medan putar stator dan kecepatan sinkron</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau medan putar stator dan kecepatan sinkron dalam konteks motor induksi ac tiga fasa untuk penggerak mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan sinkron medan putar stator dari frekuensi jala-jala dan jumlah kutub.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai medan putar stator dan kecepatan sinkron.</li><li>Verifikasi teknis: identifikasi jumlah kutub $p$ dari pelat nama.</li><li>Pencegahan kekeliruan: memakai jumlah pasangan kutub $p/2$ ke dalam rumus $120f/p$ sehingga hasil putaran menjadi dua kali lipat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sinkron $n_s = 120 f / p$ (rpm) dengan $f$ frekuensi suplai (Hz) dan $p$ jumlah kutub magnetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jumlah kutub $p$ dari pelat nama; 2. Substitusi frekuensi suplai $f$ (50 atau 60 Hz); 3. Bandingkan $n_s$ dengan putaran poros nominal $n_r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor induksi 4 kutub dioperasikan pada jala-jala Indonesia $f=50$ Hz. Hitung kecepatan sinkron dan bandingkan jika dipindah ke $60$ Hz. <em>Kunci singkat:</em> $1.500$ rpm (50 Hz); $1.800$ rpm (60 Hz).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lilitan kutub ganda tipe Dahlander.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Duty cycle S1–S9 menurut IEC 60034-1</em>, subbab ini menjadi fondasi langsung untuk <em>Slip, frekuensi rotor, dan torsi induksi</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jumlah pasangan kutub $p/2$ ke dalam rumus $120f/p$ sehingga hasil putaran menjadi dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>B. Slip, frekuensi rotor, dan torsi induksi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau slip, frekuensi rotor, dan torsi induksi dalam konteks motor induksi ac tiga fasa untuk penggerak mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai slip serta dampaknya terhadap torsi dan rugi tembaga rotor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai slip, frekuensi rotor, dan torsi induksi.</li><li>Verifikasi teknis: tentukan $n_s$ dan ukur kecepatan aktual poros $n_r$.</li><li>Pencegahan kekeliruan: menganggap rotor motor induksi dapat berputar tepat pada $n_s$ sambil tetap menghasilkan torsi penggerak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Slip $s = (n_s - n_r)/n_s$, frekuensi arus rotor $f_2 = s f_1$, rugi tembaga rotor $P_{cu2} = s P_{ag}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $n_s$ dan ukur kecepatan aktual poros $n_r$; 2. Hitung slip fraksional $s$; 3. Evaluasi frekuensi rotor $f_2$ dan proporsi rugi celah udara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 4 kutub 50 Hz ($n_s=1.500$ rpm) berputar pada $n_r=1.440$ rpm saat beban penuh. Hitung slip dan frekuensi arus rotor. <em>Kunci singkat:</em> $s=0{,}04$ ($4\%$); $f_2=2{,}0$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan model rangkaian ekuivalen Steinmetz lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Medan putar stator dan kecepatan sinkron</em>, subbab ini menjadi fondasi langsung untuk <em>Karakteristik start, arus puncak, dan torsi breakdown</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rotor motor induksi dapat berputar tepat pada $n_s$ sambil tetap menghasilkan torsi penggerak.</p>

  </details>

  <details>
  <summary><h3>C. Karakteristik start, arus puncak, dan torsi breakdown</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau karakteristik start, arus puncak, dan torsi breakdown dalam konteks motor induksi ac tiga fasa untuk penggerak mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis rasio arus start terhadap arus nominal serta stabilitas torsi puncak beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai karakteristik start, arus puncak, dan torsi breakdown.</li><li>Verifikasi teknis: cek kode huruf NEMA/IEC arus start pada pelat nama.</li><li>Pencegahan kekeliruan: menyalakan motor berdaya besar secara DOL pada jaringan lemah sehingga tegangan drop dan kontaktor terlepas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus rotor terkunci $I_{LR}$ (umumnya $5$–$8 \times I_n$), torsi start $T_s$, dan torsi maksimum/breakdown $T_{\text{max}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kode huruf NEMA/IEC arus start pada pelat nama; 2. Pastikan $T_s > T_{\text{beban awal}}$; 3. Evaluasi jatuh tegangan trafo saat start langsung (DOL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 15 kW memiliki $I_n=28$ A dan rasio $I_{LR}/I_n=6{,}5$. Hitung lonjakan arus start saat dinyalakan langsung (DOL). <em>Kunci singkat:</em> $I_{LR}=182$ A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan proteksi hubung singkat gardu induk hulu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Slip, frekuensi rotor, dan torsi induksi</em>, subbab ini menjadi fondasi langsung untuk <em>Metode starting DOL, star-delta, dan soft starter</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalakan motor berdaya besar secara DOL pada jaringan lemah sehingga tegangan drop dan kontaktor terlepas.</p>

  </details>

  <details>
  <summary><h3>D. Metode starting DOL, star-delta, dan soft starter</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau metode starting dol, star-delta, dan soft starter dalam konteks motor induksi ac tiga fasa untuk penggerak mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode pengasutan motor induksi berdasarkan kebutuhan torsi awal dan batas arus jala-jala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai metode starting dol, star-delta, dan soft starter.</li><li>Verifikasi teknis: bandingkan torsi beban awal (pompa sentrifugal vs konveyor bermuatan).</li><li>Pencegahan kekeliruan: menggunakan star-delta pada beban torsi konstan berat sehingga motor gagal berakselerasi dan trip saat transisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio star-delta: $V_{\text{star}} = V_\Delta/\sqrt{3}$, arus dan torsi turun menjadi sepertiga ($1/3$) nilai delta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan torsi beban awal (pompa sentrifugal vs konveyor bermuatan); 2. Terapkan faktor $1/3$ pada start star-delta; 3. Pertimbangkan soft starter untuk ramp tegangan halus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika start DOL menarik $180$ A dan memberi torsi start $120$ N·m, hitung arus saluran dan torsi saat start star-delta. <em>Kunci singkat:</em> $I_{\text{star}}=60$ A; $T_{\text{star}}=40$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain rangkaian kendali PLC untuk timer transisi bintang-segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Karakteristik start, arus puncak, dan torsi breakdown</em>, subbab ini menjadi fondasi langsung untuk <em>Kendali VFD skalar V/f versus kendali vektor</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan star-delta pada beban torsi konstan berat sehingga motor gagal berakselerasi dan trip saat transisi.</p>

  </details>

  <details>
  <summary><h3>E. Kendali VFD skalar V/f versus kendali vektor</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kendali vfd skalar v/f versus kendali vektor dalam konteks motor induksi ac tiga fasa untuk penggerak mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengaturan kecepatan berbasis rasio tegangan-frekuensi dan orientasi fluks (FOC).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kendali vfd skalar v/f versus kendali vektor.</li><li>Verifikasi teknis: hitung tegangan ideal $V = V_n (f/f_n)$ untuk operasi di bawah 50 Hz.</li><li>Pencegahan kekeliruan: menaikkan frekuensi jauh di atas 50 Hz dengan asumsi torsi tetap konstan padahal torsi menurun berbanding terbalik dengan frekuensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tetap $V/f = \text{konstan}$ di bawah frekuensi dasar; daerah pelemahan medan (field weakening) di atas frekuensi dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tegangan ideal $V = V_n (f/f_n)$ untuk operasi di bawah 50 Hz; 2. Tambahkan voltage boost untuk frekuensi sangat rendah; 3. Pilih FOC bila butuh torsi penuh pada kecepatan rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 400 V / 50 Hz dikendalikan VFD V/f pada $f=25$ Hz tanpa boost. Hitung tegangan keluaran ideal dan daya mekanik maksimum torsi konstan. <em>Kunci singkat:</em> $V=200$ V; daya turun menjadi $50\%$ daya nominal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tuning otomatis pengamat fluks tak-bersensor (sensorless FOC).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Metode starting DOL, star-delta, dan soft starter</em>, subbab ini menjadi fondasi langsung untuk <em>Persamaan tegangan balik EMF dan torsi motor DC</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan frekuensi jauh di atas 50 Hz dengan asumsi torsi tetap konstan padahal torsi menurun berbanding terbalik dengan frekuensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Motor DC sikat dan motor BLDC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Motor DC sikat dan motor BLDC secara runtut melalui: Persamaan tegangan balik EMF dan torsi motor DC, Kecepatan tanpa beban dan arus stall, Arsitektur BLDC inrunner, outrunner, dan komutasi enam langkah, Estimasi back-EMF untuk penggerak BLDC sensorless, Derau riak torsi dan peredaman getaran pada BLDC. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Persamaan tegangan balik EMF dan torsi motor DC</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau persamaan tegangan balik emf dan torsi motor dc dalam konteks motor dc sikat dan motor bldc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan hubungan linier antara arus, tegangan, kecepatan, dan torsi pada motor DC permanen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai persamaan tegangan balik emf dan torsi motor dc.</li><li>Verifikasi teknis: konversi konstanta $K_e$ dari V/krpm ke V·s/rad bila perlu.</li><li>Pencegahan kekeliruan: mencampur satuan $K_e$ (V/rpm) dan $K_t$ (N·m/A) seolah nilainya selalu identik tanpa konversi $2\pi/60$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan balik $E_b = K_e \omega$, torsi $T = K_t I_a$, persamaan jangkar $V = I_a R_a + E_b$ (dalam SI $K_e = K_t$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi konstanta $K_e$ dari V/krpm ke V·s/rad bila perlu; 2. Hitung $E_b$ pada putaran beban; 3. Selesaikan arus jangkar $I_a = (V - E_b)/R_a$ dan torsi $T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor DC $V=24$ V, $R_a=1{,}2\ \Omega$, $K_t=K_e=0{,}10$ N·m/A berputar pada $\omega=180$ rad/s. Hitung $E_b$, $I_a$, dan torsi poros. <em>Kunci singkat:</em> $E_b=18$ V; $I_a=5{,}0$ A; $T=0{,}50$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reaksi jangkar pada motor DC seri atau kompon tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kendali VFD skalar V/f versus kendali vektor</em>, subbab ini menjadi fondasi langsung untuk <em>Kecepatan tanpa beban dan arus stall</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan $K_e$ (V/rpm) dan $K_t$ (N·m/A) seolah nilainya selalu identik tanpa konversi $2\pi/60$.</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan tanpa beban dan arus stall</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kecepatan tanpa beban dan arus stall dalam konteks motor dc sikat dan motor bldc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik ujung garis beban torsi-kecepatan motor DC dari data katalog sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kecepatan tanpa beban dan arus stall.</li><li>Verifikasi teknis: hitung $I_{\text{stall}}$ pada kondisi rotor terkunci ($\omega=0$).</li><li>Pencegahan kekeliruan: membiarkan motor tertahan stall pada tegangan penuh sehingga lilitan jangkar cepat terbakar akibat rugi $I^2R_a$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus stall $I_{\text{stall}} = V/R_a$, torsi stall $T_{\text{stall}} = K_t I_{\text{stall}}$, putaran tanpa beban $\omega_0 = V/K_e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $I_{\text{stall}}$ pada kondisi rotor terkunci ($\omega=0$); 2. Tentukan gradien kurva $T(\omega)$; 3. Cek batas daya termal agar operasi jauh di bawah arus stall.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 12 V memiliki $R_a=0{,}8\ \Omega$ dan $K_t=0{,}04$ N·m/A. Hitung arus dan torsi stall teoretis. <em>Kunci singkat:</em> $I_{\text{stall}}=15$ A; $T_{\text{stall}}=0{,}60$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rugi gesekan bantalan pada kondisi tanpa beban aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Persamaan tegangan balik EMF dan torsi motor DC</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur BLDC inrunner, outrunner, dan komutasi enam langkah</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan motor tertahan stall pada tegangan penuh sehingga lilitan jangkar cepat terbakar akibat rugi $I^2R_a$.</p>

  </details>

  <details>
  <summary><h3>C. Arsitektur BLDC inrunner, outrunner, dan komutasi enam langkah</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau arsitektur bldc inrunner, outrunner, dan komutasi enam langkah dalam konteks motor dc sikat dan motor bldc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan geometri rotor dalam/luar serta urutan penyalaan enam sektor pada BLDC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai arsitektur bldc inrunner, outrunner, dan komutasi enam langkah.</li><li>Verifikasi teknis: baca kombinasi 3 bit sensor Hall.</li><li>Pencegahan kekeliruan: membalik urutan kabel fasa motor tanpa menyelaraskan urutan kabel sensor Hall sehingga motor hanya bergetar dan menarik arus tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi trapesium enam langkah berbasis tiga sensor Hall dengan resolusi sektor $60^\circ$ elektrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca kombinasi 3 bit sensor Hall; 2. Aktifkan dua fasa aktif (satu high-side, satu low-side) dan biarkan fasa ketiga mengambang; 3. Geser status setiap $60^\circ$ elektrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>BLDC 4 pasang kutub ($p_p=4$) menghasilkan 6 transisi Hall per siklus elektrik. Hitung jumlah transisi Hall per satu putaran mekanik penuh. <em>Kunci singkat:</em> $6 \times 4 = 24$ transisi/putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kendali FOC sinusoidal untuk PMSM tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kecepatan tanpa beban dan arus stall</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi back-EMF untuk penggerak BLDC sensorless</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan kabel fasa motor tanpa menyelaraskan urutan kabel sensor Hall sehingga motor hanya bergetar dan menarik arus tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi back-EMF untuk penggerak BLDC sensorless</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau estimasi back-emf untuk penggerak bldc sensorless dalam konteks motor dc sikat dan motor bldc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip zero-crossing back-EMF pada fasa mengambang untuk menggantikan sensor Hall.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai estimasi back-emf untuk penggerak bldc sensorless.</li><li>Verifikasi teknis: mulai dengan open-loop ramp dari diam agar EMF terdeteksi.</li><li>Pencegahan kekeliruan: mengandalkan zero-crossing sensorless untuk start beban tinggi dari diam tanpa urutan open-loop yang memadai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik nol (zero-crossing) back-EMF terjadi tepat di tengah interval $60^\circ$, sehingga komutasi ditunda $30^\circ$ elektrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan open-loop ramp dari diam agar EMF terdeteksi; 2. Deteksi perpotongan tegangan fasa mengambang terhadap titik netral virtual; 3. Terapkan penundaan $30^\circ$ elektrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kecepatan elektrik $f_e=200$ Hz (periode $5$ ms), hitung waktu tunda $30^\circ$ elektrik setelah titik zero-crossing terdeteksi. <em>Kunci singkat:</em> $(30/360)\times 5\text{ ms}=0{,}417$ ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode injeksi frekuensi tinggi (HFI) untuk kecepatan nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur BLDC inrunner, outrunner, dan komutasi enam langkah</em>, subbab ini menjadi fondasi langsung untuk <em>Derau riak torsi dan peredaman getaran pada BLDC</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan zero-crossing sensorless untuk start beban tinggi dari diam tanpa urutan open-loop yang memadai.</p>

  </details>

  <details>
  <summary><h3>E. Derau riak torsi dan peredaman getaran pada BLDC</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau derau riak torsi dan peredaman getaran pada bldc dalam konteks motor dc sikat dan motor bldc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penyebab riak torsi (torque ripple) serta teknik mitigasinya pada aplikasi presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai derau riak torsi dan peredaman getaran pada bldc.</li><li>Verifikasi teknis: pilih konstruksi stator slot-skewed atau motor slotless bila cogging kritis.</li><li>Pencegahan kekeliruan: menggunakan BLDC trapesium enam langkah murah pada sumbu optik presisi lalu mengira getaran berasal dari encoder.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cogging torque akibat reluktansi slot stator dan riak komutasi saat perpindahan arus antar-fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih konstruksi stator slot-skewed atau motor slotless bila cogging kritis; 2. Tingkatkan frekuensi PWM di atas pita audio; 3. Evaluasi transisi dari enam-langkah ke FOC sinusoidal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aplikasi gimbal kamera mengeluhkan getaran pada frekuensi $6 f_e$. Jika putaran 300 rpm dengan 7 pasang kutub, hitung frekuensi gangguan riak. <em>Kunci singkat:</em> $f_e=35$ Hz; riak pada $210$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan filter mekanik berbasis elastomer khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi back-EMF untuk penggerak BLDC sensorless</em>, subbab ini menjadi fondasi langsung untuk <em>Sudut langkah penuh, jumlah kutub, dan resolusi mekanik</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan BLDC trapesium enam langkah murah pada sumbu optik presisi lalu mengira getaran berasal dari encoder.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Motor stepper unipolar, bipolar, dan microstepping</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Motor stepper unipolar, bipolar, dan microstepping secara runtut melalui: Sudut langkah penuh, jumlah kutub, dan resolusi mekanik, Topologi lilitan unipolar versus bipolar, Microstepping dan torsi inkremental per mikro-langkah, Resonansi mid-band dan strategi peredaman arus, Kurva pull-in, pull-out, dan pengaruh tegangan bus drive. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Sudut langkah penuh, jumlah kutub, dan resolusi mekanik</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sudut langkah penuh, jumlah kutub, dan resolusi mekanik dalam konteks motor stepper unipolar, bipolar, dan microstepping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut langkah penuh dan jumlah langkah per putaran dari struktur gigi rotor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sudut langkah penuh, jumlah kutub, dan resolusi mekanik.</li><li>Verifikasi teknis: baca sudut langkah pada spesifikasi motor ($1{,}8^\circ$ atau $0{,}9^\circ$).</li><li>Pencegahan kekeliruan: mengasumsikan motor $0{,}9^\circ$ selalu menghasilkan torsi dua kali lebih besar daripada $1{,}8^\circ$ pada ukuran rangka sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut langkah $\theta_s = 360^\circ / N_{\text{step}}$ dengan $N_{\text{step}} = 200$ untuk stepper hibrida standar $1{,}8^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca sudut langkah pada spesifikasi motor ($1{,}8^\circ$ atau $0{,}9^\circ$); 2. Hitung resolusi linear bersama pitch ulir $p_s$: $\Delta x = p_s / N_{\text{step}}$; 3. Verifikasi kebutuhan pengurangan gigi bila kurang halus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stepper $1{,}8^\circ$ memutar ball screw ber-pitch $p_s=5$ mm secara langsung. Hitung perpindahan linear per langkah penuh. <em>Kunci singkat:</em> $5/200=0{,}025$ mm ($25\ \mu$m/langkah).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas motor stepper reluktansi variabel (VR) tiga fasa lama.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Derau riak torsi dan peredaman getaran pada BLDC</em>, subbab ini menjadi fondasi langsung untuk <em>Topologi lilitan unipolar versus bipolar</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan motor $0{,}9^\circ$ selalu menghasilkan torsi dua kali lebih besar daripada $1{,}8^\circ$ pada ukuran rangka sama.</p>

  </details>

  <details>
  <summary><h3>B. Topologi lilitan unipolar versus bipolar</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau topologi lilitan unipolar versus bipolar dalam konteks motor stepper unipolar, bipolar, dan microstepping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan konfigurasi 4-kawat, 6-kawat, dan 8-kawat serta pemanfaatan tembaga stator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai topologi lilitan unipolar versus bipolar.</li><li>Verifikasi teknis: identifikasi jumlah kabel dan resistansi antar-ujung.</li><li>Pencegahan kekeliruan: menyambung kabel center-tap stepper 6-kawat ke driver bipolar sehingga setengah lilitan tidak terpakai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Unipolar hanya mengalirkan arus pada setengah lilitan tiap fasa; bipolar menggunakan jembatan-H penuh pada seluruh lilitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jumlah kabel dan resistansi antar-ujung; 2. Gunakan jembatan-H ganda (bipolar) untuk torsi lebih tinggi sekitar $\sqrt{2}$ kali pada disipasi daya sama; 3. Sambungkan kumparan 8-kawat seri atau paralel sesuai batas tegangan drive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stepper bipolar memiliki resistansi lilitan seri $R=4{,}0\ \Omega$ dan arus rating $1{,}5$ A. Hitung tegangan DC minimum untuk mempertahankan arus statis dan rugi tembaga dua fasa aktif. <em>Kunci singkat:</em> $V_{\text{statis}}=6{,}0$ V; $P=18$ W.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan driver diskrit MOSFET jembatan-H dari komponen dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sudut langkah penuh, jumlah kutub, dan resolusi mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Microstepping dan torsi inkremental per mikro-langkah</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung kabel center-tap stepper 6-kawat ke driver bipolar sehingga setengah lilitan tidak terpakai.</p>

  </details>

  <details>
  <summary><h3>C. Microstepping dan torsi inkremental per mikro-langkah</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau microstepping dan torsi inkremental per mikro-langkah dalam konteks motor stepper unipolar, bipolar, dan microstepping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung torsi aktual per mikro-langkah agar tidak terkecoh oleh klaim resolusi tinggi driver.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai microstepping dan torsi inkremental per mikro-langkah.</li><li>Verifikasi teknis: hitung sudut mikro-langkah $\Delta\theta = \theta_s/\mu$.</li><li>Pencegahan kekeliruan: mengharapkan akurasi posisi absolut sebesar $1/256$ langkah penuh tanpa mempertimbangkan gesekan dan kekakuan beban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi inkremental $T_{\text{inc}} = T_h \sin(\theta_s / \mu)$ dengan $\mu$ faktor microstepping dan $T_h$ holding torque.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut mikro-langkah $\Delta\theta = \theta_s/\mu$; 2. Evaluasi faktor $\sin(\Delta\theta)$ terhadap holding torque; 3. Bandingkan $T_{\text{inc}}$ dengan torsi gesek statis mekanisme.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Stepper $1{,}8^\circ$ memiliki $T_h=1{,}2$ N·m dan dijalankan dengan $\mu=16$ microstepping. Hitung torsi inkremental maksimum untuk satu mikro-langkah. <em>Kunci singkat:</em> $T_{\text{inc}}=1{,}2\sin(0{,}1125^\circ)\approx 0{,}00236$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi tabel gelombang sinus non-linier khusus ASIC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Topologi lilitan unipolar versus bipolar</em>, subbab ini menjadi fondasi langsung untuk <em>Resonansi mid-band dan strategi peredaman arus</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan akurasi posisi absolut sebesar $1/256$ langkah penuh tanpa mempertimbangkan gesekan dan kekakuan beban.</p>

  </details>

  <details>
  <summary><h3>D. Resonansi mid-band dan strategi peredaman arus</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau resonansi mid-band dan strategi peredaman arus dalam konteks motor stepper unipolar, bipolar, dan microstepping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis fenomena kehilangan langkah akibat resonansi mekanik stepper pada kecepatan menengah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai resonansi mid-band dan strategi peredaman arus.</li><li>Verifikasi teknis: perkirakan pita kecepatan rawan resonansi (umumnya 50–200 step/s).</li><li>Pencegahan kekeliruan: menjalankan stepper pada kecepatan tetap tepat di tengah pita resonansi sehingga motor mendesis keras dan kehilangan langkah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi resonansi alami rotor $f_0 = \frac{1}{2\pi}\sqrt{K_t' / J}$ dengan $K_t'$ kekakuan magnetik sudut dan $J$ inersia total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perkirakan pita kecepatan rawan resonansi (umumnya 50–200 step/s); 2. Terapkan microstepping untuk memperhalus eksitasi; 3. Gunakan peredam elektronik atau atur profil ramp melintasi titik resonansi secara cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $K_t'=8$ N·m/rad dan inersia rotor+beban $J=2\times 10^{-4}$ kg·m², hitung frekuensi resonansi alami stepper. <em>Kunci singkat:</em> $f_0 \approx 31{,}8$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain flywheel peredam kental (viscous damper) mekanik kustom.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Microstepping dan torsi inkremental per mikro-langkah</em>, subbab ini menjadi fondasi langsung untuk <em>Kurva pull-in, pull-out, dan pengaruh tegangan bus drive</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan stepper pada kecepatan tetap tepat di tengah pita resonansi sehingga motor mendesis keras dan kehilangan langkah.</p>

  </details>

  <details>
  <summary><h3>E. Kurva pull-in, pull-out, dan pengaruh tegangan bus drive</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kurva pull-in, pull-out, dan pengaruh tegangan bus drive dalam konteks motor stepper unipolar, bipolar, dan microstepping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan chopper arus dan tegangan suplai tinggi untuk memperluas kecepatan kerja stepper.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kurva pull-in, pull-out, dan pengaruh tegangan bus drive.</li><li>Verifikasi teknis: bandingkan konstanta waktu elektrik $L/R$ antar-kandidat motor.</li><li>Pencegahan kekeliruan: memasang tegangan catu sama persis dengan tegangan nominal lilitan sehingga torsi stepper anjlok drastis di atas beberapa ratus rpm.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju naik arus dibatasi konstanta waktu $L/R$ melalui hubungan $V = L\,di/dt + I R$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan konstanta waktu elektrik $L/R$ antar-kandidat motor; 2. Gunakan tegangan suplai chopper $V_{\text{bus}} \approx 10$–$20 \times V_{\text{rated}}$ (tanpa melewati batas isolasi); 3. Jaga kurva operasi di bawah batas pull-out dengan margin minimal $30\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lilitan stepper berinduktansi $L=4$ mH dan arus target $I=2{,}0$ A. Hitung waktu naik arus ideal jika dicatu $V=24$ V dibanding $V=48$ V (abaikan $IR$). <em>Kunci singkat:</em> $0{,}333$ ms (24 V); $0{,}167$ ms (48 V).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan filter EMI masukan chopper DC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Resonansi mid-band dan strategi peredaman arus</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur loop bertingkat arus, kecepatan, dan posisi</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang tegangan catu sama persis dengan tegangan nominal lilitan sehingga torsi stepper anjlok drastis di atas beberapa ratus rpm.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem motor servo dan kendali loop tertutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem motor servo dan kendali loop tertutup secara runtut melalui: Arsitektur loop bertingkat arus, kecepatan, dan posisi, Resolusi encoder, kesalahan kuantisasi, dan homing, Following error, gain proporsional, dan stabilitas, Rasio kekakuan kopling dan resonansi dua-massa, Penanganan kesalahan, batas torsi, dan Safe Torque Off (STO). Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Arsitektur loop bertingkat arus, kecepatan, dan posisi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau arsitektur loop bertingkat arus, kecepatan, dan posisi dalam konteks sistem motor servo dan kendali loop tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hierarki tiga loop kontrol pada drive servo modern dan alasan pemisahan pita lebar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai arsitektur loop bertingkat arus, kecepatan, dan posisi.</li><li>Verifikasi teknis: pastikan bandwidth loop dalam $\ge 5$ kali lebih cepat dari loop luarnya.</li><li>Pencegahan kekeliruan: menyetel gain loop posisi terlalu tinggi sebelum loop kecepatan stabil sehingga sumbu berosilasi terus-menerus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Loop arus/torsi terdalam (tercepat), loop kecepatan di tengah, dan loop posisi terluar (paling lambat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan bandwidth loop dalam $\ge 5$ kali lebih cepat dari loop luarnya; 2. Tune loop arus terlebih dahulu, lalu kecepatan, lalu posisi; 3. Tambahkan feedforward kecepatan/percepatan bila error ikutan perlu diperkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bandwidth loop posisi ditargetkan $25$ Hz, tentukan rentang bandwidth minimum yang sehat untuk loop kecepatan dan loop arus. <em>Kunci singkat:</em> Kecepatan $\ge 125$ Hz; arus $\ge 625$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi ruang keadaan (state-space) MIMO orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kurva pull-in, pull-out, dan pengaruh tegangan bus drive</em>, subbab ini menjadi fondasi langsung untuk <em>Resolusi encoder, kesalahan kuantisasi, dan homing</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel gain loop posisi terlalu tinggi sebelum loop kecepatan stabil sehingga sumbu berosilasi terus-menerus.</p>

  </details>

  <details>
  <summary><h3>B. Resolusi encoder, kesalahan kuantisasi, dan homing</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau resolusi encoder, kesalahan kuantisasi, dan homing dalam konteks sistem motor servo dan kendali loop tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketelitian pembacaan posisi dari pulsa per putaran (PPR) dan pengalian kuadratur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai resolusi encoder, kesalahan kuantisasi, dan homing.</li><li>Verifikasi teknis: tentukan jenis encoder (inkremental vs absolut multi-turn).</li><li>Pencegahan kekeliruan: menggunakan nilai PPR tanpa mengalikan faktor kuadratur $4\times$ sehingga skala posisi elektronik meleset empat kali lipat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah hitungan per putaran $CPR = 4 \times PPR$ pada encoder kuadratur A/B; resolusi sudut $\Delta\theta = 360^\circ / CPR$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jenis encoder (inkremental vs absolut multi-turn); 2. Hitung resolusi linear sumbu dari $CPR$ dan pitch ulir; 3. Pastikan frekuensi pulsa maksimum tidak melebihi batas kanal input drive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Encoder inkremental $2.500$ PPR dibaca kuadratur $4\times$ pada ball screw pitch $10$ mm. Hitung resolusi linear per hitungan. <em>Kunci singkat:</em> $CPR=10.000$; $\Delta x=1{,}0\ \mu$m/count.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol komunikasi encoder serial BiSS-C atau EnDat tingkat bit.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur loop bertingkat arus, kecepatan, dan posisi</em>, subbab ini menjadi fondasi langsung untuk <em>Following error, gain proporsional, dan stabilitas</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai PPR tanpa mengalikan faktor kuadratur $4\times$ sehingga skala posisi elektronik meleset empat kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Following error, gain proporsional, dan stabilitas</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau following error, gain proporsional, dan stabilitas dalam konteks sistem motor servo dan kendali loop tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan gain proporsional posisi $K_p$ dengan selisih posisi dinamis saat sumbu bergerak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai following error, gain proporsional, dan stabilitas.</li><li>Verifikasi teknis: tetapkan kecepatan gerak nominal dan batas kesalahan ikutan yang diizinkan.</li><li>Pencegahan kekeliruan: menghukum error kecil dengan menaikkan $K_p$ tanpa batas sehingga struktur mesin berdering keras pada frekuensi resonansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Following error kondisi mantap $e_{\text{ss}} = v / K_p$ (tanpa feedforward kecepatan) dengan $v$ kecepatan gerak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kecepatan gerak nominal dan batas kesalahan ikutan yang diizinkan; 2. Hitung $K_p = v / e_{\text{ss}}$; 3. Periksa margin fasa agar respons tangga tidak melampaui batas (overshoot).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumbu bergerak pada $v=100$ mm/s dengan gain posisi $K_p=50\ \text{s}^{-1}$ tanpa feedforward. Hitung following error mantap. <em>Kunci singkat:</em> $e_{\text{ss}}=2{,}0$ mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan filter notch adaptif untuk banyak modus getaran struktur.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Resolusi encoder, kesalahan kuantisasi, dan homing</em>, subbab ini menjadi fondasi langsung untuk <em>Rasio kekakuan kopling dan resonansi dua-massa</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghukum error kecil dengan menaikkan $K_p$ tanpa batas sehingga struktur mesin berdering keras pada frekuensi resonansi.</p>

  </details>

  <details>
  <summary><h3>D. Rasio kekakuan kopling dan resonansi dua-massa</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau rasio kekakuan kopling dan resonansi dua-massa dalam konteks sistem motor servo dan kendali loop tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan efek kopling lentur antara rotor motor dan inersia beban terhadap batas tuning servo.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai rasio kekakuan kopling dan resonansi dua-massa.</li><li>Verifikasi teknis: estimasi kekakuan torsional kopling $K_c$ (N·m/rad).</li><li>Pencegahan kekeliruan: memakai kopling elastomer sangat lunak pada sumbu servo presisi tinggi lalu gagal menstabilkan loop kecepatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi anti-resonansi $f_{\text{ar}} = \frac{1}{2\pi}\sqrt{K_c / J_L}$ dan resonansi $f_r = f_{\text{ar}}\sqrt{1 + J_L/J_M}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi kekakuan torsional kopling $K_c$ (N·m/rad); 2. Hitung $f_{\text{ar}}$ dan $f_r$; 3. Tempatkan bandwidth kontrol jauh di bawah $f_{\text{ar}}$ atau terapkan filter notch pada $f_r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kopling $K_c=1.200$ N·m/rad menghubungkan motor $J_M=0{,}001$ kg·m² ke beban $J_L=0{,}003$ kg·m². Hitung $f_{\text{ar}}$ dan $f_r$. <em>Kunci singkat:</em> $f_{\text{ar}}=100{,}7$ Hz; $f_r=201{,}3$ Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis elemen hingga fleksibilitas rangka mesin penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Following error, gain proporsional, dan stabilitas</em>, subbab ini menjadi fondasi langsung untuk <em>Penanganan kesalahan, batas torsi, dan Safe Torque Off (STO)</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kopling elastomer sangat lunak pada sumbu servo presisi tinggi lalu gagal menstabilkan loop kecepatan.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan kesalahan, batas torsi, dan Safe Torque Off (STO)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau penanganan kesalahan, batas torsi, dan safe torque off (sto) dalam konteks sistem motor servo dan kendali loop tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang lapisan proteksi keselamatan fungsional dasar pada sistem drive servo industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai penanganan kesalahan, batas torsi, dan safe torque off (sto).</li><li>Verifikasi teknis: hubungkan saluran ganda STO ke relay keselamatan atau PLC safety.</li><li>Pencegahan kekeliruan: menganggap fungsi STO otomatis mengunci posisi poros pada sumbu vertikal saat daya terputus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi STO memutus suplai energi ke tahap daya IGBT/MOSFET tanpa mematikan logika pemantau encoder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan saluran ganda STO ke relay keselamatan atau PLC safety; 2. Konfigurasikan batas torsi perangkat lunak saat homing; 3. Evaluasi perlu tidaknya rem mekanik fail-safe untuk sumbu vertikal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumbu vertikal mengangkat beban 20 kg dengan ball screw berefisiensi tinggi. Evaluasi apakah STO saja cukup menahan beban saat tombol e-stop ditekan. <em>Kunci singkat:</em> Tidak cukup; wajib rem magnetik spring-applied karena beban akan jatuh oleh gravitasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi audit keselamatan SIL 3 / PL e secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rasio kekakuan kopling dan resonansi dua-massa</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan kinerja torsi, kecepatan, dan efisiensi</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi STO otomatis mengunci posisi poros pada sumbu vertikal saat daya terputus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pemilihan stepper vs servo dan TCO</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemilihan stepper vs servo dan TCO secara runtut melalui: Perbandingan kinerja torsi, kecepatan, dan efisiensi, Risiko kehilangan langkah dan pemulihan kesalahan, Model biaya total kepemilikan (TCO) motor dan drive, Alternatif closed-loop stepper untuk celah menengah, Matriks keputusan pemilihan teknologi penggerak. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Perbandingan kinerja torsi, kecepatan, dan efisiensi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau perbandingan kinerja torsi, kecepatan, dan efisiensi dalam konteks pemilihan stepper vs servo dan tco.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan karakteristik dasar stepper loop terbuka terhadap servo AC/BLDC loop tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai perbandingan kinerja torsi, kecepatan, dan efisiensi.</li><li>Verifikasi teknis: plot profil torsi-kecepatan target mesin.</li><li>Pencegahan kekeliruan: memilih stepper untuk putaran tinggi kontinu di atas 1.500 rpm karena melihat holding torque yang tampak besar di brosur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stepper menghasilkan torsi tinggi pada kecepatan sangat rendah tetapi menurun tajam di atas 600–1.000 rpm; servo mempertahankan torsi kontinu hingga ribuan rpm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot profil torsi-kecepatan target mesin; 2. Cek apakah beban sering mengalami lonjakan kejut acak; 3. Bandingkan disipasi panas saat motor diam menahan posisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor indeks berhenti 70% waktu dan berputar singkat pada 2.400 rpm puncak. Tentukan keluarga motor yang lebih hemat energi dan aman. <em>Kunci singkat:</em> Servo AC/BLDC (efisien saat diam, torsi terjaga di 2.400 rpm).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan terhadap aktuator pneumatik atau hidrolik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penanganan kesalahan, batas torsi, dan Safe Torque Off (STO)</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko kehilangan langkah dan pemulihan kesalahan</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih stepper untuk putaran tinggi kontinu di atas 1.500 rpm karena melihat holding torque yang tampak besar di brosur.</p>

  </details>

  <details>
  <summary><h3>B. Risiko kehilangan langkah dan pemulihan kesalahan</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau risiko kehilangan langkah dan pemulihan kesalahan dalam konteks pemilihan stepper vs servo dan tco.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai konsekuensi operasional antara stepper loop terbuka, closed-loop stepper, dan servo penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai risiko kehilangan langkah dan pemulihan kesalahan.</li><li>Verifikasi teknis: hitung margin torsi minimum (biasanya 1,5–2× untuk stepper terbuka).</li><li>Pencegahan kekeliruan: menurunkan margin torsi stepper terbuka hingga 10% sehingga lonjakan gesekan kecil memicu miss-step tersembunyi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan langkah pada loop terbuka tidak menghasilkan alarm otomatis hingga produk cacat atau mekanisme menabrak batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung margin torsi minimum (biasanya 1,5–2× untuk stepper terbuka); 2. Identifikasi nilai kerugian per unit produk cacat bila posisi meleset; 3. Pilih closed-loop stepper atau servo bila kegagalan tidak dapat ditoleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dispenser obat bekerja 24 jam tanpa sensor posisi produk. Jika satu kesalahan posisi merusak batch senilai tinggi, bandingkan stepper terbuka vs closed-loop. <em>Kunci singkat:</em> Wajib loop tertutup (closed-loop stepper atau servo) agar alarm fault langsung muncul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem inspeksi visi kamera hilir.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan kinerja torsi, kecepatan, dan efisiensi</em>, subbab ini menjadi fondasi langsung untuk <em>Model biaya total kepemilikan (TCO) motor dan drive</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan margin torsi stepper terbuka hingga 10% sehingga lonjakan gesekan kecil memicu miss-step tersembunyi.</p>

  </details>

  <details>
  <summary><h3>C. Model biaya total kepemilikan (TCO) motor dan drive</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau model biaya total kepemilikan (tco) motor dan drive dalam konteks pemilihan stepper vs servo dan tco.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung TCO lima tahun yang mencakup investasi awal, energi listrik, perawatan, dan downtime.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai model biaya total kepemilikan (tco) motor dan drive.</li><li>Verifikasi teknis: jumlahkan harga motor, drive, kabel encoder, dan aksesori.</li><li>Pencegahan kekeliruan: membandingkan harga motor semata tanpa menghitung harga drive, kabel berpelindung, dan tagihan listrik tahunan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\text{TCO} = C_{\text{capex}} + C_{\text{energi}} + C_{\text{perawatan}} + C_{\text{downtime}}$ selama umur pakai $N$ tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan harga motor, drive, kabel encoder, dan aksesori; 2. Hitung konsumsi energi tahunan $E = P_{\text{rata-rata}} \times t_{\text{operasi}}$; 3. Tambahkan estimasi biaya sikat atau downtime tak terencana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem A (capex rendah) menarik daya diam rata-rata 80 W dan Sistem B (capex lebih tinggi Rp1.500.000) hanya menarik 15 W selama 6.000 jam/tahun dengan tarif Rp1.500/kWh. Hitung penghematan energi per tahun. <em>Kunci singkat:</em> $\Delta E=390$ kWh/thn; hemat Rp585.000/thn (payback $\approx 2{,}56$ thn).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan analisis nilai waktu uang (NPV/IRR) mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko kehilangan langkah dan pemulihan kesalahan</em>, subbab ini menjadi fondasi langsung untuk <em>Alternatif closed-loop stepper untuk celah menengah</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga motor semata tanpa menghitung harga drive, kabel berpelindung, dan tagihan listrik tahunan.</p>

  </details>

  <details>
  <summary><h3>D. Alternatif closed-loop stepper untuk celah menengah</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau alternatif closed-loop stepper untuk celah menengah dalam konteks pemilihan stepper vs servo dan tco.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan closed-loop stepper menjadi kompromi optimal di antara stepper terbuka dan servo.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai alternatif closed-loop stepper untuk celah menengah.</li><li>Verifikasi teknis: periksa kecepatan maksimum (umumnya $\le 1.200$ rpm efektif).</li><li>Pencegahan kekeliruan: mengira closed-loop stepper dapat menyamai kecepatan 5.000 rpm motor servo AC tegangan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Closed-loop stepper menambahkan encoder di belakang motor stepper dengan pengendali arus vektor otomatis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kecepatan maksimum (umumnya $\le 1.200$ rpm efektif); 2. Manfaatkan reduksi panas saat diam karena arus diturunkan sesuai beban; 3. Bandingkan harga paket lengkap terhadap servo ekonomis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin label botol bekerja pada 300 rpm dengan beban sesekali tersangkut. Mengapa closed-loop stepper unggul atas stepper terbuka? <em>Kunci singkat:</em> Menurunkan arus panas saat ringan dan memulihkan atau memicu alarm saat tersangkut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol EtherCAT atau CANopen tingkat paket data.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Model biaya total kepemilikan (TCO) motor dan drive</em>, subbab ini menjadi fondasi langsung untuk <em>Matriks keputusan pemilihan teknologi penggerak</em>. <em>Sumber:</em> Kenjo, T., &amp; Sugawara, A. (1994). <em>Stepping Motors and Their Microprocessor Controls</em> (2nd ed.). Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira closed-loop stepper dapat menyamai kecepatan 5.000 rpm motor servo AC tegangan tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Matriks keputusan pemilihan teknologi penggerak</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau matriks keputusan pemilihan teknologi penggerak dalam konteks pemilihan stepper vs servo dan tco.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rubrik berbobot untuk mendokumentasikan alasan teknis dan ekonomi pemilihan motor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai matriks keputusan pemilihan teknologi penggerak.</li><li>Verifikasi teknis: tetapkan kriteria wajib (pass/fail) terlebih dahulu.</li><li>Pencegahan kekeliruan: memberi bobot tinggi pada fitur yang tidak dibutuhkan mesin sehingga selalu mengarah ke opsi paling mahal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor berbobot $S = \sum w_i s_i$ dengan $\sum w_i = 1$ mencakup akurasi, kecepatan, biaya, kebisingan, dan perawatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kriteria wajib (pass/fail) terlebih dahulu; 2. Beri bobot numerik sesuai prioritas proyek; 3. Hitung skor total tiap kandidat dan lakukan uji sensitivitas bobot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kandidat meraih skor kedinamisan 8 vs 9 (bobot 0,4) dan skor biaya 9 vs 6 (bobot 0,6). Hitung skor total kedua kandidat. <em>Kunci singkat:</em> Kandidat A $= 8{,}6$; Kandidat B $= 7{,}2$ (A unggul).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur tender pengadaan vendor pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Alternatif closed-loop stepper untuk celah menengah</em>, subbab ini menjadi fondasi langsung untuk <em>Momen inersia silinder, poros, dan beban translasi</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi bobot tinggi pada fitur yang tidak dibutuhkan mesin sehingga selalu mengarah ke opsi paling mahal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perhitungan inersia dan profil gerak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Perhitungan inersia dan profil gerak secara runtut melalui: Momen inersia silinder, poros, dan beban translasi, Refleksi inersia melalui rasio transmisi, Rasio ketidakcocokan inersia (inertia mismatch ratio), Profil gerak trapesium versus S-curve, Perhitungan torsi puncak dan torsi RMS siklus kerja. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Momen inersia silinder, poros, dan beban translasi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau momen inersia silinder, poros, dan beban translasi dalam konteks perhitungan inersia dan profil gerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung inersia rotasi komponen geometris dasar serta inersia ekuivalen beban linear.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai momen inersia silinder, poros, dan beban translasi.</li><li>Verifikasi teknis: hitung inersia tiap benda berputar terhadap sumbu porosnya.</li><li>Pencegahan kekeliruan: lupa mengonversi pitch ulir dari milimeter ke meter sehingga hasil inersia meleset satu juta kali lipat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Silinder pejal $J = \frac{1}{2} m r^2$; beban translasi lewat ball screw pitch $p_s$: $J_t = m (p_s / 2\pi)^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung inersia tiap benda berputar terhadap sumbu porosnya; 2. Konversi massa translasi ke poros motor dengan faktor $(p_s / 2\pi)^2$; 3. Jumlahkan seluruh komponen pada poros yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Massa $m=10$ kg digerakkan oleh ball screw ber-pitch $p_s=0{,}010$ m. Hitung inersia translasi ekuivalen pada poros screw. <em>Kunci singkat:</em> $J_t = 10 \times (0{,}010/2\pi)^2 \approx 2{,}53\times 10^{-5}$ kg·m².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan inersia benda tak beraturan menggunakan CAD 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Matriks keputusan pemilihan teknologi penggerak</em>, subbab ini menjadi fondasi langsung untuk <em>Refleksi inersia melalui rasio transmisi</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi pitch ulir dari milimeter ke meter sehingga hasil inersia meleset satu juta kali lipat.</p>

  </details>

  <details>
  <summary><h3>B. Refleksi inersia melalui rasio transmisi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau refleksi inersia melalui rasio transmisi dalam konteks perhitungan inersia dan profil gerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan momen inersia beban ke sisi motor melalui rasio reduksi gearbox $i$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai refleksi inersia melalui rasio transmisi.</li><li>Verifikasi teknis: tentukan rasio kecepatan $i = \omega_m / \omega_L$.</li><li>Pencegahan kekeliruan: membagi inersia beban dengan $i$ alih-alih $i^2$ sehingga kebutuhan rasio gearbox menjadi terlalu kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inersia beban terefleksi $J_{L,\text{ref}} = J_L / i^2$ dan torsi beban terefleksi $T_{L,\text{ref}} = T_L / (i\,\eta_g)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio kecepatan $i = \omega_m / \omega_L$; 2. Bagi inersia beban dengan kuadrat rasio $i^2$; 3. Tambahkan inersia gearbox $J_g$ dan inersia rotor motor $J_m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inersia beban $J_L=0{,}04$ kg·m² dihubungkan ke motor melalui gearbox rasio $i=10$. Hitung inersia beban yang dirasakan poros motor. <em>Kunci singkat:</em> $J_{L,\text{ref}}=0{,}04/100=4{,}0\times 10^{-4}$ kg·m².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elastisitas poros atau backlash pada perhitungan inersia.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Momen inersia silinder, poros, dan beban translasi</em>, subbab ini menjadi fondasi langsung untuk <em>Rasio ketidakcocokan inersia (inertia mismatch ratio)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi inersia beban dengan $i$ alih-alih $i^2$ sehingga kebutuhan rasio gearbox menjadi terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Rasio ketidakcocokan inersia (inertia mismatch ratio)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau rasio ketidakcocokan inersia (inertia mismatch ratio) dalam konteks perhitungan inersia dan profil gerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio $J_{L,\text{ref}} / J_m$ untuk menjaga respons kontrol yang tajam dan stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai rasio ketidakcocokan inersia (inertia mismatch ratio).</li><li>Verifikasi teknis: hitung $R_J$ setelah memilih rasio gearbox kandidat.</li><li>Pencegahan kekeliruan: memaksa $R_J=1$ secara kaku pada mesin lambat berdaya besar sehingga ukuran motor menjadi jauh melampaui kebutuhan torsi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio inersia $R_J = (J_{L,\text{ref}} + J_g) / J_m$; panduan praktis servo presisi biasanya $R_J \le 5$–$10$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R_J$ setelah memilih rasio gearbox kandidat; 2. Bandingkan terhadap kekakuan mekanisme dan target settling time; 3. Jika $R_J$ terlalu besar, naikkan rasio $i$ atau pilih motor berinersia rotor lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor berinersia $J_m=0{,}8\times 10^{-4}$ kg·m² memikul beban terefleksi plus gearbox $J_{\text{tot}}=1{,}2\times 10^{-3}$ kg·m². Hitung $R_J$ dan nilai apakah ideal untuk sumbu pick-and-place cepat. <em>Kunci singkat:</em> $R_J=15$; terlalu tinggi untuk sumbu dinamis tanpa penyesuaian rasio.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode autotuning khusus untuk beban inersia sangat tinggi ($R_J > 30$).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Refleksi inersia melalui rasio transmisi</em>, subbab ini menjadi fondasi langsung untuk <em>Profil gerak trapesium versus S-curve</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa $R_J=1$ secara kaku pada mesin lambat berdaya besar sehingga ukuran motor menjadi jauh melampaui kebutuhan torsi.</p>

  </details>

  <details>
  <summary><h3>D. Profil gerak trapesium versus S-curve</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau profil gerak trapesium versus s-curve dalam konteks perhitungan inersia dan profil gerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun durasi akselerasi, kecepatan jelajah, dan deselerasi tanpa menimbulkan sentakan berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai profil gerak trapesium versus s-curve.</li><li>Verifikasi teknis: hitung jarak sudut total $\theta_{\text{tot}}$.</li><li>Pencegahan kekeliruan: memakai profil trapesium tajam pada lengan panjang pengangkut cairan sehingga terjadi tumpahan dan getaran ujung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil trapesium membagi gerak dalam $t_a, t_c, t_d$ dengan percepatan $\alpha = \omega_{\text{max}}/t_a$; S-curve membatasi jerk $j = d\alpha/dt$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak sudut total $\theta_{\text{tot}}$; 2. Pilih profil $1/3$-$1/3$-$1/3$ sebagai titik awal untuk torsi puncak terendah; 3. Haluskan sudut percepatan memakai S-curve jika beban cair atau rapuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumbu bergerak $\theta_{\text{tot}}=20$ rad dalam $t=1{,}0$ s memakai profil trapesium simetris $t_a=t_c=t_d=1/3$ s. Hitung kecepatan puncak dan percepatan sudut. <em>Kunci singkat:</em> $\omega_{\text{max}}=30$ rad/s; $\alpha=90$ rad/s².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis lintasan spline polinomial orde kelima untuk robot multi-sendi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rasio ketidakcocokan inersia (inertia mismatch ratio)</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan torsi puncak dan torsi RMS siklus kerja</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai profil trapesium tajam pada lengan panjang pengangkut cairan sehingga terjadi tumpahan dan getaran ujung.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan torsi puncak dan torsi RMS siklus kerja</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau perhitungan torsi puncak dan torsi rms siklus kerja dalam konteks perhitungan inersia dan profil gerak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa motor mampu menangani beban puncak mekanik dan panas rata-rata siklus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai perhitungan torsi puncak dan torsi rms siklus kerja.</li><li>Verifikasi teknis: hitung torsi tiap segmen ($T_a = J_{\text{tot}}\alpha + T_L$, $T_c = T_L$, $T_d = -J_{\text{tot}}\alpha + T_L$, $T_r = 0$).</li><li>Pencegahan kekeliruan: menjumlahkan rata-rata aritmetika torsi alih-alih akar kuadrat rata-rata (RMS) sehingga pemanasan $I^2R$ terhitung terlalu rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi RMS: $T_{\text{rms}} = \sqrt{\frac{\sum T_i^2 t_i}{\sum t_i}}$, dibandingkan terhadap $T_{\text{kont}}$ motor pada kecepatan rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung torsi tiap segmen ($T_a = J_{\text{tot}}\alpha + T_L$, $T_c = T_L$, $T_d = -J_{\text{tot}}\alpha + T_L$, $T_r = 0$); 2. Evaluasi $T_{\text{puncak}} = \max |T_i|$; 3. Hitung $T_{\text{rms}}$ selama satu siklus penuh termasuk jeda istirahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siklus 2,0 s terdiri atas $T_1=6$ N·m (0,5 s), $T_2=2$ N·m (1,0 s), $T_3=0$ N·m (0,5 s). Hitung torsi RMS siklus tersebut. <em>Kunci singkat:</em> $T_{\text{rms}}=\sqrt{(18+4+0)/2}=\sqrt{11}\approx 3{,}32$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan penurunan kapasitas termal motor akibat pemasangan tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Profil gerak trapesium versus S-curve</em>, subbab ini menjadi fondasi langsung untuk <em>Gearbox planetari, heliks, dan worm (cacing)</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan rata-rata aritmetika torsi alih-alih akar kuadrat rata-rata (RMS) sehingga pemanasan $I^2R$ terhitung terlalu rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pemilihan gearbox dan transmisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemilihan gearbox dan transmisi secara runtut melalui: Gearbox planetari, heliks, dan worm (cacing), Rasio optimal pencocokan inersia, Pengaruh backlash terhadap akurasi bolak-balik, Sabuk bergigi, pulley, dan kopling fleksibel, Beban radial, aksial, dan umur pakai bantalan gearbox. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Gearbox planetari, heliks, dan worm (cacing)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau gearbox planetari, heliks, dan worm (cacing) dalam konteks pemilihan gearbox dan transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur peredam kecepatan berdasarkan efisiensi, backlash, dan kebutuhan penguncian diri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai gearbox planetari, heliks, dan worm (cacing).</li><li>Verifikasi teknis: cocokkan torsi keluaran dan batas kecepatan masukan.</li><li>Pencegahan kekeliruan: mengandalkan sifat self-locking gearbox worm pada aplikasi getaran berat tanpa rem pengaman mekanik tambahan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi tipikal: planetari/heliks $90$–$97\%$, worm $45$–$85\%$ (tergantung sudut lead dan gesekan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan torsi keluaran dan batas kecepatan masukan; 2. Cek apakah mekanisme butuh self-locking (worm); 3. Pastikan backlash sudut sesuai toleransi posisi ujung beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beban membutuhkan torsi $T_L=90$ N·m pada poros keluaran lewat gearbox $i=10$. Bandingkan torsi motor yang diperlukan antara planetari ($\eta=0{,}95$) dan worm ($\eta=0{,}60$). <em>Kunci singkat:</em> Planetari $9{,}47$ N·m; worm $15{,}0$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan geometri profil gigi involut secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan torsi puncak dan torsi RMS siklus kerja</em>, subbab ini menjadi fondasi langsung untuk <em>Rasio optimal pencocokan inersia</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan sifat self-locking gearbox worm pada aplikasi getaran berat tanpa rem pengaman mekanik tambahan.</p>

  </details>

  <details>
  <summary><h3>B. Rasio optimal pencocokan inersia</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau rasio optimal pencocokan inersia dalam konteks pemilihan gearbox dan transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio reduksi teoretis yang meminimalkan torsi akselerasi pada poros motor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai rasio optimal pencocokan inersia.</li><li>Verifikasi teknis: hitung $i_{\text{opt}} = \sqrt{J_L / J_m}$.</li><li>Pencegahan kekeliruan: memilih $i_{\text{opt}}$ tanpa mengecek apakah putaran motor yang dibutuhkan melampaui batas maksimum 3.000 rpm.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio optimal inersia $i_{\text{opt}} = \sqrt{J_L / J_m}$ (abaikan inersia gearbox dan gesekan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $i_{\text{opt}} = \sqrt{J_L / J_m}$; 2. Pilih rasio standar katalog terdekat; 3. Pastikan kecepatan motor $n_m = i \cdot n_L$ tidak melampaui kecepatan maksimum motor atau gearbox.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor berinersia $J_m=0{,}5\times 10^{-4}$ kg·m² menggerakkan meja putar $J_L=0{,}018$ kg·m². Hitung rasio optimal teoretis. <em>Kunci singkat:</em> $i_{\text{opt}}=\sqrt{360}\approx 19{,}0$ (pilih rasio standar 20:1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi simultan bersama rasio harga sabuk-pulley bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Gearbox planetari, heliks, dan worm (cacing)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh backlash terhadap akurasi bolak-balik</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $i_{\text{opt}}$ tanpa mengecek apakah putaran motor yang dibutuhkan melampaui batas maksimum 3.000 rpm.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh backlash terhadap akurasi bolak-balik</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pengaruh backlash terhadap akurasi bolak-balik dalam konteks pemilihan gearbox dan transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi spesifikasi celah sudut (arcmin) gearbox menjadi galat posisi linear atau tangensial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pengaruh backlash terhadap akurasi bolak-balik.</li><li>Verifikasi teknis: ubah backlash dari arcmin ke radian.</li><li>Pencegahan kekeliruan: mengabaikan backlash saat membalik arah gerakan sehingga ketelitian berulang mesin jauh lebih buruk daripada resolusi encoder.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat busur linear $\Delta s = r \cdot \theta_{\text{rad}}$ dengan $1\text{ arcmin} = \frac{\pi}{180 \times 60}$ rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah backlash dari arcmin ke radian; 2. Kalikan dengan panjang lengan atau jari-jari pulley keluaran; 3. Bandingkan terhadap anggaran toleransi posisi mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lengan robot sepanjang $r=0{,}5$ m memakai gearbox dengan backlash $10$ arcmin. Hitung simpangan posisi maksimum di ujung lengan akibat backlash saja. <em>Kunci singkat:</em> $\theta=0{,}00291$ rad; $\Delta s \approx 1{,}45$ mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teknik kompensasi backlash perangkat lunak CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rasio optimal pencocokan inersia</em>, subbab ini menjadi fondasi langsung untuk <em>Sabuk bergigi, pulley, dan kopling fleksibel</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan backlash saat membalik arah gerakan sehingga ketelitian berulang mesin jauh lebih buruk daripada resolusi encoder.</p>

  </details>

  <details>
  <summary><h3>D. Sabuk bergigi, pulley, dan kopling fleksibel</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sabuk bergigi, pulley, dan kopling fleksibel dalam konteks pemilihan gearbox dan transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan transmisi sabuk timing untuk pergeseran jarak sumbu paralel tanpa selip.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sabuk bergigi, pulley, dan kopling fleksibel.</li><li>Verifikasi teknis: tentukan rasio kecepatan dan jarak sumbu.</li><li>Pencegahan kekeliruan: menarik tegangan sabuk timing terlalu kencang sehingga bantalan depan poros motor cepat aus akibat beban radial berlebih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kecepatan pulley $i = d_2 / d_1 = z_2 / z_1$ dengan $z$ jumlah gigi pulley.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio kecepatan dan jarak sumbu; 2. Pilih profil sabuk (HTD/GT) sesuai torsi desain dan faktor kejut; 3. Periksa gaya radial terhadap batas bantalan poros motor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulley motor memiliki $z_1=20$ gigi dan pulley beban $z_2=60$ gigi. Jika torsi motor $4$ N·m dan efisiensi sabuk $0{,}97$, hitung rasio dan torsi beban. <em>Kunci singkat:</em> $i=3$; $T_L=11{,}64$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain tegangan awal sabuk-V gesek biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh backlash terhadap akurasi bolak-balik</em>, subbab ini menjadi fondasi langsung untuk <em>Beban radial, aksial, dan umur pakai bantalan gearbox</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik tegangan sabuk timing terlalu kencang sehingga bantalan depan poros motor cepat aus akibat beban radial berlebih.</p>

  </details>

  <details>
  <summary><h3>E. Beban radial, aksial, dan umur pakai bantalan gearbox</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau beban radial, aksial, dan umur pakai bantalan gearbox dalam konteks pemilihan gearbox dan transmisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa gaya samping dari pulley atau sproket aman bagi poros keluaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai beban radial, aksial, dan umur pakai bantalan gearbox.</li><li>Verifikasi teknis: hitung gaya radial $F_r = 2 T / d_p$ (dikali faktor tegangan sabuk).</li><li>Pencegahan kekeliruan: memasang pulley tepat di ujung terjauh poros motor sehingga momen lentur melebihi batas katalog.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umur bantalan $L_{10} = (C / P)^3$ dalam juta putaran untuk bantalan bola ($p=3$) dengan $C$ rating dinamis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya radial $F_r = 2 T / d_p$ (dikali faktor tegangan sabuk); 2. Cek titik kerja gaya terhadap jarak aman dari flens; 3. Bandingkan beban ekivalen $P$ terhadap grafik beban poros katalog.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulley berdiameter pitch $d_p=0{,}08$ m mentransmisikan torsi $T=16$ N·m dengan faktor tarikan sabuk $1{,}5$. Hitung gaya radial pada poros. <em>Kunci singkat:</em> $F_r = (2\times 16/0{,}08)\times 1{,}5 = 600$ N.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan beban aksial gabungan bantalan rol tirus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sabuk bergigi, pulley, dan kopling fleksibel</em>, subbab ini menjadi fondasi langsung untuk <em>Topologi penyearah, bus DC, dan inverter IGBT/MOSFET</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pulley tepat di ujung terjauh poros motor sehingga momen lentur melebihi batas katalog.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Penggerak daya (drive), PWM, dan EMI</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penggerak daya (drive), PWM, dan EMI secara runtut melalui: Topologi penyearah, bus DC, dan inverter IGBT/MOSFET, Modulasi PWM, frekuensi pembawa, dan rugi switching, Pengelolaan energi regeneratif dan resistor pengereman, Arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran, Filter EMI, pentanahan panel, dan pemisahan jalur kabel. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Topologi penyearah, bus DC, dan inverter IGBT/MOSFET</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau topologi penyearah, bus dc, dan inverter igbt/mosfet dalam konteks penggerak daya (drive), pwm, dan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan aliran energi dari suplai AC/DC menuju tiga fasa motor melalui sakelar semikonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai topologi penyearah, bus dc, dan inverter igbt/mosfet.</li><li>Verifikasi teknis: identifikasi tegangan suplai AC saluran.</li><li>Pencegahan kekeliruan: mengasumsikan tegangan bus DC hanya 400 V sehingga salah memilih kapasitor bus dan resistor rem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan bus DC ideal dari penyearah tiga fasa $V_{dc} \approx \sqrt{2}\,V_{LL} \approx 1{,}35\,V_{LL}$ (rata-rata gelombang penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi tegangan suplai AC saluran; 2. Hitung tegangan bus DC nominal tanpa beban ($\sqrt{2}\,V_{LL}$); 3. Pilih peringkat tegangan IGBT/MOSFET dengan margin aman minimal $1{,}5\times V_{dc}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Drive tiga fasa dicatu jala-jala $V_{LL}=400$ V RMS. Hitung tegangan puncak bus DC tanpa beban. <em>Kunci singkat:</em> $V_{dc,\text{peak}} = 400\sqrt{2} \approx 566$ V.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan topologi inverter multilevel NPC tegangan menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Beban radial, aksial, dan umur pakai bantalan gearbox</em>, subbab ini menjadi fondasi langsung untuk <em>Modulasi PWM, frekuensi pembawa, dan rugi switching</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tegangan bus DC hanya 400 V sehingga salah memilih kapasitor bus dan resistor rem.</p>

  </details>

  <details>
  <summary><h3>B. Modulasi PWM, frekuensi pembawa, dan rugi switching</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau modulasi pwm, frekuensi pembawa, dan rugi switching dalam konteks penggerak daya (drive), pwm, dan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan kehalusan arus motor, kebisingan audio, dan panas switching pada drive.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai modulasi pwm, frekuensi pembawa, dan rugi switching.</li><li>Verifikasi teknis: tetapkan frekuensi switching di atas 12–16 kHz hanya bila bising audio kritis.</li><li>Pencegahan kekeliruan: menaikkan frekuensi PWM maksimum pada kabel motor panjang sehingga isolasi lilitan cepat rusak oleh lonjakan tegangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi switching $P_{\text{sw}} \propto f_{\text{sw}} \cdot V_{dc} \cdot I$; frekuensi pembawa umum 4–16 kHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan frekuensi switching di atas 12–16 kHz hanya bila bising audio kritis; 2. Terapkan derating arus drive saat frekuensi PWM dinaikkan; 3. Evaluasi panjang kabel terhadap efek refleksi tegangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah drive memiliki rugi switching 45 W pada $f_{\text{sw}}=4$ kHz. Perkirakan rugi switching jika dinaikkan menjadi $12$ kHz pada arus dan tegangan sama. <em>Kunci singkat:</em> Sekitar $3 \times 45 = 135$ W.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup algoritma Space Vector PWM tingkat register DSP.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Topologi penyearah, bus DC, dan inverter IGBT/MOSFET</em>, subbab ini menjadi fondasi langsung untuk <em>Pengelolaan energi regeneratif dan resistor pengereman</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan frekuensi PWM maksimum pada kabel motor panjang sehingga isolasi lilitan cepat rusak oleh lonjakan tegangan.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan energi regeneratif dan resistor pengereman</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pengelolaan energi regeneratif dan resistor pengereman dalam konteks penggerak daya (drive), pwm, dan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi kinetik pengereman dan memilih ukuran resistor rem dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pengelolaan energi regeneratif dan resistor pengereman.</li><li>Verifikasi teknis: hitung $E_k$ saat deselerasi dari $\omega_{\text{max}}$ ke nol.</li><li>Pencegahan kekeliruan: memasang resistor rem berhambatan lebih kecil dari nilai minimum katalog sehingga transistor chopper langsung rusak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik rotor+beban $E_k = \frac{1}{2} J_{\text{tot}} \omega^2$; daya rata-rata rem $P_{\text{avg}} = E_k / t_{\text{siklus}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $E_k$ saat deselerasi dari $\omega_{\text{max}}$ ke nol; 2. Kurangi rugi mekanik yang membantu pengereman; 3. Pilih nilai resistansi dalam rentang minimum-maksimum katalog drive dan rating watt sesuai daya rata-rata siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inersia total $J=0{,}05$ kg·m² diperlambat dari $\omega=200$ rad/s ke diam setiap 10 detik. Hitung energi kinetik dan daya rata-rata pengereman ideal. <em>Kunci singkat:</em> $E_k=1.000$ J; $P_{\text{avg}}=100$ W.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain konverter regeneratif aktif ke jala-jala (AFE).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Modulasi PWM, frekuensi pembawa, dan rugi switching</em>, subbab ini menjadi fondasi langsung untuk <em>Arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor rem berhambatan lebih kecil dari nilai minimum katalog sehingga transistor chopper langsung rusak.</p>

  </details>

  <details>
  <summary><h3>D. Arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran dalam konteks penggerak daya (drive), pwm, dan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memitigasi lonjakan tegangan $dv/dt$ pada motor yang terhubung dengan kabel panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran.</li><li>Verifikasi teknis: jaga kabel motor sependek mungkin.</li><li>Pencegahan kekeliruan: mengabaikan panjang kabel motor saat memasang beberapa mesin besar dari satu ruang panel jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kabel kritis bergantung pada waktu naik pulsa $t_r$ drive modern; refleksi dapat mendekati $2 V_{dc}$ di terminal motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jaga kabel motor sependek mungkin; 2. Gunakan kabel VFD berpelindung dan motor berisolasi inverter-duty; 3. Tambahkan reaktor keluaran AC atau filter $dv/dt$ bila panjang kabel melebihi batas katalog (umumnya 15–30 m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Drive dengan $V_{dc}=566$ V mengirim pulsa tajam ke kabel 40 m tanpa filter. Hitung batas tegangan puncak akibat refleksi gelombang penuh ideal. <em>Kunci singkat:</em> Mendekati $2 \times 566 = 1.132$ V di terminal motor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan impedansi karakteristik saluran transmisi frekuensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengelolaan energi regeneratif dan resistor pengereman</em>, subbab ini menjadi fondasi langsung untuk <em>Filter EMI, pentanahan panel, dan pemisahan jalur kabel</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panjang kabel motor saat memasang beberapa mesin besar dari satu ruang panel jauh.</p>

  </details>

  <details>
  <summary><h3>E. Filter EMI, pentanahan panel, dan pemisahan jalur kabel</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau filter emi, pentanahan panel, dan pemisahan jalur kabel dalam konteks penggerak daya (drive), pwm, dan emi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah gangguan elektromagnetik dari drive merusak pembacaan sensor atau komunikasi PLC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai filter emi, pentanahan panel, dan pemisahan jalur kabel.</li><li>Verifikasi teknis: pasang filter EMI di sisi masukan drive sedekat mungkin dengan titik masuk daya.</li><li>Pencegahan kekeliruan: mengikat kabel motor PWM dan kabel sensor analog bersamaan di dalam satu ducting panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi jalur: daya tinggi (AC/motor), sinyal kontrol 24 V, dan sinyal analog/encoder tegangan rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang filter EMI di sisi masukan drive sedekat mungkin dengan titik masuk daya; 2. Gunakan pelat belakang (backplate) logam konduktif yang terikat baik ke PE; 3. Pisahkan kabel daya dan kabel sinyal sejajar dengan jarak minimal 20 cm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur kabel encoder terpaksa melintasi jalur kabel motor VFD berdaya tinggi. Tentukan sudut persilangan terbaik dan alasan fisikanya. <em>Kunci singkat:</em> Persilangan tegak lurus $90^\circ$ untuk meminimalkan kopling induktif timbal balik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kepatuhan ruang anechoic CISPR 11 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arus bocor kapasitif, refleksi tegangan, dan reaktor keluaran</em>, subbab ini menjadi fondasi langsung untuk <em>Pensinyalan diferensial RS-422 vs single-ended HTL</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikat kabel motor PWM dan kabel sensor analog bersamaan di dalam satu ducting panjang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pengkabelan umpan balik kebal derau</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengkabelan umpan balik kebal derau secara runtut melalui: Pensinyalan diferensial RS-422 vs single-ended HTL, Terminasi perisai 360 derajat dan pencegahan ground loop, Jatuh tegangan kabel daya motor dan sensor Hall, Manajemen konektor, strain relief, dan kabel drag-chain, Verifikasi sinyal umpan balik dengan osiloskop. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Pensinyalan diferensial RS-422 vs single-ended HTL</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pensinyalan diferensial rs-422 vs single-ended htl dalam konteks pengkabelan umpan balik kebal derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antarmuka elektrik encoder yang tahan terhadap gangguan tegangan mode bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pensinyalan diferensial rs-422 vs single-ended htl.</li><li>Verifikasi teknis: pilih RS-422 untuk kabel di atas 2 m atau lingkungan VFD.</li><li>Pencegahan kekeliruan: memasang kabel single-ended panjang pada frekuensi pulsa tinggi sehingga hitungan posisi melenceng diam-diam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial RS-422 ($A/\bar{A}, B/\bar{B}, Z/\bar{Z}$) menolak derau mode bersama melalui pengurangan tegangan pasangan terpilin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih RS-422 untuk kabel di atas 2 m atau lingkungan VFD; 2. Gunakan pasangan terpilin (twisted pair) untuk tiap pasang sinyal; 3. Pasang resistor terminasi $120\ \Omega$ di ujung penerima drive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel encoder 15 m membentang di dekat panel servo 5 kW. Antarmuka mana yang lebih aman dibanding open-collector 24 V? <em>Kunci singkat:</em> RS-422 diferensial dengan pasangan terpilin berpelindung.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain sirkuit penerima diferensial diskrit pada PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Filter EMI, pentanahan panel, dan pemisahan jalur kabel</em>, subbab ini menjadi fondasi langsung untuk <em>Terminasi perisai 360 derajat dan pencegahan ground loop</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kabel single-ended panjang pada frekuensi pulsa tinggi sehingga hitungan posisi melenceng diam-diam.</p>

  </details>

  <details>
  <summary><h3>B. Terminasi perisai 360 derajat dan pencegahan ground loop</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau terminasi perisai 360 derajat dan pencegahan ground loop dalam konteks pengkabelan umpan balik kebal derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pengikatan perisai (shield) yang benar agar tidak menciptakan arus sirkulasi tanah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai terminasi perisai 360 derajat dan pencegahan ground loop.</li><li>Verifikasi teknis: gunakan klem perisai 360° (bukan pigtail panjang) pada sisi drive.</li><li>Pencegahan kekeliruan: menghubungkan kedua ujung perisai kabel encoder analog tanpa menyamakan potensial ground panel dan rangka mesin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ground loop terjadi saat kedua ujung perisai terhubung ke potensi tanah berbeda sehingga mengalirkan arus pengganggu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan klem perisai 360° (bukan pigtail panjang) pada sisi drive; 2. Pada kabel frekuensi rendah, ikat perisai di satu ujung saja (sisi drive); 3. Pastikan bodi motor memiliki ikatan PE kuat yang terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi memelintir anyaman perisai sepanjang 15 cm (pigtail) sebelum masuk ke terminal PE. Apa dampak utamanya terhadap noise frekuensi tinggi? <em>Kunci singkat:</em> Induktansi pigtail memperburuk impedansi perisai sehingga derau PWM tetap lolos.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji impedansi transfer kabel menurut IEC 62153.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pensinyalan diferensial RS-422 vs single-ended HTL</em>, subbab ini menjadi fondasi langsung untuk <em>Jatuh tegangan kabel daya motor dan sensor Hall</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua ujung perisai kabel encoder analog tanpa menyamakan potensial ground panel dan rangka mesin.</p>

  </details>

  <details>
  <summary><h3>C. Jatuh tegangan kabel daya motor dan sensor Hall</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau jatuh tegangan kabel daya motor dan sensor hall dalam konteks pengkabelan umpan balik kebal derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas penampang kabel agar tegangan terminal motor tetap dalam toleransi kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai jatuh tegangan kabel daya motor dan sensor hall.</li><li>Verifikasi teknis: hitung panjang lintasan satu arah $L$.</li><li>Pencegahan kekeliruan: memakai panjang satu arah saja tanpa faktor $2$ untuk jalur pergi-pulang kabel DC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jatuh tegangan DC dua arah: $\Delta V = 2 I R_{\text{kabel}} = 2 I \rho L / A$ dengan $\rho_{\text{Cu}} \approx 0{,}0175\ \Omega\cdot\text{mm}^2/\text{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang lintasan satu arah $L$; 2. Gunakan resistivitas tembaga untuk luas penampang kandidat $A$; 3. Jaga $\Delta V \le 3$–$5\%$ dari tegangan suplai nominal pada arus beban penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor DC 24 V menarik 10 A melalui kabel sepanjang $L=10$ m dengan $A=1{,}5\ \text{mm}^2$. Hitung jatuh tegangan bolak-balik. <em>Kunci singkat:</em> $\Delta V = 2\times 10\times 0{,}0175\times 10/1{,}5 \approx 2{,}33$ V ($9{,}7\%$, terlalu besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan ampacity kabel akibat suhu ambien tinggi di dalam bundel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Terminasi perisai 360 derajat dan pencegahan ground loop</em>, subbab ini menjadi fondasi langsung untuk <em>Manajemen konektor, strain relief, dan kabel drag-chain</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai panjang satu arah saja tanpa faktor $2$ untuk jalur pergi-pulang kabel DC.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen konektor, strain relief, dan kabel drag-chain</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau manajemen konektor, strain relief, dan kabel drag-chain dalam konteks pengkabelan umpan balik kebal derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan spesifikasi kabel lentur untuk sumbu bergerak berulang agar inti tembaga tidak patah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai manajemen konektor, strain relief, dan kabel drag-chain.</li><li>Verifikasi teknis: bedakan kabel instalasi tetap dan kabel rantai energi (drag chain).</li><li>Pencegahan kekeliruan: menggunakan kabel NYAF kaku biasa di dalam rantai kabel CNC sehingga putus di tengah operasi dalam hitungan bulan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel continuous-flex memakai untaian kawat sangat halus dan jaket PUR/TPE dengan radius tekuk minimum ($R_{\text{min}} \approx 7{,}5$–$10 \times D$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan kabel instalasi tetap dan kabel rantai energi (drag chain); 2. Pastikan radius tekuk rantai melebihi batas minimum kabel; 3. Pasang klem pelepas regangan (strain relief) tepat di kedua ujung diam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kabel encoder berdiameter luar $D=8$ mm dipasang pada drag-chain dengan faktor radius minimum $10D$. Hitung radius tekuk minimum rantai. <em>Kunci singkat:</em> $R_{\text{min}} = 80$ mm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian siklus lentur jutaan kali di pabrik kabel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Jatuh tegangan kabel daya motor dan sensor Hall</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi sinyal umpan balik dengan osiloskop</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kabel NYAF kaku biasa di dalam rantai kabel CNC sehingga putus di tengah operasi dalam hitungan bulan.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi sinyal umpan balik dengan osiloskop</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau verifikasi sinyal umpan balik dengan osiloskop dalam konteks pengkabelan umpan balik kebal derau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis kualitas gelombang kuadratur dan keberadaan lonjakan transien saat motor berbeban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai verifikasi sinyal umpan balik dengan osiloskop.</li><li>Verifikasi teknis: rekam kanal A dan B saat motor diputar lambat tanpa beban lalu saat drive aktif.</li><li>Pencegahan kekeliruan: menguji encoder hanya saat motor mati sehingga gangguan akibat pensaklaran drive tidak pernah terlihat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal A dan B ideal memiliki duty cycle $50\%$ dan beda fasa tepat $90^\circ$ elektrik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam kanal A dan B saat motor diputar lambat tanpa beban lalu saat drive aktif; 2. Periksa tinggi amplitudo, waktu naik, dan derau ringing; 3. Pastikan pulsa indeks Z muncul tepat satu kali per putaran mekanik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tampilan osiloskop, pulsa A memiliki amplitudo 5 V saat drive idle tetapi muncul lonjakan spike 3 V saat PWM aktif. Apa dugaan penyebab utama? <em>Kunci singkat:</em> Kopling EMI dari kabel motor PWM atau terminasi perisai yang buruk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis protokol digital dengan logic analyzer lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Manajemen konektor, strain relief, dan kabel drag-chain</em>, subbab ini menjadi fondasi langsung untuk <em>Standar kelas efisiensi IEC 60034-30-1 (IE1–IE4)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji encoder hanya saat motor mati sehingga gangguan akibat pensaklaran drive tidak pernah terlihat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Efisiensi energi dan kelas IE1–IE4</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Efisiensi energi dan kelas IE1–IE4 secara runtut melalui: Standar kelas efisiensi IEC 60034-30-1 (IE1–IE4), Penghematan energi beban torsi kuadratik dengan VFD, Pengaruh faktor beban dan faktor daya ($\cos\varphi$), Audit rugi energi pada transmisi dan pengereman mekanik, Perhitungan payback period penggantian motor efisiensi tinggi. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Standar kelas efisiensi IEC 60034-30-1 (IE1–IE4)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau standar kelas efisiensi iec 60034-30-1 (ie1–ie4) dalam konteks efisiensi energi dan kelas ie1–ie4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan klasifikasi efisiensi motor induksi tiga fasa dari IE1 hingga super-premium IE4.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai standar kelas efisiensi iec 60034-30-1 (ie1–ie4).</li><li>Verifikasi teknis: cek daya nominal dan jumlah kutub motor pada pelat nama.</li><li>Pencegahan kekeliruan: menganggap motor IE4 selalu memberi penghematan besar pada aplikasi yang hanya menyala 100 jam per tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi total motor $P_{\text{loss}} = P_{cu1} + P_{cu2} + P_{\text{fe}} + P_{\text{fw}} + P_{\text{stray}}$ menentukan efisiensi $\eta = P_{\text{out}}/(P_{\text{out}}+P_{\text{loss}})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek daya nominal dan jumlah kutub motor pada pelat nama; 2. Bandingkan efisiensi katalog terhadap ambang IE3/IE4 untuk ukuran tersebut; 3. Prioritaskan kelas lebih tinggi untuk motor yang beroperasi $>4.000$ jam/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 11 kW meningkat efisiensinya dari $89{,}0\%$ (IE1) ke $92{,}6\%$ (IE3). Hitung penurunan rugi daya listrik pada beban penuh. <em>Kunci singkat:</em> $P_{\text{in}}$ turun dari $12{,}36$ kW ke $11{,}88$ kW (hemat $0{,}48$ kW).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur uji rugi tambahan di laboratorium dinamometer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi sinyal umpan balik dengan osiloskop</em>, subbab ini menjadi fondasi langsung untuk <em>Penghematan energi beban torsi kuadratik dengan VFD</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap motor IE4 selalu memberi penghematan besar pada aplikasi yang hanya menyala 100 jam per tahun.</p>

  </details>

  <details>
  <summary><h3>B. Penghematan energi beban torsi kuadratik dengan VFD</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau penghematan energi beban torsi kuadratik dengan vfd dalam konteks efisiensi energi dan kelas ie1–ie4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan hukum afinitas pompa dan kipas untuk menghitung potensi penghematan daya VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai penghematan energi beban torsi kuadratik dengan vfd.</li><li>Verifikasi teknis: konfirmasi jenis beban (torsi kuadratik seperti kipas/pompa sentrifugal).</li><li>Pencegahan kekeliruan: menerapkan rumus pangkat tiga ($n^3$) pada beban torsi konstan seperti konveyor atau lift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum afinitas ideal: $Q \propto n$, $H \propto n^2$, dan daya poros $P \propto n^3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konfirmasi jenis beban (torsi kuadratik seperti kipas/pompa sentrifugal); 2. Tentukan rasio kecepatan operasi $n_2/n_1$; 3. Hitung daya baru $P_2 = P_1 (n_2/n_1)^3$ lalu kurangi rugi VFD sekitar 2–4%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas 10 kW dijalankan pada $80\%$ kecepatan nominal melalui VFD menggantikan peredam damper mekanik. Hitung perkiraan daya poros ideal baru. <em>Kunci singkat:</em> $P_2 = 10 \times 0{,}8^3 = 5{,}12$ kW (hemat hampir $49\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pompa dengan static head tinggi yang menggeser kurva efisiensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Standar kelas efisiensi IEC 60034-30-1 (IE1–IE4)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh faktor beban dan faktor daya ($\cos\varphi$)</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus pangkat tiga ($n^3$) pada beban torsi konstan seperti konveyor atau lift.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh faktor beban dan faktor daya ($\cos\varphi$)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pengaruh faktor beban dan faktor daya ($\cos\varphi$) dalam konteks efisiensi energi dan kelas ie1–ie4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak motor berukuran terlalu besar terhadap penurunan efisiensi dan faktor daya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pengaruh faktor beban dan faktor daya ($\cos\varphi$).</li><li>Verifikasi teknis: ukur arus aktual dan daya nyata saat proses berjalan normal.</li><li>Pencegahan kekeliruan: selalu menggandakan rating motor demi rasa aman berlebih tanpa memikirkan penurunan faktor daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor daya $\cos\varphi = P / S$ turun drastis bila motor induksi bekerja di bawah $40$–$50\%$ beban penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus aktual dan daya nyata saat proses berjalan normal; 2. Hitung rasio beban $LF = P_{\text{aktual}}/P_{\text{rated}}$; 3. Evaluasi penggantian ke ukuran lebih sesuai bila $LF < 0{,}4$ secara permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 30 kW dipasang untuk beban kontinu hanya 9 kW ($LF=0{,}30$). Mengapa kondisi ini merugikan instalasi listrik pabrik? <em>Kunci singkat:</em> Rugi inti relatif tetap tinggi, efisiensi turun, dan faktor daya rendah menambah arus reaktif saluran.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan bank kapasitor otomatis (APFC) gardu pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penghematan energi beban torsi kuadratik dengan VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Audit rugi energi pada transmisi dan pengereman mekanik</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menggandakan rating motor demi rasa aman berlebih tanpa memikirkan penurunan faktor daya.</p>

  </details>

  <details>
  <summary><h3>D. Audit rugi energi pada transmisi dan pengereman mekanik</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau audit rugi energi pada transmisi dan pengereman mekanik dalam konteks efisiensi energi dan kelas ie1–ie4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi titik pemborosan daya di luar motor seperti sabuk selip dan pengereman berulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai audit rugi energi pada transmisi dan pengereman mekanik.</li><li>Verifikasi teknis: kalikan efisiensi tiap elemen sepanjang rantai daya.</li><li>Pencegahan kekeliruan: berfokus mengejar tambahan 1% efisiensi motor sambil membiarkan gearbox worm membuang 40% energi sebagai panas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi sistem total $\eta_{\text{sys}} = \eta_{\text{drive}} \times \eta_{\text{motor}} \times \eta_{\text{transmisi}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan efisiensi tiap elemen sepanjang rantai daya; 2. Cari mata rantai dengan efisiensi terendah (sering kali gearbox worm atau katup throttling); 3. Kuantifikasi potensi perbaikan per tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memakai VFD ($\eta=0{,}97$), motor IE3 ($\eta=0{,}92$), dan gearbox worm ($\eta=0{,}58$). Hitung efisiensi sistem total. <em>Kunci singkat:</em> $\eta_{\text{sys}} = 0{,}97 \times 0{,}92 \times 0{,}58 \approx 51{,}8\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit kebocoran udara terkompresi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh faktor beban dan faktor daya ($\cos\varphi$)</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan payback period penggantian motor efisiensi tinggi</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Berfokus mengejar tambahan 1% efisiensi motor sambil membiarkan gearbox worm membuang 40% energi sebagai panas.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan payback period penggantian motor efisiensi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau perhitungan payback period penggantian motor efisiensi tinggi dalam konteks efisiensi energi dan kelas ie1–ie4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelayakan finansial retrofit motor IE1 ke IE3/IE4 atau penambahan VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai perhitungan payback period penggantian motor efisiensi tinggi.</li><li>Verifikasi teknis: hitung selisih harga beli dan biaya instalasi $\Delta C$.</li><li>Pencegahan kekeliruan: lupa memasukkan biaya pemasangan ulang mekanik dan penyelarasan poros (alignment) dalam total investasi retrofit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode balik modal sederhana $PB = \Delta C_{\text{investasi}} / \Delta C_{\text{energi/tahun}}$ (dalam tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih harga beli dan biaya instalasi $\Delta C$; 2. Kalikan penghematan kW dengan jam kerja tahunan dan tarif listrik; 3. Evaluasi apakah $PB$ berada di bawah batas kebijakan pabrik (umumnya 2–3 tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih biaya upgrade ke motor IE3 adalah Rp4.000.000 dengan penghematan daya $0{,}5$ kW selama $5.000$ jam/tahun pada tarif Rp1.500/kWh. Hitung payback sederhana. <em>Kunci singkat:</em> Hemat Rp3.750.000/thn; $PB \approx 1{,}07$ tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup skema insentif efisiensi energi pemerintah atau pajak karbon.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Audit rugi energi pada transmisi dan pengereman mekanik</em>, subbab ini menjadi fondasi langsung untuk <em>Metode pendinginan IC411, IC416, dan IC01 menurut IEC</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan biaya pemasangan ulang mekanik dan penyelarasan poros (alignment) dalam total investasi retrofit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pendinginan dan derating ketinggian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pendinginan dan derating ketinggian secara runtut melalui: Metode pendinginan IC411, IC416, dan IC01 menurut IEC, Kelas isolasi B, F, dan H serta batas kenaikan suhu, Derating suhu ambien dan ketinggian lokasi instalasi, Tingkat proteksi debu dan air (IP Rating), Resistansi termal dan konstanta waktu pemanasan motor. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Metode pendinginan IC411, IC416, dan IC01 menurut IEC</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau metode pendinginan ic411, ic416, dan ic01 menurut iec dalam konteks pendinginan dan derating ketinggian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem pendinginan motor yang sesuai saat dioperasikan pada kecepatan rendah atau beban berat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai metode pendinginan ic411, ic416, dan ic01 menurut iec.</li><li>Verifikasi teknis: evaluasi apakah motor sering bekerja di bawah 50% kecepatan nominal dengan torsi tinggi.</li><li>Pencegahan kekeliruan: mengasumsikan motor VFD dapat berjalan 5 Hz torsi 100% terus-menerus tanpa kipas bantu terpisah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IC411 (TEFC, kipas terpasang di poros), IC416 (kipas bantu listrik independen), IC410 (tanpa kipas, konveksi alami).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah motor sering bekerja di bawah 50% kecepatan nominal dengan torsi tinggi; 2. Jika kipas poros IC411 melambat, aliran udara turun tajam; 3. Tambahkan forced ventilation IC416 untuk operasi torsi penuh kecepatan rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor induksi IC411 dijalankan terus-menerus pada 15 Hz dengan torsi penuh untuk menggerakkan mixer kental. Apa risiko termal utamanya? <em>Kunci singkat:</em> Aliran udara kipas poros turun drastis sehingga motor overheat; perlu IC416 atau derating torsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas motor berpendingin cairan (water jacket) khusus spindle CNC besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan payback period penggantian motor efisiensi tinggi</em>, subbab ini menjadi fondasi langsung untuk <em>Kelas isolasi B, F, dan H serta batas kenaikan suhu</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan motor VFD dapat berjalan 5 Hz torsi 100% terus-menerus tanpa kipas bantu terpisah.</p>

  </details>

  <details>
  <summary><h3>B. Kelas isolasi B, F, dan H serta batas kenaikan suhu</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kelas isolasi b, f, dan h serta batas kenaikan suhu dalam konteks pendinginan dan derating ketinggian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kelas isolasi lilitan stator dengan margin umur pakai termal isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kelas isolasi b, f, dan h serta batas kenaikan suhu.</li><li>Verifikasi teknis: identifikasi kelas isolasi dan kelas kenaikan suhu ($\Delta T$) pada pelat nama.</li><li>Pencegahan kekeliruan: mengabaikan suhu ambien di dalam ruang mesin tertutup yang mencapai $50$–$55^\circ\text{C}$ saat musim kemarau.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu maksimum isolasi: Kelas B ($130^\circ\text{C}$), Kelas F ($155^\circ\text{C}$), Kelas H ($180^\circ\text{C}$) pada ambien $40^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kelas isolasi dan kelas kenaikan suhu ($\Delta T$) pada pelat nama; 2. Jaga margin termal (motor kelas F yang dirancang untuk kenaikan suhu kelas B lebih awet); 3. Ingat aturan praktis: setiap kenaikan $10^\circ\text{C}$ di atas batas memotong umur isolasi setengahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor isolasi kelas F dijalankan dengan suhu hot-spot aktual $165^\circ\text{C}$ ($10^\circ\text{C}$ di atas batas). Bagaimana dampaknya terhadap umur isolasi? <em>Kunci singkat:</em> Umur pakai isolasi turun kira-kira menjadi $50\%$ dari umur desain.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis Arrhenius kimiawi pernis isolasi tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Metode pendinginan IC411, IC416, dan IC01 menurut IEC</em>, subbab ini menjadi fondasi langsung untuk <em>Derating suhu ambien dan ketinggian lokasi instalasi</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suhu ambien di dalam ruang mesin tertutup yang mencapai $50$–$55^\circ\text{C}$ saat musim kemarau.</p>

  </details>

  <details>
  <summary><h3>C. Derating suhu ambien dan ketinggian lokasi instalasi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau derating suhu ambien dan ketinggian lokasi instalasi dalam konteks pendinginan dan derating ketinggian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor penurunan kapasitas daya saat motor dipasang di tempat panas atau dataran tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai derating suhu ambien dan ketinggian lokasi instalasi.</li><li>Verifikasi teknis: ukur suhu ruang operasi aktual maksimum.</li><li>Pencegahan kekeliruan: memasang motor standar tanpa derating di area oven panas atau pabrik dataran tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambien standar IEC 60034-1 adalah $40^\circ\text{C}$ dan ketinggian $\le 1.000$ mdpl; di atas itu udara tipis menurunkan pendinginan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur suhu ruang operasi aktual maksimum; 2. Terapkan faktor derating ambien (sekitar $0{,}92$ pada $50^\circ\text{C}$) dan ketinggian (sekitar $-1\%$ per $100$ m di atas $1.000$ mdpl); 3. Kalikan kedua faktor untuk daya kontinu efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 10 kW dipasang pada ambien $50^\circ\text{C}$ ($k_T=0{,}92$) dan ketinggian $2.000$ mdpl ($k_h=0{,}90$). Hitung daya keluaran maksimum aman. <em>Kunci singkat:</em> $P_{\text{eff}} = 10 \times 0{,}92 \times 0{,}90 = 8{,}28$ kW.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ruang panel ber-AC atau heat exchanger eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kelas isolasi B, F, dan H serta batas kenaikan suhu</em>, subbab ini menjadi fondasi langsung untuk <em>Tingkat proteksi debu dan air (IP Rating)</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang motor standar tanpa derating di area oven panas atau pabrik dataran tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Tingkat proteksi debu dan air (IP Rating)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau tingkat proteksi debu dan air (ip rating) dalam konteks pendinginan dan derating ketinggian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kode IP casing motor sesuai paparan lingkungan kerja industri.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai tingkat proteksi debu dan air (ip rating).</li><li>Verifikasi teknis: nilai paparan debu konduktif, serbuk kayu, atau pencucian bertekanan (washdown).</li><li>Pencegahan kekeliruan: menempatkan motor IP20 terbuka di area bengkel gerinda logam yang penuh debu besi konduktif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IP54 (tahan debu terbatas dan percikan air), IP55 (semprotan air ringan), IP65/IP66 (kedap debu dan semprotan kuat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai paparan debu konduktif, serbuk kayu, atau pencucian bertekanan (washdown); 2. Pilih IP55 minimum untuk area luar ruangan; 3. Pastikan lubang drainase kondensasi terbuka di titik terendah bila lokasi lembap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pabrik makanan melakukan pencucian mesin setiap malam dengan semprotan air bertekanan. Apakah motor IP44 memadai? <em>Kunci singkat:</em> Tidak; minimum IP65/IP66 dengan bodi baja tahan karat atau pelapis anti-korosi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi ATEX/IECEx untuk atmosfer gas eksplosif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Derating suhu ambien dan ketinggian lokasi instalasi</em>, subbab ini menjadi fondasi langsung untuk <em>Resistansi termal dan konstanta waktu pemanasan motor</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan motor IP20 terbuka di area bengkel gerinda logam yang penuh debu besi konduktif.</p>

  </details>

  <details>
  <summary><h3>E. Resistansi termal dan konstanta waktu pemanasan motor</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau resistansi termal dan konstanta waktu pemanasan motor dalam konteks pendinginan dan derating ketinggian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan waktu yang dibutuhkan suhu lilitan untuk mencapai kesetimbangan termal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai resistansi termal dan konstanta waktu pemanasan motor.</li><li>Verifikasi teknis: gunakan nilai konstanta waktu termal $\tau_{\text{th}}$ katalog (umumnya 15–60 menit untuk motor rangka menengah).</li><li>Pencegahan kekeliruan: menguji beban puncak selama 5 menit lalu menyimpulkan motor aman untuk operasi kontinu 8 jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model orde satu: $\Delta T(t) = \Delta T_{\text{ss}} (1 - e^{-t/\tau_{\text{th}}})$ dengan $\tau_{\text{th}} = C_{\text{th}} R_{\text{th}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai konstanta waktu termal $\tau_{\text{th}}$ katalog (umumnya 15–60 menit untuk motor rangka menengah); 2. Ketahui bahwa pada $t=3\tau_{\text{th}}$ suhu sudah mencapai $95\%$ kondisi mantap; 3. Gunakan untuk memvalidasi durasi beban singkat S2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor memiliki $\tau_{\text{th}}=20$ menit dan kenaikan suhu mantap $\Delta T_{\text{ss}}=80^\circ\text{C}$. Hitung kenaikan suhu setelah menyala $20$ menit dari dingin. <em>Kunci singkat:</em> $\Delta T(20)=80(1-e^{-1})\approx 50{,}6^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan jaringan termal multi-simpul (end-winding vs core vs bearing).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Tingkat proteksi debu dan air (IP Rating)</em>, subbab ini menjadi fondasi langsung untuk <em>Relay beban lebih termal, bimetal, dan kelas trip</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji beban puncak selama 5 menit lalu menyimpulkan motor aman untuk operasi kontinu 8 jam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Proteksi beban lebih dan termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Proteksi beban lebih dan termal secara runtut melalui: Relay beban lebih termal, bimetal, dan kelas trip, Sensor suhu lilitan PTC, NTC, dan PT100, Model termal elektronik $I^2t$ di dalam drive, Deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah, Pemutus daya motor (MPCB), sekering, dan koordinasi tipe 1/2. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Relay beban lebih termal, bimetal, dan kelas trip</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau relay beban lebih termal, bimetal, dan kelas trip dalam konteks proteksi beban lebih dan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyetel arus proteksi beban lebih motor sesuai karakteristik waktu akselerasi beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai relay beban lebih termal, bimetal, dan kelas trip.</li><li>Verifikasi teknis: atur dial arus relay tepat pada arus nominal pelat nama $I_n$ (bukan arus start).</li><li>Pencegahan kekeliruan: menaikkan setelan overload jauh di atas $I_n$ agar motor berhenti trip padahal beban mekanik sebenarnya macet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas trip IEC 60947-4-1: Kelas 10 (trip $\le 10$ s pada $7{,}2\times I_n$), Kelas 20, dan Kelas 30 untuk beban inersia besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Atur dial arus relay tepat pada arus nominal pelat nama $I_n$ (bukan arus start); 2. Pilih kelas 10 untuk beban normal dan kelas 20/30 untuk kipas berat berinersia tinggi; 3. Verifikasi kompensasi suhu ambien panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas sentrifugal besar memerlukan waktu start $16$ detik hingga putaran penuh. Kelas trip mana yang wajib dipilih agar tidak nuisance trip saat start? <em>Kunci singkat:</em> Kelas 20 atau Kelas 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan kurva koordinasi proteksi selektif hubung singkat hulu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Resistansi termal dan konstanta waktu pemanasan motor</em>, subbab ini menjadi fondasi langsung untuk <em>Sensor suhu lilitan PTC, NTC, dan PT100</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan setelan overload jauh di atas $I_n$ agar motor berhenti trip padahal beban mekanik sebenarnya macet.</p>

  </details>

  <details>
  <summary><h3>B. Sensor suhu lilitan PTC, NTC, dan PT100</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sensor suhu lilitan ptc, ntc, dan pt100 dalam konteks proteksi beban lebih dan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan proteksi termal langsung di dalam slot stator untuk mendeteksi panas berlebih aktual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sensor suhu lilitan ptc, ntc, dan pt100.</li><li>Verifikasi teknis: pilih PTC bila hanya butuh sinyal trip alarm/stop lewat relay termistor.</li><li>Pencegahan kekeliruan: mengandalkan overload arus saja untuk melindungi motor yang sering mengalami penyumbatan kipas pendingin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Termistor PTC melonjak resistansinya secara tajam di sekitar suhu ambang (mis. $130^\circ\text{C}$ atau $150^\circ\text{C}$); PT100 linier untuk pemantauan kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih PTC bila hanya butuh sinyal trip alarm/stop lewat relay termistor; 2. Pilih PT100 bila butuh pencatatan tren suhu di PLC/SCADA; 3. Pastikan kabel sensor memiliki isolasi memadai terhadap tegangan lilitan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor bekerja di ruang ventilasi tersumbat meski arusnya tidak melebihi $I_n$. Sensor mana yang tetap berhasil mendeteksi bahaya overheat? <em>Kunci singkat:</em> Sensor suhu internal lilitan (PTC/NTC/PT100), bukan relay arus semata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi jembatan Wheatstone presisi tinggi untuk PT100.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Relay beban lebih termal, bimetal, dan kelas trip</em>, subbab ini menjadi fondasi langsung untuk <em>Model termal elektronik $I^2t$ di dalam drive</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan overload arus saja untuk melindungi motor yang sering mengalami penyumbatan kipas pendingin.</p>

  </details>

  <details>
  <summary><h3>C. Model termal elektronik $I^2t$ di dalam drive</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau model termal elektronik $i^2t$ di dalam drive dalam konteks proteksi beban lebih dan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara drive menghitung akumulasi panas virtual dan mengaktifkan alarm overload.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai model termal elektronik $i^2t$ di dalam drive.</li><li>Verifikasi teknis: masukkan nilai arus nominal motor $I_n$ dengan tepat ke parameter drive.</li><li>Pencegahan kekeliruan: mematikan proteksi $I^2t$ drive saat commissioning lalu lupa mengaktifkannya kembali.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi energi termal proporsional terhadap $\int (I(t)^2 - I_{\text{kont}}^2)\,dt$ dengan batas kapasitas $I^2t$ katalog.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai arus nominal motor $I_n$ dengan tepat ke parameter drive; 2. Atur faktor kurva kecepatan rendah untuk motor IC411; 3. Simpan riwayat alarm trip untuk analisis akar masalah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Servo dengan arus kontinu $I_n=5$ A dipaksa menarik arus puncak $10$ A ($2\times I_n$). Berapa kali lebih cepat akumulasi panas $I^2R$ dibanding kondisi nominal? <em>Kunci singkat:</em> Empat kali lipat ($2^2 = 4\times$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma estimasi suhu magnet permanen rotor tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensor suhu lilitan PTC, NTC, dan PT100</em>, subbab ini menjadi fondasi langsung untuk <em>Deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan proteksi $I^2t$ drive saat commissioning lalu lupa mengaktifkannya kembali.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah dalam konteks proteksi beban lebih dan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kerusakan motor tiga fasa akibat gangguan kualitas daya jala-jala.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah.</li><li>Verifikasi teknis: ukur ketiga tegangan fasa-ke-fasa di terminal motor.</li><li>Pencegahan kekeliruan: membiarkan motor tiga fasa berjalan pada kondisi satu fasa putus karena beban sedang ringan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseimbangan tegangan sebesar $2\%$ dapat menimbulkan ketidakseimbangan arus $10$–$15\%$ dan lonjakan panas rotor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ketiga tegangan fasa-ke-fasa di terminal motor; 2. Hitung persentase ketidakseimbangan terhadap rata-rata; 3. Aktifkan relay phase-failure atau proteksi phase-loss pada drive.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tegangan saluran terukur $390$ V, $402$ V, dan $408$ V (rata-rata $400$ V). Hitung deviasi maksimum dan persentase ketidakseimbangannya. <em>Kunci singkat:</em> Deviasi $10$ V; ketidakseimbangan $2{,}5\%$ (waspada pemanasan berlebih).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan filter harmonisa aktif gardu distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Model termal elektronik $I^2t$ di dalam drive</em>, subbab ini menjadi fondasi langsung untuk <em>Pemutus daya motor (MPCB), sekering, dan koordinasi tipe 1/2</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan motor tiga fasa berjalan pada kondisi satu fasa putus karena beban sedang ringan.</p>

  </details>

  <details>
  <summary><h3>E. Pemutus daya motor (MPCB), sekering, dan koordinasi tipe 1/2</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pemutus daya motor (mpcb), sekering, dan koordinasi tipe 1/2 dalam konteks proteksi beban lebih dan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih perangkat proteksi hubung singkat sesuai tingkat keselamatan pasca-gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pemutus daya motor (mpcb), sekering, dan koordinasi tipe 1/2.</li><li>Verifikasi teknis: cek kapasitas pemutusan (Icu/Ics) di titik pemasangan panel.</li><li>Pencegahan kekeliruan: memakai MCB penerangan kurva B biasa untuk pengasutan motor induksi sehingga selalu trip sesaat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinasi Tipe 1 mengizinkan kerusakan komponen proteksi saat hubung singkat; Tipe 2 menjaga kontaktor tetap layak pakai setelah gangguan dibersihkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kapasitas pemutusan (Icu/Ics) di titik pemasangan panel; 2. Pilih koordinasi Tipe 2 untuk lini produksi kritis guna meminimalkan downtime; 3. Pasangkan MPCB dan kontaktor sesuai tabel koordinasi vendor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini bottling otomatis menuntut pemulihan cepat dalam hitungan menit jika terjadi hubung singkat kabel motor. Koordinasi mana yang direkomendasikan? <em>Kunci singkat:</em> Koordinasi Tipe 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan energi busur api (arc flash) NFPA 70E.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Deteksi kehilangan fasa, ketidakseimbangan tegangan, dan arus tanah</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan memilih ukuran motor hanya dari daya nominal</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai MCB penerangan kurva B biasa untuk pengasutan motor induksi sehingga selalu trip sesaat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan umum perancangan motor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum perancangan motor secara runtut melalui: Kesalahan memilih ukuran motor hanya dari daya nominal, Kesalahan mengabaikan gaya samping dan ketidaksejajaran poros, Kesalahan arus balik regeneratif dan overvoltage bus DC, Kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai, Kesalahan salah kaprah pada motor tanpa ventilasi dan debu. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Kesalahan memilih ukuran motor hanya dari daya nominal</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kesalahan memilih ukuran motor hanya dari daya nominal dalam konteks kesalahan umum perancangan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi kebiasaan mengabaikan torsi start, kecepatan dasar, dan faktor siklus kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kesalahan memilih ukuran motor hanya dari daya nominal.</li><li>Verifikasi teknis: mulai selalu dari kebutuhan torsi dan kecepatan di sisi beban.</li><li>Pencegahan kekeliruan: menganggap label watt katalog sudah cukup menjamin motor mampu menggerakkan beban torsi tinggi berkecepatan rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua motor sama-sama berdaya 1 kW memiliki torsi sangat berbeda jika satu berputar 3.000 rpm ($3{,}18$ N·m) dan lainnya 750 rpm ($12{,}7$ N·m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai selalu dari kebutuhan torsi dan kecepatan di sisi beban; 2. Evaluasi duty cycle dan suhu ambien; 3. Baru konversi ke daya mekanik sebagai cek silang akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor 1,5 kW / 3.000 rpm diganti dengan motor 1,5 kW / 1.500 rpm tanpa mengubah pulley. Apa yang berubah pada torsi dan kecepatan beban? <em>Kunci singkat:</em> Torsi ganda ($9{,}55$ N·m vs $4{,}77$ N·m) dan kecepatan turun setengah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi desain mekanik gearbox ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemutus daya motor (MPCB), sekering, dan koordinasi tipe 1/2</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan mengabaikan gaya samping dan ketidaksejajaran poros</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap label watt katalog sudah cukup menjamin motor mampu menggerakkan beban torsi tinggi berkecepatan rendah.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan mengabaikan gaya samping dan ketidaksejajaran poros</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kesalahan mengabaikan gaya samping dan ketidaksejajaran poros dalam konteks kesalahan umum perancangan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa misalignment kopling dan sabuk terlalu kencang merusak bantalan secara dini.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kesalahan mengabaikan gaya samping dan ketidaksejajaran poros.</li><li>Verifikasi teknis: gunakan dial indicator atau laser shaft alignment untuk kopling langsung.</li><li>Pencegahan kekeliruan: mengira kopling elastomer bisa menyerap kesalahan pemasangan poros beberapa milimeter secara permanen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalignment sudut dan paralel menghasilkan gaya siklik $1\times$ dan $2\times$ frekuensi putaran poros.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan dial indicator atau laser shaft alignment untuk kopling langsung; 2. Pilih kopling fleksibel yang cocok (bukan pengganti alignment buruk); 3. Atur defleksi sabuk sesuai rekomendasi pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros motor bergetar dominan pada frekuensi $2\times$ rpm tepat setelah penggantian kopling kaku. Apa pemeriksaan pertama yang paling tepat? <em>Kunci singkat:</em> Periksa ketidaksejajaran (misalignment) paralel atau sudut poros.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis spektrum vibrasi FFT tingkat lanjut pada bantalan rol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan memilih ukuran motor hanya dari daya nominal</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan arus balik regeneratif dan overvoltage bus DC</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kopling elastomer bisa menyerap kesalahan pemasangan poros beberapa milimeter secara permanen.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan arus balik regeneratif dan overvoltage bus DC</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kesalahan arus balik regeneratif dan overvoltage bus dc dalam konteks kesalahan umum perancangan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi mengapa drive menampilkan alarm OV saat deselerasi beban berinersia besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kesalahan arus balik regeneratif dan overvoltage bus dc.</li><li>Verifikasi teknis: perpanjang waktu ramp deselerasi bila diizinkan siklus.</li><li>Pencegahan kekeliruan: menaikkan batas trip tegangan bus DC secara manual di parameter drive.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat deselerasi cepat, motor menjadi generator dan memompa energi kinetik kembali ke kapasitor bus DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perpanjang waktu ramp deselerasi bila diizinkan siklus; 2. Pastikan resistor pengereman terpasang dan kabelnya tidak putus; 3. Cek nilai ambang tegangan chopper pengereman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah flywheel berhenti dengan alarm Overvoltage (OV) hanya saat waktu deselerasi dipersingkat dari 5 s menjadi 1 s. Jelaskan penyebab dan solusi tercepat. <em>Kunci singkat:</em> Energi regeneratif membanjiri kapasitor bus; perpanjang ramp atau pasang resistor rem.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi shared DC bus multi-drive lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan mengabaikan gaya samping dan ketidaksejajaran poros</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas trip tegangan bus DC secara manual di parameter drive.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai dalam konteks kesalahan umum perancangan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah salah pengkabelan delta/bintang pada papan terminal motor tiga fasa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai.</li><li>Verifikasi teknis: baca pelat nama motor dan pastikan tegangan suplai jaringan.</li><li>Pencegahan kekeliruan: menyalin posisi pelat jumper dari motor lama tanpa memeriksa tegangan pelat nama motor pengganti.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Motor 230/400 V terhubung Delta untuk jala-jala 230 V tiga fasa dan terhubung Bintang (Star) untuk jala-jala 400 V tiga fasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca pelat nama motor dan pastikan tegangan suplai jaringan; 2. Konfigurasi pelat jumper U-V-W menjadi Bintang atau Delta secara benar; 3. Verifikasi arah putaran sesaat sebelum kopling beban dipasang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor berlabel 230/400 V ($\Delta/\text{Y}$) dihubungkan secara Delta langsung ke jala-jala 400 V. Apa yang segera terjadi? <em>Kunci singkat:</em> Tiap lilitan menerima tegangan $\sqrt{3}$ kali berlebih, arus melonjak, dan isolasi cepat terbakar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan auto-transformer step-up atau step-down.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan arus balik regeneratif dan overvoltage bus DC</em>, subbab ini menjadi fondasi langsung untuk <em>Kesalahan salah kaprah pada motor tanpa ventilasi dan debu</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin posisi pelat jumper dari motor lama tanpa memeriksa tegangan pelat nama motor pengganti.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan salah kaprah pada motor tanpa ventilasi dan debu</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau kesalahan salah kaprah pada motor tanpa ventilasi dan debu dalam konteks kesalahan umum perancangan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi konsekuensi isolasi panas akibat penumpukan debu dan penutup kabinet yang terlalu rapat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai kesalahan salah kaprah pada motor tanpa ventilasi dan debu.</li><li>Verifikasi teknis: jaga jarak bebas minimal di belakang tutup kipas (umumnya $\ge 100$ mm).</li><li>Pencegahan kekeliruan: mengecat ulang bodi motor berulang kali dengan lapisan cat tebal atau menutupinya dengan kotak kedap tanpa ventilasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan debu tebal bertindak sebagai selimut termal yang meningkatkan resistansi termal casing ke udara $R_{\text{th,ca}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jaga jarak bebas minimal di belakang tutup kipas (umumnya $\ge 100$ mm); 2. Jadwalkan pembersihan sirip pendingin secara berkala; 3. Pantau suhu casing saat audit perawatan rutin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sirip motor berdebu tebal menaikkan suhu casing sebesar $18^\circ\text{C}$ di atas kondisi bersih. Mengapa hal ini kritis meski arus beban normal? <em>Kunci singkat:</em> Suhu lilitan internal ikut naik melampaui kelas isolasi sehingga umur pakai turun tajam.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain sistem pembersih udara bertekanan otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan kompatibilitas tegangan, frekuensi, dan fasa suplai</em>, subbab ini menjadi fondasi langsung untuk <em>Sizing konveyor sabuk horizontal bermuatan</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecat ulang bodi motor berulang kali dengan lapisan cat tebal atau menutupinya dengan kotak kedap tanpa ventilasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan sizing motor dan drive terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan sizing motor dan drive terhitung secara runtut melalui: Sizing konveyor sabuk horizontal bermuatan, Sizing sumbu vertikal (lift ringan) dengan rem pengaman, Sizing meja putar pengindeks (rotary indexing table), Sizing pompa sentrifugal dan verifikasi VFD, Daftar periksa verifikasi pemilihan drive dan aksesori. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Sizing konveyor sabuk horizontal bermuatan</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sizing konveyor sabuk horizontal bermuatan dalam konteks latihan sizing motor dan drive terhitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan perhitungan lengkap daya, torsi, dan rasio gearbox untuk konveyor beban konstan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sizing konveyor sabuk horizontal bermuatan.</li><li>Verifikasi teknis: hitung gaya gesek beban dan sabuk.</li><li>Pencegahan kekeliruan: lupa memasukkan faktor efisiensi gearbox dan bantalan saat memilih ukuran motor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya gesek total $F_f = \mu (m_b + m_L) g$; torsi rol $T_r = F_f (D_r / 2)$; daya $P = F_f v / \eta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya gesek beban dan sabuk; 2. Tentukan kecepatan sudut rol penggerak $n_r$; 3. Pilih rasio gearbox agar motor bekerja mendekati 1.400–1.500 rpm (50 Hz) lalu tambah margin 20–30%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konveyor $m=200$ kg, $\mu=0{,}15$, kecepatan $v=0{,}5$ m/s, rol $D_r=0{,}16$ m, efisiensi total $\eta=0{,}75$. Hitung gaya gesek, daya motor minimum, dan putaran rol. <em>Kunci singkat:</em> $F_f=294{,}3$ N; $P_m=196{,}2$ W (pilih 0,37 kW); $n_r=59{,}7$ rpm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan kekencangan awal sabuk konveyor panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesalahan salah kaprah pada motor tanpa ventilasi dan debu</em>, subbab ini menjadi fondasi langsung untuk <em>Sizing sumbu vertikal (lift ringan) dengan rem pengaman</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan faktor efisiensi gearbox dan bantalan saat memilih ukuran motor.</p>

  </details>

  <details>
  <summary><h3>B. Sizing sumbu vertikal (lift ringan) dengan rem pengaman</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sizing sumbu vertikal (lift ringan) dengan rem pengaman dalam konteks latihan sizing motor dan drive terhitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung torsi angkat gravitasi, torsi akselerasi, dan kebutuhan torsi rem penahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sizing sumbu vertikal (lift ringan) dengan rem pengaman.</li><li>Verifikasi teknis: hitung torsi statis untuk menahan gravitasi penuh $m g$.</li><li>Pencegahan kekeliruan: hanya menghitung torsi akselerasi tanpa memperhitungkan berat gravitasi $mg$ pada sumbu vertikal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya angkat $F = m(g + a) + F_f$; torsi ulir $T = F p_s / (2\pi \eta)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung torsi statis untuk menahan gravitasi penuh $m g$; 2. Tambahkan komponen percepatan $m a$; 3. Pilih rem fail-safe dengan faktor keamanan minimal $1{,}5$–$2{,}0 \times T_{\text{statis}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beban vertikal $m=30$ kg naik dengan percepatan $a=1{,}0\ \text{m/s}^2$ lewat ball screw $p_s=0{,}010$ m ($\eta=0{,}85$, abaikan gesekan luar). Hitung torsi motor puncak. <em>Kunci singkat:</em> $F=324{,}3$ N; $T=0{,}607$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain counterweight mekanik untuk beban sangat berat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sizing konveyor sabuk horizontal bermuatan</em>, subbab ini menjadi fondasi langsung untuk <em>Sizing meja putar pengindeks (rotary indexing table)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung torsi akselerasi tanpa memperhitungkan berat gravitasi $mg$ pada sumbu vertikal.</p>

  </details>

  <details>
  <summary><h3>C. Sizing meja putar pengindeks (rotary indexing table)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sizing meja putar pengindeks (rotary indexing table) dalam konteks latihan sizing motor dan drive terhitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih servo dan rasio gearbox untuk gerakan berhenti-jalan berulang berkecepatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sizing meja putar pengindeks (rotary indexing table).</li><li>Verifikasi teknis: hitung inersia meja dan seluruh fixture/produk.</li><li>Pencegahan kekeliruan: menghitung inersia meja kosong saja tanpa menambahkan berat fixture dan benda kerja di radius terluar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inersia cakram $J_d = \frac{1}{2} m_d R^2$; indeks $90^\circ$ ($\pi/2$ rad) dalam profil trapesium simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung inersia meja dan seluruh fixture/produk; 2. Tentukan percepatan sudut $\alpha$ dari waktu indeks; 3. Evaluasi rasio $i$ untuk menyeimbangkan torsi puncak, RMS, dan rasio inersia $R_J$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meja berinersia $J_L=0{,}20$ kg·m² diindeks $\pi/2$ rad dalam $0{,}4$ s (profil $1/3$-$1/3$-$1/3$). Hitung percepatan sudut dan torsi akselerasi sisi beban. <em>Kunci singkat:</em> $\alpha \approx 44{,}2\ \text{rad/s}^2$; $T_a \approx 8{,}84$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan cam indexer mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sizing sumbu vertikal (lift ringan) dengan rem pengaman</em>, subbab ini menjadi fondasi langsung untuk <em>Sizing pompa sentrifugal dan verifikasi VFD</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung inersia meja kosong saja tanpa menambahkan berat fixture dan benda kerja di radius terluar.</p>

  </details>

  <details>
  <summary><h3>D. Sizing pompa sentrifugal dan verifikasi VFD</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau sizing pompa sentrifugal dan verifikasi vfd dalam konteks latihan sizing motor dan drive terhitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daya hidrolik, daya poros, serta ukuran drive untuk operasi variasi laju alir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai sizing pompa sentrifugal dan verifikasi vfd.</li><li>Verifikasi teknis: konversi debit $Q$ ke $\text{m}^3/\text{s}$.</li><li>Pencegahan kekeliruan: memakai rating efisiensi titik desain terbaik (BEP) padahal pompa beroperasi jauh di luar BEP.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya hidrolik $P_h = \rho g Q H$; daya poros $P_s = P_h / \eta_p$ dengan $Q$ dalam $\text{m}^3/\text{s}$ dan $H$ dalam meter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi debit $Q$ ke $\text{m}^3/\text{s}$; 2. Hitung $P_h$ dan bagi efisiensi pompa $\eta_p$; 3. Pilih motor dan VFD dengan rating normal-duty sedikit di atas $P_s$ pada titik debit maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa air ($\rho=1.000\ \text{kg/m}^3$) mengalirkan $Q=0{,}01\ \text{m}^3/\text{s}$ pada head $H=30$ m dengan $\eta_p=0{,}70$. Hitung daya poros minimum. <em>Kunci singkat:</em> $P_h=2{,}943$ kW; $P_s=4{,}20$ kW (pilih motor 5,5 kW).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan NPSH untuk mencegah kavitasi hisap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sizing meja putar pengindeks (rotary indexing table)</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa verifikasi pemilihan drive dan aksesori</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rating efisiensi titik desain terbaik (BEP) padahal pompa beroperasi jauh di luar BEP.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa verifikasi pemilihan drive dan aksesori</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau daftar periksa verifikasi pemilihan drive dan aksesori dalam konteks latihan sizing motor dan drive terhitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kompatibilitas arus, tegangan, resistor rem, dan filter sebelum pembelian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai daftar periksa verifikasi pemilihan drive dan aksesori.</li><li>Verifikasi teknis: cocokkan arus kontinu dan puncak drive terhadap motor.</li><li>Pencegahan kekeliruan: membeli motor dan drive dari dua merek berbeda tanpa mengecek kompatibilitas protokol serial encoder.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan akhir mencakup $I_{\text{drive}} \ge I_{\text{motor}}$, tegangan suplai cocok, kompatibilitas encoder, dan ruang panel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan arus kontinu dan puncak drive terhadap motor; 2. Pastikan tipe encoder didukung port umpan balik; 3. Cantumkan kode aksesori wajib (kabel berpelindung, resistor rem, filter EMI, chokes).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor servo menarik arus kontinu $4{,}2$ A dan puncak $12{,}0$ A. Drive kandidat berating kontinu $4{,}5$ A tetapi puncak hanya $10{,}0$ A. Evaluasi kecocokannya. <em>Kunci singkat:</em> Tidak memadai untuk siklus akselerasi puncak; pilih drive dengan puncak $\ge 12$ A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur administrasi tender pengadaan komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sizing pompa sentrifugal dan verifikasi VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Arsitektur mekanik sumbu-X router CNC meja bergerak</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli motor dan drive dari dua merek berbeda tanpa mengecek kompatibilitas protokol serial encoder.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kajian kasus sumbu linier CNC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus sumbu linier CNC secara runtut melalui: Arsitektur mekanik sumbu-X router CNC meja bergerak, Pemilihan motor servo dan perhitungan torsi puncak vs RMS, Integrasi drive, STO, dan sakelar batas (limit switch), Tuning awal loop posisi dan pengujian lingkaran (ballbar), Ringkasan dokumentasi commissioning dan BOM sumbu-X. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Arsitektur mekanik sumbu-X router CNC meja bergerak</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau arsitektur mekanik sumbu-x router cnc meja bergerak dalam konteks kajian kasus sumbu linier cnc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan spesifikasi gaya potong, kecepatan gerak cepat (rapid), dan massa gantry.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai arsitektur mekanik sumbu-x router cnc meja bergerak.</li><li>Verifikasi teknis: data massa gantry bergerak, gaya pemotongan maksimum, dan percepatan target.</li><li>Pencegahan kekeliruan: mengabaikan batas kecepatan kritis ball screw saat mengejar kecepatan rapid tinggi pada sumbu panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya total sumbu $F_x = m a + F_{\text{potong}} + F_{\text{gesek}}$ dengan rel pemandu linier dan ball screw.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Data massa gantry bergerak, gaya pemotongan maksimum, dan percepatan target; 2. Hitung batas kecepatan kritis ulir (whirling speed) dari panjang dan diameter; 3. Pilih pitch ball screw yang menyelaraskan kecepatan rapid dan torsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gantry bermassa $80$ kg butuh percepatan $2{,}5\ \text{m/s}^2$, gaya potong $400$ N, dan gesekan $50$ N. Hitung gaya akselerasi puncak sumbu-X. <em>Kunci singkat:</em> $F_x = 80(2{,}5)+400+50 = 650$ N.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis lendutan struktural gantry aluminium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa verifikasi pemilihan drive dan aksesori</em>, subbab ini menjadi fondasi langsung untuk <em>Pemilihan motor servo dan perhitungan torsi puncak vs RMS</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kecepatan kritis ball screw saat mengejar kecepatan rapid tinggi pada sumbu panjang.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan motor servo dan perhitungan torsi puncak vs RMS</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pemilihan motor servo dan perhitungan torsi puncak vs rms dalam konteks kajian kasus sumbu linier cnc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih motor servo AC untuk profil pemotongan bergantian dengan gerakan rapid cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pemilihan motor servo dan perhitungan torsi puncak vs rms.</li><li>Verifikasi teknis: ubah gaya linier menjadi torsi motor memakai pitch ball screw.</li><li>Pencegahan kekeliruan: memilih motor semata berdasarkan torsi potong lambat tanpa mengecek torsi akselerasi rapid.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi dua titik ekstrem: torsi puncak saat akselerasi rapid dan torsi RMS selama siklus pemotongan penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah gaya linier menjadi torsi motor memakai pitch ball screw; 2. Hitung inersia translasi, screw, dan kopling; 3. Verifikasi rasio $R_J$ dan margin torsi RMS minimal $25\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gaya puncak $650$ N pada ball screw pitch $10$ mm ($\eta=0{,}90$) membutuhkan torsi berapa? <em>Kunci singkat:</em> $T = 650 \times 0{,}010 / (2\pi \times 0{,}90) \approx 1{,}15$ N·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi jalur pahat CAM.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arsitektur mekanik sumbu-X router CNC meja bergerak</em>, subbab ini menjadi fondasi langsung untuk <em>Integrasi drive, STO, dan sakelar batas (limit switch)</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih motor semata berdasarkan torsi potong lambat tanpa mengecek torsi akselerasi rapid.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi drive, STO, dan sakelar batas (limit switch)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau integrasi drive, sto, dan sakelar batas (limit switch) dalam konteks kajian kasus sumbu linier cnc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang arsitektur pengkabelan daya, sinyal step/dir atau EtherCAT, dan batas aman mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai integrasi drive, sto, dan sakelar batas (limit switch).</li><li>Verifikasi teknis: gunakan sakelar NC agar kabel putus langsung memicu kondisi aman.</li><li>Pencegahan kekeliruan: menaruh sakelar batas NO yang gagal menghentikan gantry saat kabel tertarik putus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas gerak berlapis: soft-limit perangkat lunak, limit switch hardware NC (normally closed), dan bumper mekanik akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sakelar NC agar kabel putus langsung memicu kondisi aman; 2. Sambungkan tombol e-stop ke rangkaian STO ganda drive; 3. Tempatkan sakelar homing terpisah dari batas darurat atau atur logika homing dengan teliti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa limit switch NC lebih aman secara fungsional dibandingkan NO pada sumbu CNC? <em>Kunci singkat:</em> Putusnya kabel atau konektor longgar langsung terbaca sebagai batas aktif sehingga sumbu berhenti.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan antarmuka layar HMI mesin CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemilihan motor servo dan perhitungan torsi puncak vs RMS</em>, subbab ini menjadi fondasi langsung untuk <em>Tuning awal loop posisi dan pengujian lingkaran (ballbar)</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh sakelar batas NO yang gagal menghentikan gantry saat kabel tertarik putus.</p>

  </details>

  <details>
  <summary><h3>D. Tuning awal loop posisi dan pengujian lingkaran (ballbar)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau tuning awal loop posisi dan pengujian lingkaran (ballbar) dalam konteks kajian kasus sumbu linier cnc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan galat kuadran dan backlash mekanik selama pengujian gerak melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai tuning awal loop posisi dan pengujian lingkaran (ballbar).</li><li>Verifikasi teknis: lakukan autotuning awal lalu sempurnakan kekakuan loop kecepatan.</li><li>Pencegahan kekeliruan: menutupi baut dudukan ball screw yang longgar dengan menaikkan gain kontrol perangkat lunak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pembalikan arah (reversal spike) pada kuadran lingkaran menunjukkan backlash atau gesekan statis (stiction).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan autotuning awal lalu sempurnakan kekakuan loop kecepatan; 2. Rekam respons langkah dan following error; 3. Gunakan kompensasi backlash perangkat lunak hanya setelah pengencangan mekanik tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji pola lingkaran, muncul lonjakan datar kecil setiap transisi kuadran $90^\circ$. Apa dua penyebab paling umum? <em>Kunci singkat:</em> Backlash mekanik ulir/kopling atau kompensasi gesekan balik yang belum disetel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi interferometer laser penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Integrasi drive, STO, dan sakelar batas (limit switch)</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan dokumentasi commissioning dan BOM sumbu-X</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutupi baut dudukan ball screw yang longgar dengan menaikkan gain kontrol perangkat lunak.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan dokumentasi commissioning dan BOM sumbu-X</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau ringkasan dokumentasi commissioning dan bom sumbu-x dalam konteks kajian kasus sumbu linier cnc.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar komponen, parameter drive, dan metrik uji terima mesin CNC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai ringkasan dokumentasi commissioning dan bom sumbu-x.</li><li>Verifikasi teknis: arsipkan file parameter digital drive lengkap beserta versi firmware.</li><li>Pencegahan kekeliruan: menyerahkan mesin ke produksi tanpa menyimpan salinan cadangan parameter tuning drive.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen serah terima wajib memuat skema kabel, backup parameter drive, kurva error, dan prosedur homing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arsipkan file parameter digital drive lengkap beserta versi firmware; 2. Catat arus tanpa beban dan suhu motor setelah 1 jam operasi; 3. Simpan kode suku cadang motor, kopling, dan sabuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat motor sumbu-X perlu diganti darurat setahun kemudian, dokumen apa yang paling memangkas waktu henti mesin? <em>Kunci singkat:</em> Backup file parameter drive, diagram pinout encoder, dan BOM spesifikasi kopling.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manual operasi operator pemesinan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Tuning awal loop posisi dan pengujian lingkaran (ballbar)</em>, subbab ini menjadi fondasi langsung untuk <em>Profil beban sistem pemompaan pabrik existing</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan mesin ke produksi tanpa menyimpan salinan cadangan parameter tuning drive.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus pompa dan kipas hemat energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus pompa dan kipas hemat energi secara runtut melalui: Profil beban sistem pemompaan pabrik existing, Strategi retrofit VFD dengan mempertahankan motor eksisting, Pengendalian tekanan konstan PID pada VFD, Evaluasi penghematan energi tahunan dan payback, Pemantauan vibrasi dan frekuensi terlarang (skip frequency). Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Profil beban sistem pemompaan pabrik existing</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau profil beban sistem pemompaan pabrik existing dalam konteks kajian kasus pompa dan kipas hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengumpulkan data debit, tekanan, bukaan katup, dan konsumsi listrik sebelum retrofit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai profil beban sistem pemompaan pabrik existing.</li><li>Verifikasi teknis: ukur arus, daya nyata, dan faktor daya selama satu minggu operasi.</li><li>Pencegahan kekeliruan: menghitung proyeksi penghematan hanya dari daya pelat nama motor tanpa melakukan pengukuran profil nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian aliran memakai katup throttling mempertahankan daya motor hampir penuh meski aliran diturunkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus, daya nyata, dan faktor daya selama satu minggu operasi; 2. Catat pola jam beban penuh vs beban parsial; 3. Identifikasi rugi jatuh tekanan di seberang katup kendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa 22 kW bekerja 70% waktu pada aliran 70% dengan katup dicekik. Mengapa potensi penghematannya sangat besar bila diubah ke VFD? <em>Kunci singkat:</em> VFD menurunkan kecepatan sehingga daya turun mendekati $0{,}7^3 \approx 34\%$ dibanding throttling yang tetap tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan ulang sistem perpipaan utama gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ringkasan dokumentasi commissioning dan BOM sumbu-X</em>, subbab ini menjadi fondasi langsung untuk <em>Strategi retrofit VFD dengan mempertahankan motor eksisting</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung proyeksi penghematan hanya dari daya pelat nama motor tanpa melakukan pengukuran profil nyata.</p>

  </details>

  <details>
  <summary><h3>B. Strategi retrofit VFD dengan mempertahankan motor eksisting</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau strategi retrofit vfd dengan mempertahankan motor eksisting dalam konteks kajian kasus pompa dan kipas hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelayakan isolasi, pendinginan, dan panjang kabel motor lama saat dipasangkan ke VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai strategi retrofit vfd dengan mempertahankan motor eksisting.</li><li>Verifikasi teknis: periksa kondisi isolasi lilitan dengan megohmmeter (insulation tester).</li><li>Pencegahan kekeliruan: langsung memasang VFD tanpa menguji resistansi isolasi motor lama yang sudah lembap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Motor lama non-inverter-duty rentan terhadap lonjakan $dv/dt$ dan panas berlebih bila dijalankan sangat lambat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi isolasi lilitan dengan megohmmeter (insulation tester); 2. Pasang reaktor keluaran bila kabel panjang; 3. Tetapkan batas frekuensi minimum (mis. 25–30 Hz) agar kipas poros tetap mendinginkan motor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor pompa lama memiliki panjang kabel 45 m ke panel VFD baru. Perangkat tambahan apa yang disarankan dipasang di keluaran VFD? <em>Kunci singkat:</em> Reaktor keluaran AC atau filter $dv/dt$ untuk menekan refleksi tegangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit struktur pondasi pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Profil beban sistem pemompaan pabrik existing</em>, subbab ini menjadi fondasi langsung untuk <em>Pengendalian tekanan konstan PID pada VFD</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasang VFD tanpa menguji resistansi isolasi motor lama yang sudah lembap.</p>

  </details>

  <details>
  <summary><h3>C. Pengendalian tekanan konstan PID pada VFD</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pengendalian tekanan konstan pid pada vfd dalam konteks kajian kasus pompa dan kipas hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan loop PID internal drive dengan umpan balik pemancar tekanan 4–20 mA.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pengendalian tekanan konstan pid pada vfd.</li><li>Verifikasi teknis: hubungkan pemancar tekanan ke kanal analog arus VFD.</li><li>Pencegahan kekeliruan: menyetel waktu integral PID terlalu pendek sehingga pompa berosilasi dan menimbulkan pukulan air (water hammer).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor tekanan mengubah tekanan pipa menjadi sinyal 4–20 mA yang dibandingkannya dengan setpoint VFD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan pemancar tekanan ke kanal analog arus VFD; 2. Aktifkan PID internal dengan batas frekuensi min/maks; 3. Aktifkan mode sleep saat konsumsi aliran nol untuk menghemat listrik tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemancar tekanan 0–10 bar (4–20 mA), arus terbaca $12$ mA. Hitung tekanan pipa aktual yang diterima PID VFD. <em>Kunci singkat:</em> $P = 10 \times (12-4)/16 = 5{,}0$ bar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi jaringan SCADA Modbus antar-banyak pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Strategi retrofit VFD dengan mempertahankan motor eksisting</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi penghematan energi tahunan dan payback</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel waktu integral PID terlalu pendek sehingga pompa berosilasi dan menimbulkan pukulan air (water hammer).</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi penghematan energi tahunan dan payback</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau evaluasi penghematan energi tahunan dan payback dalam konteks kajian kasus pompa dan kipas hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi angka penghematan aktual menggunakan perbandingan kWh sebelum dan sesudah retrofit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai evaluasi penghematan energi tahunan dan payback.</li><li>Verifikasi teknis: catat meteran kWh selama periode representatif yang sama.</li><li>Pencegahan kekeliruan: mengabaikan musim atau perubahan jadwal produksi saat membandingkan tagihan bulanan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan tahunan $\Delta E = \sum (P_{\text{awal},i} - P_{\text{VFD},i}) \times t_i$ (kWh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat meteran kWh selama periode representatif yang sama; 2. Kalikan selisih kWh dengan tarif listrik rata-rata; 3. Bandingkan hasil aktual terhadap proyeksi awal untuk memverifikasi kelayakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya rata-rata turun dari 18 kW menjadi 9,5 kW selama 6.000 jam/tahun (tarif Rp1.500/kWh). Jika total biaya VFD+instalasi Rp42.000.000, hitung payback. <em>Kunci singkat:</em> Hemat $51.000$ kWh/thn (Rp76.500.000/thn); $PB \approx 0{,}55$ tahun (~6,6 bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis dampak pengurangan biaya permintaan puncak (kVA) gardu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengendalian tekanan konstan PID pada VFD</em>, subbab ini menjadi fondasi langsung untuk <em>Pemantauan vibrasi dan frekuensi terlarang (skip frequency)</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan musim atau perubahan jadwal produksi saat membandingkan tagihan bulanan.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan vibrasi dan frekuensi terlarang (skip frequency)</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pemantauan vibrasi dan frekuensi terlarang (skip frequency) dalam konteks kajian kasus pompa dan kipas hemat energi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah resonansi pipa atau dudukan kipas pada pita kecepatan tertentu selama operasi VFD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pemantauan vibrasi dan frekuensi terlarang (skip frequency).</li><li>Verifikasi teknis: lakukan sapuan frekuensi dari 25–50 Hz sambil mencatat titik getaran tertinggi.</li><li>Pencegahan kekeliruan: membiarkan PID menahan kecepatan tepat di titik resonansi mekanik kipas selama berjam-jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fitur skip frequency pada VFD membuat drive melompati pita kecepatan resonansi struktural dengan cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan sapuan frekuensi dari 25–50 Hz sambil mencatat titik getaran tertinggi; 2. Masukkan pita frekuensi resonansi ke parameter skip frequency VFD; 3. Jadwalkan pemeriksaan bantalan secara berkala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas besar bergetar hebat hanya antara 34–36 Hz saat diuji sapuan kecepatan. Pengaturan VFD mana yang segera menyelesaikan masalah operasional ini? <em>Kunci singkat:</em> Aktifkan skip frequency pada rentang 33–37 Hz.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyeimbangan dinamis (dynamic balancing) impeler di lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi penghematan energi tahunan dan payback</em>, subbab ini menjadi fondasi langsung untuk <em>Inspeksi pra-penyalaan dan uji resistansi isolasi</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan PID menahan kecepatan tepat di titik resonansi mekanik kipas selama berjam-jam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Commissioning dan perawatan motor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Commissioning dan perawatan motor secara runtut melalui: Inspeksi pra-penyalaan dan uji resistansi isolasi, Verifikasi parameter motor dan prosedur autotuning drive, Pengukuran suhu, arus fasa, dan getaran baseline, Pelumasan bantalan dan pencegahan arus poros, Diagnostik cepat kerusakan umum di lapangan, Penyusunan jadwal pemeliharaan preventif tahunan. Seluruh rumus dan contoh mengacu pada standar IEC/ISO dan literatur penggerak mesin baku.</p>

  <details>
  <summary><h3>A. Inspeksi pra-penyalaan dan uji resistansi isolasi</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau inspeksi pra-penyalaan dan uji resistansi isolasi dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa keselamatan listrik dan mekanik sebelum memberi daya pertama kali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai inspeksi pra-penyalaan dan uji resistansi isolasi.</li><li>Verifikasi teknis: pastikan suplai daya terkunci (LOTO) dan putuskan kabel dari drive/elektronik sensitif.</li><li>Pencegahan kekeliruan: langsung menekan tombol start tanpa memutus beban kopling atau memeriksa arah putaran awal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji megger (insulation resistance) menilai kondisi isolasi stator ke rangka bodi PE; nilai sehat umumnya $>10$–$100\ \text{M}\Omega$ pada motor tegangan rendah kering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan suplai daya terkunci (LOTO) dan putuskan kabel dari drive/elektronik sensitif; 2. Ukur resistansi isolasi fasa-ke-tanah memakai tegangan uji sesuai rating motor; 3. Putar poros dengan tangan untuk memastikan tidak ada gesekan atau macet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknisi hendak menguji megger 500 V DC pada kabel motor yang masih terpasang ke terminal keluaran VFD. Apa bahayanya? <em>Kunci singkat:</em> Tegangan tinggi megger dapat merusak semikonduktor IGBT dan sensor tegangan di dalam drive.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji indeks polarisasi (PI) motor tegangan menengah 6 kV.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pemantauan vibrasi dan frekuensi terlarang (skip frequency)</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi parameter motor dan prosedur autotuning drive</em>. <em>Sumber:</em> IEC 60034-1:2022 (Ed. 14.0, <em>Rotating electrical machines — Part 1: Rating and performance</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menekan tombol start tanpa memutus beban kopling atau memeriksa arah putaran awal.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi parameter motor dan prosedur autotuning drive</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau verifikasi parameter motor dan prosedur autotuning drive dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan seluruh angka pelat nama secara presisi agar model fluks drive akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai verifikasi parameter motor dan prosedur autotuning drive.</li><li>Verifikasi teknis: salin seluruh angka pelat nama motor ke grup parameter drive.</li><li>Pencegahan kekeliruan: membiarkan parameter default pabrik drive pada motor yang daya dan arusnya berbeda jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter wajib: tegangan nominal, arus nominal, frekuensi dasar, kecepatan nominal, jumlah kutub, dan daya kW.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin seluruh angka pelat nama motor ke grup parameter drive; 2. Jalankan autotuning statis (bila terhubung beban) atau rotasional (tanpa beban) jika didukung; 3. Uji jalan perlahan 10% sambil memantau arus tanpa beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat autotuning, arus tanpa beban motor induksi terbaca sama dengan arus beban penuh. Apa penyebab paling mungkin? <em>Kunci singkat:</em> Salah memasukkan tegangan/frekuensi nominal atau pengkabelan bintang/delta terbalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tuning pengamat fluks kustom untuk motor sinkron langka.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Inspeksi pra-penyalaan dan uji resistansi isolasi</em>, subbab ini menjadi fondasi langsung untuk <em>Pengukuran suhu, arus fasa, dan getaran baseline</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan parameter default pabrik drive pada motor yang daya dan arusnya berbeda jauh.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran suhu, arus fasa, dan getaran baseline</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pengukuran suhu, arus fasa, dan getaran baseline dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekam sidik jari operasi sehat sebagai pembanding pemeliharaan prediktif masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pengukuran suhu, arus fasa, dan getaran baseline.</li><li>Verifikasi teknis: jalankan motor hingga mencapai suhu stabil (biasanya 1–2 jam beban normal).</li><li>Pencegahan kekeliruan: menunggu motor terbakar atau berbunyi keras baru mengambil data getaran pertama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline meliputi arus tiap fasa, suhu bantalan depan/belakang, suhu casing, dan kecepatan getaran RMS (mm/s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan motor hingga mencapai suhu stabil (biasanya 1–2 jam beban normal); 2. Ukur ketiga arus fasa dan cek kesetimbangannya; 3. Rekam titik ukur vibrasi dan suhu di buku log aset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enam bulan pasca-commissioning, getaran bantalan depan melonjak dari $1{,}2$ mm/s menjadi $5{,}5$ mm/s meski arus normal. Apa tindakan yang paling tepat? <em>Kunci singkat:</em> Jadwalkan inspeksi pelumasan, alignment, atau penggantian bantalan sebelum macet total.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup diagnostik analisis oli pelumas laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi parameter motor dan prosedur autotuning drive</em>, subbab ini menjadi fondasi langsung untuk <em>Pelumasan bantalan dan pencegahan arus poros</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu motor terbakar atau berbunyi keras baru mengambil data getaran pertama.</p>

  </details>

  <details>
  <summary><h3>D. Pelumasan bantalan dan pencegahan arus poros</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau pelumasan bantalan dan pencegahan arus poros dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga umur pakai bantalan melalui takaran pelumas tepat serta proteksi terhadap EDM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai pelumasan bantalan dan pencegahan arus poros.</li><li>Verifikasi teknis: ikuti interval dan gram pelumas dari pelat nama motor.</li><li>Pencegahan kekeliruan: memompa gemuk hingga meluap ke dalam lilitan stator sehingga isolasi cepat rusak dan memerangkap panas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelumasan berlebih (over-greasing) menaikkan suhu gesek dalam bantalan sama bahayanya dengan kurang pelumas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ikuti interval dan gram pelumas dari pelat nama motor; 2. Bersihkan nipel gemuk sebelum mengisi; 3. Untuk motor besar pada VFD, pertimbangkan cincin pentanahan poros (shaft grounding ring) guna mencegah erosi listrik (fluting).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bantalan motor VFD besar menunjukkan pola alur teratur (fluting) di lintasan bola saat dibongkar. Apa penyebab utamanya? <em>Kunci singkat:</em> Arus poros frekuensi tinggi (bearing current) dari tegangan mode bersama PWM.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain sistem pelumasan sentral otomatis pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengukuran suhu, arus fasa, dan getaran baseline</em>, subbab ini menjadi fondasi langsung untuk <em>Diagnostik cepat kerusakan umum di lapangan</em>. <em>Sumber:</em> Hughes, A., &amp; Drury, B. (2019). <em>Electric Motors and Drives</em> (5th ed.). Newnes.</p>

  <h4>Kesalahan umum</h4>
  <p>Memompa gemuk hingga meluap ke dalam lilitan stator sehingga isolasi cepat rusak dan memerangkap panas.</p>

  </details>

  <details>
  <summary><h3>E. Diagnostik cepat kerusakan umum di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau diagnostik cepat kerusakan umum di lapangan dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan gejala alarm drive dan kelainan fisik ke langkah uji isolasi akar masalah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai diagnostik cepat kerusakan umum di lapangan.</li><li>Verifikasi teknis: catat kode kesalahan aktif sebelum menekan reset.</li><li>Pencegahan kekeliruan: menekan tombol reset drive berulang kali tanpa mencari penyebab trip OC sehingga modul IGBT ikut rusak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi gangguan: motor tidak mau berputar, trip overcurrent, trip overvoltage, overheat, dan suara abnormal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat kode kesalahan aktif sebelum menekan reset; 2. Pisahkan antara masalah listrik (kabel, fasa, drive) dan mekanik (macet, kopling); 3. Ukur keseimbangan resistansi lilitan fasa-ke-fasa saat daya mati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Drive langsung trip Overcurrent (OC) tepat saat perintah start diberikan. Urutan pemeriksaan cepat mana yang paling logis? <em>Kunci singkat:</em> Cek hubung singkat kabel motor/lilitan, lepas kopling untuk uji mekanik macet, lalu cek rem gagal melepas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup prosedur rewinding ulang kumparan stator di bengkel motor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pelumasan bantalan dan pencegahan arus poros</em>, subbab ini menjadi fondasi langsung untuk <em>Penyusunan jadwal pemeliharaan preventif tahunan</em>. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan tombol reset drive berulang kali tanpa mencari penyebab trip OC sehingga modul IGBT ikut rusak.</p>

  </details>

  <details>
  <summary><h3>F. Penyusunan jadwal pemeliharaan preventif tahunan</h3></summary>

  <p><strong>Catatan:</strong> Lingkup subbab ini meninjau penyusunan jadwal pemeliharaan preventif tahunan dalam konteks commissioning dan perawatan motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum kegiatan inspeksi berkala untuk menjaga keandalan sistem penggerak mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pokok bahasan utama mengenai penyusunan jadwal pemeliharaan preventif tahunan.</li><li>Verifikasi teknis: tetapkan daftar tugas singkat sesuai kekritisan lini produksi.</li><li>Pencegahan kekeliruan: membuat jadwal perawatan identik untuk motor penggerak utama kritis dan kipas cadangan yang jarang menyala.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi tugas: harian (suara/alarm), bulanan (kebersihan filter/sirip), semesteran (kencangkan terminal/suhu), tahunan (insulasi/alignment).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan daftar tugas singkat sesuai kekritisan lini produksi; 2. Kaitkan tiap tugas dengan alat ukur dan batas penerimaan jelas; 3. Tinjau ulang riwayat alarm setahun sekali untuk perbaikan desain permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa pengencangan ulang baut terminal daya di dalam panel perlu dilakukan berkala setelah pemasangan baru? <em>Kunci singkat:</em> Siklus panas-dingin dan getaran melonggarkan koneksi sehingga memicu resistansi kontak tinggi dan panas lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi perangkat lunak CMMS perusahaan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Diagnostik cepat kerusakan umum di lapangan</em> sebagai panduan aplikasi mesin. <em>Sumber:</em> Bolton, W. (2019). <em>Mechatronics</em> (7th ed.). Pearson.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat jadwal perawatan identik untuk motor penggerak utama kritis dan kipas cadangan yang jarang menyala.</p>

  </details>

</details>
