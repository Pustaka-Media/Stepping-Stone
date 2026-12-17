<h1>Penguat Common-Emitter dan Darlington</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Fisika operasi dan biasing BJT; penguat Common-Emitter (CE), degenerasi emitor, Common-Collector (Emitter Follower), Common-Base, dan respons frekuensi (SCTC, Efek Miller, OCTC); pasangan Darlington diskret dan monolitik (TIP120/TIP122), pasangan Sziklai, Kaskoda (CE-CB), kaskade multitingkat, beban aktif cermin arus, distorsi non-linear/kliping, interaksi impedansi, pembacaan datasheet (2N3904, PN2222A, BC547, TIP120), serta integrasi proyek dan troubleshooting. TIDAK membahas teori op-amp ideal-real (Buku 09), penguat daya kelas A/B/D (Buku 11), filter aktif dan osilator (Buku 12), teori umpan balik dan kompensasi stabilitas Bode (Buku 13), penguat instrumentasi dan isolasi sensor (Buku 14), fisika derau lengkap Johnson/Shot/1/f (Buku 15), maupun penguat RF LNA dan mixer (Buku 16).</p>

<p><strong>Identitas Buku:</strong> Bidang 04 (Kelistrikan) — Cabang Elektronika, Semikonduktor, dan Mikroelektronika — Rumpun Elektronika Analog dan Penguat — <strong>Blueprint Buku 10</strong> (20 Bab, 102 Subbab). Target pembaca: mahasiswa teknik elektro/elektronika, praktisi perangkat keras, dan peminat elektronika analog tingkat dasar hingga menengah. Prasyarat: analisis rangkaian listrik DC/AC dasar (Hukum Ohm, Kirchhoff, Thevenin, fasor, dan skala desibel) serta fisika sambungan P-N/dioda dasar.</p>

<details>
<summary><h2>Bab 1: Fondasi Penguat Bipolar dan Fisika Operasi Transistor BJT</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun model fisik transistor sambungan bipolar (BJT) NPN/PNP, mekanisme injeksi pembawa minoritas, serta batas rating keselamatan sebagai pijakan perancangan penguat Common-Emitter dan Darlington.</p>
  <details>
  <summary><h3>A. Struktur Sambungan P-N Ganda dan Mekanisme Penguatan Arus BJT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran emitor terdoping berat, basis tipis, dan kolektor dalam membentuk aksi transistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan arah arus konvensional dan aliran pembawa muatan pada BJT NPN serta menghitung hubungan arus terminal $I_E$, $I_B$, dan $I_C$.</p>
  <h4>Poin bahasan</h4><p>Struktur lapisan N-P-N dan P-N-P; alasan lebar basis $W_B$ harus jauh lebih kecil dari panjang difusi $L_B$; rekombinasi pembawa di basis sebagai sumber arus $I_B$; definisi penguatan arus statis $\alpha$ dan $\beta$; perbedaan fungsional transistor NPN vs PNP dalam polaritas tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus kolektor $I_C$ (A); arus basis $I_B$ (A); arus emitor $I_E$ (A); penguatan arus basis-kolektor $\beta = h_{FE} = I_C/I_B$ (tanpa satuan); penguatan arus emitor-kolektor $\alpha = I_C/I_E$; lebar basis efektif $W_B$ ($\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Terapkan Hukum Arus Kirchhoff: $I_E = I_C + I_B$. 2) Hitung $\alpha = \beta / (\beta + 1)$ dan $\beta = \alpha / (1 - \alpha)$. 3) Untuk mode aktif maju, pastikan sambungan B-E dipias maju ($V_{BE} \approx 0{,}65\text{--}0{,}75\text{ V}$ untuk silikon pada suhu ruang) dan sambungan B-C dipias balik ($V_{CB} > 0$ pada NPN).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah 2N3904 beroperasi di daerah aktif dengan $I_C = 10\text{ mA}$ dan $\beta = h_{FE} = 200$. Diperoleh $I_B = 10\text{ mA}/200 = 50\ \mu\text{A}$, $I_E = 10\text{ mA} + 0{,}05\text{ mA} = 10{,}05\text{ mA}$, dan $\alpha = 200/201 \approx 0{,}995$. Latihan: Hitung $I_C$, $I_E$, dan $\alpha$ jika sebuah BC547B memiliki $I_B = 6{,}9\ \mu\text{A}$ dan $h_{FE} = 290$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika dasar BJT diskret silikon pada suhu ruang; tidak membahas derivasi fisika zat padat persamaan Poisson atau transpor kuantum. Sumber: Sedra, Smith, Chan Carusone, &amp; Gaudet (2020), Bab 6; onsemi 2N3903/2N3904 Rev. 9 (2N3903/D).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: fisika dioda P-N dasar. Menjadi fondasi bagi persamaan Ebers-Moll (Subbab 1.B) dan kurva karakteristik $I\text{-}V$ (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\beta$ selalu konstan di semua nilai $I_C$ atau menganggap arus emitor sama persis dengan arus kolektor pada analisis basis impedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Eksponensial Arus Kolektor dan Efek Early</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan eksponensial $I_C(V_{BE})$ dan pengaruh modulasi lebar basis oleh tegangan $V_{CE}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan arus kolektor akibat perubahan $V_{BE}$ dalam orde milivolt serta mengkuantifikasi resistansi keluaran $r_o$ akibat Efek Early.</p>
  <h4>Poin bahasan</h4><p>Arus saturasi balik $I_S$ dan ketergantungannya pada luas emitor; tegangan termal $V_T = kT/q$; sensitivitas arus terhadap $V_{BE}$ (aturan $\sim 60\text{ mV/dekade}$); modulasi lebar basis (Efek Early) dan tegangan Early $V_A$; parameter resistansi keluaran sinyal kecil $r_o$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_S$: arus saturasi skala (A, tipikal $10^{-16}\text{--}10^{-14}\text{ A}$); $V_T = kT/q \approx 25{,}85\text{ mV}$ pada $T = 300\text{ K}$ (sering dibulatkan $25\text{ mV}$ atau $26\text{ mV}$); $V_A$: tegangan Early (V, tipikal $50\text{--}150\text{ V}$); $r_o$: resistansi keluaran intrinsik ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Model dasar: $I_C = I_S e^{V_{BE}/V_T}(1 + V_{CE}/V_A)$. 2) Untuk perbandingan dua titik operasi pada suhu tetap: $\Delta V_{BE} = V_T \ln(I_{C2}/I_{C1})$. 3) Hitung resistansi keluaran: $r_o = (V_A + V_{CE})/I_C \approx V_A / I_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T = 300\text{ K}$ ($V_T = 25{,}85\text{ mV}$), agar $I_C$ naik 10 kali lipat dari $1\text{ mA}$ menjadi $10\text{ mA}$, dibutuhkan kenaikan $\Delta V_{BE} = 25{,}85\text{ mV} \times \ln(10) \approx 59{,}5\text{ mV}$. Jika $V_A = 100\text{ V}$ dan $I_C = 2\text{ mA}$, maka $r_o \approx 100/0{,}002 = 50\text{ k}\Omega$. Latihan: Hitung $r_o$ pada $I_C = 0{,}5\text{ mA}$ dan $V_{CE} = 5\text{ V}$ untuk $V_A = 80\text{ V}$, lalu hitung $\Delta V_{BE}$ untuk menaikkan $I_C$ sebesar dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek injeksi tingkat tinggi (Webster effect) dan rekombinasi permukaan arus rendah ekstrem. Sumber: Razavi (2014), Bab 4; Gray, Hurst, Lewis, &amp; Meyer (2009), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1.A. Dipakai langsung dalam penurunan transkonduktansi $g_m$ dan resistansi keluaran $r_o$ pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan Efek Early saat mendesain penguat CE dengan beban aktif berimpedansi tinggi (Bab 16), sehingga memprediksi penguatan tak terhingga.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan Suhu Parameter BJT ($V_{BE}$, $h_{FE}$, dan $I_{CBO}$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana kenaikan suhu sambungan menggeser tegangan basis-emitor, penguatan arus, dan arus bocor kolektor-basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran $V_{BE}$ dan arus bocor $I_{CBO}$ pada rentang suhu kerja $-55^\circ\text{C}$ hingga $+125^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Koefisien suhu negatif $V_{BE}$ sekitar $-2\text{ mV}/^\circ\text{C}$; koefisien suhu positif $h_{FE}$ (naik sekitar $+0{,}5\%$ hingga $+1\%/^\circ\text{C}$); penggandaan arus bocor $I_{CBO}$ setiap kenaikan sekitar $10^\circ\text{C}$; implikasi pada pergeseran titik kerja DC dan risiko pelarian termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{BE}/\Delta T \approx -2{,}0\text{ mV}/^\circ\text{C}$; $I_{CBO}$: arus bocor kolektor-basis dengan emitor terbuka (nA atau $\mu$A); $I_{CEO} = (\beta + 1)I_{CBO}$: arus bocor kolektor-emitor dengan basis terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Estimasi $V_{BE}(T) = V_{BE}(25^\circ\text{C}) - 0{,}002(T - 25)$. 2) Estimasi arus bocor: $I_{CBO}(T) \approx I_{CBO}(25^\circ\text{C}) \cdot 2^{(T-25)/10}$. 3) Hitung $I_{CEO}(T) = (\beta + 1)I_{CBO}(T)$ untuk melihat bahaya rangkaian tanpa resistor basis-emitor penurun kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PN2222A, $I_{CBO}$ maks tercatat $10\text{ nA}$ pada $T_A = 25^\circ\text{C}$ dan melonjak hingga $10\ \mu\text{A}$ (1000 kali) pada $T_A = 125^\circ\text{C}$ (data resmi: $2^{(125-25)/10} = 2^{10} = 1024$). Untuk $V_{BE} = 0{,}70\text{ V}$ di $25^\circ\text{C}$, pada $75^\circ\text{C}$ turun menjadi $0{,}70 - 0{,}002(50) = 0{,}60\text{ V}$. Latihan: Hitung $I_{CEO}$ pada $125^\circ\text{C}$ jika $I_{CBO} = 10\ \mu\text{A}$ dan $\beta = 100$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada karakterisasi suhu tingkat komponen; mitigasi rangkaian dan heatsink dibahas mendalam pada Bab 5. Sumber: onsemi PN2222A Datasheet; Boylestad &amp; Nashelsky (2013), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Subbab 1.B ke analisis stabilitas bias (Bab 4–5) dan desain resistor buang kebocoran pada pasangan Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus bocor $I_{CBO}$ selalu dapat diabaikan pada suhu tinggi atau pada transistor ber-$\beta$ sangat besar seperti Darlington.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Karakteristik NPN versus PNP dalam Topologi Penguat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan polaritas bias, mobilitas pembawa mayoritas, dan aplikasi penguat komplementer dari NPN dan PNP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi skema bias NPN ke PNP secara akurat dengan membalik polaritas tegangan dan mengidentifikasi keunggulan NPN pada frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Mobilitas elektron $\mu_n$ yang lebih tinggi dari mobilitas lubang $\mu_p$ pada silikon; implikasi terhadap frekuensi transisi $f_T$; konvensi tanda tegangan $V_{EB}$, $V_{EC}$ pada PNP; peran pasangan komplementer (mis. 2N3904/2N3906, TIP120/TIP125).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{EB}$: tegangan emitor-basis positif pada PNP aktif ($\approx 0{,}7\text{ V}$); $V_{EC}$: tegangan emitor-kolektor positif pada PNP; $\mu_n \approx 2{,}5\text{--}3\times \mu_p$ pada silikon.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada analisis PNP, tulis $V_E > V_B > V_C$ untuk daerah aktif maju. 2) Substitusi $I_E = I_B + I_C$ dengan arah arus keluar dari basis dan kolektor menuju rel negatif/ground. 3) Gunakan model sinyal kecil hybrid-$\pi$ yang identik secara matematis dengan NPN ($g_m = I_C/V_T$, $r_\pi = \beta/g_m$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3906 (komplemen PNP dari 2N3904) dengan $V_{CC} = +12\text{ V}$ terhubung ke emitor melalui $R_E = 1\text{ k}\Omega$, jika $I_E = 2\text{ mA}$, maka $V_E = 12 - 2\text{ V} = 10\text{ V}$ dan $V_B = 10 - 0{,}7 = 9{,}3\text{ V}$. Latihan: Tentukan rentang tegangan kolektor $V_C$ agar PNP tersebut tetap aktif maju tanpa saturasi ($V_{EC} > 0{,}3\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penguat daya push-pull Kelas B/AB komplementer (materi Buku 11). Sumber: Horowitz &amp; Hill (2015), Bab 2; onsemi 2N3903/2N3904 Rev. 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1.A–1.C. Diperlukan kembali saat merancang pasangan Sziklai (Bab 14) dan penguat kaskade bertingkat NPN-PNP (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasang simbol panah emitor secara keliru pada skema PNP atau menggunakan $V_{BE} = +0{,}7\text{ V}$ alih-alih $V_{EB} = +0{,}7\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>E. Batas Rating Maksimum Absolut dan Keselamatan Termal Awal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batas tegangan tembus ($V_{CEO}, V_{CBO}, V_{EBO}$), arus kontinu $I_C$, dan disipasi daya $P_D$ sebelum merangkai penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah sebuah titik kerja aman terhadap batas rating pabrikan menggunakan aturan derating daya dan resistansi termal $R_{\theta JA}$.</p>
  <h4>Poin bahasan</h4><p>Tegangan tembus kolektor-emitor $V_{CEO}$ dan kolektor-basis $V_{CBO}$; batas balik sambungan emitor-basis $V_{EBO}$ yang kecil ($\sim 5\text{--}6\text{ V}$); derating linear daya terhadap suhu ambien; margin keamanan industri minimal 20–30% di bawah rating maksimum absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{CEO}$: tegangan kolektor-emitor maks dengan basis terbuka (V); $V_{EBO}$: tegangan balik emitor-basis maks (V); $P_D$: disipasi daya total maks (W); $R_{\theta JA}$: resistansi termal sambungan-ke-ambien ($^\circ\text{C/W}$); $T_{J,\max}$: suhu sambungan maks ($150^\circ\text{C}$ tipikal silikon).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya disipasi DC transistor: $P_Q = V_{CE} I_C + V_{BE} I_B \approx V_{CE} I_C$. 2) Hitung batas daya pada suhu ambien $T_A$: $P_{D,\max}(T_A) = (T_{J,\max} - T_A)/R_{\theta JA}$. 3) Pastikan $P_Q \le 0{,}7 \cdot P_{D,\max}(T_A)$ untuk margin keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904 ($T_{J,\max} = 150^\circ\text{C}$, $R_{\theta JA} = 200^\circ\text{C/W}$, $P_D = 625\text{ mW}$ @ $25^\circ\text{C}$ dengan derating $5{,}0\text{ mW}/^\circ\text{C}$), jika beroperasi pada $T_A = 65^\circ\text{C}$, maka $P_{D,\max}(65^\circ\text{C}) = (150 - 65)/200 = 425\text{ mW}$. Dengan titik kerja $V_{CE} = 10\text{ V}, I_C = 25\text{ mA}$, $P_Q = 250\text{ mW}$ masih aman ($58{,}8\%$ dari batas). Latihan: Hitung batas $P_{D,\max}$ untuk PN2222A pada $T_A = 75^\circ\text{C}$ dan verifikasi titik kerja $V_{CE} = 12\text{ V}, I_C = 40\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Area Operasi Aman (SOA) dinamis berpulsa dan breakdown kedua (second breakdown) penguat daya tinggi (Buku 11). Sumber: onsemi 2N3903/2N3904 Rev. 9 (2N3903/D); onsemi PN2222A.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebagai syarat keselamatan wajib sebelum masuk ke perancangan garis beban (Bab 2) dan eksperimen laboratorium (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Merancang penguat dengan $V_{CE} I_C$ tepat di angka $P_D = 625\text{ mW}$ pada suhu kotak tertutup $55^\circ\text{C}$, atau melupakan batas $V_{EBO} = 6\text{ V}$ saat menerima sinyal ac besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kurva Karakteristik I-V, Daerah Kerja, dan Garis Beban DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan perilaku terminal BJT melalui keluarga kurva masukan/keluaran, pemetaan tiga daerah kerja, dan konstruksi garis beban DC sebagai alat bantu penempatan titik operasi tenang (Q-point).</p>
  <details>
  <summary><h3>A. Kurva Karakteristik Masukan ($I_B$ vs $V_{BE}$) dan Pengaruh $V_{CE}$</h3></summary>
  <p><strong>Catatan:</strong> Memahami hubungan non-linear basis-emitor yang menyerupai dioda silikon dan pergeseran minornya akibat tegangan kolektor-emitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kurva masukan BJT untuk menentukan $V_{BE}$ pada arus $I_B$ tertentu serta mengestimasi resistansi masukan DC dan dinamis.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva eksponensial $I_B$ terhadap $V_{BE}$; ambang konduksi efektif $0{,}6\text{--}0{,}7\text{ V}$ untuk arus kecil dan $0{,}75\text{--}0{,}85\text{ V}$ untuk arus puluhan miliampere; pergeseran tipis kurva ke kanan saat $V_{CE}$ naik (efek lebar basis).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_B$: arus basis ($\mu$A atau mA); $V_{BE}$: tegangan basis-emitor (V); $R_{B,\text{DC}} = V_{BE}/I_B$ ($\Omega$); $r_\pi = \Delta V_{BE}/\Delta I_B$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $I_B$ yang diinginkan dari $I_C / h_{FE}$. 2) Baca nilai $V_{BE}$ pada kurva untuk nilai $I_B$ tersebut. 3) Hitung kemiringan lokal $\Delta V_{BE}/\Delta I_B$ untuk memperoleh resistansi masukan dinamis basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904, saat $I_C = 10\text{ mA}$ dan $I_B = 1\text{ mA}$ (kondisi uji saturasi), datasheet mencantumkan $V_{BE(\text{sat})} = 0{,}65\text{--}0{,}85\text{ V}$ (tipikal $0{,}75\text{ V}$). Resistansi DC pada titik itu ialah $0{,}75/0{,}001 = 750\ \Omega$, sedangkan resistansi dinamis jauh lebih kecil karena sifat eksponensial. Latihan: Jika $V_{BE} = 0{,}70\text{ V}$ pada $I_B = 50\ \mu\text{A}$ dan $\beta = 200$, hitung resistansi DC masukan dan bandingkan dengan $r_\pi = \beta V_T / I_C$ pada $V_T = 25{,}85\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kurva masukan Darlington bertingkat dua ($2V_{BE}$, dibahas pada Bab 12). Sumber: onsemi 2N3904-D; Boylestad &amp; Nashelsky (2013), Bab 3.</p>
  <h4>Keterkaitan</h4><p>Membangun di atas Subbab 1.B. Diperlukan untuk penentuan tegangan basis akurat pada bias pembagi tegangan (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $V_{BE}$ selalu tepat $0{,}70\text{ V}$ bahkan saat $I_C$ berada di kisaran $100\ \mu\text{A}$ ($\approx 0{,}55\text{ V}$) atau $500\text{ mA}$ ($>1\text{ V}$).</p>
  </details>
  <details>
  <summary><h3>B. Kurva Karakteristik Keluaran ($I_C$ vs $V_{CE}$) dan Keluarga Arus Basis</h3></summary>
  <p><strong>Catatan:</strong> Membaca plot $I_C$ terhadap $V_{CE}$ dengan parameter $I_B$ konstan untuk membedakan daerah aktif, saturasi, dan cut-off.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak nilai $h_{FE}$, $V_{CE(\text{sat})}$, dan tegangan Early $V_A$ langsung dari grafik kurva keluaran pabrikan.</p>
  <h4>Poin bahasan</h4><p>Kemiringan curam pada daerah saturasi; plateau hampir datar pada daerah aktif maju; kemiringan halus plateau akibat Efek Early; jarak antar-kurva $\Delta I_C / \Delta I_B$ yang tidak seragam di arus sangat tinggi (roll-off $\beta$).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_C$: arus kolektor (mA); $V_{CE}$: tegangan kolektor-emitor (V); $\beta_{\text{DC}} = I_C / I_B$ pada satu titik; $\beta_{\text{ac}} = \Delta I_C / \Delta I_B$ pada $V_{CE}$ konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih titik pada kurva keluaran di daerah aktif ($V_{CE} > 1\text{ V}$). 2) Baca rasio $I_C / I_B$ untuk $\beta_{\text{DC}}$. 3) Ekstrapolasi garis singgung kurva plateau ke kiri hingga memotong sumbu $V_{CE}$ negatif untuk memperoleh $-V_A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suatu kurva $I_B = 20\ \mu\text{A}$, terbaca $I_C = 4{,}0\text{ mA}$ di $V_{CE} = 2\text{ V}$ dan $I_C = 4{,}4\text{ mA}$ di $V_{CE} = 12\text{ V}$. Maka kemiringannya $0{,}4\text{ mA}/10\text{ V} = 40\ \mu\text{S}$, sehingga $r_o = 1/40\ \mu\text{S} = 25\text{ k}\Omega$, dan estimasi $V_A \approx I_C r_o - V_{CE} = 4{,}0\text{ mA}(25\text{ k}\Omega) - 2\text{ V} = 98\text{ V}$. Latihan: Hitung $\beta_{\text{ac}}$ jika kenaikan $I_B$ dari $20\ \mu\text{A}$ ke $30\ \mu\text{A}$ pada $V_{CE} = 5\text{ V}$ menaikkan $I_C$ dari $4{,}1\text{ mA}$ menjadi $5{,}9\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kurva BJT sinyal kecil; kurva keluaran Darlington daya tinggi (TIP120) dibahas pada Bab 13. Sumber: Sedra et al. (2020), Bab 6; Boylestad &amp; Nashelsky (2013), Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 2.A. Menjadi dasar pemetaan daerah kerja (Subbab 2.C) dan perhitungan $r_o$ (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\beta_{\text{DC}}$ selalu sama dengan $\beta_{\text{ac}}$, padahal ketergantungan $\beta$ terhadap $I_C$ membuat keduanya berbeda di arus rendah maupun tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Tiga Daerah Kerja BJT: Cut-off, Aktif Maju, dan Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan syarat tegangan sambungan dan status operasional setiap mode kerja BJT untuk penguatan linear versus pensaklaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan keadaan BJT secara tegas dalam rangkaian DC dan menghindari daerah saturasi/cut-off pada penguat linear.</p>
  <h4>Poin bahasan</h4><p>Cut-off ($V_{BE} < 0{,}5\text{ V}$, $I_C \approx I_{CEO} \approx 0$); aktif maju ($V_{BE} \approx 0{,}7\text{ V}$, $V_{CE} > V_{CE(\text{sat})}$); saturasi keras/lunak ($V_{BE} > 0{,}7\text{ V}$, $V_{BC} > 0$, $\beta_{\text{forced}} < \beta_{\text{min}}$); aturan desain forced beta $I_C/I_B = 10$ untuk saturasi sakelar.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{CE(\text{sat})}$: tegangan saturasi kolektor-emitor (V, mis. $0{,}2\text{ V}$ maks pada 2N3904 @ $10\text{ mA}/1\text{ mA}$); $\beta_{\text{forced}} = I_C / I_B$ (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji arus basis: jika $I_B \le 0$, transistor cut-off. 2) Jika $I_B > 0$, asumsikan aktif dan hitung $I_C = \beta I_B$ lalu $V_{CE}$ dari KVL loop kolektor. 3) Jika hasil $V_{CE} < V_{CE(\text{sat})}$, koreksi status menjadi saturasi: tetapkan $V_{CE} = V_{CE(\text{sat})}$ dan hitung ulang $I_C$ terbatas oleh rangkaian luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rangkaian memiliki $V_{CC} = 10\text{ V}$, $R_C = 1\text{ k}\Omega$, $R_E = 0$, $\beta = 150$, dan $I_B = 0{,}1\text{ mA}$. Asumsi aktif memberi $I_C = 15\text{ mA}$, sehingga $V_{CE} = 10 - 15(1) = -5\text{ V} < 0{,}2\text{ V}$ (tidak mungkin). Status dikoreksi ke saturasi: $I_{C(\text{sat})} = (10 - 0{,}2)/1\text{ k}\Omega = 9{,}8\text{ mA}$, dengan $\beta_{\text{forced}} = 98$. Latihan: Berapa nilai $I_B$ minimum yang diperlukan untuk menjamin saturasi penuh jika kita memakai aturan paksa $\beta_{\text{forced}} = 10$ pada rangkaian tersebut?</p>
  <h4>Batas Cakupan</h4><p>Mode aktif balik (reverse-active) tidak dibahas karena penguatan arusnya sangat kecil dan tidak dipakai pada penguat CE standar. Sumber: onsemi 2N3903/2N3904 Rev. 9; Sedra et al. (2020), Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kurva Subbab 2.B. Kritis untuk memahami kliping sinyal pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan rumus $I_C = \beta I_B$ pada transistor yang sudah jenuh (saturasi), menghasilkan tegangan $V_{CE}$ negatif yang tidak fisik.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi Garis Beban DC dan Penentuan Titik Operasi Tenang (Q-Point)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar garis beban DC dari persamaan KVL loop kolektor-emitor untuk menemukan perpotongan titik kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan titik potong sumbu arus ($I_{C,\text{sat}}$), titik potong tegangan ($V_{CE,\text{cutoff}}$), dan koordinat Q-point $(V_{CEQ}, I_{CQ})$.</p>
  <h4>Poin bahasan</h4><p>Persamaan KVL keluaran $V_{CC} = I_C(R_C + R_E) + V_{CE}$; titik potong horizontal di $V_{CE} = V_{CC}$; titik potong vertikal di $I_C = V_{CC}/(R_C + R_E)$; kemiringan $-1/(R_C + R_E)$; pergeseran Q-point sepanjang garis saat $I_B$ atau $\beta$ berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{CC}$: tegangan catu DC (V); $R_C$: resistor kolektor ($\Omega$); $R_E$: resistor emitor ($\Omega$); $Q(V_{CEQ}, I_{CQ})$: koordinat titik kerja tenang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $I_C = -\frac{1}{R_C + R_E} V_{CE} + \frac{V_{CC}}{R_C + R_E}$. 2) Plot $(V_{CC}, 0)$ dan $(0, V_{CC}/(R_C + R_E))$. 3) Tentukan $I_{CQ}$ dari rangkaian bias lalu cari $V_{CEQ} = V_{CC} - I_{CQ}(R_C + R_E)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $V_{CC} = 15\text{ V}$, $R_C = 3{,}3\text{ k}\Omega$, dan $R_E = 1{,}2\text{ k}\Omega$. Titik potong tegangan ialah $15\text{ V}$, dan arus jenuh ideal $I_{C,\text{max}} = 15/(3{,}3+1{,}2)\text{ k}\Omega = 3{,}33\text{ mA}$. Bila titik kerja berada di $I_{CQ} = 1{,}67\text{ mA}$, maka $V_{CEQ} = 15 - 1{,}67(4{,}5) = 7{,}5\text{ V}$ (tepat di tengah garis beban DC). Latihan: Jika $R_C$ dinaikkan menjadi $4{,}7\text{ k}\Omega$ dengan $I_{CQ}$ tetap $1{,}67\text{ mA}$, hitung kemiringan baru dan koordinat $V_{CEQ}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada garis beban DC; garis beban AC (yang melibatkan $R_L$ dan kapasitor bypass $C_E$) dibahas pada Bab 9 dan Bab 17. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan syarat daerah aktif dari Subbab 2.C. Menjadi alat evaluasi visual di seluruh Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penempatan Q-point di tengah garis beban DC selalu menghasilkan ayunan sinyal AC simetris maksimum, padahal beban AC eksternal $R_L$ membuat kemiringan garis beban AC lebih curam.</p>
  </details>
  <details>
  <summary><h3>E. Batas Daya Hiperbolik dan Ruang Operasi Aman pada Kurva Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menumpangkan kurva daya konstan $P_{D,\max} = V_{CE} I_C$ di atas grafik keluaran dan garis beban DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara matematis dan grafis bahwa garis beban DC tidak memotong zona terlarang di atas hiperbola daya $P_{D,\max}$.</p>
  <h4>Poin bahasan</h4><p>Bentuk kurva hiperbola $I_C = P_{D,\max}/V_{CE}$; titik daya disipasi maksimum pada garis beban resistif (tepat di tengah: $V_{CE} = V_{CC}/2$); perbedaan antara disipasi daya tenang $P_Q$ dengan batas daya puncak saat terjadi kesalahan bias.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{D,\max}$: batas daya kontinu pada suhu ambien kerja (W); $P_{\text{load-line,max}} = V_{CC}^2 / [4(R_C + R_E)]$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung puncak daya pada garis beban DC: $P_{\max} = V_{CC}^2 / [4(R_C + R_E)]$. 2) Jika $P_{\max} < P_{D,\max}(T_A)$, seluruh garis beban aman (bahkan jika transistor terbias ke titik tengah). 3) Jika $P_{\max} > P_{D,\max}(T_A)$, batasi rentang operasi $I_C$ dan $V_{CE}$ atau tambahkan pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PN2222A dengan $V_{CC} = 24\text{ V}$ dan $R_C + R_E = 240\ \Omega$, puncak daya garis beban adalah $24^2 / (4 \times 240) = 0{,}60\text{ W} = 600\text{ mW}$, nyaris menyentuh rating $625\text{ mW}$ @ $25^\circ\text{C}$. Jika $R_C + R_E$ dinaikkan menjadi $330\ \Omega$, daya puncak turun menjadi $576/1320 = 436\text{ mW}$ sehingga jauh lebih aman. Latihan: Tentukan nilai minimum $(R_C + R_E)$ agar seluruh garis beban DC pada $V_{CC} = 18\text{ V}$ berada di bawah $70\%$ batas $P_D = 625\text{ mW}$ untuk 2N3904.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derating daya pulsa dinamis untuk switching PWM atau penguat Kelas D (Buku 11). Sumber: onsemi PN2222A; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan rating keselamatan Subbab 1.E dengan garis beban DC Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa $P_Q$ pada Q-point tanpa mengecek apakah kegagalan bias atau sinyal besar mampu menggeser transistor melewati hiperbola $P_{D,\max}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teknik Pembiasan (Biasing) Dasar: Fixed Bias dan Emitter-Stabilized Bias</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas topologi bias paling sederhana, kelemahannya terhadap variasi $h_{FE}$ antar-unit maupun suhu, serta manfaat langsung penambahan resistor emitor $R_E$ sebagai umpan balik negatif DC.</p>
  <details>
  <summary><h3>A. Analisis Rangkaian Fixed Bias (Bias Arus Basis Tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus basis, arus kolektor, dan tegangan kolektor-emitor pada topologi bias satu resistor $R_B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Q-point rangkaian fixed bias dan membuktikan mengapa rangkaian ini sangat tidak stabil terhadap pergantian transistor.</p>
  <h4>Poin bahasan</h4><p>Topologi $R_B$ dari $V_{CC}$ ke basis; asumsi $I_B = (V_{CC} - V_{BE})/R_B$; ketergantungan linear $I_C = \beta I_B$; dampak sebaran pabrikan $h_{FE} = 100\text{--}300$ pada 2N3904.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_B$: resistor bias basis ($\Omega$); $I_{BQ}$: arus basis tenang (A); $I_{CQ} = \beta I_{BQ}$ (A); $V_{CEQ} = V_{CC} - I_{CQ} R_C$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $I_B = (V_{CC} - V_{BE})/R_B$. 2) Hitung $I_C = \beta I_B$. 3) Hitung $V_{CE} = V_{CC} - I_C R_C$ dan periksa apakah transistor masih di daerah aktif ($V_{CE} > V_{CE(\text{sat})}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $V_{CC} = 12\text{ V}$, $R_B = 220\text{ k}\Omega$, $R_C = 1\text{ k}\Omega$, dan $V_{BE} = 0{,}7\text{ V}$. Maka $I_B = (12 - 0{,}7)/220\text{ k}\Omega = 51{,}4\ \mu\text{A}$. Untuk 2N3904 dengan $\beta = 100$, $I_C = 5{,}14\text{ mA}$ dan $V_{CE} = 6{,}86\text{ V}$ (aktif). Namun jika diganti unit ber-$\beta = 300$, $I_C$ mencoba menjadi $15{,}4\text{ mA}$ sehingga transistor langsung <strong>saturasi</strong> ($V_{CE} \approx 0{,}2\text{ V}$). Latihan: Hitung rentang $R_B$ yang tidak menyebabkan saturasi untuk seluruh unit BC547B ($h_{FE} = 200\text{--}450$) pada $V_{CC} = 10\text{ V}, R_C = 2{,}2\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Digunakan sebagai pembanding edukatif dan bukan topologi bias linear produksi. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; onsemi 2N3903/2N3904 Rev. 9.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode garis beban Subbab 2.D. Menjadi alasan perlunya stabilisasi emitor (Subbab 3.B) dan pembagi tegangan (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fixed bias pada rangkaian produksi massal dengan mengandalkan nilai $h_{FE}$ tipikal tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Topologi Emitter-Stabilized Bias dan Umpan Balik Negatif DC</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan resistor emitor $R_E$ untuk menurunkan sensitivitas titik kerja DC terhadap perubahan $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan KVL loop basis-emitor dengan $R_E$ dan mengevaluasi syarat agar $\beta$ tidak lagi mendominasi $I_{CQ}$.</p>
  <h4>Poin bahasan</h4><p>Mekanisme kompensasi diri: kenaikan $I_C \to V_E$ naik $\to V_{BE}$ mengecil $\to I_B$ turun; impedansi refleksi $(\beta + 1)R_E$ ke loop basis; trade-off disipasi tegangan DC pada $R_E$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_E$: resistor stabilisasi emitor ($\Omega$); $R_{B,\text{eff}} = R_B + (\beta + 1)R_E$ ($\Omega$); $V_E = I_E R_E$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis KVL loop masukan: $V_{CC} - I_B R_B - V_{BE} - (\beta + 1)I_B R_E = 0$. 2) Selesaikan $I_B = (V_{CC} - V_{BE}) / [R_B + (\beta + 1)R_E]$. 3) Hitung $I_C = \beta I_B$ dan $V_{CE} = V_{CC} - I_C(R_C + R_E)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $V_{CC} = 12\text{ V}$, $R_B = 220\text{ k}\Omega$, $R_C = 1\text{ k}\Omega$, dan ditambahkan $R_E = 1\text{ k}\Omega$. Untuk $\beta = 100$: $I_B = 11{,}3 / [220 + 101]\text{ k}\Omega = 35{,}2\ \mu\text{A}$, $I_C = 3{,}52\text{ mA}$, $V_{CE} = 4{,}96\text{ V}$. Jika $\beta = 300$: $I_B = 11{,}3 / [220 + 301]\text{ k}\Omega = 21{,}7\ \mu\text{A}$, $I_C = 6{,}51\text{ mA}$ — variasi $I_C$ turun dari tak terbatas (saturasi) menjadi faktor $1{,}85\times$ saja. Latihan: Hitung persentase perubahan $I_C$ jika $R_E$ dinaikkan menjadi $2{,}2\text{ k}\Omega$ saat $\beta$ berubah dari $100$ ke $300$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kapasitor bypass $C_E$ untuk mengembalikan penguatan AC (dibahas pada Bab 9). Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kelemahan Subbab 3.A. Syarat $(\beta+1)R_E \gg R_B$ mengantar langsung ke topologi bias pembagi tegangan (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $(\beta + 1)$ saat memindahkan $R_E$ ke loop basis dalam persamaan KVL.</p>
  </details>
  <details>
  <summary><h3>C. Topologi Collector-to-Base Feedback Bias (Bias Umpan Balik Kolektor)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis resistor bias $R_B$ yang dihubungkan langsung dari kolektor ke basis untuk menyediakan umpan balik negatif tegangan-shunt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Q-point rangkaian collector-feedback bias dan memahami keunggulan kesederhanaan jumlah komponennya.</p>
  <h4>Poin bahasan</h4><p>Alur kompensasi: jika $I_C$ naik $\to V_C$ turun $\to I_B$ turun; keunggulan dua resistor saja ($R_B, R_C$) untuk rangkaian berruang PCB sempit; efek samping penurunan resistansi masukan AC dan pengurangan ayunan sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_B$: resistor umpan balik DC kolektor-basis ($\Omega$); $I_C' = I_C + I_B = I_E$ arus melewati $R_C$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis KVL: $V_{CC} - I_E R_C - I_B R_B - V_{BE} - I_E R_E = 0$. 2) Substitusi $I_E = (\beta + 1)I_B$ sehingga $I_B = (V_{CC} - V_{BE}) / [R_B + (\beta + 1)(R_C + R_E)]$. 3) Hitung $I_C = \beta I_B$ dan $V_C = V_{CC} - I_E R_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $V_{CC} = 10\text{ V}$, $R_C = 2{,}2\text{ k}\Omega$, $R_E = 0$, $R_B = 220\text{ k}\Omega$, dan $V_{BE} = 0{,}7\text{ V}$. Saat $\beta = 100$: $I_B = 9{,}3/[220 + 101(2{,}2)]\text{ k}\Omega = 21{,}0\ \mu\text{A}$, $I_C = 2{,}10\text{ mA}$, $V_{CE} = 5{,}33\text{ V}$. Saat $\beta = 300$: $I_B = 9{,}3/[220 + 301(2{,}2)]\text{ k}\Omega = 10{,}5\ \mu\text{A}$, $I_C = 3{,}16\text{ mA}$, $V_{CE} = 3{,}02\text{ V}$. Latihan: Hitung berapa nilai $R_B$ agar $V_{CE} = V_{CC}/2 = 5\text{ V}$ saat $\beta = 200$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik splitting $R_B$ dengan kapasitor bypass ke ground untuk memisahkan umpan balik DC dan AC (singgung singkat di Bab 8). Sumber: Horowitz &amp; Hill (2015), Bab 2; Boylestad &amp; Nashelsky (2013), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Alternatif dari Subbab 3.B yang bekerja tanpa mengorbankan ruang tegangan $V_E$. Efek AC $R_B$ dikaitkan dengan Efek Miller pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa arus yang melewati $R_C$ adalah $I_C + I_B$, atau melupakan bahwa tanpa kapasitor decouple $R_B$ ikut membebani masukan lewat Efek Miller.</p>
  </details>
  <details>
  <summary><h3>D. Pembiasan Catu Daya Ganda (Dual-Supply Biasing) dengan Ground pada Basis</h3></summary>
  <p><strong>Catatan:</strong> Merancang bias sangat stabil menggunakan rel $+V_{CC}$ dan $-V_{EE}$ tanpa pembagi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Q-point penguat catu ganda dan menilai kestabilannya saat resistor basis $R_B$ dibuat cukup kecil.</p>
  <h4>Poin bahasan</h4><p>Topologi basis terhubung ke ground melalui $R_B$ dan emitor terhubung ke $-V_{EE}$ melalui $R_E$; alasan $I_E \approx (V_{EE} - V_{BE})/R_E$ hampir bebas dari $\beta$; aplikasi luas sebagai penguat terkopel langsung (direct-coupled) dan pasangan diferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>$+V_{CC}$: catu kolektor positif (V); $-V_{EE}$: catu emitor negatif (V); $V_B = -I_B R_B$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis KVL loop basis-emitor: $0 - I_B R_B - V_{BE} - I_E R_E + V_{EE} = 0$. 2) Selesaikan $I_E = (V_{EE} - V_{BE}) / [R_E + R_B/(\beta + 1)]$. 3) Jika $R_B/(\beta+1) \ll R_E$, gunakan aproksimasi $I_C \approx I_E \approx (V_{EE} - V_{BE})/R_E$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $+V_{CC} = +12\text{ V}$, $-V_{EE} = -12\text{ V}$, $R_B = 10\text{ k}\Omega$, $R_E = 5{,}6\text{ k}\Omega$, $R_C = 3{,}9\text{ k}\Omega$, dan $V_{BE} = 0{,}7\text{ V}$. Maka untuk $\beta = 200$: $I_E = (12 - 0{,}7) / [5{,}6 + 10/201]\text{ k}\Omega = 2{,}00\text{ mA}$. Dengan $I_C \approx 1{,}99\text{ mA}$, $V_C = 12 - 1{,}99(3{,}9) = +4{,}24\text{ V}$, $V_E \approx -0{,}72\text{ V}$, sehingga $V_{CE} = 4{,}96\text{ V}$. Latihan: Hitung selisih $I_C$ jika $\beta$ turun dari $200$ ke $50$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penguat satu transistor; penguat diferensial simetris dibahas pada buku op-amp (Buku 09/14). Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep catu daya simetris dari Buku 09 ke penguat transistor diskret.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan basis $V_B$ selalu tepat $0\text{ V}$ ketika $R_B$ dipilih sangat besar (mis. $470\text{ k}\Omega$), sehingga penurunan $I_B R_B$ menggeser titik kerja.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Komparatif Sensitivitas $\beta$ dan Pemilihan Nilai Standar E24</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga topologi dasar (fixed, emitter-stabilized, collector-feedback) secara kuantitatif dan membulatkan resistor ke deret E24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung indeks sensitivitas perubahan $I_C$ terhadap $\beta$ dan melakukan verifikasi ulang titik kerja setelah pemilihan resistor nilai standar.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan perubahan $\Delta I_C / I_C$ ketika $\beta$ berlipat tiga ($100 \to 300$); aturan pembulatan nilai resistor deret E24 ($\pm 5\%$ atau $\pm 1\%$ E96); dampaknya pada toleransi arus kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta I_C / I_{C1}$: fraksi perubahan arus kolektor (%); toleransi resistor standar E24 ($5\%$) dan E96 ($1\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $I_{C1}$ pada $\beta_{\min}$ dan $I_{C2}$ pada $\beta_{\max}$. 2) Hitung deviasi relatif $(I_{C2} - I_{C1})/I_{C1} \times 100\%$. 3) Pilih nilai resistor standar terdekat (E24) lalu ulangi perhitungan KVL untuk memastikan tidak ada pergeseran melebihi $10\%$ dari target desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari hasil Subbab 3.A–3.C saat $\beta$ naik $100 \to 300$: Fixed Bias mengalami kegagalan saturasi, Emitter-Stabilized naik $+85\%$ ($3{,}52 \to 6{,}51\text{ mA}$), dan Collector-Feedback naik $+50{,}5\%$ ($2{,}10 \to 3{,}16\text{ mA}$). Jika nilai hitung $R_E = 1{,}05\text{ k}\Omega$, pembulatan E24 ke $1{,}0\text{ k}\Omega$ menggeser $I_E$ sebesar $+5\%$ — wajib dicek ulang pada $V_{CE}$. Latihan: Pilih nilai E24 untuk $R_B$ dan $R_C$ pada collector-feedback agar $I_C = 1{,}5\text{ mA} \pm 5\%$ pada $V_{CC} = 12\text{ V}, \beta = 200$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup sensitivitas $\beta$; penurunan formal faktor stabilitas $S_I, S_V, S_\beta$ terhadap suhu disajikan di Bab 5. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; IEC 60063 (deret E24).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan mempersiapkan landasan desain kuantitatif bagi pembiasan pembagi tegangan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil desain akhir dalam angka resistor sembarang (mis. $13{,}47\text{ k}\Omega$) tanpa memeriksa ketersediaan nilai standar komersial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pembiasan Pembagi Tegangan (Voltage-Divider Bias) dan Stabilitas Titik-Q</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar industri untuk bias BJT satu catu daya: pembagi tegangan $R_1\text{-}R_2$ dengan resistor emitor $R_E$, baik menggunakan metode pendekatan kaku maupun analisis Thevenin eksak.</p>
  <details>
  <summary><h3>A. Prinsip Pembagi Tegangan Kaku (Stiff Divider) dan Aturan $\beta R_E \ge 10 R_2$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pembagi tegangan $R_1\text{-}R_2$ mengunci tegangan basis $V_B$ hampir independen terhadap arus basis $I_B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria kekakuan pembagi tegangan untuk menentukan apakah arus basis dapat diabaikan pada analisis cepat.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi $R_1$ (ke $V_{CC}$), $R_2$ (ke ground), dan $R_E$; makna fisis syarat arus pembagi $I_{\text{div}} \ge 10 I_B$; hubungan ekuivalen dengan kriteria $\beta R_E \ge 10 R_2$; kompromi antara kekakuan bias, impedansi masukan AC, dan konsumsi daya statis.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_B$: tegangan node basis (V); $R_1, R_2$: resistor pembagi ($\Omega$); $I_{\text{div}} = V_{CC}/(R_1+R_2)$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji syarat kekakuan: apakah $\beta_{\min} R_E \ge 10 R_2$? 2) Jika terpenuhi, hitung $V_B \approx V_{CC} \frac{R_2}{R_1 + R_2}$. 3) Hitung $V_E = V_B - V_{BE}$, lalu $I_E = V_E / R_E$ dan $V_{CE} = V_{CC} - I_E R_E - I_C R_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $V_{CC} = 12\text{ V}$, $R_1 = 33\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$, $R_E = 1{,}0\text{ k}\Omega$, $R_C = 2{,}2\text{ k}\Omega$, dan $\beta_{\min} = 120$. Uji: $\beta_{\min} R_E = 120\text{ k}\Omega \ge 10 R_2 = 100\text{ k}\Omega$ (kaku!). Maka $V_B \approx 12(10/43) = 2{,}79\text{ V}$, $V_E = 2{,}09\text{ V}$, $I_E = 2{,}09\text{ mA}$, $V_C \approx 7{,}40\text{ V}$, $V_{CE} \approx 5{,}31\text{ V}$. Latihan: Periksa apakah syarat kekakuan masih terpenuhi jika transistor diganti dengan unit yang memiliki $\beta_{\min} = 80$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi hanya valid jika kriteria kekakuan lulus; jika gagal wajib beralih ke analisis Thevenin eksak (Subbab 4.B). Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan stabilitas dari Bab 3. Menjadi metode desain utama pada Bab 7–9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggunakan rumus pembagi tegangan tanpa menguji syarat $\beta R_E \ge 10 R_2$, menghasilkan galat besar saat $R_2$ terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Eksak Menggunakan Teorema Thevenin ($V_{TH}$ dan $R_{TH}$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan eksak titik kerja ketika arus basis tidak dapat diabaikan dibandingkan arus pembagi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah jaringan pembagi tegangan ke sumber Thevenin $(V_{TH}, R_{TH})$ dan menghitung Q-point secara presisi untuk semua nilai $\beta$.</p>
  <h4>Poin bahasan</h4><p>Definisi $V_{TH}$ sebagai tegangan terbuka basis; definisi $R_{TH} = R_1 \parallel R_2$; persamaan KVL tunggal yang persis sama bentuknya dengan emitter-stabilized bias; perbandingan galat metode pendekatan vs eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{TH} = V_{CC} \frac{R_2}{R_1 + R_2}$ (V); $R_{TH} = \frac{R_1 R_2}{R_1 + R_2}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $V_{TH}$ dan $R_{TH}$. 2) Hitung $I_B = (V_{TH} - V_{BE}) / [R_{TH} + (\beta + 1)R_E]$. 3) Hitung $I_C = \beta I_B$, $I_E = (\beta + 1)I_B$, dan $V_{CE} = V_{CC} - I_C R_C - I_E R_E$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan rangkaian Subbab 4.A tetapi turunkan $\beta = 50$ ($\beta R_E = 50\text{ k}\Omega < 10 R_2 = 100\text{ k}\Omega$). Diperoleh $V_{TH} = 2{,}79\text{ V}$ dan $R_{TH} = (33 \times 10)/43 = 7{,}67\text{ k}\Omega$. Arus basis eksak: $I_B = (2{,}79 - 0{,}7)/[7{,}67 + 51(1{,}0)] = 35{,}6\ \mu\text{A}$, $I_C = 1{,}78\text{ mA}$, $I_E = 1{,}82\text{ mA}$ — galat metode pendekatan mencapai $+14{,}8\%$. Latihan: Hitung nilai eksak $I_C$ dan $V_{CE}$ pada rangkaian tersebut bila $\beta = 200$, lalu hitung persentase galat terhadap $2{,}09\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap tegangan $V_{BE}$ konstan $0{,}7\text{ V}$; koreksi iteratif $V_{BE}(I_C)$ dilakukan pada Subbab 4.D bila perlu akurasi milivolt. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.A. Dipakai kembali untuk perhitungan impedansi masukan dan faktor stabilitas $S_I, S_V, S_\beta$ di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_1 + R_2$ alih-alih $R_1 \parallel R_2$ saat menghitung resistansi Thevenin $R_{TH}$.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Pembagian Ruang Tegangan (Rule of Thirds) untuk Penguat CE</h3></summary>
  <p><strong>Catatan:</strong> Menentukan alokasi optimal tegangan catu $V_{CC}$ antara $R_E$, $V_{CE}$, dan $R_C$ untuk mencapai keseimbangan stabilitas dan ayunan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mensintesis keempat resistor bias ($R_1, R_2, R_C, R_E$) dari spesifikasi $V_{CC}$ dan $I_{CQ}$ saja.</p>
  <h4>Poin bahasan</h4><p>Alokasi klasik: $V_E \approx (0{,}1\text{--}0{,}33) V_{CC}$, $V_{CE} \approx (0{,}4\text{--}0{,}5) V_{CC}$, dan sisanya jatuh di $R_C$; alasan $V_E$ tidak boleh terlalu kecil ($< 1\text{ V}$) agar variasi $V_{BE}$ tidak menggeser $I_C$ secara drastis; batas ayunan kolektor.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_E$: tegangan DC emitor (V); $V_{RC} = I_C R_C$ (V); $V_{CEQ}$: tegangan tenang kolektor-emitor (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih $V_E \approx 0{,}15\text{--}0{,}25 V_{CC}$ (minimal $1\text{ V}$). 2) Hitung $R_E = V_E / I_{CQ}$. 3) Pilih $V_C \approx V_E + 0{,}5(V_{CC} - V_E)$ sehingga $V_{CE}$ maksimal untuk ayunan simetris, lalu $R_C = (V_{CC} - V_C)/I_{CQ}$. 4) Hitung $R_2 \le 0{,}1 \beta_{\min} R_E$ dan $R_1 = R_2(V_{CC}/V_B - 1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain penguat CE 2N3904 ($\beta_{\min} = 100$) dengan $V_{CC} = 12\text{ V}$ dan $I_{CQ} = 2\text{ mA}$. Pilih $V_E = 2{,}0\text{ V} \to R_E = 1{,}0\text{ k}\Omega$. Sisa tegangan $10\text{ V}$ dibagi dua: $V_{CE} = 5{,}0\text{ V}$, $V_{RC} = 5{,}0\text{ V} \to R_C = 2{,}5\text{ k}\Omega$ (E24: $2{,}4\text{ k}\Omega$). Untuk $R_2 \le 10\text{ k}\Omega$, pilih $R_2 = 10\text{ k}\Omega$; dengan $V_B = 2{,}7\text{ V}$, $R_1 = 10(12/2{,}7 - 1) = 34{,}4\text{ k}\Omega$ (E24: $33\text{ k}\Omega$). Latihan: Ulangi sintesis keempat resistor tersebut untuk $V_{CC} = 9\text{ V}$ dan $I_{CQ} = 1{,}5\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Alokasi sepertiga/seperempat ini untuk beban AC ringan; bila $R_L$ kecil, optimasi pindah ke garis beban AC (Bab 17). Sumber: Horowitz &amp; Hill (2015), Bab 2; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Subbab 4.A dan 4.B menjadi prosedur sintesis lengkap.</p>
  <h4>Kesalahan umum</h4><p>Memilih $V_E = 0{,}2\text{ V}$ pada catu $12\text{ V}$ karena ingin ayunan besar, padahal perubahan $V_{BE}$ sebesar $0{,}1\text{ V}$ akibat suhu akan mengubah $I_C$ sebesar $50\%$.</p>
  </details>
  <details>
  <summary><h3>D. Desain Tegangan Rendah ($V_{CC} = 3{,}3\text{--}5\text{ V}$) dan Koreksi Iteratif $V_{BE}$</h3></summary>
  <p><strong>Catatan:</strong> Menangani kendala headroom tegangan sempit pada sistem digital/baterai modern serta teknik koreksi nilai $V_{BE}(I_C)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan alokasi $V_E$ pada catu daya rendah dan menyelesaikan dua iterasi perhitungan $V_{BE}$ aktual.</p>
  <h4>Poin bahasan</h4><p>Kendala catu $3{,}3\text{ V}$ dan $5\text{ V}$; batas minimum $V_E \approx 0{,}5\text{--}1{,}0\text{ V}$ pada sistem portabel; penggunaan rumus $V_{BE2} = V_{BE1} + V_T \ln(I_{C2}/I_{C1})$ untuk presisi bias pada arus rendah ($< 0{,}5\text{ mA}$) maupun arus tinggi ($> 50\text{ mA}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{BE,\text{ref}}$: tegangan referensi (mis. $0{,}70\text{ V}$ @ $10\text{ mA}$); $I_{C,\text{iter}}$: arus hasil iterasi ke-$k$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $I_C^{(1)}$ dengan asumsi awal $V_{BE}^{(0)} = 0{,}70\text{ V}$. 2) Perbarui $V_{BE}^{(1)} = V_{BE,\text{ref}} + V_T \ln(I_C^{(1)}/I_{C,\text{ref}})$. 3) Hitung ulang $I_C^{(2)}$ hingga perubahan $|I_C^{(k)} - I_C^{(k-1)}| < 1\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu $V_{CC} = 3{,}3\text{ V}$ dengan target $I_C = 0{,}2\text{ mA}$, asumsi awal $V_{BE} = 0{,}70\text{ V}$ memberi $V_E = 0{,}50\text{ V}$ bila $V_B = 1{,}20\text{ V}$. Koreksi logaritmik dari referensi $0{,}70\text{ V}$ @ $10\text{ mA}$: $V_{BE}^{(1)} = 0{,}70 + 0{,}02585 \ln(0{,}2/10) = 0{,}60\text{ V}$. Akibatnya $V_E$ aktual menjadi $0{,}60\text{ V}$ dan $I_C$ melonjak $+20\%$ menjadi $0{,}24\text{ mA}$ jika tidak dikoreksi. Latihan: Lakukan iterasi kedua untuk mendapatkan $V_{BE}^{(2)}$ pada $V_E = 0{,}60\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penguat rail-to-rail berbasis CMOS/op-amp (Buku 09). Sumber: Sedra et al. (2020), Bab 6–7; onsemi 2N3904-D.</p>
  <h4>Keterkaitan</h4><p>Pengembangan kasus batas dari Subbab 4.C. Berguna saat merancang pre-amp sensor bertenaga baterai 3,3 V.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan aturan $V_E = V_{CC}/3$ pada catu $3{,}3\text{ V}$ sehingga hanya menyisakan ruang $2{,}2\text{ V}$ untuk $V_{CE} + V_{RC}$, menyebabkan kliping dini.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off Resistansi Input Pembagi Tegangan dan Konsumsi Daya Statis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan terbalik antara kekakuan bias ($R_1, R_2$ kecil), impedansi masukan penguat ($Z_{in}$), dan arus boros pembagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $R_1, R_2$ yang optimal dengan mempertimbangkan beban sumber $R_S$ dan efisiensi daya pada rangkaian bertenaga baterai.</p>
  <h4>Poin bahasan</h4><p>Persamaan $Z_{in} = R_1 \parallel R_2 \parallel Z_{in,\text{base}}$; rugi daya statis $P_{\text{div}} = V_{CC}^2 / (R_1 + R_2)$; efek pembebanan sinyal oleh $R_{TH}$; kapan beralih ke pasangan Darlington atau transistor $\beta$ tinggi (BC547C).</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{in}$: impedansi masukan penguat ($\Omega$); $P_{\text{div}}$: daya diam pembagi tegangan (W); $R_S$: resistansi dalam sumber sinyal ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung impedansi masukan total $Z_{in} = R_{TH} \parallel (\beta + 1)(r_e + R_E')$. 2) Evaluasi faktor pelemahan sinyal $Z_{in}/(R_S + Z_{in})$. 3) Hitung daya diam $P_{\text{div}} = V_{CC}^2 / (R_1 + R_2)$ dan bandingkan dengan daya diam kolektor $V_{CC} I_{CQ}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Subbab 4.A ($R_1 = 33\text{ k}\Omega, R_2 = 10\text{ k}\Omega, V_{CC} = 12\text{ V}$), $R_{TH} = 7{,}67\text{ k}\Omega$ dan $P_{\text{div}} = 144/43\text{ k}\Omega = 3{,}35\text{ mW}$ (sekitar $13\%$ dari daya kolektor $25\text{ mW}$). Jika sumber memiliki $R_S = 10\text{ k}\Omega$, sinyal terbagi turun menjadi sekitar $7{,}67/(10+7{,}67) = 43\%$ bahkan sebelum masuk ke basis. Latihan: Jika 2N3904 diganti dengan BC547C ($\beta_{\min} = 420$), berapa kali lipat $R_1$ dan $R_2$ dapat dinaikkan agar kekakuan bias tetap terjaga?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik bootstrap AC untuk menaikkan impedansi masukan efektif (dibahas singkat di Bab 11). Sumber: onsemi BC546/BC547/BC548; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4. Menjadi pijakan langsung untuk memahami motivasi penggunaan Darlington (Bab 12) ketika $Z_{in}$ sangat tinggi dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Membuat $R_1$ dan $R_2$ terlalu kecil demi stabilitas DC maksimum hingga menguras baterai dan membebani mikrofon/sensor berimpedansi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Analisis Stabilitas Termal, Faktor Stabilitas S_I, S_V, S_beta, dan Pelarian Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan pergeseran titik kerja DC akibat suhu dan variasi parameter transistor menggunakan faktor stabilitas klasik, analisis disipasi daya sambungan, serta teknik pencegahan pelarian termal.</p>
  <details>
  <summary><h3>A. Penurunan Faktor Stabilitas Arus Bocor ($S_I = \partial I_C / \partial I_{CBO}$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan turunan parsial $I_C$ terhadap arus bocor $I_{CBO}$ untuk mengkuantifikasi ketahanan rangkaian terhadap pemanasan suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S_I$ secara tepat untuk fixed bias, emitter-stabilized, collector-feedback, dan voltage-divider bias.</p>
  <h4>Poin bahasan</h4><p>Persamaan umum $I_C = \beta I_B + (\beta + 1)I_{CBO}$; penurunan umum $S_I = (1 + \beta) / (1 - \beta \frac{\partial I_B}{\partial I_C})$; nilai ekstrem $S_I = \beta + 1$ pada fixed bias vs $S_I \approx 1 + R_{TH}/R_E$ pada pembagi tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_I = S(I_{CO}) = \frac{\partial I_C}{\partial I_{CBO}}$ (tanpa satuan, rentang ideal mendekati $1$); $R_{TH} = R_1 \parallel R_2$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk pembagi tegangan dengan $R_{TH}$ dan $R_E$: $S_I = \frac{(\beta + 1)(1 + R_{TH}/R_E)}{\beta + 1 + R_{TH}/R_E}$. 2) Hitung pergeseran arus: $\Delta I_C \approx S_I \Delta I_{CBO}$. 3) Bandingkan terhadap $I_{CQ}$ nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah 2N3904 ($\beta = 150$) dalam fixed bias memiliki $S_I = 151$. Jika $R_{TH} = 7{,}67\text{ k}\Omega$ dan $R_E = 1{,}0\text{ k}\Omega$ (pembagi tegangan), maka $S_I = [151(1 + 7{,}67)] / [151 + 7{,}67] = 8{,}24$ — pengurangan sensitivitas sebesar <strong>$18{,}3$ kali lipat</strong>. Latihan: Hitung $S_I$ untuk rangkaian PN2222A ($\beta = 100$) pada $125^\circ\text{C}$ ($\Delta I_{CBO} \approx 10\ \mu\text{A}$) untuk fixed bias versus pembagi tegangan dengan $R_{TH}/R_E = 5$, lalu hitung $\Delta I_C$ masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran DC termal; efek bocor kolektor-basis pada impedansi tinggi RF dibahas di Buku 16. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Millman &amp; Halkias (1972), *Integrated Electronics*.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis empiris suhu Subbab 1.C dan model Thevenin Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai $S_I = 1$ dapat dicapai secara praktis tanpa membuat $R_{TH} \to 0$ (yang akan memutus sinyal AC masukan).</p>
  </details>
  <details>
  <summary><h3>B. Faktor Stabilitas Tegangan Basis-Emitor ($S_V = \partial I_C / \partial V_{BE}$) dan Efek Suhu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh langsung koefisien suhu $-2\text{ mV}/^\circ\text{C}$ dari $V_{BE}$ terhadap kestabilan arus kolektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar perubahan $\Delta I_C$ akibat perubahan suhu ruang ke suhu operasi maksimum menggunakan $S_V$.</p>
  <h4>Poin bahasan</h4><p>Mengapa pada silikon modern (di bawah $100^\circ\text{C}$) pergeseran $V_{BE}$ jauh lebih dominan daripada $I_{CBO}$; rumus $S_V = -\beta / [R_{TH} + (\beta + 1)R_E]$; pendekatan $-1/R_E$ saat bias kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_V = S(V_{BE}) = \frac{\partial I_C}{\partial V_{BE}}$ (A/V atau mA/V); $\Delta V_{BE} \approx -0{,}002 \Delta T$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $S_V = -\beta / [R_{TH} + (\beta + 1)R_E]$. 2) Untuk kenaikan suhu $\Delta T$, hitung $\Delta V_{BE} = -2\text{ mV}/^\circ\text{C} \times \Delta T$. 3) Hitung $\Delta I_C = S_V \Delta V_{BE}$ (tanda positif karena kedua faktor negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian pembagi tegangan dengan $\beta = 150$, $R_{TH} = 7{,}67\text{ k}\Omega$, $R_E = 1{,}0\text{ k}\Omega$: $S_V = -150 / [7{,}67 + 151]\text{ k}\Omega = -0{,}945\text{ mA/V}$. Bila suhu naik dari $25^\circ\text{C}$ ke $75^\circ\text{C}$ ($\Delta T = +50^\circ\text{C}$, $\Delta V_{BE} = -0{,}10\text{ V}$), maka $\Delta I_C = (-0{,}945)(-0{,}10) = +0{,}095\text{ mA}$ ($+4{,}5\%$ dari $2{,}09\text{ mA}$). Latihan: Bandingkan $\Delta I_C$ jika $R_E$ diperkecil menjadi $220\ \Omega$ dengan $R_{TH} = 7{,}67\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi $V_{BE}$ memakai dioda seri eksternal (dibahas singkat pada Subbab 5.E dan lebih mendalam pada bias Kelas AB Buku 11). Sumber: Boylestad &amp; Nashelsky (2013), Bab 4; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 5.A. Menjelaskan mengapa desain dengan $V_E \ge 1\text{ V}$ wajib dilakukan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi $\Delta V_{BE}$ pada suhu $25^\circ\text{C} \to 85^\circ\text{C}$ karena hanya berfokus pada perubahan $\beta$.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Stabilitas Penguatan Arus ($S_\beta = \partial I_C / \partial \beta$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak sebaran manufaktur $\beta$ antar-unit transistor terhadap arus kolektor tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deviasi $I_C$ secara eksak saat $\beta$ berubah dari $\beta_1$ ke $\beta_2$ memakai persamaan beda hingga $S_\beta$.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak perubahan $I_C$ ketika $\beta$ bergeser dari $\beta_1$ ke $\beta_2$; peran rasio $R_{TH}/R_E$ dalam menekan $S_\beta$; aplikasi pada penguat produksi massal tanpa penyetelan potensiometer manual.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_\beta = \frac{I_{C1}(1 + R_{TH}/R_E)}{\beta_1 [1 + \beta_2 + R_{TH}/R_E]}$ atau bentuk integral $\frac{\Delta I_C}{I_{C1}} = \frac{\Delta \beta}{\beta_1} \cdot \frac{1 + R_{TH}/R_E}{1 + \beta_2 + R_{TH}/R_E}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio $k = R_{TH}/R_E$. 2) Evaluasi $\Delta I_C = I_{C1} \frac{\beta_2 - \beta_1}{\beta_1} \frac{1 + k}{1 + \beta_2 + k}$. 3) Jumlahkan total pergeseran terburuk: $\Delta I_{C,\text{total}} = S_I \Delta I_{CBO} + S_V \Delta V_{BE} + S_\beta \Delta \beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian pembagi tegangan $I_{C1} = 2{,}0\text{ mA}$, $k = R_{TH}/R_E = 7{,}67$, ketika $\beta$ naik dari $\beta_1 = 100$ ke $\beta_2 = 300$: $\Delta I_C = 2{,}0 \times \frac{200}{100} \times \frac{8{,}67}{308{,}67} = +0{,}112\text{ mA}$ (hanya <strong>$+5{,}6\%$</strong> meski $\beta$ naik $300\%$). Latihan: Hitung total pergeseran terburuk $\Delta I_{C,\text{total}}$ jika pada saat bersamaan suhu naik $+50^\circ\text{C}$ ($\Delta V_{BE} = -0{,}1\text{ V}$, $\Delta I_{CBO} = 0{,}3\ \mu\text{A}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran titik kerja DC; variasi penguatan AC akibat $\beta$ dibahas di Bab 7–8. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi trio faktor stabilitas $(S_I, S_V, S_\beta)$ bersama Subbab 5.A dan 5.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai turunan parsial $S_\beta$ pada $\beta_1$ tunggal untuk lonjakan $\Delta \beta$ yang besar ($100 \to 300$), sehingga memprediksi pergeseran lebih besar dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Pelarian Termal (Thermal Runaway) dan Kriteria Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis umpan balik positif elektro-termal antara disipasi daya $P_Q$, suhu sambungan $T_J$, dan arus kolektor $I_C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menguji syarat stabilitas termal $\frac{\partial P_Q}{\partial T_J} < \frac{1}{R_{\theta JA}}$ untuk penguat BJT maupun Darlington.</p>
  <h4>Poin bahasan</h4><p>Siklus umpan balik positif: $T_J \uparrow \to I_C \uparrow \to P_Q \uparrow \to T_J \uparrow$; mengapa pelarian termal mencapai titik balik di $V_{CE} = V_{CC}/2$; peran langsung $R_E$ dan heatsink untuk menurunkan $R_{\theta JA}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\theta JA} = R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$ ($^\circ\text{C/W}$); $\frac{\partial P_Q}{\partial T_J}$: laju perubahan disipasi terhadap suhu (W/$^\circ$C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $P_Q = I_C [V_{CC} - I_C(R_C + R_E)]$. 2) Turunkan terhadap $T_J$: $\frac{\partial P_Q}{\partial T_J} = [V_{CC} - 2 I_C(R_C + R_E)] \frac{\partial I_C}{\partial T_J}$. 3) Pastikan nilainya $< 1/R_{\theta JA}$. Catatan kunci: jika $V_{CEQ} \le V_{CC}/2$, maka $V_{CC} - 2 I_C(R_C + R_E) \le 0$ sehingga pelarian termal <strong>mustahil</strong> terjadi pada beban resistif DC!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah 2N3904 ($R_{\theta JA} = 200^\circ\text{C/W} \to 1/R_{\theta JA} = 5{,}0\text{ mW}/^\circ\text{C}$) beroperasi pada $V_{CC} = 20\text{ V}$, $R_C + R_E = 500\ \Omega$, $I_C = 10\text{ mA}$ ($V_{CE} = 15\text{ V} > V_{CC}/2$). Jika laju $\frac{\partial I_C}{\partial T_J} = 0{,}6\text{ mA}/^\circ\text{C}$, maka $\frac{\partial P_Q}{\partial T_J} = (20 - 10)(0{,}6\text{ mW}) = 6{,}0\text{ mW}/^\circ\text{C} > 5{,}0\text{ mW}/^\circ\text{C}$ (<strong>berisiko thermal runaway!</strong>). Latihan: Tentukan nilai $I_C$ atau $R_E$ baru agar syarat stabilitas termal terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan untuk penguat sinyal kecil hingga menengah; teknik thermal coupling dan sensor suhu pada penguat daya tinggi dibahas di Buku 11. Sumber: Sedra et al. (2020), Bab 12; Millman &amp; Halkias (1972).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan $S_I, S_V$ (Subbab 5.A–5.B) dengan resistansi termal $R_{\theta JA}$ (Subbab 1.E).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat $V_{CEQ} \le V_{CC}/2$ pada penguat bertegangan tinggi dan mengira transistor TO-92 kecil kebal terhadap thermal runaway.</p>
  </details>
  <details>
  <summary><h3>E. Kompensasi Dioda untuk Pergeseran $V_{BE}$ dan Pemasangan Termal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dioda silikon atau transistor terhubung-dioda seri dengan pembagi tegangan untuk melacak dan membatalkan koefisien suhu $V_{BE}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jaringan pembias berkompensasi dioda yang menekan pergeseran $\Delta I_C$ terhadap suhu hingga mendekati nol.</p>
  <h4>Poin bahasan</h4><p>Prinsip pelacakan suhu: memasang dioda D1 sejenis ($-2\text{ mV}/^\circ\text{C}$) secara termal dekat dengan transistor Q1; alasan $V_{TH}(T)$ bergeser seirama dengan $V_{BE}(T)$; kompensasi $2\times$ dioda untuk pasangan Darlington ($-4\text{ mV}/^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_D$: tegangan maju dioda kompensasi (V); $\Delta V_D/\Delta T \approx -2\text{ mV}/^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasang dioda D1 seri dengan kaki bawah $R_2$ menuju ground. 2) Persamaan tegangan: $V_B = \frac{R_2}{R_1+R_2}(V_{CC} - V_D) + V_D$. 3) Agar $\Delta V_B \approx \Delta V_{BE}$, jaga $R_2 \gg R_1$ atau gunakan penguat cermin arus/transistor diode-connected sejenis pada arus identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dioda silikon dipasang seri pada kaki bawah $R_2$ dan memiliki $R_2/(R_1+R_2) = 0{,}2$, maka koefisien suhu $V_B$ adalah $(1 - 0{,}2)(-2\text{ mV}/^\circ\text{C}) = -1{,}6\text{ mV}/^\circ\text{C}$. Sisa ketidaksesuaian terhadap $V_{BE}$ ($-2{,}0\text{ mV}/^\circ\text{C}$) tinggal $-0{,}4\text{ mV}/^\circ\text{C}$ — turun <strong>80%</strong> dari kondisi tanpa kompensasi. Latihan: Tentukan berapa buah dioda seri yang dibutuhkan jika Q1 diganti pasangan Darlington TIP120 yang memiliki $\Delta V_{BE}/\Delta T \approx -4\text{ mV}/^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema VBE multiplier untuk penguat Kelas AB (Buku 11). Sumber: Horowitz &amp; Hill (2015), Bab 2; Boylestad &amp; Nashelsky (2013), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5. Konsep pelacakan dioda menjadi jembatan menuju sumber arus aktif (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan dioda kompensasi jauh dari transistor (di sisi PCB yang dingin), sehingga suhu sambungan keduanya tidak lagi sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Model Sinyal Kecil BJT: Hybrid-pi, Model-T, dan Parameter Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah rangkaian transistor non-linear menjadi jaringan linear setara AC di sekitar titik kerja Q-point, sebagai bahasa analisis penguatan tegangan, penguatan arus, dan impedansi.</p>
  <details>
  <summary><h3>A. Linearisasi Sinyal Kecil dan Syarat $v_{be} \ll V_T$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas amplitudo sinyal AC pada sambungan basis-emitor agar respon eksponensial dapat didekati secara linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas tegangan puncak sinyal $v_{be}$ agar distorsi harmonik akibat suku kuadratik tetap rendah.</p>
  <h4>Poin bahasan</h4><p>Ekspansi deret Taylor dari $e^{v_{be}/V_T}$; mengapa syarat sinyal kecil didefinisikan sebagai $v_{be} < 5\text{--}10\text{ mV}_p$; pengertian superposisi komponen DC + AC.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{be}$: tegangan sinyal kecil AC basis-emitor (V); $V_T \approx 25{,}85\text{ mV}$ @ $300\text{ K}$; rasio suku kuadratik terhadap linear $\frac{1}{2}(v_{be}/V_T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $i_C = I_{CQ} e^{v_{be}/V_T} \approx I_{CQ}\left(1 + \frac{v_{be}}{V_T} + \frac{1}{2}\left(\frac{v_{be}}{V_T}\right)^2\right)$. 2) Pisahkan komponen AC linear: $i_c = (I_{CQ}/V_T) v_{be} = g_m v_{be}$. 3) Hitung estimasi distorsi orde kedua: $D_2 \approx \frac{v_{be,p}}{4 V_T}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $v_{be,p} = 5\text{ mV}$ dan $V_T = 25{,}85\text{ mV}$, suku distorsi harmonik kedua $D_2 \approx 5 / (4 \times 25{,}85) = 4{,}8\%$. Jika $v_{be,p}$ naik menjadi $25\text{ mV}$, distorsi melonjak menjadi $24\%$ sehingga asumsi linear sinyal kecil tidak lagi akurat. Latihan: Tentukan tegangan puncak $v_{be,p}$ maksimum agar distorsi orde kedua tetap di bawah $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Distorsi sinyal besar dan analisis THD lengkap dibahas pada Bab 17. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjembatani persamaan eksponensial Subbab 1.B ke seluruh model AC Bab 6–10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus penguatan sinyal kecil tanpa degenerasi emitor untuk sinyal masukan $100\text{ mV}_p$.</p>
  </details>
  <details>
  <summary><h3>B. Model Hybrid-$\pi$: Transkonduktansi $g_m$, Resistansi $r_\pi$, dan $r_o$</h3></summary>
  <p><strong>Catatan:</strong> Membangun rangkaian ekivalen hybrid-$\pi$ lengkap beserta cara menghitung setiap elemen dari Q-point DC dan tegangan Early.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung nilai numerik $g_m$, $r_\pi$, $r_e$, dan $r_o$ dari data $I_{CQ}$, $\beta$, dan $V_A$.</p>
  <h4>Poin bahasan</h4><p>Arti fisik $g_m = I_{CQ}/V_T$ (hanya bergantung pada arus kolektor dan suhu); $r_\pi = \beta / g_m$; hubungan $r_e = \alpha / g_m \approx 25\text{ mV}/I_E$; penambahan $r_o$ di sisi keluaran kolektor-emitor dan resistansi basis intrinsik $r_x$ ($r_{bb'}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$g_m$: transkonduktansi (S atau mA/V); $r_\pi$: resistansi basis-emitor sinyal kecil ($\Omega$); $r_e$: resistansi emitor intrinsik ($\Omega$); $r_o$: resistansi keluaran ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $g_m = I_{CQ} / V_T$. 2) Hitung $r_\pi = \beta / g_m$. 3) Hitung $r_e = V_T / I_{EQ} = \alpha / g_m$. 4) Hitung $r_o = (V_A + V_{CEQ}) / I_{CQ}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah 2N3904 beroperasi pada $I_{CQ} = 2\text{ mA}$, $\beta = 200$, $V_{CEQ} = 5\text{ V}$, dan $V_A = 100\text{ V}$ ($V_T = 25{,}85\text{ mV}$). Diperoleh $g_m = 2\text{ mA}/25{,}85\text{ mV} = 77{,}4\text{ mA/V}$, $r_\pi = 200/0{,}0774 = 2{,}58\text{ k}\Omega$, $r_e \approx 12{,}9\ \Omega$, dan $r_o = 105/0{,}002 = 52{,}5\text{ k}\Omega$. Latihan: Hitung ulang keempat parameter tersebut pada $I_{CQ} = 0{,}5\text{ mA}$ dan jelaskan mengapa $r_\pi$ naik empat kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Model frekuensi rendah (tanpa $C_\pi$ dan $C_\mu$); kapasitansi internal ditambahkan pada Bab 10. Sumber: Sedra et al. (2020), Bab 7; Gray et al. (2009), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Digunakan secara langsung untuk menganalisis penguat CE tanpa dan dengan degenerasi (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $g_m$ memakai arus $I_C$ saturasi atau memakai $\beta_{\text{DC}}$ yang jauh berbeda dari $\beta_{\text{ac}}$.</p>
  </details>
  <details>
  <summary><h3>C. Model-T (T-Model) dan Kemudahan Analisis Degenerasi Emitor</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan representasi ekivalen model-T yang menempatkan $r_e$ langsung pada cabang emitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kapan model-T jauh lebih cepat dan intuitif dibanding hybrid-$\pi$, khususnya untuk Common-Base dan CE dengan $R_E$.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi matematis antara hybrid-$\pi$ dan model-T; representasi sumber arus $i_c = \alpha i_e = g_m v_{be}$; penyederhanaan analisis ketika resistor eksternal $R_E$ terhubung seri dengan $r_e$.</p>
  <h4>Definisi &amp; notasi</h4><p>$r_e = \alpha / g_m = V_T / I_E$ ($\Omega$); $i_e = v_{be}/r_e$ (A); $i_c = \alpha i_e$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ganti sambungan basis-emitor dengan resistansi $r_e$ menuju emitor. 2) Tempatkan sumber arus $\alpha i_e$ dari kolektor ke basis. 3) Untuk CE dengan $R_E$, impedansi basis langsung terlihat sebagai $(\beta + 1)(r_e + R_E)$ dan penguatan sebagai $-\frac{\alpha R_C}{r_e + R_E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $I_E = 1{,}0\text{ mA}$ ($r_e = 25{,}85\ \Omega$), $\beta = 100$ ($\alpha = 0{,}990$), $R_E = 470\ \Omega$, dan $R_C = 4{,}7\text{ k}\Omega$: dengan model-T langsung terbaca $Z_{in,b} = 101(25{,}85 + 470) = 50{,}1\text{ k}\Omega$ dan $A_v = -0{,}990(4700)/(25{,}85 + 470) = -9{,}38\text{ V/V}$. Latihan: Verifikasi bahwa model hybrid-$\pi$ memberikan nilai $A_v$ yang identik dengan ketelitian tiga angka signifikan.</p>
  <h4>Batas Cakupan</h4><p>Pada model-T, penempatan $r_o$ kurang sederhana ketika $R_E \neq 0$; gunakan hybrid-$\pi$ saat Efek Early dominan. Sumber: Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Pelengkap langsung Subbab 6.B. Menjadi metode utama pada Bab 8 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\alpha = \beta/(\beta + 1)$ sehingga arus kolektor yang muncul lebih kecil sedikit dari arus emitor, atau salah mencampur $r_\pi$ dan $r_e$.</p>
  </details>
  <details>
  <summary><h3>D. Parameter Hibrida ($h_{ie}, h_{re}, h_{fe}, h_{oe}$) dan Konversi ke Hybrid-$\pi$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter datasheet klasik dua-kutub ($h$-parameters) dengan parameter desain modern $(g_m, r_\pi, r_o)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tabel karakteristik sinyal kecil $1\text{ kHz}$ pada datasheet 2N3904 dan mengonversinya menjadi model hybrid-$\pi$.</p>
  <h4>Poin bahasan</h4><p>Definisi keempat parameter: $h_{ie}$ (impedansi masukan), $h_{re}$ (rasio umpan balik tegangan balik), $h_{fe}$ (penguatan arus sinyal kecil), $h_{oe}$ (admitansi keluaran); alasan datasheet masih mencantumkan parameter $h$ pada $f = 1\text{ kHz}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{ie} \approx r_\pi + r_x$ ($\Omega$); $h_{fe} \approx \beta_{\text{ac}}$ (tanpa satuan); $h_{oe} \approx 1/r_o$ (S atau $\mu$mho); $h_{re}$ (tanpa satuan, orde $10^{-4}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca nilai $h_{ie}, h_{fe}, h_{oe}, h_{re}$ pada kondisi uji datasheet (biasanya $I_C = 1\text{ mA}, V_{CE} = 10\text{ V}, f = 1\text{ kHz}$). 2) Konversi: $r_o \approx 1/h_{oe}$, $g_m \approx h_{fe}/h_{ie}$, $r_\pi \approx h_{ie}$. 3) Skalakan $g_m$ proporsional dengan $I_{CQ}/I_{C,\text{test}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Datasheet onsemi 2N3904 ($I_C = 1\text{ mA}, V_{CE} = 10\text{ V}, f = 1\text{ kHz}$) mencantumkan $h_{ie} \le 10\text{ k}\Omega$, $h_{re} \le 8 \times 10^{-4}$, dan $h_{oe} \le 40\ \mu\text{mhos}$. Untuk batas $h_{oe} = 40\ \mu\text{S}$, diperoleh resistansi keluaran minimum $r_o = 1/40\ \mu\text{S} = 25\text{ k}\Omega$ (setara $V_A \approx 25\text{ k}\Omega \times 1\text{ mA} = 25\text{ V}$ pada batas terburuk). Latihan: Jika suatu unit memiliki $h_{fe} = 200$ dan $h_{ie} = 5{,}5\text{ k}\Omega$ pada $I_C = 1\text{ mA}$, hitung estimasi $g_m$ dan bandingkan dengan $I_C/V_T$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konversi frekuensi rendah ($1\text{ kHz}$); parameter-$y$ atau parameter-$S$ RF dibahas di Buku 16. Sumber: onsemi 2N3903/2N3904 Rev. 9 (2N3903/D); Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori model Subbab 6.B dengan spesifikasi nyata yang dibaca di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka $h_{ie}$ uji $I_C = 1\text{ mA}$ secara langsung ke desain yang bekerja pada $I_C = 10\text{ mA}$ tanpa penskalaan ulang.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Penyusunan Rangkaian Ekivalen AC (Midband) dari Skema Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan langkah sistematis mereduksi skema penguat lengkap menjadi rangkaian ekivalen sinyal kecil pita tengah (midband).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mentransformasi sembarang skema penguat CE berkapasitor menjadi diagram AC yang siap dianalisis.</p>
  <h4>Poin bahasan</h4><p>Aturan hubung singkat kapasitor kopling/bypass pada pita tengah; aturan mematikan sumber DC independen ($V_{CC} \to$ AC ground); identifikasi koneksi paralel $R_1 \parallel R_2$ dan $R_C \parallel R_L$; penandaan polaritas node masukan/keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>AC ground: node tegangan tetap ($v = 0$); $R_{C,\text{ac}} = R_C \parallel R_L$ ($\Omega$); $R_{B,\text{ac}} = R_1 \parallel R_2$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ganti semua kapasitor kopling ($C_{in}, C_{out}$) dan bypass ($C_E$) dengan hubung singkat. 2) Hubungkan semua rel catu DC ($V_{CC}, -V_{EE}$) ke AC ground. 3) Ganti BJT dengan model hybrid-$\pi$ atau model-T. 4) Gabungkan resistor paralel yang terhubung ke node sama dan AC ground.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah penguat CE memiliki $V_{CC} = 12\text{ V}$, $R_1 = 33\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$, $R_C = 2{,}2\text{ k}\Omega$, $R_E = 1{,}0\text{ k}\Omega$ (terbypass $C_E$), dan beban $R_L = 4{,}7\text{ k}\Omega$. Dalam rangkaian AC midband: $R_{B,\text{ac}} = 33 \parallel 10 = 7{,}67\text{ k}\Omega$, emitor langsung ke AC ground, dan resistansi beban kolektor efektif menjadi $R_{C,\text{ac}} = 2{,}2 \parallel 4{,}7 = 1{,}50\text{ k}\Omega$. Latihan: Gambar ulang secara naratif/matematis simpul-simpul AC jika $C_E$ hanya mem-bypass $470\ \Omega$ dari $R_E = 1{,}0\text{ k}\Omega$ (split emitter resistor).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada frekuensi pita tengah (midband) di mana reaktansi $C_{in}, C_{out}, C_E$ jauh lebih kecil dari resistansi sekitar dan kapasitansi parasit belum aktif. Sumber: Sedra et al. (2020), Bab 7; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6. Menjadi prosedur wajib yang dipakai berulang di Bab 7, 8, 11, 12, 14, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghubungkan ujung atas $R_1$ dan $R_C$ ke ground dalam model AC, sehingga mengira keduanya tidak paralel dengan $R_2$ dan $R_L$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Topologi Common-Emitter (CE) Tanpa Degenerasi Emitor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis secara tuntas penguat Common-Emitter murni dengan emitor pada AC ground: penguatan tegangan maksimum, pembalikan fasa 180°, impedansi masukan/keluaran, serta pembebanan sumber dan beban.</p>
  <details>
  <summary><h3>A. Penguatan Tegangan Tanpa Beban ($A_{vo}$) dan Pembalikan Fasa $180^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan penguatan intrinsik penguat CE murni dan memahami asal tanda negatif pada output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan tegangan pita tengah $A_{vo}$ dengan dan tanpa Efek Early ($r_o$) serta memprediksi fasa keluaran.</p>
  <h4>Poin bahasan</h4><p>Persamaan $A_{vo} = -g_m (R_C \parallel r_o)$; konversi praktis $A_{vo} \approx -V_{RC} / V_T$; makna pembalikan fasa $180^\circ$ (sinyal $v_i$ naik $\to i_c$ naik $\to v_c$ turun); batas penguatan intrinsik $g_m r_o = V_A / V_T$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{vo} = v_o / v_b$ (V/V, atau $20\log_{10}|A_{vo}|$ dalam dB); $V_{RC} = I_{CQ} R_C$ (V); $\mu_f = g_m r_o$ (penguatan intrinsik maks).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tanpa Efek Early: $A_{vo} = -g_m R_C = -V_{RC} / V_T$. 2) Dengan Efek Early: $A_{vo} = -g_m (R_C \parallel r_o)$. 3) Nilai dalam dB: $|A_{vo}|_{\text{dB}} = 20\log_{10}|A_{vo}|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah penguat CE memiliki $I_{CQ} = 2\text{ mA}$ ($g_m = 77{,}4\text{ mA/V}$), $R_C = 3{,}3\text{ k}\Omega$ ($V_{RC} = 6{,}6\text{ V}$), dan $r_o = 52{,}5\text{ k}\Omega$. Tanpa $r_o$: $A_{vo} = -77{,}4 \times 3{,}3 = -255\text{ V/V}$ ($48{,}1\text{ dB}$). Dengan $r_o$: $R_C \parallel r_o = 3{,}105\text{ k}\Omega$, sehingga $A_{vo} = -240\text{ V/V}$ ($47{,}6\text{ dB}$). Latihan: Hitung penguatan intrinsik maksimum ($R_C \to \infty$) untuk transistor dengan $V_A = 100\text{ V}$ pada $T = 300\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi emitor sepenuhnya terhubung ke AC ground; degenerasi $R_E$ dianalisis di Bab 8. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model Subbab 6.B dan 6.E. Diperluas dengan efek beban dan sumber pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira penguatan CE dapat dinaikkan tanpa batas hanya dengan memperbesar $R_C$, padahal jatuh tegangan DC $I_C R_C$ terbatas oleh $V_{CC}$ dan $r_o$.</p>
  </details>
  <details>
  <summary><h3>B. Impedansi Masukan ($Z_{in}$) dan Impedansi Keluaran ($Z_{out}$) Penguat CE Murni</h3></summary>
  <p><strong>Catatan:</strong> Menentukan karakteristik antarmuka terminal penguat CE untuk melihat kesesuaian terhadap sumber dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung impedansi masukan/keluaran total penguat CE murni dan membandingkannya dengan kebutuhan impedansi sistem.</p>
  <h4>Poin bahasan</h4><p>Rumus $Z_{in,b} = r_\pi$ dan $Z_{in} = R_1 \parallel R_2 \parallel r_\pi$; mengapa impedansi masukan CE murni relatif sedang/rendah ($1\text{--}5\text{ k}\Omega$); rumus $Z_{out} = R_C \parallel r_o \approx R_C$; dampak langsung $Z_{out}$ tinggi terhadap penggerak beban rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{in}$: impedansi masukan total ($\Omega$); $Z_{out}$: impedansi keluaran ($\Omega$); $r_\pi = \beta/g_m$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $r_\pi = \beta V_T / I_{CQ}$. 2) Hitung $Z_{in} = R_1 \parallel R_2 \parallel r_\pi$. 3) Set $v_s = 0$ (sehingga $v_{be} = 0$, sumber arus $g_m v_{be} = 0$) dan baca $Z_{out} = R_C \parallel r_o$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat CE dengan $I_{CQ} = 2\text{ mA}$, $\beta = 200$ ($r_\pi = 2{,}58\text{ k}\Omega$), $R_1 = 33\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$ ($R_{TH} = 7{,}67\text{ k}\Omega$), $R_C = 3{,}3\text{ k}\Omega$, dan $r_o = 52{,}5\text{ k}\Omega$: diperoleh $Z_{in} = 7{,}67 \parallel 2{,}58 = 1{,}93\text{ k}\Omega$ dan $Z_{out} = 3{,}3 \parallel 52{,}5 = 3{,}10\text{ k}\Omega$. Latihan: Hitung ulang $Z_{in}$ bila transistor diganti dengan BC547C ($\beta = 520$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek kapasitansi masukan dan Miller frekuensi tinggi (Bab 10). Sumber: Sedra et al. (2020), Bab 7; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7.A. Menjadi dasar analisis pembebanan pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $Z_{in} = r_\pi$ saja dan melupakan kontribusi paralel $R_1 \parallel R_2$.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan Tegangan Total ($G_v$) dengan Resistansi Sumber $R_S$ dan Beban $R_L$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan penguatan akibat pembagi tegangan di input ($R_S$ vs $Z_{in}$) dan di output ($Z_{out}$ vs $R_L$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara tepat penguatan keseluruhan $G_v = v_o / v_s$ dan mengidentifikasi titik kerugian terbesar.</p>
  <h4>Poin bahasan</h4><p>Faktor atenuasi input $Z_{in}/(R_S + Z_{in})$; faktor atenuasi output $R_L/(R_L + Z_{out})$; bentuk ringkas $G_v = -\frac{Z_{in}}{R_S + Z_{in}} g_m (R_C \parallel r_o \parallel R_L)$; perbandingan dramatis antara $A_{vo}$ teoritis dan $G_v$ aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_v = v_o / v_s$ (V/V): penguatan keseluruhan dari sumber ke beban; $R_S$: impedansi sumber ($\Omega$); $R_L$: impedansi beban ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung faktor input $k_i = Z_{in}/(R_S + Z_{in})$. 2) Hitung $R_{C,\text{tot}} = R_C \parallel r_o \parallel R_L$. 3) Hitung $G_v = -k_i \cdot g_m R_{C,\text{tot}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan penguat Subbab 7.B ($g_m = 77{,}4\text{ mA/V}$, $Z_{in} = 1{,}93\text{ k}\Omega$, $R_C \parallel r_o = 3{,}10\text{ k}\Omega$, $A_{vo} = -240\text{ V/V}$), lalu hubungkan sumber $R_S = 2\text{ k}\Omega$ dan beban $R_L = 1\text{ k}\Omega$. Faktor input $k_i = 1{,}93/3{,}93 = 0{,}491$, dan $R_{C,\text{tot}} = 3{,}10 \parallel 1{,}0 = 0{,}756\text{ k}\Omega$. Hasil: $G_v = -0{,}491 \times 77{,}4 \times 0{,}756 = -28{,}7\text{ V/V}$ — anjlok <strong>88%</strong> dari $A_{vo}$. Latihan: Hitung peningkatan $G_v$ jika ditambahkan buffer Emitter Follower (Bab 11) antara output dan $R_L = 1\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pita tengah; analisis respon impedansi berbasis frekuensi dibahas di Bab 9–10. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Subbab 7.A dan 7.B. Memotivasi penguat multitingkat (Bab 15) dan buffer Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan beban $8\ \Omega$ atau $100\ \Omega$ langsung ke kolektor penguat CE sinyal kecil dan mengharapkan penguatan puluhan kali.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan Arus ($A_i$) dan Penguatan Daya ($A_p$) Penguat CE</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kinerja penguat CE sebagai penguat arus dan penguat daya aktif, bukan sekadar penguat tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $A_i = i_o / i_s$ dan $A_p = |A_v A_i|$ dalam skala linear maupun desibel (dB).</p>
  <h4>Poin bahasan</h4><p>Mengapa penguat CE unik: menjadi satu-satunya konfigurasi BJT tunggal yang mampu memberikan penguatan tegangan <strong>sekaligus</strong> penguatan arus secara signifikan; hubungan pembagi arus pada input ($R_{TH}$ vs $r_\pi$) dan output ($R_C$ vs $R_L$).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_i = i_o / i_s$ (A/A); $A_p = |A_v \cdot A_i|$ (W/W); $A_{p,\text{dB}} = 10\log_{10} A_p$ (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio arus masuk basis: $i_b/i_i = R_{TH}/(R_{TH} + r_\pi)$. 2) Hitung rasio arus ke beban: $i_o/i_c = (R_C \parallel r_o)/(R_C \parallel r_o + R_L)$. 3) Kalikan: $A_i = -\beta \cdot (i_b/i_i) \cdot (i_o/i_c)$. 4) Hitung $A_p = |A_v A_i|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Subbab 7.B–7.C ($\beta = 200$, $R_{TH} = 7{,}67\text{ k}\Omega$, $r_\pi = 2{,}58\text{ k}\Omega$, $R_C \parallel r_o = 3{,}10\text{ k}\Omega$, $R_L = 1\text{ k}\Omega$), maka $i_b/i_i = 0{,}748$, $i_o/i_c = 0{,}756$, sehingga $A_i = -200(0{,}748)(0{,}756) = -113\text{ A/A}$. Dengan $|A_v| = 58{,}5\text{ V/V}$ (dari $v_b$ ke $v_o$), diperoleh $A_p = 58{,}5 \times 113 = 6611$ ($38{,}2\text{ dB}$). Latihan: Hitung $A_i$ dan $A_p$ jika $R_L$ naik menjadi $10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk daya sinyal kecil pita tengah; efisiensi daya besar Kelas A/B dibahas di Buku 11. Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi karakterisasi empat parameter dasar CE bersama Subbab 7.A–7.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $20\log_{10}(A_p)$ alih-alih $10\log_{10}(A_p)$ saat mengonversi penguatan daya ke satuan dB.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off Penguatan Tinggi terhadap Linearitas dan Sensitivitas $g_m$</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa penguat CE murni hampir tidak pernah dipakai tanpa degenerasi emitor pada desain audio dan instrumentasi presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan penguatan $A_{vo}$ akibat variasi suhu $T$ dan arus bias $I_{CQ}$ pada penguat CE murni.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan $A_{vo} = -I_{CQ} R_C / V_T$ terhadap suhu (naik saat dingin, turun saat panas sekitar $-0{,}33\%/^\circ\text{C}$); distorsi harmonik pada sinyal di atas $10\text{ mV}_p$; keterbatasan pengulangan produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta A_v / A_v \approx -\Delta T / T$ (dengan $T$ dalam Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $A_{vo}(T_1)$ pada $T_1 = 300\text{ K}$. 2) Hitung $V_T(T_2) = k T_2 / q$ pada suhu baru $T_2$. 3) Evaluasi perubahan penguatan relatif $(A_{vo2} - A_{vo1})/A_{vo1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat CE murni dengan $A_{vo} = -200\text{ V/V}$ di $T_1 = 27^\circ\text{C}$ ($300\text{ K}$), ketika suhu naik ke $77^\circ\text{C}$ ($350\text{ K}$), $V_T$ naik dari $25{,}85\text{ mV}$ ke $30{,}16\text{ mV}$. Akibatnya penguatan turun menjadi $-200 \times (300/350) = -171{,}4\text{ V/V}$ (<strong>$-14{,}3\%$</strong>), belum termasuk efek pergeseran $I_{CQ}$. Latihan: Hitung selisih penguatan antara suhu operasi $-20^\circ\text{C}$ dan $+80^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi motivasi langsung bagi Bab 8 (degenerasi emitor) dan Buku 13 (umpan balik negatif global). Sumber: Razavi (2014), Bab 5; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar langsung ke solusi degenerasi emitor pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendesain penguat sensor presisi dengan penguat CE murni lalu heran saat penguatannya berubah belasan persen antara pagi dan siang hari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Topologi Common-Emitter dengan Degenerasi Emitor (R_E Tak Terbypass)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan resistor emitor $R_E$ yang tidak di-bypass sebagai bentuk umpan balik negatif arus-seri lokal untuk menstabilkan penguatan, menaikkan impedansi masukan, memperluas linearitas, dan meningkatkan impedansi keluaran.</p>
  <details>
  <summary><h3>A. Persamaan Penguatan Tegangan $A_v$ dengan Degenerasi Emitor</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penguatan CE berdegenerasi menggunakan model-T dan melihat bagaimana rasio resistor mengambil alih kendali penguatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan CE dengan $R_E$ serta menunjukkan kondisi ketika penguatan menjadi independen terhadap $\beta$ dan $T$.</p>
  <h4>Poin bahasan</h4><p>Rumus $A_v = -\frac{\alpha R_{C,\text{ac}}}{r_e + R_E} \approx -\frac{R_{C,\text{ac}}}{R_E}$ bila $R_E \gg r_e$; peran faktor umpan balik $(1 + g_m R_E)$; kompromi pengorbanan penguatan demi akurasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_E$: resistor degenerasi AC emitor ($\Omega$); $1 + g_m R_E$: faktor desentisasi umpan balik lokal (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $r_e = V_T/I_E$. 2) Hitung $A_v = -\frac{\alpha (R_C \parallel R_L)}{r_e + R_E}$ (dengan aproksimasi efek $r_o$ dapat diabaikan untuk $R_C \ll r_o$). 3) Bandingkan terhadap aproksimasi ideal $-\frac{R_C \parallel R_L}{R_E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $I_{CQ} = 2\text{ mA}$ ($r_e = 12{,}9\ \Omega$), $\alpha = 0{,}995$, $R_C = 4{,}7\text{ k}\Omega$, $R_L = 10\text{ k}\Omega$ ($R_{C,\text{ac}} = 3{,}20\text{ k}\Omega$), dan $R_E = 330\ \Omega$ ($1 + g_m R_E = 26{,}5$). Diperoleh $A_v = -0{,}995(3200)/(12{,}9 + 330) = -9{,}29\text{ V/V}$ (aproksimasi rasio resistor $-3200/330 = -9{,}70\text{ V/V}$, galat hanya $4{,}4\%$). Latihan: Hitung ulang $A_v$ jika suhu naik $+50^\circ\text{C}$ ($r_e$ naik $16{,}7\%$) dan bandingkan kestabilannya dengan hasil Subbab 7.E.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengabaikan $r_o$ bila $R_C \ll r_o$; pengaruh eksak $r_o$ pada $Z_{out}$ dibahas di Subbab 8.C. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjawab langsung kelemahan sensitivitas suhu Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $A_v = -R_C/R_E$ tetap akurat saat $R_E = 22\ \Omega$ dan $r_e = 25\ \Omega$ (syarat $R_E \gg r_e$ tidak terpenuhi).</p>
  </details>
  <details>
  <summary><h3>B. Peningkatan Impedansi Masukan melalui Refleksi $(\beta + 1)R_E$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan impedansi masukan basis akibat degenerasi emitor dan melihat batas akhirnya oleh pembagi tegangan $R_1 \parallel R_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Z_{in,b}$ dan $Z_{in}$ total serta memprediksi kapan $R_{TH}$ menjadi penghambat utama.</p>
  <h4>Poin bahasan</h4><p>Rumus $Z_{in,b} = (\beta + 1)(r_e + R_E) = r_\pi + (\beta + 1)R_E$; efek kenaikan drastis faktor pembebanan input $Z_{in}/(R_S + Z_{in})$; mengapa $Z_{in}$ dibatasi oleh $R_1 \parallel R_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Z_{in,b} = (\beta + 1)(r_e + R_E)$ ($\Omega$); $Z_{in} = R_1 \parallel R_2 \parallel Z_{in,b}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $Z_{in,b} = (\beta + 1)(r_e + R_E)$. 2) Hitung $R_{TH} = R_1 \parallel R_2$. 3) Gabungkan paralel: $Z_{in} = R_{TH} \parallel Z_{in,b}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Subbab 8.A ($\beta = 200$, $r_e = 12{,}9\ \Omega$, $R_E = 330\ \Omega$), $Z_{in,b}$ melonjak dari $r_\pi = 2{,}58\text{ k}\Omega$ menjadi $201(342{,}9) = 68{,}9\text{ k}\Omega$ (<strong>$26{,}7$ kali</strong> lebih tinggi!). Namun jika $R_1 = 33\text{ k}\Omega$ dan $R_2 = 10\text{ k}\Omega$ ($R_{TH} = 7{,}67\text{ k}\Omega$), maka $Z_{in} = 7{,}67 \parallel 68{,}9 = 6{,}90\text{ k}\Omega$ (dibatasi oleh pembagi tegangan). Latihan: Hitung $Z_{in}$ baru jika kita mengganti transistor dengan BC547C dan menaikkan $R_1, R_2$ sebanyak $3$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup degenerasi emitor parsial frekuensi tinggi (dibahas di Subbab 8.D). Sumber: Sedra et al. (2020), Bab 7; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.A. Memperlihatkan bagaimana degenerasi mengurangi pembebanan sumber.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan $R_1 \parallel R_2$ saat mengklaim impedansi masukan penguat CE berdegenerasi bernilai $70\text{ k}\Omega$.</p>
  </details>
  <details>
  <summary><h3>C. Peningkatan Impedansi Keluaran ($Z_{out}$) akibat Umpan Balik Seri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan resistansi keluaran kolektor yang meningkat drastis oleh faktor degenerasi $(1 + g_m R_E)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_o$ kolektor dengan degenerasi emitor dan menerapkannya pada perancangan penguat berimpedansi keluaran tinggi maupun sumber arus.</p>
  <h4>Poin bahasan</h4><p>Bukti kualitatif dan matematis bahwa $R_o \approx r_o [1 + g_m (R_E \parallel r_\pi)]$; batas atas asimptotik $R_o \approx (\beta + 1)r_o$ ketika $R_E \gg r_\pi$; catatan bahwa $Z_{out}$ total tetap dibatasi paralel oleh $R_C$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_o$: resistansi keluaran dilihat masuk ke kolektor tanpa $R_C$ ($\Omega$); $Z_{out} = R_C \parallel R_o$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bentuk umum dengan $R_B = R_S \parallel R_{TH}$: definisikan $R_e' = R_E \parallel (r_\pi + R_B)$, lalu hitung $R_o = r_o + R_e' (1 + g_m r_o) \approx r_o [1 + g_m R_e']$. 2) Untuk sumber tegangan ideal ($R_B \ll r_\pi$), gunakan penyederhanaan $R_o \approx r_o [1 + g_m (R_E \parallel r_\pi)]$. 3) Gabungkan paralel dengan kolektor: $Z_{out} = R_C \parallel R_o$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $I_C = 2\text{ mA}$, $r_o = 52{,}5\text{ k}\Omega$, $g_m = 77{,}4\text{ mA/V}$, $r_\pi = 2{,}58\text{ k}\Omega$, $R_E = 330\ \Omega$, dan sumber ideal ($R_B = 0$): $R_E \parallel r_\pi = 292{,}6\ \Omega$, sehingga $R_o = 52{,}5\text{ k}\Omega [1 + 0{,}0774(292{,}6)] \approx 1{,}24\text{ M}\Omega$ (<strong>$23{,}6$ kali</strong> $r_o$). Dengan $R_C = 4{,}7\text{ k}\Omega$, $Z_{out} = 4{,}7\text{ k}\Omega \parallel 1{,}24\text{ M}\Omega \approx 4{,}68\text{ k}\Omega$. Latihan: Hitung $R_o$ jika $R_B = 5\text{ k}\Omega$ sehingga $R_E \parallel (r_\pi + R_B)$ meningkat.</p>
  <h4>Batas Cakupan</h4><p>Peningkatan $R_o$ ini paling terasa pada beban aktif (Bab 16) dan sumber arus; pada $R_C$ resistif biasa $Z_{out}$ didominasi $R_C$. Sumber: Gray et al. (2009), Bab 3; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 8.A–8.B. Menjadi dasar analisis impedansi kaskoda (Bab 15) dan beban aktif (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $Z_{out}$ penguat CE resistor kolektor berubah dari $4{,}7\text{ k}\Omega$ menjadi $1{,}2\text{ M}\Omega$ akibat $R_E$, padahal $R_C$ terhubung paralel langsung ke node output.</p>
  </details>
  <details>
  <summary><h3>D. Degenerasi Emitor Parsial (Split Emitter Resistor $R_{E1} + R_{E2}$)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan resistor emitor menjadi bagian AC ($R_{E1}$) dan bagian DC yang di-bypass ($R_{E2}$) untuk memisahkan desain bias dari penguatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran $R_{E1}$ dan $R_{E2}$ agar penguat mencapai penguatan spesifik sekaligus menjaga stabilitas Q-point penuh.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi $R_E = R_{E1} + R_{E2}$ dengan $C_E$ paralel hanya terhadap $R_{E2}$; persamaan $A_v = -\frac{\alpha R_{C,\text{ac}}}{r_e + R_{E1}}$; keuntungan fleksibilitas desain tanpa mengorbankan $V_E$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{E1}$: resistor degenerasi AC ($\Omega$, tidak di-bypass); $R_{E2}$: resistor stabilisasi DC murni ($\Omega$, di-bypass $C_E$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan total $R_{E,\text{DC}} = R_{E1} + R_{E2} = V_E / I_{CQ}$. 2) Dari target penguatan $|A_v|$ pada $R_{C,\text{ac}}$, selesaikan $R_{E1} = \frac{\alpha R_{C,\text{ac}}}{|A_v|} - r_e$. 3) Hitung $R_{E2} = R_{E,\text{DC}} - R_{E1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Target penguatan $|A_v| = 20\text{ V/V}$ pada $R_{C,\text{ac}} = 2{,}2\text{ k}\Omega$, $I_{CQ} = 2\text{ mA}$ ($r_e = 12{,}9\ \Omega$), dan $R_{E,\text{DC}} = 1{,}0\text{ k}\Omega$ ($V_E = 2\text{ V}$). Diperoleh $R_{E1} = (0{,}995 \times 2200)/20 - 12{,}9 = 96{,}6\ \Omega$ (E24: $100\ \Omega$), sehingga $R_{E2} = 1000 - 100 = 900\ \Omega$ (E24: $910\ \Omega$). Verifikasi ulang: $|A_v| = 0{,}995(2200)/112{,}9 = 19{,}4\text{ V/V}$. Latihan: Tentukan nilai $R_{E1}$ dan $R_{E2}$ untuk target $|A_v| = 10\text{ V/V}$ pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan nilai kapasitor $C_E$ untuk frekuensi batas bawah $f_L$ dibahas di Bab 9. Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjembatani CE murni (Bab 7) dan degenerasi penuh (Subbab 8.A).</p>
  <h4>Kesalahan umum</h4><p>Menaruh $C_E$ melintasi keseluruhan $R_{E1} + R_{E2}$ secara tidak sengaja pada layout PCB, menyebabkan penguatan melonjak tak terkendali.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan Linearitas Sinyal Masukan oleh Faktor $(1 + g_m R_E)$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana resistor emitor menaikkan batas amplitudo input linear dari $\sim 5\text{ mV}_p$ menjadi ratusan milivolt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan input maksimum $v_{b,p}$ yang masih memenuhi syarat linearitas $v_{be,p} \ll V_T$ pada penguat berdegenerasi.</p>
  <h4>Poin bahasan</h4><p>Pembagian tegangan AC antara $r_e$ dan $R_E$: $v_{be} = v_b \frac{r_e}{r_e + R_E} = \frac{v_b}{1 + g_m R_E}$; ekspansi rentang input linear sebesar $(1 + g_m R_E)$; perbandingan distorsi orde kedua terhadap CE murni.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{b,\max} = v_{be,\max}(1 + g_m R_E)$ (V); $D_2 \approx \frac{v_{b,p}}{4 V_T (1 + g_m R_E)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih batas tegangan basis-emitor linear (mis. $v_{be,p} \le 10\text{ mV}$). 2) Hitung faktor umpan balik lokal $1 + g_m R_E$. 3) Hitung batas masukan baru: $v_{b,p,\max} = v_{be,p}(1 + g_m R_E)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Subbab 8.A ($I_C = 2\text{ mA}, R_E = 330\ \Omega$, $1 + g_m R_E = 26{,}5$), jika batas $v_{be,p} = 10\text{ mV}$, maka tegangan masukan di basis boleh mencapai $v_{b,p,\max} = 10\text{ mV} \times 26{,}5 = 265\text{ mV}_p$ ($530\text{ mV}_{pp}$) tanpa melampaui batas linearitas $v_{be}$! Dengan $v_{b,p} = 100\text{ mV}$, $v_{be,p}$ hanyalah $3{,}77\text{ mV}$. Latihan: Tentukan nilai minimum $R_E$ agar penguat pada $I_C = 1\text{ mA}$ menerima sinyal masukan $0{,}5\text{ V}_p$ dengan $v_{be,p} \le 10\text{ mV}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kliping ayunan kolektor dan THD spektral dibahas mendalam pada Bab 17. Sumber: Razavi (2014), Bab 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan menghubungkan linearitas kembali ke Subbab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguatan besar tanpa $R_E$ otomatis menghasilkan keluaran audio lebih jernih; kenyataannya penguat berdegenerasi memiliki distorsi jauh lebih rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kapasitor Bypass Emitor, Kapasitor Kopling, dan Respons Frekuensi Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perilaku pita frekuensi rendah penguat CE akibat reaktansi kapasitor eksternal ($C_{in}$, $C_{out}$, dan $C_E$) serta metode penentuan frekuensi cut-off bawah $f_L$ menggunakan konstanta waktu hubung singkat (SCTC).</p>
  <details>
  <summary><h3>A. Pengaruh Kapasitor Kopling Masukan ($C_{in}$) dan Kutub $f_{L,in}$</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konstanta waktu RC di sisi masukan penguat CE dan perannya sebagai tapis lolos-tinggi orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran kapasitor $C_{in}$ agar penguatan hanya turun maksimal $3\text{ dB}$ pada frekuensi terendah target (mis. $20\text{ Hz}$).</p>
  <h4>Poin bahasan</h4><p>Resistansi ekuivalen yang dilihat $C_{in}$ adalah $R_{in,eq} = R_S + Z_{in}$; penurunan kemiringan $+20\text{ dB/dekade}$ di bawah $f_{L,in}$; pilihan jenis kapasitor (film poliester/polipropilena vs elektrolit untuk menghindari kebocoran DC dan distorsi).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{L,in} = \frac{1}{2\pi (R_S + Z_{in}) C_{in}}$ (Hz); $\tau_{in} = (R_S + Z_{in}) C_{in}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $Z_{in}$ pada pita tengah. 2) Hitung $R_{in,eq} = R_S + Z_{in}$. 3) Untuk target kutub $f_{L,in}$, hitung $C_{in} = \frac{1}{2\pi R_{in,eq} f_{L,in}}$, lalu bulatkan <strong>ke atas</strong> ke nilai standar komersial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat CE dengan $R_S = 600\ \Omega$ dan $Z_{in} = 2{,}4\text{ k}\Omega$ ($R_{in,eq} = 3{,}0\text{ k}\Omega$), untuk mendapatkan $f_{L,in} = 20\text{ Hz}$, diperlukan $C_{in} = 1/[2\pi(3000)(20)] = 2{,}65\ \mu\text{F}$. Pilih nilai standar $3{,}3\ \mu\text{F}$ (atau $4{,}7\ \mu\text{F}$ bila ingin kutub tidak dominan di $11\text{ Hz}$). Latihan: Hitung $f_{L,in}$ aktual bila dipasang $C_{in} = 1{,}0\ \mu\text{F}$ pada rangkaian tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tapis aktif audio (Buku 12). Sumber: Sedra et al. (2020), Bab 10; Boylestad &amp; Nashelsky (2013), Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menggunakan $Z_{in}$ dari Bab 7–8. Menjadi salah satu dari tiga komponen dalam rumus SCTC (Subbab 9.D).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $C_{in}$ hanya memakai $r_\pi$ saja sambil melupakan $R_S$ dan $R_1 \parallel R_2$, atau memasang kapasitor elektrolit terbalik polaritasnya.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Kapasitor Kopling Keluaran ($C_{out}$) dan Kutub $f_{L,out}$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemblokiran DC ke beban eksternal $R_L$ dan kutub frekuensi rendah di sisi kolektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $C_{out}$ untuk beban resistif tertentu dan memahami mengapa beban berimpedansi rendah memerlukan kapasitor jauh lebih besar.</p>
  <h4>Poin bahasan</h4><p>Resistansi ekuivalen $R_{out,eq} = Z_{out} + R_L$ (dengan $Z_{out} \approx R_C \parallel r_o$); masalah arus pengisian transien saat daya dinyalakan (pop/thump noise pada audio).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{L,out} = \frac{1}{2\pi (Z_{out} + R_L) C_{out}}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $Z_{out} = R_C \parallel r_o$ (atau $R_C$). 2) Jumlahkan seri dengan $R_L$: $R_{out,eq} = Z_{out} + R_L$. 3) Hitung $C_{out} = \frac{1}{2\pi R_{out,eq} f_{L,out}}$ dan pastikan rating tegangan kapasitor melebihi $V_{CC}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $R_C = 3{,}3\text{ k}\Omega$ ($r_o$ jauh lebih besar) dan beban $R_L = 10\text{ k}\Omega$ ($R_{out,eq} = 13{,}3\text{ k}\Omega$). Untuk $f_{L,out} = 20\text{ Hz}$, dibutuhkan $C_{out} = 1/[2\pi(13300)(20)] = 0{,}598\ \mu\text{F}$ (pilih standar $1{,}0\ \mu\text{F}$, memberi $f_{L,out} = 12\text{ Hz}$). Jika beban diganti headphone $32\ \Omega$, $R_{out,eq} \approx 3{,}33\text{ k}\Omega$ sehingga butuh minimal $2{,}4\ \mu\text{F}$. Latihan: Hitung rating tegangan minimum kapasitor elektrolit $C_{out}$ jika $V_{CC} = 24\text{ V}$ dan beban ke ground (margin $1{,}5\times$).</p>
  <h4>Batas Cakupan</h4><p>Penggerak beban sangat rendah (speaker $4\text{--}8\ \Omega$) dibahas dalam penguat daya (Buku 11). Sumber: Boylestad &amp; Nashelsky (2013), Bab 9; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 9.A. Diterapkan bersama $C_E$ pada analisis SCTC Subbab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitor $C_{out}$ hanya perlu tahan tegangan sebesar $v_{o,\text{ac}}$ saja, padahal tegangan DC kolektor $V_{CQ}$ penuh bertumpu di atasnya.</p>
  </details>
  <details>
  <summary><h3>C. Kapasitor Bypass Emitor ($C_E$): Mengapa Nilainya Paling Besar?</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis resistansi Thevenin sangat kecil yang dilihat oleh kapasitor bypass emitor $C_E$ dan pengaruhnya pada kutub $f_{L,E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_{E,eq}$ dan nilai $C_E$ yang diperlukan untuk mem-bypass $R_E$ sepenuhnya mulai dari frekuensi audio terendah.</p>
  <h4>Poin bahasan</h4><p>Penurunan resistansi ekuivalen di kaki emitor: $R_{E,eq} = R_E \parallel \left(r_e + \frac{R_S \parallel R_{TH}}{\beta + 1}\right)$; alasan $R_{E,eq}$ berada di kisaran puluhan ohm sehingga $C_E$ membutuhkan puluhan hingga ratusan $\mu$F; zero frekuensi rendah pada $f_z = 1/(2\pi R_E C_E)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{E,eq} = R_E \parallel \left(r_e + \frac{R_B'}{\beta + 1}\right)$ dengan $R_B' = R_S \parallel R_1 \parallel R_2$ ($\Omega$); $f_{L,E} = \frac{1}{2\pi R_{E,eq} C_E}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $R_B' = R_S \parallel R_1 \parallel R_2$. 2) Hitung $R_{e,\text{in}} = r_e + R_B'/(\beta + 1)$. 3) Hitung $R_{E,eq} = R_E \parallel R_{e,\text{in}}$. 4) Hitung $C_E = \frac{1}{2\pi R_{E,eq} f_{L,E}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $I_C = 2\text{ mA}$ ($r_e = 12{,}9\ \Omega$), $\beta = 200$, $R_E = 1{,}0\text{ k}\Omega$, $R_{TH} = 7{,}67\text{ k}\Omega$, dan $R_S = 600\ \Omega$ ($R_B' = 556\ \Omega$). Maka $R_{e,\text{in}} = 12{,}9 + 556/201 = 15{,}7\ \Omega$, dan $R_{E,eq} = 1000 \parallel 15{,}7 = 15{,}4\ \Omega$. Untuk $f_{L,E} = 20\text{ Hz}$, diperlukan $C_E = 1/[2\pi(15{,}4)(20)] = 517\ \mu\text{F}$ (<strong>lebih dari 195 kali</strong> lebih besar dari $C_{in}$!). Latihan: Hitung $C_E$ jika digunakan degenerasi parsial $R_{E1} = 100\ \Omega$ dan $R_{E2} = 900\ \Omega$ (tambahkan $R_{E1}$ seri dengan $R_{e,\text{in}}$).</p>
  <h4>Batas Cakupan</h4><p>Catatan: jika $C_E$ dirangkai bersama $R_{E1}$ (degenerasi parsial), $R_{E,eq}$ naik drastis sehingga ukuran $C_E$ menyusut jauh. Sumber: Sedra et al. (2020), Bab 10; Razavi (2014), Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menerapkan model-T Subbab 6.C dan split emitter Subbab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan keliru $X_{CE} = 0{,}1 R_E$ (yaitu $100\ \Omega$ untuk $R_E = 1\text{ k}\Omega$), padahal $R_{E,eq}$ sebenarnya hanya $15{,}4\ \Omega$!</p>
  </details>
  <details>
  <summary><h3>D. Metode Konstanta Waktu Hubung Singkat (SCTC) untuk Estimasi $f_L$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kontribusi seluruh kapasitor eksternal secara konservatif tanpa harus menyelesaikan fungsi alih kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas bawah gabungan $f_L$ penguat CE dengan metode SCTC dan merancang aturan kutub dominan.</p>
  <h4>Poin bahasan</h4><p>Rumus umum $f_L \approx \frac{1}{2\pi} \sum \frac{1}{R_{i} C_i} = f_{L,in} + f_{L,out} + f_{L,E}$; aturan praktis desain: buat satu kutub dominan ($f_{L,E}$) dan letakkan kutub lainnya $5\text{--}10\times$ lebih rendah agar $f_L$ mudah diprediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_L$: frekuensi $-3\text{ dB}$ bawah gabungan (Hz); $R_i$: resistansi Thevenin yang dilihat kapasitor $C_i$ ketika kapasitor lain dianggap hubung singkat ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f_{L,in}, f_{L,out}, f_{L,E}$ secara terpisah (menganggap dua kapasitor lainnya hubung singkat). 2) Estimasi $f_L \approx \sqrt{f_{L,in}^2 + f_{L,out}^2 + f_{L,E}^2}$ untuk respons lebih realistis atau jumlah langsung $\sum f_{L,i}$ untuk batas atas konservatif. 3) Verifikasi jika salah satu kutub $\ge 5\times$ lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah penguat CE memiliki $f_{L,in} = 4\text{ Hz}$, $f_{L,out} = 3\text{ Hz}$, dan $f_{L,E} = 20\text{ Hz}$, maka penjumlahan konservatif SCTC memberi $f_L \approx 27\text{ Hz}$, sedangkan akar jumlah kuadrat memberi $f_L \approx \sqrt{16 + 9 + 400} = 20{,}6\text{ Hz}$. Terlihat jelas $C_E$ mendominasi respons frekuensi rendah. Latihan: Tentukan nilai $C_{in}, C_{out}, C_E$ agar $f_L \le 50\text{ Hz}$ dengan $f_{L,E} = 40\text{ Hz}$ dan dua kutub lain masing-masing di $5\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Validitas SCTC sangat baik bila kutub terpisah; bila ketiga kutub identik, estimasi kuadrat atau plot Bode penuh di simulator SPICE lebih akurat. Sumber: Sedra et al. (2020), Bab 10; Gray et al. (2009), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 9.A, 9.B, dan 9.C. Simetris dengan metode OCTC frekuensi tinggi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $f_L$ total sama dengan nilai terbesar dari tiga kutub saja ketika ketiga kutub sama-sama diletakkan di $20\text{ Hz}$ (kesalahan hingga $\sim 60\%$).</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Fasa Frekuensi Rendah dan Teknik Direct-Coupling</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pergeseran fasa $+45^\circ$ per kutub di sekitar $f_L$ serta strategi meminimalkan jumlah kapasitor elektrolit pada jalur sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran fasa pada frekuensi di atas $f_L$ dan merancang margin frekuensi rendah untuk aplikasi instrumen pulsa/audio.</p>
  <h4>Poin bahasan</h4><p>Rumus pergeseran fasa $\phi = \arctan(f_L/f)$ pada setiap kutub lolos-tinggi; kemiringan (tilt/sag) gelombang kotak frekuensi rendah; keuntungan penggabungan DC langsung (direct coupling) antar-tingkat yang diulas lebih lanjut di Bab 15.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi$: pergeseran fasa positif/mendahului (derajat); $P_{\text{sag}} \approx \pi f_L / f_{\text{sq}}$: kemiringan atap gelombang kotak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk membatasi pergeseran fasa $< 5{,}7^\circ$ pada $f_{\text{min}}$, letakkan $f_L \le 0{,}1 f_{\text{min}}$. 2) Untuk gelombang kotak $f_{\text{sq}}$, hitung persen sag $\approx 100\% \times \frac{\pi f_L}{f_{\text{sq}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada sistem audio dengan $f_{\text{min}} = 20\text{ Hz}$, jika $f_L = 20\text{ Hz}$, maka selain rugi $-3\text{ dB}$, fasa sudah bergeser $+45^\circ$. Jika $f_L$ diturunkan menjadi $2\text{ Hz}$ ($0{,}1 f_{\text{min}}$), pelemahan menjadi $-0{,}04\text{ dB}$ dan fasa hanya $+5{,}7^\circ$. Untuk gelombang kotak $1\text{ kHz}$ lewat $f_L = 20\text{ Hz}$, kemiringan atapnya $\pi(20)/1000 \approx 6{,}3\%$. Latihan: Tentukan nilai $f_L$ maksimum agar kemiringan atap gelombang kotak $100\text{ Hz}$ tetap di bawah $2\%$.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh kapasitor bypass terhadap stabilitas loop umpan balik global dibahas di Buku 13. Sumber: Horowitz &amp; Hill (2015), Bab 2; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum beralih ke dinamika frekuensi tinggi (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa respon magnitudo ($-3\text{ dB}$) pada aplikasi akuisisi pulsa sensor, sehingga bentuk pulsa kotak menjadi miring parah akibat fasa frekuensi rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Efek Miller, Kapasitansi Parasit (C_pi, C_mu), dan Respons Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas kecepatan penguat CE akibat kapasitansi sambungan internal transistor, penguatan kapasitansi umpan balik oleh Efek Miller, dan teknik estimasi frekuensi batas atas $f_H$ menggunakan konstanta waktu hubung terbuka (OCTC).</p>
  <details>
  <summary><h3>A. Kapasitansi Internal BJT ($C_\pi, C_\mu$) dan Frekuensi Transisi $f_T$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter datasheet $C_{ibo}, C_{obo}$, dan $f_T$ menjadi elemen kapasitansi model hybrid-$\pi$ frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai $C_\mu$, $C_\pi$, dan frekuensi beta-cut-off $f_\beta$ langsung dari spesifikasi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi sambungan kolektor-basis $C_\mu = C_{obo}$; kapasitansi difusi plus deplesi basis-emitor $C_\pi = C_b + C_{je}$; rumus $f_T = g_m / [2\pi(C_\pi + C_\mu)]$; hubungan $f_\beta = f_T / \beta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_\mu$: kapasitansi kolektor-basis (pF); $C_\pi$: kapasitansi basis-emitor (pF); $f_T$: frekuensi saat $|h_{fe}| = 1$ (MHz); $f_\beta$: frekuensi saat $|h_{fe}| = \beta/\sqrt{2}$ (MHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil $C_\mu \approx C_{obo}$ pada tegangan $V_{CB}$ operasi. 2) Hitung $C_\pi + C_\mu = \frac{g_m}{2\pi f_T}$. 3) Kurangkan: $C_\pi = \frac{g_m}{2\pi f_T} - C_\mu$. 4) Hitung $f_\beta = f_T / \beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904 ($f_T = 300\text{ MHz}$ min @ $I_C = 10\text{ mA}, V_{CE} = 20\text{ V}$; $C_{obo} = 4{,}0\text{ pF}$ maks), pada $I_C = 10\text{ mA}$ ($g_m = 387\text{ mA/V}$): $C_\pi + C_\mu = 0{,}387 / [2\pi(300\times 10^6)] = 205\text{ pF}$, sehingga $C_\pi \approx 201\text{ pF}$. Dengan $\beta = 200$, $f_\beta = 300/200 = 1{,}5\text{ MHz}$. Latihan: Hitung $C_\pi$ pada PN2222A ($f_T = 300\text{ MHz}$ @ $20\text{ mA}$, $C_{obo} = 8\text{ pF}$ maks) dan frekuensi $f_\beta$ bila $\beta = 150$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi kaki paket (TO-92 lead inductance) yang baru dominan di atas puluhan/ratusan MHz (Buku 16). Sumber: onsemi 2N3903/2N3904 Rev. 9; onsemi PN2222A; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memperluas model hybrid-$\pi$ frekuensi rendah (Bab 6) ke domain frekuensi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $C_{ibo} = 8\text{ pF}$ dari datasheet sebagai nilai $C_\pi$ saat penguat beroperasi, padahal $C_{ibo}$ diukur pada $I_C = 0$ (tanpa kapasitansi difusi $C_b$!).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Miller dan Penglipatan Kapasitansi Masukan $C_M$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan transformasi kapasitansi $C_\mu$ yang menjembatani input dan output menjadi kapasitansi efektif ke ground.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitansi Miller $C_M$ serta total kapasitansi masukan $C_{in,\text{tot}}$ pada penguat CE berpenguatan tinggi.</p>
  <h4>Poin bahasan</h4><p>Sifat pembalikan fasa $180^\circ$ pada penguat CE membuat $C_\mu$ melihat tegangan $(1 + |A_v|) v_b$; rumus $C_M = C_\mu (1 + g_m R_{C,\text{ac}})$; alasan Efek Miller menjadi penyebab utama penyempitan bandwidth penguat CE.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_M = C_\mu (1 + |A_v|)$ (pF): kapasitansi Miller masukan; $C_{M,\text{out}} = C_\mu (1 + 1/|A_v|) \approx C_\mu$ (pF); $C_{in,\text{tot}} = C_\pi + C_M$ (pF).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung penguatan midband $|A_v| = g_m (R_C \parallel r_o \parallel R_L)$. 2) Hitung $C_M = C_\mu (1 + |A_v|)$. 3) Jumlahkan: $C_{in,\text{tot}} = C_\pi + C_M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada penguat CE 2N3904 ($I_C = 10\text{ mA}$, $C_\pi = 201\text{ pF}$, $C_\mu = 4{,}0\text{ pF}$), jika $R_{C,\text{ac}} = 500\ \Omega$, maka $|A_v| = 387\text{ mA/V} \times 0{,}5\text{ k}\Omega = 193{,}5\text{ V/V}$. Kapasitansi Miller melonjak menjadi $C_M = 4{,}0(1 + 193{,}5) = 778\text{ pF}$, sehingga $C_{in,\text{tot}} = 201 + 778 = 979\text{ pF}$ — hampir <strong>$1\text{ nF}$</strong>! Latihan: Hitung $C_{in,\text{tot}}$ jika penguatan diturunkan menjadi $|A_v| = 20\text{ V/V}$ lewat $R_C$ kecil.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Miller akurat untuk kutub masukan dominan; munculnya zero bidang-kanan (RHP zero) $f_z = g_m / (2\pi C_\mu)$ dibahas pada Subbab 10.E. Sumber: Sedra et al. (2020), Bab 10; Razavi (2014), Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menerapkan parameter Subbab 10.A. Menjadi motivasi utama penggunaan topologi Kaskoda (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan Efek Miller pada penguat CE berpenguatan $-100\text{ V/V}$, sehingga memprediksi bandwidth $10$ hingga $50$ kali lebih lebar dari kenyataan.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Frekuensi Cut-off Atas ($f_H$) dengan Metode OCTC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi $-3\text{ dB}$ atas menggunakan metode konstanta waktu hubung terbuka (Open-Circuit Time Constants).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_{\pi,0}$ dan $R_{\mu,0}$ secara terpisah untuk memprediksi $f_H$ bahkan pada penguat yang memiliki degenerasi $R_E$.</p>
  <h4>Poin bahasan</h4><p>Definisi OCTC: $\omega_H \approx \frac{1}{\sum R_i C_i}$; formula eksak $R_{\mu,0} = R_{sig}' + R_L' + g_m R_{sig}' R_L'$ (yang secara otomatis menyertakan Efek Miller dan beban keluaran!); perbandingan estimasi Miller vs OCTC.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{sig}' = R_S \parallel R_1 \parallel R_2 \parallel r_\pi$ ($\Omega$); $R_L' = R_C \parallel r_o \parallel R_L$ ($\Omega$); $\tau_H = R_{sig}' C_\pi + R_{\mu,0} C_\mu$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung resistansi yang dilihat $C_\pi$: $R_{\pi,0} = R_S \parallel R_1 \parallel R_2 \parallel r_\pi$. 2) Hitung resistansi yang dilihat $C_\mu$: $R_{\mu,0} = R_{\pi,0} + R_L' + g_m R_{\pi,0} R_L'$. 3) Hitung $f_H \approx \frac{1}{2\pi (R_{\pi,0} C_\pi + R_{\mu,0} C_\mu)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan data Subbab 10.B ($I_C = 10\text{ mA}$, $g_m = 387\text{ mS}$, $r_\pi = 517\ \Omega$, $C_\pi = 201\text{ pF}$, $C_\mu = 4{,}0\text{ pF}$, $R_L' = 500\ \Omega$) dengan sumber $R_S \parallel R_{TH} = 1\text{ k}\Omega$. Maka $R_{\pi,0} = 1000 \parallel 517 = 341\ \Omega$, dan $R_{\mu,0} = 341 + 500 + 0{,}387(341)(500) = 66{,}8\text{ k}\Omega$. Konstanta waktu total: $\tau_H = 341(201\text{ pF}) + 66800(4{,}0\text{ pF}) = 68{,}5\text{ ns} + 267{,}2\text{ ns} = 335{,}7\text{ ns}$, menghasilkan $f_H \approx 474\text{ kHz}$. Latihan: Hitung peningkatan $f_H$ bila $R_S$ diturunkan menjadi $50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Metode OCTC selalu menghasilkan estimasi konservatif (sedikit lebih rendah dari nilai eksak). Sumber: Gray et al. (2009), Bab 7; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Pasangan simetris dari SCTC (Subbab 9.D). Digunakan kembali untuk menghitung kecepatan penguat Darlington (Bab 12) dan Kaskoda (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $R_{\mu,0}$ hanya sebagai $R_{\pi,0} \cdot g_m R_L'$ sambil melupakan suku $+ R_L'$ ketika $g_m R_{\pi,0}$ kecil.</p>
  </details>
  <details>
  <summary><h3>D. Trade-off Penguatan vs Bandwidth (GBW) dan Peran Resistansi Sumber $R_S$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana $R_S$, $R_C$, dan degenerasi $R_E$ menggeser kutub frekuensi atas penguat CE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi $R_S$ dan $R_E$ untuk mencapai lebar pita $f_H$ tertentu pada penguat pita lebar.</p>
  <h4>Poin bahasan</h4><p>Dampak penurunan $R_S$ terhadap perluasan bandwidth secara dramatis; mengapa degenerasi emitor $R_E$ juga menurunkan Efek Miller dan menaikkan $f_H$; konsep produk penguatan-lebar pita $A_v \cdot f_H$ yang tidak konstan murni akibat suku $R_S$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{GBW}_{\text{eff}} = |A_v| \cdot f_H$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f_{H1}$ pada konfigurasi awal dan produk $|A_{v1}| \cdot f_{H1}$. 2) Ubah salah satu parameter ($R_S$, $R_L'$, atau $R_E$). 3) Hitung ulang $f_{H2}$ lewat OCTC dan evaluasi persentase peningkatan bandwidth.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Subbab 10.C ($R_S = 1\text{ k}\Omega$), $f_H = 474\text{ kHz}$ dengan $|A_v| \approx 193{,}5$. Bila sumber digerakkan oleh buffer $R_S = 50\ \Omega$ ($R_{\pi,0} = 45{,}6\ \Omega$), maka $\tau_H = 45{,}6(201\text{ pF}) + 8{,}87\text{ k}\Omega(4{,}0\text{ pF}) = 9{,}17 + 35{,}5 = 44{,}7\text{ ns}$, sehingga $f_H$ melonjak menjadi <strong>$3{,}56\text{ MHz}$</strong> ($7{,}5\times$ lebih cepat!). Latihan: Jelaskan mengapa pemasangan Emitter Follower di depan CE (CC-CE) merupakan trik standar untuk memperlebar bandwidth.</p>
  <h4>Batas Cakupan</h4><p>Teknik kompensasi frekuensi lanjutan (Lead-Lag, Pole Splitting) dibahas mendalam di Buku 13. Sumber: Razavi (2014), Bab 11; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil OCTC Subbab 10.C ke arsitektur multitingkat (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguat CE dengan transistor $f_T = 300\text{ MHz}$ selalu mampu menguatkan sinyal $10\text{ MHz}$ meskipun digerakkan sumber $R_S = 10\text{ k}\Omega$.</p>
  </details>
  <details>
  <summary><h3>E. Zero Bidang-Kanan (RHP Zero) Akibat Jalur Umpan Maju $C_\mu$</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal umpan maju tak terbalik melalui $C_\mu$ pada frekuensi sangat tinggi yang membatasi isolasi input-output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi zero $f_z$ dari $C_\mu$ dan memahami pengaruhnya terhadap fasa dan kestabilan loop umpan balik.</p>
  <h4>Poin bahasan</h4><p>Mekanisme umpan maju langsung dari basis ke kolektor melalui $C_\mu$ tanpa pembalikan fasa; lokasi zero di bidang kanan $s_z = +g_m / C_\mu$; sifat RHP zero yang menaikkan magnitudo tetapi <strong>menambah</strong> pergeseran fasa tertinggal (lagging).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_z = \frac{g_m}{2\pi C_\mu}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f_z = g_m / (2\pi C_\mu)$. 2) Bandingkan dengan $f_T$ dan $f_H$ penguat; biasanya $f_z \gg f_T$ sehingga tidak dominan pada CE diskret pita audio/IF, namun kritis pada penguat berdaya sangat tinggi atau IC MOS/BJT arus kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904 ($I_C = 10\text{ mA}$, $g_m = 387\text{ mA/V}$, $C_\mu = 4{,}0\text{ pF}$), lokasi RHP zero berada di $f_z = 0{,}387 / [2\pi(4 \times 10^{-12})] = 15{,}4\text{ GHz}$ (jauh di atas $f_T = 300\text{ MHz}$). Namun pada arus sangat rendah $I_C = 10\ \mu\text{A}$ ($g_m = 0{,}387\text{ mS}$), $f_z$ turun ke $15{,}4\text{ MHz}$ — mulai memengaruhi fasa frekuensi tinggi. Latihan: Hitung $f_z$ pada TIP120 ($C_{ob} \approx 200\text{ pF}$ maks) saat beroperasi pada $I_C = 100\text{ mA}$ ($g_m \approx 3{,}87\text{ S}$ dibagi dua junction).</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan margin fasa akibat RHP zero dibahas tuntas di Buku 13. Sumber: Gray et al. (2009), Bab 7; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10. Mengantar pembaca menuju topologi pemecah Efek Miller seperti Kaskoda (Bab 15) dan alternatif impedansi Emitter Follower (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan zero umpan maju $C_\mu$ dengan zero bidang-kiri (LHP zero) yang memperbaiki margin fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penguat Common-Collector (Emitter Follower) dan Common-Base</h2></summary>
<p><strong>Catatan:</strong> Melengkapi keluarga penguat BJT satu tingkat dengan menganalisis Emitter Follower sebagai penyangga impedansi serta Common-Base sebagai penguat pita lebar bebas Efek Miller.</p>
  <details>
  <summary><h3>A. Topologi Common-Collector (Emitter Follower) dan Persamaan Penguatan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sinyal keluaran di terminal emitor yang mengikuti sinyal masukan basis dengan penguatan tegangan mendekati satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan penguatan tegangan $A_v$, impedansi masukan $R_{in}$, dan menjelaskan mengapa fasa keluaran sefasa ($0^\circ$) terhadap masukan.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi kolektor terhubung ke AC ground ($V_{CC}$); mekanisme umpan balik seri-seri $100\%$ yang menstabilkan keluaran; perbedaan peranan CC sebagai penguat arus (penyangga/buffer) dibanding CE sebagai penguat tegangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan tegangan $A_v = \frac{R_E'}{r_e + R_E'}$ (V/V), dengan $R_E' = R_E \parallel R_L \parallel r_o$ ($\Omega$); resistansi emitor intrinsik $r_e = V_T/I_E$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $I_E$ titik kerja Q dan $r_e = 25{,}85\text{ mV}/I_E$. 2) Hitung beban AC total $R_E' = R_E \parallel R_L \parallel r_o$. 3) Hitung $A_v = R_E' / (r_e + R_E')$ (selalu $< 1$, lazimnya $0{,}90\text{--}0{,}99$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Emitter follower 2N3904 beroperasi pada $I_E = 5\text{ mA}$ ($r_e = 5{,}17\ \Omega$) dengan $R_E = 1\text{ k}\Omega$ dan beban $R_L = 500\ \Omega$. Maka $R_E' = 1000 \parallel 500 = 333{,}3\ \Omega$, sehingga $A_v = 333{,}3 / (5{,}17 + 333{,}3) = 0{,}985\text{ V/V}$ ($-0{,}13\text{ dB}$). Latihan: Hitung $A_v$ baru bila beban turun menjadi $R_L = 50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tahap penyangga daya push-pull Kelas AB/B (Buku 11). Sumber: Sedra, Smith, Chan Carusone, &amp; Gaudet (2020), Bab 7; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: model small-signal Bab 6 dan degenerasi emitor Bab 8. Menjadi dasar langsung pasangan Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa $A_v = 1$ tepat bahkan ketika beban $R_L$ sangat kecil dibanding $r_e$, atau mengharapkan pembalikan fasa $180^\circ$ pada keluaran emitor.</p>
  </details>
  <details>
  <summary><h3>B. Refleksi Impedansi Masukan dan Keluaran pada Emitter Follower</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan transformasi impedansi naik ke arah basis dan turun ke arah emitor yang menjadikan CC sebagai jembatan sumber lemah ke beban berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_{in}$ dan $R_{out}$ pada Emitter Follower lengkap dengan kontribusi resistansi sumber $R_S$.</p>
  <h4>Poin bahasan</h4><p>Aturan refleksi impedansi basis: $R_{ib} = (\beta + 1)(r_e + R_E')$; aturan refleksi impedansi emitor: $R_{ie} = r_e + \frac{R_S'}{\beta + 1}$; efek pemuatan jaringan bias $R_1 \parallel R_2$ yang dapat merusak keunggulan impedansi tinggi CC.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{in} = R_1 \parallel R_2 \parallel [(\beta + 1)(r_e + R_E')]$ ($\Omega$); $R_{out} = R_E \parallel r_o \parallel \left(r_e + \frac{R_S \parallel R_1 \parallel R_2}{\beta + 1}\right)$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $R_S' = R_S \parallel R_1 \parallel R_2$. 2) Hitung $R_{ib} = (\beta + 1)(r_e + R_E')$ lalu paralelkan dengan $R_1 \parallel R_2$. 3) Hitung $R_{ie} = r_e + R_S'/(\beta + 1)$ lalu paralelkan dengan $R_E$ dan $r_o$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan data Subbab 11.A ($I_E = 5\text{ mA}$, $r_e = 5{,}17\ \Omega$, $R_E' = 333{,}3\ \Omega$, $\beta = 200$) dengan $R_1 \parallel R_2 = 20\text{ k}\Omega$ dan sumber $R_S = 2\text{ k}\Omega$. Maka $R_{ib} = 201(338{,}5) = 68{,}0\text{ k}\Omega$, sehingga $R_{in} = 20 \parallel 68 = 15{,}5\text{ k}\Omega$. Untuk keluaran: $R_S' = 2 \parallel 20 = 1{,}82\text{ k}\Omega$, maka $R_{ie} = 5{,}17 + 1820/201 = 14{,}2\ \Omega$, dan $R_{out} = 1000 \parallel 14{,}2 = 14{,}0\ \Omega$. Latihan: Hitung $R_{in}$ jika $\beta$ minimum 2N3904 ($h_{FE} = 100$) dipakai.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan $r_o \gg R_E'$ untuk penyederhanaan awal; pada sumber arus aktif ($R_E \to r_{o2}$), $r_o$ wajib disertakan. Sumber: Horowitz &amp; Hill (2015), Bab 2; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung isolasi beban pada penguat multitingkat CE-CC (Bab 15) dan menjelaskan alasan hadirnya Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi pembagi tegangan $R_1 \parallel R_2$ sehingga salah mengklaim $R_{in} = 68\text{ k}\Omega$, padahal sebenarnya hanya $15{,}5\text{ k}\Omega$.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Bootstrapping Bias pada Emitter Follower</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kapasitor umpan balik positif dari emitor ke titik tengah resistor bias untuk menaikkan impedansi masukan efektif secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jaringan *bootstrapping* dan menghitung faktor pengali impedansi masukan efektifnya.</p>
  <h4>Poin bahasan</h4><p>Cara kerja kapasitor bootstrap $C_B$ yang membuat kedua ujung resistor bias $R_3$ berayun hampir sefasa ($v_x \approx A_v v_b$); rumus $R_{3,\text{eff}} = R_3 / (1 - A_v)$; batas stabilitas agar tidak berosilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{3,\text{eff}} = \frac{R_3}{1 - A_v}$ ($\Omega$); frekuensi sudut bootstrap $f_{boot} \approx \frac{1}{2\pi C_B (R_1 \parallel R_2)}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan bias basis dengan dua resistor pembagi $R_1, R_2$ ditambah resistor seri $R_3$ menuju basis. 2) Hubungkan kapasitor $C_B$ dari emitor ke titik temu $R_1$-$R_2$-$R_3$. 3) Hitung impedansi baru $R_{3,\text{eff}} = R_3 / (1 - A_v)$ dan pastikan $f_{boot} \ll f_{L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian CC dengan $A_v = 0{,}98$, $R_3 = 10\text{ k}\Omega$, dan $R_{ib} = 68\text{ k}\Omega$, resistansi bias efektif melonjak menjadi $R_{3,\text{eff}} = 10\text{ k}\Omega / (1 - 0{,}98) = 500\text{ k}\Omega$ ($50\times$ lebih besar!), sehingga $R_{in} = 500 \parallel 68 = 59{,}9\text{ k}\Omega$. Latihan: Hitung nilai $C_B$ minimum jika $R_1 \parallel R_2 = 10\text{ k}\Omega$ dan batas bawah sinyal $f_L = 20\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Pada desain DC-coupled modern atau sumber sangat tinggi ($> 1\text{ M}\Omega$), JFET/MOSFET atau op-amp (Buku 09) lebih disukai. Sumber: Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil Subbab 11.B dengan trik peningkatan $R_{in}$ tanpa menaikkan ukuran fisik resistor DC.</p>
  <h4>Kesalahan umum</h4><p>Memakai $C_B$ terlalu kecil sehingga di frekuensi rendah $R_{in}$ jatuh kembali dan memicu punuk respons atau pergeseran fasa tak diinginkan.</p>
  </details>
  <details>
  <summary><h3>D. Topologi Common-Base (CB): Persamaan Penguatan, $R_{in}$, dan $R_{out}$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konfigurasi basis terhubung ke AC ground dengan sinyal masuk di emitor dan keluar di kolektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $A_v$, $A_i$, $R_{in}$, dan $R_{out}$ penguat Common-Base serta menentukan kapan topologi ini unggul atas CE.</p>
  <h4>Poin bahasan</h4><p>Basis sebagai titik acuan sinyal AC; penguatan tegangan positif (sefasa $0^\circ$) sebesar $g_m R_C'$; penguatan arus $\alpha < 1$; impedansi masukan sangat rendah ($r_e$) dan impedansi keluaran sangat tinggi ($\approx r_o$).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = g_m (R_C \parallel R_L \parallel r_o)$ (V/V); $A_i \approx \alpha = \frac{\beta}{\beta+1}$ (A/A); $R_{in} = R_E \parallel r_e \approx r_e$ ($\Omega$); $R_{out} \approx R_C \parallel r_o$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $I_C$ dan hitung $g_m = I_C/V_T$ serta $r_e = V_T/I_E$. 2) Hitung $R_{in} \approx r_e$. 3) Hitung penguatan tegangan tak membalik $A_v = g_m R_C'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat CB 2N3904 pada $I_C = 2\text{ mA}$ ($g_m = 77{,}4\text{ mS}$, $r_e = 12{,}9\ \Omega$) dengan $R_C = 2{,}2\text{ k}\Omega$ dan $R_L = 4{,}7\text{ k}\Omega$. Maka $R_C' = 1{,}50\text{ k}\Omega$, menghasilkan $A_v = 0{,}0774 \times 1500 = +116\text{ V/V}$ (tanpa pembalikan fasa), $R_{in} \approx 12{,}9\ \Omega$, dan $R_{out} \approx 2{,}2\text{ k}\Omega$. Latihan: Tentukan nilai $I_C$ yang membuat $R_{in} = 50\ \Omega$ untuk pencocokan saluran koaksial.</p>
  <h4>Batas Cakupan</h4><p>Optimasi noise dan impedansi RF untuk Common-Base LNA dibahas tuntas di Buku 16. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh atas penyusun topologi Kaskoda (CE-CB) yang dibahas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang sumber berimpedansi tinggi ($R_S = 10\text{ k}\Omega$) langsung ke masukan CB ($R_{in} = 13\ \Omega$), sehingga $99{,}9\%$ tegangan sumber hilang akibat pembagian tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Komparatif CE, CC, dan CB beserta Respons Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks keputusan cepat antara ketiga topologi BJT dasar termasuk ketiadaan Efek Miller pada CB dan CC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konfigurasi penguat BJT yang paling sesuai untuk target penguatan tegangan, arus, impedansi, dan lebar pita.</p>
  <h4>Poin bahasan</h4><p>Mengapa CB tidak memiliki Efek Miller ($C_\mu$ terhubung dari kolektor ke AC ground basis); mengapa CC juga minim Efek Miller; perbandingan kuantitatif $A_v$, $A_i$, $R_{in}$, $R_{out}$, fasa, dan $f_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman masukan pada CB: $\frac{v_e}{v_s} = \frac{R_{in}}{R_S + R_{in}}$; kutub keluaran CB: $f_{H,\text{out}} = \frac{1}{2\pi R_C' (C_\mu + C_L)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan kebutuhan utama: penguatan tegangan+arus $\to$ CE; penyangga tegangan/arus beban berat $\to$ CC; frekuensi sangat tinggi/sumber $50\ \Omega$ $\to$ CB. 2) Untuk kebutuhan gabungan CE dan CB (penguatan tinggi + bebas Miller), gabungkan keduanya menjadi Kaskoda (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904 ($C_\mu = 4{,}0\text{ pF}$, $R_C' = 1{,}5\text{ k}\Omega$), kutub keluaran penguat CB tanpa Efek Miller adalah $f_H = 1 / [2\pi(1500)(4\text{ pF})] = 26{,}5\text{ MHz}$, jauh melampaui CE sebanding yang tercekik di ratusan kHz. Latihan: Tentukan susunan dua tingkat terbaik (pilih dari CE, CC, CB) untuk (a) sumber $50\ \Omega$ menuju osiloskop $1\text{ M}\Omega$ pada $10\text{ MHz}$, dan (b) mikrofon $2\text{ k}\Omega$ menuju beban $100\ \Omega$ audio.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan konfigurasi satu transistor dasar; arsitektur diferensial dibahas di Buku 09/14. Sumber: Sedra et al. (2020), Bab 7 &amp; 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan merangkum tiga blok bangunan utama menuju Bab 12 (Darlington) serta Bab 15 (Kaskoda &amp; Multitingkat).</p>
  <h4>Kesalahan umum</h4><p>Mengira penguat CB mempunyai penguatan daya lebih tinggi dari CE pada semua kondisi tanpa mengecek kerugian akibat ketidakcocokan $R_S$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pasangan Darlington: Arsitektur, Persamaan Arus, Tegangan, dan Impedansi</h2></summary>
<p><strong>Catatan:</strong> Membahas secara menyeluruh pasangan dua BJT dalam konfigurasi Darlington untuk melipatgandakan penguatan arus hingga ribuan kali sekaligus menaikkan impedansi masukan.</p>
  <details>
  <summary><h3>A. Struktur Sambungan Darlington dan Penguatan Arus Gabungan $\beta_D$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan arus emitor transistor pengemudi $Q_1$ yang langsung memacu basis transistor daya $Q_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\beta_D$ eksak maupun aproksimasi serta membagi porsi arus $I_{B1}$, $I_{C1}$, $I_{B2}$, dan $I_{C2}$ pada pasangan Darlington.</p>
  <h4>Poin bahasan</h4><p>Sambungan kolektor bersama $C_1$-$C_2$ dan koneksi $E_1 \to B_2$; penurunan rumus $\beta_D = \beta_1 + \beta_2 + \beta_1 \beta_2 \approx \beta_1 \beta_2$; karakteristik penguatan arus tinggi $h_{FE} \ge 1000$ seperti pada STMicroelectronics TIP120.</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta_D = \beta_1 + \beta_2 + \beta_1 \beta_2$ (tanpa satuan); $I_{E1} = I_{B2} = (\beta_1 + 1) I_{B1}$ (A); $I_{C,\text{tot}} = I_{C1} + I_{C2} = \beta_D I_{B1}$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\beta_D = \beta_1 + \beta_2 + \beta_1 \beta_2$. 2) Untuk arus beban $I_C$ yang diminta, hitung $I_{B1} = I_C / \beta_D$. 3) Periksa arus kerja $Q_1$: $I_{C1} = \beta_1 I_{B1} \approx I_C / \beta_2$ dan $I_{B2} = (\beta_1 + 1) I_{B1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasangan Darlington diskret memakai 2N3904 ($\beta_1 = 150$) memacu PN2222A ($\beta_2 = 100$) pada arus beban total $I_C = 300\text{ mA}$. Maka $\beta_D = 150 + 100 + 15000 = 15.250$, sehingga arus basis masukan cukup $I_{B1} = 300\text{ mA} / 15.250 = 19{,}7\ \mu\text{A}$! Arus $Q_1$ hanya $I_{C1} = 150(19{,}7\ \mu\text{A}) = 2{,}95\text{ mA}$, sedangkan $Q_2$ menanggung $297\text{ mA}$. Latihan: Hitung arus basis minimum yang diperlukan untuk menggerakkan beban $3\text{ A}$ pada TIP120 ($h_{FE} = 1000$ min @ $V_{CE} = 3\text{ V}, I_C = 3\text{ A}$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada Darlington NPN-NPN (atau PNP-PNP); pasangan komplementer NPN-PNP dibahas khusus pada Bab 14 (Sziklai). Sumber: STMicroelectronics TIP120/121/122/125/127 DS0854 Rev. 5; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Meneruskan analisis BJT tunggal (Bab 1–6) ke dua transistor terpadu secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\beta_1$ selalu sama dengan $\beta_2$ padahal $Q_1$ beroperasi pada arus $100\times$ lebih kecil daripada $Q_2$, tempat $h_{FE}$ biasanya jauh berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Jatuh Tegangan $V_{BE(D)} \approx 2 V_{BE}$ dan Implikasi Tegangan Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua sambungan B-E yang tersambung seri serta konsekuensi tak terelakkan berupa tegangan saturasi $V_{CE(\text{sat}),D}$ yang lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan hidup $V_{BE(D)}$, batas bawah saturasi $V_{CE(\text{sat}),D}$, dan disipasi daya tambahan dibanding BJT tunggal.</p>
  <h4>Poin bahasan</h4><p>Mengapa $V_{BE(D)} = V_{BE1} + V_{BE2} \approx 1{,}2\text{--}1{,}5\text{ V}$ (bisa mencapai $2{,}5\text{ V}$ maks pada arus tinggi seperti TIP120 @ $3\text{ A}$); mengapa $Q_2$ tidak pernah dapat masuk ke saturasi dalam karena $V_{CE2} = V_{CE1(\text{sat})} + V_{BE2} \ge 0{,}8\text{--}1{,}2\text{ V}$ (dan hingga $2\text{--}4\text{ V}$ pada TIP120).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{BE(D)} = V_{BE1} + V_{BE2}$ (V); $V_{CE(\text{sat}),D} = V_{CE1(\text{sat})} + V_{BE2}$ (V); rugi daya saturasi $P_{\text{sat}} = I_C \cdot V_{CE(\text{sat}),D}$ (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada analisis DC bias, selalu gunakan $V_{BE(D)} \approx 1{,}3\text{--}1{,}4\text{ V}$ (atau grafik $V_{BE(\text{on})}$ datasheet). 2) Pada mode sakelar, gunakan nilai $V_{CE(\text{sat})}$ dari datasheet (bukan $0{,}2\text{ V}$!). 3) Hitung rugi daya panas $P_D = I_C \cdot V_{CE(\text{sat})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beban motor $I_C = 2\text{ A}$, jika digunakan TIP120 dengan $V_{CE(\text{sat})} = 2{,}0\text{ V}$ maks @ $3\text{ A}$ (diperkirakan $\approx 1{,}2\text{ V}$ tipikal @ $2\text{ A}$), disipasi panas konduksi mencapai $P_D = 2 \times 1{,}2 = 2{,}4\text{ W}$ (memerlukan heatsink!). Bandingkan dengan BJT tunggal bersaturasi $0{,}2\text{ V}$ yang hanya membuang $0{,}4\text{ W}$. Latihan: Hitung kenaikan suhu junction $\Delta T_J$ TIP120 tanpa heatsink ($R_{\theta JA} = 62{,}5\ ^\circ\text{C/W}$) jika $P_D = 2{,}0\text{ W}$ dan $T_A = 30\ ^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan MOSFET daya untuk meminimalkan rugi konduksi sakelar dibahas di buku elektronika daya terkait. Sumber: STMicroelectronics DS0854 Rev. 5 (TIP120); Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengkoreksi ekspektasi pembaca dari $V_{CE(\text{sat})} = 0{,}2\text{ V}$ (Bab 3) ke kondisi nyata Darlington.</p>
  <h4>Kesalahan umum</h4><p>Mendesain rangkaian bias Darlington dengan asumsi $V_{BE} = 0{,}7\text{ V}$ atau mengabaikan heatsink saat dipakai sebagai sakelar arus besar.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Sinyal Kecil: $r_{\pi D}$, $g_{mD}$, dan Impedansi Masukan Darlington</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan model sinyal kecil ekuivalen dua transistor pada konfigurasi Darlington CC (Follower) maupun CE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi masukan $R_{ib}$, transkonduktansi efektif $g_{mD}$, dan penguatan tegangan Darlington.</p>
  <h4>Poin bahasan</h4><p>Nilai resistansi emitor efektif: $r_{e1} \approx \beta_2 r_{e2}$ karena $I_{E1} \approx I_{E2}/\beta_2$; penurunan $r_{\pi D} \approx 2 \beta_D r_{e2}$ (dua kali $r_{\pi 2}$ terrefleksi!); konsekuensi bahwa transkonduktansi efektif $g_{mD} \approx \frac{g_{m2}}{2}$ (setengah dari BJT tunggal pada $I_C$ yang sama!).</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{\pi D} = r_{\pi 1} + (\beta_1 + 1) r_{\pi 2} \approx 2 \beta_1 r_{\pi 2}$ ($\Omega$); $g_{mD} = \frac{I_C}{2 V_T} = \frac{g_{m2}}{2}$ (S); $R_{ib} \approx r_{\pi 1} + (\beta_1 + 1)(\beta_2 + 1) R_E'$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $I_{C2}$ dan $I_{C1} = I_{C2}/\beta_2$. 2) Hitung $r_{e2} = V_T/I_{C2}$ dan $r_{e1} = V_T/I_{C1}$. 3) Untuk Darlington CC: $A_v = \frac{R_E'}{r_{e1}/(\beta_2+1) + r_{e2} + R_E'} \approx \frac{R_E'}{2 r_{e2} + R_E'}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Darlington CC dengan 2N3904 ($\beta_1 = 150$) dan PN2222A ($\beta_2 = 100$) bekerja pada $I_{C2} = 100\text{ mA}$ ($r_{e2} = 0{,}259\ \Omega$, $I_{C1} = 1\text{ mA}$, $r_{e1} = 25{,}9\ \Omega$) memacu speaker/beban uji $R_E' = 16\ \Omega$. Maka $R_{ib} \approx 151(101)(16) = 244\text{ k}\Omega$, sementara penguatan tegangan $A_v = 16 / (0{,}256 + 0{,}259 + 16) = 0{,}969\text{ V/V}$ dan $g_{mD} = 1{,}93\text{ S}$. Latihan: Hitung $R_{out}$ Darlington tersebut bila digerakkan oleh sumber $R_S = 10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan arus bocor dan resistor shunt internal $R_1, R_2$ yang dibahas khusus pada Subbab 12.D. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode sinyal kecil Bab 6 &amp; 11 ke struktur majemuk Darlington.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $g_m$ pasangan Darlington sama dengan $g_{m1} \times g_{m2}$, padahal tegangan input terbagi dua pada dua sambungan B-E sehingga justru $g_{mD} \approx g_{m2}/2$.</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran Arus ($I_{CBO}$), Koefisien Suhu, dan Peran Resistor Basis-Emitor Internal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya pelipatgandaan arus bocor oleh $\beta_D$ dan cara resistor shunt internal $R_1, R_2$ menjaga kestabilan dan mempercepat turn-off.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus bocor keluaran Darlington tanpa resistor shunt serta merancang nilai resistor shunt $R_2$ pada desain diskret.</p>
  <h4>Poin bahasan</h4><p>Arus bocor termal $I_{CBO1}$ diperkuat menjadi $I_{CEO,D} \approx \beta_1 \beta_2 I_{CBO1}$; peran resistor $R_2$ (membuang muatan basis $Q_2$ dan arus bocor ke emitor agar $Q_2$ tidak hidup sendiri saat panas); contoh nilai internal PNP pada datasheet TIP125/TIP127 ($R_1 = 16\text{ k}\Omega$, $R_2 = 60\ \Omega$).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus bocor tanpa shunt: $I_{CEO,D} \approx (\beta_1 + 1)(\beta_2 + 1) I_{CBO1}$ (A); syarat $R_2$ agar $Q_2$ tetap mati terhadap bocor: $I_{CBO1} \cdot \beta_1 \cdot R_2 < 0{,}5\text{ V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada pasangan diskret, tambahkan resistor $R_2$ dari basis $Q_2$ ke emitor $Q_2$ ($R_2$ lazimnya $1\text{ k}\Omega\text{--}10\text{ k}\Omega$ untuk sinyal kecil, atau $100\ \Omega\text{--}1\text{ k}\Omega$ untuk daya sedang). 2) Pastikan arus pengalihan ke $R_2$ ($0{,}65\text{ V}/R_2$) tetap jauh lebih kecil dari arus emitor nominal $Q_1$ pada mode aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $Q_1$ adalah PN2222A pada $T_J = 125\ ^\circ\text{C}$ ($I_{CBO} = 10\ \mu\text{A}$ maks sesuai datasheet onsemi) dan $\beta_1 = 100, \beta_2 = 50$, tanpa resistor shunt arus bocor yang terpicu bisa melonjak melampaui $50\text{ mA}$! Dengan memasang $R_2 = 220\ \Omega$ di antara $B_2$-$E_2$, arus bocor $10\ \mu\text{A} \times 100 = 1\text{ mA}$ hanya menimbulkan tegangan $0{,}22\text{ V}$ di $B_2$ — aman di bawah ambang konduksi $Q_2$ ($0{,}5\text{ V}$)! Latihan: Hitung arus yang hilang melalui $R_2 = 220\ \Omega$ saat $Q_2$ menyala penuh ($V_{BE2} = 0{,}75\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Catatan faktual: pada datasheet STMicroelectronics DS0854 Rev. 5, nilai skematik internal tercantum untuk tipe PNP ($R_1 = 16\text{ k}\Omega, R_2 = 60\ \Omega$); selalu verifikasi skema spesifik saat membandingkan NPN vs PNP. Sumber: STMicroelectronics DS0854 Rev. 5; onsemi PN2222A.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis termal Bab 4 dan menjadi fondasi praktis perancangan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan resistor $R_2$ saat merakit Darlington diskret berarus tinggi, menyebabkan transistor tetap setengah menghantar (bocor) atau lambat mati.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Frekuensi Tinggi dan Waktu Turn-Off pada Darlington</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa pasangan Darlington jauh lebih lambat dibanding BJT tunggal akibat akumulasi muatan tersimpan dan kapasitansi parasitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua kutub dominan pada Darlington serta memperkirakan batas frekuensi kerja praktisnya.</p>
  <h4>Poin bahasan</h4><p>Pembentukan dua konstanta waktu RC beruntun dari $C_{\mu 1}, C_{\pi 1}$ dan $C_{\mu 2}, C_{\pi 2}$; lambatnya pelepasan muatan minoritas dari basis $Q_2$ saat mati (storage time $t_s$ memanjang); kapasitas kolektor besar pada TIP120 ($C_{ob} = 200\text{ pF}$ maks).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{T,D} \approx \frac{f_{T1} \cdot f_{T2}}{f_{T1} + f_{T2}}$ (pendekatan kasar urutan magnitudo bila dioperasikan optimal); efek Miller $C_{M1} = C_{\mu 1}(1 + |A_v|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi apakah frekuensi sinyal berada pada pita audio/DC ($< 50\text{ kHz}$). 2) Untuk mempercepat *turn-off* sakelar Darlington, turunkan nilai $R_2$ atau tambahkan dioda speed-up paralel terbalik terhadap sambungan B-E $Q_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada TIP120 ($C_{ob} = 200\text{ pF}$ maks), bila digunakan sebagai penguat CE dengan sumber $R_S = 10\text{ k}\Omega$, konstanta waktu masukan tanpa Efek Miller saja sudah $\tau = 10\text{ k}\Omega \times 200\text{ pF} = 2\ \mu\text{s}$ ($f_H < 80\text{ kHz}$), dan jauh lebih rendah saat Efek Miller aktif. Latihan: Jelaskan mengapa pemasangan dioda Schottky/sinyal paralel terbalik (katoda ke $B_1$, anoda ke $B_2$) membantu membuang muatan basis $Q_2$ secara aktif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kompensasi frekuensi lanjutan pada loop umpan balik (Buku 13). Sumber: Horowitz &amp; Hill (2015), Bab 2; STMicroelectronics DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan memicu studi alternatif lebih cepat di Bab 14 (Sziklai).</p>
  <h4>Kesalahan umum</h4><p>Memasang TIP120 untuk aplikasi PWM frekuensi ultrasonik $200\text{ kHz}$ atau RF tanpa menyadari kerugian switching dan distorsi akibat *storage time* besar.</p>
  </details>
  <details>
  <summary><h3>F. Darlington Komplementer PNP-PNP (TIP125/TIP127) dan Pengendalian Sisi Atas</h3></summary>
  <p><strong>Catatan:</strong> Memahami aplikasi pasangan Darlington polaritas PNP untuk sakelar high-side dan driver beban yang terhubung langsung ke ground.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang driver high-side menggunakan TIP125/TIP127 beserta level shifter NPN untuk antarmuka mikrokontroler $3{,}3\text{ V}$/$5\text{ V}$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan polaritas arus dan tegangan pada TIP125 ($-60\text{ V}$) dan TIP127 ($-100\text{ V}$); alasan pin GPIO mikrokontroler tidak boleh langsung memacu basis PNP yang emitornya berada di $+12\text{ V}$ atau $+24\text{ V}$; penggunaan transistor pra-pengemudi 2N3904 sebagai penggeser level tegangan; nilai resistor internal PNP pada datasheet STMicroelectronics ($R_1 = 16\text{ k}\Omega$, $R_2 = 60\ \Omega$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{B,\text{pull}} = 10\text{ k}\Omega$ (penarik mati B-E); arus pengemudi basis $I_B = (V_{CC} - V_{EB(\text{on})} - V_{CE(\text{sat}),NPN}) / R_B$ (A); $h_{FE} = 1000$ min @ $V_{CE} = -3\text{ V}, I_C = -3\text{ A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hubungkan emitor TIP125/TIP127 ke rel $+V_{CC}$ dan kolektor ke beban menuju ground. 2) Pasang resistor tarik-atas $R_{\text{pull}} = 10\text{ k}\Omega$ antara basis dan emitor TIP125 agar selalu mati saat tak dikendalikan. 3) Gunakan NPN 2N3904 (digerakkan GPIO lewat $R_{B1}$) dan resistor pembatas arus $R_{B2}$ dari kolektor 2N3904 ke basis TIP125.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Driver high-side beban $24\text{ V}/1{,}5\text{ A}$ memakai TIP125 ($-60\text{ V}$) dengan pra-pengemudi 2N3904 dari GPIO $5\text{ V}$. Untuk saturasi paksa ($I_C/I_B = 250$), dibutuhkan $I_B = 1{,}5/250 = 6{,}0\text{ mA}$. Dengan $V_{EB(\text{on})} \approx 2{,}0\text{ V}$ dan $V_{CE(\text{sat}),2N3904} = 0{,}2\text{ V}$, maka $R_{B2} = (24 - 2{,}0 - 0{,}2)/0{,}006 = 3{,}63\text{ k}\Omega$ (pakai $3{,}3\text{ k}\Omega$ daya $0{,}25\text{ W}$). Latihan: Hitung disipasi daya pada $R_{B2} = 3{,}3\text{ k}\Omega$ saat beban menyala terus-menerus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian high-side P-MOSFET untuk switching PWM efisiensi tinggi. Sumber: STMicroelectronics TIP120/121/122/125/127 DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi varian NPN TIP120/TIP122 pada Bab 12 dan 13 dengan pasangan komplementer resminya.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan pin GPIO $5\text{ V}$ langsung ke basis PNP TIP125 yang emitornya berada di $+12\text{ V}$, sehingga TIP125 tidak pernah bisa dimatikan dan merusak mikrokontroler.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perancangan Penguat Darlington Diskret dan Monolitik (TIP120/TIP122)</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persamaan Bab 12 menjadi prosedur perancangan nyata menggunakan pasangan diskret (2N3904+PN2222A) serta modul monolitik TO-220 (TIP120/TIP122/TIP125/TIP127).</p>
  <details>
  <summary><h3>A. Penguat CE Darlington Berpenguatan Arus Tinggi dengan Pembagi Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Merancang langkah demi langkah tahap penguat Common-Emitter Darlington diskret untuk sinyal berimpedansi sumber sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $R_1, R_2, R_C, R_E$, dan $R_{\text{shunt}}$ agar titik Q stabil dan tidak membebani sumber.</p>
  <h4>Poin bahasan</h4><p>Menjaga syarat pembagi tegangan kaku ($I_{\text{div}} \ge 10 I_{B1}$) dengan arus bias yang jauh lebih kecil daripada CE tunggal; menyertakan $V_{BE(D)} \approx 1{,}3\text{ V}$ dan pengaruh $R_{\text{shunt}}$ internal.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_B = V_{CC} \frac{R_2}{R_1+R_2}$; $I_E \approx \frac{V_B - 1{,}3\text{ V}}{R_E}$; $A_v \approx -\frac{R_C \parallel R_L}{2 r_{e2} + R_{E1}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih $I_C$ dan $V_{CEQ}$. 2) Hitung $R_C$ dan $R_E$ (dengan $V_E \approx 0{,}15 V_{CC}$). 3) Hitung $V_B = V_E + 1{,}3\text{ V}$. 4) Hitung $I_{B1} = I_C / \beta_{D,\min}$ lalu pilih $I_{\text{div}} = 10 I_{B1}$ hingga $50 I_{B1}$ agar $R_1, R_2$ cukup besar demi $R_{in}$ tinggi namun stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Target $V_{CC} = 15\text{ V}$, $I_C = 20\text{ mA}$, $R_E = 100\ \Omega$ ($V_E = 2{,}0\text{ V}$), $R_C = 330\ \Omega$ ($V_C = 8{,}4\text{ V}$, $V_{CEQ} = 6{,}4\text{ V}$). Dengan $\beta_{D,\min} = 5000$, $I_{B1} = 4\ \mu\text{A}$. Pilih $I_{\text{div}} = 100\ \mu\text{A}$ ($25\times I_{B1}$), maka $V_B = 2{,}0 + 1{,}3 = 3{,}3\text{ V}$: $R_2 = 3{,}3/0{,}1\text{ mA} = 33\text{ k}\Omega$, $R_1 = 11{,}7/0{,}1\text{ mA} = 117\text{ k}\Omega$ (pakai E24 $120\text{ k}\Omega$). Impedansi masukan pembagi $R_1 \parallel R_2 = 25{,}9\text{ k}\Omega$! Latihan: Hitung $R_{in}$ total jika $R_E$ tidak di-bypass penuh dan $R_E = 100\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arus menengah kelas sinyal/driver; penguat audio kelas A/B daya besar dibahas di Buku 11. Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode bias Bab 4 dengan parameter Darlington Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai $R_1, R_2$ berukuran puluhan megaohm agar $R_{in}$ maksimal tanpa memikirkan pergeseran tegangan akibat $I_{B1} \cdot R_{TH}$ dan arus bocor suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Desain Driver Beban Induktif dan Arus Tinggi dengan TIP120/TIP122</h3></summary>
  <p><strong>Catatan:</strong> Merancang antarmuka sakelar *low-side* dari mikrokontroler ($3{,}3\text{ V}$/$5\text{ V}$) menuju solenoida, relay, atau motor DC dengan TIP120/TIP122.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih resistor basis $R_B$, menentukan seri tegangan yang aman ($60\text{ V}/80\text{ V}/100\text{ V}$), dan memasang dioda flyback proteksi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rating tegangan: TIP120 ($60\text{ V}$), TIP121 ($80\text{ V}$), TIP122 ($100\text{ V}$); alasan dioda *freewheeling/flyback* wajib dipasang antiparalel pada beban induktif untuk mencegah lonjakan $V_{CE} = L \frac{dI}{dt}$ merusak junction.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_B = \frac{V_{GPIO} - V_{BE(\text{on}),\max}}{I_{B,\text{drive}}}$ ($\Omega$), dengan $I_{B,\text{drive}} = \frac{I_C}{h_{FE,\text{sat}}}$; pada TIP120, $V_{CE(\text{sat})} = 2{,}0\text{ V}$ maks @ $I_C = 3\text{ A}, I_B = 12\text{ mA}$ ($h_{FE,\text{forced}} = 250$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih varian tegangan $V_{CEO} \ge 2 \times V_{\text{supply}}$. 2) Tentukan $I_{B,\text{drive}}$ memakai rasio saturasi paksa datasheet (misal $I_C/I_B = 250$ pada TIP120). 3) Hitung $R_B$ memakai $V_{BE(\text{on})} = 2{,}5\text{ V}$ maks agar tetap cukup arus pada kasus terburuk. 4) Pasang dioda flyback (mis. 1N4007/1N5819) paralel terbalik pada beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mikrokontroler $5\text{ V}$ mengendalikan katup solenoida $24\text{ V}$, $I_C = 1{,}5\text{ A}$. Pilih <strong>TIP120</strong> ($60\text{ V} \ge 2 \times 24\text{ V}$). Untuk saturasi mantap ($I_C/I_B = 250$), $I_B = 1{,}5 / 250 = 6{,}0\text{ mA}$. Dengan $V_{BE(\text{on})} \approx 2{,}0\text{ V}$–$2{,}5\text{ V}$, pakai $R_B = (5 - 2{,}0)/0{,}006 = 500\ \Omega$ (pakai $470\ \Omega$ standar, menghasilkan $I_B \approx 6{,}4\text{ mA}$ pada $2{,}0\text{ V}$ atau $5{,}3\text{ mA}$ pada $2{,}5\text{ V}$). Latihan: Tentukan nilai $R_B$ bila mikrokontroler hanya $3{,}3\text{ V}$ dan beban $1{,}0\text{ A}$ ($I_B = 4\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Menekankan aplikasi driver/switching sederhana; desain SMPS dan PWM daya tinggi penuh dibahas di topik elektronika daya. Sumber: STMicroelectronics TIP120/121/122/125/127 DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip batas rating Bab 1.E dan tegangan saturasi Subbab 12.B ke kasus lapangan nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang dioda flyback pada solenoida, sehingga percikan tegangan balik ratusan volt langsung menjebol sambungan B-C TIP120 saat dimatikan.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Pasangan Diskret (2N3904+PN2222A) vs Monolitik (TIP120)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off kinerja, fleksibilitas optimasi resistor shunt, ukuran PCB, dan biaya antara Darlington rakitan sendiri vs IC monolitik TO-220.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur Darlington yang paling ekonomis dan tepat guna berdasarkan kebutuhan daya, ruang, dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Keunggulan diskret: bebas memilih $\beta$ super tinggi di $Q_1$ (mis. BC547C $h_{FE}$ 420–800) dan bebas mengatur $R_{\text{shunt}}$; keunggulan monolitik: paket TO-220 tunggal hemat tempat, kopling termal sempurna di satu die silikon, dan dioda proteksi C-E terintegrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya maksimum TO-92: $P_D = 625\text{ mW} @ T_A=25^\circ\text{C}$; daya maksimum TO-220 TIP120: $P_D = 65\text{ W} @ T_C \le 25^\circ\text{C}$ ($R_{\theta JA} = 62{,}5\ ^\circ\text{C/W}$ tanpa heatsink).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika $I_C < 500\text{ mA}$ dan $P_D < 0{,}4\text{ W}$: pilih diskret (BC547C + PN2222A). 2) Jika $I_C > 0{,}5\text{ A}$ atau perlu pendinginan heatsink: pilih monolitik TIP120/TIP122 (NPN) atau TIP125/TIP127 (PNP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian buffer sensor menuju relay mini $12\text{ V}/80\text{ mA}$, pasangan diskret 2N3904+PN2222A hanya membuang daya $0{,}08\text{ A} \times 0{,}9\text{ V} = 72\text{ mW}$ (jauh di bawah batas $625\text{ mW}$ TO-92) dengan biaya lebih murah. Sebaliknya, pada lampu $12\text{ V}/2{,}5\text{ A}$, TIP120 adalah pilihan wajib. Latihan: Tentukan pasangan yang tepat untuk arus beban $300\text{ mA}$ dengan jatuh tegangan $V_{CE} = 5\text{ V}$ kontinu ($P_D = 1{,}5\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Harga pasar dan ketersediaan distributor tidak dimasukkan karena berubah dinamis. Sumber: onsemi 2N3904 Rev. 9, PN2222A, BC550/BC547; STMicroelectronics DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh komponen acuan yang dibahas dalam buku ini ke keputusan komponen konkret.</p>
  <h4>Kesalahan umum</h4><p>Memakai TIP120 TO-220 besar untuk arus sinyal $1\text{ mA}$ di mana kapasitansi $C_{ob} = 200\text{ pF}$ justru menghancurkan lebar pita sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Anggaran Termal Darlington dan Perhitungan Heatsink Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan pendingin aluminium agar suhu junction $T_J$ TIP120 tetap aman jauh di bawah $150^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi termal heatsink maksimum $R_{\theta SA}$ berdasarkan disipasi daya $P_D$ dan suhu lingkungan terburuk $T_{A,\max}$.</p>
  <h4>Poin bahasan</h4><p>Model rangkaian termal analog Hukum Ohm: $T_J - T_A = P_D (R_{\theta JC} + R_{\theta CS} + R_{\theta SA})$; peran isolator mika/silikon pad pada tab logam TO-220 (yang terhubung listrik langsung ke <strong>kolektor</strong>!).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\theta SA,\max} = \frac{T_{J,\max} - T_A}{P_D} - R_{\theta JC} - R_{\theta CS}$ ($^\circ\text{C/W}$); batas TIP120 $T_{J,\max} = 150^\circ\text{C}$, $P_D = 65\text{ W} @ T_C=25^\circ\text{C} \implies R_{\theta JC} \approx 1{,}92\ ^\circ\text{C/W}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung daya $P_D = I_C \cdot V_{CE}$ terburuk. 2) Tetapkan margin suhu aman $T_{J,\text{target}} = 125^\circ\text{C}$ (25°C di bawah batas absolut). 3) Hitung $R_{\theta SA,\max}$ dengan asumsi $R_{\theta CS} \approx 0{,}5\text{--}1{,}0\ ^\circ\text{C/W}$ (isolator + pasta termal). 4) Pilih heatsink dengan $R_{\theta SA} \le R_{\theta SA,\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TIP120 bekerja linear membuang daya $P_D = 8\text{ W}$ pada suhu kotak $T_A = 45^\circ\text{C}$, target $T_J \le 125^\circ\text{C}$. Diperoleh resistansi termal total maksimum $(125 - 45)/8 = 10\ ^\circ\text{C/W}$. Dikurangi $R_{\theta JC} = 1{,}92$ dan $R_{\theta CS} = 0{,}8$, didapat $R_{\theta SA,\max} = 7{,}28\ ^\circ\text{C/W}$ — cocok dengan heatsink ekstrusi TO-220 berukuran sedang. Latihan: Cek apakah TIP120 dapat beroperasi tanpa heatsink ($R_{\theta JA} = 62{,}5\ ^\circ\text{C/W}$) jika $P_D = 2{,}5\text{ W}$ dan $T_A = 35^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendinginan paksa kipas maupun analisis termal transien pulsa SOA panjang (Buku 11). Sumber: STMicroelectronics DS0854 Rev. 5; Horowitz &amp; Hill (2015), Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep *derating* daya Bab 1.E dan mempersiapkan analisis termal Penguat Daya (Buku 11).</p>
  <h4>Kesalahan umum</h4><p>Menempelkan tab logam TO-220 TIP120 langsung ke sasis logam ground tanpa isolator mika/pad, sehingga langsung memicu hubung singkat pada kolektor!</p>
  </details>
  <details>
  <summary><h3>E. Darlington Sebagai Penyangga Arus (CC) Berimpedansi Sangat Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pasangan Darlington pada konfigurasi Emitter Follower untuk mengemudikan beban rendah dari sumber sangat sensitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $R_{in}$, $R_{out}$, dan batas offset DC ($2 V_{BE}$) pada buffer Darlington.</p>
  <h4>Poin bahasan</h4><p>Keunggulan $R_{in}$ hingga ratusan kΩ atau beberapa MΩ; trade-off offset DC sebesar $-1{,}3\text{ V}$ yang wajib diperhatikan pada penguat DC-coupled; strategi kompensasi dengan dioda seri atau konfigurasi simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{in} = R_1 \parallel R_2 \parallel [\beta_D (2 r_{e2} + R_E')]$ ($\Omega$); $R_{out} \approx 2 r_{e2} + \frac{R_S'}{\beta_D}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih arus kerja $I_{C2}$ sesuai ayunan puncak beban $R_L$. 2) Evaluasi batas offset DC $V_{out} = V_{in} - 1{,}3\text{ V}$. 3) Gunakan kopling kapasitif (AC) bila offset DC tidak dikehendaki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buffer Darlington BC547C ($\beta_1 = 500$) + 2N3904 ($\beta_2 = 150$, $\beta_D \approx 75.000$) memacu beban $R_L = 100\ \Omega$ pada $I_{C2} = 50\text{ mA}$ ($2 r_{e2} = 1{,}03\ \Omega$). Impedansi basis mencapai $R_{ib} = 75.000 \times 101 = 7{,}58\text{ M}\Omega$! Bila digerakkan sumber $R_S = 10\text{ k}\Omega$, $R_{out} = 1{,}03 + 10.000/75.000 = 1{,}16\ \Omega$. Latihan: Hitung daya disipasi di $Q_2$ jika $V_{CC} = 12\text{ V}$ dan tegangan emitor diam $V_E = 6\text{ V}$ ($I_{C2} = 50\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Penguatan arus tinggi dengan offset $1 V_{BE}$ diperkenalkan di Bab 14 (Sziklai). Sumber: Horowitz &amp; Hill (2015), Bab 2; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjembatani buffer CC (Bab 11) dan struktur Sziklai (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa jatuh tegangan $2 V_{BE} \approx 1{,}3\text{ V}$ langsung memotong ruang ayunan sinyal positif sebesar $1{,}3\text{ V}$ pada catu tegangan tunggal rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pasangan Sziklai (Complementary Feedback Pair) sebagai Alternatif Darlington</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan pasangan komplementer NPN+PNP (Sziklai) yang menyamai penguatan arus raksasa Darlington namun hanya membutuhkan satu jatuh tegangan $V_{BE}$.</p>
  <details>
  <summary><h3>A. Struktur dan Prinsip Kerja Pasangan Sziklai (NPN-PNP &amp; PNP-NPN)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana transistor pengemudi $Q_1$ dan transistor daya komplementer $Q_2$ membentuk loop umpan balik arus lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar skema pasangan Sziklai tipe NPN maupun tipe PNP beserta polaritas terminal kolektor, basis, dan emitor efektifnya.</p>
  <h4>Poin bahasan</h4><p>Sambungan $Q_1$ (NPN) memacu basis $Q_2$ (PNP) melalui kolektor $Q_1$; arus keluaran $Q_2$ kembali ke emitor $Q_1$ sehingga seluruh pasangan bertindak seperti <strong>satu transistor NPN</strong> raksasa; hubungan $\beta_S = \beta_1 (\beta_2 + 1) \approx \beta_1 \beta_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta_S = \beta_1 \beta_2 + \beta_1$ (tanpa satuan); $I_{C,\text{tot}} = I_{C1} + I_{C2} = \beta_S I_{B1}$ (A); jatuh tegangan $V_{BE(S)} = V_{BE1} \approx 0{,}65\text{--}0{,}75\text{ V}$ (hanya <strong>1 sambungan</strong>!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan polaritas ekivalen pasangan dari polaritas $Q_1$ (mis. $Q_1$ NPN $\implies$ pasangan berperilaku seperti NPN). 2) Pastikan $Q_2$ memiliki polaritas kebalikan dari $Q_1$. 3) Hitung $\beta_S = \beta_1 (\beta_2 + 1)$ dan gunakan $V_{BE} \approx 0{,}7\text{ V}$ untuk analisis DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasangan Sziklai memakai 2N3904 ($\beta_1 = 150$, NPN) dan 2N3906 ($\beta_2 = 120$, PNP) pada arus beban $I_C = 100\text{ mA}$. Diperoleh $\beta_S = 150 \times 121 = 18.150$, dengan tegangan hidup masukan hanya $V_{BE(S)} \approx 0{,}70\text{ V}$ (menghemat $0{,}65\text{ V}$ dibanding Darlington!). Arus basis $I_{B1} = 100\text{ mA} / 18.150 = 5{,}5\ \mu\text{A}$. Latihan: Hitung arus kolektor $Q_1$ dan arus basis $Q_2$ pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemanfaatan pasangan Sziklai komplementer pada penguat audio Kelas AB dibahas tuntas di Buku 11. Sumber: Horowitz &amp; Hill (2015), Bab 2; Sedra et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Perbandingan langsung terhadap struktur Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menukar pin kolektor dan emitor $Q_2$ karena terbiasa dengan susunan NPN-NPN Darlington, sehingga loop umpan balik menjadi positif dan langsung merusak transistor.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kuantitatif Darlington vs Sziklai</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel keputusan langsung antara keduanya pada aspek $V_{BE}$, $V_{CE(\text{sat})}$, stabilitas suhu, dan linieritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Darlington atau Sziklai secara objektif untuk aplikasi buffer, driver daya, maupun tahap output audio.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kunci: $V_{BE(S)} \approx 0{,}7\text{ V}$ vs $V_{BE(D)} \approx 1{,}4\text{ V}$; stabilitas termal Sziklai lebih unggul karena titik bias $V_{BE1}$ ditentukan oleh $Q_1$ yang dingin (tidak ikut memanas bersama $Q_2$!); perbandingan $V_{CE(\text{sat})}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas tegangan saturasi Sziklai: $V_{CE(\text{sat}),S} = V_{BE2} + V_{CE1(\text{sat})} \approx 0{,}8\text{--}1{,}0\text{ V}$ (tetap tidak dapat turun ke $0{,}2\text{ V}$ seperti BJT tunggal!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika butuh $V_{BE}$ rendah &amp; kestabilan termal lebih baik $\to$ pilih Sziklai. 2) Jika butuh kemudahan ketersediaan paket monolitik TO-220 ($\le 100\text{ V}$) atau menghindari risiko osilasi HF $\to$ pilih Darlington (TIP120).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu baterai tunggal $3{,}3\text{ V}$, emitter follower Darlington kehilangan $1{,}3\text{ V}$ ($39\%$ headroom!), sedangkan Sziklai hanya kehilangan $0{,}7\text{ V}$ ($21\%$ headroom!) sehingga ayunan output maksimum bertambah $+0{,}6\text{ V}$ penuh. Latihan: Jelaskan mengapa pada pasangan Sziklai, hanya $Q_1$ yang perlu terikat secara termal dengan jaringan kompensasi bias ($V_{BE}$ multiplier), bukan $Q_2$ daya.</p>
  <h4>Batas Cakupan</h4><p>Analisis rinci kompensasi suhu Kelas AB menggunakan dioda/$V_{BE}$ multiplier dibahas di Buku 11. Sumber: Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Merangkum keunggulan dan kompromi arsitektural antara Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Sziklai juga mampu mencapai $V_{CE(\text{sat})} = 0{,}2\text{ V}$ hanya karena $V_{BE}$-nya sebesar $0{,}7\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>C. Potensi Osilasi Frekuensi Tinggi pada Sziklai dan Teknik Stabilisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa loop umpan balik lokal $Q_1$-$Q_2$ di dalam Sziklai rawan berosilasi pada frekuensi MHz dan cara meredamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan resistor seri basis (base stopper), resistor shunt $R_2$, dan kapasitor kompensasi kecil (Miller cap) untuk menstabilkan Sziklai.</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa internal pada $Q_2$ (yang biasanya PNP lebih lambat) membentuk pergeseran fasa total mendekati $180^\circ$ di dalam loop lokal; peran kapasitor kecil $10\text{--}100\text{ pF}$ antara basis dan kolektor $Q_1$ untuk memperlambat loop secara aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor kompensasi tipikal $C_c = 10\text{--}100\text{ pF}$; resistor *base stopper* $R_g = 47\text{--}470\ \Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasang resistor shunt $R_2$ antara $B_2$-$E_2$ untuk mencegah bocor dan mempercepat pelepasan muatan $Q_2$. 2) Bila muncul *ringing* atau osilasi MHz di osiloskop, tambahkan kapasitor $C_c = 22\text{ pF}$ antara $B_1$ dan $C_1$ serta resistor seri basis $100\ \Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada eksperimen breadboard Sziklai (2N3904 + 2N3906), kabel jumper panjang menambah induktansi parasitik yang memicu osilasi sinus di $15\text{ MHz}$. Memasang resistor $100\ \Omega$ sedekat mungkin ke kaki basis $Q_1$ dan $C_c = 33\text{ pF}$ dari basis ke kolektor $Q_1$ langsung melenyapkan osilasi tersebut. Latihan: Gambarkan titik pemasangan $R_2$, $R_g$, dan $C_c$ pada skema Sziklai.</p>
  <h4>Batas Cakupan</h4><p>Teori margin fasa dan kestabilan Bode penuh dibahas di Buku 13. Sumber: Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas praktis ke tata letak laboratorium di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membangun pasangan Sziklai daya tanpa resistor $R_2$ atau tanpa jalur PCB pendek, lalu mengira gelombang AC besar di osiloskop berasal dari sumber sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Perancangan Penguat CE dan Follower Berbasis Sziklai</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan numerik satu rangkaian lengkap emitter follower Sziklai dengan arus kerja $100\text{ mA}$ dan resistor shunt optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $R_{\text{shunt}}$, $I_{C1}$, dan $R_{in}$ pada penguat Sziklai.</p>
  <h4>Poin bahasan</h4><p>Penentuan arus quiescent $Q_1$ agar selalu berada di daerah kerja aktif linier ($\text{mis. } I_{C1} \ge 1\text{ mA}$) melalui pemilihan $R_{\text{shunt}}$ di sambungan $B_2$-$E_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{shunt}} = \frac{V_{BE2}}{R_{\text{shunt}}}$ (A); $I_{C1} = I_{\text{shunt}} + \frac{I_{C2}}{\beta_2}$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih $R_{\text{shunt}}$ sehingga $I_{\text{shunt}} \approx 2\text{--}10\text{ mA}$ saat beban aktif (untuk $V_{BE2} = 0{,}65\text{ V}$, $R_{\text{shunt}} = 100\text{--}330\ \Omega$). 2) Pastikan $Q_1$ sanggup menanggung $I_{C1}$ dan disipasi daya $P_{D1} = I_{C1} V_{CE1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buffer Sziklai memacu beban $I_{C2} = 100\text{ mA}$ dengan $Q_1 = \text{2N3904}$ dan $Q_2 = \text{2N3906}$ ($\beta_2 = 100$). Pilih $R_{\text{shunt}} = 220\ \Omega$ di $B_2$-$E_2$. Saat $V_{BE2} = 0{,}65\text{ V}$, arus shunt adalah $I_{\text{shunt}} = 0{,}65/220 = 2{,}95\text{ mA}$, sehingga $I_{C1} = 2{,}95 + 1{,}0 = 3{,}95\text{ mA}$ (titik kerja 2N3904 yang sangat prima dengan $f_T$ tinggi!). Latihan: Hitung daya maksimum di $Q_1$ bila catu daya $12\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan pasangan sinyal kecil; untuk beban $> 500\text{ mA}$ ganti $Q_2$ ke PNP daya seperti BD140 atau TIP42. Sumber: Sedra et al. (2020), Bab 12; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin perancangan Bab 13 ke topologi komplementer Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $R_{\text{shunt}}$ terlalu kecil (mis. $10\ \Omega$) sehingga memaksa $Q_1$ menanggung arus $65\text{ mA}$ dan terbakar panas.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Crossover dan Implikasi pada Aplikasi Sinyal Bolak-Balik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa impedansi keluaran dan karakteristik distorsi Sziklai tetap bersih pada ayunan sinyal besar namun memerlukan bias Kelas AB untuk dua polaritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keunggulan linieritas Sziklai pada mode Kelas A dibanding batas operasinya ketika menangani dua arah arus AC.</p>
  <h4>Poin bahasan</h4><p>Pengurangan variasi $V_{BE}$ terhadap arus pada Sziklai karena arus $Q_1$ relatif stabil; hubungan ke penguat dorong-tarik (push-pull) Darlington vs Sziklai di buku penguat daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan polaritas tunggal: arus AC puncak negatif tidak boleh melampaui arus diam $I_{CQ}$ pada penguat Kelas A.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $I_{CQ} \ge V_{o,p}/R_L$ untuk operasi murni Kelas A tanpa *clipping*. 2) Untuk efisiensi tinggi dengan dua arah arus ($> 1\text{ W}$), transisikan desain ke Kelas AB (Buku 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buffer Sziklai Kelas A dengan beban $R_L = 100\ \Omega$ yang ingin mengayun $\pm 5\text{ V}$ wajib memiliki arus diam $I_{CQ} \ge 5/100 = 50\text{ mA}$. Bila $I_{CQ} = 20\text{ mA}$, ayunan negatif akan terpotong rata di $-2\text{ V}$. Latihan: Hitung efisiensi daya teoritis maksimum rangkaian Kelas A di atas.</p>
  <h4>Batas Cakupan</h4><p>Transisi menuju penguat daya Kelas A, B, AB, dan D adalah fokus penuh Buku 11. Sumber: Sedra et al. (2020), Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan memberi jembatan alami menuju Buku 11 sekaligus arsitektur multitingkat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan emitter follower satu transistor/Sziklai tanpa arus diam memadai dan bingung mengapa separuh gelombang sinus bawah tampak terpotong datar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Topologi Penguat Kaskoda (Cascode) dan Kaskade Multitingkat CE-CE/CE-CC</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan beberapa tingkat transistor untuk mengatasi keterbatasan satu tingkat — mematahkan Efek Miller via Kaskoda dan mencocokkan impedansi via kaskade CE-CE serta CE-CC.</p>
  <details>
  <summary><h3>A. Arsitektur Kaskoda (CE-CB) dan Eliminasi Efek Miller</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana menempatkan tahap Common-Base $Q_2$ tepat di atas kolektor Common-Emitter $Q_1$ mempertahankan penguatan tinggi sekaligus menghancurkan Efek Miller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan tahap $Q_1$, kapasitansi Miller tereduksi, dan lonjakan bandwidth $f_H$ pada penguat Kaskoda.</p>
  <h4>Poin bahasan</h4><p>Impedansi masukan $Q_2$ sangat rendah ($r_{e2}$) sehingga penguatan tegangan di kolektor $Q_1$ hanya $A_{v1} = -g_{m1} r_{e2} \approx -1$; akibatnya $C_{M1} = C_{\mu 1}(1 + 1) = 2 C_{\mu 1}$ (bukan ratusan pF!); penguatan penuh diperoleh di kolektor $Q_2$ tanpa Efek Miller.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{v1} \approx -1$; $C_{M1} = 2 C_{\mu 1}$ (pF); penguatan total $A_v \approx -g_{m1} (R_C \parallel R_L)$; impedansi keluaran $R_{out} \approx R_C \parallel [\beta_2 r_{o2}]$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bias $Q_1$ dan $Q_2$ pada arus seri yang sama $I_C$. 2) Pastikan basis $Q_2$ ter-bypass sempurna ke AC ground dengan kapasitor $C_{B2}$. 3) Hitung $f_H$ dengan OCTC: cek kutub basis $Q_1$ (tanpa Miller besar) dan kutub keluaran $Q_2$ ($R_C' C_\mu$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan data CE 2N3904 Bab 10.C ($I_C = 10\text{ mA}$, $g_m = 387\text{ mS}$, $C_\pi = 201\text{ pF}$, $C_\mu = 4{,}0\text{ pF}$, $R_L' = 500\ \Omega$, $R_{\pi,0} = 341\ \Omega$). Pada CE tunggal, $C_M = 778\text{ pF}$ dan $f_H = 474\text{ kHz}$. Pada <strong>Kaskoda</strong>, $A_{v1} = -1$, sehingga $C_{M1} = 8\text{ pF}$ saja! Konstanta waktu masukan $\tau_{\text{in}} = 341(201 + 8) = 71{,}3\text{ ns}$, keluaran $\tau_{\text{out}} = 500(4{,}0) = 2{,}0\text{ ns}$, menghasilkan $f_H \approx 2{,}17\text{ MHz}$ — <strong>$4{,}6\times$ lebih lebar</strong> dengan penguatan midband tetap $-193{,}5\text{ V/V}$! Latihan: Hitung $f_H$ Kaskoda bila $R_S$ juga diturunkan menjadi $50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Kaskoda terpadu pada teknologi RF CMOS/SiGe untuk frekuensi GHz dibahas di Buku 16. Sumber: Sedra et al. (2020), Bab 10; Razavi (2014), Bab 9 &amp; 11.</p>
  <h4>Keterkaitan</h4><p>Solusi langsung dari masalah penyempitan bandwidth Miller di Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang kapasitor bypass $C_{B2}$ pada basis $Q_2$, menyebabkan $Q_2$ tidak berfungsi sebagai CB dan menghancurkan isolasi Kaskoda.</p>
  </details>
  <details>
  <summary><h3>B. Perancangan Bias Kaskoda dan Alokasi Ruang Ayunan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tiga level tegangan DC ($V_E$, $V_{B2}$, dan $V_C$) pada catu daya tunggal agar baik $Q_1$ maupun $Q_2$ tetap aktif penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pembagi tegangan tiga resistor ($R_1, R_2, R_3$) untuk membiaskan Kaskoda secara stabil.</p>
  <h4>Poin bahasan</h4><p>Distribusi ruang *headroom* vertikal: dua transistor bertumpuk membutuhkan minimal $V_{CE1} + V_{CE2} + V_E$; pemilihan $V_{CE1} \approx 2\text{--}3\text{ V}$ agar jauh dari saturasi tanpa memakan ayunan keluaran $Q_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{B2} = V_E + V_{CE1} + V_{BE2}$ (V); $V_{C2,\text{opt}} = \frac{V_{CC} + V_{B2} - V_{BE2}}{2}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $I_C$ dan $V_E \approx 1\text{--}2\text{ V}$. 2) Tetapkan $V_{CE1} = 2\text{ V}$ sehingga $V_{C1} = V_E + 2\text{ V}$ dan $V_{B2} = V_{C1} + 0{,}7\text{ V}$. 3) Pusatkan $V_{C2}$ di tengah rentang $[V_{C1} + 0{,}5\text{ V}, V_{CC}]$ untuk ayunan simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $V_{CC} = 15\text{ V}$, $I_C = 2\text{ mA}$: pilih $V_E = 1{,}5\text{ V}$ ($R_E = 750\ \Omega$), $V_{CE1} = 2{,}5\text{ V} \implies V_{C1} = 4{,}0\text{ V}$ dan $V_{B2} = 4{,}7\text{ V}$. Ruang sisa $Q_2$ adalah $4{,}0\text{ V}$ sampai $15\text{ V}$, maka pilih $V_{C2} = 9{,}5\text{ V}$ ($R_C = 5{,}5/2\text{ mA} = 2{,}75\text{ k}\Omega$, pakai $2{,}7\text{ k}\Omega$). Pembagi $R_1:R_2:R_3$ pada arus $0{,}2\text{ mA}$: $V_{B1} = 2{,}2\text{ V} \implies R_3 = 11\text{ k}\Omega$, $R_2 = (4{,}7-2{,}2)/0{,}2\text{ mA} = 12{,}5\text{ k}\Omega$, $R_1 = (15-4{,}7)/0{,}2\text{ mA} = 51{,}5\text{ k}\Omega$. Latihan: Hitung ayunan puncak-ke-puncak maksimum pada $V_{C2}$ sebelum $Q_2$ masuk saturasi.</p>
  <h4>Batas Cakupan</h4><p>Untuk catu daya sangat rendah (di bawah $3{,}3\text{ V}$), digunakan folded cascode yang dibahas di literatur IC analog lanjutan. Sumber: Gray, Hurst, Lewis, &amp; Meyer (2009), Bab 3; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin bias Bab 4 ke tumpukan dua transistor Kaskoda.</p>
  <h4>Kesalahan umum</h4><p>Memasang $V_{B2}$ terlalu tinggi (mis. $10\text{ V}$ pada $V_{CC} = 15\text{ V}$), sehingga menyempitkan ayunan tegangan keluaran $V_{C2}$ secara drastis.</p>
  </details>
  <details>
  <summary><h3>C. Kaskade Dua Tingkat CE-CE: Interstage Loading dan Penguatan Total</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek pembebanan antar-tingkat ketika kolektor CE pertama memacu masukan CE kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan total $A_{v,\text{tot}} = A_{v1} \times A_{v2}$ secara eksak dengan memperhitungkan $R_{in2}$ sebagai beban AC tahap 1.</p>
  <h4>Poin bahasan</h4><p>Kesalahan klasik mengalikan penguatan *unloaded* masing-masing tahap; keharusan memasukkan $R_{in2} = R_{1b} \parallel R_{2b} \parallel r_{\pi 2}$ paralel dengan $R_{C1}$; strategi *staggered current* ($I_{C1} < I_{C2}$) agar $r_{\pi 1}$ dan $r_{\pi 2}$ seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{v,\text{tot}} = \left(\frac{R_{in1}}{R_S + R_{in1}}\right) \cdot A_{v1,\text{loaded}} \cdot A_{v2,\text{loaded}}$; $R_{C1,\text{ac}} = R_{C1} \parallel R_{in2}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung mundur dari <strong>beban akhir ke sumber</strong>: mulai dari $A_{v2}$ dengan beban $R_L$, lalu hitung $R_{in2}$. 2) Hitung $A_{v1}$ dengan beban $R_{C1} \parallel R_{in2}$. 3) Hitung faktor pembagi sumber $R_{in1}/(R_S + R_{in1})$ dan kalikan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua tahap CE identik ($R_C = 4{,}7\text{ k}\Omega$, $r_\pi = 2{,}5\text{ k}\Omega$, $R_1 \parallel R_2 = 10\text{ k}\Omega$, $g_m = 40\text{ mS}$) disusun kaskade menuju $R_L = 10\text{ k}\Omega$. Impedansi masukan tahap 2 adalah $R_{in2} = 10 \parallel 2{,}5 = 2{,}0\text{ k}\Omega$. Maka $A_{v2} = -0{,}04(4{,}7 \parallel 10) = -128\text{ V/V}$, sedangkan beban tahap 1 jatuh menjadi $R_{C1,\text{ac}} = 4{,}7 \parallel 2{,}0 = 1{,}40\text{ k}\Omega$, memberi $A_{v1} = -0{,}04(1{,}40) = -56\text{ V/V}$ (bukan $-188$!). Penguatan total $+7.168\text{ V/V}$ ($77{,}1\text{ dB}$). Latihan: Hitung penguatan baru jika tahap 2 memakai degenerasi emitor $R_E = 100\ \Omega$ sehingga $R_{in2}$ melonjak naik.</p>
  <h4>Batas Cakupan</h4><p>Kopling antar-tingkat AC dengan kapasitor; kaskade DC-coupled (direct-coupled) dipelajari sebagai variasi khusus di Bab 15.D. Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan beban AC Bab 6 pada dua tingkat sekaligus.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan penguatan tanpa beban ($-188 \times -188 = 35.344$) dan terkejut saat pengukuran nyata hanya menghasilkan sekitar $7.000$.</p>
  </details>
  <details>
  <summary><h3>D. Kaskade CE-CC (Penguat + Buffer) dan CC-CE (Input Buffer + Penguat)</h3></summary>
  <p><strong>Catatan:</strong> Merancang arsitektur hibrida ideal yang menyatukan penguatan tegangan tinggi dari CE dengan impedansi tinggi/rendah dari CC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan menambahkan CC di belakang (CE-CC) untuk memacu beban berat atau di depan (CC-CE) untuk melindungi sumber lemah &amp; memperlebar bandwidth.</p>
  <h4>Poin bahasan</h4><p>CE-CC memisahkan CE dari beban $R_L$ kecil (menjaga $A_v$ tetap besar dan menurunkan $R_{out}$); CC-CE menurunkan $R_S$ yang dilihat oleh CE sehingga secara otomatis <strong>melipatgandakan bandwidth $f_H$</strong> (Subbab 10.D).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada CE-CC: $R_{C1,\text{ac}} = R_{C1} \parallel [(\beta_2 + 1)(r_{e2} + R_E')]$; pada CC-CE: $R_{S,\text{eff}} = R_{out,\text{CC}} \approx r_{e1} + R_S'/(\beta_1+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi kendala dominan: beban $R_L$ kecil $\to$ tambah CC di belakang; sumber $R_S$ besar atau $f_H$ sempit $\to$ tambah CC di depan. 2) Gunakan metode hitung mundur untuk menghitung $A_{v,\text{tot}}$, $R_{in}$, dan $R_{out}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ambil tahap CE dari Bab 10.C ($R_C = 500\ \Omega$, $|A_v| = 193{,}5$, $f_H = 474\text{ kHz}$ dengan $R_S = 1\text{ k}\Omega$). Dengan menambahkan CC di depan ($I_{E1} = 5\text{ mA}$, $r_{e1} = 5{,}17\ \Omega$, $\beta = 200$), resistansi sumber efektif bagi CE turun dari $1000\ \Omega$ menjadi $5{,}17 + 1000/201 = 10{,}1\ \Omega$! Bandwidth $f_H$ melonjak hingga kisaran $> 4\text{ MHz}$! Latihan: Hitung $R_{out}$ dan $A_v$ jika tahap CE ($R_C = 4{,}7\text{ k}\Omega$) dipasangi CC di belakang menuju beban speaker/headphone $R_L = 100\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Analisis stabilitas global saat kaskade ditutup dengan umpan balik negatif dibahas tuntas di Buku 13. Sumber: Sedra et al. (2020), Bab 7 &amp; 10; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keunggulan CE (Bab 7–10) dan CC (Bab 11) menjadi satu rantai penguat realistis.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan dua tahap CE-CE ketika yang sebenarnya dibutuhkan untuk memacu beban $50\ \Omega$ adalah satu CE ditambah satu CC.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Bandwidth Total Kaskade dan Pengaruh Kutub Berinteraksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung aproksimasi frekuensi $-3\text{ dB}$ bawah dan atas pada penguat yang tersusun atas beberapa tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai formula aproksimasi akar kuadrat jumlah kuadrat (RMS) untuk $f_H$ kaskade dan dominasi kutub tertinggi untuk $f_L$.</p>
  <h4>Poin bahasan</h4><p>Penyempitan lebar pita akibat kaskade dua tingkat identik ($f_{H,\text{tot}} = f_H \sqrt{2^{1/n} - 1} \approx 0{,}64 f_H$ untuk $n=2$); perbedaan kutub bawah dominan vs metode OCTC menyeluruh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ kutub atas identik: $f_{H,\text{tot}} = f_H \sqrt{2^{1/n} - 1}$; untuk kutub berbeda terpisah jauh: $\frac{1}{f_{H,\text{tot}}} \approx \sqrt{\sum \frac{1}{f_{Hi}^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f_{Hi}$ setiap tahap dengan OCTC. 2) Gunakan rumus RMS $\frac{1}{f_{H,\text{tot}}} \approx \sqrt{f_{H1}^{-2} + f_{H2}^{-2}}$. 3) Untuk $f_L$, hitung $f_{L,\text{tot}} \approx \sqrt{\sum f_{Li}^2}$ (estimasi konservatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua tahap CE identik dengan $f_{H1} = f_{H2} = 1{,}0\text{ MHz}$ dikaskadekan. Frekuensi $-3\text{ dB}$ total menyempit menjadi $f_{H,\text{tot}} = 1{,}0 \times \sqrt{\sqrt{2} - 1} = 0{,}644\text{ MHz}$ ($644\text{ kHz}$). Untuk kutub bawah $f_{L1} = 20\text{ Hz}$ dan $f_{L2} = 20\text{ Hz}$, diperoleh $f_{L,\text{tot}} \approx 28{,}3\text{ Hz}$. Latihan: Hitung $f_{H,\text{tot}}$ jika sebuah CE ($f_H = 500\text{ kHz}$) dikaskadekan dengan sebuah CC ($f_H = 12\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis *root locus* maupun *pole splitting* umpan balik global (Buku 13). Sumber: Sedra et al. (2020), Bab 10; Gray et al. (2009), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menyiapkan transisi menuju beban aktif (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa lebar pita total dua tahap identik tetap sama dengan lebar pita satu tahap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Sumber Arus Aktif dan Beban Aktif pada Penguat Common-Emitter</h2></summary>
<p><strong>Catatan:</strong> Mengganti resistor kolektor pasif $R_C$ dengan beban aktif cermin arus (current mirror) untuk memperoleh penguatan tegangan raksasa tanpa catu daya tinggi.</p>
  <details>
  <summary><h3>A. Keterbatasan Resistor Beban Pasif $R_C$ pada Penguatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis mengapa penguatan intrinsik $A_v = g_m R_C$ terkekang oleh tegangan jatuh DC $I_C R_C$ pada catu daya terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas penguatan teoritis penguat CE berbeban resistor pasif ($g_m V_{RC} = V_{RC}/V_T$).</p>
  <h4>Poin bahasan</h4><p>Bukti klasik: $|A_v| = g_m R_C = \frac{I_C R_C}{V_T} = \frac{V_{RC}}{25{,}85\text{ mV}}$; pada $V_{CC} = 5\text{ V}$, bahkan jika $V_{RC} = 2{,}5\text{ V}$, $|A_v|$ mentok di $\approx 97\text{ V/V}$! Solusi: memisahkan impedansi AC ($r_{o2}$ besar) dari jatuh tegangan DC ($V_{CE,\text{sat}}$ kecil).</p>
  <h4>Definisi &amp; notasi</h4><p>$|A_{v,\max,\text{pasif}}| = \frac{V_{RC}}{V_T}$ (V/V); penguatan intrinsik BJT $A_0 = g_m r_o = \frac{V_A}{V_T}$ (V/V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung batas pasif $V_{RC}/V_T$. 2) Hitung batas intrinsik transistor $V_A/V_T$ (mis. $V_A = 100\text{ V} \implies A_0 \approx 3.870\text{ V/V}$!). 3) Bandingkan celah penguatan $40\times$ yang dapat dibuka oleh beban aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada catu daya $V_{CC} = 3{,}3\text{ V}$ dengan alokasi $V_{RC} = 1{,}3\text{ V}$, penguat CE berbeban resistor hanya bisa mencapai $|A_v| = 1{,}3 / 0{,}02585 = 50{,}3\text{ V/V}$. Bila $R_C$ diganti beban aktif PNP dengan $V_A = 50\text{ V}$, penguatan naik mendekati $|A_v| = g_m (r_{o1} \parallel r_{o2}) \approx 1.290\text{ V/V}$! Latihan: Hitung penguatan pasif maksimum untuk $V_{CC} = 12\text{ V}$ jika $V_{RC} = 5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Dasar perancangan tahap penguatan dalam IC analog (seperti internal LM741 di Buku 09). Sumber: Sedra et al. (2020), Bab 8; Razavi (2014), Bab 9.</p>
  <h4>Keterkaitan</h4><p>Meneruskan efek Early Bab 1.B dan keterbatasan penguatan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menaikkan penguatan CE pasif dengan terus memperbesar $R_C$ tanpa sadar hal itu ikut memaksa $I_C$ turun sehingga $g_m R_C$ tetap mentok.</p>
  </details>
  <details>
  <summary><h3>B. Cermin Arus BJT Dasar (Simple Current Mirror) dan Galat Arus Basis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua BJT berpasangan identik yang menduplikasi arus referensi $I_{REF}$ menjadi arus keluaran konstan $I_O$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $I_O$, galat akibat $\beta$ terhingga, dan tegangan kepatuhan minimum $V_{O,\min}$ pada cermin arus dasar.</p>
  <h4>Poin bahasan</h4><p>Syarat *matching* suhu &amp; geometri dua transistor (sangat baik di IC, perlu pasangan terikat di diskret); efek pengalihan arus basis $2 I_B$; rumus galat rasio arus $I_O / I_{REF} = \frac{1}{1 + 2/\beta}$; efek Early yang menambah kemiringan kurva $I_O(V_O)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{REF} = \frac{V_{CC} - V_{BE}}{R_{REF}}$ (A); $I_O = \frac{I_{REF}}{1 + 2/\beta}$ (A); $R_{out} = r_{o2}$ ($\Omega$); $V_{O,\min} = V_{CE(\text{sat})} \approx 0{,}2\text{ V}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $I_{REF}$ lewat resistor $R_{REF}$. 2) Hitung galat $\beta$: $\epsilon = \frac{2}{\beta + 2}$. 3) Pastikan $V_{CE2} \ge 0{,}3\text{ V}$ agar $Q_2$ tetap berfungsi sebagai sumber arus berimpedansi tinggi $r_{o2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cermin arus memakai pasangan 2N3904 ($\beta = 100$ min, $V_A = 100\text{ V}$) dengan $I_{REF} = 1\text{ mA}$ pada $V_{CC} = 10\text{ V}$. Maka $R_{REF} = (10 - 0{,}7)/1\text{ mA} = 9{,}3\text{ k}\Omega$. Arus keluaran menjadi $I_O = 1 / (1 + 2/100) = 0{,}980\text{ mA}$ (galat $-2\%$) dengan resistansi keluaran $r_{o2} = 100/0{,}98\text{ mA} = 102\text{ k}\Omega$. Latihan: Hitung galat arus jika digunakan transistor ber-$\beta = 20$ (seperti transistor daya tertentu).</p>
  <h4>Batas Cakupan</h4><p>Pada perakitan diskret tanpa IC matched array, selalu tambahkan resistor degenerasi emitor kecil ($100\ \Omega\text{--}1\text{ k}\Omega$) di kedua emitor untuk menekan ketidakcocokan $V_{BE}$! Sumber: Sedra et al. (2020), Bab 8; Gray et al. (2009), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Blok penyusun utama beban aktif CE (Subbab 16.D) dan sumber arus ekor (tail current).</p>
  <h4>Kesalahan umum</h4><p>Merakit cermin arus diskret dari dua transistor acak tanpa resistor degenerasi emitor, lalu mengalami ketidakseimbangan arus akibat selisih $V_{BE}$ dan suhu.</p>
  </details>
  <details>
  <summary><h3>C. Sumber Arus Widlar dan Wilson untuk Impedansi Sangat Tinggi &amp; Arus Mikro</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari modifikasi cermin arus untuk membangkitkan arus $\mu\text{A}$ tanpa resistor megaohm (Widlar) atau menaikkan $R_{out}$ hingga puluhan megaohm (Wilson).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistor $R_E$ sumber arus Widlar dan memahami lonjakan impedansi $R_{out} \approx \frac{\beta r_o}{2}$ pada sumber arus Wilson.</p>
  <h4>Poin bahasan</h4><p>Persamaan transendental Widlar: $I_O R_E = V_T \ln(I_{REF}/I_O)$; keunggulan 3 transistor Wilson yang menurunkan galat $\beta$ menjadi orde $2/\beta^2$ sekaligus menaikkan resistansi keluaran sebesar faktor $\beta/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Widlar: $I_O R_E = V_T \ln\left(\frac{I_{REF}}{I_O}\right)$, $R_{out} = r_{o2}(1 + g_{m2} R_E')$; Wilson: $R_{out} \approx \frac{\beta r_o}{2}$, $I_O/I_{REF} \approx \frac{1}{1 + 2/\beta^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada Widlar: pilih $I_{REF}$ wajar (mis. $1\text{ mA}$) dan target $I_O$ kecil (mis. $10\ \mu\text{A}$), lalu hitung $R_E = \frac{V_T}{I_O} \ln(I_{REF}/I_O)$. 2) Pada Wilson: gunakan ketika butuh $R_{out}$ setara puluhan MΩ dan *compliance voltage* minimal $V_{BE} + V_{CE(\text{sat})} \approx 1\text{ V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber arus Widlar menghasilkan $I_O = 10\ \mu\text{A}$ dari $I_{REF} = 1\text{ mA}$. Maka $R_E = \frac{0{,}02585}{10^{-5}} \ln(100) = 2585 \times 4{,}605 = 11{,}9\text{ k}\Omega$ (bandingkan resistor biasa $1\text{ M}\Omega$!). Untuk Wilson pada $I_O = 1\text{ mA}$ ($r_o = 100\text{ k}\Omega, \beta = 100$), impedansi keluaran melonjak ke $R_{out} \approx 50 \times 100\text{ k}\Omega = 5{,}0\text{ M}\Omega$! Latihan: Hitung galat $\beta$ Wilson dibanding cermin arus dasar pada $\beta = 50$.</p>
  <h4>Batas Cakupan</h4><p>Varian cermin arus MOS/CMOS modern dibahas pada buku mikroelektronika IC terpadu. Sumber: Gray et al. (2009), Bab 4; Sedra et al. (2020), Bab 8.</p>
  <h4>Keterkaitan</h4><p>Meneruskan konsep cermin arus dasar (16.B) menuju kinerja presisi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan kepatuhan minimum (compliance) sumber arus Wilson sama rendahnya dengan cermin arus dasar ($0{,}2\text{ V}$), padahal Wilson butuh sekitar $0{,}9\text{--}1{,}0\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>D. Penguat Common-Emitter dengan Beban Aktif (Active-Loaded CE)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan penguat CE NPN ($Q_1$) dengan sumber arus beban aktif PNP ($Q_2$) untuk memaksimalkan penguatan satu tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penguatan tegangan $A_v = -g_{m1}(r_{o1} \parallel r_{o2})$ dan memetakan pengaruh pemuatan beban luar $R_L$.</p>
  <h4>Poin bahasan</h4><p>Penguatan lingkar terbuka masif ($> 60\text{ dB}$ dalam satu tingkat!); kerapuhan terhadap beban luar $R_L$ kecil (keharusan memasang buffer CC/Emitter Follower setelah tahap active-loaded CE); kepekaan titik kerja DC terhadap selisih $I_{C1}$ dan $I_{C2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_v = -g_{m1} (r_{o1} \parallel r_{o2} \parallel R_L)$ (V/V); pada $R_L \to \infty$: $A_{v0} = -\frac{V_{A1} \parallel V_{A2}}{V_T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $r_{o1} = V_{A1}/I_C$ dan $r_{o2} = V_{A2}/I_C$. 2) Hitung $A_v = -g_{m1} (r_{o1} \parallel r_{o2} \parallel R_L)$. 3) Gunakan <strong>umpan balik DC</strong> (resistor besar/op-amp servo) agar kolektor $Q_1$ tetap berada di tengah rel catu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Active-loaded CE bekerja pada $I_C = 0{,}5\text{ mA}$ ($g_{m1} = 19{,}3\text{ mS}$) dengan $V_{A1} = 100\text{ V}$ ($r_{o1} = 200\text{ k}\Omega$) dan PNP $V_{A2} = 50\text{ V}$ ($r_{o2} = 100\text{ k}\Omega$). Tanpa beban luar, $R_{\text{tot}} = 66{,}7\text{ k}\Omega$, sehingga $|A_v| = 19{,}3\text{ mS} \times 66{,}7\text{ k}\Omega = 1.287\text{ V/V}$ ($62{,}2\text{ dB}$!). Namun bila $R_L = 10\text{ k}\Omega$ disambungkan langsung, $R_{\text{tot}}$ jatuh ke $8{,}70\text{ k}\Omega$ dan penguatan terjun ke $168\text{ V/V}$! Latihan: Hitung penguatan bila keluaran dipisahkan oleh Emitter Follower dengan $R_{in,\text{CC}} = 500\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Arsitektur lengkap penguat internal LM741 yang memakai active-loaded CE diulas di Buku 09. Sumber: Razavi (2014), Bab 9; Sedra et al. (2020), Bab 8.</p>
  <h4>Keterkaitan</h4><p>Puncak dari evolusi penguat CE satu tingkat sejak Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Merangkai beban aktif *tanpa* umpan balik DC sehingga sedikit perbedaan arus $1\ \mu\text{A}$ langsung menempelkan tegangan kolektor ke rel $+V_{CC}$ atau ground.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Beban Aktif terhadap Efek Miller dan Kebutuhan Isolasi Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi frekuensi tinggi dari lonjakan penguatan $1000\times$ yang langsung melipatgandakan kapasitansi Miller $C_M$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $f_H$ pada CE berbeban aktif dan menjelaskan alasan Kaskoda + beban aktif selalu berpasangan di dalam IC.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi $C_M = C_\mu (1 + 1287) \approx 5\text{ nF}$ hanya dari $C_\mu = 4\text{ pF}$!; kombinasi kutub keluaran besar ($r_{o1} \parallel r_{o2}$) dengan $C_\mu$ menciptakan dua kutub frekuensi rendah; kebutuhan CC output buffer.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_M = C_\mu (1 + |A_v|)$; kutub keluaran $f_{\text{out}} = \frac{1}{2\pi (r_{o1} \parallel r_{o2}) (C_{\mu 1} + C_{\mu 2} + C_L)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $f_{\text{out}}$ pada node impedansi tinggi ($r_{o1} \parallel r_{o2}$). 2) Untuk memperlebar pita atau menstabilkan, gunakan Kaskoda atau kompensasi Miller seperti pada Buku 09/13.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rangkaian Subbab 16.D ($R_{\text{tot}} = 66{,}7\text{ k}\Omega$), jika kapasitansi total node keluaran $C_{\text{tot}} = 10\text{ pF}$, kutub keluaran jatuh ke $f_{\text{out}} = 1 / [2\pi(66700)(10\text{ pF})] = 239\text{ kHz}$. Sementara itu dengan $R_S = 1\text{ k}\Omega$ dan $C_M = 4\text{ pF}(1288) = 5{,}15\text{ nF}$, kutub masukan tercekik hingga $f_{\text{in}} = 30{,}9\text{ kHz}$! Latihan: Hitung peningkatan $f_{\text{in}}$ jika $R_S$ ditekan ke $50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Menjembatani pembahasan kompensasi Miller op-amp (Buku 09 &amp; 13). Sumber: Gray et al. (2009), Bab 7; Razavi (2014), Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengingatkan kembali trade-off penguatan vs lebar pita (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan penguat berbeban aktif $62\text{ dB}$ memiliki bandwidth MHz tanpa Kaskoda atau buffer impedansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Distorsi Non-Linear, Ayunan Sinyal Maksimum (Maximum Symmetrical Swing), dan Kliping</h2></summary>
<p><strong>Catatan:</strong> Mengkaji batas linieritas amplitudo besar pada penguat Common-Emitter: pemotongan puncak (clipping), garis beban AC vs DC, serta distorsi harmonik akibat kurva eksponensial $I_C(V_{BE})$.</p>
  <details>
  <summary><h3>A. Garis Beban AC dan Perancangan Titik Q untuk Ayunan Simetris Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi optimal titik kerja $I_{CQ}$ agar kedua puncak gelombang keluaran (positif dan negatif) terpotong bersamaan pada amplitudo tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik Q optimum ($I_{CQ,\text{opt}}, V_{CEQ,\text{opt}}$) menggunakan perpotongan garis beban DC dan AC.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kemiringan garis beban DC ($-1/(R_C+R_E)$) dan garis beban AC ($-1/(R_{C,\text{ac}}+R_{E,\text{ac}})$); kondisi batas *cutoff* ($I_C = 0$) vs batas *saturation* ($V_{CE} = V_{CE(\text{sat})}$); bukti formula optimum $I_{CQ} = \frac{V_{CC} - V_{CE(\text{sat})}}{R_{DC} + R_{AC}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{DC} = R_C + R_E$ ($\Omega$); $R_{AC} = (R_C \parallel R_L) + R_{E,\text{unbyp}}$ ($\Omega$); $I_{CQ,\text{opt}} = \frac{V_{CC} - V_{CE(\text{sat})}}{R_{DC} + R_{AC}}$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $R_{DC}$ dan $R_{AC}$. 2) Hitung $I_{CQ,\text{opt}}$ memakai rumus titik tengah AC. 3) Hitung $V_{CEQ,\text{opt}} = I_{CQ,\text{opt}} \cdot R_{AC} + V_{CE(\text{sat})}$. 4) Ayunan puncak maksimum bebas kliping adalah $V_{o,p,\max} \approx I_{CQ,\text{opt}} (R_C \parallel R_L)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat CE memiliki $V_{CC} = 12\text{ V}$, $R_C = 2\text{ k}\Omega$, $R_E = 500\ \Omega$ (ter-bypass penuh), beban $R_L = 2\text{ k}\Omega$, dan $V_{CE(\text{sat})} = 0{,}2\text{ V}$. Maka $R_{DC} = 2500\ \Omega$ dan $R_{AC} = 2000 \parallel 2000 = 1000\ \Omega$. Titik Q optimum berada di $I_{CQ,\text{opt}} = (12 - 0{,}2) / (2500 + 1000) = 3{,}37\text{ mA}$ dan $V_{CEQ,\text{opt}} = 3{,}37\text{ mA}(1000) + 0{,}2 = 3{,}57\text{ V}$. Ayunan puncak maksimum adalah $\pm 3{,}37\text{ V}$ ($6{,}74\text{ V}_{pp}$). Latihan: Bandingkan ayunan maksimum bila desainer secara naif menaruh $V_{CEQ} = 6{,}0\text{ V}$ ($I_{CQ} = 2{,}4\text{ mA}$).</p>
  <h4>Batas Cakupan</h4><p>Pada penguat sinyal kecil mV, penempatan tepat di titik Q optimum bersifat opsional namun menjadi wajib pada tahap driver amplitudo besar. Sumber: Boylestad &amp; Nashelsky (2013), Bab 4 &amp; 5; Sedra et al. (2020), Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep garis beban Bab 2 dan 3 ke analisis batas ayunan AC.</p>
  <h4>Kesalahan umum</h4><p>Memposisikan $V_{CEQ} = V_{CC}/2$ saat ada beban luar $R_L$ kecil, menyebabkan bagian atas gelombang sinus (arah cutoff) langsung terpotong jauh sebelum bagian bawah mencapai saturasi.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Kliping Asimetris: Saturation Clipping vs Cutoff Clipping</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis letak kesalahan titik Q secara instan hanya dari melihat bagian mana dari gelombang keluaran yang rata di osiloskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi penyebab kliping bawah (saturasi) atau kliping atas (cutoff) serta menentukan arah koreksi resistor bias.</p>
  <h4>Poin bahasan</h4><p>Pada penguat CE membalik ($180^\circ$): puncak masukan positif mendorong transistor ke saturasi (memotong <strong>lembah bawah</strong> keluaran), puncak masukan negatif mendorong transistor ke cutoff (memotong <strong>puncak atas</strong> keluaran); distorsi *hard clipping* memunculkan harmonik ganjil berenergi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa ayunan menuju cutoff: $V_{p,\text{cut}} = I_{CQ} (R_C \parallel R_L)$ (V); sisa ayunan menuju saturasi: $V_{p,\text{sat}} = V_{CEQ} - V_{CE(\text{sat})}$ (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati keluaran di osiloskop. 2) Jika <strong>puncak atas</strong> datar: titik Q terlalu dekat ke cutoff ($I_{CQ}$ terlalu kecil $\to$ kecilkan $R_1$ / naikkan $V_B$). 3) Jika <strong>lembah bawah</strong> datar: titik Q terlalu dekat ke saturasi ($I_{CQ}$ terlalu besar $\to$ besarkan $R_1$ / turunkan $V_B$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari latihan Subbab 17.A ($V_{CC} = 12\text{ V}$, $R_C = R_L = 2\text{ k}\Omega$, $I_{CQ} = 2{,}4\text{ mA}$, $V_{CEQ} = 6{,}0\text{ V}$): sisa ayunan atas (cutoff) hanya $2{,}4\text{ mA} \times 1\text{ k}\Omega = 2{,}4\text{ V}$, sementara sisa ayunan bawah (saturasi) mencapai $5{,}8\text{ V}$! Ketika diberi sinyal keluar $\pm 3\text{ V}$, puncak atas akan terpotong rata di $+2{,}4\text{ V}$. Latihan: Tentukan berapa mA $I_{CQ}$ harus dinaikkan agar sisa ayunan keduanya simetris.</p>
  <h4>Batas Cakupan</h4><p>Efek overdrive dan *recovery time* penguat audio daya besar dibahas di Buku 11. Sumber: Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan sebagai teknik diagnostik utama di Bab 20 (Troubleshooting).</p>
  <h4>Kesalahan umum</h4><p>Menukar diagnosis kliping atas dan bawah pada penguat CE akibat lupa bahwa fasa keluaran terbalik $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Distorsi Eksponensial BJT ($v_{be} \ll V_T$) dan Harmonik Orde Kedua ($HD_2$)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi distorsi gelombang yang muncul bahkan *sebelum* terjadi kliping akibat kelengkungan alami karakteristik $e^{v_{be}/V_T}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi distorsi harmonik kedua ($HD_2$) menggunakan deret Taylor serta memverifikasi aturan praktis $v_{be,p} < 5\text{--}10\text{ mV}$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $i_c \approx g_m v_{be} + \frac{g_m}{2 V_T} v_{be}^2 + \dots$; munculnya pergeseran DC (*rectification*) dan komponen frekuensi ganda ($2\omega$); alasan penguat CE tanpa degenerasi $R_E$ mendistorsi sinyal masukan $> 10\text{ mV}_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>$HD_2 = \frac{V_{2}}{V_{1}} \approx \frac{v_{be,p}}{4 V_T}$ (rasio); untuk $v_{be,p} = 10\text{ mV}$, $HD_2 \approx \frac{10}{103{,}4} = 9{,}7\%$!</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung amplitudo sinyal murni pada sambungan B-E ($v_{be,p}$). 2) Hitung $HD_2 \approx v_{be,p} / (4 V_T)$ (dalam $\%$). 3) Jika $HD_2$ melampaui target desain (mis. $< 1\%$), terapkan degenerasi emitor $R_E$ (Subbab 17.D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar penguat CE murni (tanpa $R_E$) memiliki distorsi harmonik kedua $HD_2 \le 1\%$, tegangan puncak B-E harus dibatasi hingga $v_{be,p} \le 4(25{,}85\text{ mV})(0{,}01) = 1{,}03\text{ mV}_p$! Jika diberi masukan $20\text{ mV}_p$, $HD_2$ melonjak hingga $19{,}3\%$ (bentuk gelombang sinus tampak mencong/lonjong di sisi positif). Latihan: Hitung persentase $HD_2$ pada CE murni jika sinyal masuk $5\text{ mV}_p$.</p>
  <h4>Batas Cakupan</h4><p>Analisis intermodulasi (IM2/IM3, IIP3) untuk penerima radio dibahas khusus di Buku 16. Sumber: Sedra et al. (2020), Bab 7; Razavi (2014), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memberikan landasan matematis terhadap syarat sinyal kecil Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selama gelombang tidak mengalami kliping, keluaran penguat CE tanpa $R_E$ pasti sinus sempurna dengan $THD < 0{,}1\%$.</p>
  </details>
  <details>
  <summary><h3>D. Linierisasi Penguat CE dengan Degenerasi Emitor ($R_E$) dan Umpan Balik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan seberapa besar resistor emitor $R_E$ menekan $HD_2$ dengan membagi tegangan masukan di antara $r_e$ yang non-linier dan $R_E$ yang linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor perbaikan distorsi oleh $R_E$ untuk memenuhi batas $THD$ spesifik.</p>
  <h4>Poin bahasan</h4><p>Sinyal yang jatuh di $v_{be}$ diperkecil sebesar faktor $(1 + g_m R_E)$; akibatnya $HD_2$ turun sebesar faktor $(1 + g_m R_E)^2$! Trade-off antara penguatan yang turun dan linieritas yang melesat naik.</p>
  <h4>Definisi &amp; notasi</h4><p>$HD_{2,\text{deg}} \approx \frac{v_{in,p}}{4 V_T (1 + g_m R_E)^2}$ (rasio).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $HD_2$ awal tanpa degenerasi. 2) Tentukan nilai $R_E$ yang membuat $v_{be,p} = v_{in,p}/(1 + g_m R_E)$ cukup kecil. 3) Evaluasi ulang $HD_{2,\text{deg}}$ dan pastikan penguatan sisa $-R_C' / (r_e + R_E)$ masih memenuhi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sinyal masuk $v_{in,p} = 50\text{ mV}_p$ pada 2N3904 ($I_C = 2\text{ mA}$, $r_e = 12{,}9\ \Omega$, $g_m = 77{,}4\text{ mS}$). Tanpa $R_E$, $HD_2 \approx 48\%$ (parah!). Dengan memasang $R_E = 100\ \Omega$ tak ter-bypass ($g_m R_E = 7{,}74$, $1+g_m R_E = 8{,}74$), maka $v_{be,p}$ turun menjadi $5{,}7\text{ mV}$ dan $HD_{2,\text{deg}} = 48\% / 8{,}74^2 = 0{,}63\%$ (<strong>$76\times$ lebih bersih</strong>!). Latihan: Hitung nilai $R_E$ yang diperlukan untuk menekan $HD_2$ hingga $0{,}2\%$ pada sinyal masuk $50\text{ mV}_p$.</p>
  <h4>Batas Cakupan</h4><p>Analisis umpan balik negatif global dan pengaruhnya pada harmonik orde tinggi dibahas di Buku 13. Sumber: Sedra et al. (2020), Bab 7 &amp; 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manfaat degenerasi emitor Bab 8 (stabilitas $A_v$ dan kenaikan $R_{in}$).</p>
  <h4>Kesalahan umum</h4><p>Memasang bypass kapasitor penuh $C_E$ paralel dengan $R_E$ ketika membutuhkan linieritas tinggi pada sinyal $50\text{--}200\text{ mV}$, yang justru menghapus efek linierisasi AC tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Praktis THD dan Total Harmonic Distortion pada Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca spektrum FFT di osiloskop digital atau penganalisis spektrum untuk mengevaluasi THD penguat CE/Darlington.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\text{THD}$ dalam persen maupun desibel ($\text{dBc}$) dari amplitudo harmonik $V_2, V_3, V_4$.</p>
  <h4>Poin bahasan</h4><p>Definisi matematis $\text{THD} = \frac{\sqrt{V_2^2 + V_3^2 + V_4^2 + \dots}}{V_1} \times 100\%$; konversi level harmonik dBc ke persen; batas lantai *noise* FFT 8-bit osiloskop standar (~40–50 dB).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{THD}(\%) = 100 \times \sqrt{\sum_{k=2}^N 10^{\text{dBc}_k / 10}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Aktifkan mode FFT (window Hanning/Flat-top) pada osiloskop dengan gelombang sinus murni $1\text{ kHz}$. 2) Catat selisih puncak fundamental $f_0$ terhadap harmonik $2f_0, 3f_0$ dalam dB ($\text{dBc}$). 3) Hitung THD dengan rumus RMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil FFT penguat CE menunjukkan harmonik ke-2 di $-40\text{ dBc}$ ($1{,}0\%$), ke-3 di $-46\text{ dBc}$ ($0{,}5\%$), dan harmonik lain tenggelam di lantai derau. Maka $\text{THD} = \sqrt{1{,}0^2 + 0{,}5^2} = 1{,}12\%$. Latihan: Hitung THD total jika $HD_2 = -34\text{ dBc}$ dan $HD_3 = -50\text{ dBc}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengukuran THD+N audio ultra-rendah ($-120\text{ dBc}$). Sumber: Horowitz &amp; Hill (2015), Bab 2 &amp; 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori distorsi Bab 17 dengan prosedur uji laboratorium Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membaca puncak lantai noise FFT osiloskop 8-bit seolah itu adalah distorsi asli rangkaian yang sebenarnya lebih bersih dari kemampuan alat ukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Impedansi Masukan/Keluaran, Matching Daya, dan Pengaruh Resistansi Sumber/Beban</h2></summary>
<p><strong>Catatan:</strong> Mengkaji bagaimana penguat berinteraksi dengan dunia nyata melalui resistansi sumber $R_S$ dan beban $R_L$, membedakan *voltage bridging* vs *power matching*.</p>
  <details>
  <summary><h3>A. Interaksi Impedansi Sumber ($R_S$) dan Efek Pembagi Tegangan Masukan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung redaman sinyal di gerbang masukan penguat akibat perbandingan $R_{in}$ terhadap $R_S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat $R_{in}$ minimum agar atenuasi sumber di bawah target tertentu (mis. $< 0{,}5\text{ dB}$ atau $< 5\%$).</p>
  <h4>Poin bahasan</h4><p>Konsep *voltage bridging* ($R_{in} \ge 10 R_S$); penurunan penguatan sistem $G_v = \frac{R_{in}}{R_S + R_{in}} \cdot A_v$; dampak khusus ketika menggunakan sensor berimpedansi tinggi (piezoelektrik, mikrofon kondensor, pH probe).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kopling masukan: $K_{in} = \frac{R_{in}}{R_S + R_{in}}$; kehilangan dalam dB: $L_{in} = 20 \log_{10}(K_{in})$ (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan $R_S$ dari spesifikasi sensor/sumber. 2) Untuk kehilangan $< 1\%$ ($-0{,}09\text{ dB}$), rancang $R_{in} \ge 99 R_S$. 3) Untuk kehilangan $< 10\%$ ($-0{,}9\text{ dB}$), cukup $R_{in} \ge 9 R_S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber audio memiliki $R_S = 600\ \Omega$. Penguat CE dengan $R_{in} = 1{,}5\text{ k}\Omega$ membuang $K_{in} = 1500 / 2100 = 0{,}714$ ($-2{,}92\text{ dB}$, kehilangan $28{,}6\%$ sinyal!). Jika dinaikkan dengan degenerasi $R_E$ atau Darlington menjadi $R_{in} = 20\text{ k}\Omega$, $K_{in}$ membaik menjadi $0{,}971$ ($-0{,}26\text{ dB}$, kehilangan hanya $2{,}9\%$). Latihan: Hitung $R_{in}$ minimum untuk menjaga kehilangan tegangan $< 0{,}5\text{ dB}$ dari sumber $R_S = 10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik isolasi instrumentasi jembatan Wheatstone (Buku 14). Sumber: Horowitz &amp; Hill (2015), Bab 2; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan $R_{in}$ dari Bab 7, 8, 11, dan 12 ke antarmuka sensor.</p>
  <h4>Kesalahan umum</h4><p>Menilai penguatan penguat hanya dari parameter $A_v$ internal tanpa menghitung redaman $K_{in}$ dari sumber nyata.</p>
  </details>
  <details>
  <summary><h3>B. Efek Pemuatan Keluaran ($R_L$) dan Syarat Voltage Bridging vs Power Matching</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan transfer tegangan maksimum ($R_{out} \ll R_L$) pada sistem audio/instrumentasi vs transfer daya maksimum ($R_{out} = R_L$) pada RF/telekomunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor transfer beban $K_{out}$ dan membuktikan efisiensi daya $50\%$ pada kondisi *matched load*.</p>
  <h4>Poin bahasan</h4><p>Faktor pembagi keluaran $K_{out} = \frac{R_L}{R_{out} + R_L}$; alasan sistem audio modern (damping factor tinggi) memakai $R_{out} \ll R_L$ dan *bukan* $R_{out} = R_L$; aplikasi *matching* $50\ \Omega$ / $75\ \Omega$ untuk mencegah pantulan gelombang pada kabel panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>$K_{out} = \frac{R_L}{R_{out} + R_L}$; daya beban $P_L = \frac{V_{oc}^2 R_L}{(R_{out} + R_L)^2}$ (W), maksimum saat $R_L = R_{out}$ dengan $P_{L,\max} = \frac{V_{oc}^2}{4 R_L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pada frekuensi audio/DC ($\lambda \gg \text{panjang kabel}$), rancang $R_{out} \le 0{,}1 R_L$ agar tegangan konstan &amp; efisiensi tinggi. 2) Pada frekuensi tinggi/RF atau saluran transmisi $50\ \Omega$, samakan $R_{out} = R_L = 50\ \Omega$ untuk menghindari pantulan sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat CE memiliki $R_{out} = R_C = 4{,}7\text{ k}\Omega$ dan tegangan tanpa beban $V_{oc} = 2{,}0\text{ V}_{rms}$. Bila dihubungkan ke beban $R_L = 4{,}7\text{ k}\Omega$ (matched), daya beban $P_L = 2^2 / (4 \times 4700) = 0{,}213\text{ mW}$, namun tegangan jatuh $50\%$ menjadi $1{,}0\text{ V}_{rms}$ ($-6\text{ dB}$!). Bila dipasangi buffer CC ($R_{out} = 10\ \Omega$), tegangan pada beban $4{,}7\text{ k}\Omega$ tetap $1{,}996\text{ V}_{rms}$ ($P_L = 0{,}848\text{ mW}$, <strong>$4\times$ lebih besar</strong>!). Latihan: Hitung persentase tegangan yang sampai pada beban $R_L = 8\ \Omega$ jika digerakkan langsung oleh $R_{out} = 100\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Saluran transmisi dan diagram Smith chart lengkap dibahas di Buku 16 (RF LNA). Sumber: Sedra et al. (2020), Bab 1 &amp; 7.</p>
  <h4>Keterkaitan</h4><p>Mempertegas peran buffer Emitter Follower (Bab 11) dan Darlington (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan teorema transfer daya maksimum $R_{out} = R_L$ secara buta pada penguat audio, yang justru membuang $50\%$ daya menjadi panas di dalam penguat.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan Daya ($A_p$) dan Angka Kebisingan Interaksi Sumber ($R_{S,\text{opt}}$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penguatan daya dalam desibel ($10 \log_{10} A_p$) serta mengenali ketergantungan *Noise Figure* (NF) datasheet terhadap resistansi sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $A_p = |A_v| \cdot |A_i|$ dalam dB dan memahami kondisi pengukuran NF di datasheet 2N3904, PN2222A, dan BC547.</p>
  <h4>Poin bahasan</h4><p>Hubungan penguatan tegangan, arus, dan daya; alasan $10\log_{10}(A_p) \neq 20\log_{10}(A_v)$ jika $R_{in} \neq R_L$; parameter NF di datasheet: 2N3904 ($5{,}0\text{ dB}$ maks @ $100\ \mu\text{A}, 5\text{ V}, R_S = 1\text{ k}\Omega$), BC547 ($2{,}0\text{ dB}$ typ / $10\text{ dB}$ maks @ $200\ \mu\text{A}, R_S = 2\text{ k}\Omega$).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_p = \frac{P_L}{P_{in}} = |A_v|^2 \frac{R_{in}}{R_L}$ (rasio); $A_{p,\text{dB}} = 10 \log_{10}(A_p)$ (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $|A_v|$ (dengan beban $R_L$) dan $R_{in}$. 2) Hitung $A_p = |A_v|^2 (R_{in}/R_L)$. 3) Untuk aplikasi sinyal sangat lemah ($\mu\text{V}$), sesuaikan $I_C$ sehingga mendekati kondisi $R_{S,\text{opt}}$ pada datasheet NF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Emitter follower memiliki $|A_v| = 0{,}98$, $R_{in} = 20\text{ k}\Omega$, dan beban $R_L = 100\ \Omega$. Meskipun penguatan tegangan negatif ($-0{,}18\text{ dB}$), penguatan dayanya sangat besar: $A_p = 0{,}98^2 \times (20000/100) = 192\text{ W/W}$ ($+22{,}8\text{ dB}$!). Latihan: Hitung $A_p$ dalam dB untuk penguat CE dengan $|A_v| = 50$, $R_{in} = 5\text{ k}\Omega$, dan $R_L = 10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi fisika noise termal (Johnson), shot, dan flicker ($1/f$) merupakan fokus utama Buku 15. Sumber: onsemi 2N3903/2N3904 Rev. 9; onsemi BC550/BC547; onsemi PN2222A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter impedansi Bab 18 dengan data NF resmi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguat Common-Collector tidak menguatkan sinyal sama sekali karena $A_v < 1$, padahal penguatan daya dan arusnya bisa melampaui $20\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>D. Metode Pengukuran Eksperimental $R_{in}$ dan $R_{out}$ di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur dua pengukuran mudah menggunakan satu resistor uji seri ($R_{\text{test}}$) dan osiloskop/voltmeter AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur nilai asli $R_{in}$ dan $R_{out}$ prototipe fisik menggunakan metode setengah tegangan.</p>
  <h4>Poin bahasan</h4><p>Teknik *half-voltage* untuk $R_{in}$: sisipkan resistor seri $R_{\text{test}}$ hingga tegangan di masukan turun $50\%$ (atau gunakan rumus umum); teknik *load-drop* untuk $R_{out}$: ukur $V_{oc}$ tanpa beban lalu sambungkan $R_L$ uji hingga $V_L$ terbaca.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{in} = R_{\text{test}} \frac{V_{in}}{V_{gen} - V_{in}}$ ($\Omega$); $R_{out} = R_L \left(\frac{V_{oc}}{V_L} - 1\right)$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pengukuran $R_{in}$: ukur $V_{gen}$ tanpa penguat, hubungkan penguat lewat resistor seri $R_{\text{test}}$ (usahakan mendekati perkiraan $R_{in}$), ukur $V_{in}$, hitung $R_{in}$. 2) Pengukuran $R_{out}$: ukur $V_{oc}$ (beban lepas), hubungkan $R_L$ uji, ukur $V_L$, pastikan tidak terjadi kliping, hitung $R_{out}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah penguat diuji dengan generator $V_{gen} = 100\text{ mV}_{pp}$. Saat diseri resistor $R_{\text{test}} = 10\text{ k}\Omega$, tegangan di basis terbaca $V_{in} = 40\text{ mV}_{pp}$. Maka $R_{in} = 10\text{ k}\Omega \times \frac{40}{100 - 40} = 6{,}67\text{ k}\Omega$. Pada keluaran, $V_{oc} = 2{,}0\text{ V}_{pp}$; saat diberi beban $R_L = 2{,}2\text{ k}\Omega$, tegangan turun ke $V_L = 1{,}5\text{ V}_{pp}$, menghasilkan $R_{out} = 2200 \times (2{,}0/1{,}5 - 1) = 733\ \Omega$. Latihan: Hitung $R_{out}$ jika dengan beban $100\ \Omega$, tegangan keluaran turun dari $1{,}0\text{ V}$ menjadi $0{,}90\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi tinggi, selalu perhatikan kapasitansi probe osiloskop ($10\text{--}15\text{ pF}$ pada probe $10\times$). Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Prosedur verifikasi wajib untuk melengkapi tabel hasil proyek Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistor $R_{\text{test}} = 10\ \Omega$ untuk mengukur $R_{in} = 50\text{ k}\Omega$, sehingga selisih $V_{gen} - V_{in}$ tenggelam oleh galat resolusi osiloskop.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi Impedansi Beban Kompleks (Kapasitif/Induktif) di Keluaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak beban kabel panjang ($C_{\text{cable}}$) atau kapasitor uji terhadap kestabilan dan penurunan penguatan di frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan penguatan $A_v$ dan frekuensi kutub $-3\text{ dB}$ akibat beban kapasitif $C_L$ pada keluaran CE.</p>
  <h4>Poin bahasan</h4><p>Penambahan kapasitansi beban $C_L$ paralel dengan $R_{C,\text{ac}}$ membentuk kutub lolos-rendah langsung $f_p = \frac{1}{2\pi R_{out} C_L}$; bahaya *ringing* jika beban kapasitif besar memacu Emitter Follower secara langsung (trik resistor isolasi seri $10\text{--}100\ \Omega$).</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{p,\text{load}} = \frac{1}{2\pi (R_C \parallel r_o \parallel R_L) C_L}$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Perkirakan kapasitansi kabel koaksial (~$100\text{ pF/m}$ untuk RG-58). 2) Hitung $f_{p,\text{load}}$. 3) Pada keluaran CC yang memacu kabel panjang, tambahkan resistor isolasi seri $47\text{--}100\ \Omega$ agar tidak berosilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penguat CE dengan $R_{out} = 4{,}7\text{ k}\Omega$ disambungkan lewat kabel koaksial $2\text{ m}$ ($C_L \approx 200\text{ pF}$). Tanpa buffer, kutub kabel langsung memotong respons di $f_p = 1 / [2\pi(4700)(200\text{ pF})] = 169\text{ kHz}$! Dengan menyisipkan buffer CC ($R_{out} = 20\ \Omega$), kutub bergeser ke $39{,}8\text{ MHz}$! Latihan: Hitung frekuensi kutub $-3\text{ dB}$ jika kabel panjang $5\text{ m}$ ($500\text{ pF}$) terhubung ke keluaran $R_{out} = 2{,}2\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pencocokan impedansi reaktif (LC matching) untuk pita sempit RF dibahas di Buku 16. Sumber: Horowitz &amp; Hill (2015), Bab 2; Sedra et al. (2020), Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan memperkuat kesadaran akan efek kabel nyata pada laboratorium Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi kabel koaksial saat mengukur respons frekuensi tinggi, lalu menyalahkan model simulasi yang dianggap tidak akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Praktik Pembacaan Datasheet BJT dan Darlington (2N3904, PN2222A, BC547, TIP120)</h2></summary>
<p><strong>Catatan:</strong> Mengajarkan cara membaca, memverifikasi, dan membandingkan lembar data resmi pabrikan agar desain selalu aman pada variasi proses (*worst-case*), bukan sekadar nilai tipikal.</p>
  <details>
  <summary><h3>A. Anatomi Datasheet: Absolute Maximum Ratings vs Karakteristik Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan batas keselamatan kerusakan permanen dari kondisi kerja linier optimal yang dijamin pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi parameter batas absolut ($V_{CEO}, V_{CBO}, V_{EBO}, I_C, P_D, T_J$) dan kondisi uji parameter listrik pada datasheet.</p>
  <h4>Poin bahasan</h4><p>Bahaya merancang tepat di batas *Absolute Maximum*; perbedaan parameter *Min / Typ / Max*; arti simbol kondisi uji spesifik (mis. $V_{CE} = 1{,}0\text{ V}$ vs $10\text{ V}$ pada $h_{FE}$); identifikasi revisi dokumen dan kemasan (*TO-92 vs TO-220*).</p>
  <h4>Definisi &amp; notasi</h4><p>Margin aman desain standar: $V_{CE,\text{op}} \le 0{,}7 V_{CEO}$; $I_{C,\text{op}} \le 0{,}7 I_{C,\max}$; $P_{D,\text{op}} \le 0{,}6 P_{D,\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat semua batas absolut (*jangan dilampaui sesaat pun*). 2) Gunakan nilai <strong>Min</strong> untuk $h_{FE}$ dan <strong>Max</strong> untuk $V_{CE(\text{sat})}$, $I_{CBO}$, dan $C_{obo}$ saat melakukan analisis *worst-case*. 3) Perhatikan grafik derating suhu ($T_A > 25^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Datasheet onsemi 2N3904 mencantumkan $I_C = 200\text{ mA}$ absolut, namun nilai $h_{FE}$ hanya diuji hingga $100\text{ mA}$ ($30$ min) dan merosot tajam di atasnya! Selain itu, $P_D = 625\text{ mW}$ @ $T_A = 25^\circ\text{C}$ harus di-derate $5{,}0\text{ mW}/^\circ\text{C}$: pada suhu ruang hangat $T_A = 55^\circ\text{C}$, $P_{D,\max}$ tinggal $625 - 5(30) = 475\text{ mW}$! Latihan: Hitung daya maksimum PN2222A ($P_D = 625\text{ mW}$, derate $5{,}0\text{ mW}/^\circ\text{C}$) pada suhu dalam kotak tertutup $T_A = 75^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup datasheet MOSFET atau BJT RF GHz (Buku 16). Sumber: onsemi 2N3903/2N3904 Rev. 9 (2N3903/D); onsemi PN2222A; onsemi BC546/547/548/549/550; STMicroelectronics TIP120 DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip verifikasi dokumen primer yang sejajar dengan Bab 19 pada Buku 09 (op-amp).</p>
  <h4>Kesalahan umum</h4><p>Merancang bias untuk beroperasi pada nilai *Typ* $h_{FE}$ lalu terkejut ketika $30\%$ unit produksi gagal masuk daerah aktif.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Spesifikasi Kunci: 2N3904 vs PN2222A vs BC547 vs TIP120</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta parameter terverifikasi dari keempat transistor acuan utama buku ini untuk memudahkan pemilihan komponen sekejap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu dari empat komponen acuan untuk sembarang kebutuhan arus ($1\text{ mA}$ hingga $5\text{ A}$), tegangan ($30\text{ V}$ hingga $100\text{ V}$), dan penguatan.</p>
  <h4>Poin bahasan</h4><p>Sintesis datasheet resmi: <strong>2N3904</strong> ($40\text{ V}, 200\text{ mA}, h_{FE}=100\text{--}300 @ 10\text{ mA}, f_T=300\text{ MHz}, C_{obo}=4{,}0\text{ pF}$); <strong>PN2222A/P2N2222A</strong> ($40\text{ V}, 600\text{ mA}, V_{CE(\text{sat})}=0{,}3\text{ V} @ 150\text{ mA}, f_T=300\text{ MHz}, C_{obo}=8{,}0\text{ pF}$); <strong>BC547A/B/C</strong> ($45\text{ V}, h_{FE}=110\text{--}220/200\text{--}450/420\text{--}800 @ 2\text{ mA}, \text{NF}=2\text{ dB typ}$); <strong>TIP120/121/122</strong> ($60/80/100\text{ V}, P_D=65\text{ W} @ T_C=25^\circ\text{C}, h_{FE}=1000\text{ min} @ 3\text{ A}, C_{ob}=200\text{ pF}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas utama: $V_{CEO}$ (V), $I_{C,\max}$ (A), $P_D$ (W), $h_{FE}$ (min/max), $f_T$ (MHz), $C_{obo}$ (pF), dan $R_{\theta JA}$ ($^\circ\text{C/W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sinyal kecil RF/audio cepat ($< 50\text{ mA}$) $\to$ <strong>2N3904</strong> ($C_{obo}$ terendah). 2) Driver arus sedang ($50\text{--}400\text{ mA}$) $\to$ <strong>PN2222A</strong>. 3) Sinyal sangat kecil, *low-noise*, atau butuh $\beta$ sangat tinggi $\to$ <strong>BC547B/C</strong>. 4) Arus tinggi ($0{,}5\text{--}3\text{ A}$) dari sinyal kontrol lemah $\to$ <strong>TIP120/122</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proyek pre-amp mikrofon ($I_C = 0{,}5\text{ mA}$, $R_S = 2\text{ k}\Omega$), <strong>BC547C</strong> ($h_{FE} = 420\text{--}800$, NF tipikal $2{,}0\text{ dB}$) mengungguli 2N3904 (NF maks $5{,}0\text{ dB}$). Namun untuk driver relay $12\text{ V}/200\text{ mA}$, <strong>PN2222A</strong> ($I_C = 600\text{ mA}$) adalah satu-satunya TO-92 yang aman. Latihan: Tentukan komponen terbaik untuk driver solenoida $24\text{ V}/1{,}2\text{ A}$ dan jelaskan varian tegangan TIP mana yang wajib dipilih.</p>
  <h4>Batas Cakupan</h4><p>Seluruh angka disalin persis dari datasheet resmi yang dicantumkan pada Daftar Pustaka. Sumber: onsemi 2N3903/2N3904, PN2222A/P2N2222A, BC550/547; STMicroelectronics TIP120 DS0854.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi silang utama bagi semua perhitungan numerik di Bab 1–18 dan proyek Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap urutan kaki (*pinout*) E-B-C sama persis pada semua transistor TO-92; faktanya <strong>2N3904/P2N2222A</strong> memakai E-B-C (dilihat dari sisi datar) sedangkan <strong>BC547</strong> memakai C-B-E!</p>
  </details>
  <details>
  <summary><h3>C. Membaca Kurva Karakteristik: $h_{FE}(I_C, T)$, $V_{CE(\text{sat})}$, dan $f_T(I_C)$</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak angka aktual dari grafik kurva pabrikan ketika titik kerja desain berada di antara baris tabel datasheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan nilai $h_{FE}$ dan $f_T$ pada suhu dingin ($-25^\circ\text{C}$) maupun panas ($+100^\circ\text{C}$) serta pada arus kerja menengah.</p>
  <h4>Poin bahasan</h4><p>Pola kurva lonceng $h_{FE}$ vs $I_C$ (turun di arus mikro dan arus besar); pergeseran suhu $h_{FE}$ (~$+0{,}5\%/^\circ\text{C}$); kurva puncak $f_T$ vs $I_C$ (pada 2N3904, $f_T$ memuncak sekitar $10\text{--}20\text{ mA}$ dan turun drastis di bawah $1\text{ mA}$!).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan relatif $h_{FE}$ terhadap suhu: $h_{FE}(T_2) \approx h_{FE}(T_1) [1 + 0{,}005(T_2 - T_1)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari sumbu arus kerja $I_C$ pada grafik *typical characteristic*. 2) Baca tiga kurva suhu ($-55^\circ\text{C}, +25^\circ\text{C}, +125^\circ\text{C}$). 3) Catat rentang terburuk (biasanya $h_{FE}$ terendah terjadi pada suhu paling dingin!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah 2N3904 memiliki $h_{FE} = 100$ min pada $T_A = 25^\circ\text{C}, I_C = 10\text{ mA}$. Jika perangkat dipakai di lingkungan dingin $0^\circ\text{C}$ ($\Delta T = -25^\circ\text{C}$), perkiraan kasar $h_{FE}$ menyusut menjadi $\approx 100[1 - 0{,}125] = 87{,}5$. Bila arus dinaikkan dari $10\text{ mA}$ ke $100\text{ mA}$, $h_{FE}$ min di tabel juga turun dari $100$ ke $30$! Latihan: Cari dari logika kurva mengapa *switch* BJT yang didesain pas-pasan pada suhu kamar kadang gagal jenuh saat dinyalakan di pagi hari yang dingin.</p>
  <h4>Batas Cakupan</h4><p>Kurva switching terinci dan pulsa termal SOA berdurasi mikrodetik dibahas lebih jauh di Buku 11. Sumber: onsemi 2N3903/2N3904 Rev. 9; onsemi PN2222A.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman stabilitas suhu Bab 4 dan kecepatan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sebuah transistor tetap memiliki $f_T = 300\text{ MHz}$ saat dibiaskan pada arus sangat kecil $I_C = 100\ \mu\text{A}$.</p>
  </details>
  <details>
  <summary><h3>D. Membaca Parameter Hybrid ($h_{ie}, h_{re}, h_{fe}, h_{oe}$) dan Konversi ke Hybrid-$\pi$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan notasi tabel datasheet lawas/klasik ($h$-parameter pada $1\text{ kHz}$) ke model fisik hybrid-$\pi$ ($g_m, r_\pi, r_o$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi $h_{ie}, h_{fe}, h_{oe}$ pada datasheet 2N3904 ($1\text{ mA}, 10\text{ V}, 1\text{ kHz}$) langsung menjadi parameter model Bab 6.</p>
  <h4>Poin bahasan</h4><p>Rumus konversi tepat: $h_{fe} = \beta$; $h_{ie} \approx r_\pi + r_b$; $h_{oe} = 1/r_o$; $h_{re}$ merepresentasikan umpan balik Early internal; cek nilai datasheet 2N3904 ($h_{ie} \le 10\text{ k}\Omega$, $h_{re} \le 8\times 10^{-4}$, $h_{oe} \le 40\ \mu\text{mhos}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$r_o = \frac{1}{h_{oe}}$ ($\Omega$); $r_\pi \approx h_{ie}$ ($\Omega$); $g_m \approx \frac{h_{fe}}{h_{ie}}$ (S).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat kondisi arus/tegangan tabel $h$-parameter (lazimnya $1\text{ mA}$ atau $10\text{ mA}$, $1\text{ kHz}$). 2) Hitung $r_o = 1 / h_{oe}$. 3) Bandingkan $h_{ie}$ terhadap $\beta V_T / I_C$ teoretis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 2N3904 di $I_C = 1\text{ mA}, V_{CE} = 10\text{ V}, f = 1\text{ kHz}$: datasheet memberi $h_{oe} \le 40\ \mu\text{mhos}$ ($40\ \mu\text{S}$). Maka resistansi keluaran minimum terjamin $r_{o,\min} = 1 / (40 \times 10^{-6}) = 25\text{ k}\Omega$! (Bandingkan nilai tipikal $r_o \approx 50\text{--}100\text{ k}\Omega$). Untuk $h_{fe} = 200$, prediksi teoretis $r_\pi = 200 \times 25{,}85 = 5{,}17\text{ k}\Omega$, masuk rapi di bawah batas datasheet $h_{ie} \le 10\text{ k}\Omega$. Latihan: Hitung $r_o$ bila $h_{oe} = 12\ \mu\text{S}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter hamburan ($S$-parameter) RF untuk frekuensi GHz (Buku 16). Sumber: onsemi 2N3903/2N3904 Rev. 9; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori $h$-parameter dan hybrid-$\pi$ Bab 6 dengan tabel nyata datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka $h_{ie}$ yang diukur pada $I_C = 1\text{ mA}$ langsung ke perhitungan penguat yang beroperasi pada $I_C = 10\text{ mA}$ tanpa menskalakannya.</p>
  </details>
  <details>
  <summary><h3>E. Peringatan Pinout TO-92/TO-220 dan Pemeriksaan Keaslian/Toleransi Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan fatal saat perakitan dengan memverifikasi gambar paket fisik serta urutan kaki komponen dari pabrikan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi *pinout* E-B-C vs C-B-E vs B-C-E (TO-220) dengan multimeter mode dioda sebelum menyalakan catu daya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pinout klasik: <strong>2N3904</strong> &amp; <strong>P2N2222A</strong> (sisi datar menghadap kita, kiri-kanan: E-B-C); <strong>BC547</strong> (C-B-E); <strong>TIP120/122</strong> TO-220 (kiri-kanan: B-C-E, tab logam terhubung <strong>C</strong>); pengecekan cepat NPN dengan multimeter dioda ($V_{BE} < V_{BC}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dioda BJT: $V_{BE} \approx 0{,}65\text{--}0{,}72\text{ V}$, $V_{BC} \approx 0{,}62\text{--}0{,}70\text{ V}$ (biasanya $V_{BE}$ sedikit lebih tinggi $5\text{--}20\text{ mV}$ daripada $V_{BC}$ karena doping emitor lebih berat!).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur multimeter ke mode Uji Dioda. 2) Cari pin Basis (menghantar maju ke kedua pin lain untuk NPN bila probe merah di Basis). 3) Bandingkan tegangan maju: pin dengan tegangan sedikit lebih tinggi adalah <strong>Emitor</strong>, yang sedikit lebih rendah adalah <strong>Kolektor</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menguji komponen tak berlabel, probe merah di pin tengah menghantar ke pin kiri ($0{,}682\text{ V}$) dan pin kanan ($0{,}674\text{ V}$). Maka itu adalah transistor <strong>NPN</strong> dengan pinout <strong>E-B-C</strong> (khas 2N3904/2N2222A). Latihan: Uraikan hasil uji multimeter untuk sebuah pasangan Darlington <strong>TIP120</strong> (ingat adanya dua sambungan B-E seri dan dioda internal C-E!).</p>
  <h4>Batas Cakupan</h4><p>Pengujian kurva *curve tracer* otomatis tidak diwajibkan untuk verifikasi dasar ini. Sumber: onsemi 2N3903/2N3904, PN2222A, BC550; STMicroelectronics TIP120 DS0854.</p>
  <h4>Keterkaitan</h4><p>Persiapan wajib sebelum merakit dan menyalakan prototipe proyek di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menukar transistor 2N3904 dengan BC547 langsung di PCB yang sama tanpa memutar badan transistor $180^\circ$, sehingga kolektor dan emitor terbalik.</p>
  </details>
  <details>
  <summary><h3>F. Daftar Periksa Audit Datasheet Pra-Desain dan Derating Industri</h3></summary>
  <p><strong>Catatan:</strong> Merangkum protokol verifikasi akhir 7 titik terhadap lembar data sebelum skematik dibekukan untuk perakitan PCB atau produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit *worst-case* berbasis datasheet agar prototipe tidak gagal akibat variasi suhu, batch silikon, atau puncak tegangan transien.</p>
  <h4>Poin bahasan</h4><p>Tujuh titik audit wajib: (1) margin $V_{CEO} \ge 1{,}5\text{--}2\times V_{CC}$; (2) margin $I_C \ge 1{,}5\times I_{C,\text{peak}}$; (3) $P_D$ setelah *derating* pada $T_{A,\max}$; (4) bias memakai $h_{FE,\min}$ (bukan *Typ*); (5) tegangan saturasi memakai $V_{CE(\text{sat}),\max}$; (6) efek $C_{obo}$ pada $f_H$; dan (7) verifikasi fisik *pinout* E-B-C vs C-B-E vs B-C-E.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio keselamatan standar: $V_{CE}/V_{CEO} \le 0{,}65$; $I_C/I_{C,\max} \le 0{,}65$; $T_J \le 0{,}85 T_{J,\max}$ ($125^\circ\text{C}$ untuk batas $150^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat tabel audit 7 baris berisi kolom *Parameter*, *Kebutuhan Rangkaian*, *Batas Datasheet*, dan *Status Lulus/Gagal*. 2) Tolak desain bila satu saja baris gagal dan naikkan kelas komponen (mis. 2N3904 $\to$ PN2222A $\to$ TIP120) atau tambahkan heatsink.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain memakai 2N3904 ($V_{CEO} = 40\text{ V}$, $I_{C,\max} = 200\text{ mA}$, $P_D = 625\text{ mW}$) pada catu $24\text{ V}$ dan arus kontinu $140\text{ mA}$ dengan $V_{CE} = 4\text{ V}$ ($P_D = 560\text{ mW}$) di suhu ruang $40^\circ\text{C}$. Hasil audit: <strong>GAGAL</strong> pada dua titik! Pertama $I_C/I_{C,\max} = 70\%$ ($> 65\%$), kedua $P_{D,\max}$ di $40^\circ\text{C}$ hanya $625 - 5(15) = 550\text{ mW} < 560\text{ mW}$! Solusi: ganti ke <strong>PN2222A</strong> atau <strong>TIP120</strong> berheatsink. Latihan: Jalankan audit 7 titik terhadap driver solenoida $24\text{ V}/1{,}5\text{ A}$ berbasis TIP120 (Subbab 13.B).</p>
  <h4>Batas Cakupan</h4><p>Standar derating dirgantara/militer (MIL-HDBK) dan otomotif AEC-Q101 berada di luar cakupan buku pendidikan umum ini. Sumber: onsemi 2N3903/2N3904 Rev. 9; onsemi PN2222A; STMicroelectronics TIP120 DS0854 Rev. 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 dan langsung menjadi gerbang kualitas menuju Bab 20 (Proyek Desain Akhir).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu contoh prototipe di atas meja yang kebetulan ber-$h_{FE}$ tinggi sebagai bukti bahwa desain sudah siap produksi massal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Integrasi Proyek Desain, Pengukuran Laboratorium, Keselamatan, dan Troubleshooting CE/Darlington</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh prinsip teoretis dan datasheet ke dalam satu proyek desain kaskade utuh, protokol pengujian laboratorium aman, serta panduan diagnosis kesalahan sistematis.</p>
  <details>
  <summary><h3>A. Spesifikasi Proyek Akhir: Preamplifier CE-CC &amp; Driver Darlington</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan lembar spesifikasi desain ujung-ke-ujung dengan target numerik terukur dari mikrofon/sensor menuju beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kebutuhan sistem ($V_{CC}, A_v, R_{in}, R_{out}, f_L, f_H, \text{THD}$) menjadi diagram blok arsitektur bertingkat.</p>
  <h4>Poin bahasan</h4><p>Studi kasus integrasi: <strong>Proyek A</strong> — penguat sinyal kaskade <strong>CE (BC547B/2N3904) + Buffer CC (2N3904)</strong> dengan $V_{CC} = 12\text{ V}$, target $|A_v| \ge 20\text{ V/V}$ ($26\text{ dB}$), $R_{in} \ge 20\text{ k}\Omega$, $R_{out} \le 100\ \Omega$, lebar pita $20\text{ Hz}\text{--}100\text{ kHz}$; <strong>Proyek B</strong> — driver beban arus tinggi $24\text{ V}/1{,}5\text{ A}$ memakai <strong>TIP120</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks penerimaan: galat $A_v \le \pm 10\%$; $f_L \le 20\text{ Hz}$; $f_H \ge 100\text{ kHz}$; ayunan keluaran $V_{o,p} \ge 3\text{ V}$ tanpa kliping; suhu casing TIP120 $< 70^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bekukan spesifikasi awal. 2) Pilih topologi per tahap (CE degenerasi parsial untuk $A_v$ stabil &amp; $R_{in}$ tinggi, diikuti CC untuk $R_{out}$ rendah). 3) Pilih komponen dari Bab 19.B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Proyek A, satu tahap CE murni ($R_C = 4{,}7\text{ k}\Omega$, $I_C = 1\text{ mA}$, $r_e = 25{,}85\ \Omega$) dengan degenerasi AC $R_{E1} = 180\ \Omega$ memberi $|A_v| = 4700 / (25{,}85 + 180) = 22{,}8\text{ V/V}$ ($27{,}2\text{ dB}$!). Mengapa tidak tanpa $R_E$? Karena $R_{E1} = 180\ \Omega$ menaikkan $R_{ib}$, menekan distorsi $HD_2$, dan membuat penguatan stabil terhadap perubahan suhu! Latihan: Tentukan nilai $R_E$ total DC jika dikehendaki $V_E = 1{,}5\text{ V}$ pada $I_C = 1\text{ mA}$, dan pisahkan menjadi $R_{E1} = 180\ \Omega$ (tak ter-bypass) + $R_{E2}$ (ter-bypass).</p>
  <h4>Batas Cakupan</h4><p>Penguatan daya audio kelas B/AB/D untuk speaker $4\text{--}8\ \Omega$ adalah fokus Buku 11. Sumber: Sedra et al. (2020), Bab 7 &amp; 10; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4, 7, 8, 9, 10, 11, 13, 15, 17, 18, dan 19 ke satu proyek final.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyusun komponen di breadboard tanpa menetapkan spesifikasi tertulis, sehingga mustahil menilai apakah rangkaian sudah lulus atau belum.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Simulasi SPICE (DC Operating Point, AC Sweep, Transient &amp; THD)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan empat simulasi wajib sebelum menyolder untuk menemukan galat bias, resonansi kapasitif, dan kliping secara murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan `.op`, `.ac`, `.tran`, dan `.four` di simulator SPICE standar (mis. LTspice/ngspice) dan membandingkan hasilnya dengan hitungan tangan.</p>
  <h4>Poin bahasan</h4><p>Cara membaca log `.op` ($V_{BE}, V_{CE}, I_C$); memplot Bode plot `.ac dec 20 1 10Meg` untuk mengecek $f_L$ dan $f_H$; simulasi `.tran` untuk melihat ayunan puncak dan `.four 1k V(out)` untuk membaca nilai `%THD`.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi wajar hitungan tangan vs SPICE: titik DC $\le \pm 5\%$; penguatan midband $\le \pm 10\%$; frekuensi cut-off $\le \pm 15\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan `.op` dan pastikan setiap BJT dalam mode aktif ($V_{CE} > 1\text{ V}$). 2) Jalankan `.ac` untuk memverifikasi bandwidth dan gain midband. 3) Jalankan `.tran` dengan amplitudo target maksimum, pastikan tidak ada kliping. 4) Jalankan `.four` untuk memeriksa THD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Proyek A, `.op` SPICE mengonfirmasi $I_{C1} = 1{,}02\text{ mA}$, $V_{CE1} = 5{,}65\text{ V}$, dan $I_{E2} = 5{,}1\text{ mA}$. Analisis `.ac` menghasilkan gain midband $26{,}7\text{ dB}$, $f_L = 16\text{ Hz}$, dan $f_H = 1{,}8\text{ MHz}$ — melampaui target $100\text{ kHz}$ dengan sangat lapang! Latihan: Jalankan simulasi `.step temp -10 60 35` untuk mengecek kestabilan titik Q terhadap variasi suhu ruang ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan SPICE tingkat lanjut untuk efek termal dinamis atau layout parasitik PCB GHz. Sumber: Sedra et al. (2020), Lampiran SPICE.</p>
  <h4>Keterkaitan</h4><p>Jembatan verifikasi antara desain kertas (Bab 20.A) dan perakitan fisik (Bab 20.C).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi `.ac` pada rangkaian yang sebenarnya sudah *cutoff* atau *saturasi* di `.op`, sehingga mendapatkan kurva aneh $-80\text{ dB}$ tanpa memeriksa titik kerjanya lebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Tata Letak Fisik, Bypass Catu Daya, dan Keselamatan Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan disiplin perakitan bersih dan protokol catu daya berbatas arus (*current limiting*) agar komponen tidak terbakar saat uji perdana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang kapasitor *decoupling* catu daya, mengatur batas arus *power supply*, dan mengisolasi bahaya panas heatsink.</p>
  <h4>Poin bahasan</h4><p>Pentingnya *star grounding* atau jalur ground pendek untuk mencegah *hum* $50\text{ Hz}$ dan osilasi HF; kapasitor decoupling $100\text{ nF}$ keramik paralel $47\ \mu\text{F}$ elektrolit tepat di rel $V_{CC}$ dekat transistor; aturan <strong>current limit</strong> pada catu daya lab (mis. $50\text{ mA}$ untuk Proyek A).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitor decoupling standar: $C_{\text{HF}} = 100\text{ nF}$ keramik + $C_{\text{LF}} = 10\text{--}100\ \mu\text{F}$ elektrolit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur tegangan catu daya saat masih terputus, dan atur <strong>current limit</strong> $2\times$ arus kerja normal. 2) Sambungkan rangkaian dan nyalakan sambil mengamati layar arus. 3) Cek suhu jari/termometer IR pada transistor sebelum menaikkan batas arus atau memasang sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika Proyek A normalnya menarik $I_{\text{tot}} \approx 6{,}5\text{ mA}$, atur batas arus catu daya ke $20\text{ mA}$. Bila terjadi kesalahan *pinout* E-B-C terbalik atau hubung singkat rel, tegangan catu daya otomatis turun dan transistor tetap selamat $100\%$! Latihan: Susun daftar periksa 5 langkah keselamatan wajib sebelum menghidupkan driver beban induktif TIP120 $24\text{ V}/1{,}5\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan keselamatan tegangan tinggi AC mains ($220\text{ V}$) berada di luar cakupan buku bertegangan rendah DC ini. Sumber: Horowitz &amp; Hill (2015), Bab 2 &amp; Lampiran Lab.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan perangkat keras paling umum pada praktikum elektronika analog.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyambungkan rangkaian uji ke baterai Lithium atau adaptor $12\text{ V}/5\text{ A}$ tanpa sekring atau pembatas arus, menyebabkan resistor berasap seketika jika ada satu kabel salah tancap.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Pengukuran Laboratorium dan Tabel Perbandingan Hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seluruh parameter kinerja utama (DC, AC midband, $f_L$, $f_H$, $R_{in}$, $R_{out}$, THD) secara rapi dan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan urutan uji terstandar dan membandingkan data *Hitungan Tangan vs SPICE vs Terukur*.</p>
  <h4>Poin bahasan</h4><p>Urutan wajib: (1) uji DC ($V_B, V_E, V_C$); (2) uji sinus $1\text{ kHz}$ kecil (gain midband); (3) sapuan frekuensi untuk $f_L$ dan $f_H$; (4) uji amplitudo besar (batas kliping simetris); (5) uji $R_{in}$ &amp; $R_{out}$ (metode Bab 18.D).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom tabel uji baku: Parameter | Target | Hitungan | SPICE | Terukur | Deviasi (\%).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan *probe* osiloskop pada posisi $10\times$ dan telah dikompensasi. 2) Ukur $V_{BE} = V_B - V_E$ secara diferensial (satu per satu ke ground lalu kurangkan). 3) Catat setiap nilai dalam tabel evaluasi dan jelaskan penyebab deviasi $> 10\%$ (biasanya toleransi resistor $5\%$, kapasitor $20\%$, dan variasi $\beta$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil pengukuran Proyek A menunjukkan $V_B = 2{,}12\text{ V}$, $V_E = 1{,}46\text{ V}$ ($V_{BE} = 0{,}66\text{ V}$), $V_C = 7{,}21\text{ V}$ ($V_{CE} = 5{,}75\text{ V}$), gain midband $21{,}6\text{ V/V}$ ($26{,}7\text{ dB}$, deviasi $-5\%$ dari hitungan $22{,}8$), $f_L = 18\text{ Hz}$, dan $f_H = 1{,}4\text{ MHz}$ — seluruh spesifikasi lulus! Latihan: Hitung persentase deviasi $f_H$ bila hasil terukur turun ke $950\text{ kHz}$ akibat kapasitansi papan *breadboard* (~$5\text{ pF}$ per baris).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan alat ukur dasar laboratorium (multimeter, catu daya DC, generator sinyal, osiloskop 2 kanal). Sumber: Boylestad &amp; Nashelsky (2013), Bab 5; Horowitz &amp; Hill (2015), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Puncak pembuktian seluruh teori dan rumus pada buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan klip ground probe osiloskop langsung ke terminal kolektor atau emitor alih-alih ground rangkaian, sehingga langsung menimbulkan hubung singkat lewat kabel ground stopkontak!</p>
  </details>
  <details>
  <summary><h3>E. Pohon Keputusan Troubleshooting Sistematis Penguat CE dan Darlington</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat berbasis gejala nyata untuk melacak dan memperbaiki kerusakan rangkaian dalam hitungan menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis 5 kerusakan paling umum pada penguat CE dan Darlington berdasarkan kombinasi pembacaan tegangan DC dan osiloskop.</p>
  <h4>Poin bahasan</h4><p>Matriks gejala $\to$ penyebab: (1) <strong>$V_C = V_{CC}$</strong> (transistor *cutoff*): jalur basis putus, $R_1$ terbuka, atau sambungan E-B terbalik; (2) <strong>$V_C \approx V_E + 0{,}2\text{ V}$</strong> (*saturasi*): $R_2$ terbuka, basis terhubung singkat ke $V_{CC}$; (3) <strong>Tidak ada penguatan AC padahal DC normal</strong>: kapasitor kopling $C_{in}/C_{out}$ putus atau $C_E$ terlepas; (4) <strong>Kliping satu sisi</strong>: salah titik Q (Bab 17.B); (5) <strong>Osilasi HF / noise besar</strong>: kabel terlalu panjang, *decoupling* hilang, atau kurang *base stopper* (Bab 14.C).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas pemeriksaan DC cepat: selalu cek <strong>$V_{BE} \approx 0{,}65\text{--}0{,}75\text{ V}$</strong> (CE) atau <strong>$1{,}2\text{--}1{,}5\text{ V}$</strong> (Darlington) terlebih dahulu!</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Putuskan sinyal AC dan ukur $V_B, V_E, V_C$. 2) Jika $V_{BE} < 0{,}5\text{ V}$ (cutoff): periksa $R_1, R_2$ dan pinout basis. 3) Jika $V_{BE} > 0{,}9\text{ V}$ (BJT tunggal): sambungan B-E putus (rusak terbuka!). 4) Jika DC sempurna tetapi AC nol: telusuri jalur sinyal dari input ke output memakai probe osiloskop tahap demi tahap (*signal tracing*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada prototipe CE, tegangan terbaca $V_B = 2{,}2\text{ V}$, $V_E = 0{,}0\text{ V}$, dan $V_C = 12{,}0\text{ V}$ ($= V_{CC}$). Nilai $V_{BE} = 2{,}2\text{ V}$ sangat tidak mungkin untuk silikon sehat $\implies$ diagnosis pasti: <strong>sambungan B-E putus</strong> (transistor rusak atau kaki E tidak menancap ke papan!). Latihan: Tentukan minimal dua kemungkinan penyebab jika pada penguat CE diperoleh $V_B = 0{,}70\text{ V}$, $V_E = 0{,}0\text{ V}$, dan $V_C = 12{,}0\text{ V}$ (padahal $R_E$ seharusnya $1\text{ k}\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Menutup cakupan Buku 10. Langkah belajar berikutnya di rumpun ini adalah penguat daya Kelas A/B/D (Buku 11) dan filter/osilator op-amp (Buku 12). Sumber: Horowitz &amp; Hill (2015), Bab 2; Boylestad &amp; Nashelsky (2013), Bab 5.</p>
  <h4>Keterkaitan</h4><p>Penutup operasional Buku 10 dan jembatan mulus ke Buku 11 (Penguat Daya).</p>
  <h4>Kesalahan umum</h4><p>Membongkar dan mengganti transistor berulang kali sebelum memeriksa tiga tegangan dasar DC ($V_B, V_E, V_C$) yang dalam 10 detik langsung menunjuk titik kesalahan.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2></summary>
<p><strong>Catatan:</strong> Seluruh parameter komponen, kurva rating, dan persamaan perancangan dalam blueprint ini merujuk langsung pada datasheet resmi pabrikan dan buku teks standar industri berikut:</p>
<ul>
<li>onsemi (Rev. 9). <em>2N3903 / 2N3904 General Purpose Transistors NPN Silicon Datasheet</em> (<code>2N3903/D</code>). <a href="https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf">https://www.onsemi.com/download/data-sheet/pdf/2n3903-d.pdf</a></li>
<li>onsemi. <em>PN2222A / P2N2222A Amplifier Transistors NPN Silicon Datasheet</em>. <a href="https://www.onsemi.com/pdf/datasheet/pn2222a-d.pdf">https://www.onsemi.com/pdf/datasheet/pn2222a-d.pdf</a></li>
<li>onsemi. <em>BC546 / BC547 / BC548 / BC549 / BC550 NPN General Purpose Amplifier Datasheet</em>. <a href="https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf">https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf</a></li>
<li>STMicroelectronics (Rev. 5, May 2021). <em>TIP120, TIP121, TIP122, TIP125, TIP127 Complementary Power Darlington Transistors Datasheet</em> (<code>DS0854</code>). <a href="https://www.st.com/resource/en/datasheet/tip120.pdf">https://www.st.com/resource/en/datasheet/tip120.pdf</a></li>
<li>Sedra, A. S., Smith, K. C., Chan Carusone, T., &amp; Gaudet, V. (2020). <em>Microelectronic Circuits</em> (8th ed.). Oxford University Press. ISBN: 978-0-19-085346-4.</li>
<li>Boylestad, R. L., &amp; Nashelsky, L. (2013). <em>Electronic Devices and Circuit Theory</em> (11th ed.). Pearson.</li>
<li>Razavi, B. (2014). <em>Fundamentals of Microelectronics</em> (2nd ed.). Wiley.</li>
<li>Horowitz, P., &amp; Hill, W. (2015). <em>The Art of Electronics</em> (3rd ed.). Cambridge University Press.</li>
<li>Gray, P. R., Hurst, P. J., Lewis, S. H., &amp; Meyer, R. G. (2009). <em>Analysis and Design of Analog Integrated Circuits</em> (5th ed.). Wiley.</li>
</ul>
</details>

