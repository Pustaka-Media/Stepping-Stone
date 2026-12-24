<h1>Kromatografi Cair-Massa: LC-MS/MS</h1>
<h2>Daftar Bab Buku 04</h2>
<p><strong>Batas Cakupan:</strong> LC-MS/MS (ESI/APCI + triple quadrupole); MRM (multiple reaction monitoring); ion rasio dan efek matriks; preparasi sampel bioanalitik; validasi ICH M10 dan ISR; aplikasi (trace obat, metabolit, biomarker); aplikasi klinik dan anti-doping; serta diagnostik dan pemecahan masalah. TIDAK membahas GC-MS detail (dibahas di Buku 01-03).</p>
<p><strong>Arsitektur Buku:</strong> 20 bab dan 102 subbab berjenjang (18 bab dengan 5 subbab serta 2 bab inti—Bab 6 dan Bab 11—dengan 6 subbab) yang disusun dari prinsip penggabungan LC-MS/MS dan kompatibilitas pelarut menuju optimasi MRM, efek matriks, validasi ICH M10, aplikasi klinik/doping, hingga pemecahan masalah.</p>

<details>
<summary><h2>Bab 1: Prinsip Penggabungan LC-MS/MS dan Arsitektur Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar integrasi kromatografi cair dengan spektrometri massa tandem tanpa mengulang teori GC-MS (dibahas di Buku 01-03).</p>

  <details>
  <summary><h3>A. Konsep dasar tandem LC-MS/MS dan dua dimensi selektivitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pemisahan kromatografi cair dan seleksi massa dua tahap saling melengkapi.</p>
  <h4>Poin bahasan</h4>
  <p>LC-MS/MS memadukan pemisahan waktu retensi ($t_R$) dari kolom LC dengan seleksi rasio $m/z$ prekursor di Q1 dan ion produk di Q3. Kombinasi ini menurunkan derau latar matriks secara drastis sehingga cocok bagi analit kelumit dalam cairan biologis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor selektivitas gabungan dinyatakan oleh pasangan koordinat unik $(t_R, m_{Q1} \to m_{Q3})$ untuk setiap analit target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi pemisahan kromatografi terlebih dahulu agar isomer struktural dan metabolit labil tidak ko-elusi di dalam sumber ion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua obat isobarik bermassa $[M+H]^+ = 300{,}1$ yang berbagi transisi $300{,}1 \to 150{,}1$ tetap dapat dibedakan jika waktu retensinya terpisah $t_{R1} = 2{,}4\,\mathrm{min}$ dan $t_{R2} = 3{,}1\,\mathrm{min}$ ($\Delta t_R = 0{,}7\,\mathrm{min}$). Latihan: hitung resolusi dasar kromatografi jika lebar puncak dasar masing-masing $0{,}25\,\mathrm{min}$ dan $0{,}31\,\mathrm{min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas arsitektur LC-MS/MS umum dalam konteks Buku 04 dan tidak membahas GC-MS (Buku 01-03). Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum mempelajari kompatibilitas pelarut (Bab 2) dan optimasi transisi MRM (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MS/MS mampu menyelesaikan seluruh masalah pemisahan sehingga mengabaikan kebutuhan resolusi kromatografi untuk isomer.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan arsitektur LC-MS/MS vs detektor optik UV/FLD</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan selektivitas, kebutuhan kromofor, dan rentang dinamis LC-MS/MS terhadap detektor UV.</p>
  <h4>Poin bahasan</h4>
  <p>Detektor UV menuntut adanya gugus kromofor dan rentan terhadap gangguan ko-elusi matriks. LC-MS/MS tidak memerlukan kromofor, menghasilkan konfirmasi struktur melalui fragmentasi, serta mampu mencapai sensitivitas pikogram per mililiter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang dinamis linear LC-MS/MS tipikal $10^3\text{–}10^5$, dibandingkan UV yang sering mencapai $10^4\text{–}10^5$ namun dengan batas deteksi lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih LC-MS/MS saat analit tidak menyerap UV, berada pada konsentrasi di bawah $1\,\mathrm{ng/mL}$, atau berada dalam matriks biologis kompleks seperti plasma dan urin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu amina alifatik terukur pada $LOQ_{\mathrm{UV}} = 200\,\mathrm{ng/mL}$ dan $LOQ_{\mathrm{LC\text{-}MS/MS}} = 0{,}5\,\mathrm{ng/mL}$, faktor peningkatan sensitivitas adalah $200 / 0{,}5 = 400\times$. Latihan: hitung faktor penguatan bila $LOQ$ turun dari $50\,\mathrm{ng/mL}$ menjadi $0{,}1\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perbandingan fungsional detektor; teori dasar absorbansi spektroskopi UV tidak dirinci. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan pemilihan LC-MS/MS pada analisis trace obat (Bab 14) dan hormon steroid (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan LC-MS/MS tanpa buffer volatil hanya karena ingin menyalin langsung metode HPLC-UV lama berbasis fosfat.</p>
  </details>

  <details>
  <summary><h3>C. Kesesuaian skala laju alir UHPLC dengan sumber ion tekanan atmosfer</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan diameter dalam kolom LC dengan laju alir optimal antarmuka ESI atau APCI.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan diameter kolom menurunkan laju alir optimal sehingga meningkatkan efisiensi desolvasi ESI. Kolom $2{,}1\,\mathrm{mm}$ ID bekerja baik pada $0{,}2\text{–}0{,}6\,\mathrm{mL/min}$, sementara kolom kapiler/nano bekerja pada rentang $\mathrm{nL/min}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penskalaan laju alir antar dua kolom berdiameter $d_1$ dan $d_2$ pada kecepatan linear sama: $F_2 = F_1 (d_2 / d_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang laju alir saat memindahkan metode dari kolom $4{,}6\,\mathrm{mm}$ ID ke $2{,}1\,\mathrm{mm}$ ID serta sesuaikan volume injeksi dan volume tunda gradien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemindahan metode dari kolom $4{,}6\,\mathrm{mm}$ ($F_1 = 1{,}0\,\mathrm{mL/min}$) ke $2{,}1\,\mathrm{mm}$ menghasilkan $F_2 = 1{,}0 \times (2{,}1/4{,}6)^2 = 0{,}208\,\mathrm{mL/min}$. Latihan: hitung laju alir setara untuk kolom $3{,}0\,\mathrm{mm}$ ID.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup kesesuaian aliran menuju antarmuka API; rincian pengemasan fase diam HPLC dibahas di Buku 02. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan efisiensi desolvasi ESI (Bab 4) dan APCI (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan kolom $4{,}6\,\mathrm{mm}$ ke $2{,}1\,\mathrm{mm}$ tanpa menurunkan laju alir sehingga tekanan balik melebihi batas sistem.</p>
  </details>

  <details>
  <summary><h3>D. Peran pemisahan gradien terhadap respons ionisasi yang bergantung pelarut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana perubahan komposisi organik selama gradien memengaruhi tegangan permukaan dan efisiensi ESI.</p>
  <h4>Poin bahasan</h4>
  <p>Pada elusi gradien fase terbalik, fraksi pelarut organik (asetonitril/metanol) meningkat sepanjang waktu. Hal ini menurunkan tegangan permukaan tetesan sehingga efisiensi ionisasi analit yang terelusi belakangan cenderung meningkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan permukaan pada $25\,^\circ\mathrm{C}$: air murni $72{,}0\,\mathrm{mN/m}$, metanol $22{,}1\,\mathrm{mN/m}$, dan asetonitril $28{,}7\,\mathrm{mN/m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan standar internal berlabel isotop yang terelusi bersamaan dengan analit agar perbedaan efisiensi desolvasi sepanjang gradien terkompensasi sempurna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika eluen berubah dari $10\%$ metanol ($\gamma \approx 56\,\mathrm{mN/m}$) menjadi $90\%$ metanol ($\gamma \approx 24\,\mathrm{mN/m}$), penurunan tegangan permukaan mencapai $(56-24)/56 = 57\%$. Latihan: jelaskan mengapa elusi isokratik kadang lebih mudah dikalibrasi bila tidak tersedia standar internal isotop.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dampak komposisi pelarut terhadap respons sumber ion LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar bagi pemilihan buffer volatil (Bab 2) dan kontrol efek matriks (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan standar eksternal yang terelusi jauh berbeda waktu retensinya dari analit pada metode gradien curam.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja kuantifikasi menyeluruh dari injeksi hingga pelaporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan tahapan kritis integritas data pada analisis bioanalitik berbasis LC-MS/MS.</p>
  <h4>Poin bahasan</h4>
  <p>Rangkaian analisis mencakup preparasi sampel ber-IS, pemisahan LC, ionisasi ESI/APCI, fragmentasi MRM di QqQ, integrasi luas puncak otomatis, perhitungan rasio $A_{\mathrm{analit}}/A_{\mathrm{IS}}$, serta evaluasi QC terhadap kriteria penerimaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi terhitung diperoleh dari kurva kalibrasi tervalidasi: $C = \frac{(A_{\mathrm{analit}}/A_{\mathrm{IS}}) - b}{a}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan urutan injeksi standar: blangko ganda, blangko+IS, kurva kalibrasi bertingkat, sampel QC rendah-sedang-tinggi, sampel uji, dan QC penutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas puncak analit $124\,000$, luas puncak IS $62\,000$, gradien $a = 0{,}040\,\mathrm{mL/ng}$, dan intersep $b = 0{,}00$, maka rasio $2{,}00$ menghasilkan $C = 2{,}00 / 0{,}040 = 50{,}0\,\mathrm{ng/mL}$. Latihan: hitung konsentrasi bila $A_{\mathrm{analit}} = 93\,000$, $A_{\mathrm{IS}} = 62\,000$, $a = 0{,}030$, dan $b = 0{,}06$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan peta utuh alur kerja kuantifikasi LC-MS/MS sebelum masuk ke rincian validasi ICH M10 (Bab 12). Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum keterkaitan antar Bab 2 hingga Bab 19 di dalam Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan injeksi blangko setelah sampel konsentrasi tinggi sehingga carryover tidak terdeteksi sejak dini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persyaratan Fase Gerak, Buffer Volatil, dan Kompatibilitas MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemilihan pelarut organik, aditif asam/basa, dan buffer volatil agar sumber ion tidak tersumbat atau mengalami penekanan sinyal.</p>

  <details>
  <summary><h3>A. Pemilihan metanol vs asetonitril dalam sistem LC-MS/MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi ionisasi, tekanan balik, dan selektivitas antara metanol dan asetonitril.</p>
  <h4>Poin bahasan</h4>
  <p>Metanol adalah pelarut protik yang membantu transfer proton pada mode ESI positif namun menghasilkan viskositas dan tekanan balik lebih tinggi ketika dicampur air. Asetonitril memberi efisiensi kromatografi lebih tinggi dan viskositas lebih rendah tetapi bersifat aprotik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada campuran air:organik $50:50$ ($25\,^\circ\mathrm{C}$), viskositas metanol-air sekitar $1{,}8\,\mathrm{cP}$ sedangkan asetonitril-air sekitar $0{,}9\,\mathrm{cP}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keduanya saat pengembangan metode: gunakan asetonitril untuk waktu lari singkat dan puncak tajam; uji metanol bila respons protonasi analit basa terlalu rendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu kolom menghasilkan tekanan balik $360\,\mathrm{bar}$ dengan campuran $50\%$ metanol, peralihan ke $50\%$ asetonitril pada laju sama dapat menurunkan tekanan menjadi sekitar $360 \times (0{,}9/1{,}8) = 180\,\mathrm{bar}$. Latihan: sebutkan pelarut organik yang cenderung lebih baik mendukung protonasi molekul basa lemah pada ESI+.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada kompatibilitas pelarut dengan antarmuka MS; rincian segitiga selektivitas Snyder dibahas di Buku 02. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan tekanan dan efisiensi nebulisasi pada sumber ESI (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kualitas pelarut HPLC biasa yang mengandung pengotor plastik/natrium tinggi alih-alih grade LC-MS.</p>
  </details>

  <details>
  <summary><h3>B. Aditif asam volatil: asam format, asam asetat, dan bahaya TFA</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konsentrasi optimal aditif asam serta menjelaskan fenomena penekanan sinyal oleh TFA.</p>
  <h4>Poin bahasan</h4>
  <p>Asam format ($0{,}05\text{–}0{,}1\%\,\mathrm{v/v}$) dan asam asetat ($0{,}1\text{–}0{,}5\%$) merupakan standar emas untuk ESI positif karena volatil dan menyediakan proton. Asam trifluoroasetat (TFA) membentuk pasangan ion kuat yang menekan ionisasi ESI terutama pada mode negatif hingga $>80\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada konsentrasi $0{,}1\%\,\mathrm{v/v}$, asam format memberikan konsentrasi molar sekitar $26{,}5\,\mathrm{mM}$ ($pH \approx 2{,}7$ dalam air).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari TFA dalam metode LC-MS/MS kuantitatif sensitivitas tinggi; jika TFA mutlak dibutuhkan untuk bentuk puncak peptida, turunkan ke $0{,}01\text{–}0{,}05\%$ atau ganti dengan asam difluoroasetat/format.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penggantian TFA $0{,}1\%$ ke asam format $0{,}1\%$ menaikkan area sinyal analit dari $15\,000$ menjadi $180\,000$, penguatan sinyal mencapai $180\,000 / 15\,000 = 12\times$. Latihan: hitung molaritas larutan asam format $0{,}05\%\,\mathrm{v/v}$ jika densitas $1{,}22\,\mathrm{g/mL}$ dan $BM = 46{,}03\,\mathrm{g/mol}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas dampak kimia aditif terhadap ionisasi LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan pengurangan efek matriks (Bab 9) dan bioanalisis peptida (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan TFA $0{,}1\%$ di mode ESI negatif lalu heran mengapa seluruh sinyal asam karboksilat hilang.</p>
  </details>

  <details>
  <summary><h3>C. Buffer volatil: amonium format, amonium asetat, dan amonium bikarbonat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sistem buffer volatil pH terkendali untuk menjaga kestabilan waktu retensi tanpa meninggalkan kerak garam.</p>
  <h4>Poin bahasan</h4>
  <p>Buffer non-volatil (fosfat, borat, sitrat, Tris) mengendap di ujung kapiler dan lubang skimmer sehingga merusak sensitivitas. Buffer volatil berbasis garam amonium ($2\text{–}10\,\mathrm{mM}$) menguap bersama pelarut saat proses desolvasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kapasitas buffer efektif: amonium format ($\mathrm{p}K_a$ asam format $3{,}75$, optimal $pH\,2{,}8\text{–}4{,}8$); amonium asetat ($\mathrm{p}K_a\,4{,}76$, optimal $pH\,3{,}8\text{–}5{,}8$); amonium bikarbonat ($\mathrm{p}K_a\,6{,}35$ dan $9{,}25$ untuk $pH$ netral/basa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga konsentrasi buffer serendah mungkin ($2\text{–}5\,\mathrm{mM}$ sering sudah memadai) agar tetap menstabilkan bentuk puncak sekaligus meminimalkan penekanan ion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuat $1\,\mathrm{L}$ buffer amonium format $5\,\mathrm{mM}$ ($BM = 63{,}06\,\mathrm{g/mol}$), massa padatan yang ditimbang adalah $0{,}005 \times 63{,}06 = 0{,}315\,\mathrm{g}$. Latihan: hitung massa amonium asetat ($BM = 77{,}08\,\mathrm{g/mol}$) untuk $500\,\mathrm{mL}$ larutan $10\,\mathrm{mM}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan buffer volatil MS-kompatibel; metode katup pengalih (divert valve) dibahas di subbab E. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keawetan sumber ion pada uji rutin klinik (Bab 17) dan doping (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat buffer amonium asetat $100\,\mathrm{mM}$ dengan anggapan lebih pekat selalu lebih baik, padahal sinyal ESI justru merosot tajam.</p>
  </details>

  <details>
  <summary><h3>D. Dampak aditif terhadap mode ion negatif dan ionisasi amonium aduk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan fase gerak untuk analit netral (glikan, lipid, steroid) dan analit asam pada mode negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam mode ESI negatif, asam kuat menekan deprotonasi analit asam lemah; penggunaan $0{,}1\%$ amonia encer, $2\text{–}5\,\mathrm{mM}$ amonium asetat, atau amonium fluorida ($0{,}1\text{–}1\,\mathrm{mM}$) sering meningkatkan sensitivitas steroid dan pestisida secara dramatis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada analit netral tanpa situs protonasi (mis. gula/glikosida), amonium format menghasilkan puncak $[M+\mathrm{NH_4}]^+$ ($+18{,}034\,\mathrm{u}$) yang stabil untuk difragmentasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji $0{,}1\,\mathrm{mM}$ amonium fluorida untuk hormon steroid pada ESI negatif apabila respons dengan amonium format atau asam format masih lemah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan amonium fluorida pada analisis estradiol ($M = 272{,}18\,\mathrm{u}$) mempromosikan $[M-H]^-$ di $m/z\,271{,}17$ dengan peningkatan sinyal $5\text{–}20\times$. Latihan: prediksi $m/z$ ion aduk $[M+\mathrm{NH_4}]^+$ bagi molekul gula netral bermassa $M = 342{,}12\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup optimasi aditif fase gerak spesifik MS; aspek keselamatan larutan amonium fluorida mengikuti SOP laboratorium. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat relevan untuk kuantifikasi hormon steroid di laboratorium klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan metode mode ion negatif dengan asam format pekat $0{,}5\%$ sehingga menekan deprotonasi analit secara kimiawi.</p>
  </details>

  <details>
  <summary><h3>E. Larutan pembilas jarum autosampler dan pengendalian carryover</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pelarut pencuci autosampler dan katup pengalih aliran untuk mencegah kontaminasi silang.</p>
  <h4>Poin bahasan</h4>
  <p>Senyawa sangat lipofilik atau basa kuat sering menempel pada permukaan logam/PEEK injektor autosampler. Penggunaan campuran pelarut organik tinggi dengan sedikit asam/basa serta katup pengalih (divert valve) pada menit awal/akhir elusi melindungi sumber MS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penerimaan carryover berdasarkan ICH M10: respons pada sampel blangko pasca-ULOQ tidak boleh melebihi $20\%$ dari respons analit pada LLOQ (dan $5\%$ dari IS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arahkan aliran eluen $0{,}5\text{–}1{,}0\,\mathrm{menit}$ pertama (tempat garam anorganik terelusi) ke saluran limbah melalui katup pengalih sebelum masuk ke sumber ion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas puncak LLOQ adalah $2500$ hitungan, maka batas maksimum carryover pada blangko tepat setelah standar ULOQ adalah $0{,}20 \times 2500 = 500$ hitungan. Latihan: hitung persen carryover bila blangko pasca-ULOQ menunjukkan luas $180$ terhadap LLOQ $1200$ dan tentukan status lulusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada perlindungan antarmuka LC-MS/MS; detail troubleshooting mekanis autosampler diulas di Bab 20. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung berhubungan dengan evaluasi carryover pada Bab 13 dan validasi ICH M10 (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan puncak garam tak tertahan ($t_0$) langsung ke sumber ion sehingga mengotori skimmer setiap injeksi sampel plasma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Optimasi Pemisahan Kromatografi Cair untuk Deteksi MS/MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menekankan strategi pemisahan LC yang secara khusus ditujukan untuk mempercepat siklus analisis dan memisahkan isomer isobarik di depan QqQ.</p>

  <details>
  <summary><h3>A. Pemisahan isomer konstitusional dan diastereomer isobarik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pemisahan LC mutlak diperlukan saat MS/MS tidak dapat membedakan isomer.</p>
  <h4>Poin bahasan</h4>
  <p>Isomer posisi seperti morfin dan hidromorfon ($[M+H]^+ = 286{,}1$) atau leusin dan isoleusin ($[M+H]^+ = 132{,}1$) memiliki massa eksak identik dan sering berbagi transisi MRM serupa. Kromatografi cair menjadi satu-satunya penentu identitasnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target resolusi kromatografi antara dua isomer kritis minimal $R_s \ge 1{,}5$ agar tidak terjadi tumpang tindih integrasi luas puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eksplorasi fase diam alternatif (PFP, fenil-heksil, atau bifenil) selain C18 standar bila dua isomer kritis masih ko-elusi pada gradien metanol/asetonitril.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua isomer dengan $t_{R1} = 4{,}10\,\mathrm{min}$, $t_{R2} = 4{,}50\,\mathrm{min}$, dan lebar setengah tinggi $w_{0{,}5} = 0{,}10\,\mathrm{min}$ masing-masing memiliki $R_s = 1{,}18 \times (4{,}50-4{,}10)/(0{,}10+0{,}10) = 2{,}36$ (terpisah penuh). Latihan: hitung $R_s$ bila $\Delta t_R = 0{,}18\,\mathrm{min}$ dan kedua $w_{0{,}5} = 0{,}09\,\mathrm{min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan interaksi resolusi LC terhadap akurasi MRM; dasar teori van Deemter dirinci di Buku 02. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah positif palsu dalam skrining forensik dan doping (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan waktu lari ultra-pendek ($<1\,\mathrm{min}$) untuk obat-obat isobarik sehingga puncak metabolit dan induk menyatu.</p>
  </details>

  <details>
  <summary><h3>B. Kromatografi HILIC untuk analit sangat polar pada LC-MS/MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan mode HILIC untuk menahan molekul hidrofilik yang terelusi di t0 pada fase terbalik C18.</p>
  <h4>Poin bahasan</h4>
  <p>Analit sangat polar seperti asam amino, nukleosida, metformin, dan metabolit konjugat sulfat/glukuronida sulit tertahan di C18. Mode HILIC memakai fase diam polar dan fase gerak organik tinggi ($70\text{–}95\%$ asetonitril) yang justru sangat menguntungkan efisiensi desolvasi ESI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada HILIC, peningkatan persentase air mempercepat elusi analit (kebalikan dari fase terbalik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pelarut sampel memiliki kandungan organik tinggi (mis. $\ge 70\%$ asetonitril) sebelum disuntikkan ke kolom HILIC guna mencegah pelebaran puncak akibat pelarut terlalu kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan asetonitril dari $20\%$ (C18) menjadi $85\%$ (HILIC) menurunkan tegangan permukaan eluen sehingga sensitivitas ESI analit polar sering meningkat $3\text{–}10\times$. Latihan: jelaskan mengapa injeksi ekstrak plasma berpelarut air $100\%$ merusak bentuk puncak di kolom HILIC.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penerapan praktis HILIC untuk deteksi ESI-MS/MS; klasifikasi detail fase diam polar dirinci di Buku 02. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi strategi utama analisis biomarker endogen polar (Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan waktu ekuilibrasi gradien terlalu pendek pada HILIC sehingga waktu retensi bergeser dari injeksi ke injeksi.</p>
  </details>

  <details>
  <summary><h3>C. Desain gradien cepat dan keseimbangan waktu siklus total</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan kemiringan gradien, pencucian organik tinggi, dan waktu re-ekuilibrasi kolom.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam bioanalisis berkapasitas tinggi, waktu lari sering dibatasi $2\text{–}6\,\mathrm{menit}$ per sampel. Setiap gradien memerlukan tiga tahap: penahanan awal, ramp analitik, pencucian $95\text{–}98\%$ organik untuk membuang fosfolipid, dan re-ekuilibrasi kembali ke kondisi awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume re-ekuilibrasi kolom tipikal $3\text{–}5$ kali volume kosong kolom ($V_0$): $t_{\mathrm{eq}} \approx (3\text{–}5) \times V_0 / F$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kolom UHPLC pendek ($50\text{–}100\,\mathrm{mm}$) berpartikel sub-$2\,\mu\mathrm{m}$ atau core-shell $2{,}6\,\mu\mathrm{m}$ untuk menjaga resolusi tinggi pada laju analisis cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kolom $2{,}1 \times 50\,\mathrm{mm}$ dengan $V_0 \approx 0{,}10\,\mathrm{mL}$ pada laju alir $0{,}40\,\mathrm{mL/min}$, waktu re-ekuilibrasi $4\,V_0$ membutuhkan $(4 \times 0{,}10)/0{,}40 = 1{,}0\,\mathrm{min}$. Latihan: hitung waktu re-ekuilibrasi $5\,V_0$ jika $V_0 = 0{,}15\,\mathrm{mL}$ dan laju alir $0{,}50\,\mathrm{mL/min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada throughput LC-MS/MS; optimasi gradien teoritis HPLC penuh dibahas di Buku 02. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kapasitas sampel harian di laboratorium DMPK (Bab 14–15) dan klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan langkah pencucian organik tinggi pada sampel plasma sehingga fosfolipid menumpuk dan menekan sinyal sampel berikutnya.</p>
  </details>

  <details>
  <summary><h3>D. Meminimalkan volume mati pasca-kolom untuk menjaga ketajaman puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pengaruh panjang dan diameter dalam tubing penghubung dari kolom menuju antarmuka MS.</p>
  <h4>Poin bahasan</h4>
  <p>Puncak UHPLC berlebar $3\text{–}6\,\mathrm{detik}$ sangat sensitif terhadap pelebaran pita ekstra-kolom (extra-column band broadening). Tubing berdiameter lebar atau konektor longgar sebelum sumber ESI/APCI mengencerkan puncak dan menurunkan rasio $S/N$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume internal silinder tubing: $V = \pi (d/2)^2 L$. Pemakaian tubing $0{,}10\,\mathrm{mm}$ ID jauh lebih baik dibanding $0{,}25\,\mathrm{mm}$ ID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tubing PEEK atau baja tahan karat berdiameter $0{,}075\text{–}0{,}10\,\mathrm{mm}$ ID sependek mungkin antara keluaran kolom, katup pengalih, dan probe MS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tubing $0{,}25\,\mathrm{mm}$ ID sepanjang $50\,\mathrm{cm}$ memiliki volume $24{,}5\,\mu\mathrm{L}$, sedangkan tubing $0{,}10\,\mathrm{mm}$ ID sepanjang $50\,\mathrm{cm}$ hanya $3{,}9\,\mu\mathrm{L}$ ($6{,}25\times$ lebih kecil). Latihan: hitung volume tubing $0{,}13\,\mathrm{mm}$ ID sepanjang $40\,\mathrm{cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada sambungan kritis menuju sumber ion LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Berpengaruh langsung terhadap lebar puncak dan kebutuhan waktu dwell MRM (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran kolom UHPLC $2{,}1\,\mathrm{mm}$ ke MS menggunakan tubing $0{,}5\,\mathrm{mm}$ ID sisa sistem HPLC lama.</p>
  </details>

  <details>
  <summary><h3>E. Penghindaran ko-elusi fosfolipid plasma dan elusi terpisah matriks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi puncak fosfolipid plasma yang memicu penekanan ion dan mengatur jendela retensi analit.</p>
  <h4>Poin bahasan</h4>
  <p>Fosfolipid endogen (terutama fosfatidilkolin) hadir pada kadar $\mathrm{mg/mL}$ dalam plasma dan terelusi di ujung gradien fase terbalik. Memantau transisi fosfolipid ($m/z\,184$ sebagai produk umum) saat pengembangan metode memungkinkan pergeseran retensi analit keluar dari zona bahaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Puncak penanda fosfolipid klasik pada ESI+ meliputi transisi $496 \to 184$ (LPC 16:0), $524 \to 184$ (LPC 18:0), dan $758 \to 184$ (PC 34:2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan sementara transisi $m/z\,X \to 184$ ke metode MRM saat uji pengembangan, lalu ubah gradien atau gunakan preparasi SPE/PPT penghilang fosfolipid bila terjadi tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika analit terelusi di $t_R = 3{,}4\,\mathrm{min}$ bertepatan dengan puncak besar $496 \to 184$ ($3{,}3\text{–}3{,}6\,\mathrm{min}$), mengubah komposisi awal agar analit bergeser ke $2{,}2\,\mathrm{min}$ dapat memulihkan sinyal hingga $2\text{–}5\times$. Latihan: jelaskan mengapa transisi $m/z\,184$ berguna sebagai alat diagnostik universal untuk plasma.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan ko-elusi matriks di sisi LC; uji kuantitatif efek matriks diulas penuh pada Bab 9. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemisahan kromatografi (Bab 3) dengan preparasi sampel (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengembangkan metode bioanalisis hanya menggunakan standar murni dalam pelarut tanpa pernah memetakan elusi fosfolipid matriks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Antarmuka ESI pada Sistem LC-MS/MS: Aliran, Tegangan, dan Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyetelan parameter sumber ion ESI agar desolvasi berjalan optimal pada laju alir LC-MS/MS.</p>

  <details>
  <summary><h3>A. Penalaan tegangan kapiler semprot (spray voltage) pada mode positif dan negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tegangan semprot ideal untuk membentuk kerucut Taylor stabil tanpa pelepasan korona.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan semprot ESI tipikal berkisar $+3{,}0\text{–}5{,}0\,\mathrm{kV}$ pada mode positif dan $-2{,}5\text{–}4{,}5\,\mathrm{kV}$ pada mode negatif. Tegangan terlalu rendah mengganggu pembentukan kabut tetesan halus; tegangan terlalu tinggi memicu pelepasan korona yang meningkatkan derau latar dan degradasi jarum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gejala korona lebih sering muncul pada mode negatif ketika kandungan air sangat tinggi atau terdapat pelarut terhalogenasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai tegangan semprot dalam kenaikan $0{,}5\,\mathrm{kV}$ saat infusi atau aliran LC representatif untuk mencari puncak plateau rasio $S/N$ tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada optimasi mode positif, jika sinyal meningkat dari $1{,}5\,\mathrm{kV}$ ke $3{,}5\,\mathrm{kV}$ lalu stabil hingga $4{,}5\,\mathrm{kV}$ namun derau naik di $5{,}0\,\mathrm{kV}$, tegangan optimal ditetapkan di $3{,}5\text{–}4{,}0\,\mathrm{kV}$. Latihan: sebutkan dua tanda visual atau spektral terjadinya pelepasan korona pada sumber ESI.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada optimasi operasional ESI pada LC-MS/MS; teori dasar Rayleigh sudah dibahas di Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter sumber pertama yang ditala sebelum gas pengering (subbab B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan $+5{,}5\,\mathrm{kV}$ secara bawaan pada mode negatif sehingga memicu loncatan busur di antara ujung jarum dan pelat masuk.</p>
  </details>

  <details>
  <summary><h3>B. Gas nebulisasi (GS1), gas pemanas/pengering (GS2), dan suhu sumber</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeimbangkan laju alir gas nitrogen untuk menguapkan seluruh pelarut tanpa meniup kabut keluar dari jalur hisap.</p>
  <h4>Poin bahasan</h4>
  <p>Gas nebulisasi membantu memecah cairan menjadi tetesan awal, sedangkan gas pemanas ($250\text{–}600\,^\circ\mathrm{C}$ di blok pemanas) mempercepat penguapan pelarut pada laju alir LC menengah hingga tinggi ($0{,}2\text{–}1{,}0\,\mathrm{mL/min}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai panduan umum, laju alir lebih tinggi dan persentase air lebih tinggi menuntut suhu gas pemanas dan tekanan gas lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan optimasi gas dan suhu secara bertahap pada komposisi pelarut tempat analit benar-benar terelusi (bukan pada $50:50$ acak jika analit terelusi di $90\%$ air).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat laju alir meningkat dari $0{,}2\,\mathrm{mL/min}$ ke $0{,}6\,\mathrm{mL/min}$, beban pelarut yang harus diuapkan naik $3\times$ sehingga suhu gas pemanas umumnya perlu dinaikkan dari $\sim 300\,^\circ\mathrm{C}$ menjadi $\sim 450\text{–}500\,^\circ\mathrm{C}$. Latihan: jelaskan risiko menaikkan suhu sumber terlalu tinggi terhadap senyawa termolabil seperti glukuronida.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada parameter operasional gas pengering antarmuka API; spesifikasi unit tekanan gas (psi vs L/min) bervariasi antar vendor. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kehilangan sensitivitas akibat tetesan tidak kering di pintu masuk vakum (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel suhu sumber $600\,^\circ\mathrm{C}$ untuk analit konjugat sulfat atau glukuronida sehingga terjadi penguraian termal menjadi aglikon di dalam sumber.</p>
  </details>

  <details>
  <summary><h3>C. Posisi probe kapiler, jarak terhadap orifice, dan arah semprotan ortogonal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur geometri posisi jarum ESI terhadap saluran masuk analisator guna meminimalkan kontaminasi garam.</p>
  <h4>Poin bahasan</h4>
  <p>Sebagian besar sumber ESI modern memakai geometri ortogonal (menyemprot menyamping di depan orifice) agar tetesan besar bermuatan netral dan partikel garam non-volatil terlempar ke saluran pembuangan sementara ion kecil ditarik masuk oleh medan listrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggeser posisi probe sedikit lebih jauh dari orifice sering menurunkan sedikit sinyal absolut tetapi meningkatkan rasio $S/N$ pada matriks kotor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat koordinat posisi mikrometer probe ($x, y$) saat metode tervalidasi agar hasil analisis tetap konsisten pasca pembersihan sumber ion.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pergeseran probe sejauh $1{,}0\,\mathrm{mm}$ menurunkan sinyal analit dari $100\,000$ menjadi $85\,000$ namun menurunkan derau latar dari $5000$ menjadi $1500$, maka $S/N$ justru melonjak dari $20$ menjadi $56{,}7$ ($2{,}8\times$ lebih baik). Latihan: hitung perubahan $S/N$ jika sinyal turun $10\%$ sementara derau turun $50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas optimasi geometri fisik dasar sumber ESI ortogonal; rancangan paten sumber tidak dirinci. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan stabilitas sinyal jangka panjang pada sampel plasma dan urin (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mendorong ujung jarum ESI terlalu dekat ke orifice sehingga menumpuk kerak garam dan menaikkan arus latar dalam beberapa puluh injeksi.</p>
  </details>

  <details>
  <summary><h3>D. Fragmentasi dini di dalam sumber (in-source CID) dan optimasi tegangan kerucut</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dan mengendalikan pemecahan prematur analit termolabil/aduk di zona tekanan menengah sumber ion.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih potensial antara lubang orifice (sampling cone) dan skimmer (declustering potential / cone voltage) mempercepat ion melintasi gas sisa. Tegangan terlalu tinggi memecah ion $[M+H]^+$ menjadi fragmen atau memecah konjugat glukuronida kembali menjadi obat induk sebelum mencapai Q1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada studi metabolit, pemecahan in-source metabolit glukuronida ($M+176\,\mathrm{u}$) yang ko-elusi atau berdekatan dengan obat induk dapat menimbulkan bias positif palsu pada kuantifikasi obat induk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan tegangan declustering/cone ke level lembut agar puncak $[M+H]^+$ maksimal tanpa menghasilkan puncak fragmen $[M+H-\mathrm{H_2O}]^+$ yang tak terkendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu konjugat glukuronida ($m/z\,450$) terelusi di $2{,}1\,\mathrm{min}$ dan pecah $15\%$ di sumber menjadi ion obat induk ($m/z\,274$), maka pada laju produksi $1000\,\mathrm{ng/mL}$ glukuronida timbul sinyal palsu setara $150\,\mathrm{ng/mL}$ obat induk. Latihan: sebutkan dua cara memastikan apakah puncak di $2{,}1\,\mathrm{min}$ berasal dari obat induk atau in-source CID metabolit.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi analisis metabolit DMPK (Bab 15). Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan kuantifikasi antara obat induk dan metabolit konjugat (Bab 14–15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan declustering potential setinggi mungkin tanpa memeriksa apakah metabolit labil ikut terfragmentasi di sumber ion.</p>
  </details>

  <details>
  <summary><h3>E. Peralihan polaritas cepat (fast polarity switching) dalam satu injeksi LC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur jeda stabilisasi polaritas agar analit positif dan negatif dapat diukur serentak tanpa kehilangan titik data.</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen QqQ modern mampu mengganti polaritas tegangan semprot ESI, lensa, dan dinoda konversi dalam waktu $5\text{–}25\,\mathrm{ms}$. Hal ini memungkinkan pemantauan panel gabungan obat basa (ESI+) dan asam (ESI-) dalam satu kali jalan kromatografi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu siklus gabungan mencakup jumlah waktu dwell positif, waktu dwell negatif, dan waktu jeda perpindahan polaritas ($t_{\mathrm{switch}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua transisi positif bersama-sama dan semua transisi negatif bersama-sama dalam satu blok jendela agar pergantian polaritas hanya terjadi dua kali per siklus (bukan di setiap transisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ada 10 transisi positif (dwell $10\,\mathrm{ms}$) dan 10 transisi negatif (dwell $10\,\mathrm{ms}$) dengan $t_{\mathrm{switch}} = 20\,\mathrm{ms}$ (dua kali per siklus), total siklus $T = 200 + 40 = 240\,\mathrm{ms}$. Jika berganti di tiap transisi (20 kali), siklus membengkak menjadi $200 + 400 = 600\,\mathrm{ms}$. Latihan: hitung total waktu siklus jika 15 transisi positif + 5 negatif dikelompokkan dengan dwell $8\,\mathrm{ms}$ dan $t_{\mathrm{switch}} = 15\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penjadwalan akuisisi dua polaritas QqQ modern. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Efisien untuk skrining multi-kelas pada klinik dan doping (Bab 17–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan polaritas berganti bolak-balik pada setiap transisi secara acak sehingga waktu siklus membengkak dan menggerus sensitivitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Antarmuka APCI dan Perbandingan Pemilihan Sumber pada LC-MS/MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyetelan praktis APCI pada sistem LC-MS/MS serta kerangka keputusan untuk beralih antara ESI dan APCI.</p>

  <details>
  <summary><h3>A. Optimasi suhu vaporizer dan arus jarum korona pada APCI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan suhu penguapan optimal dan arus lucutan korona untuk memaksimalkan sinyal analit tanpa pirolisis.</p>
  <h4>Poin bahasan</h4>
  <p>Vaporizer keramik APCI umumnya disetel pada $350\text{–}500\,^\circ\mathrm{C}$ guna menguapkan seluruh eluen LC secara instan. Arus jarum korona tipikal berkisar $2\text{–}5\,\mu\mathrm{A}$ dan mengionisasi gas pembawa/uap pelarut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu vaporizer lebih tinggi diperlukan saat menggunakan fase gerak dominan air dan laju alir tinggi ($0{,}8\text{–}1{,}5\,\mathrm{mL/min}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau sinyal analit pada beberapa titik suhu ($300, 350, 400, 450, 500\,^\circ\mathrm{C}$); hentikan kenaikan bila sinyal mulai menurun atau fragmen dekomposisi termal muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu steroid netral memberikan intensitas $40\,000$ pada $300\,^\circ\mathrm{C}$, $125\,000$ pada $400\,^\circ\mathrm{C}$, dan turun menjadi $60\,000$ pada $500\,^\circ\mathrm{C}$ akibat degradasi, suhu optimal adalah $400\,^\circ\mathrm{C}$. Latihan: sebutkan dampak penumpukan kerak karbon pada ujung jarum korona terhadap stabilitas sinyal.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyetelan operasional APCI LC-MS/MS; prinsip reaksi ion-molekul dasar telah diulas di Buku 03. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap langsung pembahasan antarmuka ESI (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan APCI pada suhu $200\,^\circ\mathrm{C}$ sehingga cairan menetes keluar dari vaporizer tanpa menguap penuh.</p>
  </details>

  <details>
  <summary><h3>B. Kesesuaian laju alir fase normal dan fase terbalik pada APCI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fleksibilitas APCI terhadap pelarut non-polar seperti heksana dan etil asetat.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan ESI yang memerlukan pelarut polar konduktif agar membentuk kerucut Taylor, APCI dapat bekerja langsung pada eluen fase normal non-polar (heksana, diklorometana, isopropanol) dan laju alir tinggi ($0{,}5\text{–}2{,}0\,\mathrm{mL/min}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan pelarut hidrokarbon mudah terbakar bersama udara di suhu $450\,^\circ\mathrm{C}$ menuntut penggunaan gas nitrogen murni sebagai nebulizer dan gas pengering.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan suplai gas nitrogen kering selalu bertekanan cukup sebelum memanaskan vaporizer saat menjalankan metode fase normal pada APCI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laju alir $1{,}0\,\mathrm{mL/min}$ heksana pada kolom $4{,}6\,\mathrm{mm}$ ID dapat disalurkan langsung ke APCI tanpa pemisah aliran (splitter), sedangkan ESI memerlukan pemisah aliran $1:5$ hingga $1:10$. Latihan: hitung fraksi aliran yang masuk ke ESI jika dipakai pemisah aliran $1:9$ dari laju $1{,}0\,\mathrm{mL/min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan keunggulan APCI pada pelarut organik non-polar; rincian keselamatan laboratorium umum diasumsikan terpenuhi. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna untuk analisis vitamin larut lemak dan steroid netral (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan udara tekan mengandung oksigen sebagai gas nebulizer pada APCI bersuhu tinggi bersama pelarut heksana.</p>
  </details>

  <details>
  <summary><h3>C. Ketahanan relatif APCI terhadap garam dan penekanan ion matriks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tingkat efek matriks antara ESI dan APCI pada ekstrak plasma dan makanan.</p>
  <h4>Poin bahasan</h4>
  <p>Ionisasi APCI terjadi di fase gas pasca-penguapan penuh sehingga kompetisi permukaan tetesan bermuatan yang mendominasi ESI jauh berkurang. Oleh sebab itu, efek matriks fosfolipid dan garam pada APCI umumnya lebih ringan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam studi komparatif ekstrak plasma, nilai variasi efek matriks ($CV\,ME$) sering berada di bawah $10\text{–}15\%$ untuk APCI berbanding $20\text{–}50\%$ untuk ESI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji APCI sebagai strategi pemecahan masalah apabila pengembangan metode ESI gagal memenuhi kriteria matriks ICH M10 meskipun preparasi sampel telah diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ekstrak urin menghasilkan rasio $ME = -52\%$ pada ESI dan $ME = -9\%$ pada APCI untuk analit yang sama, APCI meningkatkan sinyal bersih relatif sebesar $91/48 \approx 1{,}9\times$. Latihan: hitung nilai rasio matriks ($MF$) jika sinyal di matriks $88\,000$ dan di pelarut $100\,000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup perbandingan efek matriks lintas sumber; pengujian kuantitatif matriks dirinci di Bab 9. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi senjata pemecahan masalah bagi sampel bioanalitik kotor (Bab 9 dan Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap APCI tidak membutuhkan pembersihan sampel plasma sama sekali sehingga saluran vaporizer cepat tersumbat padatan protein.</p>
  </details>

  <details>
  <summary><h3>D. Ionisasi negatif APCI untuk senyawa nitro, terhalogenasi, dan fenol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan penangkapan elektron dan transfer proton negatif pada APCI untuk selektivitas tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam mode negatif APCI, elektron sekunder dari pelepasan korona dan ion $\mathrm{O_2^{-\bullet}}$ (dari jejak udara) membantu membentuk ion $M^{-\bullet}$, $[M-H]^-$, atau aduk $[M+\mathrm{Cl}]^-$. Pendekatan ini memberi sensitivitas tinggi untuk steroid teresterifikasi, bahan peledak, dan fenol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembentukan $[M-H]^-$ terjadi spontan apabila afinitas proton fase gas anion $[M-H]^-$ lebih rendah dibanding anion pereaksi pelarut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi jenis aditif pelarut (mis. tanpa aditif, asetat encer, atau format) karena sedikit perbedaan asam bisa menggeser rasio $M^{-\bullet}$ terhadap $[M-H]^-$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Senyawa pentaklorofenol ($M = 264\,\mathrm{u}$ untuk $^{35}\mathrm{Cl}_5$) terdeprotonasi menghasilkan $[M-H]^-$ di $m/z\,263$ dengan puncak isotop kuat di $265$ dan $267$. Latihan: jelaskan mengapa senyawa nitroaromatik sering menghasilkan ion radikal $M^{-\bullet}$ daripada $[M-H]^-$ di APCI negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada APCI negatif pada LC-MS/MS; perbandingan dengan ECNI dibahas singkat di Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikatif untuk pengujian residu lingkungan dan toksikologi forensik (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih mode APCI+ secara otomatis untuk senyawa asam lemah poliklorinasi tanpa menguji APCI-.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan terstruktur ESI vs APCI saat pengembangan metode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan alur keputusan berbasis berat molekul, polaritas, dan kestabilan termal untuk memilih sumber ion.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan ESI sebagai pilihan pertama untuk peptida, protein, obat bermuatan/basa kuat, serta senyawa termolabil ($M > 1000\,\mathrm{Da}$ atau $\log P < 2$). Pertimbangkan APCI segera jika analit netral, sangat lipofilik ($\log P > 3$), bermassa kecil ($<1000\,\mathrm{Da}$), dan tahan panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda khas analit butuh APCI: sinyal ESI sangat lemah/didominasi aduk natrium $[M+Na]^+$ atau tertekan parah oleh matriks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan perbandingan rasio $S/N$ antara ESI+, ESI-, APCI+, dan APCI- selama tahap kelayakan awal sebelum mengunci metode untuk validasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji saring 4 mode untuk testosteron ($M = 288{,}4\,\mathrm{Da}$, $\log P \approx 3{,}3$), jika ESI+ memberi $S/N = 45$, ESI- tidak terdeteksi, APCI+ memberi $S/N = 110$, maka APCI+ layak dipilih sebagai alternatif utama. Latihan: tentukan sumber uji prioritas untuk (a) insulin dan (b) vitamin K1 (filokuinon).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyimpulkan pilihan antarmuka sebelum beralih ke optimasi MRM (Bab 6). Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 4–5 dengan Bab 6 (Optimasi Senyawa).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melangkah ke optimasi MRM di mode ESI+ tanpa melakukan uji cepat polaritas negatif atau APCI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Optimasi Senyawa (Compound Optimization) dan Transisi MRM</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab tentang penalaan parameter MS/MS spesifik analit untuk membangun transisi MRM yang selektif dan kuat.</p>

  <details>
  <summary><h3>A. Pemilihan ion prekursor optimal di Q1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah $[M+H]^+$, $[M-H]^-$, aduk $[M+NH_4]^+$, atau ion bermuatan ganda memberi kestabilan terbaik.</p>
  <h4>Poin bahasan</h4>
  <p>Lakukan infusi langsung larutan standar ($100\text{–}1000\,\mathrm{ng/mL}$) dalam komposisi fase gerak aktual untuk merekam pindaian Q1 penuh. Pilih spesi prekursor paling melimpah dan paling stabil yang tidak rentan terhadap fluktuasi pengotor kaca (seperti $[M+Na]^+$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ion $[M+Na]^+$ sering terlalu stabil untuk difragmentasi di q2 sehingga menghasilkan fragmen produk lemah; hindari bila $[M+H]^+$ atau $[M+NH_4]^+$ tersedia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan sedikit asam format atau amonium format ke dalam larutan infusi jika aduk natrium mendominasi pindaian Q1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pindaian Q1 suatu makrolida ($M = 733\,\mathrm{u}$) menunjukkan $[M+H]^+ = 734$ ($100\%$), $[M+Na]^+ = 756$ ($60\%$), dan $[M+2H]^{2+} = 367{,}5$ ($85\%$), uji fragmentasi keduanya antara $734$ dan $367{,}5$. Latihan: hitung posisi $m/z$ ion $[M+2H]^{2+}$ dan $[M+H]^+$ untuk peptida bermassa monoisotopik $1200{,}60\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penalaan prekursor pada QqQ LC-MS/MS; prinsip ionisasi dasar telah dibahas di Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama yang menentukan keberhasilan seluruh optimasi MRM (subbab B–F).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ion aduk $[M+Na]^+$ sebagai prekursor MRM sehingga intensitas fragmen produk sangat rendah dan tidak reproduksibel.</p>
  </details>

  <details>
  <summary><h3>B. Penalaan declustering potential (DP) dan focusing voltage</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan tegangan optik masuk Q1 yang memaksimalkan arus prekursor tanpa memicu fragmentasi dini.</p>
  <h4>Poin bahasan</h4>
  <p>DP (atau cone voltage / fragmentor) mengendalikan pemecahan klaster pelarut-analit di antarmuka vakum menengah. Tegangan terlalu rendah menyisakan aduk pelarut yang menurunkan sinyal; tegangan terlalu tinggi menghancurkan prekursor sebelum masuk Q1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang umum DP untuk molekul kecil berkisar $20\text{–}100\,\mathrm{V}$, sedangkan untuk peptida bermassa besar dapat mencapai $80\text{–}150\,\mathrm{V}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai DP dari $10\,\mathrm{V}$ hingga $150\,\mathrm{V}$ dalam langkah $5\text{–}10\,\mathrm{V}$ sambil memantau intensitas prekursor pada Q1; pilih nilai tepat di tengah plateau puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal prekursor mencapai puncak $100\%$ pada DP $60\,\mathrm{V}$ lalu turun menjadi $70\%$ pada DP $100\,\mathrm{V}$ karena pemecahan in-source, menetapkan DP $55\text{–}60\,\mathrm{V}$ memberi stabilitas terbaik. Latihan: sebutkan gejala spektral bila DP terlalu rendah pada ionisasi senyawa polar berpelarut metanol/air.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada optimasi tegangan optik Q1 untuk MRM. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan pengendalian in-source CID metabolit konjugat (Bab 4.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel DP pada satu angka seragam untuk seluruh panel obat padahal molekul kecil yang rapuh membutuhkan tegangan jauh lebih rendah.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan ion produk di Q3 dan penghindaran transisi non-spesifik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih fragmen produk yang kaya informasi struktural serta menghindari kehilangan netral terlalu umum seperti air.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah prekursor dikunci di Q1, jalankan Product Ion Scan pada beberapa energi tumbukan ($10, 20, 30, 40\,\mathrm{eV}$). Pilih minimal 2–3 ion produk kuat dengan $m/z$ berbeda jauh dari prekursor. Hindari menjadikan kehilangan $\mathrm{H_2O}$ ($-18\,\mathrm{u}$) atau $\mathrm{CO_2}$ ($-44\,\mathrm{u}$) sebagai satu-satunya transisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi spesifik yang memutus kerangka inti molekul memiliki derau latar matriks jauh lebih rendah daripada transisi $[M+H]^+ \to [M+H-18]^+$ yang mudah dihasilkan banyak senyawa endogen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri prioritas pada fragmen bermassa menengah-tinggi ($m/z > 100$) yang mencerminkan gugus fungsional khas obat; catat apakah dua analit target berbagi fragmen yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk obat dengan $[M+H]^+ = 310$, jika tersedia fragmen produk $292$ ($-18$, $\mathrm{H_2O}$), $265$ ($-45$), dan $178$ ($-132$, pembelahan cincin inti), pilih $310 \to 178$ sebagai quantifier dan $310 \to 265$ sebagai qualifier. Latihan: jelaskan mengapa transisi $310 \to 292$ berisiko tinggi menghasilkan interferensi pada sampel urin.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada pemilihan transisi MRM selektif; mekanisme tumbukan CID dibahas di Buku 03. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk penentuan rasio ion pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih fragmen produk paling tinggi intensitasnya di larutan standar murni tanpa mengecek apakah transisi tersebut menghasilkan latar belakang kotor pada matriks biologis.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi energi tumbukan (CE) dan cell exit potential (CXP)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menala kurva intensitas produk terhadap energi tumbukan untuk memperoleh sinyal puncak yang stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap transisi MRM memiliki kurva lonceng (bell-shaped curve) terhadap energi tumbukan: terlalu rendah menyebabkan prekursor belum pecah, terlalu tinggi menghancurkan produk menjadi fragmen sekunder sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai energi tumbukan tipikal molekul kecil berkisar $15\text{–}45\,\mathrm{eV}$ pada gas tumbukan $\mathrm{N_2}$ atau $\mathrm{Ar}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Optimasi CE secara individual untuk setiap transisi (bahkan untuk transisi dari prekursor sama), karena fragmen ber-massa lebih kecil biasanya membutuhkan CE lebih tinggi daripada fragmen besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika transisi $310 \to 178$ memuncak pada CE $28\,\mathrm{eV}$ sementara transisi $310 \to 265$ memuncak pada CE $16\,\mathrm{eV}$, penggunaan satu CE tunggal ($22\,\mathrm{eV}$) dapat memangkas sensitivitas kedua transisi sebesar $30\text{–}40\%$. Latihan: mengapa transisi standar internal berlabel isotop stabil kadang membutuhkan sedikit penyesuaian CE atau DP?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penalaan q2-Q3 untuk setiap transisi MRM. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kepekaan batas kuantifikasi (LLOQ) pada Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai energi tumbukan tinggi secara sengaja hanya untuk menekan prekursor tanpa memperhatikan penurunan drastis intensitas produk target.</p>
  </details>

  <details>
  <summary><h3>E. Cross-talk antartransisi di dalam sel tumbukan dan solusinya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali fenomena sinyal bocor antar dua transisi berurutan yang berbagi ion produk sama.</p>
  <h4>Poin bahasan</h4>
  <p>Cross-talk terjadi ketika ion produk sisa dari transisi pertama belum sempat keluar sepenuhnya dari sel tumbukan q2 saat Q1 telah beralih ke prekursor kedua yang memantau ion produk Q3 bernilai sama (misalnya transisi analit dan SIL-IS yang berbagi produk sama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan waktu tunda antar-transisi (inter-channel delay / pause time) sebesar $2\text{–}5\,\mathrm{ms}$ biasanya memutus kebocoran cross-talk hingga $<0{,}01\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa cross-talk dengan menyuntikkan standar analit konsentrasi tinggi (ULOQ) tanpa IS dan memantau saluran IS, lalu sebaliknya. Jika terdeteksi sinyal, tambah pause time atau gunakan akselerasi aksial sel tumbukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika transisi $A: 300 \to 150$ memiliki intensitas $10^7$ hitungan dan memicu kebocoran $0{,}1\%$ ke transisi $B: 305 \to 150$, sinyal palsu $10^4$ hitungan muncul di saluran $B$ walaupun zat $B$ bernilai nol. Latihan: hitung persen cross-talk bila standar ULOQ analit ($5\times 10^6$) memicu puncak $2500$ pada saluran IS kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas fenomena instrumental q2 pada QqQ; gangguan carryover autosampler diulas di Bab 13. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan rasio $A_{\mathrm{analit}}/A_{\mathrm{IS}}$ pada kalibrasi (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel pause time $0{,}1\,\mathrm{ms}$ pada instrumen lama tanpa memverifikasi kemungkinan cross-talk antar transisi produk identik.</p>
  </details>

  <details>
  <summary><h3>F. Transisi quantifier vs qualifier dan strategi pemantauan untuk SIL-IS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan pasangan transisi utama, transisi konfirmasi, dan transisi standar internal yang seimbang.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap analit harus memiliki 1 transisi quantifier (paling sensitif dan bebas interferensi) serta minimal 1 transisi qualifier (untuk konfirmasi ion ratio). Standar internal isotop stabil (SIL-IS) idealnya menggunakan transisi analog yang bergeser sesuai posisi atom label.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika label $^{13}\mathrm{C}_3$ terletak pada bagian fragmen produk, transisi analit $300 \to 150$ berpasangan dengan IS $303 \to 153$; jika label berada pada bagian netral yang hilang, IS menjadi $303 \to 150$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak terjadi tumpang tindih isotop alami $M+1/M+2$ dari analit terhadap massa prekursor SIL-IS saat konsentrasi analit mencapai ULOQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika analit memiliki $20$ atom karbon ($M+1 \approx 22\%$, $M+2 \approx 2{,}3\%$), penggunaan label $d_2$ ($+2\,\mathrm{u}$) akan mengalami tumpang tindih signifikan dengan puncak $M+2$ analit alami. Label $^{13}\mathrm{C}_4$ ($+4\,\mathrm{u}$) atau $d_5$ ($+5\,\mathrm{u}$) jauh lebih aman. Latihan: prediksi transisi IS analog bila analit $280 \to 135$ dan keempat atom deuterium berada pada fragmen netral yang hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan optimasi MRM sebelum melangkah ke penjadwalan akuisisi (Bab 7). Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar wajib bagi perhitungan ion ratio (Bab 8) dan kalibrasi (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transisi analit dan SIL-IS yang hanya terpaut $1\text{–}2\,\mathrm{u}$ sehingga sinyal analit pekat menggelembungkan luas puncak IS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penjadwalan MRM, Waktu Dwell, dan Dinamika Puncak Kromatografi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perhitungan waktu siklus akuisisi, jumlah titik data per puncak, dan strategi penjadwalan MRM untuk panel multi-analit besar.</p>

  <details>
  <summary><h3>A. Hubungan waktu dwell, pause time, dan jumlah titik per puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu siklus maksimum agar setiap puncak kromatografi terdefinisi oleh 12–15 titik data.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap transisi MRM membutuhkan waktu pengamatan (dwell time) untuk mengumpulkan statistik ion yang stabil serta jeda elektronik (pause time) agar sinyal transisi sebelumnya meluruh. Semakin banyak transisi yang berjalan serentak, semakin panjang waktu siklus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\mathrm{cycle}} = \sum_{i=1}^{N} (t_{\mathrm{dwell},i} + t_{\mathrm{pause}})$ dan $n_{\mathrm{pts}} = W_{\mathrm{dasar}} / T_{\mathrm{cycle}}$, dengan target $n_{\mathrm{pts}} \ge 12\text{–}15$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan lebar puncak dasar ($W_{\mathrm{dasar}}$) tersempit dalam kromatogram, bagi dengan $12\text{–}15$ guna memperoleh batas atas $T_{\mathrm{cycle}}$, lalu bagi rata atau beri bobot dwell sesuai sensitivitas analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk puncak UHPLC selebar $4{,}8\,\mathrm{detik}$, waktu siklus maksimum agar mendapat $12$ titik adalah $4{,}8 / 12 = 0{,}40\,\mathrm{s}$ ($400\,\mathrm{ms}$). Jika memantau 20 transisi serentak dengan jeda $3\,\mathrm{ms}$, dwell maksimum tiap transisi adalah $(400/20) - 3 = 17\,\mathrm{ms}$. Latihan: hitung dwell maksimum jika $W_{\mathrm{dasar}} = 6{,}0\,\mathrm{s}$, target $15$ titik, 25 transisi, dan jeda $2\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dinamika akuisisi QqQ LC-MS/MS; prinsip umum waktu siklus sudah diperkenalkan di Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga presisi integrasi puncak untuk validasi akurasi dan presisi ICH M10 (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan panel 60 transisi dengan dwell $20\,\mathrm{ms}$ pada puncak selebar $4\,\mathrm{detik}$ sehingga hanya memperoleh 3 titik data per puncak.</p>
  </details>

  <details>
  <summary><h3>B. Penjadwalan MRM berdasarkan jendela waktu retensi (Scheduled MRM)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan jendela waktu retensi sempit untuk meningkatkan dwell time pada panel ratusan analit.</p>
  <h4>Poin bahasan</h4>
  <p>Scheduled MRM (atau Dynamic MRM) hanya mengaktifkan transisi suatu analit dalam jendela waktu sempit di sekitar waktu retensinya (mis. $t_R \pm 0{,}3\text{–}0{,}5\,\mathrm{menit}$). Dengan cara ini, meskipun total panel berisi 300 transisi, jumlah transisi aktif bersamaan (concurrency) tetap rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika total waktu lari $10\,\mathrm{menit}$ dan jendela deteksi $\pm 0{,}5\,\mathrm{min}$ ($1{,}0\,\mathrm{min}$ lebar total), rata-rata transisi aktif sekaligus hanya sekitar $10\%$ dari total transisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan lebar jendela cukup longgar guna menoleransi sedikit pergeseran waktu retensi antar-batch ($\pm 0{,}2\text{–}0{,}4\,\mathrm{min}$) serta pantau terus tren $t_R$ melalui SST harian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada panel 200 transisi dengan distribusi merata dalam 10 menit dan jendela $1{,}0\,\mathrm{min}$, rata-rata hanya $\sim 20$ transisi aktif bersamaan. Dibandingkan tanpa penjadwalan, dwell time dapat dinaikkan $10\times$ (mis. dari $2\,\mathrm{ms}$ ke $20\,\mathrm{ms}$). Latihan: hitung perkiraan concurrency maksimum jika 60 analit terelusi dalam rentang $2\text{–}5\,\mathrm{min}$ dengan jendela deteksi $0{,}6\,\mathrm{min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep penjadwalan dinamis QqQ; implementasi antarmuka perangkat lunak spesifik vendor tidak dirinci. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan pada skrining toksikologi dan doping multi-residu (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan jendela scheduled MRM terlalu sempit ($\pm 0{,}05\,\mathrm{min}$) sehingga puncak analit terpotong separuh saat suhu kolom berubah sedikit.</p>
  </details>

  <details>
  <summary><h3>C. Pembobotan waktu dwell tidak seragam untuk analit sensitivitas rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengalokasikan waktu dwell lebih panjang bagi analit konsentrasi rendah atau ionisasi lemah.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak semua transisi memerlukan dwell sama. Transisi yang sudah memiliki $S/N > 1000$ cukup diberi dwell pendek ($5\text{–}10\,\mathrm{ms}$), sementara analit yang sulit terionisasi di dekat LLOQ memperoleh peningkatan $S/N \propto \sqrt{t_{\mathrm{dwell}}}$ bila diberi dwell lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan waktu dwell dari $10\,\mathrm{ms}$ ke $40\,\mathrm{ms}$ ($4\times$) secara teoritis meningkatkan $S/N$ sebesar $\sqrt{4} = 2\times$ pada derau acak Poisson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dwell target secara otomatis berbasis waktu siklus tetap (fixed cycle time) dan tetapkan bobot prioritas $2\text{–}4\times$ bagi analit paling kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika derau acak berakar dari statistik hitungan ion, meningkatkan dwell analit lemah dari $5\,\mathrm{ms}$ menjadi $45\,\mathrm{ms}$ ($9\times$) menaikkan $S/N$ teoritis sebesar $\sqrt{9} = 3\times$. Latihan: hitung peningkatan $S/N$ teoritis bila dwell dinaikkan dari $8\,\mathrm{ms}$ ke $32\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembagian waktu dwell dinamis; efek waktu mati TDC TOF dibahas di Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pencapaian LLOQ rendah pada kuantifikasi hormon steroid dan biomarker (Bab 16–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan dwell $100\,\mathrm{ms}$ pada standar internal pekat sementara analit kelumit hanya mendapat $5\,\mathrm{ms}$.</p>
  </details>

  <details>
  <summary><h3>D. Dampak kekurangan titik data terhadap reproduksibilitas luas puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana efek undersampling mendistorsi puncak dan menaikkan nilai %CV pada ulangan injeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Jika jumlah titik per puncak di bawah $6\text{–}8$ titik, posisi puncak sebenarnya mudah meleset di antara dua titik akuisisi sehingga bentuk puncak menjadi bergerigi dan luas puncak berfluktuasi acak antara injeksi identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variasi luas puncak akibat fase sampling acak meningkat drastis saat $n_{\mathrm{pts}} < 8$, berpotensi menggagalkan batas presisi ICH M10 ($\pm 15\%\,CV$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi visual setiap kromatogram LLOQ dan standar rendah dalam mode garis penghubung titik (show data points) saat pengembangan metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada puncak Gaussian selebar $4\,\mathrm{s}$, jika $T_{\mathrm{cycle}} = 1{,}0\,\mathrm{s}$ ($4$ titik), galat estimasi luas puncak dapat melampaui $10\%$, sedangkan pada $T_{\mathrm{cycle}} = 0{,}25\,\mathrm{s}$ ($16$ titik), galat sampling turun di bawah $0{,}5\%$. Latihan: tentukan apakah $T_{\mathrm{cycle}} = 0{,}6\,\mathrm{s}$ aman untuk puncak selebar $3{,}6\,\mathrm{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada integritas kuantitatif sampling puncak LC-MS/MS. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter penting dalam diagnosa presisi buruk di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan penghalusan (smoothing) berat untuk menyembunyikan puncak bergerigi akibat terlalu sedikit titik data.</p>
  </details>

  <details>
  <summary><h3>E. Triggered MRM (tMRM) dan kombinasi MRM dengan pindaian MS/MS konfirmasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan pemantauan MRM cepat dengan pindaian spektrum produk penuh (IDA/EPI) untuk identifikasi yakin.</p>
  <h4>Poin bahasan</h4>
  <p>Instrumen hibrida QTRAP (QqQ-LIT) dapat memantau MRM seperti biasa lalu segera memicu pindaian produk penuh (Enhanced Product Ion / EPI) begitu intensitas MRM melampaui ambang batas. Hal ini menggabungkan sensitivitas kuantitatif MRM dengan kecocokan pustaka spektrum lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pindaian konfirmasi hanya terjadi saat puncak analit terdeteksi sehingga tidak membebani waktu siklus ketika garis dasar datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan MRM-triggered EPI untuk skrining obat tak diketahui atau konfirmasi metabolit fase I/II pada studi DMPK dan forensik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ambang picu ditetapkan $5000\,\mathrm{cps}$ dan pindaian EPI berlangsung $80\,\mathrm{ms}$, satu puncak di atas ambang memicu perolehan spektrum penuh tanpa mengganggu titik lain selama garis dasar. Latihan: sebutkan perbedaan utama antara konfirmasi ion ratio 2-transisi dengan konfirmasi pustaka EPI penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep akuisisi pemicu otomatis (information-dependent acquisition) pada platform QqQ-LIT. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Berguna pada identifikasi metabolit (Bab 15) dan forensik/doping (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan ambang picu terlalu rendah di dekat derau latar sehingga pindaian EPI terus menyala sepanjang waktu lari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ion Rasio, Selektivitas, dan Pencegahan Positif Palsu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran ion rasio sebagai kriteria konfirmasi struktur pada metode LC-MS/MS kuantitatif dan forensik.</p>

  <details>
  <summary><h3>A. Definisi rasio ion (ion ratio) antara transisi qualifier dan quantifier</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio ion acuan dan menilai kesesuaian sampel uji terhadap standar pembanding.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio ion dinyatakan sebagai persentase perbandingan luas (atau tinggi) puncak transisi qualifier terhadap transisi quantifier pada waktu retensi yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$IR(\%) = \frac{A_{\mathrm{qualifier}}}{A_{\mathrm{quantifier}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai rata-rata $IR_{\mathrm{acuan}}$ dari standar kalibrasi tengah hingga tinggi pada batch yang sama, lalu tetapkan jendela penerimaan relatif terhadap nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika standar acuan memberi $A_{\mathrm{quant}} = 120\,000$ dan $A_{\mathrm{qual}} = 48\,000$, maka $IR_{\mathrm{acuan}} = (48\,000/120\,000)\times 100\% = 40{,}0\%$. Bila sampel memberi $IR = 35{,}0\%$, selisih relatifnya adalah $(35{,}0-40{,}0)/40{,}0 = -12{,}5\%$. Latihan: hitung $IR$ dan selisih relatif bila standar memiliki $IR = 60\%$ dan sampel menunjukkan $A_{\mathrm{quant}} = 80\,000$ serta $A_{\mathrm{qual}} = 38\,400$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perhitungan rasio ion pada QqQ LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan dalam konfirmasi klinik dan doping (Bab 17–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan rasio ion tetap lintas instrumen atau lintas hari tanpa memverifikasi ulang pada standar acuan batch berjalan.</p>
  </details>

  <details>
  <summary><h3>B. Toleransi rasio ion pada pedoman internasional (EU/WADA/ANSI)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan ambang toleransi bertingkat sesuai besaran rasio ion acuan.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin kecil intensitas ion qualifier, semakin besar variasi statistik alaminya. Oleh karena itu, pedoman regulasi (mis. pedoman komisi Eropa/WADA) memberikan rentang toleransi relatif lebih lebar bagi rasio ion rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan klasik toleransi relatif: untuk $IR > 50\%$: $\pm 20\%$; untuk $20\% < IR \le 50\%$: $\pm 25\%$; untuk $10\% < IR \le 20\%$: $\pm 30\%$; dan untuk $IR \le 10\%$: $\pm 50\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kategori rentang $IR_{\mathrm{acuan}}$, hitung batas bawah dan atas dalam persentase absolut, lalu tandai sampel yang melampaui ambang sebagai terduga interferensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $IR_{\mathrm{acuan}} = 28\%$ (masuk rentang $20\text{–}50\%$, toleransi $\pm 25\%$ relatif), penyimpangan absolut maksimum adalah $28\% \times 0{,}25 = 7{,}0\%$, sehingga rentang diterima adalah $21{,}0\%\text{–}35{,}0\%$. Latihan: tentukan rentang penerimaan bila $IR_{\mathrm{acuan}} = 15{,}0\%$ dengan toleransi $\pm 30\%$ relatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup ambang toleransi pedoman umum; pembaruan kriteria teknis spesifik cabang olahraga mengacu pada dokumen WADA terkini. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penentuan status sampel positif palsu atau negatif palsu di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan toleransi absolut $\pm 20\%$ alih-alih toleransi relatif sehingga sampel ber-rasio ion $10\%$ menerima nilai negatif hingga $30\%$.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi interferensi ko-elusi dan pelebaran bahu puncak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan penyimpangan ion ratio untuk mengungkap keberadaan senyawa pengganggu yang tersembunyi di bawah puncak analit.</p>
  <h4>Poin bahasan</h4>
  <p>Jika suatu pengotor endogen memiliki transisi yang bertumpang tindih hanya pada saluran quantifier atau hanya pada qualifier, rasio ion sampel akan menyimpang jauh dari standar murni meskipun waktu retensinya identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan $A_{\mathrm{quant}}$ oleh interferensi menurunkan $IR$ di bawah batas bawah; peningkatan $A_{\mathrm{qual}}$ menaikkan $IR$ di atas batas atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat terjadi kegagalan rasio ion, periksa keselarasan bentuk puncak (asimetri/bahu), bandingkan $t_R$ kedua transisi (harus sama dalam $\pm 0{,}01\text{–}0{,}02\,\mathrm{min}$), lalu perbaiki pemisahan LC atau pilih transisi ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sampel urin menunjukkan $IR = 82\%$ terhadap standar $IR_{\mathrm{acuan}} = 45\%$ ($+82\%$ relatif), yang menandakan kuat adanya pengotor ko-elusi pada saluran qualifier. Latihan: prediksi apakah $IR$ akan naik atau turun jika interferensi hanya mengenai saluran quantifier.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnostik selektivitas kromatografi-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan pemisahan isomer (Bab 3) dan pemecahan masalah (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan konsentrasi sampel tanpa menindaklanjuti kegagalan rasio ion hanya karena waktu retensinya cocok.</p>
  </details>

  <details>
  <summary><h3>D. Spesifisitas terhadap metabolit, pro-drug, dan konversi balik (back-conversion)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah interferensi metabolit yang terurai kembali menjadi obat induk di sumber ion atau selama preparasi sampel.</p>
  <h4>Poin bahasan</h4>
  <p>Beberapa metabolit konjugat (seperti asil-glukuronida dan N-oksida) bersifat labil terhadap pH, panas, atau energi sumber ion sehingga dapat kembali berubah menjadi obat induk (back-conversion). Bila terjadi ko-elusi, hasil obat induk akan menggelembung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas toleransi ICH M10 untuk spesifisitas: sinyal interferensi pada blangko matriks tidak boleh melebihi $20\%$ respons LLOQ dan $5\%$ respons IS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan metabolit labil secara kromatografis dari obat induk, jaga sampel tetap dingin dan ber-pH netral/sedikit asam, serta turunkan suhu sumber/DP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu konjugat glukuronida terelusi $0{,}8\,\mathrm{min}$ lebih awal dari obat induk dan mengalami $5\%$ dekonjugasi in-source, akan terlihat puncak kecil kedua pada saluran obat induk di $t_R$ metabolit yang aman dari integrasi puncak induk. Latihan: hitung persen interferensi jika blangko menunjukkan luas $420$ terhadap LLOQ $1800$ dan tentukan status lulus ICH M10.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep back-conversion bioanalitik; kimia metabolisme hati dibahas lebih lanjut pada Bab 15. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat lulus validasi metode obat dan metabolit (Bab 12 dan Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji spesifisitas hanya pada larutan blangko pelarut murni tanpa menyuntikkan minimal 6 lot matriks biologis individual.</p>
  </details>

  <details>
  <summary><h3>E. Strategi transisi ketiga (backup qualifier) dan konfirmasi HRMS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan transisi cadangan saat bekerja dengan matriks ekstrem atau sampel sengketa hukum.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kasus forensik atau anti-doping bernilai hukum tinggi, kegagalan satu rasio ion sering diatasi dengan memantau transisi ketiga atau mengulang analisis pada instrumen HRMS (Orbitrap/Q-TOF) dengan resolusi $>30\,000$ dan galat massa $<5\,\mathrm{ppm}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ambang identifikasi berbasis sistem poin (identification points) klasik memberikan 1,5 poin per transisi MRM pada QqQ (minimal 3–4 poin untuk zat terlarang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang metode skrining dengan dua transisi utama dan satu transisi cadangan teroptimasi agar tidak perlu menala ulang instrumen dari awal saat terjadi interferensi matriks langka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua transisi MRM ($1$ prekursor + $2$ produk) pada QqQ menghasilkan $1{,}0 + 2(1{,}5) = 4{,}0$ identification points, memenuhi ambang konfirmasi ketat zat terlarang tertentu. Latihan: bandingkan jumlah identification points dari satu transisi MS/MS saja ($1{,}0 + 1{,}5$) terhadap ambang $3{,}0$ poin.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada strategi konfirmasi selektivitas tinggi; perhitungan akurasi ppm HRMS dirinci di Buku 03. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketangguhan metode klinik dan anti-doping (Bab 17–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan satu transisi MRM tunggal pada sampel sengketa hukum tanpa bukti konfirmasi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Efek Matriks: Penekanan dan Peningkatan Ion dalam Bioanalisis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme, metode evaluasi kuantitatif (post-column infusion dan post-extraction spike), serta kompensasi efek matriks.</p>

  <details>
  <summary><h3>A. Mekanisme efek matriks pada permukaan tetesan ESI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana komponen endogen yang tak terionisasi atau mudah terionisasi merebut ruang permukaan tetesan.</p>
  <h4>Poin bahasan</h4>
  <p>Molekul ko-elusi berlimpah seperti garam anorganik, urea, dan fosfolipid mengubah viskositas, tegangan permukaan, serta kapasitas muatan tetesan ESI. Akibatnya sinyal analit bisa turun drastis (ion suppression) atau sesekali naik (ion enhancement).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek matriks kuantitatif: $ME(\%) = \left(\frac{A_{\mathrm{pasca}}}{A_{\mathrm{murni}}} - 1\right) \times 100\%$; Matrix Factor ($MF$) = $A_{\mathrm{pasca}} / A_{\mathrm{murni}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan evaluasi efek matriks menggunakan minimal 6 lot matriks biologis individual (termasuk plasma hemolisis dan lipemik bila relevan menurut ICH M10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas puncak standar murni dalam pelarut adalah $50\,000$ dan dalam ekstrak plasma pasca-ekstraksi turun menjadi $32\,000$, maka $MF = 32\,000/50\,000 = 0{,}64$ dan $ME = (0{,}64 - 1)\times 100\% = -36\%$. Latihan: hitung $MF$ dan $ME$ bila luas puncak dalam matriks menjadi $57\,500$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fenomena antarmuka bioanalitik LC-MS/MS; pencegahan via desain kolom sudah dibahas di Bab 3.E. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama perlunya preparasi sampel bersih (Bab 10) dan SIL-IS (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek matriks sudah hilang hanya karena tidak ada puncak terlihat di saluran MRM analit.</p>
  </details>

  <details>
  <summary><h3>B. Uji kualitatif post-column infusion (kurva penekanan ion)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan zona waktu retensi penekanan ion sepanjang gradien menggunakan infusi standar analit kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Pada teknik post-column infusion (metode Bonfiglio), larutan standar analit diinfuskan konstan melalui T-piece tepat setelah kolom LC menuju MS sambil menyuntikkan ekstrak blangko matriks. Penurunan tajam sinyal datar menunjukkan zona waktu terjadinya penekanan ion.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta sinyal datar ideal berada pada kisaran $\pm 10\text{–}15\%$ sepanjang jendela waktu retensi analit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji ini saat pengembangan metode untuk memverifikasi apakah waktu retensi analit ($t_R$) jatuh di luar lembah penekanan garam awal ($t_0$) maupun fosfolipid akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika garis sinyal infusi stabil di $40\,000\,\mathrm{cps}$ namun anjlok menjadi $8000\,\mathrm{cps}$ ($80\%$ penekanan) pada menit $0{,}4\text{–}0{,}9$ dan $3{,}8\text{–}4{,}5$, maka jendela retensi analit aman berada di $1{,}2\text{–}3{,}5\,\mathrm{min}$. Latihan: sebutkan mengapa teknik ini disebut kualitatif dan tidak cukup menggantikan uji kuantitatif MF.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas prosedur pemetaan kualitatif zona penekanan ion LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan uji kuantitatif Matuszewski (subbab C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah posisi T-piece ke sebelum kolom sehingga infusi kontinu mengganggu kinerja pemisahan kromatografi.</p>
  </details>

  <details>
  <summary><h3>C. Uji kuantitatif post-extraction spike (metode Matuszewski)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara terpisah recovery ekstraksi ($RE$), efek matriks ($ME$), dan efisiensi proses total ($PE$).</p>
  <h4>Poin bahasan</h4>
  <p>Metode Matuszewski membandingkan tiga set sampel pada konsentrasi sama: Set A (standar murni dalam pelarut), Set B (ekstrak blangko matriks yang di-spike pasca-ekstraksi), dan Set C (sampel matriks yang di-spike pra-ekstraksi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ME(\%) = \frac{B}{A}\times 100\%$, $RE(\%) = \frac{C}{B}\times 100\%$, dan $PE(\%) = \frac{C}{A}\times 100\% = ME \times RE / 100$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pada minimal dua level konsentrasi (QC rendah dan QC tinggi) di 6 lot matriks independen untuk memastikan tidak ada bias antar-individu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas rata-rata $A = 100\,000$, $B = 80\,000$, dan $C = 64\,000$, maka $ME = 80\%$, $RE = 80\%$, dan efisiensi proses total $PE = 64\%$. Latihan: hitung $ME$, $RE$, dan $PE$ bila $A = 80\,000$, $B = 72\,000$, dan $C = 54\,000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dekomposisi matematis recovery dan efek matriks dalam validasi metode. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung untuk memilih teknik preparasi sampel di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan penurunan sinyal akibat recovery ekstraksi rendah ($C/B$) dengan penekanan ion matriks ($B/A$).</p>
  </details>

  <details>
  <summary><h3>D. IS-normalized Matrix Factor dan kriteria ICH M10</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan standar internal isotop stabil untuk menormalkan variasi efek matriks antar lot individu.</p>
  <h4>Poin bahasan</h4>
  <p>Meskipun efek matriks absolut ($MF_{\mathrm{analit}}$) berbeda antar lot plasma, selama SIL-IS mengalami penekanan ion yang sama persis ($MF_{\mathrm{IS}}$), rasio $MF$ ternormalisasi tetap mendekati $1{,}00$ dengan presisi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MF_{\mathrm{IS\text{-}norm}} = \frac{MF_{\mathrm{analit}}}{MF_{\mathrm{IS}}}$. Kriteria presisi umumnya menuntut $\%CV(MF_{\mathrm{IS\text{-}norm}}) \le 15\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $MF_{\mathrm{IS\text{-}norm}}$ pada minimal 6 sumber matriks individual; jika $\%CV > 15\%$, periksa apakah IS bukan analog isotop stabil atau berbeda waktu retensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu lot plasma lipemik, jika $MF_{\mathrm{analit}} = 0{,}62$ dan $MF_{\mathrm{IS}} = 0{,}63$, maka $MF_{\mathrm{IS\text{-}norm}} = 0{,}62/0{,}63 = 0{,}984$ (terkompensasi hampir sempurna). Latihan: hitung $MF_{\mathrm{IS\text{-}norm}}$ bila $MF_{\mathrm{analit}} = 0{,}70$ dan $MF_{\mathrm{IS}} = 0{,}92$, lalu nilai apakah IS bekerja baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada evaluasi kuantitatif matriks sesuai praktik ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 langsung ke pemilihan SIL-IS (Bab 11) dan validasi penuh (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan IS analog struktural berbeda gugus fungsi pada matriks lipemik sehingga kompensasi efek matriks gagal total.</p>
  </details>

  <details>
  <summary><h3>E. Strategi mitigasi efek matriks: pengenceran, LC, SPE, dan beralih sumber</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan intervensi paling efisien ketika efek matriks melebihi batas yang dapat diterima.</p>
  <h4>Poin bahasan</h4>
  <p>Empat lapis solusi utama meliputi: (1) pendekatan dilute-and-shoot bila sensitivitas masih berlimpah (mengurangi konsentrasi matriks), (2) mengubah gradien/kolom LC agar terpisah dari zona penekanan, (3) pembersihan lebih selektif (LLE, SLE, SPE), serta (4) beralih ke sumber APCI.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengencerkan ekstrak $5\times$ sering menurunkan efek matriks ekstrem dari $-70\%$ menjadi sekitar $-15\text{–}20\%$ jika analit masih berada di atas LLOQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji solusi paling sederhana dan hemat biaya (pengenceran atau pergeseran gradien) terlebih dahulu sebelum menerapkan protokol SPE multi-tahap yang mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sampel urin pada pengenceran $1:1$ mengalami $ME = -65\%$ dengan $S/N_{\mathrm{LLOQ}} = 120$, pengenceran $1:5$ dapat menaikkan $MF$ mendekati $0{,}85$ sembari tetap mempertahankan $S/N > 25$. Latihan: urutkan empat strategi mitigasi efek matriks dari yang tercepat hingga paling selektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan efek matriks dan mengantar ke teknik preparasi sampel (Bab 10). Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman praktis pemecahan masalah matriks pada Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menaikkan volume injeksi sampel kotor untuk mengejar sensitivitas padahal hal tersebut justru memperparah penekanan ion.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Preparasi Sampel Bioanalitik untuk LC-MS/MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan metode preparasi sampel rutin plasma, serum, dan urin guna melindungi kolom serta sumber ion LC-MS/MS.</p>

  <details>
  <summary><h3>A. Pengenceran langsung (dilute-and-shoot) untuk matriks urin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan metode dilute-and-shoot cukup bersih untuk analisis cepat urin atau minuman.</p>
  <h4>Poin bahasan</h4>
  <p>Urin mengandung sedikit protein namun kaya garam, urea, dan kreatinin. Untuk skrining cepat obat atau doping dengan sensitivitas memadai, urin cukup disentrifugasi dan diencerkan ($1:5$ hingga $1:20$) bersama IS sebelum diinjeksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengenceran ($DF$) menurunkan beban matriks dan risiko penekanan ion secara proporsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan tahap hidrolisis enzimatik ($\beta$-glukuronidase) bila target analisis berupa obat terkonjugasi glukuronida sebelum pengenceran akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $100\,\mu\mathrm{L}$ urin dicampur dengan $50\,\mu\mathrm{L}$ larutan IS dan $850\,\mu\mathrm{L}$ fase gerak awal, faktor pengenceran total sampel adalah $1000 / 100 = 10\times$. Latihan: hitung volume pengencer yang ditambahkan ke $50\,\mu\mathrm{L}$ urin agar tercapai $DF = 8\times$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi cepat urin di klinik/doping; metode ini tidak disarankan untuk plasma tanpa deproteinisasi. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan luas pada skrining urin anti-doping (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan urin pekat tak diencerkan langsung ke LC-MS/MS sehingga endapan garam cepat merusak skimmer dan kolom.</p>
  </details>

  <details>
  <summary><h3>B. Presipitasi protein (PPT) untuk skrining DMPK dan plasma rutin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan rasio pelarut organik terhadap plasma untuk mengendapkan protein secara tuntas.</p>
  <h4>Poin bahasan</h4>
  <p>PPT adalah teknik paling cepat dan murah untuk plasma/serum dengan menambahkan asetonitril atau metanol berlebih (rasio volume organik:plasma umumnya $3:1$ hingga $4:1$). Sentrifugasi memisahkan pelet protein dari supernatan jernih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PPT menghilangkan $>95\%$ protein plasma namun **tidak** menghilangkan fosfolipid atau garam larut organik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pencampuran vorteks merata dan sentrifugasi berkecepatan tinggi ($10\,000\text{–}14\,000\,\mathrm{rpm}$ selama $5\text{–}10\,\mathrm{menit}$); jika supernatan mengandung organik tinggi, encerkan dengan air agar tidak memicu breakthrough awal pada C18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan $300\,\mu\mathrm{L}$ asetonitril ke dalam $100\,\mu\mathrm{L}$ plasma menghasilkan rasio $3:1$ ($75\%$ asetonitril) yang mengendapkan albumin secara efektif. Latihan: hitung volume metanol yang diperlukan untuk memperoleh rasio $4:1$ pada $150\,\mu\mathrm{L}$ sampel serum.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup protokol dasar PPT plasma; keterbatasan fosfolipid diatasi lewat Bab 3.E atau SPE. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode kerja utama dalam studi farmakokinetika penemuan obat (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan supernatan PPT $75\%$ asetonitril dalam volume besar ($20\,\mu\mathrm{L}$) ke kolom C18 berfase awal $10\%$ organik sehingga puncak analit membelah (peak splitting).</p>
  </details>

  <details>
  <summary><h3>C. Ekstraksi cair-cair (LLE) dan Supported Liquid Extraction (SLE)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan perbedaan kelarutan analit netral dalam pelarut organik tak bercampur air untuk ekstrak sangat bersih.</p>
  <h4>Poin bahasan</h4>
  <p>LLE dan SLE (versi kolom padatan berbasis diatomit) memisahkan analit lipofilik dari garam dan fosfolipid polar menggunakan pelarut seperti MTBE, etil asetat, atau heksana. Setelah fase organik diuapkan, analit direkonstitusi dalam fase gerak awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan distribusi pH menentukan fraksi analit tak terionisasi: atur $pH$ minimal $2$ unit di atas $\mathrm{p}K_a$ untuk basa lemah atau $2$ unit di bawah $\mathrm{p}K_a$ untuk asam lemah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SLE dalam format pelat 96-sumur untuk menghindari emulsi yang sering mengganggu LLE manual dan meningkatkan konsistensi pemulihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk obat basa lemah dengan $\mathrm{p}K_a = 7{,}5$, penyangga $pH\,9{,}5$ membuat rasio fraksi tak terionisasi menjadi $10^{9{,}5-7{,}5}/(1+10^2) = 100/101 \approx 99\%$, optimal untuk ekstraksi MTBE. Latihan: hitung target $pH$ ideal untuk mengekstraksi asam karboksilat ($\mathrm{p}K_a = 4{,}2$) ke fase organik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembersihan ekstrak bioanalitik untuk LC-MS/MS; aspek keamanan penguapan pelarut mudah terbakar mengikuti SOP lab. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Unggul untuk analisis hormon steroid kelumit rendah di klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstraksi obat basa pada $pH$ asam sehingga molekul terionisasi penuh dan tertinggal di fase air dengan recovery rendah.</p>
  </details>

  <details>
  <summary><h3>D. Ekstraksi fase padat (SPE) selektif dan penghilangan fosfolipid</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih sorben SPE (HLP, WCX, WAX, MCX, MAX) berdasarkan sifat ionik dan polaritas analit.</p>
  <h4>Poin bahasan</h4>
  <p>SPE memberikan pembersihan tertinggi untuk matriks kompleks dengan menghilangkan garam, protein, dan fosfolipid secara selektif. Sorben penukar ion campuran (mixed-mode MCX/MAX) mengikat analit bermuatan secara elektrostatik sehingga dapat dicuci dengan metanol $100\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap baku SPE: kondisioning, ekuilibrasi, pemuatan sampel (loading), pencucian (washing), dan elusi analit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan pencucian organik tinggi pada SPE penukar ion (ketika analit masih terkunci ionik) untuk membuang fosfolipid sebelum meluruhkan analit menggunakan eluen bermuatan berlawanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika analit kationik (basa) dimuat pada sorben MCX di $pH$ asam ($pH = 2$), ia terikat erat sehingga pencucian dengan $100\%$ metanol membuang fosfolipid; elusi kemudian memakai metanol ber-amonia $5\%$. Latihan: pilih jenis sorben penukar ion campuran (MCX atau MAX) yang tepat untuk analit asam karboksilat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika pemilihan kimia sorben SPE; tidak mengulas merek kartrid spesifik. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pencapaian LLOQ ultra-rendah pada validasi ICH M10 (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan elusi terlalu cepat atau dengan volume pelarut terlalu kecil sehingga recovery ekstraksi tidak lengkap dan bervariasi antar sumur.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi stabilitas ekstrak dan rekonstitusi bebas adsorpsi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah hilangnya analit lipofilik atau peptida akibat penempelan pada dinding vial plastik atau kaca.</p>
  <h4>Poin bahasan</h4>
  <p>Peptida hidrofobik dan hormon steroid konsentrasi $\mathrm{pg/mL}$ sering menempel pada permukaan vial polipropilena atau gelas silanol aktif. Penggunaan vial *low-binding*, penambahan sedikit pelarut organik ($20\text{–}50\%$), atau asam encer mencegah kehilangan analit sebelum injeksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda khas adsorpsi non-spesifik: luas puncak analit menurun drastis secara progresif antara injeksi ulang dari vial yang sama dalam beberapa jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji stabilitas autosampler (mis. $24\,\mathrm{jam}$ pada $4\text{–}10\,^\circ\mathrm{C}$) terhadap standar segar dan catat jenis material vial yang tervalidasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika standar $10\,\mathrm{pg/mL}$ dalam air murni kehilangan $40\%$ sinyal di vial gelas namun stabil ($98\%$) saat ditambahkan $30\%$ metanol, maka pelarut rekonstitusi harus mengandung minimal $30\%$ organik. Latihan: sebutkan perbedaan antara adsorpsi pada vial dan instabilitas kimia akibat hidrolisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyimpulkan preparasi sampel sebelum membahas kalibrasi dan standar internal (Bab 11). Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pengujian stabilitas ekstrak pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan pengenceran akhir dengan air $100\%$ untuk senyawa sangat hidrofobik sehingga seluruh analit menempel di dinding vial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kalibrasi, Standar Internal Isotop Stabil (SIL-IS), dan Regresi Berbobot</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bab utama ber-6 subbab tentang pemodelan kuantitatif LC-MS/MS menggunakan rasio analit/IS dan pembobotan varians heteroskedastik.</p>

  <details>
  <summary><h3>A. Pemilihan standar internal: SIL-IS vs analog struktural</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan utama label isotop stabil ($^{13}\mathrm{C}, ^{15}\mathrm{N}, ^2\mathrm{H}$) dibandingkan analog kimia.</p>
  <h4>Poin bahasan</h4>
  <p>SIL-IS adalah pilihan baku emas bioanalisis LC-MS/MS karena ikut mengalami pemulihan ekstraksi, waktu retensi, dan penekanan ion ESI yang identik dengan analit. Hindari label deuterium berlebih ($d_8\text{–}d_{10}$) pada kromatografi fase terbalik agar tidak terjadi efek isotop waktu retensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek isotop kromatografi (deuterium shift): senyawa terdeuterasi berat cenderung terelusi $0{,}02\text{–}0{,}10\,\mathrm{min}$ lebih cepat pada kolom C18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan label $^{13}\mathrm{C}$ atau $^{15}\mathrm{N}$ dengan pergeseran massa $+3$ hingga $+5\,\mathrm{u}$; bila hanya tersedia label deuterium, gunakan $d_3\text{–}d_5$ pada posisi yang tidak mudah bertukar proton dengan pelarut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada analit bermassa $350\,\mathrm{Da}$ dengan 18 atom karbon, label $^{13}\mathrm{C}_4$ menempatkan prekursor IS di $355{,}2$ (aman dari puncak $M+1/M+2$ analit alami di $352{,}2/353{,}2$) tanpa pergeseran waktu retensi. Latihan: sebutkan dua risiko memilih label $d_{10}$ dibandingkan $^{13}\mathrm{C}_5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada pemilihan SIL-IS dalam bioanalisis kuantitatif LC-MS/MS. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama keberhasilan kompensasi efek matriks (Bab 9.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan standar internal sesaat sebelum injeksi (post-extraction) alih-alih di awal preparasi sampel (pra-ekstraksi), sehingga kehilangan ekstraksi tidak terkompensasi.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan konsentrasi kerja standar internal (IS spiking level)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konsentrasi IS yang optimal untuk menjaga presisi rasio puncak tanpa mengganggu LLOQ.</p>
  <h4>Poin bahasan</h4>
  <p>Konsentrasi IS umumnya ditetapkan di kisaran $20\text{–}50\%$ dari rentang kurva kalibrasi (sering $10\times\text{–}50\times$ di atas LLOQ), dengan syarat sinyal IS bersih, tinggi, dan bebas kontribusi balik ke saluran analit (impuritas isotop tak berlabel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut ICH M10, kontribusi impuritas analit tak berlabel dalam sampel blangko+IS tidak boleh melampaui $20\%$ respons analit pada LLOQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sampel blangko matriks ditambah IS murni setiap kali memakai lot SIL-IS baru untuk memastikan tidak ada puncak hantu di saluran MRM analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kemurnian isotop SIL-IS adalah $99{,}5\%$ ($0{,}5\%$ kontaminan analit asli) dan IS ditambahkan pada $100\,\mathrm{ng/mL}$, maka kontaminan analit sebesar $0{,}5\,\mathrm{ng/mL}$. Nilai ini gagal bila LLOQ = $1\,\mathrm{ng/mL}$ (batas $20\%$ = $0{,}2\,\mathrm{ng/mL}$). Latihan: hitung batas atas konsentrasi IS bila kemurnian $99{,}8\%$ dan target LLOQ $0{,}5\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penentuan level kerja IS sesuai kriteria regulasi. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias positif di daerah konsentrasi rendah LLOQ (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan IS terlalu pekat sehingga jejak $0{,}1\%$ pengotor non-label mendominasi puncak analit di LLOQ.</p>
  </details>

  <details>
  <summary><h3>C. Heteroskedastisitas data LC-MS/MS dan regresi linear berbobot (1/x dan 1/x^2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa regresi kuadrat terkecil tak berbobot (OLS) gagal menjaga akurasi di konsentrasi rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Pada rentang kalibrasi lebar ($2\text{–}3$ orde magnitudo, mis. $1\text{–}1000\,\mathrm{ng/mL}$), varians error absolut jauh lebih besar di konsentrasi tinggi (heteroskedastik). Regresi tak berbobot akan didominasi oleh titik ULOQ sehingga titik LLOQ mengalami galat puluhan persen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembobotan $w_i = 1/x_i$ atau $w_i = 1/x_i^2$ menyeimbangkan pengaruh relatif seluruh titik kalibrasi agar varians persen bias merata dari LLOQ hingga ULOQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih bobot paling sederhana yang menjaga seluruh standar kalibrasi dalam rentang akurasi $\pm 15\%$ ($\pm 20\%$ pada LLOQ); $1/x^2$ paling lazim digunakan pada bioanalisis rentang lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva $1\text{–}1000\,\mathrm{ng/mL}$, titik $1000$ memiliki bobot pengaruh $10^6\times$ lebih besar dalam kuadrat residu dibanding titik $1$ jika tanpa pembobotan; dengan bobot $1/x^2$, residu relatif persen ($\frac{\Delta y}{x}$) setiap titik dinilai setara. Latihan: hitung rasio bobot titik $1\,\mathrm{ng/mL}$ terhadap $100\,\mathrm{ng/mL}$ untuk skema $1/x$ dan $1/x^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penerapan praktis regresi berbobot bioanalitik; penurunan aljabar matriks WLS tidak dirinci. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat teknis langsung dalam validasi kalibrasi ICH M10 (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menggunakan regresi tak berbobot (none) lalu menghapus titik LLOQ atau mempersempit rentang kalibrasi secara tidak perlu.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi residu kurva kalibrasi dan larangan memaksa melewati nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan model linear vs kuadratik serta alasan ilmiah tidak memaksa kurva melewati titik asal (0,0).</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien determinasi ($R^2 > 0{,}99$) saja tidak cukup untuk membuktikan kelayakan kurva di daerah rendah. Wajib memeriksa akurasi terhitung balik (back-calculated concentration) setiap level standar serta plot residu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria akurasi standar kalibrasi ICH M10: minimal $75\%$ dari minimal 6 level standar non-nol harus berada dalam $\pm 15\%$ nilai nominal ($\pm 20\%$ di LLOQ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memaksa kurva melewati $(0,0)$ tanpa pembuktian statistik kuat karena dapat menyembunyikan kontaminasi latar belakang atau efek carryover.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika standar LLOQ ($1{,}0\,\mathrm{ng/mL}$) menghasilkan konsentrasi terhitung balik $1{,}16\,\mathrm{ng/mL}$ ($+16\%$) pada model $1/x^2$, nilainya masih **LULUS** karena batas LLOQ adalah $\pm 20\%$. Latihan: tentukan status lulus standar $50{,}0\,\mathrm{ng/mL}$ yang terhitung balik $41{,}5\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup evaluasi akurasi terhitung balik sesuai pedoman ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penerimaan setiap batch analisis rutin klinik dan DMPK (Bab 14 dan Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka $R^2 = 0{,}998$ sebagai bukti kurva bagus padahal standar terendah menyimpang $-45\%$.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan kurva non-linear akibat kejenuhan detektor atau ionisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pelengkungan ke bawah pada ULOQ dan menentukan kapan mempersempit rentang vs memakai model kuadratik.</p>
  <h4>Poin bahasan</h4>
  <p>Pada konsentrasi sangat tinggi, efisiensi pengisian permukaan tetesan ESI atau linearitas detektor EM/TDC mulai jenuh sehingga kurva melengkung ke bawah. Menggunakan garis lurus memaksa bias negatif di ULOQ dan positif di tengah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan rasio $y/x$ terhadap $x$ secara cepat memperlihatkan kejenuhan: jika turun $>10\text{–}15\%$ di ULOQ, linearitas telah terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan mempersempit rentang atas kurva (atau mengencerkan sampel tinggi dalam rentang tervalidasi) daripada langsung beralih ke model kuadratik yang berisiko menutupi kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rasio $y/x$ pada $10, 100, 500,$ dan $2000\,\mathrm{ng/mL}$ berturut-turut bernilai $0{,}050, 0{,}051, 0{,}049,$ dan $0{,}038$, maka titik $2000\,\mathrm{ng/mL}$ sudah turun $25\%$ akibat saturasi sehingga ULOQ sebaiknya dibatasi di $500\text{–}1000\,\mathrm{ng/mL}$. Latihan: hitung persen penurunan sensitivitas relatif titik $2000$ terhadap $100\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pengendalian rentang atas kalibrasi LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan evaluasi integritas pengenceran (dilution integrity) pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi hasil sampel di atas titik ULOQ menggunakan model kuadratik yang melengkung tajam.</p>
  </details>

  <details>
  <summary><h3>F. Pemasangan sampel QC dan evaluasi kriteria penerimaan batch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tata letak QC (LLOQ, LQC, MQC, HQC) di dalam rangkaian injeksi analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel kendali mutu (QC) disiapkan secara terpisah dari larutan stok standar kalibrasi dalam matriks yang sama. Untuk analisis rutin, minimal 3 level QC (rendah, sedang, tinggi) dalam duplo disebar di sepanjang rangkaian injeksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria batch ICH M10: minimal $67\%$ ($2/3$) dari seluruh QC dan minimal $50\%$ di setiap level QC harus memenuhi akurasi $\pm 15\%$ dari nilai nominal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selipkan QC di awal, tengah, dan akhir urutan injeksi guna mendeteksi adanya pergeseran sensitivitas instrumen selama rangkaian semalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu batch berisi 6 sampel QC (2 LQC, 2 MQC, 2 HQC), minimal $4$ dari $6$ QC total ($67\%$) dan minimal $1$ dari $2$ pada tiap level harus masuk $\pm 15\%$ agar batch sah. Latihan: tentukan sah tidaknya batch bila kedua LQC gagal namun kedua MQC dan HQC lulus.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan kalibrasi dan QC sebelum masuk rincian penuh ICH M10 (Bab 12). Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat wajib pelaporan konsentrasi obat pada Bab 14–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyiapkan sampel QC dari larutan kerja kalibrasi yang sama sehingga kesalahan penimbangan standar utama tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Validasi Metode Bioanalitik Berdasarkan Pedoman ICH M10</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum parameter validasi penuh bioanalitik metode kromatografi LC-MS/MS sesuai pedoman harmonisasi global ICH M10 (2022).</p>

  <details>
  <summary><h3>A. Hierarki validasi: penuh (full), parsial, dan lintas laboratorium (cross)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jenis validasi yang diwajibkan ketika memodifikasi metode tervalidasi atau berpindah laboratorium.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi penuh wajib dilakukan untuk metode baru pada matriks dan spesies baru. Validasi parsial berlaku saat terjadi perubahan minor (mis. ganti jenis antikoagulan, ganti instrumen, atau perubahan rentang kalibrasi). Validasi silang diperlukan jika data dari dua laboratorium atau metode digabungkan dalam satu studi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pedoman ICH M10 berlaku secara resmi menggantikan panduan terpisah lama di berbagai kawasan regulasi sejak 2022/2023.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun protokol validasi tertulis (a priori) beserta kriteria penerimaan sebelum memulai injeksi eksperimen validasi pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti antikoagulan dari $\mathrm{K_2EDTA}$ menjadi natrium heparin pada metode plasma manusia yang sudah tervalidasi penuh cukup memerlukan validasi parsial (akurasi, presisi, dan selektivitas). Latihan: tentukan jenis validasi bila data klinis dari dua lab berbeda akan digabungkan dalam satu kurva farmakokinetika.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kerangka validasi ICH M10 untuk molekul kecil kromatografi; pengujian ligan (LBA) di luar cakupan. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi payung regulasi bagi Bab 13 dan aplikasi DMPK/klinik (Bab 14–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pergantian instrumen ke model QqQ berbeda vendor tidak memerlukan uji validasi parsial sama sekali.</p>
  </details>

  <details>
  <summary><h3>B. Uji selektivitas dan spesifisitas pada enam lot matriks individual</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melaksanakan pengujian bebas interferensi menggunakan minimal 6 sumber matriks biologis independen.</p>
  <h4>Poin bahasan</h4>
  <p>Selektivitas menguji kemampuan metode membedakan analit dan IS dari komponen endogen matriks. Sebanyak minimal 6 lot matriks blangko individual (termasuk kondisi khusus seperti hemolisis $2\%\,\mathrm{v/v}$ dan lipemik bila relevan) dianalisis tanpa analit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria penerimaan: interferensi pada waktu retensi analit harus di bawah $20\%$ respons LLOQ dan di bawah $5\%$ respons IS pada sampel LLOQ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan kromatogram blangko matriks berdampingan dengan kromatogram LLOQ untuk membuktikan tidak ada puncak pengganggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika respons rata-rata LLOQ adalah $1500\,\mathrm{counts}$ dan respons IS $80\,000\,\mathrm{counts}$, batas interferensi maksimum di blangko adalah $300\,\mathrm{counts}$ (analit) dan $4000\,\mathrm{counts}$ (IS). Latihan: nilai kelulusan bila satu lot plasma hemolisis menunjukkan sinyal $360\,\mathrm{counts}$ pada $t_R$ analit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria kuantitatif selektivitas ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan analisis ion ratio (Bab 8) dan efek matriks (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur 6 lot plasma menjadi satu pool tunggal saat uji selektivitas, sehingga variasi interferensi ekstrem pada satu individu tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Uji akurasi dan presisi intra-hari (within-run) serta antar-hari (between-run)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bias akurasi dan koefisien variasi (%CV) pada empat level QC (LLOQ, Low, Mid, High).</p>
  <h4>Poin bahasan</h4>
  <p>Akurasi dan presisi dievaluasi melalui minimal 3 run independen pada minimal 2 hari berbeda, menggunakan minimal 5 ulangan per level QC pada 4 konsentrasi: LLOQ, LQC (maks. $3\times$ LLOQ), MQC ($30\text{–}50\%$ rentang), dan HQC (minimal $75\%$ ULOQ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria: rata-rata akurasi $\pm 15\%$ nominal ($\%CV \le 15\%$); khusus pada LLOQ diperbolehkan $\pm 20\%$ ($\%CV \le 20\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh ulangan dari minimal 3 run valid dihitung tanpa membuang data pencilan secara subjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk LQC nominal $3{,}0\,\mathrm{ng/mL}$ dengan 5 ulangan $[2{,}8, 3{,}1, 3{,}0, 2{,}9, 3{,}2]$, rerata $= 3{,}00\,\mathrm{ng/mL}$ (akurasi $100{,}0\%$), simpangan baku $= 0{,}158$, dan $\%CV = (0{,}158/3{,}00)\times 100\% = 5{,}27\%$ (**LULUS**). Latihan: tentukan batas bawah dan atas LLOQ bila nominalnya $1{,}0\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup desain eksperimen akurasi dan presisi baku ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan batas kepercayaan hasil farmakokinetika (Bab 14) dan uji klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih level MQC hanya $10\%$ dari ULOQ atau LQC terlalu tinggi ($10\times$ LLOQ) sehingga melanggar definisi ICH M10.</p>
  </details>

  <details>
  <summary><h3>D. Penetapan LLOQ, sensitivitas, dan uji integritas pengenceran (dilution integrity)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi batas kuantifikasi terbawah serta memastikan sampel di atas ULOQ dapat diencerkan secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>LLOQ adalah konsentrasi standar terendah yang tetap memenuhi kriteria akurasi $\pm 20\%$, presisi $\le 20\%\,CV$, serta sinyal minimal $5\times$ lebih tinggi dari respons sampel blangko. Integritas pengenceran menguji sampel di atas ULOQ yang diencerkan dengan matriks blangko (5 ulangan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada uji integritas pengenceran, hasil terkoreksi faktor pengenceran harus berada dalam akurasi $\pm 15\%$ dan presisi $\le 15\%\,CV$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi faktor pengenceran maksimum yang diperkirakan akan muncul pada studi nyata (mis. $1:5$ atau $1:10$) menggunakan matriks blangko yang sama, bukan pelarut air murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sampel studi memiliki kadar $4000\,\mathrm{ng/mL}$ sementara ULOQ $= 1000\,\mathrm{ng/mL}$, pengenceran $1:5$ memakai plasma blangko menempatkannya di $800\,\mathrm{ng/mL}$ (di dalam kurva). Bila terukur $780\,\mathrm{ng/mL}$, hasil terkoreksi adalah $3900\,\mathrm{ng/mL}$ ($-2{,}5\%$, **LULUS**). Latihan: hitung faktor pengenceran minimum untuk mengukur sampel $12\,000\,\mathrm{ng/mL}$ pada ULOQ $1000\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi batas bawah dan atas rentang kerja ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Kritis pada analisis sampel farmakokinetika $C_{\max}$ (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencerkan sampel plasma pekat menggunakan fase gerak air/organik padahal validasi dilakukan pada matriks plasma.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi laporan validasi dan jejak audit (audit trail) data elektronik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum elemen wajib laporan validasi agar tahan terhadap inspeksi regulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Laporan validasi harus mencatat asal dan CoA standar pembanding, versi SOP, seluruh run (baik lulus maupun gagal beserta alasannya), aturan integrasi ulang kromatogram (re-integration), serta ringkasan statistik lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi ulang manual hanya boleh dilakukan jika ada justifikasi tertulis yang terdokumentasi dan terekam pada audit trail perangkat lunak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci parameter integrasi otomatis selama validasi; hindari menyetel ulang garis dasar secara manual pada sampel uji tanpa persetujuan penyelia QA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dalam 10 batch validasi terdapat 1 batch gagal akibat penyumbatan jarum autosampler, batch tersebut tetap harus dilaporkan pada tabel riwayat run lengkap disertai penjelasan teknis. Latihan: sebutkan mengapa penyimpanan seluruh data mentah ber-audit trail sangat ditekankan pada regulasi GLP/GCP.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup aspek dokumentasi dan integritas data validasi LC-MS/MS. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur jaminan mutu laboratorium terakreditasi (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus atau menyembunyikan batch validasi yang gagal agar laporan terlihat bersih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Incurred Sample Reanalysis (ISR), Carryover, dan Stabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengujian lanjutan selama studi nyata (incurred samples) untuk membuktikan ketahanan metode di luar sampel QC buatan.</p>

  <details>
  <summary><h3>A. Tujuan dan perhitungan kriteria lulus Incurred Sample Reanalysis (ISR)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persen selisih antara analisis awal dan ulangan sampel studi nyata menurut aturan ICH M10.</p>
  <h4>Poin bahasan</h4>
  <p>Sampel QC buatan tidak mencerminkan metabolit, ikatan protein alami, atau efek ko-medikasi yang ada dalam sampel pasien nyata. ISR mewajibkan pengujian ulang sebagian sampel studi aktual pada hari berbeda guna memverifikasi reproduksibilitas metode.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\%\mathrm{Diff} = \frac{C_{\mathrm{ulang}} - C_{\mathrm{awal}}}{(C_{\mathrm{ulang}} + C_{\mathrm{awal}})/2} \times 100\%$. Syarat lulus: minimal $67\%$ ($2/3$) sampel ISR memiliki $\%\mathrm{Diff}$ dalam $\pm 20\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sampel yang mewakili sekitar $C_{\max}$ (tinggi) dan fase eliminasi (sekitar $3\times$ LLOQ); jumlah minimal biasanya $10\%$ dari total sampel studi (atau $100$ sampel ditambah $5\%$ sisanya bila total $>1000$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil awal $C_{\mathrm{awal}} = 100{,}0\,\mathrm{ng/mL}$ dan hasil ulang $C_{\mathrm{ulang}} = 118{,}0\,\mathrm{ng/mL}$, maka rerata $= 109{,}0$ dan $\%\mathrm{Diff} = (18/109)\times 100\% = +16{,}5\%$ (**LULUS**). Latihan: hitung $\%\mathrm{Diff}$ bila $C_{\mathrm{awal}} = 50{,}0$ dan $C_{\mathrm{ulang}} = 64{,}0\,\mathrm{ng/mL}$, lalu tentukan status kelulusannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rumus dan kriteria ISR sesuai ICH M10. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengungkap masalah back-conversion metabolit (Bab 8.D) dan ketidakstabilan yang lolos dari QC buatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $C_{\mathrm{awal}}$ tunggal sebagai penyebut rumus $\%\mathrm{Diff}$ alih-alih rata-rata keduanya.</p>
  </details>

  <details>
  <summary><h3>B. Penyebab umum kegagalan ISR dan langkah investigasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosa akar penyebab saat lebih dari sepertiga sampel ISR menyimpang di atas 20%.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan ISR umumnya dipicu oleh ketidakstabilan obat/metabolit selama siklus beku-cair, dekonjugasi asil-glukuronida menjadi obat induk, ketidakstabilan dalam autosampler, variabilitas efek matriks antar subjek, atau masalah homogenitas pencampuran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan pola penyimpangan memberi petunjuk: jika $C_{\mathrm{ulang}}$ selalu lebih tinggi dari $C_{\mathrm{awal}}$, curigai evaporasi pelarut atau back-conversion metabolit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat ISR gagal, tahan pelaporan data studi, tinjau kembali kromatogram awal vs ulang, periksa catatan suhu freezer dan durasi penyimpanan, lalu lakukan eksperimen uji pemicu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seluruh sampel pasien $C_{\max}$ yang kaya metabolit glukuronida naik $+35\%$ pada ulangan kedua sementara QC murni tidak berubah, indikasi kuat terjadi dekonjugasi metabolit selama penyimpanan. Latihan: sebutkan penyebab tersering jika $C_{\mathrm{ulang}}$ selalu lebih rendah daripada $C_{\mathrm{awal}}$ pada sampel yang disimpan lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada investigasi analitik kegagalan ISR di laboratorium bioanalisis. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemecahan masalah stabilitas (subbab D).</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pelaporan data farmakokinetika tanpa menyelidiki akar masalah kegagalan ISR.</p>
  </details>

  <details>
  <summary><h3>C. Uji kuantitatif carryover dan strategi pembersihan injektor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur besar carryover pada blangko tepat setelah standar ULOQ dan merancang solusi perbaikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Carryover dinilai dengan menyuntikkan satu atau lebih sampel blangko matriks tepat setelah injeksi standar kalibrasi tertinggi (ULOQ) dalam setiap validasi maupun batch rutin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penerimaan: respons carryover pada blangko pertama tidak boleh melampaui $20\%$ respons LLOQ dan $5\%$ respons IS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika carryover gagal, tingkatkan komposisi pelarut pencuci jarum (mis. tambahkan isopropanol/asetonitril/asam format), tambahkan pencucian aktif di luar/dalam jarum, atau lakukan injeksi blangko penyangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika respons LLOQ adalah $8000\,\mathrm{counts}$ dan blangko tepat sesudah ULOQ memberi $2400\,\mathrm{counts}$, maka carryover sebesar $30\%$ (**GAGAL** batas $20\%$). Latihan: berapa batas maksimum counts yang diperbolehkan jika respons LLOQ hanya $4500\,\mathrm{counts}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria dan mitigasi carryover LC-MS/MS; kompatibilitas pelarut cuci telah disinggung di Bab 2.E. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pencemaran sampel eliminasi rendah yang kebetulan berada tepat di belakang sampel $C_{\max}$ tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan dua sampel blangko lalu hanya melaporkan hasil blangko kedua untuk menyembunyikan kegagalan carryover pada blangko pertama.</p>
  </details>

  <details>
  <summary><h3>D. Protokol uji stabilitas lengkap: bench-top, freeze-thaw, dan jangka panjang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pengujian stabilitas analit dalam matriks biologis sesuai kondisi nyata penanganan sampel.</p>
  <h4>Poin bahasan</h4>
  <p>ICH M10 mewajibkan uji stabilitas meliputi: stabilitas suhu ruang (bench-top, mis. $4\text{–}6\,\mathrm{jam}$), stabilitas siklus beku-cair (minimal 3 siklus), stabilitas ekstrak di autosampler (mis. $24\text{–}48\,\mathrm{jam}$), stabilitas larutan stok, serta stabilitas beku jangka panjang ($-20\,^\circ\mathrm{C}$ atau $-80\,^\circ\mathrm{C}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh uji stabilitas dievaluasi pada minimal 3 ulangan LQC dan HQC terhadap kurva kalibrasi segar (kriteria akurasi $\pm 15\%$, presisi $\le 15\%\,CV$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika analit sensitif terhadap esterase atau oksidasi, tambahkan inhibitor enzim (mis. NaF/diklorvos) atau antioksidan (asam askorbat) segera saat pengambilan darah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila LQC nominal $3{,}0\,\mathrm{ng/mL}$ pasca 3 siklus beku-cair menunjukkan rerata $2{,}75\,\mathrm{ng/mL}$ (akurasi $91{,}7\%$, $\%CV = 4{,}1\%$), maka analit dinyatakan stabil melalui 3 siklus tersebut. Latihan: sebutkan mengapa stabilitas darah utuh (whole blood) kadang perlu diuji terpisah dari plasma.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup desain uji stabilitas ICH M10 untuk bioanalisis LC-MS/MS. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keabsahan penyimpanan sampel uji klinis dan forensik (Bab 17–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji stabilitas jangka panjang hanya menggunakan larutan stok standar dalam metanol, bukan dalam matriks biologis nyata.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan analit fotolabil dan sensitif terhadap oksidasi/pH</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kontrol lingkungan khusus selama preparasi sampel untuk menjaga kestabilan analit rapuh.</p>
  <h4>Poin bahasan</h4>
  <p>Senyawa seperti vitamin D, asam retinoat, dan beberapa obat kardiovaskular cepat terurai oleh cahaya UV lampu laboratorium atau oksidasi udara. Kontrol operasional menggunakan tabung amber, lampu kuning redup, dan pendinginan es.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator awal fotodegradasi: penurunan sinyal secara acak pada sampel yang berada di baris depan baki autosampler transparan dibandingkan sampel di rak tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bungkus labu larutan stok dengan foil aluminium, gunakan pelat 96-sumur hitam/buram, dan verifikasi stabilitas di atas meja kerja dengan pencahayaan aktual laboratorium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika vitamin D3 terdegradasi $25\%$ dalam $2\,\mathrm{jam}$ di bawah lampu neon putih namun hanya $2\%$ di ruang berfilter cahaya kuning/tabung amber, ubah SOP preparasi agar seluruh proses dilakukan dalam kondisi terlindung cahaya. Latihan: sebutkan dua contoh modifikasi fisik vial atau lingkungan kerja untuk analit sensitif oksidasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada mitigasi degradasi non-termal dalam bioanalisis LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan erat dengan analisis vitamin dan biomarker endogen rapuh (Bab 16–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan penimbangan dan pengenceran standar fotolabil tepat di bawah lampu LED putih terang tanpa menggunakan wadah amber.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Trace Obat dan Farmakokinetika Kuantitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi LC-MS/MS dalam pengukuran konsentrasi obat kelumit untuk perhitungan parameter farmakokinetika (PK).</p>

  <details>
  <summary><h3>A. Pengukuran profil konsentrasi-waktu plasma dan parameter PK dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan ketepatan data LC-MS/MS dengan perhitungan $C_{\max}$, $T_{\max}$, $t_{1/2}$, dan $AUC$.</p>
  <h4>Poin bahasan</h4>
  <p>Studi farmakokinetika mengambil serial sampel plasma sejak sebelum pemberian dosis ($t=0$) hingga beberapa waktu paruh eliminasi. Ketajaman LLOQ LC-MS/MS menentukan sejauh mana ekor kurva eliminasi dapat dipetakan dengan akurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas di bawah kurva ($AUC_{0\text{–}t}$) dihitung menggunakan aturan trapesium: $AUC = \sum \frac{C_i + C_{i+1}}{2}(t_{i+1} - t_i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan rentang kurva kalibrasi mencakup dari di bawah $5\%$ nilai $C_{\max}$ (sebagai target LLOQ) hingga sedikit di atas $C_{\max}$ tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua titik konsentrasi berurutan $C_1 = 80\,\mathrm{ng/mL}$ ($t_1 = 2\,\mathrm{jam}$) dan $C_2 = 50\,\mathrm{ng/mL}$ ($t_2 = 4\,\mathrm{jam}$), segmen $AUC_{2\text{–}4} = \frac{80+50}{2}(4-2) = 130\,\mathrm{ng\cdot h/mL}$. Latihan: hitung segmen $AUC_{4\text{–}8}$ jika $C_3 = 20\,\mathrm{ng/mL}$ pada $t_3 = 8\,\mathrm{jam}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada peran data analitik LC-MS/MS dalam farmakokinetika; pemodelan kompartemen populasi lanjutan tidak diuraikan. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan validasi ICH M10 (Bab 12) pada studi bioekivalensi dan uji klinis fase I–III.</p>
  <h4>Kesalahan umum</h4>
  <p>Memiliki LLOQ terlalu tinggi sehingga fase eliminasi akhir tidak terdeteksi dan estimasi $AUC_{0\text{–}\infty}$ menjadi meleset jauh.</p>
  </details>

  <details>
  <summary><h3>B. Skrining kaset (cassette dosing / N-in-1) dalam penemuan obat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan throughput dan risiko interaksi obat pada pendekatan N-in-1 LC-MS/MS.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tahap skrining awal penemuan obat (drug discovery), beberapa kandidat obat (mis. 4–8 senyawa) diberikan bersamaan ke satu hewan uji lalu seluruhnya diukur serentak dalam satu injeksi LC-MS/MS multi-MRM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi waktu dan jumlah hewan uji turun sebesar faktor $N$ (jumlah senyawa dalam kaset).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari memasukkan dua kandidat ber-isobar massa sama dalam satu kaset kecuali pemisahan kromatografi sudah terjamin, dan verifikasi kandidat pemenang dengan dosis tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindai 6 kandidat dalam satu kaset pada 10 titik waktu menghemat dari $60$ sampel menjadi $10$ sampel hewan uji ($6\times$ lebih cepat). Latihan: sebutkan satu risiko farmakologis utama yang dapat membuat hasil kaset meleset dari dosis tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi LC-MS/MS tahap penemuan obat pra-regulasi. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penjadwalan MRM cepat (Bab 7) untuk mengukur banyak analit sekaligus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil skrining kaset secara langsung untuk pengajuan izin edar regulasi tanpa validasi dosis tunggal.</p>
  </details>

  <details>
  <summary><h3>C. Mikrosampling: Dried Blood Spots (DBS) dan VAMS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelebihan pengiriman suhu ruang dan tantangan efek hematokrit pada analisis tetesan darah kering.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik mikrosampling mengumpulkan hanya $10\text{–}30\,\mu\mathrm{L}$ darah di atas kartu selulosa (DBS) atau ujung penyerap volumetrik (VAMS). Kelebihannya mencakup pengambilan invasif minimal (mis. pediatrik) dan stabilitas tinggi selama transportasi tanpa rantai dingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada DBS klasik, variasi hematokrit ($Hct$) memengaruhi viskositas sebaran tetesan darah di kertas sehingga mengubah jumlah volume darah dalam tiap cakram lubang (punch).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ujung penyerap volumetrik (VAMS) atau punch keseluruhan tetesan terukur untuk meniadakan bias hematokrit, dan ekstrak dengan pelarut organik ber-IS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila cakram DBS standar mengambil $3{,}0\,\mu\mathrm{L}$ darah pada $Hct = 40\%$, kenaikan $Hct$ ke $60\%$ dapat memampatkan tetesan hingga cakram berisi $3{,}6\,\mu\mathrm{L}$ ($+20\%$ bias positif). Latihan: sebutkan satu keuntungan operasional VAMS dibandingkan punch cakram DBS standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aspek preparasi dan analitik LC-MS/MS untuk mikrosampling. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk uji pediatrik dan pemantauan obat jarak jauh di klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan rasio partisi obat antara sel darah merah dan plasma saat membandingkan data DBS dengan data plasma.</p>
  </details>

  <details>
  <summary><h3>D. Analisis obat pada jaringan (homogenat) dan cairan biologis alternatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan preparasi dan koreksi faktor pengenceran saat mengukur obat di hati, otak, atau CSF.</p>
  <h4>Poin bahasan</h4>
  <p>Jaringan padat seperti hati atau otak harus dihomogenisasi dalam buffer/air (biasanya rasio massa:volume $1:3$ hingga $1:9$) sebelum ekstraksi PPT/LLE. Konsentrasi jaringan akhir wajib dikalikan faktor pengenceran homogenat total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $1\,\mathrm{g}$ jaringan yang ditambahkan $3\,\mathrm{mL}$ buffer (asumsi densitas jaringan $\approx 1\,\mathrm{g/mL}$), faktor pengenceran homogenat $DF = (1+3)/1 = 4\times$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva kalibrasi matriks serupa (matched tissue homogenate) atau buktikan secara validasi bahwa plasma pengganti tidak memberi perbedaan efek matriks signifikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika homogenat otak ($DF = 4\times$) menunjukkan konsentrasi $25{,}0\,\mathrm{ng/mL}$ dari kurva kalibrasi, kadar obat sebenarnya di jaringan otak adalah $25{,}0 \times 4 = 100{,}0\,\mathrm{ng/g}$. Latihan: hitung kadar hati ($\mathrm{ng/g}$) bila $0{,}5\,\mathrm{g}$ hati dihomogenisasi dengan $4{,}5\,\mathrm{mL}$ buffer dan terukur $18{,}0\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup penanganan ekstrak jaringan pada LC-MS/MS; detail prosedur diseksi hewan di luar cakupan. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias efek matriks tinggi yang lazim ditemukan pada ekstrak homogenat organ (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan langsung konsentrasi homogenat dalam $\mathrm{ng/mL}$ sebagai $\mathrm{ng/g}$ tanpa mengalikan faktor pengenceran homogenisasi.</p>
  </details>

  <details>
  <summary><h3>E. Kuantifikasi fraksi obat bebas (unbound fraction / f_u) dari dialisis kesetimbangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur konsentrasi obat tak terikat protein plasma guna memprediksi efektivitas farmakologi sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Hanya fraksi obat bebas ($f_u$) yang dapat menembus membran sel menuju target reseptor. Dialisis kesetimbangan memisahkan plasma dan buffer melalui membran semipermeabel; kedua sisi dicampur secara matrix-matched (plasma+buffer kosong vs buffer+plasma kosong) sebelum injeksi LC-MS/MS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$f_u = \frac{C_{\mathrm{buffer}}}{C_{\mathrm{plasma}}}$, di mana rasio dihitung dari perbandingan luas puncak analit/IS setelah pencampuran matriks identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pencampuran matrix-matching (1:1 plasma dialisis dengan buffer segar, dan 1:1 buffer dialisis dengan plasma blangko) agar tidak perlu membuat dua kurva kalibrasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rasio luas puncak $A_{\mathrm{analit}}/A_{\mathrm{IS}}$ sisi buffer adalah $0{,}12$ dan sisi plasma adalah $2{,}40$, maka $f_u = 0{,}12 / 2{,}40 = 0{,}050$ ($5{,}0\%$ obat bebas, $95\%$ terikat protein). Latihan: hitung $f_u$ jika sisi buffer memberi rasio $0{,}045$ dan sisi plasma memberi $3{,}00$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengukuran analitik $f_u$ menggunakan LC-MS/MS. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi kuantifikasi rasio analit/IS presisi tinggi (Bab 11) dengan DMPK.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis langsung sisi buffer dalam air murni vs sisi plasma tanpa matrix-matching sehingga efek matriks mendistorsi nilai $f_u$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Identifikasi dan Kuantifikasi Metabolit Obat (DMPK)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas strategi pelacakan metabolit fase I dan fase II menggunakan pemindaian pemicu LC-MS/MS dan pergeseran massa karakteristik.</p>

  <details>
  <summary><h3>A. Pergeseran massa khas biotransformasi fase I dan fase II</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pergeseran $m/z$ yang umum terjadi akibat oksidasi, hidrolisis, serta reaksi konjugasi.</p>
  <h4>Poin bahasan</h4>
  <p>Biotransformasi fase I memodifikasi gugus fungsi obat (mis. hidroksilasi $+16\,\mathrm{u}$, O- atau N-demetilasi $-14\,\mathrm{u}$, reduksi $+2\,\mathrm{u}$). Reaksi fase II menambahkan gugus polar besar untuk ekskresi (glukuronidasi $+176\,\mathrm{u}$, sulfasi $+80\,\mathrm{u}$, asetilasi $+42\,\mathrm{u}$, konjugasi glutation $+305\,\mathrm{u}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa tepat tipikal: $+\mathrm{O} = +15{,}9949\,\mathrm{u}$, $-\mathrm{CH_2} = -14{,}0157\,\mathrm{u}$, glukuronida $= +176{,}0321\,\mathrm{u}$, dan sulfat $= +79{,}9568\,\mathrm{u}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun daftar pergeseran massa kandidat dari struktur obat induk terlebih dahulu, lalu jalankan pemindaian MRM terprediksi atau pencarian otomatis pada HRMS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika obat induk bermassa $[M+H]^+ = 300{,}15$, metabolit monohidroksilasi muncul di $316{,}15$, hasil N-demetilasi di $286{,}13$, dan konjugat glukuronida di $476{,}18$. Latihan: prediksi posisi $[M+H]^+$ metabolit sulfasi dan asetilasi dari obat induk bermassa $[M+H]^+ = 260{,}12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pergeseran massa metabolit dalam LC-MS/MS; rincian mekanisme enzim CYP450 di luar cakupan. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan produk metabolisme sebelum kuantifikasi konjugat (subbab D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari hanya produk hidroksilasi tunggal tanpa menguji metabolit fase II yang sering mendominasi ekskresi urin.</p>
  </details>

  <details>
  <summary><h3>B. Precursor Ion Scan dan Neutral Loss Scan untuk penemuan metabolit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan pemindaian klasik QqQ guna melacak keluarga metabolit yang memiliki fragmen atau kehilangan netral bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Metabolit sering mempertahankan sebagian besar kerangka inti obat induk sehingga berbagi ion produk khas (dideteksi dengan Precursor Ion Scan). Konjugat fase II melepaskan gugus konjugat netral secara seragam (dideteksi dengan Neutral Loss Scan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan netral klasik fase II: glukuronida kehilangan $176\,\mathrm{u}$ ($\mathrm{C_6H_8O_6}$) pada ESI+, sulfat kehilangan $80\,\mathrm{u}$ ($\mathrm{SO_3}$), dan glutation kehilangan $129\,\mathrm{u}$ (asam piroglutamat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Neutral Loss Scan $176\,\mathrm{u}$ pada rentang $m/z\,350\text{–}800$ untuk melacak seluruh glukuronida baru tanpa perlu mengetahui struktur metabolit sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah metabolit glukuronida muncul pada Neutral Loss Scan $176\,\mathrm{u}$ di $m/z\,526$, maka aglikon induk atau hidroksilasinya berada di $526 - 176 = 350\,\mathrm{u}$. Latihan: tentukan mode pindai QqQ dan nilai $\Delta m$ yang cocok untuk mendeteksi konjugat glutation tanpa standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi pemindaian metabolit di QqQ; pencarian HRMS defek massa dibahas singkat di subbab C. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung empat mode QqQ yang dijelaskan di Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan Neutral Loss Scan $176\,\mathrm{u}$ pada konsentrasi terlalu rendah tanpa memvalidasi sensitivitas terhadap puncak matriks.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan lokasi metabolisme melalui perbandingan MS/MS induk dan metabolit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan cincin atau bagian molekul mana yang mengalami oksidasi atau konjugasi melalui pergeseran fragmen.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan spektrum Product Ion Scan obat induk dan metabolit berdampingan. Fragmen produk yang **tetap** menandakan bagian tersebut tidak termodifikasi; fragmen yang **bergeser** sebesar $+16\,\mathrm{u}$ menandakan lokasi terjadinya hidroksilasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip lokalisasi: bila obat induk $300 \to 150, 180$ menghasilkan metabolit $316 \to 150, 196$, maka oksidasi terjadi pada bagian fragmen $180$ yang tidak termasuk dalam inti $150$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan fragmentasi MS/MS pada energi tumbukan bertingkat ($15, 30, 45\,\mathrm{eV}$) agar fragmen diagnostik kunci di seluruh kerangka molekul terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu obat $[M+H]^+ = 340$ menghasilkan fragmen utama $m/z\,120$ (cincin A) dan $m/z\,220$ (cincin B). Metabolit terhidroksilasi ($356$) menunjukkan fragmen $m/z\,120$ dan $m/z\,236$, membuktikan oksidasi terjadi di cincin B. Latihan: tentukan lokasi modifikasi jika obat $280 \to 110, 170$ menghasilkan metabolit demetilasi $266 \to 96, 170$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada elusidasi situs metabolisme LC-MS/MS; konfirmasi posisi regioisomer eksak sering memerlukan NMR. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan interpretasi bila ada dua isomer hidroksilasi pada waktu retensi berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menentukan perubahan massa prekursor tanpa mengonfirmasi lokasi biotransformasi lewat pola pergeseran fragmen produk.</p>
  </details>

  <details>
  <summary><h3>D. Analisis metabolit konjugat secara langsung vs hidrolisis enzimatik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan keuntungan kuantifikasi konjugat utuh terhadap metode hidrolisis menjadi obat induk total.</p>
  <h4>Poin bahasan</h4>
  <p>Mengukur metabolit glukuronida atau sulfat secara langsung membutuhkan standar pembanding sintetik (yang sering mahal atau tidak tersedia) namun memberi informasi rasio induk:konjugat sejati. Hidrolisis enzimatik ($\beta$-glukuronidase/arilsulfatase) mengubah konjugat menjadi obat bebas sehingga mudah diukur sebagai konsentrasi total.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi terkonjugasi perkiraan dihitung dari selisih: $C_{\mathrm{konjugat}} = C_{\mathrm{total\,(pasca\,hidrolisis)}} - C_{\mathrm{bebas\,(pra\,hidrolisis)}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan kontrol hidrolisis internal (seperti morfin-3-glukuronida) untuk memastikan efisiensi enzim mendekati $100\%$ pada setiap batch.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu sampel urin menunjukkan kadar obat bebas $12\,\mathrm{ng/mL}$ sebelum hidrolisis dan $162\,\mathrm{ng/mL}$ sesudah hidrolisis lengkap, maka fraksi terkonjugasi setara $150\,\mathrm{ng/mL}$ ($92{,}6\%$ dari total). Latihan: hitung persen fraksi obat bebas jika kadar pra-hidrolisis $40\,\mathrm{ng/mL}$ dan pasca-hidrolisis $200\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pilihan strategi kuantifikasi konjugat di LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode standar di laboratorium anti-doping dan toksikologi urin (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kondisi hidrolisis asam terlalu keras yang ikut merusak struktur obat induk atau memicu artefak degradasi.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi stabilitas metabolik mikrosom hati dan waktu paruh in vitro</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan LC-MS/MS cepat untuk mengukur laju hilangnya obat induk dalam inkubasi mikrosom hati.</p>
  <h4>Poin bahasan</h4>
  <p>Uji stabilitas mikrosomal mengukur sisa persentase luas puncak obat induk (dinormalisasi IS) terhadap waktu inkubasi ($0, 5, 15, 30, 60\,\mathrm{min}$) untuk menghitung konstanta laju eliminasi ($k$) dan waktu paruh intrinsik ($t_{1/2}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peluruhan orde pertama: $\ln(\%\mathrm{sisa}) = \ln(100) - kt$, dan $t_{1/2} = \frac{0{,}693}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sampel kontrol tanpa kofaktor NADPH guna membedakan degradasi kimia/non-CYP dari metabolisme enzimatik sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika persentase sisa obat induk turun dari $100\%$ ($t=0$) menjadi $50\%$ pada $t=20\,\mathrm{min}$ dan $25\%$ pada $t=40\,\mathrm{min}$, maka $k = 0{,}693/20 = 0{,}0347\,\mathrm{min}^{-1}$ dan $t_{1/2} = 20\,\mathrm{min}$. Latihan: hitung $t_{1/2}$ jika konstanta kemiringan regresi semilog adalah $k = 0{,}0231\,\mathrm{min}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengukuran analitik sisa obat induk DMPK menggunakan LC-MS/MS. Sumber: Korfmacher (2005), Using Mass Spectrometry for Drug Metabolism Studies.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan throughput tinggi MRM untuk skrining kandidat obat awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hilangnya sinyal obat induk tanpa kofaktor NADPH sebagai klirens metabolik cepat padahal disebabkan hidrolisis esterase atau adsorpsi tabung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kuantifikasi Biomarker Endogen dan Pendekatan Surrogate Matrix</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan tantangan khas pengukuran senyawa endogen yang selalu hadir di dalam matriks blangko biologis.</p>

  <details>
  <summary><h3>A. Tantangan ketiadaan matriks blangko bebas analit pada biomarker</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kurva kalibrasi matriks biasa gagal saat analit sudah ada secara alami di plasma/serum.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan obat asing (eksogen), biomarker endogen (seperti hormon steroid, asam empedu, neurotransmiter, atau vitamin) sudah terdapat pada kadar basal di dalam setiap sampel kontrol sehat. Hal ini menyebabkan kurva kalibrasi biasa memiliki intersep positif besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima pendekatan baku untuk biomarker: (1) surrogate matrix, (2) surrogate analyte, (3) standard addition, (4) background subtraction, dan (5) matriks yang dilucuti (stripped matrix).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi konsistensi kemiringan (parallelism) antara matriks pengganti (surrogate) dan matriks biologis nyata menggunakan QC pada minimal dua level sebelum mengunci metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kadar basal kortisol di plasma blangko sebesar $80\,\mathrm{ng/mL}$, penambahan standar $10\,\mathrm{ng/mL}$ menghasilkan $90\,\mathrm{ng/mL}$ sehingga LLOQ di bawah $80\,\mathrm{ng/mL}$ mustahil dibuat pada plasma utuh tanpa pelucutan atau surrogate matrix. Latihan: sebutkan dua kekurangan metode pengurangan latar belakang (background subtraction) untuk biomarker.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kerangka kuantifikasi biomarker LC-MS/MS; detail biomarker protein besar immunoassay (LBA) di luar cakupan. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci keberhasilan analisis hormon steroid dan biomarker klinis (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kadar basal endogen dalam lot plasma blangko sehingga seluruh sampel pasien terbaca bias negatif secara sistematis.</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan surrogate matrix (matriks pengganti) dan uji paralelisme</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan buffer BSA atau serum bebas karbon aktif (charcoal-stripped) serta memverifikasi kesamaan respons.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks pengganti seperti larutan buffer albumin ($4\text{–}5\%$ BSA) atau serum yang dilucuti karbon aktif (stripped serum) menyediakan latar belakang bebas analit. Namun, efisiensi ekstraksi dan efek matriksnya wajib dibuktikan setara dengan sampel biologis nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji paralelisme membandingkan kemiringan kurva: rasio $Slope_{\mathrm{nyata}} / Slope_{\mathrm{surrogate}}$ umumnya diharapkan berada dalam kisaran $0{,}85\text{–}1{,}15$ (akurasi QC matriks nyata $\pm 15\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan selalu sampel QC di dalam matriks biologis asli (mis. plasma manusia terkumpul) yang kadar basalnya telah diukur presisi guna memverifikasi kesesuaian ekstraksi terhadap kurva surrogate.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kemiringan kurva standar dalam serum stripped adalah $0{,}0420$ dan kemiringan penambahan standar pada serum manusia asli adalah $0{,}0405$, maka rasio paralelisme sebesar $0{,}0405/0{,}0420 = 0{,}964$ (selisih $-3{,}6\%$, **MEMENUHI**). Latihan: hitung rasio paralelisme jika $Slope_{\mathrm{surrogate}} = 0{,}050$ dan $Slope_{\mathrm{nyata}} = 0{,}038$, lalu beri penilaian kelayakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian paralelisme matriks pengganti pada LC-MS/MS. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan pemantauan efek matriks (Bab 9) dan QC klinis (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai air murni sebagai surrogate matrix untuk mengekstraksi steroid lipofilik tanpa menguji perbedaan recovery terhadap serum kaya protein.</p>
  </details>

  <details>
  <summary><h3>C. Pendekatan surrogate analyte (analit pengganti berlabel isotop stabil)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun kurva kalibrasi menggunakan analog isotop stabil di dalam matriks biologis asli tanpa melucuti matriks.</p>
  <h4>Poin bahasan</h4>
  <p>Pada metode surrogate analyte, standar kalibrasi dibuat menggunakan analit berlabel isotop stabil (mis. $^{13}\mathrm{C}_3$-testosteron) yang langsung di-spike ke dalam plasma pasien/kontrol asli. Karena matriks asli tidak diubah, efek matriks dan recovery ekstraksi sangat autentik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor respons relatif ($RRF$) antara analit asli dan surrogate analyte wajib diukur di pelarut murni: $RRF = \frac{Slope_{\mathrm{asli}}}{Slope_{\mathrm{surrogate}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dua label isotop berbeda: satu untuk surrogate analyte pembentuk kurva kalibrasi dan satu lagi (bermassa lain) sebagai standar internal tetap (SIL-IS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kurva kalibrasi $^{13}\mathrm{C}_3$-analit di plasma asli memiliki kemiringan $0{,}0200$ dan faktor respons relatif $RRF = 1{,}00$, sampel pasien dengan rasio $0{,}45$ menghasilkan kadar $0{,}45/0{,}0200 = 22{,}5\,\mathrm{ng/mL}$. Latihan: hitung kadar terkoreksi bila $RRF = 0{,}90$ (analit asli $10\%$ lebih lemah dibanding surrogate).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep analit pengganti LC-MS/MS; keterbatasan ketersediaan dua isotop berbeda diperhatikan. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi elegan saat matriks stripped masih menyisakan jejak analit atau mengubah kelarutan protein.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penentuan nilai faktor respons relatif ($RRF$) saat menggunakan molekul berlabel deuterium sebagai surrogate analyte.</p>
  </details>

  <details>
  <summary><h3>D. Metode adisi standar (standard addition) untuk sampel terbatas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan penambahan bertingkat analit ke dalam setiap alikuot sampel uji guna meniadakan efek matriks total.</p>
  <h4>Poin bahasan</h4>
  <p>Metode adisi standar membagi sampel menjadi beberapa alikuot (mis. tanpa spike dan ditambah $1\times, 2\times, 3\times$ standar). Perpotongan sumbu-x negatif dari garis regresi linear langsung menyatakan konsentrasi endogen sejati ($C_0$) dalam sampel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika persamaan regresi adalah $y = a x_{\mathrm{spike}} + b$, maka konsentrasi endogen $C_0 = \frac{b}{a}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan adisi standar terutama untuk penetapan kadar akurat satu kali (mis. penetapan nilai QC matriks asli atau studi kecil), karena membutuhkan beberapa injeksi per sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika persamaan adisi standar pada serum pasien menghasilkan $y = 0{,}025 x + 0{,}75$ (dengan $x$ dalam $\mathrm{pg/mL}$), maka konsentrasi endogen pasien adalah $C_0 = 0{,}75 / 0{,}025 = 30{,}0\,\mathrm{pg/mL}$. Latihan: hitung kadar endogen bila diperoleh $y = 0{,}040 x + 1{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penerapan adisi standar untuk biomarker endogen LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi nilai nominal QC matriks asli pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan terlalu sedikit jumlah spike atau rentang spike jauh lebih besar dari kadar endogen sehingga akurasi ekstrapolasi intersep turun.</p>
  </details>

  <details>
  <summary><h3>E. Pendekatan signature peptide untuk biomarker protein dengan LC-MS/MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur biomarker protein target menggunakan peptida unik hasil digesti tripsin pada QqQ MRM.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk protein berukuran besar yang melampaui rentang massa QqQ, sampel dicerna dengan tripsin lalu satu atau dua peptida unik (signature/proteotypic peptide) dipantau melalui MRM. Metode ini mengungguli ELISA dalam hal selektivitas terhadap varian isoform dan bebas reaksi silang antibodi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat signature peptide: unik untuk protein target, panjang $7\text{–}20$ residu, bebas metionin/sistein (rentan oksidasi), dan bebas modifikasi pasca-translasi diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan standar internal peptida sintetis berlabel berat (AQUA peptide) sedini mungkin dalam alur preparasi untuk mengompensasi variasi efisiensi digesti dan efek matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu protein bermassa $60\,\mathrm{kDa}$ diukur melalui peptida triptik bermassa $1200\,\mathrm{Da}$ ($1200\,\mathrm{mg/mmol}$ atau $1{,}2\,\mathrm{ng/pmol}$), konsentrasi molar $10\,\mathrm{nM}$ peptida setara secara stoikiometrik $1:1$ dengan $10\,\mathrm{nM}$ ($600\,\mathrm{ng/mL}$) protein utuh. Latihan: hitung konsentrasi massa protein ($\mathrm{ng/mL}$) bila terukur $2{,}5\,\mathrm{nM}$ peptida penanda untuk protein ber-BM $40\,\mathrm{kDa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup jembatan kuantifikasi peptida MRM pada QqQ; proteomik penemuan shotgun dibahas pada Buku 03. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perluasan kekuatan QqQ MRM ke dunia biomarker klinis protein.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih peptida penanda yang mengandung metionin sehingga sinyal terbagi antara bentuk utuh dan bentuk teroksidasi ($+16\,\mathrm{u}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Laboratorium Klinik: TDM, Hormon Steroid, dan Skrining Bayi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi diagnostik medis rutin LC-MS/MS dengan penekanan pada keunggulan selektivitas terhadap immunoassay.</p>

  <details>
  <summary><h3>A. Pemantauan Obat Terapeutik (TDM) untuk imunosupresan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan LC-MS/MS dalam memantau takrolimus, siklosporin, sirolimus, dan everolimus di darah utuh.</p>
  <h4>Poin bahasan</h4>
  <p>Obat imunosupresan memiliki indeks terapeutik sangat sempit dan terdistribusi kuat di dalam sel darah merah. Immunoassay sering menunjukkan bias positif $15\text{–}30\%$ akibat reaksi silang dengan metabolit tidak aktif, sedangkan LC-MS/MS mengukur obat induk secara spesifik dalam satu panel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target rentang terapeutik darah utuh takrolimus umumnya berada di kisaran $5\text{–}15\,\mathrm{ng/mL}$ (konsentrasi palung / trough level).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan lisis sel darah utuh menggunakan campuran seng sulfat dan metanol (ber-IS) guna melepaskan obat dari eritrosit sebelum pemisahan kromatografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika immunoassay melaporkan kadar takrolimus $12{,}8\,\mathrm{ng/mL}$ sementara LC-MS/MS mengukur kadar obat induk murni $10{,}0\,\mathrm{ng/mL}$, maka bias positif akibat reaksi silang metabolit sebesar $(12{,}8-10{,}0)/10{,}0 = +28\%$. Latihan: sebutkan mengapa darah utuh (bukan plasma) wajib dipakai untuk TDM takrolimus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi analitik TDM LC-MS/MS; penetapan dosis klinis adalah kewenangan dokter. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan preparasi PPT lisis darah (Bab 10) dan QC presisi tinggi (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu kolom terlalu rendah pada analisis siklosporin/takrolimus sehingga puncak melebar akibat isomerisasi rotasi lambat.</p>
  </details>

  <details>
  <summary><h3>B. Analisis hormon steroid kelumit rendah dan penghindaran reaksi silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan LC-MS/MS menjadi standar emas bagi testosteron wanita/anak, estradiol, dan kortisol.</p>
  <h4>Poin bahasan</h4>
  <p>Pada wanita dan anak-anak, kadar testosteron serum sangat rendah ($<50\,\mathrm{ng/dL}$ atau $<0{,}5\,\mathrm{ng/mL}$) sehingga immunoassay gagal akibat interferensi DHEA-S dan steroid serupa. LC-MS/MS dengan ekstraksi LLE/SPE atau derivatisasi dansil klorida mampu mengukur hingga kisaran $\mathrm{pg/mL}$ secara spesifik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konversi satuan klinis testosteron: $1\,\mathrm{nmol/L} = 28{,}84\,\mathrm{ng/dL} = 0{,}2884\,\mathrm{ng/mL}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fase gerak dengan $0{,}1\text{–}0{,}5\,\mathrm{mM}$ amonium fluorida pada mode negatif untuk estradiol, atau derivatisasi kimia terkendali bila LLOQ di bawah $5\,\mathrm{pg/mL}$ diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kadar testosteron terukur $1{,}5\,\mathrm{nmol/L}$ oleh LC-MS/MS, konversinya adalah $1{,}5 \times 28{,}84 = 43{,}3\,\mathrm{ng/dL}$ ($0{,}433\,\mathrm{ng/mL}$). Latihan: konversikan kadar $0{,}80\,\mathrm{nmol/L}$ testosteron ke satuan $\mathrm{ng/dL}$ dan $\mathrm{pg/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keunggulan analitik LC-MS/MS steroid dibanding immunoassay. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan strategi surrogate matrix (Bab 16) dan pemisahan isomer (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan puncak isobar kortisol/kortikosteron ko-elusi pada panel steroid urin tanpa menguji resolusi kromatografi.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran 25-hidroksi vitamin D2 dan D3 serta pemisahan epimer C3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan secara akurat metabolit aktif 25(OH)D2 dan 25(OH)D3 dari epimer tidak aktif 3-epi-25(OH)D3.</p>
  <h4>Poin bahasan</h4>
  <p>Epimer C3 memiliki massa eksak dan pola fragmentasi MRM identik dengan $25(\mathrm{OH})\mathrm{D}_3$ ($401 \to 383$ atau $383 \to 365$). Pada serum bayi dan beberapa pasien dewasa, kadar epimer bisa cukup tinggi sehingga wajib dipisahkan secara kromatografis (mis. kolom PFP/bifenil).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LC-MS/MS memungkinkan pelaporan terpisah antara $25(\mathrm{OH})\mathrm{D}_2$, $25(\mathrm{OH})\mathrm{D}_3$, dan total $25(\mathrm{OH})\mathrm{D}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi pemisahan epimer ($R_s \ge 1{,}5$) menggunakan standar murni 3-epi-25(OH)D3 saat pengembangan metode agar tidak terjadi bias positif klinis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang pasien bayi memiliki $25(\mathrm{OH})\mathrm{D}_3$ sejati $18\,\mathrm{ng/mL}$ dan 3-epi-25(OH)D3 sebesar $9\,\mathrm{ng/mL}$, metode yang gagal memisahkan epimer akan melaporkan $27\,\mathrm{ng/mL}$ (bias $+50\%$). Latihan: sebutkan jenis fase diam LC alternatif selain C18 yang sering dipilih untuk memisahkan epimer C3 vitamin D.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tantangan pemisahan isobar klinis LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh nyata prinsip pemisahan isomer pada Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan hanya standar 25(OH)D3 tanpa menyuntikkan standar epimer C3 saat uji spesifisitas.</p>
  </details>

  <details>
  <summary><h3>D. Skrining metabolik bayi baru lahir (Newborn Screening / NBS)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alur analisis cepat asilkarnitin dan asam amino dari kartu DBS menggunakan aliran injeksi (FIA-MS/MS).</p>
  <h4>Poin bahasan</h4>
  <p>Skrining bayi baru lahir mendeteksi puluhan kelainan metabolik bawaan (seperti PKU dan MSUD) dari satu tetes darah kering dalam waktu $<2\,\mathrm{menit}$ per sampel. Banyak protokol menggunakan injeksi langsung tanpa kolom (FIA-MS/MS) dengan mode Precursor Ion Scan ($m/z\,85$ untuk asilkarnitin) dan Neutral Loss Scan ($102\,\mathrm{u}$ untuk asam amino).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penanda khas fenilketonuria (PKU) adalah peningkatan rasio fenilalanin terhadap tirosin ($\mathrm{Phe/Tyr}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan panel standar internal berlabel isotop stabil multikomponen untuk seluruh asam amino dan asilkarnitin target agar kuantifikasi otomatis tetap presisi pada laju $>500$ sampel/hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kadar fenilalanin pada bayi sehat berkisar $60\,\mu\mathrm{M}$ dan tirosin $60\,\mu\mathrm{M}$ (rasio $\mathrm{Phe/Tyr} = 1{,}0$), nilai $\mathrm{Phe} = 240\,\mu\mathrm{M}$ dan $\mathrm{Tyr} = 40\,\mu\mathrm{M}$ memberi rasio $6{,}0$ (melebihi ambang rujuk skrining tipikal $\sim 2{,}0\text{–}3{,}0$). Latihan: sebutkan satu keunggulan dan satu kelemahan metode FIA-MS/MS dibanding LC-MS/MS berkolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas aplikasi skrining massal MS/MS klinik; penentuan diagnosis genetik konfirmasi di luar cakupan. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas QqQ untuk analisis throughput ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa FIA-MS/MS tidak memisahkan isomer seperti leusin/isoleusin/alolisoleusin sehingga kasus positif memerlukan uji tingkat kedua (second-tier) berkolom.</p>
  </details>

  <details>
  <summary><h3>E. Penjaminan mutu laboratorium klinik: EQA/PT dan harmonisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan program uji profisiensi eksternal (EQA) untuk memastikan kesetaraan hasil antar rumah sakit.</p>
  <h4>Poin bahasan</h4>
  <p>Laboratorium klinik yang menjalankan metode buatan sendiri (Laboratory Developed Tests / LDT) pada LC-MS/MS wajib berpartisipasi dalam uji profisiensi eksternal (EQA/PT) seperti CAP atau program nasional serta memakai bahan rujukan tersertifikasi (CRM) untuk menjaga akurasi lintas laboratorium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kinerja EQA umumnya dinilai menggunakan skor-z: $z = \frac{x_{\mathrm{lab}} - x_{\mathrm{konsensus}}}{SD_{\mathrm{target}}}$, dengan $|z| \le 2$ memuaskan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil metode terhadap konsensus grup sejawat LC-MS/MS (bukan immunoassay) dan telusuri sumber bias bila $|z| > 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rerata konsensus EQA testosteron sebesar $400\,\mathrm{ng/dL}$ dengan $SD_{\mathrm{target}} = 25\,\mathrm{ng/dL}$ dan laboratorium melaporkan $430\,\mathrm{ng/dL}$, maka $z = (430-400)/25 = +1{,}20$ (**memuaskan**). Latihan: hitung skor-z bila laboratorium melaporkan $340\,\mathrm{ng/dL}$ dan tentukan statusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kontrol mutu eksternal metode LC-MS/MS klinik. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sistem mutu internal SST dan QC harian (Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai acuan immunoassay langsung terhadap nilai rujukan LC-MS/MS tanpa penyesuaian bias reaksi silang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Anti-Doping Olahraga (WADA) dan Konfirmasi Forensik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan LC-MS/MS untuk deteksi zat terlarang pada olahraga dan konfirmasi toksikologi forensik bernilai hukum.</p>

  <details>
  <summary><h3>A. Skrining awal (ITP) dan prosedur konfirmasi (CP) dalam anti-doping</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tujuan analisis skrining cepat multi-kelas dari uji konfirmasi definitif berbasis rasio ion.</p>
  <h4>Poin bahasan</h4>
  <p>Laboratorium anti-doping terakreditasi WADA menganalisis sampel urin/darah dalam dua tahap: Initial Testing Procedure (ITP) yang cepat dan luas untuk ratusan zat terlarang (stimulan, diuretik, narkotik, beta-bloker, steroid), diikuti Confirmation Procedure (CP) khusus pada alikuot botol A yang dicurigai positif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MRPL (Minimum Required Performance Level) menetapkan batas sensitivitas minimum yang wajib dipenuhi setiap laboratorium untuk tiap kelas zat terlarang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode dilute-and-shoot atau hidrolisis+SPE untuk ITP, lalu jalankan pemisahan kromatografi lebih panjang dan minimal 2–3 transisi MRM (ion ratio tervalidasi) pada tahap CP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu diuretik memiliki batas MRPL $200\,\mathrm{ng/mL}$, laboratorium wajib membuktikan mampu mendeteksinya secara andal pada $\le 50\%$ MRPL ($100\,\mathrm{ng/mL}$) saat skrining. Latihan: sebutkan mengapa sampel yang negatif di ITP tidak perlu melalui tahap CP.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada alur analitik LC-MS/MS anti-doping; rincian hukum sanksi atlet tidak dibahas. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan ketat kriteria rasio ion (Bab 8) dan preparasi urin (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data skrining cepat ITP langsung sebagai bukti temuan analitik merugikan (AAF) tanpa tahap konfirmasi CP.</p>
  </details>

  <details>
  <summary><h3>B. Deteksi zat ambang (threshold substances) dan estimasi ketidakpastian pengukuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep batas keputusan (decision limit / DL) pada zat doping yang diizinkan di bawah konsentrasi tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Beberapa zat seperti salbutamol, formoterol, dan morfin diizinkan dalam batas terapeutik sehingga hanya dianggap positif jika konsentrasinya melampaui batas ambang (T) ditambah ketidakpastian pengukuran gabungan ($DL = T + g\cdot u_c$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran wajib mengoreksi berat jenis (specific gravity / SG) urin yang pekat (biasanya bila $SG > 1{,}020$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus koreksi SG standar: $C_{\mathrm{koreksi}} = C_{\mathrm{ukur}} \times \frac{1{,}020 - 1}{SG_{\mathrm{sampel}} - 1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika konsentrasi terukur adalah $1200\,\mathrm{ng/mL}$ dalam urin pekat ber-$SG = 1{,}030$, maka kadar terkoreksi adalah $1200 \times (0{,}020 / 0{,}030) = 800\,\mathrm{ng/mL}$. Latihan: hitung konsentrasi terkoreksi jika $C_{\mathrm{ukur}} = 900\,\mathrm{ng/mL}$ dan $SG = 1{,}025$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup konsep perhitungan koreksi berat jenis urin pada LC-MS/MS anti-doping. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan integritas ketidakpastian validasi (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil positif zat ambang dari sampel urin sangat pekat tanpa melakukan koreksi berat jenis.</p>
  </details>

  <details>
  <summary><h3>C. Skrining narkotika, psikotropika, dan NPS (New Psychoactive Substances)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghadapi tantangan kemunculan analog obat desainer baru melalui transisi umum dan HRMS.</p>
  <h4>Poin bahasan</h4>
  <p>NPS (seperti katinon sintetis dan kanabinoid sintetis) terus bermunculan tanpa standar pembanding cepat. Kombinasi LC-MS/MS (dengan transisi kelas/Precursor Ion Scan) serta skrining berbasis HRMS membantu mendeteksi metabolit NPS secara dini.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak katinon sintetis memiliki fragmen produk umum (mis. kehilangan air $-18\,\mathrm{u}$ dan pembentukan ion aromatik karakteristik), sedangkan beberapa analog hanya berbeda $+14\,\mathrm{u}$ ($\mathrm{CH_2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pelihara pustaka transisi dinamis yang diperbarui berkala dan simpan data akuisisi penuh (HRMS) agar sampel lama dapat ditelaah ulang (retrospective data mining) ketika identitas NPS baru terungkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika katinon $X$ memiliki $[M+H]^+ = 192\,\mathrm{u}$, analog homologi etil ($+\mathrm{CH_2}$) akan muncul di $m/z\,206\,\mathrm{u}$ dengan waktu retensi sedikit lebih panjang pada kolom C18. Latihan: sebutkan satu keterbatasan MRM QqQ dibanding HRMS saat menghadapi obat desainer baru yang belum terdaftar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada strategi analitik LC-MS/MS NPS; analisis GC-MS tidak diuraikan (Buku 01-03). Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sinergi skrining MRM (Bab 7) dan pemetaan metabolit (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa daftar transisi MRM lama yang statis sehingga analog baru tidak terdeteksi sama sekali.</p>
  </details>

  <details>
  <summary><h3>D. Analisis peptida dan hormon peptida kecil dalam kontrol doping</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan LC-MS/MS untuk mengonfirmasi insulin, IGF-1, dan peptida pelepas hormon pertumbuhan (GHRP).</p>
  <h4>Poin bahasan</h4>
  <p>Peptida doping berukuran sedang ($<5\,\mathrm{kDa}$) seperti GHRP-2, GHRP-6, dan analog insulin sangat cocok diukur menggunakan LC-MS/MS bermuatan ganda ($z = +2, +3, +4$) pada ESI positif dengan pemurnian awal imunokimia (immunoaffinity extraction) atau SPE.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sedikit pelarut organik dan asam (mis. $0{,}1\%$ asam format) serta penggunaan tabung *low-binding* mutlak diperlukan guna mencegah kehilangan peptida.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih prekursor bermuatan ganda tertinggi dan pantau minimal dua fragmen produk seri $b$ atau $y$ unik untuk konfirmasi hukum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk peptida GHRP-2 bermassa $817{,}4\,\mathrm{Da}$, ion bermuatan tunggal berada di $818{,}4$ namun puncak $[M+2H]^{2+}$ di $m/z = (817{,}4+2{,}0146)/2 = 409{,}7$ sering jauh lebih kuat dan mudah terfragmentasi. Latihan: hitung $m/z$ ion $[M+3H]^{3+}$ untuk peptida bermassa monoisotopik $2400{,}30\,\mathrm{u}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi peptida kecil LC-MS/MS; rincian analisis protein besar MALDI/top-down dibahas di Buku 03. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan konsep ion bermuatan ganda dari Buku 03 dan signature peptide Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan vial gelas tak terlapisi pada larutan peptida encer sehingga analit hilang menempel sebelum masuk kolom.</p>
  </details>

  <details>
  <summary><h3>E. Aspek integritas rantai bukti teknis dan ketahanan audit pada forensik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga keabsahan hukum data kromatografi dan spektral LC-MS/MS melalui dokumentasi lengkap.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap hasil konfirmasi forensik dapat diuji di pengadilan. Dokumentasi wajib mencakup waktu injeksi, nomor lot standar pembanding, hasil blangko negatif sebelum dan sesudah sampel, kesesuaian $t_R$ ($\pm 1\text{–}2\%$), serta kepatuhan rasio ion di seluruh transisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penerimaan selisih waktu retensi relatif terhadap standar acuan pada batch konfirmasi umumnya $\Delta t_R \le \pm 1\text{–}2\%$ (atau $\pm 0{,}05\text{–}0{,}10\,\mathrm{min}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sisipkan blangko negatif tepat sebelum sampel yang dicurigai positif agar bebas dari dugaan carryover dari sampel lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika standar acuan ber-waktu retensi $t_R = 4{,}00\,\mathrm{min}$ dengan toleransi $\pm 1{,}5\%$, rentang penerimaan waktu retensi sampel adalah $4{,}00 \pm 0{,}06\,\mathrm{min}$ ($3{,}94\text{–}4{,}06\,\mathrm{min}$). Latihan: hitung batas penerimaan waktu retensi bila $t_{R,\mathrm{std}} = 5{,}20\,\mathrm{min}$ dengan toleransi $\pm 2{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aspek ketahanan data teknis LC-MS/MS forensik; prosedur hukum persidangan di luar cakupan. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kriteria selektivitas (Bab 8) dan dokumentasi validasi (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan sampel uji langsung setelah standar ULOQ tanpa menyisipkan blangko pembuktian bebas carryover.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sistem Kesesuaian (SST), Pengendalian Mutu (QC), dan Diagnostik LC-MS/MS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pengujian kesehatan instrumen harian (SST) sebelum memproses sampel berharga serta pemantauan tren kinerja jangka panjang.</p>

  <details>
  <summary><h3>A. Parameter wajib uji kesesuaian sistem (SST) harian LC-MS/MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panel SST standar untuk memverifikasi kinerja pompa LC, kolom, dan detektor QqQ setiap hari.</p>
  <h4>Poin bahasan</h4>
  <p>SST dijalankan sebelum setiap batch sampel menggunakan larutan standar acuan bersih (mis. campuran reserpin atau analit uji representatif). Parameter yang dipantau meliputi tinggi/luas puncak absolut, rasio $S/N$, kesimetrisan bentuk puncak (tailing factor), stabilitas $t_R$, dan tekanan pompa LC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang peringatan lazim: penurunan sinyal $>30\text{–}50\%$ dari baseline historis, pergeseran $t_R > 0{,}1\,\mathrm{min}$, atau kenaikan $\%CV > 5\%$ pada 3–5 injeksi ulangan SST.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan riwayat SST dalam peta kendali (control chart) agar penurunan bertahap akibat kontaminasi sumber ion terdeteksi sebelum batch sampel pasien gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika luas puncak SST rata-rata selama sebulan adalah $200\,000$ ($SD = 15\,000$) dan pagi ini turun menjadi $90\,000$ ($-55\%$), analisis batch sampel harus ditunda untuk membersihkan sumber ion terlebih dahulu. Latihan: hitung skor deviasi dalam satuan $SD$ dari kejadian tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rutinitas SST harian instrumen LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kerugian sampel pasien dan pengulangan batch pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan ratusan sampel klinis tanpa memeriksa apakah sinyal SST harian sudah memenuhi batas minimum.</p>
  </details>

  <details>
  <summary><h3>B. Pemantauan peta kendali Levey-Jennings dan aturan Westgard</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi pergeseran sistematis (shift) atau penyebaran acak (trend) pada data QC rutin harian.</p>
  <h4>Poin bahasan</h4>
  <p>Peta kendali Levey-Jennings memplot nilai QC harian terhadap garis rerata ($\bar{x}$), $\pm 1SD$, $\pm 2SD$, dan $\pm 3SD$. Aturan Westgard sederhana (seperti $1_{3s}$ dan $2_{2s}$) membantu membedakan variasi kebetulan dari kegagalan instrumen nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan $1_{3s}$: tolak run jika 1 QC melampaui $\bar{x} \pm 3SD$. Aturan $2_{2s}$: tolak run jika 2 QC berurutan melampaui $\bar{x} + 2SD$ atau $\bar{x} - 2SD$ pada sisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau peta kendali setiap minggu untuk mengidentifikasi penyimpangan halus (seperti penuaan kolom atau penyimpangan konsentrasi larutan stok kalibrasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika QC memiliki rerata $50{,}0\,\mathrm{ng/mL}$ dan $SD = 2{,}5\,\mathrm{ng/mL}$, batas $2SD$ berada di $45{,}0\text{–}55{,}0\,\mathrm{ng/mL}$ dan batas $3SD$ di $42{,}5\text{–}57{,}5\,\mathrm{ng/mL}$. Nilai QC $58{,}2\,\mathrm{ng/mL}$ melanggar aturan $1_{3s}$. Latihan: nilai status batch jika dua QC berurutan terbaca $44{,}2$ dan $44{,}5\,\mathrm{ng/mL}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas penerapan statistik QC harian pada laboratorium rutin LC-MS/MS. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan jangka panjang analisis klinik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tren 5 titik QC yang perlahan turun menuju $-2SD$ sampai akhirnya terjadi penolakan batch mendadak.</p>
  </details>

  <details>
  <summary><h3>C. Pemantauan tekanan balik kolom, umur guard column, dan kebocoran mikro</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola grafik tekanan pompa LC untuk mengantisipasi penyumbatan frit atau endapan garam.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan tekanan balik mendadak ($>20\%$ di atas normal) menandakan penyumbatan frit kolom, guard column, atau filter in-line akibat partikel protein dari sampel PPT. Penurunan tekanan disertai pergeseran $t_R$ menandakan kebocoran sambungan atau gelembung udara di kepala pompa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergantian rutin guard column jauh lebih murah dibandingkan mengganti kolom analitik UHPLC utama setiap bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa grafik tekanan pompa di setiap run SST; saring atau sentrifugasi ulang sampel keruh sebelum memindahkannya ke pelat injeksi autosampler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tekanan puncak gradien normal adalah $420\,\mathrm{bar}$ dan naik menjadi $560\,\mathrm{bar}$ ($+33\%$), segera lepaskan guard column untuk memastikan apakah sumbatan berada pada guard atau kolom utama. Latihan: hitung persen kenaikan tekanan bila naik dari $350\,\mathrm{bar}$ menjadi $455\,\mathrm{bar}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada diagnostik sisi LC dalam sistem LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan pemecahan masalah sistematis di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas tekanan maksimum perangkat lunak untuk terus memaksa sampel melewati frit yang tersumbat.</p>
  </details>

  <details>
  <summary><h3>D. Diagnostik kesehatan vakum, arus EM, dan kebersihan sumber ion MS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan indikator kesehatan internal QqQ untuk membedakan masalah sumber ion dari kerusakan analisator.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator rutin QqQ meliputi tekanan vakum analisator ($\sim 10^{-5}\,\mathrm{mbar}$ pada saat gas tumbukan aktif), suhu blok pemanas, arus pompa mekanik, dan tegangan detektor EM. Kebersihan sumber ion tercermin dari stabilitas sinyal standar tuning dan rendahnya derau latar di pindaian Q1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika puncak latar siloksan ($m/z\,414, 445$) atau PEG ($\Delta m = 44\,\mathrm{u}$) mendominasi spektrum Q1, curigai kontaminasi septa/detergen atau pelarut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nilai tekanan vakum dan hasil kalibrasi auto-tune dalam logbook elektronik instrumen setiap bulan guna memantau degradasi bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal SST turun drastis sementara tekanan vakum, laju alir gas, dan tegangan EM tidak berubah, langkah diagnosis pertama paling produktif adalah membersihkan kapiler transfer dan pelat orifice sumber ion. Latihan: sebutkan arti deret puncak latar belakang berjarak teratur $\Delta m = 44\,\mathrm{u}$ pada pindaian Q1 positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup diagnostik operasional QqQ LC-MS/MS; prinsip fisika vakum/EM telah dijelaskan di Buku 03. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersingkat waktu henti instrumen (downtime) di laboratorium produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan detektor EM atau mengganti papan elektronik secara terburu-buru sebelum memeriksa kebersihan sumber ion.</p>
  </details>

  <details>
  <summary><h3>E. Jadwal pemeliharaan preventif (PM) terstruktur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kalender perawatan harian, mingguan, bulanan, dan tahunan untuk menjaga usia pakai LC-MS/MS.</p>
  <h4>Poin bahasan</h4>
  <p>Perawatan rutin mencakup: pembilasan kolom dan pengisian pelarut segar (harian); pembersihan kerucut/pelat orifice luar dan pengecekan level oli pompa (mingguan/bulanan); serta penggantian seal pompa, pembersihan kuadrupol pra-filter, dan kalibrasi penuh massa (setengah tahunan/tahunan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeliharaan preventif terjadwal menurunkan frekuensi kerusakan mendadak dan memperpanjang umur pakai pompa turbomolekuler serta detektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan pencucian sistem LC dengan pelarut organik-air bebas buffer sebelum menghentikan pompa untuk waktu lama agar tidak terbentuk kristal garam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laboratorium memproses $1000$ injeksi plasma per minggu, penjadwalan pembersihan cepat orifice setiap $1500\text{–}2000$ injeksi (tiap 1–2 minggu) menjaga sinyal stabil di atas $80\%$ baseline sepanjang tahun. Latihan: sebutkan risiko membiarkan pompa mekanik bekerja melewati batas jam ganti oli tanpa perawatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bahasan SST dan PM sebelum bab pemecahan masalah akhir (Bab 20). Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi data untuk audit laboratorium terakreditasi (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan instrumen terus menerus tanpa pemeliharaan hingga sinyal mati total di tengah proyek klinis kritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Pemecahan Masalah Praktis dan Alur Kerja Laboratorium Terakreditasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum alur diagnosis cepat gangguan LC-MS/MS beserta praktik terbaik manajemen mutu laboratorium modern.</p>

  <details>
  <summary><h3>A. Diagnosis sistematis hilangnya sinyal atau penurunan sensitivitas mendadak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode bagi-dua (divide and conquer) untuk mengisolasi sumber masalah antara LC, antarmuka, dan MS.</p>
  <h4>Poin bahasan</h4>
  <p>Jika seluruh puncak analit dan IS lenyap serentak, pisahkan masalah dengan menyuntikkan standar tuning langsung (infusi syringe) ke sumber MS: jika sinyal normal, masalah berada di sisi LC (injektor tersumbat, katup pengalih salah posisi, kebocoran); jika tetap hilang, masalah ada di sisi MS (tegangan semprot mati, orifice tersumbat, vakum bocor).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan periksa cepat 5 menit: (1) pastikan gas $\mathrm{N_2}$ mengalir, (2) periksa posisi divert valve, (3) periksa botol pelarut & gelembung pompa, (4) periksa sinyal infusi langsung MS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan respons IS terhadap batch sebelumnya: jika IS stabil namun analit hilang, curigai kesalahan preparasi atau dekomposisi larutan standar analit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika IS turun dari $100\,000$ menjadi $0$ dan standar tuning infusi langsung juga $0$, periksa pertama kali suplai gas nebulizer dan sumber tegangan tinggi. Jika tuning normal ($100\,000$), masalah terletak pada pompa LC atau katup injektor. Latihan: sebutkan diagnosis paling mungkin bila luas puncak IS tetap normal tetapi puncak analit pada kurva kalibrasi menghilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pohon keputusan troubleshooting cepat LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh pemahaman aliran LC (Bab 2–3), sumber (Bab 4–5), dan MS (Bab 6–7).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar analisator vakum MS tanpa terlebih dahulu melakukan tes infusi langsung untuk memisahkan masalah LC dari MS.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis pelebaran puncak, splitting, dan pergeseran waktu retensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali penyebab utama deformasi bentuk puncak kromatogram pada metode UHPLC-MS/MS.</p>
  <h4>Poin bahasan</h4>
  <p>Pembelahan puncak (peak splitting) umumnya disebabkan ketidaksesuaian kekuatan pelarut sampel (terlalu organik dibanding fase gerak awal) atau void di kepala kolom. Pergeseran waktu retensi ($t_R$) menandakan perubahan pH buffer, ketidakstabilan suhu oven, atau kontaminasi kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas faktor asimetri/tailing standar berada pada kisaran $0{,}8\text{–}1{,}5$ (ideal $\approx 1{,}0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji injeksi volume kecil ($1\text{–}2\,\mu\mathrm{L}$) atau encerkan ekstrak sampel dengan air untuk mengonfirmasi apakah splitting berasal dari pelarut sampel yang terlalu kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika volume injeksi $10\,\mu\mathrm{L}$ supernatan PPT $80\%$ asetonitril ke awal gradien $10\%$ asetonitril menghasilkan puncak kembar, menurunkan volume injeksi menjadi $2\,\mu\mathrm{L}$ atau mengencerkan ekstrak $1:1$ dengan air umumnya langsung memulihkan puncak tunggal tajam. Latihan: sebutkan penyebab tersering jika seluruh puncak dalam kromatogram serentak bergeser lebih cepat sebesar $0{,}3\,\mathrm{min}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada diagnostik puncak LC-MS/MS; teori pelebaran pita lanjutan dirinci di Buku 02. Sumber: Ardrey (2003), Liquid Chromatography-Mass Spectrometry: An Introduction.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan pemisahan isomer (Bab 3.A) dan jendela Scheduled MRM (Bab 7.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti kolom baru berkali-kali padahal penyebab utama puncak membelah hanyalah komposisi pelarut sampel yang terlalu kuat.</p>
  </details>

  <details>
  <summary><h3>C. Mengatasi kontaminasi latar belakang: siloksan, ftalat, PEG, dan surfaktan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali sidik jari massa pengotor laboratorium umum dan sumber asalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Polietilen glikol (PEG) meninggalkan seri puncak terpisah $\Delta m = 44\,\mathrm{u}$ (mode positif); ftalat sering tampak di $m/z\,149, 279, 391$; sabun/SDS mengganggu mode negatif. Pengotor ini umumnya berasal dari sarung tangan, tip pipet murah, vial plastik, atau cairan pembersih lab.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada spektrum Q1 penuh, deret puncak berjarak teratur $44\,\mathrm{u}$ ($\mathrm{C_2H_4O}$) sangat khas untuk PEG/Tween/Triton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bilas wadah kaca hanya dengan pelarut grade LC-MS (jangan memakai detergen laboratorium biasa) dan gunakan sarung tangan nitril bebas bedak saat menyiapkan fase gerak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pindaian Q1 menunjukkan puncak di $m/z\,371, 415, 459, 503, 547$, selisih konstan $44\,\mathrm{u}$ langsung mengidentifikasi kontaminasi polietilen glikol (PEG). Latihan: sebutkan sumber potensial bila puncak pengotor $m/z\,279$ dan $m/z\,149$ muncul kuat dalam fase gerak segar.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas identifikasi dan pencegahan pengotor kimia LC-MS/MS. Sumber: Niessen (2006), Liquid Chromatography-Mass Spectrometry, Ed. 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari penekanan ion palsu (Bab 9) dan menjaga rasio $S/N$ LLOQ.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuci botol fase gerak LC-MS menggunakan sabun pencuci alat gelas laboratorium yang meninggalkan residu surfaktan berbulan-bulan.</p>
  </details>

  <details>
  <summary><h3>D. Manajemen laboratorium terakreditasi ISO/IEC 17025, GLP, dan integritas data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip ALCOA+ dan ketertelusuran standar dalam pengoperasian LC-MS/MS sehari-hari.</p>
  <h4>Poin bahasan</h4>
  <p>Laboratorium terakreditasi menuntut data yang memenuhi prinsip ALCOA+ (Attributable, Legible, Contemporaneous, Original, Accurate, plus Complete, Consistent, Enduring, Available). Setiap pengoperasian instrumen, penimbangan standar, dan integrasi ulang wajib dapat ditelusuri sepenuhnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua catatan elektronik disimpan dengan kontrol akses berbasis peran (role-based access) dan salinan cadangan terenkripsi sesuai kebijakan retensi data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan peninjauan independen oleh personel kedua (four-eyes review) terhadap data mentah kromatogram, laporan audit trail, dan perhitungan QC sebelum menerbitkan sertifikat hasil uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas hasil uji tanpa rekaman tanggal/jam pembuatan asli atau yang memungkinkan analis menghapus injeksi gagal melanggar prinsip *Original* dan *Complete* dari ALCOA+. Latihan: jelaskan makna *Contemporaneous* dalam pengisian logbook pembersihan sumber ion LC-MS/MS.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip dasar mutu dan integritas data laboratorium LC-MS/MS; detail audit hukum penuh di luar cakupan. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persyaratan dokumentasi validasi (Bab 12) dan uji profisiensi (Bab 17.E).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu akun login administrator bersama bagi seluruh analis sehingga jejak audit trail tidak dapat diatribusikan ke individu tertentu.</p>
  </details>

  <details>
  <summary><h3>E. Alur transfer metode LC-MS/MS antar-instrumen dan antar-laboratorium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa praktis saat memindahkan metode tervalidasi dari satu unit QqQ ke unit atau lokasi lain.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan volume mati pompa (dwell volume), geometri sumber ion, dan spesifikasi tegangan elektronika membuat nilai numerik DP/CE tidak dapat disalin mentah lintas vendor. Transfer metode yang mulus menuntut penalaan ulang parameter senyawa lokal serta pengujian kelayakan (akurasi, presisi, LLOQ, selektivitas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lakukan validasi parsial atau validasi silang (cross-validation) sesuai ICH M10 untuk membuktikan kesetaraan data kedua instrumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kirimkan protokol tertulis, sampel pembanding bersertifikat, kromatogram acuan, dan uji 1 set panel sampel nyata berdampingan guna menilai bias sistematis antar lokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika selisih rata-rata pengukuran 20 sampel pasien antara instrumen laboratorium A dan laboratorium B hanya $+3{,}5\%$ (berada di dalam batas $\pm 20\%$ pada $>67\%$ sampel), kedua sistem dinyatakan setara secara operasional. Latihan: sebutkan dua parameter instrumen MS yang paling wajib dituning ulang saat memindahkan metode ke model QqQ berbeda vendor.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 04 dengan panduan transfer metode dan standar industri LC-MS/MS. Sumber: ICH (2022), Harmonised Guideline M10.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum integrasi menyeluruh sejak optimasi awal (Bab 1) hingga pelaporan tervalidasi (Bab 20).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai voltase DP dan CE dari instrumen merek A langsung ke instrumen merek B tanpa penalaan ulang sehingga sensitivitas anjlok.</p>
  </details>
</details>

<h2>Referensi Utama</h2>
<ol>
  <li>Niessen, W. M. A. (2006). <em>Liquid Chromatography–Mass Spectrometry</em> (Ed. 3). CRC Press. ISBN 978-0-8247-4082-5 (cetak ulang paperback 2020: ISBN 978-0-367-57782-7). <a href="https://www.routledge.com/Liquid-Chromatography-Mass-Spectrometry/Niessen/p/book/9780367577827">Tautan</a></li>
  <li>Ardrey, R. E. (2003). <em>Liquid Chromatography–Mass Spectrometry: An Introduction</em>. John Wiley &amp; Sons. ISBN 0-471-49799-1. <a href="https://www.wiley.com/en-gb/liquid-chromatography-mass-spectrometry-an-introduction-p-9780471498018">Tautan</a></li>
  <li>ICH. (2022). <em>Harmonised Guideline M10: Bioanalytical Method Validation and Study Sample Analysis</em> (Step 4, 24 Mei 2022). International Council for Harmonisation. <a href="https://database.ich.org/sites/default/files/M10_Guideline_Step4_2022_0524.pdf">Tautan</a></li>
  <li>Korfmacher, W. A. (Ed.). (2005). <em>Using Mass Spectrometry for Drug Metabolism Studies</em>. CRC Press. ISBN 0-8493-1963-3. <a href="https://pubs.acs.org/doi/10.1021/jm0582322">Tautan</a></li>
</ol>
