<h1>Konverter DC-DC: Buck, Boost, dan Buck-Boost</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buck (step-down); boost (step-up); buck-boost (inverter); switching frequency; inductor sizing; IC controllers (LM2576, MP1584). TIDAK membahas inverter AC (dibahas di Buku 21, rumpun Elektronika Daya).</p>


<details>
<summary><h2>Bab 1: Peran Konverter DC-DC Tersaklar dan Peta Topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi, topologi, dan istilah dasar konverter DC-DC tersaklar sebagai peta untuk pembahasan teknis selanjutnya. Uraian dibatasi pada konversi DC; inverter AC tidak dibahas karena menjadi cakupan Buku 21.</p>

<details>
<summary><h3>A. Mengapa Konversi DC Tersaklar Lebih Efisien dari Regulator Linear</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan cara kerja dan perkiraan efisiensi regulator linear dengan konverter tersaklar.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan sumber rugi utama pada kedua jenis regulator dan mengenali kondisi ketika konversi tersaklar menguntungkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Regulator linear mengatur tegangan dengan menjatuhkan selisih tegangan pada elemen seri.</li><li>Konverter tersaklar memindahkan energi secara berkala melalui sakelar dan komponen penyimpan energi.</li><li>Efisiensi nyata dipengaruhi rugi konduksi, switching, magnetik, serta konsumsi kendali.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi $\eta$ adalah perbandingan daya keluaran terhadap daya masukan, $\eta=P_{\mathrm{out}}/P_{\mathrm{in}}$. Untuk regulator linear dengan arus masukan dan keluaran yang hampir sama, perkiraan idealnya $\eta\approx V_{\mathrm{out}}/V_{\mathrm{in}}$. Konverter tersaklar dapat mengurangi rugi karena sakelar ideal hanya menghantarkan atau menahan tegangan; komponen nyata tetap memiliki rugi. Sumber: Erickson &amp; Maksimović (2020), Bab 2 dan 3; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung daya beban dengan $P_{\mathrm{out}}=V_{\mathrm{out}}I_{\mathrm{out}}$. Untuk pendekatan linear, hitung rugi pass dengan $P_{\mathrm{loss}}\approx(V_{\mathrm{in}}-V_{\mathrm{out}})I_{\mathrm{out}}$. Bandingkan hasil itu dengan efisiensi sasaran konverter tersaklar, lalu hitung $P_{\mathrm{in}}=P_{\mathrm{out}}/\eta$. Perbandingan awal ini belum memasukkan toleransi, suhu, maupun konsumsi rangkaian kendali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: catu $12\ \mathrm{V}$ ke $5\ \mathrm{V}$ pada $1\ \mathrm{A}$. Daya keluaran $5\times1=5\ \mathrm{W}$. Regulator linear ideal menarik sekitar $1\ \mathrm{A}$, sehingga masukan $12\ \mathrm{W}$, rugi $12-5=7\ \mathrm{W}$, dan efisiensi $5/12=41{,}67\%$. Jika konverter tersaklar mencapai efisiensi asumsi $90\%$, masukan $5/0{,}90=5{,}556\ \mathrm{W}$ dan rugi $0{,}556\ \mathrm{W}$. Angka terakhir merupakan asumsi ilustratif, bukan jaminan komponen. Latihan: hitung daya masukan konverter pada efisiensi $85\%$ untuk beban yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini merupakan estimasi, bukan rancangan lengkap atau jaminan efisiensi. Pembahasan tidak mencakup inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Alasan efisiensi ini mengantar pembaca pada pilihan topologi di Subbab B dan pengaturan sakelar melalui PWM di Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap efisiensi konverter tersaklar selalu tinggi tanpa memperhitungkan beban ringan, rugi switching, dan komponen nyata. Pada regulator linear, jangan menyamakan rugi daya dengan daya keluaran.</p>
</details>

<details>
<summary><h3>B. Perbandingan Polaritas dan Rasio Tegangan Buck, Boost, dan Buck-Boost</h3></summary>
<p><strong>Brief:</strong> Subbab ini memetakan fungsi konversi dan polaritas tiga topologi DC-DC dasar dalam kondisi ideal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih topologi awal berdasarkan hubungan tegangan masukan-keluaran dan mengetahui kapan polaritas keluaran berbalik.</p>
<h4>Poin bahasan</h4>
<ul><li>Buck menghasilkan tegangan keluaran lebih rendah daripada masukan dan mempertahankan polaritas.</li><li>Boost menaikkan tegangan keluaran dengan polaritas yang sama.</li><li>Buck-boost inverting dapat menaikkan atau menurunkan magnitudo tegangan, tetapi membalik polaritas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio konversi adalah hubungan antara tegangan keluaran dan masukan pada keadaan tunak. Untuk model ideal dalam continuous conduction mode, buck memiliki $V_o/V_i=D$, boost memiliki $V_o/V_i=1/(1-D)$, sedangkan buck-boost inverting memiliki $V_o/V_i=-D/(1-D)$. Tanda negatif menyatakan polaritas keluaran berlawanan terhadap acuan masukan; persamaan mengabaikan rugi dan batas komponen. Sumber: Erickson &amp; Maksimović (2020), Bab 2–5; Hart (2011), Bab 6–7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan terlebih dahulu apakah beban memerlukan tegangan lebih rendah, lebih tinggi, atau rentang yang melintasi tegangan masukan. Lalu cocokkan kebutuhan polaritas: buck dan boost non-inverting mempertahankan polaritas, sedangkan buck-boost inverting membaliknya. Gunakan rasio ideal hanya sebagai perkiraan awal; verifikasi rentang duty cycle, arus, tegangan sakelar, dan batas kendali pada rancangan nyata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk model buck ideal dengan $V_i=18\ \mathrm{V}$ dan $D=0{,}25$, diperoleh $V_o=18\times0{,}25=4{,}5\ \mathrm{V}$ dengan polaritas sama. Untuk boost ideal pada masukan dan duty cycle yang sama, $V_o=18/(1-0{,}25)=24\ \mathrm{V}$. Hasil tersebut tepat menurut persamaan ideal, bukan prediksi tegangan perangkat nyata. Latihan: tentukan rasio magnitudo keluaran buck-boost inverting saat $D=0{,}4$ dan nyatakan polaritasnya.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan hanya memetakan topologi dasar dan kondisi ideal CCM. Topologi non-inverting buck-boost dengan sakelar tambahan, pengendali, dan pemilihan komponen dibahas terpisah; inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Peta topologi ini menjadi dasar memahami duty cycle pada Subbab C serta perubahan perilaku arus pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tanda pada buck-boost inverting, menganggap rumus ideal tetap berlaku di seluruh kondisi, atau memilih topologi hanya berdasarkan rasio tegangan tanpa memeriksa polaritas dan batas kerja.</p>
</details>

<details>
<summary><h3>C. Konsep Duty Cycle dan Siklus Switching PWM</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengenalkan duty cycle sebagai ukuran waktu aktif sakelar dalam satu periode PWM.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membaca bentuk dasar PWM, menghitung duty cycle, dan memahami kaitannya dengan rasio konversi tanpa melakukan penurunan rinci.</p>
<h4>Poin bahasan</h4>
<ul><li>Frekuensi switching menentukan berapa kali siklus berulang setiap detik.</li><li>Duty cycle menyatakan bagian periode saat sakelar berada pada keadaan aktif.</li><li>PWM mengatur transfer energi dengan mengubah lebar pulsa, sementara kendali nyata juga merespons perubahan beban dan masukan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Periode switching $T_s$ adalah waktu untuk satu siklus penuh, dan frekuensi switching ialah $f_s=1/T_s$. Waktu aktif sakelar dinotasikan $t_{\mathrm{on}}$. Duty cycle didefinisikan sebagai $D=t_{\mathrm{on}}/T_s$, dengan nilai ideal pada rentang $0\leq D\leq1$. Dalam praktik, batas kendali, waktu mati, dan kebutuhan penggerak membuat rentang operasi efektif lebih sempit. Sumber: Erickson &amp; Maksimović (2020), Bab 2–5; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur atau tentukan $T_s$, lalu bagi waktu aktif dengan periode untuk memperoleh $D$. Untuk PWM dengan frekuensi tetap, menaikkan $t_{\mathrm{on}}$ menaikkan duty cycle. Hubungan perubahan duty cycle terhadap tegangan keluaran bergantung pada topologi dan mode konduksi; karena itu, jangan menerapkan satu rasio konversi untuk semua rangkaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: suatu sakelar PWM aktif selama $3\ \mathrm{\mu s}$ dalam periode $10\ \mathrm{\mu s}$. Duty cycle ialah $D=3/10=0{,}30=30\%$, dan frekuensinya $1/(10\times10^{-6})=100\ \mathrm{kHz}$. Perhitungan langsung ini konsisten dengan definisi duty cycle dan frekuensi. Latihan: jika frekuensi tetap $100\ \mathrm{kHz}$ dan duty cycle menjadi $45\%$, hitung waktu aktif sakelar.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas rancangan kompensator, modulasi arus, dead time, atau penurunan lengkap rasio tegangan. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Duty cycle menghubungkan topologi dengan transfer energi, sedangkan istilah CCM, DCM, dan BCM pada Subbab D menjelaskan pola arus yang menyertai switching.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan duty cycle dengan efisiensi, menyebut frekuensi sebagai jumlah pulsa per periode, atau mengira perubahan duty cycle menghasilkan respons tegangan yang sama pada semua topologi.</p>
</details>

<details>
<summary><h3>D. Istilah Inti CCM, DCM, dan BCM</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan tiga mode konduksi berdasarkan bentuk arus induktor selama siklus switching.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali apakah arus induktor kontinu, terputus, atau tepat berada pada batas di antara keduanya.</p>
<h4>Poin bahasan</h4>
<ul><li>CCM berarti arus induktor tidak turun sampai nol selama satu periode switching.</li><li>DCM memiliki selang waktu ketika arus induktor bernilai nol.</li><li>BCM adalah kondisi batas saat arus mencapai nol tepat pada akhir interval pelepasan energi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CCM adalah continuous conduction mode, DCM adalah discontinuous conduction mode, dan BCM adalah boundary conduction mode; istilah boundary juga disebut critical conduction pada sebagian pembahasan. Arus induktor dinotasikan $i_L$, dengan nilai minimum $I_{L,\min}$. Kriteria praktisnya: CCM bila $I_{L,\min}\gt0$, DCM bila terdapat interval $i_L=0$, dan BCM bila $I_{L,\min}=0$ tepat pada batas siklus. Sumber: Erickson &amp; Maksimović (2020), Bab 2–5; Mohan, Undeland, &amp; Robbins (2003), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Amati bentuk gelombang arus induktor selama beberapa periode setelah keadaan tunak tercapai. Periksa nilai minimum arus, bukan hanya nilai rata-ratanya. Jika gelombang tetap di atas nol, sistem berada dalam CCM; jika terdapat bagian datar pada nol, sistem berada dalam DCM; titik transisi ditandai arus minimum nol tanpa interval nol yang terukur. Beban, tegangan, induktansi, dan frekuensi memengaruhi mode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada satu periode, hasil pengukuran arus induktor menunjukkan nilai minimum $0{,}18\ \mathrm{A}$. Karena nilainya positif, operasi tersebut memenuhi kriteria CCM. Jika nilai minimum tepat $0\ \mathrm{A}$ pada batas siklus, kondisi berada di BCM; bila arus bertahan nol selama $1{,}2\ \mathrm{\mu s}$, terdapat interval DCM. Kesimpulan mengikuti definisi mode, dengan asumsi pengukuran mampu membedakan arus nol. Latihan: klasifikasikan gelombang dengan arus minimum $-0{,}03\ \mathrm{A}$ dan jelaskan kemungkinan pengaruh arah arus.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini hanya menetapkan istilah dan kriteria pengamatan; perhitungan batas mode serta pengaruhnya terhadap rasio konversi dibahas pada topologi terkait. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Mode konduksi melengkapi peta topologi dan duty cycle. Spesifikasi pengendali atau lembar data dapat membatasi kondisi operasi yang dapat digunakan.</p>
<h4>Kesalahan umum</h4>
<p>Mengklasifikasikan mode dari nilai rata-rata arus, menganggap arus keluaran selalu sama dengan arus induktor, atau menyamakan BCM dengan DCM yang memiliki interval arus nol jelas.</p>
</details>

<details>
<summary><h3>E. Ruang Lingkup Konverter Non-Terisolasi vs Topologi di Luar Buku</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan batas materi pada konverter non-terisolasi serta mengenalkan kelas topologi lain sebagai konteks.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan konversi tanpa isolasi galvanik dari konversi berisolasi dan mengetahui topologi yang tidak menjadi fokus buku.</p>
<h4>Poin bahasan</h4>
<ul><li>Buck, boost, dan buck-boost dasar tidak memakai transformator untuk memisahkan jalur masukan dan keluaran.</li><li>Topologi berisolasi menggunakan kopling magnetik untuk menyediakan pemisahan galvanik sesuai rancangan.</li><li>Ćuk, SEPIC, flyback, forward, dan topologi jembatan hanya disebut sebagai penunjuk materi lanjutan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Isolasi galvanik berarti tidak terdapat jalur konduktif langsung antara masukan dan keluaran; energi dapat dipindahkan melalui medan magnet pada transformator. Sebutan non-terisolasi menjelaskan tidak adanya pemisahan galvanik, bukan tingkat keamanan atau kesesuaian untuk tegangan tertentu. Pemilihan isolasi bergantung pada kebutuhan sistem, batas keselamatan, kendali, dan spesifikasi perangkat. Sumber: Erickson &amp; Maksimović (2020), Bab 6–10 dan 12; Rashid (2014), Bab 5; Texas Instruments (2023), LM2576xx Datasheet SNVS107G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulailah dengan memeriksa apakah sistem mensyaratkan pemisahan galvanik. Jika tidak, topologi non-terisolasi dapat menjadi pilihan awal berdasarkan rasio tegangan dan polaritas. Jika isolasi disyaratkan, gunakan topologi berisolasi yang sesuai dan evaluasi transformator, kendali, jarak isolasi, serta komponen. Lembar data seperti LM2576xx dan MP1584 menggambarkan implementasi buck; lembar data bukan pengganti analisis keselamatan sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah papan kendali membutuhkan rel keluaran DC dengan acuan ground bersama masukan dan tidak mensyaratkan isolasi. Buck non-terisolasi dapat dipertimbangkan apabila tegangan masukan selalu lebih tinggi daripada keluaran dan polaritas sama; keputusan akhir tetap memerlukan pemeriksaan rentang tegangan, arus, dan spesifikasi komponen. Latihan: identifikasi dua alasan sistem dapat mensyaratkan isolasi sebelum memilih topologi.</p>
<h4>Batas Cakupan</h4>
<p>Fokus buku ini ialah buck, boost, dan buck-boost non-terisolasi beserta konsep dasarnya. Topologi berisolasi dan varian lain tidak dirancang lengkap di sini. Konversi DC ke AC dan inverter AC diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Batas cakupan ini membantu pembaca menempatkan bab berikutnya: analisis komponen, arus, dan kendali untuk topologi yang dipilih, tanpa mencampur kelas rangkaian yang berbeda.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua konverter DC-DC memberi isolasi, atau mengira adanya transformator saja menjamin keselamatan. Isolasi harus dinilai terhadap rancangan dan persyaratan sistem, bukan nama topologinya saja.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Keseimbangan Volt-Detik Induktor dan Keseimbangan Muatan Kapasitor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model ideal dan prinsip keseimbangan pada induktor serta kapasitor dalam konverter DC-DC buck, boost, dan buck-boost. Pembahasan dibatasi pada operasi konversi DC; inverter AC tidak dibahas karena topik tersebut diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Aproksimasi Riak Kecil (Small-Ripple Approximation)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan pendekatan riak kecil untuk memudahkan analisis gelombang konverter dalam satu periode pensaklaran.</p>
<h4>Tujuan</h4>
<p>Peserta mampu memisahkan nilai rata-rata dan komponen riak, lalu menjelaskan kapan pendekatan riak kecil layak digunakan dalam analisis.</p>
<h4>Poin bahasan</h4>
<ul><li>Besaran sesaat sebagai penjumlahan komponen rata-rata dan riak.</li><li>Asumsi perubahan tegangan keluaran kecil selama satu periode.</li><li>Dampak riak terhadap ketelitian persamaan konverter.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus induktor dinyatakan $i_L(t)=I_L+\widetilde{i}_L(t)$, sedangkan tegangan kapasitor dinyatakan $v_C(t)=V_C+\widetilde{v}_C(t)$. Huruf besar menunjukkan nilai rata-rata selama periode pensaklaran $T_s$, dan tanda tilde menunjukkan komponen riak yang rata-ratanya nol pada keadaan periodik. Aproksimasi riak kecil menganggap $\widetilde{v}_C$ relatif kecil terhadap $V_C$, sehingga tegangan kapasitor dapat didekati konstan ketika menghitung kemiringan arus induktor. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk induktor ideal, $v_L=L\,di_L/dt$. Pada setiap interval pensaklaran, gunakan tegangan induktor yang dianggap konstan untuk memperoleh kemiringan arus. Perubahan arus selama interval $\Delta t$ adalah $\Delta i_L=(v_L/L)\Delta t$. Hitung nilai puncak-ke-puncak dengan menggabungkan perubahan pada seluruh interval. Untuk kapasitor, gunakan $i_C=C\,dv_C/dt$; bila riak arus diketahui, integrasikan riak tersebut untuk memperkirakan riak tegangan. Periksa rasio riak terhadap nilai rata-rata: bila riak tidak kecil, pendekatan perlu diuji terhadap solusi gelombang yang lebih lengkap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: induktor $100\,\mu\mathrm{H}$ menerima pulsa $+6\,\mathrm{V}$ selama $4\,\mu\mathrm{s}$, lalu $-4\,\mathrm{V}$ selama $6\,\mu\mathrm{s}$. Pada interval pertama, $\Delta i_1=(6/100\,\mu\mathrm{H})(4\,\mu\mathrm{s})=0{,}24\,\mathrm{A}$. Pada interval kedua, $\Delta i_2=(-4/100\,\mu\mathrm{H})(6\,\mu\mathrm{s})=-0{,}24\,\mathrm{A}$. Perubahan bersih nol dan riak puncak-ke-puncak $0{,}24\,\mathrm{A}$. Latihan: tentukan riak puncak-ke-puncak bila durasi pulsa pertama menjadi $3\,\mu\mathrm{s}$, dengan tegangan dan induktansi tetap.</p>
<h4>Batas Cakupan</h4>
<p>Model ini mengabaikan resistansi parasitik, rugi inti, waktu transisi sakelar, dan perubahan besar tegangan kapasitor. Analisis inverter AC berada di luar cakupan dan diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Aproksimasi riak kecil mendukung perhitungan kemiringan pada Subbab B dan C serta menjadi dasar penurunan rasio konversi pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap riak selalu nol, mencampur nilai puncak dengan nilai puncak-ke-puncak, atau menerapkan tegangan rata-rata pada interval ketika tegangan aktual berubah signifikan.</p>
</details>

<details>
<summary><h3>B. Hukum Keseimbangan Volt-Detik Induktor pada Keadaan Tunak</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan syarat bahwa tegangan induktor rata-rata selama satu periode harus nol dalam keadaan tunak periodik.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menghitung integral tegangan induktor pada interval pensaklaran dan menggunakannya untuk menguji keadaan tunak periodik.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan tegangan induktor dengan perubahan arus.</li><li>Integral volt-detik selama satu periode.</li><li>Makna fisik jumlah volt-detik yang seimbang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk induktor linear ideal, $v_L(t)=L\,di_L/dt$. Pada keadaan tunak periodik, arus kembali ke nilai awal setelah periode $T_s$, sehingga $i_L(T_s)=i_L(0)$. Integrasi persamaan induktor menghasilkan $\int_0^{T_s}v_L(t)\,dt=L[i_L(T_s)-i_L(0)]=0$. Besaran integral tersebut disebut volt-detik. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2, 3, dan 5; Hart (2011), Power Electronics, Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk bentuk gelombang bertingkat, hitung $v_{L,k}\Delta t_k$ pada setiap interval, lalu jumlahkan: $\sum_k v_{L,k}\Delta t_k=0$. Setara dengan $\langle v_L\rangle=0$ selama periode. Tetapkan polaritas tegangan secara konsisten; interval dengan polaritas berlawanan menyumbang volt-detik bertanda negatif. Pada buck ideal, misalnya, $v_L=V_{\mathrm{in}}-V_o$ ketika sakelar aktif dan $v_L=-V_o$ ketika sakelar tidak aktif. Dengan rasio durasi aktif $D$, syaratnya $D(V_{\mathrm{in}}-V_o)+(1-D)(-V_o)=0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: induktor $100\,\mu\mathrm{H}$ diberi $+6\,\mathrm{V}$ selama $4\,\mu\mathrm{s}$ dan $-4\,\mathrm{V}$ selama $6\,\mu\mathrm{s}$. Integral tiap interval adalah $+24\,\mathrm{V}\,\mu\mathrm{s}$ dan $-24\,\mathrm{V}\,\mu\mathrm{s}$; jumlahnya $0\,\mathrm{V}\,\mu\mathrm{s}$. Perubahan arus total ialah $0{,}24-0{,}24=0\,\mathrm{A}$, sesuai keadaan periodik. Latihan: cari durasi interval kedua yang diperlukan agar pulsa $+6\,\mathrm{V}$ selama $4\,\mu\mathrm{s}$ seimbang dengan tegangan $-3\,\mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Hukum ini mensyaratkan keadaan tunak periodik dan induktansi tidak berubah. Kondisi awal dan transien dibahas pada Subbab E. Inverter AC tidak termasuk bab ini dan diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Keseimbangan volt-detik menjadi langkah utama untuk memperoleh rasio konversi ideal dalam Subbab D, setelah bentuk tegangan induktor pada tiap topologi ditetapkan.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tanda polaritas, menjumlahkan tegangan tanpa mengalikan durasi, atau menerapkan syarat keadaan tunak sebelum gelombang menjadi periodik.</p>
</details>

<details>
<summary><h3>C. Hukum Keseimbangan Muatan (Ampere-Detik) Kapasitor</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan bahwa muatan bersih kapasitor tidak berubah dalam satu periode operasi tunak.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menerapkan integral arus kapasitor untuk menentukan syarat keadaan tunak dan memahami perannya dalam riak tegangan keluaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan arus kapasitor dengan perubahan tegangan.</li><li>Keseimbangan muatan selama periode pensaklaran.</li><li>Perkiraan riak tegangan dari arus kapasitor.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus kapasitor ideal memenuhi $i_C(t)=C\,dv_C/dt$. Muatan bersih selama interval adalah $\Delta q=\int i_C(t)\,dt$. Dalam keadaan tunak periodik, tegangan kapasitor kembali ke nilai semula, sehingga $\int_0^{T_s}i_C(t)\,dt=C[v_C(T_s)-v_C(0)]=0$. Kondisi ini disebut keseimbangan muatan atau keseimbangan ampere-detik. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 3; Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7 dan 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan arus kapasitor menurut interval dan hitung $\sum_k i_{C,k}\Delta t_k=0$ untuk arus konstan per interval. Bila arus berupa ramp, gunakan luas bertanda di bawah kurva arus-waktu. Untuk menghitung perubahan tegangan, gunakan $\Delta v_C=(1/C)\int i_C\,dt$. Dalam konverter, arus kapasitor biasanya diperoleh dari selisih arus yang masuk ke simpul keluaran dan arus beban, dengan arah arus dinyatakan konsisten. Luas positif menaikkan tegangan; luas negatif menurunkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kapasitor $220\,\mu\mathrm{F}$ menerima arus konstan $+0{,}30\,\mathrm{A}$ selama $2\,\mu\mathrm{s}$ dan $-0{,}10\,\mathrm{A}$ selama $6\,\mu\mathrm{s}$. Muatan tiap interval adalah $+0{,}60\,\mu\mathrm{C}$ dan $-0{,}60\,\mu\mathrm{C}$, sehingga muatan bersih nol. Perubahan tegangan pada interval pertama ialah $0{,}60\,\mu\mathrm{C}/220\,\mu\mathrm{F}=2{,}727\ldots\,\mathrm{mV}$; interval kedua menguranginya dengan jumlah yang sama. Latihan: hitung riak tegangan bila arus positif tetap $0{,}30\,\mathrm{A}$ tetapi durasinya menjadi $3\,\mu\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menganggap arus konstan per interval serta kapasitor ideal. ESR, ESL, dan perubahan arus beban tidak dimasukkan. Analisis inverter AC diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Keseimbangan muatan melengkapi keseimbangan volt-detik: yang pertama mengatur tegangan kapasitor, sedangkan yang kedua mengatur arus induktor.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus kapasitor dengan arus beban, mengabaikan arah arus, atau menganggap riak tegangan nol hanya karena muatan bersih satu periode nol.</p>
</details>

<details>
<summary><h3>D. Penurunan Rasio Konversi Ideal $M(D)$ Secara Umum</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan keseimbangan volt-detik untuk memperoleh rasio konversi ideal sebagai fungsi rasio durasi pensaklaran.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menurunkan fungsi konversi tegangan ideal dari tegangan induktor pada interval aktif dan tidak aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi rasio konversi dan rasio durasi.</li><li>Penyusunan volt-detik bertanda untuk tiap interval.</li><li>Perbedaan hasil untuk buck, boost, dan buck-boost.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio durasi $D$ adalah fraksi periode ketika sakelar utama berada pada interval aktif, dengan $0\lt D\lt1$. Rasio konversi ideal ditulis $M(D)=V_o/V_{\mathrm{in}}$ untuk polaritas keluaran yang dinyatakan eksplisit. Dalam model ideal, komponen dianggap tanpa rugi, operasi berada pada keadaan tunak periodik, dan arus induktor kontinu saat persamaan topologi mensyaratkannya. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 5 dan 6; Hart (2011), Power Electronics, Bab 6 dan 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan tegangan induktor pada kedua interval, lalu gunakan $D v_{L,\mathrm{on}}+(1-D)v_{L,\mathrm{off}}=0$. Untuk buck, hasilnya $M(D)=D$. Untuk boost, dengan $v_{L,\mathrm{on}}=V_{\mathrm{in}}$ dan $v_{L,\mathrm{off}}=V_{\mathrm{in}}-V_o$, diperoleh $M(D)=1/(1-D)$. Untuk buck-boost pembalik, tegangan keluaran berpolaritas terbalik dan hasilnya $V_o/V_{\mathrm{in}}=-D/(1-D)$. Persamaan ini ideal; topologi, definisi polaritas, dan mode konduksi harus diperiksa sebelum digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada boost ideal dengan $D=0{,}40$, $M=1/(1-0{,}40)=5/3$. Jika $V_{\mathrm{in}}=12\,\mathrm{V}$, maka $V_o=20\,\mathrm{V}$. Pemeriksaan volt-detik: $0{,}40(12)+0{,}60(12-20)=4{,}8-4{,}8=0\,\mathrm{V}$. Latihan: untuk buck-boost pembalik ideal dengan $D=0{,}25$ dan $V_{\mathrm{in}}=16\,\mathrm{V}$, tentukan tegangan keluaran bertanda dan verifikasi volt-detiknya.</p>
<h4>Batas Cakupan</h4>
<p>Rasio tersebut tidak mencakup rugi sakelar, resistansi induktor, batas arus, atau operasi konduksi terputus. Perhitungan praktis perlu mempertimbangkan parameter komponen; inverter AC diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Penurunan ini menerapkan langsung keseimbangan volt-detik Subbab B dan menggunakan asumsi riak kecil Subbab A. Validitas keadaan tunaknya terkait dengan Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus satu topologi untuk topologi lain, menghilangkan tanda keluaran buck-boost pembalik, atau menganggap rasio ideal tetap akurat pada seluruh kondisi beban.</p>
</details>

<details>
<summary><h3>E. Pengaruh Ketidaktunakkan dan Transien Awal</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan keadaan tunak periodik dari kondisi awal ketika arus induktor atau tegangan kapasitor masih berubah.</p>
<h4>Tujuan</h4>
<p>Peserta mampu menjelaskan mengapa keseimbangan volt-detik dan muatan tidak berlaku pada satu periode selama transien, serta memperkirakan perubahan keadaan simpanan energi.</p>
<h4>Poin bahasan</h4>
<ul><li>Perubahan arus induktor akibat volt-detik bersih tak nol.</li><li>Perubahan tegangan kapasitor akibat muatan bersih tak nol.</li><li>Perbedaan transien awal, keadaan tunak, dan respons kendali.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Keadaan tunak periodik mensyaratkan nilai keadaan kembali ke titik yang sama setelah setiap $T_s$. Di luar keadaan tersebut, $\Delta i_L=(1/L)\int v_L\,dt$ dan $\Delta v_C=(1/C)\int i_C\,dt$ dapat bernilai tak nol. Karena itu, integral satu periode menyatakan perubahan aktual, bukan selalu nol. Kondisi awal menentukan nilai arus dan tegangan sebelum transien, sedangkan rugi dan kendali memengaruhi bentuk serta lama respons. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2, 3, dan 7; Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, rev. Maret 2023.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap periode transien, hitung volt-detik bersih induktor, lalu perbarui arus dengan $\Delta i_L=\int v_Ldt/L$. Hitung pula muatan bersih kapasitor dan perbarui tegangan dengan $\Delta v_C=\int i_Cdt/C$. Ulangi perhitungan dengan nilai tegangan masukan, beban, serta kondisi sakelar yang berlaku pada periode berikutnya. Perhitungan ini memberi perubahan keadaan, bukan prediksi lengkap waktu pemulihan apabila umpan balik, pembatas arus, atau rugi komponen berpengaruh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: induktor $100\,\mu\mathrm{H}$ menerima pulsa $+6\,\mathrm{V}$ selama $4\,\mu\mathrm{s}$ dan $-4\,\mathrm{V}$ selama $5\,\mu\mathrm{s}$. Volt-detik bersihnya $24-20=4\,\mathrm{V}\,\mu\mathrm{s}$, sehingga arus bertambah $\Delta i_L=4\,\mathrm{V}\,\mu\mathrm{s}/100\,\mu\mathrm{H}=0{,}04\,\mathrm{A}$. Tidak terjadi keseimbangan periodik pada urutan itu. Latihan: dengan kapasitor $100\,\mu\mathrm{F}$, hitung perubahan tegangan jika menerima arus bersih $+0{,}5\,\mathrm{A}$ selama $20\,\mu\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas neraca perubahan keadaan, bukan desain kompensator, respons kendali rinci, atau proteksi. Analisis inverter AC tidak termasuk dan diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan kapan hasil keseimbangan pada B sampai D dapat digunakan dan menghubungkan prinsip integral dengan penyalaan awal serta perubahan beban.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan integral nol pada transien, mengabaikan kondisi awal, atau menyimpulkan bahwa satu periode dengan perubahan kecil berarti sistem telah mencapai keadaan tunak.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Prinsip Konverter Buck (Step-Down) dalam Mode CCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja dan hubungan dasar konverter buck ideal dalam mode konduksi kontinu (CCM), termasuk pengaruh beban pada keluaran. Analisis dibatasi pada konversi DC-DC; inverter AC tidak dibahas karena menjadi cakupan Buku 21.</p>

<details>
<summary><h3>A. Topologi Buck dan Dua Keadaan Pensaklaran (Sakelar ON dan OFF)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan susunan komponen buck dan jalur arus induktor pada dua keadaan pensaklaran.</p>
<h4>Tujuan</h4>
<p>Mengenali hubungan sakelar, dioda, induktor, kapasitor, dan beban, lalu menentukan polaritas tegangan induktor ketika sakelar ON maupun OFF.</p>
<h4>Poin bahasan</h4>
<ul><li>Sakelar menghubungkan sumber DC ke simpul pensaklaran.</li><li>Induktor berada di antara simpul pensaklaran dan keluaran; kapasitor dipasang paralel dengan beban.</li><li>Dioda menyediakan jalur arus saat sakelar OFF.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{in}$ adalah tegangan masukan, $V_o$ tegangan keluaran, $i_L$ arus induktor, dan $v_L$ tegangan induktor dengan polaritas positif dari simpul pensaklaran menuju keluaran. Saat ON, sakelar ideal menghantar dan dioda ideal menahan arus; $v_L=V_{in}-V_o$. Saat OFF dalam CCM, arus induktor tetap mengalir melalui dioda, sehingga $v_L=-V_o$. CCM berarti arus induktor tidak mencapai nol selama periode pensaklaran. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menganalisis satu periode, tetapkan arah $i_L$, lalu tulis tegangan induktor untuk interval ON dan OFF. Dari hukum induktor, $v_L=L\,di_L/dt$: tegangan positif menaikkan arus, sedangkan tegangan negatif menurunkannya. Pada buck ideal, arus sakelar sama dengan $i_L$ saat ON; saat OFF, arus berpindah ke dioda. Kapasitor meratakan komponen riak arus dan memasok selisih sesaat antara arus induktor dan arus beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan $V_{in}=24\,\text{V}$ dan $V_o=9\,\text{V}$, saat ON diperoleh $v_L=24-9=15\,\text{V}$; saat OFF diperoleh $v_L=-9\,\text{V}$. Untuk $f_{sw}=100\,\text{kHz}$, periode $T_s=10\,\mu\text{s}$. Latihan: Gambarkan jalur arus pada kedua keadaan dan tentukan polaritas $v_L$ pada tiap interval.</p>
<h4>Batas Cakupan</h4>
<p>Model menganggap komponen ideal dan CCM. Rugi sakelar, jatuh tegangan dioda, kendali umpan balik, serta inverter AC berada di luar cakupan bab ini; inverter AC dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Tegangan induktor pada kedua keadaan menjadi dasar persamaan keseimbangan volt-detik pada subbab B. Jalur arus juga menjelaskan hubungan arus masukan dan keluaran pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menganggap arus induktor langsung berhenti saat sakelar OFF. Dalam CCM, arusnya berlanjut melalui dioda, sedangkan kemiringan arus berubah sesuai polaritas tegangan induktor.</p>
</details>

<details>
<summary><h3>B. Persamaan Tegangan Rata-Rata dan Rasio M(D) = D</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan rasio konversi buck ideal dari keseimbangan volt-detik induktor.</p>
<h4>Tujuan</h4>
<p>Menghitung duty cycle untuk memperoleh tegangan keluaran tertentu dan memahami syarat yang membuat hubungan $M(D)=D$ berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Duty cycle adalah fraksi periode ketika sakelar berada pada keadaan ON.</li><li>Rata-rata tegangan induktor pada keadaan tunak periodik bernilai nol.</li><li>Rasio ideal buck berada antara nol dan satu untuk $0\leq D\leq1$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D=t_{on}/T_s$ adalah duty cycle, dengan $t_{on}$ durasi ON dan $T_s=1/f_{sw}$ periode pensaklaran. Dalam keadaan tunak periodik, perubahan bersih arus induktor selama satu periode adalah nol, sehingga integral tegangan induktor selama periode itu juga nol. Dengan model ideal, tegangan induktor bernilai $V_{in}-V_o$ selama $DT_s$ dan $-V_o$ selama $(1-D)T_s$. Sumber: Hart (2011), Power Electronics, Bab 6; Erickson &amp; Maksimović (2020), Bab 2 dan 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keseimbangan volt-detik memberi $D(V_{in}-V_o)+(1-D)(-V_o)=0$. Penyederhanaannya menghasilkan $V_o=D V_{in}$, sehingga rasio konversi $M(D)=V_o/V_{in}=D$. Untuk menentukan duty cycle, hitung $D=V_o/V_{in}$, lalu periksa bahwa hasilnya berada dalam rentang fisik. Persamaan ini mengabaikan rugi konduksi, waktu transisi, dan batas kendali minimum-maksimum pengendali nyata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $V_{in}=24\,\text{V}$ dan target $V_o=9\,\text{V}$, $D=9/24=3/8=0{,}375$. Pada $f_{sw}=100\,\text{kHz}$, $T_s=10\,\mu\text{s}$ dan $t_{on}=DT_s=3{,}75\,\mu\text{s}$. Verifikasi: $24(0{,}375)=9\,\text{V}$. Latihan: Hitung durasi OFF untuk parameter yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Hubungan $M(D)=D$ berlaku untuk buck ideal dalam CCM dan keadaan tunak. Nilai nyata dapat menyimpang akibat rugi komponen dan kendali. Topologi inverter AC tidak dibahas dan diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Nilai duty cycle yang diperoleh dipakai untuk menentukan bentuk riak arus induktor, menghitung batas CCM, serta menilai respons keluaran pada perubahan beban.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan tegangan keluaran dengan tegangan masukan dikalikan frekuensi. Frekuensi menentukan periode dan skala waktu, sedangkan rasio ideal ditentukan oleh duty cycle.</p>
</details>

<details>
<summary><h3>C. Arus Rata-Rata Induktor dan Hubungan Arus Masukan-Keluaran</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan arus induktor, arus beban, dan arus masukan rata-rata pada buck ideal dalam CCM.</p>
<h4>Tujuan</h4>
<p>Menghitung arus rata-rata induktor dari beban resistif dan menjelaskan mengapa arus masukan rata-rata lebih kecil daripada arus keluaran pada konversi step-down.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus kapasitor rata-rata bernilai nol pada keadaan tunak.</li><li>Arus rata-rata induktor sama dengan arus beban.</li><li>Arus masukan mengalir hanya selama sakelar ON pada model ideal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah nilai rata-rata arus induktor, $I_o$ arus keluaran rata-rata, dan $I_{in}$ arus masukan rata-rata. Karena kapasitor tidak menyimpan muatan bersih dari satu periode ke periode berikutnya, arus rata-rata kapasitor nol; akibatnya $I_L=I_o$. Arus sumber sama dengan arus induktor selama sakelar ON dan nol selama OFF, sehingga nilai rata-ratanya terkait dengan duty cycle. Sumber: Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7; Erickson &amp; Maksimović (2020), Bab 2 dan 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif, $I_o=V_o/R$, maka $I_L=V_o/R$. Arus masukan rata-rata ideal adalah $I_{in}=D I_L=D I_o$. Pemeriksaan neraca daya memberikan $V_{in}I_{in}=V_o I_o$ karena $V_o=DV_{in}$. Nilai ini adalah arus rata-rata; arus puncak dan batas arus sakelar harus memperhitungkan riak induktor serta kondisi transien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $V_o=9\,\text{V}$ dan $R=18\,\Omega$, $I_o=9/18=0{,}5\,\text{A}$, sehingga $I_L=0{,}5\,\text{A}$. Dengan $D=0{,}375$, $I_{in}=0{,}375(0{,}5)=0{,}1875\,\text{A}$. Verifikasi daya: $24(0{,}1875)=4{,}5\,\text{W}$ dan $9(0{,}5)=4{,}5\,\text{W}$. Latihan: Tentukan $I_{in}$ jika beban menjadi $12\,\Omega$ pada tegangan ideal yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan arus menggunakan komponen ideal dan keadaan tunak CCM. Arus riak, efisiensi, arus awal, serta batas termal memerlukan analisis tambahan. Konversi DC-AC dan inverter AC berada di luar cakupan ini, sesuai Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Arus rata-rata memberi titik kerja untuk menghitung riak dan batas CCM pada subbab D. Hubungan arus ini juga menjadi dasar memahami perubahan beban pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan arus masukan rata-rata dengan arus induktor rata-rata. Pada buck, arus sumber terputus saat OFF, sedangkan arus induktor tetap mengalir melalui dioda.</p>
</details>

<details>
<summary><h3>D. Syarat Keberlakuan Mode Konduksi Kontinu (CCM)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menentukan batas induktansi dan kondisi arus yang membedakan CCM dari mode konduksi diskontinu.</p>
<h4>Tujuan</h4>
<p>Memeriksa apakah arus induktor tetap positif sepanjang periode dan memperkirakan induktansi minimum untuk operasi CCM pada titik kerja tertentu.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak arus induktor ditentukan oleh tegangan induktor, duty cycle, induktansi, dan frekuensi.</li><li>Batas CCM terjadi ketika arus lembah induktor tepat menyentuh nol.</li><li>Induktansi kritis bergantung pada beban dan titik kerja.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta I_L$ adalah riak puncak-ke-puncak arus induktor, $I_{L,\min}$ nilai lembahnya, dan $L_{crit}$ induktansi kritis. Dalam CCM, $I_{L,\min}=I_L-\Delta I_L/2\gt0$. Di batas CCM berlaku $I_L=\Delta I_L/2$. Dengan buck ideal, kemiringan arus saat ON adalah $(V_{in}-V_o)/L$ dan saat OFF adalah $-V_o/L$. Sumber: Texas Instruments (2015), Basic Calculation of a Buck Converter's Power Stage, SLVA477B; Erickson &amp; Maksimović (2020), Bab 3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Riak arus ON adalah $\Delta I_L=(V_{in}-V_o)DT_s/L$. Dengan $V_o=DV_{in}$, bentuk ekuivalennya $\Delta I_L=V_o(1-D)/(Lf_{sw})$. Untuk beban resistif, kondisi batas menghasilkan $L_{crit}=(1-D)R/(2f_{sw})$. Pilih $L\gt L_{crit}$ untuk CCM pada titik kerja ideal tersebut; toleransi induktor dan perubahan beban dapat menuntut margin tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $D=0{,}375$, $R=18\,\Omega$, dan $f_{sw}=100\,\text{kHz}$, $L_{crit}=(0{,}625)(18)/(2\times100\,000)=56{,}25\,\mu\text{H}$. Jika $L=100\,\mu\text{H}$, riak $\Delta I_L=9(0{,}625)/(100\,\mu\text{H}\times100\,\text{kHz})=0{,}5625\,\text{A}$; hasil ini lebih besar dari $2I_L=1\,\text{A}$? Tidak, $0{,}5625<1$, sehingga $I_{L,\min}=0{,}21875\,\text{A}\gt0$. Latihan: Ulangi pemeriksaan untuk $L=47\,\mu\text{H}$.</p>
<h4>Batas Cakupan</h4>
<p>Batas dihitung untuk buck ideal, beban resistif, dan parameter tetap. Saat masuk DCM, rasio konversi tidak lagi ditentukan oleh $D$ saja. Analisis inverter AC tidak termasuk bab ini dan menjadi cakupan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>CCM menjadi syarat penggunaan rasio $M(D)=D$ pada subbab B dan hubungan arus rata-rata ideal pada subbab C. Batasnya berubah ketika beban berubah.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menguji CCM hanya dari nilai induktansi tanpa menghitung arus lembah. Pada beban ringan, arus rata-rata turun dan arus dapat mencapai nol meskipun induktor tetap sama.</p>
</details>

<details>
<summary><h3>E. Perilaku Tegangan Keluaran terhadap Perubahan Beban pada Duty Cycle Tetap</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan prediksi buck ideal dari respons rangkaian nyata saat resistansi beban berubah dengan duty cycle tetap.</p>
<h4>Tujuan</h4>
<p>Menjelaskan pengaruh beban terhadap arus, daya, dan kondisi CCM, serta mengenali mengapa tegangan keluaran nyata dapat menyimpang dari nilai ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada model ideal CCM, tegangan keluaran ditetapkan oleh $D V_{in}$.</li><li>Perubahan resistansi beban mengubah arus keluaran dan arus induktor rata-rata.</li><li>Rugi komponen dan keluar dari CCM dapat mengubah tegangan keluaran aktual.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Beban resistif $R$ menarik arus $I_o=V_o/R$. Duty cycle tetap berarti $D$ tidak berubah meskipun beban berubah. Untuk konverter ideal dalam CCM, $V_o=DV_{in}$ tidak bergantung pada $R$; beban menentukan arus dan daya yang disalurkan. Pada rangkaian nyata, resistansi sakelar, dioda, induktor, dan jalur konduksi menimbulkan jatuh tegangan yang meningkat bersama arus. Sumber: Texas Instruments (2015), SLVA477B; Erickson &amp; Maksimović (2020), Bab 3 dan 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan $V_{in}$ dan $D$ tetap, hitung tegangan ideal $V_o=DV_{in}$, lalu arus beban $I_o=V_o/R$. Saat $R$ mengecil, arus dan rugi konduksi cenderung meningkat; tegangan nyata dapat turun. Saat $R$ membesar, arus berkurang dan kondisi CCM perlu diperiksa ulang menggunakan $L_{crit}=(1-D)R/(2f_{sw})$. Di atas batas tersebut, operasi ideal CCM tidak lagi dapat diasumsikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan $V_{in}=24\,\text{V}$ dan $D=0{,}375$, nilai ideal tetap $V_o=9\,\text{V}$. Pada $R=18\,\Omega$, $I_o=0{,}5\,\text{A}$ dan $P_o=4{,}5\,\text{W}$. Jika $R$ menjadi $36\,\Omega$, $I_o=9/36=0{,}25\,\text{A}$ dan $P_o=9(0{,}25)=2{,}25\,\text{W}$. Untuk $L=100\,\mu\text{H}$, batas baru $L_{crit}=112{,}5\,\mu\text{H}$; maka CCM tidak terpenuhi menurut model batas tersebut. Latihan: Tentukan arus dan batas induktansi saat $R=9\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memisahkan prediksi ideal dari kondisi CCM, dan tidak memodelkan regulasi umpan balik atau rugi komponen secara numerik. Konverter DC-AC, termasuk inverter AC, diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Perubahan beban mengubah arus rata-rata pada subbab C dan dapat menggeser batas mode pada subbab D. Karena itu, asumsi rasio ideal CCM perlu diperiksa untuk setiap titik kerja.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyimpulkan bahwa duty cycle tetap menjamin tegangan keluaran nyata selalu tetap. Pernyataan $V_o=DV_{in}$ merupakan hasil model ideal CCM; rugi dan perpindahan ke DCM dapat mengubah hasil.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Analisis Riak Arus, Riak Tegangan, dan Tegangan Komponen pada Buck</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas besaran riak dan tegangan komponen pada konverter buck ideal dalam konduksi kontinu, disertai pendekatan pengaruh kapasitor nyata. Pembahasan dibatasi pada konverter DC-DC; inverter AC berada di luar cakupan dan diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Bentuk Gelombang Arus Induktor dan Rumus Delta IL</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan perubahan arus induktor selama interval sakelar menyala dan mati untuk memperoleh riak puncak-ke-puncak.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menggambarkan arus induktor buck dalam konduksi kontinu dan menghitung riak arus berdasarkan tegangan induktor, induktansi, serta frekuensi pensakelaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus induktor berbentuk segitiga ideal dengan kemiringan berbeda pada dua interval.</li><li>Selama sakelar menyala, induktor menerima tegangan $V_{in}-V_o$.</li><li>Dalam keadaan tunak, kenaikan dan penurunan arus per periode sama besar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D$ adalah rasio tugas, $T_s=1/f_{sw}$ adalah periode pensakelaran, dan $\Delta I_L$ adalah selisih arus puncak dengan arus lembah. Untuk buck ideal, $V_o=D V_{in}$. Arus naik saat sakelar menyala dan turun saat sakelar mati; model ini mengabaikan rugi komponen dan transien. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2–3; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $v_L=L\,di_L/dt$. Maka $\Delta I_L=(V_{in}-V_o)D/(L f_{sw})$. Dengan keseimbangan volt-detik, bentuk ekuivalennya adalah $\Delta I_L=V_o(1-D)/(L f_{sw})$. Pastikan satuan volt, henry, dan hertz konsisten; hasilnya dalam ampere puncak-ke-puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $D=5/18$, sehingga $\Delta I_L=(18-5)(5/18)/(33\,\mu\text{H}\times200\,\text{kHz})=3{,}611111/6{,}6=0{,}547138\,\text{A}$. Verifikasi dengan bentuk kedua: $5(13/18)/6{,}6=0{,}547138\,\text{A}$. Latihan: hitung riak bila frekuensi diturunkan menjadi $150\,\text{kHz}$, dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Model berlaku untuk buck ideal pada keadaan tunak dan konduksi kontinu. Rugi sakelar, resistansi induktor, toleransi, serta operasi transien tidak dihitung. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Nilai $\Delta I_L$ menjadi dasar penentuan arus puncak dan lembah pada subbab B serta riak keluaran dan arus kapasitor pada subbab C, D, dan F.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menggunakan frekuensi sudut sebagai pengganti frekuensi siklus, mencampur nilai puncak dengan puncak-ke-puncak, atau menghilangkan faktor rasio tugas.</p>
</details>

<details>
<summary><h3>B. Arus Puncak dan Lembah Induktor</h3></summary>
<p><strong>Brief:</strong> Subbab ini menentukan batas arus sesaat induktor dari arus keluaran rata-rata dan riak yang telah dihitung.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menghitung arus puncak dan lembah induktor serta menafsirkan hasilnya untuk pemeriksaan batas arus komponen.</p>
<h4>Poin bahasan</h4>
<ul><li>Dalam buck ideal keadaan tunak, arus rata-rata induktor sama dengan arus keluaran.</li><li>Gelombang segitiga simetris terhadap nilai rata-ratanya.</li><li>Arus puncak berkaitan dengan batas saturasi induktor dan batas arus sakelar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_o$ adalah arus keluaran rata-rata, $I_{L,\max}$ arus puncak induktor, dan $I_{L,\min}$ arus lembah. Untuk riak segitiga simetris, simpangan dari rata-rata adalah $\Delta I_L/2$. Nilai arus yang diperoleh adalah nilai ideal keadaan tunak, bukan nilai batas proteksi perangkat. Sumber: Hart (2011), Power Electronics, Bab 6; Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2–3.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $I_{L,\max}=I_o+\Delta I_L/2$ dan $I_{L,\min}=I_o-\Delta I_L/2$. Periksa bahwa $I_{L,\min}\gt0$ untuk memastikan asumsi konduksi kontinu terpenuhi. Penentuan rating memerlukan margin terhadap arus transien dan toleransi, yang tidak tercakup dalam kedua persamaan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $I_o=2\,\text{A}$ dan $\Delta I_L=0{,}547138\,\text{A}$, diperoleh $I_{L,\max}=2+0{,}273569=2{,}273569\,\text{A}$ dan $I_{L,\min}=2-0{,}273569=1{,}726431\,\text{A}$. Karena lembah positif, operasi memenuhi asumsi konduksi kontinu. Latihan: tentukan arus puncak bila arus keluaran naik menjadi $2{,}5\,\text{A}$ dan riak tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan menganggap arus riak segitiga dan arus keluaran konstan dalam satu periode. Arus awal, lonjakan beban, saturasi magnetik, serta pemilihan margin proteksi tidak dihitung. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Arus puncak membantu mengevaluasi tekanan arus pada induktor dan sakelar. Arus lembah menunjukkan apakah rumus konduksi kontinu dari subbab A masih sesuai.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menambahkan seluruh nilai $\Delta I_L$ pada arus rata-rata untuk mencari puncak; yang ditambahkan hanya setengah riak. Jangan pula menyamakan arus puncak induktor dengan arus keluaran rata-rata.</p>
</details>

<details>
<summary><h3>C. Analisis Riak Tegangan Keluaran Kapasitor Ideal</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkirakan riak tegangan keluaran yang timbul dari arus segitiga pada kapasitor ideal.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menghubungkan riak arus induktor dengan riak tegangan kapasitor keluaran dan mengenali asumsi pendekatannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus kapasitor adalah selisih arus induktor dan arus beban.</li><li>Untuk beban konstan, arus kapasitor berbentuk segitiga dengan nilai rata-rata nol.</li><li>Riak tegangan ideal berkurang saat kapasitansi atau frekuensi meningkat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi keluaran dan $\Delta V_o$ adalah riak tegangan puncak-ke-puncak akibat pengisian muatan kapasitor. Persamaan menganggap kapasitor ideal, arus riak segitiga, keadaan tunak, serta kapasitor tidak mengalami kebocoran atau perubahan kapasitansi terhadap tegangan. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\Delta V_o=\Delta I_L/(8 C f_{sw})$. Persamaan berasal dari perubahan muatan selama setengah gelombang arus kapasitor, dengan $\Delta Q=C\Delta V_o$. Masukkan riak arus puncak-ke-puncak, bukan arus puncak induktor. Hasil hanya mencakup komponen kapasitif ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $\Delta V_o=0{,}547138/(8\times47\,\mu\text{F}\times200\,\text{kHz})=0{,}547138/75{,}2=0{,}0072758\,\text{V}$, atau $7{,}276\,\text{mV}$ puncak-ke-puncak. Verifikasi: penyebut berdimensi kebalikan resistansi, sehingga hasil berupa volt. Latihan: hitung riak ideal jika $C=68\,\mu\text{F}$, dengan kondisi lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Hasil tidak mencakup ESR, ESL, induktansi jalur, respons dinamis beban, atau toleransi kapasitor. Nilai riak nyata dapat berbeda dari prediksi ideal. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab D menambahkan kontribusi ESR pada riak keluaran. Nilai riak arus yang digunakan berasal dari subbab A dan pemeriksaan arus pada subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah memakai kapasitas dalam mikrofarad tanpa mengubahnya ke farad, lupa faktor delapan, atau menganggap hasil ideal sudah mewakili riak total pada terminal keluaran.</p>
</details>

<details>
<summary><h3>D. Kontribusi ESR Kapasitor terhadap Riak Keluaran</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkirakan komponen riak tegangan yang muncul akibat resistansi seri ekuivalen kapasitor.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menghitung pendekatan riak ESR dan membedakannya dari riak akibat pengisian muatan kapasitor ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>ESR menghasilkan tegangan sesaat sebanding dengan arus kapasitor.</li><li>Arus kapasitor dalam pendekatan buck adalah riak arus induktor dikurangi arus beban.</li><li>Riak kapasitif dan riak ESR memiliki sumber fisik berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$r_C$ adalah resistansi seri ekuivalen kapasitor. Pendekatan riak ESR puncak-ke-puncak adalah hasil kali ESR dengan riak arus kapasitor puncak-ke-puncak. Nilai aktual bergantung pada frekuensi, suhu, konstruksi, dan komponen parasitik. Sumber: Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\Delta V_{ESR}\approx r_C\Delta I_L$. Untuk perkiraan awal riak total, jumlahkan komponen kapasitif dari subbab C dan komponen ESR, apabila keduanya dinyatakan sebagai batas puncak-ke-puncak. Penjumlahan ini merupakan pendekatan; bentuk gelombang dan fase dapat memengaruhi nilai puncak gabungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $r_C=20\,\text{m}\Omega=0{,}020\,\Omega$, sehingga $\Delta V_{ESR}\approx0{,}020\times0{,}547138=0{,}0109428\,\text{V}$, atau $10{,}943\,\text{mV}$. Perkiraan penjumlahan dengan hasil subbab C adalah $10{,}943+7{,}276=18{,}219\,\text{mV}$ puncak-ke-puncak. Latihan: hitung kontribusi ESR untuk kapasitor dengan ESR $12\,\text{m}\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Pendekatan mengabaikan ESL, resonansi, variasi ESR terhadap frekuensi, dan impedansi jalur. Penjumlahan komponen bukan analisis bentuk gelombang terperinci. Inverter AC Buku 21 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Hasil subbab ini melengkapi prediksi riak ideal pada C untuk membentuk estimasi awal riak keluaran yang lebih realistis.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengalikan ESR dengan arus keluaran rata-rata untuk menaksir riak ESR; besaran yang relevan adalah riak arus kapasitor. Hindari pula menyamakan nilai ESR nominal dengan impedansi kapasitor pada semua frekuensi.</p>
</details>

<details>
<summary><h3>E. Tegangan Balik Dioda dan Arus RMS Sakelar</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghitung tegangan balik ideal dioda buck dan arus RMS yang mengalir pada sakelar selama interval konduksinya.</p>
<h4>Tujuan</h4>
<p>Peserta dapat mengidentifikasi tegangan blokir dioda dan menghitung arus RMS sakelar dari arus induktor yang beriak.</p>
<h4>Poin bahasan</h4>
<ul><li>Dioda mengalami tegangan balik ketika sakelar utama menyala.</li><li>Sakelar membawa arus induktor hanya selama fraksi waktu $D$.</li><li>Arus RMS ditentukan oleh integrasi kuadrat arus selama satu periode.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_R$ adalah tegangan balik dioda, sedangkan $I_{sw,rms}$ adalah arus RMS sakelar. Perhitungan menganggap sakelar ideal dan arus induktor berbentuk segitiga dengan nilai rata-rata $I_o$. Tegangan aktual komponen harus mempertimbangkan lonjakan dan margin desain di luar model ini. Sumber: Rashid (2014), Power Electronics: Devices, Circuits, and Applications, Edisi ke-4, Bab 5; Hart (2011), Power Electronics, Bab 6–7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk buck ideal, tegangan balik dioda saat sakelar menyala mendekati $V_{in}$. Arus RMS sakelar adalah $I_{sw,rms}=\sqrt{D\left(I_o^2+\Delta I_L^2/12\right)}$. Substitusikan nilai riak puncak-ke-puncak dan rasio tugas; persamaan tersebut menghitung arus pada interval ON, dengan arus nol pada interval OFF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_R\approx18\,\text{V}$. Untuk sakelar, $I_{sw,rms}=\sqrt{(5/18)\left(2^2+0{,}547138^2/12\right)}=\sqrt{1{,}11804}\approx1{,}0574\,\text{A}$. Nilai kuadrat riak per dua belas sekitar $0{,}02494\,\text{A}^2$. Latihan: hitung arus RMS sakelar jika $D$ berubah menjadi $0{,}4$ dan arus keluaran tetap $2\,\text{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan tidak memasukkan rugi konduksi, waktu transisi, pemulihan balik dioda, lonjakan tegangan, atau parasitik layout. Tegangan rating harus ditentukan dengan mempertimbangkan kondisi nyata. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A dan B menyediakan bentuk serta rentang arus yang diperlukan untuk menghitung RMS. Hasil tegangan dioda membantu mengenali tekanan tegangan pada komponen penyearah.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menggunakan arus rata-rata sakelar sebagai pengganti arus RMS untuk pemeriksaan pemanasan. Jangan pula menganggap tegangan balik ideal sama dengan rating maksimum yang aman bagi dioda.</p>
</details>

<details>
<summary><h3>F. Arus Riak Masukan (Pulsa Trapesium) pada Kapasitor Input</h3></summary>
<p><strong>Brief:</strong> Subbab ini menaksir arus RMS kapasitor masukan dari pulsa arus pensakelaran dan arus sumber rata-rata.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menjelaskan bentuk arus kapasitor input dan menghitung arus RMS pendekatan untuk menilai beban riak pada kapasitor.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus kapasitor masukan bersifat berpulsa karena arus sumber konverter berubah mengikuti pensakelaran.</li><li>Selama sakelar ON, arus masukan mengikuti arus induktor; saat OFF, arus masukan idealnya nol.</li><li>Arus RMS kapasitor berkaitan dengan pemanasan dan pemilihan rating riak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{in}=D I_o$ adalah arus masukan rata-rata ideal, dan $I_{C,in,rms}$ adalah arus RMS kapasitor masukan. Bentuk pulsa dapat memiliki tepi dan riak akibat perubahan arus induktor, sehingga rumus ideal merupakan pendekatan untuk kondisi tunak. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan arus induktor segitiga dan arus sumber rata-rata $D I_o$, gunakan $I_{C,in,rms}=\sqrt{D(1-D)I_o^2+D\Delta I_L^2/12}$. Suku pertama berasal dari pulsa rata-rata dan suku kedua memperhitungkan riak arus induktor selama ON. Rumus menganggap arus sumber DC rata-rata dan kapasitor menanggung komponen AC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $D=5/18$, $I_o=2\,\text{A}$, dan $\Delta I_L=0{,}547138\,\text{A}$, diperoleh $I_{C,in,rms}=\sqrt{(5/18)(13/18)(4)+(5/18)(0{,}547138^2/12)}=\sqrt{0{,}401235+0{,}006927}=0{,}6389\,\text{A}$. Latihan: hitung arus RMS kapasitor jika arus keluaran menjadi $3\,\text{A}$ dan riak induktor tetap.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan impedansi sumber, ESR, ESL, bentuk transisi sakelar, dan resonansi jalur. Arus aktual dapat berbeda; nilai RMS perlu dicocokkan dengan kondisi kerja komponen. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Arus riak kapasitor input melengkapi analisis tegangan keluaran dan tekanan arus sakelar. Hasilnya dapat dipakai sebagai masukan untuk pemeriksaan rating kapasitor masukan.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyamakan arus RMS kapasitor input dengan arus keluaran atau arus puncak induktor. Pastikan pengaruh riak induktor dihitung sebagai nilai kuadrat, bukan ditambahkan langsung pada arus RMS.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Konverter Buck dalam Mode DCM dan Batas CCM–DCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas operasi buck ideal saat arus induktor kontinu maupun terputus, batas perpindahan kedua mode, serta implikasi pemilihan beban dan komponen. Rugi-rugi dan kendali dibahas sebatas yang diperlukan untuk analisis; inverter AC tidak termasuk cakupan bab ini dan diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Mekanisme Timbulnya Interval Arus Nol (D3)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan bagaimana arus induktor turun hingga nol dan menghasilkan interval ketiga dalam satu periode pensaklaran.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi urutan keadaan buck DCM serta membedakan interval D3 dari keadaan CCM.</p>
<h4>Poin bahasan</h4>
<ul><li>D1: sakelar aktif dan arus induktor naik.</li><li>D2: sakelar mati, dioda menghantar, dan arus turun.</li><li>D3: arus nol; dioda berhenti menghantar sampai siklus berikutnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D$ adalah fraksi waktu sakelar aktif, $D_2$ fraksi waktu dioda menghantar, dan $D_3=1-D-D_2$. Pada DCM, arus induktor mencapai nol sebelum periode berakhir; D3 bukan interval arus negatif pada buck tak tersinkron. Dengan $V_o$ tetap, perkiraan durasi peluruhan ideal memenuhi $D_2=D(V_{in}-V_o)/V_o$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2–3; Hart (2011), Power Electronics, Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama D1, $di_L/dt=(V_{in}-V_o)/L$; selama D2, $di_L/dt=-V_o/L$. Mulai dari nol, arus puncak $I_{pk}=(V_{in}-V_o)DT_s/L$. D2 berakhir ketika arus kembali nol. Jika sisa periode positif, interval itu adalah D3. Arus dioda dan sakelar sama dengan arus induktor hanya ketika komponen masing-masing menghantar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{in}=15$ V, $V_o=6$ V, $f_{sw}=150$ kHz, $L=12$ µH, dan $D=0{,}4$, diperoleh $T_s=6{,}667$ µs, $I_{pk}=2{,}00$ A, $D_2=0{,}60$, serta $D_3=0$. Ini tepat batas, bukan DCM dengan interval nol yang terukur. Latihan: hitung D3 jika $D=0{,}30$ pada tegangan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan jatuh tegangan dioda, resistansi, dan waktu transisi; tidak membahas inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Urutan interval menjadi dasar parameter K dan penurunan rasio konversi DCM.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap D3 selalu ada, atau menganggap arus induktor tetap mengalir melalui dioda setelah mencapai nol.</p>
</details>

<details>
<summary><h3>B. Parameter Tak Berdimensi K dan Induktansi Kritis Lcrit</h3></summary>
<p><strong>Brief:</strong> Subbab ini memakai parameter tak berdimensi untuk menetapkan batas CCM–DCM dan menilai induktansi terhadap beban.</p>
<h4>Tujuan</h4>
<p>Menghitung kondisi batas serta menguji apakah kombinasi induktor dan beban mempertahankan CCM.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi K sesuai konvensi buck ideal.</li><li>Hubungan batas dengan duty cycle.</li><li>Induktansi kritis sebagai fungsi beban dan frekuensi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $K=2Lf_{sw}/R$, dengan $R$ beban resistif. Untuk buck ideal pada rasio konversi CCM $D=V_o/V_{in}$, batas terjadi saat lembah arus induktor tepat nol: $K_{crit}=1-D$. Karena itu, $K\gt1-D$ menunjukkan CCM dan $K\lt1-D$ menunjukkan DCM pada asumsi model tersebut. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setarakan arus beban $V_o/R$ dengan setengah riak puncak-ke-puncak $\Delta i_L/2$, dengan $\Delta i_L=(V_{in}-V_o)D/(Lf_{sw})$. Hasilnya $L_{crit}=(1-D)R/(2f_{sw})$. Bandingkan L aktual dengan nilai tersebut pada beban dan duty yang diuji. Nilai tepat sama adalah batas ideal, bukan margin desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $D=6/15=0{,}4$, $R=30$ Ω, dan $f_{sw}=150$ kHz memberi $K=2(12\,µH)(150\,kHz)/30=0{,}12$ dan $K_{crit}=0{,}60$. Maka $L_{crit}=0{,}6(30)/(300\,000)=60$ µH. Karena $12$ µH $&lt;60$ µH, titik asumsi berada di sisi DCM. Latihan: hitung $L_{crit}$ untuk $R=60$ Ω pada tegangan dan frekuensi sama.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan adalah batas ideal; toleransi, arus riak, serta karakteristik IC perlu ditambahkan dalam desain.</p>
<h4>Keterkaitan</h4>
<p>Nilai K dipakai pada persamaan rasio konversi DCM dan penentuan beban minimum CCM.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan definisi K dari topologi lain, atau menyamakan $L=L_{crit}$ dengan operasi CCM bermargin.</p>
</details>

<details>
<summary><h3>C. Penurunan Rasio Konversi Buck pada Mode DCM</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan rasio tegangan DCM dari keseimbangan arus beban dan bentuk gelombang arus induktor.</p>
<h4>Tujuan</h4>
<p>Menjelaskan ketergantungan rasio konversi DCM pada duty, K, dan beban.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus puncak ditentukan oleh interval D1.</li><li>Arus rata-rata keluaran berasal dari segitiga D1–D2.</li><li>Rasio DCM berbeda dari $V_o/V_{in}=D$ pada CCM ideal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan $M=V_o/V_{in}$ dan $K=2Lf_{sw}/R$. Pada DCM, $D_2=D(1-M)/M$ dan $D+D_2\lt1$. Rata-rata arus induktor adalah luas segitiga per periode, $I_o=I_{pk}(D+D_2)/2$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3; Rashid (2014), Power Electronics: Devices, Circuits, and Applications, Edisi ke-4, Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusi $I_{pk}=(V_{in}-V_o)D/(Lf_{sw})$ dan $I_o=V_o/R$ menghasilkan $KM^2=D^2(1-M)$. Akar fisik yang memenuhi $0\lt M\lt1$ ialah $M=2D/(D+\sqrt{D^2+4K})$. Persamaan berlaku untuk buck ideal dalam DCM; ketika beban berubah, M berubah meskipun duty tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $D=0{,}4$ dan $K=0{,}12$, $M=0{,}8/(0{,}4+\sqrt{0{,}16+0{,}48})=0{,}8/1{,}2=2/3$. Maka $V_o=10$ V, bukan 6 V. Jadi angka 6 V adalah titik asumsi CCM untuk menghitung batas; pada beban 30 Ω dan duty 0,4, model DCM memprediksi 10 V. Latihan: hitung M untuk $K=0{,}30$ dan $D=0{,}4$.</p>
<h4>Batas Cakupan</h4>
<p>Hasil mengasumsikan komponen ideal dan kendali duty tetap; tidak memodelkan loop regulasi nyata.</p>
<h4>Keterkaitan</h4>
<p>Persamaan ini menjelaskan mengapa beban ringan dapat menaikkan keluaran pada duty yang tidak berubah.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan $V_o=DV_{in}$ pada DCM, atau memakai K tanpa memastikan definisinya.</p>
</details>

<details>
<summary><h3>D. Perbandingan Riak Puncak dan Tegangan Stres DCM vs CCM</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan riak arus dan tegangan stres komponen pada kedua mode tanpa menyamakan riak dengan arus rata-rata.</p>
<h4>Tujuan</h4>
<p>Menghitung riak induktor serta mengenali tegangan blokir ideal sakelar dan dioda.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak CCM ditentukan oleh kemiringan arus selama D1.</li><li>DCM memiliki arus minimum nol dan puncak yang bergantung pada duty serta tegangan aktual.</li><li>Tegangan stres ideal tidak otomatis turun saat masuk DCM.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta i_L$ adalah riak puncak-ke-puncak; $I_{pk}$ adalah arus puncak. Untuk buck ideal, sakelar mati menahan sekitar $V_{in}$ dan dioda saat terbalik menahan sekitar $V_{in}$, dengan polaritas sesuai rangkaian. Parasitik dapat menimbulkan lonjakan tambahan. Sumber: Hart (2011), Power Electronics, Bab 6–7; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kondisi CCM ideal, $\Delta i_L=(V_{in}-V_o)D/(Lf_{sw})$ dan $I_{pk}=I_o+\Delta i_L/2$. Dalam DCM, $I_{min}=0$ dan $I_{pk}=(V_{in}-V_o)D/(Lf_{sw})$, tetapi $V_o$ harus memakai nilai aktual DCM. Tegangan komponen dipilih dengan margin terhadap masukan maksimum dan transien hasil pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada titik CCM asumsi 15 V, 6 V, 150 kHz, 12 µH, $D=0{,}4$, riak ialah $9(0{,}4)/(12\,µH·150\,kHz)=2{,}00$ A p-p. Pada beban 30 Ω dan duty sama, hasil DCM subbab C memberi $V_o=10$ V; maka $I_{pk}=5(0{,}4)/(1{,}8)=1{,}111$ A, dengan lembah nol. Stres blokir ideal tetap sekitar 15 V. Latihan: hitung arus rata-rata DCM dari bentuk segitiga.</p>
<h4>Batas Cakupan</h4>
<p>Angka stres belum mencakup overshoot parasitik, rating termal, atau rugi pensaklaran.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan arus puncak dan arus rata-rata memandu pemilihan induktor, sakelar, dan dioda.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan stres berkurang sebanding dengan arus beban, atau menyebut riak p-p sebagai arus puncak.</p>
</details>

<details>
<summary><h3>E. Strategi Penentuan Batas Beban Minimum untuk Menjaga CCM</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan beban resistif maksimum atau arus minimum yang diperlukan agar arus induktor tidak terputus.</p>
<h4>Tujuan</h4>
<p>Mengubah syarat batas CCM menjadi spesifikasi beban minimum dan margin desain yang dapat diuji.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan kondisi operasi terburuk untuk menghitung induktansi kritis.</li><li>Tentukan arus batas dari setengah riak induktor.</li><li>Verifikasi toleransi induktor, frekuensi, dan rentang masukan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{max}$ adalah resistansi terbesar yang masih memenuhi CCM, sedangkan $I_{o,min}$ adalah arus keluaran minimum pada batas. Untuk buck ideal, $I_{o,min}=\Delta i_L/2$ dan $R_{max}=V_o/I_{o,min}$. Pada beban lebih ringan, R meningkat dan CCM tidak terjamin. Sumber: Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $D=V_o/V_{in}$, lalu $L_{crit}=(1-D)R/(2f_{sw})$. Cara setara untuk induktor tetap ialah $R_{max}=2Lf_{sw}/(1-D)$ dan $I_{o,min}=\Delta i_L/2$. Evaluasi pada L minimum akibat toleransi, frekuensi minimum, serta rentang Vin/Vo yang menghasilkan batas terburuk. Tambahkan margin jika CCM wajib dipertahankan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk L=12 µH, 150 kHz, dan D=0,4, $R_{max}=2(12\,µH)(150\,kHz)/0{,}6=6$ Ω. Pada Vo=6 V, arus batas $I_{o,min}=1$ A. Beban 30 Ω hanya menarik 0,2 A, jauh di bawah batas; CCM tidak dapat dijamin. Untuk menjaga CCM pada 30 Ω, perlu $L_{crit}=60$ µH atau beban semu yang menarik sedikitnya 0,8 A tambahan. Latihan: ulangi batas dengan L aktual 68 µH.</p>
<h4>Batas Cakupan</h4>
<p>Beban semu menambah rugi daya; pilihan kendali atau mode burst dapat mengizinkan DCM, tetapi analisis kendali terperinci di luar cakupan. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan K, Lcrit, dan riak untuk menyusun persyaratan operasi pada beban ringan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap beban maksimum sebagai batas CCM; untuk resistansi beban, justru nilai R terlalu besar yang menyebabkan DCM.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Buck Sinkron, Dioda Catch, dan Perbandingan dengan Regulator Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur arus dan rugi pada buck sinkron, operasi beban ringan, serta perbandingan buck tersaklar dengan LDO; pembahasan inverter AC diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Penggantian Dioda Freewheeling dengan MOSFET Sisi Rendah</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan fungsi MOSFET sisi rendah sebagai jalur arus saat sakelar sisi tinggi mati.</p>
<h4>Tujuan</h4>
<p>Menentukan peran sakelar sisi rendah pada buck sinkron dan memahami manfaatnya dibanding dioda freewheeling.</p>
<h4>Poin bahasan</h4>
<ul><li>Jalur arus induktor pada dua keadaan sakelar.</li><li>Pengurangan rugi tegangan maju dioda.</li><li>Kebutuhan penggerak gerbang komplementer.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Buck sinkron mengganti dioda catch dengan MOSFET sisi rendah (LS). Ketika MOSFET sisi tinggi (HS) mati, arus induktor tetap mengalir melalui kanal LS, dengan arah ditentukan oleh polaritas arus. Dalam konduksi kontinu ideal, rasio tugas HS adalah $D=V_o/V_{in}$. MOSFET LS dikendalikan agar tidak menyala bersamaan dengan HS, sebab tumpang tindih dapat membentuk arus tembus dari masukan ke ground. Nilai rugi kanal bergantung pada resistansi saat menyala dan arus efektif, bukan hanya arus rata-rata keluaran. Sumber: Erickson &amp; Maksimović (2020), Bab 2–3; TI (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk estimasi awal, gunakan $D\approx V_o/V_{in}$ dan $P_{LS}\approx(1-D)I_o^2R_{DS(on)}$. Asumsi arus induktor konstan mengabaikan riak, rugi pensaklaran, gerbang, dan dead-time. Periksa pula batas arus, tegangan, suhu, serta spesifikasi penggerak gerbang pada datasheet.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=5\,\mathrm{V}$, $V_o=1{,}8\,\mathrm{V}$, $I_o=2{,}5\,\mathrm{A}$ memberi $D=1{,}8/5=0{,}36$. Dengan $R_{DS(on)}=18\,\mathrm{m\Omega}=0{,}018\,\Omega$, estimasi rugi LS adalah $0{,}64(2{,}5)^2(0{,}018)=0{,}072\,\mathrm{W}$. Latihan: hitung kembali dengan riak arus segitiga 0,6 A puncak-ke-puncak.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi ini bukan model rugi lengkap dan tidak mencakup pemilihan komponen tertentu; inverter AC berada di luar cakupan bab ini dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Konsep ini menjadi dasar analisis dead-time pada subbab B dan perbandingan rugi dengan dioda pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap MOSFET LS ideal, mengabaikan arah arus saat transien, atau mengizinkan HS dan LS menyala bersamaan.</p>
</details>

<details>
<summary><h3>B. Waktu Mati (Dead-Time) dan Konduksi Body Diode</h3></summary>
<p><strong>Brief:</strong> Subbab ini menelaah jeda pergantian sakelar dan rugi ketika arus melewati body diode MOSFET.</p>
<h4>Tujuan</h4>
<p>Memahami alasan dead-time diperlukan serta menaksir pengaruhnya terhadap rugi dan bentuk gelombang.</p>
<h4>Poin bahasan</h4>
<ul><li>Jeda antara pemadaman satu MOSFET dan penyalaan pasangannya.</li><li>Konduksi body diode selama jeda.</li><li>Kompromi antara keselamatan sakelar dan rugi konduksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dead-time ialah interval ketika HS dan LS sama-sama diperintahkan mati untuk mencegah arus tembus akibat waktu tunda gerbang dan variasi komponen. Arus induktor tidak dapat berubah seketika; selama jeda, arus dapat mengalir melalui body diode MOSFET yang sesuai arah arus. Tegangan maju diode itu menimbulkan rugi, dan pemulihan baliknya dapat menambah gangguan saat kanal lawan menyala. Dead-time terlalu panjang memperbesar rugi diode; terlalu pendek meningkatkan risiko konduksi silang. Sumber: Erickson &amp; Maksimović (2020), Bab 6–7; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi kasar rugi selama interval diode ialah $P_{dt}\approx V_F I_o t_{dt}f_s n$, dengan $n$ jumlah interval relevan per siklus, $t_{dt}$ dead-time tiap interval, dan $f_s$ frekuensi pensaklaran. Gunakan nilai aktual bentuk gelombang untuk desain; rumus ini menganggap arus hampir konstan selama interval. Pilih dead-time sesuai datasheet pengendali dan ukur simpul sakelar serta gerbang dengan teknik pengukuran yang tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_F=0{,}7\,\mathrm{V}$, $I_o=2{,}5\,\mathrm{A}$, $t_{dt}=50\,\mathrm{ns}$, $f_s=500\,\mathrm{kHz}$, dan dua interval per siklus, estimasi $P_{dt}=0{,}7(2{,}5)(50\times10^{-9})(500\times10^3)(2)=0{,}0875\,\mathrm{W}$. Latihan: hitung perubahan rugi jika dead-time menjadi 80 ns.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan tidak memodelkan pemulihan balik dan parasitik tata letak secara rinci; pembahasan inverter AC diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Dead-time melengkapi perhitungan rugi MOSFET dan dioda di subbab C serta memengaruhi efisiensi beban ringan di subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan body diode dengan jalur tanpa rugi, atau mengurangi dead-time tanpa memeriksa tunda dan variasi penggerak gerbang.</p>
</details>

<details>
<summary><h3>C. Perhitungan Rugi Konduksi Dioda Schottky vs RDS(on) MOSFET</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan rugi konduksi jalur freewheeling berbasis Schottky dan MOSFET.</p>
<h4>Tujuan</h4>
<p>Menghitung rugi pendekatan kedua pilihan dengan asumsi yang sama dan mengenali faktor yang belum tercakup.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi dioda sebanding dengan tegangan maju dan arus.</li><li>Rugi kanal MOSFET sebanding dengan kuadrat arus dan resistansi.</li><li>Dampak duty cycle serta suhu pada perbandingan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk buck ideal dalam konduksi kontinu, dioda catch menghantar selama fraksi $1-D$ periode. Dengan arus induktor dianggap konstan sebesar $I_o$, rugi dioda diperkirakan $P_D\approx(1-D)V_FI_o$. MOSFET LS menghantar pada fraksi yang sama, sehingga rugi kanal diperkirakan $P_{LS}\approx(1-D)I_o^2R_{DS(on)}$. $V_F$ dan $R_{DS(on)}$ berubah terhadap arus, suhu, serta kondisi kerja; nilai datasheet harus dibaca pada kondisi yang sesuai. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung dahulu $D=V_o/V_{in}$, lalu evaluasi kedua rumus. Bandingkan hasil sebagai estimasi konduksi saja. Untuk evaluasi desain lengkap, tambahkan rugi switching, penggerak gerbang, dead-time, diode body, arus riak, dan ketergantungan termal; jangan menyimpulkan pilihan komponen hanya dari satu parameter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=5\,\mathrm{V}$, $V_o=1{,}8\,\mathrm{V}$, $I_o=2{,}5\,\mathrm{A}$, $V_F=0{,}42\,\mathrm{V}$, dan $R_{DS(on)}=18\,\mathrm{m\Omega}$. $D=0{,}36$. Maka $P_D=0{,}64(0{,}42)(2{,}5)=0{,}672\,\mathrm{W}$, sedangkan $P_{LS}=0{,}64(2{,}5)^2(0{,}018)=0{,}072\,\mathrm{W}$. Selisih estimasi ialah $0{,}600\,\mathrm{W}$. Latihan: tentukan resistansi kanal saat rugi keduanya sama.</p>
<h4>Batas Cakupan</h4>
<p>Angka tersebut mengabaikan riak dan rugi dinamis; hasil nyata bergantung pada komponen serta tata letak. Inverter AC tidak dibahas di sini dan diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Hasil memberi dasar untuk menilai penghematan buck sinkron, lalu mengaitkannya dengan kondisi beban pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan $V_F$ langsung dengan $R_{DS(on)}$ tanpa menyertakan arus, duty cycle, dan satuan masing-masing.</p>
</details>

<details>
<summary><h3>D. Efisiensi pada Beban Ringan dan Mode Diode Emulation</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerangkan mengapa buck sinkron dapat kurang efisien pada beban ringan dan bagaimana diode emulation membatasi arus balik.</p>
<h4>Tujuan</h4>
<p>Menghubungkan mode operasi pengendali dengan arus induktor, konsumsi diam, dan efisiensi pada beban rendah.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus induktor dapat menjadi negatif pada konduksi kontinu paksa.</li><li>Diode emulation mematikan LS saat arus mendekati nol.</li><li>Rugi pensaklaran dan konsumsi pengendali menjadi dominan pada beban kecil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi ialah $\eta=P_o/P_{in}$. Pada beban ringan, rugi tetap seperti konsumsi pengendali dan pengisian gerbang dapat menjadi bagian besar daya keluaran. Dalam konduksi kontinu paksa, arus induktor dapat berbalik dan mengalir dari keluaran menuju masukan. Mode diode emulation mendeteksi arus mendekati nol lalu menonaktifkan MOSFET LS, mencegah arus negatif; akibatnya operasi dapat beralih ke konduksi terputus-putus. Implementasi serta ambang deteksi bergantung pada pengendali. Sumber: Erickson &amp; Maksimović (2020), Bab 5–6; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung efisiensi dari daya masukan dan keluaran terukur, $\eta=V_oI_o/(V_{in}I_{in})$. Ukur pada beberapa tingkat beban dengan kondisi masukan, frekuensi, dan suhu tetap. Catat apakah pengendali memakai diode emulation, burst, atau mode lain; mode hemat daya dapat mengubah riak keluaran dan spektrum gangguan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika pada suatu titik beban $V_o=1{,}8\,\mathrm{V}$, $I_o=0{,}10\,\mathrm{A}$, $V_{in}=5\,\mathrm{V}$, dan $I_{in}=0{,}045\,\mathrm{A}$, maka $P_o=0{,}18\,\mathrm{W}$, $P_{in}=0{,}225\,\mathrm{W}$, dan $\eta=0{,}18/0{,}225=0{,}80=80\%$. Latihan: ulangi pengukuran saat arus beban turun menjadi 20 mA.</p>
<h4>Batas Cakupan</h4>
<p>Efisiensi contoh adalah ilustrasi pengukuran, bukan spesifikasi IC; dinamika kontrol rinci berada di luar bahasan. Inverter AC diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi perbandingan rugi konduksi dan membantu membandingkan buck tersaklar dengan LDO pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap diode emulation selalu meningkatkan efisiensi pada semua beban, atau mengabaikan arus diam dan mode operasi saat pengukuran.</p>
</details>

<details>
<summary><h3>E. Analisis Titik Impas Buck Tersaklar vs Regulator Linear LDO</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan disipasi LDO dan buck untuk menentukan ambang efisiensi yang membuat buck lebih hemat daya.</p>
<h4>Tujuan</h4>
<p>Menghitung rugi LDO dan menetapkan syarat numerik agar buck tersaklar menghasilkan rugi lebih rendah.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi linear berasal terutama dari selisih tegangan dikali arus.</li><li>Rugi buck mencakup seluruh rugi konversi serta konsumsi diam.</li><li>Titik impas perlu ditentukan menurut daya, panas, ukuran, dan biaya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LDO menurunkan tegangan dengan elemen seri; dengan arus diam diabaikan, efisiensinya mendekati $V_o/V_{in}$ dan disipasinya $P_{LDO}\approx(V_{in}-V_o)I_o$. Buck tersaklar memiliki rugi total $P_{buck}=P_{in}-P_o$, termasuk rugi sakelar, induktor, dioda, dan kendali. Untuk membandingkan daya pada masukan dan keluaran yang sama, buck memakai daya lebih rendah jika $P_{buck}\lt P_{LDO}$. Sumber: Erickson &amp; Maksimović (2020), Bab 2–3; Hart (2011), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $P_o=V_oI_o$, estimasikan rugi LDO, lalu ukur atau estimasikan efisiensi buck. Dari $\eta=P_o/(P_o+P_{buck})$, syarat titik impas adalah $\eta\gt P_o/(P_o+P_{LDO})$. Tambahkan arus diam LDO jika signifikan. Selain efisiensi, periksa batas dropout, kebutuhan kapasitor, riak, EMI, respons transien, dan suhu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $5\,\mathrm{V}$ ke $1{,}8\,\mathrm{V}$ dan $2{,}5\,\mathrm{A}$, $P_o=4{,}5\,\mathrm{W}$ dan $P_{LDO}=(5-1{,}8)(2{,}5)=8\,\mathrm{W}$. Titik impas buck ialah $\eta=4{,}5/(4{,}5+8)=0{,}36=36\%$. Buck ber-efisiensi 90% membuang $4{,}5(1/0{,}90-1)=0{,}5\,\mathrm{W}$, lebih kecil dari 8 W. Latihan: hitung ambang efisiensi pada arus 0,5 A.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan arus diam LDO dan rugi termal tambahan, sehingga keputusan akhir memerlukan data komponen. Inverter AC berada di luar cakupan dan diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan ini merangkum rugi konduksi subbab C dan efisiensi beban ringan subbab D dalam keputusan pemilihan topologi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rasio tegangan sebagai efisiensi buck, atau membandingkan rugi tanpa menyamakan tegangan, arus, dan kondisi operasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Prinsip Konverter Boost (Step-Up) dalam Mode CCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja konverter boost ideal dalam mode arus induktor kontinu (CCM), rasio konversi, lintasan arus, serta keterbatasan saat duty cycle tinggi. Pembahasan dibatasi pada konversi DC-DC; inverter AC diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Topologi Boost dan Lintasan Energi pada Tahap Penyimpanan dan Pelepasan</h3></summary>
<p><strong>Brief:</strong> Mengenali komponen utama boost dan lintasan energi pada dua keadaan sakelar.</p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana induktor, sakelar, dioda, dan kapasitor membentuk jalur pemindahan energi dari masukan ke keluaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Susunan induktor seri dengan sumber dan sakelar ke ground.</li><li>Keadaan ON menyimpan energi pada induktor.</li><li>Keadaan OFF mengalirkan energi induktor menuju keluaran melalui dioda.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Topologi boost terdiri atas sumber $V_{in}$, induktor $L$, sakelar terkendali, dioda, kapasitor keluaran, dan beban. Saat sakelar ON, tegangan induktor ideal $v_L=V_{in}$; dioda terblokir karena tegangan simpul sakelar lebih rendah daripada keluaran. Saat sakelar OFF, arus induktor berlanjut melalui dioda, mengisi kapasitor dan memasok beban. Energi tersimpan ialah $E_L=\frac{1}{2}Li_L^2$. CCM berarti arus induktor tidak mencapai nol dalam satu periode. Sumber: Erickson &amp; Maksimović (2020), Bab 2–3; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan keadaan sakelar, lalu gambar lintasan arus konvensional. ON: sumber–induktor–sakelar–ground. OFF: sumber–induktor–dioda–kapasitor/beban–kembali ke sumber. Untuk kondisi ideal, perubahan arus induktor dihitung dari $v_L=L\,di_L/dt$ pada setiap interval.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $V_{in}=9\,\text{V}$, $V_o=24\,\text{V}$, $I_o=0{,}8\,\text{A}$, dan $f_{sw}=120\,\text{kHz}$, beban menerima $P_o=V_oI_o=19{,}2\,\text{W}$. Saat ON, induktor menerima 9 V; saat OFF, idealnya $v_L=9-24=-15\,\text{V}$. Pemeriksaan volt-detik memakai duty hasil bagian B: $0{,}625(9)+0{,}375(-15)=0$. Latihan: gambarkan arah arus untuk kedua interval.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan rugi sakelar, dioda, induktor, dan kapasitor. Tidak membahas inverter AC, yang menjadi cakupan Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Lintasan ini menjadi dasar penurunan rasio konversi dan bentuk gelombang arus pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dioda menghantarkan saat sakelar ON atau bahwa induktor menghentikan arus seketika ketika sakelar berubah keadaan.</p>
</details>

<details>
<summary><h3>B. Penurunan Rasio Konversi M(D) = 1/(1-D)</h3></summary>
<p><strong>Brief:</strong> Menurunkan rasio tegangan boost ideal dari keseimbangan volt-detik induktor pada CCM.</p>
<h4>Tujuan</h4>
<p>Menghubungkan duty cycle dengan tegangan keluaran tanpa menganggap rasio tersebut berlaku tanpa batas pada rangkaian nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi duty cycle dan periode pensaklaran.</li><li>Keseimbangan volt-detik induktor pada keadaan tunak.</li><li>Asumsi ideal yang mendasari fungsi konversi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D=t_{on}/T_s$ adalah fraksi periode sakelar dalam keadaan ON, dengan $T_s=1/f_{sw}$. Pada boost ideal, $v_L=V_{in}$ selama $DT_s$ dan $v_L=V_{in}-V_o$ selama $(1-D)T_s$. Dalam keadaan tunak periodik, perubahan arus induktor bersih per periode nol, sehingga integral tegangan induktor selama satu periode juga nol. Sumber: Erickson &amp; Maksimović (2020), Bab 3; Hart (2011), Bab 6; TI (2014), SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan $D V_{in}+(1-D)(V_{in}-V_o)=0$. Penyederhanaan memberi $V_{in}-(1-D)V_o=0$, sehingga $M(D)=V_o/V_{in}=1/(1-D)$ untuk $0\leq D\lt1$. Hitung duty ideal dengan $D=1-V_{in}/V_o$, kemudian periksa bahwa nilainya berada di antara nol dan satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{in}=9\,\text{V}$ dan $V_o=24\,\text{V}$, $D=1-9/24=15/24=0{,}625$. Verifikasi: $M=1/(1-0{,}625)=1/0{,}375=8/3$, maka $V_o=9(8/3)=24\,\text{V}$ tepat dalam model ideal. Dengan $f_{sw}=120\,\text{kHz}$, $T_s=8{,}333\ldots\,\mu\text{s}$ dan $t_{on}=5{,}2083\ldots\,\mu\text{s}$. Latihan: hitung $t_{off}$ dan substitusikan kembali ke keseimbangan volt-detik.</p>
<h4>Batas Cakupan</h4>
<p>Rasio berlaku untuk komponen ideal, CCM, dan kondisi tunak. Penurunan ini bukan prediksi akurat pada duty tinggi dengan rugi nyata.</p>
<h4>Keterkaitan</h4>
<p>Duty yang diperoleh menentukan interval arus masukan dan dioda yang dibahas pada C dan D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $D=V_o/V_{in}$ atau menyamakan persamaan ideal dengan kemampuan praktis konverter.</p>
</details>

<details>
<summary><h3>C. Hubungan Arus Induktor, Arus Masukan, dan Arus Keluaran</h3></summary>
<p><strong>Brief:</strong> Menautkan arus induktor dengan arus masukan dan keluaran melalui keseimbangan muatan dan daya.</p>
<h4>Tujuan</h4>
<p>Menghitung arus rata-rata utama pada boost CCM dan memahami mengapa arus keluaran lebih kecil daripada arus masukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus induktor merupakan arus masukan pada topologi boost.</li><li>Arus keluaran disalurkan saat sakelar OFF.</li><li>Keseimbangan daya berlaku pada konverter ideal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ menyatakan arus induktor rata-rata, $I_{in}$ arus masukan rata-rata, dan $I_o$ arus beban DC. Karena induktor terletak seri dengan sumber, $I_{in}=I_L$ dalam model ideal. Arus dioda sama dengan arus induktor pada interval OFF dan nol pada interval ON; karena itu rata-ratanya $I_o=(1-D)I_L$ dalam keadaan tunak ideal. Riak arus mengubah bentuk gelombang, bukan hubungan rata-rata tersebut. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; Mohan, Undeland, &amp; Robbins (2003), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari keseimbangan arus di keluaran, $I_o=(1-D)I_L$, sehingga $I_L=I_o/(1-D)$. Verifikasi dengan keseimbangan daya ideal: $V_{in}I_{in}=V_oI_o$. Gunakan hasil bagian B untuk memastikan kedua cara memberikan nilai konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $D=0{,}625$ dan $I_o=0{,}8\,\text{A}$, $I_L=0{,}8/0{,}375=32/15=2{,}1333\ldots\,\text{A}$. Karena $I_{in}=I_L$, daya masukan ideal $9(32/15)=19{,}2\,\text{W}$, sama dengan $24(0{,}8)=19{,}2\,\text{W}$. Latihan: tentukan arus rata-rata dioda dan jelaskan mengapa nilainya bukan $I_L$.</p>
<h4>Batas Cakupan</h4>
<p>Nilai dihitung pada keadaan tunak ideal; arus puncak dan riak memerlukan nilai induktansi yang tidak ditetapkan di sini. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Hubungan rata-rata ini menerangkan beda antara arus masukan kontinu dan arus dioda berpulsa pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus keluaran dengan arus induktor, atau mengabaikan faktor fraksi waktu OFF, yaitu $(1-D)$.</p>
</details>

<details>
<summary><h3>D. Karakteristik Arus Masukan Kontinu dan Arus Dioda Berpulsa</h3></summary>
<p><strong>Brief:</strong> Membandingkan bentuk gelombang arus masukan dan dioda dalam satu periode pensaklaran CCM.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi arus yang tetap mengalir dari sumber dan arus yang hanya mencapai keluaran selama interval OFF.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus masukan mengikuti arus induktor yang tidak terputus pada CCM.</li><li>Arus dioda nol saat sakelar ON.</li><li>Arus dioda mengikuti arus induktor saat sakelar OFF.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus masukan boost sama dengan arus induktor, sehingga bentuknya berupa riak segitiga di sekitar nilai rata-rata dan tetap positif pada CCM. Arus dioda adalah arus keluaran sakelar: bernilai nol selama $DT_s$, lalu bernilai $i_L$ selama $(1-D)T_s$. “Kontinu” pada arus masukan tidak berarti konstan; artinya arus tidak terputus hingga nol. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI (2014), SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk induktansi $L$, kemiringan arus saat ON adalah $di_L/dt=V_{in}/L$; saat OFF, $di_L/dt=(V_{in}-V_o)/L$. Maka $\Delta i_L=V_{in}D/(Lf_{sw})$ pada model ideal. Arus minimum CCM ialah $I_L-\Delta i_L/2$ untuk riak segitiga simetris; syaratnya harus tetap positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $f_{sw}=120\,\text{kHz}$, $D=0{,}625$ dan $V_{in}=9\,\text{V}$, kenaikan arus saat ON ialah $\Delta i_L=9(0{,}625)/(120000L)=46{,}875\,\mu\text{H}/L$, dengan $L$ dalam henry. Arus dioda rata-rata tetap $I_o=0{,}8\,\text{A}$, sedangkan arus puncak tidak dapat ditentukan tanpa $L$. Latihan: pilih nilai $L$, hitung riak, lalu uji apakah arus minimum positif.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mengabaikan parasitik dan transien. Pemilihan filter masukan atau EMC memerlukan spesifikasi lanjutan; inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Bentuk gelombang ini menjadi dasar pemeriksaan CCM dan penentuan rating arus komponen.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut arus masukan konstan, atau menganggap dioda menghantarkan sepanjang periode karena induktor selalu berarus.</p>
</details>

<details>
<summary><h3>E. Keterbatasan Ideal saat D Mendekati 1</h3></summary>
<p><strong>Brief:</strong> Menilai mengapa penguatan matematis tak terbatas saat duty mendekati satu tidak dapat dicapai secara praktis.</p>
<h4>Tujuan</h4>
<p>Menghubungkan batas model ideal dengan arus, rugi, waktu OFF, dan keterbatasan komponen pada rangkaian nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi ideal meningkat tajam saat $1-D$ mengecil.</li><li>Arus masukan dan induktor naik untuk daya keluaran yang sama.</li><li>Rugi serta batas pengendali membatasi duty dan tegangan nyata.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan $M(D)=1/(1-D)$ memiliki limit matematis tak terbatas ketika $D$ mendekati satu. Namun, waktu OFF hanya $(1-D)T_s$; energi harus dipindahkan ke keluaran dalam interval yang makin singkat. Resistansi induktor dan sakelar, jatuh tegangan dioda, batas arus, waktu pensaklaran, serta kebutuhan kendali membuat tegangan keluaran turun dari prediksi ideal. Sumber: Erickson &amp; Maksimović (2020), Bab 3–5; Hart (2011), Bab 7; TI (2014), SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk daya keluaran tetap, perkiraan ideal $I_{in}=P_o/V_{in}$ tidak berubah hanya karena duty, tetapi arus puncak dan rugi konduksi bertambah sesuai riak dan resistansi. Periksa batas dengan menghitung $t_{off}=(1-D)/f_{sw}$, arus induktor puncak, rugi komponen, serta tegangan maksimum sakelar dan dioda dari lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk nilai bab ini, $D=0{,}625$ memberi $t_{off}=0{,}375/120\,\text{kHz}=3{,}125\,\mu\text{s}$. Jika secara ideal duty dinaikkan ke $0{,}9$, penguatan menjadi $10$ dan waktu OFF hanya $0{,}8333\ldots\,\mu\text{s}$; keluaran ideal dari 9 V menjadi 90 V, bukan jaminan rangkaian nyata mampu mencapainya. Latihan: identifikasi tiga rating komponen yang harus diperiksa sebelum menaikkan duty.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan model ideal, bukan rancangan atau rekomendasi operasi. Batas perangkat harus diverifikasi pada datasheet; konversi DC-AC tetap di luar cakupan dan dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membatasi penerapan rumus B dan menegaskan perlunya memeriksa arus pada C serta bentuk gelombang pada D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap duty mendekati satu sebagai cara tanpa biaya untuk memperoleh tegangan berapa pun, atau mengabaikan interval pelepasan dan rating komponen.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Riak Arus, Riak Tegangan, dan Dampak Elemen Parasitik pada Boost</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas riak dan pemilihan komponen pada konverter boost DC dalam kondisi kerja tunak; pembahasan inverter AC diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Riak Arus Induktor dan Arus Puncak Sakelar Boost</h3></summary>
<p><strong>Brief:</strong> Menghitung riak induktor dan arus puncak sakelar sebagai dasar pemeriksaan operasi serta rating komponen.</p>
<h4>Tujuan</h4>
<p>Menentukan riak arus induktor puncak-ke-puncak dan memperkirakan arus puncak sakelar pada boost CCM ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan tegangan induktor, duty cycle, induktansi, dan frekuensi.</li><li>Arus rata-rata masukan sebagai pendekatan arus rata-rata induktor.</li><li>Pemeriksaan bahwa lembah arus tetap positif untuk CCM.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta I_L$ ialah riak puncak-ke-puncak induktor, $D$ duty cycle, $f_{sw}$ frekuensi sakelar, dan $I_{L,\mathrm{avg}}$ arus rata-rata induktor. Pada boost ideal CCM, $I_{L,\mathrm{avg}}\approx I_{in}=V_oI_o/V_{in}$ dan arus puncak sakelar mendekati $I_{L,\mathrm{avg}}+\Delta I_L/2$. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI SLVA372C (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $D=1-V_{in}/V_o$ untuk kondisi ideal, lalu hitung $\Delta I_L=V_{in}D/(Lf_{sw})$. Selanjutnya hitung $I_{L,\mathrm{pk}}\approx I_{L,\mathrm{avg}}+\Delta I_L/2$ dan $I_{L,\mathrm{val}}=I_{L,\mathrm{avg}}-\Delta I_L/2$. Jika lembah tidak positif, asumsi CCM tidak berlaku. Arus sakelar juga dipengaruhi bentuk gelombang, rugi, dan transien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=12$ V, $V_o=36$ V, $I_o=0{,}5$ A, $L=68$ µH, dan $f_{sw}=250$ kHz. Maka $D=2/3$, $I_{L,\mathrm{avg}}=36(0{,}5)/12=1{,}5$ A, dan $\Delta I_L=12(2/3)/(68\times10^{-6}\cdot250\times10^3)=0{,}4706$ A. Jadi $I_{L,\mathrm{pk}}\approx1{,}7353$ A dan lembahnya $1{,}2647$ A, positif sehingga konsisten dengan CCM. Latihan: hitung ulang pada frekuensi 200 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini memakai model ideal dan arus riak segitiga; rugi sakelar, toleransi induktor, serta respons transien perlu diperiksa terpisah. Inverter AC tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Nilai puncak menjadi masukan untuk memilih sakelar dan induktor; riak yang sama memengaruhi arus kapasitor pada subbab B dan F.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus keluaran sebagai arus induktor, menghilangkan faktor setengah saat mencari puncak, atau menerapkan rumus CCM tanpa memeriksa arus lembah.</p>
</details>

<details>
<summary><h3>B. Riak Tegangan Keluaran Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menaksir riak tegangan boost akibat pengosongan kapasitor selama sakelar menghantar.</p>
<h4>Tujuan</h4>
<p>Menghubungkan arus beban, duty cycle, kapasitansi, dan frekuensi dengan riak keluaran ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapasitor menyuplai beban selama interval ON.</li><li>Rumus ideal mengabaikan ESR dan arus bocor.</li><li>Nilai hitung perlu dibandingkan dengan batas riak rancangan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta V_o$ ialah riak keluaran puncak-ke-puncak, $C$ kapasitansi keluaran, dan $I_o$ arus beban. Dengan asumsi arus beban hampir konstan dan CCM, pendekatan riak ideal ialah $\Delta V_o=I_oD/(Cf_{sw})$. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI SLVA372C (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan $D$, tetapkan riak maksimum yang diizinkan, lalu susun ulang menjadi $C\ge I_oD/(f_{sw}\Delta V_o)$. Rumus menganggap kapasitor menerima muatan $I_oD/f_{sw}$ pada interval ON. Periksa pula tegangan kerja, arus riak, toleransi, dan perubahan kapasitansi akibat bias DC; hasil ideal bukan jaminan nilai terukur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk data bab dan kapasitor keluaran $C=100$ µF, $\Delta V_o=0{,}5(2/3)/(100\times10^{-6}\cdot250\times10^3)=0{,}01333$ V, atau 13,33 mV p-p ideal. Verifikasi: $Cf_{sw}=25$, sehingga pembilang $I_oD=1/3$ dan $(1/3)/25=0{,}01333$ V. Latihan: tentukan kapasitansi minimum untuk batas riak ideal 50 mV p-p dengan data yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model tidak memasukkan ESR, ESL, parasitik tata letak, atau perubahan beban. Inverter AC berada di luar cakupan dan dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menambahkan komponen riak akibat ESR, sedangkan subbab F membedakan tugas kapasitor keluaran dari kapasitor masukan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi dalam kHz tanpa konversi, menafsirkan nilai sebagai amplitudo satu sisi, atau menganggap rumus ideal mencakup lonjakan akibat ESR.</p>
</details>

<details>
<summary><h3>C. Dampak ESR Kapasitor terhadap Lonjakan Riak Keluaran</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana resistansi seri ekuivalen menambah komponen riak dan lonjakan tegangan keluaran.</p>
<h4>Tujuan</h4>
<p>Memperkirakan kontribusi ESR dan membedakannya dari riak pengisian kapasitif.</p>
<h4>Poin bahasan</h4>
<ul><li>ESR mengubah perubahan arus kapasitor menjadi perubahan tegangan.</li><li>Riak total bergantung pada bentuk gelombang serta hubungan fase komponen.</li><li>Arus riak dan pemanasan kapasitor perlu dinilai bersama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\mathrm{ESR}}$ ialah resistansi seri ekuivalen kapasitor. Komponen tegangan resistif sesaat dapat ditaksir dengan $\Delta v_{\mathrm{ESR}}\approx R_{\mathrm{ESR}}\Delta i_C$, dengan $\Delta i_C$ perubahan arus kapasitor pada tepi pensakelaran. Puncak-ke-puncak total tidak selalu sama dengan jumlah aritmetis kedua riak. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI SLVA372C (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan arus kapasitor sebagai selisih arus dioda dan arus beban. Pada CCM, saat sakelar ON, dioda terblokir dan kapasitor menyuplai beban; saat OFF, arus induktor mengalir ke keluaran. Hitung atau ukur perubahan $i_C$, kalikan dengan ESR pada frekuensi kerja, lalu gabungkan dengan riak kapasitif berdasarkan bentuk gelombang. Untuk lonjakan cepat, periksa juga ESL dan induktansi jalur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ambil ESR kapasitor keluaran $0{,}12$ Ω. Saat tepi ON, perubahan arus kapasitor dari sekitar $I_{L,\mathrm{val}}-I_o=1{,}2647-0{,}5=0{,}7647$ A menuju $-0{,}5$ A adalah $1{,}2647$ A. Perkiraan langkah ESR ialah $0{,}12(1{,}2647)=0{,}152$ V. Nilai ini jauh di atas riak ideal 13,33 mV pada contoh B; pengukuran dan model parasitik diperlukan untuk nilai total. Latihan: ulangi untuk ESR 40 mΩ.</p>
<h4>Batas Cakupan</h4>
<p>Angka contoh memakai pendekatan arus tepi dan bukan prediksi lengkap respons frekuensi tinggi. Inverter AC tidak termasuk bab ini.</p>
<h4>Keterkaitan</h4>
<p>ESR mengaitkan pemilihan kapasitor dengan bentuk gelombang arus pada A dan fungsi kapasitor keluaran pada F.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan ESR dengan arus beban tanpa meninjau arus kapasitor, atau menjumlahkan riak ESR dan kapasitif tanpa mempertimbangkan waktu serta bentuk gelombangnya.</p>
</details>

<details>
<summary><h3>D. Pengaruh Resistansi Induktor terhadap Penguatan Maksimum Nyata</h3></summary>
<p><strong>Brief:</strong> Menilai penurunan penguatan boost ketika resistansi belitan induktor menyebabkan rugi konduksi.</p>
<h4>Tujuan</h4>
<p>Menghubungkan DCR dengan penguatan aktual dan menunjukkan batas model sederhana terhadap arus beban.</p>
<h4>Poin bahasan</h4>
<ul><li>DCR menghasilkan jatuh tegangan dan rugi $I^2R$.</li><li>Penguatan ideal tidak dapat dipakai sebagai penguatan nyata tanpa syarat.</li><li>Rugi sakelar dan dioda menambah penurunan di luar DCR.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_L$ atau DCR ialah resistansi DC belitan induktor. Untuk model CCM ideal kecuali DCR, keseimbangan volt-detik memberi $V_o/V_{in}\approx(1-D)/(1-D)^2$ hanya jika arus dan rugi dimodelkan konsisten; pada beban resistif, bentuk sederhana yang lazim ialah $M\approx(1-D)/(1-D)^2$ setelah memasukkan rasio resistansi yang sesuai. Karena itu, gunakan neraca rangkaian, bukan koreksi tunggal universal. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperlihatkan efek DCR pada pendekatan arus hampir konstan, gunakan $V_{in}\approx(1-D)V_o+DCR\,I_L$. Maka $V_o/V_{in}\approx[1-DCR\,I_L/V_{in}]/(1-D)$. Ini bukan model lengkap: $I_L$ bergantung pada beban dan penguatan, sehingga evaluasi harus iteratif atau memakai model rugi yang lebih lengkap. Daya DCR ialah $I_{L,\mathrm{rms}}^2R_L$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gunakan $D=2/3$, $R_L=0{,}15$ Ω, dan pendekatan $I_L=1{,}5$ A. Jatuh DCR ialah $0{,}225$ V; hasil pendekatan tegangan keluaran pada duty tetap ialah $V_o\approx(12-0{,}225)/(1/3)=35{,}325$ V, dibanding 36 V ideal. Verifikasi: $12=0{,}225+(1/3)(35{,}325)$. Ini taksiran, bukan penguatan maksimum universal. Latihan: hitung rugi DCR dengan arus RMS yang memasukkan riak dari A.</p>
<h4>Batas Cakupan</h4>
<p>Model mengisolasi DCR dan menganggap arus hampir konstan; batas nyata turut ditentukan oleh komponen lain dan kendali. Tidak membahas inverter AC.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberi arus induktor untuk estimasi rugi, sedangkan E membahas rating sakelar terhadap tegangan dan arus.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rumus koreksi sederhana sebagai penguatan maksimum universal, atau menghitung rugi DCR memakai arus keluaran alih-alih arus induktor.</p>
</details>

<details>
<summary><h3>E. Tegangan Balik Dioda dan Pemilihan Rating MOSFET</h3></summary>
<p><strong>Brief:</strong> Menetapkan tegangan blokir dasar dan margin pemilihan dioda serta MOSFET pada boost.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tegangan ideal yang harus ditahan komponen dan faktor praktis dalam menentukan rating.</p>
<h4>Poin bahasan</h4>
<ul><li>Dioda boost menahan tegangan keluaran saat sakelar ON.</li><li>MOSFET OFF menahan tegangan keluaran pada topologi non-isolasi.</li><li>Lonjakan parasitik dan derating menentukan margin desain.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{RRM}}$ ialah rating tegangan balik berulang dioda; $V_{\mathrm{DS}}$ ialah tegangan drain-source MOSFET. Dalam boost ideal, tegangan blokir dasar keduanya mendekati $V_o$, tetapi transien akibat induktansi parasitik dapat menaikkan tegangan sesaat. Pemilihan juga mensyaratkan pemeriksaan arus, suhu, dan kondisi operasi. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; Rashid (2014), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari $V_{\mathrm{block,ideal}}\approx V_o$, lalu tambahkan margin sesuai lonjakan hasil pengukuran atau simulasi tervalidasi dan derating desain. Pilih rating maksimum absolut di atas tegangan puncak yang diperkirakan, bukan tepat sama dengan tegangan nominal keluaran. Periksa pula arus puncak sakelar dari A, rugi konduksi, rugi switching, suhu sambungan, dan tata letak komutasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_o=36$ V, tegangan blokir ideal dioda dan MOSFET sekitar 36 V. Jika hasil pengukuran menunjukkan overshoot hingga 48 V, rating yang dipilih harus melebihi 48 V dengan margin derating yang sesuai; angka rating akhir tidak dapat ditetapkan tanpa data transien, suhu, dan komponen. Latihan: tentukan pengujian yang diperlukan sebelum memilih kelas rating dari datasheet.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan nomor komponen dan tidak menggantikan evaluasi SOA maupun datasheet. Proteksi dan inverter AC berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Rating tegangan berkaitan dengan riak dan lonjakan pada C, sementara arus puncak dari A membantu pemeriksaan rating arus.</p>
<h4>Kesalahan umum</h4>
<p>Memilih rating tepat sebesar $V_o$, mengabaikan overshoot tata letak, atau menyamakan rating tegangan dengan kemampuan menahan lonjakan berulang.</p>
</details>

<details>
<summary><h3>F. Perbandingan Kapasitor Input dan Output pada Konverter Boost</h3></summary>
<p><strong>Brief:</strong> Membandingkan fungsi, arus riak, dan pertimbangan pemilihan kapasitor pada sisi masukan serta keluaran boost.</p>
<h4>Tujuan</h4>
<p>Menentukan peran masing-masing kapasitor dan menghindari pemilihan berdasarkan kapasitansi saja.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapasitor input meredam riak yang tampak pada sumber dan jalur masukan.</li><li>Kapasitor output menyuplai beban selama interval ON.</li><li>Arus RMS, ESR, tegangan, dan tata letak sama-sama perlu diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_{in}$ ialah kapasitor masukan dan $C_o$ kapasitor keluaran. Arus induktor boost CCM kontinu secara ideal, tetapi sakelar menarik arus berdenyut dari masukan; kapasitor input lokal menutup komponen AC tersebut. Kapasitor output menerima arus dioda saat sakelar OFF dan menyuplai beban saat ON. Sumber: Erickson &amp; Maksimović (2020), Bab 3–4; TI SLVA372C (2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk keluaran, gunakan taksiran $\Delta V_o\approx I_oD/(C_of_{sw})$ sebelum memasukkan ESR. Untuk input, tentukan riak yang diizinkan pada impedansi sumber dan hitung arus RMS kapasitor dari gelombang rangkaian; nilainya bergantung topologi, duty, dan impedansi sumber. Pilih komponen berdasarkan arus riak RMS, ESR, tegangan kerja, suhu, umur, serta penempatan dekat loop arus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan data bab dan $C_o=100$ µF, riak kapasitif ideal keluaran adalah 13,33 mV p-p seperti pada B. Misalkan $C_{in}=47$ µF; nilai ini sendiri tidak cukup untuk menghitung riak input tanpa impedansi sumber dan bentuk arus kapasitor. Verifikasi desain dengan arus RMS serta pengukuran riak pada terminal konverter. Latihan: bandingkan dua nilai $C_{in}$ memakai impedansi sumber yang ditetapkan dalam soal.</p>
<h4>Batas Cakupan</h4>
<p>Tanpa spesifikasi sumber, tata letak, dan batas riak, contoh input tidak mengklaim nilai riak numerik. Inverter AC dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Kapasitor keluaran terkait langsung dengan B dan C; kapasitor input membantu mengendalikan gangguan yang berasal dari pensakelaran pada A.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus riak kedua kapasitor, memilih hanya berdasarkan µF, atau mengabaikan arus RMS, ESR, dan jalur sambungan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Konverter Boost dalam Mode DCM dan Keterbatasan Duty Cycle</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konverter boost ideal dan batas praktisnya dalam operasi DCM serta kondisi beban terputus. Pembahasan dibatasi pada konversi DC-DC; inverter AC berada di luar cakupan dan diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Keadaan Arus Induktor Nol dan Interval D3 pada Boost</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguraikan tiga interval switching boost DCM dan keadaan arus induktor nol.</p>
<h4>Tujuan</h4>
<p>Memetakan aliran energi selama satu periode dan membedakan DCM dari CCM melalui bentuk arus induktor.</p>
<h4>Poin bahasan</h4>
<ul><li>Interval D1: sakelar hidup, dioda mati, arus induktor meningkat.</li><li>Interval D2: sakelar mati, dioda menghantar, energi induktor mengalir ke keluaran.</li><li>Interval D3: arus induktor nol; sakelar dan dioda tidak menghantarkan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D_1=D$ ialah fraksi periode sakelar hidup; $D_2$ ialah fraksi saat dioda menghantar; $D_3=1-D_1-D_2$. Pada DCM, arus induktor kembali ke nol sebelum periode berakhir. Untuk konverter ideal, $D_2=D V_{in}/(V_o-V_{in})$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 3; Hart (2011), Power Electronics, Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama D1, kemiringan arus ialah $V_{in}/L$; puncaknya $I_{pk}=V_{in}D/(Lf_{sw})$. Selama D2, kemiringannya $(V_{in}-V_o)/L$. Tentukan $D_3=1-D-D_2$; DCM mensyaratkan $D_3\gt0$. Contoh: $V_{in}=3{,}7$ V, $V_o=12$ V, $D=0{,}60$ memberi $D_2=0{,}60(3{,}7/8{,}3)=0{,}26747$ dan $D_3=0{,}13253$. Latihan: hitung $D_2$ dan $D_3$ untuk $D=0{,}65$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $L=8{,}2\,\mu$H dan $f_{sw}=400$ kHz, $I_{pk}=3{,}7(0{,}60)/(8{,}2\,\mu\text{H}\cdot400\,\text{kHz})=0{,}67683$ A. Karena $D_3$ positif, arus mencapai nol sebelum siklus berikutnya. Latihan: sketsakan arus induktor untuk ketiga interval.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan jatuh tegangan dioda, resistansi sakelar, rugi inti, serta waktu transisi. Tidak membahas inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Nilai $D_2$ dan $D_3$ menjadi dasar penurunan rasio konversi DCM pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dioda menghantar sepanjang seluruh waktu sakelar mati; pada DCM, interval D3 justru memiliki arus induktor nol.</p>
</details>

<details>
<summary><h3>B. Penurunan Rasio Tegangan Boost DCM $M(D,K)$</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan rasio tegangan DCM dengan memasukkan beban, induktansi, frekuensi, dan duty cycle.</p>
<h4>Tujuan</h4>
<p>Menghubungkan tegangan keluaran DCM dengan parameter rangkaian dan membedakan hubungan tersebut dari rasio CCM.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus puncak ditentukan oleh kenaikan arus selama D1.</li><li>Arus keluaran rata-rata berasal dari luas segitiga arus dioda.</li><li>Rasio DCM bergantung pada $D$ dan parameter beban ternormalisasi $K$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$M=V_o/V_{in}$ dan $K=2Lf_{sw}/R$. Untuk boost ideal DCM, $D_2=D/(M-1)$; arus keluaran rata-rata ialah $I_o=I_{pk}D_2/2$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3 dan 4; Texas Instruments (2014), Basic Calculation of a Boost Converter's Power Stage, SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusi $I_{pk}=V_{in}D/(Lf_{sw})$ dan $I_o=V_o/R$ menghasilkan $M(M-1)=D^2/K$, sehingga $M(D,K)=[1+\sqrt{1+4D^2/K}]/2$. Contoh: $V_{in}=3{,}7$ V, $R=120\,\Omega$, $f_{sw}=400$ kHz, $L=8{,}2\,\mu$H, dan $D=0{,}60$ memberi $K=0{,}0546667$ serta $M=2{,}862$ (pembulatan), jadi $V_o\approx10{,}59$ V. Latihan: hitung $M$ untuk $D=0{,}65$ dengan nilai komponen sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: nilai tak dibulatkan mengikuti $M=[1+\sqrt{1+4(0{,}60)^2/0{,}0546667}]/2$; substitusi memberi $M\approx2{,}862$ dan $V_o\approx3{,}7(2{,}862)=10{,}59$ V. Latihan: periksa apakah hasil memenuhi $D+D_2\lt1$.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan menganggap beban resistif dan komponen ideal pada keadaan tunak. Pengendali nyata dapat membatasi duty cycle dan arus. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Persamaan ini digunakan untuk menguji kondisi DCM dan menilai perubahan tegangan saat beban berubah.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $M=1/(1-D)$ untuk DCM; hubungan itu berlaku pada boost ideal CCM, bukan pada DCM berbeban.</p>
</details>

<details>
<summary><h3>C. Nilai Induktansi Kritis $L_{crit}$ pada Konverter Boost</h3></summary>
<p><strong>Brief:</strong> Subbab ini menentukan batas induktansi yang memisahkan operasi CCM dan DCM pada titik kerja tertentu.</p>
<h4>Tujuan</h4>
<p>Menghitung induktansi kritis dari tegangan, beban, frekuensi switching, dan duty cycle.</p>
<h4>Poin bahasan</h4>
<ul><li>Di batas konduksi, arus lembah induktor tepat nol.</li><li>Arus rata-rata induktor sama dengan arus masukan pada boost ideal.</li><li>Induktansi di bawah batas cenderung menghasilkan DCM pada titik kerja yang ditetapkan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L_{crit}$ ialah induktansi pada batas antara CCM dan DCM; $D$ ialah duty cycle, $R$ beban, dan $f_{sw}$ frekuensi switching. Dengan boost ideal CCM, $V_o/V_{in}=1/(1-D)$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3 dan 5; Hart (2011), Power Electronics, Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $L_{crit}=D(1-D)^2R/(2f_{sw})$. Untuk $V_{in}=3{,}7$ V dan $V_o=12$ V, $D=1-V_{in}/V_o=83/120=0{,}691667$. Dengan $R=120\,\Omega$ dan $f_{sw}=400$ kHz, $L_{crit}=0{,}691667(37/120)^2(120)/(800000)=9{,}86\,\mu$H. Latihan: hitung ulang jika $R=100\,\Omega$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: induktor $8{,}2\,\mu$H lebih kecil dari $9{,}86\,\mu$H, sehingga pada titik kerja ideal $3{,}7$ V ke $12$ V dan $120\,\Omega$, operasi berada di sisi DCM. Induktor $12\,\mu$H berada di sisi CCM. Latihan: tentukan arus lembah untuk induktor $12\,\mu$H memakai riak segitiga ideal.</p>
<h4>Batas Cakupan</h4>
<p>Hasil adalah batas ideal untuk titik kerja tetap; toleransi induktor, rugi, variasi beban, serta kendali dapat menggeser batas praktis. Tidak mencakup inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>$L_{crit}$ membantu memilih induktor dan memeriksa asumsi DCM yang digunakan pada persamaan Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu nilai $L_{crit}$ berlaku untuk semua beban dan tegangan; batas berubah bersama $D$, $R$, dan $f_{sw}$.</p>
</details>

<details>
<summary><h3>D. Risiko Tegangan Lebih pada Beban Terputus (Open-Load)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan mengapa keluaran boost dapat meningkat saat beban terputus dan bagaimana membatasi risikonya.</p>
<h4>Tujuan</h4>
<p>Mengenali jalur energi yang tetap mengisi kapasitor keluaran dan menentukan langkah proteksi yang relevan.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus induktor dapat terus mengalir melalui dioda ke kapasitor setelah beban terputus.</li><li>Energi induktor dan siklus switching dapat menaikkan tegangan keluaran.</li><li>Proteksi memerlukan kendali, pembatas tegangan, atau jalur pelepasan energi yang sesuai.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Open-load berarti beban keluaran terputus atau arus bebannya mendekati nol. $C_o$ ialah kapasitor keluaran dan $V_o$ tegangan keluaran. Pada boost, dioda menyediakan jalur dari induktor menuju keluaran saat sakelar mati. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 8; Texas Instruments (2014), Basic Calculation of a Boost Converter's Power Stage, SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Energi kapasitor ialah $E_C=C_oV_o^2/2$. Jika energi induktor $E_L=LI^2/2$ seluruhnya berpindah ke kapasitor, pendekatan batas energi memberi $V_{akhir}=\sqrt{V_{awal}^2+LI^2/C_o}$. Contoh: $L=8{,}2\,\mu$H, $I=0{,}67683$ A, $C_o=100\,\mu$F, dan $V_{awal}=12$ V menghasilkan $V_{akhir}\approx12{,}019$ V. Latihan: hitung hasil untuk $C_o=47\,\mu$F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: energi induktor yang tersimpan ialah $0{,}5(8{,}2\,\mu\text{H})(0{,}67683)^2\approx1{,}879\,\mu$J; pendekatan transfer energi menghasilkan kenaikan kecil tersebut, tetapi energi tambahan dari switching berulang dapat memperbesar tegangan. Latihan: jelaskan bagaimana penghentian switching mengubah aliran energi.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan energi mengabaikan rugi dan dinamika kendali, sehingga bukan jaminan tegangan maksimum. Verifikasi ambang komponen dan proteksi pada rancangan nyata. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Risiko ini meningkat saat beban yang biasanya menyerap energi hilang; Subbab E membahas pemilihan mode untuk beban ringan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap open-load membuat keluaran langsung aman atau nol arus; kapasitor tetap menyimpan energi dan jalur dioda tetap ada.</p>
</details>

<details>
<summary><h3>E. Perbandingan Operasi Boost DCM vs CCM untuk Penggerak LED dan Sensor</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan karakteristik DCM dan CCM pada beban LED serta sensor berdaya rendah.</p>
<h4>Tujuan</h4>
<p>Memilih mode operasi dengan mempertimbangkan arus riak, respons beban, rugi switching, dan kebutuhan kestabilan keluaran.</p>
<h4>Poin bahasan</h4>
<ul><li>DCM memberi arus induktor nol tiap siklus, tetapi puncak arus dapat tinggi.</li><li>CCM cenderung memiliki riak relatif lebih kecil pada daya dan komponen sebanding.</li><li>LED memerlukan kendali arus; sensor sering menuntut keluaran stabil pada beban ringan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CCM berarti arus induktor tidak mencapai nol selama siklus; DCM mencakup interval arus nol. Untuk LED, besaran kendali utama ialah arus LED, sedangkan sensor dapat dinilai dari tegangan catu dan riak yang diizinkan. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 6 dan 7; Rashid (2014), Power Electronics: Devices, Circuits, and Applications, Edisi ke-4, Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada contoh $V_{in}=3{,}7$ V, $V_o=12$ V, $R=120\,\Omega$, $f_{sw}=400$ kHz, daya keluaran resistif ideal ialah $P_o=V_o^2/R=1{,}2$ W dan arus keluaran $I_o=12/120=0{,}1$ A. Duty ideal CCM $D=1-3{,}7/12=0{,}691667$. Bandingkan induktor dengan $L_{crit}=9{,}86\,\mu$H: $8{,}2\,\mu$H cenderung DCM dan $12\,\mu$H cenderung CCM pada titik ini. Latihan: tentukan mode untuk $L=10\,\mu$H.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: penggerak LED sebaiknya mengatur arus, bukan mengandalkan resistor $120\,\Omega$ sebagai model LED; pada DCM, arus puncak lebih tinggi dapat menambah riak cahaya jika kendali kurang memadai. Sensor dapat memakai DCM saat beban ringan, tetapi periksa riak $V_o$ dan respons transien. Latihan: sebutkan dua ukuran yang perlu diperiksa sebelum memilih mode.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan bersifat konseptual dan tidak memilih IC tertentu atau menjamin kompatibilitas LED maupun sensor. Inverter AC Buku 21 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Gunakan $L_{crit}$ dari Subbab C dan batas open-load Subbab D sebagai pemeriksaan sebelum menetapkan mode kerja.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tegangan keluaran stabil dengan arus LED stabil; keduanya memerlukan sasaran kendali dan pengukuran yang berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Prinsip Konverter Buck-Boost (Pembalik Polaritas) dalam Mode CCM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konverter buck-boost inverting ideal dalam mode arus induktor kontinu (CCM), mencakup polaritas, rasio konversi, dan arus pada komponen. Rugi-rugi serta rancangan kendali dibahas hanya sejauh diperlukan; inverter AC berada di luar cakupan dan diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Topologi Buck-Boost Inverting dan Arah Referensi Tanah</h3></summary>
<p><strong>Brief:</strong> Mengenali susunan komponen dan menetapkan referensi tegangan serta arus secara konsisten.</p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa keluaran topologi ini berpolaritas terbalik terhadap masukan, tanpa mengubah titik referensi tanah.</p>
<h4>Poin bahasan</h4>
<ul><li>Induktor berada di antara masukan dan simpul sakelar.</li><li>Sakelar menghubungkan simpul tersebut ke tanah; dioda menghubungkannya ke keluaran.</li><li>Kapasitor keluaran dipasang dengan terminal positif di tanah untuk membentuk tegangan negatif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{in}}$ diukur dari tanah ke terminal masukan positif; $V_o$ diukur dari tanah ke terminal keluaran, sehingga $V_o\lt0$. Arus induktor $i_L$ positif dari masukan menuju simpul sakelar. Arus keluaran $I_o$ dinyatakan sebagai besar arus beban yang ditarik dari terminal negatif menuju tanah. Tanah adalah titik referensi bersama, bukan terminal negatif keluaran. Konvensi ini sesuai analisis topologi buck-boost pada Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3 dan 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambar rangkaian dengan satu simbol tanah bersama, lalu beri tanda polaritas $V_o$ langsung pada terminal keluaran. Periksa jalur arus pada kedua keadaan sakelar sebelum menuliskan persamaan. Besaran keluaran yang dipakai sebagai magnitudo ialah $|V_o|$; tanda negatif tetap dipertahankan pada rasio tegangan bertanda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $V_{\mathrm{in}}=12\,\mathrm{V}$ dan $V_o=-15\,\mathrm{V}$, keluaran berada 15 V di bawah tanah, sedangkan masukan tetap 12 V di atas tanah; nilai bertanda keluaran adalah $-15\,\mathrm{V}$. Latihan: gambarkan dua jalur arus untuk keadaan sakelar ON dan OFF, lalu tandai polaritas kapasitor.</p>
<h4>Batas Cakupan</h4>
<p>Topologi yang dibahas merupakan konverter DC-DC nonisolasi. Pembalikan polaritas ini bukan konversi DC ke AC; inverter AC dibahas dalam Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Konvensi tanda pada bagian ini digunakan dalam keseimbangan volt-detik di subbab B dan hubungan arus di subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut keluaran sebagai positif hanya karena magnitudonya positif, atau menganggap tanah sebagai terminal keluaran negatif. Keduanya mengaburkan tanda rasio konversi.</p>
</details>

<details>
<summary><h3>B. Keseimbangan Volt-Detik dan Rasio Konversi</h3></summary>
<p><strong>Brief:</strong> Menurunkan rasio konversi ideal CCM dari perubahan arus induktor selama satu periode.</p>
<h4>Tujuan</h4>
<p>Menghubungkan duty cycle dengan tegangan keluaran bertanda melalui keseimbangan volt-detik induktor.</p>
<h4>Poin bahasan</h4>
<ul><li>Periode pensakelaran terdiri atas interval ON dan OFF.</li><li>Dalam keadaan tunak, perubahan bersih arus induktor per periode sama dengan nol.</li><li>Rasio ideal buck-boost inverting bernilai negatif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D=t_{\mathrm{on}}/T_s$ ialah duty cycle, dengan $T_s=1/f_{\mathrm{sw}}$. Selama ON, tegangan induktor $v_L=V_{\mathrm{in}}$; selama OFF, $v_L=V_o$ dengan $V_o\lt0$. Asumsi ideal mengabaikan jatuh tegangan sakelar dan dioda, serta riak kecil tidak mengubah nilai rata-rata. Dasar analisis keadaan tunak dirujuk pada Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3 dan 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keseimbangan volt-detik memberi $D V_{\mathrm{in}}+(1-D)V_o=0$. Maka $M(D)=V_o/V_{\mathrm{in}}=-D/(1-D)$. Untuk magnitudo, $|V_o|/V_{\mathrm{in}}=D/(1-D)$. Selesaikan persamaan bertanda terlebih dahulu agar polaritas keluaran tidak hilang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{\mathrm{in}}=12\,\mathrm{V}$ dan $V_o=-15\,\mathrm{V}$ menghasilkan $D=|V_o|/(V_{\mathrm{in}}+|V_o|)=15/27=5/9$. Pemeriksaan: $-(5/9)/(4/9)=-5/4$, sehingga $V_o=(-5/4)(12)=-15\,\mathrm{V}$, tepat. Latihan: hitung $V_o$ saat $D=0{,}4$ dan $V_{\mathrm{in}}=12\,\mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan berlaku untuk model ideal dalam CCM keadaan tunak. Rugi konduksi, waktu transisi, dan batas arus belum dimodelkan; inverter AC tidak dibahas dan menjadi materi Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Nilai $D$ dari persamaan ini menentukan klasifikasi step-down atau step-up pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus tanda negatif saat menghitung $M(D)$, lalu menyimpulkan topologi menghasilkan keluaran sepolaritas masukan. Magnitudo dan nilai bertanda harus dibedakan.</p>
</details>

<details>
<summary><h3>C. Daerah Kerja Step-Down dan Step-Up</h3></summary>
<p><strong>Brief:</strong> Menentukan apakah magnitudo keluaran lebih kecil atau lebih besar daripada masukan berdasarkan duty cycle.</p>
<h4>Tujuan</h4>
<p>Menggunakan ambang duty cycle untuk membedakan operasi step-down dan step-up pada topologi inverting.</p>
<h4>Poin bahasan</h4>
<ul><li>Perbandingan dilakukan pada magnitudo tegangan, bukan tanda polaritas.</li><li>Ambang ideal terjadi saat duty cycle sama dengan setengah.</li><li>Mode CCM tidak mengubah bentuk rasio konversi ideal, tetapi menuntut arus induktor tidak jatuh ke nol.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Step-down berarti $|V_o|\lt V_{\mathrm{in}}$, sedangkan step-up berarti $|V_o|\gt V_{\mathrm{in}}$. Dari $|V_o|/V_{\mathrm{in}}=D/(1-D)$, batas kesamaan terjadi pada $D=0{,}5$. Istilah ini mengacu pada magnitudo keluaran; polaritasnya tetap negatif terhadap tanah. Rujukan analisis konverter buck-boost: Hart (2011), Power Electronics, Bab 6; Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $D\lt0{,}5$, maka $D/(1-D)\lt1$ dan operasi merupakan step-down. Jika $D\gt0{,}5$, rasionya lebih dari satu dan operasi merupakan step-up. Pada $D=0{,}5$, magnitudo keluaran sama dengan masukan. Pastikan perbandingan memakai $|V_o|$, bukan $V_o$ bertanda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{\mathrm{in}}=12\,\mathrm{V}$, $V_o=-15\,\mathrm{V}$ dan $D=5/9$, berlaku $5/9\gt1/2$; karena itu operasi step-up. Verifikasi rasio magnitudo $15/12=1{,}25$. Latihan: klasifikasikan operasi saat $D=0{,}4$, lalu hitung magnitudo rasio konversinya.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini memakai model ideal keadaan tunak. Kemampuan mencapai tegangan tertentu pada rangkaian nyata dibatasi rating komponen dan rugi-rugi. Konversi DC-AC bukan cakupan bab ini dan diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Duty cycle yang menentukan daerah kerja juga membagi waktu konduksi sakelar dan dioda, sehingga memengaruhi arus rata-rata masing-masing.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap konverter buck-boost selalu menaikkan tegangan. Topologi dapat menurunkan atau menaikkan magnitudo, bergantung pada apakah $D$ di bawah atau di atas 0,5.</p>
</details>

<details>
<summary><h3>D. Hubungan Arus Induktor, Sakelar, dan Dioda</h3></summary>
<p><strong>Brief:</strong> Menurunkan arus rata-rata komponen dari interval konduksi dalam satu periode pensakelaran.</p>
<h4>Tujuan</h4>
<p>Mengaitkan arus beban dengan arus induktor serta arus sakelar dan dioda dalam CCM.</p>
<h4>Poin bahasan</h4>
<ul><li>Sakelar menghantarkan arus induktor selama interval ON.</li><li>Dioda menghantarkan arus induktor selama interval OFF.</li><li>Arus rata-rata dihitung dari fraksi waktu konduksi dan nilai rata-rata arus induktor.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus induktor rata-rata, $I_S$ arus sakelar rata-rata, dan $I_D$ arus dioda rata-rata, dengan polaritas arus dinyatakan sebagai magnitudo positif. Pada CCM, $i_L$ tidak mencapai nol. Untuk beban resistif atau arus keluaran rata-rata konstan, arus keluaran disalurkan melalui dioda hanya selama fraksi $1-D$. Rujukan: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 3 dan 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan arus induktor rata-rata yang sama pada kedua interval, $I_S=D I_L$ dan $I_D=(1-D)I_L$. Karena dioda membawa arus beban selama interval OFF, $I_o=I_D$, maka $I_L=I_o/(1-D)$. Hubungan ini berlaku untuk nilai rata-rata ideal; nilai puncak harus memasukkan riak induktor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_o=-15\,\mathrm{V}$, $I_o=0{,}6\,\mathrm{A}$ dan $D=5/9$ memberi $I_L=0{,}6/(4/9)=1{,}35\,\mathrm{A}$. Maka $I_S=(5/9)(1{,}35)=0{,}75\,\mathrm{A}$ dan $I_D=(4/9)(1{,}35)=0{,}6\,\mathrm{A}$. Pemeriksaan: kedua fraksi arus menjumlah menjadi $I_L$. Latihan: hitung arus rata-rata sakelar untuk beban $0{,}4\,\mathrm{A}$ pada $D=0{,}6$.</p>
<h4>Batas Cakupan</h4>
<p>Nilai yang dihitung adalah rata-rata ideal, bukan arus puncak atau rating desain. Analisis inverter AC berada di luar cakupan dan dirujuk ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Arus komponen ini menjelaskan mengapa arus masukan dan keluaran memiliki bentuk pulsa yang berbeda, sebagaimana dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus induktor rata-rata dengan arus keluaran. Dioda hanya menghantarkan selama fraksi $1-D$, sehingga $I_L=I_o/(1-D)$.</p>
</details>

<details>
<summary><h3>E. Konsekuensi Arus Masukan dan Keluaran yang Keduanya Berpulsa</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bentuk arus pada port masukan dan keluaran serta konsekuensinya terhadap riak dan pemilihan komponen.</p>
<h4>Tujuan</h4>
<p>Menghubungkan interval pensakelaran dengan kebutuhan kapasitor dan penyaringan arus pada kedua sisi konverter.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus masukan mengalir ke induktor saat sakelar ON dan terputus saat OFF.</li><li>Arus dioda menuju keluaran saat sakelar OFF, lalu nol saat ON.</li><li>Kapasitor keluaran membantu menyuplai beban selama interval ON.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus masukan konverter ideal sama dengan arus induktor saat sakelar ON dan nol saat OFF. Arus dioda keluaran sama dengan arus induktor saat OFF dan nol saat ON. Kapasitor keluaran menanggung selisih sesaat antara arus beban dan arus dioda. $f_{\mathrm{sw}}$ ialah frekuensi pensakelaran. Rujukan topologi dan arus: Hart (2011), Power Electronics, Bab 6; Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan analisis per interval: saat ON, sumber mengisi induktor dan beban disuplai kapasitor; saat OFF, energi induktor mengalir melalui dioda ke beban dan kapasitor. Untuk $f_{\mathrm{sw}}=100\,\mathrm{kHz}$, $T_s=1/f_{\mathrm{sw}}=10\,\mathrm{\mu s}$. Penentuan riak kapasitor memerlukan nilai kapasitansi, ESR, dan bentuk riak induktor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $V_{\mathrm{in}}=12\,\mathrm{V}$, $V_o=-15\,\mathrm{V}$, $I_o=0{,}6\,\mathrm{A}$ dan $f_{\mathrm{sw}}=100\,\mathrm{kHz}$, $D=5/9$ dan $T_s=10\,\mathrm{\mu s}$. Interval ON ialah $50/9\,\mathrm{\mu s}$; OFF ialah $40/9\,\mathrm{\mu s}$. Masukan berarus saat ON, sedangkan keluaran menerima arus dioda saat OFF. Latihan: jelaskan jalur suplai beban selama ON.</p>
<h4>Batas Cakupan</h4>
<p>Belum dihitung riak tegangan, ESR, EMI, atau ukuran kapasitor karena nilai komponen dan batas riak tidak diberikan. Inverter AC tidak termasuk dan diserahkan ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Bentuk pulsa merupakan konsekuensi langsung dari pembagian interval pada subbab B dan hubungan arus sakelar-dioda pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kapasitor keluaran tidak membawa arus saat konverter bekerja, atau menganggap arus masukan kontinu seperti pada topologi buck. Pada buck-boost ini, kedua port mengalami arus berpulsa.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Konverter Buck-Boost dalam Mode DCM, Riak, dan Tegangan Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas buck-boost tak terisolasi dengan keluaran negatif, riak, mode konduksi, rugi komponen, dan pemakaian catu simetris. Pembahasan dibatasi pada konversi DC-DC; inverter AC dibahas di Buku 21.</p>

<details>
<summary><h3>A. Persamaan Riak Arus Induktor dan Tegangan Keluaran Buck-Boost</h3></summary>
<p><strong>Brief:</strong> Menentukan riak arus induktor dan perkiraan riak keluaran pada buck-boost ideal dalam CCM.</p>
<h4>Tujuan</h4>
<p>Menghitung besaran riak dari tegangan masukan, siklus kerja, induktansi, kapasitansi, dan frekuensi pensaklaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi keluaran negatif dan besar tegangan keluaran.</li><li>Riak arus segitiga pada induktor.</li><li>Perkiraan riak keluaran akibat arus kapasitor.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D$ adalah fraksi periode sakelar aktif, $T_s=1/f_{sw}$, dan $\Delta i_L$ adalah riak puncak-ke-puncak. Untuk buck-boost ideal CCM, $|V_o|/V_{in}=D/(1-D)$. Sumber: Erickson &amp; Maksimović (2020), Bab 3 dan 5; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama sakelar aktif, $v_L=V_{in}$ sehingga $\Delta i_L=V_{in}D/(Lf_{sw})$. Perkiraan riak keluaran kapasitif, dengan ESR diabaikan, ialah $\Delta v_o\approx I_oD/(Cf_{sw})$. Gunakan nilai komponen aktual dan periksa riak ESR terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=9$ V, $V_o=-12$ V, $I_o=0{,}4$ A, $L=47$ µH, $C=100$ µF, $f_{sw}=180$ kHz. $D=12/(9+12)=4/7$. Maka $\Delta i_L=9(4/7)/(47\times10^{-6}\times180000)=0{,}6079$ A p-p. $\Delta v_o\approx0{,}4(4/7)/(100\times10^{-6}\times180000)=0{,}01270$ V p-p. Latihan: hitung perubahan riak bila $C$ dikurangi separuh.</p>
<h4>Batas Cakupan</h4>
<p>Rumus riak keluaran mengabaikan ESR, induktansi bocor, dan transien beban; batas ini bukan analisis inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Nilai riak arus dipakai untuk memeriksa CCM dan menentukan arus puncak sakelar pada subbab B dan C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $V_o$ bertanda negatif dalam perhitungan rasio tanpa mengambil magnitudonya, atau menyamakan riak p-p dengan amplitudo puncak.</p>
</details>

<details>
<summary><h3>B. Stres Tegangan Sakelar dan Dioda ($V_{in}+|V_o|$)</h3></summary>
<p><strong>Brief:</strong> Memperkirakan tegangan blokir komponen utama saat sakelar buck-boost mati.</p>
<h4>Tujuan</h4>
<p>Memilih rating tegangan sakelar dan dioda dengan memahami tegangan ideal serta kebutuhan margin praktis.</p>
<h4>Poin bahasan</h4>
<ul><li>Jalur arus saat sakelar mati.</li><li>Tegangan blokir ideal sebesar jumlah magnitudo masukan dan keluaran.</li><li>Lonjakan akibat parasitik serta pemilihan rating.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{DS}$ adalah tegangan drain-ke-source MOSFET; $V_{R}$ adalah tegangan balik dioda. Pada buck-boost inversi ideal, keduanya menahan sekitar $V_{in}+|V_o|$ saat sakelar mati. Sumber: Erickson &amp; Maksimović (2020), Bab 5; Rashid (2014), Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $V_{\text{blokir,ideal}}=V_{in}+|V_o|$. Selanjutnya tambahkan margin rekayasa untuk toleransi sumber, transien, dan ringing; nilai puncak harus diverifikasi dari pengukuran atau model rangkaian. Pastikan rating komponen melampaui kondisi terburuk dan periksa batas arus serta disipasi, bukan tegangan saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $V_{in}=9$ V dan $V_o=-12$ V, tegangan blokir ideal sakelar dan dioda ialah $9+12=21$ V. Ini bukan rating pilihan final: lonjakan parasitik dapat membuat puncak lebih tinggi. Untuk ilustrasi, margin 25% terhadap nilai ideal menghasilkan sasaran pemeriksaan $1{,}25(21)=26{,}25$ V, bukan pengganti analisis transien. Latihan: evaluasi kebutuhan margin jika masukan dapat naik 10%.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan mengasumsikan topologi inversi dasar dan tidak memodelkan ringing atau snubber. Tidak membahas konversi DC-AC inverter Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Stres tegangan melengkapi pemeriksaan riak arus dan rugi konduksi sebelum pemilihan sakelar serta dioda.</p>
<h4>Kesalahan umum</h4>
<p>Memilih rating tepat 21 V tanpa margin, atau menganggap polaritas negatif keluaran mengurangi jumlah tegangan yang harus ditahan.</p>
</details>

<details>
<summary><h3>C. Penurunan Rasio Tegangan Mode DCM dan Induktansi Kritis</h3></summary>
<p><strong>Brief:</strong> Membedakan rasio konversi DCM dari CCM dan menentukan batas induktansi untuk beban tertentu.</p>
<h4>Tujuan</h4>
<p>Mengenali kapan arus induktor mencapai nol dan menilai apakah model CCM masih berlaku.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga interval operasi DCM.</li><li>Ketergantungan rasio DCM pada beban dan induktansi.</li><li>Induktansi kritis sebagai batas CCM-DCM.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R=|V_o|/I_o$ adalah beban ekuivalen, dan $K=2Lf_{sw}/R$. Untuk buck-boost ideal DCM, $M=|V_o|/V_{in}=D/\sqrt{K}$; rasio tidak ditentukan oleh $D$ saja. Sumber: Erickson &amp; Maksimović (2020), Bab 5 dan 6; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di batas konduksi, arus minimum induktor tepat nol. Dengan tegangan keluaran ditetapkan, $D=|V_o|/(V_{in}+|V_o|)$ dan $L_{\text{kritis}}=(1-D)^2R/(2f_{sw})$. Untuk $L&gt;L_{\text{kritis}}$, operasi ideal berada di CCM pada titik kerja itu; untuk $L&lt;L_{\text{kritis}}$, arus dapat terputus dan hubungan DCM harus digunakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $R=12/0{,}4=30$ Ω dan $D=4/7$. Maka $L_{\text{kritis}}=(3/7)^2(30)/(2\times180000)=15{,}306$ µH. Karena $47$ µH lebih besar, titik kerja ideal berada di CCM. Pemeriksaan langsung: $I_{L,\text{avg}}=I_o/(1-D)=0{,}9333$ A, sedangkan $\Delta i_L/2=0{,}3039$ A; arus minimum sekitar $0{,}6294$ A, positif. Latihan: hitung $L_{\text{kritis}}$ untuk beban 60 Ω.</p>
<h4>Batas Cakupan</h4>
<p>Relasi mengasumsikan komponen ideal, beban resistif, dan keadaan tunak. Regulasi nyata dan loop kendali tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Mode operasi menentukan arus RMS dan rugi komponen yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rasio CCM saat arus induktor mencapai nol, atau menyimpulkan DCM hanya dari nilai induktansi tanpa beban dan frekuensi.</p>
</details>

<details>
<summary><h3>D. Efek Rugi Parasitik DCR dan Jatuh Dioda pada Buck-Boost</h3></summary>
<p><strong>Brief:</strong> Menaksir dampak resistansi lilitan dan tegangan maju dioda terhadap rugi serta keluaran nyata.</p>
<h4>Tujuan</h4>
<p>Menghubungkan parasitik konduksi dengan efisiensi, pemanasan, dan penyimpangan tegangan keluaran dari model ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi tembaga akibat DCR induktor.</li><li>Rugi dioda yang bergantung pada arus dan $V_F$.</li><li>Pengaruh rugi terhadap rasio konversi dan temperatur.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\text{DCR}}$ adalah resistansi DC lilitan dan $V_F$ adalah jatuh tegangan maju dioda. Perkiraan rugi ialah $P_L=I_{L,\text{rms}}^2R_{\text{DCR}}$ dan $P_D\approx V_FI_o$. Sumber: Erickson &amp; Maksimović (2020), Bab 2, 3, dan 5; Mohan, Undeland, &amp; Robbins (2003), Bab 7 dan 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan arus RMS, bukan arus rata-rata, untuk rugi DCR. Untuk gelombang segitiga CCM, $I_{L,\text{rms}}=\sqrt{I_{L,\text{avg}}^2+\Delta i_L^2/12}$. Estimasi $P_D$ memakai arus keluaran rata-rata; untuk desain termal, periksa kurva dioda, suhu, dan kondisi switching pada lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif memakai titik kerja subbab A, DCR $=0{,}15$ Ω, dan dioda $V_F=0{,}5$ V. $I_{L,\text{rms}}=\sqrt{0{,}9333^2+0{,}6079^2/12}=0{,}9497$ A, sehingga $P_L\approx0{,}9497^2(0{,}15)=0{,}1353$ W. $P_D\approx0{,}5(0{,}4)=0{,}200$ W. Angka parasitik ini asumsi ilustrasi, bukan spesifikasi komponen. Latihan: hitung perubahan rugi lilitan jika DCR naik 20%.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi tidak mencakup rugi switching, inti, kebocoran, atau variasi suhu. Bukan analisis inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Rugi parasitik menjelaskan mengapa keluaran nyata dan efisiensi menyimpang dari persamaan ideal subbab A dan C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rugi dioda nol, memakai arus rata-rata induktor untuk rugi DCR, atau menyajikan asumsi ilustratif sebagai data datasheet.</p>
</details>

<details>
<summary><h3>E. Aplikasi Catu Daya Simetris Negatif untuk Penguat Operasional</h3></summary>
<p><strong>Brief:</strong> Menerapkan buck-boost inversi untuk membangkitkan rel negatif yang melengkapi rel positif pada sistem penguat operasional.</p>
<h4>Tujuan</h4>
<p>Menjelaskan fungsi rel negatif, referensi ground, dan pemeriksaan beban saat mengintegrasikan konverter.</p>
<h4>Poin bahasan</h4>
<ul><li>Rel positif dan negatif terhadap ground bersama.</li><li>Arus beban dan riak pada rel negatif.</li><li>Decoupling, urutan penyalaan, serta batas tegangan masukan op-amp.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Catu simetris menyediakan $+V$ dan $-V$ terhadap titik referensi yang sama; buck-boost inversi dapat membentuk rel negatif dari masukan positif. $I_o$ menyatakan arus yang ditarik beban rel negatif. Sumber: Erickson &amp; Maksimović (2020), Bab 5; Mohan, Undeland, &amp; Robbins (2003), Bab 29.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan tegangan rel yang dibutuhkan, hitung $D$ awal dengan $|V_o|/V_{in}=D/(1-D)$, lalu ukur regulasi dan riak pada kondisi beban minimum hingga maksimum. Satukan ground sesuai rancangan, tempatkan kapasitor bypass dekat pin op-amp, dan pastikan rentang common-mode serta tegangan suplai absolut op-amp tidak terlampaui. Evaluasi arus start-up dan respons transien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber $+9$ V menghasilkan rel $-12$ V untuk beban analog $0{,}4$ A; rasio ideal memberi $D=12/(9+12)=4/7$. Dengan $L=47$ µH, $C=100$ µF, dan $f_{sw}=180$ kHz, estimasi CCM memberi riak arus $0{,}6079$ A p-p serta riak kapasitif $12{,}70$ mV p-p sebelum ESR. Verifikasi apakah riak dan arus memenuhi spesifikasi op-amp. Latihan: tentukan kapasitor bypass lokal untuk batas riak yang ditetapkan.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak merancang penguat operasional atau membahas isolasi dan tata letak PCB secara rinci. Inverter AC berada di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Contoh aplikasi menggabungkan pemilihan rasio, riak, mode konduksi, dan rugi dari subbab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rel $-12$ V selalu bersih hanya karena nilai rata-ratanya tepat, atau mengabaikan arus puncak, start-up, ground, dan batas masukan op-amp.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Pemilihan Frekuensi Switching dan Trade-Off Rugi Pensaklaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan frekuensi pada konverter DC-DC buck, boost, dan buck-boost, termasuk dampaknya terhadap komponen, rugi, serta EMI; pembahasan inverter AC diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Hubungan Frekuensi Switching terhadap Ukuran Induktor dan Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menghubungkan frekuensi switching dengan riak arus, kebutuhan induktansi, dan kapasitansi keluaran.</p>
<h4>Tujuan</h4>
<p>Menentukan perubahan ukuran pasif ketika frekuensi dinaikkan tanpa mengabaikan batas riak dan rugi komponen.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak arus induktor berbanding terbalik dengan frekuensi pada kondisi operasi tetap.</li><li>Kapasitor keluaran ditentukan oleh riak tegangan, ESR, dan respons transien.</li><li>Frekuensi tinggi mengecilkan nilai pasif, tetapi menambah rugi dan tuntutan tata letak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_s$ adalah frekuensi switching, $D$ rasio tugas, $\Delta I_L$ riak puncak-ke-puncak arus induktor, dan $\Delta V_o$ riak keluaran. Untuk buck ideal, pada induktor kontinu: $L=(V_{in}-V_o)D/(f_s\Delta I_L)$, dengan $D=V_o/V_{in}$. Sumber: Erickson &amp; Maksimović (2020), Bab 2–3; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan rentang masukan, keluaran, beban, dan riak yang diizinkan; hitung titik kerja terburuk, lalu pilih induktor di atas nilai minimum dengan arus saturasi memadai. Untuk buck ideal, kontribusi kapasitif riak kira-kira $\Delta V_C=\Delta I_L/(8f_sC)$; tambahkan komponen ESR, bukan menganggapnya nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=20$ V, $V_o=5$ V, sehingga $D=0{,}25$. Dengan $\Delta I_L=0{,}6$ A, pembilang rumus ialah $15(0{,}25)=3{,}75$. Maka $L=3{,}75/(0{,}6f_s)$: pada 52 kHz, $120{,}1923$ µH? Koreksi langsung dari bentuk setara $L=3{,}75/f_s$: 72,115 µH; pada 300 kHz, 12,5 µH; pada 1,2 MHz, 3,125 µH. Latihan: hitung $C$ untuk riak kapasitif 20 mV pada 300 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan kapasitor mengabaikan ESR, ESR induktor, serta transien; verifikasi dengan model nyata. Inverter AC termasuk Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Nilai pasif hasil hitung menjadi masukan evaluasi rugi MOSFET pada subbab B dan pemilihan frekuensi pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kapasitansi kecil dengan ukuran fisik kecil, mengabaikan arus saturasi, atau memakai rumus buck untuk topologi lain tanpa menurunkan bentuk gelombangnya.</p>
</details>

<details>
<summary><h3>B. Rugi Pensaklaran MOSFET (Transisi ON/OFF dan Coss)</h3></summary>
<p><strong>Brief:</strong> Memperkirakan rugi MOSFET akibat transisi tegangan-arus dan pengisian kapasitansi keluaran.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi komponen rugi yang meningkat bersama frekuensi dan menilai pengaruh penggerak gerbang serta karakteristik MOSFET.</p>
<h4>Poin bahasan</h4>
<ul><li>Selama transisi, tegangan drain-source dan arus drain dapat bertumpang tindih.</li><li>Energi kapasitif $C_{oss}$ dibuang atau dipulihkan tiap siklus, bergantung topologi.</li><li>Waktu transisi, tegangan, arus, suhu, dan kondisi switching mengubah rugi aktual.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{DS}$ ialah tegangan drain-source, $I_D$ arus drain, $t_r$ dan $t_f$ waktu naik serta turun, dan $C_{oss}$ kapasitansi keluaran. Pendekatan transisi linear memberi $P_{sw}\approx \tfrac12 V_{DS}I_D(t_r+t_f)f_s$. Energi kapasitif bukan selalu $\tfrac12 C_{oss}V^2$ konstan karena kapasitansi bergantung tegangan. Sumber: Erickson &amp; Maksimović (2020), Bab 7–8; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur atau ambil dari datasheet energi switching pada tegangan, arus, resistansi gerbang, dan suhu yang relevan. Jika hanya tersedia bentuk pendekatan, hitung rugi transisi lalu tambahkan energi $E_{oss}$ per siklus: $P_{oss}\approx E_{oss}f_s$. Hindari menjumlahkan energi yang sudah tercakup dalam pengukuran switching.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: MOSFET mengalami $V_{DS}=20$ V, $I_D=2$ A, $t_r+t_f=40$ ns. Energi pendekatan per siklus ialah $\tfrac12(20)(2)(40\times10^{-9})=0{,}8$ µJ. Pada 500 kHz, rugi transisi $0{,}8\times10^{-6}\times500\times10^3=0{,}4$ W. Jika $E_{oss}=0{,}15$ µJ, tambahan pendekatannya 0,075 W. Latihan: ulangi untuk 1 MHz dan jelaskan batas validitasnya.</p>
<h4>Batas Cakupan</h4>
<p>Model tidak mencakup detail pemulihan dioda, induktansi parasit, atau switching lunak. Inverter AC dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Hasil rugi menentukan kebutuhan termal dan efisiensi, lalu dibandingkan dengan rugi inti induktor pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai $C_{oss}$ tunggal untuk seluruh rentang tegangan, mengabaikan rugi penggerak gerbang, atau menganggap frekuensi tinggi selalu meningkatkan efisiensi.</p>
</details>

<details>
<summary><h3>C. Rugi Inti Magnetik Induktor (Histeresis dan Arus Eddy)</h3></summary>
<p><strong>Brief:</strong> Menjelaskan asal rugi inti dan kaitannya dengan frekuensi, ayunan fluks, serta bahan magnetik.</p>
<h4>Tujuan</h4>
<p>Memasukkan rugi inti dalam pemilihan frekuensi dan membedakannya dari rugi tembaga lilitan.</p>
<h4>Poin bahasan</h4>
<ul><li>Histeresis berasal dari energi yang hilang dalam satu siklus magnetisasi.</li><li>Arus eddy terbentuk dalam bahan konduktif akibat perubahan fluks.</li><li>Rugi inti dipengaruhi frekuensi, kerapatan fluks, geometri, dan bahan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$B$ adalah kerapatan fluks, $\Delta B$ ayunan fluks, dan $P_v$ rugi inti per volume. Bentuk Steinmetz empiris sering ditulis $P_v=k f_s^\alpha(\Delta B)^\beta$; koefisien dan eksponen harus sesuai bahan serta kondisi pengukuran. Rugi tembaga lilitan, termasuk efek kulit dan kedekatan, dihitung terpisah. Sumber: Erickson &amp; Maksimović (2020), Bab 14; Mohan, Undeland, &amp; Robbins (2003), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Turunkan $\Delta B$ dari volt-detik induktor dan luas inti, lalu gunakan data rugi bahan pada bentuk gelombang yang paling mendekati aplikasi. Hitung $P_{core}=P_vV_e$, dengan $V_e$ volume inti efektif. Evaluasi suhu karena rugi mengubah permeabilitas dan resistansi; jangan mengekstrapolasi koefisien jauh di luar rentang data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: inti memiliki $V_e=1{,}2$ cm³ dan kurva bahan pada kondisi desain menyatakan $P_v=80$ kW/m³. Karena $1{,}2$ cm³ $=1{,}2\times10^{-6}$ m³, maka $P_{core}=80\,000(1{,}2\times10^{-6})=0{,}096$ W. Nilai ini hanya sah untuk frekuensi dan $\Delta B$ kurva tersebut. Latihan: perkirakan perubahan rugi saat frekuensi naik dua kali memakai eksponen Steinmetz dari data inti pilihan.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menggantikan kurva pabrikan atau pengukuran suhu inti. Inverter AC berada di luar bab ini dan dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Rugi inti melengkapi rugi switching dan tembaga untuk neraca termal konverter DC-DC.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rugi inti linear terhadap frekuensi, memakai data bahan tanpa mencocokkan $\Delta B$, atau memasukkan rugi lilitan ke angka rugi inti.</p>
</details>

<details>
<summary><h3>D. Pertimbangan Interferensi EMI terhadap Pita Radio AM (530–1700 kHz)</h3></summary>
<p><strong>Brief:</strong> Menilai risiko harmonik switching dan gangguan konduksi maupun radiasi terhadap penerimaan radio AM.</p>
<h4>Tujuan</h4>
<p>Mengarahkan pemilihan frekuensi dan tata letak agar emisi tidak mengganggu pita radio AM.</p>
<h4>Poin bahasan</h4>
<ul><li>Frekuensi dasar dan harmoniknya dapat berimpit atau berdekatan dengan kanal AM.</li><li>Arus bertepi cepat menghasilkan komponen spektrum lebar, bukan hanya nada pada $f_s$.</li><li>Filter, jalur arus, bidang balik, dan kabel memengaruhi emisi terukur.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>EMI adalah gangguan elektromagnetik; pita AM yang ditinjau ialah 530–1700 kHz. Harmonik ideal berada pada $nf_s$, tetapi tepi switching dan modulasi beban menyebarkan energi di sekitar komponen spektrum. Frekuensi di luar pita tidak menjamin bebas gangguan karena harmonik dapat masuk ke pita. Sumber: Erickson &amp; Maksimović (2020), Bab 12; Hart (2011), Bab 6–7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar frekuensi dasar dan harmonik yang relevan, lalu bandingkan dengan pita penerimaan serta frekuensi perantara perangkat radio. Ukur emisi dengan susunan uji dan detektor yang sesuai; periksa jalur masukan dan keluaran. Kurangi luas loop arus berdenyut, tambahkan filter yang dirancang untuk impedansi sumber-beban, dan validasi perubahan frekuensi pada prototipe.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $f_s=500$ kHz, harmonik kedua berada pada 1,0 MHz dan masuk pita AM; harmonik ketiga 1,5 MHz juga masuk. Pada 1,5 MHz, frekuensi dasar berada dekat ujung atas pita; harmonik kedua 3 MHz berada di luarnya, tetapi tepi switching masih dapat memancarkan spektrum lebar. Latihan: petakan harmonik sampai orde kelima untuk 52 kHz dan tandai yang jatuh pada 530–1700 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan frekuensi bukan uji kepatuhan EMI dan tidak memprediksi tingkat gangguan tanpa pengukuran. Inverter AC dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Analisis EMI mengubah manfaat ukuran komponen dari subbab A menjadi batas praktis pemilihan frekuensi pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menghindari hanya frekuensi dasar, menyimpulkan harmonik selalu sama kuat, atau menganggap filter dapat memperbaiki tata letak loop yang buruk.</p>
</details>

<details>
<summary><h3>E. Matriks Pemilihan Rentang Frekuensi Praktis (50 kHz vs 500 kHz vs 1,5 MHz)</h3></summary>
<p><strong>Brief:</strong> Membandingkan tiga rentang frekuensi melalui ukuran pasif, efisiensi, EMI, dan tuntutan implementasi.</p>
<h4>Tujuan</h4>
<p>Memilih titik awal frekuensi berdasarkan prioritas produk, lalu memverifikasinya terhadap datasheet dan pengujian.</p>
<h4>Poin bahasan</h4>
<ul><li>50 kHz cenderung membutuhkan induktor lebih besar, tetapi rugi switching lebih rendah.</li><li>500 kHz memberi kompromi ukuran dan rugi, dengan potensi harmonik pada pita AM.</li><li>1,5 MHz mengecilkan pasif, tetapi menaikkan tuntutan termal, tata letak, dan EMI.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks praktis membandingkan konsekuensi, bukan menetapkan satu frekuensi terbaik untuk semua konverter. Pilihan dibatasi oleh rentang frekuensi pengendali, arus beban, tegangan, komponen pasif, serta sasaran efisiensi dan emisi. Data aplikasi pada datasheet harus diperiksa untuk kondisi aktual. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, rev. Maret 2023; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0; Texas Instruments (2014), SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan tiga kandidat memakai titik operasi identik: hitung riak dan nilai pasif, estimasikan rugi konduksi serta switching, periksa batas suhu, lalu tinjau harmonik dan hasil uji EMI. Tabel konseptual: 50 kHz, pasif besar dan rugi switching relatif rendah; 500 kHz, ukuran sedang dan harmonik AM perlu diperiksa; 1,5 MHz, pasif kecil tetapi rugi serta sensitivitas tata letak meningkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk buck ideal $20$ V ke $5$ V dengan $\Delta I_L=0{,}6$ A, hasil subbab A memberi $L=72{,}115$ µH pada 52 kHz, $12{,}5$ µH pada 300 kHz, dan $3{,}125$ µH pada 1,2 MHz. Ketiganya mengikuti $L\propto1/f_s$; angka ini tidak boleh langsung diperlakukan sebagai hasil tepat untuk 50 kHz, 500 kHz, dan 1,5 MHz. Latihan: hitung ulang untuk ketiga frekuensi matriks dan bandingkan dengan batas pengendali.</p>
<h4>Batas Cakupan</h4>
<p>Matriks bersifat penyaringan awal, bukan rekomendasi komponen final atau jaminan kepatuhan. Inverter AC tidak dibahas; cakupannya Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan akhir menyatukan riak dan ukuran pasif, rugi MOSFET, rugi inti, serta risiko EMI dari subbab A–D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih frekuensi hanya demi induktor kecil, membandingkan desain dengan riak berbeda, atau mengabaikan frekuensi minimum, maksimum, dan kondisi termal yang ditetapkan pengendali.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Perhitungan Induktor: Induktansi Minimum, Arus Puncak, dan Saturasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan induktor pada konverter DC-DC buck, boost, dan buck-boost dalam mode konduksi kontinu, termasuk riak, arus, rugi, dan pemilihan komponen. Pembahasan inverter AC berada di luar cakupan dan diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Kriteria Rasio Riak Arus</h3></summary>
<p><strong>Brief:</strong> Tetapkan riak arus induktor relatif terhadap arus keluaran sebagai dasar ukuran induktansi.</p>
<h4>Tujuan</h4>
<p>Memilih target riak yang menyeimbangkan ukuran induktor, rugi arus, dan respons transien.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak puncak-ke-puncak $\Delta I_L$ dibandingkan dengan arus keluaran $I_o$.</li><li>Rentang rancangan 20%–40% memberi titik awal praktis.</li><li>Definisi rasio harus disesuaikan dengan topologi dan kondisi operasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio riak didefinisikan sebagai $r=\Delta I_L/I_o$, sehingga $\Delta I_L=rI_o$. Gunakan nilai arus keluaran pada kondisi yang sedang dirancang; untuk boost, arus rata-rata induktor tidak sama dengan arus keluaran. TI SLVA477B menyarankan riak sebagai fraksi arus keluaran dalam perhitungan tahap daya buck; rentang 20%–40% dipakai sebagai kriteria desain, bukan batas universal untuk semua topologi. Sumber: Texas Instruments (2015), Basic Calculation of a Buck Converter’s Power Stage, SLVA477B, bagian perhitungan induktansi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $r$, hitung $\Delta I_L=rI_o$, lalu gunakan persamaan topologi pada subbab B. Evaluasi kembali pada tegangan masukan minimum atau kondisi yang menghasilkan riak terbesar. Nilai $r$ lebih kecil biasanya memerlukan induktansi lebih besar; nilai lebih besar menaikkan arus puncak dan kandungan riak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: desain boost 5 V ke 12 V, $I_o=1{,}2$ A, $f_{sw}=600$ kHz, dan $r=0{,}30$. Maka $\Delta I_L=0{,}30(1{,}2)=0{,}36$ A puncak-ke-puncak. Latihan: hitung riak untuk $r=0{,}25$ pada arus keluaran yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Target ini untuk estimasi keadaan tunak; toleransi komponen dan transien diperiksa terpisah. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Nilai $\Delta I_L$ menjadi masukan perhitungan induktansi minimum dan arus puncak.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus rata-rata induktor boost dengan $I_o$, atau memakai riak puncak-ke-puncak sebagai amplitudo satu sisi.</p>
</details>

<details>
<summary><h3>B. Perhitungan Induktansi Minimum</h3></summary>
<p><strong>Brief:</strong> Turunkan induktansi dari tegangan induktor selama interval pensaklaran dan riak arus yang ditargetkan.</p>
<h4>Tujuan</h4>
<p>Menghitung nilai minimum induktansi ideal untuk buck, boost, dan buck-boost pada CCM.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan volt-detik induktor dan periode $T_s=1/f_{sw}$.</li><li>Tentukan duty cycle dari tegangan ideal sebagai pendekatan awal.</li><li>Periksa titik operasi yang menghasilkan induktansi kebutuhan terbesar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{in}$ adalah tegangan masukan, $V_o$ tegangan keluaran, $D$ duty cycle, $f_{sw}$ frekuensi pensaklaran, dan $\Delta I_L$ riak puncak-ke-puncak. Untuk buck ideal, $D=V_o/V_{in}$. Untuk boost ideal, $D=1-V_{in}/V_o$. Untuk buck-boost inverting ideal, $D=|V_o|/(V_{in}+|V_o|)$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2–5; Texas Instruments (2014), Basic Calculation of a Boost Converter’s Power Stage, SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Buck: $L_{min}=V_o(1-D)/(f_{sw}\Delta I_L)$. Boost: $L_{min}=V_{in}D/(f_{sw}\Delta I_L)$. Buck-boost: $L_{min}=V_{in}D/(f_{sw}\Delta I_L)$. Rumus menganggap komponen ideal dan CCM; rugi sakelar, dioda, serta resistansi dapat mengubah duty aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh boost: $D=1-5/12=7/12$. Dengan data subbab A, $L_{min}=5(7/12)/(600\,000(0{,}36))=13{,}503\,\mu H$ (pembulatan). Substitusi balik memberi riak $2{,}9167/(600\,000\cdot13{,}503\,\mu H)\approx0{,}36$ A. Latihan: hitung $L_{min}$ buck untuk $V_{in}=24$ V, $V_o=9$ V, $\Delta I_L=0{,}6$ A, dan $f_{sw}=300$ kHz.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan merupakan pendekatan CCM keadaan tunak, bukan verifikasi kendali atau transien. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Nilai hasil perlu dibulatkan ke komponen standar, lalu diperiksa terhadap arus dan rugi.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan frekuensi dalam kHz tanpa konversi ke Hz, atau mengabaikan bahwa $\Delta I_L$ adalah nilai puncak-ke-puncak.</p>
</details>

<details>
<summary><h3>C. Arus RMS Induktor dan Rugi Tembaga DCR</h3></summary>
<p><strong>Brief:</strong> Hitung pemanasan belitan dari arus RMS dan resistansi DC belitan.</p>
<h4>Tujuan</h4>
<p>Menilai rugi tembaga dan memastikan arus kerja tidak dinilai hanya dari arus rata-rata.</p>
<h4>Poin bahasan</h4>
<ul><li>Arus induktor CCM berbentuk segitiga di sekitar nilai rata-rata.</li><li>Rugi DCR bergantung pada kuadrat arus RMS.</li><li>Perkiraan ideal belum mencakup rugi inti dan efek frekuensi tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{L,avg}$ ialah arus rata-rata induktor, $I_{L,rms}$ arus efektif, dan $R_{DCR}$ resistansi DC belitan pada suhu yang dinyatakan. Untuk riak segitiga simetris, $I_{L,rms}=\sqrt{I_{L,avg}^{2}+\Delta I_L^{2}/12}$. Pada boost ideal, $I_{L,avg}=I_o/(1-D)$; pada buck, nilainya mendekati $I_o$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2–5; TI SLVA372C, perhitungan tahap daya boost.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung arus rata-rata sesuai topologi, lalu masukkan riak puncak-ke-puncak ke persamaan RMS. Rugi tembaga DC diperkirakan dengan $P_{Cu}=I_{L,rms}^{2}R_{DCR}$. Gunakan DCR pada suhu kerja bila tersedia; kenaikan suhu meningkatkan resistansi tembaga. Pada frekuensi tinggi, rugi AC dapat menambah rugi total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh boost: $I_{L,avg}=1{,}2/(1-7/12)=2{,}88$ A. Maka $I_{L,rms}=\sqrt{2{,}88^2+0{,}36^2/12}=\sqrt{8{,}3052}\approx2{,}882$ A. Jika $R_{DCR}=45$ mΩ, $P_{Cu}=8{,}3052(0{,}045)=0{,}374$ W. Latihan: ulangi rugi untuk DCR 60 mΩ.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi ini tidak menggantikan pengukuran suhu atau analisis rugi inti. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Arus RMS digunakan untuk memeriksa kenaikan suhu; arus puncak dipakai memeriksa saturasi.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung rugi memakai arus keluaran boost, atau memakai arus puncak sebagai arus RMS.</p>
</details>

<details>
<summary><h3>D. Rating Arus Saturasi dan Arus Kenaikan Suhu</h3></summary>
<p><strong>Brief:</strong> Bedakan batas saturasi inti dari batas termal belitan saat memilih induktor.</p>
<h4>Tujuan</h4>
<p>Memastikan induktor mampu membawa arus puncak tanpa saturasi dan arus RMS tanpa pemanasan berlebih.</p>
<h4>Poin bahasan</h4>
<ul><li>$I_{sat}$ berkaitan dengan penurunan induktansi akibat peningkatan kerapatan fluks.</li><li>$I_{rms}$ atau rating kenaikan suhu berkaitan dengan pemanasan belitan.</li><li>Kriteria datasheet dapat berbeda; baca definisi dan kondisi uji.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus puncak ideal adalah $I_{L,pk}=I_{L,avg}+\Delta I_L/2$. $I_{sat}$ merupakan arus pada kriteria penurunan induktansi tertentu menurut produsen, sedangkan rating arus termal merujuk pada kenaikan suhu tertentu. Keduanya bukan rating yang dapat saling menggantikan. Datasheet komponen harus menentukan ambang penurunan induktansi dan kondisi temperatur. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, spesifikasi induktor dan aplikasi; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0, pemilihan induktor.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan $I_{sat}$ melebihi arus puncak pada kondisi terburuk dengan margin yang ditetapkan. Pastikan rating termal memenuhi $I_{L,rms}$ pada suhu lingkungan dan aliran udara aktual. Periksa derating terhadap temperatur serta toleransi induktansi; perubahan induktansi dapat menaikkan riak dan arus puncak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh boost: $I_{L,pk}=2{,}88+0{,}36/2=3{,}06$ A. Jika rancangan mensyaratkan margin 25%, target pemeriksaan saturasi ialah $1{,}25(3{,}06)=3{,}825$ A. Rating termal harus dibandingkan dengan $2{,}882$ A RMS, bukan 3,06 A. Latihan: evaluasi kandidat dengan $I_{sat}=4{,}0$ A dan rating termal 2,7 A.</p>
<h4>Batas Cakupan</h4>
<p>Margin contoh bukan ketentuan produsen atau standar universal; sesuaikan dengan kondisi dan kriteria proyek. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini mengubah hasil listrik menjadi dua pemeriksaan terpisah pada datasheet.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap rating saturasi sebagai arus kontinu aman, atau mengabaikan penurunan induktansi saat suhu naik.</p>
</details>

<details>
<summary><h3>E. Pemilihan Bahan Inti</h3></summary>
<p><strong>Brief:</strong> Bandingkan ferit, serbuk besi, dan inti komposit berdasarkan frekuensi, fluks, rugi, dan bentuk arus.</p>
<h4>Tujuan</h4>
<p>Memilih keluarga bahan inti yang sesuai untuk frekuensi pensaklaran dan batas ukuran serta suhu.</p>
<h4>Poin bahasan</h4>
<ul><li>Ferit umumnya memiliki resistivitas tinggi dan rugi inti rendah pada frekuensi tinggi.</li><li>Serbuk besi memiliki celah terdistribusi dan dapat menyimpan energi, dengan rugi yang bergantung bahan.</li><li>Inti komposit menawarkan karakteristik tertentu yang harus diverifikasi pada datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Inti ferit lazim digunakan pada frekuensi pensaklaran tinggi, tetapi batas fluks dan rugi bergantung formulasi serta temperatur. Inti serbuk besi memiliki celah terdistribusi yang membantu menahan bias DC; rugi dan permeabilitas berbeda menurut jenis serbuk. Inti komposit mencakup bahan campuran dengan karakteristik yang ditentukan produsennya, bukan satu kelas sifat yang seragam. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 12; Mohan, Undeland, &amp; Robbins (2003), Power Electronics, Bab 7, 10, 29.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari $L_{min}$, arus puncak, dan frekuensi. Bandingkan kandidat berdasarkan induktansi terhadap bias DC, rugi inti pada frekuensi dan fluks kerja, DCR, ukuran, serta derating temperatur. Gunakan kurva datasheet bahan atau induktor lengkap; jangan menyimpulkan rugi hanya dari nama bahan. Verifikasi suhu pada rancangan akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk boost 600 kHz, kebutuhan awal sekitar $13{,}503\,\mu H$ dan arus puncak 3,06 A. Kandidat ferit, serbuk besi, dan komposit baru dapat dibandingkan setelah kurva induktansi-bias, rugi inti, DCR, serta rating arusnya diperoleh; data tersebut tidak diasumsikan di sini. Latihan: buat tabel perbandingan tiga kandidat berdasarkan datasheet yang tersedia.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan satu bahan terbaik tanpa data kandidat dan kondisi termal. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Bahan inti memengaruhi stabilitas induktansi, rugi, dan kemampuan arus yang diperiksa pada subbab C dan D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bahan hanya berdasarkan frekuensi nominal tanpa memeriksa bias DC, temperatur, dan rugi inti.</p>
</details>

<details>
<summary><h3>F. Pembulatan ke Nilai Standar dan Margin Keamanan</h3></summary>
<p><strong>Brief:</strong> Ubah hasil ideal menjadi nilai komponen yang tersedia dan validasi margin pada kondisi terburuk.</p>
<h4>Tujuan</h4>
<p>Memilih induktansi standar yang memenuhi riak dan arus tanpa mengandalkan angka ideal semata.</p>
<h4>Poin bahasan</h4>
<ul><li>Seri E12 dan E24 menyediakan nilai nominal dengan kepadatan pilihan berbeda.</li><li>Pilih nilai nominal di atas kebutuhan minimum, lalu hitung dengan toleransi negatif.</li><li>Validasi ulang riak, puncak, saturasi, suhu, dan DCR.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai E12 memiliki 12 nilai nominal per dekade, sedangkan E24 memiliki 24; ketersediaan induktor nyata dapat berbeda dari seri resistor tersebut. $L_{nom}$ ialah induktansi nominal dan toleransi komponen menentukan batas minimum aktual. Jika toleransi simetris $t$, pendekatan batas bawah ialah $L_{min,actual}=L_{nom}(1-t)$. Sumber: Hart (2011), Power Electronics, Bab 6–7; Rashid (2014), Power Electronics: Devices, Circuits, and Applications, Edisi ke-4, Bab 5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih nilai standar yang lebih besar daripada hasil ideal, lalu evaluasi ulang pada induktansi minimum akibat toleransi dan bias DC. Karena $\Delta I_L$ berbanding terbalik dengan $L$, riak aktual dapat diperkirakan dengan $\Delta I_{actual}=\Delta I_{design}L_{design}/L_{actual}$. Setelah itu hitung ulang $I_{L,pk}$ dan $I_{L,rms}$; cek $I_{sat}$, rating termal, DCR, serta derating.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: hasil boost $13{,}503\,\mu H$ dapat dibulatkan ke nilai nominal 15 µH, jika tersedia. Dengan toleransi −20%, batas bawahnya 12 µH; riak menjadi $0{,}36(13{,}503/12)=0{,}4051$ A, sehingga target 0,36 A tidak lagi terpenuhi. Nilai lebih tinggi atau toleransi lebih ketat diperlukan. Latihan: hitung riak untuk induktor 18 µH dengan toleransi −10%.</p>
<h4>Batas Cakupan</h4>
<p>Contoh nilai standar bersifat ilustratif; ketersediaan dan toleransi mengikuti datasheet komponen. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup alur desain dengan menguji kembali semua batas listrik dan termal menggunakan komponen nyata.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan ke nilai terdekat tanpa memperhitungkan toleransi, bias DC, atau kenaikan arus puncak akibat induktansi lebih rendah.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pemilihan Kapasitor Masukan dan Keluaran (ESR, ESL, dan Riak RMS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan kapasitor masukan dan keluaran konverter DC-DC berdasarkan riak, transien, bias DC, arus RMS, dan impedansi. Pembahasan dibatasi pada konverter DC-DC; inverter AC tidak dibahas karena menjadi cakupan Buku 21.</p>

<details>
<summary><h3>A. Pemisahan Komponen Riak Kapasitif dan Riak ESR</h3></summary>
<p><strong>Brief:</strong> Memisahkan riak tegangan akibat pengisian kapasitor dari riak akibat resistansi seri ekuivalen.</p>
<h4>Tujuan</h4>
<p>Menaksir kontribusi kapasitansi dan ESR secara terpisah agar pemilihan komponen tidak hanya bertumpu pada nilai mikrofarad.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak kapasitif ditentukan oleh integral arus kapasitor.</li><li>Riak ESR mengikuti perubahan arus sesaat.</li><li>ESL menambah lonjakan tegangan pada tepi switching cepat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta V_C$ ialah riak kapasitif puncak-ke-puncak, $\Delta V_{ESR}$ ialah komponen akibat ESR, $C$ kapasitansi, $f_s$ frekuensi switching, dan $\Delta I_C$ riak arus kapasitor puncak-ke-puncak. Untuk arus segitiga, $\Delta V_C \approx \Delta I_C/(8f_sC)$ dan $\Delta V_{ESR}\approx\Delta I_C\,ESR$. Sumber: Erickson &amp; Maksimović (2020), Bab 6 dan 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kedua komponen, lalu jumlahkan sebagai batas konservatif: $\Delta V_{pp}\approx\Delta V_C+\Delta V_{ESR}$. Tambahkan pengaruh ESL, $L_{ESL}\,di/dt$, bila tepi arus cepat atau tata letak memiliki induktansi parasit berarti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $\Delta I_C=2$ A, $f_s=100$ kHz, $C=22\,\mu$F, $ESR=0{,}08\,\Omega$. $\Delta V_C=2/(8\cdot100000\cdot22\cdot10^{-6})=0{,}113636$ V; $\Delta V_{ESR}=2\cdot0{,}08=0{,}16$ V; jumlahnya $0{,}273636$ V. Latihan: ulangi dengan ESR setengah nilai tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Model menganggap arus segitiga dan parameter tetap; toleransi, suhu, ESL, serta bentuk gelombang nyata memerlukan pemeriksaan lanjutan. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Hasil menjadi masukan untuk menilai riak RMS pada subbab D dan susunan kapasitor pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap seluruh riak berasal dari kapasitansi, atau menjumlahkan nilai RMS dengan riak puncak-ke-puncak.</p>
</details>

<details>
<summary><h3>B. Kapasitansi Minimum untuk Respons Transien Lonjakan Beban</h3></summary>
<p><strong>Brief:</strong> Menentukan kebutuhan kapasitansi keluaran dari defisit muatan selama kendali konverter merespons lonjakan beban.</p>
<h4>Tujuan</h4>
<p>Mengaitkan besar langkah beban, lama respons, dan batas penurunan tegangan dengan kapasitansi minimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapasitor memasok selisih arus sebelum induktor dan kendali mengejar beban.</li><li>ESR menimbulkan penurunan tegangan seketika.</li><li>Estimasi harus diuji terhadap respons loop dan batas tegangan aktual.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\Delta I_o$ ialah langkah arus beban, $t_r$ interval defisit muatan, $V_{os}$ batas lonjakan atau penurunan tegangan yang diizinkan, dan $L$ induktansi. Pendekatan muatan memberi $C_{min}\ge\Delta I_o t_r/V_{os}$; ini estimasi, bukan pengganti desain kompensasi. Sumber: Texas Instruments (2015), SLVA477B, bagian pemilihan kapasitor keluaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan $\Delta I_o$, ukur atau tetapkan interval respons $t_r$, lalu hitung defisit muatan $\Delta Q=\Delta I_o t_r$. Gunakan $C_{min}=\Delta Q/V_{os}$ untuk batas ideal; sisihkan margin bagi ESR, toleransi, suhu, dan dinamika kendali. Periksa pula perubahan arus induktor yang dibatasi oleh tegangan induktor dan $L$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $\Delta I_o=1{,}5$ A, $L=4{,}7\,\mu$H, $V_{os}=120$ mV. Dengan asumsi interval defisit $t_r=40\,\mu$s, $\Delta Q=1{,}5\cdot40\,\mu$C$=60\,\mu$C dan $C_{min}=60\,\mu$C$/0{,}12$ V$=500\,\mu$F. Nilai $L$ dicatat untuk verifikasi dinamika, bukan faktor dalam hitungan muatan ideal. Latihan: hitung ulang untuk $t_r=25\,\mu$s.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengasumsikan defisit arus konstan selama 40 µs; waktu itu bukan parameter universal SLVA477B. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>ESR dari subbab A dapat mengurangi anggaran tegangan yang tersedia bagi droop kapasitif.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka $C_{min}$ berlaku tanpa mengetahui waktu respons, atau mengabaikan ESR dan batas arus induktor.</p>
</details>

<details>
<summary><h3>C. Efek DC-Bias pada Kapasitor Keramik MLCC Kelas II (X5R/X7R)</h3></summary>
<p><strong>Brief:</strong> Memperhitungkan penurunan kapasitansi efektif MLCC kelas II ketika tegangan DC diterapkan.</p>
<h4>Tujuan</h4>
<p>Mencegah penggunaan kapasitansi nominal sebagai kapasitansi kerja tanpa verifikasi terhadap bias, suhu, dan toleransi.</p>
<h4>Poin bahasan</h4>
<ul><li>X5R dan X7R memiliki kapasitansi yang bergantung pada kondisi operasi.</li><li>Bias DC dapat menurunkan kapasitansi efektif secara berarti.</li><li>Nilai efektif harus diperoleh dari data komponen pada tegangan kerja.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_{nom}$ ialah kapasitansi tertera, $C_{eff}$ kapasitansi efektif, dan $k_{bias}$ faktor derating akibat bias DC, dengan $C_{eff}=k_{bias}C_{nom}$. Faktor ini bergantung pada komponen dan titik kerja; X5R/X7R adalah kelas dielektrik, bukan jaminan nilai kapasitansi pada seluruh rentang tegangan. Sumber: Erickson &amp; Maksimović (2020), Bab 7; Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian kapasitor keluaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil kurva kapasitansi terhadap tegangan dari lembar data pabrikan komponen, lalu terapkan toleransi dan perubahan suhu sesuai kebutuhan. Gunakan $C_{eff}$ dalam persamaan riak dan transien, bukan $C_{nom}$. Periksa pula tegangan kerja, arus riak, dan umur yang ditentukan pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: tiga MLCC nominal $22\,\mu$F memiliki $k_{bias}=0{,}55$ pada tegangan kerja. Maka $C_{eff}=3\cdot22\cdot0{,}55=36{,}3\,\mu$F, bukan $66\,\mu$F. Nilai faktor 0,55 di sini asumsi contoh, bukan spesifikasi universal X5R/X7R. Latihan: hitung kapasitansi efektif bila faktor kurva komponen adalah 0,72.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan kurva untuk nomor komponen tertentu; verifikasi lembar data wajib. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Kapasitansi efektif memengaruhi estimasi riak subbab A, kebutuhan transien subbab B, dan pilihan paralel subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan nilai nominal MLCC tanpa derating atau memperlakukan X5R dan X7R sebagai nilai kapasitansi tetap.</p>
</details>

<details>
<summary><h3>D. Perhitungan Arus RMS Kapasitor Input dan Output</h3></summary>
<p><strong>Brief:</strong> Menghitung arus RMS kapasitor untuk memeriksa pemanasan dan kemampuan arus riak.</p>
<h4>Tujuan</h4>
<p>Memilih kapasitor yang mampu menanggung arus riak berdasarkan topologi, duty cycle, dan bentuk gelombang.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapasitor input buck membawa komponen arus switching berdenyut.</li><li>Kapasitor output buck membawa riak induktor.</li><li>Rating RMS harus dibandingkan pada frekuensi dan suhu kerja.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{C,rms}$ ialah arus RMS kapasitor, $I_o$ arus keluaran, $D$ duty cycle, dan $\Delta I_L$ riak arus induktor puncak-ke-puncak. Untuk buck ideal, $I_{Cin,rms}\approx I_o\sqrt{D(1-D)}$ dan, bagi riak segitiga, $I_{Cout,rms}\approx\Delta I_L/\sqrt{12}$. Sumber: Erickson &amp; Maksimović (2020), Bab 6; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan bentuk arus kapasitor dari selisih arus cabang, hitung RMS sepanjang satu periode switching, lalu bandingkan dengan rating komponen. Rumus buck tersebut mengasumsikan operasi kontinu dan kondisi ideal; ukur atau simulasikan gelombang bila terdapat mode diskontinu, ripple besar, atau transien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: buck ideal dengan $D=0{,}4$, $I_o=2{,}5$ A, dan $\Delta I_L=0{,}8$ A. $I_{Cin,rms}=2{,}5\sqrt{0{,}4\cdot0{,}6}=\sqrt{1{,}5}=1{,}224745$ A; $I_{Cout,rms}=0{,}8/\sqrt{12}=0{,}230940$ A. Latihan: hitung kedua nilai untuk $D=0{,}5$ dengan arus keluaran sama.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan contoh khusus buck ideal dalam konduksi kontinu; topologi boost dan buck-boost memerlukan bentuk arusnya sendiri. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Arus RMS memengaruhi pemanasan dan membantu memilih kombinasi kapasitor pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus DC keluaran sebagai arus RMS kapasitor, atau mengabaikan batas frekuensi dan suhu rating.</p>
</details>

<details>
<summary><h3>E. Kombinasi Paralel Elektrolit, Polimer, dan MLCC untuk Impedansi Rendah</h3></summary>
<p><strong>Brief:</strong> Menyusun jenis kapasitor berbeda agar kebutuhan kapasitansi, arus riak, dan impedansi pada rentang frekuensi terpenuhi.</p>
<h4>Tujuan</h4>
<p>Menentukan fungsi tiap kelompok kapasitor dan memeriksa efek parasit serta tata letak pada impedansi total.</p>
<h4>Poin bahasan</h4>
<ul><li>Elektrolit menyediakan kapasitansi besar, dengan ESR dan ESL yang perlu diperiksa.</li><li>Polimer dapat memberi ESR rendah serta kemampuan arus riak sesuai lembar data.</li><li>MLCC dekat jalur switching memberi jalur impedansi rendah pada frekuensi tinggi, tetapi kapasitansinya terpengaruh bias DC.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Impedansi cabang kapasitor dapat dimodelkan sebagai $Z=ESR+j\omega ESL+1/(j\omega C)$. Untuk cabang paralel, $1/Z_{eq}=\sum_i1/Z_i$; karena ESR dan ESL berbeda, nilai kapasitansi saja tidak cukup untuk menentukan impedansi terhadap frekuensi. Sumber: Erickson &amp; Maksimović (2020), Bab 7 dan 8; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan kebutuhan riak dan transien, pilih komponen berdasarkan kurva impedansi atau parameter ESR/ESL, lalu hitung kontribusi tiap cabang. Tempatkan MLCC dekat pin daya dan jalur balik switching; evaluasi resonansi paralel serta batas ESR yang disyaratkan pengendali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ideal pada satu frekuensi: dua cabang resistif, elektrolit $0{,}12\,\Omega$ dan MLCC $0{,}30\,\Omega$, memberi $R_{eq}=1/(1/0{,}12+1/0{,}30)=0{,}085714\,\Omega$. Hasil ini mengabaikan reaktansi dan bukan impedansi broadband. Latihan: hitung ekuivalen jika cabang polimer $0{,}08\,\Omega$ ditambahkan.</p>
<h4>Batas Cakupan</h4>
<p>Contoh hanya resistif; verifikasi jaringan nyata dengan parameter frekuensi dan tata letak. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Susunan akhir harus memenuhi riak komponen A, transien B, derating C, dan arus RMS D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kapasitor paralel selalu menurunkan impedansi pada semua frekuensi, atau mengabaikan resonansi parasit dan penempatan fisik.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Rugi Daya, Efisiensi, dan Pemodelan Non-Ideal Konverter DC-DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rugi dan batas termal buck, boost, serta buck-boost dalam bentuk konverter DC-DC; pembahasan inverter AC berada di luar cakupan dan diserahkan ke Buku 21.</p>
<details>
<summary><h3>A. Model Rangkaian Ekivalen dengan DCR, RDS(on), dan VF</h3></summary>
<p><strong>Brief:</strong> Memodelkan sakelar, dioda, dan induktor dengan parameter non-ideal agar estimasi tegangan serta rugi lebih realistis.</p>
<h4>Tujuan</h4>
<p>Menghubungkan komponen parasitik dengan penurunan tegangan, rugi konduksi, dan penyimpangan dari rasio konversi ideal.</p>
<h4>Poin bahasan</h4>
<ul><li>RDS(on) merepresentasikan resistansi sakelar MOSFET saat aktif.</li><li>DCR adalah resistansi lilitan induktor; VF adalah tegangan maju dioda.</li><li>Model rata-rata memberi estimasi awal, bukan pengganti simulasi atau pengukuran.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk buck asinkron, D adalah rasio kerja, I adalah arus induktor rata-rata, RDS(on) resistansi MOSFET, DCR resistansi induktor, dan VF tegangan maju dioda. Dengan riak kecil, tegangan keluaran kira-kira $V_o \approx D(V_{in}-IR_{DS(on)})-(1-D)V_F-I DCR$. Semua nilai resistansi dinyatakan dalam ohm. Sumber: Erickson &amp; Maksimović (2020), Bab 2–3; TI SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan model ideal untuk memperoleh D awal, lalu hitung jatuh tegangan pada setiap jalur arus. Untuk buck asinkron, MOSFET menghantar selama D dan dioda selama $1-D$. Rugi induktor dihitung dari arus RMS, bukan tegangan keluaran. Ulangi perhitungan bila perubahan rugi mengubah arus atau duty secara berarti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: buck 12 V ke 3,3 V, 2 A, $R_{DS(on)}=0,040\,\Omega$, DCR $=0,035\,\Omega$, dan $V_F=0,45$ V. Dengan riak diabaikan, persamaan memberi $3,3=D(12-2(0,040))-(1-D)0,45-2(0,035)$, sehingga $D=3,815/12,37=0,3084$. Verifikasi substitusi: $0,3084(11,92)-0,6916(0,45)-0,07\approx3,300$ V. Latihan: hitung jatuh tegangan bila DCR naik menjadi 50 mΩ pada duty tetap.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan kapasitansi parasitik, dead time, serta perubahan parameter akibat suhu. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Model ini menjadi dasar anggaran rugi pada subbab B dan estimasi suhu pada D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap MOSFET selalu memiliki jatuh tegangan tetap seperti dioda, atau memakai nilai resistansi sakelar pada suhu ruang tanpa koreksi.</p>
</details>
<details>
<summary><h3>B. Anggaran Rugi Daya Lengkap</h3></summary>
<p><strong>Brief:</strong> Menyusun rugi konverter dari jalur konduksi, transisi switching, penggerak gate, inti, dan konsumsi kendali.</p>
<h4>Tujuan</h4>
<p>Mengestimasi daya masuk dan efisiensi dengan memisahkan sumber rugi yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi konduksi mencakup MOSFET, dioda, dan DCR induktor.</li><li>Rugi switching bergantung pada tegangan, arus, waktu transisi, dan frekuensi.</li><li>Gate drive, inti magnetik, serta arus diam tetap mengambil daya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_{cond}$ adalah rugi konduksi, $P_{sw}$ rugi transisi, $Q_g$ muatan gate, $V_g$ tegangan penggerak, $P_{core}$ rugi inti, dan $P_q$ daya diam kendali. Untuk buck asinkron, pendekatan konduksi ialah $D I^2R_{DS(on)}+(1-D)I V_F+I^2DCR$. Sumber: Erickson &amp; Maksimović (2020), Bab 6–8; TI SLVA477B; MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan rugi tanpa menghitung komponen yang sama dua kali. Perkiraan hard-switching: $P_{sw}\approx \frac12 V_{in}I(t_r+t_f)f_{sw}$; gate drive: $P_g=Q_gV_gf_{sw}$. Tambahkan rugi inti dari data atau model inti yang sesuai dan $P_q\approx V_{in}I_q$. Efisiensi ialah $P_o/(P_o+\sum P_{loss})$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gunakan buck 12 V ke 3,3 V, 2 A dengan parameter subbab A dan $f_{sw}=400$ kHz. Ambil $D=0,275$, $t_r+t_f=40$ ns, $Q_g=10$ nC, $V_g=5$ V, $P_{core}=0,08$ W, serta $I_q=5$ mA. Rugi MOSFET $=0,275(4)(0,040)=0,044$ W; dioda $=0,725(2)(0,45)=0,6525$ W; DCR $=4(0,035)=0,14$ W; switching $=0,096$ W; gate $=0,020$ W; diam $=0,060$ W. Total $=1,0925$ W; $\eta=6,6/(6,6+1,0925)=85,8\%$. Penjumlahan dan pembagian terverifikasi. Latihan: hitung ulang saat $P_{core}=0,12$ W.</p>
<h4>Batas Cakupan</h4>
<p>Angka switching dan inti adalah asumsi estimasi, bukan nilai universal; inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Hasil anggaran menjadi data untuk kurva efisiensi dan perhitungan termal.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan arus diam, menyamakan arus rata-rata dengan RMS untuk semua rugi, atau memakai frekuensi nominal tanpa memperhitungkan kondisi operasi.</p>
</details>
<details>
<summary><h3>C. Penurunan Kurva Efisiensi vs Arus Beban</h3></summary>
<p><strong>Brief:</strong> Menurunkan efisiensi sebagai fungsi arus dengan membedakan rugi yang berubah terhadap beban dan rugi tetap.</p>
<h4>Tujuan</h4>
<p>Menginterpretasikan kurva efisiensi dan mengenali arus beban saat konverter mencapai efisiensi puncak.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi resistif meningkat kira-kira sebanding kuadrat arus.</li><li>Rugi dioda dan switching dapat meningkat mendekati sebanding arus.</li><li>Rugi diam relatif tetap sehingga dominan pada beban ringan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_o$ adalah arus keluaran, $V_o$ tegangan keluaran, dan $P_0$ rugi yang relatif tetap. Model pendekatan $P_{loss}=P_0+aI_o+bI_o^2$ memuat rugi tetap, rugi proporsional arus, dan rugi resistif; koefisiennya harus diturunkan dari komponen serta kondisi ukur. Sumber: Erickson &amp; Maksimović (2020), Bab 7–8; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap arus uji, hitung $P_o=V_oI_o$, evaluasi rugi tiap komponen, lalu gunakan $\eta(I_o)=P_o/[P_o+P_{loss}(I_o)]$. Buat tabel pada beberapa titik arus, termasuk beban ringan dan nominal. Jika tersedia pengukuran efisiensi, gunakan selisih daya masuk-keluar untuk mengkalibrasi koefisien, bukan mencampur hasil pada tegangan masukan berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: gunakan model ilustratif $P_{loss}=0,10+0,15I_o+0,035I_o^2$ W pada $V_o=3,3$ V. Pada 2 A, rugi $=0,10+0,30+0,14=0,54$ W, sehingga $\eta=6,6/7,14=92,44\%$. Pada 0,2 A, rugi $=0,10+0,03+0,0014=0,1314$ W dan $\eta=0,66/0,7914=83,40\%$. Kedua hasil diperoleh langsung dari persamaan. Latihan: tentukan efisiensi pada 1 A dan jelaskan kontribusi $P_0$.</p>
<h4>Batas Cakupan</h4>
<p>Model polinomial bukan hukum universal dan tidak memasukkan batas arus atau perubahan mode kendali secara eksplisit. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Kurva ini menghubungkan anggaran rugi subbab B dengan pemilihan strategi beban ringan pada E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap efisiensi tetap pada semua arus, atau membandingkan kurva dari tegangan masukan dan suhu yang berbeda.</p>
</details>
<details>
<summary><h3>D. Kenaikan Suhu Komponen dan Estimasi Junction Temperature</h3></summary>
<p><strong>Brief:</strong> Mengubah rugi daya menjadi estimasi suhu sambungan dan memeriksa batas termal komponen.</p>
<h4>Tujuan</h4>
<p>Memperkirakan suhu junction MOSFET atau dioda dari daya rugi dan resistansi termal jalur menuju lingkungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi komponen menjadi sumber panas lokal.</li><li>Resistansi termal bergantung kemasan, papan, tembaga, dan aliran udara.</li><li>Perhitungan adalah estimasi keadaan tunak, bukan pengganti validasi termal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$T_j$ adalah suhu junction, $T_a$ suhu lingkungan, $P_d$ daya disipasi komponen, dan $\theta_{JA}$ resistansi termal junction-ke-ambien. Estimasi sederhana ialah $T_j=T_a+P_d\theta_{JA}$. Bila datasheet memberi $\theta_{JC}$ dan terdapat jalur termal terdefinisi ke casing, gunakan model lintasan termal yang sesuai, bukan mencampur parameter. Sumber: Erickson &amp; Maksimović (2020), Bab 9; TI LM2576xx Series Datasheet, SNVS107G, rev. Maret 2023.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan rugi per komponen, bukan hanya rugi total konverter. Pilih resistansi termal yang sesuai dengan kondisi pemasangan pada datasheet, hitung $T_j$, lalu bandingkan dengan batas operasi serta margin desain. Untuk komponen pada PCB, nilai $\theta_{JA}$ sangat dipengaruhi luas tembaga dan tata letak; ukur suhu setelah mencapai kesetimbangan termal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika MOSFET disipasi 0,30 W pada papan dengan $\theta_{JA}=60$ °C/W dan lingkungan 40 °C, maka kenaikan suhu $=0,30(60)=18$ °C dan $T_j=58$ °C. Substitusi terverifikasi secara aritmetika. Latihan: hitung suhu bila rugi naik menjadi 0,45 W dan jelaskan pengaruh penurunan $\theta_{JA}$ menjadi 45 °C/W.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi tidak memodelkan transien termal, kopling panas antarkomponen, ataupun variasi produksi. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Estimasi termal memeriksa apakah optimasi rugi pada subbab E dapat diterapkan tanpa melampaui batas komponen.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan $\theta_{JA}$ tanpa memperhatikan kondisi PCB datasheet, atau menyamakan suhu permukaan kemasan dengan suhu junction.</p>
</details>
<details>
<summary><h3>E. Optimasi Efisiensi pada Beban Nominal dan Beban Ringan</h3></summary>
<p><strong>Brief:</strong> Memilih kompromi desain yang mengurangi rugi pada beban nominal tanpa mengabaikan konsumsi saat beban ringan.</p>
<h4>Tujuan</h4>
<p>Mengarahkan pemilihan frekuensi, komponen, dan mode operasi berdasarkan profil beban nyata.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada beban nominal, resistansi sakelar, DCR, dan rugi switching perlu ditimbang bersama.</li><li>Pada beban ringan, arus diam dan energi switching dapat mendominasi.</li><li>Mode pulse-skipping atau PFM dapat mengurangi rugi, tetapi menambah riak atau derau.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$f_{sw}$ adalah frekuensi switching, $I_q$ arus diam, dan DCM adalah mode konduksi tak kontinu. Menurunkan frekuensi dapat mengurangi rugi switching serta gate drive, tetapi dapat memperbesar riak atau induktor yang diperlukan. Pilihan MOSFET ber-RDS(on) rendah juga dapat menambah muatan gate. Sumber: Erickson &amp; Maksimović (2020), Bab 8–10; TI SLVA477B; MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan anggaran rugi pada titik beban nominal dan ringan. Bandingkan pengaruh perubahan RDS(on), DCR, $Q_g$, $f_{sw}$, serta $I_q$ dengan rumus subbab B. Untuk penggunaan berprofil beban, hitung efisiensi energi berbobot waktu, bukan hanya efisiensi puncak. Pastikan batas riak, respons transien, suhu, dan rentang tegangan tetap terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada buck 12 V ke 3,3 V, 2 A, 400 kHz, perkiraan $P_{sw}=0,096$ W dan $P_g=0,020$ W berdasarkan asumsi subbab B. Jika frekuensi diturunkan menjadi 300 kHz, kedua rugi menjadi 0,072 W dan 0,015 W; penghematan terhitung $0,029$ W. Pengurangan ini tidak membuktikan efisiensi total naik bila rugi lain atau riak berubah. Latihan: bandingkan manfaat pengurangan $I_q$ dari 5 mA ke 2 mA pada masukan 12 V.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi harus mengikuti batas datasheet dan validasi rangkaian; tidak mencakup rancangan inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan model, anggaran rugi, kurva efisiensi, dan batas suhu menjadi keputusan desain.</p>
<h4>Kesalahan umum</h4>
<p>Mengejar efisiensi nominal saja, mengabaikan rugi diam saat siaga, atau menurunkan frekuensi tanpa memeriksa riak dan respons transien.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pemodelan Rata-Rata Sinyal Kecil dan Stabilitas Umpan Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model dinamik rata-rata, fungsi alih, dan kestabilan umpan balik konverter DC-DC buck, boost, serta buck-boost dalam kondisi operasi yang ditetapkan; pembahasan inverter AC diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Linierisasi di Sekitar Titik Kerja Tunak (Perturbasi Kecil)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan cara memperoleh model sinyal kecil dari persamaan rata-rata konverter di sekitar titik kerja tunaknya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memisahkan nilai tunak dari perturbasi kecil dan membentuk model linier lokal untuk analisis respons serta umpan balik.</p>
<h4>Poin bahasan</h4>
<ul><li>Rata-rata keadaan sakelar selama satu periode pensaklaran.</li><li>Pemisahan variabel menjadi komponen tunak dan perturbasi.</li><li>Validitas model linier untuk perubahan kecil di sekitar titik kerja.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk keadaan $x$, masukan $u$, dan rasio kerja $d$, tulis $x=X+\hat{x}$, $u=U+\hat{u}$, dan $d=D+\hat{d}$; huruf besar menyatakan nilai tunak, sedangkan tanda topi menyatakan perturbasi. Persamaan rata-rata umum berbentuk $\dot{x}=f(x,u,d)$. Linierisasi memakai Jacobian pada titik $(X,U,D)$ dan mengabaikan suku hasil kali perturbasi. Sumber: Erickson &amp; Maksimović (2020), Bab 7–9; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Titik tunak memenuhi $f(X,U,D)=0$. Setelah substitusi, buang suku orde dua seperti $\hat{x}\hat{d}$; diperoleh $\dot{\hat{x}}=A\hat{x}+B_u\hat{u}+B_d\hat{d}$. Untuk keluaran $y=g(x,u,d)$, linearisasi menghasilkan $\hat{y}=C\hat{x}+D_u\hat{u}+D_d\hat{d}$. Fungsi alih dihitung dari model ini dengan kondisi awal nol, bukan dari nilai tunak saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada buck ideal CCM, $L\dot{i}_L=dV_g-v_o$ dan $C\dot{v}_o=i_L-v_o/R$. Dengan $V_g=12$ V, $D=0{,}5$, $R=6\,\Omega$, titik tunaknya $V_o=6$ V dan $I_L=1$ A. Suku perturbasi pertama memberi $L\dot{\hat{i}}_L=V_g\hat{d}+D\hat{v}_g-\hat{v}_o$ serta $C\dot{\hat{v}}_o=\hat{i}_L-\hat{v}_o/R$. Verifikasi: $D V_g=6$ V dan $V_o/R=1$ A. Latihan: ulangi untuk perubahan beban kecil.</p>
<h4>Batas Cakupan</h4>
<p>Model mengasumsikan operasi CCM dan perubahan kecil; batas CCM serta dinamika pensaklaran rinci berada di luar linierisasi ini. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Model keadaan hasil subbab ini menjadi dasar fungsi alih buck pada B dan analisis kompensasi pada E.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur nilai tunak dengan perturbasi, menghilangkan faktor $V_g$ pada masukan kendali, atau memakai model CCM ketika konverter memasuki DCM.</p>
</details>

<details>
<summary><h3>B. Fungsi Alih Kontrol-ke-Keluaran Buck $G_{vd}(s)$ (Orde Dua LC)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan fungsi alih buck dari perturbasi rasio kerja ke tegangan keluaran, termasuk efek ESR kapasitor.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali pasangan pole LC, menghitung frekuensi resonansi, dan menilai peran beban serta ESR pada bentuk fungsi alih.</p>
<h4>Poin bahasan</h4>
<ul><li>Model buck ideal CCM dan fungsi alih kontrol-ke-keluaran.</li><li>Frekuensi resonansi LC beserta redaman beban.</li><li>Perluasan model untuk ESR kapasitor keluaran.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$G_{vd}(s)=\hat{v}_o(s)/\hat{d}(s)$ adalah fungsi alih kontrol-ke-keluaran; $V_g$ ialah masukan tunak, $L$ induktansi, $C$ kapasitansi, $R$ beban, dan $r_C$ ESR kapasitor. Untuk buck ideal CCM, $G_{vd}(s)=V_g/(LCs^2+(L/R)s+1)$. Sumber: Erickson &amp; Maksimović (2020), Bab 7–8; TI (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi resonansi tak teredam ialah $f_0=1/(2\pi\sqrt{LC})$. Dengan ESR, model rangkaian buck menjadi $G_{vd}(s)=V_gR(1+s r_C C)/[LC(R+r_C)s^2+(L+Rr_C C)s+R]$. Hitung pole dari penyebut dan nol ESR dari $f_{ESR}=1/(2\pi r_C C)$. Bentuk ideal berguna untuk perkiraan; model ESR lebih sesuai saat menilai respons fasa frekuensi tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $L=22\,\mu$H, $C=47\,\mu$F, $r_C=50$ m$\Omega$, dan $R=5\,\Omega$. Maka $LC=1{,}034\times10^{-9}$ s$^2$, sehingga $f_0=1/[2\pi\sqrt{1{,}034\times10^{-9}}]=4{,}95$ kHz. Selanjutnya $r_CC=2{,}35\,\mu$s, sehingga $f_{ESR}=1/(2\pi\cdot2{,}35\,\mu\mathrm{s})=67{,}7$ kHz. Verifikasi: $f_{ESR}/f_0\approx13{,}7$. Latihan: tentukan perubahan $f_0$ bila $C$ digandakan.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan model komponen terkumpul dan CCM; parasitik tata letak serta DCM tidak dimasukkan. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Pasangan pole LC menentukan kebutuhan bandwidth dan margin fasa yang dibahas pada E; nol ESR dijelaskan pada D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $1/(LC)$ sebagai frekuensi dalam hertz, mengabaikan akar kuadrat, atau menyamakan frekuensi resonansi dengan frekuensi persilangan penguatan.</p>
</details>

<details>
<summary><h3>C. Right-Half-Plane Zero (RHPZ) pada Boost dan Buck-Boost</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerangkan nol setengah bidang kanan yang membatasi bandwidth kendali boost dan buck-boost dalam CCM.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memperkirakan lokasi RHPZ dan menjelaskan mengapa respons awal keluaran berlawanan arah dengan perubahan kendali.</p>
<h4>Poin bahasan</h4>
<ul><li>Jalur langsung dan jalur energi melalui induktor.</li><li>Ketergantungan lokasi RHPZ pada beban, rasio kerja, dan induktansi.</li><li>Pembatasan bandwidth serta konsekuensi bagi kompensasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>RHPZ adalah nol fungsi alih yang terletak pada sumbu real positif bidang Laplace. Pada boost, kenaikan rasio kerja mula-mula memperpanjang waktu sakelar menyala dan mengurangi energi yang segera sampai ke keluaran; tegangan keluaran awalnya turun, meskipun keadaan tunak akhirnya naik. Pada buck-boost berlaku perilaku nonminimum-phase serupa. Sumber: Erickson &amp; Maksimović (2020), Bab 8–10; TI (2014), SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk boost ideal CCM, frekuensi sudut RHPZ ialah $\omega_{z,RHP}=R(1-D)^2/L$, sehingga $f_{z,RHP}=R(1-D)^2/(2\pi L)$. Bentuk ideal buck-boost CCM memiliki ketergantungan yang sama pada $R$, $D$, dan $L$. Tentukan titik kerja, hitung lokasi nol, lalu pilih frekuensi persilangan jauh di bawah RHPZ; margin yang memadai perlu diverifikasi pada seluruh rentang masukan dan beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: boost CCM dengan $R=20\,\Omega$, $D=0{,}5$, dan $L=100\,\mu$H memberi $\omega_{z,RHP}=20(0{,}5)^2/(100\,\mu\mathrm{H})=50\,000$ rad/s, atau $f_{z,RHP}=7{,}96$ kHz. Verifikasi: $50\,000/(2\pi)=7\,958$ Hz. Nol berada di RHP, sehingga tidak dapat dibatalkan seperti nol minimum-phase tanpa risiko. Latihan: hitung frekuensi nol untuk $D=0{,}6$ pada nilai lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Rumus adalah pendekatan ideal CCM; parasitik, mode konduksi terputus, dan perubahan topologi memerlukan model tersendiri. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>RHPZ membatasi pemilihan bandwidth pada E, sedangkan penurunan fungsi alih rata-rata terkait dengan A dan B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap RHPZ menambah fasa, menempatkannya pada frekuensi tetap saat beban berubah, atau merancang persilangan dekat maupun di atas nol tersebut.</p>
</details>

<details>
<summary><h3>D. Pengaruh ESR Zero Kapasitor Keluaran terhadap Fasa</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan ESR kapasitor keluaran dengan lokasi nol dan perubahan fasa pada respons konverter.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung frekuensi ESR zero dan menjelaskan kontribusinya terhadap fasa serta batas validitas model komponen.</p>
<h4>Poin bahasan</h4>
<ul><li>Model kapasitor ideal yang diseri dengan ESR.</li><li>Nol ESR pada fungsi alih tegangan buck.</li><li>Perubahan respons fasa dan pengaruh pemilihan kapasitor.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>ESR, $r_C$, adalah resistansi seri ekuivalen kapasitor keluaran. Impedansi kapasitor nyata dalam model sederhana ialah $r_C+1/(sC)$; pembilang fungsi alih menghasilkan faktor $(1+s r_C C)$. Nolnya berada pada $s=-1/(r_C C)$, yaitu di setengah bidang kiri, sehingga memberikan kontribusi fasa positif menuju maksimum sekitar $90^\circ$ pada frekuensi yang jauh di atas nol. Sumber: Erickson &amp; Maksimović (2020), Bab 7–8; TI (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi nol ESR adalah $f_{ESR}=1/(2\pi r_C C)$. Untuk faktor $1+s/\omega_z$, kontribusi fasanya $\phi_z=\tan^{-1}(\omega/\omega_z)$, dengan $\omega_z=1/(r_C C)$. Ukur atau ambil ESR dari spesifikasi komponen pada kondisi relevan, hitung nol, lalu evaluasi kontribusinya di sekitar frekuensi persilangan. ESR kecil menggeser nol ke frekuensi lebih tinggi; kapasitansi lebih besar menggesernya lebih rendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $r_C=50$ m$\Omega$ dan $C=47\,\mu$F, $r_CC=2{,}35\,\mu$s dan $f_{ESR}=67{,}7$ kHz. Pada $f=67{,}7$ kHz, rasio frekuensi terhadap nol adalah satu, sehingga $\phi_z=\tan^{-1}(1)=45^\circ$. Verifikasi ini berlaku untuk faktor nol saja, bukan fasa total plant yang juga dipengaruhi pole LC. Latihan: hitung fasa nol pada 20 kHz.</p>
<h4>Batas Cakupan</h4>
<p>Model satu ESR mengabaikan induktansi parasitik kapasitor dan variasi ESR terhadap suhu serta frekuensi. Inverter AC Buku 21 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Nol ESR dapat membantu fasa plant buck, tetapi tidak menghapus kebutuhan memeriksa margin fasa pada E.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut ESR zero sebagai RHPZ, menganggap kontribusi fasa berlaku tanpa batas pada rangkaian nyata, atau memakai ESR nominal tanpa memeriksa kondisi pengukuran.</p>
</details>

<details>
<summary><h3>E. Kriteria Margin Fasa (45–60 Derajat) dan Margin Penguatan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan cara membaca margin kestabilan loop dan mengaitkannya dengan pilihan bandwidth serta variasi operasi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan margin fasa dan margin penguatan dari respons loop terbuka serta menilai apakah hasilnya memenuhi sasaran desain.</p>
<h4>Poin bahasan</h4>
<ul><li>Frekuensi persilangan penguatan dan persilangan fasa.</li><li>Rentang sasaran margin fasa 45–60 derajat.</li><li>Pengaruh RHPZ, beban, dan variasi komponen pada margin.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penguatan loop terbuka ialah $T(s)=G_c(s)G_{vd}(s)H(s)$, dengan $G_c$ kompensator dan $H$ jalur umpan balik. Margin fasa adalah tambahan fasa yang diperlukan saat $|T(j\omega_c)|=1$ agar fasa mencapai $-180^\circ$. Margin penguatan adalah faktor penguatan yang diperlukan saat fasa mencapai $-180^\circ$ agar magnitudo menjadi satu. Sumber: Erickson &amp; Maksimović (2020), Bab 12; Hart (2011), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada persilangan penguatan $\omega_c$, $PM=180^\circ+\angle T(j\omega_c)$. Pada persilangan fasa $\omega_{180}$, $GM_{dB}=-20\log_{10}|T(j\omega_{180})|$. Sasaran praktis margin fasa 45–60 derajat memberi ruang terhadap keterlambatan dan variasi; margin penguatan harus positif. Evaluasi beberapa kondisi masukan dan beban, lalu periksa respons waktu agar overshoot dan waktu tunak tetap sesuai spesifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila pada persilangan penguatan fasa loop adalah $-125^\circ$, maka $PM=180^\circ-125^\circ=55^\circ$, berada dalam sasaran 45–60 derajat. Jika pada persilangan fasa magnitudo $|T|=0{,}25$, maka $GM=1/0{,}25=4$, atau $20\log_{10}(4)=12{,}04$ dB. Verifikasi: kenaikan penguatan empat kali membawa magnitudo ke satu. Latihan: tentukan PM saat fasa persilangan bernilai $-140^\circ$.</p>
<h4>Batas Cakupan</h4>
<p>Margin dari model kecil-sinyal tidak menjamin kinerja saat saturasi, pembatas arus, atau transien besar. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Plant buck pada B, nol ESR pada D, dan RHPZ pada C menentukan bentuk loop yang dinilai dengan kriteria subbab ini.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung PM pada frekuensi selain persilangan penguatan, mengabaikan banyak persilangan, atau menyimpulkan kestabilan dari satu titik operasi saja.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Pengontrol PWM Mode Tegangan dan Mode Arus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kendali PWM dan kompensasi pada konverter DC-DC buck, boost, dan buck-boost; pembahasan dibatasi pada pengaturan tegangan keluaran, bukan konversi DC-AC atau inverter AC yang diserahkan ke Buku 21.</p>

<details>
<summary><h3>A. Prinsip Kendali Mode Tegangan (Voltage-Mode Control)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan pembentukan sinyal PWM melalui galat tegangan keluaran.</p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana umpan balik tegangan mengatur duty cycle dan mengenali peran kompensator serta ramp pembawa.</p>
<h4>Poin bahasan</h4>
<ul><li>Tegangan referensi, pembagi umpan balik, dan penguat galat.</li><li>Komparator PWM dan ramp gigi gergaji.</li><li>Pengaruh dinamika tahap daya terhadap kestabilan lup.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengendali mode tegangan membandingkan tegangan umpan balik $v_{fb}$ dengan referensi $V_{ref}$. Penguat galat menghasilkan $v_c$, lalu komparator membandingkannya dengan ramp $v_r$ untuk menentukan duty cycle $D$. Untuk ramp dari nol sampai $V_r$, pendekatan idealnya $D=v_c/V_r$ selama sinyal tidak mencapai batas. Pengendali hanya mengamati tegangan, bukan arus induktor setiap siklus. Sumber: Erickson &amp; Maksimović (2020), Bab 7–9; TI, LM2576xx Datasheet, SNVS107G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $V_{ref}$ dan rasio pembagi sehingga $v_{fb}=V_{ref}$ pada tegangan keluaran sasaran. Bandingkan galat $e=V_{ref}-v_{fb}$ dengan ramp melalui penguat galat dan kompensator. Untuk buck ideal, $V_o=DV_{in}$; jadi titik kerja awal $D=V_o/V_{in}$. Analisis kestabilan tetap memerlukan model tahap daya, termasuk pole LC dan zero yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: buck ideal dengan $V_{in}=20$ V dan $V_o=5$ V memerlukan $D=5/20=0{,}25$, atau 25%; hasil terverifikasi dari $DV_{in}=0{,}25(20)=5$ V. Latihan: hitung duty untuk $V_{in}=18$ V dan $V_o=6$ V, lalu jelaskan pengaruh perubahan beban pada umpan balik.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kendali PWM mode tegangan; desain rinci filter, proteksi, dan pemilihan komponen bukan sasaran utama. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding bagi kendali mode arus pada Subbab B dan landasan pembahasan kompensator pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap duty ideal menjamin regulasi saat rugi-rugi hadir, atau menyamakan ramp PWM dengan ramp arus induktor.</p>
</details>

<details>
<summary><h3>B. Prinsip Kendali Mode Arus Puncak (Peak Current-Mode Control)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguraikan kendali yang membatasi arus puncak induktor pada setiap siklus PWM.</p>
<h4>Tujuan</h4>
<p>Membedakan lup arus dalam dan lup tegangan luar serta memahami bagaimana sinyal arus memengaruhi saat sakelar dimatikan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengindraan arus induktor atau sakelar.</li><li>Komparator arus dan latch PWM.</li><li>Batas pengindraan, noise, dan kebutuhan kompensasi kemiringan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kendali mode arus puncak, sakelar dinyalakan pada awal periode dan dimatikan ketika sinyal arus terindra mencapai perintah $v_c$. Sinyal terindra dapat ditulis $v_i=R_s i_L$, dengan $R_s$ sebagai penguatan pengindraan efektif dan $i_L$ arus induktor. Lup tegangan luar mengatur nilai perintah arus; lup arus dalam bertindak setiap siklus. Sumber: Erickson &amp; Maksimović (2020), Bab 8–9; Hart (2011), Bab 6–7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk induktor, kemiringan arus saat sakelar aktif adalah $m_1=(V_L/L)$. Tentukan ambang arus puncak dari perintah pengendali dan penguatan pengindraan, lalu bandingkan terhadap arus terukur. Duty tidak lagi ditentukan langsung hanya oleh penguat galat tegangan. Terapkan batas arus dan blanking sesuai rancangan agar transien sakelar tidak memicu pemadaman palsu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $R_s=0{,}10$ V/A dan ambang komparator $v_c=0{,}80$ V, arus puncak nominal adalah $i_{pk}=v_c/R_s=8$ A; verifikasi $0{,}10(8)=0{,}80$ V. Latihan: hitung ambang tegangan untuk batas puncak 6 A dengan penguatan yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengabaikan offset, toleransi, dan blanking; nilai praktis harus mengikuti datasheet pengendali. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Kendali arus memberi respons cepat terhadap perubahan arus; Subbab C membahas osilasi subharmonik yang dapat muncul pada duty tinggi.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus puncak dengan arus rata-rata, atau mengabaikan noise pada sinyal pengindraan sehingga komparator berpindah terlalu dini.</p>
</details>

<details>
<summary><h3>C. Instabilitas Subharmonik untuk D &gt; 0,5 dan Kompensasi Kemiringan (Slope Compensation)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan osilasi antarsiklus pada kendali arus puncak dan cara menekannya.</p>
<h4>Tujuan</h4>
<p>Mengenali kondisi subharmonik dan menghitung kemiringan kompensasi dari parameter tahap daya.</p>
<h4>Poin bahasan</h4>
<ul><li>Gangguan arus yang bergantian membesar dan mengecil antarsiklus.</li><li>Hubungan kestabilan sampel dengan duty cycle.</li><li>Penambahan ramp pada sinyal komparator arus.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Subharmonik ialah osilasi arus yang berulang dalam lebih dari satu periode switching. Untuk kendali puncak ideal tanpa kompensasi, gangguan antarsiklus mereda saat $D\lt0{,}5$, tetapi dapat membesar saat $D\gt0{,}5$. Definisikan $m_1$ sebagai kemiringan naik arus induktor, $m_2$ sebagai besar kemiringan turun, dan $m_a$ sebagai kemiringan kompensasi yang dirujuk ke satuan arus. Sumber: Erickson &amp; Maksimović (2020), Bab 8–9; TI, SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk boost ideal, $D=1-V_{in}/V_o$, $m_1=V_{in}/L$, dan $m_2=(V_o-V_{in})/L$. Kriteria kestabilan dengan ramp kompensasi adalah $m_a\gt(m_2-m_1)/2$ ketika ruas kanan positif. Prosedurnya: hitung duty, tentukan kedua kemiringan, lalu pilih ramp dengan margin dan pastikan skala tegangan pengindraan konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=12$ V, $V_o=24$ V, $L=15$ µH, $f_{sw}=500$ kHz memberi $T_s=2$ µs, $D=0{,}5$, serta $m_1=m_2=12/15=0{,}8$ A/µs. Batas rumus tepat di ambang ini adalah $m_a\gt0$; pilihan konservatif setengah kemiringan turun ialah $0{,}4$ A/µs. Pada operasi dengan $D\gt0{,}5$, hitung ulang kemiringan dan syarat. Latihan: cari $m_1,m_2$ untuk $V_{in}=10$ V, $V_o=24$ V, $L=20$ µH.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengasumsikan konverter ideal dan arus kontinu; rugi-rugi mengubah duty serta kemiringan aktual. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Hasilnya menentukan ramp pada komparator arus dan memengaruhi kestabilan yang dibahas pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kemiringan dalam A/µs untuk ramp berskala volt tanpa memasukkan penguatan sensor, atau menganggap contoh pada $D=0{,}5$ sudah menunjukkan kondisi $D\gt0{,}5$.</p>
</details>

<details>
<summary><h3>D. Jaringan Kompensator Tipe II dan Tipe III Secara Ringkas</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan jaringan kompensasi yang membentuk penguatan dan fase lup tegangan.</p>
<h4>Tujuan</h4>
<p>Mengenali fungsi pole dan zero kompensator serta memilih struktur awal berdasarkan dinamika tahap daya.</p>
<h4>Poin bahasan</h4>
<ul><li>Tipe II menyediakan integrasi, zero, dan pole frekuensi tinggi.</li><li>Tipe III menyediakan dua zero dan dua pole selain integrasi.</li><li>Penempatan frekuensi harus mempertimbangkan respons tahap daya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompensator mengolah galat tegangan untuk membentuk fungsi alih lup. Tipe II lazim dinyatakan memiliki satu integrator, satu zero, dan satu pole frekuensi tinggi; tipe III menambahkan satu zero dan satu pole untuk memberi keluwesan fase lebih besar. Frekuensi silang $f_c$ ialah frekuensi saat magnitudo penguatan lup terbuka mencapai satu. Struktur yang tepat bergantung pada tahap daya dan mode kendali. Sumber: Erickson &amp; Maksimović (2020), Bab 7–10; TI, SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun fungsi alih lup sebagai hasil kali penguat modulator, kompensator, dan tahap daya. Pilih $f_c$ di bawah frekuensi switching dengan margin yang sesuai; tempatkan zero untuk membantu fase di sekitar wilayah silang, lalu pole frekuensi tinggi untuk membatasi noise. Tipe III dapat membantu tahap dengan dua pole dominan, tetapi lebih peka terhadap toleransi dan tata letak. Verifikasi respons lup melalui model dan pengukuran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $f_{sw}=100$ kHz dan sasaran awal $f_c=f_{sw}/10$, maka $f_c=10$ kHz; verifikasi $10/100=0{,}1$. Angka ini hanya titik awal, bukan bukti kestabilan, karena fase dan gain tahap daya belum dihitung. Latihan: jelaskan data yang diperlukan sebelum memilih tipe kompensator buck.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak memberi nilai komponen universal; perancangan rinci memerlukan model, rentang operasi, dan validasi. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Kompensator memengaruhi respons transien dan penolakan gangguan yang dibandingkan pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan zero dan pole hanya dari frekuensi switching, tanpa memperhitungkan pole, zero, dan beban tahap daya.</p>
</details>

<details>
<summary><h3>E. Perbandingan Respons Transien, Penolakan Line, dan Kebisingan</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan konsekuensi praktis kedua mode kendali terhadap perubahan beban, masukan, dan noise.</p>
<h4>Tujuan</h4>
<p>Menghubungkan struktur kendali dengan kecepatan pemulihan, sensitivitas gangguan masukan, dan ketahanan terhadap kebisingan.</p>
<h4>Poin bahasan</h4>
<ul><li>Respons transien beban dan perubahan tegangan masukan.</li><li>Penolakan line melalui lup umpan balik.</li><li>Noise pengindraan arus dan noise komparator PWM.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Respons transien adalah perubahan keluaran terhadap gangguan sebelum kembali ke keadaan tunak. Penolakan line menyatakan kemampuan mengurangi pengaruh perubahan $V_{in}$ pada $V_o$. Kendali mode arus memiliki lup arus dalam yang dapat mempercepat respons terhadap perubahan beban, sedangkan mode tegangan mengandalkan pengolahan galat keluaran. Kebisingan dapat berasal dari switching, jalur pengindraan, dan tata letak. Sumber: Erickson &amp; Maksimović (2020), Bab 7–10; Mohan, Undeland, &amp; Robbins (2003), Bab 7, 10, 29.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur perubahan keluaran sebagai $\Delta V_o$ setelah gangguan terdefinisi, lalu catat waktu pemulihan dan overshoot. Untuk line regulation, gunakan $\Delta V_o/\Delta V_{in}$ pada kondisi beban tetap. Bandingkan kedua mode pada tahap daya dan kompensasi yang setara. Redam noise dengan jalur pengindraan pendek, penyaringan yang tidak mengganggu respons, serta penempatan komponen sesuai panduan pengendali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: perubahan masukan 2 V menghasilkan perubahan keluaran 0,10 V pada keadaan tunak; rasio penolakan terukur ialah $\Delta V_o/\Delta V_{in}=0{,}10/2=0{,}05$ V/V, atau 50 mV/V. Hasil konsisten dengan perubahan keluaran 0,10 V untuk setiap 2 V masukan. Latihan: rancang pengukuran transien beban yang dapat dibandingkan antar-mode.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan bersifat kualitatif dan prosedural; hasil bergantung pada kompensasi, tata letak, serta batas pengendali. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan pemilihan mode, kompensasi, serta perhatian terhadap noise dari Subbab A sampai D.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan pengendali dengan frekuensi silang atau beban berbeda, lalu mengatribusikan seluruh selisih hasil kepada mode kendalinya.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Perancangan Praktis dengan IC LM2576 (52 kHz, 3 A)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan komponen, perhitungan, dan batas penerapan LM2576 untuk konverter DC-DC; pembahasan inverter AC tidak dicakup dan diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Arsitektur Internal, Varian Tetap/ADJ, dan Batas Operasi LM2576</h3></summary>
<p><strong>Brief:</strong> Mengenali blok utama, pilihan tegangan keluaran, dan batas kerja yang menentukan kelayakan LM2576.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah LM2576 sesuai untuk masukan, keluaran, arus, dan kondisi termal rancangan.</p>
<h4>Poin bahasan</h4>
<ul><li>IC mengintegrasikan sakelar daya, osilator 52 kHz, penguat galat, referensi, dan pembatas arus.</li><li>Varian tetap tersedia untuk 3,3 V, 5 V, 12 V, dan 15 V; varian ADJ memakai pembagi umpan balik eksternal.</li><li>Arus keluaran maksimum nominal 3 A bukan jaminan pada semua tegangan, suhu, induktor, dan tata letak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{in}$ adalah masukan, $V_o$ keluaran, dan $f_s$ frekuensi pensaklaran nominal. Datasheet menetapkan rentang masukan sampai 40 V untuk varian standar; batas selisih tegangan juga harus diperiksa pada mode khusus. Nilai absolut maksimum bukan titik operasi yang disarankan. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian 1, 5, dan 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih varian tetap bila tegangan tersedia cocok; selain itu, hitung pembagi ADJ. Verifikasi tegangan masukan minimum dan maksimum, arus sakelar, disipasi, suhu sambungan, serta kondisi transien terhadap tabel datasheet. Periksa pula rugi sakelar dan dioda; efisiensi tidak dapat dianggap 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rancangan 24 V ke 5 V memenuhi batas masukan 40 V datasheet dan dapat memakai LM2576-5.0 atau ADJ; pilihan akhir tetap bergantung pada arus, suhu, dan komponen. Latihan: nilai kelayakan masukan 36 V dengan keluaran 12 V dan beban 2 A, termasuk margin lonjakan.</p>
<h4>Batas Cakupan</h4>
<p>Analisis berfokus pada konverter DC-DC. Tidak mencakup inverter AC, kendali jala-jala, atau keselamatan peralatan AC; topik tersebut diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Varian ADJ memerlukan pembagi pada subbab B; frekuensi tetap menjadi dasar pemilihan induktor di subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus keluaran 3 A dengan arus sakelar, mengabaikan suhu, atau mengoperasikan IC tepat pada batas absolut maksimum.</p>
</details>

<details>
<summary><h3>B. Pembagi Tegangan Umpan Balik dan Toleransi Resistor</h3></summary>
<p><strong>Brief:</strong> Menghitung pembagi LM2576-ADJ dan menilai pengaruh toleransi komponen terhadap tegangan keluaran.</p>
<h4>Tujuan</h4>
<p>Menyusun nilai resistor yang praktis untuk keluaran 5 V serta memeriksa rancangan variasi 12 V, 2 A.</p>
<h4>Poin bahasan</h4>
<ul><li>Pin umpan balik ADJ mengatur keluaran terhadap referensi nominal $V_{FB}=1{,}23$ V.</li><li>Resistor bawah menghubungkan pin umpan balik ke ground; resistor atas menghubungkannya ke keluaran.</li><li>Toleransi resistor, toleransi referensi, arus bias, dan tata letak berkontribusi pada galat aktual.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_1$ adalah resistor dari keluaran ke pin umpan balik, sedangkan $R_2$ dari pin itu ke ground. Dengan arus bias diabaikan, $V_o=V_{FB}(1+R_2/R_1)$. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian 6.3 dan 7.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan $R_1$, lalu hitung $R_2=R_1(V_o/V_{FB}-1)$. Untuk resistor bertoleransi 1%, hitung batas rasio dengan $R_2$ maksimum dan $R_1$ minimum, lalu sebaliknya; gabungkan dengan batas referensi datasheet. Letakkan jaringan dekat pin dan gunakan jalur umpan balik yang tidak mengambil sinyal dari simpul sakelar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk 5 V, $R_1=1{,}00$ kΩ memberi $R_2=1{,}00(5/1{,}23-1)=3{,}065$ kΩ; pilihan 3,09 kΩ menghasilkan nominal $1{,}23(1+3{,}09)=5{,}0307$ V. Untuk 12 V, $R_2=8{,}756$ kΩ; pilihan 8,76 kΩ memberi $12{,}005$ V nominal. Arus beban 2 A tidak mengubah rumus pembagi. Latihan: hitung rentang keluaran untuk resistor 1% dan referensi datasheet.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini tidak menggantikan pengukuran regulasi beban, riak, maupun respons transien. Tidak membahas inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Setelan tegangan menjadi masukan perhitungan induktor, dioda, dan kapasitor pada subbab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menukar posisi resistor, memakai nilai nominal tanpa toleransi, atau menganggap tegangan keluaran aktual sama persis dengan hasil ideal.</p>
</details>

<details>
<summary><h3>C. Pemilihan Induktor Standar pada Frekuensi Tetap 52 kHz</h3></summary>
<p><strong>Brief:</strong> Menaksir riak arus buck dan memilih induktor standar dengan rating arus serta saturasi memadai.</p>
<h4>Tujuan</h4>
<p>Memilih nilai induktansi awal bagi rancangan 24 V ke 5 V menggunakan frekuensi LM2576 yang tetap.</p>
<h4>Poin bahasan</h4>
<ul><li>Riak arus induktor dipengaruhi oleh tegangan masukan, keluaran, induktansi, dan frekuensi.</li><li>Nilai standar berikutnya yang lebih besar dapat menurunkan riak, tetapi ukuran dan respons transien ikut berubah.</li><li>Arus saturasi harus melebihi arus puncak, bukan hanya arus beban rata-rata.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$D$ adalah rasio kerja ideal buck, dan $\Delta I_L$ riak puncak-ke-puncak induktor. Pendekatan ideal memberi $D\approx V_o/V_{in}$ dan $\Delta I_L=(V_{in}-V_o)D/(L f_s)$. Sumber: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 2 dan 6; Texas Instruments (2015), SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan riak sasaran, hitung $L$, lalu pilih nilai standar. Hitung ulang riak dengan nilai terpilih dan arus puncak $I_{L,pk}=I_o+\Delta I_L/2$. Verifikasi arus saturasi, arus RMS, resistansi lilitan, rugi inti, suhu, dan nilai induktansi pada arus kerja; gunakan juga grafik pemilihan induktor datasheet LM2576.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada 24 V ke 5 V, 3 A, ambil riak sasaran 0,9 A dan $f_s=52$ kHz. $D=5/24=0{,}20833$ dan $L=19(0{,}20833)/(0{,}9\cdot52000)=84{,}59$ µH. Pilih 100 µH; riak hitung ulang $=19(0{,}20833)/(100\,\mu H\cdot52000)=0{,}7612$ A dan puncak $=3{,}3806$ A. Latihan: ulangi pada masukan minimum rancangan.</p>
<h4>Batas Cakupan</h4>
<p>Model mengabaikan jatuh tegangan sakelar dan dioda; hasil akhir wajib diverifikasi memakai datasheet dan uji beban. Inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Induktor menentukan riak yang harus ditangani oleh dioda dan kapasitor pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih induktor berdasarkan µH saja, lupa arus puncak, atau menganggap frekuensi dapat diubah seperti pada pengendali PWM variabel.</p>
</details>

<details>
<summary><h3>D. Pemilihan Dioda Catch Schottky dan Kapasitor Elektrolit Low-ESR</h3></summary>
<p><strong>Brief:</strong> Memilih jalur arus bebas dan kapasitor keluaran berdasarkan tegangan, arus, riak, serta suhu.</p>
<h4>Tujuan</h4>
<p>Memastikan dioda dan kapasitor mampu bekerja dalam kondisi pensaklaran rancangan buck LM2576.</p>
<h4>Poin bahasan</h4>
<ul><li>Dioda catch menghantarkan arus induktor saat sakelar internal mati; Schottky membantu mengurangi rugi pemulihan.</li><li>Tegangan balik harus melampaui tegangan masukan maksimum beserta lonjakan yang terukur.</li><li>Kapasitor low-ESR menekan riak, tetapi rating arus riak, suhu, dan umur tetap harus diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_R$ adalah tegangan balik berulang dioda, $I_F$ arus maju, dan ESR resistansi seri ekuivalen kapasitor. Seri 1N5822 dan SS34 memiliki rating nominal berbeda; cocokkan nomor komponen dan datasheet pemasok sebelum penggunaan. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian 7.2; Erickson &amp; Maksimović (2020), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk buck, cek $V_R$ terhadap $V_{in,max}$ dan arus dioda rata-rata sekitar $I_o(1-D)$; periksa pula arus puncak dan disipasi $P_D$ dengan kurva termal. Untuk kapasitor, taksir riak konduktif melalui ESR dan riak kapasitif melalui $\Delta V_C\approx\Delta I_L/(8f_s C)$. Gunakan batas riak datasheet IC dan rating kapasitor, bukan hanya nilai kapasitansi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada 24 V ke 5 V, 3 A, arus dioda rata-rata ideal $=3(1-5/24)=2{,}375$ A. SS34 bertaraf 3 A dan 40 V hanya layak bila tegangan balik puncak dan suhu aktual berada dalam batas datasheet; 1N5822 bertaraf 40 V juga memerlukan pemeriksaan arus, kemasan, dan derating. Latihan: hitung rugi dioda memakai $V_F$ dari kurva pada suhu kerja.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak menetapkan satu kapasitor universal; nilai, ESR, dan arus riak harus cocok dengan rekomendasi IC serta kondisi nyata. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan komponen pasif memengaruhi efisiensi dan suhu yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rating arus nominal tanpa derating, mengabaikan lonjakan tegangan, atau memilih kapasitor hanya berdasarkan µF.</p>
</details>

<details>
<summary><h3>E. Fungsi Pin ON/OFF, Standby, dan Batas Termal Paket TO-220/TO-263</h3></summary>
<p><strong>Brief:</strong> Menggunakan masukan kendali ON/OFF dan mengevaluasi kemampuan pelepasan panas paket LM2576.</p>
<h4>Tujuan</h4>
<p>Merancang kendali standby yang benar serta menghindari suhu sambungan berlebih.</p>
<h4>Poin bahasan</h4>
<ul><li>Pin ON/OFF mengendalikan operasi pengubah; status logika ditentukan ambang pada tabel karakteristik listrik.</li><li>Arus diam saat shutdown lebih rendah daripada saat operasi, tetapi rangkaian tetap harus mengikuti kondisi datasheet.</li><li>TO-220 dan TO-263 memiliki karakteristik termal yang bergantung pada pemasangan, luas tembaga, dan aliran udara.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$T_J$ adalah suhu sambungan, $T_A$ suhu lingkungan, dan $\theta_{JA}$ resistansi termal sambungan-ke-lingkungan untuk konfigurasi tertentu. Perkiraan tunak $T_J\approx T_A+P_D\theta_{JA}$ hanya berlaku untuk kondisi ukur yang sebanding. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian 5, 6.5, dan 7.2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungkan ON/OFF ke level logika sesuai ambang nyala dan mati serta batas pin; jangan biarkan pin mengambang. Untuk termal, estimasikan rugi IC dari data efisiensi atau pengukuran, lalu hitung kenaikan suhu menggunakan jalur termal paket dan papan. Verifikasi suhu sambungan di bawah batas operasi dengan margin, termasuk pada suhu lingkungan maksimum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika ukur rugi IC 2 W dan konfigurasi papan memiliki $\theta_{JA}=35$ °C/W, kenaikan pendekatan $=2\cdot35=70$ °C; pada lingkungan 40 °C, taksiran $T_J=110$ °C. Nilai 35 °C/W hanya berlaku bila sesuai kondisi pemasangan datasheet, bukan angka universal TO-220 atau TO-263. Latihan: bandingkan hasil pada papan dengan luas tembaga berbeda.</p>
<h4>Batas Cakupan</h4>
<p>Ambang logika dan batas suhu harus diambil dari revisi datasheet SNVS107G dan varian yang digunakan. Tidak mencakup inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Kendali ON/OFF melengkapi desain daya subbab A–D; dissipasi komponen juga membatasi penerapan konfigurasi inverter subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pin ON/OFF sebagai keluaran logika, mengabaikan level maksimum pin, atau memakai $\theta_{JA}$ tanpa memperhatikan kondisi papan.</p>
</details>

<details>
<summary><h3>F. Konfigurasi Inverter Positif-ke-Negatif (Buck-Boost) dengan LM2576</h3></summary>
<p><strong>Brief:</strong> Menjelaskan konfigurasi pembalik yang menghasilkan tegangan negatif dan batas arusnya.</p>
<h4>Tujuan</h4>
<p>Membedakan konfigurasi pembalik dari buck biasa dan menguji batas tegangan serta arus LM2576.</p>
<h4>Poin bahasan</h4>
<ul><li>Susunan pembalik menghasilkan keluaran negatif terhadap ground masukan dengan sakelar, induktor, dioda, dan kapasitor pada koneksi berbeda dari buck.</li><li>Rasio kerja ideal bergantung pada besar tegangan masukan dan keluaran; arus sakelar dapat melebihi arus beban.</li><li>Periksa batas tegangan sakelar, arus puncak, polaritas kapasitor, dan kompensasi umpan balik sesuai rangkaian datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_o$ bernilai negatif terhadap ground masukan; $|V_o|$ menyatakan besar tegangannya. Model ideal pembalik memberi $|V_o|/V_{in}=D/(1-D)$, sehingga $D=|V_o|/(V_{in}+|V_o|)$. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, bagian 7.2; Erickson &amp; Maksimović (2020), Bab 7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun rangkaian sesuai contoh pembalik datasheet, bukan dengan menukar polaritas keluaran buck secara sembarang. Hitung rasio kerja awal, lalu verifikasi tegangan maksimum antara pin, arus puncak sakelar, arus induktor, batas dioda, serta kemampuan regulasi. Dalam topologi ini, arus sakelar tidak sama dengan arus keluaran; penurunan kemampuan keluaran wajib diperiksa terhadap grafik dan kondisi kerja datasheet.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{in}=12$ V dan $V_o=-5$ V, model ideal menghasilkan $D=5/(12+5)=5/17=0{,}2941$. Tegangan gabungan ideal yang perlu diperiksa pada sakelar mencapai $12+5=17$ V sebelum lonjakan; hitungan ini belum membuktikan kemampuan keluaran 3 A. Latihan: hitung rasio kerja untuk 24 V ke −12 V dan tentukan pemeriksaan tegangan yang diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>Topik ini hanya konversi DC-DC pembalik. Inverter AC, pembentukan gelombang AC, dan antarmuka jala-jala dikecualikan dan diserahkan kepada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Gunakan batas operasi subbab A, jaringan umpan balik subbab B, serta pemeriksaan induktor, dioda, kapasitor, dan termal subbab C–E.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan rumus buck, menyamakan arus keluaran dengan arus sakelar, atau mengabaikan polaritas kapasitor dan tegangan gabungan.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Perancangan Praktis dengan IC MP1584 (Hingga 1,5 MHz, 3 A)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan praktis konverter buck MP1584, pemilihan komponen, umpan balik, dan perbandingan terbatas dengan LM2576; inverter AC tidak dibahas karena cakupannya berada di Buku 21.</p>

<details>
<summary><h3>A. Spesifikasi Kunci, Mode Current-Control, dan Pulse-Skipping MP1584 (Rev. 1.0)</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum batas kerja MP1584 dan kaitan kendali arus dengan perilaku beban ringan.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah MP1584 sesuai untuk konversi 12 V ke 3,3 V pada arus keluaran 2 A serta memahami konsekuensi kendali arus.</p>
<h4>Poin bahasan</h4>
<ul><li>Rentang masukan 4,5–28 V dan arus keluaran maksimum 3 A menurut lembar data.</li><li>Frekuensi switching dapat diprogram pada rentang 100 kHz–1,5 MHz.</li><li>Mode current-control membatasi arus puncak; pulse-skipping mengurangi switching saat beban ringan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{in}$ adalah tegangan masukan, $V_o$ tegangan keluaran, $I_o$ arus beban, dan $f_{sw}$ frekuensi switching. MP1584 menggunakan kendali arus puncak: arus induktor disampel melalui sakelar internal dan dibandingkan dengan sinyal kendali penguat galat. Ketika kebutuhan energi turun, pulsa dapat dilewati; riak dan spektrum gangguan pada beban ringan karena itu berbeda dari operasi beban penuh. Batas 3 A bukan jaminan operasi tanpa pemeriksaan termal. Sumber: Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0, bagian Features, Pin Functions, dan Operation.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa rentang tegangan, arus rata-rata dan puncak induktor, disipasi, serta suhu sambungan pada kondisi terburuk. Untuk buck ideal, $D \approx V_o/V_{in}$; ini hanya perkiraan awal dan tidak memasukkan jatuh tegangan sakelar maupun rugi komponen. Pastikan arus puncak tetap di bawah batas proteksi datasheet dengan margin yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $V_{in}=12\,\mathrm{V}$, $V_o=3{,}3\,\mathrm{V}$ memberi $D=3{,}3/12=0{,}275$ atau 27,5%. Beban 2 A berada di bawah batas nominal 3 A; kelayakan akhir tetap memerlukan pemeriksaan termal dan arus riak. Latihan: tentukan duty ideal untuk 9 V ke 5 V dan jelaskan pengaruh beban ringan terhadap pulsa.</p>
<h4>Batas Cakupan</h4>
<p>Nilai batas dan perilaku proteksi harus dicocokkan dengan kondisi uji datasheet; bab ini tidak menggantikan verifikasi termal papan nyata. Inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Duty menjadi masukan perhitungan induktor pada subbab B; mode kendali memengaruhi riak dan respons yang dibahas pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap angka 3 A berlaku pada semua tegangan dan suhu, atau menganggap pulse-skipping sebagai operasi dengan frekuensi keluaran tetap.</p>
</details>

<details>
<summary><h3>B. Penyetelan Frekuensi Switching (Pin FREQ: 100 kHz–1,5 MHz) dan Komponen Pasif Kompak</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan frekuensi switching pilihan dengan riak induktor dan kompromi ukuran-rugi.</p>
<h4>Tujuan</h4>
<p>Menghitung riak awal untuk desain 12 V ke 3,3 V, 2 A, 1 MHz, serta memahami mengapa frekuensi tinggi tidak selalu menghasilkan desain yang lebih baik.</p>
<h4>Poin bahasan</h4>
<ul><li>Pin FREQ dan rentang pengaturan sesuai MP1584 Rev. 1.0.</li><li>Perkiraan riak induktor dalam keadaan tunak buck kontinu.</li><li>Kompromi antara induktor kecil, rugi switching, dan gangguan elektromagnetik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ adalah induktansi, $\Delta I_L$ riak arus puncak-ke-puncak, dan $D$ duty cycle. Nilai resistor FREQ harus dipilih memakai kurva atau persamaan pada datasheet MP1584, lalu diverifikasi pada papan karena toleransi komponen dan parasitik memengaruhi hasil. Rumus ideal berikut mengasumsikan operasi kontinu dan komponen ideal. Sumber: Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0, bagian Setting the Switching Frequency dan Typical Application; Texas Instruments (2015), SLVA477B, bagian Inductor Selection.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $\Delta I_L \approx (V_{in}-V_o)D/(L f_{sw})$. Pilih riak awal sebagai fraksi arus beban, hitung L, kemudian evaluasi arus puncak, arus saturasi, rugi tembaga, dan rentang operasi. Frekuensi tinggi dapat memperkecil L, tetapi menaikkan rugi switching serta tuntutan tata letak. Atur FREQ berdasarkan panduan datasheet, bukan interpolasi tebakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $D=0{,}275$, $L=4{,}7\,\mu\mathrm{H}$ dan $f_{sw}=1\,\mathrm{MHz}$, $\Delta I_L \approx (12-3{,}3)(0{,}275)/(4{,}7\times10^{-6}\times10^6)=0{,}509\,\mathrm{A}$. Maka arus puncak ideal pada 2 A ialah $2+0{,}509/2=2{,}255\,\mathrm{A}$. Latihan: hitung ulang riak bila frekuensi diturunkan menjadi 500 kHz dengan L tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengabaikan rugi dan toleransi; gunakan hasil sebagai estimasi awal, bukan jaminan riak aktual. Topologi inverter AC Buku 21 tidak dicakup.</p>
<h4>Keterkaitan</h4>
<p>Arus puncak hasil subbab ini digunakan untuk menilai kapasitor masukan dan induktor; tata letak dibahas pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap frekuensi maksimum selalu optimal, atau memilih induktor hanya dari nilai mikrohenri tanpa memeriksa saturasi dan arus RMS.</p>
</details>

<details>
<summary><h3>C. Rangkaian Bootstrap (BST) dan Dekupling Masukan Keramik</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan fungsi kapasitor bootstrap dan penempatan kapasitor masukan untuk mengendalikan loop arus berdenyut.</p>
<h4>Tujuan</h4>
<p>Memilih komponen awal BST dan masukan, serta menghubungkan nilai komponen dengan tata letak dan kestabilan sakelar internal.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapasitor BST menyediakan penggerak gerbang sakelar sisi atas.</li><li>Kapasitor keramik masukan memasok arus switching lokal.</li><li>Loop masukan berarus tinggi harus dibuat pendek dan lebar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_{BST}$ adalah kapasitor antara pin BST dan SW; $C_{IN}$ adalah kapasitor antara masukan dan ground. Tegangan BST-SW mengisi saat simpul SW rendah dan membantu menggerakkan sakelar sisi atas. Kapasitor masukan keramik berkapasitansi efektif lebih kecil daripada nilai nominal akibat bias DC, toleransi, dan suhu. Ikuti nilai serta susunan pada rangkaian aplikasi datasheet. Sumber: Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0, bagian Pin Functions dan Typical Application; Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics, Edisi ke-3, Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kapasitor BST sesuai rekomendasi pabrikan dan letakkan sedekat mungkin antara BST-SW. Untuk estimasi kapasitor masukan buck, arus RMS ideal dapat diperkirakan dengan $I_{CIN,RMS}\approx I_o\sqrt{D(1-D)}$. Pilih rating tegangan, derating, ESR, dan arus RMS; letakkan kapasitor keramik dekat VIN-GND, dengan jalur balik ke sakelar sesingkat mungkin.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $D=0{,}275$ dan $I_o=2\,\mathrm{A}$, $I_{CIN,RMS}\approx2\sqrt{0{,}275(0{,}725)}=0{,}893\,\mathrm{A}$. Sebagai titik awal, gunakan susunan keramik masukan dan kapasitor BST yang ditunjukkan pada aplikasi datasheet; verifikasi tegangan efektif dan bentuk gelombang pada prototipe. Latihan: jelaskan dampak pemindahan $C_{IN}$ menjauhi pin VIN dan ground IC.</p>
<h4>Batas Cakupan</h4>
<p>Estimasi mengabaikan induktansi parasitik dan impedansi sumber. Nilai akhir ditentukan lewat tata letak serta pengukuran; inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Penempatan kapasitor berkaitan langsung dengan node SW, frekuensi subbab B, dan pengurangan gangguan ke jaringan umpan balik subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kapasitor masukan jauh dari IC, mengabaikan derating keramik, atau menghubungkan kapasitor BST ke ground alih-alih ke SW.</p>
</details>

<details>
<summary><h3>D. Perancangan Pembagi Umpan Balik dan Kompensasi Internal/COMP</h3></summary>
<p><strong>Brief:</strong> Subbab ini menentukan pembagi tegangan 3,3 V dan menjelaskan peran pin COMP dalam kestabilan loop.</p>
<h4>Tujuan</h4>
<p>Menghitung resistor umpan balik dari referensi nominal dan membedakan penguat galat internal dari jaringan kompensasi pada pin COMP.</p>
<h4>Poin bahasan</h4>
<ul><li>Referensi umpan balik MP1584 nominal 0,8 V.</li><li>Pemilihan resistor atas dan bawah dengan arus pembagi yang memadai.</li><li>Kompensasi dan verifikasi respons transien tanpa mengubah pin COMP sembarangan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{atas}$ menghubungkan keluaran ke FB dan $R_{bawah}$ menghubungkan FB ke ground. $V_{FB}$ adalah referensi nominal, sedangkan COMP merupakan keluaran penguat galat yang dapat memerlukan jaringan kompensasi eksternal sesuai konfigurasi datasheet. Artinya, penguat galat berada di dalam IC, tetapi kompensasi tidak boleh dianggap otomatis tanpa memeriksa rangkaian aplikasi dan rekomendasi pabrikan. Sumber: Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0, bagian Pin Functions, Feedback Control, dan Typical Application; Erickson &amp; Maksimović (2020), Bab 8 dan 9.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $V_o=V_{FB}(1+R_{atas}/R_{bawah})$. Tetapkan satu resistor, hitung yang lain, lalu pilih nilai standar dan hitung kembali tegangan nominal. Jaga node FB jauh dari SW dan jalur arus tinggi. Terapkan jaringan COMP sesuai desain datasheet; evaluasi kestabilan melalui respons beban dan pengukuran loop bila tersedia.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: ambil $R_{bawah}=10\,\mathrm{k\Omega}$ dan $V_{FB}=0{,}8\,\mathrm{V}$. Untuk 3,3 V, $R_{atas}=10(3{,}3/0{,}8-1)=31{,}25\,\mathrm{k\Omega}$. Dengan nilai 31,6 kΩ, hasil nominal ialah $0{,}8(1+31{,}6/10)=3{,}328\,\mathrm{V}$. Latihan: hitung $V_o$ jika resistor atas 30,1 kΩ dan bawah 10 kΩ.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai referensi nominal dan mengabaikan toleransi; pemeriksaan kestabilan tetap diperlukan. Pembahasan inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Pembagi menentukan setpoint keluaran; noise tata letak subbab C dapat masuk ke FB dan mengganggu regulasi.</p>
<h4>Kesalahan umum</h4>
<p>Membalik posisi resistor, memakai nilai resistor tanpa menghitung toleransi keluaran, atau menganggap pin COMP tidak memerlukan evaluasi rangkaian.</p>
</details>

<details>
<summary><h3>E. Perbandingan Studi Kasus LM2576 vs MP1584 (Ukuran, Efisiensi, Kompleksitas)</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan pilihan regulator buck lama berfrekuensi tetap dengan MP1584 untuk kebutuhan keluaran 3,3 V, 2 A.</p>
<h4>Tujuan</h4>
<p>Menilai kompromi ukuran, rugi, dan usaha desain tanpa menyamakan spesifikasi atau menyimpulkan efisiensi dari frekuensi saja.</p>
<h4>Poin bahasan</h4>
<ul><li>LM2576 memiliki frekuensi switching nominal 52 kHz dan arus keluaran hingga 3 A menurut datasheet.</li><li>MP1584 menyediakan pengaturan 100 kHz–1,5 MHz dan kapasitas hingga 3 A.</li><li>Frekuensi tinggi berpotensi mengecilkan komponen magnetik, tetapi menambah tuntutan tata letak dan rugi switching.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran rangkaian mencakup IC, induktor, kapasitor, dan kebutuhan tata letak; efisiensi ialah $P_o/P_{in}$. LM2576 dan MP1584 berbeda pada frekuensi, implementasi kendali, kemasan, serta kondisi pengujian, sehingga angka efisiensi datasheet tidak dapat dibandingkan langsung tanpa kondisi identik. Evaluasi harus menggunakan beban, tegangan, suhu, induktor, dan tata letak yang setara. Sumber: Texas Instruments (2023), LM2576xx Series Datasheet, SNVS107G, Rev. Maret 2023, bagian Features dan Electrical Characteristics; Monolithic Power Systems (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur $P_{in}=V_{in}I_{in}$ dan $P_o=V_oI_o$, lalu hitung $\eta=P_o/P_{in}\times100\%$. Bandingkan luas papan, tinggi komponen, riak, suhu, dan respons transien pada kondisi sama. Jangan menyimpulkan efisiensi hanya dari ukuran induktor atau frekuensi nominal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada keluaran 3,3 V dan 2 A, $P_o=6{,}6\,\mathrm{W}$. Jika pengukuran menunjukkan masukan 12 V dan 0,65 A, maka $P_{in}=7{,}8\,\mathrm{W}$ dan $\eta=6{,}6/7{,}8\times100\%=84{,}615\ldots\%$. Nilai ini ilustrasi hasil ukur, bukan spesifikasi terjamin salah satu IC. Latihan: rancang uji A/B yang menyamakan kondisi operasi kedua regulator.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan tidak menetapkan pemenang universal; hasil bergantung pada komponen dan layout aktual. Topik inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Gunakan perhitungan induktor subbab B, tata letak subbab C, dan setpoint subbab D untuk menyusun prototipe yang dapat dibandingkan.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut MP1584 selalu lebih efisien, atau membandingkan rangkaian dengan beban, induktor, dan suhu berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Tata Letak PCB, Pengurangan EMI, dan Manajemen Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tata letak PCB, gangguan elektromagnetik, dan pelepasan panas pada konverter DC-DC buck, boost, serta buck-boost. Pembahasan dibatasi pada konverter DC-DC; inverter AC diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Identifikasi Loop Arus Berubah Cepat (Hot Loop) pada Buck dan Boost</h3></summary>
<p><strong>Brief:</strong> Subbab ini menelusuri lintasan arus komutasi yang paling berpengaruh terhadap lonjakan tegangan dan EMI.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menandai hot loop dari skema dan memastikan jalurnya sesingkat mungkin pada PCB.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada buck asinkron, loop utama mencakup kapasitor masukan, sakelar, dan dioda freewheel.</li><li>Pada boost, loop komutasi mencakup sakelar, dioda, serta kapasitor keluaran; kapasitor masukan juga harus dekat dengan induktor dan sakelar.</li><li>Luas loop dan induktansi parasit meningkatkan gangguan saat arus berubah cepat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hot loop ialah lintasan tertutup yang arusnya berpindah cepat antara sakelar dan komponen komutasi. Perubahan arus $\Delta i$ dalam waktu $\Delta t$ menghasilkan tegangan parasit $v=L_{\mathrm{par}}\Delta i/\Delta t$. Pada buck, arus sakelar berpindah antara sakelar dan dioda; pada boost, arus dioda dan sakelar membentuk lintasan komutasi keluaran. Sumber: Erickson &amp; Maksimović (2020), Bab 2–4; TI, SLVA477B dan SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tandai node yang beralih, lalu ikuti jalur arus pada kedua keadaan sakelar. Gabungkan jalur yang sama menjadi loop komutasi; tempatkan komponen yang dilalui kedua keadaan berdekatan. Perkiraan tegangan parasit menggunakan $v_{\mathrm{par}}=L_{\mathrm{par}}\,di/dt$. Kurangi panjang dan luas loop, bukan sekadar panjang satu jalur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $L_{\mathrm{par}}=8\,\mathrm{nH}$ dan arus berubah $1{,}5\,\mathrm{A}$ dalam $30\,\mathrm{ns}$, maka $v_{\mathrm{par}}=8\times10^{-9}\times1{,}5/(30\times10^{-9})=0{,}4\,\mathrm{V}$. Latihan: tandai loop komutasi pada skema buck asinkron dan usulkan dua perubahan tata letak.</p>
<h4>Batas Cakupan</h4>
<p>Analisis ini menargetkan jalur arus komutasi pada konverter DC-DC, bukan pemodelan medan elektromagnetik lengkap atau inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Hasil penandaan menjadi dasar penempatan komponen pada subbab B dan pemilihan filter pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jalur arus hanya mengikuti satu keadaan sakelar, atau mengabaikan jalur balik melalui bidang ground.</p>
</details>

<details>
<summary><h3>B. Penempatan Kapasitor Masukan, Dioda, dan Node Switch (SW)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerapkan prinsip kedekatan komponen untuk mengurangi induktansi parasit dan kopling gangguan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan urutan penempatan kapasitor, sakelar, dioda, dan node SW berdasarkan lintasan arus.</p>
<h4>Poin bahasan</h4>
<ul><li>Tempatkan kapasitor masukan sedekat mungkin dengan pin masukan daya dan ground IC.</li><li>Tempatkan dioda buck dekat sakelar dan jalur balik ground; pada boost, rapatkan dioda ke node SW dan kapasitor keluaran.</li><li>Batasi luas tembaga node SW karena tepi tegangan cepat dapat memancarkan gangguan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Node SW adalah titik sambung sakelar, induktor, dan dioda sesuai topologi; tegangannya berubah cepat antara tingkat rendah dan tinggi. Kapasitor masukan lokal menyediakan arus pulsa frekuensi tinggi tanpa harus melewati jalur panjang dari konektor. ESR adalah resistansi seri ekuivalen kapasitor, sedangkan ESL adalah induktansi seri ekuivalen. Sumber: TI (2023), LM2576xx Series Datasheet, SNVS107G; MPS (2011), MP1584 Datasheet, Rev. 1.0; TI, SLVA477B dan SLVA372C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Letakkan kapasitor masukan terlebih dahulu, kemudian sakelar dan dioda sehingga loop komutasi rapat. Sambungkan node SW hanya pada komponen yang memerlukannya; hindari bidang tembaga besar dan jalur sinyal di bawahnya. Perkiraan riak akibat ESR ialah $\Delta v_{\mathrm{ESR}}=\Delta i\,ESR$; ESL menambah lonjakan kira-kira $L\,di/dt$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kapasitor dengan $ESR=35\,\mathrm{m\Omega}$ membawa riak arus $1{,}2\,\mathrm{A}$, sehingga $\Delta v_{\mathrm{ESR}}=1{,}2\times0{,}035=0{,}042\,\mathrm{V}$ atau $42\,\mathrm{mV}$. Latihan: tentukan posisi kapasitor masukan dan dioda pada layout buck satu sisi.</p>
<h4>Batas Cakupan</h4>
<p>Contoh penempatan berlaku untuk konverter DC-DC; nilai komponen akhir tetap mengikuti datasheet dan kondisi operasi, bukan aturan jarak universal.</p>
<h4>Keterkaitan</h4>
<p>Penempatan ini melanjutkan identifikasi hot loop pada A dan mendukung pengendalian EMI pada D.</p>
<h4>Kesalahan umum</h4>
<p>Memperbesar node SW untuk kemudahan routing atau menempatkan kapasitor dekat konektor tetapi jauh dari pin daya IC.</p>
</details>

<details>
<summary><h3>C. Bidang Ground (Ground Plane), Exposed Pad, dan Thermal Via</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan penggunaan tembaga PCB sebagai jalur balik arus dan penyebar panas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat merancang bidang ground yang kontinu tanpa memperbesar kopling dari node berisik.</p>
<h4>Poin bahasan</h4>
<ul><li>Bidang ground kontinu menyediakan jalur balik berimpedansi rendah dan mengurangi luas loop sinyal.</li><li>Exposed pad IC harus disolder ke area tembaga sesuai rekomendasi pabrikan.</li><li>Thermal via mengalirkan panas ke lapisan tembaga lain, tetapi memerlukan ukuran dan jarak yang sesuai proses fabrikasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ground plane ialah lapisan tembaga luas yang menjadi referensi potensial dan jalur arus balik. Exposed pad adalah bantalan logam terbuka di bawah kemasan IC untuk sambungan listrik atau termal. Thermal via ialah lubang berlapis tembaga yang menghubungkan bantalan dengan lapisan lain. Bidang ground sebaiknya tidak dipotong oleh celah di bawah jalur arus balik berkecepatan tinggi. Sumber: Erickson &amp; Maksimović (2020), Bab 2–4; MPS (2011), MP1584 Datasheet, Rev. 1.0; TI (2023), SNVS107G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ikuti rekomendasi footprint dan susunan via pada datasheet. Hubungkan ground daya dan ground sinyal sesuai rancangan IC; jangan membuat lintasan balik melewati node SW. Untuk estimasi awal, penurunan suhu dihitung dari daya dan resistansi termal: $\Delta T=P\theta$. Verifikasi rancangan akhir dengan batas proses PCB dan pengukuran suhu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rugi tembaga jalur ground sebesar $0{,}12\,\mathrm{W}$ dengan lintasan termal ekuivalen $18\,^\circ\mathrm{C/W}$ memberi kenaikan suhu $0{,}12\times18=2{,}16\,^\circ\mathrm{C}$. Latihan: gambar jalur balik arus masukan dan tandai lokasi via termal pada footprint IC.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip PCB dan tidak menetapkan ukuran via universal; inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Bidang ground memengaruhi luas loop pada A, kopling EMI pada D, dan pelepasan panas pada E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap via otomatis memperbaiki pendinginan atau memutus bidang ground tanpa memeriksa jalur balik arus.</p>
</details>

<details>
<summary><h3>D. Penyaringan EMI Konduksi dan Radiasi Dasar (Bead Ferit/Filter Pi Input)</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan gangguan yang merambat melalui kabel dari gangguan yang terpancar dari PCB.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih langkah awal penyaringan tanpa mengabaikan penyebab gangguan pada tata letak.</p>
<h4>Poin bahasan</h4>
<ul><li>EMI konduksi merambat melalui jalur masukan atau keluaran; kapasitor dan filter pi dapat mengurangi komponen riak tertentu.</li><li>Bead ferit menambah impedansi pada rentang frekuensi tertentu, tetapi karakteristiknya bergantung pada frekuensi dan arus bias.</li><li>EMI radiasi ditekan dengan memperkecil hot loop, node SW, dan kopling ke jalur sensitif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Filter pi input lazimnya berbentuk kapasitor-induktor-kapasitor; bead ferit dapat menggantikan induktor pada konfigurasi tertentu, tetapi bukan komponen ideal. Impedansi bead harus diperiksa terhadap frekuensi, arus, dan rugi daya. Filter yang dipasang tanpa mempertimbangkan impedansi sumber dan beban dapat menimbulkan resonansi atau mengganggu kestabilan. Sumber: Erickson &amp; Maksimović (2020), Bab 8–10; TI (2023), LM2576xx Datasheet, SNVS107G; MPS (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi frekuensi gangguan dan jalur rambat terlebih dahulu. Untuk pendekatan LC ideal, frekuensi resonansi ialah $f_0=1/(2\pi\sqrt{LC})$. Pilih komponen berdasarkan arus, tegangan, kurva impedansi, dan redaman; tempatkan filter dekat konektor masukan. Ukur kembali riak dan kestabilan setelah pemasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $L=4{,}7\,\mathrm{\mu H}$ dan $C=10\,\mathrm{\mu F}$ menghasilkan $f_0=1/(2\pi\sqrt{4{,}7\times10^{-6}\times10\times10^{-6}})\approx23{,}2\,\mathrm{kHz}$. Latihan: jelaskan mengapa frekuensi resonansi tersebut belum membuktikan filter efektif pada frekuensi gangguan yang diukur.</p>
<h4>Batas Cakupan</h4>
<p>Ini panduan penyaringan dasar, bukan prosedur sertifikasi EMC atau rancangan filter universal; inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Efektivitas filter bergantung pada loop A, penempatan B, dan bidang ground C.</p>
<h4>Kesalahan umum</h4>
<p>Memilih bead hanya dari nilai impedansi pada satu frekuensi, atau memasang filter tanpa memeriksa resonansi serta arus DC.</p>
</details>

<details>
<summary><h3>E. Estimasi Resistansi Termal Theta-JA dan Luas Area Tembaga Pendingin</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkirakan suhu junction dan menghubungkannya dengan pelepasan panas melalui PCB.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung estimasi awal suhu junction dan mengenali keterbatasan angka resistansi termal datasheet.</p>
<h4>Poin bahasan</h4>
<ul><li>Rugi IC menjadi sumber panas; rugi sakelar, konduksi, dan kendali dapat berkontribusi.</li><li>Theta-JA bergantung pada kondisi uji, luas tembaga, jumlah lapisan, dan aliran udara.</li><li>Area tembaga serta thermal via membantu menyebarkan panas, tetapi hasil harus diverifikasi pada PCB nyata.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$\theta_{JA}$ adalah resistansi termal junction-ke-udara dalam kondisi pengujian tertentu, satuannya $^\circ\mathrm{C/W}$. Estimasi sederhana memakai $T_J=T_A+P_D\theta_{JA}$, dengan $T_J$ suhu junction, $T_A$ suhu sekitar, dan $P_D$ daya disipasi IC. Nilai datasheet bukan konstanta universal untuk semua layout. Sumber: Mohan, Undeland, &amp; Robbins (2003), Bab 7 dan 10; TI (2023), LM2576xx Datasheet, SNVS107G; MPS (2011), MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan rugi IC, tentukan suhu sekitar maksimum, lalu hitung kenaikan suhu dengan $\Delta T=P_D\theta_{JA}$. Bandingkan estimasi suhu junction dengan batas datasheet dan sisakan margin. Perbesar area tembaga yang tersambung secara termal ke pad, tambahkan via bila sesuai, lalu ukur suhu dalam kondisi beban tunak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rugi IC $1{,}8\,\mathrm{W}$, $\theta_{JA}=40\,^\circ\mathrm{C/W}$, dan $T_A=45\,^\circ\mathrm{C}$. Kenaikan suhu ialah $1{,}8\times40=72\,^\circ\mathrm{C}$; estimasi $T_J=45+72=117\,^\circ\mathrm{C}$. Latihan: hitung suhu junction jika rugi turun menjadi $1{,}2\,\mathrm{W}$ dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini estimasi awal, bukan pengganti pengukuran atau model termal papan; inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Perbaikan termal bergantung pada exposed pad dan via di C serta rugi komponen akibat operasi yang dibahas pada bab konverter terkait.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $\theta_{JA}$ tetap untuk semua luas tembaga atau menyimpulkan suhu junction hanya dari suhu permukaan kemasan.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Proteksi Arus Lebih, Soft-Start, dan Keselamatan Kerja DC-DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proteksi, pengasutan, dan keselamatan konverter DC-DC buck, boost, serta buck-boost; rancangan dan keselamatan inverter AC dibahas dalam Buku 21.</p>
<details>
<summary><h3>A. Pembatasan Arus Siklus-ke-Siklus dan Mode Hiccup</h3></summary>
<p><strong>Brief:</strong> Memahami cara pengendali membatasi arus sakelar dan merespons gangguan beban.</p>
<h4>Tujuan</h4>
<p>Menentukan fungsi batas arus puncak per siklus, membedakannya dari proteksi hiccup, dan mengenali keterbatasan pengukuran arus.</p>
<h4>Poin bahasan</h4>
<ul><li>Sensor arus membandingkan arus sakelar dengan ambang batas.</li><li>Pada pembatasan siklus-ke-siklus, pulsa PWM dihentikan saat ambang tercapai.</li><li>Hiccup menghentikan switching sementara setelah gangguan, lalu mencoba hidup kembali.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{\mathrm{lim}}$ adalah ambang arus puncak; $I_L$ adalah arus induktor. Batas puncak bukan nilai arus keluaran rata-rata: riak, topologi, dan kondisi operasi menentukan hubungan keduanya. Hiccup mengurangi pemanasan akibat hubung singkat, tetapi tidak menggantikan sekering. Sumber: Erickson &amp; Maksimović (2020), Bab 6–8; TI, LM2576xx Series Datasheet, SNVS107G, bagian Electrical Characteristics dan Functional Description.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk induktor, perubahan arus selama interval on dapat diperkirakan dengan $\Delta I_L=V_L t_{\mathrm{on}}/L$. Pilih ambang di atas puncak arus normal beserta toleransinya, tetapi di bawah batas aman sakelar dan induktor. Uji respons dengan catu berarus terbatas dan beban terkendali; jangan membuat hubung singkat langsung pada sumber berenergi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $I_L$ rata-rata 2,0 A dan riak puncak-ke-puncak 0,6 A menghasilkan puncak normal $2,0+0,6/2=2,3$ A. Ambang 3,0 A memberi jarak 0,7 A terhadap puncak nominal; verifikasi tetap harus memasukkan toleransi dan batas komponen. Latihan: hitung puncak arus jika riak berubah menjadi 0,8 A.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menetapkan ambang universal; nilai harus sesuai pengendali dan komponen. Pembahasan terbatas pada konverter DC-DC, bukan inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Pembatasan arus bekerja bersama UVLO, soft-start, dan sekering masukan, tetapi masing-masing menangani kondisi gangguan berbeda.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan ambang arus puncak dengan arus beban kontinu, atau menganggap hiccup menjamin komponen tetap aman pada setiap gangguan.</p>
</details>
<details>
<summary><h3>B. Proteksi Tegangan Kurang Masukan dan Tegangan Lebih</h3></summary>
<p><strong>Brief:</strong> Menetapkan respons konverter terhadap masukan yang terlalu rendah dan tegangan yang melampaui batas aman.</p>
<h4>Tujuan</h4>
<p>Memilih ambang UVLO dan OVP berdasarkan rentang sumber serta batas tegangan komponen.</p>
<h4>Poin bahasan</h4>
<ul><li>UVLO menahan switching ketika masukan belum memadai.</li><li>Histeresis mencegah hidup-mati berulang di sekitar ambang.</li><li>OVP membatasi risiko tegangan berlebih pada masukan atau keluaran sesuai rancangan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{UVLO,on}}$ dan $V_{\mathrm{UVLO,off}}$ adalah ambang hidup dan mati; selisihnya membentuk histeresis. $V_{\mathrm{OVP}}$ adalah ambang proteksi tegangan lebih. Lokasi sensing harus dinyatakan: OVP masukan tidak otomatis melindungi keluaran. Sumber: Erickson &amp; Maksimović (2020), Bab 7–10; TI, LM2576xx Series Datasheet, SNVS107G, bagian Electrical Characteristics dan Application Information.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pembagi resistif, tegangan pada pin sensor ialah $V_{\mathrm{pin}}=V_{\mathrm{in}}R_2/(R_1+R_2)$. Pilih rasio agar ambang tercapai pada tegangan sumber yang ditetapkan, lalu periksa toleransi resistor, arus bias, dan histeresis. Konfirmasi titik hidup dan mati dengan catu laboratorium berarus terbatas; pastikan batas maksimum pin tidak terlampaui.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika referensi sensor 1,25 V dan ambang masukan yang diinginkan 10 V, rasio $R_1/R_2=10/1,25-1=7$. Dengan $R_2=10$ kΩ, nilai ideal $R_1=70$ kΩ. Periksa toleransi dan arus pembagi sebelum memilih nilai standar. Latihan: tentukan rasio untuk ambang 12 V dengan referensi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Nilai contoh bukan rekomendasi universal dan tidak sostituisce proteksi eksternal bila sumber dapat menghasilkan lonjakan. Inverter AC Buku 21 berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>UVLO mencegah operasi pada kondisi masukan yang tidak layak; soft-start mengatur kenaikan keluaran setelah syarat masukan terpenuhi.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan histeresis, mengukur pada titik rangkaian yang keliru, atau menganggap OVP pada satu port melindungi seluruh port.</p>
</details>
<details>
<summary><h3>C. Mekanisme Soft-Start untuk Membatasi Arus Inrush Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menghubungkan ramp tegangan dengan arus pengisian kapasitor dan kemampuan sumber.</p>
<h4>Tujuan</h4>
<p>Menghitung arus inrush ideal serta menjelaskan cara soft-start mengendalikan kenaikan tegangan.</p>
<h4>Poin bahasan</h4>
<ul><li>Soft-start menaikkan referensi atau duty cycle secara bertahap.</li><li>Arus kapasitor bergantung pada kapasitansi dan laju perubahan tegangan.</li><li>Arus beban saat start menambah kebutuhan arus sumber.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$C$ adalah kapasitansi, $V$ tegangan akhir, $t_r$ waktu ramp, dan $I_C$ arus pengisian. Untuk ramp linear ideal, $I_C=C\,dV/dt$. Soft-start pengendali keluaran tidak selalu membatasi arus kapasitor masukan secara langsung; jalur pengisian perlu diperiksa. Sumber: Erickson &amp; Maksimović (2020), Bab 2–5; TI, Basic Calculation of a Buck Converter's Power Stage, SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk ramp linear, gunakan $I_C=C V/t_r$; energi tersimpan saat penuh adalah $E=CV^2/2$. Tentukan apakah sumber, konektor, jalur PCB, dan sakelar mampu menangani arus puncak. Bila perlu, gunakan pembatas inrush yang sesuai, lalu verifikasi bentuk gelombang dengan probe dan teknik ukur aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kapasitor masukan 470 µF diramp dari 0 ke 24 V dalam 1 ms. Arus ideal $I_C=470\times10^{-6}\times24/0,001=11,28$ A; muatan $Q=CV=11,28$ mC dan energi akhir $E=CV^2/2=0,13536$ J. Nilai arus adalah hasil asumsi ramp linear, bukan jaminan arus puncak nyata. Latihan: hitung arus ideal jika waktu ramp menjadi 4 ms.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan mengabaikan ESR, induktansi kabel, beban, dan bentuk ramp nonlinier. Rangkaian pengendali aktual harus diperiksa pada datasheet; inverter AC Buku 21 tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Soft-start mengurangi tegangan dan arus transien saat start, sedangkan pembatasan arus menangani arus berlebih saat operasi maupun gangguan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap soft-start selalu membatasi arus masukan, atau memakai arus rata-rata ramp sebagai nilai puncak tanpa pengukuran.</p>
</details>
<details>
<summary><h3>D. Proteksi Polaritas Terbalik dan Sekering Masukan DC</h3></summary>
<p><strong>Brief:</strong> Memilih perlindungan masukan terhadap sambungan terbalik dan arus gangguan.</p>
<h4>Tujuan</h4>
<p>Membedakan fungsi proteksi polaritas dari fungsi sekering serta menempatkan keduanya dengan benar.</p>
<h4>Poin bahasan</h4>
<ul><li>Dioda seri memblokir polaritas terbalik, tetapi menambah rugi tegangan.</li><li>Pengendali MOSFET dapat mengurangi rugi, dengan kebutuhan rancangan dan rating yang sesuai.</li><li>Sekering memutus arus gangguan sesuai kurva waktu-arus dan kapasitas pemutusan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{\mathrm{fuse}}$ adalah arus nominal sekering; $I^2t$ menggambarkan energi termal selama pemutusan. Sekering harus dipasang sedekat mungkin dengan sumber pada penghantar yang hendak dilindungi. Tegangan DC dan arus gangguan prospektif harus berada dalam rating pemutusan. Sumber: Mohan, Undeland, &amp; Robbins (2003), Bab 7 dan 10; Hart (2011), Bab 6–7.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dioda seri, rugi konduksi perkiraan ialah $P_D=V_F I$. Pilih sekering berdasarkan arus kerja, arus start, suhu, karakteristik waktu-arus, rating DC, serta kemampuan kabel dan sumber. Verifikasi proteksi polaritas pada tegangan rendah dengan catu berarus terbatas sebelum menyambungkan sumber berenergi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada arus 2 A dan jatuh tegangan dioda 0,45 V, rugi konduksi $P_D=0,45\times2=0,90$ W. Dioda perlu rating arus dan disipasi yang memadai; angka ini belum mencakup pemanasan lingkungan. Latihan: hitung rugi pada 3 A dengan jatuh tegangan 0,35 V.</p>
<h4>Batas Cakupan</h4>
<p>Contoh tidak memilih model komponen atau rating sekering tertentu. Proteksi harus dirancang untuk sumber dan kabel yang nyata; inverter AC Buku 21 dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Sekering menangani arus gangguan, sementara UVLO, OVP, dan pembatas arus mengatur kondisi operasi konverter.</p>
<h4>Kesalahan umum</h4>
<p>Memilih sekering hanya dari arus nominal, mengabaikan rating DC, atau menganggap MOSFET proteksi polaritas menggantikan sekering.</p>
</details>
<details>
<summary><h3>E. Prosedur Kerja Aman di Laboratorium</h3></summary>
<p><strong>Brief:</strong> Menetapkan praktik aman untuk pengujian konverter yang masih berenergi dan kapasitor bermuatan.</p>
<h4>Tujuan</h4>
<p>Mengurangi risiko sengatan, hubung singkat, luka bakar, serta kerusakan alat saat pengujian DC-DC.</p>
<h4>Poin bahasan</h4>
<ul><li>Matikan sumber dan verifikasi tegangan sebelum mengubah sambungan.</li><li>Batasi arus catu, gunakan alat berisolasi, dan rapikan konduktor terbuka.</li><li>Buang muatan kapasitor melalui resistor yang sesuai, lalu ukur ulang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Energi kapasitor $E=CV^2/2$ tetap tersimpan setelah sumber dilepas. Resistor pelepas muatan mengubah energi menjadi panas; waktu pelepasan bergantung pada $RC$. Probe osiloskop yang terhubung ke bumi dapat menghubung-singkat titik rangkaian tertentu, sehingga konfigurasi alat ukur wajib dipahami. Sumber: Mohan, Undeland, &amp; Robbins (2003), Bab 29; Erickson &amp; Maksimović (2020), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan: inspeksi visual, cek polaritas, pasang batas arus, nyalakan tanpa beban bila sesuai, lalu ukur titik yang ditetapkan. Sebelum menyentuh rangkaian, matikan dan isolasi sumber, tunggu pelepasan muatan, ukur tegangan kapasitor, dan pastikan nilainya aman menurut prosedur laboratorium. Jangan membuang muatan dengan obeng.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kapasitor 470 µF pada 24 V menyimpan $E=470\times10^{-6}\times24^2/2=0,13536$ J. Energi tetap ada setelah catu dilepas; ukur tegangan sebelum menyentuh terminal. Latihan: hitung energi kapasitor 1.000 µF pada 36 V dan tentukan langkah verifikasi sebelum bekerja.</p>
<h4>Batas Cakupan</h4>
<p>Ikuti prosedur keselamatan institusi, rating alat, dan penilaian risiko setempat; contoh bukan pengganti pelatihan. Pekerjaan inverter AC Buku 21 tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Prosedur aman melengkapi desain proteksi: fitur elektronik mengurangi risiko, tetapi tidak menghapus kewajiban isolasi dan verifikasi.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kapasitor kosong setelah catu dimatikan, melepas probe saat rangkaian hidup, atau mengabaikan jalur bumi osiloskop.</p>
</details>
</details>

<details>
<summary><h2>Bab 22: Pengukuran Laboratorium, Pengujian Beban, dan Studi Kasus Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pengukuran, pengujian, dan validasi konverter DC-DC buck, boost, serta buck-boost; pembahasan inverter AC diserahkan kepada Buku 21.</p>

<details>
<summary><h3>A. Teknik Probe Osiloskop Loop Pendek (Spring Ground) untuk Mengukur Riak Keluaran</h3></summary>
<p><strong>Brief:</strong> Mengukur riak keluaran dengan meminimalkan gangguan yang ditambahkan oleh rangkaian probe.</p>
<h4>Tujuan</h4>
<p>Mendapatkan bentuk gelombang riak yang mewakili tegangan pada kapasitor keluaran, bukan induksi pada kabel ground probe.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan spring ground atau sambungan ground sangat pendek.</li><li>Tempatkan ujung probe dan ground langsung pada terminal kapasitor keluaran.</li><li>Atur batas pita dan kopling agar komponen riak terlihat tanpa menyamarkan lonjakan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Riak puncak-ke-puncak, $V_{r,pp}$, ialah selisih tegangan maksimum dan minimum selama keadaan tunak. Loop probe yang panjang dapat menangkap medan sakelar dan menambah dering semu. Sumber: Erickson &amp; Maksimović (2020), Bab 2 dan 6; TI, LM2576xx Series Datasheet, SNVS107G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur pada terminal kapasitor dengan probe pasif dan spring ground; gunakan batas pita osiloskop yang dinyatakan saat melaporkan hasil. Catat skala, batas pita, beban, tegangan masukan, serta lokasi ukur. Bandingkan pengukuran dengan probe ground panjang untuk mengenali artefak, bukan untuk menetapkan nilai riak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pembacaan maksimum $12{,}18\ \mathrm{V}$ dan minimum $11{,}82\ \mathrm{V}$ menghasilkan $V_{r,pp}=12{,}18-11{,}82=0{,}36\ \mathrm{V}$. Latihan: ulangi pengukuran dengan batas pita berbeda dan jelaskan perubahan komponen dering.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada riak terminal keluaran konverter DC-DC. Pengukuran ini bukan penilaian emisi elektromagnetik atau keselamatan, dan tidak mencakup inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Hasil riak melengkapi pengukuran efisiensi, respons transien, serta pemeriksaan kapasitor dan tata letak pada validasi akhir.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan kabel ground panjang, mengukur jauh dari kapasitor, atau melaporkan riak tanpa menyebut batas pita dan kondisi beban.</p>
</details>

<details>
<summary><h3>B. Pengukuran Efisiensi Akurat dengan Multimeter Empat Titik (Kelvin Sensing)</h3></summary>
<p><strong>Brief:</strong> Menghitung efisiensi dari daya masuk dan keluar dengan mengurangi kesalahan akibat resistansi kabel dan sambungan.</p>
<h4>Tujuan</h4>
<p>Menetapkan efisiensi konverter pada titik operasi tertentu melalui pengukuran tegangan dan arus yang konsisten serta dapat diulang.</p>
<h4>Poin bahasan</h4>
<ul><li>Ambil pasangan titik sense tegangan sedekat mungkin dengan terminal konverter.</li><li>Ukur arus secara seri atau melalui shunt terkalibrasi, dengan memperhitungkan jatuh tegangan.</li><li>Tunggu keadaan tunak dan catat suhu, beban, serta ketidakpastian alat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi, $\eta$, ialah rasio daya keluaran terhadap daya masukan; Kelvin sensing memakai jalur gaya dan jalur sense terpisah. Sumber: Erickson &amp; Maksimović (2020), Bab 2 dan 7; TI, Basic Calculation of a Buck Converter's Power Stage, SLVA477B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungkan jalur sense tegangan pada terminal masukan dan keluaran, bukan di ujung kabel sumber atau beban. Ukur $V_{in}$, $I_{in}$, $V_{out}$, dan $I_{out}$ setelah pembacaan stabil. Hitung $P_{in}=V_{in}I_{in}$, $P_{out}=V_{out}I_{out}$, lalu $\eta=100\%\,P_{out}/P_{in}$. Catat rentang dan akurasi meter.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: buck menerima $24\ \mathrm{V}$ pada $1{,}05\ \mathrm{A}$ dan menghasilkan $12\ \mathrm{V}$ pada $1{,}90\ \mathrm{A}$. Maka $P_{in}=24(1{,}05)=25{,}2\ \mathrm{W}$ dan $P_{out}=12(1{,}90)=22{,}8\ \mathrm{W}$. Jadi $\eta=100(22{,}8/25{,}2)=90{,}476190\ldots\%$. Latihan: hitung rugi daya dan jelaskan dampak resolusi meter.</p>
<h4>Batas Cakupan</h4>
<p>Nilai berlaku untuk kondisi ukur yang dicatat, bukan seluruh rentang operasi. Pembahasan terbatas pada konverter DC-DC, bukan inverter AC Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Efisiensi dan rugi daya menjadi masukan untuk evaluasi termal pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur tegangan di ujung kabel, mengabaikan konsumsi alat ukur, atau mencampur pembacaan dari kondisi beban yang berbeda.</p>
</details>

<details>
<summary><h3>C. Pengujian Respons Transien Beban (Load Step) dan Stabilitas</h3></summary>
<p><strong>Brief:</strong> Menguji perubahan tegangan keluaran ketika beban berubah cepat dan mengamati pemulihannya.</p>
<h4>Tujuan</h4>
<p>Menilai deviasi tegangan, waktu pemulihan, dan kecenderungan osilasi pada kondisi perubahan beban yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan beban elektronik dengan tepi perubahan yang diketahui.</li><li>Amati tegangan keluaran dan sinyal pemicu secara serentak.</li><li>Ulangi pada beberapa titik masukan dan beban dalam batas rating.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Load step ialah perubahan arus beban dari $I_1$ ke $I_2$; deviasi transien adalah penyimpangan tegangan dari nilai tunak sebelum pulih. Stabilitas dievaluasi dari respons yang mereda, bukan dari satu tangkapan layar. Sumber: Erickson &amp; Maksimović (2020), Bab 7, 8, dan 9; Hart (2011), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Atur beban awal, amplitudo langkah, waktu naik, dan frekuensi pengulangan. Ukur $V_{out}(t)$ dengan koneksi probe pendek. Catat undershoot, overshoot, serta waktu hingga tegangan masuk kembali ke pita toleransi yang ditetapkan desain. Jangan menyamakan waktu naik beban dengan waktu pemulihan konverter; laporkan keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: beban berubah dari $0{,}50\ \mathrm{A}$ menjadi $1{,}50\ \mathrm{A}$; tegangan nominal $5{,}00\ \mathrm{V}$ mencapai minimum $4{,}72\ \mathrm{V}$. Undershoot ialah $5{,}00-4{,}72=0{,}28\ \mathrm{V}$ atau $0{,}28/5{,}00\times100\%=5{,}6\%$. Latihan: ukur waktu pemulihan terhadap pita toleransi yang ditentukan.</p>
<h4>Batas Cakupan</h4>
<p>Pengujian ini tidak menggantikan analisis loop kendali atau uji seluruh kondisi gangguan. Cakupan hanya konverter DC-DC; inverter AC dibahas di Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Hasil membantu mengaitkan kapasitor keluaran dan kompensasi kendali dengan kinerja sistem.</p>
<h4>Kesalahan umum</h4>
<p>Tepi beban tidak terdokumentasi, kabel beban terlalu panjang, atau pemulihan dinilai tanpa ambang tegangan dan skala waktu yang jelas.</p>
</details>

<details>
<summary><h3>D. Evaluasi Termal dengan Kamera IR atau Termokopel</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi komponen panas dan memeriksa perilaku termal pada beban serta kondisi lingkungan yang terkendali.</p>
<h4>Tujuan</h4>
<p>Menemukan titik panas, menilai kenaikan suhu, dan membandingkan hasil dengan batas komponen serta kondisi pengujian.</p>
<h4>Poin bahasan</h4>
<ul><li>Stabilkan beban dan suhu sekitar sebelum merekam hasil.</li><li>Gunakan emisivitas permukaan yang sesuai untuk kamera IR.</li><li>Pasang termokopel dengan kontak baik dan gangguan termal minimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kenaikan suhu, $\Delta T$, adalah suhu komponen dikurangi suhu sekitar. Kamera IR mengukur radiasi permukaan; termokopel mengukur suhu pada titik kontak. Hasil bergantung pada lokasi, emisivitas, aliran udara, dan durasi uji. Sumber: Erickson &amp; Maksimović (2020), Bab 2 dan 3; TI, LM2576xx Series Datasheet, SNVS107G.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jalankan konverter pada kondisi yang ditetapkan hingga suhu mendekati keadaan tunak. Rekam suhu sekitar dan titik kritis, termasuk sakelar, induktor, dioda, serta kapasitor. Hitung $\Delta T=T_{komponen}-T_{sekitar}$. Untuk kamera IR, atur emisivitas atau gunakan acuan permukaan; untuk termokopel, catat posisi dan cara pemasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: suhu induktor $72^\circ\mathrm{C}$ pada sekitar $25^\circ\mathrm{C}$ memberi $\Delta T=72-25=47^\circ\mathrm{C}$. Latihan: bandingkan hasil kamera IR dengan termokopel pada lokasi yang sama dan jelaskan sumber selisihnya.</p>
<h4>Batas Cakupan</h4>
<p>Pengukuran suhu permukaan bukan pengukuran langsung suhu sambungan semikonduktor. Kepatuhan batas suhu harus merujuk rating komponen dan kondisi datasheet.</p>
<h4>Keterkaitan</h4>
<p>Gabungkan suhu dengan rugi daya dari uji efisiensi untuk menyelidiki sumber pemanasan dan kebutuhan perbaikan termal.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan permukaan dengan emisivitas berbeda, mengabaikan suhu sekitar, atau menyentuhkan termokopel pada titik yang berubah selama pengujian.</p>
</details>

<details>
<summary><h3>E. Daftar Periksa Validasi Desain Buck–Boost–Buck-Boost Sebelum Produksi</h3></summary>
<p><strong>Brief:</strong> Menyatukan bukti pengujian listrik dan termal sebagai gerbang validasi sebelum desain dilepas ke produksi.</p>
<h4>Tujuan</h4>
<p>Memastikan kinerja desain telah diuji pada rentang operasi yang direncanakan dan setiap hasil memiliki kondisi serta kriteria lulus yang tercatat.</p>
<h4>Poin bahasan</h4>
<ul><li>Verifikasi polaritas, rentang masukan, rentang beban, dan batas komponen.</li><li>Catat efisiensi, riak, respons load step, serta suhu pada titik uji.</li><li>Periksa variasi komponen, tata letak, sambungan, dan pengulangan hasil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi ialah pembuktian melalui pengujian bahwa rancangan memenuhi kriteria yang ditetapkan; matriks uji menghubungkan kondisi, hasil ukur, dan keputusan. Sumber: Erickson &amp; Maksimović (2020), Bab 4, 5, 6, dan 12; TI, SLVA477B dan SLVA372C; MPS, MP1584 Datasheet, Rev. 1.0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa: identifikasi versi skema dan papan; tetapkan masukan, beban, suhu sekitar, serta kriteria lulus; inspeksi komponen dan polaritas tanpa daya; ukur tegangan keluaran dan riak; hitung efisiensi; uji langkah beban; rekam suhu; ulangi titik kritis; simpan data mentah dan keputusan. Untuk buck, boost, dan buck-boost, pastikan setiap topologi diuji pada mode operasi yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada buck 24 V ke 12 V, arus masuk 1,05 A dan arus keluar 1,90 A memberi $P_{in}=25{,}2\ \mathrm{W}$, $P_{out}=22{,}8\ \mathrm{W}$, dan $\eta=90{,}476190\ldots\%$; catat titik ini bersama suhu dan riaknya. Latihan: susun matriks uji untuk tiga topologi dan tentukan kriteria lulus tiap pengukuran.</p>
<h4>Batas Cakupan</h4>
<p>Daftar ini tidak menggantikan tinjauan keselamatan, kepatuhan regulasi, atau kualifikasi produksi. Inverter AC berada di luar cakupan dan dibahas pada Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Data subbab A–D menjadi bukti teknis untuk keputusan revisi, pelepasan desain, dan dokumentasi produksi.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah konfigurasi tanpa mencatatnya, menguji hanya satu titik beban, atau menyatakan lulus tanpa kriteria tertulis dan data yang dapat ditelusuri.</p>
</details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Erickson, R. W., &amp; Maksimović, D. (2020). <em>Fundamentals of Power Electronics</em> (Edisi ke-3). Springer Nature. ISBN 978-3-030-43879-1.</li>
<li>Hart, D. W. (2011). <em>Power Electronics</em>. McGraw-Hill.</li>
<li>Mohan, N., Undeland, T. M., &amp; Robbins, W. P. (2003). <em>Power Electronics: Converters, Applications, and Design</em> (Edisi ke-3). John Wiley &amp; Sons.</li>
<li>Monolithic Power Systems. (2011). <em>MP1584: 3A, 1.5MHz, 28V Step-Down Converter Datasheet</em> (Rev. 1.0).</li>
<li>Rashid, M. H. (2014). <em>Power Electronics: Devices, Circuits, and Applications</em> (Edisi ke-4). Pearson.</li>
<li>Texas Instruments. (2014). <em>Basic Calculation of a Boost Converter's Power Stage</em> (SLVA372C, Rev. D).</li>
<li>Texas Instruments. (2015). <em>Basic Calculation of a Buck Converter's Power Stage</em> (SLVA477B, Rev. Agustus 2015).</li>
<li>Texas Instruments. (2023). <em>LM2576xx Series SIMPLE SWITCHER Power Converter 3-A Step-Down Voltage Regulator Datasheet</em> (SNVS107G, rev. Maret 2023).</li>
</ul>

