<h1>Blueprint Produksi Buku 76 — Turbin Air: Pelton, Francis, Kaplan, dan Pemilihan Head</h1>

<details>
<summary><h2>Identitas Buku dan Peta Cakupan</h2></summary>
<ul>
  <li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
  <li><strong>Cabang:</strong> 03. Konversi Energi dan Termofluida</li>
  <li><strong>Rumpun:</strong> Turbin, Pompa, dan Kompresor</li>
  <li><strong>Nomor / Berkas:</strong> Buku 76 (<code>Blueprint Buku 76.md</code>)</li>
  <li><strong>Judul:</strong> Turbin Air: Pelton, Francis, Kaplan, dan Pemilihan Head</li>
  <li><strong>Tingkat Pembaca:</strong> Mahasiswa teknik mesin/sipil hidro tingkat menengah-lanjut, insinyur perencana PLTA/PLTMH, serta praktisi operasi dan pemeliharaan pembangkit tenaga air.</li>
  <li><strong>Prasyarat:</strong> Mekanika fluida dasar (persamaan Bernoulli, momentum, rugi pipa Darcy–Weisbach), statika-dinamika benda tegar, dan pemahaman pengantar mesin berputar dari Buku 73.</li>
  <li><strong>Tujuan Umum:</strong> Membekali pembaca kemampuan analitis dan praktis untuk memahami prinsip kerja turbin impuls (Pelton) dan turbin reaksi (Francis dan Kaplan), menghitung segitiga kecepatan, daya, efisiensi, batas kavitasi Thoma, transien <em>water hammer</em>, mengacu standar pengujian IEC, hingga menentukan pilihan turbin optimal berdasarkan head dan debit lokasi.</li>
  <li><strong>Batas Rumpun:</strong> Teori umum impuls vs reaksi diringkas sebagai prasyarat dari Buku 73; fluida kompresibel (uap dan gas) dibahas di Buku 74–75; pompa sentrifugal dan perpindahan positif dibahas di Buku 77; kurva sistem pompa dan BEP di Buku 78; kompresor dan surge/getaran rotor di Buku 79–81; studi kasus seleksi/retrofit mesin industri umum di Buku 82.</li>
  <li><strong>Struktur:</strong> 19 bab, 101 subbab, seluruhnya dilengkapi 8 label Brief baku berurutan (7 wajib + 1 opsional <em>Kesalahan umum</em>).</li>
</ul>
</details>

<h2>Daftar Bab Buku 76</h2>

<details>
<summary><h2>Bab 1: Energi Hidraulik, Head Kotor–Bersih, dan Daya Air</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi neraca energi mekanis aliran air dari waduk menuju turbin serta membedakan head kotor, rugi hidraulik, dan head bersih sebagai dasar seluruh pemilihan turbin air.</p>
  <details>
  <summary><h3>A. Konversi energi potensial dan kinetik air pada PLTA</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan elevasi waduk, tekanan saluran tekan, dan energi kinetik menuju daya poros turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya hidraulik teoritis dan daya poros bersih dari parameter head efektif, debit aliran, dan efisiensi total.</p>
  <h4>Poin bahasan</h4><p>Komponen energi spesifik air (potensial, tekanan, kinetik); jalur konversi dari reservoir ke saluran buang (*tailrace*); definisi daya air tersedia dan daya listrik keluaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi jatuh bersih $H$ ($\text{m}$); debit volumetrik $Q$ ($\text{m}^3/\text{s}$); massa jenis air $\rho$ ($\text{kg/m}^3$); percepatan gravitasi $g = 9{,}81\ \text{m/s}^2$; efisiensi total $\eta_{\text{tot}} = \eta_h \eta_v \eta_m \eta_g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\text{air}} = \rho g Q H$ dan $P_{\text{listrik}} = \eta_{\text{tot}} \rho g Q H$. Prosedur: (1) tentukan $\rho$ sesuai suhu air; (2) kurangi head kotor dengan total rugi pipa untuk memperoleh $H$; (3) kalikan seluruh komponen efisiensi secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H = 120\ \text{m}$, $Q = 25\ \text{m}^3/\text{s}$, $\rho = 998{,}2\ \text{kg/m}^3$, dan $\eta_{\text{tot}} = 0{,}90$, daya poros $P = 998{,}2 \times 9{,}81 \times 25 \times 120 \times 0{,}90 = 26{,}44\ \text{MW}$. Latihan: hitung ulang daya bila debit turun menjadi $18\ \text{m}^3/\text{s}$ dan $\eta_{\text{tot}} = 0{,}87$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk aliran inkompresibel tunak satu fasa; analisis hidrologi curah hujan dan desain bendungan sipil berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat perhitungan daya dan kecepatan spesifik di Bab 2–4 serta dasar pemilihan Pelton, Francis, dan Kaplan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan head kotor langsung sebagai head desain sehingga daya terbangkit terlampau tinggi sebesar 5–15%.</p>
  </details>
  <details>
  <summary><h3>B. Head kotor, rugi gesek pipa pesat, dan head bersih</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tinggi jatuh geometris terhadap energi spesifik yang benar-benar diterima turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rugi gesek dan rugi minor pada pipa pesat (*penstock*) untuk menetapkan head bersih aktual.</p>
  <h4>Poin bahasan</h4><p>Definisi *gross head* ($H_g$) dan *net head* ($H_n$); persamaan Darcy–Weisbach untuk rugi gesek mayor; koefisien rugi minor $K_L$ untuk belokan, katup, dan kisi sampah (*trash rack*).</p>
  <h4>Definisi &amp; notasi</h4><p>$H_g$ ($\text{m}$); $H_n$ ($\text{m}$); faktor gesek Darcy $f$ (tak berdimensi); panjang pipa $L$ ($\text{m}$); diameter dalam $D$ ($\text{m}$); kecepatan aliran rata-rata $v = 4Q/(\pi D^2)$ ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$H_n = H_g - h_f - h_m$, dengan $h_f = f \frac{L}{D} \frac{v^2}{2g}$ dan $h_m = \sum K_L \frac{v^2}{2g}$. Prosedur: (1) hitung bilangan Reynolds $Re = \rho v D / \mu$; (2) baca $f$ dari diagram Moody atau persamaan Colebrook; (3) jumlahkan seluruh rugi mayor dan minor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $L = 600\ \text{m}$, $D = 2{,}0\ \text{m}$, $Q = 25\ \text{m}^3/\text{s}$, dan $f = 0{,}015$, diperoleh $v = 7{,}96\ \text{m/s}$ dan $h_f = 14{,}52\ \text{m}$ ($12{,}1\%$ dari $H_g = 120\ \text{m}$). Latihan: tentukan $D$ baru agar $h_f$ turun di bawah $5\%$ dari $H_g$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi biaya baja pipa pesat secara rinci; fokus terbatas pada neraca energi hidraulik stasioner.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain saluran tekan dengan head desain turbin Francis pada Bab 7 dan analisis *water hammer* pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi minor katup kupu-kupu dan saringan *intake* pada sistem *low-head* di mana proporsi rugi minor signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi efisiensi hidraulik, volumetrik, dan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memecah efisiensi turbin total menjadi kontribusi rugi aliran, kebocoran, dan gesekan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumber kehilangan energi internal turbin air untuk keperluan diagnosis performa.</p>
  <h4>Poin bahasan</h4><p>Efisiensi hidraulik $\eta_h$ (rugi gesek dan pemisahan aliran); efisiensi volumetrik $\eta_v$ (kebocoran segel labirin); efisiensi mekanis $\eta_m$ (bantalan dan *shaft seal*); efisiensi keseluruhan $\eta_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_t = \eta_h \eta_v \eta_m$; debit bocor $Q_{\text{bocor}}$ ($\text{m}^3/\text{s}$); torsi poros $\tau$ ($\text{N}\cdot\text{m}$); kecepatan sudut $\omega = 2\pi n/60$ ($\text{rad/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\eta_v = \frac{Q - Q_{\text{bocor}}}{Q}$, $\eta_m = \frac{P_{\text{poros}}}{P_{\text{runner}}}$, dan $\eta_h = \frac{H_E}{H_n}$. Prosedur: (1) ukur $P_{\text{poros}}$ dan $P_{\text{air}}$; (2) isolasi rugi mekanis melalui uji *spin-down*; (3) estimasi kebocoran celah *wear ring*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah turbin Francis memiliki $\eta_h = 0{,}94$, $\eta_v = 0{,}985$, dan $\eta_m = 0{,}975$, sehingga efisiensi poros total $\eta_t = 0{,}903$ ($90{,}3\%$). Latihan: hitung kenaikan $\eta_t$ bila kebocoran *wear ring* dipangkas separuh sehingga $\eta_v = 0{,}992$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Efisiensi generator listrik dan rugi transformator hanya diringkas sebagai batas antarmuka sistem.</p>
  <h4>Keterkaitan</h4><p>Dasar pengujian model laboratorium sesuai IEC 60193 (Bab 16) dan pemeliharaan celah *wear ring* (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi generator dengan efisiensi hidraulik turbin saat mengaudit garansi pabrikan.</p>
  </details>
  <details>
  <summary><h3>D. Kurva durasi aliran (FDC) dan variasi debit musiman</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan hidrologi sungai dengan kapasitas terpasang dan titik kerja tahunan turbin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca *flow duration curve* (FDC) untuk menentukan debit desain dan rentang operasi beban parsial.</p>
  <h4>Poin bahasan</h4><p>Penyusunan kurva durasi aliran dari data debit harian; konsep debit andalan $Q_{80}$–$Q_{95}$ dan debit desain $Q_d$; energi tahunan bangkitan (AEP) sebagai luas di bawah kurva daya terhadap waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Debit sungai $Q(t)$ ($\text{m}^3/\text{s}$); persentase terlampaui $p$ ($\%$); energi tahunan $E_{\text{tahun}}$ ($\text{GWh}$); faktor kapasitas $CF$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$E_{\text{tahun}} = \int_0^{8760} P(Q(t), H(t))\,dt$ dan $CF = \frac{E_{\text{tahun}}}{8760 \cdot P_{\text{terpasang}}}$. Prosedur: (1) urutkan debit dari terbesar ke terkecil; (2) terapkan batas debit minimum teknis turbin ($Q_{\min}$); (3) integralkan secara numerik per interval persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sungai menyediakan $Q = 10\ \text{m}^3/\text{s}$ selama 40% tahun dan $4\ \text{m}^3/\text{s}$ selama 60% tahun pada $H = 50\ \text{m}$ dengan $\eta = 0{,}88$, satu unit berdesain $Q_d = 10\ \text{m}^3/\text{s}$ kehilangan banyak efisiensi pada beban 40%, sedangkan dua unit $5\ \text{m}^3/\text{s}$ tetap bekerja di dekat BEP. Latihan: hitung selisih AEP tahunan kedua konfigurasi. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Metodologi peramalan curah hujan dan analisis banjir rancangan 100 tahun diserahkan pada bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menentukan strategi jumlah unit dan pemilihan Francis vs Kaplan/Pelton pada Bab 4 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu turbin besar berdasarkan debit puncak musiman sehingga sepanjang musim kemarau turbin berhenti akibat $Q \lt Q_{\min}$.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 76 terhadap rumpun Turbin, Pompa, dan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 76 agar tidak tumpang tindih dengan teori mesin berputar umum, turbin termal, maupun pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan konsep dasar yang diambil dari Buku 73 serta batas topik yang diteruskan ke Buku 77–82.</p>
  <h4>Poin bahasan</h4><p>Peta antarmuka dengan Buku 73 (impuls vs reaksi umum), Buku 74 (turbin uap), Buku 75 (turbin gas), dan Buku 77 (pompa sentrifugal); fokus unik Buku 76 pada fluida air tak termampatkan dan pemilihan head.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Mach air $Ma \ll 0{,}3$; asumsi inkompresibel $\rho \approx \text{konstan}$; pembedaan mesin penarik daya (*turbine*) vs penambah head (*pump*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist ruang lingkup: (1) fluida kerja adalah air cair (bukan uap/gas); (2) topik kavitasi berfokus pada koefisien Thoma $\sigma$ dan *submergence* turbin; (3) pompa-turbin dibahas terbatas pada mode pembangkitan PLTA pumped-storage.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: untuk merancang sistem PLTA mikro $500\ \text{kW}$, pembaca menggunakan Buku 76 untuk pemilihan Pelton/Francis dan *draft tube*, lalu merujuk Buku 73 hanya untuk segitiga kecepatan umum. Latihan: klasifikasikan 5 masalah desain ke dalam Buku 73, 76, atau 77. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sudu turbin uap/gas maupun kurva NPSH pompa sentrifugal industri.</p>
  <h4>Keterkaitan</h4><p>Menjadi jangkar cakupan seluruh 19 bab Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengulang penurunan panjang persamaan Euler umum yang sudah diselesaikan di Buku 73.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Klasifikasi Turbin Air dan Bilangan Tanpa Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas parameter kesebangunan hidraulik dan bilangan kecepatan spesifik yang menjadi bahasa baku pemilihan jenis turbin air lintas pabrikan.</p>
  <details>
  <summary><h3>A. Perbedaan impuls dan reaksi pada turbin air</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kontras mekanisme penurunan tekanan antara jet bebas Pelton dan saluran tertutup Francis/Kaplan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil tekanan dan energi sepanjang *runner* turbin impuls dan reaksi.</p>
  <h4>Poin bahasan</h4><p>Definisi derajat reaksi $R$; perubahan tekanan statis dan kecepatan absolut pada nosel/*wicket gate* dan *runner*; konsekuensi kebutuhan *casing* kedap tekanan dan *draft tube*.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat reaksi $R = \frac{h_{\text{stat,runner}}}{h_{\text{total}}}$; tekanan atmosfer $p_{\text{atm}}$ ($\text{Pa}$); tekanan statis keluar nosel $p_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk turbin impuls Pelton, $R = 0$ sehingga seluruh head diubah menjadi kecepatan jet di nosel. Untuk Francis/Kaplan, $0 \lt R \lt 1$ sehingga penurunan tekanan terjadi di sudu pengarah dan di *runner*. Prosedur: periksa apakah saluran *runner* terendam penuh air bertekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis $H = 120\ \text{m}$ dengan $R = 0{,}50$, separuh energi ($60\ \text{m}$) berubah menjadi kecepatan di *wicket gate* dan separuh sisanya ($60\ \text{m}$) diturunkan sebagai tekanan di dalam *runner*. Latihan: jelaskan mengapa *casing* Pelton tidak dirancang menahan tekanan statis waduk. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Penurunan kinematika segitiga kecepatan rinci dilakukan pada Bab 5, 7, dan 9.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengantar Buku 73 menuju aplikasi khusus air bertekanan dan jet bebas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap turbin Pelton dapat memanfaatkan *draft tube* untuk menambah head statis.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan spesifik berbasis daya (ns) dan debit (nq)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan membandingkan definisi kecepatan spesifik metrik yang paling sering dipakai dalam katalog turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $n_s$, $n_q$, dan kecepatan spesifik tak berdimensi $\Omega_s$ serta mengonversi antar-sistem satuan.</p>
  <h4>Poin bahasan</h4><p>Definisi $n_s$ (basis $\text{kW}$ dan $\text{m}$), $n_q$ (basis $\text{m}^3/\text{s}$ dan $\text{m}$), dan $\Omega_s$ (tak berdimensi IEC 60193); rentang tipikal Pelton, Turgo, Francis, dan Kaplan.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_s = \frac{n \sqrt{P}}{H^{5/4}}$ ($n$ rpm, $P$ kW, $H$ m); $n_q = \frac{n \sqrt{Q}}{H^{3/4}}$ ($Q$ $\text{m}^3/\text{s}$); $\Omega_s = \frac{\omega \sqrt{Q}}{(gH)^{3/4}}$ (rad, tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat: pada $\eta \approx 0{,}90$, $n_s \approx 3{,}0 \cdot n_q$ dan $n_q \approx 52{,}9 \cdot \Omega_s$. Prosedur: (1) pastikan jumlah jet pada Pelton dihitung per jet; (2) cek bahwa $n$ adalah kecepatan sinkron jaringan ($50\ \text{Hz}$ atau $60\ \text{Hz}$); (3) cocokkan nilai $\Omega_s$ dengan peta turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin Francis $H = 120\ \text{m}$, $Q = 25\ \text{m}^3/\text{s}$, $n = 375\ \text{rpm}$, $P = 26{,}44\ \text{MW}$ menghasilkan $n_q = 51{,}7$, $n_s = 153{,}5$, dan $\Omega_s = 0{,}977$. Turbin Kaplan $H = 18\ \text{m}$, $Q = 90\ \text{m}^3/\text{s}$, $n = 150\ \text{rpm}$ menghasilkan $n_q = 162{,}8$, $n_s = 486{,}1$, dan $\Omega_s = 3{,}076$. Latihan: hitung $n_s$ per jet untuk Pelton dua jet $12{,}74\ \text{MW}$ pada $H = 450\ \text{m}$ dan $n = 500\ \text{rpm}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi satuan imperial (US gpm/hp) secara panjang selain pengingat agar tidak mencampur sistem satuan.</p>
  <h4>Keterkaitan</h4><p>Mendasari peta pemilihan head pada Bab 4 dan korelasi kavitasi Thoma pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan daya dalam MW atau total daya multi-jet ke rumus $n_s$ tanpa koreksi satuan atau pembagian jumlah jet.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien head, debit, dan daya (hukum afinitas)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kelompok tak berdimensi untuk memprediksi perubahan performa saat kecepatan putar atau ukuran *runner* berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum kesebangunan geometris dan kinematis antar-model laboratorium dan prototipe.</p>
  <h4>Poin bahasan</h4><p>Koefisien debit $\varphi$, koefisien head $\psi$, dan koefisien daya $\lambda$; hubungan skala diameter $D$ dan putaran $n$ pada kondisi operasi sebangun (*homologous points*).</p>
  <h4>Definisi &amp; notasi</h4><p>$\varphi = \frac{Q}{\omega D^3}$; $\psi = \frac{gH}{\omega^2 D^2}$; $\lambda = \frac{P}{\rho \omega^3 D^5}$; rasio skala $D_p/D_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada titik operasi sebangun: $\frac{Q_p}{Q_m} = \left(\frac{n_p}{n_m}\right)\left(\frac{D_p}{D_m}\right)^3$, $\frac{H_p}{H_m} = \left(\frac{n_p}{n_m}\right)^2\left(\frac{D_p}{D_m}\right)^2$, dan $\frac{P_p}{P_m} = \left(\frac{n_p}{n_m}\right)^3\left(\frac{D_p}{D_m}\right)^5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model Francis berdiameter $D_m = 0{,}4\ \text{m}$ menghasilkan $H_m = 30\ \text{m}$ dan $Q_m = 0{,}35\ \text{m}^3/\text{s}$ pada $n_m = 1000\ \text{rpm}$, maka prototipe $D_p = 2{,}0\ \text{m}$ pada $n_p = 375\ \text{rpm}$ bekerja sebangun pada $H_p = 30 \times (0{,}375)^2 \times 5^2 = 105{,}5\ \text{m}$. Latihan: hitung debit prototipe $Q_p$ pada kondisi tersebut. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Efek skala efisiensi (*step-up* Reynolds) dibahas terpisah pada Bab 16 sesuai IEC 60193 dan IEC 62097.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pengujian model laboratorium di Bab 16 dan evaluasi operasi luar-desain di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum afinitas tanpa memperhitungkan bahwa rugi gesek relatif pada prototipe lebih kecil daripada model.</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan sinkron jaringan dan jumlah pasangan kutub</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan putar turbin air yang diizinkan langsung dengan frekuensi listrik jaringan (50 Hz atau 60 Hz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $n$ sinkron yang tepat agar menghasilkan $n_s$ optimal dan menghindari generator khusus berbiaya tinggi.</p>
  <h4>Poin bahasan</h4><p>Rumus frekuensi sinkron; tabel pasangan kutub untuk PLTA $50\ \text{Hz}$ (Indonesia/Eropa) dan $60\ \text{Hz}$; pertimbangan *gearbox* pada turbin mikro-hidro berkecepatan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi listrik $f_e$ ($\text{Hz}$); jumlah kutub $p$ (genap); kecepatan sinkron $n = \frac{120 f_e}{p}$ ($\text{rpm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f_e = 50\ \text{Hz}$, nilai $n$ yang tersedia misalnya $1000, 750, 600, 500, 375, 300, 250, 150\ \text{rpm}$ ($p = 6, 8, 10, 12, 16, 20, 24, 40$). Prosedur: pilih $n$ sinkron terdekat dengan putaran optimal turbin agar tidak memerlukan *speed increaser*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pelton $H = 450\ \text{m}$, putaran $n = 500\ \text{rpm}$ ($f_e = 50\ \text{Hz}$, $p = 12$ kutub) menghasilkan diameter lingkaran *pitch* $D = 1{,}65\ \text{m}$ dan $n_s = 19{,}3$ per jet. Latihan: periksa perubahan $D$ dan $n_s$ bila dipilih $n = 600\ \text{rpm}$ ($p = 10$). (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Desain elektromagnetik stator dan eksitasi generator listrik dibahas pada bidang Kelistrikan (04).</p>
  <h4>Keterkaitan</h4><p>Mengunci nilai putaran poros pada contoh perancangan Pelton (Bab 6), Francis (Bab 8), dan Kaplan (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memilih putaran turbin sembarang (mis. 432 rpm) yang tidak cocok dengan generator sinkron 50 Hz tanpa *gearbox* atau inverter.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Cordier dan batasan fisik pemilihan mesin</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram Cordier ($n_s$–$D_s$) untuk memeriksa kelayakan awal diameter *runner* secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu titik operasi berada pada jalur efisiensi puncak turbin air.</p>
  <h4>Poin bahasan</h4><p>Konsep diameter spesifik $D_s$; pita optimal Cordier dari Pelton (diameter besar, $n_s$ rendah) menuju Kaplan (diameter kompak, $n_s$ tinggi); batasan transportasi jalan dan biaya sipil.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_s = \frac{D (gH)^{1/4}}{\sqrt{Q}}$ (tak berdimensi); $n_s$ atau $\Omega_s$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\Omega_s$ dari $n, Q, H$; (2) baca $D_s$ pada pita Cordier; (3) estimasi diameter awal $D = D_s \sqrt{Q} / (gH)^{1/4}$ dan bandingkan dengan batas manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin Francis $\Omega_s = 0{,}977$ ($H = 120\ \text{m}$, $Q = 25\ \text{m}^3/\text{s}$), peta Cordier memberi $D_s \approx 1{,}7$, sehingga estimasi diameter awal $D \approx 1{,}45\ \text{m}$. Latihan: verifikasi apakah $D_s$ turbin Kaplan $H = 18\ \text{m}$ cenderung lebih kecil daripada Pelton $H = 450\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Estimasi awal berbasis Cordier tidak menggantikan optimasi CFD 3D maupun uji model resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju perhitungan diameter awal pada Bab 6, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu korelasi $D_s$ tanpa memperhatikan jumlah jet pada turbin Pelton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Diagram Bukit (Hill Chart) dan Karakteristik Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membaca peta efisiensi dua dimensi turbin air untuk memprediksi kinerja beban penuh maupun beban parsial.</p>
  <details>
  <summary><h3>A. Anatomi hill chart: debit satuan, kecepatan satuan, dan efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan sumbu dan kontur efisiensi pada *hill chart* pabrikan turbin air sesuai IEC 60193.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot titik kerja lapangan ke dalam *hill chart* untuk membaca efisiensi dan batas operasi.</p>
  <h4>Poin bahasan</h4><p>Definisi kecepatan satuan $n_{11}$ dan debit satuan $Q_{11}$ (serta versi IEC $n_{ED}$ dan $Q_{ED}$); kontur iso-efisiensi; bukaan *wicket gate* ($\alpha$) dan sudut sudu *runner* ($\beta$).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{11} = \frac{n D}{\sqrt{H}}$; $Q_{11} = \frac{Q}{D^2 \sqrt{H}}$; faktor kecepatan IEC $n_{ED} = \frac{n D}{\sqrt{gH}}$; faktor debit $Q_{ED} = \frac{Q}{D^2 \sqrt{gH}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca *hill chart*: (1) hitung $n_{11}$ atau $n_{ED}$ dari head bersih dan kecepatan sinkron; (2) tarik garis vertikal konstan; (3) baca efisiensi $\eta_h$ dan batas kavitasi $\sigma$ sepanjang rentang $Q_{11}$ yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis $D = 1{,}45\ \text{m}$, $n = 375\ \text{rpm}$, saat head waduk turun dari $120\ \text{m}$ ke $100\ \text{m}$, $n_{11}$ naik dari $49{,}6$ menjadi $54{,}4$ (bergeser ke kanan pada *hill chart*). Latihan: hitung $Q_{11}$ pada $Q = 25\ \text{m}^3/\text{s}$ dan $H = 120\ \text{m}$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuatan *hill chart* menggunakan CFD transien; fokus pada interpretasi rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pengujian model (Bab 16) dengan simulasi AEP dan pilihan turbin (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Membaca *hill chart* hanya pada head desain tanpa mengecek pergeseran $n_{11}$ pada muka air waduk minimum dan maksimum.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan profil kurva efisiensi beban parsial antar-turbin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa landai kurva efisiensi Pelton, Francis, Kaplan, dan Crossflow pada beban 20%–100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis turbin yang mempertahankan efisiensi tinggi pada sungai dengan fluktuasi debit tajam.</p>
  <h4>Poin bahasan</h4><p>Kurva $\eta$ terhadap $Q/Q_{\text{opt}}$; *double-regulation* pada Kaplan dan multi-jet pada Pelton yang menghasilkan kurva datar; penurunan tajam efisiensi Francis di bawah beban 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio beban debit $q^* = Q / Q_{\text{opt}}$; batas efisiensi minimum desain; zona operasi kasar (*rough zone*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan: plot $\eta(q^*)$ untuk setiap kandidat dari $q^* = 0{,}2$ hingga $1{,}1$, lalu boboti dengan durasi waktu dari FDC (Bab 1D).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban 40% debit desain, turbin Francis konvensional dapat turun ke sekitar 70–75% akibat pusaran *draft tube*, sedangkan Pelton 4-jet (menutup 2 jet) dan Kaplan *double-regulated* tetap berada di atas 88–90%. Latihan: hitung daya yang hilang pada $P_{\text{nom}} = 10\ \text{MW}$ saat beban 40% antara Francis dan Kaplan. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Angka profil efisiensi bersifat indikatif; data final harus merujuk kurva garansi model spesifik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Dasar strategis pemilihan konfigurasi multi-unit dan *variable-speed* pada Bab 4 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hanya efisiensi puncak (BEP) tanpa mempertimbangkan berapa jam per tahun turbin bekerja di beban parsial.</p>
  </details>
  <details>
  <summary><h3>C. Titik runaway speed dan risiko kehilangan beban mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kecepatan putar maksimum tanpa beban ketika pemutus sirkuit generator terbuka tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rasio *runaway speed* untuk verifikasi kekuatan mekanis rotor generator.</p>
  <h4>Poin bahasan</h4><p>Definisi *runaway speed* ($n_{\text{run}}$); mekanisme percepatan akibat torsi hidraulik tanpa torsi lawan listrik; rasio $n_{\text{run}}/n$ khas untuk Pelton, Francis, dan Kaplan (terutama kondisi *off-cam*).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan *runaway* $k_{\text{run}} = n_{\text{run}} / n$; torsi inersia $J \frac{d\omega}{dt} = T_h - T_g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rentang tipikal $k_{\text{run}}$: Pelton $\approx 1{,}8$–$2{,}0$; Francis $\approx 1{,}8$–$2{,}2$; Kaplan (*on-cam*) $\approx 2{,}2$–$2{,}6$ dan dapat mencapai $\approx 3{,}0$ saat *off-cam*. Prosedur: pastikan rotor generator dirancang menahan gaya sentrifugal pada $n_{\text{run}}$ selama durasi garansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin Kaplan $n = 150\ \text{rpm}$ dengan $k_{\text{run}} = 2{,}5$, kecepatan *runaway* mencapai $375\ \text{rpm}$. Gaya sentrifugal pada rotor meningkat $(2{,}5)^2 = 6{,}25$ kali dibanding kondisi normal. Latihan: hitung kenaikan tegangan sentrifugal pada Pelton $n = 500\ \text{rpm}$ dengan $k_{\text{run}} = 1{,}85$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan elemen hingga (FEA) bilah dan *rim* rotor berada pada disiplin Mekanika Material.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan fungsi *governor*, *deflector* Pelton (Bab 6), dan penutupan *wicket gate* (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Merancang bantalan dan rotor generator hanya untuk 120% kecepatan nominal (*overspeed* uji rutin) alih-alih *runaway speed* penuh.</p>
  </details>
  <details>
  <summary><h3>D. Batas operasi diperpanjang: zona beban rendah dan beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Memetakan area terlarang pada *hill chart* yang memicu getaran, kebisingan, dan kelelahan sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan rentang operasi aman (*safe operating envelope*) bagi operator PLTA.</p>
  <h4>Poin bahasan</h4><p>Zona operasi normal, beban parsial kasar (*part-load vortex rope*), beban sangat rendah (*speed-no-load*), dan beban penuh (*overload cavitation*).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo fluktuasi tekanan relatif $\Delta p / (\rho g H)$; batas bukaan *wicket gate* minimum dan maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) identifikasi pita *rough zone* dari data uji model IEC 60193 klausul 7.5; (2) kunci dalam logika kontrol PLC agar unit melintasi zona tersebut dengan cepat (*skip zone*); (3) catat jam operasi kumulatif di luar rentang normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika turbin Francis memiliki *rough zone* pada 45%–58% daya nominal, operator wajib menjaga unit beroperasi di bawah 40% atau di atas 60%. Latihan: susun tabel keputusan operasi untuk 2 unit kembar $10\ \text{MW}$ agar total beban $11\ \text{MW}$ tidak jatuh di zona kasar. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Pengujian lapangan transien tekanan berkecepatan tinggi dibahas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan *vortex rope* (Bab 11) dan pemeliharaan kelelahan *runner* (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit PLTA *peaking* menahan cadangan putar pada bukaan *wicket gate* tepat di tengah *rough zone*.</p>
  </details>
  <details>
  <summary><h3>E. Batas daya kavitasi dan kurva batas sigma</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kontur koefisien Thoma $\sigma$ pada *hill chart* membatasi debit maksimum di atas head tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah batas output turbin ditentukan oleh generator atau oleh bahaya kavitasi.</p>
  <h4>Poin bahasan</h4><p>Garis *sigma plant* ($\sigma_p$) vs *sigma critical* ($\sigma_c$); pemotongan sudut kanan atas *hill chart* akibat kavitasi pada muka air *tailrace* rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_p = \frac{H_{\text{atm}} - H_v - H_s}{H}$; margin keamanan $\sigma_p \ge 1{,}25\,\sigma_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\sigma_p$ pada elevasi *tailrace* terendah; (2) tarik batas $\sigma$ pada *hill chart*; (3) pastikan titik beban penuh masih di sisi kiri garis batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika *tailrace* turun $1{,}5\ \text{m}$ saat musim kemarau pada $H = 30\ \text{m}$, $\sigma_p$ turun sebesar $1{,}5/30 = 0{,}05$, yang dapat memaksa penurunan batas daya unit untuk mencegah kavitasi berat. Latihan: hitung perubahan $\sigma_p$ pada $H = 120\ \text{m}$ untuk penurunan *tailrace* yang sama. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme erosi kavitasi dan klasifikasi *pitting* sesuai IEC 60609-1 dibahas mendalam pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peta efisiensi Bab 3 dengan elevasi pemasangan (*setting*) turbin di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kavitasi hanya pada elevasi *tailrace* rata-rata, bukan elevasi terendah.</p>
  </details>
  <details>
  <summary><h3>F. Kurva cam (on-cam) pada turbin Kaplan regulasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinkronisasi otomatis antara bukaan *wicket gate* dan sudut pitch sudu *runner*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami fungsi *cam curve* 3D terhadap head dan menjaga kurva tetap optimum.</p>
  <h4>Poin bahasan</h4><p>Kurva efisiensi *propeller* (sudut $\beta$ tetap) yang membentuk amplop *on-cam*; konsekuensi operasional bila hubungan *cam* meleset (*off-cam*).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut sudu pengarah $\alpha$ ($^\circ$); sudut sudu *runner* $\beta$ ($^\circ$); amplop efisiensi $\eta_{\text{cam}}(Q, H)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi *cam*: (1) uji pada minimal 4 nilai $\beta$ tetap di atas head konstan; (2) identifikasi kurva singgung puncak; (3) perbarui tabel interpolasi $\beta = f(\alpha, H)$ pada *governor* digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat *cam* turbin Kaplan meleset $3^\circ$, efisiensi dapat turun $2$–$4\%$ dan fluktuasi tekanan meningkat tajam. Pada unit $14\ \text{MW}$, rugi $3\%$ setara $420\ \text{kW}$. Latihan: hitung kehilangan energi tahunan bila unit beroperasi $6000\ \text{jam/tahun}$. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Implementasi kontrol PID hidrolik *governor* diringkas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan desain mekanis *hub* Kaplan pada Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mengunci kurva *cam* hanya untuk satu nilai head rata-rata sepanjang tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Peta Pemilihan Head dan Strategi Konfigurasi Unit</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu insinyur memilih antara Pelton, Turgo, Francis, Kaplan, Bulb, Crossflow, dan Archimedes Screw berdasarkan pasangan head–debit dan karakter lokasi.</p>
  <details>
  <summary><h3>A. Rentang head–debit klasik: Pelton, Francis, Kaplan, dan Bulb</h3></summary>
  <p><strong>Catatan:</strong> Memetakan amplop pemilihan turbin standar industri untuk proyek PLTA skala kecil hingga besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring 1–2 kandidat turbin utama dari data awal pasangan $H$ dan $Q$.</p>
  <h4>Poin bahasan</h4><p>Peta $H$–$Q$ logaritmik; domain *high-head* (Pelton $\gt 150\ \text{m}$–$1800\ \text{m}$), *medium-head* (Francis $30$–$500\ \text{m}$), *low-head* (Kaplan/Bulb $2$–$60\ \text{m}$); zona tumpang tindih (*overlap zone*).</p>
  <h4>Definisi &amp; notasi</h4><p>Head bersih $H$ ($\text{m}$); debit desain $Q$ ($\text{m}^3/\text{s}$); daya nominal $P$ ($\text{kW}$ atau $\text{MW}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi awal: (1) plot titik $(Q, H)$ pada peta logaritmik; (2) periksa zona tumpang tindih (mis. $H = 150$–$350\ \text{m}$ antara Pelton dan Francis); (3) lanjutkan ke analisis kavitasi, kualitas air/sedimen, dan FDC.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik $(Q = 3{,}2\ \text{m}^3/\text{s}, H = 450\ \text{m})$ jatuh kuat di wilayah Pelton; titik $(25\ \text{m}^3/\text{s}, 120\ \text{m})$ berada di inti Francis; titik $(90\ \text{m}^3/\text{s}, 18\ \text{m})$ cocok untuk Kaplan. Latihan: evaluasi dua kandidat untuk titik transisi $(5\ \text{m}^3/\text{s}, 200\ \text{m})$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Peta pemilihan bersifat penyaringan awal; penentuan final wajib disertai penawaran model spesifik pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi studi kasus pemilihan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin hanya dari garis batas head tanpa memperhitungkan kandungan pasir silika yang mengerosi celah sempit Francis.</p>
  </details>
  <details>
  <summary><h3>B. Turbin alternatif: Turgo, Crossflow (Banki), dan Archimedes Screw</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ceruk teknis turbin alternatif yang ekonomis untuk PLTMH dan *head* sangat rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan turbin alternatif mengungguli Pelton/Francis/Kaplan pada proyek skala kecil.</p>
  <h4>Poin bahasan</h4><p>Turbin Turgo untuk *medium-high head* dengan diameter lebih kecil dari Pelton; Crossflow (aliran silang dua tahap) untuk debit fluktuatif dan biaya manufaktur lokal rendah; Archimedes Screw untuk $H \lt 5\ \text{m}$ ramah ikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang head Turgo ($50$–$250\ \text{m}$); Crossflow ($5$–$200\ \text{m}$); efisiensi puncak Crossflow ($\approx 80$–$85\%$); *fish-friendliness* pada Screw.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pilih: (1) jika efisiensi puncak mutlak adalah prioritas utama pada $P \gt 2\ \text{MW}$, pilih trio klasik; (2) jika debit sangat bervariasi dan kemudahan fabrikasi lokal penting pada PLTMH, pertimbangkan Crossflow atau Turgo.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sungai terpencil $H = 40\ \text{m}$, $Q = 1{,}0\ \text{m}^3/\text{s}$ dengan variasi musiman tinggi dan akses teknisi terbatas, Crossflow bersekat 1/3–2/3 memberi kurva efisiensi datar dan perawatan mudah. Latihan: bandingkan keunggulan Turgo vs Pelton pada $H = 120\ \text{m}$ dan $Q = 0{,}8\ \text{m}^3/\text{s}$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci perancangan mekanis Crossflow dan Screw tidak menjadi fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta pemilihan head pada subbab 4A dan studi kasus mikro-hidro di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksa pemakaian turbin Francis berbiaya tinggi untuk lokasi PLTMH $100\ \text{kW}$ berpasir kasar.</p>
  </details>
  <details>
  <summary><h3>C. Zona tumpang tindih Pelton vs Francis pada head menengah-tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membahas kriteria pemutus (*tie-breaker*) saat Pelton dan Francis sama-sama layak secara hidraulik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan Pelton multi-jet terhadap Francis *high-head* secara objektif.</p>
  <h4>Poin bahasan</h4><p>Dampak sedimen abrasif (Pelton mudah mengganti *nozzle/bucket*, Francis cepat aus pada *wear ring*); profil beban parsial; rugi kehilangan elevasi *tailrace* pada Pelton (*free-hanging elevation*).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih head akibat pemasangan di atas banjir maksimum ($\Delta H_z$); rasio kecepatan spesifik $\Omega_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan: boboti (1) konsentrasi sedimen kuarsa ($\text{ppm}$), (2) profil FDC, (3) kehilangan head pemasangan Pelton ($2$–$5\ \text{m}$), dan (4) biaya penggalian *draft tube* Francis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H = 220\ \text{m}$ dengan sungai berglasier/berpasir tinggi, Pelton vertikal 4-jet unggul dalam kemudahan perbaikan meskipun mengorbankan sekitar $3\ \text{m}$ head jatuh bebas ($1{,}4\%$ dari $H$). Latihan: hitung kehilangan energi akibat $\Delta H_z = 4\ \text{m}$ pada $H = 200\ \text{m}$ vs $H = 80\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Biaya konstruksi sipil hanya dinilai pada level komparatif konseptual.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan Bab 12 (kavitasi vs erosi pasir) dan Bab 19 (kualitas air dan sedimentasi).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kehilangan head *tailrace* Pelton saat membandingkannya dengan Francis yang memanfaatkan *draft tube*.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi satu unit vs multi-unit dan pembagian debit</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah unit turbin optimal untuk memaksimalkan ketersediaan (*availability*) dan AEP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang skema 1×100%, 2×50%, atau 1/3–2/3 sesuai bentuk kurva FDC.</p>
  <h4>Poin bahasan</h4><p>Trade-off biaya kapital per kW vs keandalan operasi saat perawatan; skema unit kembar untuk keseragaman suku cadang; batas debit minimum per unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas total $P_{\text{tot}}$; jumlah unit $N$; faktor ketersediaan $A$; debit minimum operasional $Q_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: simulasikan AEP tahunan terhadap FDC untuk konfigurasi $N = 1, 2, 3$ unit; kurangi biaya tambahan katup, percabangan (*bifurcation*), dan generator.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua unit Francis $50\%$ mampu beroperasi hingga $20\%$ dari total debit sungai (satu unit bekerja pada $40\%$ beban sendiri), sedangkan satu unit tunggal harus dimatikan bila debit turun di bawah $40\%$. Latihan: estimasi peningkatan jam operasi tahunan untuk kasus 2 unit vs 1 unit. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis *net present value* (NPV) keuangan rinci berada di luar fokus termodinamika–hidraulika buku ini.</p>
  <h4>Keterkaitan</h4><p>Menguatkan analisis FDC dari Bab 1D dan menjadi dasar studi kasus pemilihan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang tiga ukuran turbin berbeda sehingga inventaris suku cadang *runner* dan bantalan membengkak tiga kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Orientasi poros vertikal vs horizontal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konsekuensi hidraulik, ruang gedung pembangkit, dan kemudahan pemeliharaan poros vertikal dan horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih orientasi poros yang sesuai dengan ukuran unit dan batas banjir *tailrace*.</p>
  <h4>Poin bahasan</h4><p>Pelton horizontal (1–2 jet) vs vertikal (4–6 jet); Francis horizontal (daya kecil–menengah) vs vertikal (daya besar, proteksi generator dari banjir); Kaplan vertikal vs Bulb/S-type horizontal.</p>
  <h4>Definisi &amp; notasi</h4><p>Elevasi generator terhadap muka air banjir (MAB); *thrust bearing* aksial; luas lantai *powerhouse*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: unit di bawah sekitar $5\ \text{MW}$ cenderung horizontal karena akses perawatan mudah dan struktur bangunan lebih pendek; unit besar di atas $10$–$15\ \text{MW}$ biasanya vertikal untuk menghemat lebar gedung dan menjaga generator tetap kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Pelton $H = 450\ \text{m}$ 2 jet, poros horizontal memungkinkan inspeksi kedua nosel dari lantai yang sama. Untuk 6 jet berdaya besar, poros vertikal wajib agar jarak antar-jet tidak saling mengganggu. Latihan: pilih orientasi untuk Kaplan $20\ \text{MW}$ dan jelaskan alasan elevasi banjir. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dinamika rotor *critical speed* dibahas ringkas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri *powerhouse* dengan pembahasan *setting* kavitasi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan generator horizontal terlalu dekat dengan muka air *tailrace* tanpa mempertimbangkan skenario banjir 50 tahunan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Turbin Pelton: Mekanisme Jet Bebas dan Teori Bucket</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fisika aliran jet berkecepatan tinggi melalui nosel jarum menuju *splitter* dan *bucket* Pelton menggunakan persamaan momentum sudut.</p>
  <details>
  <summary><h3>A. Nosel jarum (spear valve) dan koefisien kecepatan jet</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konversi energi tekanan tinggi di pipa pesat menjadi jet bebas berkecepatan mendekati teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan jet, diameter jet, dan laju alir nosel pada berbagai bukaan jarum.</p>
  <h4>Poin bahasan</h4><p>Geometri nosel Pelton dan *spear/needle*; koefisien kecepatan $C_v$ (tipikal $0{,}97$–$0{,}99$); rugi tekanan gesek di ujung nosel; keseragaman profil kecepatan dan efek *jet dispersion*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan jet $c_1 = C_v \sqrt{2gH_n}$ ($\text{m/s}$); diameter jet $d_j$ ($\text{m}$); luas penampang jet $A_j = \frac{\pi}{4} d_j^2$; jumlah jet $z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q = z \cdot A_j \cdot c_1$ sehingga $d_j = \sqrt{\frac{4Q}{z \pi c_1}}$. Prosedur: (1) pastikan head $H_n$ adalah head bersih tepat di hulu nosel; (2) pakai $C_v = 0{,}98$ untuk estimasi awal; (3) cek jarak nosel–*bucket* agar jet tidak menyebar akibat udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H_n = 450\ \text{m}$, $Q = 3{,}2\ \text{m}^3/\text{s}$, $z = 2$ jet, dan $C_v = 0{,}98$: $c_1 = 0{,}98 \sqrt{2 \times 9{,}81 \times 450} = 92{,}08\ \text{m/s}$ dan $d_j = 148{,}7\ \text{mm}$. Latihan: hitung ulang $d_j$ bila digunakan $z = 4$ jet dengan debit total tetap. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Desain hidraulik internal profil lengkung jarum (*needle contour*) dengan CFD berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi perhitungan gaya *bucket* di Bab 5B dan tata letak Pelton di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $C_v$ saat mengukur kecepatan jet atau memakai tekanan statis di waduk.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga kecepatan dan efisiensi hidraulik bucket Pelton</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik gaya tangensial dan efisiensi hidraulik teoritis pada *bucket* kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi hidraulik Pelton berdasarkan rasio kecepatan keliling dan sudut defleksi *bucket*.</p>
  <h4>Poin bahasan</h4><p>Kecepatan keliling *runner* $u$; kecepatan relatif masuk $w_1 = c_1 - u$ dan keluar $w_2 = k_b w_1$; sudut defleksi keluar $\beta_2$ (biasanya $160^\circ$–$170^\circ$ agar air keluar tidak menabrak *bucket* di belakangnya).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan $\phi = \frac{u}{\sqrt{2gH_n}}$; faktor gesek *bucket* $k_b = w_2 / w_1$ ($0{,}88$–$0{,}95$); sudut sisa keluar $\beta_2' = 180^\circ - \beta_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya tangensial $F_u = \rho Q (c_1 - u)(1 + k_b \cos \beta_2')$. Efisiensi hidraulik $\eta_h = 2\phi(C_v - \phi)(1 + k_b \cos \beta_2')$. Nilai optimum terjadi saat $\phi_{\text{opt}} = C_v / 2 \approx 0{,}46$–$0{,}49$ (nyatanya sedikit lebih rendah karena rugi *windage*).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $C_v = 0{,}98$, $\phi = 0{,}46$, $k_b = 0{,}92$, dan $\beta_2' = 15^\circ$ ($\beta_2 = 165^\circ$), diperoleh $u = 43{,}22\ \text{m/s}$, $w_1 = 48{,}86\ \text{m/s}$, dan $\eta_h = 0{,}9035$ ($90{,}4\%$). Latihan: hitung ulang $\eta_h$ jika permukaan *bucket* kasar sehingga $k_b$ turun ke $0{,}80$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya dampak sesaat akibat putaran sudut *bucket* (*bucket entry phase*) secara tiga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan rasio diameter $D/d_j$ dan jumlah *bucket* pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merancang sudut defleksi tepat $180^\circ$ secara teoritis tanpa menyadari air buangan akan menghantam punggung *bucket* berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi splitter dan keseimbangan gaya aksial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pisau pemisah (*splitter*) membelah jet secara simetris menjadi dua mangkuk kiri dan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek keausan *splitter* terhadap efisiensi dan gaya dorong aksial tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Geometri mangkuk ganda simetris; peniadaan gaya dorong aksial neto ($\sum F_a \approx 0$); bentuk irisan *splitter* dan fenomena erosi pasir pada tepi tajamnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan tepi *splitter* $t_s$; gaya aksial sisa $\Delta F_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: inspeksi profil simetri kedua sisi *bucket* setiap *outage* tahunan; bila *splitter* membulat melebihi batas pabrikan ($1$–$2\%$ dari $d_j$), lakukan pengelasan pelapisan ulang dan penggerindaan template.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $d_j = 150\ \text{mm}$, pembulatan *splitter* hingga $3\ \text{mm}$ ($2\%$ diameter jet) mulai menimbulkan percikan balik (*back-splash*) yang memangkas efisiensi $0{,}5$–$1{,}5\%$. Latihan: jelaskan mengapa *thrust bearing* Pelton tetap dibutuhkan meskipun gaya aksial teoritis nol. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Prosedur metalurgi pengelasan baja tahan karat martensitik 13Cr4Ni dibahas pada rumpun Material.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri *bucket* dengan perawatan erosi pasir di Bab 17 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan erosi simetri kedua belah mangkuk yang perlahan memicu gaya aksial satu arah pada bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Rasio kecepatan optimal (u/c1) dan sensitivitas terhadap head</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk parabolik kurva efisiensi Pelton terhadap rasio kecepatan $\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan efisiensi ketika head waduk berubah sementara putaran generator tetap sinkron.</p>
  <h4>Poin bahasan</h4><p>Kurva $\eta_h(\phi)$ simetris sekitar $\phi_{\text{opt}}$; ketahanan relatif efisiensi Pelton terhadap variasi head $\pm 10\%$ dibanding Francis.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi = u/\sqrt{2gH_n}$; deviasi $\Delta \phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: hitung $u$ konstan dari putaran sinkron dan $D$; hitung $\phi$ pada $H_{\min}$, $H_{\text{nom}}$, dan $H_{\max}$; evaluasi $\eta_h(\phi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $H_n$ turun dari $450\ \text{m}$ ke $380\ \text{m}$, $\sqrt{2gH_n}$ turun dari $93{,}96$ menjadi $86{,}34\ \text{m/s}$, sehingga $\phi$ naik dari $0{,}46$ ke $0{,}50$ (masih sangat dekat puncak $\eta_h = 0{,}90$). Latihan: hitung $\eta_h$ pada $H_n = 300\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Variasi rugi *windage* dan percikan air di rumah turbin diasumsikan konstan pada perhitungan parabolik ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan profil kurva efisiensi datar Pelton pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan head $10\%$ selalu menjatuhkan efisiensi Pelton lebih dari $5\%$.</p>
  </details>
  <details>
  <summary><h3>E. Rugi windage, gesekan udara, dan pembuangan air di casing</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kerugian parasitik khas Pelton yang bekerja di udara bertekanan atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang jarak bebas rumah turbin (*housing*) agar percikan air tidak mengganggu jet.</p>
  <h4>Poin bahasan</h4><p>Kerugian gesekan roda–udara (*windage*); tumbukan percikan air dari dinding *casing* ke *runner*; ventilasi udara dan *cut-out* drainase *tailrace*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi aman *runner* di atas muka air *tailrace* $z_0$ ($\text{m}$); volume udara sirkulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tata letak: pastikan elevasi *runner* cukup tinggi agar banjir *tailrace* tidak pernah merendam *bucket* bawah (yang memicu kehilangan daya besar seketika); pasang *baffle* pemandu air buangan dan saluran ventilasi cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika air *tailrace* naik dan menyentuh tepi bawah *runner* Pelton berkecepatan keliling $43\ \text{m/s}$, gaya hambat air menyebabkan penurunan output drastis dan getaran parah. Latihan: sebutkan 3 fitur geometri *casing* Pelton untuk mencegah *back-splashing*. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan numerik dua fasa air–udara (*Volume of Fluid*).</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan keputusan elevasi *setting* Pelton pada Bab 4C dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membuat *housing* Pelton terlalu sempit demi menghemat baja sehingga tetesan air memantul balik mengenai *bucket*.</p>
  </details>
  <details>
  <summary><h3>F. Erosi sedimen dan kavitasi pada ujung nosel dan bucket</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kerusakan akibat benturan pasir kuarsa terhadap kavitasi lokal di area jarum dan bibir *bucket*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pola keausan khas pada Pelton berhead tinggi.</p>
  <h4>Poin bahasan</h4><p>Mekanisme erosi hidro-abrasif oleh partikel pasir pada kecepatan jet $\approx 90\ \text{m/s}$; potensi kavitasi lokal pada ujung *needle* dan bagian dalam *bucket* bila aliran terpisah; metode pelapisan *HVOF WC-CoCr*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan jet $c_1 \propto \sqrt{H_n}$; laju erosi $\propto v^{2{,}5\text{–}3{,}0}$; kekerasan partikel kuarsa (Mohs 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) pastikan bak pengendap pasir (*desander*) menyaring partikel $\gt 0{,}2\ \text{mm}$ pada $H \gt 200\ \text{m}$; (2) pertimbangkan pelapisan *HVOF* pada *nozzle seat* dan *bucket*; (3) jadwalkan inspeksi *boroscope* dan pemotongan rekondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H = 450\ \text{m}$ ($c_1 = 92\ \text{m/s}$), energi kinetik partikel pasir per satuan massa dua kali lebih besar daripada di $H = 225\ \text{m}$. Latihan: bandingkan risiko erosi pada Pelton vs Francis pada sungai dengan kandungan pasir $500\ \text{ppm}$. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Standar evaluasi *pitting* kavitasi khusus Pelton diatur oleh IEC 60609-2 (diringkas tanpa mengulang teks lengkap).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain Pelton Bab 5 dengan pemeliharaan dan kualitas air Bab 17 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira turbin Pelton sepenuhnya kebal terhadap kavitasi di seluruh permukaan *bucket*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perancangan Dasar dan Sistem Kontrol Turbin Pelton</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori jet bebas ke parameter geometri dasar (*pitch diameter*, jumlah *bucket*, rasio $D/d_j$) serta kontrol *deflector* dan jarum.</p>
  <details>
  <summary><h3>A. Penentuan diameter pitch (D), rasio D/dj, dan jumlah bucket</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ukuran fisik utama *runner* Pelton dari target head, debit, dan putaran sinkron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan perhitungan *sizing* awal turbin Pelton multi-jet.</p>
  <h4>Poin bahasan</h4><p>Diameter lingkaran *pitch* $D$; rasio jet *ratio* $m = D/d_j$ (optimal $10$–$16$); rumus empiris jumlah *bucket* ($z_b = 15 + 0{,}5 D/d_j$); korelasi lebar/panjang *bucket* terhadap $d_j$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D = \frac{60 u}{\pi n}$ ($\text{m}$); $m = D/d_j$; jumlah *bucket* $z_b$ (bilangan bulat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *sizing*: (1) hitung $c_1$ dan $d_j$ dari Bab 5A; (2) pilih $\phi \approx 0{,}46$ untuk $u$; (3) hitung $D$ dari $n$ sinkron; (4) verifikasi $m = D/d_j \ge 10$; (5) hitung $z_b \approx 15 + 0{,}5 m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus $H = 450\ \text{m}$, $Q = 3{,}2\ \text{m}^3/\text{s}$, 2 jet, $n = 500\ \text{rpm}$: diperoleh $d_j = 148{,}7\ \text{mm}$, $u = 43{,}22\ \text{m/s}$, $D = 1{,}65\ \text{m}$, $D/d_j = 11{,}1$ (valid!), dan $z_b \approx 21$ *bucket*. Latihan: hitung ulang $D$ dan $m$ bila dipilih $z = 4$ jet. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi kekuatan akar *bucket* terhadap fatik siklus tinggi diserahkan pada analisis struktur mekanis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus Bab 5A–5B ke desain nyata *runner* Pelton.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio $D/d_j \lt 8$ sehingga jet tidak sempat masuk penuh sebelum terhalang *bucket* berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi multi-jet (1, 2, 4, dan 6 jet) dan interferensi jet</h3></summary>
  <p><strong>Catatan:</strong> Memilih jumlah nosel agar daya besar tercapai dengan diameter *runner* tetap kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan $n_s$ total dan mengatur sekuen buka-tutup jet pada beban parsial.</p>
  <h4>Poin bahasan</h4><p>Hubungan $n_{s,\text{tot}} = n_{s,1} \sqrt{z}$; jarak sudut antar-jet untuk mencegah percikan saling menabrak; keunggulan Pelton vertikal 4–6 jet dalam fleksibilitas beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah jet $z \in \{1, 2, 4, 6\}$; kecepatan spesifik per jet $n_{s,1}$; total $n_{s,\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasi beban parsial: saat debit turun di bawah sekitar $60\%$ untuk 4-jet, matikan jet secara bertahap berpasangan (simetris terhadap poros) agar gaya radial neto pada bantalan tetap rendah dan jet aktif tetap bekerja pada bukaan efisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 2 jet ($P_{\text{hyd}} = 12{,}74\ \text{MW}$), $n_{s,1} = 19{,}3$ dan $n_{s,\text{tot}} = 19{,}3 \sqrt{2} = 27{,}3$. Dengan 4 jet pada daya sama, $n_{s,1}$ turun menjadi $13{,}6$ sehingga efisiensi mekanis dan fleksibilitas beban parsial meningkat. Latihan: hitung pengurangan diameter $D$ jika jumlah jet dinaikkan. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Desain manifold distribusi melingkar (*ring header*) hanya diulas sebatas fungsi pembagian tekanan simetris.</p>
  <h4>Keterkaitan</h4><p>Memperdalam peta pemilihan *tie-breaker* Pelton vs Francis dari Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menutup hanya 1 jet pada Pelton 4-jet dalam waktu lama sehingga memicu beban radial tak seimbang terus-menerus.</p>
  </details>
  <details>
  <summary><h3>C. Sistem deflektor cepat (jet deflector) untuk proteksi water hammer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pemisahan pengaturan kecepatan darurat dari penutupan lambat nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan aksi *deflector* dan *spear* saat terjadi pelepasan beban (*load rejection*).</p>
  <h4>Poin bahasan</h4><p>Mengapa penutupan jarum mendadak berbahaya pada pipa pesat panjang; fungsi *deflector* membelokkan jet dari *bucket* dalam waktu $1$–$3\ \text{detik}$; penutupan jarum perlahan ($20$–$60\ \text{detik}$) sesuai batas *water hammer*.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu potong *deflector* $t_d$ ($\text{s}$); waktu tutup jarum $t_n$ ($\text{s}$); kenaikan tekanan maksimum $\Delta H_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman saat *trip*: (1) *deflector* segera memotong jet ke ruang buang untuk membatasi kenaikan putaran; (2) *spear* menutup perlahan mengikuti batas lonjakan tekanan pipa pesat; (3) *deflector* ditarik kembali setelah aliran berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa pesat Pelton sepanjang $1{,}2\ \text{km}$ ($T_c = 2L/a \approx 2{,}2\ \text{s}$), penutupan *spear* dalam $2\ \text{detik}$ dapat melipatgandakan tekanan statis pipa. Kehadiran *deflector* memungkinkan penutupan *spear* santai selama $40\ \text{detik}$ tanpa merusak pipa. Latihan: jelaskan konsekuensi kegagalan pegas/hidrolik *deflector* saat *load rejection*. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik gelombang transien Allievi dilakukan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem kendali mekanis Pelton dengan proteksi pipa pesat di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan laju gerak jarum dan *deflector* dalam satu aktuator cepat yang justru memicu *water hammer*.</p>
  </details>
  <details>
  <summary><h3>D. Jet rem (counter-jet braking) dan penghentian rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mempercepat berhentinya *runner* Pelton berinersia tinggi saat jadwal *shutdown*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang prosedur pengereman hidrolik aman tanpa membalik arah putaran rotor.</p>
  <h4>Poin bahasan</h4><p>Mekanisme semprotan jet kecil ke punggung *bucket* berlawanan arah putar; kapan jet rem diaktifkan (di bawah 25–30% kecepatan nominal); risiko erosi jika dipasang terlalu lama pada putaran tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang putaran pengereman $n_{\text{brake}}$; tekanan jet rem $p_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *shutdown*: (1) lepas beban dan tutup *deflector*/*spear* utama; (2) biarkan rotor melambat bebas (*coast-down*); (3) aktifkan *braking jet* setelah $n \lt 30\%$ nominal; (4) hentikan jet tepat sebelum $n = 0$ agar poros tidak berbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa *braking jet*, *runner* Pelton berukuran besar dengan bantalan rendah gesekan dapat terus berputar lebih dari 30 menit. Latihan: identifikasi alasan keselamatan mengapa *interlock* mekanis mencegah *braking jet* menyala saat *spear* utama masih terbuka. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain rem mekanis cakram generator berada di lingkup pabrikan generator.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur operasi aman dari Bab 6C dan perawatan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan *braking jet* penuh pada 100% putaran nominal sehingga menimbulkan kejut torsi ekstrem pada poros.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan penerimaan awal dan penyelarasan jet</h3></summary>
  <p><strong>Catatan:</strong> Merangkum poin verifikasi lapangan agar sumbu jet tepat menghantam tengah *splitter*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa *commissioning* mekanis dasar unit Pelton.</p>
  <h4>Poin bahasan</h4><p>Pengukuran koaksialitas jet terhadap bidang tengah *bucket*; uji *no-load* dan *load rejection* pada 25%, 50%, 75%, dan 100%; inspeksi getaran rumah bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi simpangan sumbu jet terhadap *splitter*; batas getaran ISO (arah radial/aksial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *commissioning*: (1) periksa secara visual ketepatan jarak bebas *runner–casing*; (2) lakukan uji *static hydro* pada *manifold* sebelum penyemprotan pertama; (3) uji *overspeed trip* pada $115\%$–$120\%$ putaran nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada *commissioning* PLTMH 2-jet, ketidakselarasan sudut nosel sebesar $1^\circ$ pada jarak $0{,}5\ \text{m}$ menggeser titik jatuh jet hampir $9\ \text{mm}$ ke satu sisi *bucket*. Latihan: hitung pergeseran titik jatuh untuk simpangan $0{,}5^\circ$ pada jarak $0{,}8\ \text{m}$. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Uji efisiensi absolut kontrak mengacu ke IEC 60041 dan IEC 62006 pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Pelton (Bab 5–6) sebelum masuk ke turbin reaksi Francis (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji beban penuh sebelum verifikasi *governor* dan *deflector* pada pelepasan beban parsial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Turbin Francis: Aliran Radial–Aksial dan Persamaan Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aliran tertutup bertekanan di dalam *spiral casing*, sudu tetap, *wicket gate*, dan *runner* Francis menggunakan persamaan momentum sudut Euler.</p>
  <details>
  <summary><h3>A. Jalur aliran tertutup: spiral casing, stay vane, dan wicket gate</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran masing-masing komponen statis dalam membentuk sirkulasi bebas (*free vortex*) sebelum masuk *runner*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi penurunan tekanan dan pengarahan sudut aliran menuju *runner* Francis.</p>
  <h4>Poin bahasan</h4><p>Fungsi *spiral/scroll casing* (distribusi debit keliling seragam); peran struktural *stay vane*; pengaturan debit dan sudut masuk oleh *wicket gate* (*guide vanes*) yang dapat berputar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut aliran absolut masuk $\alpha_1$; komponen kecepatan tangensial $c_{u1}$ dan meridional $c_{m1}$; sirkulasi $\Gamma = r c_u$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip *free vortex* di antara *wicket gate* dan tepi masuk *runner*: $r c_u = \text{konstan}$. Prosedur: (1) periksa penampang *spiral casing* menyusut linear terhadap sudut azimuth $\theta$ agar kecepatan rata-rata tetap; (2) pastikan sudut *stay vane* selaras dengan aliran dari *casing*.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan air di sisi masuk *spiral casing* dibatasi $v \approx 6$–$8\ \text{m/s}$ pada $Q = 25\ \text{m}^3/\text{s}$, maka luas penampang awal sekitar $3{,}6\ \text{m}^2$ ($D \approx 2{,}1\ \text{m}$). Latihan: hitung pengurangan kecepatan tangensial saat radius berkurang dari $1{,}0\ \text{m}$ menjadi $0{,}85\ \text{m}$ pada kondisi *free vortex*. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan las pelat *spiral casing* dibahas pada desain bejana tekan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan kondisi batas kecepatan masuk bagi segitiga kecepatan *runner* di Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *stay vane* ikut mengatur debit — padahal fungsi kontrol debit murni dilakukan oleh *wicket gate*.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Euler dan segitiga kecepatan runner Francis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kerja spesifik yang diekstraksi *runner* dari perubahan momentum sudut aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung head Euler, komponen putaran *swirl*, dan sudut sudu optimal masuk–keluar.</p>
  <h4>Poin bahasan</h4><p>Segitiga kecepatan masuk (sisi tekanan tinggi, radius $r_1$) dan keluar (sisi *draft tube*, radius $r_2$); kondisi *best efficiency point* (BEP) dengan *zero exit swirl* ($c_{u2} = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Head Euler $H_E = \frac{u_1 c_{u1} - u_2 c_{u2}}{g}$; efisiensi hidraulik $\eta_h = \frac{H_E}{H_n}$; sudut sudu relatif $\beta_1, \beta_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada BEP ideal ($c_{u2} = 0$): $H_E = \frac{u_1 c_{u1}}{g}$. Prosedur: (1) tetapkan $u_1 = \omega r_1$; (2) hitung $c_{u1} = \eta_h g H_n / u_1$; (3) cari sudut masuk sudu $\beta_1$ dari $c_{m1}$ dan $c_{u1} - u_1$ agar aliran masuk *shockless*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H_n = 120\ \text{m}$, $\eta_h = 0{,}92$, $n = 375\ \text{rpm}$, dan $r_1 = 0{,}75\ \text{m}$: $u_1 = 29{,}45\ \text{m/s}$, sehingga dibutuhkan $c_{u1} = \frac{0{,}92 \times 9{,}81 \times 120}{29{,}45} = 36{,}78\ \text{m/s}$. Latihan: hitung nilai $c_{u1}$ jika radius masuk diperbesar menjadi $r_1 = 0{,}85\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Analisis aliran 3D dari *hub* ke *shroud* sepanjang tepi keluar disederhanakan menggunakan radius rata-rata pada bab ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan persamaan Euler umum Buku 73 secara khusus ke geometri radial–aksial Francis.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif $c_{u2}$ pada beban parsial di mana pusaran keluar (*swirl*) justru memicu *vortex rope*.</p>
  </details>
  <details>
  <summary><h3>C. Derajat reaksi dan perubahan bentuk runner terhadap head</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan evolusi visual profil meridional *runner* Francis dari *low-ns* (*high-head*) ke *high-ns* (*low-head*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kategori Francis cepat, sedang, dan lambat dari rasio diameter dan tinggi *blade*.</p>
  <h4>Poin bahasan</h4><p>Francis *low-ns* (aliran hampir radial, *runner* pipih berdiameter besar); Francis *medium-ns* (campuran radial–aksial); Francis *high-ns* (bilah lebar, aliran hampir aksial mendekati Kaplan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio diameter keluar terhadap masuk $D_2/D_1$; rasio tinggi bukaan *wicket gate* $B_0/D_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) hitung $n_s$ (Bab 2B); (2) perkirakan tren $D_2/D_1$ (meningkat dari $\approx 0{,}6$ pada *low-ns* menuju $\approx 1{,}0$ pada *high-ns*); (3) pahami implikasi terhadap kecepatan relatif dan risiko kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin Francis $H = 120\ \text{m}$ ($n_q = 51{,}7$) tergolong *medium-specific-speed* dengan $B_0/D_1 \approx 0{,}25$ dan efisiensi puncak di atas $93\%$ pada skala besar. Latihan: bandingkan kerentanan kavitasi Francis *high-ns* vs *low-ns*. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Geometri koordinat 3D permukaan *camber* sudu berada di luar cakupan buku ajar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spektrum *specific speed* Bab 2 dengan geometri nyata *runner* Francis.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan korelasi proporsi dimensi Francis *low-ns* pada perancangan Francis *high-ns*.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan gaya aksial hidraulik dan celah labirin (wear ring)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tekanan di belakang *crown* dan *band* *runner* serta cara mereduksi beban dorong aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi lubang penyeimbang (*balance holes*) dan dampak keausan *wear ring*.</p>
  <h4>Poin bahasan</h4><p>Distribusi tekanan pada ruang belakang *crown* dan ruang luar *band*; fungsi *labyrinth seals* membatasi debit bocor ($Q_{\text{bocor}}$); *balance holes* atau pipa penyeimbang ke *draft tube*.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya dorong aksial $F_a = \int p\,dA + \rho Q (v_{a1} - v_{a2})$; efisiensi volumetrik $\eta_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan: (1) ukur tekanan di belakang *crown* selama operasi; (2) pantau celah *wear ring* saat *overhaul* — celah yang melebar dua kali lipat menaikkan kebocoran signifikan dan mengganggu keseimbangan aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis $26\ \text{MW}$, pelebaran celah *wear ring* dari $1{,}0\ \text{mm}$ ke $2{,}5\ \text{mm}$ karena pasir dapat memangkas efisiensi volumetrik $1$–$2\%$ serta menaikkan beban *thrust bearing*. Latihan: hitung kehilangan daya per tahun pada rugi efisiensi $1{,}5\%$ dan $CF = 0{,}60$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tebal film oli *Kingsbury thrust bearing* berada di rumpun Elemen Mesin/Tribologi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan pemeliharaan keausan celah di Bab 17 dan erosi sedimen di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fungsi pipa penyeimbang tersumbat yang dapat menyebabkan *thrust bearing* terbakar akibat lonjakan gaya aksial.</p>
  </details>
  <details>
  <summary><h3>E. Kondisi off-design dan timbulnya swirl keluar runner</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa deviasi debit dari BEP menciptakan aliran berputar ke dalam *draft tube*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah *swirl* (*co-rotating* vs *counter-rotating*) pada beban parsial dan beban lebih.</p>
  <h4>Poin bahasan</h4><p>Pada beban parsial ($Q \lt Q_{\text{BEP}}$), sudut keluar $w_2$ menghasilkan $c_{u2} \gt 0$ searah putaran *runner* (*co-rotating swirl*); pada beban penuh ($Q \gt Q_{\text{BEP}}$), $c_{u2} \lt 0$ (*counter-rotating*).</p>
  <h4>Definisi &amp; notasi</h4><p>Angka *swirl* $S = \frac{\text{fluks momentum sudut}}{\text{fluks momentum aksial} \cdot R}$; kecepatan tangensial keluar $c_{u2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: hitung segitiga kecepatan keluar pada $Q = 0{,}6 Q_{\text{BEP}}$ dan $Q = 1{,}15 Q_{\text{BEP}}$ dengan $u_2$ tetap; tentukan tanda $c_{u2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban 60% ($Q = 15\ \text{m}^3/\text{s}$), komponen aksial $c_{m2}$ turun $40\%$ sementara $u_2$ tetap, memaksa aliran keluar berputar kuat searah rotor yang kelak membentuk *vortex rope* helikal. Latihan: gambar sketsa segitiga kecepatan keluar BEP, beban parsial, dan beban penuh. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Dinamika frekuensi *precessing vortex rope* dibahas khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar sebab fisik masalah *draft tube* di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira *swirl* di dalam *draft tube* hanya terjadi saat beban berlebih (*overload*).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perancangan Awal dan Operasi Turbin Francis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah prinsip aliran Francis menjadi prosedur *sizing* dimensi awal, pemilihan material, serta kesiapan operasi dan pembukaan katup masuk.</p>
  <details>
  <summary><h3>A. Estimasi dimensi utama: D1, D2, dan tinggi B0</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan langkah numerik estimasi awal ukuran fisik *runner* Francis untuk tata letak *powerhouse*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran awal *runner* dari head bersih, debit, dan kecepatan sinkron.</p>
  <h4>Poin bahasan</h4><p>Faktor kecepatan tepi masuk $k_{u1}$; rasio dimensi $D_2/D_1$ dan $B_0/D_1$ sebagai fungsi $n_q$; pemeriksaan kecepatan meridional $c_{m2}$ di mulut *draft tube*.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_{u1} = \frac{u_1}{\sqrt{2gH_n}}$ (tipikal $0{,}60$–$0{,}85$); $B_0$ tinggi *wicket gate* ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *sizing*: (1) hitung $n_q$; (2) pilih $k_{u1}$ sesuai $n_q$; (3) hitung $D_1 = \frac{60 k_{u1} \sqrt{2gH_n}}{\pi n}$; (4) tentukan $D_2$ dari batas $c_{m2} \approx 6$–$9\ \text{m/s}$; (5) periksa kelayakan *setting* kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H_n = 120\ \text{m}$, $Q = 25\ \text{m}^3/\text{s}$, $n = 375\ \text{rpm}$, dengan $k_{u1} = 0{,}62$: $u_1 = 30{,}08\ \text{m/s}$ dan $D_1 = 1{,}53\ \text{m}$. Latihan: hitung kecepatan aksial rata-rata $c_{m2}$ jika dipilih $D_2 = 1{,}30\ \text{m}$ (abaikan luasan *hub*). (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Dimensi awal wajib diverifikasi oleh pabrikan menggunakan CFD 3D dan model uji IEC 60193.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 2 dan Bab 7B menjadi ukuran geometri awal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas *hub* saat menghitung kecepatan keluar $c_{m2}$ pada Francis *high-ns*.</p>
  </details>
  <details>
  <summary><h3>B. Main inlet valve (MIV): butterfly valve vs spherical valve</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jenis katup isolasi utama di depan *spiral casing* sesuai tingkat head dan kebocoran yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis MIV dan prosedur *bypass* penyamaan tekanan sebelum membuka katup.</p>
  <h4>Poin bahasan</h4><p>Katup kupu-kupu (*butterfly valve*) untuk *low–medium head* ($\lt 200$–$250\ \text{m}$) dengan biaya rendah namun memiliki hambatan cakram di tengah aliran; katup bola (*spherical valve*) untuk *high head* ($\gt 200\ \text{m}$) dengan jalur aliran penuh bebas hambatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan desain statis dan dinamis pipa pesat; rugi tekan katup $\Delta H_{\text{MIV}}$; katup *bypass* penyama tekanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur operasi aman: (1) dilarang membuka MIV saat perbedaan tekanan melampaui batas desain; (2) buka *bypass* terlebih dahulu untuk mengisi *spiral casing* hingga tekanan seimbang; (3) buka MIV penuh; (4) tutup *bypass*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA $H = 400\ \text{m}$, *spherical valve* menyegel tanpa kebocoran berarti saat unit istirahat dan tidak menyebabkan turbulensi masuk ke *spiral casing*. Latihan: hitung perbedaan rugi tekan bila *butterfly valve* ($K_L = 0{,}25$) dibandingkan *spherical valve* ($K_L = 0{,}04$) pada $v = 7\ \text{m/s}$. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Analisis beban gempa dan aktuator penutup pemberat (*counterweight*) dibahas ringkas pada kontrol transien.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pipa pesat Bab 1B dengan sistem keamanan *governor* di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuka *main inlet valve* secara kering tanpa pengisian *bypass*, memicu *water hammer* dan kerusakan *seal*.</p>
  </details>
  <details>
  <summary><h3>C. Shear pin dan sistem proteksi wicket gate</h3></summary>
  <p><strong>Catatan:</strong> Melindungi cincin pengatur (*operating ring*) dan tuas *wicket gate* saat ada kayu atau batu terjepit di antara dua sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme kerja *shear pin* atau *friction clutch* dan pemulihannya.</p>
  <h4>Poin bahasan</h4><p>Mengapa *wicket gate* yang macet tidak boleh dipaksa servo hidrolik; fungsi *shear pin* putus pada torsi batas; alarm *gate mis-alignment*; konsekuensi getaran bila satu sudu lepas bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi putus batas pin geser; tegangan geser $\tau = F/A_{\text{pin}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gangguan: (1) saat sensor melaporkan *shear pin* putus, segera kurangi beban dan lakukan *shutdown* terkontrol; (2) dilarang mengganti pin dengan baut baja biasa yang kekuatan gesernya tidak sesuai desain; (3) bersihkan benda asing sebelum penggantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu *wicket gate* yang putus pinnya dapat berayun bebas mengikuti aliran dan menghantam sudu tetangga atau mengubah profil sirkulasi masuk *runner*. Latihan: jelaskan keunggulan *friction coupling* yang dapat disetel ulang dibandingkan *shear pin* sekali pakai. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Material dan dimensi rinci *shear pin* mengikuti gambar kerja pabrikan spesifik.</p>
  <h4>Keterkaitan</h4><p>Bagian penting keandalan operasi Francis pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengganti *shear pin* asli yang putus berulang kali dengan baja berkekuatan lebih tinggi hingga justru mematahkan batang poros *wicket gate*.</p>
  </details>
  <details>
  <summary><h3>D. Peningkatan performa dan retrofit runner Francis lama</h3></summary>
  <p><strong>Catatan:</strong> Membahas cara menaikkan daya, efisiensi, dan batas kavitasi PLTA tua dengan mengganti *runner* menggunakan desain CFD modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kelayakan penggantian *runner* tanpa membongkar *spiral casing* dan *draft tube* beton.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan geometri *concrete embedment* eksisting; peningkatan efisiensi $1{,}5$–$3\%$ dan pelebaran rentang bebas *rough zone*; pembaruan *wear ring* baja tahan karat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan daya $\Delta P$; rasio manfaat–biaya penggantian *runner* terhadap usia sisa sipil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi retrofit: (1) lakukan pemindaian laser 3D (*laser scanning*) *spiral casing* dan *draft tube* lama; (2) lakukan uji dasar (*baseline test*) sesuai IEC 60041; (3) evaluasi kenaikan AEP selama 25 tahun umur tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA Francis $30\ \text{MW}$ berusia 35 tahun dengan $\eta = 89\%$, penggantian *runner* modern dapat menaikkan $\eta$ menjadi $92\%$ ($+0{,}9\ \text{MW}$ daya tambahan pada debit sama). Latihan: hitung tambahan energi listrik per tahun pada $CF = 0{,}55$. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Perbaikan retak beton *powerhouse* berada di domain Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju metodologi seleksi & retrofit penuh di Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Memasang *runner* berkapasitas debit lebih besar tanpa memeriksa kapasitas *draft tube* dan kekuatan poros generator eksisting.</p>
  </details>
  <details>
  <summary><h3>E. Operasi mode kondensor sinkron (synchronous condenser)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana turbin Francis dapat diputar di udara terkompresi untuk menstabilkan daya reaktif jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami kebutuhan injeksi udara tekan (*blow-down*) dan pendinginan *wear ring*.</p>
  <h4>Poin bahasan</h4><p>Pengosongan air dari ruang *runner* menggunakan udara bertekanan di bawah *crown*; penurunan rugi daya *windage* dibanding berputar dalam air; kebutuhan aliran air pendingin tipis ke celah *wear ring*.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan udara *blow-down* ($p_b \ge \rho g h_{\text{tailrace}}$); laju alir air pendingin celah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tutup *wicket gate* rapat; (2) injeksikan udara tekan hingga level air turun di bawah tepi bawah *runner*; (3) pastikan air pendingin *labyrinth seal* tetap mengalir agar tidak terjadi *galling* logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada elevasi *tailrace* $5\ \text{m}$ di atas *runner*, dibutuhkan tekanan udara minimum sekitar $0{,}5\ \text{bar gauge}$ (umumnya dirancang $1$–$2\ \text{bar}$) untuk menekan permukaan air keluar dari ruang *runner*. Latihan: hitung risiko kenaikan temperatur *wear ring* bila pendingin terhenti selama operasi kondensor sinkron. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Aspek kontrol eksitasi AVR untuk penyediaan MVAR dibahas di bidang Kelistrikan (04).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan sistem bantu mekanis PLTA di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menutup *main inlet valve* dan mematikan air pendingin *seal* saat beroperasi sebagai kondensor sinkron.</p>
  </details>
  <details>
  <summary><h3>F. Arah desain sudu splitter dan pelapisan tahan kavitasi–erosi</h3></summary>
  <p><strong>Catatan:</strong> Mengenal fitur modern *runner* Francis untuk operasi fleksibel dan sungai berpasir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keuntungan penggunaan *splitter blades* pada Francis *high-head*.</p>
  <h4>Poin bahasan</h4><p>Geometri *splitter blades* (bilah pendek tambahan di sisi masuk untuk mengurangi beban sudu dan pulsasi tekanan); penggunaan baja `13Cr4Ni` (*CA6NM*) dan pelapisan *HVOF*.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban tekanan spesifik per sudu; ketahanan fatik korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur spesifikasi: minta verifikasi *fatigue assessment* dan uji fluktuasi tekanan IEC 60193 bila unit dipersyaratkan beroperasi pada beban fleksibel (*cycling*).</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan *splitter blades* memungkinkan turbin Francis beroperasi lebih tenang di beban parsial tanpa mengurangi ruang lintas keluar di dekat *draft tube*. Latihan: sebutkan dua tantangan manufaktur saat melapisi *HVOF* pada bagian sempit dalam *runner* Francis berdiameter kecil. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Pengujian laboratorium metalurgi korosi-fatik berada pada rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menutup bab Francis sebelum masuk ke turbin aliran aksial Kaplan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memesan *runner* Francis baja karbon biasa untuk sungai tropis yang bersifat sedikit asam atau berpasir tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Turbin Kaplan dan Propeler: Aliran Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas turbin berkecepatan spesifik tinggi yang bekerja pada head rendah dan debit sangat besar dengan mekanisme sudu aksial.</p>
  <details>
  <summary><h3>A. Perbedaan propeler (fixed-blade) dan Kaplan (double-regulated)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fleksibilitas regulasi antara turbin aksial sudu tetap dan sudu yang dapat diubah sudutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara propeler berbiaya rendah dan Kaplan *double-regulated* sesuai variasi debit.</p>
  <h4>Poin bahasan</h4><p>Turbin propeler (hanya *wicket gate* yang bergerak) cocok untuk debit dan head sangat stabil; turbin Kaplan (*wicket gate* + *runner blade* bergerak serempak) menghasilkan efisiensi tinggi di rentang debit lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pitch sudu $\beta$; jumlah sudu $z_b$ (umumnya $3$–$6$); rasio diameter *hub–tip* $d_h/D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pilih: jika debit sungai relatif tetap sepanjang tahun atau terpasang beberapa unit propeler (*step-wise operation*), propeler hemat biaya; jika debit berubah tajam dan hanya ada 1–2 unit, Kaplan wajib dipertimbangkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah turbin propeler pada $50\%$ beban mengalami penurunan efisiensi hingga $15$–$20\%$, sedangkan Kaplan tetap menjaga efisiensi di sekitar $88$–$90\%$ dengan memutar sudut pitch $\beta$ menutup. Latihan: sebutkan 2 aplikasi yang tepat untuk propeler sudu tetap. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain *servo* hidrolik di dalam *hub* dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan *cam curve* Bab 3F ke mekanisme fisik aliran aksial.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu turbin propeler besar pada sungai musiman tanpa bendungan pengatur debit.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga kecepatan aliran aksial dari hub hingga tip</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis variasi kecepatan keliling $u(r)$ yang memaksa sudu Kaplan dipuntir (*blade twist*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sudut sudu $\beta$ di dekat *hub* jauh lebih curam dibanding di dekat *tip*.</p>
  <h4>Poin bahasan</h4><p>Aliran mendekati aksial penuh ($c_{m1} \approx c_{m2} \approx \text{konstan}$); hukum *free vortex* radial $r c_{u1} = \text{konstan}$; peningkatan tajam kecepatan keliling $u = \omega r$ menuju *tip*.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan keliling $u_{\text{tip}}/u_{\text{hub}} = D / d_h$; sudut sudu lokal $\beta(r)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis radial: bagi bentang sudu menjadi 3–5 stasiun (*hub*, *mid-span*, *tip*); hitung $u(r) = \omega r$ dan $c_{u1}(r) = \eta_h g H_n / u(r)$ di tiap stasiun untuk mendapatkan distribusi sudut puntir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Kaplan $D = 4{,}0\ \text{m}$, $d_h = 1{,}6\ \text{m}$ ($d_h/D = 0{,}40$), dan $n = 150\ \text{rpm}$: kecepatan keliling $u_{\text{hub}} = 12{,}57\ \text{m/s}$ sedangkan $u_{\text{tip}} = 31{,}42\ \text{m/s}$ (2,5 kali lebih besar!). Latihan: hitung perbandingan $c_{u1,\text{hub}}$ vs $c_{u1,\text{tip}}$ pada $H_n = 18\ \text{m}$ dan $\eta_h = 0{,}93$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Teori profil *hydrofoil* NACA untuk gaya angkat–seret dua dimensi disederhanakan pada level konsep.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa *tip* sudu Kaplan jauh lebih rawan kavitasi dibanding *hub* (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut aliran relatif seragam sepanjang jari-jari sudu aksial seperti analisis satu titik.</p>
  </details>
  <details>
  <summary><h3>C. Varian tata letak low-head: Vertical Kaplan, Bulb, dan S-Type</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi jalur aliran dan dimensi galian sipil tiga konfigurasi turbin aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih varian layout Kaplan yang paling cocok untuk proyek *run-of-river* head rendah.</p>
  <h4>Poin bahasan</h4><p>Vertical Kaplan (dengan *spiral casing* beton dan *elbow draft tube*); Bulb turbine (poros horizontal dalam kapsul terendam, rugi belokan minimal); S-type/Pit turbine (generator di luar saluran air untuk daya kecil–menengah).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang head efektif Bulb ($2$–$20\ \text{m}$); rugi belokan saluran masuk/keluar; kemudahan akses generator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pilih: untuk $H \lt 12\ \text{m}$ dan debit besar, *Bulb* mengurangi rugi hidraulik $1$–$2\%$ serta meminimalkan penggalian dalam; untuk $H = 15$–$50\ \text{m}$, *Vertical Kaplan* unggul karena akses perawatan mudah dan struktur standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H = 8\ \text{m}$, penghematan rugi belokan sebesar $0{,}2\ \text{m}$ di turbin Bulb langsung meningkatkan daya keluaran sebesar $2{,}5\%$. Latihan: bandingkan kemudahan bongkar-pasang generator pada Bulb vs S-type. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Detail desain struktur kedap air kapsul Bulb tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pilihan layout *low-head* dari peta pemilihan Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin Vertical Kaplan untuk proyek *weir* $3\ \text{m}$ yang membutuhkan biaya penggalian sipil tidak proporsional.</p>
  </details>
  <details>
  <summary><h3>D. Rugi celah ujung sudu (tip clearance loss) dan kavitasi celah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kebocoran fluida bertekanan dari sisi tekan ke sisi isap melalui celah antara *tip* sudu dan *discharge ring*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pengaruh *tip clearance* dan keausan *discharge ring* terhadap efisiensi dan kavitasi.</p>
  <h4>Poin bahasan</h4><p>Aliran bocor *tip vortex*; toleransi celah ujung ($0{,}1$–$0{,}15\%$ dari diameter $D$); bentuk sferis *discharge ring* agar celah tetap konstan ketika sudu berputar mengubah sudut pitch.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah ujung $s_t$ ($\text{mm}$); rasio celah relatif $s_t / D$; pusaran *tip vortex cavitation*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kontrol: ukur celah pada 4–8 posisi jam setiap *outage* besar; pastikan bentuk sferis *discharge ring* tidak tergerus kavitasi atau ovalisasi beton di belakangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Kaplan $D = 4{,}0\ \text{m}$, celah nominal $s_t = 4{,}0\ \text{mm}$ ($0{,}1\% D$). Bila korosi/erosi memperlebar celah ke $10\ \text{mm}$, efisiensi dapat merosot sekitar $1$–$2\%$ dan kebisingan *tip cavitation* meningkat tajam. Latihan: hitung nilai $s_t$ nominal untuk turbin $D = 2{,}5\ \text{m}$. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi metalurgi las *overlay* pada *discharge ring* tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan pemeriksaan kavitasi IEC 60609-1 pada Bab 12 dan perawatan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membuat *discharge ring* berbentuk silinder lurus murni sehingga celah membesar drastis saat sudu pitch terbuka penuh.</p>
  </details>
  <details>
  <summary><h3>E. Batas beban penuh dan kavitasi puncak sudu Kaplan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan sudut buka maksimum akibat pemisahan aliran dan kavitasi permukaan isap (*suction side*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas daya maksimum Kaplan secara aman pada variasi muka air *tailrace*.</p>
  <h4>Poin bahasan</h4><p>Hubungan sudut $\beta$ tinggi dengan penurunan tekanan lokal ($C_p$ minimum) di sisi punggung sudu; fenomena *sheet cavitation* dan *traveling bubble cavitation*.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien tekanan lokal $C_p = \frac{p - p_\infty}{\frac{1}{2}\rho w^2}$; angka Thoma $\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa peta kavitasi pada *hill chart* untuk kombinasi $H_{\max}$ dan muka air *tailrace* terendah; kurangi bukaan sudut $\beta_{\max}$ jika melampaui ambang *incipient cavitation* yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus $H = 18\ \text{m}$, $Q = 90\ \text{m}^3/\text{s}$, $\sigma_c = 0{,}48$, batas *submergence* menghasilkan $H_{s,\max} = 10{,}35 - 0{,}24 - 0{,}48(18) = 1{,}47\ \text{m}$ (turbin masih dapat sedikit di atas *tailrace* pada kasus ini, namun sering dipasang terendam untuk margin keamanan). Latihan: hitung ulang $H_{s,\max}$ bila $\sigma_c$ naik menjadi $0{,}65$ akibat *overload*. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Standar jaminan erosi *pitting* kavitasi diringkas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari geometri Bab 9 menuju perhitungan *setting* kavitasi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung *submergence* Kaplan hanya pada nilai $\sigma$ di titik BEP alih-alih titik debit maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanisme Hub, Pengaturan Sudut Sudu, dan Operasi Kaplan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi internal *hub* Kaplan, risiko pencemaran minyak ke sungai, dan praktik *runner oil-free* modern.</p>
  <details>
  <summary><h3>A. Konstruksi hub Kaplan, trunnion, dan servo hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme aktuasi putaran sudu *runner* di bawah gaya sentrifugal dan hidraulik tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan komponen mekanis utama penggerak sudut pitch sudu Kaplan.</p>
  <h4>Poin bahasan</h4><p>Silinder *servomotor* di dalam *hub* atau di poros atas; *crosshead*, *links*, dan poros *trunnion* setiap sudu; *oil supply head* di ujung atas poros generator untuk mengalirkan oli bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan hidrolik kerja ($40$–$100\ \text{bar}$); torsi hidraulik pengubah sudut pitch; jumlah siklus gerak tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: pantau respon *feedback rod* posisi sudu terhadap sinyal *governor* serta periksa keausan *bushing trunnion* saat *overhaul*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Kaplan $14\ \text{MW}$ dengan 5 sudu, perubahan sudut pitch $1^\circ$ saat beban penuh harus melawan torsi hidraulik dan gesekan *bushing* sebesar puluhan ribu $\text{N}\cdot\text{m}$. Latihan: sebutkan perbedaan penempatan *servomotor* di dalam *hub* vs di antara poros turbin–generator. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan baut *trunnion* dan fatik *crosshead* dibahas pada desain elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arsitektur Kaplan Bab 9 dan kontrol *cam curve* Bab 3F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan *deadband* mekanis pada *linkage hub* yang membuat sudut sudu aktual melenceng $1$–$2^\circ$ dari perintah *governor*.</p>
  </details>
  <details>
  <summary><h3>B. Segel sudu (blade seals) dan risiko kebocoran oli ke sungai</h3></summary>
  <p><strong>Catatan:</strong> Membahas tantangan penyegelan dinamis pada pangkal sudu Kaplan yang terendam air sungai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang pemantauan kebocoran oli dan strategi *pressurized water* / *oil-free hub*.</p>
  <h4>Poin bahasan</h4><p>Jenis segel (*lip seal*, *V-ring*); perbedaan tekanan di dalam *hub* terhadap air luar; konsekuensi lingkungan bila segel gagal dan oli hidrolik masuk ke sungai.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan statis dalam *hub* ($p_{\text{hub}}$); tekanan air luar ($p_{\text{air}}$); laju kehilangan oli harian ($\text{liter/hari}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur proteksi lingkungan: pasang sensor level dan tekanan oli *hub* dengan alarm kebocoran dini; pada proyek sensitif ekologi, spesifikasi *water-filled hub* atau pelumas *biodegradable*.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjaga $p_{\text{hub}}$ hanya sedikit lebih tinggi dari $p_{\text{air}}$ meminimalkan masuknya air ke *hub* tanpa memaksa segel menahan tekanan berlebih yang mempercepat kebocoran oli ke luar. Latihan: sebutkan dua keuntungan utama *oil-free/water-filled hub*. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Regulasi baku mutu limbah air spesifik yurisdiksi daerah berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan keberlanjutan lingkungan PLTA pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tekanan oli *hub* jauh di atas tekanan *tailrace* maksimum sehingga memicu kebocoran melalui *lip seal*.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi diameter runner (D) dan kecepatan putar Kaplan</h3></summary>
  <p><strong>Catatan:</strong> Memberi prosedur *sizing* awal untuk menetapkan diameter luar dan tinggi *draft tube* turbin Kaplan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran awal turbin Kaplan dari head bersih, debit, dan $n_q$.</p>
  <h4>Poin bahasan</h4><p>Faktor kecepatan ujung $k_{u,\text{tip}}$ ($1{,}8$–$2{,}6$); rasio $d_h/D$ ($0{,}35$–$0{,}55$ bergantung head); luas aliran efektif $A = \frac{\pi}{4}(D^2 - d_h^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_{u,\text{tip}} = \frac{\omega D / 2}{\sqrt{2gH_n}}$; kecepatan meridional $c_m = \frac{Q}{A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $n_q$; (2) pilih $d_h/D$ (lebih besar untuk head lebih tinggi agar ruang *hub* kuat); (3) hitung $D$ dari target $c_m \approx 5$–$8\ \text{m/s}$; (4) pilih $n$ sinkron terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H = 18\ \text{m}$, $Q = 90\ \text{m}^3/\text{s}$, $n = 150\ \text{rpm}$, dengan $D = 4{,}0\ \text{m}$ dan $d_h = 1{,}6\ \text{m}$: diperoleh $A = 10{,}56\ \text{m}^2$, $c_m = 8{,}53\ \text{m/s}$, dan $u_{\text{tip}} = 31{,}42\ \text{m/s}$ ($k_{u,\text{tip}} = 1{,}67$). Latihan: hitung ulang $c_m$ jika diameter dinaikkan ke $4{,}3\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Parameter akhir harus dikonfirmasi melalui *hill chart* model pabrikan sesuai IEC 60193.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan prosedur *sizing* Pelton (Bab 6A) dan Francis (Bab 8A).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas *hub* saat menghitung kecepatan aksial pada turbin Kaplan berhead menengah ($d_h/D \gt 0{,}5$).</p>
  </details>
  <details>
  <summary><h3>D. Uji dan kalibrasi ulang cam curve di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah *index test* untuk memperbarui kurva koordinasi $\alpha$–$\beta$ agar tetap di puncak efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan uji *index* lapangan tanpa pengukuran debit absolut berbiaya mahal.</p>
  <h4>Poin bahasan</h4><p>Prinsip pengukuran perbedaan tekanan *Winter-Kennedy* pada *spiral casing* sebagai indeks debit relatif; penyusunan tabel 2D $\eta_{\text{rel}}(\alpha, \beta)$ untuk mencari selubung maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks debit relatif $Q = K \sqrt{\Delta p_{\text{WK}}}$; efisiensi relatif $\eta_{\text{rel}} \propto P / (\sqrt{\Delta p_{\text{WK}}} \cdot H)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kunci $\beta$ pada sudut tertentu dan variasikan $\alpha$ dalam 5–7 titik; (2) ulangi untuk minimal 4–5 nilai $\beta$; (3) tarik kurva singgung puncak; (4) simpan ke *governor* digital.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena Winter-Kennedy tidak memerlukan pemasangan *current meter* berbiaya besar, optimasi *cam* dapat dilakukan saat *commissioning* atau pasca-*overhaul* dalam 1–2 hari. Latihan: sebutkan syarat agar pengukuran $\Delta p_{\text{WK}}$ tetap konsisten antar-pengujian. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran debit absolut kelas C sesuai IEC 60041 dan IEC 62006 dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori *cam curve* Bab 3F ke prosedur lapangan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *index test* Winter-Kennedy dapat membuktikan efisiensi absolut garansi tanpa kalibrasi debit primer.</p>
  </details>
  <details>
  <summary><h3>E. Operasi pada kondisi head sangat rendah dan banjir</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tantangan menjaga sinkronisasi dan output ketika kenaikan *tailrace* memangkas head bersih drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas head operasi minimum (*minimum operating head*) turbin Kaplan.</p>
  <h4>Poin bahasan</h4><p>Kenaikan debit dan penurunan efisiensi saat head bersih merosot akibat banjir; potensi keterbatasan *governor* menjaga putaran tanpa *overload* generator; risiko *reverse flow* atau tersumbat sampah.</p>
  <h4>Definisi &amp; notasi</h4><p>Head minimum operasi $H_{\min}$; rasio $H_{\min}/H_{\text{nom}}$ (biasanya $0{,}55$–$0{,}70$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur banjir: pantau selisih elevasi *headrace* dan *tailrace*; batasi bukaan *wicket gate* bila torsi hidrolik tidak lagi mencukupi untuk beban sinkron; prioritaskan pembersihan *trash rack*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA *low-head* $H_{\text{nom}} = 10\ \text{m}$, kenaikan banjir *tailrace* sebesar $4\ \text{m}$ memotong head bersih menjadi $6\ \text{m}$ ($60\%$) sehingga daya maksimum merosot tajam meskipun debit penuh tersedia. Latihan: jelaskan mengapa turbin *Bulb* biasanya bekerja lebih baik daripada Francis saat fluktuasi head banjir. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Operasi pintu pelimpah (*spillway*) berada pada kewenangan operasi bendungan sipil.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan *setting* dan batas banjir pada Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit beroperasi di bawah $H_{\min}$ desain dengan getaran ekstrem dan arus eksitasi generator tak stabil.</p>
  </details>
  <details>
  <summary><h3>F. Pengendalian sampah terapung, debris, dan trash rack</h3></summary>
  <p><strong>Catatan:</strong> Membahas kerugian head dan risiko mekanis akibat sampah sungai yang menumpuk pada kisi saringan *low-head*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memantau rugi tekan *trash rack* dan menjadwalkan pembersihan otomatis.</p>
  <h4>Poin bahasan</h4><p>Desain jarak antar-batang (*bar spacing*) yang menyeimbangkan proteksi *runner* dan rugi tekan; pengaruh *trash rack* tersumbat pada asimetri aliran masuk Kaplan/Bulb.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan elevasi melintasi saringan $\Delta H_{\text{rack}}$; batas pembersihan ($0{,}1$–$0{,}3\ \text{m}$ pada *low-head*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: pasang sensor ultrasonik perbedaan level di hulu dan hilir *trash rack*; aktifkan *automatic trash rack cleaner* saat $\Delta H_{\text{rack}}$ melampaui ambang batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA *low-head* $H = 6\ \text{m}$, tumpukan sampah yang menyebabkan $\Delta H_{\text{rack}} = 0{,}6\ \text{m}$ langsung menghilangkan $10\%$ total energi terbangkit! Latihan: hitung kerugian daya pada unit $5\ \text{MW}$ untuk kasus tersebut. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Desain struktur baja *trash rack* terhadap tekanan diferensial total (100% tersumbat) berada di disiplin Sipil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rugi minor *intake* Bab 1B dengan operasi keandalan *low-head*.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rugi $0{,}3\ \text{m}$ di *trash rack* sepele pada PLTA berhead sangat rendah ($4$–$6\ \text{m}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Draft Tube dan Pemulihan Energi Kinetik Keluar Runner</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi draft tube pada turbin reaksi untuk memulihkan energi kinetik keluaran runner menjadi head tekanan serta menaikkan efisiensi dan batas kavitasi instalasi.</p>
  <details>
  <summary><h3>A. Fungsi ganda draft tube pada turbin reaksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran draft tube dalam menurunkan tekanan keluar runner sekaligus memulihkan energi kinetik buangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua keuntungan utama pemasangan draft tube pada turbin Francis dan Kaplan dibandingkan pelepasan langsung ke atmosfer.</p>
  <h4>Poin bahasan</h4><p>Konsep pemulihan head kecepatan $v_2^2/(2g)$ menjadi tekanan statis; kompensasi ketinggian elevasi pemasangan $H_s$ di atas muka air *tailrace*; ketiadaan draft tube tekan pada turbin Pelton.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan keluar runner $v_2$ ($\text{m/s}$); kecepatan keluar draft tube $v_3$ ($\text{m/s}$); ketinggian elevasi pemasangan $H_s = z_2 - z_3$ ($\text{m}$); tekanan keluar runner $p_2$ ($\text{Pa}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Bernoulli dari stasiun 2 (keluar runner) ke stasiun 3 (muka air *tailrace*): $\frac{p_2}{\rho g} = \frac{p_{\text{atm}}}{\rho g} - H_s - \frac{v_2^2 - v_3^2}{2g} + h_{L,\text{dt}}$. Prosedur: (1) tetapkan $z_3$ pada muka air *tailrace* minimum; (2) hitung suku pemulihan kinetik; (3) periksa $p_2$ terhadap tekanan uap $p_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika runner melepas air pada $v_2 = 6{,}0\ \text{m/s}$ dan keluaran draft tube melambat menjadi $v_3 = 1{,}5\ \text{m/s}$, head kecepatan ideal yang dipulihkan adalah $(6{,}0^2 - 1{,}5^2)/(2 \times 9{,}81) = 1{,}72\ \text{m}$. Latihan: hitung penurunan tekanan $p_2/(\rho g)$ akibat pemulihan kinetik bila rugi $h_{L,\text{dt}} = 0{,}34\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Analisis CFD pusaran tiga dimensi pada beban sangat rendah dibahas ringkas di Bab 14 dan tidak dimodelkan secara numerik penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk perhitungan batas kavitasi dan koefisien Thoma pada Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Memasang draft tube terlampau tinggi sehingga tekanan $p_2$ jatuh di bawah tekanan uap dan memicu kavitasi parah.</p>
  </details>
  <details>
  <summary><h3>B. Efisiensi difusor dan pemulihan tekanan statis</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kinerja aktual draft tube menggunakan efisiensi hidraulik difusor dan koefisien pemulihan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pemulihan head aktual dan rugi energi dalam saluran divergen draft tube.</p>
  <h4>Poin bahasan</h4><p>Definisi efisiensi draft tube $\eta_{\text{dt}}$; koefisien pemulihan tekanan $C_p$; pengaruh sudut divergensi kerucut (*cone angle*) terhadap pemisahan lapisan batas (*boundary layer separation*).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi draft tube $\eta_{\text{dt}} = \frac{h_{\text{pulih,aktual}}}{(v_2^2 - v_3^2)/(2g)}$; sudut divergensi setengah $\theta$ ($^\circ$); luas penampang masuk $A_2$ dan keluar $A_3$ ($\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$h_{\text{pulih,aktual}} = \eta_{\text{dt}} \frac{v_2^2 - v_3^2}{2g}$ dan $h_{L,\text{dt}} = (1 - \eta_{\text{dt}})\frac{v_2^2 - v_3^2}{2g}$. Prosedur: (1) pastikan sudut divergensi penuh tidak melampaui $8^\circ$–$10^\circ$ pada kerucut lurus; (2) tentukan $\eta_{\text{dt}}$ tipikal ($0{,}75$–$0{,}85$); (3) evaluasi rugi terhadap head bersih total $H_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $v_2 = 6{,}0\ \text{m/s}$, $v_3 = 1{,}5\ \text{m/s}$, dan $\eta_{\text{dt}} = 0{,}80$, pemulihan head aktual adalah $0{,}80 \times 1{,}72 = 1{,}38\ \text{m}$ dengan rugi $0{,}34\ \text{m}$. Pada turbin Kaplan $H_n = 15\ \text{m}$, pemulihan ini mewakili $9{,}2\%$ head bersih. Latihan: hitung efisiensi draft tube minimum agar rugi keluar tidak melampaui $0{,}25\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bentuk saluran melengkung menggunakan algoritma genetika atau *adjoint CFD*.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kecepatan absolut keluar runner $c_2$ dari segitiga kecepatan Francis (Bab 7) dan Kaplan (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memperlebar sudut kerucut terlalu agresif demi menghemat galian sipil, sehingga terjadi separasi aliran dan kehilangan pemulihan tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Geometri draft tube: kerucut lurus, moody, dan siku (elbow)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan konfigurasi geometri draft tube berdasarkan kebutuhan penggalian sipil dan rentang head instalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis geometri draft tube yang paling sesuai untuk PLTMH hingga PLTA kapasitas besar.</p>
  <h4>Poin bahasan</h4><p>Draft tube kerucut lurus (*straight conical*) untuk unit kecil; *Moody spreading draft tube*; draft tube siku (*elbow type*) dengan *pier* pembagi untuk unit besar berporos vertikal; syarat submergensi bibir keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio luas $A_3/A_2$; tinggi vertikal kerucut $h_c$ ($\text{m}$); panjang difusor horizontal $L_d$ ($\text{m}$); kedalaman submergensi ujung keluar $h_{\text{sub}}$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa batas galian batuan dan muka air banjir; (2) untuk $D_2 < 1{,}5\ \text{m}$ pertimbangkan kerucut lurus; (3) untuk unit besar vertikal pilih tipe *elbow* guna menekan kedalaman galian; (4) verifikasi kecepatan keluar $v_3 \approx 1{,}5$–$2{,}5\ \text{m/s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTA Kaplan berdiameter runner $D_2 = 5{,}0\ \text{m}$, draft tube kerucut lurus setinggi $4D_2$ memerlukan galian $20\ \text{m}$ di bawah runner, sedangkan tipe *elbow* membelokkan aliran secara horizontal sehingga memangkas kedalaman galian secara signifikan. Latihan: bandingkan estimasi luas penampang keluar $A_3$ jika $v_3$ dibatasi pada $2{,}0\ \text{m/s}$ untuk $Q = 90\ \text{m}^3/\text{s}$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tulangan beton dan tekanan tanah luar struktur sipil berada di luar cakupan Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tata letak gedung pembangkit (*powerhouse*) dengan perhitungan elevasi pemasangan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan *pier* pemandu pada draft tube *elbow* lebar sehingga aliran keluar tidak merata dan berputar balik.</p>
  </details>
  <details>
  <summary><h3>D. Pusaran tali vorteks (vortex rope) pada operasi luar-desain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena pusaran heliks di dalam draft tube saat turbin Francis bekerja jauh dari titik efisiensi terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala *vortex rope*, frekuensi getaran rendahnya, dan dampaknya terhadap stabilitas daya.</p>
  <h4>Poin bahasan</h4><p>Komponen kecepatan tangensial sisa ($c_{u2} 
eq 0$) pada beban parsial dan beban lebih; *precessing vortex rope* (PVR); frekuensi Rheingans ($0{,}2$–$0{,}4$ kali frekuensi putaran); injeksi udara (*air admission*).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi putaran $f_n = n/60$ ($\text{Hz}$); frekuensi vorteks $f_v \approx (0{,}2\text{–}0{,}4) f_n$ ($\text{Hz}$); amplitudo fluktuasi tekanan $\Delta p/(\rho g H)$ ($\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi awal: (1) identifikasi rentang beban dengan $c_{u2}$ terbesar; (2) ukur spektrum tekanan draft tube pada $0{,}2$–$0{,}4 f_n$; (3) evaluasi penambahan sirip stabilisasi (*fins*) atau injeksi udara terukur melalui poros tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis dengan $n = 375\ \text{rpm}$ ($f_n = 6{,}25\ \text{Hz}$), frekuensi *vortex rope* diperkirakan berada pada rentang $1{,}25$–$2{,}50\ \text{Hz}$. Jika frekuensi alami sistem pipa pesat–jaringan berada di dekat angka tersebut, terjadi resonansi daya. Latihan: hitung rentang frekuensi *vortex rope* untuk unit $n = 500\ \text{rpm}$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Model matematis kestabilan linear pusaran dan dinamika dua fasa gelembung udara tingkat lanjut diserahkan pada literatur khusus.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke peta operasi luar-desain pada Bab 14 dan diagnosis getaran mesin pada Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dengung frekuensi rendah *vortex rope* dengan kavitasi frekuensi tinggi atau ketidakseimbangan mekanis poros.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi erosi, korosi, dan proteksi baja pelapis draft tube</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan degradasi mekanis dan kimia pada dinding pelapis (*liner*) baja draft tube selama operasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan area kritis pemeriksaan visual dan metode proteksi dasar untuk memperpanjang umur draft tube.</p>
  <h4>Poin bahasan</h4><p>Ketebalan *steel liner* pada kerucut atas berkecepatan tinggi; erosi pasir kuarsa dan kavitasi sekunder; retak las akibat fluktuasi tekanan siklik; *manhole* inspeksi dan drainase *tailrace*.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju erosi material ($\text{mm/tahun}$); ketebalan pelat sisa $t_{\text{sisa}}$ ($\text{mm}$); interval inspeksi $T_{\text{ins}}$ (jam operasi atau tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi: (1) lakukan *dewatering* dan pemasangan *stoplog* aman; (2) ukur ketebalan pelat dengan *ultrasonic thickness gauge* pada zona tikungan dan belakang *pier*; (3) catat area *pitting* dan retak las dengan *dye penetrant*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kerucut atas berpelapis baja $16\ \text{mm}$ yang kehilangan $1{,}2\ \text{mm}$ setelah 4 tahun akibat sedimen sungai musiman, laju penipisan rata-rata $0{,}30\ \text{mm/tahun}$. Latihan: hitung sisa umur sebelum mencapai batas tebal minimum $12\ \text{mm}$ dengan faktor keamanan 1,2. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Prosedur metalurgi pengelasan perbaikan bawah air dan spesifikasi cat epoksi komersial hanya dirangkum secara prinsip.</p>
  <h4>Keterkaitan</h4><p>Beririsan dengan pemeliharaan prediktif turbin air pada Bab 17 dan pengelolaan sedimen sungai pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan baut *manhole* dan sambungan las pelapis draft tube selama inspeksi *overhaul* karena menganggap tekanannya selalu rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kavitasi, Bilangan Thoma, dan Kerusakan Pitting</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme fisis kavitasi pada turbin reaksi, parameter tak berdimensi Thoma ($\sigma$), serta evaluasi kerusakan pitting sesuai standar IEC 60609-1.</p>
  <details>
  <summary><h3>A. Fisika kavitasi: tekanan uap, pembentukan, dan runtuhnya gelembung</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penurunan tekanan lokal di sisi isap sudu dengan terbentuk dan pecahnya gelembung uap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan siklus pembentukan hingga implosi gelembung kavitasi serta penyebab suara gemeretak dan erosi logam.</p>
  <h4>Poin bahasan</h4><p>Tekanan uap air $p_v$ sebagai fungsi suhu; inti kavitasi (*nuclei*); transisi menuju daerah bertekanan tinggi; gelombang kejut mikro dan *microjet* berkecepatan tinggi terhadap permukaan logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan lokal minimum $p_{\min}$ ($\text{Pa}$); tekanan uap jenuh $p_v(T)$ ($\text{Pa}$); massa jenis air $\rho$ ($\text{kg/m}^3$); kondisi awal kavitasi $p_{\min} \le p_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) identifikasi suhu air maksimum tahunan untuk menentukan $p_v$; (2) periksa zona berkecepatan tinggi (sisi isap sudu keluar Francis/Kaplan dan ujung celah); (3) bandingkan tekanan lokal terhadap $p_v$ dengan margin keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu air $20^\circ\text{C}$, $p_v = 2{,}34\ \text{kPa}$ (setara head uap $H_v = 0{,}24\ \text{m}$), sedangkan pada $35^\circ\text{C}$ naik menjadi $p_v = 5{,}63\ \text{kPa}$ ($H_v = 0{,}58\ \text{m}$). Latihan: hitung pengurangan margin anti-kavitasi jika suhu air sungai naik dari $15^\circ\text{C}$ ke $35^\circ\text{C}$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Dinamika persamaan Rayleigh–Plesset non-linear untuk satu gelembung tidak diturunkan secara rinci.</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh perhitungan koefisien Thoma di subbab berikutnya dan elevasi pemasangan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kavitasi hanya terjadi ketika air mendidih akibat pemanasan suhu tinggi, bukan akibat penurunan tekanan hidrodinamik.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien kavitasi Thoma ($\sigma$) pabrik vs instalasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bilangan Thoma kritis mesin ($\sigma_c$) dan bilangan Thoma instalasi ($\sigma_{\text{inst}}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Thoma instalasi dan membandingkannya terhadap nilai kritis dari uji model IEC 60193.</p>
  <h4>Poin bahasan</h4><p>Definisi $\sigma_{\text{inst}}$ menggunakan head atmosfer lokal, head uap, elevasi *submergence* $H_s$, dan head bersih $H$; kurva $\sigma_c$ sebagai fungsi kecepatan spesifik $n_q$; margin aman kavitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Thoma instalasi $\sigma_{\text{inst}} = \frac{H_{\text{atm}} - H_v - H_s}{H}$; koefisien Thoma kritis $\sigma_c$ (tak berdimensi); tinggi tempat di atas permukaan laut $z_{\text{elev}}$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat bebas kavitasi berat: $\sigma_{\text{inst}} > \sigma_c$. Prosedur: (1) koreksi $H_{\text{atm}}$ terhadap elevasi lokasi PLTA; (2) tentukan $H_v$ pada suhu air tertinggi; (3) peroleh $\sigma_c$ dari kurva empiris atau laporan uji model; (4) hitung $H_{s,\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin Francis dengan $H = 120\ \text{m}$, $H_{\text{atm}} = 10{,}35\ \text{m}$, $H_v = 0{,}24\ \text{m}$, dan $\sigma_c = 0{,}085$, batas pemasangan maksimum adalah $H_{s,\max} = 10{,}35 - 0{,}24 - 0{,}085 \times 120 = -0{,}09\ \text{m}$ (runner sedikit di bawah muka air *tailrace*). Latihan: hitung ulang $H_{s,\max}$ bila PLTA berada pada ketinggian 1.500 m dpl ($H_{\text{atm}} \approx 8{,}62\ \text{m}$). (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Penyesuaian faktor skala tegangan permukaan untuk gelembung mikro pada uji model mengikuti aturan khusus IEC 60193.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Bab 11 (draft tube) dan Bab 13 (pengaturan submergensi gedung pembangkit).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan atmosfer permukaan laut ($10{,}35\ \text{m}$) untuk PLTA dataran tinggi sehingga runner dipasang terlalu tinggi dan mengalami kavitasi.</p>
  </details>
  <details>
  <summary><h3>C. Jenis kavitasi pada turbin reaksi: lembar, vorteks, dan celah</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan lokasi dan pola kavitasi khas pada sudu Francis dan Kaplan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kavitasi lembar (*sheet*), kavitasi gelembung (*bubble*), kavitasi *tip-vortex*, dan kavitasi celah (*gap cavitation*).</p>
  <h4>Poin bahasan</h4><p>Kavitasi sisi isap (*suction side sheet cavitation*); kavitasi sisi tekan (*pressure side*) pada operasi *head* rendah; *tip-vortex* pada ujung sudu Kaplan; *von Kármán vortex shedding* pada tepi keluar sudu.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang rongga lembar $l_c/c$ (fraksi panjang korda); laju kehilangan massa erosi $\dot{m}_{\text{er}}$ ($\text{g/jam}$); amplitudo getaran akustik frekuensi tinggi ($\text{kHz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi lapangan: (1) dokumentasikan peta lokasi *pitting* pada sudu setelah *dewatering*; (2) korelasikan posisi *pitting* dengan peta titik operasi ($H, Q$) dominan; (3) tentukan apakah akar masalah berasal dari sudut masuk salah atau *submergence* kurang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika *pitting* terpusat pada sisi tekan tepi masuk sudu Francis, hal itu menandakan turbin sering beroperasi pada debit jauh di atas debit desain ($Q \gg Q_{\text{BEP}}$) atau head jauh lebih tinggi dari rancangan. Latihan: buat matriks diagnosis yang menghubungkan empat lokasi *pitting* dengan penyebab operasinya. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kavitasi pada pompa sentrifugal dan katup kontrol industri (dibahas di Buku 77–78).</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan visual penting untuk inspeksi berkala Bab 17 dan diagnosis anomali di Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua *pitting* pada runner berasal dari *submergence* kurang, padahal bisa dipicu sudut masuk buruk akibat operasi beban ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi kuantitatif pitting kavitasi sesuai IEC 60609-1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metodologi standar internasional untuk mengukur luas, kedalaman, dan volume erosi kavitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter pengukuran kerusakan kavitasi dan menggunakannya untuk verifikasi garansi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Konsep *guaranteed cavitation pitting* berdasarkan volume/kedalaman terukur setelah jam operasi tertentu (biasanya 8.000 jam); metode cetakan (*replica*), pemindaian optik/laser, dan pengukuran kedalaman lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume erosi kavitasi $V_{\text{er}}$ ($\text{cm}^3$); kedalaman pitting maksimum $d_{\max}$ ($\text{mm}$); luas area terdampak $A_{\text{er}}$ ($\text{cm}^2$); periode garansi $T_g$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi IEC 60609-1: (1) tentukan zona acuan runner dan *discharge ring*; (2) bersihkan area tanpa menggerus logam dasar; (3) ukur volume dengan pengisi terkalibrasi atau pemindai 3D; (4) bandingkan terhadap batas garansi kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah runner Francis diukur setelah 8.000 jam operasi dan menunjukkan total kehilangan volume $V_{\text{er}} = 42\ \text{cm}^3$ dengan kedalaman maksimum $d_{\max} = 4{,}5\ \text{mm}$. Jika kontrak membatasi $V_g \le 50\ \text{cm}^3$, runner memenuhi syarat namun area $d_{\max}$ tetap perlu dipantau. Latihan: hitung laju erosi per 1.000 jam operasi. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Nilai batas numerik garansi spesifik selalu merujuk pada kontrak pengadaan PLTA, bukan angka tunggal wajib di dalam standar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan penerimaan lapangan bersama standar pengujian performa IEC 60041 pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan lubang *pitting* melebar tanpa pengelasan ulang sehingga merusak profil aerodinamis sudu dan mempercepat laju kavitasi secara eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pencegahan: material tahan kavitasi dan batas operasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pemilihan paduan baja tahan karat dan pembatasan zona beban untuk meminimalkan kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi material pelapis dan aturan operasi guna menekan biaya perbaikan kavitasi.</p>
  <h4>Poin bahasan</h4><p>Penggunaan baja tahan karat martensitik 13Cr4Ni (CA6NM) dan *overlay* kobalt/stellite; perbaikan bentuk tepi keluar (*anti-singing edge*); pembatasan zona operasi terlarang (*rough zone*).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan permukaan (HB atau HRC); ketahanan erosi relatif terhadap baja karbon biasa; faktor pembebanan $Q/Q_{\text{BEP}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian: (1) identifikasi area rawan kavitasi sejak fase desain; (2) tetapkan *overlay* tahan kavitasi pada tepi masuk dan *fillet* sudu; (3) kunci rentang beban terlarang di sistem kendali SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian runner baja karbon cor dengan baja tahan karat 13Cr4Ni umumnya menaikkan umur terhadap kavitasi beberapa kali lipat dan mengurangi frekuensi *build-up welding*. Latihan: susun daftar pertimbangan biaya siklus hidup antara runner berlapis *overlay* lokal dan runner 13Cr4Ni penuh. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi perlakuan panas pasca-las (*PWHT*) berada pada ranah Teknik Material dan Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian kavitasi sebelum beralih ke optimasi kecepatan putar dan submergensi di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan material keras tanpa memperbaiki penyebab hidraulik kavitasi, sehingga retak lelah (*fatigue crack*) tetap muncul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pemilihan Kecepatan Putaran, Diameter Runner, dan Submergensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pemilihan kecepatan sinkron generator, penentuan diameter runner utama, serta kedalaman submergensi terhadap biaya sipil dan keandalan anti-kavitasi.</p>
  <details>
  <summary><h3>A. Kecepatan sinkron generator dan jumlah pasangan kutub</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan frekuensi jaringan listrik (50 Hz atau 60 Hz) dengan pilihan kecepatan putar poros turbin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daftar kecepatan sinkron yang diizinkan untuk turbin yang terhubung langsung ke jaringan listrik.</p>
  <h4>Poin bahasan</h4><p>Persamaan kecepatan sinkron; frekuensi jaringan 50 Hz (Indonesia/Eropa) vs 60 Hz (Amerika); batas fisik jumlah pasangan kutub $p$ dan kecepatan lari (*runaway speed*).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sinkron $n_s = \frac{120 f}{P_{\text{kutub}}} = \frac{60 f}{p}$ ($\text{rpm}$); frekuensi jaringan $f$ ($\text{Hz}$); jumlah pasangan kutub $p$ (bilangan bulat positif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: (1) hitung kecepatan spesifik optimal $n_q$ untuk jenis turbin terpilih; (2) dapatkan kecepatan ideal $n_{\text{ideal}}$; (3) bulatkan ke kecepatan sinkron terdekat yang memiliki jumlah pasangan kutub genap yang ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jaringan $50\ \text{Hz}$, kecepatan sinkron yang tersedia antara lain $1000\ \text{rpm}$ ($p=3$), $750\ \text{rpm}$ ($p=4$), $500\ \text{rpm}$ ($p=6$), $375\ \text{rpm}$ ($p=8$), $300\ \text{rpm}$ ($p=10$), dan $150\ \text{rpm}$ ($p=20$). Jika $n_{\text{ideal}} = 385\ \text{rpm}$, pilih $375\ \text{rpm}$. Latihan: hitung daftar kecepatan sinkron untuk $p = 6, 8, 12, 16$ pada jaringan $60\ \text{Hz}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Turbin dengan *variable-speed drive* (penggerak kecepatan variabel) atau *full-converter* dibahas singkat di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menentukan variabel $n$ pada perhitungan diameter runner dan koefisien kecepatan spesifik Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih kecepatan putar arbitrer hasil rumus tanpa menyesuaikannya ke kecepatan sinkron generator.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan lari (runaway speed) dan keselamatan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi terburuk ketika beban listrik terputus mendadak dan *governor* gagal menutup aliran air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan rasio kecepatan lari terhadap kecepatan desain untuk Pelton, Francis, dan Kaplan.</p>
  <h4>Poin bahasan</h4><p>Definisi *runaway speed* ($n_{\text{run}}$); penyebab *load rejection*; perbedaan rasio $n_{\text{run}}/n_d$ antara Pelton ($\approx 1{,}8$–$2{,}0$), Francis ($\approx 1{,}6$–$2{,}1$), dan Kaplan *double-regulated* (bisa mencapai $2{,}5$–$3{,}0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan lari $k_r = n_{\text{run}}/n_d$; tegangan sentrifugal sebanding dengan $n^2$; durasi desain ketahanan bantalan (umumnya beberapa menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain keselamatan: (1) periksa nilai $n_{\text{run}}$ dari uji model IEC 60193; (2) pastikan rotor generator dirancang menahan tegangan pada $n_{\text{run}}$; (3) sediakan katup penutup darurat (*inlet valve* atau *headgate*) yang menutup dengan gravitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin Francis berkecepatan desain $n_d = 375\ \text{rpm}$ dengan rasio $k_r = 1{,}85$ memiliki kecepatan lari $n_{\text{run}} = 694\ \text{rpm}$. Tegangan sentrifugal naik menjadi $1{,}85^2 = 3{,}42$ kali tegangan operasi normal. Latihan: hitung kenaikan gaya sentrifugal untuk turbin Kaplan berdesain $150\ \text{rpm}$ saat mencapai $n_{\text{run}} = 390\ \text{rpm}$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan elemen hingga (*FEA*) tegangan rotor generator berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan sistem proteksi *governor* dan penutupan darurat pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merancang poros dan bantalan hanya berdasarkan torsi dan putaran normal tanpa menguji batas kecepatan lari.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi diameter runner utama dan dimensi selubung</h3></summary>
  <p><strong>Catatan:</strong> Menentukan dimensi pokok runner untuk studi kelayakan tata letak gedung pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi diameter runner Francis ($D_1, D_2$), Kaplan ($D$), dan Pelton ($D_{\text{pitch}}$) dari head dan debit.</p>
  <h4>Poin bahasan</h4><p>Hubungan faktor kecepatan keliling $k_u = \frac{\pi D n}{60 \sqrt{2gH}}$; tabel rentang $k_u$ tipikal masing-masing turbin; implikasi diameter terhadap lebar rumah keong (*spiral case*) dan ukuran *crane*.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kecepatan keliling $k_u$ (tak berdimensi); diameter runner $D$ ($\text{m}$); kecepatan semburan teoritis $c_0 = \sqrt{2gH}$ ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus estimasi: $D = \frac{60 k_u \sqrt{2gH}}{\pi n}$. Prosedur: (1) pilih $k_u$ sesuai jenis turbin (Pelton $0{,}45$–$0{,}48$; Francis $0{,}65$–$0{,}85$; Kaplan $1{,}4$–$2{,}1$); (2) hitung $D$; (3) periksa kecepatan absolut keluar dan batasan transportasi jalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin Francis dengan $H = 120\ \text{m}$, $n = 375\ \text{rpm}$, dan $k_u = 0{,}72$, diperoleh $c_0 = 48{,}52\ \text{m/s}$ dan $D_1 = (60 \times 0{,}72 \times 48{,}52)/(\pi \times 375) = 1{,}78\ \text{m}$. Latihan: hitung diameter runner Kaplan jika $H = 18\ \text{m}$, $n = 150\ \text{rpm}$, dan $k_u = 1{,}80$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Geometri profil sudu 3D rinci memerlukan perancangan hidrodinamik pabrikan dan verifikasi uji model.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan kecepatan sinkron di subbab A dengan kebutuhan ruang *powerhouse*.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas ukuran pengangkutan darat (jembatan/terowongan) saat menetapkan satu runner raksasa tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Submergensi ($H_s$) dan trade-off biaya galian sipil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keseimbangan antara menaikkan putaran (runner lebih kecil dan murah) versus menurunkan elevasi pemasangan (galian lebih dalam dan mahal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off ekonomi-teknis antara dua opsi kecepatan sinkron berdasarkan kebutuhan *submergence* $H_s$.</p>
  <h4>Poin bahasan</h4><p>Pengaruh $n$ terhadap $n_q$ dan $\sigma_c$; dampak penurunan $H_s$ terhadap volume galian batu, pemompaan air tanah (*dewatering*), dan ketinggian struktur beton.</p>
  <h4>Definisi &amp; notasi</h4><p>Elevasi pemasangan runner $z_2 = z_{\text{tail,min}} + H_s$ ($\text{m}$); volume galian tambahan $\Delta V_{\text{galian}}$ ($\text{m}^3$); biaya tambahan sipil vs penghematan mekanikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi: (1) hitung dua kandidat kecepatan sinkron $n_1$ dan $n_2$; (2) hitung $D$, $\sigma_c$, dan $H_{s,\max}$ untuk masing-masing; (3) estimasi selisih biaya turbin-generator dan galian; (4) pilih total biaya terendah yang tetap aman kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis $H = 120\ \text{m}$, menaikkan $n$ dari $375\ \text{rpm}$ ke $500\ \text{rpm}$ memang mengecilkan diameter runner dan generator, tetapi meningkatkan $n_q$ sehingga $\sigma_c$ naik tajam dan memaksa runner digali beberapa meter lebih dalam. Latihan: susun tabel perbandingan $n_q$, $D$, dan $H_{s,\max}$ untuk $n = 300, 375, 500\ \text{rpm}$. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Estimasi biaya satuan beton dan ekskavasi aktual sangat bergantung pada kondisi geologi lokal tapak PLTA.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian inti studi kasus pemilihan turbin terpadu pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin berkecepatan tinggi semata-mata karena harga unit mekanis termurah tanpa menghitung lonjakan biaya penggalian *powerhouse*.</p>
  </details>
  <details>
  <summary><h3>E. Orientasi poros: vertikal vs horizontal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan keterbatasan pemasangan poros vertikal dan horizontal pada berbagai kelas daya dan head.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan orientasi poros terbaik berdasarkan akses perawatan, risiko banjir, dan dimensi unit.</p>
  <h4>Poin bahasan</h4><p>Poros horizontal untuk PLTMH hingga unit menengah (Pelton/Francis kompak); poros vertikal untuk Francis dan Kaplan besar guna memudahkan tata letak *draft tube* dan menjaga generator tetap di atas muka air banjir.</p>
  <h4>Definisi &amp; notasi</h4><p>Elevasi lantai generator $z_{\text{gen}}$ ($\text{m}$); muka air banjir maksimum $z_{\text{banjir}}$ ($\text{m}$); panjang poros $L_p$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) bandingkan selisih $H_s$ terhadap $z_{\text{banjir}}$; (2) periksa kebutuhan ruang horizontal vs vertikal; (3) evaluasi kemudahan pembongkaran *thrust bearing* dan runner saat *overhaul*.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTA Kaplan dengan $H_s = -1{,}5\ \text{m}$ dan muka air banjir $+4{,}0\ \text{m}$ hampir selalu memakai poros vertikal agar generator berada aman di lantai atas tanpa dinding penahan air yang masif di sekitar ruang turbin. Latihan: tentukan orientasi poros paling logis untuk turbin Pelton 2-nosel $3\ \text{MW}$ pada ruang terbatas di lereng sungai. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Tata letak khusus *bulb turbine* dan *tubular turbine* diringkas sebagai varian horizontal berhead sangat rendah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri mesin dengan arsitektur bangunan PLTA pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasang generator poros horizontal terlalu dekat dengan muka air *tailrace* pada daerah rawan banjir bandang.</p>
  </details>
  <details>
  <summary><h3>F. Kopling turbin-generator dan sistem bantalan aksial/radial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transfer torsi serta penopangan gaya aksial hidraulik dan berat rotor pada unit turbin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi fungsi *guide bearing* dan *thrust bearing* serta memperkirakan beban aksial utama.</p>
  <h4>Poin bahasan</h4><p>Beban aksial ke bawah dari berat rotor ditambah tekanan air pada Francis/Kaplan; peran *Kingsbury tilting-pad thrust bearing*; sistem pendingin oli bantalan; keselarasan poros (*shaft alignment*).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya aksial total $F_{\text{aks}} = W_{\text{rotor}} + F_{\text{hid}}$ ($\text{kN}$); suhu operasi oli bantalan $T_{\text{oli}}$ ($^\circ\text{C}$); batas *runout* poros ($\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan instalasi: (1) verifikasi kelurusan poros dengan *dial indicator*; (2) pastikan aliran air pendingin *oil cooler* mencukupi; (3) pantau sensor RTD bantalan selama uji *bearing run-in*.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis besar, gaya aksial hidraulik dapat melampaui berat mati rotor itu sendiri bila lubang penyeimbang tekanan (*balancing holes*) di mahkota runner tersumbat. Latihan: sebutkan dua gejala instrumentasi yang muncul bila celah bantalan dorong mengalami keausan. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Desain pelumasan hidrodinamik film oli terperinci dibahas pada mata kuliah Tribologi dan Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke prosedur pemeliharaan dan pemantauan kondisi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebersihan lubang penyeimbang tekanan runner yang memicu lonjakan beban pada *thrust bearing*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Operasi Luar-Desain, Beban Parsial, dan Peta Bukit Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perilaku turbin air di luar titik efisiensi terbaik (BEP), cara membaca diagram bukit (*hill chart*), serta batas zona operasi aman.</p>
  <details>
  <summary><h3>A. Membaca diagram bukit (hill chart) dan parameter tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyajian data performa turbin menyeluruh menggunakan kecepatan unit ($n_{11}$ atau $n_{ED}$) dan debit unit ($Q_{11}$ atau $Q_{ED}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak efisiensi turbin pada sembarang kombinasi head dan debit dari *hill chart* standar IEC 60193.</p>
  <h4>Poin bahasan</h4><p>Parameter kecepatan tereduksi $n_{11} = nD/\sqrt{H}$ dan $n_{ED} = nD/\sqrt{gH}$; debit tereduksi $Q_{11} = Q/(D^2\sqrt{H})$; garis kontur efisiensi konstan dan garis bukaan *guide vane*.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{11}$ ($\text{rpm}\cdot\text{m}^{1/2}$); $Q_{11}$ ($\text{m}^{1/2}/\text{s}$); faktor IEC tak berdimensi $n_{ED} = \frac{nD}{\sqrt{E}}$ dan $Q_{ED} = \frac{Q}{D^2\sqrt{E}}$, dengan energi spesifik $E = gH$ ($\text{J/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur membaca *hill chart*: (1) hitung $n_{ED}$ dari $H$, $n$, dan $D$; (2) hitung $Q_{ED}$ dari $Q$, $H$, dan $D$; (3) plot titik $(n_{ED}, Q_{ED})$ pada peta; (4) interpolasi nilai efisiensi $\eta$ dan bukaan *guide vane* $\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika turbin bekerja pada $E = 981\ \text{J/kg}$ ($H = 100\ \text{m}$), $D = 2{,}0\ \text{m}$, $n = 6{,}25\ \text{rev/s}$ ($375\ \text{rpm}$), dan $Q = 25\ \text{m}^3/\text{s}$, maka $n_{ED} = (6{,}25 \times 2{,}0)/\sqrt{981} = 0{,}399$ dan $Q_{ED} = 25/(4 \times \sqrt{981}) = 0{,}200$. Latihan: hitung pergeseran $n_{ED}$ dan $Q_{ED}$ jika head waduk turun $15\%$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Skala koreksi efisiensi dari model laboratorium ke prototipe mengikuti prosedur *scale-up* IEC 60193 pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperluas teori keserupaan Bab 3 menjadi peta operasional harian PLTA.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi $n_{11}$ berdimensi dengan $n_{ED}$ tak berdimensi sehingga pembacaan kurva meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan penurunan efisiensi beban parsial: Pelton, Francis, dan Kaplan</h3></summary>
  <p><strong>Catatan:</strong> Mengontraskan kepekaan efisiensi masing-masing jenis turbin saat debit turun dari 100% menuju 30%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis turbin berdasarkan profil fluktuasi beban harian dan musiman.</p>
  <h4>Poin bahasan</h4><p>Kurva datar Pelton (pengaturan nosel bertahap) dan Kaplan *double-regulated*; penurunan tajam efisiensi turbin Francis tunggal dan Propeller (*fixed-blade*) di bawah 60% beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban relatif $Q/Q_d$ ($\%$); efisiensi puncak $\eta_{\text{BEP}}$; efisiensi beban 40% $\eta_{40}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) plot kurva $\eta$ terhadap $Q/Q_d$ pada head desain; (2) timbang dengan distribusi durasi beban tahunan dari FDC Bab 1; (3) pilih turbin dengan energi rata-rata tertimbang tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban 40%, turbin Pelton multi-nosel dan Kaplan umumnya mempertahankan efisiensi mendekati $85$–$90\%$, sedangkan turbin Francis berdesain tunggal dapat merosot ke kisaran $70$–$78\%$. Latihan: hitung selisih energi bangkitan dalam 2.000 jam beban parsial pada unit $10\ \text{MW}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Nilai efisiensi tepat bergantung pada desain spesifik pabrikan dan kecepatan spesifik $n_q$.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti kuantitatif pendukung matriks pemilihan di Bab 4 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan efisiensi puncak di BEP tanpa mempertimbangkan seberapa lama turbin benar-benar beroperasi di titik puncak tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Zona operasi kasar (rough zone) dan batasan operasi stabil</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rentang debit terlarang pada turbin Francis akibat pusaran aliran dan fluktuasi tekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas zona stabil, zona transisi, dan *rough zone* pada instruksi operasi PLTA.</p>
  <h4>Poin bahasan</h4><p>Penyebab *rough zone* (beban 45–65% pada banyak unit Francis); lonjakan getaran bantalan dan suara gemuruh; strategi *jumping through rough zone* saat menaikkan/menurunkan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo pulsasi tekanan $\Delta p/(\rho g H)$; batas getaran poros ($\mu\text{m}$ pk-pk); waktu transisi melintasi zona terlarang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) lakukan uji *load sweep* dari beban minimum hingga 100% saat komisioning; (2) catat getaran bantalan dan fluktuasi tekanan draft tube; (3) tetapkan batas larangan operasi menetap (*continuous hold*) di SCADA.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah turbin Francis $30\ \text{MW}$ mungkin dilarang beroperasi menetap pada rentang $13$–$18\ \text{MW}$ karena pulsasi tekanan melebihi $6\%$ head bersih. Operator wajib melompati rentang ini secara cepat menuju $\ge 19\ \text{MW}$ atau turun ke mode kompensator sinkron. Latihan: rancang diagram aturan operasi beban untuk 2 unit paralel. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Detail mekanika getaran rotor dan spektrum FFT mendalam dirujuk ke Buku 81.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fenomena *vortex rope* Bab 11 dengan praktik kendali otomatis PLTA.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit bekerja berjam-jam di dalam *rough zone* demi mengikuti permintaan daya kecil, yang mempercepat retak lelah sudu runner.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh variasi head waduk terhadap titik kerja</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran titik kerja di *hill chart* akibat perubahan musiman elevasi waduk atau *tailrace*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas daya maksimum saat head turun (*low-head limitation*) dan risiko kavitasi saat head tinggi.</p>
  <h4>Poin bahasan</h4><p>Head desain ($H_d$), head maksimum ($H_{\max}$), dan head minimum ($H_{\min}$); pergeseran nilai $n_{ED}$; pembatasan oleh arus generator pada $H_{\max}$ dan batas bukaan penuh pada $H_{\min}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio variasi head $H_{\max}/H_{\min}$; penurunan daya tersedia $P_{\max} \propto H^{3/2}$ pada bukaan tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi variasi head: (1) hitung $n_{ED}$ pada $H_{\min}$, $H_d$, dan $H_{\max}$; (2) periksa penurunan efisiensi ekstrem; (3) verifikasi kapasitas termal generator tidak terlampaui pada $H_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika head bersih turun dari $100\ \text{m}$ ke $81\ \text{m}$ ($H/H_d = 0{,}81$), pada bukaan yang sama debit turun sebanding $\sqrt{0{,}81} = 0{,}90$, sehingga daya turun sebanding $0{,}81^{1{,}5} = 0{,}729$ (turun $27{,}1\%$). Latihan: hitung penurunan daya bila $H$ turun $10\%$ tanpa perubahan efisiensi. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Strategi optimasi operasi waduk jangka panjang (*reservoir rule curve*) berada pada ranah Hidrologi/Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan variasi head ekstrem dengan pemilihan Francis vs Kaplan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Merancang PLTA hanya untuk satu angka head rata-rata ketika waduk musiman memiliki rasio $H_{\max}/H_{\min} > 1{,}4$.</p>
  </details>
  <details>
  <summary><h3>E. Strategi dispatch multi-unit dan mode kompensator sinkron</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan pembagian beban antar-beberapa turbin paralel untuk memaksimalkan efisiensi stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun strategi operasi paralel dua atau lebih unit turbin guna menghindari beban parsial buruk.</p>
  <h4>Poin bahasan</h4><p>Pembagian beban sama vs berurutan (*equal loading* vs *sequential dispatch*); konsep *spinning reserve*; mode kompensator sinkron (*synchronous condenser*) dengan pengosongan air melalui udara tekan.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi stasiun total $\eta_{\text{stasiun}} = \frac{\sum P_i}{\sum \rho g Q_i H}$; batas minimum unit $P_{\min}$; konsumsi daya pemompaan udara tekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *dispatch*: (1) tentukan daya total permintaan $P_{\text{req}}$; (2) bandingkan total debit $\sum Q$ untuk konfigurasi 1 unit penuh vs 2 unit setengah beban; (3) jalankan kombinasi dengan debit total terkecil yang masih di luar *rough zone*.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melayani beban $20\ \text{MW}$ pada dua unit Francis $20\ \text{MW}$, menjalankan satu unit pada $100\%$ beban ($\eta \approx 91\%$) menghemat air secara drastis dibanding menjalankan dua unit masing-masing pada $50\%$ beban ($\eta \approx 78\%$). Latihan: hitung penghematan debit dalam $\text{m}^3/\text{s}$ pada $H = 100\ \text{m}$. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Optimasi unit commitment jaringan listrik skala nasional berada di luar cakupan Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan jumlah unit di Bab 1 dan Bab 18 dengan realitas operasional PLTA.</p>
  <h4>Kesalahan umum</h4><p>Membagi beban sama rata ke seluruh unit demi alasan praktis tanpa menyadari efisiensi stasiun turun tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Transien Hidraulik, Water Hammer, dan Sistem Governor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lonjakan tekanan sementara (*water hammer*) pada pipa pesat, peran tangki peredam (*surge tank*), dan peran *governor* dalam menjaga stabilitas putaran.</p>
  <details>
  <summary><h3>A. Persamaan Joukowsky dan lonjakan tekanan penutupan cepat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan tekanan maksimum ketika katup atau *guide vane* menutup cepat dalam waktu kurang dari waktu pantul gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan persamaan Joukowsky dan menentukan waktu kritis penutupan pipa pesat.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rambat gelombang tekanan $a$ (dipengaruhi modulus elastisitas air dan pipa); waktu kritis $T_c = 2L/a$; perbedaan penutupan cepat ($t_c \le T_c$) dan penutupan lambat ($t_c > T_c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Lonjakan head $\Delta H = \frac{a\,\Delta v}{g}$ ($\text{m}$); lonjakan tekanan $\Delta P = \rho a \Delta v$ ($\text{Pa}$); waktu kritis $T_c = \frac{2L}{a}$ ($\text{s}$); panjang pipa $L$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) tentukan $a$ (tipikal $900$–$1.200\ \text{m/s}$ untuk pipa baja); (2) hitung $T_c = 2L/a$; (3) bila $t_c \le T_c$, gunakan rumus Joukowsky penuh; (4) tambahkan $\Delta H$ ke head statis maksimum untuk memeriksa tekanan desain pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa pesat $L = 600\ \text{m}$ dengan $a = 1.100\ \text{m/s}$ dan perubahan kecepatan mendadak $\Delta v = 3{,}0\ \text{m/s}$, waktu kritis $T_c = 2 \times 600 / 1100 = 1{,}09\ \text{s}$. Lonjakan head Joukowsky adalah $\Delta H = (1100 \times 3{,}0)/9{,}81 = 336{,}4\ \text{m}$ ($\Delta P = 32{,}94\ \text{bar}$). Latihan: hitung $\Delta H$ jika $\Delta v$ ditekan menjadi $1{,}8\ \text{m/s}$ atau waktu tutup diperpanjang dengan *method of characteristics*. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Analisis simulasi gelombang transien penuh dengan *method of characteristics* (MOC) dan efek kavitasi kolom terpisah (*column separation*) dirujuk ke perangkat lunak khusus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas kecepatan air pipa pesat (Bab 1) dengan sistem proteksi penutupan *governor* di subbab selanjutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pipa pesat hanya perlu menahan tekanan statis waduk tanpa memperhitungkan lonjakan *water hammer* saat trip darurat.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta waktu air ($T_w$) dan inersia mekanis ($T_m$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat stabilitas pengendalian putaran turbin air menggunakan perbandingan inersia kolom air terhadap inersia rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $T_w$ dan $T_m$ untuk menilai kemudahan pengaturan frekuensi pada PLTA.</p>
  <h4>Poin bahasan</h4><p>Definisi *water starting time* $T_w$ (waktu yang dibutuhkan head untuk mempercepat kolom air dari diam ke kecepatan desain); *mechanical starting time* $T_m$; aturan praktis stabilitas rasio $T_m / T_w$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_w = \frac{\sum L_i v_i}{g H_n}$ ($\text{s}$); $T_m = \frac{J \omega^2}{P_n}$ ($\text{s}$); momen inersia total $J$ ($\text{kg}\cdot\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) jumlahkan $\sum L_i v_i$ sepanjang pipa pesat dan draft tube; (2) hitung $T_w$; (3) hitung $T_m$ dari $GD^2$ generator dan runner; (4) periksa kecukupan rasio $T_m/T_w$ (ideal $\ge 3$–$4$ untuk mode *islanded*).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pipa pesat $L = 600\ \text{m}$, $v = 4{,}0\ \text{m/s}$, dan $H_n = 120\ \text{m}$, diperoleh $T_w = (600 \times 4{,}0)/(9{,}81 \times 120) = 2{,}04\ \text{s}$. Agar mudah stabil dalam operasi jaringan terpisah, $T_m$ minimal diharapkan sekitar $6$–$8\ \text{s}$. Latihan: hitung dampak pemasangan *surge tank* yang memendekkan panjang efektif $L$ menjadi $180\ \text{m}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Model fungsi alih (*transfer function*) non-linear penuh dengan efek elastisitas pipa dipelajari pada mata kuliah Dinamika Sistem.</p>
  <h4>Keterkaitan</h4><p>Mendasari pemilihan *surge tank*, *flywheel*, dan setelan PID *governor*.</p>
  <h4>Kesalahan umum</h4><p>Memasang pipa pesat sangat panjang tanpa *surge tank* atau *flywheel* sehingga turbin sulit mengendalikan frekuensi pada jaringan terisolasi.</p>
  </details>
  <details>
  <summary><h3>C. Tangki peredam (surge tank) dan katup pelepas tekanan (PRV)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan solusi struktur sipil dan perangkat mekanis untuk meredam lonjakan tekanan pipa pesat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis pengaman transien yang tepat antara *surge tank*, *deflector* Pelton, dan *pressure relief valve* (PRV).</p>
  <h4>Poin bahasan</h4><p>Fungsi *surge tank* terbuka vs *throttled/differential*; batas panjang pipa ($L/H$) yang memicu kebutuhan *surge tank*; *deflector* cepat pada Pelton; penggunaan PRV pada turbin Francis pipa panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi puncak osilasi *surge tank* $z_{\max}$ ($\text{m}$); rasio $L/H$; waktu buka PRV terhadap waktu tutup *guide vane*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa rasio $L/H$ dan $T_w$; (2) pada Pelton gunakan *jet deflector* cepat diikuti penutupan *spear* lambat; (3) pada Francis berhead sedang-tinggi evaluasi *surge tank* atau PRV terkoordinasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat *load rejection* pada turbin Pelton, *deflector* membelokkan pancaran keluar dari mangkuk dalam $1$–$2\ \text{s}$ sehingga kenaikan putaran tertahan, sementara *spear* menutup perlahan dalam $30$–$60\ \text{s}$ sehingga *water hammer* hampir nol. Latihan: bandingkan risiko kegagalan mekanis antara PRV pasif dan *surge tank* gravitasi. (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Desain struktur beton *surge shaft* bawah tanah menjadi lingkup Teknik Sipil dan Geoteknik.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol *jet deflector* Pelton (Bab 6) dan kendali *governor*.</p>
  <h4>Kesalahan umum</h4><p>Menyetel katup penutup utama terlalu lambat tanpa *deflector* atau PRV sehingga turbin mengalami *overspeed* berbahaya saat listrik padam.</p>
  </details>
  <details>
  <summary><h3>D. Sistem governor elektro-hidraulik (PID dan droop)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arsitektur pengendalian kecepatan putaran dan pembagian daya pada turbin air modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran parameter *droop* ($R$), penguatan PID, dan *hydraulic power unit* (HPU) pada *governor*.</p>
  <h4>Poin bahasan</h4><p>Fungsi *droop* tetap ($R = 4$–$5\%$) untuk pembagian beban paralel; aksi proporsional-integral-derivatif (PID) terprogram; tekanan kerja HPU dan akumulator nitrogen darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien *droop* $R = \frac{\Delta f / f_n}{\Delta P / P_n}$ ($\%$); waktu langkah servo *guide vane* $t_{\text{servo}}$ ($\text{s}$); tekanan oli akumulator $p_{\text{HPU}}$ ($\text{bar}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar komisioning *governor*: (1) verifikasi kapasitas akumulator mencukupi minimal 2–3 kali penutupan penuh tanpa listrik AC; (2) uji respons langkah (*step response*) tanpa beban; (3) selaraskan setelan *droop* untuk operasi terinterkoneksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan setelan *droop* $R = 4\%$, penurunan frekuensi jaringan sebesar $1\%$ ($0{,}5\ \text{Hz}$ pada jaringan $50\ \text{Hz}$) memerintahkan *governor* menaikkan keluaran daya sebesar $25\%$ dari daya terpasang. Latihan: hitung kenaikan daya bila frekuensi turun $0{,}2\ \text{Hz}$ pada unit $20\ \text{MW}$ dengan $R = 5\%$. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Topik kestabilan interkoneksi listrik nasional (*automatic generation control* / AGC) dibahas dalam Teknik Tenaga Listrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perintah mekanis *guide vane* (Bab 7) dan bilah Kaplan (Bab 9) dengan keselamatan transien.</p>
  <h4>Kesalahan umum</h4><p>Menyetel *governor* terlalu agresif (waktu tutup singkat) sehingga justru memicu osilasi tekanan antara pipa pesat dan sistem kendali.</p>
  </details>
  <details>
  <summary><h3>E. Uji load rejection dan penutupan bertahap (two-stage closure)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pembuktian keselamatan transien saat unit kehilangan 100% beban listrik mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan uji *load rejection* bertingkat dan menjelaskan manfaat penutupan dua tahap *guide vane*.</p>
  <h4>Poin bahasan</h4><p>Urutan uji bertahap ($25\% \to 50\% \to 75\% \to 100\%$ beban); pencatatan kurva tekanan *spiral case*, tekanan draft tube, dan kecepatan poros; kurva tutup dua tahap (cepat di awal, lambat di akhir).</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase kenaikan tekanan maksimum $\Delta H_{\max}/H_n$; persentase kenaikan putaran $\Delta n_{\max}/n_d$; waktu tutup tahap 1 dan tahap 2 ($\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji aman: (1) pastikan katup pengaman *headgate* siap siaga; (2) mulai dari pemutusan beban $25\%$ lalu periksa data rekaman sebelum naik ke level berikutnya; (3) bandingkan hasil dengan simulasi transien desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Hukum penutupan dua tahap (*two-stage closure*) menutup *guide vane* dari $100\%$ ke $20\%$ dengan cepat lalu memperlambat penutupan sisa $20\%$ ke $0\%$, sehingga lonjakan tekanan puncak dapat ditekan tanpa membuat putaran melonjak terlalu lama. Latihan: identifikasi parameter wajib yang direkam pada osilograf saat uji *load rejection* 100%. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Nilai batas tekanan desain spesifik selalu mengikuti spesifikasi bejana tekan dan pipa pesat proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat uji terima lapangan IEC 60041 sebelum serah terima komersial di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan uji *load rejection* 100% pada komisioning perdana tanpa memvalidasi respons penutupan di beban rendah terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Model dan Penerimaan Lapangan (IEC 60193, IEC 60041, IEC 62006)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kerangka standar internasional untuk memvalidasi performa hidraulik turbin air di laboratorium model maupun di pembangkit lapangan.</p>
  <details>
  <summary><h3>A. Perbedaan cakupan IEC 60193, IEC 60041, dan IEC 62006</h3></summary>
  <p><strong>Catatan:</strong> Memetakan standar uji yang tepat sesuai ukuran pembangkit dan lokasi pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih standar IEC yang berlaku antara uji model laboratorium, uji lapangan PLTA besar, dan uji terima PLTMH.</p>
  <h4>Poin bahasan</h4><p>IEC 60193:2019 (uji model di laboratorium untuk kontrak besar); IEC 60041:1991 (uji terima lapangan PLTA besar); IEC 62006:2010 (uji terima instalasi hidro kecil hingga ~15 MW / D < 3 m).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ketidakpastian pengukuran daya/efisiensi ($\pm\%$); daya terpasang $P$ ($\text{MW}$); diameter runner $D$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan standar: (1) jika proyek besar memerlukan jaminan *hill chart* sebelum fabrikasi, wajibkan IEC 60193; (2) untuk verifikasi akhir di lokasi proyek besar gunakan IEC 60041; (3) untuk PLTMH gunakan IEC 62006 yang lebih proporsional biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PLTMH berdaya $2{,}5\ \text{MW}$, biaya uji model laboratorium penuh IEC 60193 sering kali tidak ekonomis, sehingga kontrak merujuk pada IEC 62006 untuk uji lapangan terukur. Latihan: tentukan standar IEC yang paling tepat untuk proyek $120\ \text{MW}$ berhead $180\ \text{m}$ serta jelaskan alasannya. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Penerapan kode ASME PTC 18 di Amerika Utara memiliki kesetaraan fungsional tetapi tidak dirinci klausul per klausul di sini.</p>
  <h4>Keterkaitan</h4><p>Memformalkan teori keserupaan Bab 3 dan pengukuran efisiensi Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengutip IEC 60041 untuk proyek mikrohidro kecil tanpa mempertimbangkan biaya tinggi instrumentasi presisi lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Hukum keserupaan dan syarat uji model IEC 60193</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat geometris, kinematis, dan dinamis yang wajib dipenuhi pada *rig* uji model laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum syarat kesamaan geometris, batas minimum bilangan Reynolds, dan reproduksi *draft tube* pada model.</p>
  <h4>Poin bahasan</h4><p>Kesamaan geometris hingga ke *spiral case* dan *draft tube*; kesetaraan bilangan Thoma $\sigma$ dan Froude $Fr$ (pada kondisi tertentu); batas ketidakpastian instrumen laboratorium.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio skala $D_p/D_m$; bilangan Reynolds model $Re_m$; efisiensi model $\eta_m$; nilai koreksi skala $\Delta \eta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji model: (1) bangun model dengan diameter runner tipikal $0{,}25$–$0{,}5\ \text{m}$; (2) uji pada rentang $n_{ED}, Q_{ED}$ penuh untuk menyusun *hill chart*; (3) lakukan observasi kavitasi visual melalui jendela *plexiglass*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah model turbin Francis berdiameter $D_m = 0{,}40\ \text{m}$ mewakili prototipe $D_p = 4{,}0\ \text{m}$ (skala $1:10$). Presisi dimensi model wajib sangat ketat agar rugi celah relatif tetap representatif. Latihan: jelaskan mengapa rugi gesek viskos tidak bisa disamakan persis antara model dan prototipe tanpa koreksi. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Persamaan detail metode *scale-up* IEC 60193 dipelajari pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung dengan penyusunan *hill chart* Bab 14 dan batas $\sigma_c$ Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya runner tanpa menyertakan *spiral case* dan *draft tube* geometris serupa sehingga hasil tidak diakui kontrak.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi skala efisiensi (scale-up) dari model ke prototipe</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa efisiensi turbin prototipe berukuran besar umumnya lebih tinggi dibanding model kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan prinsip persamaan *step-up* IEC 60193 untuk memperkirakan kenaikan efisiensi prototipe.</p>
  <h4>Poin bahasan</h4><p>Konsep rugi dapat berskala (*scalable losses* karena gesekan viskos) vs rugi tidak dapat berskala (*non-scalable losses* karena separasi/tumbukan); peran bilangan Reynolds model dan prototipe.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi prototipe $\eta_p = \eta_m + \Delta \eta$; fraksi rugi dapat berskala $V_{\text{ref}}$; faktor eksponen Reynolds sesuai IEC 60193.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *scale-up*: (1) identifikasi titik acuan efisiensi model tertinggi; (2) hitung rasio Reynolds prototipe terhadap model; (3) terapkan rumus IEC 60193 menggunakan konstanta $V_{\text{ref}}$ sesuai tipe turbin (Francis/Kaplan/Pelton).</p>
  <h4>Contoh &amp; latihan</h4><p>Secara praktis, prototipe Francis berdiameter $4\ \text{m}$ sering menunjukkan kenaikan efisiensi sekitar $1{,}0$–$2{,}0$ poin persentase dibandingkan model laboratorium $0{,}4\ \text{m}$ karena angka Reynolds yang jauh lebih tinggi menurunkan faktor gesekan relatif. Latihan: sebutkan alasan mengapa efek skala pada turbin Pelton berbeda dari turbin reaksi. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak koefisien koreksi harus dihitung langsung dengan prosedur resmi edisi IEC 60193:2019 dalam perangkat lunak terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menghindari sengketa garansi saat efisiensi prototipe dibandingkan dengan uji model.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus *scale-up* lama atau menambahkan angka kenaikan efisiensi tetap tanpa menghitung perbedaan Reynolds dan kekasaran permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Metode pengukuran debit lapangan (IEC 60041)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teknik pengukuran debit aliran besar pada pipa pesat yang tidak mudah diukur dengan meteran konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode pengukuran debit lapangan sesuai panjang pipa, kepala air, dan akses pemasangan.</p>
  <h4>Poin bahasan</h4><p>Metode *pressure-time* (Gibson); metode *ultrasonic transit-time* multi-lintasan; metode *current meter* (baling-baling); metode *dilution* (tracer garam/pewarna); metode termodinamik (untuk head tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian debit $u_Q$ ($\%$); panjang lurus minimum pipa $L_{\min}$; selisih suhu air $\Delta T$ pada metode termodinamik ($\text{mK}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi metode: (1) untuk head tinggi ($H > 100\ \text{m}$) pertimbangkan metode termodinamik; (2) untuk pipa baja lurus panjang gunakan *ultrasonic* atau *pressure-time*; (3) pastikan kalibrasi seluruh sensor tekanan dan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin head tinggi $H = 200\ \text{m}$, kenaikan suhu air akibat seluruh rugi hidraulik ($10\%$ rugi) kira-kira $\Delta T \approx (0{,}10 \times 9{,}81 \times 200)/4184 \approx 0{,}047\ ^\circ\text{C}$ ($47\ \text{mK}$), yang terukur oleh sensor termodinamik presisi tinggi tanpa perlu mengukur debit! Latihan: hitung $\Delta T$ untuk $H = 50\ \text{m}$ dan jelaskan mengapa metode termodinamik kurang akurat pada head rendah. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Detail pemasangan transduser ultrasonik multi-jalur mengikuti pedoman spesifik IEC 60041.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi daya poros dan efisiensi lapangan setelah komisioning.</p>
  <h4>Kesalahan umum</h4><p>Memasang pengukur aliran tepat di belakang belokan atau katup kupu-kupu tanpa jarak penstabilan aliran lurus.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran head bersih, daya listrik, dan efisiensi indeks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan instrumen pengukuran head bersih dan konsep *index test* untuk optimasi *cam curve* turbin Kaplan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pengujian efisiensi absolut dan uji indeks relatif di lapangan.</p>
  <h4>Poin bahasan</h4><p>Penempatan tap piezometer tekanan pada dinding *spiral case* dan *tailrace*; koreksi tinggi tekan kecepatan $v^2/(2g)$; metode *Winter–Kennedy* untuk debit relatif; *index test* untuk kalibrasi sudut bilah Kaplan.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi spesifik aktual $E = \frac{p_1 - p_2}{\rho} + \frac{v_1^2 - v_2^2}{2} + g(z_1 - z_2)$; indeks debit $Q = K \sqrt{\Delta p_{\text{WK}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *index test*: (1) pasang tap *Winter–Kennedy* di rumah keong; (2) pada Kaplan, kunci sudut bilah lalu sapu bukaan *guide vane*; (3) ulangi untuk beberapa sudut bilah; (4) bentuk kurva sampul (*envelope*) untuk memprogram *cam curve* optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Melalui *index test* lapangan, banyak PLTA Kaplan menemukan *cam curve* bawaan pabrik meleset beberapa derajat dan berhasil menaikkan efisiensi rata-rata $0{,}5$–$1{,}5\%$ tanpa modifikasi perangkat keras apa pun. Latihan: sebutkan mengapa uji indeks tidak dapat menggantikan uji debit absolut untuk penalti garansi. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Kelas akurasi transformator arus (CT) dan tegangan (PT) mengacu pada standar teknik elektro.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pengoperasian *double-regulated* Kaplan (Bab 9) dan pemantauan degradasi (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan tinggi kecepatan antara pipa masuk dan *tailrace* saat menghitung head bersih aktual.</p>
  </details>
  <details>
  <summary><h3>F. Analisis ketidakpastian dan interpretasi batas garansi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pita kesalahan pengukuran agar keputusan lulus atau gagal garansi bersifat adil secara teknis dan hukum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan ketidakpastian acak dan sistematik ke dalam ketidakpastian total efisiensi turbin.</p>
  <h4>Poin bahasan</h4><p>Perambatan ketidakpastian akar jumlah kuadrat (*root-sum-square* / RSS); perbedaan zona toleransi/pita pengukuran pada kontrak; perlakuan hasil uji di sekitar nilai garansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian gabungan $u_\eta = \sqrt{u_P^2 + u_Q^2 + u_H^2 + u_\rho^2}$ ($\%$); selisih efisiensi terukur vs garansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung ketidakpastian tiap besaran utama; (2) gabungkan dengan RSS; (3) laporkan hasil lengkap beserta pita ketidakpastian $\eta \pm u_\eta$ (misal $91{,}2\% \pm 1{,}1\%$); (4) terapkan klausul penerimaan kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ketidakpastian pengukuran daya listrik $u_P = 0{,}5\%$, debit $u_Q = 1{,}2\%$, dan head $u_H = 0{,}4\%$, maka ketidakpastian gabungan efisiensi adalah $u_\eta = \sqrt{0{,}5^2 + 1{,}2^2 + 0{,}4^2} = 1{,}36\%$. Latihan: hitung $u_\eta$ baru bila $u_Q$ diperbaiki menjadi $0{,}6\%$. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Aturan denda (*liquidated damages*) atau bonus efisiensi ditentukan oleh dokumen kontrak komersial, bukan standar IEC.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi performa sebelum beralih ke pemeliharaan jangka panjang di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan mesin gagal memenuhi garansi $91{,}0\%$ hanya karena hasil ukur menunjukkan $90{,}7\%$ tanpa memperhitungkan pita ketidakpastian $\pm 1{,}0\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Operasi, Pemeliharaan Prediktif, dan Rehabilitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemeliharaan berbasis kondisi, pemantauan keausan komponen kritis, dan evaluasi umur sisa turbin air.</p>
  <details>
  <summary><h3>A. Pemantauan kondisi: getaran, suhu bantalan, dan akustik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun parameter pemantauan waktu nyata (*online monitoring*) untuk mendeteksi anomali sejak dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih sensor dan tren indikator utama kesehatan mekanis serta hidraulik turbin air.</p>
  <h4>Poin bahasan</h4><p>Sensor *proximity probe* untuk getaran poros; *accelerometer* pada *bearing housing*; sensor suhu RTD bantalan dan oli; pemantauan suara akustik kavitasi dan *partial discharge* generator.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas getaran poros relatif ($\mu\text{m}$ pk-pk); kenaikan suhu bantalan $\Delta T$ ($^\circ\text{C}$); frekuensi peringatan (*alarm*) vs pemutus (*trip*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemantauan: (1) catat kondisi dasar (*baseline*) setelah komisioning; (2) pantau tren mingguan/bulanan terhadap titik beban yang sama; (3) picu inspeksi terarah bila tren meningkat melampaui ambang peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan suhu *thrust bearing* sebesar $6^\circ\text{C}$ secara bertahap selama tiga bulan pada debit air pendingin tetap mengindikasikan pengotoran *oil cooler* atau awal penurunan film pelumas. Latihan: susun daftar empat sensor utama beserta lokasi pasangnya pada turbin Francis poros vertikal. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi analisis spektrum getaran dan *orbit plot* secara mendalam dirujuk ke Buku 81.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aspek pemantauan operasional dari *rough zone* (Bab 14) dan kavitasi (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Hanya bereaksi saat sensor *trip* memadamkan pembangkit alih-alih menganalisis tren kenaikan getaran jauh sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Keausan celah seal labirin dan kehilangan efisiensi volumetrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pelebaran celah *wear ring* pada turbin reaksi serta dampak ekonominya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi kehilangan energi akibat meningkatnya kebocoran *wear ring* dan menentukan waktu perbaikan optimal.</p>
  <h4>Poin bahasan</h4><p>Celah awal desain vs batas keausan maksimum; abrasi pasir silika pada *crown* dan *band seal*; peningkatan tekanan pada penutup atas (*head cover*); pelapisan ulang material tahan aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah radial $c_r$ ($\text{mm}$); laju kebocoran $Q_{\text{bocor}} \propto c_r \sqrt{\Delta p}$; penurunan efisiensi volumetrik $\Delta \eta_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi *wear ring*: (1) ukur celah di empat kuadran ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) dengan *feeler gauge*; (2) hitung rasio terhadap celah awal; (3) hitung nilai ekonomi energi yang hilang per tahun untuk menjustifikasi penggantian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Francis $20\ \text{MW}$, pelebaran celah *wear ring* yang menyebabkan tambahan kebocoran $1{,}5\%$ menurunkan produksi tahunan sekitar $1{,}3\ \text{GWh}$ (dengan faktor kapasitas $50\%$). Latihan: hitung pengembalian investasi bila perbaikan *wear ring* menghabiskan biaya setara $0{,}8\ \text{GWh}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Desain profil gigi labirin spesifik bergantung pada pabrikan runner dan tekanan operasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dekomposisi efisiensi volumetrik Bab 1 dengan jadwal *overhaul*.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan celah *wear ring* melebar tidak seragam hingga menimbulkan ketidakstabilan gaya radial dan gesekan rotor ke stator.</p>
  </details>
  <details>
  <summary><h3>C. Perawatan nosel, spear, dan mangkuk pada turbin Pelton</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan inspeksi khas turbin head tinggi yang rentan terhadap abrasi partikel padat berkecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keausan ujung jarum *spear*, cincin dudukan nosel, dan punggung pemisah (*splitter*) mangkuk Pelton.</p>
  <h4>Poin bahasan</h4><p>Erosi *splitter* yang membelokkan pancaran dan menurunkan efisiensi; keretakan lelah pada akar pangkal mangkuk (*bucket root*); penumpulan tepi nosel yang menyebabkan pancaran menyebar (*jet dispersion*).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar tumpul *splitter* $b_s$ ($\text{mm}$); uji tak merusak (*NDT*) *magnetic particle* atau *dye penetrant* pada akar mangkuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inspeksi Pelton: (1) bersihkan mangkuk dan uji *NDT* seluruh akar mangkuk; (2) ukur lebar keausan *splitter* dengan mal profil; (3) periksa kesimetrisan pancaran dan kondisi cincin dudukan *spear*.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan lebar tumpul *splitter* mangkuk Pelton akibat pasir halus dapat memangkas efisiensi hidraulik sebesar $1$–$3\%$ secara diam-diam. Perbaikan profil *splitter* sesuai mal asli pabrikan sering mengembalikan efisiensi secara instan. Latihan: sebutkan mengapa retak kecil di akar mangkuk Pelton lebih berbahaya dibanding lubang *pitting* kecil di belakang mangkuk. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Prosedur *casting* dan pengelasan paduan khusus mangkuk Pelton dilaksanakan di fasilitas bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan konstruksi mangkuk Pelton pada Bab 5–6 dan isu sedimen di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki *splitter* secara manual menggunakan gerinda tanpa mal profil sehingga bentuk kedua sisi mangkuk menjadi asimetris.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi segel poros utama dan sistem pelumasan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas pembatas air di sekitar poros dan keandalan pelumas selama operasi terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip *mechanical seal* dan *carbon ring seal* serta memeriksa kualitas oli bantalan.</p>
  <h4>Poin bahasan</h4><p>Sistem air pembersih bertekanan untuk *shaft seal* pada sungai berlumpur; analisis laboratorium oli berkala (viskositas, kadar air, partikel logam); pencegahan kebocoran oli ke aliran sungai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar air oli ($\text{ppm}$); batas kebersihan partikel ISO 4406; kebocoran air segel terkontrol ($\text{L/menit}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perawatan: (1) ambil sampel oli berkala dari titik representatif; (2) ganti filter sebelum perbedaan tekanan naik tinggi; (3) periksa keausan *sleeve* poros pada lokasi kontak segel.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandungan air di atas $200$–$500\ \text{ppm}$ dalam oli *thrust bearing* dapat menurunkan kekuatan film pelumas secara drastis dan mempercepat korosi komponen bantalan. Latihan: jelaskan risiko lingkungan bila segel hub sudu turbin Kaplan mengalami kebocoran oli. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Pengolahan limbah oli bekas mengikuti regulasi lingkungan hidup nasional yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain mekanis Bab 13 dengan kepatuhan lingkungan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat saluran pembuangan bocoran air pada *packing gland* tradisional sehingga poros terbakar akibat gesekan kering.</p>
  </details>
  <details>
  <summary><h3>E. Rehabilitasi, uprating, dan penggantian runner modern</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan teknis meningkatkan daya dan efisiensi PLTA tua melalui penggantian runner berbasis desain CFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi syarat teknis untuk melakukan *uprating* daya pada PLTA berusia 25–40 tahun.</p>
  <h4>Poin bahasan</h4><p>Evaluasi sisa umur struktur sipil dan pipa pesat; peningkatan efisiensi $2$–$5\%$ dengan runner CFD baru; pengecekan ulang batas termal generator, transformator, dan *draft tube*.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan efisiensi $\Delta \eta$ ($\%$); tambahan daya $\Delta P$ ($\text{MW}$); waktu pengembalian modal (*payback period*) sederhana (tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kajian *uprating*: (1) audit kondisi struktural pipa pesat, *spiral case*, dan poros; (2) bandingkan kurva *hill chart* lama vs proposal pabrikan baru; (3) hitung tambahan energi tahunan (AEP) tanpa mengubah waduk.</p>
  <h4>Contoh &amp; latihan</h4><p>PLTA Francis $50\ \text{MW}$ berusia 30 tahun dengan efisiensi $88\%$ dapat ditingkatkan menjadi $92\%$ melalui penggantian runner modern, menghasilkan tambahan daya $2{,}27\ \text{MW}$ pada debit dan head yang sama tanpa memperbesar bendungan. Latihan: sebutkan tiga komponen di luar runner yang wajib diperiksa ulang saat kapasitas daya dinaikkan $10\%$. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan studi kasus retrofit pompa dan sistem pipa secara menyeluruh tersedia pada Buku 78 dan Buku 82.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan materi pemeliharaan dengan peluang modernisasi energi di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengganti runner ke kapasitas lebih besar tanpa memeriksa kembali kapasitas pendinginan generator dan batas tekanan *water hammer* pipa pesat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Pemilihan Head dan Jenis Turbin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep dari Bab 1–17 ke dalam empat studi kasus pemilihan head, debit, jenis turbin, jumlah unit, dan batas kavitasi secara kuantitatif.</p>
  <details>
  <summary><h3>A. Kasus 1: Head tinggi (450 m) — seleksi Pelton multi-nosel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan alur pemilihan penuh untuk proyek head tinggi dengan debit sedang dan variasi musiman lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi teknis awal turbin Pelton lengkap dengan jumlah nosel, diameter pancaran, diameter pitch, dan kecepatan sinkron.</p>
  <h4>Poin bahasan</h4><p>Data masukan ($H = 450\ \text{m}, Q = 3{,}2\ \text{m}^3/\text{s}$); perhitungan daya tersedia; verifikasi $n_s$ per nosel; pemilihan konfigurasi 2 nosel untuk efisiensi beban parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>$H = 450\ \text{m}$; $Q = 3{,}2\ \text{m}^3/\text{s}$; $C_v = 0{,}98$; $\phi = 0{,}46$; $k_b = 0{,}92$; $\beta_2 = 165^\circ$; $n = 500\ \text{rpm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian: (1) hitung $c_1 = C_v\sqrt{2gH}$; (2) hitung $u = \phi c_1$ dan $\eta_h$; (3) hitung diameter tiap pancaran $d_j$ untuk 2 nosel; (4) hitung $D = 60u/(\pi n)$ dan cek rasio $D/d_j$; (5) hitung $n_s$ per nosel.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil perhitungan: $c_1 = 92{,}08\ \text{m/s}$, $u = 43{,}22\ \text{m/s}$, $w_1 = 48{,}86\ \text{m/s}$, $\eta_h = 90{,}4\%$, daya hidraulik $12{,}74\ \text{MW}$ (dari $14{,}10\ \text{MW}$ tersedia), $d_j = 148{,}7\ \text{mm}$, $D = 1{,}65\ \text{m}$, $D/d_j = 11{,}1$, dan $n_s$ (1 nosel, kW) $= 19{,}3$. Latihan: ulangi seluruh langkah untuk konfigurasi 4 nosel pada $n = 750\ \text{rpm}$. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan rugi pipa pesat detail dan analisis geoteknik lereng disederhanakan pada studi kasus konseptual ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Pelton pada Bab 5–6 dan kecepatan sinkron Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nosel besar sehingga rasio $D/d_j$ menjadi terlalu kecil dan efisiensi jatuh akibat ruang mangkuk sempit.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Head sedang (120 m) — seleksi Francis dan submergensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemilihan turbin Francis untuk PLTA head menengah lengkap dengan pemeriksaan bilangan Thoma dan elevasi runner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kecepatan spesifik, daya keluaran, dan kebutuhan penggalian *submergence* $H_s$ pada turbin Francis.</p>
  <h4>Poin bahasan</h4><p>Data masukan ($H = 120\ \text{m}, Q = 25\ \text{m}^3/\text{s}$); pemilihan kecepatan sinkron 50 Hz; perhitungan $n_q$, $n_s$, dan $\Omega_s$; evaluasi $H_{s,\max}$ pada elevasi permukaan laut vs dataran tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$H = 120\ \text{m}$; $Q = 25\ \text{m}^3/\text{s}$; $n = 375\ \text{rpm}$; $\eta_t = 0{,}90$; $\sigma_c = 0{,}085$; $H_{\text{atm}} = 10{,}35\ \text{m}$; $H_v = 0{,}24\ \text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian: (1) hitung daya poros $P$; (2) hitung $n_q$, $n_s$, dan $\Omega_s$; (3) konfirmasi wilayah Francis; (4) hitung $H_{s,\max} = H_{\text{atm}} - H_v - \sigma_c H$; (5) bandingkan opsi 1 vs 2 unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil perhitungan: $P = 26{,}44\ \text{MW}$, $n_q = 51{,}7$, $n_s = 153{,}5$, $\Omega_s = 0{,}977$ (zona Francis ideal), dan $H_{s,\max} = -0{,}09\ \text{m}$ (runner perlu diletakkan sedikit di bawah muka air *tailrace* minimum). Latihan: hitung ulang $H_{s,\max}$ bila elevasi lokasi berada di pegunungan ($H_{\text{atm}} = 8{,}62\ \text{m}$). (Sumber: [S-2] Çengel &amp; Cimbala, 2018).</p>
  <h4>Batas Cakupan</h4><p>Biaya struktur penggalian beton tidak dihitung dalam nilai rupiah/dolar spesifik lokasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Francis Bab 7–8, kavitasi Bab 12, dan optimasi *submergence* Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada $H_{s,\max}$ sehingga salah menempatkan runner di atas muka air *tailrace*.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Head rendah (18 m) — seleksi Kaplan dan draft tube</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus PLTA aliran sungai (*run-of-river*) berhead rendah dan berdebit besar menggunakan turbin Kaplan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung parameter Kaplan, memeriksa *submergence* wajib, dan menilai pentingnya efisiensi draft tube.</p>
  <h4>Poin bahasan</h4><p>Data masukan ($H = 18\ \text{m}, Q = 90\ \text{m}^3/\text{s}$); perbandingan Kaplan vs Propeller tetap; perhitungan $n_q$, $n_s$, $\Omega_s$; perhitungan $H_{s,\max}$ dengan $\sigma_c = 0{,}48$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H = 18\ \text{m}$; $Q = 90\ \text{m}^3/\text{s}$; $n = 150\ \text{rpm}$; $\eta_t = 0{,}91$; $\sigma_c = 0{,}48$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian: (1) hitung daya poros $P$; (2) hitung $n_q$, $n_s$, $\Omega_s$; (3) evaluasi $H_{s,\max}$; (4) bandingkan proporsi pemulihan energi draft tube terhadap head bersih $18\ \text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil perhitungan: $P = 14{,}44\ \text{MW}$, $n_q = 162{,}8$, $n_s = 486{,}1$, dan $\Omega_s = 3{,}076$ (zona Kaplan). Dengan $\sigma_c = 0{,}48$, diperoleh $H_{s,\max} = 10{,}35 - 0{,}24 - 0{,}48 \times 18 = 1{,}47\ \text{m}$. Latihan: evaluasi dua unit masing-masing $45\ \text{m}^3/\text{s}$ dan bandingkan perubahan $n$ yang memungkinkan. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Analisis banjir dan pintu pelimpah bendung gerak (*weir*) diserahkan kepada Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori Kaplan Bab 9–10, draft tube Bab 11, dan FDC aliran sungai Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin Propeller sudu tetap untuk sungai yang debit kemaraunya turun hingga $30\%$ dari debit desain.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Zona abu-abu (tumpang tindih Pelton–Francis & Francis–Kaplan)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dilema pemilihan di wilayah batas tumpang tindih dengan menggunakan kriteria multi-faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat matriks keputusan berbobot saat dua jenis turbin sama-sama masuk rentang head secara teknis.</p>
  <h4>Poin bahasan</h4><p>Batas Pelton–Francis ($\approx 250$–$400\ \text{m}$) dan batas Francis–Kaplan ($\approx 30$–$55\ \text{m}$); faktor penentu: kandungan sedimen, fluktuasi debit/head, biaya sipil, dan pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot $S_j = \sum w_i s_{ij}$, dengan bobot $\sum w_i = 1{,}0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) tetapkan kriteria utama (sedimen, profil debit, biaya awal, kavitasi, akses perawatan); (2) beri bobot sesuai karakteristik sungai; (3) nilai kedua kandidat secara objektif berbasis data kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sungai pegunungan berhead $300\ \text{m}$ dengan debit kemarau turun hingga $20\%$ dan kandungan pasir kuarsa tinggi, turbin Pelton umumnya mengungguli Francis meskipun kedua jenis turbin layak dari sisi head semata. Latihan: susun matriks keputusan berbobot untuk kasus sungai berhead $45\ \text{m}$ dengan fluktuasi musiman tinggi. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Pembobotan finansial NPV rinci bergantung pada tarif jual listrik lokal dan tingkat diskonto proyek.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh perbandingan lintas tipe di Bab 4, 6, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan zona abu-abu hanya berdasarkan harga pembelian mesin terendah tanpa menilai biaya perawatan sedimen dan kehilangan energi beban parsial.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan alur keputusan seleksi satu halaman (checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur sistematis akhir dari data mentah hidrologi hingga spesifikasi awal turbin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti daftar periksa berurutan untuk meninjau atau menyusun kajian pemilihan turbin air baru.</p>
  <h4>Poin bahasan</h4><p>Langkah berurutan: data head bersih & FDC $\to$ pemilihan jumlah unit $\to$ seleksi tipe berdasarkan $H, Q, n_q$ $\to$ kecepatan sinkron & *submergence* $\to$ evaluasi transien & standar uji IEC.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kelulusan gerbang: $H_n$, $Q_d$, $n_q$, $k_u$, $\sigma_{\text{inst}} > \sigma_c$, $T_w$, dan standar IEC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit cepat: periksa tujuh gerbang wajib sebelum menerbitkan *request for proposal* (RFP) kepada pabrikan turbin air.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist ini mencegah tiga kesalahan paling mahal pada proyek PLTA: kapasitas terpasang terlalu besar, *submergence* kurang dalam, dan ketiadaan pengaman *water hammer*. Latihan: terapkan checklist ini untuk meninjau satu proyek PLTMH di sekitar wilayah Indonesia. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian kelayakan resmi (*bankable feasibility study*) dan desain rinci bersertifikat.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis penutup sebelum membahas isu lingkungan, sedimen, dan masa depan PLTA pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung meminta penawaran harga pabrikan tanpa menyerahkan kurva FDC, elevasi lokasi, dan analisis kualitas air/sedimen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sedimen, Keberlanjutan Lingkungan, dan Masa Depan Turbin Air</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membahas tantangan abrasi sedimen sungai tropis, desain turbin ramah ikan, penyimpanan energi pompa-turbin (*pumped storage*), dan fleksibilitas jaringan energi terbarukan.</p>
  <details>
  <summary><h3>A. Abrasi sedimen sungai tropis dan mitigasi kantong lumpur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pasir kuarsa terhadap umur komponen turbin air di wilayah bercurah hujan tinggi seperti Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan konsentrasi sedimen dan ukuran butir dengan strategi pencegahan abrasi mekanis.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi sedimen tersuspensi (SSC dalam $\text{mg/L}$ atau $\text{ppm}$); kekerasan Mohs mineral kuarsa; mekanisme abrasi *micro-cutting* dan *impact*; sinergi buruk sedimen–kavitasi; peran *desilting basin* dan pelapis HVOF.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsentrasi sedimen $C_s$ ($\text{ppm}$); ukuran partikel kritis $d_{50}$ ($\mu\text{m}$); laju abrasi relatif sebanding $C_s \cdot v^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) lakukan sampling sedimen sepanjang musim hujan; (2) rancang *desilting basin* untuk menyaring partikel $> 150$–$250\ \mu\text{m}$; (3) terapkan pelapisan *tungsten carbide* (HVOF) pada *guide vane*, *wear ring*, atau nosel Pelton.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena kecepatan relatif di dalam nosel Pelton dan *guide vane* Francis sangat tinggi, bahkan peningkatan kecil pada $C_s$ kuarsa mempercepat erosi secara drastis. Latihan: jelaskan mengapa turbin head tinggi wajib dilengkapi prosedur penghentian darurat (*shutdown*) saat banjir berlumpur ekstrem. (Sumber: [S-6] IEC 60609-1:2004).</p>
  <h4>Batas Cakupan</h4><p>Perancangan hidrolika sipil bak pengendap lumpur (*settling basin*) berada pada bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pemeliharaan celah dan nosel pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan turbin pada debit banjir berlumpur pekat demi mengejar produksi jangka pendek, yang justru merusak runner dalam hitungan hari.</p>
  </details>
  <details>
  <summary><h3>B. Desain turbin ramah ikan (fish-friendly) dan aliran ekologis</h3></summary>
  <p><strong>Catatan:</strong> Meninjau modifikasi hidraulik dan aturan operasi untuk menjaga kelestarian ekosistem sungai di sekitar PLTA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penyebab utama cedera ikan saat melintasi turbin dan langkah desain untuk meminimalkannya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme cedera: benturan tepi depan sudu (*blade strike*), perubahan tekanan cepat (*barotrauma*), tegangan geser tinggi, dan kavitasi; tepi masuk tebal membulat; pengurangan jumlah sudu; *environmental flow* (*e-flow*).</p>
  <h4>Definisi &amp; notasi</h4><p>Debit ekologis minimum $Q_{\text{eco}}$ ($\text{m}^3/\text{s}$); kecepatan perubahan tekanan $dp/dt$; celah bebas antara ujung sudu dan *ring*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pertimbangan lingkungan: (1) tetapkan $Q_{\text{eco}}$ dari studi ekologi lokal; (2) evaluasi *fish ladder* atau *bypass*; (3) pada PLTA head rendah evaluasi geometri sudu *fish-friendly* seperti desain Alden atau modifikasi Kaplan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan *environmental flow* misalnya $10$–$15\%$ debit rata-rata tahunan mengurangi energi tersedia namun wajib dipatuhi untuk menjaga habitat hilir. Latihan: sebutkan mengapa turbin berhead rendah dan kecepatan putar lambat cenderung lebih ramah ikan dibandingkan unit berhead tinggi berputar cepat. (Sumber: [S-5] IEC 62006:2010).</p>
  <h4>Batas Cakupan</h4><p>Kajian analisis dampak lingkungan (AMDAL) dan ekologi ikan spesifik mengikuti regulasi lingkungan hidup setempat.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan optimasi murni hidraulik (Bab 18) dengan keberlanjutan jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menyusun proyeksi energi tahunan (AEP) dari seluruh debit sungai tanpa menyisihkan debit ekologis minimum yang diwajibkan regulasi.</p>
  </details>
  <details>
  <summary><h3>C. Pumped-storage hydropower (PSH) dan pompa-turbin reversibel</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peran PLTA pompa (*pumped storage*) sebagai baterai mekanis raksasa untuk menyeimbangkan tenaga surya dan angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prinsip operasi ganda mode turbin dan mode pompa serta efisiensi siklus penuh (*round-trip efficiency*).</p>
  <h4>Poin bahasan</h4><p>Konsep dua waduk (atas dan bawah); unit pompa-turbin Francis reversibel vs konfigurasi *ternary*; siklus simpan-lepas energi; *round-trip efficiency* tipikal $70$–$80\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi siklus penuh $\eta_{\text{RT}} = \eta_{\text{pompa}} \eta_{\text{pipa,p}} \eta_{\text{turbin}} \eta_{\text{pipa,t}} \eta_{\text{listrik}}$; kapasitas energi $E = \eta_{\text{t}} \rho g V_{\text{waduk}} H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi kapasitas PSH: (1) hitung volume efektif waduk atas $V_{\text{waduk}}$; (2) hitung energi tersimpan; (3) periksa kebutuhan *submergence* yang jauh lebih dalam pada mode pompa untuk mencegah kavitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika efisiensi rata-rata mode pompa $0{,}88$, mode turbin $0{,}88$, dan faktor rugi pipa serta listrik pulang-pergi $0{,}94$, efisiensi siklus penuh adalah $0{,}88 \times 0{,}88 \times 0{,}94 = 0{,}728$ ($72{,}8\%$). Latihan: hitung volume waduk efektif minimum untuk menyimpan $1.000\ \text{MWh}$ pada head bersih $300\ \text{m}$ dengan $\eta_t = 0{,}90$. (Sumber: [S-3] IEC 60193:2019).</p>
  <h4>Batas Cakupan</h4><p>Pengujian performa spesifik pompa-turbin tercakup pula dalam IEC 60193 dan terhubung ke bahasan pompa pada Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kompetensi turbin air dengan topik pompa sentrifugal yang dimulai pada Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah turbin Francis biasa dapat langsung diputar terbalik menjadi pompa tanpa perubahan profil sudu dan *submergence* yang lebih dalam.</p>
  </details>
  <details>
  <summary><h3>D. Teknologi kecepatan variabel (variable-speed hydro)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fleksibilitas baru pada PLTA dan PSH modern berkat penggunaan konverter daya elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keuntungan efisiensi beban parsial dan respons jaringan dari turbin berkecepatan variabel.</p>
  <h4>Poin bahasan</h4><p>Arsitektur *Doubly-Fed Induction Machine* (DFIM) dan *full-size converter*; kemampuan menyesuaikan kecepatan putar agar selalu dekat *BEP* meski head berubah; peningkatan kemampuan pengaturan daya bahkan pada mode pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang variasi kecepatan $\Delta n / n_0$ (tipikal $\pm 7$–$10\%$ pada DFIM); pergeseran efisiensi beban parsial $\Delta \eta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) nilai besarnya variasi head tahunan $H_{\max}/H_{\min}$; (2) evaluasi apakah biaya tambahan konverter terbayar oleh kenaikan AEP dan layanan jaringan (*grid services*); (3) periksa interaksi harmonik dengan jaringan listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada instalasi PSH dengan variasi head besar, operasi kecepatan variabel memungkinkan daya serap mode pompa diatur secara halus mengikuti kelebihan produksi PLTS siang hari, tidak lagi hanya hidup-mati tetap. Latihan: sebutkan dua keuntungan teknis *variable-speed* untuk instalasi PLTA berhead sangat berfluktuasi. (Sumber: [S-1] Dixon &amp; Hall, 2013).</p>
  <h4>Batas Cakupan</h4><p>Desain elektronika daya inverter tegangan menengah berada pada ranah Teknik Elektro (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan kecepatan sinkron tetap yang dibahas pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasang konverter berbiaya mahal pada PLTA *run-of-river* berhead hampir konstan tanpa tambahan manfaat operasional yang sepadan.</p>
  </details>
  <details>
  <summary><h3>E. Arah inovasi digital twin dan jembatan menuju Buku 77</h3></summary>
  <p><strong>Catatan:</strong> Merangkum transformasi digital pengelolaan PLTA modern sekaligus mengantarkan pembaca ke topik pompa pada buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan peran *digital twin* berbasis sensor dan menutup batas materi turbin air sebelum beralih ke mesin penambah energi fluida (pompa).</p>
  <h4>Poin bahasan</h4><p>Konsep *digital twin* (integrasi model CFD/1D dengan data SCADA waktu nyata); pemeliharaan prediktif berbasis pembelajaran mesin; perbedaan fundamental turbin (ekstraksi energi fluida) vs pompa (penambahan energi fluida).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter antarmuka: tanda daya poros (positif keluar vs positif masuk), arah gradien head ($H$ turun vs $H$ naik), dan parameter *NPSH* sebagai pasangan pompa dari bilangan Thoma $\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur transisi konseptual: balikkan arah transfer energi dan segitiga kecepatan dari Bab 2–3 untuk memasuki teori pompa sentrifugal dan perpindahan positif pada Buku 77.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada turbin air kita memakai koefisien Thoma $\sigma$ dan $H_s$ untuk mencegah kavitasi di sisi keluar runner, maka pada pompa di Buku 77 kita akan menggunakan *NPSH available* dan *NPSH required* di sisi isap impeler. Latihan: tuliskan tiga analogi langsung antara turbin Francis dan pompa sentrifugal. (Sumber: [S-4] IEC 60041:1991).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim pemodelan AI generik dapat menggantikan inspeksi fisik *dewatering* dan standar keselamatan IEC.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 76 secara utuh dan membuka estafet ke Buku 77 (*Pompa Sentrifugal dan Perpindahan Positif*).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem *digital twin* tetap akurat tanpa kalibrasi ulang secara periodik menggunakan data uji lapangan aktual.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Primer</h2></summary>
<ol>
  <li><strong>[S-1]</strong> Dixon, S. L., &amp; Hall, C. (2013). <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (edisi ke-7). Butterworth-Heinemann / Elsevier. ISBN-13: 978-0-12-415954-9. <a href="https://shop.elsevier.com/books/fluid-mechanics-and-thermodynamics-of-turbomachinery/dixon/978-0-12-415954-9">Elsevier</a></li>
  <li><strong>[S-2]</strong> Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (edisi ke-4). McGraw-Hill Education. ISBN-13: 978-1-259-92190-2. <a href="https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html">McGraw-Hill</a></li>
  <li><strong>[S-3]</strong> IEC. (2019). <em>IEC 60193:2019 — Hydraulic turbines, storage pumps and pump-turbines — Model acceptance tests</em> (edisi ke-3.0). International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/60951">IEC Webstore</a></li>
  <li><strong>[S-4]</strong> IEC. (1991). <em>IEC 60041:1991 — Field acceptance tests to determine the hydraulic performance of hydraulic turbines, storage pumps and pump-turbines</em> (edisi ke-3.0). International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/154">IEC Webstore</a></li>
  <li><strong>[S-5]</strong> IEC. (2010). <em>IEC 62006:2010 — Hydraulic machines — Acceptance tests of small hydroelectric installations</em> (edisi ke-1.0). International Electrotechnical Commission. <a href="https://webstore.iec.ch/en/publication/6286">IEC Webstore</a></li>
  <li><strong>[S-6]</strong> IEC. (2004). <em>IEC 60609-1:2004 — Hydraulic turbines, storage pumps and pump-turbines — Cavitation pitting evaluation — Part 1</em>. International Electrotechnical Commission. <a href="https://cdn.standards.iteh.ai/samples/8718/b2fa81517d2b4a6586f848c34edaccb0/IEC-60609-1-2004.pdf">iTeh Preview</a></li>
</ol>
</details>
