<h1>SCR dan TRIAC: Kontrol Fasa dengan DIAC</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> SCR triggering; latching current; TRIAC bidirectional; DIAC trigger; kontrol fasa dengan RC trigger; aplikasi dimmer. TIDAK membahas IGBT (dibahas di Buku 19, rumpun Elektronika Daya).</p>

<p><em>Identitas Kurikulum:</em> Bidang 04. KELISTRIKAN, Cabang Elektronika, Semikonduktor, dan Mikroelektronika, Rumpun Elektronika Daya. Struktur: 20 bab, 104 subbab.</p>

<ul>
<li>Bab 1: Keluarga Tiristor dan Peran Kontrol Fasa pada Daya AC (5 subbab)</li>
<li>Bab 2: Struktur PNPN dan Model Dua-Transistor SCR (5 subbab)</li>
<li>Bab 3: Karakteristik Statis SCR: VBO, Arus Latching (IL), dan Arus Holding (IH) (5 subbab)</li>
<li>Bab 4: Dinamika Penyalaan (Turn-On), Batas di/dt, dan Batas dv/dt SCR (5 subbab)</li>
<li>Bab 5: Metode Komutasi Alami dan Proteksi Gate SCR (5 subbab)</li>
<li>Bab 6: Penyearah Terkendali Setengah Gelombang Satu Fasa dengan Beban Resistif (6 subbab)</li>
<li>Bab 7: Penyearah Terkendali Setengah Gelombang Beban RL dan Dioda Freewheeling (5 subbab)</li>
<li>Bab 8: Penyearah Terkendali Jembatan Satu Fasa: Penuh dan Setengah Terkendali (6 subbab)</li>
<li>Bab 9: Struktur dan Operasi Dua Arah TRIAC (5 subbab)</li>
<li>Bab 10: Empat Kuadran Pemicuan Gate TRIAC dan Sensitivitas IGT (6 subbab)</li>
<li>Bab 11: Karakteristik Breakover dan Simetri DIAC sebagai Elemen Pemicu (5 subbab)</li>
<li>Bab 12: Jaringan RC Phase-Shifter dan Perhitungan Sudut Tembak (Firing Angle) (5 subbab)</li>
<li>Bab 13: Kombinasi RC dan DIAC untuk Pemicuan Stabil serta Penanganan Histeresis (5 subbab)</li>
<li>Bab 14: Pengendali Tegangan AC (AC Voltage Controller) Satu Fasa Beban R dan RL (6 subbab)</li>
<li>Bab 15: Rancangan Dimmer Lampu Pijar dan Pengatur Daya Pemanas Resistif (5 subbab)</li>
<li>Bab 16: Pengendalian Kecepatan Motor AC Universal dengan TRIAC (5 subbab)</li>
<li>Bab 17: Rancangan Rangkaian Snubber RC untuk Proteksi dv/dt Komutasi TRIAC (5 subbab)</li>
<li>Bab 18: Isolasi Galvanik Pemicuan: Optotriac Zero-Crossing dan Random-Phase (5 subbab)</li>
<li>Bab 19: Harmonisa Arus, Faktor Daya, dan Filter EMI pada Kontrol Fasa (5 subbab)</li>
<li>Bab 20: Manajemen Termal, Proteksi Arus Lebih, dan Pengukuran Lab Kontrol Fasa (5 subbab)</li>
</ul>


<details>
<summary><h2>Bab 1: Keluarga Tiristor dan Peran Kontrol Fasa pada Daya AC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan tiristor sebagai sakelar semikonduktor terkendali dan menjelaskan penggunaan SCR, TRIAC, serta DIAC dalam pengaturan daya AC. Pembahasan bergerak dari mekanisme penyakelaran menuju pemicu RC dan prinsip kerja peredup lampu, dengan penekanan pada hubungan antara sudut penyalaan dan tegangan beban.</p>

<details>
<summary><h3>A. Tiristor sebagai Sakelar Daya Terkendali</h3></summary>
<p><strong>Brief:</strong> Tiristor menahan arus dalam keadaan tertentu, lalu berpindah ke keadaan menghantar setelah dipicu; pada rangkaian AC, sifat ini memungkinkan pengendalian daya melalui waktu penyalaan.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi fungsi anoda, katoda, dan gerbang serta membedakan keadaan menahan dan menghantar pada tiristor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur dasar SCR sebagai perangkat semikonduktor empat lapis dengan tiga terminal.</li>
<li>Keadaan menahan maju, keadaan menahan balik, dan keadaan menghantar.</li>
<li>Perbedaan pengendalian penyalaan melalui gerbang dan penghentian arus melalui rangkaian daya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus anoda $i_A$ dan arus gerbang $i_G$ dinyatakan dalam ampere (A); tegangan anoda-katoda $v_{AK}$ dan tegangan gerbang-katoda $v_{GK}$ dinyatakan dalam volt (V). Tiristor yang dipicu tetap menghantar setelah sinyal gerbang dilepas apabila arus anoda melampaui arus penahan kait dan polaritasnya mendukung penghantaran. Sumber: Rashid (2014), Bab 10; Mohan, Undeland, dan Robbins (2003), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif, arus sesaat setelah penyalaan dapat dihitung dari $i_A(t)=v_s(t)/R$, dengan $R$ dalam ohm ($\Omega$). Prosedur analisis: tentukan polaritas sumber, periksa arah arus yang diizinkan perangkat, tentukan apakah arus gerbang mencapai kondisi pemicuan, lalu periksa apakah arus anoda melampaui arus penahan kait.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber sesaat $v_s=12\ \mathrm{V}$ memasok resistor $R=24\ \Omega$ melalui SCR yang telah menghantar. Arus anoda adalah $i_A=12/24=0{,}5\ \mathrm{A}$, tepat, dengan asumsi jatuh tegangan SCR diabaikan. Latihan: jika arus anoda yang terhitung $0{,}30\ \mathrm{A}$, tentukan apakah SCR tetap menghantar apabila arus penahan kait perangkat adalah $0{,}25\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi uraian pada keluarga tiristor dan prinsip sakelar terkendali yang diperlukan untuk memahami SCR, TRIAC, dan DIAC. IGBT tidak dibahas di sini dan menjadi cakupan Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi pembahasan pemicuan dan arus penahan kait SCR pada Subbab B, lalu berlanjut ke penyakelaran dua arah TRIAC pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap sinyal gerbang harus terus diberikan agar tiristor tetap menghantar. Mengabaikan polaritas sumber saat menentukan apakah perangkat berada dalam kondisi menahan atau menghantar.</p>
</details>

<details>
<summary><h3>B. Pemicuan SCR dan Arus Penahan Kait</h3></summary>
<p><strong>Brief:</strong> SCR mulai menghantar ketika kondisi bias dan pemicuan gerbang terpenuhi; setelah itu, arus anoda harus mencapai arus penahan kait agar penghantaran berlanjut tanpa sinyal gerbang.</p>
<h4>Tujuan</h4>
<p>Menentukan kondisi penyalaan SCR dan memeriksa keberlanjutan penghantarannya dengan membandingkan arus anoda terhadap arus penahan kait.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemicuan gerbang pada SCR yang dibias maju.</li>
<li>Arus penahan kait sebagai batas arus untuk mempertahankan penghantaran setelah pemicuan.</li>
<li>Pemadaman SCR ketika arus anoda turun di bawah arus penahan atau polaritasnya berbalik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus penahan kait $I_L$ adalah arus anoda minimum yang harus dicapai sesaat setelah pemicuan agar SCR tetap menghantar setelah arus gerbang dihilangkan; satuannya ampere (A). Arus pemicu gerbang $I_G$ juga dinyatakan dalam ampere (A), sedangkan nilai pemicuan yang dijamin harus merujuk pada lembar data komponen. Sumber: Rashid (2014), Bab 10; STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinus $v_s(t)=V_m\sin(\omega t)$ dan resistor seri $R$, arus anoda setelah SCR menyala adalah $i_A(t)=V_m\sin(\omega t)/R$ selama jalur penghantarannya berlaku. Prosedur: verifikasi bias maju, berikan arus gerbang yang memenuhi spesifikasi, hitung arus anoda sesaat, lalu bandingkan dengan $I_L$; gunakan nilai batas komponen yang sesuai dengan kondisi suhu dan operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada saat pemicuan, $V_m\sin(\omega t)=30\ \mathrm{V}$ dan $R=100\ \Omega$, sehingga $i_A=30/100=0{,}30\ \mathrm{A}$. Jika $I_L=0{,}25\ \mathrm{A}$, arus anoda melampaui arus penahan kait sebesar $0{,}05\ \mathrm{A}$ dan memenuhi syarat kait dalam model resistif tersebut. Latihan: untuk $I_L=0{,}35\ \mathrm{A}$ pada kondisi yang sama, tentukan apakah arus anoda mencapai arus penahan kait.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pemicuan SCR, arus penahan kait, dan pemadaman melalui penurunan arus pada rangkaian AC. Rancangan pemicu terisolasi yang kompleks tidak dibahas; IGBT tidak dibahas di sini dan menjadi cakupan Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep keadaan tiristor dari Subbab A. Syarat pemicuan dan penghentian arus menjadi pembanding untuk memahami konduksi dua arah TRIAC pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus penahan kait $I_L$ dengan arus penahan penghantaran setelah keadaan tunak. Mengasumsikan pemicuan gerbang akan berhasil tanpa memeriksa bias maju dan batas arus gerbang pada lembar data.</p>
</details>

<details>
<summary><h3>C. TRIAC Dua Arah dan DIAC sebagai Pemicu</h3></summary>
<p><strong>Brief:</strong> TRIAC dapat mengendalikan arus pada kedua setengah siklus AC, sedangkan DIAC menyediakan pemicuan dua arah ketika tegangan pemicunya mencapai ambang tertentu.</p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan fungsi TRIAC dan DIAC dalam membentuk sakelar AC yang dapat dipicu pada kedua polaritas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Terminal utama TRIAC dan kemampuan menghantar pada kedua arah arus.</li>
<li>Pengaruh polaritas tegangan dan gerbang terhadap pemicuan TRIAC.</li>
<li>Karakteristik DIAC yang menghantar setelah tegangan ambang pemicuan tercapai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus terminal utama TRIAC $i_T$ dinyatakan dalam ampere (A); tegangan antarterminal utamanya $v_T$ dinyatakan dalam volt (V). Tegangan pemicu DIAC $V_{BO}$ adalah besar tegangan saat perangkat mulai beralih ke keadaan menghantar, dinyatakan dalam volt (V); nilai aktual bergantung pada komponen. Sumber: Rashid (2014), Bab 10; STMicroelectronics, Application Note AN440; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sudut penyalaan $\alpha$ menyatakan waktu pemicuan relatif terhadap awal setengah siklus, dengan $0\leq\alpha\leq\pi$ rad. Dalam rangkaian pemicu DIAC, kapasitor mengisi melalui resistor; ketika tegangan kapasitor mencapai ambang DIAC, DIAC menghantar dan mengirim pulsa ke gerbang TRIAC. Prosedur: tentukan ambang DIAC dari lembar data, telusuri pengisian kapasitor, lalu periksa apakah pulsa gerbang memadai untuk memicu TRIAC pada polaritas setengah siklus yang bersangkutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika tegangan sesaat pada kapasitor mencapai $V_{BO}=32\ \mathrm{V}$, DIAC mulai menghantar pada ambang tersebut menurut model ideal; nilai ambang ini bukan tegangan keluaran beban. Latihan: sebuah DIAC memiliki ambang nominal $28\ \mathrm{V}$; tentukan tegangan kapasitor saat DIAC mulai menghantar menurut model ideal dan sebutkan satu parameter lembar data yang perlu diperiksa sebelum memilih komponennya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas fungsi TRIAC dua arah dan DIAC sebagai pemicu dalam rangkaian kontrol fasa. Karakterisasi rinci semua kuadran pemicuan tidak diperluas; IGBT tidak dibahas di sini dan menjadi cakupan Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan prinsip tiristor pada Subbab A dan pemicuan pada Subbab B. Rangkaian pemicu berbasis resistor-kapasitor yang menggunakan DIAC dibahas lebih lanjut pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap TRIAC menghantar tanpa batas setelah dipicu, padahal arus beban yang turun di bawah arus penahan dapat memadamkannya. Menggunakan nilai ambang DIAC tipikal tanpa memeriksa toleransi pada lembar data.</p>
</details>

<details>
<summary><h3>D. Kontrol Fasa dengan Pemicu RC</h3></summary>
<p><strong>Brief:</strong> Jaringan resistor-kapasitor mengatur waktu pengisian kapasitor, sedangkan DIAC meneruskan pulsa gerbang ketika tegangan kapasitor mencapai ambangnya; perubahan waktu tersebut mengubah sudut penyalaan TRIAC.</p>
<h4>Tujuan</h4>
<p>Menghubungkan perubahan sudut penyalaan dengan tegangan RMS beban resistif pada pengendali fasa TRIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengisian kapasitor melalui jaringan resistor-kapasitor setiap setengah siklus.</li>
<li>Pembentukan pulsa pemicu saat tegangan kapasitor mencapai ambang DIAC.</li>
<li>Hubungan sudut penyalaan, bentuk gelombang keluaran, dan tegangan RMS beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sudut penyalaan $\alpha$ dinyatakan dalam radian (rad); tegangan sumber RMS $V_s$ dan tegangan beban RMS $V_o$ dinyatakan dalam volt (V). Untuk model sumber sinus dan beban resistif, TRIAC menghantar dari $\alpha$ hingga $\pi$ pada setiap setengah siklus. Sumber: Rashid (2014), Bab 10; Mohan, Undeland, dan Robbins (2003), Bab 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengendalian simetris TRIAC dengan beban resistif, $V_o=V_s\sqrt{1-\frac{\alpha}{\pi}+\frac{\sin(2\alpha)}{2\pi}}$, dengan $0\leq\alpha\leq\pi$. Prosedur: tentukan $V_s$ dan $\alpha$, substitusikan keduanya dalam radian, hitung nilai di dalam akar, lalu kalikan akarnya dengan $V_s$. Rumus ini mengabaikan jatuh tegangan perangkat dan tidak berlaku langsung untuk beban induktif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_s=100\ \mathrm{V}$ dan $\alpha=\pi/2$, diperoleh $V_o=100\sqrt{1-\frac{1}{2}+\frac{\sin\pi}{2\pi}}=100/\sqrt{2}\ \mathrm{V}$, tepat menurut model ideal. Latihan: hitung $V_o$ untuk $V_s=120\ \mathrm{V}$ dan $\alpha=\pi/3$, dengan menggunakan rumus yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Model dibatasi pada sumber sinus, pemicuan simetris, TRIAC, dan beban resistif. Analisis beban induktif serta rancangan penekan laju perubahan tegangan tidak dikembangkan; IGBT tidak dibahas di sini dan menjadi cakupan Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan mekanisme TRIAC-DIAC dari Subbab C dan menyediakan dasar hitung bagi pembahasan peredup lampu pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan sudut dalam derajat ke rumus yang mengharuskan radian. Menggunakan persamaan beban resistif untuk beban induktif tanpa memperhitungkan perubahan sudut pemadaman.</p>
</details>

<details>
<summary><h3>E. Peredup Lampu dan Batas Penerapan</h3></summary>
<p><strong>Brief:</strong> Peredup lampu berbasis TRIAC mengubah daya yang diterima beban dengan mengatur sudut penyalaan; hasilnya bergantung pada jenis lampu, rangkaian pemicu, dan batas komponen.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan RMS keluaran ideal peredup berbeban resistif dan mengidentifikasi batas penerapan model tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur energi dari sumber AC melalui TRIAC menuju beban lampu.</li>
<li>Pengaruh pengaturan sudut penyalaan terhadap tegangan RMS beban.</li>
<li>Kebutuhan memeriksa kecocokan peredup, beban, batas arus, dan gangguan listrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daya nyata beban resistif $P$ dinyatakan dalam watt (W), resistansi $R$ dalam ohm ($\Omega$), dan tegangan RMS beban $V_o$ dalam volt (V). Untuk beban resistif, $P=V_o^2/R$; hubungan ini tidak mewakili seluruh karakteristik lampu yang memiliki rangkaian elektronik internal. Sumber: Mohan, Undeland, dan Robbins (2003), Bab 2; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $V_o=V_s\sqrt{1-\frac{\alpha}{\pi}+\frac{\sin(2\alpha)}{2\pi}}$ untuk memperoleh tegangan RMS, lalu hitung daya beban resistif dengan $P=V_o^2/R$. Prosedur: tentukan tegangan sumber dan sudut penyalaan, hitung $V_o$, kemudian hitung $P$; setelah itu, cocokkan arus dan tegangan hasil dengan batas komponen serta ketentuan yang berlaku untuk emisi arus harmonik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_s=100\ \mathrm{V}$, $\alpha=\pi/2$, dan $R=50\ \Omega$, Subbab D memberi $V_o=100/\sqrt{2}\ \mathrm{V}$. Maka $P=(100/\sqrt{2})^2/50=100\ \mathrm{W}$, tepat pada model beban resistif. Latihan: dengan sumber dan beban yang sama, hitung tegangan RMS dan daya ideal saat $\alpha=\pi/3$.</p>
<h4>Batas Cakupan</h4>
<p>Penerapan yang dibahas adalah prinsip peredup AC dengan TRIAC dan pemicu RC-DIAC, bukan rancangan produk siap pakai atau penilaian kesesuaian setiap jenis lampu. Kepatuhan emisi harus dinilai terhadap ruang lingkup dan metode IEC 61000-3-2; IGBT tidak dibahas di sini dan menjadi cakupan Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan persamaan kontrol fasa pada Subbab D dan menutup alur bab dari keluarga tiristor pada Subbab A menuju pemanfaatannya dalam pengaturan daya AC.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan persentase tegangan RMS dengan persentase daya tanpa menghitung hubungan kuadrat pada beban resistif. Menganggap semua lampu dapat diredupkan dengan peredup TRIAC tanpa memeriksa kompatibilitas beban dan batas arus harmonik.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Struktur PNPN dan Model Dua-Transistor SCR</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan struktur empat lapis SCR dan model ekuivalen dua-transistor untuk menjelaskan aksi regeneratif serta pemicuan gerbang. Pembahasan menghubungkan model tersebut dengan arus picu, arus kait, dan arus tahan; penerapan pengendalian fasa dibatasi pada konteks bab-bab berikutnya.</p>

<details>
<summary><h3>A. Struktur Empat Lapis PNPN</h3></summary>
<p><strong>Brief:</strong> SCR adalah komponen semikonduktor empat lapis dengan susunan PNPN, tiga sambungan, dan tiga terminal. Struktur ini menerangkan kondisi pemblokiran maju, penghantaran, serta peran gerbang dalam mengawali konduksi.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi lapisan, sambungan, terminal, dan kondisi dasar SCR dari susunan PNPN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan lapisan P1–N1–P2–N2 dan sambungan J1, J2, serta J3.</li>
<li>Anoda terhubung ke P1, katoda ke N2, dan gerbang ke P2.</li>
<li>Pemblokiran maju saat J1 dan J3 bias maju, sedangkan J2 bias mundur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SCR adalah penyearah terkendali silikon dengan terminal anoda A, katoda K, dan gerbang G. Tegangan anoda-katoda dinyatakan sebagai $V_{AK}$ dalam volt (V), sedangkan arus anoda dan gerbang masing-masing $I_A$ dan $I_G$ dalam ampere (A). Sumber: Rashid (2014), Bab 10; Hart (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan anoda positif terhadap katoda, kondisi pemblokiran maju dapat dituliskan $V_{AK} \gt 0$ dan sambungan tengah J2 tetap bias mundur sebelum pemicuan. Untuk membaca struktur, urutkan lapisan dari anoda ke katoda sebagai P1–N1–P2–N2, lalu tandai gerbang pada P2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: susunan P1–N1–P2–N2 memiliki empat lapisan dan tiga sambungan, sebab sambungan terbentuk pada setiap batas lapisan berurutan: J1, J2, dan J3. Latihan: gambarkan susunan tersebut dan tunjukkan terminal A, K, serta G.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada struktur SCR dan bias sambungannya; tidak membahas IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Struktur PNPN menjadi dasar model dua-transistor pada Subbab B dan menjadi prasyarat untuk memahami pemicuan pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menempatkan gerbang pada lapisan N2, padahal terminal G terhubung ke P2. Kesalahan lain ialah menganggap SCR menghantar hanya karena $V_{AK}$ positif, tanpa memperhitungkan keadaan J2 dan pemicuan.</p>
</details>

<details>
<summary><h3>B. Model Ekuivalen Dua-Transistor</h3></summary>
<p><strong>Brief:</strong> Susunan PNPN dapat direpresentasikan sebagai transistor PNP dan NPN yang saling terhubung. Model ini memperlihatkan umpan balik regeneratif yang membuat SCR beralih dari keadaan pemblokiran ke keadaan menghantar.</p>
<h4>Tujuan</h4>
<p>Menurunkan hubungan arus model dua-transistor dan menentukan syarat regenerasi dari nilai penguatan arus yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemisahan struktur PNPN menjadi transistor PNP Q1 dan NPN Q2.</li>
<li>Hubungan kolektor Q1 dengan basis Q2, dan kolektor Q2 dengan basis Q1.</li>
<li>Syarat regenerasi melalui jumlah penguatan arus basis bersama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Penguatan arus basis bersama Q1 dan Q2 dinyatakan sebagai $\alpha_1$ dan $\alpha_2$, tanpa satuan. Arus bocor kolektor masing-masing transistor dinyatakan $I_{CBO1}$ dan $I_{CBO2}$ dalam A. Sumber: Rashid (2014), Bab 10; Hart (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam model arus searah sederhana, arus anoda memenuhi $I_A=\frac{I_{CBO1}+I_{CBO2}+\alpha_2 I_G}{1-(\alpha_1+\alpha_2)}$. Regenerasi menuju keadaan menghantar terjadi ketika $\alpha_1+\alpha_2 \geq 1$. Untuk menghitung, jumlahkan penguatan, hitung penyebut, lalu bagi jumlah suku arus pada pembilang dengan penyebut; persamaan ini merupakan model pendekatan, bukan pengganti parameter lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $\alpha_1=0{,}40$, $\alpha_2=0{,}50$, $I_{CBO1}+I_{CBO2}=20\,\mu\text{A}$, dan $I_G=4\,\text{mA}$, maka pembilangnya $20\,\mu\text{A}+0{,}50(4\,\text{mA})=2{,}02\,\text{mA}$ dan penyebutnya $1-0{,}90=0{,}10$. Jadi, $I_A=20{,}2\,\text{mA}$. Latihan: hitung $I_A$ untuk $\alpha_1=0{,}35$, $\alpha_2=0{,}55$, arus bocor total $10\,\mu\text{A}$, dan $I_G=2\,\text{mA}$.</p>
<h4>Batas Cakupan</h4>
<p>Model digunakan untuk menerangkan regenerasi dan hubungan arus secara konseptual; analisis rinci proses semikonduktor serta IGBT, yang dibahas di Buku 19, berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Model pada subbab ini menjelaskan mengapa pulsa gerbang dapat memulai konduksi, yang dibahas pada Subbab C, serta mengapa SCR dapat tetap menghantar setelah pulsa berakhir, yang dibahas pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang nyata ialah mengabaikan faktor $\alpha_2$ pada suku arus gerbang dalam persamaan model. Kesalahan interpretasi ialah menganggap persamaan berlaku tepat untuk seluruh rentang operasi, padahal nilai penguatan berubah terhadap arus dan suhu.</p>
</details>

<details>
<summary><h3>C. Pemicuan Gerbang dan Aksi Regeneratif</h3></summary>
<p><strong>Brief:</strong> Pemicuan gerbang menyediakan arus yang mengawali proses regeneratif internal SCR. Pemicuan yang andal memerlukan arus dan durasi pulsa yang sesuai, serta kondisi anoda-katoda yang memungkinkan komponen beralih ke keadaan menghantar.</p>
<h4>Tujuan</h4>
<p>Menentukan kebutuhan arus gerbang minimum dari data pemicuan yang diberikan dan membedakannya dari arus anoda.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus gerbang menginjeksikan pembawa muatan ke bagian struktur internal SCR.</li>
<li>Regenerasi meningkatkan arus internal hingga SCR menghantar.</li>
<li>Nilai pemicuan dipengaruhi suhu, kondisi beban, dan variasi parameter komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus pemicu gerbang $I_{GT}$ dinyatakan dalam A; tegangan pemicu gerbang $V_{GT}$ dinyatakan dalam V. Nilai keduanya adalah parameter lembar data pada kondisi uji tertentu, bukan konstanta universal. Sumber: Rashid (2014), Bab 10; Hart (2011), Bab 4; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber gerbang searah $V_S$ dan resistor seri $R_G$, pendekatan arus gerbang ialah $I_G=\frac{V_S-V_{GT}}{R_G}$. Agar memenuhi syarat nominal, pilih nilai yang menghasilkan $I_G \geq I_{GT}$, kemudian periksa batas arus dan daya gerbang pada lembar data. Gunakan kondisi uji yang sesuai dengan rancangan dan sediakan margin yang ditetapkan berdasarkan variasi komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_S=5\,\text{V}$, $V_{GT}=1\,\text{V}$, dan $R_G=800\,\Omega$, arus gerbang ideal ialah $(5-1)/800=0{,}005\,\text{A}=5\,\text{mA}$. Jika $I_{GT}=4\,\text{mA}$, nilai ideal tersebut memenuhi syarat nominal. Latihan: hitung $I_G$ untuk $V_S=12\,\text{V}$, $V_{GT}=1{,}5\,\text{V}$, dan $R_G=2{,}1\,\text{k}\Omega$, lalu bandingkan dengan $I_{GT}=5\,\text{mA}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemicuan gerbang SCR secara konseptual dan hitungan resistor sederhana, bukan rancangan penggerak terisolasi terperinci; IGBT, yang dibahas di Buku 19, tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Pemicuan pada subbab ini merupakan penerapan model regeneratif Subbab B. Keberhasilan pulsa gerbang selanjutnya dinilai dari arus kait dan arus tahan pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain ialah memilih resistor berdasarkan arus nominal tanpa memeriksa batas daya gerbang. Kesalahan lain ialah menganggap pulsa gerbang yang cukup menjamin SCR tetap menghantar setelah pulsa dihilangkan.</p>
</details>

<details>
<summary><h3>D. Arus Kait dan Arus Tahan</h3></summary>
<p><strong>Brief:</strong> Arus kait dan arus tahan menggambarkan dua keadaan berbeda dalam mempertahankan konduksi SCR. Pembedaan keduanya diperlukan untuk menilai apakah SCR berhasil mengunci setelah pemicuan dan kapan konduksinya berakhir.</p>
<h4>Tujuan</h4>
<p>Menghitung margin arus terhadap nilai arus kait dan arus tahan dari data beban yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus kait $I_L$ adalah arus anoda minimum agar SCR tetap menghantar setelah sinyal gerbang dilepas.</li>
<li>Arus tahan $I_H$ adalah arus anoda minimum untuk mempertahankan konduksi setelah SCR telah terkunci.</li>
<li>Dalam kondisi uji yang sama, nilai $I_L$ lazimnya lebih besar daripada $I_H$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ dan $I_H$ dinyatakan dalam A dan bergantung pada tipe komponen serta kondisi pengujian. Sumber: Hart (2011), Bab 4; Rashid (2014), Bab 10; STMicroelectronics, Application Note AN440: <em>Characteristics of SCRs and TRIACs</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif searah, arus tunak pendekatan adalah $I_A=\frac{V_S-V_T}{R_L}$, dengan $V_S$ tegangan sumber (V), $V_T$ jatuh tegangan SCR saat menghantar (V), dan $R_L$ resistansi beban ($\Omega$). Bandingkan arus tersebut dengan $I_L$ sesaat setelah pemicuan dan dengan $I_H$ selama keadaan menghantar; arus beban harus melampaui ambang yang relevan agar konduksi bertahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_S=24\,\text{V}$, $V_T=1{,}2\,\text{V}$, dan $R_L=100\,\Omega$, diperoleh $I_A=(24-1{,}2)/100=0{,}228\,\text{A}$. Jika $I_L=0{,}15\,\text{A}$ dan $I_H=0{,}05\,\text{A}$, arus beban melampaui keduanya. Latihan: dengan $V_S=12\,\text{V}$, $V_T=1\,\text{V}$, dan $R_L=220\,\Omega$, tentukan apakah arus beban melampaui $I_L=60\,\text{mA}$ dan $I_H=20\,\text{mA}$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada makna dan pemeriksaan arus kait serta arus tahan SCR; perilaku TRIAC dua arah dibahas pada bagian lain buku. IGBT, yang dibahas di Buku 19, tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini meneruskan pembahasan pemicuan gerbang pada Subbab C dan menyiapkan pemahaman tentang penghentian konduksi serta pengendalian arus pada bab-bab aplikasi berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menyamakan $I_L$ dengan $I_H$ meskipun keduanya menjelaskan tahap operasi yang berbeda. Kesalahan hitung lainnya ialah memakai tegangan sumber penuh pada resistor beban tanpa mengurangi jatuh tegangan SCR.</p>
</details>

<details>
<summary><h3>E. Peralihan Keadaan dan Batas Penggunaan Model</h3></summary>
<p><strong>Brief:</strong> Model dua-transistor menjelaskan kecenderungan SCR untuk beralih secara regeneratif, tetapi tidak menggambarkan seluruh batas dinamis komponen. Pemahaman tentang kondisi model dan parameter lembar data mencegah penarikan kesimpulan yang melampaui asumsi.</p>
<h4>Tujuan</h4>
<p>Mengevaluasi apakah kesimpulan dari model regeneratif sesuai dengan kondisi dan batas parameter yang diberikan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan penguatan internal terhadap arus dan suhu memengaruhi kecenderungan regenerasi.</li>
<li>Arus pemicu, arus kait, dan arus tahan memiliki definisi operasional yang berbeda.</li>
<li>Karakteristik dinamis dan batas tegangan perlu diperiksa pada lembar data komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha_1+\alpha_2$ adalah jumlah penguatan arus basis bersama dalam model dua-transistor dan tidak bersatuan. $I_{GT}$, $I_L$, dan $I_H$ masing-masing menyatakan arus pemicu gerbang, arus kait, dan arus tahan dalam A. Sumber: Rashid (2014), Bab 10; Hart (2011), Bab 4; STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan syarat model $\alpha_1+\alpha_2 \geq 1$ untuk mengenali kondisi regenerasi ideal. Prosedurnya: tentukan keadaan bias, periksa apakah gerbang menerima pemicuan yang memenuhi lembar data, lalu evaluasi arus anoda terhadap $I_L$ dan $I_H$. Syarat penguatan tersebut tidak menggantikan pemeriksaan batas tegangan, arus, suhu, dan laju perubahan arus pada lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $\alpha_1=0{,}48$ dan $\alpha_2=0{,}53$, jumlahnya $1{,}01 \geq 1$, sehingga model menunjukkan kecenderungan regenerasi. Nilai itu sendiri tidak membuktikan bahwa operasi aman karena batas tegangan dan arus belum diperiksa. Latihan: untuk $\alpha_1=0{,}44$ dan $\alpha_2=0{,}52$, hitung jumlah penguatan dan nyatakan apakah syarat regenerasi ideal terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup pembahasan struktur dan model SCR tanpa merancang rangkaian kontrol fasa; pemicuan TRIAC oleh DIAC, rangkaian RC, dan aplikasi peredup lampu dibahas pada bab-bab terkait. IGBT, yang dibahas di Buku 19, berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum hubungan antara struktur PNPN pada Subbab A, model dua-transistor pada Subbab B, pemicuan pada Subbab C, dan syarat arus pada Subbab D. Bab berikutnya dapat menggunakan dasar tersebut untuk membahas pemicuan perangkat dalam rangkaian.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan analisis ialah menyimpulkan operasi aman hanya dari $\alpha_1+\alpha_2 \geq 1$ tanpa memeriksa batas komponen. Kesalahan lain ialah menganggap model sederhana mencakup seluruh perilaku dinamis SCR.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Karakteristik Statis SCR: VBO, Arus Latching (IL), dan Arus Holding (IH)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan karakteristik statis SCR yang menentukan kondisi penyalaan dan kemampuan perangkat mempertahankan konduksi setelah dipicu. Pembahasan membedakan tegangan tembus maju, arus latching, dan arus holding, serta menunjukkan cara membaca dan menerapkan besaran tersebut dalam analisis rangkaian.</p>

<details>
<summary><h3>A. Struktur SCR dan Kurva Karakteristik Statis</h3></summary>
<p><strong>Brief:</strong> Mengenalkan struktur dan daerah operasi SCR sebagai dasar untuk membaca parameter pemicuan serta konduksi.</p>
<h4>Tujuan</h4>
<p>Peserta dapat mengidentifikasi tiga daerah operasi SCR pada kurva arus-tegangan dan membedakan keadaan padam dari keadaan konduksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Struktur empat lapis PNPN dan terminal anoda, katoda, serta gerbang.</li>
<li>Daerah pemblokiran balik, pemblokiran maju, dan konduksi maju.</li>
<li>Pengaruh arus gerbang terhadap penyalaan SCR.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>SCR adalah sakelar semikonduktor empat lapis dengan tiga terminal: anoda (A), katoda (K), dan gerbang (G). Tegangan anoda-katoda dinyatakan sebagai $V_{AK}$ dalam volt (V), arus anoda sebagai $I_A$ dalam ampere (A), dan arus gerbang sebagai $I_G$ dalam ampere (A). Pada pemblokiran maju, $V_{AK}$ positif tetapi SCR belum menghantar; penyalaan dapat terjadi akibat pulsa gerbang atau tercapainya tegangan tembus maju. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemblokiran maju, kondisi sebelum penyalaan dapat ditulis $V_{AK} \gt 0$ dan $I_A$ hanya sebesar arus bocor. Setelah penyalaan, arus anoda ditentukan terutama oleh rangkaian luar. Prosedur membaca kurva: tentukan polaritas $V_{AK}$, identifikasi keadaan pemblokiran atau konduksi, lalu periksa apakah pemicuan gerbang atau tegangan tembus telah terjadi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah SCR berada pada $V_{AK}=40\ \mathrm{V}$ dengan arus bocor $I_A=2\ \mathrm{mA}$. Karena arus tersebut masih berada pada tingkat bocor dan tidak diberikan pemicu, perangkat berada pada pemblokiran maju. Latihan: pada kurva karakteristik, tentukan daerah operasi ketika $V_{AK}$ negatif dan arus anoda mendekati nol.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada karakteristik statis SCR dan tidak menguraikan perancangan pemicu RC atau dimmer. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar bagi subbab B yang membahas tegangan tembus maju; pembahasan dilanjutkan ke arus latching pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap SCR langsung menghantar hanya karena $V_{AK}$ positif adalah keliru; polaritas maju saja tidak cukup sebelum pemicuan. Arus bocor saat pemblokiran juga tidak boleh disamakan dengan arus konduksi.</p>
</details>

<details>
<summary><h3>B. Tegangan Tembus Maju VBO</h3></summary>
<p><strong>Brief:</strong> Menjelaskan tegangan tembus maju saat gerbang terbuka serta kaitannya dengan batas operasi dan penyalaan SCR.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menjelaskan arti $V_{BO}$ dan menentukan apakah tegangan kerja rangkaian berada di bawah nilai batas pemblokiran maju yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Makna tegangan tembus maju pada kondisi gerbang terbuka.</li>
<li>Perbedaan penyalaan melalui gerbang dan penyalaan akibat tegangan tembus.</li>
<li>Penggunaan nilai tegangan berulang puncak pada lembar data perangkat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{BO}$ adalah tegangan anoda-katoda saat SCR beralih dari pemblokiran maju ke konduksi dengan gerbang terbuka, dinyatakan dalam volt (V). Nilainya bergantung pada kondisi pengujian, termasuk suhu dan karakteristik perangkat. Dalam desain, batas tegangan pemblokiran maju berulang yang tercantum pada lembar data harus dijadikan acuan; $V_{BO}$ bukan sasaran operasi normal. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat pemeriksaan sederhana ialah $V_{AK,\mathrm{puncak}} \lt V_{\mathrm{DRM}}$, dengan $V_{\mathrm{DRM}}$ sebagai tegangan pemblokiran maju berulang maksimum menurut lembar data. Langkah hitung: tentukan tegangan puncak yang dapat muncul pada SCR, bandingkan dengan nilai batas lembar data, lalu periksa tegangan transien dan margin rancangan secara terpisah. $V_{BO}$ tidak digunakan sebagai nilai kerja yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila tegangan sinusoidal sumber sebesar $120\ \mathrm{V_{rms}}$, nilai puncaknya adalah $120\sqrt{2}\ \mathrm{V}\approx169{,}7\ \mathrm{V}$. Jika lembar data perangkat mencantumkan $V_{\mathrm{DRM}}=400\ \mathrm{V}$, maka $169{,}7\ \mathrm{V}\lt400\ \mathrm{V}$ untuk kondisi ideal tanpa transien. Latihan: untuk sumber $230\ \mathrm{V_{rms}}$ dan perangkat dengan $V_{\mathrm{DRM}}=600\ \mathrm{V}$, hitung nilai puncak dan tentukan apakah syarat ideal tersebut terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup tegangan tembus maju dan pemilihan batas pemblokiran SCR, bukan analisis transien terperinci atau rancangan pelindung lonjakan. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memperkenalkan daerah pemblokiran maju; subbab ini menjelaskan batas peralihannya. Subbab C beralih dari tegangan penyalaan ke arus minimum yang diperlukan setelah pemicuan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $V_{BO}$ sebagai tegangan operasi normal dapat menyebabkan penyalaan tanpa kendali. Membandingkan tegangan efektif sumber langsung dengan batas puncak lembar data juga menghasilkan pemeriksaan yang keliru.</p>
</details>

<details>
<summary><h3>C. Arus Latching IL</h3></summary>
<p><strong>Brief:</strong> Menguraikan arus minimum yang harus dicapai sesaat setelah pemicuan agar SCR tetap menghantar ketika sinyal gerbang dilepas.</p>
<h4>Tujuan</h4>
<p>Peserta dapat membedakan arus latching dari arus gerbang dan menghitung kecukupan arus anoda setelah pemicuan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi arus latching dan kaitannya dengan pelepasan pulsa gerbang.</li>
<li>Pengaruh beban dan waktu pemicuan terhadap kenaikan arus anoda.</li>
<li>Perbedaan nilai tipikal dan batas maksimum pada lembar data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus anoda minimum yang harus dicapai agar SCR tetap berada dalam keadaan konduksi setelah arus gerbang dikurangi atau dihilangkan, dinyatakan dalam ampere (A). Nilainya ditentukan dengan kondisi pengujian tertentu dan dapat berbeda antarperangkat. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat penahanan awal setelah pulsa gerbang dilepas ialah $I_A \gt I_L$. Untuk beban resistif, arus awal dapat diperkirakan dengan $I_A=(V_s-V_T)/R$, dengan $V_s$ tegangan sesaat sumber, $V_T$ tegangan jatuh SCR saat menghantar, dan $R$ resistansi beban. Langkah hitung: gunakan tegangan sesaat ketika pemicuan terjadi, hitung arus anoda, kemudian bandingkan dengan $I_L$ lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada saat pemicuan, $V_s=24\ \mathrm{V}$, $V_T=1\ \mathrm{V}$, dan $R=23\ \Omega$. Arus anoda ialah $(24-1)/23=1\ \mathrm{A}$. Jika $I_L=0{,}2\ \mathrm{A}$, maka $1\ \mathrm{A}\gt0{,}2\ \mathrm{A}$ sehingga arus melampaui arus latching. Latihan: hitung arus awal untuk $V_s=12\ \mathrm{V}$, $V_T=1\ \mathrm{V}$, dan $R=55\ \Omega$, lalu bandingkan dengan $I_L=0{,}25\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas arus latching SCR pada rangkaian pemicu dan beban, tanpa merancang pemicu RC atau membahas dimmer. IGBT dibahas di Buku 19, rumpun Elektronika Daya, di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab B membahas kondisi tegangan yang dapat memicu konduksi; subbab ini membahas keberhasilan mempertahankan konduksi sesudah pemicuan. Subbab D membandingkan $I_L$ dengan arus holding.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $I_L$ dengan arus gerbang adalah keliru karena $I_L$ merupakan arus anoda. Pulsa gerbang yang terlalu singkat dapat gagal menyalakan beban induktif atau beban yang arusnya naik lambat hingga melampaui $I_L$.</p>
</details>

<details>
<summary><h3>D. Arus Holding IH dan Perbedaan terhadap IL</h3></summary>
<p><strong>Brief:</strong> Menjelaskan arus minimum untuk mempertahankan konduksi dan membedakannya dari syarat penguncian awal.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menentukan kondisi pemadaman alami SCR dan membedakan peran $I_H$ dari $I_L$ dalam satu siklus operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi arus holding sebagai batas bawah arus anoda saat konduksi.</li>
<li>Pemadaman ketika arus turun di bawah nilai holding.</li>
<li>Hubungan nilai $I_L$ dan $I_H$ pada kondisi pengujian lembar data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_H$ adalah arus anoda minimum yang diperlukan untuk mempertahankan SCR dalam keadaan konduksi, dinyatakan dalam ampere (A). Jika arus anoda turun di bawah $I_H$ cukup lama sesuai karakteristik perangkat, SCR kembali ke keadaan pemblokiran. Lazimnya $I_L$ lebih besar daripada $I_H$, tetapi nilai yang berlaku harus diperiksa pada lembar data dan kondisi pengujian yang sama. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kondisi bertahan dapat ditulis $I_A \gt I_H$; pemadaman terjadi ketika $I_A \lt I_H$ dalam durasi yang memadai. Untuk beban resistif, arus sesaat dapat dihitung dengan $I_A=V_{AK}/R$. Prosedur: hitung atau ukur arus anoda sepanjang siklus, cari saat arus turun melewati $I_H$, lalu pastikan pemicuan berikutnya diberikan setelah kondisi pemblokiran pulih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: SCR memiliki $I_H=0{,}10\ \mathrm{A}$. Jika arus anoda turun menjadi $0{,}08\ \mathrm{A}$, maka $0{,}08\ \mathrm{A}\lt0{,}10\ \mathrm{A}$; SCR tidak dapat mempertahankan konduksi dan akan padam sesuai karakteristiknya. Latihan: untuk $I_H=0{,}15\ \mathrm{A}$, tentukan apakah arus anoda $0{,}18\ \mathrm{A}$ atau $0{,}12\ \mathrm{A}$ memenuhi syarat bertahan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup arus holding pada SCR dan pemadaman akibat penurunan arus. Komutasi paksa terperinci dan analisis sakelar semikonduktor lain tidak dibahas; IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menjelaskan arus minimum setelah pemicuan; subbab ini menjelaskan arus minimum selama konduksi. Subbab E menerapkan kedua parameter tersebut pada pemilihan komponen dan pemeriksaan rangkaian.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap SCR padam segera ketika sinyal gerbang dihilangkan adalah keliru; setelah terkunci, gerbang tidak mengendalikan pemadaman. Menggunakan $I_H$ sebagai pengganti $I_L$ saat menilai arus awal juga dapat menghasilkan rancangan yang gagal menyala.</p>
</details>

<details>
<summary><h3>E. Penerapan Parameter pada Rangkaian dan Pemeriksaan Desain</h3></summary>
<p><strong>Brief:</strong> Menggabungkan pemeriksaan $V_{BO}$, $I_L$, dan $I_H$ dalam evaluasi rangkaian pemicu SCR serta menetapkan batas penerapannya.</p>
<h4>Tujuan</h4>
<p>Peserta dapat melakukan pemeriksaan berurutan terhadap tegangan pemblokiran, arus awal penguncian, dan arus minimum konduksi berdasarkan nilai lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan tegangan puncak rangkaian dengan batas lembar data.</li>
<li>Verifikasi arus anoda terhadap $I_L$ setelah pemicuan.</li>
<li>Verifikasi kelangsungan konduksi terhadap $I_H$ dan kaitannya dengan pemicu fasa.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter yang diperiksa adalah $V_{AK}$ dalam volt (V), $I_A$ dalam ampere (A), $I_L$ dalam ampere (A), dan $I_H$ dalam ampere (A). Pemeriksaan harus memakai batas maksimum atau minimum yang sesuai pada lembar data, bukan hanya nilai tipikal. Dalam kontrol fasa, rangkaian RC dapat menentukan saat pulsa gerbang diberikan, tetapi tidak menghapus syarat arus anoda untuk penguncian dan kelangsungan konduksi. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), Bab 10; Hart (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan pemeriksaan: (1) pastikan $V_{AK,\mathrm{puncak}} \lt V_{\mathrm{DRM}}$; (2) hitung arus anoda sesaat setelah pemicuan dan pastikan $I_A \gt I_L$; (3) selama konduksi, pastikan arus tidak turun di bawah $I_H$ sebelum keadaan pemadaman yang dikehendaki. Untuk beban resistif, gunakan $I_A=(V_s-V_T)/R$. Untuk beban lain, gunakan hubungan arus-tegangan rangkaian yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: rangkaian 24 V memiliki beban $R=23\ \Omega$, jatuh tegangan SCR $V_T=1\ \mathrm{V}$, $I_L=0{,}2\ \mathrm{A}$, dan $I_H=0{,}1\ \mathrm{A}$. Arus saat pemicuan adalah $(24-1)/23=1\ \mathrm{A}$, sehingga $1\ \mathrm{A}\gt I_L$ dan SCR dapat terkunci. Jika arus kemudian turun menjadi $0{,}08\ \mathrm{A}$, nilainya lebih kecil daripada $I_H$ sehingga SCR padam. Latihan: dengan $R=47\ \Omega$, $V_s=12\ \mathrm{V}$, dan $V_T=1\ \mathrm{V}$, hitung arus anoda dan tentukan apakah memenuhi $I_L=0{,}25\ \mathrm{A}$.</p>
<h4>Batas Cakupan</h4>
<p>Penerapan mencakup pemeriksaan karakteristik statis SCR dalam rangkaian pemicu dan pengantar keterkaitannya dengan kontrol fasa. TRIAC bidireksional, pemicu DIAC, serta dimmer dibahas pada bagian lain sesuai cakupan buku; subbab ini tidak membahasnya secara terperinci. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan dikecualikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D menetapkan definisi dan perbedaan parameter; subbab ini merangkumnya menjadi urutan pemeriksaan desain. Bab berikutnya dapat menerapkan dasar tersebut pada karakteristik TRIAC dan pemicu DIAC.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung arus hanya pada keadaan tunak dapat melewatkan kegagalan penguncian saat pemicuan. Mengabaikan kondisi pengujian lembar data atau variasi parameter antarperangkat juga dapat membuat margin rancangan tidak memadai.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Dinamika Penyalaan (Turn-On), Batas di/dt, dan Batas dv/dt SCR</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan perkembangan konduksi SCR setelah pemicuan, termasuk syarat arus bertahan dan batas laju perubahan arus serta tegangan. Pemahaman batas tersebut digunakan untuk menilai rangkaian pemicu dan peredam transien; nilai desain akhirnya harus dibandingkan dengan lembar data komponen yang dipakai.</p>

<details>
<summary><h3>A. Urutan Penyalaan dan Penyebaran Konduksi SCR</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguraikan perubahan keadaan SCR sejak menerima arus gerbang hingga konduksi menyebar di dalam struktur semikonduktor.</p>
<h4>Tujuan</h4>
<p>Uraikan tiga tahap penyalaan SCR dan bedakan pemicuan gerbang dari penyebaran konduksi ke seluruh area aktif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sebelum pemicuan, SCR dalam keadaan memblokir tegangan maju ketika anoda lebih positif daripada katoda.</li>
<li>Arus gerbang memulai regenerasi internal; konduksi mula-mula terbentuk pada wilayah lokal dekat gerbang.</li>
<li>Konduksi menyebar melintasi area aktif selama waktu penyalaan; arus anoda tidak boleh naik terlalu cepat sebelum penyebaran memadai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$t_{\mathrm{on}}$ adalah waktu penyalaan, dalam sekon, dengan definisi pengukuran yang mengikuti lembar data; $t_d$ menyatakan waktu tunda pemicuan, $t_r$ waktu kenaikan arus, dan $t_s$ waktu penyebaran konduksi apabila digunakan dalam model analisis. Definisi waktu dan uraian penyalaan SCR bersumber pada Mohan et al. (2003), Bab 2, serta STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk definisi pengukuran yang menetapkan waktu penyalaan sebagai jumlah waktu tunda dan waktu kenaikan, gunakan $t_{\mathrm{on}}=t_d+t_r$. Langkah analisis: tentukan definisi waktu pada lembar data, identifikasi kondisi arus gerbang dan arus anoda saat pengukuran, lalu gunakan definisi yang sama ketika membandingkan hasil uji dengan spesifikasi. Jangan menganggap satu definisi waktu berlaku untuk semua lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika hasil pengukuran yang menggunakan definisi tersebut menunjukkan $t_d=2\,\mu\mathrm{s}$ dan $t_r=3\,\mu\mathrm{s}$, maka $t_{\mathrm{on}}=2+3=5\,\mu\mathrm{s}$. Latihan: sebuah hasil uji mencatat $t_d=1{,}5\,\mu\mathrm{s}$ dan $t_r=2{,}5\,\mu\mathrm{s}$; hitung $t_{\mathrm{on}}$ dan sebutkan informasi pengukuran yang perlu dicocokkan sebelum membandingkannya dengan lembar data.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada penyalaan SCR dan pemicuan gerbang. Struktur transistor internal dijelaskan sebatas kebutuhan analisis; IGBT tidak dibahas karena menjadi materi Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melanjutkan pembahasan pemicuan pada bab sebelumnya dan menjadi dasar Subbab B tentang arus latching serta Subbab C tentang batas $di/dt$.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan saat arus gerbang diberikan dengan saat seluruh area SCR telah menghantar. Menggunakan angka waktu penyalaan tanpa memeriksa definisi dan kondisi uji lembar data.</p>
</details>

<details>
<summary><h3>B. Arus Latching dan Arus Holding</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan arus yang diperlukan untuk mempertahankan penyalaan awal dari arus yang mempertahankan konduksi setelah SCR menyala.</p>
<h4>Tujuan</h4>
<p>Tentukan apakah arus anoda pada akhir pulsa gerbang cukup untuk mempertahankan konduksi SCR berdasarkan nilai arus latching pada lembar data.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus latching adalah arus anoda minimum yang diperlukan agar SCR tetap menyala setelah sinyal gerbang dilepas.</li>
<li>Arus holding adalah arus anoda minimum untuk mempertahankan keadaan menyala setelah konduksi mapan.</li>
<li>Arus gerbang, arus latching, dan arus holding adalah besaran berbeda; nilai arus latching dan holding bergantung pada kondisi uji komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus latching dalam ampere, $I_H$ adalah arus holding dalam ampere, dan $I_A$ adalah arus anoda dalam ampere. Definisi serta karakteristik arus latching dan holding bersumber pada Mohan et al. (2003), Bab 2, dan STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat pemeriksaan sederhana setelah pulsa gerbang dilepas adalah $I_A \gt I_L$ pada saat yang ditinjau; keadaan konduksi mapan dipertahankan selama $I_A \gt I_H$, dengan memperhatikan polaritas dan kondisi operasi yang ditentukan. Prosedur: ambil $I_L$ dan $I_H$ dari lembar data, hitung atau ukur arus anoda pada saat pelepasan gerbang dan setelahnya, lalu periksa setiap syarat secara terpisah. Nilai tepat sama dengan batas tidak memberi margin desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $I_L=40\,\mathrm{mA}$ dan arus anoda $I_A=55\,\mathrm{mA}$ ketika gerbang dilepas, selisihnya $55-40=15\,\mathrm{mA}$; syarat sederhana $I_A \gt I_L$ terpenuhi. Latihan: jika $I_H=25\,\mathrm{mA}$ dan arus anoda turun menjadi $20\,\mathrm{mA}$, tentukan apakah konduksi dapat dipertahankan berdasarkan kriteria holding.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas syarat bertahan SCR, bukan pemilihan komponen untuk semua jenis beban. TRIAC memiliki karakteristik bidireksional dan parameter lembar datanya harus diperiksa tersendiri; IGBT tidak dibahas karena menjadi materi Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan urutan penyalaan pada Subbab A dan menjadi dasar untuk menilai laju naik arus pada Subbab C serta keberhasilan pemicuan rangkaian pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $I_L$ sama dengan $I_H$ atau dengan arus gerbang. Menilai arus sesaat tanpa memeriksa apakah arus anoda tetap berada di atas batas setelah pulsa gerbang berakhir.</p>
</details>

<details>
<summary><h3>C. Batas Laju Perubahan Arus di/dt</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas risiko kenaikan arus anoda yang terlalu cepat ketika konduksi baru menyebar dari wilayah lokal di dekat gerbang.</p>
<h4>Tujuan</h4>
<p>Hitung laju kenaikan arus anoda dan bandingkan hasilnya dengan batas $di/dt$ SCR pada lembar data untuk kondisi operasi yang sesuai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus yang meningkat tajam sebelum konduksi menyebar dapat memusatkan disipasi dan pemanasan pada bagian kecil struktur.</li>
<li>Batas $di/dt$ dinyatakan sebagai laju perubahan arus maksimum dalam kondisi uji yang ditetapkan pabrikan.</li>
<li>Induktansi seri dapat membatasi laju kenaikan arus; nilai dan tata letak rangkaian memengaruhi hasil aktual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$di/dt$ adalah laju perubahan arus, lazim dinyatakan dalam $\mathrm{A}/\mu\mathrm{s}$; $I_A$ adalah arus anoda dalam ampere, dan $t$ adalah waktu dalam sekon. Batas penyalaan dan karakteristik laju arus bersumber pada Mohan et al. (2003), Bab 2, serta STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perubahan arus yang mendekati linear, hitung $\frac{di}{dt}=\frac{\Delta I_A}{\Delta t}$. Untuk rangkaian induktif ideal, perkiraan awalnya adalah $\frac{di}{dt}\approx\frac{V}{L}$, dengan $V$ dalam volt dan $L$ dalam henri. Prosedur: tentukan bentuk gelombang arus, hitung laju pada interval awal penyalaan, lalu bandingkan dengan batas lembar data untuk suhu, arus gerbang, dan kondisi uji yang relevan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arus naik dari $0$ menjadi $30\,\mathrm{A}$ dalam $20\,\mu\mathrm{s}$, sehingga $\frac{di}{dt}=\frac{30}{20}=1{,}5\,\mathrm{A}/\mu\mathrm{s}$. Jika batas lembar data yang berlaku adalah $2\,\mathrm{A}/\mu\mathrm{s}$, hasil hitung berada di bawah batas tersebut. Latihan: arus naik $24\,\mathrm{A}$ dalam $8\,\mu\mathrm{s}$; hitung $di/dt$ dan bandingkan dengan batas $2{,}5\,\mathrm{A}/\mu\mathrm{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Contoh perbandingan hanya sah jika angka batas berasal dari lembar data komponen dan kondisi uji yang sesuai; angka pada contoh bukan spesifikasi universal SCR. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan konsep penyebaran konduksi pada Subbab A dan berhubungan dengan arus latching pada Subbab B. Hasilnya dipakai bersama pemeriksaan $dv/dt$ pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kemiringan arus pada interval panjang sehingga lonjakan awal terlewat. Membandingkan hasil dengan batas $di/dt$ tanpa memeriksa kondisi uji yang mendasari spesifikasi.</p>
</details>

<details>
<summary><h3>D. Batas Laju Perubahan Tegangan dv/dt</h3></summary>
<p><strong>Brief:</strong> Subbab ini menerangkan penyalaan tak diinginkan akibat perubahan tegangan anoda-katoda yang cepat dan pendekatan pengendaliannya.</p>
<h4>Tujuan</h4>
<p>Hitung arus perpindahan akibat kapasitansi efektif dan nilai risiko pemicuan tak diinginkan dengan merujuk batas $dv/dt$ lembar data SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan tegangan anoda-katoda dapat mengalirkan arus melalui kapasitansi internal dan memicu aksi regeneratif SCR.</li>
<li>Batas $dv/dt$ menyatakan laju tegangan maksimum dalam kondisi uji yang ditetapkan pabrikan.</li>
<li>Rangkaian peredam RC dapat mengurangi laju perubahan tegangan, tetapi harus dirancang dengan mempertimbangkan energi, arus, dan tegangan komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$dv/dt$ adalah laju perubahan tegangan dalam $\mathrm{V}/\mu\mathrm{s}$; $C$ adalah kapasitansi dalam farad; dan $i_C$ adalah arus melalui kapasitansi dalam ampere. Karakteristik pemicuan akibat laju tegangan bersumber pada STMicroelectronics, AN440; panduan peredam RC untuk TRIAC terdapat pada STMicroelectronics, AN3168. Sumber: Mohan et al. (2003), Bab 2; STMicroelectronics AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Arus kapasitif diperkirakan dengan $i_C=C\frac{dv}{dt}$. Prosedur: tentukan laju tegangan saat transien, hitung arus kapasitif untuk kapasitansi yang relevan, lalu bandingkan laju tersebut dengan batas lembar data SCR. Perhitungan arus kapasitif merupakan pendekatan rangkaian; tidak menyatakan bahwa seluruh arus itu mengalir ke gerbang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $C=10\,\mathrm{nF}$ dan $\frac{dv}{dt}=100\,\mathrm{V}/\mu\mathrm{s}$, maka $i_C=10^{-8}\times10^{8}=1\,\mathrm{A}$. Latihan: untuk $C=4{,}7\,\mathrm{nF}$ dan laju tegangan $50\,\mathrm{V}/\mu\mathrm{s}$, hitung arus kapasitif dan bandingkan laju tegangan dengan batas komponen yang ditentukan pengajar.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas mekanisme $dv/dt$ SCR dan menyebut peredam RC sebagai pendekatan pengendalian; perancangan rinci peredam TRIAC mengacu pada AN3168. IGBT tidak dibahas karena menjadi materi Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi batas arus pada Subbab C. Pemeriksaan kedua batas tersebut diperlukan sebelum menilai pemicu RC, DIAC, atau penggunaan dimmer pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus $i_C$ seluruhnya menjadi arus gerbang. Mengabaikan parasitik rangkaian, kondisi awal tegangan, atau toleransi komponen ketika menilai laju tegangan transien.</p>
</details>

<details>
<summary><h3>E. Penerapan Batas Penyalaan pada Pemicu dan Dimmer</h3></summary>
<p><strong>Brief:</strong> Subbab ini menghubungkan batas penyalaan SCR dengan pemicu RC, pemicu DIAC, TRIAC bidireksional, dan pemeriksaan dimmer berbasis kontrol fasa.</p>
<h4>Tujuan</h4>
<p>Susun pemeriksaan rangkaian pemicu dimmer yang mencakup arus gerbang, arus latching, batas $di/dt$, dan batas $dv/dt$ sesuai spesifikasi komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada pemicu RC, pengisian kapasitor menentukan waktu pemicuan; pulsa gerbang harus memadai untuk memulai penyalaan dan arus beban harus mencapai kondisi latching.</li>
<li>DIAC dapat menghasilkan pulsa pemicu saat tegangan kapasitor mencapai tegangan breakover; TRIAC yang dipicu menghantarkan pada kedua polaritas sesuai kuadran pemicuan dan spesifikasi perangkat.</li>
<li>Kontrol sudut fasa mengubah bagian gelombang yang dihantarkan; transien arus dan tegangan tetap harus diperiksa terhadap batas komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi dalam ohm, $C$ kapasitansi dalam farad, $\tau=RC$ konstanta waktu dalam sekon, dan $\alpha$ sudut pemicuan dalam radian atau derajat. Parameter arus gerbang, latching, holding, serta batas laju perubahan diambil dari lembar data SCR atau TRIAC yang digunakan. Sumber: Mohan et al. (2003), Bab 2; STMicroelectronics, AN440; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu rangkaian RC adalah $\tau=RC$. Untuk sumber sinusoidal dengan frekuensi $f$, hubungan waktu dan sudut adalah $\alpha=2\pi f t_\alpha$ dalam radian, atau $\alpha=360^\circ f t_\alpha$ dalam derajat, dengan $t_\alpha$ waktu dari acuan gelombang sampai pemicuan. Prosedur: tentukan rentang waktu pemicuan, hitung parameter RC sebagai perkiraan awal, verifikasi arus gerbang dan arus beban terhadap $I_L$, lalu periksa $di/dt$ dan $dv/dt$ terhadap lembar data. Perkiraan RC tidak menggantikan analisis rangkaian aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $R=100\,\mathrm{k\Omega}$ dan $C=100\,\mathrm{nF}$, $\tau=100000\times10^{-7}=0{,}01\,\mathrm{s}=10\,\mathrm{ms}$. Pada $f=50\,\mathrm{Hz}$, waktu sebesar $10\,\mathrm{ms}$ bersesuaian dengan $\alpha=360^\circ\times50\times0{,}01=180^\circ$; nilai ini hanya konversi waktu-sudut, bukan prediksi sudut pemicuan rangkaian nyata. Latihan: untuk $R=47\,\mathrm{k\Omega}$ dan $C=220\,\mathrm{nF}$, hitung $\tau$ dan sudut ekuivalen waktu tersebut pada $50\,\mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Dimmer dibahas sebagai contoh kontrol fasa dengan pemicu RC dan DIAC serta TRIAC bidireksional. Analisis ini tidak menggantikan pemeriksaan keselamatan, kompatibilitas elektromagnetik, dan spesifikasi beban; IGBT tidak dibahas karena menjadi materi Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep penyalaan, arus latching, dan batas laju pada Subbab A sampai D; pembahasan berikutnya dalam urutan buku dapat mengembangkan analisis kontrol fasa dan rangkaian dimmer.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai $RC$ langsung menentukan sudut pemicuan tanpa memperhitungkan tegangan sumber, karakteristik DIAC, dan kondisi awal kapasitor. Menganggap TRIAC identik dengan SCR tunggal tanpa memperhatikan arah arus, kuadran pemicuan, dan parameter lembar datanya.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Metode Komutasi Alami dan Proteksi Gate SCR</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemadaman SCR melalui komutasi alami pada rangkaian arus bolak-balik, syarat arus pengunci, serta perlindungan terminal gate. Pembahasan berlanjut ke pemicuan TRIAC dengan DIAC dan jaringan RC untuk pengaturan fasa, dengan dimmer beban resistif sebagai contoh penerapan.</p>

<details>
<summary><h3>A. Komutasi Alami pada Rangkaian Arus Bolak-Balik</h3></summary>
<p><strong>Brief:</strong> Komutasi alami terjadi ketika arus anoda SCR turun di bawah arus penahan akibat bentuk gelombang sumber, tanpa sakelar pemadam eksternal.</p>
<h4>Tujuan</h4>
<p>Menghitung lama interval arus berada di bawah arus penahan dan membandingkannya dengan waktu pemulihan SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus SCR pada beban resistif mengikuti polaritas dan bentuk gelombang sumber.</li>
<li>Pada lintasan arus bolak-balik, arus melewati nol setiap setengah periode.</li>
<li>Pemadaman efektif mensyaratkan arus tetap di bawah arus penahan selama waktu pemulihan yang ditentukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_H$ adalah arus penahan, dalam ampere (A); $I_m$ adalah amplitudo arus sinusoidal, dalam A; $f$ adalah frekuensi, dalam hertz (Hz); $\omega=2\pi f$ adalah frekuensi sudut, dalam radian per detik (rad/s); dan $t_q$ adalah waktu pemulihan SCR, dalam sekon (s). Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 3; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arus sinusoidal $i=I_m\sin(\omega t)$, batas sudut saat arus turun melewati $I_H$ di sekitar titik nol adalah $\theta_H=\sin^{-1}(I_H/I_m)$, dengan syarat $I_H \lt I_m$. Lama total arus berada di bawah $I_H$ di sekitar titik nol adalah $\Delta t=2\theta_H/\omega$. Langkah hitung: tentukan rasio $I_H/I_m$, hitung $\theta_H$, lalu bandingkan $\Delta t$ dengan $t_q$; pemadaman terjamin bila interval pemulihan yang tersedia memenuhi nilai minimum lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $I_m=5\,\text{A}$, $I_H=0{,}05\,\text{A}$, dan $f=50\,\text{Hz}$, diperoleh $\theta_H=\sin^{-1}(0{,}01)=0{,}0100002\,\text{rad}$ dan $\Delta t=2(0{,}0100002)/(2\pi\cdot50)=63{,}66\,\mu\text{s}$. Jika $t_q=50\,\mu\text{s}$, interval tersebut lebih panjang daripada waktu pemulihan. Latihan: hitung $\Delta t$ untuk $I_m=4\,\text{A}$, $I_H=0{,}08\,\text{A}$, dan $f=60\,\text{Hz}$, kemudian bandingkan hasilnya dengan $t_q=100\,\mu\text{s}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi analisis pada komutasi alami SCR dengan arus sinusoidal dan beban resistif. Rangkaian komutasi paksa serta pembahasan IGBT yang terdapat di Buku 19 tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan pemicuan SCR yang dibahas sebelum bab ini dengan syarat arus pengunci pada Subbab B dan rangkaian pemicu fasa pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap SCR padam tepat saat arus mulai turun, tanpa memeriksa arus penahan dan waktu pemulihan. Menggunakan nilai frekuensi sumber yang keliru saat menghitung interval dekat titik nol.</p>
</details>

<details>
<summary><h3>B. Arus Pengunci dan Arus Penahan SCR</h3></summary>
<p><strong>Brief:</strong> Arus pengunci menentukan arus minimum yang harus tercapai setelah SCR dipicu agar tetap menghantar ketika sinyal gate dilepas; arus penahan menentukan batas arus saat SCR yang sudah menghantar mulai padam.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah pulsa gate dan rangkaian beban menghasilkan arus anoda yang cukup untuk mempertahankan konduksi SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus pengunci $I_L$ berlaku selama proses penguncian setelah pemicuan.</li>
<li>Arus penahan $I_H$ berlaku pada SCR yang telah menghantar.</li>
<li>Nilai aktual harus diperiksa terhadap kondisi suhu dan batas lembar data komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus pengunci, $I_H$ adalah arus penahan, dan $I_A$ adalah arus anoda; ketiganya dinyatakan dalam ampere (A). Umumnya $I_L$ lebih besar daripada $I_H$, tetapi nilai dan kondisi pengujiannya harus diperiksa pada lembar data. Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 3; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat penguncian setelah pulsa gate dilepas adalah $I_A \gt I_L$. Agar SCR terus menghantar, arus anoda harus tetap memenuhi $I_A \gt I_H$. Prosedur pemeriksaan: tentukan $I_L$ dan $I_H$ dari lembar data, hitung arus beban pada akhir pulsa gate, lalu bandingkan arus itu dengan $I_L$; setelah penguncian, periksa pula arus minimum beban terhadap $I_H$.</p>
<h4>Contoh &amp; latihan</h4>
<p>SCR memiliki $I_L=40\,\text{mA}$ dan $I_H=25\,\text{mA}$. Jika arus anoda telah mencapai $60\,\text{mA}$ saat pulsa gate berakhir, arus tersebut melampaui $I_L$ sebesar $20\,\text{mA}$ sehingga memenuhi syarat penguncian. Latihan: untuk $I_L=55\,\text{mA}$, $I_H=30\,\text{mA}$, dan arus beban $48\,\text{mA}$ saat pulsa dilepas, tentukan apakah penguncian terjadi dan jelaskan alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perilaku arus SCR setelah pemicuan, bukan desain konverter daya. Pembahasan IGBT yang terdapat di Buku 19 tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Syarat arus penahan melengkapi pembahasan pemadaman pada Subbab A. Syarat arus pengunci menjadi dasar pemilihan arus pulsa gate pada Subbab C dan D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus pengunci dengan arus penahan. Menganggap arus gate yang cukup selalu menjamin penguncian tanpa memeriksa arus anoda saat pulsa berakhir.</p>
</details>

<details>
<summary><h3>C. Pembatasan Arus dan Proteksi Terminal Gate SCR</h3></summary>
<p><strong>Brief:</strong> Resistor seri gate membatasi arus pemicu, sedangkan batas tegangan dan arus gate dari lembar data menentukan rentang operasi yang aman.</p>
<h4>Tujuan</h4>
<p>Menghitung nilai resistor seri gate dan memeriksa arus serta disipasi dayanya terhadap batas komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus gate harus melampaui arus pemicu yang disyaratkan pada kondisi operasi terkait.</li>
<li>Resistor seri mencegah arus gate melampaui nilai maksimum.</li>
<li>Polaritas, tegangan balik gate-katode, dan disipasi daya harus diperiksa terhadap lembar data.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_S$ adalah tegangan sumber pemicu, $V_{GT}$ adalah tegangan gate pemicu, $I_G$ adalah arus gate, dan $R_G$ adalah resistor seri gate; satuannya berturut-turut volt (V), volt (V), ampere (A), dan ohm ($\Omega$). Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 3; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan sumber tegangan, $R_G=(V_S-V_{GT})/I_G$, dengan syarat $V_S \gt V_{GT}$. Daya sesaat pada resistor selama pemicuan dapat dihitung dengan $P_R=I_G^2R_G$. Langkah hitung: gunakan nilai batas tegangan sumber dan karakteristik gate yang sesuai, hitung $R_G$, pilih nilai standar yang menjaga arus di dalam rentang aman, lalu periksa daya serta durasi pulsa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $V_S=5\,\text{V}$, $V_{GT}=1{,}5\,\text{V}$, dan target $I_G=10\,\text{mA}$, diperoleh $R_G=(5-1{,}5)/0{,}01=350\,\Omega$. Pada resistor tersebut, $P_R=(0{,}01)^2(350)=0{,}035\,\text{W}$. Latihan: hitung arus gate dan daya resistor $470\,\Omega$ untuk $V_S=12\,\text{V}$ dan $V_{GT}=1{,}2\,\text{V}$; kemudian periksa hasilnya terhadap batas lembar data SCR yang digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini merupakan pendekatan resistif untuk rangkaian pemicu bertegangan rendah; karakteristik sumber dan bentuk pulsa tetap harus diperhitungkan. Pembahasan IGBT yang terdapat di Buku 19 tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan syarat arus pengunci pada Subbab B dalam pemilihan pulsa gate. Proteksi terhadap gangguan pemicuan dan batas transien dibahas pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih resistor hanya berdasarkan arus nominal tanpa menghitung kondisi tegangan sumber tertinggi. Mengabaikan batas tegangan balik gate-katode atau disipasi pulsa.</p>
</details>

<details>
<summary><h3>D. Kekebalan Pemicuan dan Perlindungan Gate SCR</h3></summary>
<p><strong>Brief:</strong> Gangguan tegangan atau arus pada gate dapat memicu SCR tanpa perintah; perlindungan dirancang agar sinyal pemicu tetap memadai sekaligus membatasi gangguan.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi jalur gangguan gate dan menentukan pemeriksaan perlindungan dasar berdasarkan lembar data SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan tegangan cepat dapat menimbulkan arus perpindahan kapasitif yang memicu konduksi tak dikehendaki.</li>
<li>Resistor gate-katode dapat membantu membuang muatan dan mengurangi kepekaan terhadap gangguan.</li>
<li>Penataan jalur gate dan katode serta pembatasan tegangan transien mendukung pemicuan yang terkendali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$dv/dt$ menyatakan laju perubahan tegangan, dalam volt per sekon (V/s); $C_{GK}$ adalah kapasitansi efektif gate-katode, dalam farad (F); $i_C$ adalah arus kapasitif, dalam ampere (A); dan $R_{GK}$ adalah resistor gate-katode, dalam ohm ($\Omega$). Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 3; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pendekatan arus gangguan kapasitif adalah $i_C=C_{GK}(dv/dt)$. Tegangan pada resistor gate-katode diperkirakan dengan $v_{GK}=i_CR_{GK}$ dalam model resistif sederhana. Prosedur: periksa batas $dv/dt$ pada lembar data, nilai jalur kapasitif dan tata letak rangkaian, lalu pastikan tegangan gangguan gate-katode tidak mencapai kondisi pemicu; verifikasi bahwa resistor gate-katode tidak menurunkan arus pemicu di bawah nilai yang disyaratkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $C_{GK}=20\,\text{pF}$ dan $dv/dt=100\,\text{V}/\mu\text{s}=1{,}0\times10^8\,\text{V/s}$, arus kapasitifnya $i_C=20\times10^{-12}\cdot1{,}0\times10^8=2\,\text{mA}$. Latihan: hitung $i_C$ untuk $C_{GK}=15\,\text{pF}$ dan $dv/dt=80\,\text{V}/\mu\text{s}$, lalu sebutkan data lembar komponen yang diperlukan sebelum menentukan nilai $R_{GK}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas gangguan pemicuan dan proteksi gate SCR pada tingkat rangkaian. Rancangan rinci penyaring transien serta pembahasan IGBT yang terdapat di Buku 19 tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi pembatasan arus pada Subbab C. Prinsip pengendalian pulsa gate diterapkan pada rangkaian pemicu TRIAC dan DIAC di Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Memasang resistor gate-katode tanpa memeriksa apakah arus gate pemicu tetap mencukupi. Menilai kekebalan gangguan hanya dari nilai resistor tanpa memperhitungkan kapasitansi dan tata letak penghantar.</p>
</details>

<details>
<summary><h3>E. Pemicu Fasa RC dengan DIAC pada Dimmer</h3></summary>
<p><strong>Brief:</strong> Jaringan RC mengatur waktu pengisian kapasitor; ketika tegangan mencapai tegangan patah DIAC, pulsa dialirkan ke gate TRIAC untuk mengatur sudut penyalaan pada tiap setengah siklus.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran efektif ideal dimmer beban resistif pada sudut penyalaan tertentu dan mengaitkannya dengan kerja pemicu RC-DIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perubahan konstanta waktu RC mengubah waktu tercapainya tegangan patah DIAC.</li>
<li>DIAC menyediakan pulsa pemicu dua polaritas bagi TRIAC pada masing-masing setengah siklus.</li>
<li>Sudut penyalaan menentukan bagian gelombang yang diteruskan ke beban resistif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi, dalam ohm ($\Omega$); $C$ adalah kapasitansi, dalam farad (F); $\tau=RC$ adalah konstanta waktu, dalam sekon (s); $\alpha$ adalah sudut penyalaan, dalam radian; dan $V_s$ serta $V_o$ adalah tegangan efektif sumber dan keluaran, dalam volt efektif (V). Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 3; Littelfuse, Thyristor Design Guide; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu jaringan adalah $\tau=RC$. Untuk dimmer ideal dengan beban resistif, hubungan tegangan efektifnya adalah $V_o=V_s\sqrt{(\pi-\alpha+0{,}5\sin 2\alpha)/\pi}$, untuk $0\leq\alpha\leq\pi$. Langkah hitung: tentukan sudut penyalaan, masukkan nilai sudut dalam radian ke persamaan, lalu hitung tegangan efektif keluaran; sudut aktual rangkaian RC-DIAC harus ditentukan dari karakteristik komponen dan rangkaian, bukan dari $\tau$ saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_s=230\,\text{V}$ dan $\alpha=\pi/2$, diperoleh $\sin(2\alpha)=\sin(\pi)=0$, sehingga $V_o=230\sqrt{( \pi-\pi/2)/\pi}=230/\sqrt{2}=162{,}63\,\text{V}$. Latihan: hitung $V_o$ untuk $V_s=230\,\text{V}$ dan $\alpha=\pi/3$, dengan menggunakan persamaan dimmer resistif ideal.</p>
<h4>Batas Cakupan</h4>
<p>Analisis keluaran dibatasi pada model ideal dan beban resistif; rugi komponen, harmonisa, serta batas emisi harus dinilai terpisah pada rancangan nyata. Pembahasan IGBT yang terdapat di Buku 19 tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep arus pengunci dari Subbab B serta prinsip pembatasan dan perlindungan gate dari Subbab C dan D. Pembahasan menghubungkan pemicuan SCR dengan TRIAC bidirectional, DIAC, dan aplikasi dimmer.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konstanta waktu RC sama dengan waktu penyalaan tanpa memperhitungkan tegangan patah DIAC dan bentuk gelombang pengisian. Menerapkan persamaan beban resistif pada beban induktif tanpa analisis yang sesuai.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Penyearah Terkendali Setengah Gelombang Satu Fasa dengan Beban Resistif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyearah satu fasa yang menggunakan SCR untuk mengatur bagian gelombang positif sumber AC yang diteruskan ke beban resistif. Analisis mencakup sudut penyalaan, bentuk gelombang, nilai rata-rata dan efektif, serta batas operasi praktis; fokus rujukan utamanya Hart (2011), Bab 4, dan Rashid (2014), Bab 10.</p>

<details>
<summary><h3>A. Struktur Rangkaian dan Prinsip Operasi</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi hubungan sumber, SCR, beban resistif, dan sinyal pemicu pada penyearah terkendali setengah gelombang.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menggambar rangkaian dasar dan menjelaskan urutan operasi SCR selama satu periode sumber AC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Susunan seri sumber AC, SCR, dan beban resistif.</li>
<li>Penghantaran SCR pada setengah gelombang positif setelah menerima pemicu gerbang.</li>
<li>Pemadaman alami ketika arus beban turun di bawah arus penahan pada akhir setengah gelombang positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s$ adalah tegangan sumber sesaat dalam volt (V); $V_m$ adalah amplitudo tegangan sumber dalam volt (V); $\omega=2\pi f$ adalah frekuensi sudut dalam radian per detik (rad/s); $f$ adalah frekuensi dalam hertz (Hz); $\theta=\omega t$ adalah sudut listrik dalam radian; $R$ adalah resistansi beban dalam ohm ($\Omega$). Model ideal menganggap SCR menghantar tanpa jatuh tegangan maju dan memblokir arus balik. Sumber: Hart (2011), Bab 4; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan sumber sebagai $v_s(\theta)=V_m\sin\theta$. Sebelum penyalaan, SCR memblokir dan $v_o=0$; sesudah dipicu pada $\theta=\alpha$, SCR menghantar sampai $\theta=\pi$. Untuk setengah gelombang negatif, SCR memblokir. Prosedur analisis: tentukan polaritas sumber, tentukan saat pemicuan, lalu tentukan interval penghantaran berdasarkan arus dan kondisi pemadaman SCR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber sinusoidal dengan $V_m=100\ \text{V}$, $f=50\ \text{Hz}$, dan sudut penyalaan $\alpha=\pi/3$, waktu penyalaan adalah $t_\alpha=\alpha/(2\pi f)=1/300\ \text{s}=3{,}333\ldots\ \text{ms}$. Latihan: tentukan waktu penyalaan dalam milidetik jika $f=60\ \text{Hz}$ dan $\alpha=\pi/2$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi rangkaian pada satu SCR, sumber satu fasa, dan beban resistif; tidak membahas rangkaian penyearah jembatan, beban induktif, atau IGBT yang dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan model rangkaian untuk Subbab B tentang pemicuan SCR dan Subbab C tentang interval penghantaran.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap SCR otomatis menghantar pada awal setiap setengah gelombang positif; SCR memerlukan pemicuan gerbang setelah kondisi bias maju terpenuhi.</p>
</details>

<details>
<summary><h3>B. Sudut Penyalaan dan Persyaratan Pemicu SCR</h3></summary>
<p><strong>Brief:</strong> Menentukan sudut penyalaan serta menautkannya dengan pulsa gerbang dan kemampuan SCR untuk mulai menghantar.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung waktu pemicuan dari sudut penyalaan dan memeriksa syarat arus gerbang serta arus penguncian secara konseptual.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan $\alpha$ diukur dari awal setengah gelombang positif.</li>
<li>Pulsa gerbang harus diberikan saat anode SCR berpolaritas positif terhadap katode.</li>
<li>Arus anode perlu mencapai arus penguncian agar SCR tetap menghantar setelah pulsa gerbang berakhir.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan dalam radian atau derajat; $t_\alpha$ adalah waktu dari titik lintas nol positif hingga pemicuan dalam sekon (s); $I_G$ adalah arus gerbang dalam ampere (A); $I_L$ adalah arus penguncian dalam ampere (A). Nilai minimum arus gerbang dan arus penguncian bergantung pada komponen dan kondisi pengujian, sehingga harus diambil dari lembar data perangkat. Sumber: Rashid (2014), Bab 10; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $t_\alpha=\alpha/\omega=\alpha/(2\pi f)$, dengan $\alpha$ dalam radian. Jika sudut dinyatakan dalam derajat, gunakan $t_\alpha=(\alpha/360^\circ)(1/f)$. Periksa bahwa pemicu diberikan pada polaritas maju, lalu pastikan rancangan pulsa dapat menaikkan arus anode hingga memenuhi kondisi penguncian menurut lembar data SCR.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $f=50\ \text{Hz}$ dan $\alpha=90^\circ$, $t_\alpha=(90/360)(1/50)=0{,}005\ \text{s}=5\ \text{ms}$. Latihan: hitung $t_\alpha$ pada $f=60\ \text{Hz}$ dan $\alpha=120^\circ$; nyatakan hasil dalam milidetik.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan pemicu dibatasi pada SCR dan ketentuan dasar pemicuan serta penguncian; jaringan pemicu RC dengan DIAC dibahas dalam konteks kontrol fasa pada bab terkait, bukan sebagai bagian rangkaian dasar di sini. IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan model rangkaian pada Subbab A dan menyediakan nilai $\alpha$ untuk analisis bentuk gelombang pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus pemicu gerbang dengan arus penguncian; keduanya adalah parameter berbeda dan memiliki fungsi berbeda pada proses penyalaan.</p>
</details>

<details>
<summary><h3>C. Interval Penghantaran dan Bentuk Gelombang</h3></summary>
<p><strong>Brief:</strong> Menurunkan bentuk gelombang tegangan dan arus beban untuk SCR ideal dengan beban resistif.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyatakan tegangan dan arus beban secara potongan pada satu periode sumber.</p>
<h4>Poin bahasan</h4>
<ul>
<li>SCR menghantar dari sudut $\alpha$ sampai $\pi$ pada setiap periode.</li>
<li>Tegangan beban mengikuti tegangan sumber hanya selama SCR menghantar.</li>
<li>Arus beban sefasa dengan tegangan beban karena bebannya resistif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_o$ adalah tegangan beban sesaat dalam volt (V); $i_o$ adalah arus beban sesaat dalam ampere (A); $\theta$ adalah sudut listrik dalam radian; $\alpha$ adalah sudut penyalaan dalam radian, dengan $0\leq\alpha\leq\pi$. Sumber: Hart (2011), Bab 4; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk satu periode, $v_o(\theta)=V_m\sin\theta$ jika $\alpha\leq\theta\leq\pi$, dan $v_o(\theta)=0$ pada interval lainnya. Arus beban adalah $i_o(\theta)=v_o(\theta)/R$. Untuk membuat sketsa, tandai $\alpha$ dan $\pi$, gambar potongan sinus di antaranya, lalu tetapkan keluaran nol di luar interval tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $V_m=100\ \text{V}$, $R=20\ \Omega$, dan $\alpha=\pi/2$, maka pada $\theta=3\pi/4$, $v_o=100\sin(3\pi/4)=50\sqrt{2}\ \text{V}\approx70{,}71\ \text{V}$ dan $i_o=5\sqrt{2}\ \text{A}\approx7{,}071\ \text{A}$. Latihan: untuk nilai rangkaian yang sama, hitung $v_o$ dan $i_o$ pada $\theta=5\pi/6$.</p>
<h4>Batas Cakupan</h4>
<p>Model menganggap sumber sinusoidal ideal, SCR ideal, dan beban murni resistif; efek induktansi, komutasi paksa, dan rangkaian pemicu TRIAC-DIAC berada di luar subbab ini. IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Bentuk gelombang pada subbab ini menjadi dasar integrasi untuk memperoleh nilai rata-rata pada Subbab D dan nilai efektif pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar tegangan beban mengikuti sinus pada setengah gelombang negatif; SCR tunggal memblokir arus balik dalam model ideal.</p>
</details>

<details>
<summary><h3>D. Tegangan dan Arus Rata-Rata</h3></summary>
<p><strong>Brief:</strong> Menghitung komponen rata-rata keluaran melalui integrasi pada interval penghantaran.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan tegangan dan arus rata-rata keluaran untuk nilai sudut penyalaan tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai rata-rata dihitung pada satu periode penuh, bukan hanya interval penghantaran.</li>
<li>Nilai rata-rata keluaran berkurang saat sudut penyalaan bertambah.</li>
<li>Arus rata-rata diperoleh dengan hukum Ohm untuk beban resistif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\text{avg}}$ adalah tegangan keluaran rata-rata dalam volt (V); $I_{\text{avg}}$ adalah arus beban rata-rata dalam ampere (A); $T=1/f$ adalah periode dalam sekon (s). Sumber: Hart (2011), Bab 4; Rashid (2014), Bab 10.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Integrasikan tegangan keluaran pada satu periode: $V_{\text{avg}}=\frac{1}{2\pi}\int_{\alpha}^{\pi}V_m\sin\theta\,d\theta=\frac{V_m}{2\pi}(1+\cos\alpha)$. Untuk beban resistif, $I_{\text{avg}}=V_{\text{avg}}/R$. Langkah hitung: masukkan $V_m$ dan $\alpha$ dalam rumus tegangan, kemudian bagi hasilnya dengan $R$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=100\ \text{V}$, $R=20\ \Omega$, dan $\alpha=\pi/2$, diperoleh $V_{\text{avg}}=100/(2\pi)=50/\pi\ \text{V}\approx15{,}915\ \text{V}$ serta $I_{\text{avg}}=5/(2\pi)\ \text{A}\approx0{,}796\ \text{A}$. Latihan: hitung $V_{\text{avg}}$ dan $I_{\text{avg}}$ jika $\alpha=\pi/3$, dengan $V_m$ dan $R$ tetap.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku bagi SCR ideal dengan beban resistif dan definisi rata-rata terhadap periode penuh. Rumus ini tidak mencakup jatuh tegangan SCR atau arus beban induktif. IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai bentuk gelombang pada Subbab C dan menyiapkan perhitungan daya beban pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor $1/(2\pi)$ karena hanya membagi integral dengan panjang interval penghantaran; hal tersebut menghasilkan rata-rata interval, bukan rata-rata satu periode.</p>
</details>

<details>
<summary><h3>E. Nilai Efektif dan Daya Beban</h3></summary>
<p><strong>Brief:</strong> Menentukan nilai efektif keluaran dan daya yang diterima beban resistif.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menghitung tegangan efektif, arus efektif, dan daya beban dari sudut penyalaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai efektif diperoleh dari akar nilai rata-rata kuadrat pada satu periode.</li>
<li>Daya beban resistif dihitung dari tegangan atau arus efektif.</li>
<li>Perubahan sudut penyalaan mengubah nilai efektif dan daya yang dialirkan ke beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\text{rms}}$ adalah tegangan keluaran efektif dalam volt (V); $I_{\text{rms}}$ adalah arus efektif dalam ampere (A); $P$ adalah daya rata-rata beban dalam watt (W). Sumber: Hart (2011), Bab 4; Mohan, Undeland, dan Robbins (2003), pembahasan penyearah terkendali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$V_{\text{rms}}=V_m\sqrt{\frac{1}{2\pi}\left(\frac{\pi-\alpha}{2}+\frac{\sin 2\alpha}{4}\right)}=V_m\sqrt{\frac{\pi-\alpha}{4\pi}+\frac{\sin 2\alpha}{8\pi}}$. Selanjutnya, $I_{\text{rms}}=V_{\text{rms}}/R$ dan $P=V_{\text{rms}}^2/R=I_{\text{rms}}^2R$. Gunakan radian untuk $\alpha$ saat mengevaluasi rumus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=100\ \text{V}$, $R=20\ \Omega$, dan $\alpha=\pi/2$, diperoleh $V_{\text{rms}}=100/\sqrt{8}=25\sqrt{2}\ \text{V}\approx35{,}355\ \text{V}$, $I_{\text{rms}}=5\sqrt{2}/4\ \text{A}\approx1{,}768\ \text{A}$, dan $P=62{,}5\ \text{W}$. Latihan: hitung ketiga besaran tersebut untuk $\alpha=\pi/3$ dengan $V_m$ dan $R$ tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan memakai model ideal dan resistansi konstan; rugi konduksi SCR, pemanasan yang mengubah resistansi, serta harmonik arus tidak dihitung di sini. IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan hasil rata-rata dari Subbab D; Subbab F menggunakan hubungan sudut penyalaan dan daya sebagai dasar pembahasan aplikasi serta batas praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung daya dengan $V_{\text{avg}}^2/R$; untuk beban resistif pada gelombang tak sinusoidal, daya dihitung menggunakan $V_{\text{rms}}^2/R$.</p>
</details>

<details>
<summary><h3>F. Pengaturan Daya, Aplikasi, dan Batas Praktis</h3></summary>
<p><strong>Brief:</strong> Menghubungkan pengaturan sudut penyalaan dengan perubahan daya serta membedakan penyearah SCR satu arah dari pengatur AC berbasis TRIAC.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menilai pengaruh sudut penyalaan terhadap daya beban dan mengenali batas penggunaan rangkaian setengah gelombang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daya resistif berubah mengikuti $V_{\text{rms}}^2/R$ saat sudut penyalaan diubah.</li>
<li>Penyearah setengah gelombang menghasilkan arus keluaran tidak simetris dan mengandung komponen harmonik.</li>
<li>Dimmer AC yang memakai TRIAC dan pemicu DIAC merupakan topologi berbeda dari penyearah SCR setengah gelombang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P$ adalah daya rata-rata beban dalam watt (W); $\alpha$ adalah sudut penyalaan dalam radian; SCR menghantarkan satu arah, sedangkan TRIAC dapat menghantarkan pada kedua polaritas setelah dipicu. Pemilihan komponen harus memperhatikan tegangan, arus, kemampuan pemicuan, dan kondisi termal sesuai lembar data. Sumber: Rashid (2014), Bab 10; STMicroelectronics, Application Note AN440; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperkirakan daya, hitung $V_{\text{rms}}$ dengan rumus Subbab E lalu gunakan $P=V_{\text{rms}}^2/R$. Jika membandingkan dua pengaturan, hitung masing-masing daya dengan nilai $R$ yang sama. Periksa pula nilai arus dan tegangan terhadap batas komponen; penilaian emisi harmonik harus merujuk pada ketentuan yang berlaku dan kategori peralatan terkait.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $V_m=100\ \text{V}$ dan $R=20\ \Omega$, penyalaan $\alpha=\pi/2$ menghasilkan $P=62{,}5\ \text{W}$. Pada $\alpha=0$, $V_{\text{rms}}=V_m/2=50\ \text{V}$ dan $P=125\ \text{W}$; jadi penundaan penyalaan dari $0$ ke $\pi/2$ mengurangi daya menjadi setengah nilai tersebut. Latihan: hitung daya untuk $\alpha=\pi/3$ menggunakan data yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Contoh aplikasi dibatasi pada pengaturan daya beban resistif dengan SCR. Dimmer AC dua arah dengan TRIAC, pemicu DIAC, serta jaringan pemicu RC merupakan topik terpisah; subbab ini tidak membahas IGBT yang dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum penerapan hasil Subbab D dan E serta menghubungkan penyearah SCR satu arah dengan topik TRIAC, DIAC, dan dimmer pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keluaran penyearah SCR setengah gelombang setara dengan dimmer TRIAC yang mengatur kedua setengah gelombang; keduanya memiliki bentuk gelombang dan kandungan harmonik berbeda.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Penyearah Terkendali Setengah Gelombang Beban RL dan Dioda Freewheeling</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kerja penyearah terkendali setengah gelombang dengan beban resistif-induktif (RL), termasuk lintasan arus setelah tegangan sumber berubah polaritas. Pembahasan mencakup sudut penyalaan SCR, bentuk gelombang, dioda freewheeling, serta perhitungan besaran keluaran dengan asumsi dan batas operasi yang dinyatakan secara eksplisit.</p>

<details>
<summary><h3>A. Topologi dan Urutan Kerja Penyearah RL</h3></summary>
<p><strong>Brief:</strong> Rangkaian terdiri atas sumber tegangan bolak-balik, SCR seri dengan beban RL, dan—bila digunakan—dioda freewheeling yang dipasang paralel pada beban. Urutan penyalaan dan komutasi menentukan lintasan arus serta tegangan beban.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi lintasan arus SCR dan beban pada setiap interval satu periode sumber berdasarkan sudut penyalaan dan polaritas tegangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>SCR mulai menghantarkan setelah menerima pemicu gerbang ketika tegangan anode-katode positif.</li>
<li>Induktansi mempertahankan arus beban ketika tegangan sumber turun dan berubah polaritas.</li>
<li>Dioda freewheeling menyediakan lintasan arus beban saat SCR tidak menghantarkan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s=V_m\sin(\omega t)$ adalah tegangan sumber dalam volt (V), dengan $V_m$ nilai puncak; $\omega=2\pi f$ adalah frekuensi sudut dalam radian per sekon (rad/s), dan $f$ frekuensi dalam hertz (Hz). Sudut penyalaan $\alpha$ dinyatakan dalam radian atau derajat; $R$ dalam ohm ($\Omega$), $L$ dalam henry (H), dan arus beban $i$ dalam ampere (A). Sumber: Hart (2011), Bab 4; Mohan et al. (2003), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil $\theta=\omega t$ dan satu periode $0\leq\theta\lt2\pi$. Untuk operasi dengan dioda freewheeling dan arus yang telah turun ke nol sebelum penyalaan berikutnya, SCR menghantarkan pada $\alpha\leq\theta\lt\pi$. Pada interval itu, $v_o=v_s$ dan arus mengalir melalui sumber, SCR, serta beban. Untuk $\pi\leq\theta\lt2\pi$, dioda freewheeling menghantarkan arus beban, SCR tidak menghantarkan, dan tegangan beban ideal $v_o=0$. Jika arus belum turun ke nol sebelum pemicu berikutnya, keadaan awal arus harus disertakan dalam analisis siklus berikutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_m=100$ V dan $\alpha=60^\circ=\pi/3$, SCR menerima pemicu pada sudut $60^\circ$ ketika tegangan sumber positif. Pada $\theta=\pi$, arus beban berpindah ke dioda freewheeling; dengan model dioda ideal, tegangan beban setelah perpindahan itu nol. Latihan: gambarkan arah arus melalui SCR dan dioda pada interval $\alpha\leq\theta\lt\pi$ dan $\pi\leq\theta\lt2\pi$ untuk $\alpha=45^\circ$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi model pada penyearah satu fasa setengah gelombang dengan SCR dan beban RL; rugi semikonduktor serta induktansi sumber diabaikan. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan prinsip pemicuan SCR dan arus pengancing dari pembahasan sebelumnya. Urutan konduksi yang dijelaskan menjadi dasar analisis bentuk gelombang pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus induktor berhenti seketika saat tegangan sumber melewati nol adalah kesalahan analisis. Kesalahan lain ialah menganggap SCR menghantarkan hanya selama sumber positif tanpa memeriksa kondisi arus dan komutasi.</p>
</details>

<details>
<summary><h3>B. Bentuk Gelombang dan Respons Arus Beban RL</h3></summary>
<p><strong>Brief:</strong> Arus pada beban RL tidak berubah seketika karena energi tersimpan di induktor. Bentuk arus selama SCR menghantarkan diperoleh dari persamaan diferensial rangkaian, sedangkan interval freewheeling mengikuti respons peluruhan RL.</p>
<h4>Tujuan</h4>
<p>Menghitung arus beban selama konduksi SCR untuk kondisi awal nol dan membedakan bentuk tegangan beban pada interval SCR serta interval freewheeling.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus tertinggal terhadap tegangan pada beban RL.</li>
<li>Arus selama konduksi SCR merupakan jumlah respons paksa sinusoidal dan respons transien.</li>
<li>Arus freewheeling meluruh secara eksponensial pada model dioda ideal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Impedansi beban pada frekuensi sumber adalah $Z=\sqrt{R^2+(\omega L)^2}$ dalam ohm; sudut fasa beban $\phi=\tan^{-1}(\omega L/R)$ dalam radian; dan konstanta waktu $\tau=L/R$ dalam sekon (s). Kondisi awal $i(\alpha)=0$ digunakan untuk kasus arus terputus sebelum penyalaan. Sumber: Hart (2011), Bab 4; Mohan et al. (2003), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selama SCR menghantarkan, persamaan beban ialah $L\,di/dt+Ri=V_m\sin(\omega t)$. Dengan kondisi awal $i(\alpha)=0$, arusnya adalah $i(\theta)=\frac{V_m}{Z}\left[\sin(\theta-\phi)-\sin(\alpha-\phi)e^{-(\theta-\alpha)/(\omega\tau)}\right]$, untuk $\alpha\leq\theta\leq\pi$. Setelah arus berpindah ke dioda pada $\theta=\pi$, arus ideal memenuhi $i(\theta)=i(\pi)e^{-(\theta-\pi)/(\omega\tau)}$ sampai arus mencapai nol. Untuk memperoleh nilai arus tertentu, hitung dahulu $Z$, $\phi$, dan $\tau$, lalu substitusikan sudut yang ditanyakan ke persamaan interval yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $R=10\,\Omega$, $L=0{,}1$ H, $f=50$ Hz, $V_m=100$ V, dan $\alpha=\pi/3$, diperoleh $\omega=100\pi$ rad/s, $\tau=0{,}01$ s, $Z=\sqrt{100+100\pi^2}\,\Omega$, dan $\phi=\tan^{-1}(\pi)$. Arus tepat saat penyalaan ialah $i(\alpha)=0$ sesuai kondisi awal. Latihan: gunakan persamaan arus untuk menghitung $i(2\pi/3)$ pada parameter tersebut, dengan sudut dinyatakan dalam radian.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan di atas menganggap sumber sinusoidal ideal, komponen ideal, dan arus nol tepat sebelum SCR dipicu. Untuk arus awal bukan nol, solusi harus memasukkan nilai arus awal aktual. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan lintasan konduksi pada Subbab A menjadi persamaan arus. Persamaan tersebut digunakan untuk memahami perpindahan arus ke dioda freewheeling pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan respons eksponensial sejak SCR dipicu mengabaikan tegangan sumber yang masih memasok energi ke beban. Kesalahan lain ialah memakai derajat langsung dalam fungsi eksponensial atau sinus tanpa mengubahnya ke radian.</p>
</details>

<details>
<summary><h3>C. Peran Dioda Freewheeling dan Komutasi</h3></summary>
<p><strong>Brief:</strong> Dioda freewheeling menjaga kesinambungan arus induktor melalui lintasan lokal ketika sumber tidak lagi memasok beban. Tindakan ini membatasi tegangan beban ideal selama interval tersebut dan mencegah arus induktor terputus secara mendadak.</p>
<h4>Tujuan</h4>
<p>Menentukan kondisi perpindahan arus dari SCR ke dioda freewheeling serta menghitung peluruhan arus selama dioda menghantarkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dioda freewheeling dipasang paralel dengan beban dan berpolaritas balik saat SCR memasok beban.</li>
<li>Ketika tegangan sumber negatif, dioda menjadi bias maju oleh arus induktor dan mengambil alih arus beban.</li>
<li>Arus dioda turun menurut konstanta waktu beban hingga mencapai nol atau hingga kondisi pemicuan berikutnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$i_D$ adalah arus dioda freewheeling dalam ampere (A), $i(\pi)$ adalah arus beban pada perpindahan di $\theta=\pi$, dan $V_D$ adalah tegangan maju dioda dalam volt (V). Model ideal menggunakan $V_D=0$ saat dioda menghantarkan. Sumber: Hart (2011), Bab 4; Mohan et al. (2003), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada model ideal, saat dioda menghantarkan berlaku $L\,di/dt+Ri=0$, sehingga $i_D(t)=i(\pi)e^{-(t-\pi/\omega)/\tau}$ untuk $t\geq\pi/\omega$, selama arus masih positif. Langkah analisis: tentukan $i(\pi)$ dari solusi interval SCR, gunakan nilai itu sebagai arus awal interval freewheeling, lalu evaluasi peluruhan dengan $\tau=L/R$. Jika dioda memiliki jatuh tegangan konstan, persamaan transien berubah menjadi $L\,di/dt+Ri+V_D=0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bila arus pada perpindahan ialah $i(\pi)=2$ A dan $\tau=0{,}01$ s, maka setelah $0{,}01$ s arus ideal dioda adalah $i_D=2e^{-1}$ A, yakni sekitar $0{,}736$ A. Latihan: hitung waktu yang diperlukan agar arus turun dari $2$ A menjadi $0{,}2$ A untuk $\tau=0{,}01$ s menggunakan model ideal.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mengabaikan induktansi parasit, jatuh tegangan dinamis, dan waktu pemulihan dioda. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan arus akhir konduksi SCR dari Subbab B. Dampak lintasan freewheeling terhadap nilai rata-rata dan efektif keluaran dihitung pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dioda freewheeling menghantarkan bersamaan dengan SCR dalam kondisi normal mengabaikan polaritas dan susunan rangkaian. Menganggap arus dioda tetap konstan juga keliru karena resistansi beban menguras energi induktor.</p>
</details>

<details>
<summary><h3>D. Nilai Rata-Rata, Nilai Efektif, dan Contoh Perhitungan</h3></summary>
<p><strong>Brief:</strong> Dengan dioda freewheeling ideal, tegangan beban mengikuti sumber hanya selama SCR menghantarkan dan bernilai nol selama interval freewheeling. Nilai rata-rata tegangan dapat dihitung langsung dari sudut penyalaan, sedangkan arus rata-rata pada keadaan tunak ditentukan oleh keseimbangan tegangan rata-rata pada induktor.</p>
<h4>Tujuan</h4>
<p>Menghitung nilai rata-rata tegangan keluaran dan arus beban keadaan tunak untuk penyearah setengah gelombang dengan dioda freewheeling ideal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Nilai rata-rata tegangan keluaran bergantung pada $V_m$ dan $\alpha$.</li>
<li>Nilai efektif tegangan dihitung dari integral kuadrat bentuk gelombang selama satu periode.</li>
<li>Pada keadaan tunak periodik, tegangan rata-rata induktor selama satu periode bernilai nol.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{o,\mathrm{avg}}$ adalah tegangan keluaran rata-rata dalam volt (V), $V_{o,\mathrm{rms}}$ adalah tegangan keluaran efektif dalam volt (V), dan $I_{\mathrm{avg}}$ adalah arus beban rata-rata dalam ampere (A). Sumber: Hart (2011), Bab 4; Mohan et al. (2003), Bab 6.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $\alpha\leq\theta\lt\pi$, $v_o=V_m\sin\theta$; selain itu $v_o=0$. Maka $V_{o,\mathrm{avg}}=\frac{1}{2\pi}\int_\alpha^\pi V_m\sin\theta\,d\theta=\frac{V_m}{2\pi}(1+\cos\alpha)$. Nilai efektifnya ialah $V_{o,\mathrm{rms}}=V_m\sqrt{\frac{1}{2\pi}\left[\frac{\pi-\alpha}{2}+\frac{\sin(2\alpha)}{4}\right]}$. Pada keadaan tunak periodik, $I_{\mathrm{avg}}=V_{o,\mathrm{avg}}/R$, sebab nilai rata-rata tegangan induktor satu periode nol. Rumus arus rata-rata ini tidak menyatakan bahwa arus sesaat konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_m=100$ V, $\alpha=\pi/3$, dan $R=10\,\Omega$, diperoleh $V_{o,\mathrm{avg}}=\frac{100}{2\pi}(1+\cos(\pi/3))=\frac{75}{\pi}\approx23{,}873$ V dan $I_{\mathrm{avg}}=\frac{7{,}5}{\pi}\approx2{,}387$ A. Nilai-nilai ini mengikuti integral bentuk gelombang ideal dan hukum keseimbangan tegangan rata-rata induktor. Latihan: hitung $V_{o,\mathrm{avg}}$ dan $I_{\mathrm{avg}}$ untuk $V_m=120$ V, $\alpha=90^\circ$, dan $R=12\,\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus mengasumsikan dioda dan SCR ideal, sumber sinusoidal, serta keadaan tunak periodik. Distorsi sumber, rugi komponen, dan perhitungan harmonik tidak dihitung di subbab ini. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan menggunakan interval tegangan dari Subbab A dan komutasi pada Subbab C. Subbab E membahas batas penggunaan hasil ideal tersebut dalam pemilihan dan pengoperasian rangkaian.</p>
<h4>Kesalahan umum</h4>
<p>Mengintegralkan tegangan sumber sepanjang setengah periode positif tanpa memperhitungkan sudut penyalaan menghasilkan nilai rata-rata yang salah. Menggunakan $I_{\mathrm{avg}}=V_{o,\mathrm{avg}}/R$ untuk menghitung arus puncak juga tidak tepat.</p>
</details>

<details>
<summary><h3>E. Pemilihan Komponen, Pemicu, dan Batas Analisis</h3></summary>
<p><strong>Brief:</strong> Pengoperasian yang andal memerlukan pemicu gerbang yang memenuhi kebutuhan SCR, arus beban yang mencapai arus pengancing, serta komponen dengan batas tegangan dan arus yang sesuai. Model ideal bab ini membantu analisis awal, tetapi tidak menggantikan pemeriksaan rating dan kondisi kerja nyata.</p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan awal pemicu, arus, dan rating komponen untuk rangkaian penyearah RL dengan dioda freewheeling.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan pulsa gerbang diberikan saat SCR memiliki polaritas anode-katode yang memungkinkan konduksi.</li>
<li>Periksa arus beban setelah pemicuan terhadap arus pengancing dan arus penahan komponen.</li>
<li>Periksa rating arus, tegangan balik, disipasi daya, serta kebutuhan pembatasan lonjakan tegangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus pengancing SCR dalam ampere (A), yaitu arus anode minimum yang perlu tercapai setelah pemicu agar SCR tetap menghantarkan; $I_H$ adalah arus penahan dalam ampere (A), yaitu ambang arus saat SCR yang telah menghantarkan mulai padam. Nilai ambang dan batas operasi harus diambil dari lembar data komponen yang digunakan. Sumber: STMicroelectronics, Application Note AN440; Littelfuse, Thyristor Design Guide; Hart (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pemeriksaan awal, hitung arus beban dari persamaan RL dan pastikan arus mencapai kondisi pengancing setelah pulsa gerbang diberikan; selama konduksi, arus harus tetap memenuhi kondisi penahanan SCR. Selanjutnya, bandingkan tegangan puncak rangkaian dengan rating tegangan berulang komponen dan bandingkan arus kerja serta arus transien dengan rating arusnya. Verifikasi disipasi daya dan kenaikan suhu berdasarkan data lembar komponen. Bila diperlukan, rancangan jaringan peredam harus mempertimbangkan laju perubahan tegangan dan kondisi komutasi; nilai komponennya tidak dapat ditetapkan tanpa data rangkaian dan lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada rangkaian dengan $R=10\,\Omega$, $L=0{,}1$ H, dan $f=50$ Hz, konstanta waktu beban adalah $\tau=L/R=0{,}01$ s. Nilai ini menunjukkan skala peluruhan arus saat freewheeling; keputusan bahwa SCR memenuhi syarat pengancing atau penahanan tetap memerlukan nilai $I_L$ dan $I_H$ dari lembar data SCR pilihan. Latihan: buat daftar pemeriksaan yang mencantumkan arus pengancing, arus penahan, tegangan balik maksimum, dan arus transien dari lembar data SCR serta dioda yang akan digunakan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memberi pemeriksaan awal dan tidak menetapkan komponen untuk suatu produk tertentu tanpa data lembar komponen, kondisi termal, dan batas keselamatan sistem. Pembahasan tidak mencakup IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup analisis rangkaian pada Subbab A–D dengan menghubungkan model arus dan tegangan ke kebutuhan pemicuan serta batas komponen. Prinsip pemicu SCR ini menjadi landasan bagi pembahasan pemicu RC, DIAC, dan aplikasi pengaturan fasa pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pulsa gerbang selalu menjamin konduksi berkelanjutan mengabaikan syarat arus pengancing dan arus penahan. Memilih komponen hanya dari arus rata-rata juga dapat mengabaikan arus puncak, tegangan balik, dan batas termal.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Penyearah Terkendali Jembatan Satu Fasa: Penuh dan Setengah Terkendali</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penyearah jembatan satu fasa yang menggunakan SCR untuk mengatur nilai rata-rata tegangan keluaran melalui pengaturan sudut penyalaan. Analisis dibedakan menurut jembatan penuh dan setengah terkendali, dengan memperhatikan bentuk gelombang, kondisi arus beban, kebutuhan pemicuan, serta batas penerapan rumus.</p>

<details>
<summary><h3>A. Topologi Jembatan dan Besaran Dasar</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi susunan jembatan satu fasa dan hubungan antara tegangan sumber, sudut penyalaan, serta tegangan keluaran.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan puncak sumber dan mengenali jalur arus pada jembatan penyearah terkendali satu fasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jembatan terdiri atas empat posisi sakelar semikonduktor; posisi tersebut dapat diisi SCR seluruhnya atau dikombinasikan dengan dioda.</li>
<li>Pasangan komponen yang berhadapan secara diagonal menghantarkan arus beban untuk satu polaritas tegangan sumber.</li>
<li>Sudut penyalaan diukur dari titik alami ketika pasangan SCR dapat mulai menghantarkan, bukan dari titik puncak tegangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s$ adalah tegangan sumber sesaat dalam volt (V), $V_s$ adalah nilai efektif tegangan sumber dalam volt (V), $V_m$ adalah nilai puncak tegangan sumber dalam volt (V), $\omega$ adalah frekuensi sudut dalam radian per detik (rad/s), $\alpha$ adalah sudut penyalaan dalam radian atau derajat, dan $V_o$ adalah tegangan keluaran rata-rata dalam volt (V). Untuk sumber sinusoidal, $v_s=V_m\sin(\omega t)$ dan $V_m=\sqrt{2}V_s$. Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan terlebih dahulu $V_m=\sqrt{2}V_s$, lalu ubah sudut ke radian jika dipakai dalam integral. Untuk frekuensi $f$ dalam hertz (Hz), $\omega=2\pi f$. Nilai efektif sumber tidak boleh langsung dipakai sebagai nilai puncak pada integral tegangan keluaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $V_s=120\ \mathrm{V}$, maka $V_m=120\sqrt{2}\ \mathrm{V}\approx169{,}706\ \mathrm{V}$. Hasil ini diperoleh langsung dari hubungan nilai efektif dan puncak sinusoidal. Latihan: hitung $V_m$ untuk sumber $230\ \mathrm{V}$ efektif dan $50\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini terbatas pada jembatan satu fasa berbasis SCR dan dioda. Perangkat IGBT dibahas di Buku 19 dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan notasi untuk analisis gelombang pada Subbab B dan perhitungan jembatan penuh pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memasukkan nilai efektif sumber sebagai $V_m$ dan mengukur sudut penyalaan dari puncak sinus, bukan dari titik alami penyalaan.</p>
</details>

<details>
<summary><h3>B. Bentuk Gelombang dan Kondisi Arus Beban</h3></summary>
<p><strong>Brief:</strong> Menjelaskan pengaruh sudut penyalaan dan sifat beban terhadap interval konduksi dan bentuk gelombang keluaran.</p>
<h4>Tujuan</h4>
<p>Menentukan interval konduksi pasangan SCR untuk beban berarus kontinu dan membedakannya dari kondisi arus terputus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada jembatan penuh dengan arus beban kontinu, setiap pasangan SCR menghantarkan selama sekitar $180^\circ$ sebelum pasangan berikutnya mengambil alih.</li>
<li>Beban induktif dapat mempertahankan arus setelah tegangan sumber melewati nol; karena itu tegangan sesaat keluaran dapat bernilai negatif selama sebagian interval.</li>
<li>Pada beban resistif, arus mengikuti tegangan keluaran dan dapat turun ke nol sebelum pemicuan berikutnya, sehingga rumus arus kontinu tidak selalu berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$i_o$ adalah arus keluaran dalam ampere (A), $R$ adalah resistansi beban dalam ohm ($\Omega$), dan $L$ adalah induktansi beban dalam henry (H). Arus disebut kontinu jika tidak mencapai nol selama satu periode sumber. Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif murni, $i_o(t)=v_o(t)/R$. Untuk beban induktif, perubahan arus mengikuti $L\,di_o/dt+Ri_o=v_o(t)$, dengan asumsi tidak ada gaya gerak listrik balik. Sebelum memakai rumus nilai rata-rata, periksa apakah arus kontinu; jika tidak, tentukan dahulu sudut pemadaman dari kondisi $i_o=0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada beban resistif $R=20\ \Omega$ dan tegangan keluaran sesaat $v_o=100\ \mathrm{V}$, arus sesaat adalah $i_o=100/20=5\ \mathrm{A}$. Perhitungan ini berlaku pada saat tersebut dan tidak membuktikan bahwa arus kontinu. Latihan: untuk $R=40\ \Omega$, hitung arus sesaat ketika $v_o=80\ \mathrm{V}$, lalu jelaskan informasi tambahan yang diperlukan untuk menentukan kontinuitas arus.</p>
<h4>Batas Cakupan</h4>
<p>Analisis ini mencakup beban resistif dan beban R-L sederhana. Pemodelan mesin listrik terperinci serta perangkat IGBT dibahas di luar bab ini; IGBT termasuk Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan notasi Subbab A dan menjadi dasar pemilihan asumsi pada persamaan jembatan penuh dan setengah terkendali di Subbab C dan D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang nyata ialah memakai rumus arus kontinu pada beban resistif tanpa memeriksa apakah arus mencapai nol sebelum penyalaan berikutnya.</p>
</details>

<details>
<summary><h3>C. Jembatan Penuh Terkendali</h3></summary>
<p><strong>Brief:</strong> Menurunkan hubungan tegangan keluaran rata-rata terhadap sudut penyalaan untuk jembatan empat SCR dengan arus beban kontinu.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran rata-rata jembatan penuh untuk sudut penyalaan yang diketahui dengan menyatakan asumsi kontinuitas arus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat SCR disusun dalam jembatan dan dinyalakan berpasangan secara diagonal.</li>
<li>Untuk arus kontinu, pasangan berikutnya mengambil alih setiap setengah periode dan tegangan rata-rata dapat positif atau negatif sesuai sudut penyalaan.</li>
<li>Operasi dengan tegangan rata-rata negatif memerlukan sumber atau beban yang mampu mempertahankan aliran daya balik; rangkaian saja tidak menjamin operasi tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_o$ adalah tegangan keluaran rata-rata dalam volt (V), $V_m$ adalah tegangan puncak sumber dalam volt (V), dan $\alpha$ adalah sudut penyalaan. Persamaan berikut mengandaikan sumber sinusoidal ideal, komutasi alami, serta arus beban kontinu. Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jembatan penuh terkendali dengan arus kontinu, $V_o=\frac{2V_m}{\pi}\cos\alpha$. Prosedurnya: hitung $V_m=\sqrt{2}V_s$, masukkan sudut dalam derajat atau radian ke fungsi kosinus dengan satuan sudut yang sesuai, lalu evaluasi hasil dalam volt. Untuk $90^\circ\lt\alpha\lt180^\circ$, rumus memberi nilai rata-rata negatif; penerapan praktisnya bergantung pada kondisi sumber dan beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_s=100\ \mathrm{V}$ efektif dan $\alpha=60^\circ$, $V_m=100\sqrt{2}\ \mathrm{V}$ sehingga $V_o=(2\cdot100\sqrt{2}/\pi)\cos60^\circ=100\sqrt{2}/\pi\ \mathrm{V}\approx45{,}016\ \mathrm{V}$. Latihan: hitung $V_o$ untuk sumber $120\ \mathrm{V}$ efektif dan $\alpha=30^\circ$, dengan asumsi arus kontinu.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada jembatan penuh berbasis SCR dan asumsi yang dinyatakan. Analisis komutasi paksa dan perangkat IGBT tidak dibahas; IGBT dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan kondisi gelombang pada Subbab B. Hasilnya dibandingkan dengan jembatan setengah terkendali pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan umum ialah menghilangkan faktor dua pada pembilang atau menggunakan persamaan ini tanpa memastikan arus beban kontinu.</p>
</details>

<details>
<summary><h3>D. Jembatan Setengah Terkendali</h3></summary>
<p><strong>Brief:</strong> Membahas jembatan yang memadukan dua SCR dan dua dioda, termasuk interval aliran bebas pada beban induktif.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan keluaran rata-rata jembatan setengah terkendali untuk arus beban kontinu dan mengenali perbedaan sifatnya dari jembatan penuh.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua SCR menerima pulsa pemicu pada setengah periode yang bersesuaian, sedangkan dua dioda menghantarkan tanpa pemicuan.</li>
<li>Ketika tegangan sumber berbalik dan arus induktif masih mengalir, jalur aliran bebas dapat mempertahankan arus beban.</li>
<li>Dalam kondisi ideal, tegangan keluaran rata-rata tidak negatif untuk rentang kendali penyearah ini.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_o$ adalah tegangan keluaran rata-rata dalam volt (V), $V_m$ adalah tegangan puncak sumber dalam volt (V), dan $\alpha$ adalah sudut penyalaan. Persamaan yang digunakan mengandaikan arus kontinu, komponen ideal, dan sumber sinusoidal. Sumber: Rashid (2014), Bab 10; Bimbhra (2012), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk jembatan setengah terkendali dengan arus kontinu, $V_o=\frac{V_m}{\pi}(1+\cos\alpha)$. Hitung $V_m$ dari nilai efektif, tentukan $\cos\alpha$, kemudian evaluasi tegangan rata-rata. Jangan mengganti persamaan ini dengan persamaan jembatan penuh: adanya interval aliran bebas mengubah luas tegangan keluaran yang dirata-ratakan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_s=100\ \mathrm{V}$ efektif dan $\alpha=60^\circ$, $V_o=(100\sqrt{2}/\pi)(1+\cos60^\circ)=150\sqrt{2}/\pi\ \mathrm{V}\approx67{,}523\ \mathrm{V}$. Latihan: hitung tegangan keluaran rata-rata untuk $V_s=120\ \mathrm{V}$ efektif dan $\alpha=90^\circ$, dengan arus kontinu.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup jembatan dua SCR dan dua dioda pada kondisi ideal. Perangkat IGBT tidak dibahas dalam bab ini karena termasuk Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membandingkan topologi dengan Subbab C dan menyiapkan pemilihan rangkaian pemicu pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang kerap terjadi ialah memakai persamaan jembatan penuh untuk jembatan setengah terkendali, sehingga hasil tegangan rata-ratanya keliru.</p>
</details>

<details>
<summary><h3>E. Pemicu SCR, Sinkronisasi, dan Arus Pengunci</h3></summary>
<p><strong>Brief:</strong> Menghubungkan sudut penyalaan hasil perhitungan dengan pulsa gerbang SCR serta syarat arus pengunci dan arus penahan.</p>
<h4>Tujuan</h4>
<p>Menentukan waktu tunda pemicuan dari sudut penyalaan dan memeriksa apakah arus beban memenuhi syarat penguncian SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pulsa gerbang untuk setiap SCR harus disinkronkan terhadap tegangan sumber dan diberikan kepada pasangan yang tepat.</li>
<li>SCR mulai menghantarkan setelah dipicu apabila arus anodanya mencapai arus pengunci; setelah terkunci, arus gerbang tidak diperlukan untuk mempertahankan konduksi.</li>
<li>Arus harus tetap di atas arus penahan agar SCR terus menghantarkan; SCR padam ketika arus turun di bawah batas tersebut dalam kondisi yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$t_\alpha$ adalah waktu tunda pemicuan dalam sekon (s), $f$ adalah frekuensi sumber dalam hertz (Hz), $I_L$ adalah arus pengunci dalam ampere (A), dan $I_H$ adalah arus penahan dalam ampere (A). Nilai $I_L$ dan $I_H$ bergantung pada komponen dan kondisi operasi; gunakan lembar data komponen yang dipilih. Sumber: STMicroelectronics, AN440; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk frekuensi $f$, waktu tunda dari titik alami penyalaan adalah $t_\alpha=\alpha/(2\pi f)$, dengan $\alpha$ dalam radian. Jika sudut dinyatakan dalam derajat, $t_\alpha=(\alpha/360^\circ)/f$. Setelah menentukan waktu, verifikasi polaritas pemicuan, arus gerbang, lebar pulsa, serta kemampuan rangkaian beban mencapai $I_L$; jangan menganggap pulsa gerbang dengan sendirinya menjamin SCR terkunci.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $f=50\ \mathrm{Hz}$ dan $\alpha=60^\circ$, $t_\alpha=(60/360)/50\ \mathrm{s}=1/300\ \mathrm{s}\approx3{,}333\ \mathrm{ms}$. Latihan: tentukan waktu tunda pada $f=60\ \mathrm{Hz}$ dan $\alpha=90^\circ$, lalu sebutkan dua data lembar komponen yang perlu diperiksa sebelum memilih pulsa gerbang.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pemicuan SCR tersinkron dan karakteristik penguncian. Rangkaian pemicu TRIAC-DIAC untuk dimmer dibahas dalam batas lingkup buku, tetapi tidak menggantikan analisis khusus pemicu jembatan ini. IGBT dibahas di Buku 19 dan tidak termasuk cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan sudut penyalaan pada Subbab C dan D. Penerapan kendali serta pertimbangan bentuk arus dibahas pada Subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang nyata ialah memberi pulsa terlalu singkat atau arus gerbang yang tidak memenuhi data komponen, sehingga arus anoda tidak mencapai arus pengunci.</p>
</details>

<details>
<summary><h3>F. Penerapan Kendali dan Pertimbangan Rancangan</h3></summary>
<p><strong>Brief:</strong> Merangkum pemilihan jembatan, rentang kendali, mutu arus masukan, dan batas penggunaan kendali fasa.</p>
<h4>Tujuan</h4>
<p>Memilih jembatan penuh atau setengah terkendali berdasarkan kebutuhan tegangan rata-rata dan menentukan pemeriksaan dasar sebelum pengoperasian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jembatan penuh memberi rentang tegangan rata-rata yang ditentukan oleh kosinus sudut penyalaan dan dapat menghasilkan nilai negatif secara matematis pada kondisi arus kontinu.</li>
<li>Jembatan setengah terkendali menyediakan interval aliran bebas dan, pada model ideal, menghasilkan tegangan rata-rata nonnegatif.</li>
<li>Pemotongan bentuk gelombang akibat kendali fasa menghasilkan harmonisa; rancangan perlu mempertimbangkan batas emisi yang berlaku, beban, pendinginan, serta tegangan dan arus komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P$ adalah daya dalam watt (W), $V_o$ adalah tegangan keluaran rata-rata dalam volt (V), $I_o$ adalah arus keluaran rata-rata dalam ampere (A), dan $\eta$ adalah efisiensi tanpa satuan. Untuk beban resistif ideal, $P_o=V_{o,\mathrm{rms}}^2/R$; nilai rata-rata tegangan tidak boleh digunakan sebagai pengganti nilai efektif saat menghitung daya resistif. Sumber: Rashid (2014), Bab 10; Hart (2011); IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih topologi berdasarkan kebutuhan kendali, kemudian hitung tegangan rata-rata dengan persamaan yang sesuai dan asumsi arus yang dinyatakan. Untuk beban resistif, tentukan nilai efektif keluaran dari integral $V_{o,\mathrm{rms}}=\sqrt{\frac{1}{T}\int_0^T v_o^2(t)\,dt}$, dengan $T$ sebagai periode dalam sekon. Berikutnya, periksa nilai efektif arus, rugi komponen, kebutuhan pendinginan, pemicu, serta persyaratan kompatibilitas elektromagnetik. IEC 61000-3-2 menetapkan batas arus harmonisa untuk kategori peralatan yang berada dalam lingkupnya; penerapannya ditentukan oleh klasifikasi peralatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk jembatan setengah terkendali dengan $V_s=100\ \mathrm{V}$ efektif dan arus kontinu, pengaturan $\alpha=0^\circ$ memberi $V_o=(100\sqrt{2}/\pi)(1+\cos0^\circ)=200\sqrt{2}/\pi\ \mathrm{V}\approx90{,}032\ \mathrm{V}$. Nilai tersebut adalah tegangan rata-rata, bukan nilai efektif. Latihan: untuk beban resistif $R=30\ \Omega$, jelaskan mengapa tegangan rata-rata di atas tidak cukup untuk menentukan daya keluaran dan besaran tambahan apa yang harus dihitung.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup penerapan penyearah SCR dan pertimbangan harmonisa serta komponen. Dimmer TRIAC dengan pemicu DIAC dan RC termasuk batas cakupan buku pada konteks aplikasi kendali fasa. Perangkat IGBT tidak dibahas di sini dan dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengintegrasikan pemilihan topologi dari Subbab C dan D dengan persyaratan pemicuan Subbab E, serta mengantar pembaca ke bab berikutnya mengenai aplikasi kendali fasa.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan perancangan yang nyata ialah menghitung daya beban resistif dari tegangan rata-rata saja, padahal daya ditentukan oleh nilai efektif tegangan atau arus.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Struktur dan Operasi Dua Arah TRIAC</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan struktur terminal TRIAC, pemicuan dua arah, dan syarat arus yang mempertahankan konduksi setelah pemicuan. Pembahasan berlanjut ke pemicu DIAC dengan jaringan RC dan pengaturan daya beban resistif seperti lampu dimmer; karakteristik komponen yang sesungguhnya harus diperiksa pada lembar data.</p>

<details>
<summary><h3>A. Struktur Semikonduktor dan Terminal TRIAC</h3></summary>
<p><strong>Brief:</strong> TRIAC adalah komponen semikonduktor terkendali yang dapat menghantarkan arus di antara dua terminal utama dalam kedua arah. TRIAC memiliki dua terminal utama, MT1 dan MT2, serta terminal gerbang G; model dua SCR antiparalel berguna untuk memahami fungsi, tetapi tidak menggambarkan struktur fisik TRIAC secara persis.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tiga terminal TRIAC dan menjelaskan fungsi tiap terminal dalam rangkaian pengendali arus bolak-balik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>MT1 dan MT2 menjadi jalur arus utama, dengan arah arus yang dapat berganti mengikuti polaritas tegangan sumber.</li>
<li>Arus gerbang memicu perubahan keadaan komponen, tetapi gerbang tidak mengatur arus beban secara linear.</li>
<li>Karakteristik pemicuan bergantung pada polaritas MT2 dan G relatif terhadap MT1 serta tipe TRIAC yang digunakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{MT2-MT1}$ adalah tegangan antara terminal MT2 dan MT1, dalam volt (V); $I_T$ adalah arus terminal utama, dalam ampere (A); $I_G$ adalah arus gerbang, dalam ampere (A). Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk rangkaian gerbang resistif, perkiraan arus gerbang adalah $I_G=(V_D-V_{GT}-V_R)/R_G$, dengan $V_D$ sebagai tegangan penggerak, $V_{GT}$ sebagai tegangan gerbang saat pemicuan, $V_R$ sebagai jatuh tegangan komponen seri lain, dan $R_G$ sebagai resistor gerbang. Contoh: untuk $V_D=12\ \text{V}$, $V_{GT}=1{,}3\ \text{V}$, $V_R=0{,}7\ \text{V}$, dan $R_G=1\,000\ \Omega$, diperoleh $I_G=(12-1{,}3-0{,}7)/1\,000=0{,}010\ \text{A}=10\ \text{mA}$. Nilai ini hanya hasil hitung contoh; verifikasi terhadap batas arus dan tegangan gerbang pada lembar data tetap diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik: dengan parameter di atas, arus gerbang adalah tepat $10\ \text{mA}$. Latihan: hitung $R_G$ untuk menghasilkan $I_G=8\ \text{mA}$ jika $V_D=10\ \text{V}$, $V_{GT}=1{,}2\ \text{V}$, dan $V_R=0{,}8\ \text{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi uraian pada struktur fungsi terminal dan perkiraan arus gerbang; pembahasan struktur rinci lapisan semikonduktor tidak diperluas. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk membaca polaritas pemicuan pada Subbab B; pemahaman terminal juga diperlukan pada pembahasan rangkaian DIAC dan RC di Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap TRIAC sebagai dua SCR terpisah yang memiliki sambungan gerbang independen dapat menghasilkan model rangkaian yang keliru. Kesalahan lain ialah memilih resistor gerbang hanya dari hasil hitung tanpa memeriksa batas komponen.</p>
</details>

<details>
<summary><h3>B. Operasi Dua Arah dan Kuadran Pemicuan</h3></summary>
<p><strong>Brief:</strong> TRIAC dapat dipicu pada kedua setengah gelombang, tetapi kebutuhan arus gerbang tidak selalu sama untuk setiap kombinasi polaritas. Kuadran pemicuan ditentukan oleh polaritas MT2 dan G terhadap MT1.</p>
<h4>Tujuan</h4>
<p>Menentukan kuadran pemicuan TRIAC dari polaritas tegangan MT2 dan gerbang relatif terhadap MT1.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuadran I: MT2 positif dan G positif terhadap MT1.</li>
<li>Kuadran II: MT2 positif dan G negatif terhadap MT1; kuadran III: MT2 negatif dan G negatif.</li>
<li>Kuadran IV: MT2 negatif dan G positif; sensitivitas pemicuan tiap kuadran bergantung pada tipe komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{MT2-MT1}$ menyatakan polaritas tegangan terminal utama, sedangkan $V_{G-MT1}$ menyatakan polaritas tegangan gerbang, keduanya dalam volt (V). Tanda positif berarti terminal pertama pada notasi tersebut lebih positif daripada MT1. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kuadran ditentukan dari pasangan tanda $(V_{MT2-MT1},V_{G-MT1})$: $(+,+)$ adalah I, $(+,-)$ adalah II, $(-,-)$ adalah III, dan $(-,+)$ adalah IV. Contoh: jika $V_{MT2-MT1}=+120\ \text{V}$ dan $V_{G-MT1}=-2\ \text{V}$, tandanya $(+,-)$ sehingga pemicuan berada pada kuadran II. Besar tegangan tersebut tidak dengan sendirinya memastikan TRIAC terpicu; arus gerbang harus memenuhi karakteristik lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik: kombinasi $+120\ \text{V}$ pada MT2 relatif terhadap MT1 dan $-2\ \text{V}$ pada G relatif terhadap MT1 menunjukkan kuadran II. Latihan: tentukan kuadran untuk $V_{MT2-MT1}=-90\ \text{V}$ dan $V_{G-MT1}=+1{,}5\ \text{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup polaritas dan klasifikasi kuadran, bukan perancangan seluruh rangkaian pemicu. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi terminal pada Subbab A digunakan untuk menetapkan tanda tegangan. Kuadran pemicuan menjadi dasar memahami proses penyalaan pada Subbab C dan pilihan pemicu pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan kuadran hanya dari polaritas sumber, tanpa memeriksa polaritas gerbang terhadap MT1, menghasilkan klasifikasi yang salah. Menganggap sensitivitas semua kuadran identik juga dapat menyebabkan pemicu gagal bekerja.</p>
</details>

<details>
<summary><h3>C. Penyalaan, Arus Kait, dan Arus Tahan</h3></summary>
<p><strong>Brief:</strong> Pulsa gerbang memulai konduksi TRIAC, tetapi konduksi berlanjut melalui jalur utama setelah arus gerbang tidak lagi diberikan hanya jika arus utama telah mencapai syarat arus kait. Setelah menyala, TRIAC tetap menghantar selama arus utama berada di atas arus tahan; pada arus bolak-balik, arus turun dan berganti arah di sekitar titik nol.</p>
<h4>Tujuan</h4>
<p>Membedakan arus kait dan arus tahan serta menghitung waktu yang diperlukan arus beban untuk mencapai arus kait.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus kait $I_L$ adalah arus minimum yang harus dicapai setelah penyalaan agar TRIAC tetap menghantar ketika pemicu gerbang dilepas.</li>
<li>Arus tahan $I_H$ adalah arus minimum yang mempertahankan keadaan hantar setelah komponen telah menyala; nilainya umumnya lebih rendah daripada $I_L$.</li>
<li>Komutasi terjadi ketika arus utama turun di bawah kondisi penahanan, lazimnya di sekitar perlintasan nol pada beban arus bolak-balik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus kait dan $I_H$ adalah arus tahan, masing-masing dalam ampere (A); $t$ adalah waktu dalam sekon (s). Nilai arus aktual bergantung pada komponen dan kondisi pengujian. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika arus naik linear dengan laju tetap, waktu mencapai arus kait ialah $t_L=I_L/(dI_T/dt)$. Contoh: untuk $I_L=40\ \text{mA}=0{,}040\ \text{A}$ dan laju kenaikan $dI_T/dt=0{,}20\ \text{A/ms}$, diperoleh $t_L=0{,}040/0{,}20=0{,}20\ \text{ms}$. Hasil ini berlaku untuk asumsi kenaikan linear; rancangan nyata harus memasukkan bentuk gelombang dan batas laju perubahan arus komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik: arus mencapai $40\ \text{mA}$ setelah $0{,}20\ \text{ms}$ pada laju kenaikan $0{,}20\ \text{A/ms}$. Latihan: hitung waktu mencapai $I_L=60\ \text{mA}$ jika arus naik linear dengan laju $0{,}30\ \text{A/ms}$.</p>
<h4>Batas Cakupan</h4>
<p>Uraian mencakup penyalaan dan syarat mempertahankan konduksi, bukan analisis rinci transien termal atau koordinasi proteksi. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak termasuk bab ini.</p>
<h4>Keterkaitan</h4>
<p>Arus gerbang dari Subbab A memulai penyalaan, sedangkan kuadran pada Subbab B menentukan kondisi polaritas pemicuan. Syarat arus kait dan arus tahan perlu diperiksa saat merancang pemicu DIAC pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus kait dengan arus tahan dapat menyebabkan pulsa gerbang terlalu singkat. Menganggap TRIAC tetap menghantar setelah arus beban turun di bawah arus tahan dapat menghasilkan prediksi keadaan rangkaian yang salah.</p>
</details>

<details>
<summary><h3>D. Pemicu DIAC dengan Jaringan RC</h3></summary>
<p><strong>Brief:</strong> Dalam pemicu RC, kapasitor mengisi melalui resistor hingga tegangan pemicunya mencapai ambang DIAC. DIAC lalu menghantar dan menyalurkan pulsa ke gerbang TRIAC; polaritas tegangan berubah pada setengah gelombang berikutnya sehingga proses pemicuan berulang dengan polaritas berlawanan.</p>
<h4>Tujuan</h4>
<p>Menghitung konstanta waktu jaringan RC dan menjelaskan urutan pengisian kapasitor, pemicuan DIAC, serta penyalaan TRIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Resistor dan kapasitor menentukan laju perubahan tegangan kapasitor selama tiap setengah gelombang.</li>
<li>DIAC menghantar ketika tegangan kapasitor mencapai tegangan patah yang sesuai, lalu membentuk pulsa pemicu gerbang.</li>
<li>Rangkaian harus menyediakan arus gerbang yang memadai dan bekerja dalam batas tegangan serta daya komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi dalam ohm ($\Omega$), $C$ adalah kapasitansi dalam farad (F), dan $\tau$ adalah konstanta waktu dalam sekon (s). Tegangan pemicu DIAC dinyatakan $V_{BO}$ dalam volt (V). Sumber: Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC); STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu jaringan adalah $\tau=RC$. Contoh: untuk $R=100\,000\ \Omega$ dan $C=100\ \text{nF}=100\times10^{-9}\ \text{F}$, diperoleh $\tau=100\,000\times100\times10^{-9}=0{,}010\ \text{s}=10\ \text{ms}$. Nilai $\tau$ bukan sudut penyalaan; sudut aktual memerlukan analisis bentuk gelombang sumber, ambang DIAC, dan kondisi awal kapasitor. Prosedurnya adalah menentukan nilai komponen, menghitung $\tau$, lalu memeriksa tegangan dan arus pada DIAC serta masukan gerbang TRIAC terhadap lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik: kombinasi $100\ \text{k}\Omega$ dan $100\ \text{nF}$ menghasilkan konstanta waktu tepat $10\ \text{ms}$. Latihan: hitung konstanta waktu untuk $R=47\ \text{k}\Omega$ dan $C=220\ \text{nF}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip pemicu DIAC–RC dan konstanta waktu, bukan penentuan sudut penyalaan lengkap melalui simulasi atau analisis transien terperinci. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan dikecualikan dari bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menjelaskan kebutuhan arus kait setelah pulsa gerbang. Jaringan DIAC–RC di sini menjadi pemicu yang digunakan pada pengendali fasa beban resistif di Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konstanta waktu $RC$ sama dengan waktu penyalaan atau sudut fasa mengabaikan bentuk gelombang sumber dan ambang DIAC. Kesalahan lain ialah menghitung nilai resistor tanpa memeriksa apakah pulsa gerbang memenuhi kebutuhan TRIAC.</p>
</details>

<details>
<summary><h3>E. Pengendalian Fasa dan Aplikasi Dimmer</h3></summary>
<p><strong>Brief:</strong> Pengendalian fasa mengubah waktu penyalaan TRIAC pada setiap setengah gelombang, sehingga bagian gelombang yang diteruskan ke beban berubah. Pada dimmer beban resistif, perubahan sudut penyalaan mengubah nilai efektif tegangan dan daya beban; bentuk arus terpotong juga dapat menambah kandungan harmonik.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan efektif pada beban resistif untuk sudut penyalaan tertentu pada pengendalian fasa simetris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan $\alpha$ diukur dari awal setiap setengah gelombang, dengan rentang ideal $0\leq\alpha\leq\pi$ rad.</li>
<li>Penyalaan lebih awal meneruskan bagian gelombang yang lebih besar; penyalaan lebih lambat mengurangi tegangan efektif pada beban resistif.</li>
<li>Pengendalian fasa menghasilkan arus tidak sinusoidal; rancangan produk harus mempertimbangkan batas emisi harmonik yang berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_s$ adalah tegangan sumber efektif dalam volt (V), $V_o$ adalah tegangan efektif beban dalam volt (V), dan $\alpha$ adalah sudut penyalaan dalam radian (rad). Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Rashid (2014), <em>Power Electronics: Devices, Circuits, and Applications</em>; IEC 61000-3-2 (2018), <em>Electromagnetic compatibility — Part 3-2: Limits for harmonic current emissions</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif dan pemicuan simetris pada kedua setengah gelombang, $V_o=V_s\sqrt{(\pi-\alpha+\tfrac{1}{2}\sin 2\alpha)/\pi}$. Contoh: untuk $V_s=230\ \text{V}$ dan $\alpha=\pi/2$, nilai $\sin(2\alpha)=\sin\pi=0$, sehingga $V_o=230\sqrt{(\pi/2)/\pi}=230/\sqrt{2}\ \text{V}\approx162{,}6\ \text{V}$. Langkah hitung ialah memasukkan sudut dalam radian, menghitung suku dalam akar, lalu mengalikan akar tersebut dengan tegangan sumber efektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik: pada $230\ \text{V}$ dan $\alpha=\pi/2$, tegangan efektif beban adalah $230/\sqrt{2}\ \text{V}$, atau sekitar $162{,}6\ \text{V}$. Latihan: hitung tegangan efektif beban untuk $V_s=120\ \text{V}$ dan $\alpha=\pi/3$, dengan asumsi beban resistif dan pemicuan simetris.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi perhitungan pada beban resistif ideal dan pengendalian fasa simetris; motor induksi, beban induktif kompleks, serta pemenuhan sertifikasi produk tidak dianalisis. IGBT dibahas di Buku 19, rumpun Elektronika Daya, dan tidak termasuk cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Sudut penyalaan dihasilkan oleh jaringan DIAC–RC pada Subbab D, sedangkan kemampuan TRIAC untuk tetap menghantar setelah pulsa pemicu dijelaskan pada Subbab C. Hasil pengendalian fasa perlu ditinjau bersama batas harmonik IEC 61000-3-2 yang relevan bagi peralatan.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus beban resistif untuk beban induktif tanpa memperhitungkan pergeseran arus dapat memberi hasil yang keliru. Kesalahan lain ialah memasukkan sudut dalam derajat ke rumus yang mengharapkan radian.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Empat Kuadran Pemicuan Gate TRIAC dan Sensitivitas IGT</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan pemicuan TRIAC berdasarkan polaritas terminal MT2 dan gate terhadap MT1, serta cara memakai arus pemicu gate $I_{GT}$ dalam perancangan. Pembahasan menghubungkan pemilihan kuadran dengan pemicu RC dan DIAC, arus pengunci, serta perilaku dimmer; nilai parameter perangkat harus diambil dari lembar data TRIAC yang dipilih.</p>

<details>
<summary><h3>A. Acuan Polaritas dan Definisi Empat Kuadran</h3></summary>
<p><strong>Brief:</strong> Kuadran pemicuan ditentukan oleh polaritas MT2 dan gate terhadap MT1; penandaan ini menghindari kekeliruan saat membaca spesifikasi pemicu.</p>
<h4>Tujuan</h4>
<p>Menentukan kuadran pemicuan TRIAC dari tanda tegangan MT2 dan gate yang diukur terhadap MT1.</p>
<h4>Poin bahasan</h4>
<ul>
<li>MT1 menjadi acuan tegangan untuk kedua terminal lain.</li>
<li>Kuadran I: MT2 positif dan gate positif terhadap MT1; kuadran II: MT2 positif dan gate negatif.</li>
<li>Kuadran III: MT2 negatif dan gate negatif; kuadran IV: MT2 negatif dan gate positif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{MT2MT1}$ adalah tegangan MT2 terhadap MT1 dalam volt (V), sedangkan $V_{GMT1}$ adalah tegangan gate terhadap MT1 dalam volt (V). Tanda kedua tegangan menentukan kuadran; definisi dan karakteristik pemicuan dirujuk pada STMicroelectronics AN440 dan Littelfuse Thyristor Design Guide. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan tanda $V_{MT2MT1}$ dan $V_{GMT1}$ pada saat arus gate diberikan. Pasangan tanda $(+,+)$ menunjukkan kuadran I, $(+,-)$ kuadran II, $(-,-)$ kuadran III, dan $(-,+)$ kuadran IV. Tanda harus dinilai terhadap MT1, bukan terhadap netral atau ground rangkaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $V_{MT2MT1}=+120\ \mathrm{V}$ dan $V_{GMT1}=-1{,}0\ \mathrm{V}$, polaritasnya $(+,-)$ sehingga pemicuan berlangsung di kuadran II. Soal latihan: tentukan kuadran saat $V_{MT2MT1}=-90\ \mathrm{V}$ dan $V_{GMT1}=+0{,}8\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada polaritas pemicuan TRIAC dan tidak membahas IGBT, yang dibahas di Buku 19 rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan acuan bagi pembahasan sensitivitas pada subbab B dan pemilihan polaritas rangkaian pemicu pada subbab C; hubungan dengan prinsip SCR telah diperkenalkan pada bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menentukan kuadran dengan mengukur gate terhadap MT2, atau menganggap polaritas gate saja sudah cukup untuk menetapkan kuadran.</p>
</details>

<details>
<summary><h3>B. Makna Sensitivitas dan Spesifikasi IGT</h3></summary>
<p><strong>Brief:</strong> Arus pemicu gate menyatakan kondisi pemicuan yang ditentukan melalui pengujian perangkat, bukan angka universal yang berlaku untuk semua TRIAC atau semua kuadran.</p>
<h4>Tujuan</h4>
<p>Menggunakan nilai maksimum $I_{GT}$ pada lembar data untuk menilai apakah rangkaian menyediakan arus pemicu yang memadai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>$I_{GT}$ adalah arus gate pemicu yang ditentukan pada kondisi uji tertentu.</li>
<li>Nilai dan kondisi uji dapat berbeda menurut kuadran, suhu, serta tipe perangkat.</li>
<li>Arus pemicu harus dibedakan dari arus pengunci $I_L$ dan arus penahan $I_H$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{GT}$ adalah arus gate pemicu dalam ampere (A), lazim dinyatakan dalam miliampere (mA); $I_L$ adalah arus pengunci dan $I_H$ adalah arus penahan, keduanya dalam A. Nilai batas beserta kondisi pengujiannya harus dibaca pada tabel karakteristik listrik perangkat. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kecukupan pemicu, bandingkan arus gate minimum rangkaian pada kondisi terburuk dengan batas maksimum lembar data: $I_{G,\min} \ge I_{GT,\max}$. Gunakan nilai $I_{GT,\max}$ untuk kuadran yang benar dan periksa batas arus gate maksimum agar pemicu tidak melampaui spesifikasi. Setelah pemicuan, pastikan arus beban mencapai $I_L$ sebelum sinyal gate berakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika lembar data menyatakan $I_{GT,\max}=15\ \mathrm{mA}$ pada kuadran yang digunakan dan arus gate minimum terhitung $18\ \mathrm{mA}$, margin arusnya $18-15=3\ \mathrm{mA}$; syarat pemicuan berdasarkan arus terpenuhi, dengan asumsi kondisi lain sesuai. Soal latihan: perangkat memerlukan $I_{GT,\max}=22\ \mathrm{mA}$, sedangkan rangkaian hanya menjamin $20\ \mathrm{mA}$; tentukan apakah rancangan memenuhi syarat dan hitung kekurangannya.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas parameter pemicu dan arus pengunci TRIAC/SCR tanpa membahas IGBT, yang dibahas di Buku 19 rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Nilai $I_{GT}$ yang diperoleh menjadi masukan perhitungan resistor gate pada subbab C dan penilaian pemicuan RC-DIAC pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai tipikal $I_{GT}$ sebagai jaminan rancangan tanpa memeriksa batas maksimum, atau menyamakan $I_{GT}$ dengan arus beban minimum untuk mempertahankan konduksi.</p>
</details>

<details>
<summary><h3>C. Karakteristik Pemicuan pada Tiap Kuadran</h3></summary>
<p><strong>Brief:</strong> Kemampuan TRIAC untuk dipicu tidak selalu sama pada keempat kuadran; data sensitivitas dan batas pemicuan perangkat menentukan kombinasi polaritas yang layak.</p>
<h4>Tujuan</h4>
<p>Membandingkan kebutuhan arus pemicu antarkuadran menggunakan spesifikasi perangkat dan polaritas rangkaian gate.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuadran I dan III sering menjadi pilihan praktis pada rangkaian pemicu simetris, tetapi karakteristik tepatnya bergantung pada TRIAC.</li>
<li>Kuadran IV dapat memiliki sensitivitas lebih rendah atau tidak dijamin pada sebagian tipe; lembar data menjadi acuan.</li>
<li>Polaritas pemicu harus konsisten dengan konfigurasi terminal dan arah arus gate yang dirancang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{GT,Qn}$ menyatakan arus pemicu gate untuk kuadran $n$, dalam mA atau A; indeks $n$ bernilai I, II, III, atau IV. Jangan mengasumsikan nilai tiap kuadran sama bila tabel lembar data memberikan nilai terpisah. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiap kuadran yang mungkin digunakan, uji syarat $I_{G,\min,Qn} \ge I_{GT,\max,Qn}$. Petakan polaritas sumber dan gate terhadap MT1, baca batas arus pemicu kuadran tersebut, lalu periksa batas tegangan dan arus gate. Bila satu kuadran tidak dicantumkan sebagai kondisi pemicuan terjamin, jangan mengandalkannya sebagai kondisi operasi rancangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: sebuah lembar data hipotetis menetapkan $I_{GT,\max,QI}=20\ \mathrm{mA}$ dan $I_{GT,\max,QIII}=25\ \mathrm{mA}$. Jika rangkaian menjamin $22\ \mathrm{mA}$ di kedua polaritas, kuadran I memenuhi syarat arus, sedangkan kuadran III kekurangan $25-22=3\ \mathrm{mA}$. Soal latihan: untuk batas hipotetis $I_{GT,\max,QII}=30\ \mathrm{mA}$ dan $I_{GT,\max,QIV}=40\ \mathrm{mA}$, tentukan arus minimum yang harus disediakan agar kedua kuadran memenuhi spesifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini terbatas pada pemicuan SCR dan TRIAC; pembahasan IGBT berada di Buku 19 rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan definisi kuadran pada subbab A dan menetapkan syarat pemilihan komponen untuk rangkaian gate pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan desain yang nyata ialah memakai satu nilai $I_{GT}$ untuk seluruh kuadran meskipun lembar data menetapkan nilai berbeda, serta mengabaikan kuadran yang terbentuk ketika polaritas tegangan AC berbalik.</p>
</details>

<details>
<summary><h3>D. Penentuan Arus Gate dan Resistor Pembatas</h3></summary>
<p><strong>Brief:</strong> Resistor gate membatasi arus pemicu, sementara tegangan sumber, jatuh tegangan gate, toleransi, dan batas arus maksimum menentukan nilai rancangan yang aman.</p>
<h4>Tujuan</h4>
<p>Menghitung arus gate dan memilih resistor pembatas berdasarkan syarat arus minimum serta batas tegangan dan arus perangkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus gate dipengaruhi tegangan pemicu, jatuh tegangan gate, dan resistansi seri total.</li>
<li>Perhitungan harus menggunakan kondisi tegangan minimum untuk memeriksa sensitivitas dan tegangan maksimum untuk memeriksa batas arus.</li>
<li>Rangkaian pemicu harus menyediakan arus yang cukup tanpa melampaui batas gate TRIAC atau kemampuan DIAC dan komponen pemicu lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_S$ adalah tegangan pemicu dalam V, $V_{GT}$ adalah tegangan gate saat pemicuan dalam V, $R_G$ adalah resistansi seri efektif dalam ohm ($\Omega$), dan $I_G$ adalah arus gate dalam A. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model sumber tegangan sederhana, hitung $I_G=(V_S-V_{GT})/R_G$. Pilih $R_G$ dengan memeriksa $I_{G,\min} \ge I_{GT,\max}$ pada tegangan sumber minimum dan $I_{G,\max} \le I_{G,\mathrm{lim}}$ pada tegangan maksimum, dengan $I_{G,\mathrm{lim}}$ merupakan batas yang ditetapkan lembar data. Model ini hanya berlaku jika impedansi sumber dan jatuh tegangan komponen lain telah diperhitungkan atau diabaikan secara sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: sumber pemicu minimum $5{,}0\ \mathrm{V}$, $V_{GT,\max}=1{,}3\ \mathrm{V}$, dan $R_G=180\ \Omega$ menghasilkan $I_G=(5{,}0-1{,}3)/180=0{,}02056\ \mathrm{A}=20{,}56\ \mathrm{mA}$. Nilai itu melampaui kebutuhan hipotetis $I_{GT,\max}=15\ \mathrm{mA}$ sebesar $5{,}56\ \mathrm{mA}$; pemeriksaan batas arus maksimum tetap wajib. Soal latihan: hitung $I_G$ untuk $V_S=4{,}5\ \mathrm{V}$, $V_{GT}=1{,}0\ \mathrm{V}$, dan $R_G=220\ \Omega$, lalu bandingkan dengan $I_{GT,\max}=16\ \mathrm{mA}$.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada rangkaian pemicu SCR/TRIAC dan resistor gate; IGBT, yang dibahas di Buku 19 rumpun Elektronika Daya, tidak termasuk.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini menggunakan batas sensitivitas dari subbab B dan C, lalu diterapkan pada jaringan RC-DIAC dimmer pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung arus hanya pada tegangan sumber nominal tanpa memeriksa kondisi minimum dan maksimum, atau mengabaikan resistansi keluaran pemicu sehingga arus aktual lebih kecil daripada hasil hitung.</p>
</details>

<details>
<summary><h3>E. Pemicu RC-DIAC dan Ketercapaian IGT</h3></summary>
<p><strong>Brief:</strong> Jaringan RC mengatur waktu pengisian kapasitor; ketika tegangan mencapai tegangan breakover DIAC, pelepasan muatan menghasilkan pulsa gate yang harus memenuhi kebutuhan $I_{GT}$.</p>
<h4>Tujuan</h4>
<p>Memeriksa apakah pulsa pemicu RC-DIAC dapat memberikan arus gate yang mencukupi pada kuadran operasi yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan dipengaruhi konstanta waktu RC, tegangan sumber, tegangan breakover DIAC, dan keadaan kapasitor.</li>
<li>DIAC menghasilkan pemicuan dua arah; polaritas pulsa terhadap MT1 harus tetap dipetakan ke kuadran TRIAC.</li>
<li>Amplitudo dan durasi pulsa harus memadai agar arus utama mencapai arus pengunci $I_L$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi pengisi dalam $\Omega$, $C$ adalah kapasitansi dalam farad (F), $\tau=RC$ adalah konstanta waktu dalam sekon (s), $V_{BO}$ adalah tegangan breakover DIAC dalam V, dan $I_L$ adalah arus pengunci TRIAC dalam A. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pengisian RC ideal dengan sumber tetap $V_S$ dan kapasitor mula-mula kosong, gunakan $v_C(t)=V_S(1-e^{-t/(RC)})$. Waktu ideal mencapai ambang $V_{BO}$ adalah $t=-RC\ln(1-V_{BO}/V_S)$, dengan syarat $0 \lt V_{BO} \lt V_S$. Dalam dimmer AC, tegangan sumber berubah terhadap waktu sehingga persamaan sumber tetap hanya pendekatan; verifikasi bentuk gelombang, arus pulsa, polaritas kuadran, serta tercapainya $I_L$ diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ideal: $R=100\ \mathrm{k\Omega}$, $C=100\ \mathrm{nF}$, $V_S=20\ \mathrm{V}$, dan $V_{BO}=10\ \mathrm{V}$ memberikan $RC=0{,}010\ \mathrm{s}$ dan $t=-0{,}010\ln(0{,}5)=0{,}006931\ \mathrm{s}=6{,}931\ \mathrm{ms}$. Hasil ini hanya waktu pengisian untuk sumber tetap, bukan sudut penyalaan AC. Soal latihan: hitung waktu ideal untuk $R=47\ \mathrm{k\Omega}$, $C=220\ \mathrm{nF}$, $V_S=18\ \mathrm{V}$, dan $V_{BO}=9\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup pemicu RC-DIAC untuk TRIAC dan kaitannya dengan arus pengunci; tidak membahas IGBT, yang dibahas di Buku 19 rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan perhitungan arus gate dari subbab D dan menyiapkan analisis pengaturan sudut penyalaan serta dimmer pada subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap persamaan pengisian sumber tetap langsung menentukan sudut penyalaan pada AC, atau menganggap pulsa gate yang mencapai $I_{GT}$ otomatis menjamin konduksi berlanjut tanpa pemeriksaan $I_L$.</p>
</details>

<details>
<summary><h3>F. Penerapan Kuadran dan IGT pada Dimmer</h3></summary>
<p><strong>Brief:</strong> Dimmer TRIAC mengubah sudut penyalaan tiap setengah siklus; operasi yang andal memerlukan pemicuan pada polaritas yang sesuai, arus gate cukup, dan arus beban yang mencapai kondisi penguncian.</p>
<h4>Tujuan</h4>
<p>Menilai kecocokan TRIAC dan rangkaian pemicu untuk dimmer berdasarkan kuadran, batas $I_{GT}$, arus pengunci, dan rentang beban.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada tiap setengah siklus, polaritas MT2 terhadap MT1 berbalik; pulsa gate harus memicu TRIAC pada kuadran yang didukung.</li>
<li>Sudut penyalaan mengatur bagian gelombang yang dihantarkan ke beban resistif.</li>
<li>Arus beban, sifat beban, dan bentuk gelombang memengaruhi keberlanjutan konduksi serta emisi harmonik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan dalam radian atau derajat, $V_m$ adalah nilai puncak tegangan sinus dalam V, dan $V_{RMS}$ adalah tegangan efektif beban dalam V. Untuk beban resistif ideal dengan penyalaan simetris, nilai efektif dinyatakan oleh $V_{RMS}=V_m\sqrt{(\pi-\alpha+\frac{1}{2}\sin 2\alpha)/(2\pi)}$, untuk $0 \le \alpha \le \pi$. Sumber: STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC); IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan kuadran yang terjadi pada kedua polaritas setengah siklus, lalu bandingkan arus pulsa minimum dengan $I_{GT,\max}$ untuk masing-masing kuadran. Pastikan arus beban setelah penyalaan mencapai $I_L$ dan periksa batas arus serta disipasi TRIAC. Untuk beban resistif sinusoidal, gunakan rumus tegangan efektif di atas; rumus tersebut tidak langsung berlaku pada beban induktif atau bentuk arus yang terdistorsi oleh karakteristik beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk tegangan sumber sinusoidal $120\ \mathrm{V_{RMS}}$ dan $\alpha=\pi/2$, $V_m=120\sqrt{2}\ \mathrm{V}$ dan $\sin(2\alpha)=0$. Maka $V_{RMS}=120\sqrt{(1/2+0)/(2\pi)}$? Dengan memasukkan $\alpha=\pi/2$ secara tepat ke bentuk ternormalisasi, diperoleh $V_{RMS}=V_m\sqrt{(\pi/2)/(2\pi)}=V_m/2=60\sqrt{2}\ \mathrm{V}\approx84{,}85\ \mathrm{V}$. Soal latihan: untuk sumber $100\ \mathrm{V_{RMS}}$ dan sudut penyalaan $\alpha=\pi/3$, hitung tegangan efektif beban resistif ideal menggunakan rumus pada subbab ini.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi penerapan pada dimmer pengendali fasa berbasis TRIAC dan DIAC; IGBT tidak dibahas karena menjadi cakupan Buku 19 rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum definisi kuadran pada subbab A, pemilihan $I_{GT}$ pada subbab B–D, dan pemicu RC-DIAC pada subbab E; kajian berikutnya dapat memperdalam perlindungan transien dan perancangan peredam sesuai ST AN3168.</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan hitung yang nyata ialah memakai sudut penyalaan yang sama tetapi mengabaikan ketidaksimetrian pemicuan antarkedua setengah siklus, serta menerapkan rumus beban resistif ideal pada beban induktif tanpa analisis tambahan.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Karakteristik Breakover dan Simetri DIAC sebagai Elemen Pemicu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan karakteristik arus–tegangan DIAC, tegangan breakover dan kesimetrian kedua polaritasnya, serta pemakaiannya untuk memicu TRIAC melalui jaringan RC. Pembahasan bergerak dari parameter perangkat menuju penentuan waktu pemicuan dan penerapan pada dimmer beban resistif.</p>

<details>
<summary><h3>A. Kurva Arus–Tegangan dan Mekanisme Breakover DIAC</h3></summary>
<p><strong>Brief:</strong> DIAC adalah sakelar semikonduktor dua terminal yang dapat menghantar setelah tegangan terminal mencapai nilai breakover pada salah satu polaritas. Setelah menyala, titik kerjanya berpindah ke kawasan konduksi dan DIAC akan padam ketika arus turun di bawah arus penahan.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi keadaan padam, breakover, konduksi, dan pemadaman DIAC dari kurva arus–tegangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah padam dan arus bocor sebelum breakover.</li>
<li>Tegangan breakover positif dan negatif serta perubahan keadaan saat ambang tercapai.</li>
<li>Kawasan resistansi diferensial negatif dan arus penahan setelah DIAC menyala.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_D$ adalah tegangan anode-ke-katode DIAC dalam volt (V), dengan polaritas ditentukan oleh arah pengukuran; $I_D$ adalah arus DIAC dalam ampere (A); $V_{BO+}$ dan $V_{BO-}$ adalah tegangan breakover untuk polaritas positif dan negatif dalam volt; $I_H$ adalah arus penahan dalam ampere. Nilai aktual bergantung pada tipe komponen dan kondisi pengujian. Sumber: Littelfuse, Thyristor Design Guide (bagian DIAC); Hart (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Breakover terjadi saat $V_D \geq V_{BO+}$ untuk polaritas positif atau saat $V_D \leq -V_{BO-}$ untuk polaritas negatif, dengan $V_{BO-}$ dinyatakan sebagai besar tegangan positif. Setelah menyala, DIAC tetap menghantar selama $|I_D| \geq I_H$; untuk menilai keadaan, tentukan polaritas dan besar $V_D$, bandingkan dengan ambang yang sesuai, lalu periksa apakah arus telah turun di bawah $I_H$. Pada kawasan resistansi diferensial negatif, kemiringan kurva memenuhi $dV_D/dI_D \lt 0$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: DIAC dengan $V_{BO+}=32$ V diberi tegangan positif 33 V. Karena $33\ \text{V} \gt 32\ \text{V}$, ambang positif terlampaui dan DIAC masuk ke keadaan konduksi, dengan asumsi rangkaian mampu menyediakan arus yang cukup. Latihan: untuk DIAC dengan $V_{BO-}=31$ V dan arus penahan $I_H=5$ mA, tentukan apakah tegangan $-30$ V memicu breakover dan apakah arus 4 mA mempertahankan konduksi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada karakteristik DIAC sebagai sakelar pemicu. Analisis tidak mencakup desain perangkat semikonduktor internal atau IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk membandingkan ambang kedua polaritas pada Subbab B; pemahaman breakover diterapkan pada pemicuan TRIAC melalui RC di Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan tegangan breakover dengan tegangan jatuh DIAC saat menghantar; mengabaikan arus penahan sehingga menganggap DIAC tetap menyala setelah arus turun.</p>
</details>

<details>
<summary><h3>B. Kesimetrian Polaritas dan Toleransi Tegangan Breakover</h3></summary>
<p><strong>Brief:</strong> Kesimetrian DIAC dinilai dengan membandingkan besar tegangan breakover pada polaritas positif dan negatif. Perbedaan kedua ambang dapat menghasilkan waktu pemicuan yang tidak sama pada setengah siklus positif dan negatif.</p>
<h4>Tujuan</h4>
<p>Menghitung ketidakseimbangan tegangan breakover dari data kedua polaritas dan menafsirkan dampaknya terhadap pemicuan TRIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan besar $V_{BO+}$ dan $V_{BO-}$.</li>
<li>Pengaruh variasi ambang terhadap simetri waktu pemicuan.</li>
<li>Pemisahan antara toleransi komponen dan perbedaan polaritas yang terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{BO+}$ dan $V_{BO-}$ adalah besar tegangan breakover positif dan negatif dalam volt (V). Indeks kesimetrian relatif, $S_V$, dinyatakan sebagai persentase terhadap nilai rata-rata kedua ambang. Nilai batas penerimaan harus diambil dari lembar data tipe DIAC yang digunakan. Sumber: Littelfuse, Thyristor Design Guide (parameter DIAC); STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $S_V = \frac{|V_{BO+}-V_{BO-}|}{(V_{BO+}+V_{BO-})/2}\times 100\%$. Ukur kedua ambang dengan kondisi pengujian yang sama, gunakan besar tegangan untuk polaritas negatif, lalu bandingkan hasilnya dengan spesifikasi pabrikan. Jangan menyamakan indeks ini dengan toleransi produksi tanpa memeriksa definisi pada lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $V_{BO+}=32$ V dan $V_{BO-}=30$ V, maka rata-ratanya 31 V dan $S_V=(2/31)\times100\%=200/31\%\approx6{,}45\%$. Latihan: hitung $S_V$ untuk $V_{BO+}=34$ V dan $V_{BO-}=32$ V, kemudian nyatakan apakah hasil memenuhi batas rancangan sebesar 5%.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas simetri ambang DIAC serta dampaknya pada pemicuan dua arah, bukan karakterisasi produksi atau metode pengujian laboratorium tersertifikasi. IGBT tidak dibahas; topik tersebut berada di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan makna tegangan breakover; hasil pengukuran kesimetrian menjadi salah satu masukan untuk analisis pemicuan RC pada Subbab C dan penilaian dimmer pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan nilai bertanda tanpa mengubah tegangan negatif menjadi besar positif; menyatakan DIAC simetris sempurna hanya karena nilai ambang berada dalam toleransi nominal.</p>
</details>

<details>
<summary><h3>C. DIAC sebagai Pemicu TRIAC Dua Arah</h3></summary>
<p><strong>Brief:</strong> DIAC yang dipasang pada jalur gerbang TRIAC menyediakan pemicuan ketika tegangan kapasitor mencapai ambang breakover. Sifat dua arah DIAC mendukung pemicuan pada kedua polaritas, sedangkan kesimetrian ambang ikut menentukan keseragaman pemicuan ant setengah siklus.</p>
<h4>Tujuan</h4>
<p>Menjelaskan urutan pengisian kapasitor, breakover DIAC, dan pemberian arus gerbang TRIAC pada kedua polaritas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengisian kapasitor melalui resistor setelah tegangan sumber melewati titik nol.</li>
<li>Pelepasan muatan kapasitor melalui DIAC ke terminal gerbang TRIAC.</li>
<li>Kebutuhan arus gerbang yang memadai dan arus pengunci TRIAC setelah pemicuan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_C$ adalah tegangan kapasitor dalam volt (V); $R$ adalah resistansi pengisi dalam ohm ($\Omega$); $C$ adalah kapasitansi dalam farad (F); $i_G$ adalah arus gerbang TRIAC dalam ampere (A); $I_L$ adalah arus pengunci TRIAC dalam ampere (A); $V_{GT}$ adalah tegangan pemicu gerbang dalam volt (V). DIAC memulai pelepasan muatan saat besar $v_C$ mencapai ambang breakover yang sesuai. Sumber: Hart (2011), Bab 4; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu pengisian adalah $\tau=RC$, dalam sekon (s). Untuk sumber sinusoidal, nilai $v_C$ ditentukan oleh persamaan rangkaian RC dan kondisi awal, bukan oleh rumus pengisian sumber DC. Prosedur analisis: tentukan polaritas setengah siklus, hitung atau ukur $v_C(t)$, cari waktu saat $|v_C|$ mencapai $V_{BO}$ terkait, lalu pastikan pulsa gerbang menghasilkan $i_G \geq I_{GT}$ dan arus utama TRIAC mencapai $I_L$ sebelum pulsa berakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $R=100\ \text{k}\Omega$ dan $C=100\ \text{nF}$, $\tau=RC=0{,}01$ s atau 10 ms. Nilai ini adalah konstanta waktu, bukan waktu pemicuan; waktu aktual harus diperoleh dari bentuk gelombang sumber dan ambang DIAC. Latihan: hitung $\tau$ untuk $R=47\ \text{k}\Omega$ dan $C=220\ \text{nF}$, lalu sebutkan dua parameter komponen yang perlu diperiksa sebelum memastikan TRIAC terpicu.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada pasangan DIAC–TRIAC dan syarat arus gerbang serta arus pengunci. Rangkaian penggerak berbasis IGBT tidak dibahas; materi tersebut berada di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Ambang dan simetri DIAC dari Subbab A dan B diterapkan pada jalur gerbang di sini; Subbab D menurunkan hubungan pengaturan RC dengan sudut penyalaan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tercapainya $V_{BO}$ otomatis menjamin TRIAC terkunci; mengabaikan polaritas arus gerbang dan nilai pemicu yang disyaratkan lembar data TRIAC.</p>
</details>

<details>
<summary><h3>D. Penentuan Sudut Penyalaan dengan Jaringan RC</h3></summary>
<p><strong>Brief:</strong> Jaringan RC mengatur waktu kapasitor mencapai tegangan breakover DIAC dalam setiap setengah siklus. Perubahan resistansi mengubah waktu tersebut dan dengan demikian mengubah sudut penyalaan TRIAC, tetapi hubungan tepatnya bergantung pada sumber, kondisi awal, serta karakteristik komponen.</p>
<h4>Tujuan</h4>
<p>Menentukan konstanta waktu jaringan RC dan menjelaskan prosedur memperoleh sudut penyalaan dari bentuk gelombang kapasitor.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh resistansi dan kapasitansi terhadap laju perubahan tegangan kapasitor.</li>
<li>Hubungan waktu pemicuan dengan sudut penyalaan pada sumber sinusoidal.</li>
<li>Pengaruh tegangan breakover dan variasi komponen terhadap rentang kendali.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\tau=RC$ adalah konstanta waktu dalam sekon (s); $t_f$ adalah waktu dari lintas nol sumber sampai pemicuan dalam sekon (s); $\alpha$ adalah sudut penyalaan dalam radian; $f$ adalah frekuensi sumber dalam hertz (Hz). Hubungannya ialah $\alpha=2\pi f t_f$ untuk waktu yang diukur dari lintas nol pada setengah siklus terkait. Sumber: Hart (2011), Bab 4; Rashid (2014), pembahasan pengendalian fasa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\tau=RC$, lalu tentukan $t_f$ dari solusi atau pengukuran rangkaian RC yang diberi sumber sinusoidal dengan kondisi awal yang sesuai, menggunakan syarat $|v_C(t_f)|=V_{BO}$. Setelah itu hitung $\alpha=2\pi f t_f$ dan ubah ke derajat dengan $\alpha_{\mathrm{deg}}=\alpha(180^\circ/\pi)$. Jangan memakai pendekatan pengisian eksponensial sumber DC untuk menetapkan sudut pemicuan sinusoidal tanpa justifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $f=50$ Hz, jika pengukuran menunjukkan $t_f=5$ ms setelah lintas nol, maka $\alpha=2\pi(50)(0{,}005)=\pi/2$ rad atau 90°. Latihan: pada frekuensi 60 Hz, ukur atau tentukan $t_f=4$ ms; hitung sudut penyalaan dalam radian dan derajat.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada kendali fasa RC dengan DIAC untuk TRIAC dan tidak merinci pemodelan transien parasitik tingkat lanjut. IGBT tidak dibahas; topik itu berada di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menjelaskan jalur pemicuan DIAC–TRIAC; metode sudut penyalaan di sini menjadi dasar untuk memperkirakan daya beban dimmer pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung sudut dari waktu yang tidak diukur sejak lintas nol; menggunakan konstanta waktu RC sebagai waktu pemicuan tanpa memeriksa ambang DIAC.</p>
</details>

<details>
<summary><h3>E. Penerapan Karakteristik DIAC pada Dimmer Beban Resistif</h3></summary>
<p><strong>Brief:</strong> Dimmer TRIAC mengatur daya rata-rata beban resistif dengan mengubah sudut penyalaan pada setiap setengah siklus. DIAC membantu menyediakan pulsa pemicu pada kedua polaritas, sementara perbedaan ambang dapat menyebabkan ketidaksamaan pemicuan dan bentuk gelombang keluaran.</p>
<h4>Tujuan</h4>
<p>Menghitung daya relatif beban resistif dari sudut penyalaan ideal dan mengaitkannya dengan simetri pemicuan DIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penghantaran TRIAC dari sudut penyalaan sampai akhir setiap setengah siklus.</li>
<li>Hubungan sudut penyalaan dengan daya rata-rata pada beban resistif.</li>
<li>Pengaruh ketidaksimetrian pemicuan terhadap gelombang dan kandungan harmonik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P$ adalah daya rata-rata beban dalam watt (W); $P_{\mathrm{penuh}}$ adalah daya pada penyalaan penuh dalam watt; $\alpha$ adalah sudut penyalaan dalam radian; $R_L$ adalah resistansi beban dalam ohm ($\Omega$). Rumus daya berikut mengasumsikan sumber sinusoidal ideal, beban resistif, dan sudut penyalaan yang sama pada kedua setengah siklus. Sumber: Hart (2011), Bab 4; IEC 61000-3-2 (2018), batas emisi arus harmonik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk $0\leq\alpha\leq\pi$, rasio daya ideal ialah $\frac{P}{P_{\mathrm{penuh}}}=\frac{\pi-\alpha+\frac{1}{2}\sin(2\alpha)}{\pi}$. Tentukan $\alpha$ dari waktu pemicuan, masukkan ke persamaan, lalu kalikan rasio dengan $P_{\mathrm{penuh}}=V_{\mathrm{rms}}^2/R_L$. Untuk pemicuan tidak simetris, hitung kontribusi kedua setengah siklus secara terpisah; persamaan simetris tersebut tidak langsung berlaku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $\alpha=\pi/2$, $\sin(2\alpha)=\sin(\pi)=0$, sehingga $P/P_{\mathrm{penuh}}=(\pi-\pi/2)/\pi=1/2$ tepat. Latihan: beban resistif 100 $\Omega$ diberi sumber 100 V rms dan sudut penyalaan $\pi/2$; hitung daya penuh serta daya ideal yang dikendalikan.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan dibatasi pada dimmer TRIAC dengan beban resistif dan pengaruh karakteristik DIAC. Pembahasan tidak mencakup rancangan dimmer beban motor, sertifikasi EMC lengkap, atau IGBT; IGBT dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menjelaskan akibat ketidaksamaan ambang DIAC, sedangkan Subbab D menyediakan cara memperoleh sudut penyalaan; bab berikutnya dapat menggunakan hasil ini untuk analisis rangkaian kontrol fasa yang lebih luas.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan persamaan beban resistif untuk beban induktif; menganggap daya keluaran berubah linier terhadap posisi kendali atau sudut penyalaan.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Jaringan RC Phase-Shifter dan Perhitungan Sudut Tembak (Firing Angle)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan jaringan RC, tegangan ambang DIAC, dan sudut tembak pada rangkaian pemicu TRIAC untuk pengaturan daya beban. Perhitungan menggunakan model ideal sebagai pendekatan awal; nilai komponen dan kinerja aktual perlu diperiksa terhadap karakteristik komponen, kondisi beban, serta batas harmonisa yang berlaku.</p>

<details>
<summary><h3>A. Model Jaringan RC dan Pengisian Kapasitor</h3></summary>
<p><strong>Brief:</strong> Menetapkan model matematis pengisian kapasitor pada jaringan RC yang menerima tegangan sinusoidal, sebagai dasar untuk menghitung waktu pemicuan.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan kapasitor sebagai fungsi sudut listrik dengan asumsi sumber sinusoidal dan kondisi awal kapasitor nol.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan antara tegangan sumber, resistor, dan kapasitor pada jaringan seri RC.</li>
<li>Pengaruh konstanta waktu RC terhadap laju pengisian kapasitor.</li>
<li>Perbedaan model RC ideal dan rangkaian pemicu praktis yang memuat DIAC serta TRIAC.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s(t)=V_m\sin(\omega t)$ adalah tegangan sumber dalam volt; $V_m$ adalah amplitudo puncak dalam volt; $R$ adalah resistansi dalam ohm; $C$ adalah kapasitansi dalam farad; $\tau=RC$ adalah konstanta waktu dalam sekon; $\omega=2\pi f$ adalah frekuensi sudut dalam radian per sekon; $x=\omega t$ adalah sudut listrik dalam radian. Model berlaku untuk sumber sinusoidal ideal yang mulai dari lintasan nol dan kapasitor dengan tegangan awal nol. Sumber: Hart (2011), Bab 4; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dari persamaan $RC\,dv_C/dt+v_C=v_s(t)$, solusi untuk kondisi awal $v_C(0)=0$ adalah $v_C(x)=\frac{V_m}{1+(\omega RC)^2}\left[\sin x-\omega RC\cos x+\omega RC\,e^{-x/(\omega RC)}\right]$. Untuk menghitung tegangan pada sudut tertentu, tentukan $f$, hitung $\omega=2\pi f$, hitung $q=\omega RC$, lalu substitusikan $x$ dan $q$ ke persamaan. Persamaan ini memodelkan pengisian sebelum sakelar pemicu menghantarkan; setelah DIAC atau TRIAC menghantar, kondisi rangkaian berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_m=100\ \mathrm{V}$, $f=50\ \mathrm{Hz}$, $R=10\ \mathrm{k\Omega}$, dan $C=1{,}00\ \mathrm{\mu F}$, diperoleh $RC=0{,}0100\ \mathrm{s}$ dan $q=2\pi(50)(0{,}0100)=\pi$. Pada $x=\pi/2$, persamaan memberi $v_C/V_m=[1+\pi e^{-1/2}]/(1+\pi^2)$, sehingga $v_C\approx26{,}8\ \mathrm{V}$. Latihan: hitung $v_C$ pada $x=\pi$ untuk nilai komponen yang sama dan nyatakan hasil dalam volt.</p>
<h4>Batas Cakupan</h4>
<p>Model dibatasi pada pengisian RC ideal sebelum pemicuan dan tidak menggambarkan seluruh jaringan pemicu, arus gerbang, atau pengaruh toleransi komponen. Bab ini membahas SCR, TRIAC, dan DIAC; IGBT tidak dibahas karena termasuk Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan model untuk perhitungan sudut pada Subbab B dan penentuan ambang pemicuan DIAC pada Subbab C; pembahasan mengandaikan pengenalan dasar pemicu SCR dan arus pengunci dari bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus fasor keadaan tunak untuk menggantikan solusi transien ketika kapasitor mulai dari tegangan nol. Kesalahan lain ialah mengabaikan kondisi awal kapasitor, sehingga sudut dan tegangan hitung tidak mewakili awal setengah siklus.</p>
</details>

<details>
<summary><h3>B. Hubungan Konstanta Waktu RC dengan Sudut Tembak</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bahwa sudut tembak diperoleh dari kondisi ambang tegangan, bukan dari konstanta waktu RC saja.</p>
<h4>Tujuan</h4>
<p>Menentukan sudut pertama ketika tegangan kapasitor mencapai tegangan ambang yang ditetapkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan ambang untuk menemukan sudut tembak.</li>
<li>Pengaruh perubahan nilai $R$, $C$, frekuensi, dan amplitudo sumber.</li>
<li>Perbedaan sudut dalam radian, sudut dalam derajat, dan waktu tunda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut tembak dalam radian atau derajat; $V_T$ adalah ambang tegangan pemicu dalam volt, yang pada model pemicu DIAC ideal didekati dengan tegangan breakover; $t_\alpha$ adalah waktu tunda dari lintasan nol dalam sekon. Hubungan sudut dan waktu ialah $\alpha=\omega t_\alpha$. Sumber: Hart (2011), Bab 4; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sudut tembak memenuhi $v_C(\alpha)=V_T$. Substitusikan solusi Subbab A dan selesaikan persamaan tersebut untuk akar pertama pada rentang $0\lt\alpha\lt\pi$. Persamaan umumnya tidak memiliki penyelesaian aljabar sederhana; gunakan pencarian numerik dengan mempertahankan parameter fisik yang sama. Setelah mendapat $\alpha$ dalam radian, konversikan dengan $\alpha_{\mathrm{deg}}=\alpha(180/\pi)$ dan hitung $t_\alpha=\alpha/\omega$. Bila tegangan kapasitor tidak mencapai ambang selama setengah siklus, pemicuan tidak terjadi pada setengah siklus tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh numerik terverifikasi: ambil $V_m=100\ \mathrm{V}$, $f=50\ \mathrm{Hz}$, dan $RC=1/(\omega)$, sehingga $\omega RC=1$. Pada $\alpha=\pi/2$, persamaan Subbab A menghasilkan $v_C/V_m=(1+e^{-\pi/2})/2$. Jika ambang ideal ditetapkan $V_T=100(1+e^{-\pi/2})/2\ \mathrm{V}$, persamaan ambang tepat terpenuhi pada $\alpha=90^\circ$ atau $t_\alpha=1/(4f)=5{,}00\ \mathrm{ms}$. Nilai ambang ini dipilih untuk menguji model, bukan sebagai spesifikasi DIAC tertentu. Latihan: untuk jaringan yang sama, tentukan sudut tembak jika ambang diubah menjadi $0{,}50V_m$ dengan pencarian numerik.</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai ambang ideal dan tidak menyatakan toleransi atau nilai katalog DIAC. Pembahasan tetap pada pemicuan SCR, TRIAC, dan DIAC; IGBT tidak dibahas karena termasuk Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberikan persamaan tegangan kapasitor yang diperlukan di sini; hasil sudut tembak digunakan untuk menjelaskan proses pemicuan DIAC pada Subbab C dan daya beban pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $\alpha=\tan^{-1}(\omega RC)$ sebagai rumus universal sudut tembak; hubungan tersebut tidak mewakili ambang transien DIAC pada jaringan ini. Kesalahan lain ialah mencampur satuan derajat dan radian dalam perhitungan eksponensial.</p>
</details>

<details>
<summary><h3>C. Pemicu DIAC dan Penghantaran TRIAC Bidireksional</h3></summary>
<p><strong>Brief:</strong> Menghubungkan tegangan ambang jaringan RC dengan pulsa gerbang dan perilaku TRIAC pada kedua polaritas tegangan sumber.</p>
<h4>Tujuan</h4>
<p>Menjelaskan urutan pemicuan DIAC–TRIAC serta syarat agar TRIAC tetap menghantar setelah pulsa gerbang berakhir.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengisian kapasitor hingga mencapai tegangan breakover DIAC.</li>
<li>Pelepasan muatan kapasitor melalui DIAC dan terminal gerbang TRIAC.</li>
<li>Arus pengunci, arus penahan, dan pergantian polaritas pada setiap setengah siklus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{BO+}$ dan $V_{BO-}$ adalah tegangan breakover DIAC untuk polaritas positif dan negatif, dalam volt; $I_G$ adalah arus gerbang TRIAC, dalam ampere; $I_L$ adalah arus pengunci, dalam ampere; $I_H$ adalah arus penahan, dalam ampere. Nilai dan toleransi parameter harus dirujuk pada lembar data komponen yang dipilih. Sumber: Littelfuse, Thyristor Design Guide; STMicroelectronics, Application Note AN440: Characteristics of SCRs and TRIACs.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pendekatan ideal, pemicuan dimulai ketika $|v_C(\alpha)|\geq |V_{BO}|$ dan arus pulsa gerbang memenuhi kebutuhan pemicu TRIAC. Setelah menghantar, arus beban harus mencapai $I_L$ agar TRIAC tetap aktif sesudah pulsa gerbang berlalu; selama penghantaran, arus harus berada di atas $I_H$. Pada beban arus bolak-balik, arus turun melewati daerah penahan di sekitar lintasan nol, TRIAC padam, lalu kapasitor mengisi kembali pada setengah siklus berikutnya dengan polaritas berlawanan. Verifikasi desain memerlukan pemeriksaan kedua polaritas, arus gerbang, batas arus dan tegangan, serta karakteristik komponen aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika lembar data TRIAC menetapkan arus pengunci maksimum $I_L=40\ \mathrm{mA}$ pada kondisi uji tertentu dan rancangan menghasilkan arus beban setelah pemicuan sebesar $25\ \mathrm{mA}$, kondisi penguncian tidak terpenuhi karena $25\ \mathrm{mA}\lt40\ \mathrm{mA}$. Besaran tersebut merupakan ilustrasi pemeriksaan terhadap spesifikasi, bukan nilai universal untuk TRIAC. Latihan: bandingkan arus beban awal $60\ \mathrm{mA}$ dengan nilai $I_L=40\ \mathrm{mA}$ tersebut dan nyatakan apakah syarat arus pengunci terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup DIAC sebagai pemicu TRIAC dan prinsip arus pengunci yang juga digunakan pada SCR; tidak mencakup pemilihan komponen dari satu nomor bagian tertentu tanpa lembar data. IGBT tidak dibahas karena termasuk Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menentukan waktu ambang yang memulai pulsa pemicu; subbab ini menerangkan perubahan keadaan sakelar yang mendasari perhitungan tegangan dan daya beban pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tercapainya tegangan breakover DIAC menjamin TRIAC akan menghantar stabil tanpa memeriksa arus gerbang dan arus pengunci. Kesalahan lain ialah menghitung pemicuan hanya untuk satu polaritas, padahal TRIAC dan jaringan pemicunya bekerja pada kedua setengah siklus.</p>
</details>

<details>
<summary><h3>D. Perhitungan Tegangan dan Daya Beban pada Pengaturan Fasa</h3></summary>
<p><strong>Brief:</strong> Menghitung besaran keluaran untuk beban resistif ketika TRIAC mulai menghantar pada sudut tembak tertentu.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan efektif dan daya beban resistif berdasarkan sudut tembak dalam satu siklus sumber sinusoidal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk gelombang keluaran terpotong pada setiap setengah siklus.</li>
<li>Hubungan sudut tembak dengan tegangan efektif beban.</li>
<li>Perbedaan pengaturan daya beban resistif dengan beban yang bersifat induktif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_m$ adalah amplitudo puncak sumber dalam volt; $V_{\mathrm{rms}}$ adalah tegangan efektif beban dalam volt; $R_L$ adalah resistansi beban dalam ohm; $P$ adalah daya rata-rata pada beban resistif dalam watt; $\alpha$ adalah sudut tembak dalam radian pada rentang $0\leq\alpha\leq\pi$. Sumber: Hart (2011), Bab 4; Rashid (2014), Power Electronics: Devices, Circuits, and Applications.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal dan beban resistif yang simetris, TRIAC menghantar dari $\alpha$ hingga $\pi$ pada tiap setengah siklus. Tegangan efektif memenuhi $V_{\mathrm{rms}}^2=\frac{V_m^2}{\pi}\left[\frac{\pi-\alpha}{2}+\frac{\sin(2\alpha)}{4}\right]$, atau $V_{\mathrm{rms}}=V_m\sqrt{\frac{1}{\pi}\left[\frac{\pi-\alpha}{2}+\frac{\sin(2\alpha)}{4}\right]}$. Daya beban ialah $P=V_{\mathrm{rms}}^2/R_L$. Prosedur: hitung $\alpha$ dari Subbab B, gunakan radian dalam fungsi sinus, lalu hitung tegangan efektif dan daya. Hasil ini mengasumsikan beban resistif dan pemicuan simetris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terverifikasi: untuk $V_m=170\ \mathrm{V}$, $\alpha=\pi/2$, dan $R_L=100\ \Omega$, diperoleh $V_{\mathrm{rms}}^2=170^2/4=7225\ \mathrm{V^2}$, sehingga $V_{\mathrm{rms}}=85{,}0\ \mathrm{V}$ dan $P=7225/100=72{,}25\ \mathrm{W}$. Latihan: hitung $V_{\mathrm{rms}}$ dan $P$ untuk sumber dengan $V_m=170\ \mathrm{V}$, beban $R_L=100\ \Omega$, dan sudut tembak $\alpha=\pi/3$.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk beban resistif ideal dengan sudut tembak simetris; beban induktif dapat mengubah hubungan arus, tegangan, dan saat komutasi. Analisis ini tidak membahas kendali berbasis sakelar lain; IGBT tidak dibahas karena termasuk Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menjelaskan kapan TRIAC menghantar; subbab ini menerjemahkan sudut tersebut menjadi besaran keluaran. Subbab E menggunakan hasil ini untuk menilai batas rancangan dimmer.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tegangan efektif sumber penuh sebagai tegangan efektif beban meskipun penghantaran baru dimulai pada $\alpha\gt0$. Kesalahan lain ialah memasukkan derajat langsung ke fungsi sinus dalam rumus yang mensyaratkan radian.</p>
</details>

<details>
<summary><h3>E. Penyetelan Dimmer, Batas Rancangan, dan Pemeriksaan</h3></summary>
<p><strong>Brief:</strong> Menyusun langkah pemeriksaan untuk dimmer berbasis RC–DIAC–TRIAC dan mengidentifikasi batas penggunaan model perhitungan.</p>
<h4>Tujuan</h4>
<p>Mengevaluasi rentang kendali sudut tembak dan memeriksa persyaratan komponen serta keluaran sebelum menetapkan nilai jaringan RC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengaruh variasi resistor terhadap sudut tembak dan daya beban.</li>
<li>Pemeriksaan rating tegangan, arus, arus gerbang, dan kemampuan penguncian.</li>
<li>Perhatian terhadap harmonisa, interferensi, dan keselamatan rangkaian yang terhubung ke jaringan listrik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\min}$ dan $R_{\max}$ adalah batas resistansi penyetelan dalam ohm; $C$ adalah kapasitor pemicu dalam farad; $V_{\mathrm{line,rms}}$ adalah tegangan efektif saluran dalam volt; $I_{\mathrm{rms}}$ adalah arus efektif beban dalam ampere. IEC 61000-3-2 menetapkan batas emisi arus harmonisa untuk kategori peralatan yang tercakup di dalamnya; penerapannya bergantung pada klasifikasi dan kondisi uji peralatan. Sumber: Littelfuse, Thyristor Design Guide; STMicroelectronics, Application Note AN3168: RC snubber circuit design for TRIACs; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap pasangan batas penyetelan, hitung $q=\omega RC$, cari akar pertama persamaan $v_C(\alpha)=V_{BO}$ untuk masing-masing polaritas, lalu hitung daya beban menggunakan persamaan Subbab D jika beban resistif. Periksa bahwa rentang $\alpha$ yang diperoleh memenuhi rentang kendali yang diminta dan bahwa arus beban setelah pemicuan mencapai arus pengunci. Selanjutnya verifikasi rating tegangan dan arus, disipasi daya, pemanasan, jarak isolasi, serta kebutuhan peredam lonjakan berdasarkan kondisi rangkaian dan lembar data. Kapasitor yang terhubung ke jaringan harus memiliki kelas keselamatan dan rating yang sesuai; pengujian rangkaian jaringan listrik memerlukan prosedur keselamatan yang layak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk beban resistif $R_L=100\ \Omega$ dan sudut tembak ideal $\alpha=\pi/2$, hasil Subbab D ialah $V_{\mathrm{rms}}=85{,}0\ \mathrm{V}$ dan $P=72{,}25\ \mathrm{W}$ saat $V_m=170\ \mathrm{V}$. Nilai ini hanya menghitung keluaran ideal; pemeriksaan desain tetap harus mencakup rating TRIAC, arus pengunci, batas termal, dan persyaratan emisi yang sesuai. Latihan: susun urutan pemeriksaan untuk dimmer dengan rentang sudut yang ditentukan, mulai dari persamaan ambang RC hingga verifikasi rating komponen, tanpa mengasumsikan nomor bagian tertentu.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membatasi rancangan pada kontrol fasa RC dengan DIAC untuk SCR atau TRIAC dan aplikasi dimmer; tidak memberikan sertifikasi kepatuhan atau pengganti lembar data serta pengujian keselamatan. IGBT tidak dibahas karena termasuk Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab A dan B menyediakan model serta sudut tembak, Subbab C menjelaskan penyalaan sakelar, dan Subbab D menghitung keluaran dimmer; subbab ini menyatukan langkah tersebut sebagai pemeriksaan rancangan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap perubahan resistor selalu menghasilkan perubahan sudut yang linear, padahal hubungan ambang bersifat transien dan dipengaruhi frekuensi serta tegangan sumber. Kesalahan lain ialah memilih komponen hanya berdasarkan nilai nominal tanpa memeriksa rating, toleransi, arus pengunci, dan kondisi termal.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Kombinasi RC dan DIAC untuk Pemicuan Stabil serta Penanganan Histeresis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara jaringan RC dan DIAC membentuk pemicu TRIAC yang lebih konsisten, termasuk pengaruh ambang picu, arus pengunci, dan perbedaan kondisi hidup-padam. Nilai komponen dan ambang yang dipakai dalam contoh bersifat ilustratif; rancangan nyata harus diperiksa terhadap lembar data komponen, beban, dan ketentuan keselamatan.</p>

<details>
<summary><h3>A. Urutan Kerja Jaringan RC–DIAC–TRIAC</h3></summary>
<p><strong>Brief:</strong> Urutan pengisian kapasitor, konduksi DIAC, dan pemberian arus gerbang menentukan sudut picu TRIAC pada setiap setengah gelombang.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi empat tahap pemicuan RC–DIAC–TRIAC dan menyatakan kondisi tegangan kapasitor yang memulai konduksi DIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi melalui resistor dari tegangan sumber yang berubah terhadap waktu.</li>
<li>DIAC mulai menghantar ketika besar tegangan kapasitor mencapai tegangan picu maju atau mundurnya.</li>
<li>Arus pelepasan kapasitor mengalir ke gerbang TRIAC; penghantaran TRIAC berlanjut setelah arus gerbang berhenti jika arus utama memenuhi syarat penguncian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$v_s$ adalah tegangan sumber dalam volt (V), $v_C$ tegangan kapasitor dalam volt (V), $R$ resistansi pengisi dalam ohm ($\Omega$), $C$ kapasitansi dalam farad (F), $\omega$ frekuensi sudut dalam radian per detik (rad/s), dan $V_{BO}$ tegangan picu DIAC dalam volt (V). Sumber: Rashid (2014), Bab 10; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model ideal sumber sinusoidal $v_s(t)=V_m\sin(\omega t)$, kapasitor mula-mula tidak bermuatan, dan jaringan terdiri atas satu $R$ seri dengan $C$, tegangan kapasitor sebelum DIAC menghantar ialah $v_C(t)=\frac{V_m}{1+(\omega RC)^2}\left[\sin(\omega t)-\omega RC\cos(\omega t)+\omega RC e^{-t/(RC)}\right]$. Langkah hitung: tentukan $R$, $C$, dan frekuensi; hitung $\omega=2\pi f$; evaluasi $v_C$ terhadap waktu; lalu cari saat pertama ketika $|v_C|\geq V_{BO}$. Model ini mengabaikan jatuh tegangan DIAC dan TRIAC serta pengaruh beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_m=100$ V, $f=50$ Hz, dan $RC=1/\omega$, pada $\omega t=\pi/2$ diperoleh $v_C=50(1+e^{-\pi/2})$ V, atau sekitar $60{,}397$ V. Jadi, ambang $V_{BO}=60{,}397$ V tercapai tepat pada fase tersebut dalam model ideal. Latihan: hitung $v_C$ pada $\omega t=\pi/2$ jika $RC=2/\omega$, dengan parameter sumber yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Uraian mencakup pemicuan SCR/TRIAC, DIAC, dan kendali fasa RC; tidak mencakup rancangan sakelar semikonduktor lain. IGBT dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan pemicuan SCR dan syarat arus pengunci yang telah dipelajari sebelumnya dengan pembahasan ambang DIAC pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan kapasitor selalu sama dengan tegangan sumber mengabaikan dinamika pengisian RC. Menggunakan ambang DIAC tanpa memeriksa toleransi dan karakteristik komponen dapat menghasilkan sudut picu yang meleset.</p>
</details>

<details>
<summary><h3>B. Ambang DIAC dan Simetri Pemicuan Dua Arah</h3></summary>
<p><strong>Brief:</strong> Karakteristik DIAC pada kedua polaritas menentukan kapan arus gerbang TRIAC muncul pada setiap setengah gelombang.</p>
<h4>Tujuan</h4>
<p>Membandingkan tegangan picu DIAC pada dua polaritas dan menghitung ketidakseimbangan relatifnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>DIAC menghantar setelah tegangan terminal mencapai ambang picu pada polaritas terkait.</li>
<li>TRIAC dapat dipicu pada kedua polaritas, tetapi arus gerbang dan sensitivitas pemicuan dapat berbeda menurut kuadran.</li>
<li>Ketidakcocokan ambang positif dan negatif dapat menimbulkan perbedaan sudut picu ant setengah gelombang.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{BO+}$ dan $V_{BO-}$ adalah besar tegangan picu DIAC pada polaritas positif dan negatif, dalam volt (V); $\Delta V_{BO}=|V_{BO+}-V_{BO-}|$ dalam volt (V); dan $\epsilon$ adalah ketidakseimbangan relatif tanpa satuan. Sumber: Littelfuse, <em>Thyristor Design Guide</em>; STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\Delta V_{BO}=|V_{BO+}-V_{BO-}|$, lalu hitung $\epsilon=\frac{\Delta V_{BO}}{(V_{BO+}+V_{BO-})/2}\times100\%$. Baca kedua ambang pada lembar data dengan kondisi uji yang sama; jangan menyimpulkan simetri hanya dari nilai nominal satu polaritas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk nilai ilustratif $V_{BO+}=32$ V dan $V_{BO-}=34$ V, diperoleh $\Delta V_{BO}=2$ V dan $\epsilon=\frac{2}{33}\times100\%=6{,}0606\%$. Latihan: ulangi perhitungan jika ambangnya 30 V dan 31,5 V, lalu tentukan polaritas dengan ambang lebih tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada DIAC sebagai pemicu TRIAC bidireksional serta implikasi simetri pemicuan; tidak membahas pengendali digital atau topologi konverter lain. IGBT dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai urutan kerja RC–DIAC pada Subbab A dan menjadi dasar analisis toleransi serta histeresis pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kesamaan tegangan picu menjamin sudut picu identik mengabaikan toleransi jaringan RC dan karakteristik gerbang TRIAC. Mencampur tegangan picu DIAC dengan tegangan jatuh saat menghantar menghasilkan analisis yang keliru.</p>
</details>

<details>
<summary><h3>C. Histeresis, Arus Pengunci, dan Arus Penahan</h3></summary>
<p><strong>Brief:</strong> Peralihan DIAC dan TRIAC melibatkan keadaan picu serta keadaan bertahan yang ditentukan oleh arus, bukan semata-mata tegangan kapasitor.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah arus utama setelah pemicuan melampaui arus pengunci TRIAC dan membedakannya dari arus penahan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus pengunci adalah arus minimum yang harus dicapai setelah pemicuan agar TRIAC tetap menghantar ketika arus gerbang dilepas.</li>
<li>Arus penahan adalah arus minimum yang mempertahankan penghantaran setelah TRIAC telah terkunci; nilainya dapat berbeda dari arus pengunci.</li>
<li>Histeresis merujuk pada perbedaan kondisi transisi hidup dan padam; karakteristik DIAC juga menunjukkan peralihan dari tegangan picu ke keadaan hantar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus pengunci dalam ampere (A), $I_H$ arus penahan dalam ampere (A), dan $I_T$ arus utama TRIAC dalam ampere (A). Sumber: STMicroelectronics, Application Note AN440; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat penguncian setelah pulsa gerbang ialah $|I_T|\gt I_L$; syarat bertahan pada keadaan yang telah terkunci ialah $|I_T|\gt I_H$. Bandingkan arus beban sesaat pada akhir pulsa gerbang dengan $I_L$, kemudian periksa apakah arus turun di bawah $I_H$ sebelum setengah gelombang berakhir. Gunakan nilai lembar data untuk kondisi suhu dan kuadran yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk TRIAC dengan nilai ilustratif $I_L=40$ mA dan $I_H=25$ mA, arus $I_T=50$ mA setelah pulsa gerbang memenuhi syarat penguncian karena $50\gt40$ mA. Jika arus kemudian turun menjadi 20 mA, maka $20\lt25$ mA dan TRIAC berhenti menghantar. Latihan: tentukan status penguncian untuk $I_T=35$ mA ketika pulsa gerbang berakhir.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi histeresis pada transisi DIAC dan syarat arus TRIAC; tidak membahas kendali umpan balik atau perilaku perangkat semikonduktor lain. IGBT dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjelaskan syarat yang mengikuti pelepasan DIAC pada Subbab B dan mendasari pemilihan komponen serta penanganan variasi pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $I_L$ dengan $I_H$ dapat membuat rancangan gagal terkunci atau salah memperkirakan saat padam. Menganggap pulsa gerbang saja menjamin penghantaran berkelanjutan mengabaikan arus beban.</p>
</details>

<details>
<summary><h3>D. Penyetelan RC untuk Pemicuan Stabil</h3></summary>
<p><strong>Brief:</strong> Pemilihan nilai RC, toleransi komponen, dan arus pulsa gerbang memengaruhi sebaran sudut picu serta keandalan penguncian TRIAC.</p>
<h4>Tujuan</h4>
<p>Menghitung konstanta waktu jaringan RC dan menilai apakah variasi toleransi dapat mengubah waktu pengisian secara berarti.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstanta waktu menentukan laju perubahan tegangan kapasitor dan rentang sudut picu yang tersedia.</li>
<li>Toleransi resistor, kapasitor, dan tegangan picu DIAC menyebarkan waktu tercapainya ambang.</li>
<li>Pulsa pelepasan kapasitor perlu menyediakan arus gerbang yang memadai tanpa melampaui batas komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\tau=RC$ adalah konstanta waktu dalam sekon (s); $\delta_R$ dan $\delta_C$ adalah toleransi relatif resistor dan kapasitor tanpa satuan; dan $\delta_\tau$ adalah toleransi relatif konstanta waktu. Sumber: Rashid (2014), Bab 10; Hart (2011); Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\tau=RC$. Untuk toleransi kecil dan batas terburuk, gunakan $\tau_{\min}=R_{\min}C_{\min}$ serta $\tau_{\max}=R_{\max}C_{\max}$; pada pendekatan perubahan relatif kecil, $\delta_\tau\approx\delta_R+\delta_C$. Setelah itu, periksa tegangan picu DIAC, arus pulsa gerbang, arus pengunci, dan disipasi komponen berdasarkan lembar data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $R=100$ k$\Omega$ dan $C=100$ nF, $\tau=(100\,000)(100\times10^{-9})=0{,}010$ s, atau 10 ms. Jika toleransi masing-masing $\pm5\%$ dan $\pm10\%$, maka $\tau_{\min}=90$ k$\Omega\times90$ nF = 8,1 ms dan $\tau_{\max}=110$ k$\Omega\times110$ nF = 12,1 ms. Latihan: hitung rentang $\tau$ untuk $R=47$ k$\Omega$ $\pm5\%$ dan $C=220$ nF $\pm10\%$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup penyetelan pemicu RC–DIAC untuk SCR/TRIAC dan aplikasi kendali fasa; tidak merancang catu daya terisolasi atau pengendali semikonduktor lain. IGBT dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan syarat arus pada Subbab C dan menyiapkan pemeriksaan perilaku rangkaian dimmer pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan toleransi nominal saja tanpa menghitung kombinasi batas bawah dan atas meremehkan rentang waktu picu. Memilih RC hanya dari sudut picu tanpa memeriksa arus gerbang dan arus pengunci dapat menyebabkan pemicuan tidak stabil.</p>
</details>

<details>
<summary><h3>E. Diagnostik Histeresis pada Dimmer Kendali Fasa</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan bentuk gelombang dan arus membantu membedakan variasi sudut picu dari kegagalan TRIAC mengunci atau padam.</p>
<h4>Tujuan</h4>
<p>Menyusun tiga pemeriksaan terukur untuk mendiagnosis ketidakseimbangan pemicuan dan penghantaran terputus pada dimmer RC–DIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bandingkan waktu picu pada setengah gelombang positif dan negatif.</li>
<li>Periksa apakah arus utama melampaui arus pengunci setelah pulsa gerbang.</li>
<li>Nilai pengaruh beban terhadap arus penahan dan distorsi arus masukan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha_+$ dan $\alpha_-$ adalah sudut picu pada setengah gelombang positif dan negatif, dalam radian; $\Delta\alpha=|\alpha_+-\alpha_-|$ dalam radian; dan $f$ adalah frekuensi sumber dalam hertz (Hz). Sumber: Rashid (2014), Bab 10; Littelfuse, <em>Thyristor Design Guide</em>; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur waktu picu $t_+$ dan $t_-$ dari titik lintas nol tegangan, lalu hitung $\alpha_\pm=2\pi f t_\pm$ dan $\Delta\alpha=|\alpha_+-\alpha_-|$. Periksa tegangan kapasitor, pulsa gerbang, dan arus beban secara serentak; bandingkan arus setelah pemicuan dengan $I_L$ serta arus saat penghantaran dengan $I_H$. Untuk penilaian emisi harmonik, gunakan metode dan batas yang berlaku pada IEC 61000-3-2, sesuai kategori peralatan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada $f=50$ Hz, misalkan $t_+=5{,}00$ ms dan $t_-=5{,}20$ ms. Maka $\alpha_+=2\pi(50)(0{,}00500)=\pi/2$ rad, $\alpha_-=2\pi(50)(0{,}00520)=0{,}52\pi$ rad, dan $\Delta\alpha=0{,}02\pi$ rad atau 3,6°. Latihan: hitung $\Delta\alpha$ jika kedua waktu picu adalah 4,80 ms dan 5,10 ms pada frekuensi 50 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas diagnostik dimmer kendali fasa berbasis RC, DIAC, dan TRIAC serta rujukan emisi harmonik; tidak menetapkan kepatuhan tanpa pengujian peralatan. IGBT dibahas di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan model pemicuan pada Subbab A, simetri DIAC pada Subbab B, syarat arus pada Subbab C, dan penyetelan komponen pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mendiagnosis ketidakseimbangan hanya dari terang lampu tanpa mengukur gelombang dapat melewatkan kegagalan pemicuan satu polaritas. Menganggap sudut picu simetris menjamin emisi harmonik memenuhi batas mengabaikan bentuk arus dan kategori peralatan.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Pengendali Tegangan AC (AC Voltage Controller) Satu Fasa Beban R dan RL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengaturan nilai efektif tegangan AC satu fasa dengan mengubah sudut penyalaan sakelar thyristor pada beban resistif dan resistif-induktif. Pembahasan mencakup bentuk gelombang, hubungan sudut penyalaan dengan tegangan keluaran, pemicuan RC-DIAC, serta pertimbangan penerapan dan keselamatan.</p>

<details>
<summary><h3>A. Struktur dan Prinsip Kerja Pengendali Tegangan AC Satu Fasa</h3></summary>
<p><strong>Brief:</strong> Pengendali tegangan AC mengatur tegangan efektif beban tanpa mengubah frekuensi sumber, dengan menyambung dan memutus bagian tertentu dari setiap setengah siklus.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi konfigurasi sakelar dan menjelaskan urutan konduksi selama satu siklus sumber AC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pasangan SCR antiparalel dan TRIAC sebagai sakelar dua arah.</li>
<li>Pengaturan sudut penyalaan pada setengah siklus positif dan negatif.</li>
<li>Perbedaan tegangan sumber, tegangan beban, dan arus beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengendali tegangan AC satu fasa mengatur nilai efektif tegangan beban dengan sakelar thyristor yang dipicu pada sudut $\alpha$, dalam radian atau derajat listrik. $v_s$ adalah tegangan sesaat sumber dalam volt, $V_s$ adalah tegangan efektif sumber dalam volt, dan $f$ adalah frekuensi sumber dalam hertz. Untuk beban R, SCR atau TRIAC yang dipicu pada $\alpha$ menghantar hingga akhir setengah siklus; pada setengah siklus berikutnya, perangkat dipicu dengan polaritas yang sesuai. Sumber: Rashid (2014), Bab 11; Hart (2011), Bab 4; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal, $v_s(t)=V_m\sin(\omega t)$, dengan $V_m=\sqrt{2}V_s$ dan $\omega=2\pi f$. Prosedur analisis: tentukan polaritas setengah siklus, tentukan waktu penyalaan $t_\alpha=\alpha/\omega$, lalu identifikasi interval konduksi berdasarkan jenis beban. Pada pasangan SCR antiparalel, masing-masing SCR menghantar pada setengah siklusnya; TRIAC dapat menghantar pada kedua polaritas setelah dipicu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sumber $V_s=230\ \mathrm{V}$ dan $f=50\ \mathrm{Hz}$, periode $T=1/f=0{,}020\ \mathrm{s}$. Jika $\alpha=90^\circ$, waktu tunda dari awal setengah siklus adalah $t_\alpha=(90/360)T=0{,}005\ \mathrm{s}=5\ \mathrm{ms}$. Latihan: hitung waktu tunda untuk $\alpha=60^\circ$ pada sumber $60\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada sakelar SCR, TRIAC, dan DIAC serta pengendalian tegangan AC satu fasa; IGBT tidak dibahas dan menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menetapkan konfigurasi yang digunakan pada subbab B dan C; subbab D membahas pembangkitan sinyal pemicu bagi sakelar tersebut.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu SCR dapat menghantar pada kedua polaritas sumber. Menggunakan sudut dalam derajat pada rumus yang mengharuskan radian tanpa melakukan konversi.</p>
</details>

<details>
<summary><h3>B. Pengendali Beban Resistif</h3></summary>
<p><strong>Brief:</strong> Pada beban resistif, arus sefasa dengan tegangan sehingga konduksi berakhir secara alami pada akhir setiap setengah siklus sumber.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan efektif dan arus efektif beban R dari sudut penyalaan yang diketahui.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Interval konduksi dari $\alpha$ hingga $\pi$ pada setiap setengah siklus.</li>
<li>Hubungan sudut penyalaan dengan tegangan efektif keluaran.</li>
<li>Perhitungan arus dan daya beban resistif.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
 kurang dari p lebih dari $R$ adalah resistansi beban dalam ohm, $V_o$ adalah tegangan efektif keluaran dalam volt, $I_o$ adalah arus efektif beban dalam ampere, dan $P_o$ adalah daya aktif dalam watt. Untuk gelombang sinusoidal simetris dan sakelar ideal, bentuk gelombang keluaran pada setengah siklus positif bernilai nol untuk $0\leq\omega t&lt;\alpha$ dan mengikuti sumber untuk $\alpha\leq\omega t\leq\pi$. Sumber: Rashid (2014), Bab 11; Hart (2011), Bab 4. kurang dari /p lebih dari 
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban R, $V_o=V_s\sqrt{1-\alpha/\pi+\sin(2\alpha)/(2\pi)}$, dengan $0\leq\alpha\leq\pi$. Selanjutnya, $I_o=V_o/R$ dan $P_o=V_o^2/R$. Langkah hitung: ubah sudut ke radian, substitusikan ke persamaan tegangan, lalu hitung arus dan daya memakai nilai R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber $V_s=100\ \mathrm{V}$, beban $R=20\ \Omega$, dan $\alpha=\pi/2$. Karena $\sin(\pi)=0$, $V_o=100\sqrt{1-1/2}=70{,}71\ \mathrm{V}$; $I_o=70{,}71/20=3{,}54\ \mathrm{A}$ dan $P_o=70{,}71^2/20=250\ \mathrm{W}$. Latihan: hitung $V_o$, $I_o$, dan $P_o$ untuk data yang sama dengan $\alpha=\pi/3$.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan mengasumsikan sumber sinusoidal, beban R konstan, dan sakelar ideal. IGBT tidak dibahas dan menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan konfigurasi sakelar; hasil untuk beban R menjadi pembanding terhadap respons beban RL pada subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan faktor $\pi$ pada penyebut suku sinus dalam persamaan tegangan efektif. Menghitung daya sebagai $V_s^2/R$ alih-alih menggunakan tegangan efektif keluaran $V_o$.</p>
</details>

<details>
<summary><h3>C. Pengendali Beban Resistif-Induktif</h3></summary>
<p><strong>Brief:</strong> Induktansi menyebabkan arus tertinggal dari tegangan dan dapat tetap mengalir setelah tegangan sumber melewati nol, sehingga sudut pemadaman tidak selalu sama dengan $\pi$.</p>
<h4>Tujuan</h4>
<p>Menentukan sudut fase beban dan menjelaskan cara memperoleh sudut pemadaman arus pada beban RL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fase dan konstanta waktu rangkaian RL.</li>
<li>Arus beban setelah penyalaan pada sudut $\alpha$.</li>
<li>Sudut pemadaman $\beta$ dan konduksi yang melampaui titik nol tegangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$L$ adalah induktansi dalam henry, $\phi$ adalah sudut faktor daya beban dalam radian, $\tau=L/R$ adalah konstanta waktu dalam sekon, dan $\beta$ adalah sudut saat arus turun hingga nol. Untuk satu setengah siklus, arus dapat berlanjut hingga $\beta&gt;\pi$. Sumber: Rashid (2014), Bab 11; Hart (2011), Bab 4; Mohan, Undeland, dan Robbins (2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sudut beban memenuhi $\phi=\tan^{-1}(\omega L/R)$. Untuk sakelar yang menyala pada $\alpha$, arus selama konduksi dapat ditulis $i(\theta)=\frac{V_m}{Z}\left[\sin(\theta-\phi)-\sin(\alpha-\phi)e^{-(\theta-\alpha)/(\omega\tau)}\right]$, dengan $\theta=\omega t$ dan $Z=\sqrt{R^2+(\omega L)^2}$. Sudut pemadaman diperoleh dengan menyelesaikan $i(\beta)=0$ untuk $\beta&gt;\alpha$. Untuk arus periodik berkelanjutan, pemicuan setengah siklus berikutnya harus memperhitungkan keadaan arus sakelar sebelumnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $R=20\ \Omega$, $L=0{,}1\ \mathrm{H}$, dan $f=50\ \mathrm{Hz}$, maka $\omega L=2\pi(50)(0{,}1)=31{,}416\ \Omega$ dan $\phi=\tan^{-1}(31{,}416/20)\approx57{,}52^\circ$. Latihan: untuk parameter yang sama dan $\alpha=60^\circ$, tuliskan persamaan $i(\theta)$ dan tentukan $\beta$ secara numerik dengan mencari akar $i(\beta)=0$ untuk $\beta&gt;\pi$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis mengasumsikan komponen R dan L linier serta sumber sinusoidal; perhitungan numerik $\beta$ memerlukan penyelesaian persamaan arus. IGBT tidak dibahas dan menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab B memberikan kasus tanpa penyimpanan energi magnetik; subbab D membahas cara memicu sakelar pada rangkaian pengendali yang melayani beban RL.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap arus beban RL berhenti tepat pada $\theta=\pi$. Menggunakan rumus tegangan efektif beban R tanpa memeriksa interval konduksi hingga $\beta$.</p>
</details>

<details>
<summary><h3>D. Pemicu RC-DIAC dan Pengaturan Sudut Fasa</h3></summary>
<p><strong>Brief:</strong> Rangkaian RC-DIAC menghasilkan pulsa pemicu yang waktunya dapat diubah melalui resistansi pengatur, sehingga sudut penyalaan thyristor berubah.</p>
<h4>Tujuan</h4>
<p>Menjelaskan urutan pengisian kapasitor, penyalaan DIAC, dan pemicuan TRIAC atau SCR.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengisian kapasitor melalui resistor pengatur pada setiap setengah siklus.</li>
<li>DIAC menghantar setelah tegangan kapasitor mencapai tegangan tembusnya.</li>
<li>Perubahan resistansi pengatur mengubah waktu tunda dan sudut penyalaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_c$ adalah resistansi rangkaian pemicu dalam ohm, $C$ adalah kapasitansi dalam farad, $V_{BO}$ adalah tegangan tembus DIAC dalam volt, dan $\alpha$ adalah sudut penyalaan. Setelah tegangan kapasitor mencapai ambang DIAC, kapasitor melepaskan muatan ke gerbang TRIAC atau SCR yang sesuai. Sumber: Rashid (2014), Bab 11; Hart (2011), Bab 4; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk pendekatan pengisian RC dari sumber tegangan konstan $V_s^\ast$, tegangan kapasitor adalah $v_C(t)=V_s^\ast(1-e^{-t/(R_cC)})$. Waktu ambang pendekatan memenuhi $t_d=-R_cC\ln(1-V_{BO}/V_s^\ast)$, dengan syarat $V_s^\ast&gt;V_{BO}$. Sudut penyalaan pendekatan ialah $\alpha\approx\omega t_d$. Karena tegangan sumber sebenarnya berubah sinusoidal, persamaan ini hanya perkiraan; desain akhir harus mempertimbangkan bentuk gelombang, karakteristik DIAC, arus gerbang, dan toleransi komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh pendekatan: dengan $R_c=100\ \mathrm{k}\Omega$, $C=100\ \mathrm{nF}$, $V_s^\ast=100\ \mathrm{V}$, dan $V_{BO}=30\ \mathrm{V}$, diperoleh $R_cC=0{,}010\ \mathrm{s}$ dan $t_d=-0{,}010\ln(0{,}7)=0{,}003567\ \mathrm{s}$. Pada $50\ \mathrm{Hz}$, $\alpha\approx2\pi(50)(0{,}003567)=1{,}121\ \mathrm{rad}\approx64{,}2^\circ$. Latihan: hitung perkiraan $\alpha$ jika $R_c$ dikurangi menjadi $68\ \mathrm{k}\Omega$ dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Model RC tersebut merupakan pendekatan dan bukan pengganti analisis rangkaian pemicu aktual. Pembahasan dibatasi pada pemicu thyristor dengan RC-DIAC; IGBT tidak dibahas dan menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–C menetapkan perilaku sakelar dan beban; subbab E membahas syarat arus yang harus dipenuhi setelah pulsa pemicu diberikan.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap hubungan sudut penyalaan dan resistansi pengatur selalu linier. Mengabaikan kemampuan arus pulsa gerbang serta toleransi $R_c$, $C$, dan $V_{BO}$.</p>
</details>

<details>
<summary><h3>E. Arus Pengunci, Arus Penahan, dan Komutasi</h3></summary>
<p><strong>Brief:</strong> Pulsa gerbang hanya memulai konduksi; thyristor tetap menghantar jika arus anoda mencapai arus pengunci dan berlanjut selama arus berada di atas arus penahan.</p>
<h4>Tujuan</h4>
<p>Membedakan arus pengunci dan arus penahan serta memeriksa keberlanjutan konduksi pada beban R dan RL.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus pengunci sebagai syarat mempertahankan konduksi setelah pulsa gerbang berakhir.</li>
<li>Arus penahan sebagai batas minimum arus untuk mempertahankan keadaan menghantar.</li>
<li>Komutasi alami ketika arus turun di bawah arus penahan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus pengunci dalam ampere dan $I_H$ adalah arus penahan dalam ampere; nilainya bergantung pada perangkat dan kondisi operasi. Umumnya, arus harus mencapai $I_L$ setelah penyalaan, sedangkan perangkat yang sudah menghantar tetap aktif sampai arus turun di bawah $I_H$. Pada beban R arus mencapai nol saat tegangan sumber melewati nol; pada beban RL, arus dapat bertahan melewati titik tersebut. Sumber: STMicroelectronics, Application Note AN440; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban R, arus sesaat selama konduksi ialah $i(\theta)=V_m\sin\theta/R$. Pada sudut penyalaan, arus awal ideal adalah $i(\alpha)=V_m\sin\alpha/R$. Periksa kecukupan penyalaan dengan membandingkan arus yang berkembang sesudah pemicuan terhadap $I_L$; kemudian periksa bahwa arus tetap di atas $I_H$ selama interval konduksi. Untuk beban RL, gunakan persamaan arus pada subbab C dan tentukan saat arus turun di bawah $I_H$.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sumber $V_s=100\ \mathrm{V}$, $R=20\ \Omega$, dan $\alpha=30^\circ$, $V_m=141{,}42\ \mathrm{V}$ dan $i(\alpha)=141{,}42\sin30^\circ/20=3{,}54\ \mathrm{A}$. Jika lembar data perangkat menyatakan $I_L=40\ \mathrm{mA}$, arus sesaat hasil hitung melebihi $I_L$; pemeriksaan desain tetap harus memastikan pulsa gerbang dan dinamika arus memadai. Latihan: untuk nilai tersebut dan $I_H=25\ \mathrm{mA}$, tentukan sudut saat arus beban R turun melewati $I_H$ menjelang akhir setengah siklus.</p>
<h4>Batas Cakupan</h4>
<p>Nilai $I_L$ dan $I_H$ harus diambil dari lembar data perangkat yang digunakan; keduanya bukan nilai universal. IGBT tidak dibahas dan menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab D menjelaskan pembangkitan pulsa pemicu; subbab F menerapkan pertimbangan pemicuan dan pemadaman pada dimmer serta rangkaian praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan arus pengunci dengan arus penahan. Menganggap pulsa gerbang yang terlalu singkat selalu cukup, tanpa memeriksa apakah arus anoda mencapai arus pengunci.</p>
</details>

<details>
<summary><h3>F. Dimmer, Pemilihan Komponen, dan Batas Penerapan</h3></summary>
<p><strong>Brief:</strong> Dimmer kendali fasa mengatur daya pada beban yang kompatibel dengan mengubah sudut penyalaan, tetapi bentuk gelombang terpotong dapat meningkatkan harmonik dan menimbulkan gangguan elektromagnetik.</p>
<h4>Tujuan</h4>
<p>Menilai hubungan sudut penyalaan dengan keluaran dimmer dan menyusun pemeriksaan dasar komponen serta keselamatan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dimmer lampu pijar atau beban resistif dengan sakelar TRIAC dan pemicu RC-DIAC.</li>
<li>Pertimbangan arus, tegangan, disipasi, suhu, dan jaringan peredam transien.</li>
<li>Harmonik arus, kompatibilitas beban, dan keselamatan tegangan jaringan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_o$ adalah daya aktif keluaran dalam watt, $V_o$ adalah tegangan efektif beban dalam volt, dan $I_o$ adalah arus efektif beban dalam ampere. Dimmer kendali fasa mengubah bentuk gelombang dengan menunda konduksi; akibatnya, beban nonlinier dapat menarik arus terdistorsi. Pemilihan TRIAC atau SCR harus mengacu pada arus dan tegangan nominal, karakteristik pemicuan, suhu sambungan, serta kondisi transien. Sumber: Rashid (2014), Bab 11; Hart (2011), Bab 4; STMicroelectronics, Application Note AN3168 dan AN440; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban R ideal, hitung $V_o$ dari persamaan subbab B, lalu $P_o=V_o^2/R$ dan $I_o=V_o/R$. Prosedur pemilihan: tentukan tegangan dan arus maksimum beban, pilih perangkat dengan batas nominal dan kemampuan suhu yang sesuai, periksa pemicuan serta komutasi, lalu evaluasi kebutuhan peredam transien dan kesesuaian harmonik terhadap persyaratan yang berlaku. Jaringan peredam RC harus dirancang menurut karakteristik perangkat dan rangkaian, bukan ditentukan hanya dari satu nilai baku.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dimmer ideal dengan $V_s=230\ \mathrm{V}$, $R=529\ \Omega$, dan $\alpha=\pi/2$ menghasilkan $V_o=230/\sqrt{2}=162{,}63\ \mathrm{V}$, $I_o=162{,}63/529=0{,}307\ \mathrm{A}$, dan $P_o=162{,}63^2/529=50{,}0\ \mathrm{W}$. Latihan: untuk beban resistif yang sama, hitung tegangan dan daya keluaran saat $\alpha=\pi/3$, lalu jelaskan dua pemeriksaan yang diperlukan sebelum memilih TRIAC.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dimmer mengasumsikan beban R ideal; kompatibilitas lampu elektronik atau beban induktif harus dinilai berdasarkan karakteristik produsennya. Bab ini tidak membahas konverter DC-DC atau IGBT, yang menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab B dan C menyediakan model beban, subbab D menjelaskan pengaturan sudut fasa, dan subbab E memberikan syarat konduksi yang harus dipenuhi oleh perangkat pada rangkaian dimmer.</p>
<h4>Kesalahan umum</h4>
<p>Memilih TRIAC hanya berdasarkan arus nominal tanpa memeriksa tegangan transien, suhu, dan karakteristik pemicuan. Menganggap keluaran dimmer berupa sinusoidal murni dan mengabaikan harmonik arus.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Rancangan Dimmer Lampu Pijar dan Pengatur Daya Pemanas Resistif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas rancangan pengendali daya berbasis TRIAC dan DIAC untuk lampu pijar serta pemanas resistif pada sumber bolak-balik satu fasa. Pembahasan mencakup penentuan sudut penyalaan, jaringan pemicu RC, pemilihan komponen, dan pemeriksaan kerja rangkaian dengan memperhatikan arus pemicu serta batas tegangan dan arus komponen.</p>

<details>
<summary><h3>A. Karakteristik Beban dan Daya pada Kendali Fasa</h3></summary>
<p><strong>Brief:</strong> Menetapkan hubungan antara sudut penyalaan TRIAC, tegangan efektif beban, dan daya pada beban resistif.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan efektif dan daya beban resistif dari sudut penyalaan pada kendali fasa setengah gelombang positif-negatif yang simetris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TRIAC menyalurkan arus setelah dipicu pada setiap setengah siklus dan berhenti menghantar ketika arus turun di bawah arus penahan.</li>
<li>Sudut penyalaan $\alpha$ diukur dari titik lintas nol tegangan; rentang kendali ideal adalah $0 \le \alpha \le \pi$.</li>
<li>Model beban resistif menganggap resistansi tetap; lampu pijar nyata mengalami perubahan resistansi saat filamennya memanas.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_s$ adalah tegangan efektif sumber dalam volt (V), $V_o$ adalah tegangan efektif beban dalam volt (V), $R$ adalah resistansi beban dalam ohm ($\Omega$), $P$ adalah daya dalam watt (W), dan $\alpha$ adalah sudut penyalaan dalam radian. Sumber: Hart (2011), Bab 4; Rashid (2014), bab tentang pengendali tegangan AC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal dan beban resistif ideal, $V_o^2/V_s^2 = [\pi-\alpha+(\sin 2\alpha)/2]/\pi$ dan $P=V_o^2/R$. Langkah hitung: tentukan $\alpha$, hitung rasio kuadrat tegangan, ambil akar positif untuk memperoleh $V_o$, lalu hitung daya. Rumus ini mengasumsikan penyalaan simetris pada kedua polaritas dan TRIAC menghantar sampai arus beban mencapai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber $V_s=230\ \mathrm{V}$, beban $R=529\ \Omega$, dan $\alpha=\pi/2$. Karena $\sin\pi=0$, diperoleh $V_o^2/V_s^2=1/2$, $V_o=230/\sqrt{2}\ \mathrm{V}$, dan $P=(230^2/2)/529=50\ \mathrm{W}$ tepat. Latihan: hitung rasio kuadrat tegangan dan daya untuk beban yang sama saat $\alpha=\pi/3$.</p>
<h4>Batas Cakupan</h4>
<p>Analisis dibatasi pada sumber sinusoidal, kendali fasa simetris, dan model beban resistif; pengaruh transien filamen dan harmonik hanya dikenali sebagai batas model. Bab ini tidak membahas IGBT; topik tersebut berada di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan prinsip pemicuan SCR dan TRIAC yang dibahas sebelumnya dalam buku, lalu menjadi dasar penentuan jaringan pemicu pada Subbab B dan perancangan aplikasi pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap daya berbanding lurus dengan sudut penyalaan merupakan kesalahan; hubungan dayanya mengikuti integral bentuk gelombang. Menggunakan resistansi dingin lampu pijar untuk memperkirakan daya operasi juga dapat menghasilkan perkiraan yang keliru.</p>
</details>

<details>
<summary><h3>B. Jaringan Pemicu RC dan DIAC</h3></summary>
<p><strong>Brief:</strong> Menjelaskan bagaimana jaringan RC dan DIAC menghasilkan pulsa gerbang TRIAC dengan perubahan sudut penyalaan.</p>
<h4>Tujuan</h4>
<p>Menentukan fungsi tiap komponen jaringan pemicu RC-DIAC dan menyusun prosedur pemeriksaan sudut penyalaan tanpa menganggap konstanta waktu sebagai sudut penyalaan langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi melalui resistor pada setiap setengah siklus, sedangkan potensial kapasitor berubah mengikuti tegangan sumber dan kondisi awal pengisian.</li>
<li>DIAC menghantar ketika tegangan di antaranya mencapai tegangan patah pada polaritas terkait, lalu mengalirkan pulsa ke gerbang TRIAC.</li>
<li>Perubahan resistansi pengatur mengubah waktu pengisian, tetapi hubungan antara nilai RC dan sudut penyalaan perlu diperiksa pada rangkaian aktual.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_t$ adalah resistansi pengatur dalam ohm ($\Omega$), $C$ adalah kapasitansi dalam farad (F), $\tau=R_tC$ adalah konstanta waktu dalam sekon (s), dan $V_{BO}$ adalah tegangan patah DIAC dalam volt (V). Sumber: Littelfuse, <em>Thyristor Design Guide</em>; Hart (2011), Bab 4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu jaringan adalah $\tau=R_tC$. Untuk sumber sinusoidal, tegangan pemicu kapasitor bukan fungsi eksponensial sederhana yang berdiri sendiri; sudut penyalaan ditentukan dari kondisi ketika tegangan DIAC mencapai $V_{BO}$, dengan memperhitungkan rangkaian dan kondisi awal. Prosedur: pilih DIAC dan TRIAC sesuai rating, tentukan rentang $R_t$ dan $C$, kemudian ukur sudut penyalaan pada kedua polaritas menggunakan osiloskop yang sesuai untuk rangkaian listrik jaringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $R_t=100\ \mathrm{k\Omega}$ dan $C=100\ \mathrm{nF}$, $\tau=(100\,000)(100\times10^{-9})=0{,}010\ \mathrm{s}=10\ \mathrm{ms}$. Nilai ini adalah konstanta waktu, bukan sudut penyalaan; sudut aktual harus diukur atau dianalisis dari rangkaian lengkap. Latihan: hitung $\tau$ untuk $R_t=220\ \mathrm{k\Omega}$ dan $C=47\ \mathrm{nF}$, lalu sebutkan satu alasan sudut penyalaan tidak dapat diperoleh dari $\tau$ saja.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pemicu RC-DIAC untuk TRIAC dan tidak memberikan prosedur pengukuran pada rangkaian bertegangan jaringan tanpa perlengkapan keselamatan yang sesuai. Bab ini tidak membahas IGBT; topik tersebut berada di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan prinsip pemicu gerbang dan DIAC dari bab sebelumnya, serta menyediakan dasar untuk pemilihan TRIAC dan komponen pendukung pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $\tau$ dengan waktu tunda pemicuan menghasilkan sudut penyalaan yang tidak akurat. Mengabaikan pemicuan pada kedua polaritas dapat menyebabkan kendali tidak simetris dan komponen gelombang searah pada beban.</p>
</details>

<details>
<summary><h3>C. Pemilihan TRIAC, DIAC, dan Komponen Pendukung</h3></summary>
<p><strong>Brief:</strong> Menetapkan parameter komponen yang perlu diperiksa agar rangkaian kendali dapat bekerja dalam batas ratingnya.</p>
<h4>Tujuan</h4>
<p>Menyusun daftar pemeriksaan parameter TRIAC, DIAC, resistor, dan kapasitor berdasarkan tegangan, arus, serta kebutuhan pemicuan rangkaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TRIAC harus dipilih berdasarkan tegangan pengulangan saat mati, arus RMS, arus lonjakan, arus gerbang, serta kondisi termal.</li>
<li>Arus gerbang pemicu harus memenuhi kebutuhan TRIAC pada kuadran operasi yang digunakan, dengan mempertimbangkan variasi komponen dan temperatur.</li>
<li>DIAC, resistor, kapasitor, dan jaringan peredam ditentukan menurut tegangan kerja, energi transien, serta karakteristik beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_T(\mathrm{RMS})$ adalah arus efektif TRIAC dalam ampere (A), $I_{GT}$ adalah arus pemicu gerbang dalam ampere (A), $I_L$ adalah arus kait dalam ampere (A), dan $I_H$ adalah arus penahan dalam ampere (A). Sumber: Littelfuse, <em>Thyristor Design Guide</em>; STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif, arus efektif dapat diperkirakan dengan $I_o=V_o/R$. Periksa bahwa arus puncak dan efektif berada di bawah rating TRIAC setelah memperhitungkan temperatur dan kondisi pemasangan. Setelah pulsa gerbang diberikan, arus harus mencapai $I_L$ agar TRIAC terkunci menghantar; TRIAC tetap menghantar selama arus melampaui $I_H$. Verifikasi nilai $I_{GT}$ dan polaritas pemicuan pada lembar data komponen yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sumber 230 V dan pemanas $R=529\ \Omega$ dengan penyalaan penuh, arus efektif ideal ialah $I_o=230/529=10/23\ \mathrm{A}$. Nilai ini merupakan hasil model beban resistif; pemilihan TRIAC masih harus memeriksa arus lonjakan, rating termal, dan rating tegangan pada lembar data. Latihan: hitung arus efektif untuk pemanas $R=1{,}15\ \mathrm{k\Omega}$ pada sumber 230 V dan tuliskan dua parameter TRIAC lain yang wajib diperiksa.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kriteria pemilihan komponen thyristor dan komponen pasif pada kendali fasa; nilai rating akhir harus merujuk lembar data produk tertentu. Bab ini tidak membahas IGBT; topik tersebut berada di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan karakteristik penguncian dan penahanan SCR/TRIAC dari bab sebelumnya serta menggunakan keluaran analisis beban pada Subbab A; hasilnya diterapkan pada rancangan dimmer dan pengatur pemanas di Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih TRIAC hanya dari arus beban nominal mengabaikan arus lonjakan dan pelepasan panas. Menganggap pulsa gerbang singkat selalu cukup tanpa memeriksa arus kait dapat menyebabkan TRIAC gagal menghantar setelah pemicuan.</p>
</details>

<details>
<summary><h3>D. Rancangan Dimmer Lampu Pijar dan Pengatur Pemanas</h3></summary>
<p><strong>Brief:</strong> Menerapkan kendali fasa RC-DIAC-TRIAC pada lampu pijar dan pemanas resistif dengan mempertimbangkan perbedaan karakteristik bebannya.</p>
<h4>Tujuan</h4>
<p>Menyusun alur perancangan pengendali fasa yang menghubungkan daya sasaran, sudut penyalaan, pemicu, dan rating komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dimmer lampu pijar mengubah daya masukan dengan menggeser sudut penyalaan; resistansi filamen meningkat saat temperatur naik.</li>
<li>Pemanas resistif mendekati model resistansi tetap pada kondisi termal tertentu, tetapi daya aktual tetap bergantung pada tegangan efektif dan temperatur kerja.</li>
<li>Pengaturan daya dilakukan dengan memutar resistansi pemicu, lalu menguji rentang kendali, kestabilan pemicuan, dan temperatur komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_r$ adalah daya sasaran dalam watt (W), $R_h$ adalah resistansi pemanas dalam ohm ($\Omega$), dan $V_o$ adalah tegangan efektif keluaran dalam volt (V). Sumber: Hart (2011), Bab 4; Mohan, Undeland, dan Robbins (2003), bab tentang konverter AC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif ideal, $P_r=V_o^2/R_h$. Prosedur: tentukan resistansi operasi beban, hitung tegangan efektif yang diperlukan $V_o=\sqrt{P_rR_h}$, cari sudut penyalaan dari persamaan pada Subbab A, kemudian tentukan rentang jaringan RC dan periksa pemicuan serta batas rating komponen. Untuk lampu pijar, hasil hitung merupakan perkiraan karena resistansi filamen berubah terhadap temperatur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pemanas resistif $R_h=529\ \Omega$ pada sumber 230 V ditargetkan bekerja pada 50 W. Tegangan efektif yang diperlukan ialah $V_o=\sqrt{50\times529}=\sqrt{26\,450}=230/\sqrt{2}\ \mathrm{V}$; persamaan kendali fasa memberi $\alpha=\pi/2$, sebab rasio kuadrat tegangan tepat $1/2$. Latihan: untuk beban yang sama, tentukan tegangan efektif yang diperlukan agar daya idealnya 25 W dan jelaskan apakah sudut penyalaan dapat diperoleh langsung dari perbandingan daya.</p>
<h4>Batas Cakupan</h4>
<p>Rancangan dibatasi pada dimmer lampu pijar dan pemanas resistif satu fasa dengan kendali TRIAC, DIAC, dan RC; tidak mencakup beban motor atau konverter frekuensi. Bab ini tidak membahas IGBT; topik tersebut berada di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Rancangan ini menggabungkan model daya pada Subbab A, jaringan pemicu pada Subbab B, dan kriteria komponen pada Subbab C; pemeriksaan mutu gelombang dan batas emisi dilanjutkan pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan perbandingan daya sebagai perbandingan sudut penyalaan tidak sesuai dengan hubungan integral kendali fasa. Menyamakan karakteristik termal lampu pijar dan pemanas resistif dapat membuat perkiraan daya serta respons kendali meleset.</p>
</details>

<details>
<summary><h3>E. Pengujian, Mutu Gelombang, dan Batas Penerapan</h3></summary>
<p><strong>Brief:</strong> Menetapkan pemeriksaan fungsi dan batas penerapan kendali fasa, termasuk bentuk gelombang, pemicuan simetris, dan emisi harmonik.</p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan terukur untuk memastikan kendali bekerja pada kedua polaritas dan memenuhi batas operasi komponen serta ketentuan yang berlaku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa sudut penyalaan pada setengah siklus positif dan negatif serta pastikan TRIAC padam ketika arus melintasi nol.</li>
<li>Ukur tegangan efektif beban dan bandingkan dengan hasil perhitungan model resistif pada sudut penyalaan yang sama.</li>
<li>Kenali bahwa pemotongan gelombang menghasilkan harmonik; evaluasi kepatuhan emisi sesuai kategori peralatan dan ketentuan yang berlaku.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha_+$ dan $\alpha_-$ masing-masing adalah sudut penyalaan pada setengah siklus positif dan negatif dalam radian; $V_o$ adalah tegangan efektif keluaran dalam volt (V). Sumber: STMicroelectronics, Application Note AN3168 dan AN440; IEC 61000-3-2 (2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kendali simetris, perbedaan sudut dapat dinyatakan sebagai $\Delta\alpha=|\alpha_+-\alpha_-|$. Prosedur: ukur kedua sudut dan tegangan efektif dengan alat ukur serta probe yang sesuai untuk tegangan jaringan, bandingkan $\Delta\alpha$ dan $V_o$ dengan sasaran rancangan, lalu periksa temperatur TRIAC dan komponen pasif pada beberapa setelan. Penilaian emisi harmonik harus mengikuti kelas peralatan dan metode IEC 61000-3-2 yang berlaku; hasil perhitungan beban saja bukan bukti kepatuhan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pengukuran menunjukkan $\alpha_+=1{,}20\ \mathrm{rad}$ dan $\alpha_-=1{,}25\ \mathrm{rad}$, sehingga $\Delta\alpha=0{,}05\ \mathrm{rad}$. Selisih tersebut perlu dibandingkan dengan toleransi rancangan; nilai itu sendiri tidak menetapkan kepatuhan emisi atau keselamatan. Latihan: susun tiga data yang harus dicatat saat menguji dimmer pada sudut penyalaan tetap dan jelaskan mengapa sudut kedua polaritas perlu dibandingkan.</p>
<h4>Batas Cakupan</h4>
<p>Pengujian mencakup fungsi dasar kendali fasa dan pengenalan emisi harmonik, bukan sertifikasi produk atau rancangan filter emisi lengkap. Bab ini tidak membahas IGBT; topik tersebut berada di Buku 19, Rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup rangkaian perancangan dari analisis beban pada Subbab A hingga penerapan pada Subbab D, serta menghubungkan hasil pengujian dengan pembahasan karakteristik thyristor dan pemicu pada bab-bab sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur keluaran dengan alat yang tidak sesuai untuk gelombang terpotong dapat menghasilkan pembacaan tegangan efektif yang salah. Menganggap rangkaian yang berfungsi pada satu setelan otomatis memenuhi batas emisi dan rating termal juga tidak tepat.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Pengendalian Kecepatan Motor AC Universal dengan TRIAC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengaturan daya motor AC universal melalui pemotongan sudut fasa menggunakan TRIAC, termasuk pemicu RC dengan DIAC dan pertimbangan pemilihan komponen. Kecepatan motor dipengaruhi oleh tegangan, beban, serta karakteristik motor, sehingga sudut penyalaan tidak dapat langsung dianggap sebagai nilai kecepatan tertentu.</p>

<details>
<summary><h3>A. Karakteristik Motor AC Universal dan Pengaturan Kecepatan</h3></summary>
<p><strong>Brief:</strong> Motor AC universal menggunakan komutator dan dapat bekerja dengan sumber AC maupun DC. Pengendalian sudut fasa mengubah bentuk gelombang tegangan yang diberikan kepada motor; perubahan tegangan ini memengaruhi kecepatan dan torsi, tetapi hubungannya bergantung pada beban dan karakteristik motor.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi hubungan antara tegangan terapan, beban, dan kecepatan motor universal tanpa menyamakan sudut penyalaan dengan kecepatan putar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus jangkar dan arus medan pada motor seri universal mengalir melalui rangkaian yang sama.</li>
<li>Kecepatan tanpa beban dapat meningkat tajam; pengendalian harus mempertimbangkan batas kecepatan motor.</li>
<li>Pengukuran kecepatan dan evaluasi beban diperlukan untuk menilai hasil pengaturan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$n$ adalah kecepatan putar dalam putaran per menit (r/min), $V_{\mathrm{rms}}$ adalah tegangan efektif dalam volt (V), dan $I_{\mathrm{rms}}$ adalah arus efektif dalam ampere (A). Sumber: Rashid (2014), Bab 11; Hart (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kecepatan yang diukur selama interval waktu dapat dihitung dengan $n=60N/t$, dengan $N$ jumlah putaran dan $t$ waktu dalam sekon. Prosedur: ukur kecepatan pada kondisi beban yang ditetapkan, catat tegangan dan arus, lalu ulangi pengukuran pada setelan pengendali berbeda. Jangan memperkirakan kecepatan dari tegangan saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: poros berputar 30 putaran dalam 2 s, sehingga $n=60(30)/2=900$ r/min. Latihan: motor berputar 45 putaran dalam 3 s; hitung kecepatannya dalam r/min.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan terbatas pada karakteristik motor universal yang relevan bagi pengaturan fasa dengan TRIAC. Pembahasan tidak mencakup kendali motor dengan IGBT; topik tersebut dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep pemicuan SCR dan arus pengunci dari bab sebelumnya pada beban motor. Subbab B membahas penyalaan TRIAC dua arah yang diperlukan untuk kendali gelombang AC.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap penurunan tegangan efektif selalu menghasilkan penurunan kecepatan yang sebanding merupakan kesalahan karena karakteristik motor dan beban memengaruhi hasil. Menjalankan motor tanpa beban tanpa memeriksa batas kecepatannya dapat menyebabkan putaran berlebih.</p>
</details>

<details>
<summary><h3>B. TRIAC dan Pemotongan Sudut Fasa</h3></summary>
<p><strong>Brief:</strong> TRIAC dapat menghantarkan arus pada kedua polaritas setelah dipicu dan tetap menghantar sampai arus turun di bawah arus penahan. Dengan mengubah waktu pemicuan pada setiap setengah siklus, pengendali mengubah bagian gelombang sumber yang diteruskan ke motor.</p>
<h4>Tujuan</h4>
<p>Menentukan waktu pemicuan TRIAC dari sudut penyalaan dan frekuensi sumber untuk menjelaskan pemotongan fasa pada motor universal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan $\alpha$ diukur dari awal setiap setengah siklus.</li>
<li>TRIAC harus dipicu dengan arus gerbang yang memenuhi spesifikasi, lalu arus beban harus mencapai arus pengunci.</li>
<li>Arus motor yang bersifat induktif dapat menyebabkan waktu padam berbeda dari titik nol tegangan sumber.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan dalam radian atau derajat, $f$ adalah frekuensi sumber dalam hertz (Hz), dan $t_{\alpha}$ adalah waktu dari awal setengah siklus hingga pemicuan dalam sekon (s). Sumber: Rashid (2014), Bab 11; Littelfuse, Thyristor Design Guide; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu pemicuan dihitung dengan $t_{\alpha}=\alpha/(2\pi f)$, dengan $\alpha$ dalam radian. Langkah hitung: ubah sudut ke radian, masukkan frekuensi sumber, lalu hitung waktu tunda untuk setiap setengah siklus. Rumus ini menentukan waktu pemicuan, bukan tegangan efektif motor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $\alpha=90^\circ=\pi/2$ rad dan $f=50$ Hz, $t_{\alpha}=(\pi/2)/(2\pi\cdot50)=0{,}005$ s atau 5 ms. Latihan: hitung waktu pemicuan untuk $\alpha=60^\circ$ pada sumber 60 Hz.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup TRIAC, pemotongan sudut fasa, serta kaitan arus pengunci dan arus penahan dengan beban motor. Tidak membahas IGBT; perangkat tersebut dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan karakteristik beban motor, sedangkan subbab ini menjelaskan sakelar daya yang mengatur gelombangnya. Subbab C menggunakan prinsip tersebut dalam rangkaian pemicu RC dengan DIAC.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan periode penuh $1/f$ sebagai waktu setengah siklus menghasilkan waktu tunda yang keliru. Menganggap TRIAC padam tepat saat tegangan sumber melewati nol juga dapat keliru pada beban induktif.</p>
</details>

<details>
<summary><h3>C. Pemicu RC dengan DIAC</h3></summary>
<p><strong>Brief:</strong> Rangkaian RC mengatur waktu pengisian kapasitor pada setiap setengah siklus. Ketika tegangan kapasitor mencapai tegangan tembus DIAC, DIAC menghantarkan dan menyalurkan pulsa pemicu ke gerbang TRIAC; nilai komponen harus dipilih dengan mempertimbangkan toleransi dan spesifikasi perangkat.</p>
<h4>Tujuan</h4>
<p>Menjelaskan urutan kerja pemicu RC-DIAC dan menentukan waktu tunda pemicuan dari pengukuran sudut penyalaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitor mengisi melalui jaringan resistif setelah polaritas sumber berubah.</li>
<li>DIAC menghasilkan pulsa saat tegangan kapasitor mencapai tegangan tembusnya.</li>
<li>Rentang pengaturan harus menghasilkan arus gerbang yang memadai pada TRIAC yang dipilih.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R$ adalah resistansi dalam ohm ($\Omega$), $C$ adalah kapasitansi dalam farad (F), dan $\tau=RC$ adalah konstanta waktu dalam sekon (s). $V_{\mathrm{BO}}$ adalah tegangan tembus DIAC dalam volt (V). Sumber: Littelfuse, Thyristor Design Guide; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstanta waktu jaringan sederhana dihitung dengan $\tau=RC$. Langkah pemeriksaan: tentukan nilai $R$ dan $C$, hitung $\tau$, lalu ukur sudut pemicuan aktual pada rangkaian. Karena rangkaian pemicu bekerja pada gelombang AC dan dipengaruhi tegangan tembus DIAC serta kondisi TRIAC, $\tau$ saja tidak cukup untuk menetapkan $\alpha$ secara tepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $R=100\,\mathrm{k}\Omega$ dan $C=100\,\mathrm{nF}$, maka $\tau=(100\,000)(100\times10^{-9})=0{,}01$ s atau 10 ms. Latihan: hitung $\tau$ untuk $R=47\,\mathrm{k}\Omega$ dan $C=220\,\mathrm{nF}$, lalu sebutkan satu alasan nilai itu belum menentukan sudut pemicuan secara eksak.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan meliputi pemicu RC-DIAC untuk TRIAC pada kendali motor universal. Tidak mencakup pengendali berbasis IGBT; pembahasannya terdapat di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menetapkan arti sudut dan waktu pemicuan, sedangkan subbab ini menjelaskan cara membangkitkan pulsa gerbang. Subbab D membahas pengaruh pengaturan fasa terhadap gelombang dan kinerja motor.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan konstanta waktu $RC$ dengan waktu pemicuan aktual mengabaikan tegangan sumber dan tegangan tembus DIAC. Memilih arus pulsa gerbang tanpa memeriksa spesifikasi TRIAC dapat menyebabkan pemicuan tidak konsisten.</p>
</details>

<details>
<summary><h3>D. Pengaruh Sudut Penyalaan terhadap Kinerja dan Gangguan</h3></summary>
<p><strong>Brief:</strong> Perubahan sudut penyalaan mengubah bentuk tegangan dan arus motor, yang dapat memengaruhi torsi, kecepatan, bunyi, pemanasan, serta gangguan elektromagnetik. Beban motor bersifat induktif dan komutatif, sehingga analisis gelombang beban tidak dapat disederhanakan menjadi persamaan beban resistif murni.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi besaran yang perlu diukur ketika mengevaluasi dampak sudut penyalaan pada motor dan jaringan listrik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemotongan fasa menghasilkan gelombang arus yang tidak sinusoidal dan dapat meningkatkan kandungan harmonik.</li>
<li>Pengukuran arus, suhu, bunyi, dan kecepatan membantu mendeteksi operasi yang tidak sesuai.</li>
<li>Peredam gangguan dan penyaring harus dirancang sesuai karakteristik TRIAC serta beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{\mathrm{rms}}$ adalah arus efektif dalam ampere (A), $P$ adalah daya aktif dalam watt (W), dan $h$ adalah orde harmonik tanpa satuan. Sumber: Rashid (2014), Bab 11; IEC 61000-3-2 (2018); STMicroelectronics, AN3168.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai efektif arus periodik didefinisikan sebagai $I_{\mathrm{rms}}=\sqrt{\frac{1}{T}\int_0^T i^2(t)\,dt}$, dengan $T$ dalam sekon dan $i(t)$ dalam ampere. Langkah evaluasi: ukur arus dengan alat yang sesuai untuk bentuk gelombang terdistorsi, catat kecepatan dan suhu pada beberapa setelan, lalu bandingkan dengan batas motor dan komponen. Jangan memakai rumus tegangan beban resistif untuk menyimpulkan daya motor secara langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: arus sinusoidal dengan nilai puncak 2 A memiliki nilai efektif $I_{\mathrm{rms}}=2/\sqrt{2}=\sqrt{2}$ A. Nilai ini hanya berlaku untuk gelombang sinus, bukan otomatis untuk arus motor yang dikendalikan TRIAC. Latihan: sebutkan dua besaran selain arus yang perlu dicatat saat membandingkan dua sudut penyalaan.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada dampak kendali fasa TRIAC, harmonik, dan kebutuhan peredaman gangguan. Tidak membahas IGBT, yang menjadi materi Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menjelaskan pembangkitan pulsa pemicu; subbab ini menilai dampaknya pada motor dan jaringan. Subbab E menguraikan pemeriksaan keselamatan dan pemilihan komponen untuk penerapan rangkaian.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung daya motor dengan persamaan beban resistif berdasarkan tegangan efektif saja mengabaikan faktor daya dan bentuk arus. Mengabaikan pemanasan saat motor bekerja pada sudut penyalaan besar dapat menyebabkan kerusakan motor atau TRIAC.</p>
</details>

<details>
<summary><h3>E. Pemilihan Komponen, Pengujian, dan Keselamatan</h3></summary>
<p><strong>Brief:</strong> Rangkaian pengendali harus dirancang berdasarkan arus, tegangan, arus gerbang, arus pengunci, arus penahan, dan kondisi termal TRIAC. Pengujian dilakukan dengan prosedur aman karena rangkaian pemotong fasa terhubung langsung ke jaringan listrik dan dapat memiliki bagian bertegangan berbahaya.</p>
<h4>Tujuan</h4>
<p>Menyusun urutan pemeriksaan komponen dan pengujian pengendali TRIAC sebelum motor dioperasikan pada beban kerja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Periksa nilai nominal TRIAC, kebutuhan arus gerbang, kemampuan termal, serta batas tegangan dan arus lonjakan.</li>
<li>Evaluasi kebutuhan peredam RC berdasarkan karakteristik beban dan panduan pabrikan.</li>
<li>Gunakan pembatas arus, pelindung sentuh, sekering yang sesuai, dan peralatan ukur dengan kategori keselamatan yang tepat.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus pengunci dalam ampere (A), $I_H$ adalah arus penahan dalam ampere (A), dan $V_{\mathrm{DRM}}$ adalah tegangan puncak berulang saat TRIAC memblokir dalam volt (V). Sumber: Littelfuse, Thyristor Design Guide; STMicroelectronics, AN3168; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam pemeriksaan pemicuan, pastikan arus beban sesudah pulsa gerbang mencapai $I_L$; setelah menghantar, TRIAC tetap aktif selama arus melampaui $I_H$. Prosedur: periksa lembar data, verifikasi rangkaian tanpa daya, uji dengan pembatas arus dan beban yang sesuai, ukur suhu serta arus, lalu matikan dan lepaskan sumber sebelum menyentuh rangkaian. Jangan mengukur rangkaian hidup tanpa alat dan prosedur yang sesuai untuk tegangan jaringan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika lembar data menyatakan $I_L=25$ mA dan arus beban setelah pemicuan hanya 20 mA, kondisi tersebut belum memenuhi arus pengunci yang dinyatakan. Latihan: komponen TRIAC memiliki $I_H=30$ mA; jelaskan kondisi arus yang menyebabkan TRIAC kembali padam menurut spesifikasi tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup pemilihan, pemeriksaan, dan keselamatan rangkaian kendali TRIAC untuk motor universal. Sistem kendali berbasis IGBT tidak dibahas di sini dan menjadi cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab D menguraikan dampak gelombang terpotong, sedangkan subbab ini menerapkan pertimbangan tersebut pada pemilihan komponen dan prosedur pengujian. Bab berikutnya dapat memperluas pembahasan ke aplikasi kendali fasa lain seperti dimmer, tetap dalam cakupan SCR, TRIAC, dan DIAC.</p>
<h4>Kesalahan umum</h4>
<p>Memilih TRIAC hanya berdasarkan arus nominal tanpa memeriksa disipasi daya, arus lonjakan, dan kebutuhan arus gerbang dapat menyebabkan kegagalan. Menganggap rangkaian terisolasi dari jaringan tanpa verifikasi isolasi merupakan bahaya sengatan listrik.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Rancangan Rangkaian Snubber RC untuk Proteksi dv/dt Komutasi TRIAC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas snubber RC yang dipasang paralel dengan TRIAC untuk membatasi laju kenaikan tegangan saat komutasi dan mengurangi risiko penyalaan tak dikehendaki. Pembahasan mencakup mekanisme komutasi, pemilihan kapasitor dan resistor, serta pemeriksaan rangkaian pada aplikasi kontrol fasa dan dimmer.</p>

<details>
<summary><h3>A. Mekanisme dv/dt Komutasi pada TRIAC</h3></summary>
<p><strong>Brief:</strong> Menghubungkan perubahan tegangan pada TRIAC dengan arus perpindahan dan kemungkinan penyalaan tak dikehendaki setelah komutasi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menjelaskan mekanisme pemicuan oleh dv/dt dan menghitung arus perpindahan melalui kapasitansi snubber untuk laju tegangan yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>TRIAC menghantarkan arus pada kedua arah dan harus mengalami komutasi ketika arus turun di bawah arus penahan.</li>
<li>Perubahan tegangan yang cepat pada terminal TRIAC menimbulkan arus melalui kapasitansi internal dan kapasitansi eksternal.</li>
<li>Snubber RC membatasi transien tegangan, tetapi nilai komponennya harus sesuai dengan karakteristik TRIAC dan rangkaian beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$dv/dt$ adalah laju perubahan tegangan, dalam V/s atau V/µs; $C_s$ adalah kapasitansi snubber, dalam F; dan $i_C$ adalah arus kapasitor, dalam A. Hubungan idealnya ialah $i_C=C_s(dv/dt)$. Sumber: STMicroelectronics, Application Note AN3168; STMicroelectronics, Application Note AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperkirakan arus perpindahan, gunakan $i_C=C_s(dv/dt)$. Samakan satuan terlebih dahulu, lalu bandingkan hasil dengan batas arus transien dan batas komutasi pada lembar data TRIAC. Pemeriksaan ini tidak menggantikan verifikasi nilai komutasi kritis yang ditentukan pabrikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $C_s=47\,\text{nF}$ dan $dv/dt=5\,\text{V/µs}=5\times10^6\,\text{V/s}$, diperoleh $i_C=47\times10^{-9}\times5\times10^6=0{,}235\,\text{A}$. Latihan: hitung $i_C$ untuk $C_s=33\,\text{nF}$ dan $dv/dt=8\,\text{V/µs}$; nyatakan hasil dalam A.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada TRIAC, komutasi, dan snubber RC. Perangkat IGBT tidak dibahas karena menjadi cakupan Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar pemilihan kapasitor pada Subbab B dan pemeriksaan resistor pada Subbab C; konsep TRIAC dan arus penahan terkait dengan pembahasan pemicuan SCR/TRIAC sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan laju tegangan sesaat dengan tegangan puncak dapat menghasilkan perkiraan arus kapasitor yang keliru. Mengabaikan batas komutasi pada lembar data dapat menyebabkan TRIAC menyala kembali setelah arus beban melewati nol.</p>
</details>

<details>
<summary><h3>B. Penentuan Kapasitor Snubber</h3></summary>
<p><strong>Brief:</strong> Menentukan kapasitansi yang cukup untuk membatasi laju tegangan, dengan tetap memeriksa dampak arus dan energi transien.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung nilai awal kapasitansi snubber dari batas laju tegangan dan arus perpindahan yang diizinkan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hubungan antara kapasitansi, arus kapasitor, dan laju perubahan tegangan.</li>
<li>Pemilihan nilai awal berdasarkan batas dv/dt TRIAC dan kondisi komutasi beban.</li>
<li>Pemeriksaan arus pengisian, energi kapasitor, dan pengaruhnya terhadap rangkaian pemicu.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$C_s$ adalah kapasitansi snubber dalam F; $I_{C,\max}$ adalah batas arus kapasitor yang ditetapkan dalam rancangan, dalam A; dan $(dv/dt)_{\max}$ adalah laju tegangan rancangan, dalam V/s. Sumber: STMicroelectronics, Application Note AN3168; Mohan, Undeland, dan Robbins (2003), Bab 27.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk batas arus yang telah ditentukan, nilai awal kapasitor dapat dihitung dengan $C_s\le I_{C,\max}/(dv/dt)_{\max}$. Jika sasaran utamanya membatasi laju tegangan pada arus transien tertentu, hitung kebutuhan dari $C_s=I_C/(dv/dt)$. Selanjutnya pilih nilai komponen yang tersedia dan verifikasi ulang terhadap batas TRIAC, arus pengisian, serta kondisi beban.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: batas arus rancangan $I_{C,\max}=0{,}25\,\text{A}$ dan laju tegangan yang diuji $5\,\text{V/µs}$ memberikan $C_s\le0{,}25/(5\times10^6)=50\,\text{nF}$. Nilai tersedia $47\,\text{nF}$ memenuhi batas tersebut; arus hitungnya $0{,}235\,\text{A}$. Latihan: tentukan nilai maksimum $C_s$ untuk $I_{C,\max}=0{,}20\,\text{A}$ dan $(dv/dt)_{\max}=4\,\text{V/µs}$.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini menghasilkan nilai awal, bukan pengganti pengujian pada rangkaian nyata. Pembahasan dibatasi pada snubber TRIAC; IGBT tidak dibahas karena menjadi cakupan Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menerapkan mekanisme pada Subbab A dan menyediakan nilai kapasitor awal untuk penentuan resistor pada Subbab C; hasilnya akan diperiksa pada rangkaian aplikasi di Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Memilih kapasitor hanya berdasarkan satu angka dv/dt tanpa mempertimbangkan arus transien dan lembar data TRIAC dapat menghasilkan rancangan yang tidak sesuai. Menggunakan satuan V/µs langsung sebagai V/s tanpa konversi memberi hasil kapasitansi yang salah dengan faktor satu juta.</p>
</details>

<details>
<summary><h3>C. Penentuan Resistor dan Energi Transien</h3></summary>
<p><strong>Brief:</strong> Menentukan resistor seri snubber untuk membatasi arus pelepasan kapasitor dan memeriksa energi yang harus ditangani komponen.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghitung arus awal snubber, konstanta waktu, dan energi kapasitor dari nilai R, C, serta tegangan transien yang ditentukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi resistor seri dalam membatasi arus pelepasan kapasitor ketika TRIAC kembali menghantar.</li>
<li>Hubungan tegangan awal kapasitor dengan arus puncak dan konstanta waktu rangkaian RC.</li>
<li>Pemeriksaan energi pulsa dan kemampuan resistor serta kapasitor menahan tegangan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_s$ adalah resistansi snubber dalam Ω; $V_0$ adalah tegangan awal kapasitor dalam V; $\tau$ adalah konstanta waktu dalam s; dan $E_C$ adalah energi tersimpan dalam J. Sumber: STMicroelectronics, Application Note AN3168; Mohan, Undeland, dan Robbins (2003), Bab 27.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model pelepasan awal, gunakan $I_0=V_0/R_s$, $\tau=R_sC_s$, dan $E_C=\tfrac{1}{2}C_sV_0^2$. Tentukan batas arus puncak yang dapat diterima, hitung $R_s\ge V_0/I_{0,\max}$, lalu periksa daya pulsa dan tegangan kerja komponen berdasarkan bentuk gelombang serta kondisi rangkaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_0=325\,\text{V}$, $C_s=47\,\text{nF}$, dan $R_s=100\,\Omega$, arus awal idealnya $I_0=325/100=3{,}25\,\text{A}$, konstanta waktunya $\tau=100\times47\,\text{nF}=4{,}7\,\text{µs}$, dan energinya $E_C=\tfrac{1}{2}(47\times10^{-9})(325)^2=0{,}0024821875\,\text{J}$. Latihan: untuk tegangan awal $230\,\text{V}$ dan batas arus awal $2{,}3\,\text{A}$, hitung batas minimum $R_s$.</p>
<h4>Batas Cakupan</h4>
<p>Model pelepasan RC di sini merupakan perkiraan awal; induktansi jalur dan karakteristik beban dapat mengubah arus transien. Bahasan tetap terbatas pada TRIAC dan snubber RC; IGBT tidak dibahas karena menjadi cakupan Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Nilai $C_s$ dari Subbab B dipadukan dengan $R_s$ pada subbab ini. Keduanya kemudian dievaluasi bersama beban dan pemicu kontrol fasa pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan arus awal pelepasan kapasitor dapat membebani TRIAC dan resistor. Menyamakan energi pulsa dengan daya rata-rata tanpa memperhitungkan frekuensi penyakelaran dapat menyebabkan pemilihan resistor yang tidak tepat.</p>
</details>

<details>
<summary><h3>D. Integrasi Snubber pada Kontrol Fasa dan Dimmer</h3></summary>
<p><strong>Brief:</strong> Memeriksa interaksi snubber dengan TRIAC, DIAC, jaringan pemicu RC, dan beban pada rangkaian kontrol fasa.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menilai pengaruh snubber RC terhadap komutasi dan pemicuan pada satu rangkaian dimmer berdasarkan tegangan, arus, dan bentuk gelombang yang diukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penempatan jaringan seri R-C paralel terhadap terminal utama TRIAC.</li>
<li>Pengaruh snubber terhadap arus bocor, pemicuan DIAC, dan perilaku beban berinduktansi.</li>
<li>Pemeriksaan rangkaian pada berbagai sudut penyalaan kontrol fasa dan kondisi beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan dalam radian atau derajat; $V_{\text{pk}}$ adalah tegangan puncak sumber dalam V; dan $v_T$ adalah tegangan pada TRIAC dalam V. Sumber: STMicroelectronics, Application Note AN3168; Rashid (2014); Hart (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinusoidal, $v_s(t)=V_{\text{pk}}\sin(\omega t)$, dengan $\omega=2\pi f$ dalam rad/s. Pasang snubber seri R-C paralel dengan TRIAC, lalu ukur $v_T$ dan arus beban menggunakan instrumen serta prosedur keselamatan yang sesuai. Periksa apakah penyalaan tak dikehendaki terjadi setelah komutasi dan apakah DIAC memicu TRIAC pada sudut yang dimaksud; ulangi pemeriksaan pada variasi beban dan setelan dimmer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: sumber $230\,\text{V}_{\mathrm{rms}}$ pada $50\,\text{Hz}$ memiliki $V_{\text{pk}}=230\sqrt{2}=325{,}2691193\,\text{V}$ dan $\omega=2\pi(50)=314{,}1592654\,\text{rad/s}$. Nilai puncak ini dapat dipakai sebagai perkiraan tegangan awal snubber untuk pemeriksaan awal, tetapi tegangan aktual harus diukur pada rangkaian. Latihan: untuk $V_{\mathrm{rms}}=120\,\text{V}$ dan $f=60\,\text{Hz}$, hitung $V_{\text{pk}}$ dan $\omega$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dimmer berbasis TRIAC, DIAC, dan pemicu RC; tidak mencakup perancangan kendali digital atau pengubah daya berbasis IGBT. IGBT dibahas di Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggabungkan prinsip pada Subbab A, nilai kapasitor dari Subbab B, dan nilai resistor dari Subbab C. Prosedur verifikasi dan penyesuaian rancangan dilanjutkan pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menilai keberhasilan snubber hanya dari terang lampu mengabaikan bentuk gelombang dan penyalaan tak dikehendaki. Menganggap arus bocor snubber tidak memengaruhi beban dapat menimbulkan nyala redup atau perilaku pemicuan yang tidak diinginkan.</p>
</details>

<details>
<summary><h3>E. Verifikasi, Keselamatan, dan Penyempurnaan Rancangan</h3></summary>
<p><strong>Brief:</strong> Menyusun pemeriksaan akhir untuk memastikan snubber memenuhi batas komutasi, kebutuhan rangkaian, dan persyaratan keselamatan komponen.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menyusun daftar verifikasi rancangan snubber yang mencakup batas dv/dt, arus transien, rating komponen, dan uji kerja rangkaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbandingan hasil pengukuran dv/dt dan perilaku komutasi dengan batas pada lembar data TRIAC.</li>
<li>Pemeriksaan rating tegangan, arus, energi pulsa, dan karakteristik komponen R serta C.</li>
<li>Dokumentasi kondisi uji, variasi beban, dan perubahan nilai komponen setelah pengujian.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{C,\max}$ adalah tegangan maksimum yang dikenakan pada kapasitor, dalam V; $P_R$ adalah disipasi daya resistor, dalam W; dan $I_T$ adalah arus TRIAC, dalam A. Sumber: STMicroelectronics, Application Note AN3168 dan AN440; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur laju tegangan dan transien pada titik yang ditetapkan, lalu bandingkan dengan batas komutasi TRIAC. Periksa rating tegangan kapasitor terhadap tegangan kerja dan transien, serta kemampuan resistor menghadapi pulsa dan disipasi rata-rata. Bila hasil tidak memenuhi batas, ubah nilai R atau C secara terkendali dan ulangi pengujian. Dokumentasikan konfigurasi uji, instrumen, kondisi beban, serta hasil ukur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: apabila lembar data menetapkan batas komutasi $10\,\text{V/µs}$ dan pengukuran menunjukkan $12\,\text{V/µs}$, hasil tersebut melampaui batas sebesar $2\,\text{V/µs}$ sehingga rancangan belum memenuhi kriteria. Latihan: hasil pengukuran $7{,}5\,\text{V/µs}$ dibandingkan dengan batas $9\,\text{V/µs}$; hitung selisih terhadap batas dan nyatakan apakah kriteria dv/dt terpenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Verifikasi difokuskan pada proteksi komutasi TRIAC dalam rangkaian kontrol fasa. Acuan harmonik IEC 61000-3-2 dapat digunakan untuk konteks emisi arus peralatan yang termasuk ruang lingkup standar, tetapi standar tersebut bukan pengganti kriteria komutasi TRIAC. IGBT tidak dibahas karena menjadi cakupan Buku 19, rumpun Elektronika Daya.</p>
<h4>Keterkaitan</h4>
<p>Subbab E menutup rangkaian pembahasan dengan menguji pilihan komponen dari Subbab B dan C pada aplikasi Subbab D. Hasilnya menjadi landasan untuk pembahasan aplikasi dimmer dan pengembangan rancangan pada bab berikutnya.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai komponen nominal sudah membuktikan kepatuhan tanpa pengukuran transien dapat melewatkan penyalaan tak dikehendaki. Mengabaikan tegangan kerja, energi pulsa, dan toleransi komponen dapat menyebabkan kegagalan meskipun perhitungan ideal memenuhi batas.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Isolasi Galvanik Pemicuan: Optotriac Zero-Crossing dan Random-Phase</h2></summary>

<p><strong>Catatan:</strong> Optotriac memindahkan sinyal pemicu ke TRIAC daya melalui kopling cahaya, sehingga rangkaian kendali dan rangkaian beban tidak tersambung secara galvanik. Bab ini membandingkan optotriac zero-crossing dan random-phase, lalu menerapkan batas arus, tegangan, serta waktu pemicuan pada rangkaian kontrol fasa dan dimmer.</p>

<details>
<summary><h3>A. Fungsi Isolasi Galvanik pada Pemicuan TRIAC</h3></summary>
<p><strong>Brief:</strong> Isolasi galvanik memisahkan jalur listrik kendali dari jalur daya, sementara sinyal pemicu diteruskan secara optik.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi jalur kendali, penghalang isolasi, dan jalur daya pada diagram pemicuan optotriac.</p>
<h4>Poin bahasan</h4>
<ul>
<li>LED pada sisi masukan mengubah arus kendali menjadi cahaya.</li>
<li>Elemen fotosensitif pada sisi keluaran mengalirkan arus pemicu ke gerbang TRIAC daya.</li>
<li>Isolasi optik tidak menghilangkan kewajiban menjaga jarak rambat, jarak bebas, dan batas tegangan komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_F$ adalah arus maju LED masukan, dalam ampere (A); $V_F$ adalah tegangan maju LED, dalam volt (V); $V_{\mathrm{iso}}$ adalah tegangan isolasi yang dinyatakan pabrikan, dalam volt (V). Nilai dan metode pengujian isolasi harus mengikuti lembar data komponen, bukan disimpulkan dari bentuk rangkaian. Sumber: Littelfuse, <em>Thyristor Design Guide</em>; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penggerak LED dari sumber tegangan searah, pendekatan resistor seri ialah $R_{\mathrm{in}}=(V_{\mathrm{drv}}-V_F)/I_F$. Langkah hitung: tentukan tegangan penggerak dan rentang $V_F$ dari lembar data, pilih $I_F$ yang memenuhi arus pemicu minimum optotriac dengan margin yang sesuai, lalu periksa daya resistor menggunakan $P_R=I_F^2R_{\mathrm{in}}$. Pastikan pula arus keluaran optotriac memenuhi kebutuhan pemicuan TRIAC daya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $V_{\mathrm{drv}}=5{,}00\ \mathrm{V}$, $V_F=1{,}20\ \mathrm{V}$, dan target $I_F=10{,}0\ \mathrm{mA}$, diperoleh $R_{\mathrm{in}}=(5{,}00-1{,}20)/0{,}0100=380\ \Omega$. Pada nilai ideal tersebut, $P_R=(0{,}0100)^2(380)=0{,}0380\ \mathrm{W}$. Latihan: hitung nilai resistor dan daya disipasinya untuk $V_{\mathrm{drv}}=3{,}30\ \mathrm{V}$, $V_F=1{,}15\ \mathrm{V}$, dan $I_F=8{,}00\ \mathrm{mA}$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada fungsi isolasi optik dan antarmuka pemicuan TRIAC; pemilihan insulasi produk lengkap memerlukan standar keselamatan yang sesuai. IGBT tidak dibahas di sini dan termasuk cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan prinsip pemicuan gerbang dan arus pengunci dari bab sebelumnya, lalu menjadi landasan pemilihan jenis optotriac pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap penghalang optik menjamin keselamatan tanpa memeriksa spesifikasi isolasi dan tata letak papan. Kesalahan lain ialah memilih resistor LED hanya dari nilai nominal tanpa menghitung kondisi tegangan dan toleransi yang relevan.</p>
</details>

<details>
<summary><h3>B. Optotriac Zero-Crossing dan Pemicuan Dekat Titik Nol</h3></summary>
<p><strong>Brief:</strong> Optotriac zero-crossing dirancang untuk menahan pemicuan keluaran hingga tegangan beban berada dalam wilayah dekat titik nol yang ditentukan komponen.</p>
<h4>Tujuan</h4>
<p>Menjelaskan pengaruh rangkaian zero-crossing terhadap waktu mulai konduksi dan kecocokannya untuk kendali hidup-mati.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rangkaian keluaran menunggu tegangan turun ke wilayah pemicuan dekat nol sebelum menghantarkan.</li>
<li>Pemicuan dekat nol menekan perubahan tegangan mendadak saat beban resistif dinyalakan.</li>
<li>Jenis ini tidak menyediakan pemilihan sudut fasa bebas untuk dimmer konvensional.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{ZC}}$ adalah batas wilayah tegangan pemicuan dekat nol menurut spesifikasi optotriac, dalam volt (V); $V_m$ adalah amplitudo tegangan sumber sinus, dalam volt (V); $\omega$ adalah frekuensi sudut, dalam radian per sekon (rad/s). Sumber: Littelfuse, <em>Thyristor Design Guide</em>; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk sumber sinus $v(t)=V_m\sin(\omega t)$, pendekatan sudut wilayah dekat nol memenuhi $|\theta|\leq\sin^{-1}(V_{\mathrm{ZC}}/V_m)$, dengan syarat $0\leq V_{\mathrm{ZC}}\leq V_m$. Periksa nilai $V_{\mathrm{ZC}}$ pada lembar data, hitung lebar wilayah sudut, kemudian pastikan fungsi yang diinginkan memang kendali hidup-mati atau pengaturan paket siklus, bukan pemotongan sudut fasa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $V_m=325\ \mathrm{V}$ dan batas ilustratif $V_{\mathrm{ZC}}=20{,}0\ \mathrm{V}$, sudut batasnya ialah $\sin^{-1}(20/325)=3{,}53^\circ$ (pembulatan dua desimal). Angka batas tersebut hanya contoh hitung; rancangan nyata harus memakai nilai lembar data komponen terpilih. Latihan: hitung sudut batas untuk $V_m=170\ \mathrm{V}$ dan $V_{\mathrm{ZC}}=15{,}0\ \mathrm{V}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas karakter pemicuan dekat nol pada TRIAC dan kesesuaiannya untuk hidup-mati; tidak membahas kendali motor khusus atau rancangan pengendali digital terperinci. IGBT tidak dibahas di sini dan termasuk cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan konsep isolasi pada Subbab A dan menjadi pembanding bagi optotriac random-phase pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan optotriac zero-crossing untuk mengatur sudut penyalaan secara kontinu. Kesalahan lain ialah menyamakan tegangan batas zero-crossing dengan tegangan ambang gerbang TRIAC daya.</p>
</details>

<details>
<summary><h3>C. Optotriac Random-Phase untuk Kontrol Sudut Fasa</h3></summary>
<p><strong>Brief:</strong> Optotriac random-phase dapat dipicu pada saat yang ditentukan rangkaian kendali, sehingga sesuai untuk pemotongan sudut fasa dengan TRIAC.</p>
<h4>Tujuan</h4>
<p>Menghitung waktu tunda pemicuan dari sudut fasa dan membedakan pengaturan itu dari pemicuan zero-crossing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sinyal kendali menentukan waktu LED optotriac menyala relatif terhadap titik nol sumber.</li>
<li>Sudut penyalaan menentukan bagian setengah siklus yang dihantarkan pada beban resistif.</li>
<li>Jaringan RC dan DIAC dapat membangkitkan pemicu, sedangkan optotriac menyediakan pemisahan galvanik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan, dalam radian atau derajat; $t_d$ adalah waktu tunda dari titik nol, dalam sekon (s); $f$ adalah frekuensi sumber, dalam hertz (Hz). Sumber: STMicroelectronics, AN440; Rashid, <em>Power Electronics: Devices, Circuits, and Applications</em>, edisi ke-4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hubungan waktu dan sudut ialah $t_d=\alpha/\omega=\alpha/(2\pi f)$, dengan $\alpha$ dalam radian. Jika sudut dinyatakan dalam derajat, gunakan $t_d=(\alpha/360^\circ)/f$. Tentukan frekuensi, pilih sudut target, ubah sudut ke waktu tunda, lalu verifikasi bahwa optotriac, TRIAC, dan rangkaian pemicu mampu bekerja pada kondisi pemicuan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $f=50{,}0\ \mathrm{Hz}$ dan $\alpha=90{,}0^\circ$, diperoleh $t_d=(90/360)/50{,}0=0{,}00500\ \mathrm{s}=5{,}00\ \mathrm{ms}$. Latihan: hitung waktu tunda untuk sudut $60{,}0^\circ$ pada sumber $60{,}0\ \mathrm{Hz}$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pemicuan sudut fasa pada beban AC dengan TRIAC, termasuk peran jaringan RC dan DIAC; perilaku beban induktif dibahas hanya sebagai batas pemeriksaan komutasi. IGBT tidak dibahas di sini dan termasuk cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membandingkan kendali fase dengan Subbab B dan menyiapkan perhitungan antarmuka gerbang pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus sudut sebagai waktu tunda tanpa mengonversi derajat ke bagian siklus. Kesalahan lain ialah menganggap sudut pemicuan optotriac otomatis sama dengan sudut konduksi TRIAC tanpa memeriksa arus gerbang dan arus pengunci.</p>
</details>

<details>
<summary><h3>D. Antarmuka Keluaran Optotriac dan Arus Pemicu Gerbang</h3></summary>
<p><strong>Brief:</strong> Keluaran optotriac harus mengalirkan arus gerbang yang memadai tanpa melampaui batas komponen atau mengganggu pemicuan TRIAC daya.</p>
<h4>Tujuan</h4>
<p>Menentukan resistor keluaran berdasarkan tegangan pemicu dan memeriksa margin arus gerbang terhadap kebutuhan TRIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arus pemicu gerbang minimum bergantung pada tipe TRIAC dan kuadran pemicuan.</li>
<li>Arus keluaran optotriac dibatasi oleh tegangan sumber, jatuh tegangan komponen, dan resistor seri.</li>
<li>Arus pemicu harus cukup untuk menyalakan TRIAC; arus beban kemudian perlu mencapai arus pengunci.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_{GT}$ adalah arus pemicu gerbang TRIAC, dalam ampere (A); $V_{GT}$ adalah tegangan gerbang, dalam volt (V); $I_L$ adalah arus pengunci, dalam ampere (A); $R_G$ adalah resistor keluaran, dalam ohm ($\Omega$). Sumber: STMicroelectronics, AN440; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perkiraan arus gerbang pada kondisi sesaat ialah $I_G=(|v_s|-V_{\mathrm{out}}-V_{GT})/R_G$, jika pembilang positif; $V_{\mathrm{out}}$ mencakup jatuh tegangan jalur keluaran optotriac sesuai model yang digunakan. Pilih $R_G$ agar $I_G\gt I_{GT}$ pada kondisi terburuk yang ditentukan lembar data, tetapi tetap di bawah batas arus keluaran optotriac dan gerbang TRIAC. Selanjutnya, verifikasi beban menghasilkan arus yang melampaui $I_L$ setelah pemicuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh ilustratif: jika tegangan sesaat tersedia $100\ \mathrm{V}$, jumlah jatuh tegangan keluaran dan gerbang $3{,}0\ \mathrm{V}$, serta $R_G=10{,}0\ \mathrm{k}\Omega$, maka $I_G=(100-3{,}0)/10\,000=9{,}70\ \mathrm{mA}$. Nilai ini hanya hasil hitung rangkaian ideal dan harus dibandingkan dengan batas lembar data serta $I_{GT}$ aktual. Latihan: hitung $I_G$ untuk tegangan sesaat $80{,}0\ \mathrm{V}$, jumlah jatuh tegangan $2{,}5\ \mathrm{V}$, dan $R_G=8{,}20\ \mathrm{k}\Omega$.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup antarmuka pemicu dan pemeriksaan arus gerbang serta arus pengunci; pemilihan komponen wajib mengikuti lembar data perangkat yang digunakan. IGBT tidak dibahas di sini dan termasuk cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan waktu pemicuan Subbab C dan mengarahkan pemeriksaan gangguan pemicuan serta snubber pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan arus gerbang nominal dengan $I_{GT}$ tanpa memperhitungkan kuadran pemicuan dan kondisi terburuk. Kesalahan lain ialah mengabaikan arus pengunci sehingga TRIAC padam segera setelah pulsa pemicu berakhir.</p>
</details>

<details>
<summary><h3>E. Pemilihan, Gangguan, dan Verifikasi Rangkaian</h3></summary>
<p><strong>Brief:</strong> Pemilihan optotriac dan verifikasi rangkaian menggabungkan kebutuhan sudut kendali, arus pemicu, batas tegangan, serta ketahanan terhadap perubahan tegangan dan gangguan beban.</p>
<h4>Tujuan</h4>
<p>Menyusun pemeriksaan rancangan optotriac dan TRIAC daya berdasarkan lembar data serta pengujian rangkaian terisolasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pastikan jenis zero-crossing atau random-phase cocok dengan fungsi hidup-mati atau kontrol sudut fasa.</li>
<li>Periksa arus LED pemicu, arus gerbang, tegangan kerja, disipasi, dan kemampuan komutasi.</li>
<li>Evaluasi pemicu palsu akibat laju perubahan tegangan serta kebutuhan jaringan peredam berdasarkan karakter beban.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$dV/dt$ adalah laju perubahan tegangan, dalam volt per sekon (V/s); $I_T$ adalah arus TRIAC, dalam ampere (A); $V_{\mathrm{DRM}}$ adalah tegangan puncak berulang saat TRIAC menahan tegangan, dalam volt (V). Batas setiap parameter ditentukan oleh lembar data dan kondisi termal rangkaian. Sumber: STMicroelectronics, AN3168: <em>RC snubber circuit design for TRIACs</em>; Littelfuse, <em>Thyristor Design Guide</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk perkiraan awal jaringan RC seri, konstanta waktunya ialah $\tau=RC$, dengan $R$ dalam ohm ($\Omega$), $C$ dalam farad (F), dan $\tau$ dalam sekon (s). Prosedur verifikasi: tetapkan jenis pemicuan; cek batas tegangan dan arus tiap komponen; ukur bentuk gelombang gerbang serta tegangan beban dengan alat ukur dan metode yang sesuai; lalu periksa pemicuan palsu, komutasi, dan pemanasan. Rumus $\tau$ saja tidak menetapkan nilai snubber; rancangan harus mengikuti analisis rangkaian dan panduan AN3168.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk nilai awal $R=100\ \Omega$ dan $C=10{,}0\ \mathrm{nF}$, $\tau=100\times10{,}0\times10^{-9}=1{,}00\ \mathrm{\mu s}$. Hasil ini hanya konstanta waktu, bukan bukti bahwa snubber sesuai; tegangan kapasitor, arus, disipasi resistor, dan pemicu palsu tetap harus diverifikasi. Latihan: hitung $\tau$ untuk $R=150\ \Omega$ dan $C=22{,}0\ \mathrm{nF}$, lalu sebutkan dua pemeriksaan keselamatan komponen yang diperlukan sebelum pengujian.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi verifikasi pada rangkaian pemicuan TRIAC, dimmer, dan jaringan peredam terkait; kesesuaian harmonik produk perlu dinilai terhadap IEC 61000-3-2 bila standar tersebut berlaku. IGBT tidak dibahas di sini dan termasuk cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup pembahasan dengan menggabungkan isolasi Subbab A, pilihan optotriac Subbab B dan C, serta pemeriksaan gerbang Subbab D; penerapannya berlanjut pada bab berikutnya tentang aplikasi kontrol fasa.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai konstanta waktu snubber cukup untuk menjamin kinerja tanpa mengecek disipasi dan tegangan komponen. Kesalahan lain ialah menguji rangkaian yang terhubung ke sumber AC tanpa prosedur keselamatan, isolasi alat ukur, dan perlindungan yang memadai.</p>
</details>

</details>

<details>
<summary><h2>Bab 19: Harmonisa Arus, Faktor Daya, dan Filter EMI pada Kontrol Fasa</h2></summary>

<p><strong>Catatan:</strong> Pemotongan sebagian gelombang sinus oleh rangkaian pemicu RC, DIAC, dan TRIAC menghasilkan arus tak sinusoidal yang mengandung harmonisa serta dapat menimbulkan gangguan elektromagnetik. Bab ini membahas cara mengukur dan menafsirkan besaran tersebut, faktor daya pada beban terkendali fasa, serta pertimbangan filter dan kepatuhan emisi harmonisa.</p>

<details>
<summary><h3>A. Pembentukan Harmonisa oleh Kontrol Fasa</h3></summary>
<p><strong>Brief:</strong> Menghubungkan sudut penyalaan TRIAC dengan bentuk gelombang arus dan kandungan harmonisanya.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi harmonisa pada arus beban terkendali fasa menggunakan komponen Fourier dan nilai efektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Penyalaan tertunda pada setiap setengah siklus mengubah bentuk sinus menjadi gelombang terpotong.</li>
<li>Gelombang periodik dapat diuraikan menjadi komponen fundamental dan harmonisa berfrekuensi kelipatan bulat frekuensi sumber.</li>
<li>Beban resistif simetris dan pengendalian setengah siklus yang seimbang menghasilkan komponen harmonisa ganjil; ketakseimbangan dapat menambahkan komponen lain.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Frekuensi sumber $f_1$ dinyatakan dalam hertz (Hz), sudut penyalaan $\alpha$ dalam radian, dan arus harmonisa ke-$n$ bernilai efektif $I_n$ dalam ampere (A). Arus total efektif untuk komponen harmonisa ortogonal adalah $I_{\mathrm{rms}}=\sqrt{\sum_{n=1}^{\infty} I_n^2}$. Sumber: Rashid (2014), Bab 11; Hart (2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Frekuensi harmonisa ke-$n$ ialah $f_n=n f_1$. Untuk memperoleh spektrum, ukur arus selama jumlah siklus bulat, kurangi komponen searah bila diperlukan, lalu hitung komponen Fourier atau gunakan penganalisis harmonisa. Untuk beban resistif, arus sesaat mengikuti tegangan sesaat selama TRIAC menghantar; rentang hantar tiap setengah siklus ditentukan oleh $\alpha$ dan pemadaman alami saat arus turun di bawah arus penahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: hasil analisis arus menunjukkan $I_1=4$ A, $I_3=2$ A, dan $I_5=1$ A, dengan komponen lain diabaikan. Nilai efektif total adalah $\sqrt{4^2+2^2+1^2}=\sqrt{21}$ A, atau sekitar $4{,}58$ A. Latihan: hitung nilai efektif total jika $I_1=3$ A, $I_3=1{,}5$ A, dan $I_5=0{,}5$ A.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup harmonisa akibat penyalaan SCR atau TRIAC dan pemicuan DIAC dalam pengendali fasa. Analisis ini tidak membahas IGBT, yang berada di luar cakupan bab ini dan dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini bertolak dari prinsip SCR, TRIAC bidireksional, dan pemicuan DIAC pada bab sebelumnya. Hasil penguraian harmonisa menjadi masukan untuk pembahasan faktor daya pada Subbab B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai efektif arus sama dengan komponen fundamental saja akan mengabaikan kontribusi harmonisa. Mengukur spektrum tanpa mencakup jumlah siklus bulat dapat menghasilkan kebocoran spektral dan pembacaan harmonisa yang keliru.</p>
</details>

<details>
<summary><h3>B. Faktor Daya pada Beban Terkendali Fasa</h3></summary>
<p><strong>Brief:</strong> Memisahkan pengaruh pergeseran fase fundamental dan distorsi arus terhadap faktor daya.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor daya total dari daya aktif, tegangan efektif, dan arus efektif pada beban terkendali fasa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Faktor daya total didefinisikan sebagai perbandingan daya aktif terhadap daya semu.</li>
<li>Untuk tegangan sumber sinusoidal, distorsi arus menurunkan faktor daya selain pengaruh beda fase fundamental.</li>
<li>Sudut penyalaan tidak dapat langsung disamakan dengan sudut faktor daya karena bentuk gelombang arus dapat terdistorsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daya aktif $P$ dinyatakan dalam watt (W), tegangan efektif $V_{\mathrm{rms}}$ dalam volt (V), arus efektif $I_{\mathrm{rms}}$ dalam ampere (A), dan faktor daya $\mathrm{PF}$ tanpa satuan. Untuk tegangan sinusoidal, $I_1$ adalah arus efektif fundamental dan $\phi_1$ adalah beda fase antara fundamental tegangan dan arus. Sumber: Rashid (2014), Bab 11; Mohan, Undeland, &amp; Robbins (2003).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung $\mathrm{PF}=P/(V_{\mathrm{rms}}I_{\mathrm{rms}})$. Jika tegangan sinusoidal, komponen fundamental arus adalah satu-satunya komponen yang menyumbang daya aktif rata-rata, sehingga $\mathrm{PF}=(I_1/I_{\mathrm{rms}})\cos\phi_1$. Ukur $P$, $V_{\mathrm{rms}}$, dan $I_{\mathrm{rms}}$ pada kondisi operasi yang sama; jangan mengganti faktor daya total dengan $\cos\phi_1$ ketika arus mengandung harmonisa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $P=400$ W, $V_{\mathrm{rms}}=230$ V, dan $I_{\mathrm{rms}}=2$ A, faktor daya total adalah $400/(230\times2)=40/46\approx0{,}870$. Latihan: hitung faktor daya total untuk $P=300$ W, $V_{\mathrm{rms}}=230$ V, dan $I_{\mathrm{rms}}=1{,}8$ A.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada beban dan rangkaian kontrol fasa SCR atau TRIAC, termasuk dimmer. Bab ini tidak membahas IGBT, yang dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menggunakan spektrum arus dari Subbab A. Nilai faktor daya dan arus harmonisa menjadi pertimbangan saat mengevaluasi persyaratan emisi pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan $\cos\phi_1$ sebagai faktor daya total tanpa memeriksa distorsi arus menghasilkan nilai yang tidak mewakili kondisi sebenarnya. Menggunakan arus puncak sebagai pengganti arus efektif juga membuat perhitungan daya semu keliru.</p>
</details>

<details>
<summary><h3>C. Pengukuran dan Acuan Emisi IEC 61000-3-2</h3></summary>
<p><strong>Brief:</strong> Menjelaskan pengukuran arus harmonisa dan cara menggunakan IEC 61000-3-2 (2018) sebagai acuan emisi.</p>
<h4>Tujuan</h4>
<p>Menentukan data harmonisa yang perlu diukur dan mengidentifikasi kategori peralatan yang relevan sebelum membandingkan emisi dengan batas standar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>IEC 61000-3-2 (2018) menetapkan batas emisi arus harmonisa untuk peralatan dalam ruang lingkup dan kondisi uji yang ditentukan standar.</li>
<li>Penerapan batas bergantung pada kategori peralatan, karakteristik masukan, dan ketentuan pengujian; hasil tidak boleh dinilai dengan satu batas generik.</li>
<li>Pengukuran harus melaporkan harmonisa individual beserta kondisi operasi dan instrumen yang digunakan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arus harmonisa individual $I_n$ dinyatakan dalam ampere (A), orde harmonisa $n$ tanpa satuan, dan frekuensi sumber $f_1$ dalam hertz (Hz). Batas yang berlaku harus diambil dari tabel serta ketentuan kategori yang sesuai dalam edisi standar yang dirujuk. Sumber: IEC 61000-3-2 (2018); Rashid (2014), Bab 11.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap orde yang dipersyaratkan, tentukan rasio relatif $r_n=I_n/I_1$ bila analisis relatif diperlukan; rasio ini tanpa satuan. Prosedur evaluasi: identifikasi kategori dan kondisi uji menurut standar, operasikan peralatan pada kondisi yang ditentukan, ukur arus masukan dengan metode yang sesuai, lalu bandingkan setiap emisi terhadap batas dan aturan penilaian yang berlaku. Rasio relatif tidak menggantikan batas absolut apabila standar menetapkan batas dalam ampere.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $I_1=2{,}00$ A dan $I_3=0{,}10$ A, rasio harmonisa ketiga ialah $r_3=0{,}10/2{,}00=0{,}05$, atau $5\%$. Nilai ini saja belum membuktikan kepatuhan; kategori peralatan dan batas IEC yang tepat tetap harus diperiksa. Latihan: untuk $I_1=1{,}50$ A dan $I_5=0{,}075$ A, hitung $r_5$ dan sebutkan informasi standar yang masih diperlukan untuk menilai kepatuhan.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan pendekatan pembacaan dan pengukuran, bukan menyajikan ulang seluruh tabel batas IEC. Cakupan rangkaian tetap pada kontrol fasa SCR, TRIAC, dan DIAC; IGBT tidak dibahas di bab ini dan dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan asal harmonisa, sedangkan Subbab B menjelaskan dampaknya terhadap faktor daya. Hasil pengukuran dan evaluasi standar menjadi dasar pemilihan tindakan pengurangan gangguan pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan peralatan patuh hanya berdasarkan nilai THD mengabaikan batas harmonisa individual dan kategori peralatan. Membandingkan hasil ukur dengan batas dari kategori yang salah juga menghasilkan kesimpulan kepatuhan yang tidak sahih.</p>
</details>

<details>
<summary><h3>D. Filter EMI dan Pengurangan Gangguan</h3></summary>
<p><strong>Brief:</strong> Menempatkan filter EMI sebagai bagian dari pengendalian gangguan pada rangkaian kontrol fasa tanpa mengabaikan keselamatan dan karakteristik TRIAC.</p>
<h4>Tujuan</h4>
<p>Memilih langkah awal pengurangan gangguan konduksi dengan mempertimbangkan spektrum, impedansi rangkaian, dan batas operasi komponen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gangguan dapat berasal dari tepi arus dan tegangan saat penyalaan atau komutasi, serta dari komponen harmonisa berfrekuensi rendah.</li>
<li>Filter masukan dapat menggunakan elemen induktif dan kapasitif yang sesuai untuk jaringan listrik dan kelas keselamatan yang disyaratkan.</li>
<li>Snubber RC dan filter EMI mempunyai fungsi terkait tetapi tidak identik; evaluasi harus mencakup arus bocor, rugi daya, resonansi, dan kestabilan pemicuan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Induktansi $L$ dinyatakan dalam henry (H), kapasitansi $C$ dalam farad (F), resistansi $R$ dalam ohm ($\Omega$), dan frekuensi sudut $\omega$ dalam radian per detik (rad/s). Untuk rangkaian LC ideal, frekuensi resonansi ialah $f_0=1/(2\pi\sqrt{LC})$ dalam hertz (Hz). Sumber: STMicroelectronics, Application Note AN3168; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan mengukur spektrum gangguan dan mengidentifikasi rentang frekuensi yang perlu dilemahkan. Perkirakan frekuensi resonansi dari $f_0=1/(2\pi\sqrt{LC})$, kemudian evaluasi impedansi sumber dan beban, rugi komponen, serta respons aktual menggunakan pengukuran. Verifikasi bahwa kapasitor yang terhubung ke jaringan memenuhi kelas keselamatan yang sesuai; nilai komponen tidak boleh dipilih hanya dari rumus resonansi ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $L=10$ mH dan $C=100$ nF, $LC=10^{-9}$, sehingga $f_0=1/(2\pi\sqrt{10^{-9}})\approx5{,}03$ kHz. Nilai tersebut merupakan perkiraan resonansi ideal, bukan jaminan pelemahan pada frekuensi itu. Latihan: hitung perkiraan $f_0$ untuk $L=4{,}7$ mH dan $C=47$ nF, lalu jelaskan dua parameter nyata yang perlu diuji sebelum menetapkan nilai komponen.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup filter EMI dan snubber yang terkait dengan pengendalian fasa SCR atau TRIAC. Rancangan tidak mencakup konverter berbasis IGBT; topik tersebut dibahas di Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menindaklanjuti pengukuran dan evaluasi emisi pada Subbab C. Validasi akhir melalui pengujian rangkaian dan keselamatan dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan snubber TRIAC dengan filter harmonisa masukan dapat membuat gangguan sasaran tidak tertangani. Memasang kapasitor tanpa mempertimbangkan arus bocor, kelas keselamatan, dan kemungkinan resonansi dapat menyebabkan pemicuan tak diinginkan atau kondisi operasi berbahaya.</p>
</details>

<details>
<summary><h3>E. Validasi Dimmer dan Tinjauan Desain</h3></summary>
<p><strong>Brief:</strong> Menyatukan pemeriksaan bentuk gelombang, faktor daya, emisi, dan perilaku pemicuan pada dimmer kontrol fasa.</p>
<h4>Tujuan</h4>
<p>Menyusun urutan validasi yang dapat digunakan untuk memeriksa kinerja listrik dan risiko gangguan pada dimmer SCR atau TRIAC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan dan kesimetrian setengah siklus memengaruhi arus efektif, harmonisa, dan kemungkinan komponen searah.</li>
<li>Pengukuran dilakukan pada beberapa setelan kendali dan kondisi beban yang mewakili penggunaan yang dituju.</li>
<li>Pemeriksaan mencakup pemicuan andal, arus kait, pemadaman alami, suhu komponen, dan emisi terukur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sudut penyalaan $\alpha$ dinyatakan dalam radian, arus kait TRIAC $I_L$ dan arus penahan $I_H$ dalam ampere (A), sedangkan suhu sambungan $T_j$ dalam derajat Celsius (°C) sesuai data komponen. $I_L$ adalah arus minimum yang diperlukan untuk mempertahankan keadaan hantar segera setelah pemicuan; $I_H$ adalah arus minimum untuk mempertahankan hantar setelah keadaan terkunci. Sumber: STMicroelectronics, Application Note AN440; Littelfuse, Thyristor Design Guide.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukur tegangan dan arus secara serempak untuk memperoleh daya aktif dan faktor daya, lalu ukur spektrum arus untuk membandingkan harmonisa individual dengan persyaratan yang berlaku. Ulangi pengukuran pada beberapa nilai $\alpha$ dan beban. Pastikan arus setelah pulsa pemicu mencapai $I_L$ dalam kondisi yang ditentukan, dan arus tidak turun di bawah $I_H$ selama periode yang seharusnya tetap menghantar; periksa pula suhu dan bentuk gelombang untuk mendeteksi ketakseimbangan atau pemicuan berulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada sumber $50$ Hz, periode adalah $T=1/f=1/50=0{,}020$ s, atau $20$ ms. Jika pengukuran menunjukkan pulsa pemicu pada kedua setengah siklus tetapi hanya satu setengah siklus menghasilkan arus beban, bentuk gelombang tersebut menunjukkan ketakseimbangan yang harus ditelusuri sebelum menilai harmonisa. Latihan: buat daftar tiga besaran listrik yang perlu direkam pada tiga setelan dimmer berbeda dan jelaskan fungsi masing-masing dalam validasi.</p>
<h4>Batas Cakupan</h4>
<p>Validasi dibatasi pada dimmer dan pengendali fasa berbasis SCR, TRIAC, DIAC, serta jaringan RC pemicu. IGBT tidak dibahas di bab ini dan menjadi cakupan Buku 19.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum analisis harmonisa pada Subbab A, faktor daya pada Subbab B, pengukuran standar pada Subbab C, dan pertimbangan filter pada Subbab D. Urutan tersebut menghubungkan karakteristik pemicuan pada bab sebelumnya dengan evaluasi kinerja dimmer.</p>
<h4>Kesalahan umum</h4>
<p>Menguji hanya pada satu setelan dimmer dapat melewatkan kondisi emisi terburuk. Menganggap pulsa pemicu yang terlihat sebagai bukti TRIAC telah terkunci juga keliru tanpa memastikan arus beban mencapai dan mempertahankan nilai yang disyaratkan.</p>
</details>

</details>

<details>
<summary><h2>Bab 20: Manajemen Termal, Proteksi Arus Lebih, dan Pengukuran Lab Kontrol Fasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pengelolaan panas, pembatasan risiko arus lebih, serta pengukuran rangkaian kontrol fasa berbasis SCR, TRIAC, dan DIAC. Prosedur pengukuran menekankan pemilihan instrumen dan praktik keselamatan yang sesuai untuk rangkaian yang terhubung ke sumber listrik.</p>

<details>
<summary><h3>A. Rugi Daya dan Batas Suhu Sambungan</h3></summary>
<p><strong>Brief:</strong> Perkiraan rugi daya TRIAC dan pemeriksaan batas suhu menjadi dasar pemilihan pendingin.</p>
<h4>Tujuan</h4>
<p>Menghitung resistansi termal maksimum pendingin ke lingkungan berdasarkan rugi daya dan batas suhu sambungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rugi konduksi TRIAC selama interval hantaran.</li>
<li>Jalur termal dari sambungan semikonduktor ke lingkungan.</li>
<li>Pengaruh suhu lingkungan, antarmuka, dan pemasangan pendingin.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$P_D$ adalah rugi daya dalam watt (W); $T_J$ adalah suhu sambungan dalam derajat Celsius (°C); $T_A$ adalah suhu lingkungan dalam °C; $R_{\theta JC}$, $R_{\theta CS}$, dan $R_{\theta SA}$ masing-masing adalah resistansi termal sambungan-ke-kemasan, kemasan-ke-pendingin, dan pendingin-ke-lingkungan dalam °C/W. Pendekatan rugi konduksi TRIAC dapat menggunakan parameter lembar data $V_{T0}$ dan $r_T$, dengan $P_{\mathrm{cond}}\approx V_{T0}I_{T(\mathrm{AV})}+r_TI_{T(\mathrm{RMS})}^2$; parameter dan batas suhu harus diambil dari lembar data komponen yang dipilih. Sumber: Mohan et al. (2003), Bab 29; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk keadaan tunak, $T_J=T_A+P_D(R_{\theta JC}+R_{\theta CS}+R_{\theta SA})$. Maka, $R_{\theta SA}\lt (T_{J,\max}-T_A)/P_D-R_{\theta JC}-R_{\theta CS}$. Tentukan $P_D$ dari kondisi operasi terburuk, gunakan nilai resistansi termal dari lembar data, lalu sisakan margin terhadap $T_{J,\max}$ karena variasi suhu lingkungan, pemasangan, dan aliran udara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika $T_{J,\max}=125$ °C, $T_A=40$ °C, $P_D=1{,}5$ W, $R_{\theta JC}=2$ °C/W, dan $R_{\theta CS}=0{,}5$ °C/W, batasnya adalah $R_{\theta SA}\lt 85/1{,}5-2{,}5=170/3-5/2=325/6$ °C/W, atau sekitar $54{,}17$ °C/W. Nilai rancangan harus lebih rendah daripada batas tersebut. Latihan: hitung batas $R_{\theta SA}$ jika rugi daya naik menjadi $2$ W dan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada rugi dan jalur termal SCR serta TRIAC dalam kontrol fasa. Topologi konverter lain tidak dibahas; IGBT dibahas di Buku 19, bukan dalam cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan karakteristik hantar perangkat yang diperkenalkan pada bab sebelumnya dan menjadi dasar pemilihan proteksi serta kondisi uji pada subbab B dan E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arus rata-rata sebagai pengganti arus efektif tanpa memeriksa model rugi pada lembar data dapat menghasilkan perkiraan panas yang keliru. Mengabaikan resistansi termal antarmuka juga membuat suhu sambungan terhitung terlalu rendah.</p>
</details>

<details>
<summary><h3>B. Proteksi Arus Lebih dan Arus Latching</h3></summary>
<p><strong>Brief:</strong> Proteksi arus lebih perlu mempertimbangkan batas perangkat, bentuk arus beban, arus awal, dan kemampuan pemutusan pengaman.</p>
<h4>Tujuan</h4>
<p>Menentukan arus operasi beban dan menyusun kriteria pemilihan pengaman yang tidak melampaui batas perangkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perbedaan arus latching, arus holding, dan arus nominal beban.</li>
<li>Peran sekering atau pemutus arus dalam membatasi akibat gangguan.</li>
<li>Koordinasi pengaman dengan arus lonjakan dan karakteristik TRIAC atau SCR.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$I_L$ adalah arus latching, yaitu arus minimum yang diperlukan agar perangkat tetap menghantar setelah sinyal gerbang dilepas; $I_H$ adalah arus holding, yaitu arus minimum untuk mempertahankan keadaan hantar. Keduanya dinyatakan dalam ampere (A) dan nilainya bergantung pada kondisi serta lembar data. $I_{\mathrm{RMS}}$ adalah arus efektif beban dalam A. Sumber: STMicroelectronics, AN440; Littelfuse, Thyristor Design Guide (SCR, TRIAC, DIAC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk beban resistif, arus efektif keadaan tunak dihitung dengan $I_{\mathrm{RMS}}=P/V_{\mathrm{RMS}}$ jika $P$ adalah daya nyata dan tegangan serta daya merujuk pada keadaan operasi yang sama. Bandingkan arus ini dengan batas arus perangkat dan kapasitas hantar jalur. Pilih sekering atau pemutus berdasarkan arus operasi, arus lonjakan, kurva waktu-arus, kapasitas pemutusan, dan koordinasi dengan batas termal perangkat; arus nominal saja tidak cukup untuk menetapkan tipe pengaman. Pastikan pula arus beban setelah pemicuan melampaui $I_L$ agar TRIAC atau SCR tetap menghantar setelah pulsa gerbang berakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Beban resistif $100$ W pada sumber $230$ V efektif menarik $I_{\mathrm{RMS}}=100/230=10/23$ A, yaitu sekitar $0{,}435$ A. Hasil ini adalah arus keadaan tunak, bukan penetapan langsung nilai sekering; arus awal dan kurva waktu-arus tetap harus diperiksa. Latihan: hitung arus efektif beban resistif $150$ W pada $230$ V, lalu sebutkan dua data tambahan yang diperlukan sebelum memilih sekering.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup proteksi arus lebih pada rangkaian kontrol fasa SCR dan TRIAC, termasuk pemeriksaan arus latching. Rancangan proteksi sistem tenaga berskala besar tidak dibahas; IGBT dibahas di Buku 19, bukan dalam cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Arus beban yang dihitung di sini menjadi masukan untuk penilaian rugi daya pada subbab A dan pengukuran arus pada subbab E; pemicuan melalui DIAC dan jaringan RC dibahas dalam bab kontrol fasa sebelumnya.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan $I_L$ dengan $I_H$ mengabaikan perbedaan kondisi saat perangkat mulai dan saat sudah menghantar. Memilih pengaman hanya dari arus nominal tanpa memeriksa arus lonjakan dan kapasitas pemutusan dapat menyebabkan pengaman putus tanpa perlu atau gagal melindungi rangkaian.</p>
</details>

<details>
<summary><h3>C. Pemilihan Pendingin dan Pemeriksaan Termal</h3></summary>
<p><strong>Brief:</strong> Pemilihan pendingin menerjemahkan batas suhu sambungan menjadi persyaratan pemasangan yang dapat diperiksa.</p>
<h4>Tujuan</h4>
<p>Menetapkan batas resistansi termal pendingin dan menyusun pemeriksaan suhu saat rangkaian bekerja.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rantai resistansi termal dan pengaruh mutu kontak mekanis.</li>
<li>Penggunaan senyawa antarmuka termal sesuai petunjuk pabrikan.</li>
<li>Pemeriksaan perubahan suhu setelah kondisi tunak tercapai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$R_{\theta JA}$ adalah resistansi termal sambungan-ke-lingkungan dalam °C/W; untuk susunan dengan pendingin, pendekatannya ialah $R_{\theta JA}=R_{\theta JC}+R_{\theta CS}+R_{\theta SA}$. $T_C$ adalah suhu kemasan dalam °C. Nilai resistansi termal dan cara pemasangan harus mengikuti lembar data perangkat serta pendingin. Sumber: Mohan et al. (2003), Bab 29; STMicroelectronics, AN440.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan $T_J=T_A+P_DR_{\theta JA}$ sebagai pemeriksaan awal untuk keadaan tunak. Hitung batas $R_{\theta SA}$ dengan persamaan pada subbab A, lalu pilih pendingin dengan nilai resistansi termal lebih rendah daripada batas itu. Pasang perangkat dengan tekanan dan antarmuka sesuai spesifikasi, ukur suhu setelah sistem mencapai keadaan tunak, dan periksa bahwa estimasi suhu sambungan tetap di bawah batas lembar data dengan margin rancangan yang memadai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan $P_D=2$ W, $T_A=35$ °C, $R_{\theta JC}=2$ °C/W, dan $R_{\theta CS}=0{,}5$ °C/W, serta $T_{J,\max}=125$ °C, diperoleh $R_{\theta SA}\lt (125-35)/2-2-0{,}5=42{,}5$ °C/W. Latihan: hitung $T_J$ jika pendingin yang dipasang memiliki $R_{\theta SA}=30$ °C/W dengan parameter lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya adalah pendinginan SCR dan TRIAC pada aplikasi kontrol fasa. Pemilihan pendingin untuk jenis semikonduktor lain tidak dibahas; IGBT dibahas di Buku 19, bukan dalam cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengubah perhitungan rugi daya subbab A menjadi keputusan pendinginan dan melengkapi pemeriksaan keselamatan sebelum pengujian pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap suhu kemasan sama dengan suhu sambungan mengabaikan jatuh suhu pada resistansi termal sambungan-ke-kemasan. Memasang pendingin dengan kontak longgar atau permukaan tidak sesuai dapat menaikkan resistansi termal aktual.</p>
</details>

<details>
<summary><h3>D. Sudut Penyalaan dan Tegangan Keluaran Kontrol Fasa</h3></summary>
<p><strong>Brief:</strong> Hubungan sudut penyalaan dengan tegangan efektif membantu memeriksa hasil rangkaian pemicu RC dan DIAC pada beban resistif.</p>
<h4>Tujuan</h4>
<p>Menghitung tegangan efektif keluaran ideal pada satu sudut penyalaan dan mengaitkannya dengan pengukuran bentuk gelombang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut penyalaan TRIAC dalam setiap setengah siklus.</li>
<li>Hubungan sudut penyalaan dengan tegangan efektif beban resistif.</li>
<li>Perbedaan hasil ideal dengan gelombang nyata akibat beban dan komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$\alpha$ adalah sudut penyalaan dalam radian; $V_S$ adalah tegangan sumber efektif dalam volt (V); $V_O$ adalah tegangan keluaran efektif pada beban resistif dalam V. Untuk sumber sinusoidal dan kendali simetris ideal, dengan beban resistif, $V_O=V_S\sqrt{(\pi-\alpha+\sin 2\alpha/2)/\pi}$ untuk $0\leq\alpha\leq\pi$. Sumber: Mohan et al. (2003), Bab 29; Hart (2011), Power Electronics.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan sudut penyalaan dari posisi awal setengah siklus sampai saat arus gerbang memicu TRIAC. Masukkan $\alpha$ ke persamaan untuk memperoleh nilai ideal, kemudian bandingkan dengan tegangan efektif terukur. Pada rangkaian RC-DIAC, pemicuan kedua polaritas dan kesimetrisan sudut penyalaan perlu diperiksa; komponen nyata dapat menyebabkan penyimpangan dari model ideal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk $V_S=230$ V dan $\alpha=\pi/2$, berlaku $\sin(2\alpha)=0$, sehingga $V_O=230\sqrt{(\pi-\pi/2)/\pi}=230/\sqrt{2}=115\sqrt{2}$ V, sekitar $162{,}6$ V. Latihan: hitung tegangan efektif ideal untuk $V_S=230$ V dan $\alpha=\pi/3$ dengan persamaan yang diberikan.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan berlaku untuk kendali fasa simetris ideal dengan TRIAC dan beban resistif. Beban induktif, distorsi terperinci, dan rancangan pengendali berbasis perangkat lain berada di luar fokus; IGBT dibahas di Buku 19, bukan dalam cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan rangkaian pemicu RC-DIAC dan pemicuan TRIAC yang dipelajari sebelumnya dengan prosedur pengamatan tegangan pada subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan sudut dalam derajat pada persamaan yang mengharuskan radian menghasilkan nilai yang salah. Menganggap keluaran beban nyata selalu sama dengan model resistif ideal mengabaikan karakteristik beban dan ketidaksimetrisan pemicuan.</p>
</details>

<details>
<summary><h3>E. Pengukuran Laboratorium dan Keselamatan Uji</h3></summary>
<p><strong>Brief:</strong> Pengukuran rangkaian kontrol fasa harus menggabungkan pembacaan gelombang, arus, dan kondisi termal dengan metode yang aman.</p>
<h4>Tujuan</h4>
<p>Menyusun urutan pengukuran tegangan, arus, sudut penyalaan, dan suhu tanpa menghubungkan alat ukur secara tidak aman ke rangkaian bertegangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pemilihan alat ukur dengan kategori dan batas tegangan yang sesuai.</li>
<li>Pengamatan sudut penyalaan dan kesimetrian gelombang kedua polaritas.</li>
<li>Pencatatan arus beban serta suhu setelah kondisi tunak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>$V_{\mathrm{RMS}}$ adalah tegangan efektif dalam volt; $I_{\mathrm{RMS}}$ adalah arus efektif dalam ampere; $\alpha_+$ dan $\alpha_-$ adalah sudut penyalaan pada masing-masing polaritas dalam radian; $T_C$ adalah suhu kemasan dalam °C. Sumber: STMicroelectronics, AN440; IEC 61000-3-2 (2018), untuk batas emisi arus harmonik yang relevan pada peralatan dalam ruang lingkup standar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matikan dan lepaskan rangkaian dari sumber sebelum mengubah sambungan. Gunakan instrumen, probe, dan metode pengukuran yang memiliki kategori keselamatan serta batas tegangan sesuai titik uji; rangkaian yang terhubung ke listrik tidak boleh diukur dengan osiloskop berarde melalui sambungan yang dapat menghubungkan titik bertegangan ke bumi. Gunakan probe diferensial yang berperingkat sesuai atau metode ukur terisolasi yang dirancang untuk pengujian tersebut. Catat $V_{\mathrm{RMS}}$, $I_{\mathrm{RMS}}$, $\alpha_+$, $\alpha_-$, dan $T_C$; periksa kesesuaian sudut penyalaan dan suhu dengan rancangan. Pengukuran laboratorium bukan pengganti uji kepatuhan harmonik menurut IEC 61000-3-2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pengamatan aman menunjukkan $\alpha_+=1{,}20$ rad dan $\alpha_-=1{,}24$ rad, selisihnya adalah $|\alpha_+-\alpha_-|=0{,}04$ rad. Catat selisih tersebut sebagai indikasi ketidaksimetrian untuk pemeriksaan rangkaian pemicu dan komponen; nilai ini sendiri tidak menetapkan lulus atau gagal. Latihan: buat tabel pencatatan untuk tegangan sumber, $V_{\mathrm{RMS}}$, $I_{\mathrm{RMS}}$, kedua sudut penyalaan, dan $T_C$.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengukuran laboratorium pada rangkaian kontrol fasa SCR dan TRIAC serta pengamatan pemicuan DIAC. Pengujian kepatuhan formal memerlukan metode dan peralatan yang ditentukan standar; IGBT dibahas di Buku 19, bukan dalam cakupan bab ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menguji hasil perhitungan termal dan proteksi pada subbab A sampai C serta mengamati keluaran kontrol fasa yang dianalisis pada subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Menghubungkan klip bumi osiloskop ke titik rangkaian bertegangan dapat menimbulkan hubung singkat dan bahaya sengatan. Menganggap selisih sudut pemicuan kecil membuktikan keselamatan termal atau kepatuhan harmonik mencampuradukkan pengukuran yang berbeda.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>

<ul>
<li>Rashid, M. H. (2014). Power Electronics: Devices, Circuits, and Applications (4th ed.). Pearson. ISBN 978-0-13-312590-0.</li>
<li>Hart, D. W. (2011). Power Electronics. McGraw-Hill. ISBN 978-0-07-338067-4.</li>
<li>Mohan, N., Undeland, T. M., & Robbins, W. P. (2003). Power Electronics: Converters, Applications, and Design (3rd ed.). John Wiley & Sons. ISBN 978-0-471-22693-2.</li>
<li>Bimbhra, P. S. (2012). Power Electronics (5th ed.). Khanna Publishers. ISBN 978-81-7409-279-3.</li>
<li>STMicroelectronics. Application Note AN3168: RC snubber circuit design for TRIACs.</li>
<li>STMicroelectronics. Application Note AN440: Characteristics of SCRs and TRIACs.</li>
<li>Littelfuse. Thyristor Design Guide (SCR, TRIAC, DIAC).</li>
<li>IEC 61000-3-2 (2018). Electromagnetic compatibility (EMC) — Part 3-2: Limits for harmonic current emissions.</li>
</ul>
