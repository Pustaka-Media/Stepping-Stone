<h1>Manajemen Termal: Heatsink dan Proteksi Thermal</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Thermal resistance (R_th); heatsink sizing; thermal interface material; NTC thermistor protection; thermal shutdown. TIDAK membahas refrigerasi (dibahas di bidang 02 TEKNIK MESIN, rumpun Refrigerasi dan Tata Udara)</p>


<details>
<summary><h2>Bab 1: Peta Masalah Termal dalam Elektronika Daya</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memetakan alasan keandalan semikonduktor daya bergantung langsung pada temperatur sambungan, menghubungkan disipasi daya dengan anggaran termal sistem, serta menegaskan batas cakupan manajemen termal pasif dan aktif udara tanpa masuk ke sistem refrigerasi.</p>

  <details>
  <summary><h3>A. Hubungan temperatur sambungan dan laju kegagalan semikonduktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor percepatan degradasi termal menggunakan persamaan Arrhenius untuk mengevaluasi dampak kenaikan temperatur operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep energi aktivasi mekanisme kegagalan semikonduktor</li>
    <li>Kenaikan temperatur terhadap masa pakai kapasitor dan sambungan</li>
    <li>Margin operasi di bawah temperatur maksimum lembar data</li>
    <li>Rujukan: JEDEC JEP122H; Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur sambungan ($T_j$, satuan °C atau K), energi aktivasi ($E_a$, satuan eV), konstanta Boltzmann ($k_B = 8{,}617 \times 10^{-5}\text{ eV/K}$), serta faktor akselerasi termal ($AF$, tanpa dimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi Arrhenius $AF = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]$ dengan $T_1, T_2$ dalam Kelvin ($T_K = T_C + 273{,}15$). Prosedur: tentukan temperatur uji dan operasi, konversi ke Kelvin, hitung selisih kebalikan temperatur, lalu eksponensialkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $E_a = 0{,}7\text{ eV}$, $T_1 = 85\text{ °C}$ ($358{,}15\text{ K}$), dan $T_2 = 125\text{ °C}$ ($398{,}15\text{ K}$), faktor akselerasi ialah $AF = \exp\left[\frac{0{,}7}{8{,}617\times 10^{-5}}\left(\frac{1}{358{,}15} - \frac{1}{398{,}15}\right)\right] = 9.76$. Latihan: hitung ulang jika $T_2 = 105\text{ °C}$ dan bandingkan penurunan risikonya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas model percepatan termal dasar untuk keandalan komponen elektronika daya; tidak membahas uji siklus getaran mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi penetapan target $T_j$ pada Bab 9 dan validasi proteksi suhu pada Bab 20–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan temperatur dalam derajat Celsius langsung ke persamaan Arrhenius sehingga menghasilkan nilai eksponensial yang salah total.</p>
  </details>

  <details>
  <summary><h3>B. Rantai aliran panas dari cip ke udara sekitar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh simpul temperatur utama dari sambungan semikonduktor hingga udara lingkungan pada modul berheatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan jalur panas: die, solder, casing, TIM, heatsink, udara</li>
    <li>Perbedaan jalur dominan paket through-hole dan SMD</li>
    <li>Definisi temperatur ambien lokal di dalam penutup alat</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024), Semiconductor and IC Package Thermal Metrics</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpul temperatur sambungan ($T_j$), casing ($T_c$), permukaan heatsink ($T_s$), dan ambien lokal ($T_a$), seluruhnya dalam satuan °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun diagram seri satu dimensi $T_j \to T_c \to T_s \to T_a$ dengan kenaikan total $\Delta T_{ja} = T_j - T_a = P_d (R_{\theta JC} + R_{\theta CS} + R_{\theta SA})$. Identifikasi tahanan terbesar sebagai prioritas perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika MOSFET melepas $P_d = 12\text{ W}$ dengan $R_{\theta JC}=1{,}5\text{ °C/W}$, $R_{\theta CS}=0{,}4\text{ °C/W}$, dan $R_{\theta SA}=4{,}5\text{ °C/W}$ pada $T_a=40\text{ °C}$, maka $\Delta T_{ja} = 12\times 6{,}4 = 76{,}8\text{ °C}$ dan $T_j = 116{,}8\text{ °C}$. Latihan: tentukan persentase penurunan suhu di setiap segmen.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi analisis pada jalur panas konduksi-konveksi menuju udara; tidak membahas pendinginan siklus uap refrigerasi.</p>

  <h4>Keterkaitan</h4>
  <p>Diterjemahkan secara formal menjadi jaringan resistansi termal pada Bab 4 dan ukuran heatsink pada Bab 12–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu ruangan laboratorium $25\text{ °C}$ sebagai $T_a$ padahal suhu internal kotak penutup mencapai $50\text{ °C}$.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi metode manajemen termal pasif dan aktif udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi pendinginan yang proporsional berdasarkan kerapatan daya dan batasan ukuran penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendinginan alami melalui bidang tembaga PCB</li>
    <li>Pendinginan pasif heatsink ekstrusi atau sirip pin</li>
    <li>Pendinginan paksa menggunakan kipas dan saluran udara</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan fluks panas ($q'' = P_d / A$, satuan $\text{W/m}^2$ atau $\text{W/cm}^2$) dan koefisien perpindahan panas efektif ($h_{eff}$, satuan $\text{W/(m}^2\cdot\text{K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $q'' = P_d / A_s$; bandingkan dengan rentang praktis: konveksi alami ($h \approx 5\text{–}10\text{ W/(m}^2\cdot\text{K)}$), konveksi paksa udara ($h \approx 30\text{–}150\text{ W/(m}^2\cdot\text{K)}$). Pilih metode yang menjaga $\Delta T$ dalam anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk disipasi $P_d = 15\text{ W}$ pada pelat heatsink $0{,}01\text{ m}^2$ ($100\text{ cm}^2$), fluks panas ialah $q'' = 15 / 0{,}01 = 1500\text{ W/m}^2$. Dengan konveksi alami $h = 8\text{ W/(m}^2\cdot\text{K)}$, kenaikan suhu sekitar $1500/8 = 187{,}5\text{ °C}$ (tidak layak); perlu luas lebih besar atau kipas. Latihan: hitung luas minimum agar $\Delta T \le 50\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pendinginan berbasis kompresor refrigerasi atau penukar kalor fase uap industri.</p>

  <h4>Keterkaitan</h4>
  <p>Dirinci lebih lanjut pada Bab 13 (konveksi alami), Bab 14 (konveksi paksa), dan Bab 16 (termal PCB).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih heatsink kecil berongga rapat untuk konveksi alami sehingga menghambat aliran udara naik.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan pengendalian suhu pasif dan proteksi aktif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran heatsink dalam menjaga suhu normal dan peran rangkaian proteksi saat terjadi kondisi gangguan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi heatsink untuk keseimbangan termal kontinu</li>
    <li>Fungsi termistor NTC untuk pemantauan dan derating</li>
    <li>Fungsi thermal shutdown (TSD) sebagai jaring pengaman akhir</li>
    <li>Rujukan: TDK Electronics (2023), NTC Thermistors Application Notes</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur derating ($T_{der}$), ambang peringatan ($T_{warn}$), dan ambang pemutusan darurat ($T_{TSD}$), seluruhnya dalam °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan hierarki ambang monoton: $T_{j,norm} \lt T_{warn} \lt T_{der} \lt T_{TSD} \lt T_{j,max}$. Hitung jarak margin minimal $10\text{–}15\text{ °C}$ antar-tingkat agar tidak terjadi pemicuan palsu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk perangkat dengan $T_{j,max}=150\text{ °C}$, desain menetapkan $T_{j,norm}=110\text{ °C}$, $T_{warn}=125\text{ °C}$, $T_{der}=130\text{ °C}$, dan $T_{TSD}=145\text{ °C}$. Margin aman antara operasi normal dan batas absolut adalah $40\text{ °C}$. Latihan: susun ulang ambang jika $T_{j,max}=125\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada proteksi elektronik lokal berbasis sensor suhu; tidak membahas sistem pemadam kebakaran ruangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung untuk Bab 17–21 mengenai NTC, histeresis, dan TSD internal IC.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan thermal shutdown sebagai pengatur daya normal sehingga perangkat berosilasi nyala-mati terus-menerus.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja iteratif desain termal produk elektronika daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja desain termal dari estimasi rugi hingga validasi prototipe fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi rugi daya kasus terburuk</li>
    <li>Perhitungan jaringan termal dan pemilihan komponen</li>
    <li>Integrasi proteksi NTC serta tata letak PCB</li>
    <li>Rujukan: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi daya terburuk ($P_{d,max}$, W), temperatur lingkungan maksimum ($T_{a,max}$, °C), dan margin verifikasi ($\Delta T_{margin}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan 5 tahap: (1) hitung $P_{d,max}$, (2) tentukan $R_{\theta SA,max}$, (3) pilih heatsink dan TIM, (4) rancang proteksi NTC/TSD, (5) validasi suhu aktual dengan termokopel dan kamera termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada catu daya 24 V/5 A efisiensi 92%, rugi total adalah $P_{d,max} = 120 \times (1/0{,}92 - 1) = 10{,}43\text{ W}$. Jika 60% panas terkumpul pada MOSFET ($6{,}26\text{ W}$), desain termal harus dihitung untuk nilai tersebut pada $T_{a,max}$. Latihan: hitung ulang jika efisiensi turun ke 88%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tahap desain elektrik dan mekanik elektronik; tidak mencakup audit energi gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan keseluruhan menuju studi kasus akhir di Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung desain termal menggunakan rugi daya beban nominal tanpa memasukkan rugi lonjakan awal atau efisiensi terburuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Mekanisme Perpindahan Panas: Konduksi, Konveksi, dan Radiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun dasar fisika kuantitatif ketiga mekanisme perpindahan panas dalam elektronika daya sehingga pembaca mampu menghitung laju pelepasan kalor tanpa bergantung pada aturan praktis semata.</p>

  <details>
  <summary><h3>A. Hukum Fourier untuk konduksi termal satu dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi konduksi pelat datar dan mengevaluasi pengaruh konduktivitas bahan terhadap beda suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas termal aluminium, tembaga, FR-4, dan silikon</li>
    <li>Gradien temperatur linier pada penampang seragam</li>
    <li>Resistansi konduksi lapisan majemuk seri</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran panas ($Q$, W), konduktivitas termal ($k$, $\text{W/(m}\cdot\text{K)}$), tebal lapisan ($L$, m), dan luas penampang ($A$, $\text{m}^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum Fourier $Q = kA\frac{\Delta T}{L}$ sehingga resistansi konduksi adalah $R_{\theta,cond} = \frac{L}{kA}$. Untuk beberapa lapisan seri, jumlahkan setiap $R_{\theta,i}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat penyebar tembaga ($k=385\text{ W/(m}\cdot\text{K)}$) tebal $L=2\text{ mm}$ ($0{,}002\text{ m}$) luas $A=4\text{ cm}^2$ ($4\times 10^{-4}\text{ m}^2$) memiliki $R_{\theta,cond} = 0{,}002 / (385 \times 4\times 10^{-4}) = 0{,}0130\text{ °C/W}$. Jika diganti FR-4 ($k=0{,}3\text{ W/(m}\cdot\text{K)}$), nilai melonjak ke $16{,}67\text{ °C/W}$. Latihan: hitung untuk aluminium 6061 ($k=167\text{ W/(m}\cdot\text{K)}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi konduksi satu dimensi tunak tanpa pembangkitan panas internal.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menganalisis TIM (Bab 10), pelat heatsink (Bab 12), dan vias PCB (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan milimeter pada tebal dengan sentimeter persegi pada luas tanpa konversi ke meter.</p>
  </details>

  <details>
  <summary><h3>B. Hukum pendinginan Newton untuk konveksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya buang konveksi dari permukaan heatsink berdasarkan koefisien perpindahan panas dan luas efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh kecepatan udara terhadap koefisien konveksi</li>
    <li>Perbedaan lapisan batas laminar dan turbulen</li>
    <li>Luas permukaan basah heatsink</li>
    <li>Rujukan: Incropera et al. (2007), Introduction to Heat Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien konveksi ($h$, $\text{W/(m}^2\cdot\text{K)}$), luas permukaan ($A_s$, $\text{m}^2$), suhu permukaan ($T_s$), dan suhu udara bebas ($T_a$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung laju konveksi $Q_{conv} = h A_s (T_s - T_a)$ dan resistansi konveksi $R_{\theta,conv} = \frac{1}{h A_s}$. Pastikan luas sirip dikoreksi dengan efisiensi sirip bila sirip panjang dan tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink dengan luas efektif $A_s = 0{,}045\text{ m}^2$ pada konveksi alami ($h = 7{,}5\text{ W/(m}^2\cdot\text{K)}$) memiliki $R_{\theta,conv} = 1/(7{,}5\times 0{,}045) = 2{,}96\text{ °C/W}$. Untuk beda suhu $40\text{ °C}$, daya terbuang ialah $Q_{conv} = 40/2{,}96 = 13{,}5\text{ W}$. Latihan: hitung $Q_{conv}$ jika $h$ naik menjadi $35\text{ W/(m}^2\cdot\text{K)}$ karena kipas.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan koefisien rata-rata permukaan; tidak membahas simulasi CFD turbulensi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan jarak sirip (Bab 13) dan ukuran kipas (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan nilai $h$ konstan untuk semua posisi sirip padahal ruang sempit menurunkan $h$.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Stefan-Boltzmann untuk radiasi termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontribusi pelepasan panas melalui radiasi inframerah dan mengonversinya menjadi koefisien radiasi setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Emisivitas permukaan aluminium polos versus anodisasi hitam</li>
    <li>Pengaruh faktor pandang antar-sirip heatsink</li>
    <li>Signifikansi radiasi pada kondisi tanpa kipas</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas ($\varepsilon$, 0 hingga 1), konstanta Stefan-Boltzmann ($\sigma = 5{,}67 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$), suhu permukaan ($T_s$, K), dan lingkungan ($T_a$, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $Q_{rad} = \varepsilon \sigma A_{rad} (T_s^4 - T_a^4)$ atau koefisien linearisasi $h_r = \varepsilon \sigma (T_s + T_a)(T_s^2 + T_a^2)$ agar dapat dijumlahkan langsung dengan $h_{conv}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\varepsilon = 0{,}85$, $T_s = 80\text{ °C}$ ($353{,}15\text{ K}$), dan $T_a = 25\text{ °C}$ ($298{,}15\text{ K}$), maka $h_r = 0{,}85 \times 5{,}67\times 10^{-8} \times (353{,}15+298{,}15)(353{,}15^2+298{,}15^2) = 6.71\text{ W/(m}^2\cdot\text{K)}$. Latihan: bandingkan jika heatsink aluminium mengilap ($\varepsilon=0{,}08$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada radiasi permukaan luar; efek pantulan multi-dinding disederhanakan memakai faktor pandang.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada Bab 15 terkait pemilihan warna dan pelapisan anodisasi heatsink.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai derajat Celsius dalam suku pangkat empat $T_s^4 - T_a^4$.</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi paralel konveksi dan radiasi pada permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi permukaan total heatsink sebagai gabungan paralel antara jalur konveksi dan radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian paralel $R_{\theta,conv} \parallel R_{\theta,rad}$</li>
    <li>Proporsi pelepasan radiasi pada konveksi alami</li>
    <li>Berkurangnya porsi radiasi saat aliran paksa tinggi</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi konveksi ($R_{\theta,conv}$), resistansi radiasi ($R_{\theta,rad}$), dan resistansi total permukaan-ke-ambien ($R_{\theta SA}$, °C/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\theta SA} = \frac{1}{h_{conv}A_s + h_r A_{rad}}$. Jika $A_s = A_{rad}$ (pelat datar), cukup gunakan $R_{\theta SA} = \frac{1}{(h_{conv}+h_r)A_s}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelat vertikal $A_s = A_{rad} = 0{,}02\text{ m}^2$ dengan $h_{conv}=6{,}5$ dan $h_r=5{,}5\text{ W/(m}^2\cdot\text{K)}$ menghasilkan $R_{\theta SA} = 1/(12\times 0{,}02) = 4{,}17\text{ °C/W}$. Radiasi menyumbang $5{,}5/12 = 45{,}8\%$ pembuangan panas. Latihan: hitung ulang jika kipas menaikkan $h_{conv}$ menjadi $45\text{ W/(m}^2\cdot\text{K)}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk estimasi orde pertama pada pelat atau amplop luar heatsink.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat perhitungan dimensi pada Bab 12 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan luas total semua sirip sebagai $A_{rad}$ tanpa menyadari sirip bagian dalam saling melihat sesamanya.</p>
  </details>

  <details>
  <summary><h3>E. Bilangan tak berdimensi: Nusselt, Rayleigh, Reynolds, dan Prandtl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah aliran pendingin termasuk konveksi alami atau paksa menggunakan rasio parameter tak berdimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan Reynolds untuk penentuan rezim aliran</li>
    <li>Bilangan Rayleigh untuk kekuatan gaya apung alami</li>
    <li>Bilangan Nusselt sebagai jembatan ke nilai $h$</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Nusselt ($Nu = hL_c/k_f$), Reynolds ($Re = vL_c/\nu$), Prandtl ($Pr$), dan Grashof/Rayleigh ($Ra = Gr\cdot Pr$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $Re$ dari kecepatan udara $v$ dan panjang karakteristik $L_c$; konversi $Nu$ menjadi koefisien konveksi melalui $h = \frac{Nu \cdot k_f}{L_c}$ dengan konduktivitas udara $k_f \approx 0{,}026\text{ W/(m}\cdot\text{K)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aliran udara $v = 2{,}5\text{ m/s}$ melewati sirip sepanjang $L_c = 0{,}10\text{ m}$ dengan viskositas kinematik udara $\nu = 1{,}6\times 10^{-5}\text{ m}^2/\text{s}$ memberi $Re = 2{,}5\times 0{,}10 / 1{,}6\times 10^{-5} = 15.625$ (laminar pada pelat datar). Latihan: hitung $h$ jika korelasi menghasilkan $Nu = 82$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual dan rumus kunci untuk desain heatsink tanpa derivasi persamaan Navier-Stokes penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung korelasi empiris Elenbaas pada Bab 13 dan kurva aliran pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan panjang tebal pelat alih-alih arah sejajar aliran udara sebagai panjang karakteristik $L_c$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sumber Disipasi Daya pada Semikonduktor dan Komponen Pasif</h2></summary>

<p><strong>Catatan:</strong> Sebelum menentukan ukuran heatsink atau proteksi thermal, insinyur harus menghitung secara akurat berapa watt energi yang berubah menjadi panas pada setiap komponen di bawah kondisi kerja terburuk.</p>

  <details>
  <summary><h3>A. Rugi konduksi dan pensaklaran pada MOSFET daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung disipasi total MOSFET menggunakan $R_{DS(on)}$ pada suhu operasi tinggi dan rugi transisi pensaklaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan $R_{DS(on)}$ terhadap temperatur sambungan</li>
    <li>Rugi pensaklaran tumpang-tindih tegangan dan arus</li>
    <li>Rugi kapasitansi keluaran $C_{oss}$</li>
    <li>Rujukan: Infineon Application Note AN-9010; Erickson &amp; Maksimović (2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus efektif ($I_{rms}$, A), resistansi aktif pada suhu panas ($R_{DS(on),hot}$, $\Omega$), waktu naik/turun ($t_r, t_f$, s), dan frekuensi pensaklaran ($f_s$, Hz).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_{cond} = I_{rms}^2 R_{DS(on),hot}$ dan $P_{sw} \approx \frac{1}{2} V_{DS} I_D (t_r + t_f) f_s$. Jumlahkan $P_{tot} = P_{cond} + P_{sw} + P_{gate}$ sebagai input termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MOSFET dengan $I_{rms}=8\text{ A}$, $R_{DS(on),25°C}=20\text{ m}\Omega$ (faktor suhu $1{,}6\times$ di $125\text{ °C}$ menjadi $32\text{ m}\Omega$), $V_{DS}=48\text{ V}$, $I_D=10\text{ A}$, $t_r+t_f=40\text{ ns}$, $f_s=100\text{ kHz}$: $P_{cond}=64\times 0{,}032=2{,}05\text{ W}$ dan $P_{sw}=0{,}5\times 48\times 10\times 40\times 10^{-9}\times 10^5=0{,}96\text{ W}$, total $3{,}01\text{ W}$. Latihan: hitung ulang jika $f_s$ dinaikkan ke $250\text{ kHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan rugi dioda tubuh dalam penyearahan sinkron sederhana; dibahas khusus pada subbab berikut.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai $P_{tot}$ menjadi input langsung persamaan anggaran termal di Bab 4 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai tipikal $R_{DS(on)}$ pada $25\text{ °C}$ yang memicu fenomena runaway termal karena resistansi aktual jauh lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Rugi konduksi dan pemulihan balik pada dioda daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panas pada dioda Schottky dan dioda cepat akibat jatuh tegangan maju serta muatan pemulihan balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model linier $V_F = V_{to} + I_F R_d$</li>
    <li>Pengaruh arus rata-rata versus arus RMS</li>
    <li>Rugi pemulihan balik ($Q_{rr}$) pada frekuensi tinggi</li>
    <li>Rujukan: Hart (2011), Power Electronics</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan ambang ($V_{to}$, V), resistansi dinamis ($R_d$, $\Omega$), arus maju rata-rata ($I_{avg}$, A), dan muatan pemulihan balik ($Q_{rr}$, C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $P_D = V_{to} I_{avg} + R_d I_{rms}^2 + Q_{rr} V_R f_s$. Untuk dioda Schottky, suku $Q_{rr}$ kecil namun arus bocor balik suhu tinggi ($I_R V_R$) wajib diperhitungkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dioda dengan $V_{to}=0{,}55\text{ V}$, $R_d=0{,}03\text{ }\Omega$, $I_{avg}=5\text{ A}$, $I_{rms}=7{,}1\text{ A}$, $Q_{rr}=35\text{ nC}$, $V_R=60\text{ V}$, dan $f_s=100\text{ kHz}$ melepas $P_D = 2{,}75 + 1{,}51 + 0{,}21 = 4{,}47\text{ W}$. Latihan: hitung dampak kenaikan suhu terhadap arus bocor Schottky.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada estimasi rugi rata-rata satu siklus pensaklaran tunak.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung heatsink dioda penyearah dan perbandingan termal pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti arus rata-rata dan arus RMS pada formula resistansi dinamis $R_d$.</p>
  </details>

  <details>
  <summary><h3>C. Disipasi daya pada regulator linier dan penguat kelas AB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi panas kontinu pada rangkaian linier sebagai fungsi selisih tegangan masukan-keluaran dan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakpekaan efisiensi terhadap frekuensi pensaklaran</li>
    <li>Skenario beban puncak versus beban hubung singkat</li>
    <li>Derating daya berdasarkan kemasan TO-220 dan DPAK</li>
    <li>Rujukan: Texas Instruments LM317 / TPS7A4501 Datasheet &amp; SPRA953D (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan masukan maksimum ($V_{in,max}$, V), tegangan keluaran ($V_{out}$, V), arus beban ($I_{out}$, A), dan arus diam ($I_q$, A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $P_d = (V_{in,max} - V_{out}) I_{out} + V_{in,max} I_q$. Evaluasi pada kombinasi $V_{in}$ tertinggi dan $I_{out}$ maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Regulator linier 12 V ke 5 V pada $I_{out} = 1{,}2\text{ A}$ ($I_q = 5\text{ mA}$) mendisipasi $P_d = (12-5)\times 1{,}2 + 12\times 0{,}005 = 8{,}46\text{ W}$. Bila efisiensi hanya $41{,}7\%$, maka $58{,}3\%$ daya berubah menjadi panas. Latihan: hitung daya saat $V_{in}$ naik menjadi $15\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas estimasi disipasi panas; tidak membahas kompensasi loop umpan balik regulator.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh klasik untuk perhitungan cepat heatsink pada Bab 9 dan proteksi TSD pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan daya saat kondisi awal pengisian kapasitor keluaran atau gangguan beban.</p>
  </details>

  <details>
  <summary><h3>D. Rugi tembaga dan inti pada induktor serta transformator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan disipasi gulungan DC/AC dan rugi inti magnetik untuk menentukan kebutuhan jarak rambat panas ke semikonduktor sekitar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tembaga akibat DCR dan efek kulit</li>
    <li>Persamaan Steinmetz empiris untuk rugi inti</li>
    <li>Kopling panas induktor ke bidang tembaga PCB</li>
    <li>Rujukan: Mohan, Undeland, &amp; Robbins (2003), Power Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi seri DC ($R_{DC}$, $\Omega$), arus RMS ($I_{rms}$, A), dan kerapatan rugi inti ($P_v$, $\text{W/m}^3$) dengan volume inti ($V_e$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_{cu} = I_{rms}^2 R_{DC,hot}$ dan $P_{fe} = k f_s^\alpha B_{pk}^\beta V_e$ (dari lembar data inti ferit). Total panas magnetik adalah $P_{mag} = P_{cu} + P_{fe}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Induktor dengan $R_{DC}=25\text{ m}\Omega$ pada $25\text{ °C}$ ($31\text{ m}\Omega$ di $85\text{ °C}$), $I_{rms}=6\text{ A}$, dan rugi inti terukur $0{,}65\text{ W}$ memiliki $P_{mag} = 36\times 0{,}031 + 0{,}65 = 1{,}77\text{ W}$. Latihan: hitung kenaikan temperatur jika $R_{\theta,ind}=28\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan lilitan magnetik mendetail; hanya berfokus pada beban panas yang dihasilkannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan jarak komponen magnetik terhadap sensor NTC pada Bab 17 dan tata letak PCB Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan termistor NTC terlalu jauh dari inti ferit atau terlalu dekat dengan sumber radiasi asing.</p>
  </details>

  <details>
  <summary><h3>E. Rugi ESR pada kapasitor daya dan batas suhu elektrolitik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemanasan mandiri kapasitor akibat arus riak serta memperkirakan umur layanan berdasarkan aturan penurunan suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh arus riak terhadap rugi $I^2 \cdot ESR$</li>
    <li>Aturan empiris pelipatan umur setiap penurunan $10\text{ °C}$</li>
    <li>Posisi kapasitor terhadap heatsink panas</li>
    <li>Rujukan: Nichicon / Panasonic Aluminum Electrolytic Capacitor Application Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus riak RMS ($I_{rip}$, A), resistansi seri ekuivalen ($ESR$, $\Omega$), dan umur terukur pada suhu maksimum ($L_0$, jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_{cap} = I_{rip}^2 \cdot ESR$ dan estimasi umur $L = L_0 \cdot 2^{(T_{max}-T_{op})/10}$. Jaga $T_{op}$ serendah mungkin melalui jarak jauh dari MOSFET panas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitor $470\text{ }\mu\text{F}$ berumur $L_0 = 2000\text{ jam}$ pada $105\text{ °C}$ dengan $ESR=0{,}12\text{ }\Omega$ dan $I_{rip}=2\text{ A}$ melepas $P_{cap} = 4\times 0{,}12 = 0{,}48\text{ W}$. Bila suhu tubuh aktual $75\text{ °C}$, perkiraan umur menjadi $2000 \times 2^3 = 16.000\text{ jam}$. Latihan: hitung umur jika naik ke $95\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model umur Arrhenius disederhanakan standar pabrikan kapasitor elektrolitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan strategi pemisahan zona panas pada tata letak PCB Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor elektrolitik tepat bersebelahan dengan heatsink aluminium tanpa celah udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analogi Rangkaian Termal dan Resistansi Termal ($R_\theta$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan perpindahan panas menjadi jaringan analogi listrik ekuivalen sehingga hukum Ohm dan Kirchhoff dapat langsung dipakai untuk menyelesaikan struktur pemasangan tunggal maupun ganda.</p>

  <details>
  <summary><h3>A. Tabel korespondensi besaran listrik dan besaran termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan model fisik perpindahan panas ke dalam rangkaian sumber arus, resistor, dan kapasitor termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan daya ke arus dan temperatur ke tegangan</li>
    <li>Konsep kapasitas panas sebagai kapasitor termal</li>
    <li>Hukum Ohm termal $\Delta T = P_d \cdot R_\theta$</li>
    <li>Rujukan: Erickson &amp; Maksimović (2020), Fundamentals of Power Electronics (3rd ed.)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya ($P_d \leftrightarrow I$, W), beda suhu ($\Delta T \leftrightarrow V$, K atau °C), resistansi termal ($R_\theta \leftrightarrow R$, °C/W atau K/W), dan kapasitas panas ($C_\theta \leftrightarrow C$, J/K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi dasar $R_\theta = \frac{T_1 - T_2}{P_d}$. Karena selisih suhu identik dalam K dan °C, nilai $R_\theta$ sama dalam kedua satuan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul daya melepas $18\text{ W}$ dengan suhu permukaan atas $T_1 = 94\text{ °C}$ dan ambien $T_2 = 34\text{ °C}$. Resistansi termal efektifnya ialah $R_\theta = (94-34)/18 = 3{,}33\text{ °C/W}$. Latihan: tentukan $T_1$ bila daya dinaikkan menjadi $24\text{ W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sistem linier yang properti bahannya tidak berubah drastis terhadap temperatur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa matematis utama bagi seluruh Bab 5–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai temperatur absolut dalam °C dengan resistansi termal tanpa mengalikan daya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Rangkaian resistansi termal seri untuk jalur pemasangan tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu di setiap antarmuka komponen tunggal yang terpasang pada heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$</li>
    <li>Metode pembagi suhu di titik casing dan heatsink</li>
    <li>Identifikasi segmen hambatan dominan</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi sambungan-ke-casing ($R_{\theta JC}$), casing-ke-heatsink ($R_{\theta CS}$), dan heatsink-ke-ambien ($R_{\theta SA}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\theta JA,eff} = R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$. Suhu simpul antara diperoleh dari $T_s = T_a + P_d R_{\theta SA}$ dan $T_c = T_s + P_d R_{\theta CS}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P_d = 10\text{ W}$, $T_a = 40\text{ °C}$, $R_{\theta JC} = 1{,}0\text{ °C/W}$, $R_{\theta CS} = 0{,}5\text{ °C/W}$, dan $R_{\theta SA} = 5{,}5\text{ °C/W}$: $T_s = 40 + 55 = 95\text{ °C}$, $T_c = 95 + 5 = 100\text{ °C}$, dan $T_j = 100 + 10 = 110\text{ °C}$. Latihan: evaluasi penurunan $T_j$ jika $R_{\theta CS}$ diperbaiki menjadi $0{,}1\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh daya $P_d$ mengalir melalui jalur heatsink tanpa kebocoran ke kaki PCB.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuat anggaran termal pada Bab 9 dan optimasi TIM pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan $R_{\theta CS}$ sehingga estimasi $T_j$ terlalu optimis beberapa derajat.</p>
  </details>

  <details>
  <summary><h3>C. Rangkaian paralel untuk banyak perangkat pada satu heatsink</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suhu sambungan masing-masing perangkat saat beberapa MOSFET atau dioda berbagi heatsink bersama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi daya total pada cabang $R_{\theta SA}$ bersama</li>
    <li>Perhitungan kenaikan suhu individu masing-masing die</li>
    <li>Ketidakseimbangan suhu akibat daya berbeda</li>
    <li>Rujukan: ON Semiconductor AN-1040, Mounting Considerations for Power Semiconductors (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya tiap perangkat ($P_1, P_2, \dots, P_n$), daya total heatsink ($P_{tot} = \sum P_i$), dan suhu dasar heatsink bersama ($T_s$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: hitung suhu heatsink $T_s = T_a + (\sum_{i=1}^n P_i) R_{\theta SA}$. Langkah 2: hitung suhu tiap sambungan secara terpisah $T_{j,i} = T_s + P_i (R_{\theta JC,i} + R_{\theta CS,i})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua perangkat berbagi heatsink $R_{\theta SA} = 2{,}0\text{ °C/W}$ pada $T_a = 45\text{ °C}$: MOSFET melepas $P_1 = 12\text{ W}$ ($R_{\theta JC}+R_{\theta CS}=1{,}2\text{ °C/W}$) dan dioda melepas $P_2 = 8\text{ W}$ ($R_{\theta JC}+R_{\theta CS}=2{,}0\text{ °C/W}$). Maka $T_s = 45 + 20\times 2{,}0 = 85\text{ °C}$, $T_{j1} = 85 + 14{,}4 = 99{,}4\text{ °C}$, dan $T_{j2} = 85 + 16 = 101\text{ °C}$. Latihan: hitung ulang jika satu perangkat diganti paket ber-$R_{\theta JC}$ lebih kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pelat dasar heatsink bersifat isotermal (penyebaran panas lateral sempurna).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan penting saat membandingkan konfigurasi berbagi heatsink pada Bab 12 dan studi kasus Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $T_{j,i}$ hanya menggunakan daya perangkat itu sendiri di cabang $R_{\theta SA}$ sehingga mengabaikan panas tetangga.</p>
  </details>

  <details>
  <summary><h3>D. Jalur paralel ganda: ke atas (heatsink) dan ke bawah (PCB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi ekuivalen saat panas terbuang melalui dua lintasan paralel dari die menuju ambien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi paralel jalur atas dan jalur papan sirkuit</li>
    <li>Distribusi arus panas sesuai rasio kebalikan resistansi</li>
    <li>Kapan jalur papan tidak dapat diabaikan</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi jalur atas ($R_{\theta,top}$) dan resistansi jalur papan ($R_{\theta,board}$), keduanya dalam °C/W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus paralel $R_{\theta,eq} = \frac{R_{\theta,top} R_{\theta,board}}{R_{\theta,top} + R_{\theta,board}}$. Proporsi panas lewat jalur atas ialah $P_{top} = P_d \frac{R_{\theta,board}}{R_{\theta,top}+R_{\theta,board}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jalur atas memiliki $R_{\theta,top} = 18\text{ °C/W}$ dan jalur bawah lewat PCB memiliki $R_{\theta,board} = 36\text{ °C/W}$, maka $R_{\theta,eq} = (18\times 36)/(18+36) = 12\text{ °C/W}$, dan $66{,}7\%$ panas keluar lewat atas. Latihan: hitung jika ditambahkan thermal via sehingga $R_{\theta,board}$ turun ke $12\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan model dua cabang; jaringan multisimpleks lebih akurat dimodelkan dalam SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan heatsink Bab 12 dan manajemen termal PCB Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan jalur paralel secara linier sehingga mendapatkan estimasi resistansi terlalu besar.</p>
  </details>

  <details>
  <summary><h3>E. Matriks kopling termal antar-sumber panas pada modul padat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan saling-pengaruh temperatur antar dua komponen panas yang terpasang berdekatan pada substrat yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resistansi diri $R_{ii}$ dan kopling silang $R_{ij}$</li>
    <li>Persamaan linear matriks $2\times 2$ untuk dua cip</li>
    <li>Dampak penurunan jarak antar-perangkat</li>
    <li>Rujukan: Nexperia AN11261 (2020), RC Thermal Models</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi diri ($R_{11}, R_{22}$), resistansi kopling ($R_{12} = R_{21}$), dan vektor kenaikan suhu ($\Delta T_1, \Delta T_2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan $\Delta T_1 = R_{11} P_1 + R_{12} P_2$ dan $\Delta T_2 = R_{21} P_1 + R_{22} P_2$. Nilai $R_{12}$ diperoleh melalui uji nyala satu perangkat lalu mengukur suhu perangkat sebelahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua IGBT berdekatan memiliki $R_{11}=R_{22}=1{,}8\text{ °C/W}$ dan $R_{12}=0{,}35\text{ °C/W}$. Bila $P_1=15\text{ W}$ dan $P_2=10\text{ W}$, maka $\Delta T_1 = 27 + 3{,}5 = 30{,}5\text{ °C}$ dan $\Delta T_2 = 5{,}25 + 18 = 23{,}25\text{ °C}$. Latihan: hitung daya maksimum $P_1$ bila $P_2=15\text{ W}$ dan batas $\Delta T_1 \le 40\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sistem linier dua hingga tiga node tanpa perangkat lunak elemen hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke domain waktu (transien) pada Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kopling silang saat merapatkan dua komponen berdaya besar pada satu pelat tembaga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metrik Termal Paket IC Standar JEDEC (RθJA, RθJC, RθJB, ΨJT)</h2></summary>

<p><strong>Catatan:</strong> Salah satu kesalahan paling umum dalam elektronika daya adalah menyalahgunakan angka RθJA pada lembar data sebagai suhu operasi nyata di PCB produksi. Bab ini mengupas definisi standar JEDEC dan penggunaan parameter ΨJT yang tepat.</p>

  <details>
  <summary><h3>A. Definisi dan keterbatasan $R_{\theta JA}$ standar JEDEC JESD51-2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kondisi uji papan JEDEC dan alasan $R_{\theta JA}$ hanya valid untuk perbandingan antar-paket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi uji papan 1s0p versus 2s2p</li>
    <li>Variasi hingga 50% akibat luas tembaga PCB</li>
    <li>Bahaya penggunaan langsung untuk estimasi suhu lapangan</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024); JEDEC JESD51-2 &amp; JESD51-7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi sambungan-ke-ambien standar ($R_{\theta JA}$, °C/W) pada papan uji FR-4 berukuran $76{,}2 \times 114{,}3\text{ mm}$ dengan lingkungan konveksi alami tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus definisi $R_{\theta JA} = \frac{T_j - T_a}{P_d}$. Gunakan angka ini hanya untuk membandingkan kinerja relatif dua paket IC pada kondisi uji yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IC QFN tercantum $R_{\theta JA} = 45\text{ °C/W}$ di papan 2s2p, tetapi dipasang di papan 1-lapis kecil tanpa thermal via sehingga $R_{\theta JA,eff}$ melonjak menjadi $95\text{ °C/W}$. Pada $P_d = 1{,}0\text{ W}$ dan $T_a = 40\text{ °C}$, suhu aktual ialah $135\text{ °C}$ bukan $85\text{ °C}$. Latihan: hitung margin yang hilang akibat perbedaan papan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup standar pengukuran komponen IC elektronik; tidak membahas sertifikasi pendingin gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi pemahaman awal Bab 4 dan menjadi dasar pengukuran lapangan di Bab 6 dan Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $R_{\theta JA}$ adalah konstanta fisik intrinsik paket IC yang berlaku pada segala jenis papan.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan $R_{\theta JC(top)}$ dan $R_{\theta JC(bot)}$ pada pemasangan heatsink</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai $R_{\theta JC}$ yang benar berdasarkan permukaan pemasangan heatsink atau bidang pendingin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran metode cold plate tembaga</li>
    <li>Penggunaan $R_{\theta JC(top)}$ untuk heatsink atas</li>
    <li>Penggunaan $R_{\theta JC(bot)}$ untuk paket exposed pad bawah</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi sambungan-ke-casing atas ($R_{\theta JC(top)}$) dan bawah ($R_{\theta JC(bot)}$) dalam satuan °C/W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $R_{\theta JC(top)}$ bila heatsink menempel di puncak paket (misal QFP/TO-247), atau $R_{\theta JC(bot)}$ bila tab logam bawah disolder ke bidang tembaga PCB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket TO-220 dengan $R_{\theta JC(bot)} = 1{,}2\text{ °C/W}$ dan $P_d = 15\text{ W}$ yang dipasang ke heatsink melalui tab bawah hanya menimbulkan jatuh suhu $\Delta T_{jc} = 15\times 1{,}2 = 18\text{ °C}$. Latihan: bandingkan dengan $R_{\theta JC(top)} = 18\text{ °C/W}$ melewati bodi plastik atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi lembar data; prosedur kalibrasi fisik cold plate dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan segmen pertama dalam sizing heatsink Bab 9 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai $R_{\theta JC(top)}$ plastik ketika perangkat sebenarnya didinginkan dari tab logam belakang.</p>
  </details>

  <details>
  <summary><h3>C. Parameter karakterisasi $\Psi_{JT}$ dan $\Psi_{JB}$ sesuai JESD51-12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan temperatur sambungan nyata di PCB produksi menggunakan suhu permukaan atas IC dan parameter $\Psi_{JT}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $\Psi_{JT}$ bukan resistansi termal murni</li>
    <li>Prosedur pengukuran $T_{top}$ di pusat permukaan paket</li>
    <li>Keunggulan akurasi $\Psi_{JT}$ dibanding $R_{\theta JC}$ di aplikasi nyata</li>
    <li>Rujukan: Richtek AN061; JEDEC JESD51-12 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter karakterisasi sambungan-ke-atas ($\Psi_{JT}$, °C/W), suhu tengah atas paket ($T_{top}$, °C), dan daya disipasi total ($P_d$, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung temperatur sambungan dengan $T_j = T_{top} + P_d \cdot \Psi_{JT}$. Catat bahwa $\Psi_{JT}$ jauh lebih kecil dari $R_{\theta JC(top)}$ karena sebagian besar panas justru mengalir turun ke PCB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IC buck memiliki $\Psi_{JT} = 0{,}8\text{ °C/W}$, $P_d = 2{,}5\text{ W}$, dan pengukuran termokopel tepat di tengah atas paket menunjukkan $T_{top} = 88\text{ °C}$. Maka $T_j = 88 + 2{,}5\times 0{,}8 = 90\text{ °C}$. Latihan: bandingkan jika desainer keliru memakai $R_{\theta JC(top)} = 15\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi papan PCB alami/paksa tanpa heatsink menempel di puncak paket.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung dalam protokol uji prototipe pada Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $T_{top}$ dengan probe besar yang ikut mendinginkan permukaan paket sehingga menurunkan pembacaan $T_{top}$.</p>
  </details>

  <details>
  <summary><h3>D. Resistansi sambungan-ke-papan ($R_{\theta JB}$) untuk paket SMD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan $R_{\theta JB}$ saat merancang pendinginan berbasis bidang tembaga PCB dan thermal via.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi uji papan 2s2p JESD51-8</li>
    <li>Pengukuran temperatur di kaki terminal atau tepi pad</li>
    <li>Perbedaan $R_{\theta JB}$ dengan $\Psi_{JB}$</li>
    <li>Rujukan: Analog Devices (2007), Thermal Characterization of IC Packages</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi sambungan-ke-papan ($R_{\theta JB}$, °C/W), temperatur papan referensi ($T_B$, °C), dan resistansi papan-ke-ambien ($R_{\theta BA}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $T_j = T_B + P_d \cdot R_{\theta JB}$ apabila seluruh panas dominan mengalir ke PCB, atau $T_j = T_B + P_d \cdot \Psi_{JB}$ bila sebagian panas keluar ke udara atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada paket QFN ber-$R_{\theta JB} = 11\text{ °C/W}$ dengan $P_d = 2\text{ W}$ dan suhu papan terukur dekat tab sebesar $T_B = 68\text{ °C}$, estimasi konservatif memberi $T_j = 68 + 22 = 90\text{ °C}$. Latihan: hitung batas atas $T_B$ agar $T_j \le 115\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konfigurasi paket permukaan (SMD).</p>

  <h4>Keterkaitan</h4>
  <p>Diterjemahkan menjadi luas tembaga dan jumlah via pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $T_B$ beberapa sentimeter jauhnya dari kaki IC sehingga gradien lokal terabaikan.</p>
  </details>

  <details>
  <summary><h3>E. Membaca dan mengaudit tabel informasi termal pada lembar data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak seluruh metrik termal penting dan memverifikasi asumsi uji sebelum memasukkannya ke lembar perhitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa standar uji papan pada catatan kaki datasheet</li>
    <li>Identifikasi batas suhu operasi versus suhu penyimpanan</li>
    <li>Konversi angka untuk aliran udara bergerak ($R_{\theta JMA}$)</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai metrik termal ($R_{\theta JA}, R_{\theta JC}, R_{\theta JB}, \Psi_{JT}, \Psi_{JB}$) beserta kondisi uji ($1s0p, 2s2p$, kecepatan udara $v$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) catat tipe kemasan dan jumlah pin, (2) baca catatan kaki jenis papan uji, (3) pilih metrik sesuai jalur panas aktual, (4) cek apakah daya maksimum sudah memperhitungkan $T_{a,max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada datasheet TPS7A4501 TO-263 tertulis $R_{\theta JA} = 28{,}5\text{ °C/W}$ (dengan area tembaga standar). Jika area tembaga dikurangi menjadi hanya pad minimum, gunakan angka derating yang lebih tinggi ($\approx 55\text{ °C/W}$) sehingga daya aman di $50\text{ °C}$ (batas $T_j=125\text{ °C}$) adalah $(125-50)/55 = 1{,}36\text{ W}$. Latihan: audit satu datasheet regulator milik pembaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada literasi dokumen lembar data semikonduktor daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar verifikasi sebelum analisis anggaran termal Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan catatan kaki revisi papan uji sehingga membandingkan datasheet dua vendor dengan basis uji berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengukuran Temperatur Sambungan dan Karakterisasi Termal</h2></summary>

<p><strong>Catatan:</strong> Untuk memvalidasi model analitis dan datasheet, insinyur memerlukan metode pengukuran suhu sambungan secara langsung maupun tidak langsung. Bab ini mengulas metode TSP berbasis tegangan maju dioda tubuh serta teknik penentuan kurva pendinginan.</p>

  <details>
  <summary><h3>A. Metode Parameter Sensitif Temperatur (TSP) dengan dioda tubuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkalibrasi dan menghitung suhu sambungan semikonduktor secara akurat menggunakan jatuh tegangan maju dioda internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat linier tegangan maju dioda ($V_F$) terhadap suhu pada arus kecil konstan</li>
    <li>Kalibrasi koefisien suhu $k_{TSP}$ dalam ruang suhu terkendali</li>
    <li>Pemisahan efek pemanasan mandiri saat arus ukur terlalu besar</li>
    <li>Rujukan: JEDEC JESD51-1, Integrated Circuits Thermal Measurement Method (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sensitif temperatur ($V_{TSP}$, mV), arus uji kecil ($I_{sense}$, mA), dan koefisien sensitivitas ($k_{TSP} = dT_j / dV_F$, °C/mV).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalibrasi $V_{F1}$ pada $T_1$ dan $V_{F2}$ pada $T_2$ dengan $I_{sense}$ tetap ($\approx 1\text{–}10\text{ mA}$). Hitung $k_{TSP} = \frac{T_2 - T_1}{V_{F2} - V_{F1}}$. Saat uji daya, ukur $V_F$ sesaat setelah daya diputus lalu hitung $T_j = T_{ref} + k_{TSP}(V_F - V_{ref})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalibrasi dioda tubuh MOSFET pada $I_{sense} = 5\text{ mA}$ menghasilkan $V_F = 650\text{ mV}$ di $25\text{ °C}$ dan $V_F = 470\text{ mV}$ di $125\text{ °C}$. Maka $k_{TSP} = (125-25)/(470-650) = -0{,}556\text{ °C/mV}$. Jika pasca-beban terbaca $V_F = 510\text{ mV}$, maka $T_j = 25 + (-0{,}556)(510-650) = 102{,}8\text{ °C}$. Latihan: hitung galat $T_j$ jika pembacaan tegangan meleset $2\text{ mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup metode elektrik untuk pengukuran karakterisasi laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi basis penentuan kurva $Z_{\theta JC}$ pada Bab 7 dan validasi kamera termal Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan arus ukur terlalu besar sehingga dioda mengalami pemanasan mandiri selama kalibrasi.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur uji pulsa pemanasan dan waktu tunda pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan suhu selama waktu tunda transisi dari arus beban ke arus ukur dan melakukan ekstrapolasi mundur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian sakelar pemindah arus daya ke arus sensor</li>
    <li>Koreksi ekstrapolasi akar waktu $\sqrt{t}$</li>
    <li>Menghindari derau induktif sesaat setelah pemutusan</li>
    <li>Rujukan: JEDEC JESD51-1 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunda pengukuran ($t_{md}$, $\mu$s), temperatur terukur ($T_j(t_{md})$), dan selisih pendinginan awal ($\Delta T_{cool}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat beberapa titik $T_j(t)$ pada jendela $t = 50\text{–}300\text{ }\mu\text{s}$ setelah daya mati. Plot terhadap $\sqrt{t}$ dan lakukan regresi linier kembali ke $t = 0$ untuk memperoleh $T_j(0)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembacaan pada $t_1 = 100\text{ }\mu\text{s}$ ($\sqrt{t_1}=10$) ialah $108{,}0\text{ °C}$ dan pada $t_2 = 400\text{ }\mu\text{s}$ ($\sqrt{t_2}=20$) ialah $105{,}2\text{ °C}$. Kemiringan ialah $-0{,}28\text{ °C/}\sqrt{\mu\text{s}}$, sehingga ekstrapolasi $t=0$ memberi $T_j(0) = 108{,}0 + 0{,}28\times 10 = 110{,}8\text{ °C}$. Latihan: tentukan selisih jika tunda pengukuran membesar ke $1\text{ ms}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fase pendinginan dini sebelum panas mencapai permukaan luar heatsink.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam saat menyusun model jaringan Cauer pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai $V_F$ pertama langsung tanpa menunggu meredanya osilasi induktif kabel uji.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran temperatur casing ($T_c$) dan permukaan heatsink ($T_s$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang termokopel secara benar agar tidak mengganggu distribusi panas lokal dan menghasilkan pembacaan stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan kawat termokopel tipe K berdiameter halus (36–40 AWG)</li>
    <li>Penggunaan epoksi termal versus pita kapton</li>
    <li>Penempatan alur kecil di bawah permukaan kontak</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur casing ($T_c$, °C), ukuran kawat ($d$, mm), dan galat kontak termal ($\Delta T_{err}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang manik termokopel sekecil mungkin di pusat permukaan paket atau dasar heatsink dekat komponen. Arahkan kawat menempel beberapa sentimeter sepanjang permukaan isotermal agar mengurangi efek pendinginan sirip oleh kawat (heat-shunting).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kawat tebal 24 AWG dapat menyerap panas lokal dan menurunkan pembacaan $T_c$ hingga $3\text{–}6\text{ °C}$ dibanding kawat 38 AWG pada IC kecil. Jika $T_c$ terbaca $84\text{ °C}$ (galat $-4\text{ °C}$), estimasi $T_j$ ikut meleset $-4\text{ °C}$. Latihan: hitung ulang margin aman bila galat alat ukur adalah $\pm 2\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemasangan instrumen permukaan untuk pengujian bangku laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan pada validasi $\Psi_{JT}$ (Bab 5) dan uji akhir (Bab 22).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan termokopel dengan selotip tebal yang mengurung kantong udara antara manik sensor dan casing.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi temperatur sambungan tanpa instrumen khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kewajaran suhu komponen menggunakan perbandingan tegangan ambien, indikator cat suhu, dan termometer IR terkoreksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan termometer inframerah titik pada permukaan logam mengilap</li>
    <li>Penggunaan selotip hitam emisivitas diketahui ($arepsilon \approx 0{,}95$)</li>
    <li>Interpretasi gradien suhu antara tab dan kaki komponen</li>
    <li>Rujukan: FLIR Thermal Imaging Guidebook (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas permukaan ($arepsilon$), temperatur pantulan latar ($T_{refl}$), dan suhu terukur kamera IR ($T_{IR}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tempelkan sepotong pita listrik hitam ($arepsilon \approx 0{,}95$) di permukaan logam heatsink yang mengilap sebelum membidik dengan termometer IR atau kamera termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aluminium polos ($arepsilon = 0{,}10$) yang bersuhu asli $85\text{ °C}$ dalam ruangan $25\text{ °C}$ dapat terbaca hanya $31\text{ °C}$ oleh kamera IR yang disetel $\varepsilon = 0{,}95$. Setelah ditempeli pita hitam $arepsilon = 0{,}95$, pembacaan kembali mendekati $84{,}5\text{ °C}$. Latihan: hitung rasio radiasi palsu jika $\varepsilon$ salah diatur $0{,}50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan teknis pengukuran optik tanpa membahas desain sensor CMOS termal.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung prosedur inspeksi kamera termal pada Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai permukaan heatsink perak mengilap aman disentuh hanya karena pembacaan termometer IR menunjukkan angka rendah.</p>
  </details>

  <details>
  <summary><h3>E. Penghitungan ketidakpastian pengukuran termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan ketidakpastian alat ukur suhu, tegangan, dan arus menjadi batas kesalahan total resistansi termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Propagasi galat kuadrat rata-rata (RSS)</li>
    <li>Pengaruh galat daya pada perhitungan $R_\theta$</li>
    <li>Penetapan margin keamanan pengukuran</li>
    <li>Rujukan: JCGM 100:2008 (GUM, ed. 2008), Evaluation of Measurement Data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian daya ($u_P$, W), ketidakpastian beda suhu ($u_{\Delta T}$, °C), dan ketidakpastian gabungan ($u_{R\theta}$, °C/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi propagasi $\frac{u_{R\theta}}{R_\theta} = \sqrt{\left(\frac{u_{\Delta T}}{\Delta T}\right)^2 + \left(\frac{u_P}{P_d}\right)^2}$. Ambil $k=2$ untuk tingkat kepercayaan sekitar 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\Delta T = 50\text{ °C}$ ($u_{\Delta T}=1{,}5\text{ °C}$) dan $P_d = 10\text{ W}$ ($u_P=0{,}2\text{ W}$), maka $R_\theta = 5{,}0\text{ °C/W}$ dan $u_{R\theta}/R_\theta = \sqrt{(1{,}5/50)^2 + (0{,}2/10)^2} = 0.0361$, sehingga $u_{R\theta} = 0.180\text{ °C/W}$. Latihan: hitung ketidakpastian diperluas $U$ ($k=2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi variabel suhu dan daya saling bebas secara statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyusun laporan uji validasi di Bab 22 dan Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidakpastian daya input saat membandingkan hasil eksperimen dengan simulasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Impedansi Termal Transien ($Z_{\theta JC}$) dan Pulsa Daya</h2></summary>

<p><strong>Catatan:</strong> Pada aplikasi motor, konverter beban dinamis, atau gangguan hubung singkat, semikonduktor menerima pulsa daya singkat yang jauh lebih besar dari daya rata-rata. Bab ini mengajarkan penggunaan impedansi termal transien agar heatsink tidak dirancang terlalu besar atau terlalu kecil.</p>

  <details>
  <summary><h3>A. Konsep kapasitas panas dan konstanta waktu termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu yang dibutuhkan sambungan untuk mencapai kondisi tunak berdasarkan massa, kalor jenis, dan resistansi termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kapasitas panas $C_\theta = m c_p$</li>
    <li>Peran konstanta waktu $\tau = R_\theta C_\theta$</li>
    <li>Mengapa pulsa pendek hanya memanaskan die silikon</li>
    <li>Rujukan: Nexperia AN11261 (2020), RC Thermal Models</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa ($m$, kg), kalor jenis ($c_p$, $\text{J/(kg}\cdot\text{K)}$), kapasitas panas ($C_\theta$, J/K), dan konstanta waktu termal ($\tau$, s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_\theta = m c_p$ dan $\tau = R_\theta C_\theta$. Respons tangga satu simpul mengikuti $T_j(t) = T_a + P_d R_\theta (1 - e^{-t/\tau})$. Pada $t = 3\tau$, suhu mencapai $95\%$ nilai tunak; pada $t = 5\tau$, mencapai $99{,}3\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink aluminium bermassa $m=0{,}25\text{ kg}$ ($c_p=900\text{ J/(kg}\cdot\text{K)}$) memiliki $C_\theta = 225\text{ J/K}$. Dengan $R_{\theta SA} = 2{,}0\text{ °C/W}$, maka $\tau = 450\text{ s}$ ($7{,}5\text{ menit}$). Pada $t = 300\text{ s}$, suhu mencapai $1-e^{-300/450} = 0.487$ (48.7%) nilai tunak. Latihan: hitung $t$ untuk mencapai $90\%$ nilai akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan model satu konstanta waktu untuk ilustrasi fisik; struktur berlapis dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analogi kapasitor termal Bab 4 dengan model RC multi-tingkat Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji suhu heatsink hanya 2 menit setelah dinyalakan lalu menganggap suhu tersebut sudah kondisi tunak.</p>
  </details>

  <details>
  <summary><h3>B. Membaca kurva $Z_{\theta JC}$ untuk pulsa tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kenaikan temperatur puncak akibat pulsa daya tunggal menggunakan kurva $Z_{\theta JC}$ lembar data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu logaritmik durasi pulsa $t_p$</li>
    <li>Titik asimtot menuju $R_{\theta JC}$ pada durasi panjang</li>
    <li>Verifikasi terhadap batas suhu sambungan puncak</li>
    <li>Rujukan: Infineon Application Note AN-9010 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Impedansi termal transien ($Z_{\theta JC}(t_p)$, °C/W), durasi pulsa ($t_p$, s), dan daya pulsa tunggal ($P_{pk}$, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan durasi $t_p$, baca kurva paling bawah ($D=0$ untuk pulsa tunggal), lalu hitung $T_{j,pk} = T_c + P_{pk} \cdot Z_{\theta JC}(t_p)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MOSFET dengan $R_{\theta JC} = 1{,}5\text{ °C/W}$ memiliki $Z_{\theta JC}(1\text{ ms}) = 0{,}28\text{ °C/W}$. Jika menerima pulsa tunggal $P_{pk} = 120\text{ W}$ selama $1\text{ ms}$ pada $T_c = 70\text{ °C}$, maka $T_{j,pk} = 70 + 120\times 0{,}28 = 103{,}6\text{ °C}$ (aman di bawah $150\text{ °C}$). Latihan: hitung $T_{j,pk}$ bila durasi pulsa melebar ke $10\text{ ms}$ dengan $Z_{\theta JC} = 0{,}62\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pulsa tunggal persegi atau gelombang lain yang sudah diekuivalenkan ke persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk evaluasi lonjakan arus start-up dan proteksi gangguan Bab 20–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $R_{\theta JC}$ tunak untuk pulsa mikrodetik sehingga menganggap perangkat tidak mampu bertahan.</p>
  </details>

  <details>
  <summary><h3>C. Kurva $Z_{\theta JC}$ untuk pulsa berulang dan siklus kerja ($D$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan temperatur puncak maksimum saat semikonduktor menerima rangkaian pulsa persegi periodik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi duty cycle $D = t_p / T$</li>
    <li>Rumus pendekatan konservatif $Z_{\theta}(t_p, D) \approx D R_\theta + (1-D) Z_{\theta}(t_p)$</li>
    <li>Evaluasi batas riak suhu $\Delta T_{ripple}$</li>
    <li>Rujukan: Nexperia AN11261 (2020), RC Thermal Models</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus kerja ($D = t_p / T$), periode pengulangan ($T$, s), dan impedansi efektif berulang ($Z_{\theta JC}(t_p, D)$, °C/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pulsa berulang frekuensi tinggi ($T \ll \tau$), gunakan $Z_{\theta JC}(t_p, D) = D R_{\theta JC} + (1-D) Z_{\theta JC}(t_p)$ atau baca langsung kurva $D$ pada lembar data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R_{\theta JC}=1{,}2\text{ °C/W}$, $Z_{\theta JC}(2\text{ ms})=0{,}35\text{ °C/W}$, $D=0{,}2$, dan $P_{pk}=80\text{ W}$ pada $T_c=60\text{ °C}$: $Z_{\theta,eff} = 0{,}2(1{,}2) + 0{,}8(0{,}35) = 0{,}52\text{ °C/W}$, sehingga $T_{j,pk} = 60 + 80\times 0{,}52 = 101{,}6\text{ °C}$. Latihan: hitung suhu rata-rata $T_{j,avg} = T_c + D P_{pk} R_{\theta JC}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup profil pulsa acak; metode superposisi dibahas pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan beban pensaklaran Bab 3 ke desain heatsink berbasis daya rata-rata di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan daya rata-rata $D \cdot P_{pk}$ pada pulsa berfrekuensi rendah (misal $T=2\text{ s}$) sehingga meleset jauh dari suhu puncak.</p>
  </details>

  <details>
  <summary><h3>D. Superposisi pulsa daya sembarang dan ekuivalensi persegi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah profil beban non-persegi menjadi jumlah tangga daya bertingkat untuk menghitung suhu puncak dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip linearitas sistem termal RC</li>
    <li>Pemetaan pulsa segitiga atau sinusoidal ke persegi setara</li>
    <li>Penerapan superposisi positif dan negatif bertunda</li>
    <li>Rujukan: Infineon Thermal Impedance Application Note AN-9902 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan daya ($P_k$) dan waktu mulai ($t_k$), dengan respons impedansi $Z_\theta(t - t_k)$ untuk $t \gt t_k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang profil sebagai jumlah fungsi tangga $P(t) = \sum \Delta P_k u(t-t_k)$. Hitung suhu pada waktu $t$ dengan $\Delta T_j(t) = \sum \Delta P_k Z_\theta(t-t_k)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pulsa pertama $50\text{ W}$ aktif $t=0$ hingga $10\text{ ms}$, diikuti pulsa $80\text{ W}$ dari $10$ hingga $12\text{ ms}$. Pada $t=12\text{ ms}$, $\Delta T_j = 50 Z_\theta(12\text{ ms}) + 30 Z_\theta(2\text{ ms})$. Jika $Z_\theta(12\text{ ms})=0{,}60$ dan $Z_\theta(2\text{ ms})=0{,}25\text{ °C/W}$, maka $\Delta T_j = 30 + 7{,}5 = 37{,}5\text{ °C}$. Latihan: hitung nilai di $t=15\text{ ms}$ setelah daya padam ($-80\text{ W}$ pada $12\text{ ms}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada asumsi parameter termal konstan terhadap temperatur.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis transien menggunakan model Foster/Cauer pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung suhu akhir hanya dari segmen pulsa terakhir tanpa menjumlahkan sisa panas segmen sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Area Operasi Aman (SOA) Termal dan energi lonjakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah sebuah MOSFET mampu menahan pulsa hubung singkat tanpa melewati batas SOA termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan kurva SOA pada $V_{DS}$ tinggi dan durasi sempit</li>
    <li>Pengaruh efek Spirito pada suhu rendah/tegangan tinggi</li>
    <li>Hubungan energi tunggal ($E_{AS}$) dengan kenaikan suhu die</li>
    <li>Rujukan: Texas Instruments / Infineon Power MOSFET SOA Application Notes (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan drain-source ($V_{DS}$, V), arus drain ($I_D$, A), dan energi lonjakan tunggal ($E = V_{DS} I_D t_p$, J).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P = V_{DS} I_D$, pastikan titik $(V_{DS}, I_D)$ berada di bawah garis kurva durasi $t_p$ yang sesuai serta periksa ulang derating daya jika $T_c \gt 25\text{ °C}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $V_{DS}=30\text{ V}$ dan $I_D=10\text{ A}$ ($P=300\text{ W}$) selama $t_p=1\text{ ms}$, kurva $25\text{ °C}$ mengizinkan $350\text{ W}$. Namun jika $T_c=85\text{ °C}$ ($T_{j,max}=150\text{ °C}$), faktor derating daya ialah $(150-85)/(150-25) = 0{,}52$, sehingga batas turun menjadi $182\text{ W}$ (tidak aman). Latihan: tentukan batas arus maksimum pada $T_c=85\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas termal SOA; batas tegangan breakdown avalanche tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan penting saat menentukan waktu tunda proteksi arus lebih dan TSD Bab 20–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva SOA lembar data pada $T_c=25\text{ °C}$ tanpa melakukan derating untuk suhu operasi casing aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Jaringan RC Termal Foster dan Cauer</h2></summary>

<p><strong>Catatan:</strong> Untuk mensimulasikan temperatur sambungan secara dinamis di simulator SPICE atau skrip numerik, kurva impedansi termal dipetakan menjadi jaringan resistor-kapasitor. Bab ini mengontraskan model matematis Foster dan model fisik Cauer.</p>

  <details>
  <summary><h3>A. Struktur dan persamaan matematis jaringan Foster</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi impedansi termal transien dari parameter $(R_i, \tau_i)$ model Foster yang lazim dicantumkan lembar data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian paralel RC yang terhubung seri</li>
    <li>Sifat tidak fisik dari simpul internal Foster</li>
    <li>Kemudahan pencocokan kurva (curve fitting)</li>
    <li>Rujukan: Nexperia AN11261 (2020), RC Thermal Models</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi komponen ke-$i$ ($R_i$, °C/W), kapasitansi ($C_i$, J/K), dan konstanta waktu ($\tau_i = R_i C_i$, s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Impedansi Foster dirumuskan sebagai $Z_{\theta JC}(t) = \sum_{i=1}^n R_i \left(1 - e^{-t/\tau_i}\right)$. Nilai tunaknya sama dengan $\sum_{i=1}^n R_i = R_{\theta JC}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model 2-tingkat memiliki $R_1=0{,}4$, $\tau_1=0{,}005\text{ s}$ dan $R_2=0{,}8$, $\tau_2=0{,}05\text{ s}$. Pada $t=0{,}01\text{ s}$, $Z_\theta = 0{,}4(1-e^{-2}) + 0{,}8(1-e^{-0{,}2}) = 0.491\text{ °C/W}$. Latihan: hitung nilai $Z_\theta$ saat $t=0{,}1\text{ s}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk memprediksi temperatur terminal ujung ($T_j$ terhadap $T_c$); tidak boleh disambung langsung ke model heatsink fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan langsung dari data pulsa Bab 7 dan dibandingkan dengan jaringan Cauer pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan jaringan Foster IC secara seri dengan model Foster heatsink sehingga merusak dinamika waktu fisik.</p>
  </details>

  <details>
  <summary><h3>B. Struktur fisik jaringan Cauer dan simpul lapisan material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun model Cauer yang kapasitor termalnya terhubung ke ground referensi sehingga akurat untuk penggabungan antar-blok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan fisik: die, solder, pelat dasar, TIM, heatsink</li>
    <li>Kapasitor terhubung ke node referensi suhu lingkungan</li>
    <li>Kemudahan menggabungkan model IC, TIM, dan heatsink</li>
    <li>Rujukan: Nexperia AN11261 (2020), RC Thermal Models</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi lapisan ($R_{c,i}$, °C/W) dan kapasitas panas lapisan ke ground referensi ($C_{c,i}$, J/K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tangga RC: $R_{c,1}$ seri menuju $C_{c,1}$ ke ground, dilanjutkan $R_{c,2}$ menuju $C_{c,2}$ ke ground. Impedansi dievaluasi melalui metode numerik atau simulator SPICE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lapisan die silikon ($R_{c1}=0{,}3\text{ °C/W}, C_{c1}=0{,}01\text{ J/K}$) terhubung ke solder ($R_{c2}=0{,}4\text{ °C/W}, C_{c2}=0{,}08\text{ J/K}$) dan casing ($R_{c3}=0{,}5\text{ °C/W}, C_{c3}=0{,}5\text{ J/K}$). Total resistansi tunak ialah $1{,}2\text{ °C/W}$. Latihan: hitung konstanta waktu lokal lapisan die saja ($\tau_1 = R_{c1}C_{c1}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas topologi dasar 2–4 tingkat yang cukup untuk simulasi elektronik daya praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode resmi untuk menyambungkan IC ke model heatsink Bab 12 secara transien.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitas panas tiap node Foster dapat diganti langsung ke posisi node Cauer tanpa transformasi.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi Foster ke Cauer melalui fraksi berlanjut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi model Foster dua tingkat ke jaringan Cauer setara menggunakan metode fraksi berlanjut pada domain Laplace.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep impedansi termal domain $s$</li>
    <li>Pembagian polinomial untuk mendapatkan elemen tangga RC</li>
    <li>Verifikasi kesetaraan respons tunak dan transien</li>
    <li>Rujukan: Infineon AN-201301, Thermal Modeling of Power Modules (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi alih impedansi ($Z(s)$), parameter Foster ($R_i, C_i$), dan parameter Cauer ($R_{c,i}, C_{c,i}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $Z(s) = \sum \frac{R_i}{1 + s R_i C_i}$. Ubah ke bentuk pecahan tunggal lalu lakukan ekspansi fraksi berlanjut (Cauer-I): $\frac{1}{Y(s)} = \frac{1}{s C_{c1} + \frac{1}{R_{c1} + \dots}}$. Untuk 2 tingkat, dapat pula dihitung nilai $C_{c1}$ dari batas $s \to \infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Foster 2-tingkat $R_1=0{,}5, C_1=0{,}01$ dan $R_2=0{,}5, C_2=0{,}1$: saat $s \to \infty$, $1/Z(s) \approx s(C_1 \parallel C_2)$ salah — yang benar $Z(s) \approx \frac{1}{s C_1} + \frac{1}{s C_2} = \frac{1}{s C_{c1}}$ sehingga $C_{c1} = \frac{C_1 C_2}{C_1 + C_2} = 0{,}00909\text{ J/K}$. Latihan: verifikasi bahwa resistansi total tetap $1{,}0\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi analitis 2 tingkat; untuk 4+ tingkat gunakan skrip Python atau MATLAB.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan parameter datasheet (umumnya Foster) dengan model TIM dan heatsink (Cauer).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penjumlahan paralel pada kapasitor Foster saat menghitung batas frekuensi tinggi $s \to \infty$.</p>
  </details>

  <details>
  <summary><h3>D. Implementasi simulasi termal RC di simulator SPICE</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat subrangkaian SPICE yang menghitung suhu sambungan secara langsung dari arus dan tegangan perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber arus dependen B-source sebagai injeksi daya $P(t) = V\cdot I$</li>
    <li>Sumber tegangan DC sebagai referensi $T_a$</li>
    <li>Membaca tegangan node sebagai suhu dalam °C</li>
    <li>Rujukan: Nexperia AN11261 (2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Node tegangan $V(T_j)$ (1 V setara $1\text{ °C}$), arus beban $I(P_d)$ (1 A setara 1 W), dan sumber referensi $V_a = T_a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat subcircuit: pasang sumber arus BI_pd 0 tj I=V(drain)*I(drain), rangkai resistor/kapasitor Cauer menuju node ta, lalu pasang sumber tegangan DC V_amb ta 0 {Ta}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika MOSFET berdaya $P(t)=10\text{ W}$ terpasang ke jaringan $R_{\theta}=3\text{ °C/W}$ dengan V_amb = 40, maka tegangan node tj stabil di $40 + 10\times 3 = 70\text{ V}$ yang merepresentasikan $70\text{ °C}$. Latihan: tambahkan loop umpan balik agar $R_{DS(on)}$ berubah naik seiring V(tj).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulator CFD 3D; hanya kopling elektro-termal berbasis SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi proteksi termal dinamis pada Bab 20–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memberi resistor atau sumber tegangan DC pada simpul ambien sehingga simpul termal mengambang (floating node).</p>
  </details>

  <details>
  <summary><h3>E. Validasi akurasi model RC terhadap profil beban siklus kerja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji model Foster/Cauer terhadap data pengukuran beban nyata dan mengukur galat akar kuadrat rata-rata (RMSE).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan respons step-response</li>
    <li>Evaluasi deviasi pada transien cepat versus lambat</li>
    <li>Kriteria penerimaan model untuk desain produksi</li>
    <li>Rujukan: IEEE Transactions on Power Electronics, Thermal Modeling Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur terukur ($T_{meas}$), temperatur simulasi ($T_{sim}$), dan galat RMSE ($\text{°C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $RMSE = \sqrt{\frac{1}{N} \sum_{k=1}^N (T_{sim,k} - T_{meas,k})^2}$. Model yang baik untuk produksi umumnya memiliki galat puncak di bawah $3\text{–}5\text{ °C}$ pada rentang uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima titik uji menunjukkan selisih $(T_{sim}-T_{meas})$ berturut-turut: $+1{,}2, -0{,}8, +2{,}0, -1{,}5, +0{,}6\text{ °C}$. Jumlah kuadrat ialah $1{,}44+0{,}64+4{,}0+2{,}25+0{,}36=8{,}69$, sehingga $RMSE = \sqrt{8{,}69/5} = 1{,}32\text{ °C}$. Latihan: hitung ulang jika satu titik awal memiliki galat $+6\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kesalahan hanya berasal dari parameter RC, bukan kalibrasi sensor.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyempurnakan model sebelum uji akhir Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Memvalidasi model hanya pada satu titik daya kecil lalu langsung mengekstrapolasinya ke daya puncak ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Anggaran Termal Keadaan Tunak dan Margin Temperatur</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan perhitungan rugi daya dan jaringan resistansi menjadi lembar anggaran termal (thermal budget) yang menjadi acuan resmi pemilihan heatsink dan proteksi sistem.</p>

  <details>
  <summary><h3>A. Penetapan $T_{j,target}$ dan margin keandalan di bawah $T_{j,max}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas temperatur sambungan desain yang memberikan margin keamanan terhadap lonjakan beban dan penuaan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi margin $15\text{–}25\text{ °C}$ di bawah $T_{j,max}$</li>
    <li>Perbedaan batas $125\text{ °C}$, $150\text{ °C}$, dan $175\text{ °C}$</li>
    <li>Pengaruh margin terhadap umur operasi</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas absolut ($T_{j,max}$), target desain ($T_{j,target}$), dan margin termal ($\Delta T_{margin} = T_{j,max} - T_{j,target}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $T_{j,target} = T_{j,max} - \Delta T_{margin}$ dengan minimal $\Delta T_{margin} = 15\text{ °C}$ atau $10\text{–}15\%$ dari $T_{j,max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk MOSFET silikon ber-$T_{j,max} = 150\text{ °C}$, gunakan margin $15\text{ °C}$ sehingga $T_{j,target} = 135\text{ °C}$ (atau $125\text{ °C}$ untuk standar industri ketat). Pada $T_{a,max}=50\text{ °C}$, anggaran kenaikan suhu total hanya $85\text{ °C}$. Latihan: hitung anggaran jika $T_{a,max}$ naik menjadi $65\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kondisi operasi kontinu terburuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas atas desain heatsink pada Bab 12–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang tepat pada $T_j = T_{j,max}$ sehingga toleransi pabrikan kecil saja langsung memicu kerusakan.</p>
  </details>

  <details>
  <summary><h3>B. Rumus penentuan $R_{\theta SA,max}$ untuk pemilihan heatsink</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai maksimum resistansi termal heatsink yang diizinkan dari parameter daya, ambien, dan paket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan persamaan mundur dari $T_{j,target}$</li>
    <li>Pemisahan komponen tetap ($R_{\theta JC} + R_{\theta CS}$) dan komponen desain ($R_{\theta SA}$)</li>
    <li>Interpretasi hasil negatif sebagai batas fisik tidak tercapai</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi heatsink maksimum yang diizinkan ($R_{\theta SA,max}$, °C/W), daya terburuk ($P_{d,max}$, W), dan suhu udara dalam kotak ($T_{a,max}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\theta SA,max} = \frac{T_{j,target} - T_{a,max}}{P_{d,max}} - (R_{\theta JC} + R_{\theta CS})$. Pilih heatsink dengan $R_{\theta SA} \le R_{\theta SA,max}$. Jika hasilnya negatif, pendinginan udara tidak memadai tanpa memperbanyak perangkat paralel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $P_{d,max}=15\text{ W}$, $T_{j,target}=130\text{ °C}$, $T_{a,max}=45\text{ °C}$, $R_{\theta JC}=1{,}1\text{ °C/W}$, dan $R_{\theta CS}=0{,}3\text{ °C/W}$: $R_{\theta SA,max} = (130-45)/15 - 1{,}4 = 5{,}67 - 1{,}4 = 4{,}27\text{ °C/W}$. Latihan: hitung ulang jika $P_{d,max}$ meningkat ke $25\text{ W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup perhitungan orde pertama keadaan tunak satu perangkat.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk mencari katalog heatsink di Bab 12 dan menentukan perlu tidaknya kipas di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih heatsink dengan angka $R_{\theta SA}$ sedikit lebih besar daripada $R_{\theta SA,max}$.</p>
  </details>

  <details>
  <summary><h3>C. Pemodelan kenaikan suhu udara internal penutup ($T_{a,int}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan suhu udara aktual di sekitar heatsink di dalam kotak tertutup akibat panas total semua modul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan suhu ruangan luar ($T_{ext}$) dan dalam kotak ($T_{a,int}$)</li>
    <li>Pengaruh ventilasi alami dan laju aliran udara kipas</li>
    <li>Rumus neraca kalor aliran udara $P_{tot} = \dot{m} c_p \Delta T$</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya total dalam penutup ($P_{tot}$, W), debit udara ($\dot{V}$, $\text{m}^3/\text{s}$ atau CFM), kerapatan udara ($\rho \approx 1{,}15\text{ kg/m}^3$), dan kalor jenis ($c_p \approx 1005\text{ J/(kg}\cdot\text{K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kotak berventilasi kipas, hitung kenaikan suhu udara keluar $\Delta T_{air} = \frac{P_{tot}}{\rho c_p \dot{V}} \approx \frac{1{,}76 \cdot P_{tot}(\text{W})}{\dot{V}(\text{CFM})}$. Gunakan $T_{a,int} = T_{ext} + \Delta T_{air}$ (atau rata-rata konservatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penutup melepas total $P_{tot} = 60\text{ W}$ dengan kipas aktual $15\text{ CFM}$ ($0{,}0071\text{ m}^3/\text{s}$). Kenaikan suhu udara adalah $\Delta T_{air} = 1{,}76\times 60 / 15 = 7{,}04\text{ °C}$. Bila $T_{ext}=40\text{ °C}$, gunakan $T_{a,int} \approx 47\text{ °C}$ sebagai ambien heatsink. Latihan: hitung debit CFM minimum agar $\Delta T_{air} \le 5\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tekanan permukaan laut standar; koreksi ketinggian dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan penetapan ambien yang sering merusak perhitungan Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat suhu udara luar ruangan sebagai $T_a$ bagi heatsink yang terkurung di dalam kotak plastik rapat.</p>
  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas terhadap toleransi dan degradasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi perubahan suhu sambungan akibat variasi ketebalan TIM, debu pada sirip, dan toleransi komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh kenaikan $R_{\theta CS}$ akibat penuaan pasta</li>
    <li>Faktor pengotoran debu pada konveksi paksa</li>
    <li>Analisis kasus terburuk (worst-case corner)</li>
    <li>Rujukan: ASHRAE Thermal Guidelines for Data Processing Environments (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas $\frac{\partial T_j}{\partial R_\theta} = P_d$, dan faktor degradasi pengotoran ($f_{foul}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih suhu dari setiap variasi parameter $\Delta T_{wc} = \sum P_d \Delta R_{\theta,i} + \Delta P_d R_{\theta,tot} + \Delta T_a$. Pastikan $T_{j,nom} + \Delta T_{wc} \le T_{j,max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $P_d=12\text{ W}$, jika pasta mengering ($\Delta R_{\theta CS}=+0{,}3\text{ °C/W}$) dan debu menaikkan $R_{\theta SA}$ sebesar $20\%$ ($+0{,}8\text{ °C/W}$), maka $T_j$ naik sebesar $12\times (0{,}3+0{,}8) = +13{,}2\text{ °C}$. Latihan: hitung margin ekstra agar kondisi akhir tetap di bawah $145\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan deterministik penjumlahan kasus terburuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan ambang peringatan NTC agar sistem memicu peringatan sebelum kegagalan total (Bab 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi sistem dengan heatsink baru bersih di ruang ber-AC tanpa memperhitungkan penuaan debu.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun tabel anggaran termal standar untuk tinjauan desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dokumentasi tabel anggaran termal yang merangkum setiap segmen suhu agar mudah diaudit tim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib: Komponen, $P_{d,max}$, $R_{\theta JC}$, $R_{\theta CS}$, $R_{\theta SA}$, $T_{j,est}$, $T_{j,max}$, Margin</li>
    <li>Aturan status lulus/gagal berdasarkan margin</li>
    <li>Pembaruan setelah pengukuran fisik</li>
    <li>Rujukan: IPC-2221 / Praktik Desain Termal Industri (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin absolut ($M = T_{j,max} - T_{j,est}$, °C) dan status kepatuhan desain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi setiap baris komponen panas utama, jumlahkan kenaikan tiap segmen dari $T_{a,int}$ menuju $T_{j,est}$, lalu hitung $M$. Tandai komponen bermargin $\lt 15\text{ °C}$ sebagai prioritas redesain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah catu daya memiliki Q1 ($P=10\text{ W}$, $T_j=118\text{ °C}$, $T_{max}=150\text{ °C}$, $M=32\text{ °C}$ — Lulus) dan D1 ($P=6\text{ W}$, $T_j=119\text{ °C}$, $T_{max}=125\text{ °C}$, $M=6\text{ °C}$ — Gagal/Kritis). Fokus optimasi harus diarahkan ke D1 meski dayanya lebih kecil. Latihan: buat tabel anggaran untuk dua komponen berbagi heatsink.</p>

  <h4>Batas Cakupan</h4>
  <p>Format dokumen manajemen proyek teknik untuk tinjauan desain.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan penuh dalam studi kasus terpadu Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun anggaran termal tanpa mencantumkan batas $T_{j,max}$ masing-masing komponen secara spesifik.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi sensitivitas gabungan Monte Carlo sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sebaran temperatur sambungan akibat variasi acak serentak pada daya, resistansi TIM, dan suhu ambien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep distribusi deviasi standar gabungan (RSS)</li>
    <li>Perbedaan batas kasus terburuk absolut versus batas 3-sigma</li>
    <li>Aplikasi praktis pada produksi massal bernilai besar</li>
    <li>Rujukan: JCGM 100:2008 (GUM, ed. 2008), Evaluation of Measurement Data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi daya ($u_P$), variansi resistansi ($u_R$), variansi ambien ($u_{Ta}$), dan ketidakpastian suhu sambungan ($u_{Tj}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deviasi gabungan $u_{Tj} = \sqrt{(R_{\theta,tot} u_P)^2 + (P_d u_R)^2 + u_{Ta}^2}$. Ambil batas atas $T_{j,99\%} = T_{j,nom} + 2{,}33 u_{Tj}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P_d=12 \pm 0{,}8\text{ W}$, $R_{\theta,tot}=4{,}5 \pm 0{,}4\text{ °C/W}$, dan $T_a=45 \pm 2\text{ °C}$ ($T_{j,nom}=99\text{ °C}$): $u_{Tj} = \sqrt{(3{,}6)^2 + (4{,}8)^2 + 4} = 6{,}32\text{ °C}$, sehingga batas 99% ialah $99 + 14{,}7 = 113{,}7\text{ °C}$. Latihan: bandingkan dengan penjumlahan kasus terburuk mutlak.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan statistik linier orde pertama tanpa simulasi numerik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya analisis toleransi kasus terburuk pada subbab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh batas maksimum absolut tanpa memahami peluang terjadinya serentak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Material Antarmuka Termal (TIM): Pasta, Pad, dan Fase Berubah</h2></summary>

<p><strong>Catatan:</strong> Dua permukaan logam yang tampak rata secara kasatmata sebenarnya hanya bersentuhan di puncak kekasaran mikroskopisnya; lebih dari 90% celah terisi udara yang bersifat isolator panas. Bab ini menganalisis pemilihan dan perhitungan TIM untuk menekan $R_{\theta CS}$.</p>

  <details>
  <summary><h3>A. Resistansi kontak mikroskopis dan peran pengisian celah udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung mengapa celah udara tipis sebesar puluhan mikrometer mendominasi resistansi antarmuka termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konduktivitas udara ($k_{air} \approx 0{,}026\text{ W/(m}\cdot\text{K)}$)</li>
    <li>Perbandingan dengan pasta termal dan pad silikon</li>
    <li>Kekasaran permukaan dan kerataan dasar heatsink</li>
    <li>Rujukan: Bergman et al. (2011); Infineon Heatsink design (2026)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal garis ikatan ($BLT$, $\mu$m atau mm), konduktivitas bahan ($k_{TIM}$, $\text{W/(m}\cdot\text{K)}$), dan luas kontak ($A_c$, $\text{m}^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $R_{\theta,bulk} = \frac{BLT}{k_{TIM} \cdot A_c}$. Tambahkan resistansi kontak permukaan $R_{c1} + R_{c2}$ dari data vendor untuk memperoleh $R_{\theta CS}$ total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tab TO-220 seluas $A_c = 1{,}5\text{ cm}^2$ ($1{,}5\times 10^{-4}\text{ m}^2$) memiliki celah udara setebal $50\text{ }\mu\text{m}$ ($5\times 10^{-5}\text{ m}$). Tanpa TIM ($k=0{,}026$), $R_{\theta,gap} = 5\times 10^{-5}/(0{,}026\times 1{,}5\times 10^{-4}) = 12{,}82\text{ °C/W}$. Jika diisi pasta ($k=3{,}0$), nilai turun drastis menjadi $0{,}11\text{ °C/W}$. Latihan: hitung jika pasta dioles terlalu tebal $250\text{ }\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pengisian penuh bebas gelembung udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan segmen $R_{\theta CS}$ pada anggaran termal Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoleskan pasta termal terlalu tebal sehingga justru menambah $BLT$ dan menaikkan resistansi.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan pasta termal, pad silikon, PCM, dan lembaran grafit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis TIM yang paling tepat berdasarkan kebutuhan isolasi listrik, kemudahan perakitan, dan risiko pump-out.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasta termal berbasis silikon versus non-silikon</li>
    <li>Pad silikon elastis untuk celah tidak rata</li>
    <li>Phase Change Material (PCM) untuk stabilitas jangka panjang</li>
    <li>Rujukan: Laird / Bergquist / Parker Chomerics TIM Selection Guide (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas efektif ($k$, $\text{W/(m}\cdot\text{K)}$), impedansi termal luas ($\text{°C}\cdot\text{cm}^2/\text{W}$), dan kekuatan dielektrik (kV/mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi impedansi termal luas vendor ($\theta_{TIM}''$) ke resistansi kontak komponen memakai $R_{\theta CS} = \frac{\theta_{TIM}''}{A_c}$. Bandingkan nilai $R_{\theta CS}$ pada tekanan jepit yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pad silikon $0{,}5\text{ mm}$ ($k=2{,}0\text{ W/(m}\cdot\text{K)}$) memiliki impedansi luas $2{,}5\text{ °C}\cdot\text{cm}^2/\text{W}$. Untuk luas tab $2{,}0\text{ cm}^2$, $R_{\theta CS} = 2{,}5/2{,}0 = 1{,}25\text{ °C/W}$. Bandingkan dengan lembaran mika + pasta ($\approx 0{,}35\text{ °C/W}$). Latihan: hitung daya maksimum jika selisih suhu diizinkan $5\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi modul daya dan heatsink elektronik; tidak mencakup pengelasan logam cair CPU ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi keputusan torsi dan bushing isolasi di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pasta termal konduktif elektrik di dekat kaki bertegangan tinggi tanpa pelindung isolasi.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh tekanan jepit terhadap ketebalan BLT dan kinerja TIM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi penurunan $R_{\theta CS}$ akibat kompresi pad silikon dan menentukan rentang tekanan aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva defleksi kompresi versus resistansi termal</li>
    <li>Titik jenuh kompresi material lunak</li>
    <li>Risiko kerusakan keramik atau retak solder pada tekanan berlebih</li>
    <li>Rujukan: Bergquist Sil-Pad Design Guide (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kontak ($p$, kPa atau psi), kompresi relatif ($\%$), dan ketebalan terkompresi ($BLT$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gaya tekan total $F = p \cdot A_c$, lalu periksa kurva vendor untuk mendapatkan persentase kompresi dan $R_{\theta CS}$ pada gaya tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modul berluas $10\text{ cm}^2$ ($10^{-3}\text{ m}^2$) membutuhkan tekanan minimal $200\text{ kPa}$ ($200.000\text{ Pa}$), maka gaya jepit total harus $F = 200.000 \times 10^{-3} = 200\text{ N}$. Latihan: hitung gaya yang harus disumbang tiap baut bila terdapat 4 baut simetris.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis regangan lentur PCB secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input mekanis langsung bagi perhitungan torsi sekrup di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pad silikon keras untuk permukaan dengan sedikit baut penjepit sehingga kontak bagian tengah tetap renggang.</p>
  </details>

  <details>
  <summary><h3>D. Degradasi jangka panjang: pump-out, dry-out, dan penuaan termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko penurunan performa TIM selama ribuan siklus pemanasan dan merancang mitigasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek pump-out akibat ekspansi termal berbeda (CTE mismatch)</li>
    <li>Penguapan pelarut silikon (dry-out)</li>
    <li>Strategi pemilihan PCM atau bantalan grafit untuk siklus tinggi</li>
    <li>Rujukan: Intel / Infineon Thermal Interface Reliability App Notes (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus suhu ($\Delta T_{cyc}$), koefisien ekspansi termal ($\alpha$, ppm/K), dan kenaikan resistansi penuaan ($\Delta R_{\theta,age}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aplikasi berdaya pulsa tinggi atau otomotif, tambahkan faktor keamanan penuaan $20\text{–}30\%$ pada nilai awal $R_{\theta CS}$ atau pilih material non-pump-out seperti PCM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pasta awal memberi $R_{\theta CS} = 0{,}15\text{ °C/W}$, tetapi setelah 1000 siklus naik $40\%$ menjadi $0{,}21\text{ °C/W}$. Pada $P_d = 40\text{ W}$, suhu sambungan naik tambahan $40\times 0{,}06 = 2{,}4\text{ °C}$. Latihan: evaluasi dampak jika pasta mengering total hingga $R_{\theta CS} = 0{,}6\text{ °C/W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pilihan desain elektrik dan material; tidak menguraikan kimia polimer silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke analisis sensitivitas dan degradasi Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai pasta termal terbaik hanya dari nilai $k$ pada lembar data tanpa menguji stabilitas siklus termal.</p>
  </details>

  <details>
  <summary><h3>E. Teknik aplikasi dan inspeksi visual kerataan lapisan TIM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan metode pengolesan dan uji cetak tekan (imprint test) untuk memastikan bebas rongga udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode sablon tipis versus titik tengah</li>
    <li>Uji pelepasan heatsink untuk memeriksa pola sebaran</li>
    <li>Pembersihan permukaan menggunakan isopropil alkohol</li>
    <li>Rujukan: ON Semiconductor AN-1040 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase luas cakupan efektif ($\%$) dan ketebalan film basah awal ($\mu$m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji tekan: pasang heatsink sesuai torsi kerja, lepas kembali, dan periksa visual apakah seluruh area tab tertutupi lapisan tipis merata tanpa kantong udara kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hanya $75\%$ luas tab tertutupi TIM sementara $25\%$ sisanya adalah udara kosong, maka nilai $R_{\theta CS}$ meningkat minimal $1/0{,}75 = 1{,}33\times$ lipat (lebih dari $33\%$). Latihan: susun standar kerja singkat pemasangan TIM untuk lini produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan perakitan prototipe dan kendali mutu manufaktur ringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian dari daftar periksa akhir perakitan di Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kembali pasta atau pad bekas yang sudah terlipat/sobek saat melakukan servis perangkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemasangan Mekanis, Torsi Baut, dan Isolasi Listrik</h2></summary>

<p><strong>Catatan:</strong> Tab logam paket TO-220 atau TO-247 umumnya terhubung secara elektrik ke drain MOSFET atau kolektor IGBT. Bab ini mengupas metode pemasangan mekanis yang menghasilkan tekanan kontak optimal tanpa merusak kemasan atau menembus isolasi tegangan tinggi.</p>

  <details>
  <summary><h3>A. Hubungan torsi baut, gaya jepit, dan resistansi kontak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya jepit aksial dari spesifikasi torsi sekrup menggunakan rumus mekanik standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien gesek ulir ($K \approx 0{,}20$ untuk baja kering)</li>
    <li>Rentang torsi aman TO-220 ($0{,}5\text{–}0{,}8\text{ N}\cdot\text{m}$)</li>
    <li>Penggunaan ring pegas (Belleville washer) untuk menjaga tekanan</li>
    <li>Rujukan: ON Semiconductor AN-1040, Mounting Considerations (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torsi ($T$, $\text{N}\cdot\text{m}$), faktor gesek mur-baut ($K$), diameter nominal baut ($d$, m), dan gaya jepit ($F$, N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi $F = \frac{T}{K \cdot d}$. Pastikan gaya tidak melebihi batas retak tab kemasan atau batas ulir aluminium heatsink.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baut M3 ($d = 0{,}003\text{ m}$) dengan torsi $T = 0{,}6\text{ N}\cdot\text{m}$ dan $K = 0{,}20$ menghasilkan gaya jepit $F = 0{,}6 / (0{,}20\times 0{,}003) = 1000\text{ N}$. Jika luas tab $1{,}5\text{ cm}^2$, tekanan rata-rata ialah $6{,}67\text{ MPa}$. Latihan: hitung ulang jika dipakai baut M4 dengan torsi $1{,}0\text{ N}\cdot\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi ulir standar metrik tanpa pelumas khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkonfirmasi ketersediaan tekanan bagi pemilihan TIM pada Bab 10C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengencangkan sekrup semikonduktor sekuat tenaga menggunakan obeng listrik hingga melengkungkan tab logam ke atas.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan klip pegas versus sekrup untuk produksi massal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mekanisme penjepitan antara sekrup tengah dan klip pegas berdasarkan keseragaman tekanan dan kecepatan perakitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi tekanan lebih merata dengan klip pegas di tengah badan</li>
    <li>Pengurangan kapasitansi parasitik karena tanpa baut logam di tab</li>
    <li>Kelebihan kemudahan perakitan otomatis</li>
    <li>Rujukan: Infineon TO-247 / TO-220 Mounting Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya klip ($F_{clip}$, N), distribusi tekanan tengah vs ujung, dan waktu siklus pasang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan lokasi titik tekan: baut di ujung atas tab menciptakan momen lentur, sedangkan klip menekan tepat di atas pusat die sehingga menurunkan $R_{\theta CS}$ hingga $10\text{–}20\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika baut di tab memberi $R_{\theta CS} = 0{,}55\text{ °C/W}$ sedangkan klip pegas simetris memberi $0{,}42\text{ °C/W}$, pada daya $P_d = 25\text{ W}$ klip pegas menurunkan suhu sambungan sebesar $25\times 0{,}13 = 3{,}25\text{ °C}$. Latihan: hitung penghematan biaya perakitan jika 1 modul memiliki 6 MOSFET.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas evaluasi mekanis dasar untuk pemilihan perangkat pengikat.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan pada keandalan termal kontak TIM Bab 10 dan pengujian Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai klip pegas yang tidak cukup kaku sehingga mudah kendor akibat getaran transportasi.</p>
  </details>

  <details>
  <summary><h3>C. Isolator termal elektrik: mika, alumina, aluminium nitrida, dan bushing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan kebutuhan isolasi tegangan tinggi dan konduksi panas menggunakan material isolator yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan konduktivitas mika, Al2O3, dan AlN</li>
    <li>Kewajiban memakai bushing isolasi pada lubang baut</li>
    <li>Jarak rambat (creepage) dan celah udara (clearance)</li>
    <li>Rujukan: IEC 60664-1; ON Semiconductor AN-1040 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan isolator ($t$, mm), kekuatan dielektrik ($E_{bd}$, kV/mm), dan tegangan uji isolasi ($V_{iso}$, V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tebal isolator memenuhi $t \ge \frac{V_{iso}}{E_{bd}} \times SF$ (faktor keamanan $SF \ge 2$) sekaligus mengecek $R_{\theta,iso} = \frac{t}{k_{iso} A_c}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keramik Aluminium Oksida ($Al_2O_3$, $k=25\text{ W/(m}\cdot\text{K)}$) tebal $0{,}635\text{ mm}$ luas $2\text{ cm}^2$ memiliki $R_{\theta,iso} = 0{,}000635/(25\times 2\times 10^{-4}) = 0{,}127\text{ °C/W}$ dengan isolasi $\gt 10\text{ kV}$. Bandingkan dengan mika $0{,}075\text{ mm}$ ($k=0{,}5$) yang memberi $0{,}75\text{ °C/W}$. Latihan: hitung nilai untuk Aluminium Nitrida ($AlN$, $k=170$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain transformator isolasi; hanya isolasi tab terhadap heatsink.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keselamatan listrik IEC dengan optimasi $R_{\theta CS}$ Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pad isolator mika namun lupa memasang bushing plastik pada baut sehingga tab tetap hubung singkat ke heatsink.</p>
  </details>

  <details>
  <summary><h3>D. Kapasitansi parasitik tab-ke-heatsink dan masalah EMI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitansi kopling antara tab perangkat pensaklaran cepat dan heatsink yang dibumikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kapasitor pelat sejajar $C_p = \varepsilon_0 \varepsilon_r A / t$</li>
    <li>Dampak arus common-mode ($I = C_p dV/dt$)</li>
    <li>Pilihan menghubungkan heatsink ke ground lokal versus bumi</li>
    <li>Rujukan: Erickson &amp; Maksimović (2020)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Permitivitas relatif isolator ($\varepsilon_r$), luas tab ($A$), tebal isolator ($t$), dan laju perubahan tegangan ($dV/dt$, V/ns).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $C_p = \frac{\varepsilon_0 \varepsilon_r A}{t}$ lalu estimasi puncak arus bocor common-mode menggunakan $I_{cm} = C_p \frac{dV}{dt}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pad silikon $\varepsilon_r = 4{,}5$, $t = 0{,}25\text{ mm}$, $A = 2\text{ cm}^2$ menghasilkan $C_p = (8{,}854\times 10^{-12} \times 4{,}5 \times 2\times 10^{-4}) / 2{,}5\times 10^{-4} = 31{,}9\text{ pF}$. Pada pensaklaran $dV/dt = 20\text{ V/ns}$, arus common-mode puncak ialah $0{,}638\text{ A}$. Latihan: hitung penurunan $I_{cm}$ jika digunakan keramik $1{,}0\text{ mm}$ ($\varepsilon_r=9$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memperkirakan orde pertama kapasitansi parasitik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kompromi antara manajemen termal dan kepatuhan EMI.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pad isolator sangat tipis untuk mengejar $R_{\theta CS}$ rendah tanpa menyadari arus common-mode melonjak.</p>
  </details>

  <details>
  <summary><h3>E. Kerataan permukaan heatsink dan pencegahan stres mekanis PCB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan spesifikasi kerataan (flatness) permukaan kontak dan menyusun urutan pengencangan baut pada modul besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar kerataan umum ($\le 0{,}05\text{ mm}$ per $100\text{ mm}$)</li>
    <li>Bahaya menyolder kaki komponen sebelum mengencangkan heatsink</li>
    <li>Urutan pengencangan menyilang bertahap</li>
    <li>Rujukan: Infineon IGBT Module Mounting Instructions AN-2011-05 (2011)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi kerataan ($\delta_{flat}$, mm/mm) dan urutan torsi bertahap (30%, 70%, 100%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemasangan aman: kencangkan modul ke heatsink terlebih dahulu sesuai urutan silang bertahap, baru lakukan penyolderan terminal ke PCB agar kaki tidak menahan stres tarik permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permukaan heatsink melengkung $0{,}1\text{ mm}$ di bawah modul $30\text{ mm}$, celah tengah sebesar $0{,}1\text{ mm}$ terisi pasta ($k=1{,}5\text{ W/(m}\cdot\text{K)}$) akan menambah $R_{\theta CS}$ sekitar $0{,}0001 / (1{,}5\times 0{,}0006) = 0{,}11\text{ °C/W}$ di luar angka ideal. Latihan: identifikasi tanda kerusakan jika solder retak pasca-siklus panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada perakitan modul daya industri dan catu daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan perakitan pada daftar periksa Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder kaki MOSFET TO-220 kaku ke PCB terlebih dahulu lalu memaksa baut menekan bodi ke heatsink yang sedikit miring.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Geometri Heatsink, Efisiensi Sirip, dan Penyebaran Panas</h2></summary>

<p><strong>Catatan:</strong> Menambah tinggi atau jumlah sirip tanpa batas tidak lagi menurunkan RθSA secara proporsional karena suhu di ujung sirip mendingin dan panas tidak menyebar merata di pelat dasar. Bab ini menganalisis efisiensi sirip dan resistansi penyebaran (spreading resistance).</p>

  <details>
  <summary><h3>A. Parameter geometri utama heatsink ekstrusi dan pelat datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas permukaan total basah ($A_s$) heatsink sirip sejajar dari dimensi panjang, lebar, tinggi, dan tebal sirip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi sirip ($H$), tebal sirip ($t$), jarak antar-sirip ($S$), jumlah sirip ($N$)</li>
    <li>Perhitungan luas pelat dasar yang terbuka dan kedua sisi sirip</li>
    <li>Rasio aspek saluran sirip</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang heatsink ($L$), lebar ($W$), tinggi sirip ($H$), tebal ($t$), dan jumlah sirip ($N$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas total $A_s = N(2HL + tL + 2Ht) + (W - Nt)L$. Untuk estimasi praktis cepat, abaikan ketebalan tepi tipis sehingga $A_s \approx 2NHL + WL$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink $L=0{,}10\text{ m}$, $W=0{,}08\text{ m}$, $H=0{,}04\text{ m}$, $N=10$ sirip tipis memiliki luas permukaan perkiraan $A_s \approx 2(10)(0{,}04)(0{,}10) + (0{,}08)(0{,}10) = 0{,}088\text{ m}^2$ ($880\text{ cm}^2$). Latihan: hitung luas jika $N$ dinaikkan menjadi 14 namun celah udara menjadi sempit.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus geometris ideal sebelum dikoreksi faktor efisiensi sirip.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung $R_{\theta SA}$ konveksi pada Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya luas alas $W \times L$ atau lupa mengalikan 2 untuk kedua sisi sirip.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi sirip persegi panjang dan efisiensi permukaan total</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan efektivitas permukaan sirip akibat keterbatasan konduktivitas bahan heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter sirip $m = \sqrt{2h/(kt)}$</li>
    <li>Rumus efisiensi $\eta_f = \tanh(m H_c)/(m H_c)$</li>
    <li>Keuntungan aluminium versus tembaga untuk sirip sangat tipis</li>
    <li>Rujukan: Incropera et al. (2007), Introduction to Heat Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter sirip ($m$, $\text{m}^{-1}$), tinggi terkoreksi ($H_c = H + t/2$, m), dan efisiensi sirip ($\eta_f$, 0 hingga 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $m = \sqrt{\frac{2h}{kt}}$, lalu $\eta_f = \frac{\tanh(mH_c)}{mH_c}$. Efisiensi total seluruh permukaan adalah $\eta_0 = 1 - \frac{N A_f}{A_t}(1 - \eta_f)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sirip aluminium ($k=167\text{ W/(m}\cdot\text{K)}$) tebal $t=1{,}5\text{ mm}$, tinggi $H=50\text{ mm}$ di bawah aliran paksa $h=60\text{ W/(m}^2\cdot\text{K)}$: $m = 21.89\text{ m}^{-1}$, $mH = 1.094$, sehingga $\eta_f = 0.730$. Latihan: hitung jika diganti baja ($k=45\text{ W/(m}\cdot\text{K)}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi konveksi seragam di seluruh tinggi sirip.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkoreksi estimasi $R_{\theta,conv}$ yang terlalu optimis dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sirip setipis kertas namun sangat tinggi sehingga ujung sirip hampir sama dinginnya dengan udara sekitar.</p>
  </details>

  <details>
  <summary><h3>C. Resistansi penyebaran panas (spreading resistance) pada pelat dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan resistansi termal ketika sumber panas kecil menempel di tengah pelat dasar heatsink yang jauh lebih luas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep penyempitan jalur fluks panas di dekat die/tab</li>
    <li>Rumus pendekatan Lee–Song–Au untuk pelat persegi/lingkaran</li>
    <li>Mengapa menebalkan pelat dasar menurunkan spreading resistance</li>
    <li>Rujukan: Lee, S., Song, S., Au, V., &amp; Moran, K. P. (1995), Constriction/Spreading Resistance Model</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari sumber panas ekuivalen ($r_1$), jari-jari pelat heatsink ekuivalen ($r_2$), tebal dasar ($t_b$), dan resistansi penyebaran ($R_{sp}$, °C/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi penyebaran $\psi_{max} = \frac{1}{\sqrt{\pi}} (1 - \varepsilon)^{3/2}$ dengan $\varepsilon = r_1/r_2$ sehingga $R_{sp} \approx \frac{\psi_{max}}{k r_1 \sqrt{\pi}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sumber panas $1\text{ cm}^2$ ($r_1=0{,}0056\text{ m}$) pada pelat aluminium $100\text{ cm}^2$ ($r_2=0{,}056\text{ m}$, $\varepsilon=0{,}1$) dengan $k=167$: faktor $(1-0{,}1)^{1{,}5}=0{,}854$, memberi estimasi awal $R_{sp} \approx 0{,}854 / (3{,}14 \times 167 \times 0{,}0056) = 0{,}29\text{ °C/W}$. Latihan: evaluasi penurunan jika disisipkan pelat penyebar tembaga ($k=385$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan analitis cepat untuk desain awal sebelum simulasi numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa modul daya besar menggunakan baseplate tembaga sebelum ditempel ke heatsink aluminium.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh permukaan pelat dasar heatsink bersuhu seragam saat komponen kecil melepas daya sangat tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan jenis heatsink: ekstrusi, bonded-fin, skived-fin, dan pin-fin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknologi manufaktur heatsink yang paling cocok untuk ruang fisik dan arah aliran udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tinggi-ke-celah (aspect ratio) tiap proses</li>
    <li>Keunggulan pin-fin untuk aliran udara segala arah</li>
    <li>Batasan biaya ekstrusi versus skived-fin</li>
    <li>Rujukan: Aavid / Boyd Thermal Design Catalog (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek ($AR = H / S$) dan densitas sirip (fin per inci / FPI).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekstrusi untuk biaya terendah ($AR \le 10$), skived-fin untuk kepadatan tinggi pada kipas kuat ($AR \le 25$), dan pin-fin untuk konveksi alami multi-arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah amplifier 100 W ruang terbatas membutuhkan $R_{\theta SA} \le 1{,}5\text{ °C/W}$ dengan kipas kecil bertekanan statis tinggi; skived-fin memungkinkan celah $2\text{ mm}$ ($AR=15$) sehingga volume turun $35\%$ dibanding ekstrusi standar. Latihan: pilih jenis heatsink terbaik untuk catu daya LED luar ruang tanpa kipas.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan rekayasa pemilihan produk komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan praktis ketika memilih nomor komponen katalog di Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih heatsink skived-fin rapat untuk aplikasi tanpa kipas.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh ketebalan pelat dasar terhadap distribusi panas lateral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ketebalan minimum pelat dasar heatsink agar suhu dasar merata di sepanjang deretan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio ketebalan dasar terhadap tinggi sirip</li>
    <li>Keseimbangan massa, biaya aluminium, dan keseragaman suhu</li>
    <li>Pemasangan heat pipe datar tertanam (opsional)</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal pelat dasar ($t_b$, mm) dan jatuh suhu lateral ($\Delta T_{lat}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebagai aturan desain awal untuk heatsink konveksi alami/paksa umum, jaga $t_b \ge 3\text{–}6\text{ mm}$ untuk sumber daya tersebar dan $6\text{–}10\text{ mm}$ untuk satu sumber panas terpusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika daya $30\text{ W}$ mengalir menyamping melintasi penampang pelat selebar $50\text{ mm}$ sejauh $40\text{ mm}$ pada aluminium ($k=167$): dengan $t_b=2\text{ mm}$, $R_{lat} = 0{,}04/(167\times 0{,}05\times 0{,}002) = 2{,}40\text{ °C/W}$; dengan $t_b=6\text{ mm}$, $R_{lat}$ turun menjadi $0{,}80\text{ °C/W}$. Latihan: hitung pengurangan $\Delta T_{lat}$ pada daya separuh ($15\text{ W}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pelat logam padat aluminium/tembaga.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan efisiensi sirip pada subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi tebal pelat dasar di bawah $2\text{ mm}$ hanya demi menghemat berat tanpa memperhitungkan lonjakan suhu lokal di bawah komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pendinginan Konveksi Alami dan Jarak Sirip Optimum</h2></summary>

<p><strong>Catatan:</strong> Konveksi alami mengandalkan gaya apung udara panas tanpa kipas sehingga senyap dan bebas perawatan mekanis. Bab ini mengupas korelasi Elenbaas untuk jarak sirip optimum, pengaruh orientasi sirip, dan efek ketinggian pemasangan.</p>

  <details>
  <summary><h3>A. Mekanisme gaya apung udara dan lapisan batas termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan terjadinya aliran cerobong alami di antara sirip vertikal dan penyebab hambatan aliran saat celah terlalu sempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan lapisan batas termal pada kedua sisi sirip</li>
    <li>Gejala choked flow saat dua lapisan batas bertemu</li>
    <li>Mengapa konveksi alami lebih baik pada sirip vertikal</li>
    <li>Rujukan: Bergman et al. (2011), Fundamentals of Heat and Mass Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal lapisan batas ($\delta$, mm), jarak antar-sirip ($S$, mm), dan tinggi sirip ($L$, m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencegah penyumbatan aliran udara alami, jaga jarak antar-sirip $S \ge 2\delta$, yang pada suhu operasi $60\text{–}80\text{ °C}$ umumnya berada di rentang $6\text{–}12\text{ mm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah heatsink lebar $60\text{ mm}$ diisi 12 sirip tebal $1{,}5\text{ mm}$ menyisakan celah $S = (60 - 18)/11 = 3{,}82\text{ mm}$. Pada konveksi alami, celah ini terlampau sempit sehingga performa turun; kurangi menjadi 6–7 sirip ($S \approx 8\text{–}10\text{ mm}$). Latihan: hitung $S$ ideal untuk heatsink lebar $100\text{ mm}$ dengan tebal sirip $2\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tekanan atmosfer normal tanpa kipas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam prinsip bilangan Rayleigh Bab 2E ke geometri sirip Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memadatkan sebanyak mungkin sirip pada heatsink pasif dengan asumsi luas permukaan lebih besar selalu lebih dingin.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi Elenbaas untuk jarak sirip optimum ($S_{opt}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak antar-sirip optimum untuk pelat vertikal isotermal pada kondisi konveksi alami menggunakan korelasi Elenbaas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan Rayleigh saluran $Ra_S$</li>
    <li>Rumus praktis $S_{opt} = 2{,}71 (Ra_S / S^3)^{-1/4}$</li>
    <li>Kompromi jumlah sirip versus aliran udara</li>
    <li>Rujukan: Bar-Cohen &amp; Rohsenow (1984), Thermally Optimum Spacing of Vertical Plates</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak optimum ($S_{opt}$, m), tinggi pelat vertikal ($L$, m), koefisien ekspansi termal ($\beta = 1/T_f$), dan properti udara pada suhu film $T_f = (T_s+T_a)/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $Ra_L = \frac{g \beta (T_s - T_a) L^3}{\nu \alpha}$. Jarak optimum pelat vertikal ialah $S_{opt} \approx 2{,}714 L \cdot Ra_L^{-1/4}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $L = 0{,}10\text{ m}$, $T_s=75\text{ °C}$, $T_a=25\text{ °C}$ ($T_f=323\text{ K}$), sifat udara menghasilkan $Ra_L \approx 3{,}8\times 10^6$. Maka $Ra_L^{-1/4} \approx 0{,}0226$, dan $S_{opt} = 2{,}714 \times 0{,}10 \times 0{,}0226 = 0{,}0061\text{ m}$ ($6{,}1\text{ mm}$). Latihan: hitung $S_{opt}$ jika tinggi pelat diperpanjang ke $L=0{,}20\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi saluran terbuka di sisi atas dan bawah dengan aliran udara tidak terhalang penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik awal penentuan geometri heatsink pasif sebelum simulasi atau uji lab.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Elenbaas pada heatsink yang dipasang miring atau terkurung rapat di bagian atas.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh orientasi pemasangan: vertikal, horizontal, dan terbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi nilai $R_{\theta SA}$ lembar data ketika orientasi fisik heatsink tidak sesuai dengan kondisi uji vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor koreksi orientasi vertikal (1,0×)</li>
    <li>Penurunan efektivitas saat sirip dipasang horizontal (1,2–1,4×)</li>
    <li>Kasus terburuk sirip menghadap ke bawah</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi vertikal nominal ($R_{\theta,vert}$) dan faktor penalti orientasi ($f_{orient}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan resistansi katalog dengan faktor orientasi konservatif: $R_{\theta SA,eff} = f_{orient} \cdot R_{\theta,vert}$, dengan $f_{orient} \approx 1{,}0$ (vertikal), $1{,}25$ (horizontal sirip atas), dan $1{,}4\text{–}1{,}5$ (sirip bawah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink berkatalog $R_{\theta,vert} = 3{,}2\text{ °C/W}$ terpaksa dipasang mendatar menghadap ke atas ($f_{orient}=1{,}25$) sehingga $R_{\theta SA,eff} = 4{,}0\text{ °C/W}$. Pada $P_d=15\text{ W}$, suhu dasar naik ekstra $15\times 0{,}8 = 12\text{ °C}$. Latihan: hitung kenaikan suhu bila dipasang terbalik ($f_{orient}=1{,}45$).</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor empiris awal; verifikasi termokopel tetap diperlukan di Bab 22.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam peninjauan desain mekanis kotak penutup produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang posisi sirip vertikal di gambar CAD, tetapi membiarkan pengguna memasang perangkat secara horizontal.</p>
  </details>

  <details>
  <summary><h3>D. Ruang bebas ventilasi dan efek pembatasan selungkup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang ukuran bukaan ventilasi atas-bawah pada penutup pasif agar efek cerobong alami tidak tercekik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Area ventilasi bebas efektif (free open area)</li>
    <li>Jarak bebas di atas dan di bawah heatsink</li>
    <li>Penempatan komponen paling panas di zona aliran masuk terdingin</li>
    <li>Rujukan: Aavid Thermal Enclosure Design Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio bukaan bersih ($\phi_{open}$) dan luas ventilasi minimum ($A_{vent}$, $\text{cm}^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan celah kosong minimal $15\text{–}25\text{ mm}$ di bawah dan atas sirip vertikal, serta pastikan luas bukaan bersih kisi-kisi ventilasi minimal $1{,}5\text{–}2\times$ luas penampang aliran antar-sirip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kisi pelindung plastik hanya memiliki $45\%$ rasio bukaan bebas dan dibutuhkan area aliran bersih $27\text{ cm}^2$, maka luas kisi-kisi fisik yang harus dibuat ialah $27 / 0{,}45 = 60\text{ cm}^2$. Latihan: hitung luas bukaan jika memakai jaring logam $70\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ventilasi pasif kotak elektronik; tidak membahas HVAC gedung.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan kenaikan suhu udara internal pada Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup lubang atas tepat di atas heatsink sehingga panas terperangkap di puncak selungkup.</p>
  </details>

  <details>
  <summary><h3>E. Penurunan performa konveksi alami akibat daya rendah dan $\Delta T$ kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva ketergantungan $R_{\theta SA}$ terhadap kenaikan suhu $\Delta T_{sa}$ pada lembar data heatsink pasif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan non-linier $h \propto \Delta T^{0{,}25}$</li>
    <li>Mengapa $R_{\theta SA}$ membesar saat daya sangat kecil</li>
    <li>Pembacaan grafik $R_{\theta SA}$ vs $\Delta T$ katalog</li>
    <li>Rujukan: Fischer Elektronik / Wakefield-Vette Heatsink Catalogs (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi acuan ($R_{\theta 0}$ pada $\Delta T_0 = 50\text{ °C}$) dan kenaikan suhu aktual ($\Delta T_{sa}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi skala konveksi alami $R_{\theta}(\Delta T) \approx R_{\theta 0} \left(\frac{\Delta T_0}{\Delta T_{sa}}\right)^{0{,}2}$ hingga $^{0{,}25}$ untuk memperkirakan perubahan performa pada beban parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink berspesifikasi $R_{\theta 0} = 4{,}0\text{ °C/W}$ pada $\Delta T_0 = 50\text{ °C}$ akan memiliki performa sedikit lebih buruk pada $\Delta T_{sa} = 20\text{ °C}$, yaitu $4{,}0 \times (50/20)^{0{,}2} = 4{,}80\text{ °C/W}$. Latihan: hitung nilai $R_\theta$ saat $\Delta T_{sa} = 70\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Korelasi sederhana hanya untuk udara tenang alami.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi estimasi anggaran termal beban rendah dan uji validasi Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $R_{\theta SA}$ konveksi alami bernilai tetap konstan dari $1\text{ W}$ hingga $100\text{ W}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pendinginan Konveksi Paksa, Kurva Kipas, dan Impedansi Aliran</h2></summary>

<p><strong>Catatan:</strong> Ketika konveksi alami tidak lagi sanggup menjaga suhu dalam anggaran, aliran udara paksa dengan kipas menjadi solusi utama. Bab ini mengajarkan cara mencocokkan kurva kipas dengan impedansi sistem serta menangani fenomena bypass aliran.</p>

  <details>
  <summary><h3>A. Karakteristik kurva P–Q kipas dan impedansi sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik kerja debit udara aktual dengan memotongkan kurva tekanan statis kipas dan kurva impedansi penutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti free-air flow ($Q_{max}$) versus static pressure ($P_{max}$)</li>
    <li>Persamaan impedansi parabolik sistem $\Delta P = K Q^2$</li>
    <li>Alasan debit nyata selalu lebih kecil dari angka katalog</li>
    <li>Rujukan: Sunon / Delta Electronics Fan Application Notes (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debit udara ($Q$, CFM atau $\text{m}^3/\text{h}$), tekanan statis ($\Delta P$, Pa atau $\text{mmH}_2\text{O}$), dan koefisien impedansi ($K$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik kerja berada di perpotongan kurva kipas dengan kurva sistem $\Delta P_{sys} = K Q^2$. Untuk operasi senyap dan stabil, pilih titik kerja di antara $40\text{–}70\%$ dari $Q_{max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas $40\text{ CFM}$ dipasang pada kotak dengan hambatan filter + sirip rapat sehingga titik kerja turun ke $18\text{ CFM}$. Jika daya total $70\text{ W}$, kenaikan suhu udara ialah $\Delta T = 1{,}76 \times 70 / 18 = 6{,}84\text{ °C}$ (bukan $3{,}08\text{ °C}$ dari angka free-air). Latihan: evaluasi dua kipas paralel versus seri.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan hidrolik aliran udara stasioner; tidak membahas akustik psycho-acoustic lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kecepatan udara riil untuk pembacaan grafik $R_{\theta SA}$ pada subbab berikut.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kipas berdasarkan angka CFM bebas tertinggi tanpa memeriksa kurva tekanan statis saat melewati kisi sirip.</p>
  </details>

  <details>
  <summary><h3>B. Konversi kecepatan udara linier ($v$) ke penurunan $R_{\theta SA}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan aliran udara melintasi kanal sirip dan membaca kurva penurunan resistansi termal heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi $v = Q / A_{flow}$</li>
    <li>Grafik katalog $R_{\theta SA}$ terhadap kecepatan aliran (m/s atau LFM)</li>
    <li>Hukum penyusutan hasil (diminishing returns) di atas $5\text{ m/s}$</li>
    <li>Rujukan: Aavid / Boyd Forced Convection Heatsink Curves (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan udara ($v$, m/s; $1\text{ m/s} \approx 197\text{ LFM}$) dan luas penampang bersih antar-sirip ($A_{flow}$, $\text{m}^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A_{flow} = N_{gap} \cdot S \cdot H$, lalu $v = Q / A_{flow}$. Baca grafik vendor pada kecepatan $v$ tersebut (atau dekati skala $R_{\theta}(v) \propto v^{-0{,}5}$ hingga $v^{-0{,}6}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Debit $Q = 18\text{ CFM} = 0{,}0085\text{ m}^3/\text{s}$ mengalir melalui 10 celah lebar $3\text{ mm}$ tinggi $40\text{ mm}$ ($A_{flow} = 10\times 0{,}003\times 0{,}04 = 0{,}0012\text{ m}^2$). Kecepatan rata-rata jika tanpa bypass ialah $v = 0{,}0085/0{,}0012 = 7{,}08\text{ m/s}$. Latihan: hitung ulang jika $50\%$ udara lolos keluar jalur sirip.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan profil kecepatan seragam di sepanjang celah sirip.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke perhitungan efisiensi sirip Bab 12B pada nilai $h$ tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan luas total pelat muka kipas sebagai $A_{flow}$ tanpa mengurangi ketebalan sirip.</p>
  </details>

  <details>
  <summary><h3>C. Mitigasi bypass aliran udara menggunakan shroud dan baffle</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian aliran akibat celah terbuka di sekitar heatsink dan merancang pengarah aliran sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Udara selalu memilih jalur resistansi hidrolik terkecil</li>
    <li>Penggunaan baffle busa atau plastik tipis penutup celah samping</li>
    <li>Posisi kipas dorong (push) versus tarik (pull)</li>
    <li>Rujukan: Electronics Cooling Magazine, Flow Bypass Analysis (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi aliran aktif melewati sirip ($\eta_{flow}$) dan celah samping heatsink ($w_{gap}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup celah samping dan atas sirip dengan jarak maksimal $2\text{ mm}$ agar $\eta_{flow} \ge 0{,}85$. Perhatikan bahwa sistem pull mengurangi pusaran panas balik ke bantalan kipas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila celah samping selebar $15\text{ mm}$ dibiarkan terbuka, $\eta_{flow}$ bisa jatuh ke $0{,}45$, memangkas kecepatan efektif dari $4\text{ m/s}$ menjadi $1{,}8\text{ m/s}$ dan menaikkan $R_{\theta SA}$ sebesar $(4/1{,}8)^{0{,}5} = 1{,}49\times$. Latihan: estimasi peningkatan daya aman jika baffle dipasang.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perutean udara mekanis dasar dalam kotak elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi asumsi kecepatan efektif yang dipakai pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kipas besar di pintu kotak tanpa mengarahkan alirannya tepat menembus kanal sirip heatsink.</p>
  </details>

  <details>
  <summary><h3>D. Koreksi ketinggian tempat tinggal (altitude derating) untuk udara tipis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan suhu udara dan penurunan efektivitas pendinginan pada peralatan yang beroperasi di dataran tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan kerapatan udara $\rho$ terhadap ketinggian</li>
    <li>Kenaikan $\Delta T_{air}$ karena kapasitas panas volumetrik turun</li>
    <li>Aturan derating tegangan dan termal di atas $2000\text{ m}$</li>
    <li>Rujukan: IEC 60950-1 / IEC 62368-1; Sunon Fan Engineering (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketinggian lokasi ($z$, m dpl) dan rasio kerapatan udara ($\rho / \rho_0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ketinggian $z$, gunakan faktor koreksi kerapatan mendekati $\rho/\rho_0 \approx (1 - 2{,}256\times 10^{-5} z)^{4{,}256}$. Kenaikan suhu udara naik berbanding terbalik terhadap rasio tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ketinggian $z = 2500\text{ m}$, rasio kerapatan udara ialah $(1-2{,}256\times 10^{-5}\times 2500)^{4{,}256} = 0.781$. Kenaikan suhu udara yang semula $10\text{ °C}$ di permukaan laut meningkat menjadi $10 / 0.781 = 12.8\text{ °C}$. Latihan: hitung pada ketinggian $4000\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan pendinginan konveksi udara di ketinggian; efek busur listrik hanya disebutkan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter penting pada tabel spesifikasi lingkungan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjamin alat bekerja di kota pegunungan berdasarkan hasil uji saja di laboratorium pesisir.</p>
  </details>

  <details>
  <summary><h3>E. Kendali kecepatan kipas PWM dan keandalan umur bantalan kipas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kurva PWM kipas berbasis suhu NTC serta memperhitungkan umur layanan bantalan ($L_{10}$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan bantalan sleeve, ball, dan fluid dynamic (FDB)</li>
    <li>Strategi histeresis kecepatan kipas untuk mencegah suara berosilasi</li>
    <li>Pemantauan sinyal tachometer terhadap kegagalan kipas macet</li>
    <li>Rujukan: Intel 4-Wire PWM Fan Specification; NMB Bearing Life Guide (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus kerja PWM ($\%$), kecepatan putar ($RPM$), dan umur keandalan $L_{10}$ pada $40\text{ °C}$ (jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan suhu NTC ke kurva PWM linier: kecepatan minimum $25\%$ di bawah $45\text{ °C}$, naik linier ke $100\%$ di $75\text{ °C}$. Aktifkan alarm atau derating daya jika tachometer membaca 0 RPM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas bantalan bola berumur $L_{10}=70.000\text{ jam}$ pada $40\text{ °C}$ umumnya mengalami penurunan umur separuh setiap kenaikan suhu operasi bantalan $10\text{–}15\text{ °C}$. Jika diletakkan di aliran keluar $65\text{ °C}$, umur efektif turun mendekati $20.000\text{ jam}$ ($pprox 2{,}3\text{ tahun}$). Latihan: hitung manfaat menaruh kipas di sisi udara masuk yang lebih dingin.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen daya dan kendali kipas DC 12 V / 24 V.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke sirkuit pembacaan NTC pada Bab 19 dan proteksi TSD Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan kipas pada sisi udara buang paling panas tanpa memeriksa batas suhu maksimum bantalan dan motor.</p>
  </details>

  <details>
  <summary><h3>F. Pengelolaan akustik kipas dan pengurangan derau aliran udara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menekan kebisingan kipas konveksi paksa dengan mengendalikan kecepatan putar dan menjauhkan penghalang dari bilah kipas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum skala kebisingan terhadap kecepatan ($\Delta dB \approx 50 \log_{10}(RPM_2/RPM_1)$)</li>
    <li>Jarak bebas minimal antara kisi pelindung dan rotor kipas</li>
    <li>Manfaat profil PWM terhadap kenyamanan akustik</li>
    <li>Rujukan: Delta Electronics / Sunon Fan Acoustic Guidelines (2022)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat tekanan suara ($L_p$, dBA) dan kecepatan putar kipas ($RPM_1, RPM_2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi akustik $\Delta L_p \approx 50 \log_{10}(RPM_2 / RPM_1)$. Menurunkan kecepatan kipas sebesar $20\%$ memangkas kebisingan sekitar $4{,}8\text{ dBA}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kipas menghasilkan $42\text{ dBA}$ pada $4000\text{ RPM}$. Jika diturunkan ke $3000\text{ RPM}$ saat beban parsial, kebisingan turun sebesar $50 \log_{10}(0{,}75) = -6{,}25\text{ dBA}$ menjadi sekitar $35{,}8\text{ dBA}$. Latihan: hitung ulang jika kecepatan dipangkas separuh menjadi $2000\text{ RPM}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi akustik empiris sederhana untuk sistem pendinginan elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kendali kecepatan kipas PWM pada subbab 14E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang pelat kisi pelindung berlubang sempit menempel tepat pada bilah kipas sehingga menimbulkan suara dengung keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Radiasi Termal, Emisivitas, dan Efek Anodisasi Permukaan</h2></summary>

<p><strong>Catatan:</strong> Di lingkungan tanpa kipas, warna dan lapisan permukaan heatsink dapat mengubah laju pelepasan panas hingga puluhan persen melalui mekanisme radiasi inframerah. Bab ini mengulas fisika emisivitas serta batasan efektif anodisasi hitam.</p>

  <details>
  <summary><h3>A. Emisivitas inframerah versus warna tampak secara kasatmata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyerapan cahaya tampak dan emisivitas radiasi termal inframerah jauh pada panjang gelombang $8\text{–}14\text{ }\mu\text{m}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aluminium polos ($arepsilon \approx 0{,}05\text{–}0{,}10$)</li>
    <li>Anodisasi hitam maupun anodisasi bening ($arepsilon \approx 0{,}80\text{–}0{,}90$)</li>
    <li>Mengapa anodisasi bening hampir seefektif hitam untuk radiasi dalam ruang</li>
    <li>Rujukan: Bergman et al. (2011); Infineon Heatsink design (2026)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emisivitas permukaan inframerah ($\varepsilon$, tanpa dimensi) pada pita suhu elektronik ($30\text{–}120\text{ °C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai $\varepsilon$ pita inframerah jauh, bukan warna tampak. Untuk penggunaan di dalam ruangan tanpa sinar matahari langsung, pilih lapisan anodisasi (bening atau hitam) atau cat tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_s=85\text{ °C}$, $T_a=35\text{ °C}$, dan luas terpapar $0{,}025\text{ m}^2$, aluminium polos ($arepsilon=0{,}08$) hanya meradiasikan $0{,}08\times 5{,}67\times 10^{-8}\times 0{,}025\times (358{,}15^4-308{,}15^4) = 0{,}85\text{ W}$, sedangkan anodisasi ($arepsilon=0{,}85$) meradiasikan $9{,}02\text{ W}$ (lebih dari $10\times$ lipat). Latihan: hitung selisih daya jika $T_s$ hanya $60\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada radiasi termal dalam ruangan; pengaruh beban surya luar ruang disinggung singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam hukum Stefan–Boltzmann dari Bab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cat putih tidak bisa memancarkan panas inframerah dengan baik hanya karena warnanya terang.</p>
  </details>

  <details>
  <summary><h3>B. Faktor pandang (view factor) antar-sirip heatsink</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan luas radiasi efektif heatsink bersirip jauh lebih kecil daripada luas total basah konveksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Radiasi yang dipancarkan dinding sirip kiri akan diserap sirip kanan</li>
    <li>Konsep amplop luar (projected outer envelope)</li>
    <li>Heatsink bersirip jarang memiliki faktor pandang lebih baik</li>
    <li>Rujukan: Incropera et al. (2007), Introduction to Heat Transfer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pandang ($F_{12}$), luas permukaan basah ($A_s$), dan luas radiasi efektif ($A_{rad,eff}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi orde pertama pada heatsink bersirip sejajar, gunakan luas amplop proyeksi luar $A_{rad,eff} \approx W\cdot L + 2H\cdot L + 2H\cdot W$ (bukan jumlah total seluruh dinding sirip).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink berukuran $W=0{,}08\text{ m}$, $L=0{,}10\text{ m}$, $H=0{,}04\text{ m}$ dengan 12 sirip memiliki $A_s = 0{,}104\text{ m}^2$, tetapi luas amplop radiasi keluar hanya $A_{rad,eff} \approx 0{,}008 + 0{,}008 + 0{,}0064 = 0{,}0224\text{ m}^2$. Latihan: hitung porsi daya radiasi terhadap konveksi jika $h_r=6$ dan $h_c=7\text{ W/(m}^2\cdot\text{K)}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan amplop luar konservatif untuk desain awal tanpa ray-tracing.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkoreksi perhitungan radiasi pada Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan luas seluruh sisi dalam sirip dengan rumus Stefan–Boltzmann sehingga menghasilkan prediksi radiasi berlebihan.</p>
  </details>

  <details>
  <summary><h3>C. Dampak ketebalan lapisan anodisasi dan cat terhadap konduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan lapisan cat pelindung justru menghambat konduksi panas dari permukaan logam ke udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketebalan lapisan anodisasi ($10\text{–}25\text{ }\mu\text{m}$) versus cat tebal ($\gt 100\text{ }\mu\text{m}$)</li>
    <li>Risiko lapisan anodisasi isolatif pada bidang kontak TIM</li>
    <li>Rekomendasi masking permukaan kontak sebelum anodisasi</li>
    <li>Rujukan: Aavid Surface Finish Application Note (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal lapisan ($t_c$, m) dan konduktivitas lapisan ($k_c \approx 0{,}2\text{–}1{,}5\text{ W/(m}\cdot\text{K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung resistansi tambahan lapisan $R_{\theta,coat} = \frac{t_c}{k_c A}$. Pada permukaan kontak komponen, wajib di-masking agar logam tetap terbuka rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lapisan cat tebal $0{,}15\text{ mm}$ ($k_c=0{,}2\text{ W/(m}\cdot\text{K)}$) pada area kontak kecil $2\text{ cm}^2$ menambah resistansi $0{,}00015 / (0{,}2\times 2\times 10^{-4}) = 3{,}75\text{ °C/W}$! Pada $P_d=10\text{ W}$, suhu melonjak $+37{,}5\text{ °C}$. Latihan: bandingkan dengan anodisasi tipis $15\text{ }\mu\text{m}$ ($k=1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada lapisan permukaan heatsink elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung ke kerataan dan kontak TIM pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecat seluruh heatsink termasuk permukaan datar tempat MOSFET dipasang dengan cat semprot tebal.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan efektivitas radiasi pada konveksi alami vs paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapan biaya tambahan anodisasi hitam sepadan terhadap penurunan suhu sambungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konveksi alami: radiasi menyumbang 25–45% pelepasan kalor</li>
    <li>Konveksi paksa: radiasi turun di bawah 5–10%</li>
    <li>Analisis biaya-manfaat pelapisan permukaan</li>
    <li>Rujukan: Infineon Developer Community (2026), Heatsink design</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kontribusi radiasi ($\eta_{rad} = Q_{rad} / (Q_{conv}+Q_{rad})$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\eta_{rad} = \frac{h_r A_{rad,eff}}{h_c A_s + h_r A_{rad,eff}}$. Investasikan pada anodisasi jika $\eta_{rad} \ge 20\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada heatsink tanpa kipas ($h_c=6$, $A_s=0{,}05$, $h_r=6$, $A_{rad}=0{,}02$), $h_r A_{rad} = 0{,}12$ dan $h_c A_s = 0{,}30$, sehingga radiasi menyumbang $0{,}12/0{,}42 = 28{,}6\%$ (anodisasi sangat bermanfaat). Dengan kipas ($h_c=40$), porsi radiasi turun ke $0{,}12/2{,}12 = 5{,}7\%$. Latihan: hitung ulang jika luas amplop diperbesar dua kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suhu dinding dalam selungkup dekat dengan $T_a$.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu keputusan optimasi biaya heatsink di Bab 12 dan studi kasus Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggarkan pelapisan anodisasi hitam mahal untuk heatsink tertutup kipas kencang di mana kontribusinya sangat kecil.</p>
  </details>

  <details>
  <summary><h3>E. Efek lingkungan dalam kotak penutup terhadap radiasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak panas pantulan dan absorpsi dinding kotak plastik maupun logam terhadap pelepasan radiasi heatsink.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu dinding penutup ($T_{wall}$) sebagai referensi radiasi sebenarnya</li>
    <li>Risiko memanaskan komponen sensitif di hadapan heatsink hitam</li>
    <li>Perisai radiasi reflektif tipis (bila diperlukan)</li>
    <li>Rujukan: Bergman et al. (2011)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur dinding kotak ($T_{wall}$, K) dan jarak radiasi ke komponen sensitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $T_a$ dengan $T_{wall}$ pada persamaan radiasi saat heatsink terkurung rapat. Hindari meletakkan kapasitor elektrolitik menghadap langsung permukaan heatsink bersuhu tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink $85\text{ °C}$ berada di dalam kotak tertutup berdinding $55\text{ °C}$ (bukan udara luar $25\text{ °C}$). Daya radiasi neto turun lebih dari separuh karena $\Delta T$ efektif menyempit dari $60\text{ °C}$ menjadi $30\text{ °C}$. Latihan: hitung rasio $(358^4 - 328^4)/(358^4 - 298^4)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model dua permukaan paralel sederhana untuk wawasan praktis desain.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan ambien lokal penutup pada Bab 9C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pelepasan radiasi heatsink dalam kotak seolah-olah melihat langsung ke ruangan terbuka yang dingin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Manajemen Termal PCB: Bidang Tembaga, Thermal Via, dan SMD</h2></summary>

<p><strong>Catatan:</strong> Pada modul berdaya rendah hingga menengah ($1\text{–}10\text{ W}$), PCB FR-4 itu sendiri berfungsi sebagai heatsink utama bagi paket SMD seperti QFN, DPAK, dan TO-263. Bab ini membahas desain copper pour dan array thermal via secara kuantitatif.</p>

  <details>
  <summary><h3>A. Pelepasan panas melalui bidang tembaga dan ketebalan copper (1 oz vs 2 oz)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan penurunan $R_{\theta JA}$ akibat penambahan luas dan ketebalan bidang tembaga pada PCB FR-4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketebalan 1 oz ($35\text{ }\mu\text{m}$) versus 2 oz ($70\text{ }\mu\text{m}$)</li>
    <li>Efek titik jenuh penyebaran panas di atas luas $\approx 6\text{–}9\text{ cm}^2$</li>
    <li>Penggunaan kedua sisi papan (top dan bottom plane)</li>
    <li>Rujukan: Texas Instruments SLVA462, Estimating Junction Temperature (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas bidang tembaga ($A_{cu}$, $\text{cm}^2$), ketebalan tembaga ($t_{cu}$, $\mu$m), dan resistansi efektif ($R_{\theta JA,eff}$, °C/W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurva empiris datasheet untuk memilih luas $A_{cu}$. Sebagai patokan orde pertama untuk 1 sisi 1 oz di udara tenang, $R_{\theta SA} \approx 60\text{–}90\text{ °C/W}$ untuk $1\text{ cm}^2$ dan turun ke $25\text{–}35\text{ °C/W}$ untuk $6\text{ cm}^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket SOIC-8 PowerPAD memiliki $R_{\theta JA} = 110\text{ °C/W}$ pada pad minimum, tetapi turun menjadi $42\text{ °C/W}$ dengan bidang tembaga $6\text{ cm}^2$ (2 oz) di lapisan atas dan bawah dihubungkan via. Pada $P_d=1{,}8\text{ W}$ dan $T_a=45\text{ °C}$, $T_j$ turun dari $243\text{ °C}$ (gagal) ke $120{,}6\text{ °C}$ (aman). Latihan: hitung batas $P_d$ bila $T_a=60\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada PCB standar FR-4; papan inti logam (MCPCB) dibahas ringkas pada subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan parameter $R_{\theta JB}$ Bab 5D langsung ke tata letak papan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat bidang tembaga sangat luas namun terputus oleh jalur sinyal tipis sehingga panas tidak bisa menyebar.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan resistansi termal tunggal dan larik thermal via</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah dan ukuran thermal via yang diperlukan untuk mengalirkan panas dari pad atas ke bidang bawah PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebal dinding pelapisan tembaga lubang ($25\text{ }\mu\text{m}$ standar)</li>
    <li>Diameter bor optimal ($0{,}3\text{ mm}$) untuk mencegah solder wicking</li>
    <li>Rumus resistansi paralel $N$ buah via</li>
    <li>Rujukan: Texas Instruments AN-2020 / SLVA462 (2022)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter luar bor ($d$, m), tebal pelapisan dinding ($t_{pl}$, m), tebal PCB ($L$, m), dan jumlah via ($N$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas cincin tembaga satu via $A_{via} = \pi [ (d/2)^2 - (d/2 - t_{pl})^2 ] \approx \pi d t_{pl}$, resistansi satu via $R_{via} = \frac{L}{k_{cu} A_{via}}$, lalu paralelkan $R_{array} = \frac{R_{via}}{N}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Via standar PCB $L=1{,}6\text{ mm}$, $d=0{,}3\text{ mm}$, $t_{pl}=25\text{ }\mu\text{m}$, $k_{cu}=385\text{ W/(m}\cdot\text{K)}$ memiliki $A_{via} \approx \pi(3\times 10^{-4})(2{,}5\times 10^{-5}) = 2{,}36\times 10^{-8}\text{ m}^2$, sehingga $R_{via} = 0{,}0016/(385\times 2{,}36\times 10^{-8}) = 176.4\text{ °C/W}$. Dengan $N=16$ via paralel, $R_{array} = 11.0\text{ °C/W}$. Latihan: hitung $R_{array}$ jika dipakai $N=25$ via.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan konduksi paralel tipis melalui bahan dielektrik FR-4 di sekitar via.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan resistansi jalur papan ($R_{\theta,board}$) pada jaringan paralel Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sedikit via berdiameter sangat besar ($1{,}0\text{ mm}$) di bawah QFN yang justru menyedot timah solder saat reflow.</p>
  </details>

  <details>
  <summary><h3>C. Trik penempatan solder mask dan thermal relief pada pad daya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan sambungan termal padat (direct connect) wajib digunakan menggantikan thermal relief spoked-pad.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Thermal relief untuk memudahkan penyolderan tangan vs sambungan penuh untuk panas</li>
    <li>Menutup sisi bawah via (tented) untuk mencegah kebocoran solder</li>
    <li>Pola stensil pasta solder bersegmen (window-pane) pada exposed pad</li>
    <li>Rujukan: IPC-7093; Texas Instruments QFN Layout Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio bukaan stensil ($\%$, umumnya $50\text{–}70\%$) dan lebar spoke relief.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan direct connect (tanpa thermal relief) untuk exposed pad pembawa panas utama. Atur bukaan stensil menjadi kisi terpisah 50–65% guna mencegah pengapungan komponen (floating) dan void udara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan thermal relief tipis dapat menaikkan resistansi lateral dari pad ke copper plane sebesar $10\text{–}20\text{ °C/W}$, yang pada daya $3\text{ W}$ langsung menaikkan suhu sambungan $+30\text{–}60\text{ °C}$. Latihan: periksa apakah ada komponen berdaya tinggi di papan yang masih memakai spoked thermal relief.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aturan tata letak CAD dan manufaktur SMT.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung akurasi pengukuran suhu papan $T_B$ di Bab 5D dan Bab 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu bukaan stensil raksasa $100\%$ di bawah QFN sehingga memicu gelembung udara besar di tengah solder.</p>
  </details>

  <details>
  <summary><h3>D. Jarak pemisahan termal antara sumber panas dan sensor/kapasitor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan zonasi termal PCB agar komponen panas tidak memanggang kapasitor elektrolitik, kristal, atau referensi tegangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian zona panas, zona daya menengah, dan zona sinyal sensitif</li>
    <li>Pemanfaatan slot udara (cut-out) tipis sebagai penghalang panas</li>
    <li>Arah penempatan komponen terhadap aliran udara kipas</li>
    <li>Rujukan: Analog Devices Thermal Layout Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pemisahan ($d_{sep}$, mm) dan profil peluruhan suhu radial di papan FR-4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan komponen sensitif suhu di hulu (upstream) aliran udara kipas dan pisahkan minimal $10\text{–}20\text{ mm}$ dari komponen sumber panas utama bila tidak ada kipas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitor elektrolitik diletakkan di hilir heatsink $80\text{ °C}$ menerima udara $60\text{ °C}$ yang memangkas umur $4\times$ lipat. Dengan memindahkannya ke hulu udara masuk ($35\text{ °C}$), umur layanan kembali optimal. Latihan: sketsa pemetaan ulang zona pada satu board catu daya.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip tata letak papan elektronik daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah degradasi dini umur kapasitor seperti dihitung pada Bab 3E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan referensi tegangan presisi atau NTC ambien tepat di samping jalur tembaga panas induktor.</p>
  </details>

  <details>
  <summary><h3>E. Papan inti logam (MCPCB) dan opsi heatsink SMD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan peningkatan ke PCB aluminium (MCPCB) atau heatsink tempel SMD lebih ekonomis daripada memperbesar FR-4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur lapisan MCPCB: tembaga, dielektrik termal, alas aluminium</li>
    <li>Resistansi dielektrik tipis pada MCPCB</li>
    <li>Heatsink tembaga/aluminium SMT yang disolder langsung ke copper pour</li>
    <li>Rujukan: Bergquist Thermal Clad Design Guide (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktivitas dielektrik ($k_d$, $\text{W/(m}\cdot\text{K)}$) dan tebal ($t_d$, $\mu$m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung resistansi vertikal MCPCB $R_{\theta,d} = \frac{t_d}{k_d A}$. Bandingkan dengan $R_{\theta,array}$ dari FR-4 untuk melihat penghematan suhu sambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>MCPCB berdielektrik $t_d=75\text{ }\mu\text{m}$ dengan $k_d=2{,}0\text{ W/(m}\cdot\text{K)}$ di bawah pad $2\text{ cm}^2$ memiliki $R_{\theta,d} = 7{,}5\times 10^{-5}/(2{,}0\times 2\times 10^{-4}) = 0{,}188\text{ °C/W}$, jauh di bawah FR-4 ber-via ($\approx 4\text{ °C/W}$). Latihan: hitung beda suhu pada disipasi $12\text{ W}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan pilihan substrat untuk kerapatan daya tinggi seperti LED daya dan driver motor kompak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum teknik pendinginan tanpa kipas di Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MCPCB otomatis bebas dari masalah penyebaran panas jika tidak dibautkan ke rangka logam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemilihan dan Karakteristik Termistor NTC untuk Proteksi</h2></summary>

<p><strong>Catatan:</strong> Berbeda dari heatsink yang bersifat pasif, rangkaian proteksi membutuhkan sensor suhu yang cepat, murah, dan tahan lama. Bab ini mengulas parameter inti termistor Negative Temperature Coefficient (NTC) untuk aplikasi proteksi panas berlebih.</p>

  <details>
  <summary><h3>A. Prinsip kerja oksida logam dan parameter nominal $R_{25}$ dan nilai Beta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi $R_{25}$ dan konstanta Beta ($B_{25/85}$ atau $B_{25/100}$) sesuai rentang suhu proteksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat penurunan resistansi eksponensial saat suhu naik</li>
    <li>Rentang nilai $R_{25}$ umum ($10\text{ k}\Omega$ hingga $100\text{ k}\Omega$)</li>
    <li>Pemilihan $B$ tinggi untuk sensitivitas tajam di sekitar ambang proteksi</li>
    <li>Rujukan: Vishay NTC Thermistors App Note 29053 (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi nominal pada $25\text{ °C}$ ($R_{25}$, $\Omega$), konstanta material Beta ($B$, K), dan koefisien suhu resistansi ($\alpha_T = -B/T^2$, $\%/\text{°C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sensitivitas relatif di titik proteksi: $\alpha_T = -\frac{B}{T^2} \times 100\%$ (dengan $T$ dalam Kelvin). Pilih $R_{25}$ yang tidak terlalu rendah agar arus bias kecil dan tidak terlalu tinggi agar tahan derau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Termistor $10\text{ k}\Omega$ dengan $B=3950\text{ K}$ pada suhu operasi $25\text{ °C}$ ($298{,}15\text{ K}$) memiliki $\alpha_T = -3950/(298{,}15^2)\times 100 = -4{,}44\%/\text{°C}$. Pada $100\text{ °C}$ ($373{,}15\text{ K}$), sensitivitasnya turun menjadi $-2{,}84\%/\text{°C}$. Latihan: bandingkan dengan $B=3455\text{ K}$ pada $85\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sensor suhu NTC proteksi; tidak membahas NTC pembatas arus inrush (ICL) seri daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi pemodelan matematis Bab 18 dan desain rangkaian pembagi tegangan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $R_{25}$ terlalu rendah (misal $100\text{ }\Omega$) untuk rangkaian ukur presisi sehingga arus bias memicu pemanasan mandiri.</p>
  </details>

  <details>
  <summary><h3>B. Kemas dan lokasi pemasangan fisik NTC: SMD, bead, dan ring lug</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih paket fisik NTC yang menjamin kopling termal terbaik ke titik panas kritis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>NTC SMD 0603/0805 untuk suhu lokal PCB dekat MOSFET</li>
    <li>NTC bead/epoxy untuk diselipkan pada gulungan induktor/trafo</li>
    <li>NTC ring lug (NTCALUG) untuk dibaut langsung ke heatsink</li>
    <li>Rujukan: Vishay NTCALUG01T / TDK B57230–B57860 Datasheet (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak kopling termal, isolasi tegangan tinggi sensor, dan konstanta waktu termal ($	au_{th}$, s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih lokasi sedekat mungkin dengan titik terpanas (hotspot), pastikan tegangan isolasi selubung sensor memenuhi syarat keselamatan jika menempel pada tab bertegangan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NTC SMD 0603 yang diletakkan di pad PCB $1\text{ mm}$ dari tab MOSFET QFN memiliki selisih suhu kecil ($3\text{–}5\text{ °C}$), sedangkan jika diletakkan $20\text{ mm}$ jauhnya selisih bisa mencapai $25\text{–}35\text{ °C}$. Latihan: tentukan kemasan paling sesuai untuk memantau heatsink baut M4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan fisik dan instalasi mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mempengaruhi offset suhu ambang proteksi pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan NTC di tepi luar PCB yang dingin untuk memantau suhu komponen berdaya tinggi di tengah papan.</p>
  </details>

  <details>
  <summary><h3>C. Konstanta waktu termal ($	au_{th}$) dan faktor disipasi ($\delta_{th}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan kecepatan respons sensor NTC terhadap lonjakan suhu mendadak dan batas daya bias agar sensor tidak memanas sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\tau_{th}$: waktu mencapai $63{,}2\%$ perubahan suhu langkah</li>
    <li>Definisi faktor disipasi $\delta_{th}$ (mW/K)</li>
    <li>Perbedaan respons di udara diam versus terpasang di logam</li>
    <li>Rujukan: TDK Electronics (2023), NTC Thermistors Application Notes</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor disipasi ($\delta_{th}$, mW/K), daya disipasi sensor ($P_{NTC}$, mW), dan konstanta waktu termal ($\tau_{th}$, s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenaikan suhu akibat pemanasan mandiri dihitung dari $\Delta T_{sh} = \frac{P_{NTC}}{\delta_{th}}$. Untuk kesalahan $\lt 0{,}5\text{ °C}$, jaga $P_{NTC} \le 0{,}5 \cdot \delta_{th}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NTC SMD 0805 dengan $\delta_{th} = 5\text{ mW/K}$ dan $\tau_{th} = 10\text{ s}$ membutuhkan sekitar $5\tau_{th} = 50\text{ s}$ untuk membaca suhu langkah penuh di udara diam. Jika daya listriknya $1{,}2\text{ mW}$, galat pemanasan mandiri ialah $1{,}2/5 = 0{,}24\text{ °C}$. Latihan: hitung batas tegangan bias jika $R_{NTC}=1\text{ k}\Omega$ pada $100\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sensor NTC pasif; laju respons lebih lambat daripada dioda internal cip (Bab 21).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya proteksi TSD internal cip untuk lonjakan hubung singkat mikrodetik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan NTC eksternal pada heatsink untuk mematikan hubung singkat seketika pada MOSFET.</p>
  </details>

  <details>
  <summary><h3>D. Analisis toleransi $R_{25}$, toleransi Beta, dan galat bentuk kupu-kupu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung toleransi resistansi dan ketidakpastian suhu terburuk di titik ambang proteksi akibat variasi pabrikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi minimum di suhu kalibrasi $25\text{ °C}$</li>
    <li>Pelebaran toleransi di suhu tinggi (efek butterfly graph)</li>
    <li>Rumus propagasi galat $\Delta R/R$ ke $\Delta T$</li>
    <li>Rujukan: Vishay NTC App Note 29053 (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi awal ($\delta R_{25}$, $\%$), toleransi Beta ($\delta B$, $\%$), dan ketidakpastian suhu ($\Delta T_{err}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi $\frac{\Delta R}{R} \approx \delta R_{25} + B \left|\frac{1}{T} - \frac{1}{298{,}15}\right| \delta B$, lalu bagi dengan sensitivitas $|\alpha_T|$ untuk memperoleh galat suhu dalam °C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NTC $R_{25}=10\text{ k}\Omega \pm 1\%$ dan $B_{25/85}=3950\text{ K} \pm 1\%$ diuji di $85\text{ °C}$ ($358{,}15\text{ K}$): kontribusi $\delta B$ ialah $3950 \times |1/358{,}15 - 1/298{,}15| \times 0{,}01 = 2{,}22\%$. Total $\Delta R/R \approx 3{,}22\%$. Dengan $|\alpha_T|=3{,}08\%/\text{°C}$, galat suhu ialah $\pm 1{,}05\text{ °C}$. Latihan: hitung ulang jika memakai NTC $\pm 5\%$ dan $B \pm 3\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kasus terburuk deterministik satu sensor.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan margin aman penetapan titik trip komparator Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan akurasi suhu tetap $\pm 1\%$ sepanjang rentang $-40$ hingga $+125\text{ °C}$ hanya karena label datasheet menyebut $\pm 1\%$.</p>
  </details>

  <details>
  <summary><h3>E. Stabilitas jangka panjang dan perlindungan terhadap kondisi gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sensor NTC yang tahan terhadap kelembapan, getaran, dan merancang deteksi kegagalan kabel putus atau hubung singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran nilai resistansi (aging drift) setelah ribuan jam di suhu tinggi</li>
    <li>Deteksi open-circuit (terbaca sangat dingin) dan short-circuit (terbaca sangat panas)</li>
    <li>Sertifikasi AEC-Q200 untuk lingkungan keras</li>
    <li>Rujukan: TDK Electronics Application Notes (2023)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran resistansi maksimum ($\Delta R/R_{age}$, $\%$) dan jendela tegangan valid ($V_{min} \lt V_{NTC} \lt V_{max}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan deteksi gangguan di mikrokontroler: anggap kabel putus jika tegangan mendekati $V_{ref}$ penuh (misal $\gt 98\%$) dan hubung singkat jika mendekati $0\text{ V}$ (misal $\lt 2\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembagi tegangan $3{,}3\text{ V}$, jika NTC $10\text{ k}\Omega$ mengalami kabel putus, tegangan simpul menjadi $3{,}3\text{ V}$ yang terbaca seperti suhu $-100\text{ °C}$. Tanpa deteksi open-circuit, sistem mengira perangkat dingin padahal sebenarnya tidak terlindungi! Latihan: rancang ambang perangkat lunak untuk mendeteksi kabel putus.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada keandalan sistem penginderaan suhu elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi desain rangkaian gagal-aman (fail-safe) Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mode kegagalan kabel putus pada sensor NTC yang dipasang terpisah dengan konektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemodelan Kurva R–T NTC: Persamaan Beta dan Steinhart–Hart</h2></summary>

<p><strong>Catatan:</strong> Karena hubungan resistansi-temperatur NTC sangat non-linier, konversi yang akurat membutuhkan model matematis yang tepat. Bab ini menurunkan persamaan Beta, persamaan Steinhart–Hart tiga parameter, serta metode tabel pencari (lookup table) untuk mikrokontroler.</p>

  <details>
  <summary><h3>A. Persamaan eksponensial dua parameter (Model Beta)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistansi NTC pada sebarang suhu dan sebaliknya menghitung suhu dari hasil ukur resistansi menggunakan parameter Beta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus maju $R(T) = R_0 \exp[B(1/T - 1/T_0)]$</li>
    <li>Rumus inversi $T(R)$ dalam Kelvin lalu Celsius</li>
    <li>Batas akurasi di sekitar rentang suhu kalibrasi</li>
    <li>Rujukan: Vishay NTC App Note 29053 (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi acuan ($R_0$ pada $T_0=298{,}15\text{ K}$), konstanta Beta ($B$, K), dan temperatur absolut ($T$, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mencari suhu: $\frac{1}{T} = \frac{1}{T_0} + \frac{1}{B} \ln\left(\frac{R}{R_0}\right)$, lalu $T_C = T - 273{,}15$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NTC $R_{25}=10\text{ k}\Omega$, $B=3950\text{ K}$ terukur $R=1{,}2\text{ k}\Omega$. Maka $1/T = 1/298{,}15 + (1/3950)\ln(0{,}12) = 0.002817\text{ K}^{-1}$, memberi $T = 354.96\text{ K}$ atau $81.81\text{ °C}$. Latihan: hitung nilai $R$ pada $80\text{ °C}$ ($353{,}15\text{ K}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Model paling sederhana; akurasi terbaik ($\pm 1\text{ °C}$) hanya di sekitar rentang kalibrasi $25\text{–}85\text{ °C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Cukup memadai untuk penentuan nilai resistor ambang komparator Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma basis 10 (log10) menggantikan logaritma natural (ln) pada rumus Beta.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan koefisien Steinhart–Hart tiga titik kalibrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan karakteristik NTC dengan akurasi sangat tinggi ($\lt 0{,}1\text{ °C}$) di seluruh rentang $-40$ hingga $+125\text{ °C}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Steinhart–Hart: $1/T = A + B\ln R + C(\ln R)^3$</li>
    <li>Sistem tiga persamaan linier dari tiga titik data $(T_1, R_1), (T_2, R_2), (T_3, R_3)$</li>
    <li>Mengapa suku kuadrat $(\ln R)^2$ bernilai nol</li>
    <li>Rujukan: Steinhart &amp; Hart (1968); Vishay App Note 29053</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien Steinhart–Hart ($A, B, C$), resistansi ($R$, $\Omega$), dan suhu absolut ($T$, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 3 titik suhu mencakup rentang penuh (misal $0\text{ °C}$, $50\text{ °C}$, $100\text{ °C}$), susun matriks linier untuk $L_i = \ln(R_i)$ dan $Y_i = 1/T_i$, lalu selesaikan $[A, B, C]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk NTC $10\text{ k}\Omega$ standar dengan $A=1{,}129\times 10^{-3}$, $B=2{,}341\times 10^{-4}$, $C=8{,}775\times 10^{-8}$, pada $R=10.000\text{ }\Omega$ ($\ln R = 9{,}2103$): $1/T = 0{,}001129 + 0{,}002156 + 0{,}0000686 = 0{,}003354\text{ K}^{-1}$, memberi $T=298{,}15\text{ K} = 25{,}0\text{ °C}$. Latihan: evaluasi pada $R=1000\text{ }\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model presisi tinggi untuk termometri digital berbasis mikrokontroler.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketepatan dibandingkan model Beta subbab A pada suhu ekstrem dingin atau panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai resistansi dalam kilo-ohm ke koefisien yang dihitung untuk satuan ohm.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan galat model Beta terhadap Steinhart–Hart di suhu ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model matematis paling efisien berdasarkan anggaran memori mikrokontroler dan batas kesalahan yang diizinkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil galat kurva berbentuk S pada model Beta</li>
    <li>Galat mencapai $2\text{–}4\text{ °C}$ di $-20\text{ °C}$ atau $+120\text{ °C}$</li>
    <li>Trade-off komputasi logaritma floating-point</li>
    <li>Rujukan: Texas Instruments / Vishay NTC Accuracy Comparison (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat maksimum ($|T_{model} - T_{ref}|_{max}$, °C) di rentang kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model Beta untuk proteksi sederhana yang mentoleransi $\pm 2\text{ °C}$; gunakan Steinhart–Hart untuk pengukuran presisi $\le \pm 0{,}2\text{ °C}$ atau rentang lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika titik trip proteksi ada di $95\text{ °C}$ dan konstanta Beta ditentukan di $25/50\text{ °C}$, selisih model terhadap kurva riil bisa mencapai $1{,}8\text{ °C}$. Bila diganti parameter $B_{25/100}$, galat di $95\text{ °C}$ turun di bawah $0{,}3\text{ °C}$. Latihan: hitung ulang selisih jika ambang trip di $110\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis perbandingan numerik untuk firmware embedded.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan pemilihan algoritma ADC pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $B_{25/50}$ lembar data untuk menghitung ambang proteksi pada suhu $115\text{ °C}$.</p>
  </details>

  <details>
  <summary><h3>D. Tabel pencari (lookup table) dan interpolasi linier di mikrokontroler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggantikan fungsi logaritma mahal pada mikrokontroler 8-bit menggunakan tabel nilai ADC dan interpolasi linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan tabel tiap interval $5\text{ °C}$ atau $10\text{ °C}$</li>
    <li>Interpolasi linier antar-dua titik indeks tabel</li>
    <li>Penghematan memori flash dan waktu eksekusi CPU</li>
    <li>Rujukan: Microchip AN685, Thermistors in Single Supply Temperature Sensing (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Array indeks ADC ($ADC_k$), suhu ($T_k$, °C), dan galat interpolasi antar-titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari segmen $ADC_k \ge ADC_{meas} \ge ADC_{k+1}$, lalu hitung $T = T_k + (T_{k+1} - T_k) \frac{ADC_k - ADC_{meas}}{ADC_k - ADC_{k+1}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel mencatat $ADC(70\text{ °C})=280$ dan $ADC(80\text{ °C})=215$. Bila pembacaan ADC saat ini ialah $241$, maka $T = 70 + 10 \times (280-241)/(280-215) = 70 + 6{,}0 = 76{,}0\text{ °C}$. Latihan: hitung galat jika interval tabel diperlebar menjadi $20\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat cocok untuk mikrokontroler berbiaya rendah tanpa unit floating-point (FPU).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke desain pembagi tegangan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan interpolasi terlalu renggang pada daerah ujung kurva di mana kemiringan berubah drastis.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi offset satu titik di lini produksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi galat awal perangkat keras pembacaan NTC secara efisien dengan satu titik uji suhu ruangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber galat: toleransi resistor pull-up, $R_{25}$ NTC, dan referensi ADC</li>
    <li>Penyimpanan konstanta koreksi di memori EEPROM/Flash</li>
    <li>Penurunan variansi unit-ke-unit</li>
    <li>Rujukan: Vishay NTC App Note 29053 (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai terukur awal ($T_{raw}$) dan suhu referensi ruang ($T_{ref}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu ruang stabil $T_{ref}$, hitung galat awal $\Delta R_{ratio} = R_{meas}/R_{ideal}(T_{ref})$ lalu simpan faktor pengali kalibrasi tersebut untuk dipakai saat operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika unit pada suhu ruang tepat $25{,}0\text{ °C}$ membaca resistansi $10.220\text{ }\Omega$ (galat $+2{,}2\%$ akibat kombinasi NTC dan resistor pull-up), menyimpan faktor koreksi $10000/10220 = 0{,}9785$ menghilangkan seluruh galat offset awal. Latihan: identifikasi galat apa yang masih tersisa (misal $\delta B$).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur produksi volume tinggi untuk menghemat biaya komponen presisi $0{,}1\%$.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek pemodelan NTC sebelum memasuki rancangan rangkaian Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkalibrasi pada papan yang masih hangat sesaat setelah uji beban sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Rangkaian Pembaca NTC, Linearisasi, dan Pemanasan Mandiri</h2></summary>

<p><strong>Catatan:</strong> Untuk membaca perubahan resistansi NTC secara andal di lingkungan elektronika daya yang penuh derau pensaklaran, desain rangkaian pembagi tegangan, filter RC, serta pemilihan resistor linearisasi sangat menentukan.</p>

  <details>
  <summary><h3>A. Pemilihan resistor pull-up pembagi tegangan untuk sensitivitas maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai resistor seri tetap $R_s$ agar kemiringan $dV_{out}/dT$ maksimum tepat di sekitar suhu ambang proteksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian pembagi tegangan ratiometrik ke referensi ADC</li>
    <li>Teorema maksimum sensitivitas $R_s = R_{NTC}(T_{mid})$</li>
    <li>Mengurangi ketergantungan pada stabilitas tegangan suplai</li>
    <li>Rujukan: Microchip AN685, Thermistors in Single Supply Temperature Sensing (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor tetap seri ($R_s$, $\Omega$), resistansi NTC pada suhu titik tengah ($R_{NTC}(T_m)$), dan tegangan keluaran ($V_{out}$, V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sensitivitas optimal di suhu proteksi $T_{mid}$, pilih $R_s = R_{NTC}(T_{mid}) \frac{B - 2T_{mid}}{B + 2T_{mid}}$ (pendekatan praktis: $R_s \approx R_{NTC}(T_{mid})$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>NTC $10\text{ k}\Omega$ ($B=3950\text{ K}$) untuk proteksi pada $T_{mid}=85\text{ °C}$ ($358{,}15\text{ K}$) memiliki $R_{NTC}(85\text{ °C}) = 10000\cdot e^{3950(1/358{,}15 - 1/298{,}15)} = 1072\text{ }\Omega$. Pilih $R_s = 1{,}0\text{ k}\Omega$ (1%) daripada $10\text{ k}\Omega$ agar resolusi tegangan per °C paling tinggi di sekitar $85\text{ °C}$. Latihan: hitung beda tegangan antara $80\text{ °C}$ dan $90\text{ °C}$ dengan $V_{cc}=3{,}3\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada antarmuka analog satu suplai (single-supply).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai masukan komparator Bab 20 dan ADC mikrokontroler Bab 18D.</p>

  <h4>Kesalahan umum</h4>
  <p>Secara otomatis memasang resistor pull-up $10\text{ k}\Omega$ untuk semua aplikasi suhu tinggi sehingga resolusi di atas $85\text{ °C}$ sangat sempit.</p>
  </details>

  <details>
  <summary><h3>B. Linearisasi paralel resistor untuk rentang pengukuran lebar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistor paralel ($R_p$) yang mengubah kurva eksponensial NTC menjadi kurva berbentuk S dengan titik belok di tengah rentang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian kombinasi paralel NTC dan $R_p$</li>
    <li>Rumus titik infleksi untuk memilih $R_p$</li>
    <li>Kompromi penurunan sensitivitas terhadap linieritas</li>
    <li>Rujukan: TDK Electronics (2023), NTC Thermistors Application Notes</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor paralel linearisasi ($R_p$, $\Omega$) dan suhu pusat rentang ($T_m$, K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi titik infleksi $R_p = R_{NTC}(T_m) \frac{B - 2T_m}{B + 2T_m}$ agar kurva resistansi ekuivalen $R_{eq} = R_p \parallel R_{NTC}$ mendekati garis lurus di sekitar $T_m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_m = 60\text{ °C}$ ($333{,}15\text{ K}$) dengan $R_{NTC}=2487\text{ }\Omega$ dan $B=3950\text{ K}$, $R_p = 2487 \times (3950 - 666{,}3)/(3950 + 666{,}3) = 1768\text{ }\Omega$ (pilih nilai standar $1{,}8\text{ k}\Omega$). Latihan: bandingkan kemiringan kurva sebelum dan sesudah penambahan $R_p$.</p>

  <h4>Batas Cakupan</h4>
  <p>Cocok untuk rentang kerja moderat ($30\text{–}90\text{ °C}$); tidak menggantikan Steinhart–Hart untuk akurasi ultra-tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi pemodelan firmware Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang $R_p$ terlalu kecil sehingga membunuh sensitivitas perubahan suhu.</p>
  </details>

  <details>
  <summary><h3>C. Mitigasi kesalahan pemanasan mandiri (self-heating) akibat daya bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya maksimum yang diterima NTC di seluruh rentang kerja dan memastikan kenaikan suhu internal tetap di bawah $0{,}5\text{ °C}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya maksimum pembagi tegangan terjadi tepat saat $R_{NTC} = R_s$</li>
    <li>Rumus daya puncak $P_{max} = V_{cc}^2 / (4 R_s)$</li>
    <li>Teknik pembacaan pulsa (pulsed excitation) untuk penghematan daya</li>
    <li>Rujukan: Vishay NTC App Note 29053 (2021)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya disipasi maksimum ($P_{max}$, mW) dan faktor disipasi sensor ($\delta_{th}$, mW/K).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kasus terburuk saat $R_{NTC} = R_s$: $P_{max} = \frac{V_{cc}^2}{4 R_s}$. Pastikan $\frac{P_{max}}{\delta_{th}} \le 0{,}5\text{ °C}$; bila tidak, perbesar $R_s$ atau gunakan catu daya pulsa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $V_{cc}=3{,}3\text{ V}$ dan $R_s=1\text{ k}\Omega$, daya puncak tepat saat $R_{NTC}=1\text{ k}\Omega$ adalah $P_{max} = 3{,}3^2 / 4000 = 2.72\text{ mW}$. Pada NTC SMD ber-$\delta_{th}=5\text{ mW/K}$, pemanasan mandiri ialah $0.54\text{ °C}$. Latihan: hitung ulang jika $R_s$ dan $R_{25}$ dinaikkan $10\times$ lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi suhu ambien stabil; udara bergerak membantu memperbesar $\delta_{th}$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter fisik $\delta_{th}$ Bab 17C ke rancangan sirkuit nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek daya NTC pada $25\text{ °C}$ padahal daya puncak justru tercapai pada suhu tinggi saat $R_{NTC}$ turun menyamai $R_s$.</p>
  </details>

  <details>
  <summary><h3>D. Penyaringan derau pensaklaran dan kopling kapasitif ke input ADC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang filter RC lolos-rendah untuk melindungi pin ADC/komparator dari lonjakan tegangan switching dan meminimalkan galat impedansi sumber.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Filter RC dengan konstanta waktu $10\text{–}100\text{ ms}$</li>
    <li>Penggunaan kapasitor $C_{filt}$ sebagai penampung muatan sampling ADC</li>
    <li>Proteksi dioda klem ESD dan TVS</li>
    <li>Rujukan: Analog Devices / TI ADC Input Driver Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi potong filter ($f_c = 1/(2\pi R_{th} C_{filt})$, Hz) dan impedansi Thevenin pembagi ($R_{th} = R_s \parallel R_{NTC}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $C_{filt}$ antara $100\text{ nF}$ hingga $1\text{ }\mu\text{F}$ agar frekuensi potong jauh di bawah frekuensi pensaklaran ($f_s \ge 10\text{ kHz}$). Untuk impedansi sumber di atas $10\text{ k}\Omega$, pertimbangkan buffer op-amp.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $R_s = 10\text{ k}\Omega$ dan $R_{NTC} = 2\text{ k}\Omega$, $R_{th} = 1{,}67\text{ k}\Omega$. Memasang $C_{filt} = 100\text{ nF}$ menghasilkan $f_c = 1/(2\pi \times 1670 \times 10^{-7}) = 953\text{ Hz}$ dan konstanta waktu $0{,}17\text{ ms}$ (sangat cepat dibanding respons termal detik). Latihan: hitung $C_{filt}$ untuk $f_c \approx 10\text{ Hz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengkondisian sinyal analog frekuensi rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pemicuan palsu proteksi panas akibat derau elektromagnetik pada Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pembagi NTC berimpedansi tinggi langsung ke pin ADC tanpa kapasitor penyangga sehingga pembacaan tidak akurat.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran ratiometrik dan efek tegangan referensi tidak stabil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa menyambungkan pembagi NTC ke rel yang sama dengan $V_{ref}$ ADC menghilangkan galat tegangan catu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kode ADC $D = 2^N \frac{R_{NTC}}{R_s + R_{NTC}}$</li>
    <li>Hilangnya variabel $V_{cc}$ dari perhitungan rasio</li>
    <li>Kasus terpisah saat menggunakan referensi tegangan internal tetap</li>
    <li>Rujukan: Microchip AN685 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi ADC ($N$ bit), tegangan suplai pembagi ($V_{cc}$), dan tegangan referensi ($V_{ref}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan bagian atas resistor $R_s$ langsung ke pin $V_{ref}$ (misal AVDD). Jika $V_{cc}$ meleset $\pm 5\%$, rasio kode ADC tetap konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan ADC 12-bit ($4095$ hitungan), $R_s=10\text{ k}\Omega$, dan $R_{NTC}=2{,}5\text{ k}\Omega$: nilai kode ialah $4095 \times 2{,}5/(10+2{,}5) = 819$, baik saat $V_{cc}=3{,}15\text{ V}$ maupun $3{,}45\text{ V}$. Latihan: hitung galat suhu jika pembagi memakai $3{,}3\text{ V} \pm 5\%$ sedangkan ADC memakai referensi internal tetap $3{,}0\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada arsitektur ADC SAR standar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi presisi dan kalibrasi Bab 18E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuplai pembagi NTC dari rel $5\text{ V}$ bising sementara ADC mengacu pada referensi internal tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Proteksi Suhu Lebih: Komparator, Histeresis, dan Penguncian</h2></summary>

<p><strong>Catatan:</strong> Saat suhu heatsink atau komponen menembus ambang batas aman, sistem harus mengambil tindakan proteksi secara deterministik tanpa berosilasi nyala-mati (chattering). Bab ini membahas perancangan komparator perangkat keras, histeresis, derating bertahap, dan latch.</p>

  <details>
  <summary><h3>A. Desain komparator pemutus suhu lebih (OTP) tanpa perangkat lunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resistor pembagi referensi dan titik trip pemutusan suhu keras (hardware Over-Temperature Protection) yang tetap bekerja meski mikrokontroler macet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komparator open-drain menarik pin Enable/Shutdown regulator</li>
    <li>Keandalan proteksi perangkat keras independen dari firmware</li>
    <li>Evaluasi margin terhadap toleransi NTC</li>
    <li>Rujukan: Texas Instruments SNOA997, Over-Temperature Protection Circuits (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan ambang trip ($V_{trip}$, V), resistansi NTC pada suhu trip ($R_{trip}$), dan resistor umpan balik ($R_f$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V_{trip} = V_{ref} \frac{R_{trip}}{R_s + R_{trip}}$. Susun pembagi referensi pada masukan non-inverting komparator sehingga saat suhu naik ($R_{NTC}$ turun di bawah $R_{trip}$), keluaran komparator langsung berubah aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk trip di $95\text{ °C}$ ($R_{trip}=810\text{ }\Omega$) dengan $R_s=4{,}7\text{ k}\Omega$ dan $V_{ref}=3{,}3\text{ V}$, tegangan trip ialah $V_{trip} = 3{,}3 \times 810/(4700+810) = 0{,}485\text{ V}$. Pasang pembagi referensi $R_{top}=10\text{ k}\Omega$ dan $R_{bot}=1{,}72\text{ k}\Omega$ untuk menghasilkan $0{,}484\text{ V}$. Latihan: hitung ulang jika dipakai $R_s = 1\text{ k}\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian analog diskret atau IC komparator umum seperti LM393/TLV3201.</p>

  <h4>Keterkaitan</h4>
  <p>Berperan sebagai lapis pengaman perangkat keras sebelum TSD internal cip (Bab 21).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh logika proteksi panas berlebih hanya di dalam kode mikrokontroler yang bisa hang akibat gangguan EMI.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan histeresis positif untuk mencegah osilasi nyala-mati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai resistor histeresis ($R_h$) agar suhu harus turun cukup jauh ($10\text{–}15\text{ °C}$) sebelum perangkat diizinkan hidup kembali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ambang trip ($T_{trip}$) dan ambang pulih ($T_{rec}$)</li>
    <li>Rangkaian komparator inverting dengan umpan balik positif</li>
    <li>Mengapa histeresis kecil menyebabkan bunyi relay/chattering</li>
    <li>Rujukan: Texas Instruments SBOA219, Comparator with Hysteresis Design (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan batas atas ($V_{th,H}$), batas bawah ($V_{th,L}$), pita histeresis ($\Delta V_h = V_{th,H} - V_{th,L}$), dan resistor umpan balik ($R_h$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aproksimasi pita histeresis $\Delta V_h \approx V_{out,span} \frac{R_{th,ref}}{R_h}$ di mana $R_{th,ref} = R_{top} \parallel R_{bot}$. Pilih $R_h$ agar selisih suhu $\Delta T_h = T_{trip} - T_{rec} \approx 10\text{–}15\text{ °C}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diinginkan $T_{trip}=95\text{ °C}$ ($V_{NTC}=0{,}485\text{ V}$) dan $T_{rec}=80\text{ °C}$ ($R=1255\text{ }\Omega$, $V_{NTC}=0{,}696\text{ V}$), maka $\Delta V_h = 0{,}211\text{ V}$. Dengan $V_{cc}=3{,}3\text{ V}$ dan $R_{th,ref}=1{,}47\text{ k}\Omega$, maka $R_h \approx 3{,}3 \times 1{,}47\text{ k} / 0{,}211 = 23{,}0\text{ k}\Omega$ (pilih $22\text{ k}\Omega$). Latihan: verifikasi ulang suhu pulih eksak dengan $R_h=22\text{ k}\Omega$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup desain komparator push-pull atau open-drain dengan pull-up kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah fenomena thermal cycling berbahaya yang mempercepat kelelahan solder (Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resistor pull-up keluaran open-drain dalam perhitungan $R_h$ sehingga pita histeresis tidak simetris.</p>
  </details>

  <details>
  <summary><h3>C. Proteksi auto-retry versus penguncian permanen (latch-off)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kebijakan pemulihan sistem berdasarkan risiko keselamatan produk dan ketersediaan operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode latch-off membutuhkan reset daya manual (aman untuk beban bahaya)</li>
    <li>Mode auto-retry cocok untuk perangkat tanpa pengawasan</li>
    <li>Integrasi rangkaian SR-latch atau thyristor tiruan</li>
    <li>Rujukan: IEC 62368-1; Infineon Protection Design Guides (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status penguncian ($LATCH$) dan ambang reset daya ($V_{reset}$, V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan latch-off untuk pemanas, pengisi baterai litium, dan mesin berisiko kebakaran; gunakan auto-retry (dengan histeresis lebar) untuk catu daya LED atau adaptor konsumen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah catu daya server memakai auto-retry dengan $T_{trip}=100\text{ °C}$ dan $T_{rec}=75\text{ °C}$. Jika kipas macet permanen, siklus panas-dingin berjalan tiap beberapa menit tanpa merusak silikon namun tetap menaikkan sinyal peringatan. Latihan: evaluasi kapan wajib beralih ke latch-off total.</p>

  <h4>Batas Cakupan</h4>
  <p>Pilihan arsitektur keselamatan perangkat lunak/keras.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan opsi mode TSD pada Bab 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan auto-retry cepat di alat pemanas industri tanpa pengawas sehingga dapat memicu kebakaran bila termostat macet.</p>
  </details>

  <details>
  <summary><h3>D. Thermal foldback dan derating daya proporsional sebelum shutdown</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kurva pengurangan arus keluaran secara halus saat suhu melewati batas peringatan sehingga perangkat tetap menyala pada kapasitas terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Zona operasi penuh, zona derating linier, zona mati</li>
    <li>Menjaga ketersediaan sistem pada suhu ambien ekstrem</li>
    <li>Integrasi tegangan NTC ke pin batas arus/referensi</li>
    <li>Rujukan: Texas Instruments / Mean Well Thermal Derating Guidelines (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu mulai derating ($T_{der}$), suhu batas nol ($T_{stop}$), dan kemiringan derating ($k_{der} = I_{max} / (T_{stop} - T_{der})$, A/°C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk suhu $T_{der} \le T \le T_{stop}$, kurangi arus keluaran secara linier: $I_{lim}(T) = I_{max} \left(1 - \frac{T - T_{der}}{T_{stop} - T_{der}}\right)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Driver LED berdaya $I_{max}=2{,}0\text{ A}$ mulai menurunkan arus di $T_{der}=70\text{ °C}$ dan mencapai $0\text{ A}$ di $T_{stop}=100\text{ °C}$. Pada $85\text{ °C}$, arus dibatasi $I_{lim} = 2{,}0 \times (1 - 15/30) = 1{,}0\text{ A}$ (daya turun sekitar separuh sehingga suhu stabil). Latihan: hitung $I_{lim}$ di $79\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi manajemen daya aktif ramah-pengguna.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembacaan NTC Bab 19 ke kendali daya konverter.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur rentang derating terlalu sempit ($2\text{ °C}$) sehingga berosilasi seperti komparator tanpa histeresis.</p>
  </details>

  <details>
  <summary><h3>E. Sekering termal (TCO) sebagai lapis pengaman cadangan mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi pemasangan dan spesifikasi Thermal Cut-Off (TCO) sekali-pakai sebagai pertahanan terakhir terhadap kegagalan aktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bekerja secara mekanis (pelet lilin atau bimetal putus permanen)</li>
    <li>Memenuhi syarat uji kondisi gangguan tunggal standar keselamatan</li>
    <li>Penempatan seri di jalur daya masuk utama</li>
    <li>Rujukan: IEC 60691, Thermal Links — Requirements and Application Guide (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu fungsi nominal ($T_f$, °C), suhu tahan kontinu ($T_h$, °C), dan arus pengenal ($I_r$, A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $T_h$ minimal $15\text{–}20\text{ °C}$ di atas suhu operasi normal tertinggi, dan pastikan $T_f$ masih berada di bawah titik leleh plastik penutup atau suhu terbakarnya PCB FR-4 ($\approx 130\text{–}150\text{ °C}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu normal selungkup mencapai $75\text{ °C}$ dan suhu plastik mulai melunak di $125\text{ °C}$, pilih TCO dengan $T_h = 95\text{ °C}$ dan $T_f = 115\text{ °C}$ terpasang dekat gulungan transformator atau heatsink utama. Latihan: identifikasi alasan TCO tidak boleh diganti sekering arus biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi cadangan keselamatan mutlak untuk peralatan konsumsi dan industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi berulang NTC (Bab 17–20) dan TSD IC (Bab 21).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyolder langsung kaki TCO dengan besi solder panas dekat badan silinder sehingga TCO putus sendiri saat perakitan.</p>
  </details>

  <details>
  <summary><h3>F. Proteksi suhu lebih terkoordinasi untuk modul daya paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan sinyal proteksi panas dari beberapa kanal paralel menggunakan logika wired-OR agar seluruh sistem berhenti atau menurunkan beban serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan keluaran open-drain komparator terhubung bersama</li>
    <li>Indikator LED atau register status per kanal untuk diagnostik</li>
    <li>Pencegahan beban pindah seluruhnya ke modul yang tersisa</li>
    <li>Rujukan: Texas Instruments SNOA997 Over-Temperature Protection (2022)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal gangguan bersama (FAULT_N), jumlah kanal ($N$), dan arus pembagian beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan seluruh keluaran open-drain komparator kanal ke satu jalur pull-up FAULT_N. Satu saja kanal melewati $T_{trip}$ akan langsung menarik jalur tersebut ke logika rendah untuk memicu derating/shutdown global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga modul paralel 100 W terhubung pada jalur FAULT_N. Jika modul 2 mengalami gangguan kipas hingga $96\text{ °C}$, sistem segera mematikan atau mengurangi daya ketiga modul secara serentak agar modul 1 dan 3 tidak menerima lonjakan $150\text{ W}$ per unit. Latihan: rancang indikator LED lokal untuk melacak modul penyebab.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada arsitektur paralel N+1 atau pembagian beban aktif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi proteksi perangkat keras tunggal pada subbab 20A–20C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan hanya satu modul yang kepanasan dalam sistem paralel sehingga memaksa modul lain kelebihan beban dan ikut rusak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Thermal Shutdown (TSD) Internal pada IC dan Derating Daya</h2></summary>

<p><strong>Catatan:</strong> Sebagian besar IC regulator linier, konverter buck/boost, dan driver motor modern memiliki rangkaian Thermal Shutdown (TSD) langsung di dalam die silikon. Bab ini menjelaskan batas kerja TSD, cara kerja proteksi internal tersebut, serta alasan TSD bukan pengganti desain heatsink yang layak.</p>

  <details>
  <summary><h3>A. Mekanisme rangkaian sensor temperatur internal cip (Bandgap/BJT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan kecepatan sensor die internal dibanding NTC eksternal untuk menghadapi hubung singkat seketika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanfaatan tegangan $V_{BE}$ transistor parasitik dengan koefisien $-2\text{ mV/°C}$</li>
    <li>Waktu respons mikrodetik karena terletak langsung di area daya</li>
    <li>Perbandingan ambang TSD ($150\text{–}175\text{ °C}$) dan histeresis ($15\text{–}25\text{ °C}$)</li>
    <li>Rujukan: Texas Instruments / Analog Devices Linear Regulator Thermal Protection Notes (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu aktivasi TSD ($T_{TSD}$, °C), histeresis internal ($T_{hyst}$, °C), dan waktu respons ($t_{resp}$, $\mu$s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lembar data: pastikan suhu operasi maksimum normal $T_{j,target}$ berada minimal $20\text{–}30\text{ °C}$ di bawah batas bawah toleransi $T_{TSD,min}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>IC regulator LM317 / LM2576 umumnya memiliki $T_{TSD} \approx 165\text{ °C}$ dengan histeresis $20\text{ °C}$ (nyala kembali di $145\text{ °C}$). Jika dirancang berjalan di $140\text{ °C}$, toleransi pabrikan dapat membuat TSD memutus daya secara acak. Latihan: cek margin minimum jika toleransi $T_{TSD}$ adalah $\pm 15\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas mekanisme TSD pada IC analog dan daya standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan kecepatan sensor internal terhadap NTC eksternal Bab 17C.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang sistem agar beroperasi stabil dengan bantuan pemutusan berulang (hiccup) TSD setiap beberapa detik.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung daya maksimum yang diizinkan pada suhu ambien tertentu (Derating)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memplot kurva derating daya komponen terhadap suhu lingkungan berdasarkan $R_{\theta JA}$ atau $R_{\theta JC}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan derating sama dengan $1 / R_\theta$ (W/°C)</li>
    <li>Batas daya $P_{max}(T_a) = (T_{j,max} - T_a) / R_{\theta JA}$</li>
    <li>Menafsirkan kurva derating dua segmen lembar data</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor derating ($DF = 1/R_\theta$, W/°C), suhu dasar kurva ($T_0$, biasanya $25\text{ °C}$), dan daya maksimum ($P_{max}$, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_{max}(T_a) = \frac{T_{j,max} - T_a}{R_{\theta JA,eff}}$ untuk nilai $T_a \le T_{j,max}$. Pada $T_a = T_{j,max}$, daya yang diizinkan adalah nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket DPAK memiliki $T_{j,max}=150\text{ °C}$ dan $R_{\theta JA,eff} = 40\text{ °C/W}$. Kemiringan derating adalah $1/40 = 0{,}025\text{ W/°C}$. Pada $T_a=25\text{ °C}$, $P_{max}=3{,}125\text{ W}$; pada $T_a=70\text{ °C}$, $P_{max}=(150-70)/40 = 2{,}0\text{ W}$. Latihan: hitung $P_{max}$ pada $T_a=95\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi konveksi tetap tanpa perubahan sifat termal papan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan anggaran termal Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka disipasi maksimum pada $T_c=25\text{ °C}$ (misal $100\text{ W}$ pada TO-220) tanpa heatsink.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena siklus TSD hiccup dan bahaya tegangan kejut berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dampak reliabilitas akibat TSD yang memutus dan menyambungkan beban secara periodik terus-menerus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus termal ekstrem $\Delta T \approx 20\text{–}30\text{ °C}$ berulang cepat</li>
    <li>Kelelahan sambungan solder dan kawat bond (wire-bond lift-off)</li>
    <li>Gangguan tegangan keluaran bagi beban digital sensitif</li>
    <li>Rujukan: JEDEC JESD22-A105 Power and Temperature Cycling (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode siklus TSD ($T_{cyc}$, s) dan variasi suhu sambungan ($\Delta T_{j}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perlakukan aktifnya TSD sebagai kondisi kegagalan abnormal. Tambahkan penghitung gangguan di sistem untuk mematikan unit bila TSD terjadi berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat hubung singkat keluaran, regulator memanas ke $165\text{ °C}$ dalam $0{,}5\text{ s}$, mati, lalu mendingin ke $145\text{ °C}$ dalam $1{,}5\text{ s}$ dan hidup lagi — dalam 1 jam terjadi $1800$ siklus termal keras! Latihan: hitung jumlah siklus jika dibiarkan 24 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis reliabilitas fisik sistem daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Arrhenius dan kelelahan Bab 1 ke perilaku TSD.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sistem lapangan terus masuk-keluar mode TSD selama musim panas tanpa tindakan perbaikan heatsink.</p>
  </details>

  <details>
  <summary><h3>D. Pin peringatan awal (OTW — Over-Temperature Warning) pada IC pintar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan sinyal open-drain OTW/FAULT untuk memicu pengurangan beban atau menaikkan kecepatan kipas sebelum TSD memutus total.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak suhu $15\text{–}25\text{ °C}$ antara OTW dan TSD</li>
    <li>Interfacing pin OTW ke interupsi mikrokontroler</li>
    <li>Pencatatan riwayat gangguan (error logging) untuk diagnostik</li>
    <li>Rujukan: TI DRV83xx / TPS25982 Datasheet (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang peringatan awal ($T_{OTW}$, °C) dan ambang mati total ($T_{TSD}$, °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan OTW ke sirkuit kendali: saat OTW aktif, naikkan PWM kipas ke $100\%$ dan kurangi batas daya keluaran sebesar $25\text{–}50\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>IC eFuse dengan $T_{OTW}=125\text{ °C}$ dan $T_{TSD}=150\text{ °C}$ memberi waktu beberapa detik hingga menit bagi mikrokontroler untuk menyimpan data penting sebelum mati total. Latihan: rancang diagram logika respon 3-tahap (Normal, OTW, TSD).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup IC manajemen daya dan driver motor terintegrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan ideal bagi sistem PWM kipas Bab 14E dan derating Bab 20D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin OTW mengambang (unconnected) sehingga kehilangan peringatan dini sebelum sistem mati mendadak.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa TSD bukan pengganti perhitungan heatsink yang benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan keterbatasan TSD terhadap kegagalan komponen sekitar (kapasitor, konektor, PCB) yang tidak terlindungi oleh suhu die IC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>TSD hanya melindungi satu cip, bukan kapasitor atau trafo di dekatnya</li>
    <li>Kenaikan suhu PCB hingga batas $T_g$ (suhu transisi kaca FR-4)</li>
    <li>Kepatuhan standar keselamatan produk</li>
    <li>Rujukan: IPC-4101 (FR-4 $T_g$ Specifications) (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu transisi kaca laminat FR-4 ($T_g$, umumnya $130\text{–}170\text{ °C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga suhu permukaan PCB maksimum minimal $20\text{–}30\text{ °C}$ di bawah $T_g$ bahan papan untuk mencegah delaminasi dan retak via.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun IC memiliki TSD di $165\text{ °C}$, papan FR-4 standar $T_g=135\text{ °C}$ di bawah tab daya akan mulai mengalami ekspansi vertikal tajam jika dipaksa beroperasi lama di $140\text{ °C}$, merusak barrel tembaga via. Latihan: tentukan spesifikasi FR-4 high-$T_g$ jika lingkungan kerja mencapai $105\text{ °C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan menyeluruh filosofi keselamatan dan kualitas desain.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh hierarki proteksi Bab 17–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus heatsink untuk menghemat biaya BOM dengan alasan IC sudah memiliki proteksi thermal shutdown internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 22: Verifikasi Eksperimental, Kamera Termal, dan Termokopel</h2></summary>

<p><strong>Catatan:</strong> Setiap perhitungan analitis dan simulasi wajib dikonfirmasi melalui pengujian fisik di atas bangku laboratorium pada kondisi beban dan lingkungan terburuk. Bab ini menyusun protokol pengujian termal yang dapat diulang dan bebas bias.</p>

  <details>
  <summary><h3>A. Pengaturan ruang uji, beban kontinu, dan kriteria kestabilan tunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kriteria kuantitatif kapan sebuah pengujian termal boleh dianggap sudah mencapai kesetimbangan tunak (steady-state).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi standar: perubahan suhu $\lt  1\text{ °C}$ dalam $15\text{–}30$ menit</li>
    <li>Menghindari hembusan AC ruangan langsung ke unit uji</li>
    <li>Perekaman suhu ambien lokal ($T_a$) dengan probe berpelindung radiasi</li>
    <li>Rujukan: UL 62368-1 / IEC 62368-1 Thermal Test Conditions (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan suhu ($\Delta T / \Delta t$, °C/jam) dan waktu uji ($t_{soak}$, menit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan unit pada beban maksimum di dalam penutup aslinya. Rekam data tiap 10 detik. Hentikan uji hanya jika seluruh titik kritis berubah $\le 1\text{ °C}$ selama minimal $15$ menit berturut-turut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatsink besar ($\tau=12\text{ menit}$) membutuhkan waktu $4\tau \approx 48\text{ menit}$ untuk mencapai $98\%$ suhu tunak. Menghentikan pengukuran pada menit ke-15 ($1{,}25\tau$) hanya menangkap $71\%$ kenaikan suhu asli — jika terbaca naik $35\text{ °C}$, kenaikan sebenarnya ialah $49\text{ °C}$. Latihan: hitung waktu tunggu minimum untuk $\tau=8\text{ menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pengujian bangku laboratorium dan uji kepatuhan produk.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti perhitungan konstanta waktu termal Bab 7A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji papan PCB terbuka di meja laboratorium lalu mengklaim aman dipakai di dalam kotak plastik rapat.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur pemindaian titik panas (hotspot) dengan kamera termal IR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil citra termal yang akurat dengan menghindari pantulan palsu permukaan logam dan menyesuaikan emisivitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi jarak, fokus optik, dan nilai emisivitas</li>
    <li>Menempelkan pita hitam ($arepsilon=0{,}95$) di tab logam</li>
    <li>Identifikasi cepat komponen abnormal sebelum memasang termokopel</li>
    <li>Rujukan: FLIR Thermal Imaging Guidebook (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi spasial (IFOV), emisivitas ($arepsilon$), dan temperatur refleksi ($T_{refl}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemindaian awal tanpa menyentuh papan untuk memetakan 5 komponen terpanas. Gunakan kamera IR untuk melihat gradasi warna relatif, lalu konfirmasi nilai absolut komponen logam memakai pita hitam atau termokopel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Resistor shunt SMD 2512 yang tampak terang pada kamera IR terbaca $112\text{ °C}$ ($arepsilon=0{,}90$), sedangkan kaki MOSFET tembaga di sebelahnya tampak dingin ($45\text{ °C}$) akibat pantulan atap. Setelah diberi pita hitam tipis, kaki MOSFET ternyata $98\text{ °C}$. Latihan: jelaskan kapan perlu menyemprot tipis bedak matt non-konduktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan penggunaan alat uji kamera termal untuk papan elektronik.</p>

  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan teknik pengukuran emisivitas Bab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai suhu absolut dari gambar kamera termal pada permukaan heatsink perak mengilap tanpa koreksi emisivitas.</p>
  </details>

  <details>
  <summary><h3>C. Uji korelasi termokopel dan validasi perhitungan $\Psi_{JT}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan termokopel di titik referensi paket IC dan memverifikasi suhu sambungan aktual terhadap anggaran desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pemasangan di atas tengah paket ($T_{top}$)</li>
    <li>Pengukuran suhu tab belakang ($T_c$) dan suhu papan ($T_B$)</li>
    <li>Membandingkan $T_{j,meas}$ dengan $T_{j,budget}$</li>
    <li>Rujukan: Texas Instruments SPRA953D (2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu sambungan terukur ($T_{j,meas} = T_{top} + P_d \Psi_{JT}$) dan selisih model ($\Delta T_{err} = T_{j,meas} - T_{j,est}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rekam $T_{top}, T_s, T_{a,int}$ pada kondisi tunak. Hitung $T_{j,meas}$ dan periksa apakah masih berada di bawah $T_{j,target}$ dengan margin minimal sesuai Bab 9A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil uji pada $T_{a,meas}=28\text{ °C}$ memberi $T_{top}=74\text{ °C}$. Untuk $P_d=3{,}0\text{ W}$ dan $\Psi_{JT}=1{,}0\text{ °C/W}$, $T_j = 77\text{ °C}$ (kenaikan $49\text{ °C}$). Ekstrapolasi linier ke $T_{a,max}=50\text{ °C}$ memberi $T_{j,proj} = 50 + 49 = 99\text{ °C}$ (lebih aman daripada batas $125\text{ °C}$). Latihan: hitung proyeksi jika $R_{DS(on)}$ naik $10\%$ pada suhu tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi desain awal; jika selisih $\gt 10\text{ °C}$, audit kembali $R_{\theta CS}$ dan rugi daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkonfirmasi ketepatan model metrik JEDEC Bab 5C dan anggaran Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi suhu uji di $25\text{ °C}$ ke $55\text{ °C}$ tanpa menambahkan peningkatan rugi konduksi MOSFET akibat suhu naik.</p>
  </details>

  <details>
  <summary><h3>D. Uji fungsional proteksi NTC, histeresis, dan kondisi kipas macet</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ambang trip dan pemulihan proteksi panas secara terkendali tanpa merusak unit produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi suhu dengan kotak resistor dekade menggantikan NTC</li>
    <li>Uji pemanasan langsung terkendali (hot-air gun) untuk kopling fisik</li>
    <li>Uji kondisi gangguan tunggal: kipas macet dan lubang ventilasi tertutup</li>
    <li>Rujukan: IEC 62368-1 Clause 5.4 / B.3 Fault Conditions (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang trip terukur ($T_{trip,meas}$) dan ambang pulih terukur ($T_{rec,meas}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap 1: ganti NTC dengan resistor variabel untuk memastikan akurasi ambang komparator/firmware. Tahap 2: pasang kembali NTC asli, hentikan kipas secara fisik, dan pastikan alat mati/derating sebelum $T_{j,max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat kipas dicabut paksa pada uji beban penuh, NTC heatsink naik dari $58\text{ °C}$ ke $94\text{ °C}$ dalam $110\text{ s}$ dan komparator langsung mematikan keluaran (sesuai desain $95\text{ °C} \pm 2\text{ °C}$). Setelah suhu turun ke $80\text{ °C}$, unit pulih normal. Latihan: catat protokol uji apabila NTC terputus kabelnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian keandalan dan keselamatan fungsional.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi rancangan rangkaian proteksi Bab 19–21.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji sirkuit proteksi memakai resistor dekade tanpa pernah menguji kopling panas fisik aktual saat kipas macet.</p>
  </details>

  <details>
  <summary><h3>E. Ekstrapolasi ke suhu lingkungan ekstrem dan laporan uji termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan uji termal terstruktur yang dapat digunakan sebagai bukti kesiapan produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan superposisi linier untuk koreksi $T_{a,max}$</li>
    <li>Peringatan non-linieritas pada rugi konduksi suhu tinggi</li>
    <li>Format ringkasan tabel: Prediksi, Ukur, Ekstrapolasi, Margin</li>
    <li>Rujukan: Standar Dokumentasi Validasi Desain Industri (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu terukur ($\Delta T_{meas} = T_{meas} - T_{a,lab}$) dan suhu proyeksi ekstrem ($T_{proj} = T_{a,max} + \Delta T_{meas}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan foto lokasi pemasangan termokopel, citra kamera termal berlabel emisivitas, kurva transien waktu-suhu, serta kesimpulan lulus/gagal tiap komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_{a,lab}=26\text{ °C}$, suhu casing D1 adalah $71\text{ °C}$ ($\Delta T=45\text{ °C}$). Proyeksi pada spesifikasi lingkungan $T_{a,max}=50\text{ °C}$ ialah $95\text{ °C}$. Karena $T_{c,max}=115\text{ °C}$, margin tersisa $20\text{ °C}$ (Lulus). Latihan: rangkum seluruh format laporan 1 halaman untuk proyek catu daya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi teknik penjaminan mutu akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup validasi sebelum studi kasus penuh di Bab 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan data angka suhu puncak tanpa mencatat suhu ruangan $T_{a,lab}$ saat pengujian dilakukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 23: Studi Kasus Terpadu dan Daftar Periksa Desain Termal</h2></summary>

<p><strong>Catatan:</strong> Bab penutup mengintegrasikan seluruh konsep—mulai dari estimasi rugi, anggaran termal, TIM, pemilihan heatsink konveksi alami/paksa, hingga proteksi NTC dan verifikasi—dalam dua studi kasus nyata serta satu daftar periksa audit produksi.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Catu daya 24 V / 10 A berheatsink konveksi alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang sistem pendinginan pasif tanpa kipas lengkap dengan proteksi NTC untuk catu daya 240 W berpendingin selungkup berventilasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rincian disipasi MOSFET, dioda sinkron, dan trafo (efisiensi 92%)</li>
    <li>Budget $R_{\theta SA,max}$ pada $T_{a,int}=50\text{ °C}$</li>
    <li>Pemilihan heatsink ekstrusi anodisasi hitam dan pasta TIM</li>
    <li>Rujukan: Erickson &amp; Maksimović (2020); Infineon Heatsink design (2026)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya keluaran ($240\text{ W}$), rugi total ($20{,}9\text{ W}$), dan beban panas heatsink ($14\text{ W}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $P_{loss} = 240(1/0{,}92 - 1) = 20{,}9\text{ W}$; (2) alokasi ke heatsink $14\text{ W}$ dari 2 MOSFET + 2 dioda; (3) tentukan $R_{\theta SA,max} = (120-50)/14 - (1{,}0+0{,}3) = 3{,}70\text{ °C/W}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dipilih heatsink ekstrusi vertikal anodisasi hitam $R_{\theta SA}=2{,}8\text{ °C/W}$ ($S=8\text{ mm}$). Pada $P=14\text{ W}$ dan $T_{a,int}=50\text{ °C}$, suhu dasar heatsink ialah $50 + 14\times 2{,}8 = 89{,}2\text{ °C}$, dan $T_{j,max} = 89{,}2 + 7\times (1{,}0+0{,}3) = 98{,}3\text{ °C}$ (jauh di bawah $150\text{ °C}$). Tambahkan NTC $10\text{ k}\Omega$ pada heatsink dengan $T_{trip}=100\text{ °C}$. Latihan: hitung ulang jika efisiensi turun ke $89\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus desain konseptual menyeluruh tanpa kipas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3, 4, 9, 10, 13, 15, dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan daya panas internal PCB yang menaikkan $T_{a,int}$ di dalam penutup.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Penggerak motor BLDC kompak dengan konveksi paksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung heatsink skived-fin, kipas PWM 12 V, dan proteksi ganda NTC–TSD pada inverter kompak 500 W.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi 6 MOSFET jembatan 3-fasa total $28\text{ W}$</li>
    <li>Pemilihan kurva kipas 40 mm dan kecepatan aliran</li>
    <li>Konfigurasi derating arus proporsional $75\text{–}95\text{ °C}$ dan TSD</li>
    <li>Rujukan: TI DRV83xx / Infineon Motor Control Thermal Design (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya jembatan ($28\text{ W}$), luas ruang heatsink terbatas, dan debit kerja kipas ($12\text{ CFM}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta T_{air} = 1{,}76 \times 35 / 12 = 5{,}1\text{ °C}$ ($T_{a,int}=45{,}1\text{ °C}$). Target $R_{\theta SA,max} = (125-45{,}1)/28 - 0{,}8 = 2{,}05\text{ °C/W}$. Pilih heatsink skived-fin $R_{\theta SA}=1{,}1\text{ °C/W}$ pada $3\text{ m/s}$ dengan baffle pengarah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada operasi normal, suhu heatsink stabil $45{,}1 + 28\times 1{,}1 = 75{,}9\text{ °C}$. Saat kipas terhambat atau suhu lingkungan melampaui $50\text{ °C}$, firmware membaca NTC ring-lug di heatsink dan menurunkan arus dari $100\%$ di $80\text{ °C}$ ke $0\%$ di $100\text{ °C}$. Latihan: hitung $T_j$ masing-masing MOSFET saat berbagi daya $4{,}67\text{ W}$ per paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus inverter tegangan rendah 48 V.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, 4C, 9, 14, 19, 20D, dan 21.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan heatsink tanpa baffle pengarah sehingga separuh aliran udara kipas 40 mm lolos melalui samping sirip.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Regulator SMD QFN pada PCB 4-lapis tanpa heatsink</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi kecukupan bidang tembaga dan jumlah thermal via untuk regulator buck 5 V/4 A SMD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi rugi IC $1{,}9\text{ W}$ pada beban penuh</li>
    <li>Optimasi 16 buah thermal via $0{,}3\text{ mm}$ di bawah exposed pad</li>
    <li>Pemantauan suhu papan dekat pad dengan NTC SMD 0603</li>
    <li>Rujukan: Texas Instruments SLVA462 &amp; LM2576/MP1584 Thermal Layout (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya IC ($1{,}9\text{ W}$), luas copper 2 oz ($6\text{ cm}^2$), dan $R_{\theta JA,eff}$ ($32\text{ °C/W}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_j = T_a + P_d \cdot R_{\theta JA,eff}$ dan verifikasi dengan uji termokopel pada pusat atas paket menggunakan $\Psi_{JT} = 1{,}1\text{ °C/W}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_{a,max}=55\text{ °C}$, prediksi suhu ialah $T_j = 55 + 1{,}9\times 32 = 115{,}8\text{ °C}$ (margin $34{,}2\text{ °C}$ di bawah $150\text{ °C}$). Pengukuran lab di $25\text{ °C}$ menghasilkan $T_{top}=83\text{ °C}$ sehingga $T_j = 83 + 2{,}1 = 85{,}1\text{ °C}$ ($\Delta T=60{,}1\text{ °C}$, selisih sangat dekat dengan prediksi $60{,}8\text{ °C}$). Latihan: hitung ulang jika PCB diturunkan ke 2-lapis 1 oz ($R_{\theta JA}=52\text{ °C/W}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus pendinginan murni berbasis PCB FR-4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 5C, 5D, 16, dan 22C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan thermal relief pada exposed pad QFN sehingga memblokir aliran panas ke bidang tembaga PCB.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa audit desain termal sebelum rilis PCB (Pre-Layout)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit mandiri yang sistematis terhadap seluruh asumsi termal sebelum desain dikirim ke pabrik PCB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi angka rugi daya terburuk ($R_{DS(on),hot}$, $V_{in,max}$)</li>
    <li>Kelengkapan margin $T_{j,target}$ dan perhitungan $T_{a,int}$</li>
    <li>Kecukupan via, direct-connect pad, dan zonasi kapasitor/NTC</li>
    <li>Rujukan: Standar Tinjauan Desain Industri Elektronika Daya (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status audit (Lulus / Perlu Revisi) untuk setiap butir verifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau 8 butir kunci: (1) rugi panas suhu tinggi, (2) ambien internal kotak, (3) $R_{\theta JC}$ &amp; $R_{\theta CS}$ tervalidasi, (4) kerataan &amp; torsi, (5) orientasi sirip/kipas, (6) direct-connect pad daya, (7) toleransi NTC &amp; histeresis, (8) deteksi kabel putus &amp; uji TSD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan audit pre-layout: komponen D1 masih memakai nilai $V_F$ tipikal $25\text{ °C}$ bukan maksimum, dan NTC diletakkan $22\text{ mm}$ di luar jalur tembaga hangat. Kedua temuan diperbaiki sebelum produksi prototipe sehingga menghemat satu siklus revisi papan. Latihan: gunakan daftar periksa ini untuk mengaudit satu desain catu daya.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa manajemen mutu engineering.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah cacat mahal sebelum fabrikasi mekanik dan PCB.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan tinjauan jarak kapasitor elektrolitik dan lokasi NTC hingga prototipe pertama selesai dirakit.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa perakitan dan pengujian akhir sebelum produksi massal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengawal konsistensi performa termal dari tahap prototipe hingga perakitan lini produksi massal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Instruksi kerja aplikasi TIM dan torsi baut terkalibrasi</li>
    <li>Uji isolasi tegangan tinggi (Hi-Pot) pada pemasangan berisolator</li>
    <li>Uji fungsi kipas macet, ambang trip NTC, dan laporan thermal soak</li>
    <li>Rujukan: IEC 62368-1; ON Semiconductor AN-1040 (ed. terkini, 2024)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria lulus mutu perakitan (torsi $\text{N}\cdot\text{m}$, tegangan Hi-Pot kV, suhu maksimum tunak °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan rencana kontrol mutu produksi: pemeriksaan visual cetak tekan TIM pada sampel berkala, kalibrasi obeng torsi tiap shift, uji Hi-Pot $100\%$ unit, dan uji bakar (burn-in) suhu tinggi untuk unit kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lini produksi modul daya, obeng torsi diatur pada $0{,}60 \pm 0{,}05\text{ N}\cdot\text{m}$ dan sampel 1 dari 50 unit menjalani uji kamera termal 1 jam pada beban penuh untuk menangkap penyimpangan aplikasi pasta atau cacat kipas. Latihan: susun satu halaman dokumen SOP kontrol termal produksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup siklus penuh dari konsep fisika hingga manufaktur.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh rangkaian Bab 1–22 ke operasional produksi nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menetapkan spesifikasi torsi terukur bagi operator lini produksi sehingga $R_{\theta CS}$ bervariasi tajam antar-unit.</p>
  </details>
</details>
