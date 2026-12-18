<h1>Blueprint Produksi Buku 24: Imunisasi dan Pencocokan Arus Kas</h1>

<strong>Bidang:</strong> 01. MATEMATIKA<br>
<strong>Cabang:</strong> 07. Matematika Keuangan<br>
<strong>Rumpun:</strong> 05. Arus Kas Umum, Portofolio, dan Imunisasi<br>
<strong>Identitas Berkas:</strong> Blueprint Buku 24.md<br>
<strong>Sasaran Pembaca:</strong> Mahasiswa sarjana matematika, aktuaria, dan keuangan kuantitatif; aktuaris, manajer dana pensiun, manajer asuransi jiwa, dan treasury bank.<br>
<strong>Prasyarat Utama:</strong> Kalkulus diferensial-integral, aljabar linear, pemrograman linear dasar, valuasi obligasi, durasi dan konveksitas (Blueprint Buku 22), serta struktur jangka suku bunga spot/forward (Blueprint Buku 23).<br>
<strong>Ringkasan Struktur:</strong> 20 Bab, 103 Subbab (5-6 subbab per bab; bervariasi antarbab).<br>
<strong>Tanggal Penyusunan / Upgrade:</strong> 2026-12-19

<p><strong>Tujuan Umum Buku:</strong> Buku ini membangun penguasaan komprehensif tentang manajemen aset-liabilitas (ALM) dan perlindungan arus kas terhadap risiko suku bunga melalui imunisasi kewajiban tunggal, teorema imunisasi Redington (1952), rebalancing dinamis, imunisasi penuh (absolute immunization), imunisasi Fisher-Weil berbasis kurva spot, risiko dispersi Fong-Vasicek (M-squared), imunisasi Key-Rate Duration, pencocokan arus kas (cash-flow matching / dedication) dengan optimasi Linear Programming dan MILP, horizon matching, defeasance korporasi, bond ladder, serta Liability-Driven Investing (LDI).</p>

<p><strong>Batas Cakupan Lintas Buku dalam Rumpun 05:</strong> Pengukuran NPV/IRR proyek dibahas pada Blueprint Buku 19, pengembalian portofolio MWR/TWR pada Blueprint Buku 20, teori portofolio mean-variance/CAPM pada Blueprint Buku 21, derivasi durasi dan konveksitas pada Blueprint Buku 22, serta konstruksi kurva spot/forward pada Blueprint Buku 23. Instrumen derivatif suku bunga secara mendalam (forward, futures, swap, dan opsi) dimulai pada Cabang 06 (Blueprint Buku 25).</p>

<p><strong>Konvensi Notasi Utama:</strong> Aset $A(y)$, liabilitas $L(y)$, surplus $S(y) = A(y) - L(y)$, arus kas bersih $N_t = A_t - L_t$, durasi Macaulay $D_{\text{Mac}}$, durasi Fisher-Weil $D_{\text{FW}}$, konveksitas $C_{\text{mod}}$, indeks dispersi Fong-Vasicek $M^2$, Key-Rate Dollar Value $KR01$, saldo kas sisa $B_t$, suku bunga reinvestasi kas $r_{\text{kas}}$, serta harga bayangan (shadow price) $\lambda_t$.</p>

<h2>Daftar Bab Buku 24</h2>

<details>
<summary><h2>Bab 1: Dasar Risiko Aset-Liabilitas dan Tujuan Imunisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep manajemen aset-liabilitas (ALM), eksposur nilai bersih (surplus) terhadap suku bunga, serta motivasi strategi imunisasi.</p>
  <details>
  <summary><h3>A. Konsep surplus dan risiko suku bunga pada neraca institusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan definisi surplus $s(y) = a(y) - l(y)$ dan mengapa nilai aset serta liabilitas bergerak tidak seimbang ketika suku bunga berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi surplus $S(y) = A(y) - L(y)$ dan mengapa nilai aset serta liabilitas bergerak tidak seimbang ketika suku bunga berubah. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Nilai sekarang aset $A(y)$. Nilai sekarang liabilitas $L(y)$. Surplus $S(y) = A(y) - L(y)$. Rasio pendanaan (funding ratio) $A(y)/L(y)$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(y) = A(y) - L(y) = \sum_{t} (A_t - L_t)(1+y)^{-t}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan nilai bersih $S(y_0 + \Delta y) - S(y_0)$ pada pergeseran suku bunga paralel naik dan turun sebesar $\pm 100$ bps. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kewajiban Rp1.000 juta di tahun ke-5 pada $y=6\%$ bernilai sekarang $L = \text{Rp}0.7473$ juta. Jika aset memiliki durasi berbeda, perubahan $\Delta y = +100$ bps dapat menggerus surplus secara signifikan. Latihan: Hitung funding ratio jika aset awal bernilai Rp780 juta.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada risiko suku bunga bebas gagal bayar; risiko mortalitas asuransi dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan seluruh Bab 2-20 Blueprint Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengelola aset hanya untuk mengejar imbal hasil tertinggi tanpa memperhatikan profil arus kas liabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Trade-off price risk dan reinvestment risk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan mekanisme saling meniadakan antara perubahan harga pasar obligasi dan perubahan hasil reinvestasi kupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mekanisme saling meniadakan antara perubahan harga pasar obligasi dan perubahan hasil reinvestasi kupon. [S1] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Price risk (mendominasi bila $D_{\text{Mac}} > H$). Reinvestment risk (mendominasi bila $D_{\text{Mac}} \lt H$). Kenaikan yield: harga turun, reinvestasi naik. Penurunan yield: harga naik, reinvestasi turun. [S1] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Kekayaan akhir pada horizon $H$: $W(H; y) = A(y_0)(1+y)^H$. [S1] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai akumulasi kekayaan akhir pada tiga skenario suku bunga ($y_0-100$, $y_0$, $y_0+100$ bps) untuk mengidentifikasi risiko mana yang dominan. [S1] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi kupon 10 tahun yang disimpan hanya 2 tahun sangat rentan terhadap price risk; sebaliknya, obligasi 1 tahun untuk liabilitas 10 tahun rentan terhadap reinvestment risk. Latihan: Tentukan risiko dominan pada horizon 5 tahun untuk zero-coupon 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Pada obligasi zero-coupon yang jatuh tempo tepat di $H$, kedua risiko bernilai nol.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali teori horizon impas Buku 22 Bab 2F menuju imunisasi penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira obligasi bebas risiko gagal bayar otomatis bebas dari risiko suku bunga.</p>
  </details>
  <details>
  <summary><h3>C. Tiga keluarga strategi lindung nilai liabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan secara ringkas pencocokan arus kas (cash-flow matching), imunisasi (duration/convexity matching), dan horizon matching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara ringkas pencocokan arus kas (cash-flow matching), imunisasi (duration/convexity matching), dan horizon matching. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Cash-flow matching (dedication): risiko suku bunga nol. Imunisasi Redington/Fisher-Weil: lindung nilai berbasis sensitivitas. Horizon matching (kombinasi keduanya). Trade-off biaya, ketersediaan instrumen, dan fleksibilitas. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum perlindungan: Dedication (statis eksak) vs. Imunisasi (dinamis berbasis turunan). [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih strategi sesuai ketersediaan obligasi di pasar, ukuran portofolio, serta kesediaan melakukan rebalancing berkala. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dana pensiun dengan kewajiban tetap 3 tahun ke depan dapat memakai cash-flow matching penuh, sedangkan kewajiban 20-30 tahun sering diimunisasi karena terbatasnya obligasi jangka sangat panjang. Latihan: Sebutkan satu kelebihan dan satu kekurangan masing-masing strategi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kuantitatif lengkap diselesaikan pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memberi peta navigasi seluruh buku sejak bab pertama.</p>
  <h4>Kesalahan umum</h4><p>Memilih imunisasi Redington tanpa mempertimbangkan biaya transaksi rebalancing berkala.</p>
  </details>
  <details>
  <summary><h3>D. Definisi formal imunisasi lokal vs. imunisasi penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan imunisasi redington (lokal terhadap pergeseran paralel kecil) dari imunisasi penuh (global terhadap pergeseran paralel berapa pun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan imunisasi Redington (lokal terhadap pergeseran paralel kecil) dari imunisasi penuh (global terhadap pergeseran paralel berapa pun). [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Imunisasi lokal: $S(y_0 + \Delta y) \ge S(y_0)$ untuk $|\Delta y|$ kecil. Imunisasi penuh (absolute immunization): $S(y) \ge 0$ untuk seluruh $y > 0$. Syarat orde satu dan orde dua. Konsep titik minimum lokal surplus. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Lokal: $S(y_0)=0$, $S'(y_0)=0$, $S''(y_0)>0$. Penuh: $S(y) \ge 0$ untuk semua $y > 0$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanda $S(y)$ pada selang lebar (misalnya $y \in [0,01; 0,20]$) untuk memverifikasi apakah imunisasi bersifat lokal atau global. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Strategi barbell dua zero-coupon (2 th dan 8 th) terhadap liabilitas tunggal 5 th memenuhi imunisasi penuh untuk pergeseran paralel sekali apa pun besarnya. Latihan: Gambarkan sketsa kurva $S(y)$ berbentuk huruf U di sekitar $y_0$.</p>
  <h4>Batas Cakupan</h4><p>Kedua definisi ini tetap mengasumsikan pergeseran paralel di awal periode.</p>
  <h4>Keterkaitan</h4><p>Memperjelas klasifikasi yang akan dibuktikan di Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan imunisasi lokal Redington dengan kekebalan mutlak terhadap guncangan suku bunga besar.</p>
  </details>
  <details>
  <summary><h3>E. Peran aktuaris, manajer dana pensiun, dan treasury bank</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan bagaimana ketiga institusi utama menggunakan imunisasi dan pencocokan arus kas dalam praktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana ketiga institusi utama menggunakan imunisasi dan pencocokan arus kas dalam praktik. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Asuransi jiwa: anuitas tetap dan klaim masa depan. Dana pensiun manfaat pasti (DB pension plan). Treasury bank: asset-liability gap management. Kewajiban regulasi kecukupan modal. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Gap durasi ekuitas: $D_{\text{gap}} = D_A - \frac{L}{A} D_L$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi struktur jatuh tempo kewajiban inti masing-masing institusi sebelum menentukan tolok ukur durasi aset. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perusahaan asuransi jiwa kerap memiliki durasi liabilitas 12-18 tahun sehingga secara struktural memerlukan obligasi tenor panjang atau swap receiver untuk menutup gap negatif. Latihan: Hitung $D_{\text{gap}}$ bila $A=100, L=90, D_A=6, D_L=10$.</p>
  <h4>Batas Cakupan</h4><p>Regulasi lokal (seperti OJK/Solvency II) memengaruhi cara perhitungan tingkat diskonto liabilitas.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks dunia nyata di balik seluruh persamaan matematika buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio $L/A$ (leverage) saat menghitung durasi aset yang diperlukan untuk imunisasi surplus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Imunisasi Kewajiban Tunggal (Single-Liability Immunization)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan syarat perlu dan cukup untuk melindungi satu pembayaran kewajiban tetap di masa depan terhadap perubahan suku bunga.</p>
  <details>
  <summary><h3>A. Tiga syarat standar imunisasi kewajiban tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan secara formal ketiga syarat agar nilai sekarang portofolio aset tetap cukup melunasi kewajiban $l$ pada waktu $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara formal ketiga syarat agar nilai sekarang portofolio aset tetap cukup melunasi kewajiban $L$ pada waktu $T$. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Syarat 1 (nilai): $PV_A(y_0) = PV_L(y_0)$. Syarat 2 (durasi): $D_{\text{Mac}, A}(y_0) = T$ (atau $D_{\text{mod}, A} = D_{\text{mod}, L}$). Syarat 3 (konveksitas): $C_A(y_0) > C_L(y_0)$. Syarat ekuivalen dalam turunan $S$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$A(y_0) = L(y_0)$, $A'(y_0) = L'(y_0)$, dan $A''(y_0) > L''(y_0)$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan linear dua variabel untuk dua obligasi guna memenuhi Syarat 1 dan 2, lalu periksa ketidaksamaan Syarat 3. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $L = \text{Rp}1\text{ miliar}$ di $T=5$ th pada $y=6\%$, $PV_L = \text{Rp}0.7473$ juta dan $C_{\text{mod}, L} = 5(6)/1,06^2 = 26,6999$ th$^2$. Latihan: Periksa apakah zero-coupon 5 th tunggal memenuhi Syarat 1-2 tetapi memiliki $C_A = C_L$.</p>
  <h4>Batas Cakupan</h4><p>Bila $C_A = C_L$ dengan dua aset berbeda dari $L$, periksa turunan orde lebih tinggi; untuk satu zero-coupon tepat di $T$, arus kas cocok eksak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar konstruksi matematis Bab 2B-2E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan nilai sekarang dan durasi tanpa mengecek apakah konveksitas aset lebih besar.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian kalkulus Taylor orde dua atas surplus $S(y)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa ketiga syarat imunisasi menjamin $s(y_0)$ merupakan titik minimum lokal bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa ketiga syarat imunisasi menjamin $S(y_0)$ merupakan titik minimum lokal bernilai nol. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $S(y_0 + \Delta y) \approx S(y_0) + S'(y_0)\Delta y + \frac{1}{2} S''(y_0)(\Delta y)^2$. Uji turunan kedua kalkulus. Keuntungan konveksitas positif saat $\Delta y \neq 0$. Syarat agar surplus tidak pernah negatif secara lokal. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(y_0 + \Delta y) \approx 0 + 0 + \frac{1}{2}[A''(y_0) - L''(y_0)](\Delta y)^2 > 0$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa jika $A''(y_0) \lt L''(y_0)$, pergeseran kecil naik maupun turun justru membuat $S(y_0 + \Delta y) \lt 0$ (gagal imunisasi). [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $A(y_0)=L(y_0)=100$ dan $D_{\text{mod}}$ cocok tetapi $C_A - C_L = +10$, pergeseran $\Delta y = \pm 100$ bps menciptakan surplus sekitar $\frac{1}{2}(10)(0,01)^2 \times 100 = +0,05$. Latihan: Hitung estimasi defisit bila $C_A - C_L = -10$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi Taylor berlaku di sekitar $y_0$; untuk pergeseran sangat besar tetap wajib uji revaluasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keindahan analitik di balik syarat konveksitas Redington.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $S''(y_0) > 0$ menjamin tidak ada titik minimum negatif jauh dari $y_0$.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi portofolio barbell dua zero-coupon untuk imunisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelesaikan bobot pasti $(w_1, w_2)$ dan nilai nominal $(f_1, f_2)$ untuk dua obligasi zero-coupon yang mengapit jatuh tempo $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan bobot pasti $(w_1, w_2)$ dan nilai nominal $(F_1, F_2)$ untuk dua obligasi zero-coupon yang mengapit jatuh tempo $T$. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Tenor pendek $t_1 \lt T$ dan tenor panjang $t_2 > T$. Sistem linear bobot $w_1 + w_2 = 1$ dan $w_1 t_1 + w_2 t_2 = T$. Solusi tertutup $w_1 = \frac{t_2 - T}{t_2 - t_1}$. Verifikasi konveksitas otomatis lebih besar. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$w_1 = \frac{t_2 - T}{t_2 - t_1}$, $w_2 = \frac{T - t_1}{t_2 - t_1}$, dan $F_i = w_i PV_L (1+y_0)^{t_i}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pasangan tenor $(t_1, t_2)$ yang mengapit $T$, hitung bobot $(w_1, w_2)$, lalu ubah masing-masing menjadi nilai nominal jatuh tempo $F_i$. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $T=5$, pilih $t_1=2$ dan $t_2=8$: $w_1=w_2=0,50$. Nominal $F_1 = 0,5 \times 747,258 \times 1,06^2 = 419,810$ dan $F_2 = 0,5 \times 747,258 \times 1,06^8 = 595,508$. Latihan: Ulangi untuk $t_1=1$ dan $t_2=10$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kedua obligasi zero-coupon tersedia likuid dan bebas risiko gagal bayar.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kanonik imunisasi penuh pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi bobot sehingga nilai nominal $F_i$ disamakan alih-alih nilai sekarang $PV_i$.</p>
  </details>
  <details>
  <summary><h3>D. Bukti bahwa sebaran waktu aset lebih lebar menghasilkan konveksitas lebih besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan secara aljabar bahwa untuk dua obligasi zero-coupon yang mengapit $t$ dengan durasi sama $t$, varians waktu positif menjamin $c_a > c_l$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa untuk dua obligasi zero-coupon yang mengapit $T$ dengan durasi sama $T$, varians waktu positif menjamin $C_A > C_L$. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Konveksitas Macaulay $M_2 = \sum w_i t_i^2$. Identitas varians $\text{Var}(t) = \sum w_i (t_i - T)^2 = M_2 - T^2$. Kaitan $C_A - C_L = \frac{\text{Var}_A(t)}{(1+y)^2}$. Implikasi bagi penyebaran arus kas aset. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{mod}, A} - C_{\text{mod}, L} = \frac{w_1 w_2 (t_2 - t_1)^2}{(1+y_0)^2} > 0$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa $(t_2 - t_1)^2$ selalu positif setiap kali aset mengapit jatuh tempo liabilitas. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $t_1=2, t_2=8, w_1=w_2=0,5$, varians waktu aset adalah $9$ th$^2$ sehingga selisih konveksitas modifikasi terhadap zero-coupon 5 th adalah $9/1,06^2 = +8,0100$ th$^2$. Latihan: Bandingkan selisih konveksitas jika dipakai pasangan $(t_1=4, t_2=6)$.</p>
  <h4>Batas Cakupan</h4><p>Konveksitas yang terlalu besar juga meningkatkan eksposur terhadap perubahan bentuk kurva (twist/curvature risk).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara elegan antara konsep varians statistika dan manajemen risiko obligasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih pasangan $(t_1, t_2)$ paling lebar tanpa menyadari risiko non-paralel ikut membesar.</p>
  </details>
  <details>
  <summary><h3>E. Imunisasi kewajiban tunggal dengan obligasi kupon tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperluas prosedur dua aset untuk kasus realistis ketika aset yang tersedia di pasar adalah obligasi berkupon periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas prosedur dua aset untuk kasus realistis ketika aset yang tersedia di pasar adalah obligasi berkupon periodik. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Obligasi kupon 1 (durasi $D_1 \lt T$). Obligasi kupon 2 (durasi $D_2 > T$). Sistem persamaan $PV_1 + PV_2 = PV_L$ dan $PV_1 D_1 + PV_2 D_2 = PV_L T$. Reinvestasi kupon yang diterima sebelum $T$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$w_1 = \frac{D_2 - T}{D_2 - D_1}$, $w_2 = \frac{T - D_1}{D_2 - D_1}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu harga, durasi Macaulay, dan konveksitas tiap obligasi kupon pada $y_0$, selesaikan bobot nilai pasar $(w_1, w_2)$, lalu verifikasi $C_A > C_L$. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kewajiban 5 th ($y=6\%$), gabungkan obligasi kupon 3 th ($D_{\text{Mac}}=2,83$) dan obligasi kupon 10 th ($D_{\text{Mac}}=7,80$): diperoleh $w_1 = (7,80-5)/(7,80-2,83) = 56,34\%$. Latihan: Hitung jumlah lembar masing-masing bila harga pasar $P_1=105$ dan $P_2=110$.</p>
  <h4>Batas Cakupan</h4><p>Jika suku bunga bergerak setelah kupon dibayar, portofolio memerlukan rebalancing untuk menjaga $D_A = \text{sisa } T$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan kesiapan praktis menuju teorema umum Redington di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jatuh tempo akhir obligasi kupon alih-alih durasi Macaulay-nya di dalam persamaan bobot.</p>
  </details>
  <details>
  <summary><h3>F. Uji kekebalan pada pergeseran suku bunga turun vs. naik tajam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa simetri dan asimetri surplus $s(y)$ pada guncangan paralel $-300$ bps hingga $+300$ bps untuk portofolio imunisasi kewajiban tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa simetri dan asimetri surplus $S(y)$ pada guncangan paralel $-300$ bps hingga $+300$ bps untuk portofolio imunisasi kewajiban tunggal. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Asimetri konveksitas positif pada penurunan suku bunga. Pengujian revaluasi penuh (tanpa aproksimasi Taylor). Identifikasi batas aman bawah dan atas. Rekomendasi pelaporan tabel surplus. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Surplus relatif: $s_{\text{rel}}(\Delta y) = \frac{A(y_0 + \Delta y) - L(y_0 + \Delta y)}{L(y_0 + \Delta y)}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $s_{\text{rel}}$ pada tujuh titik guncangan $\Delta y \in \{-300, -200, -100, 0, +100, +200, +300\}$ bps untuk memastikan ketahanan di kedua arah. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada barbell $(t_1=2, t_2=8)$ terhadap kewajiban $T=5$ ($y_0=6\%$), surplus relatif justru sedikit lebih tinggi saat suku bunga turun $-300$ bps dibanding saat naik $+300$ bps karena kelengkungan fungsi eksponensial. Latihan: Verifikasi nilai numerik pada $\Delta y = -200$ bps dan $+200$ bps.</p>
  <h4>Batas Cakupan</h4><p>Pengujian ini tetap mengasumsikan pergeseran paralel murni di awal periode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2 sebelum masuk ke generalisasi multi-liabilitas Redington di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu arah kenaikan suku bunga dan melupakan risiko penurunan suku bunga tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teorema Imunisasi Redington (1952)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teorema klasik F. M. Redington untuk mengimunisasi portofolio multi-liabilitas terhadap pergeseran paralel kecil pada suku bunga.</p>
  <details>
  <summary><h3>A. Latar belakang historis dan pernyataan asli Redington (1952)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan formulasi asli f. m. redington dalam makalah aktuaria asuransi jiwa tahun 1952 untuk mengimunisasi neraca terhadap fluktuasi bunga kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan formulasi asli F. M. Redington dalam makalah aktuaria asuransi jiwa tahun 1952 untuk mengimunisasi neraca terhadap fluktuasi bunga kecil. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Konteks penilaian dana asuransi jiwa (life-office valuations). Arus kas masuk aset $A_t$ dan arus kas keluar liabilitas $L_t$. Net cash flow $N_t = A_t - L_t$. Tiga kondisi Redington dalam tingkat bunga efektif maupun force of interest. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $S(\delta) = \sum_t (A_t - L_t) e^{-\delta t}$: (1) $S(\delta_0)=0$, (2) $S'(\delta_0)=0$, (3) $S''(\delta_0)>0$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah seluruh posisi aset dan liabilitas menjadi satu vektor arus kas bersih $N_t = A_t - L_t$ untuk menguji ketiga persamaan Redington secara serentak. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Konsep arus kas bersih membuat kondisi $S'(\delta_0)=0$ sama dengan $\sum t N_t e^{-\delta_0 t} = 0$ dan $S''(\delta_0) > 0$ sama dengan $\sum t^2 N_t e^{-\delta_0 t} > 0$. Latihan: Buktikan ekuivalensi ketiga kondisi tersebut bila dinyatakan dalam suku bunga efektif diskret $y$.</p>
  <h4>Batas Cakupan</h4><p>Teorema Redington asli menggunakan satu tingkat suku bunga datar $\delta_0$ dan pergeseran paralel sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung teoretis seluruh Buku 24 yang merujuk langsung karya primer [S4].</p>
  <h4>Kesalahan umum</h4><p>Menyangka imunisasi Redington melindungi neraca dari perubahan kemiringan kurva.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi geometris: kurva nilai aset menyinggung kurva liabilitas dari atas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memvisualisasikan hubungan geometris antara fungsi $a(y)$ dan $l(y)$ di sekitar titik singgung $y_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan hubungan geometris antara fungsi $A(y)$ dan $L(y)$ di sekitar titik singgung $y_0$. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Persamaan nilai di $y_0$: berpotongan. Persamaan kemiringan di $y_0$: bersinggungan. Kelengkungan lebih besar: kurva $A(y)$ melengkung lebih tajam ke atas. Wilayah keamanan lokal di sekitar $y_0$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kondisi ekuivalen dengan $A(y) - L(y) \ge 0$ pada suatu lingkungan terbuka $(y_0 - \epsilon, y_0 + \epsilon)$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa grafik selisih $S(y) = A(y) - L(y)$ terhadap $y$ pada rentang $\pm 300$ bps untuk menemukan apakah muncul titik potong negatif. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skenario dua kewajiban (tahun ke-3 dan ke-7) yang ditutupi aset pada tahun ke-1 dan ke-10, grafik $S(y)$ membentuk mangkuk positif yang menyentuh nol tepat di $y_0=6\%$. Latihan: Jelaskan makna visual jika $A''(y_0) \lt L''(y_0)$.</p>
  <h4>Batas Cakupan</h4><p>Sifat menyinggung dari atas bersifat lokal; pergerakan besar tetap dapat menembus nol di ujung ekstrem.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi analitik pembaca sebelum masuk ke uji global Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kurva yang bersinggungan di $y_0$ tidak akan pernah berpotongan lagi di nilai $y$ lain.</p>
  </details>
  <details>
  <summary><h3>C. Aturan tanda arus kas bersih (net cash flow dispersion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan pola intuitif bahwa dalam imunisasi redington, arus kas aset cenderung tersebar di luar rentang arus kas liabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pola intuitif bahwa dalam imunisasi Redington, arus kas aset cenderung tersebar di luar rentang arus kas liabilitas. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Arus kas liabilitas berada di tengah. Arus kas aset lebih awal dan lebih akhir. Interpretasi tanda $(+, -, +)$ pada barisan $N_t$. Kaitan dengan varians waktu arus kas. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika barisan net cash flow $N_t = A_t - L_t$ memiliki pola tanda $(+, -, +)$ dan $S(\delta_0) = S'(\delta_0) = 0$, maka $S''(\delta_0) > 0$ terjamin. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih $N_t = A_t - L_t$ untuk setiap tahun $t$ dan periksa apakah nilai negatif liabilitas terapit oleh nilai positif aset di kedua sisi. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Liabilitas Rp500 pada $t=4$ dan Rp500 pada $t=6$ yang diimunisasi dengan aset di $t=2$ dan $t=8$ memiliki barisan tanda $(+, 0, -, 0, -, 0, +)$ yang pasti melengkung positif. Latihan: Apa yang terjadi jika aset hanya ditempatkan di $t=5$?</p>
  <h4>Batas Cakupan</h4><p>Hanya merupakan syarat cukup sederhana; untuk pola tanda yang kompleks tetap wajib menghitung $S''(\delta_0)$.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung alami menuju teorema Full Immunization di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh aset di tengah-tengah arus kas liabilitas lalu berharap konveksitas aset lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi numerik lengkap contoh multi-liabilitas Redington</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengerjakan satu studi kasus lengkap berupa dua kewajiban berbeda waktu yang diimunisasi dengan dua instrumen zero-coupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan satu studi kasus lengkap berupa dua kewajiban berbeda waktu yang diimunisasi dengan dua instrumen zero-coupon. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Kewajiban: Rp500 di $t=3$ dan Rp500 di $t=7$, $y_0=6\%$. Hitung $PV_L$, $D_L$, dan $C_L$. Selesaikan aset di $t=1$ dan $t=10$. Uji nilai surplus $S(y)$ pada $y=4\%, 5\%, 6\%, 7\%, 8\%$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi sistem $A_1 e^{-\delta_0} + A_{10} e^{-10\delta_0} = L(\delta_0)$ dan $A_1 e^{-\delta_0} + 10 A_{10} e^{-10\delta_0} = -L'(\delta_0)$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem dua persamaan linear dua variabel, lalu hitung tabel uji sensitivitas pada lima tingkat bunga. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil perhitungan numerik akan menunjukkan $S(y_0)=0$ dan $S(y) > 0$ untuk seluruh empat skenario uji lainnya ($4\%, 5\%, 7\%, 8\%$). Latihan: Ganti aset $t=10$ menjadi $t=15$ dan hitung ulang surplus pada $y=8\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pajak, biaya transaksi, dan kemungkinan pergeseran kurva tidak paralel.</p>
  <h4>Keterkaitan</h4><p>Memberi bukti angka konkret yang memperkuat pemahaman Bab 3A-3C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan bobot aset terlalu awal sehingga $S'(y_0)$ tidak benar-benar nol.</p>
  </details>
  <details>
  <summary><h3>E. Batas dan kelemahan praktis imunisasi Redington</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi empat asumsi ketat redington yang kerap gagal terpenuhi di pasar obligasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat asumsi ketat Redington yang kerap gagal terpenuhi di pasar obligasi nyata. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Asumsi kurva spot datar. Asumsi pergeseran paralel murni. Kebutuhan rebalancing kontinu saat waktu berjalan. Risiko likuiditas dan biaya transaksi. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih perubahan surplus nyata: $\Delta S = \Delta S_{\text{paralel}} + \Delta S_{\text{slope}} + \Delta S_{\text{curvature}} - \text{Biaya Transaksi}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar risiko residual yang tetap harus dipantau oleh komite risiko meski seluruh syarat Redington terpenuhi. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pergeseran steepening yang tidak paralel dapat membuat portofolio terimunisasi Redington justru menderita defisit besar. Latihan: Sebutkan metode perbaikan yang menangani masing-masing dari keempat kelemahan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menjadi motivasi langsung bagi imunisasi Fisher-Weil (Bab 6) dan Key-Rate (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan pemahaman kritis terhadap batas teorema klasik.</p>
  <h4>Kesalahan umum</h4><p>Menjual konsep Redington sebagai strategi 'set and forget' bebas risiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rebalancing Dinamis dan Peluruhan Durasi (Duration Drift)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mengapa portofolio yang sudah terimunisasi di $t=0$ wajib disesuaikan ulang secara berkala seiring berjalannya waktu dan pergerakan bunga.</p>
  <details>
  <summary><h3>A. Mengapa durasi aset dan liabilitas berubah pada laju berbeda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bahwa setelah selang waktu $\delta t$, $d_a$ dan $d_l$ umumnya tidak lagi sama sehingga menciptakan celah durasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa setelah selang waktu $\Delta t$, $D_A$ dan $D_L$ umumnya tidak lagi sama sehingga menciptakan celah durasi baru. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Waktu berjalan mengurangi sisa tenor tiap arus kas sebesar $\Delta t$. Kecepatan peluruhan durasi bergantung pada kupon dan konveksitas. Pergeseran yield memengaruhi $D_A$ lebih besar dari $D_L$ karena $C_A > C_L$. Duration drift. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan durasi terhadap yield: $\frac{d D_{\text{mod}}}{dy} = D_{\text{mod}}^2 - C_{\text{mod}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang $PV_A, PV_L, D_A, D_L$ tepat setelah 6 atau 12 bulan berlalu guna mengukur besarnya ketidaksesuaian yang muncul. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $C_A > C_L$, setiap perubahan suku bunga justru membuat durasi aset bergeser menjauhi durasi liabilitas secara asimetris dibanding kondisi sebelum guncangan. Latihan: Verifikasi besarnya gap durasi setelah 1 tahun pada portofolio kupon 3 th + 10 th vs. liabilitas 5 th.</p>
  <h4>Batas Cakupan</h4><p>Pembayaran kupon antara juga langsung menurunkan sisa durasi portofolio aset.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat statis Bab 2-3 dengan pemeliharaan aktif portofolio.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sekali portofolio diimunisasi di awal tahun tidak perlu disesuaikan hingga jatuh tempo.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur rebalancing berkala dan pendanaan netral kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan langkah penyesuaian ulang bobot aset agar $d_a = d_l$ kembali terpenuhi tanpa menambah suntikan modal baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan langkah penyesuaian ulang bobot aset agar $D_A = D_L$ kembali terpenuhi tanpa menambah suntikan modal baru. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penjualan kelebihan porsi obligasi yang durasinya melenceng. Pembelian porsi obligasi pengoreksi durasi. Kendala self-financing (total nilai pasar tetap). Pencatatan realisasi surplus atau defisit. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_1 + \Delta V_2 = 0$ dan $(V_1 + \Delta V_1)D_1 + (V_2 + \Delta V_2)D_2 = V_{\text{total}} D_L$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan nilai transaksi $\Delta V_1 = -\Delta V_2$ setiap kali $|D_A - D_L|$ melampaui batas toleransi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika durasi portofolio bernilai Rp100 miliar melenceng +0,3 tahun dari target, jual sebagian seri panjang dan beli seri pendek senilai ekuivalen hingga gap kembali nol. Latihan: Hitung nilai nominal transaksi yang diperlukan memakai dua seri berdurasi 2 th dan 8 th.</p>
  <h4>Batas Cakupan</h4><p>Biaya bid-ask dan pajak keuntungan modal mengurangi efisiensi rebalancing yang terlalu sering.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mekanisme operasional dana pensiun dan asuransi terkelola.</p>
  <h4>Kesalahan umum</h4><p>Menambah modal eksternal setiap kali melakukan penyesuaian alih-alih melakukan realokasi self-financing.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan ambang toleransi rebalancing (time-based vs. threshold-based)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan jadwal rebalancing tetap (bulanan/kuartalan) terhadap pemicu berbasis ambang penyimpangan durasi atau suku bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jadwal rebalancing tetap (bulanan/kuartalan) terhadap pemicu berbasis ambang penyimpangan durasi atau suku bunga. [S2]</p>
  <h4>Poin bahasan</h4><p>Rebalancing berbasis kalender (bulanan/kuartalan). Rebalancing berbasis ambang ($|D_A - D_L| > \tau_D$). Optimalisasi biaya transaksi vs. risiko tracking. Pengaruh volatilitas pasar. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan: lakukan transaksi jika dan hanya jika $|D_A - D_L| > \tau_D$ atau $|y - y_{\text{last}}| > \tau_y$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji historis beberapa nilai ambang $\tau_D \in \{0,05; 0,10; 0,25\}$ tahun untuk melihat keseimbangan antara galat imunisasi dan total perputaran portofolio. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lingkungan suku bunga sangat tenang, jadwal triwulanan menghemat biaya; saat volatilitas tinggi, pemicu ambang $\pm 25$ bps mencegah gap durasi melebar berbahaya. Latihan: Rancang aturan rebalancing dua pemicu untuk dana pensiun berbiaya transaksi 5 bps.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu ambang universal yang optimal untuk seluruh kondisi likuiditas pasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan aturan praktis bagi kebijakan investasi institusional.</p>
  <h4>Kesalahan umum</h4><p>Melakukan rebalancing harian saat biaya transaksi jauh melampaui potensi selisih imunisasi.</p>
  </details>
  <details>
  <summary><h3>D. Reinvestment risiko kupon dan penjadwalan arus kas masuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis cara memperlakukan kupon obligasi yang diterima di antara dua jadwal rebalancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cara memperlakukan kupon obligasi yang diterima di antara dua jadwal rebalancing. [S3]</p>
  <h4>Poin bahasan</h4><p>Akumulasi kas kupon sementara. Pembelian instrumen pasar uang vs. reinvestasi langsung sesuai target durasi. Efek penurunan durasi oleh kas (cash drag). Konsolidasi pada jadwal kupon seragam. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi kas bernilai mendekati nol ($D_{\text{kas}} \approx 0$), sehingga porsi kas menurunkan $D_A$ rata-rata. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasikan segera arus kas kupon masuk ke instrumen berdurasi tinggi atau ke keranjang obligasi yang paling mengoreksi celah durasi. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila portofolio Rp100 miliar menerima kupon Rp4 miliar dan membiarkannya di kas (durasi 0), durasi portofolio seketika turun sebesar 4% dari posisi sebelumnya. Latihan: Hitung penurunan durasi bila $D_A$ awal adalah 6,0 tahun.</p>
  <h4>Batas Cakupan</h4><p>Pada jumlah kupon kecil, efisiensi LOT minimum obligasi mungkin memaksa penampungan sementara di pasar uang.</p>
  <h4>Keterkaitan</h4><p>Menyoroti detail operasional yang sering terlewat pada buku teks teori murni.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dana kupon mengendap sebagai kas tanpa menghitung dampaknya terhadap durasi rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Dampak biaya transaksi terhadap surplus akumulatif jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkuantifikasi erosi surplus akibat perputaran portofolio (turnover) dan selisih harga bid-ask sepanjang masa imunisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi erosi surplus akibat perputaran portofolio (turnover) dan selisih harga bid-ask sepanjang masa imunisasi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Biaya langsung (komisi + bid-ask spread). Biaya dampak pasar (market impact) untuk posisi besar. Perbandingan biaya rebalancing vs. manfaat konveksitas. Penggunaan futures/swap untuk menekan biaya. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Surplus bersih = $\Delta S_{\text{konveksitas}} - \sum \text{Turnover}_t \times \text{Biaya}_t$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan derivatif cair (seperti Treasury futures) untuk penyesuaian durasi sementara guna memangkas biaya perputaran obligasi fisik. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika manfaat konveksitas tahunan rata-rata +4 bps tetapi biaya rebalancing fisik berlebih mencapai +10 bps, hasil bersih strategi imunisasi menjadi negatif. Latihan: Hitung titik impas biaya bps jika $\Delta C = 20$ dan volatilitas yield tahunan $\sigma = 1\%$.</p>
  <h4>Batas Cakupan</h4><p>Derivatif memerlukan pengelolaan margin kas dan memperlihatkan risiko basis kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum mendalami imunisasi penuh di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kinerja strategi imunisasi tanpa memasukkan biaya transaksi aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Imunisasi Penuh (Full / Absolute Immunization)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan kondisi ketat yang menjamin surplus tidak pernah bernilai negatif untuk pergeseran paralel berapa pun besarnya.</p>
  <details>
  <summary><h3>A. Definisi dan syarat cukup Full Immunization</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan syarat matematis agar nilai surplus $s(y) \ge 0$ berlaku secara global untuk seluruh tingkat suku bunga $y > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat matematis agar nilai surplus $S(y) \ge 0$ berlaku secara global untuk seluruh tingkat suku bunga $y > 0$. [S3]</p>
  <h4>Poin bahasan</h4><p>Syarat global: $S(y) \ge 0$ untuk semua $y > 0$. Struktur khusus: satu arus kas keluar di $T$ diapit oleh tepat satu arus kas masuk di $t_1 \lt T$ dan satu di $t_2 > T$. Kaitan dengan ketidaksamaan fungsi eksponensial cembung (convexity/Jensen). Keunggulan dibanding Redington lokal. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A_1 e^{-\delta_0 t_1} + A_2 e^{-\delta_0 t_2} = L e^{-\delta_0 T}$ dan $t_1 A_1 e^{-\delta_0 t_1} + t_2 A_2 e^{-\delta_0 t_2} = T L e^{-\delta_0 T}$ dengan $t_1 \lt T \lt t_2$, maka $S(\delta) \ge 0$ untuk seluruh $\delta \in \mathbb{R}$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ketidaksamaan Jensen pada fungsi cembung $f(x) = e^{-(\delta - \delta_0)x}$ untuk membuktikan secara singkat bahwa rata-rata tertimbang selalu $\ge f(T)$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kewajiban tunggal di tahun ke-5 yang dilindungi oleh dua zero-coupon di tahun ke-2 dan ke-8 tetap menghasilkan surplus positif meski suku bunga melonjak ke 50% atau jatuh ke 0,1%. Latihan: Tunjukkan dengan angka uji pada $y=1\%$ dan $y=20\%$.</p>
  <h4>Batas Cakupan</h4><p>Imunisasi penuh dalam bentuk sederhana di atas berlaku untuk pergeseran paralel sekali di awal.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan konsep yang diperkenalkan di Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh strategi Redington multi-liabilitas otomatis memenuhi imunisasi penuh global.</p>
  </details>
  <details>
  <summary><h3>B. Bukti analitik menggunakan ketidaksamaan Jensen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan pembuktian singkat dan elegan bahwa fungsi nilai aset dibagi nilai liabilitas selalu bernilai $\ge 1$ untuk seluruh $\delta \delta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pembuktian singkat dan elegan bahwa fungsi nilai aset dibagi nilai liabilitas selalu bernilai $\ge 1$ untuk seluruh $\Delta \delta$. [S3]</p>
  <h4>Poin bahasan</h4><p>Rasio $R(\Delta \delta) = w_1 e^{-\Delta \delta (t_1 - T)} + w_2 e^{-\Delta \delta (t_2 - T)}$. Sifat cembung $e^z \ge 1 + z$. Substitusi $w_1(t_1-T) + w_2(t_2-T) = 0$. Kesimpulan $R(\Delta \delta) \ge 1$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$R(\Delta \delta) \ge 1 - \Delta \delta [w_1(t_1-T) + w_2(t_2-T)] = 1$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketidaksamaan garis singgung fungsi eksponensial untuk menyederhanakan pembuktian tanpa perlu turunan orde tinggi. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misal $w_1=w_2=0,5$, $t_1-T=-3$, $t_2-T=+3$: maka $R(\Delta \delta) = \cosh(3\Delta \delta) \ge 1$ untuk semua $\Delta \delta \in \mathbb{R}$. Latihan: Evaluasi $R(0,05)$ dan $R(-0,05)$ secara numerik.</p>
  <h4>Batas Cakupan</h4><p>Persamaan simetris $\cosh$ hanya muncul bila $t_1$ dan $t_2$ berjarak sama dari $T$.</p>
  <h4>Keterkaitan</h4><p>Menonjolkan ketajaman pembuktian formal ciri khas Bidang 01 Matematika.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan asumsi bobot $w_1, w_2 > 0$ (tidak berlaku bila ada posisi short).</p>
  </details>
  <details>
  <summary><h3>C. Penggunaan struktur Full Immunization pada portofolio multi-liabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan metode pengelompokan (separating/pairing) untuk memperluas imunisasi penuh ke beberapa kewajiban berbeda jatuh tempo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode pengelompokan (separating/pairing) untuk memperluas imunisasi penuh ke beberapa kewajiban berbeda jatuh tempo. [S3]</p>
  <h4>Poin bahasan</h4><p>Dekomposisi setiap liabilitas $L_j$ secara terpisah. Menempatkan sepasang aset mengapit tiap $L_j$. Jumlah surplus total $\sum S_j(y) \ge 0$. Kebutuhan terlalu banyak instrumen bila liabilitas banyak. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap blok $j$ terimunisasi penuh ($S_j(y) \ge 0$), maka agregat $S(y) = \sum_j S_j(y) \ge 0$ untuk seluruh $y > 0$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup bentuk pasangan aset yang mengapit setiap liabilitas utama apabila likuiditas obligasi zero-coupon mendukung. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kewajiban di $t=4$ dan $t=8$ dapat dilindungi oleh kombinasi $t=2, 6, 10$ dengan membagi aset $t=6$ ke kedua blok liabilitas. Latihan: Tunjukkan keuntungan strategi ini dibanding Redington biasa jika terjadi guncangan $+400$ bps.</p>
  <h4>Batas Cakupan</h4><p>Untuk portofolio ratusan kewajiban, linear programming pencocokan arus kas (Bab 11) jauh lebih efisien.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori elegan dua-aset ke masalah liabilitas majemuk.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh liabilitas bebas digabung menjadi satu durasi rata-rata lalu otomatis terimunisasi penuh.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa aset dengan durasi terlalu ekstrem tetap berisiko pada non-paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membahas paradoks bahwa makin jauh $(t_1, t_2)$ mengapit $t$, makin besar manfaat global paralel namun makin buruk risiko twist kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membahas paradoks bahwa makin jauh $(t_1, t_2)$ mengapit $T$, makin besar manfaat global paralel namun makin buruk risiko twist kurva. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Risiko twist/steepening meningkat kuadratik terhadap $(t_2 - t_1)$. Ketersediaan likuiditas obligasi 30+ tahun. Trade-off antara konveksitas paralel dan risiko non-paralel. Kebutuhan batas sebaran maksimum. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Bila $s(t_1)$ turun $-30$ bps dan $s(t_2)$ naik $+30$ bps sementara $s(T)$ tetap, portofolio barbell $(t_1, t_2)$ merugi cukup besar. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji portofolio Full Immunization Anda terhadap skenario steepening dan flattening $\pm 30$ bps sebelum memilih jarak sebaran $(t_2 - t_1)$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilih $(t_1=1, t_2=20)$ untuk liabilitas $T=5$ memberi konveksitas raksasa, namun sangat rapuh terhadap pergerakan kurva non-paralel dibanding $(t_1=4, t_2=6)$. Latihan: Bandingkan P&L kedua pasangan saat kurva mendatar tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan probabilitas relatif guncangan paralel vs. twist.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung menuju Bab 6 (Fisher-Weil) dan Bab 9 (KRD).</p>
  <h4>Kesalahan umum</h4><p>Memaksimalkan konveksitas tanpa batas dengan memilih tenor aset terjauh yang ada di pasar.</p>
  </details>
  <details>
  <summary><h3>E. Syarat posisi tanpa short-selling dan kendala non-negatif bobot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan alasan posisi short aset dapat merusak jaminan surplus positif global pada imunisasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan alasan posisi short aset dapat merusak jaminan surplus positif global pada imunisasi penuh. [S3]</p>
  <h4>Poin bahasan</h4><p>Kendala $A_i \ge 0$ untuk seluruh instrumen aset. Efek bobot negatif $w_i \lt 0$ terhadap konveksitas. Risiko kerugian tak terbatas pada guncangan ekstrem. Penerapan kendala institusional dana pensiun. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pembuktian Jensen, diperlukan seluruh bobot $w_i \ge 0$ dan $\sum w_i = 1$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda seluruh nilai solusi $A_1, A_2$ setelah memecahkan sistem persamaan; bila ada nilai negatif, ganti pilihan pasangan tenor aset. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika liabilitas $T=5$ dipasangkan dengan dua aset sama-sama di bawah 5 tahun ($t_1=2, t_2=4$), solusi aljabar memaksa posisi short pada $t_1=2$ dan long berleverage pada $t_2=4$ yang berisiko tinggi. Latihan: Cek tanda bobot $(w_1, w_2)$ untuk pasangan $(t_1=6, t_2=10)$.</p>
  <h4>Batas Cakupan</h4><p>Kendala regulasi dana pensiun umumnya melarang leverage atau penjualan pendek obligasi tanpa agunan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kendala non-negatif $x_i \ge 0$ bagi model optimasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerima begitu saja solusi aljabar linear tanpa memeriksa apakah bobot bernilai positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Imunisasi Fisher-Weil pada Kurva Spot Non-Datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas imunisasi dari asumsi kurva datar menuju struktur jangka suku bunga spot nyata menggunakan durasi Fisher-Weil.</p>
  <details>
  <summary><h3>A. Motivasi peralihan dari Redington ke Fisher-Weil (1971)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan keterbatasan asumsi satu suku bunga datar $y_0$ ketika kurva spot di pasar menanjak atau terbalik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan asumsi satu suku bunga datar $y_0$ ketika kurva spot di pasar menanjak atau terbalik tajam. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kurva spot kontinu $r(t)$. Ketiadaan YTM tunggal yang sah untuk seluruh aset dan liabilitas. Pergeseran paralel aditif $r(t) \to r(t) + \Delta r$. Keunggulan ketepatan nilai sekarang awal. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(\Delta r) = \sum_{t} (A_t - L_t) e^{-(r(t) + \Delta r)t}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva spot hasil bootstrapping (Blueprint Buku 23) untuk mendiskonto masing-masing arus kas aset dan liabilitas tepat pada tenornya. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva normal curam ($s_1=3\%, s_{10}=7\%$), mendiskonto kewajiban tahun ke-10 dan tahun ke-1 dengan YTM rata-rata 5% menimbulkan bias penilaian awal yang besar. Latihan: Jelaskan perbedaan utama definisi $D_{\text{Mac}}$ vs. $D_{\text{FW}}$.</p>
  <h4>Batas Cakupan</h4><p>Tetap mengasumsikan pergeseran paralel aditif seragam di seluruh tenor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung materi Blueprint Buku 22 Bab 13 dan Buku 23 Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Redington dengan suku bunga tunggal pada kurva imbal hasil yang curam.</p>
  </details>
  <details>
  <summary><h3>B. Tiga kondisi matematis imunisasi Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan ulang syarat nilai, durasi, dan konveksitas terhadap pergeseran paralel kurva spot kontinu $\delta r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan ulang syarat nilai, durasi, dan konveksitas terhadap pergeseran paralel kurva spot kontinu $\Delta r$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>$S(0) = 0 \iff \sum A_t e^{-r(t)t} = \sum L_t e^{-r(t)t}$. $S'(0) = 0 \iff D_{\text{FW}, A} = D_{\text{FW}, L}$. $S''(0) > 0 \iff C_{\text{FW}, A} > C_{\text{FW}, L}$. Bentuk diskret dengan faktor $(1+s_t)^{-t}$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum t A_t e^{-r(t)t} = \sum t L_t e^{-r(t)t}$ dan $\sum t^2 A_t e^{-r(t)t} > \sum t^2 L_t e^{-r(t)t}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan bobot faktor diskonto spesifik tenor $d(t) = e^{-r(t)t}$ ke dalam ketiga persamaan matriks imunisasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan vektor spot $r(t)$ dari Buku 23, selesaikan bobot dua instrumen aset sehingga jumlah nilai sekarang dan jumlah $t \cdot PV_t$ sama persis dengan sisi liabilitas. Latihan: Verifikasi syarat orde kedua setelah bobot ditemukan.</p>
  <h4>Batas Cakupan</h4><p>Hanya kebal terhadap pergeseran aditif $r(t) + \Delta r$, bukan pergeseran proporsional $(1+k)r(t)$.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar teoretis imunisasi kurva spot bebas opsi.</p>
  <h4>Kesalahan umum</h4><p>Menarik faktor $e^{-r}$ ke luar tanda sigma saat $r(t)$ berbeda tiap $t$.</p>
  </details>
  <details>
  <summary><h3>C. Imunisasi Fisher-Weil pada versi diskret tahunan dan semesteran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan rumus untuk penggunaan langsung dengan suku bunga spot diskret $s_t$ dari laporan bank sentral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus untuk penggunaan langsung dengan suku bunga spot diskret $s_t$ dari laporan bank sentral. [S3]</p>
  <h4>Poin bahasan</h4><p>Faktor diskonto $(1 + s_t)^{-t}$. Durasi diskret $D_{\text{FW}}^{\text{disk}} = \frac{1}{P}\sum \frac{t}{1+s_t} CF_t (1+s_t)^{-t}$. Konveksitas diskret. Penyesuaian frekuensi $m=2$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(\Delta s) = \sum_{t} (A_t - L_t)(1 + s_t + \Delta s)^{-t}$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan kurva spot semesteran untuk menghitung bobot nilai sekarang dan sensitivitas turunan pertama terhadap $\Delta s$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $s_t$ meningkat menurut $t$, penyebut $(1+s_t)$ memperkecil bobot sensitivitas arus kas panjang sedikit dibanding versi kontinu. Latihan: Hitung $D_{\text{FW}}^{\text{disk}}$ untuk arus kas $[0, 0, 1000]$ dengan $s_3=5,10\%$.</p>
  <h4>Batas Cakupan</h4><p>Keduanya memberikan hasil sangat dekat untuk pergeseran $\Delta s$ kecil.</p>
  <h4>Keterkaitan</h4><p>Memudahkan aplikasi langsung data publikasi pasar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor pembagi $(1+\text{YTM})$ alih-alih $(1+s_t)$ masing-masing tenor.</p>
  </details>
  <details>
  <summary><h3>D. Uji sensitivitas numerik Fisher-Weil terhadap pergeseran non-paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi kinerja surplus portofolio terimunisasi fisher-weil saat kurva spot mengalami steepening, flattening, dan twist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja surplus portofolio terimunisasi Fisher-Weil saat kurva spot mengalami steepening, flattening, dan twist. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Skenario paralel ($\Delta r = \pm 50, \pm 100$ bps). Skenario steepening ($\Delta r_1 = -25, \Delta r_{10} = +25$ bps). Skenario flattening. Pengukuran galat residual surplus. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung ulang $S_{\text{baru}} = \sum (A_t - L_t) e^{-(r(t) + \Delta r(t))t}$ untuk setiap skenario. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan besarnya surplus positif pada skenario paralel dengan potensi defisit pada skenario non-paralel. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio yang tetap positif $+0,4\%$ pada pergeseran paralel $+100$ bps bisa mencatat defisit $-0,6\%$ pada skenario twist curam apabila tidak dikendalikan KRD-nya. Latihan: Identifikasi arah twist yang paling merugikan portofolio barbell.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan perlunya perluasan ke imunisasi multi-faktor (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori paralel ke realitas risiko pasar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Fisher-Weil menghilangkan seluruh risiko suku bunga non-paralel.</p>
  </details>
  <details>
  <summary><h3>E. Bandingkan hasil imunisasi Redington vs. Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai secara kuantitatif seberapa besar perbedaan alokasi portofolio aset saat kurva spot datar vs. curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara kuantitatif seberapa besar perbedaan alokasi portofolio aset saat kurva spot datar vs. curam. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Selisih alokasi bobot $\Delta w$. Selisih nilai awal aset yang diperlukan. Signifikansi praktis. Kapan Redington sudah memadai. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih valuasi awal $\Delta PV_L = PV_L^{\text{FW}} - PV_L^{\text{Redington}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kedua metode pada satu kasus yang sama di bawah tiga kemiringan kurva: datar, +150 bps, dan +300 bps. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kemiringan kurva hanya +20 bps, alokasi bobot kedua metode hampir identik; namun pada +300 bps, perbedaan alokasi dapat melampaui 5% nilai portofolio. Latihan: Tentukan ambang kemiringan kurva untuk beralih penuh ke Fisher-Weil.</p>
  <h4>Batas Cakupan</h4><p>Jika alat komputasi tersedia, Fisher-Weil selalu lebih disarankan karena tidak lebih rumit secara algoritmik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan panduan pemilihan metode praktis.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai YTM rata-rata saat data kurva spot resmi sudah tersedia.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh perubahan bentuk kurva terhadap kebutuhan kas rebalancing Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis bagaimana pergeseran kurva spot dari normal menjadi datar atau terbalik mengubah bobot optimal aset dan biaya rebalancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana pergeseran kurva spot dari normal menjadi datar atau terbalik mengubah bobot optimal aset dan biaya rebalancing. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Rekalibrasi vektor $r(t)$ berkala. Sensitivitas $D_{\text{FW}}$ terhadap perubahan kemiringan. Perkiraan perputaran portofolio. Mitigasi biaya dengan ambang toleransi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan bobot $\Delta w_i$ akibat perubahan vektor kurva spot $\Delta \mathbf{r}$ menuntut penyesuaian ulang hanya ketika melampaui batas toleransi. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan evaluasi ulang bulanan pada kurva spot terkini untuk memantau apakah rasio gap $D_{\text{FW}, A} - D_{\text{FW}, L}$ tetap dalam batas aman. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kemiringan kurva berubah mendatar $-100$ bps selama 6 bulan, bobot nilai sekarang arus kas panjang meningkat sehingga $D_{\text{FW}, L}$ bergeser naik dan menuntut penyesuaian posisi aset. Latihan: Sebutkan langkah penyesuaian yang paling rendah biaya transaksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model optimasi stokastik dinamis multi-periode.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika rebalancing Bab 4 dengan kerangka kurva spot Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai kurva spot awal yang sudah kedaluwarsa sepanjang tahun saat menilai kecukupan imunisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Imunisasi pada Kondisi Khusus: Pergeseran Proporsional dan Non-Paralel Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas generalisasi matematika imunisasi untuk guncangan kurva berbentuk proporsional maupun fungsi kemiringan linear.</p>
  <details>
  <summary><h3>A. Pergeseran multiplikatif / proporsional $(1 + k)r(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan syarat imunisasi ketika perubahan suku bunga lebih besar secara absolut di ujung panjang daripada ujung pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat imunisasi ketika perubahan suku bunga lebih besar secara absolut di ujung panjang daripada ujung pendek. [S3]</p>
  <h4>Poin bahasan</h4><p>Model pergeseran $r_{\text{baru}}(t) = (1 + k) r(t)$. Modifikasi bobot sensitivitas menjadi $t \cdot r(t)$. Syarat nilai, turunan pertama, dan kedua terhadap $k$. Relevansi pada tingkat suku bunga sangat rendah. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(k) = \sum (A_t - L_t) e^{-(1+k)r(t)t}$, sehingga syarat orde satu: $\sum t r(t) (A_t - L_t) e^{-r(t)t} = 0$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan parsial terhadap parameter skala $k$ di $k=0$ untuk membentuk sistem persamaan alokasi bobot. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva menanjak tajam ($r_1=2\%, r_{10}=6\%$), guncangan proporsional $+10\%$ menaikkan ujung pendek $+20$ bps dan ujung panjang $+60$ bps. Latihan: Tuliskan syarat turunan kedua $S''(0) > 0$ untuk model proporsional.</p>
  <h4>Batas Cakupan</h4><p>Model proporsional gagal menangkap kasus di mana ujung pendek justru bergerak lebih liar saat kebijakan moneter ketat.</p>
  <h4>Keterkaitan</h4><p>Memperkaya kemampuan analitik di luar asumsi aditif standar.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat durasi aditif biasa pada asumsi guncangan multiplikatif.</p>
  </details>
  <details>
  <summary><h3>B. Model pergeseran dua parameter (level + slope)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun kondisi imunisasi simultan terhadap pergeseran paralel $\delta \alpha$ dan pergeseran kemiringan linear $\delta \beta \cdot t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kondisi imunisasi simultan terhadap pergeseran paralel $\Delta \alpha$ dan pergeseran kemiringan linear $\Delta \beta \cdot t$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pergeseran kurva $\Delta r(t) = \Delta \alpha + \Delta \beta \cdot t$. Kebutuhan minimal tiga instrumen aset berbeda. Syarat pencocokan momen ke-0, ke-1, dan ke-2. Eliminasi risiko steepening/flattening linear. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum (A_t - L_t) e^{-r(t)t} = 0$, $\sum t (A_t - L_t) e^{-r(t)t} = 0$, dan $\sum t^2 (A_t - L_t) e^{-r(t)t} = 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem tiga persamaan linear untuk tiga instrumen aset sehingga portofolio kebal terhadap perubahan level maupun kemiringan linear. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika syarat momen kedua dipenuhi sebagai persamaan (bukan pertidaksamaan), risiko kemiringan linear $\Delta \beta \cdot t$ tepat menjadi nol; hal ini dikenal sebagai M-squared/dispersion matching. Latihan: Jelaskan hubungan syarat ini dengan indeks $M^2$ Fong-Vasicek di Bab 8.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan setidaknya 3 instrumen aset cair dan dapat memicu bobot negatif bila tenor aset kurang beragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis langsung menuju Bab 8 (Risiko Imunisasi Fong-Vasicek).</p>
  <h4>Kesalahan umum</h4><p>Mengira tiga persamaan ini otomatis menyisakan konveksitas paralel positif.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi perubahan surplus terhadap faktor Level, Slope, Curvature</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan teori imunisasi langsung dengan dekomposisi pca (buku 22 bab 16 dan buku 23 bab 17).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan teori imunisasi langsung dengan dekomposisi PCA (Buku 22 Bab 16 dan Buku 23 Bab 17). [S2]</p>
  <h4>Poin bahasan</h4><p>Eksposur bersih faktor Level: $D_{A,1} - D_{L,1}$. Eksposur bersih faktor Slope: $D_{A,2} - D_{L,2}$. Eksposur bersih faktor Curvature: $D_{A,3} - D_{L,3}$. Penetralan ketiga gap faktor secara simultan. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta S \approx -V \left[(D_{A,1}-D_{L,1})\Delta F_1 + (D_{A,2}-D_{L,2})\Delta F_2 + (D_{A,3}-D_{L,3})\Delta F_3\right]$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks sensitivitas PCA tiga instrumen aset lalu selesaikan bobot agar ketiga selisih durasi faktor bernilai nol. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam praktik dana pensiun modern, menyamakan gap Level dan Slope saja sering sudah menyerap lebih dari 95% varians risiko suku bunga historis. Latihan: Identifikasi risiko residual yang tersisa apabila hanya faktor Level yang disamakan.</p>
  <h4>Batas Cakupan</h4><p>Pemuatan faktor PCA bergantung pada sampel historis yang dipilih.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penyatuan elegan teori imunisasi klasik dan ekonometrika risiko modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kestabilan vektor eigen saat krisis pasar ekstrem.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar imunisasi bersyarat (contingent immunization)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan strategi hibrida yang menggabungkan pengelolaan aktif saat surplus masih lebar dengan peralihan otomatis ke imunisasi penuh bila menyentuh batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi hibrida yang menggabungkan pengelolaan aktif saat surplus masih lebar dengan peralihan otomatis ke imunisasi penuh bila menyentuh batas bawah. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Batas imbal hasil minimum (safety net floor). Cushion (bantalan di atas nilai imunisasi). Titik pemicu (trigger point). Peran disiplin eksekusi stop-loss. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Cushion $C_t = V_t - PV_{\text{floor}, t}$, di mana $PV_{\text{floor}, t} = L e^{-r_{\text{pasar}}(T-t)}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai batas bawah imunisasi setiap hari; selama $C_t > 0$, manajer bebas mengambil posisi aktif terkendali, namun jika $C_t \to 0$ wajib mengunci imunisasi penuh. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dana awal Rp100 miliar dan nilai sekarang target minimum Rp92 miliar, manajer memiliki bantalan risiko Rp8 miliar untuk strategi aktif. Latihan: Apa yang terjadi jika suku bunga turun tajam di tengah jalan sehingga $PV_{\text{floor}}$ melonjak naik?</p>
  <h4>Batas Cakupan</h4><p>Risiko lonjakan harga mendadak (gap risk) dapat menyebabkan eksekusi terlambat menembus batas lantai.</p>
  <h4>Keterkaitan</h4><p>Memberikan fleksibilitas strategis antara imunisasi pasif dan manajemen aktif.</p>
  <h4>Kesalahan umum</h4><p>Menunda peralihan ke imunisasi penuh saat cushion sudah habis karena berharap pasar berbalik arah.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi risiko imunisasi saat terjadi lonjakan guncangan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum batas ketahanan seluruh model turunan lokal saat pasar mengalami pergeseran ratusan basis poin dalam waktu singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum batas ketahanan seluruh model turunan lokal saat pasar mengalami pergeseran ratusan basis poin dalam waktu singkat. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Uji stres historis ekstrem. Perbedaan hasil Taylor vs. revaluasi penuh. Pentingnya cadangan modal (surplus buffer). Keterkaitan dengan regulasi solvabilitas. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Defisit skenario terburuk: $\text{MaxDeficit} = \min_{s \in \mathcal{S}} S(s)$. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan minimal 5 skenario guncangan ekstrem historis pada setiap rancangan portofolio sebelum disetujui komite investasi. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio yang terimunisasi secara sempurna pada $\pm 25$ bps tetap dapat mengalami defisit 2-3% bila suku bunga pendek melonjak +250 bps sementara tenor panjang tetap. Latihan: Rancang 4 skenario stres utama untuk neraca dana pensiun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis risiko gagal bayar atau inflasi tak terduga (inflasi dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 menuju ukuran risiko imunisasi Fong-Vasicek di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya satu skenario paralel $\pm 50$ bps dalam laporan risiko resmi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Risiko Imunisasi dan Indeks M-Squared (Fong-Vasicek)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kerangka Fong-Vasicek (1983, 1984) yang mengukur batas maksimum kerugian akibat pergeseran kurva non-paralel pada portofolio terimunisasi.</p>
  <details>
  <summary><h3>A. Konsep risiko imunisasi untuk kewajiban tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa portofolio dengan durasi sama $d_a = h$ tetap menghadapi risiko kerugian bila kurva forward bergerak tidak paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa portofolio dengan durasi sama $D_A = H$ tetap menghadapi risiko kerugian bila kurva forward bergerak tidak paralel. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pergeseran non-paralel $\Delta f(t)$. Selisih return akhir terhadap target. Sumber risiko: sebaran arus kas aset di sekitar horizon $H$. Hubungan dengan bentuk bullet vs. barbell. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta R \ge -\frac{1}{2} K \cdot M^2$, dengan $K$ adalah ukuran kemiringan guncangan non-paralel. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa untuk meminimalkan risiko imunisasi terhadap perubahan bentuk kurva, sebaran arus kas aset harus dikonsentrasikan sedekat mungkin dengan $H$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kewajiban tunggal di $H=5$ th, obligasi kupon 5 th (mendekati bullet) memiliki risiko non-paralel jauh lebih rendah dibanding barbell 1 th dan 20 th. Latihan: Jelaskan perbedaan tujuan memaksimalkan konveksitas vs. meminimalkan risiko non-paralel.</p>
  <h4>Batas Cakupan</h4><p>Konstanta $K$ mewakili batas perubahan kemiringan kurva forward yang tidak diketahui pasti sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara tajam kontras antara Bab 5D dan strategi bullet.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin besar $M^2$ semakin aman portofolio dari segala perubahan kurva.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan rumus indeks dispersion $M^2$ Fong-Vasicek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan ukuran varians waktu tertimbang arus kas aset di sekitar horizon investasi $h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan ukuran varians waktu tertimbang arus kas aset di sekitar horizon investasi $H$. [S3]</p>
  <h4>Poin bahasan</h4><p>Bobot nilai sekarang arus kas $w_t = PV_t / P$. Selisih kuadrat waktu $(t - H)^2$. Satuan tahun kuadrat. Nilai $M^2 = 0$ khusus untuk zero-coupon tepat di $H$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$M^2 = \frac{\sum_{t} (t - H)^2 CF_t (1+y)^{-t}}{P} = \sum_{t} w_t (t - H)^2$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai sekarang tiap arus kas aset, kalikan bobotnya dengan kuadrat jarak $(t - H)^2$, lalu jumlahkan. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk barbell (50% di $t=2$, 50% di $t=8$) pada $H=5$, $M^2 = 0,5(9) + 0,5(9) = 9,0$ th$^2$. Untuk pasangan $(t=4, t=6)$, $M^2$ turun drastis menjadi hanya $1,0$ th$^2$. Latihan: Hitung $M^2$ untuk obligasi kupon 5 tahun pada $y=6\%$ (menggunakan $H=D_{\text{Mac}}$).</p>
  <h4>Batas Cakupan</h4><p>Bila $H = D_{\text{Mac}}$, maka $M^2$ persis sama dengan varians waktu arus kas (Macaulay convexity dikurangi $D_{\text{Mac}}^2$).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur kuantitatif utama untuk pengendalian risiko struktural imunisasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai nominal alih-alih nilai sekarang dalam pembobotan $M^2$.</p>
  </details>
  <details>
  <summary><h3>C. Minimalisasi $M^2$ sebagai masalah optimasi portofolio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rumusan program kuadratik untuk memilih portofolio aset berdurasi $d_a = h$ yang memiliki risiko non-paralel terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rumusan program kuadratik untuk memilih portofolio aset berdurasi $D_A = H$ yang memiliki risiko non-paralel terkecil. [S3]</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif $\min_{\mathbf{x}} \sum x_i M_i^2$. Kendala nilai $\sum x_i P_i = PV_L$. Kendala durasi $\sum x_i P_i D_i = PV_L H$. Kendala non-negatif $x_i \ge 0$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Minimum $M^2$ secara alami memilih instrumen-instrumen yang arus kasnya paling rapat mengapit $H$ (pendekatan bullet). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah portofolio minimum $M^2$ masih memenuhi syarat konveksitas $C_A \ge C_L$ (atau minimal mendekati nol surplus). [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila tersedia tiga seri obligasi ($t=2, 4, 6, 10$ th) untuk $H=5$ th, optimasi minimum $M^2$ akan memusatkan bobot pada seri 4 th dan 6 th, bukan 2 th dan 10 th. Latihan: Jelaskan mengapa strategi ini juga menekan selisih return terhadap zero-coupon 5 th.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya transaksi atau likuiditas relatif tiap seri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori optimasi dengan pencocokan arus kas Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur dua tujuan berlawanan (memaksimalkan konveksitas sekaligus meminimalkan $M^2$) tanpa bobot prioritas.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan $M^2$ dengan batas bawah pengembalian (return bound)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara konseptual bagaimana fong-vasicek menurunkan batas bawah kerugian ketika kurva berubah bentuk secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual bagaimana Fong-Vasicek menurunkan batas bawah kerugian ketika kurva berubah bentuk secara acak. [S3]</p>
  <h4>Poin bahasan</h4><p>Pergeseran kurva paralel vs. non-paralel. Batas bawah selisih return portofolio. Dampak $M^2$ besar saat kurva mendatar/twist. Trade-off antara imbal hasil awal dan risiko struktural. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Bila dua portofolio memiliki $D_A = H$ sama, portofolio dengan $M^2$ lebih kecil memiliki rentang ketidakpastian pengembalian non-paralel yang lebih sempit. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua portofolio kandidat (barbell vs. bullet) dengan menghitung $M^2$ dan yield awal masing-masing sebelum memilih. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila portofolio bullet menghasilkan $M^2=1,2$ dan barbell $M^2=9,0$, eksposur risiko twist portofolio barbell secara kasar 7,5 kali lebih besar. Latihan: Tentukan pilihan terbaik bila manajer dana khawatir kurva akan mengalami flattening tajam.</p>
  <h4>Batas Cakupan</h4><p>Batas bawah Fong-Vasicek bersifat konservatif (worst-case bound).</p>
  <h4>Keterkaitan</h4><p>Memberi kerangka pengambilan keputusan terukur bagi pengelola dana pensiun.</p>
  <h4>Kesalahan umum</h4><p>Menilai kualitas imunisasi hanya dari kecocokan durasi tanpa melaporkan $M^2$.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan konsep dispersion untuk portofolio multi-liabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah meringkas gagasan indeks penyebaran relatif antara aset dan liabilitas ($m_a^2$ vs. $m_l^2$) dalam melindungi neraca majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas gagasan indeks penyebaran relatif antara aset dan liabilitas ($M_A^2$ vs. $M_L^2$) dalam melindungi neraca majemuk. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Dispersion aset $M_A^2 = \sum w_{A,t}(t - D)^2$. Dispersion liabilitas $M_L^2 = \sum w_{L,t}(t - D)^2$. Syarat Redington $M_A^2 > M_L^2$. Minimasi selisih positif $M_A^2 - M_L^2$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Target praktis modern: pilih $M_A^2 \ge M_L^2$ sedekat mungkin dengan $M_L^2$ (meminimalkan $M_A^2 - M_L^2 > 0$). [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memperlebar selisih $M_A^2 - M_L^2$ terlalu jauh; jaga tetap sedikit positif agar memenuhi syarat paralel sekaligus menekan risiko non-paralel. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika liabilitas memiliki $M_L^2 = 4,5$, portofolio aset dengan $M_A^2 = 5,0$ lebih aman terhadap risiko bentuk kurva dibanding portofolio dengan $M_A^2 = 16,0$. Latihan: Evaluasi apakah $M_A^2 = 4,0$ aman untuk skenario paralel.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan presisi tinggi untuk multi-liabilitas menggunakan KRD (Bab 9) atau dedication (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan jembatan langsung menuju Key-Rate Immunization.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $M_A^2 - M_L^2$ semakin besar selalu semakin baik bagi keselamatan neraca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Imunisasi Key-Rate Duration (KRD) terhadap Risiko Kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan strategi imunisasi multi-titik yang menyamakan eksposur aset dan liabilitas di setiap tenor kunci kurva imbal hasil.</p>
  <details>
  <summary><h3>A. Konsep KRD gap pada setiap tenor kunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun vektor selisih sensitivitas antara aset dan liabilitas pada seluruh titik tenor kunci kurva (misalnya 1, 2, 5, 10, 20, 30 th).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun vektor selisih sensitivitas antara aset dan liabilitas pada seluruh titik tenor kunci kurva (misalnya 1, 2, 5, 10, 20, 30 th). [S2]</p>
  <h4>Poin bahasan</h4><p>Vektor $KR01_A$ dari aset. Vektor $KR01_L$ dari liabilitas. Vektor gap bersih $KR01_{\text{gap}, k} = KR01_{A, k} - KR01_{L, k}$. Tujuan akhir: mendekatkan seluruh elemen vektor gap ke nol. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta S \approx -\sum_{k=1}^K KR01_{\text{gap}, k} \cdot \Delta s_k(\text{bps})$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung profil KR01 sisi aset dan sisi liabilitas pada himpunan titik kunci yang sama, lalu tampilkan diagram batang selisih keduanya. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meskipun total DV01 gap bernilai nol, jika $KR01_{\text{gap}, 2} = -\text{Rp50 jt}$ dan $KR01_{\text{gap}, 10} = +\text{Rp50 jt}$, neraca tetap menghadapi risiko steepening besar. Latihan: Tentukan berapa rugi/untung bila tenor 2 th turun 20 bps dan tenor 10 th naik 20 bps.</p>
  <h4>Batas Cakupan</h4><p>Definisi KRD merujuk metode tent-shift Ho (1992) pada Blueprint Buku 22 Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan metrik risiko Buku 22 menjadi alat proteksi liabilitas penuh.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan total durasi gap sambil mengabaikan konsentrasi gap pada ujung 20-30 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian bobot aset untuk KRD matching eksak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun sistem persamaan linear $\mathbf{k}_a \mathbf{x} = \mathbf{k}_l$ guna menetralkan eksposur di beberapa tenor kunci sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sistem persamaan linear $\mathbf{K}_A \mathbf{x} = \mathbf{k}_L$ guna menetralkan eksposur di beberapa tenor kunci sekaligus. [S2]</p>
  <h4>Poin bahasan</h4><p>Matriks KR01 per unit instrumen aset $\mathbf{K}_A$. Vektor target KR01 liabilitas $\mathbf{k}_L$. Vektor nominal aset $\mathbf{x}$. Overlay derivatif (swap/futures) bila instrumen fisik kurang. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{x} = \mathbf{K}_A^{-1} \mathbf{k}_L$ (bila jumlah instrumen sama dengan jumlah titik kunci). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih instrumen obligasi atau swap yang jatuh temponya dekat dengan setiap titik kunci agar matriks $\mathbf{K}_A$ bersifat dominan diagonal dan stabil. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan 4 obligasi acuan (2, 5, 10, 30 th) atau 4 kontrak swap untuk menyamakan seluruh keempat bucket KR01 dana pensiun. Latihan: Jelaskan mengapa matriks $\mathbf{K}_A$ menjadi tidak stabil jika dua instrumen bertenor terlalu berdekatan.</p>
  <h4>Batas Cakupan</h4><p>Bila solusi $\mathbf{x}$ mengandung nilai negatif padahal short-selling dilarang, gunakan optimasi kuadratik terkendala (Bab 9C).</p>
  <h4>Keterkaitan</h4><p>Memperluas sistem 1-faktor Bab 2 menjadi proteksi multi-faktor presisi.</p>
  <h4>Kesalahan umum</h4><p>Memakai obligasi tidak likuid sebagai instrumen hedging hanya demi memaksa kesamaan matriks.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi KRD matching dengan kendala non-negatif (Quadratic Programming)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan masalah minimasi norma kuadrat gap krd ketika jumlah aset berbeda atau posisi short tidak diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah minimasi norma kuadrat gap KRD ketika jumlah aset berbeda atau posisi short tidak diizinkan. [S2]</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif $\min_{\mathbf{x}} \|\mathbf{K}_A \mathbf{x} - \mathbf{k}_L\|_2^2$. Kendala anggaran $\mathbf{p}^T \mathbf{x} \le A_0$. Kendala $x_i \ge 0$. Penyesuaian bobot penalti per bucket. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\min_{\mathbf{x} \ge 0} (\mathbf{K}_A \mathbf{x} - \mathbf{k}_L)^T \mathbf{W} (\mathbf{K}_A \mathbf{x} - \mathbf{k}_L)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan solver optimasi kuadratik untuk mencari alokasi aset long-only yang paling merapatkan profil KRD aset ke liabilitas. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dana pensiun dengan mandat long-only tetap dapat menurunkan lebih dari 90% varians gap KRD menggunakan portofolio 6 seri obligasi pemerintah terpilah. Latihan: Identifikasi peran matriks bobot diagonal $\mathbf{W}$ bila volatilitas tenor 2 th lebih besar daripada tenor 30 th.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjamin selisih tepat nol bila tidak tersedia aset berdurasi sepanjang tenor liabilitas terjauh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan KRD matching dengan strategi Liability-Driven Investing (LDI) Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kendala anggaran sehingga alokasi melampaui dana tunai yang tersedia.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Interest Rate Swap untuk menutup gap KRD ujung panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan praktik industri memakai receiver swap 20-30 tahun guna memperpanjang durasi aset tanpa membeli obligasi fisik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan praktik industri memakai receiver swap 20-30 tahun guna memperpanjang durasi aset tanpa membeli obligasi fisik penuh. [S2]</p>
  <h4>Poin bahasan</h4><p>Sifat tanpa modal awal besar (unfunded overlay). Penerimaan fixed leg swap menambah durasi aset. Fleksibilitas penyesuaian tenor kunci. Kebutuhan penyediaan kas margin (collateral buffer). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$KR01_{\text{total}} = KR01_{\text{fisik}} + KR01_{\text{swap}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan nominal swap berdasarkan selisih $KR01_{\text{gap}}$ di tenor panjang dibagi $KR01$ per unit nominal swap. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dana pensiun kekurangan durasi di bucket 20 tahun sebesar Rp100 juta per bps, masuk posisi receiver swap 20 tahun menambah eksposur tanpa harus melikuidasi portofolio saham. Latihan: Hitung risiko likuiditas bila suku bunga melonjak +200 bps (variation margin call).</p>
  <h4>Batas Cakupan</h4><p>Menambah risiko kredit rekanan/kliring dan basis spread swap-Treasury.</p>
  <h4>Keterkaitan</h4><p>Sangat relevan bagi praktik dana pensiun modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan overlay swap tanpa menyiapkan cadangan kas likuid untuk margin call.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan KRD matching terhadap Cash-Flow Matching</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kemiripan konseptual saat jumlah titik kunci diperbanyak hingga mendekati seluruh jadwal pembayaran liabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kemiripan konseptual saat jumlah titik kunci diperbanyak hingga mendekati seluruh jadwal pembayaran liabilitas. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Limit KRD matching dengan simpul rapat. Persamaan vs. aproksimasi lokal. Kebutuhan rebalancing berkala pada KRD matching. Keunggulan biaya dan fleksibilitas KRD. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin rapat titik tenor kunci $\{t_k\}$, profil portofolio KRD matching semakin konvergen ke cash-flow matching. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih KRD matching ketika arus kas liabilitas belum pasti penuh (misal pensiun) dan cash-flow matching ketika liabilitas sudah tetap eksak. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kewajiban jatuh tempo 3 tahun yang tetap eksak cocok dicocokkan langsung (dedication), sedangkan kewajiban 30 tahun lebih efisien dikelola dengan KRD matching + overlay swap. Latihan: Sebutkan 2 alasan biaya menguntungkan KRD matching untuk horizon panjang.</p>
  <h4>Batas Cakupan</h4><p>KRD matching tetap memerlukan penyesuaian saat kurva bergeser dan waktu berjalan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok imunisasi (Bab 1-9) sebelum memasuki blok pencocokan arus kas (Bab 10-14).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan istilah 'cash-flow matched' pada portofolio yang hanya dicocokkan di 4 titik KRD.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar Pencocokan Arus Kas (Cash-Flow Matching / Dedication)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai pembahasan strategi pencocokan arus kas langsung yang menghasilkan kekebalan penuh terhadap seluruh jenis pergeseran suku bunga.</p>
  <details>
  <summary><h3>A. Definisi dan prinsip dasar dedication (cash-flow matching)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana setiap arus kas keluar liabilitas dibayar langsung dari kupon dan pokok obligasi yang jatuh tempo tepat pada atau sebelum tanggal tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana setiap arus kas keluar liabilitas dibayar langsung dari kupon dan pokok obligasi yang jatuh tempo tepat pada atau sebelum tanggal tersebut. [S3]</p>
  <h4>Poin bahasan</h4><p>Kecocokan nominal dan tanggal: $A_t \ge L_t$. Penghapusan penuh risiko suku bunga dan reinvestment risk (bila tepat). Tidak memerlukan rebalancing berkala. Sifat statis (buy-and-hold). [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh $t = 1, \dots, T$: $CF_{\text{aset}, t} = L_t$ (exact match) atau $CF_{\text{aset}, t} + B_{t-1}(1+r_{\text{kas}}) - B_t = L_t$ (dengan surplus kas). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tanggal dan jumlah pembayaran tiap kewajiban dengan jadwal kupon dan jatuh tempo obligasi yang tersedia di pasar. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kewajiban tetap Rp100 di $t=1$, Rp100 di $t=2$, dan Rp1.100 di $t=3$ dapat dicocokkan eksak menggunakan satu obligasi 3 tahun kupon 10% nominal Rp1.000. Latihan: Susun skema pembayaran eksak tanpa kas sisa untuk jadwal liabilitas $[50, 50, 1050]$.</p>
  <h4>Batas Cakupan</h4><p>Bila tidak ada obligasi zero-coupon, kelebihan kupon awal harus ditampung sementara pada kas dengan asumsi bunga konservatif.</p>
  <h4>Keterkaitan</h4><p>Menandai transisi dari strategi dinamis berbasis durasi ke strategi statis berbasis jadwal arus kas.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pencocokan arus kas memerlukan prediksi arah suku bunga di masa depan.</p>
  </details>
  <details>
  <summary><h3>B. Metode backward substitution (dedikasi manual dari belakang ke depan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan algoritma klasik mundur dari tahun jatuh tempo terakhir ($t$) menuju tahun pertama ($1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan algoritma klasik mundur dari tahun jatuh tempo terakhir ($T$) menuju tahun pertama ($1$). [S3]</p>
  <h4>Poin bahasan</h4><p>Dimulai dari liabilitas terakhir $L_T$. Pembelian obligasi jatuh tempo $T$ untuk melunasi $L_T$. Pengurangan kupon obligasi tersebut dari liabilitas tahun sebelumnya. Pengulangan mundur hingga $t=1$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$x_T = \frac{L_T}{F_T + C_T}$, lalu perbarui liabilitas bersih: $L_t^{\text{sisa}} = L_t - x_T C_T$ untuk semua $t \lt T$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan langkah mundur berurutan satu periode per satu periode tanpa mengabaikan kontribusi kupon dari seluruh obligasi bertenor lebih panjang. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk liabilitas $L=[100, 100, 1100]$ dan obligasi 3 th (kupon 8%), beli $x_3 = 1100/108 = 10,185$ lembar, menyisakan kewajiban tahun 1 dan 2 sebesar $100 - 10,185(8) = 18,52$. Latihan: Selesaikan langkah mundur untuk $t=2$ dan $t=1$ memakai obligasi kupon 6% dan 5%.</p>
  <h4>Batas Cakupan</h4><p>Algoritma manual tidak menjamin biaya total termurah bila tersedia lebih dari satu obligasi pada setiap tenor.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi dasar sebelum perumusan Linear Programming di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan substitusi dari tahun ke-1 ke tahun ke-3 sehingga kupon obligasi panjang tidak terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan mutlak dan keterbatasan praktis dedication</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan lima keunggulan utama (bebas risiko kurva, tanpa rebalancing) dan empat keterbatasan (biaya lebih tinggi, ketersediaan obligasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima keunggulan utama (bebas risiko kurva, tanpa rebalancing) dan empat keterbatasan (biaya lebih tinggi, ketersediaan obligasi). [S3]</p>
  <h4>Poin bahasan</h4><p>Bebas risiko paralel maupun non-paralel. Hampir bebas biaya transaksi pasca-pembentukan. Sangat cocok untuk skema pensiun tertutup (closed-book). Keterbatasan pilihan obligasi bertenor panjang dan likuiditas. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Premi biaya dedikasi: $\Delta \text{Cost} = \text{Biaya Dedication} - \text{Biaya Imunisasi}$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah premi biaya awal pencocokan arus kas lebih murah daripada biaya rebalancing dan eksposur risiko imunisasi sepanjang periode. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema penutupan kewajiban tetap 5 tahun (defeasance), kepastian hukum dan ketiadaan risiko suku bunga membuat dedication hampir selalu dipilih meski biaya awalnya sedikit lebih tinggi. Latihan: Sebutkan 2 situasi ketika dedication tidak mungkin diterapkan secara murni.</p>
  <h4>Batas Cakupan</h4><p>Obligasi callable tidak boleh digunakan untuk dedication karena arus kasnya dapat ditarik lebih awal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kapan organisasi memilih dedication alih-alih imunisasi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan obligasi callable berkupon tinggi ke dalam portofolio dedikasi hanya untuk menurunkan biaya awal.</p>
  </details>
  <details>
  <summary><h3>D. Perlakuan saldo kas sisa (carryover cash) antar-periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan asumsi suku bunga reinvestasi konservatif $r_{\text{kas}}$ untuk kelebihan arus kas masuk yang melampaui kewajiban di tahun awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi suku bunga reinvestasi konservatif $r_{\text{kas}}$ untuk kelebihan arus kas masuk yang melampaui kewajiban di tahun awal. [S3]</p>
  <h4>Poin bahasan</h4><p>Kelebihan arus kas $B_t > 0$. Asumsi konservatif $r_{\text{kas}}$ (misalnya 0% atau suku bunga rendah aman). Larangan peminjaman $B_t \ge 0$. Dampak pada biaya awal portofolio. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$B_t = B_{t-1}(1 + r_{\text{kas}}) + \sum_{i=1}^N CF_{i,t} x_i - L_t \ge 0$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan asumsi $r_{\text{kas}}$ konservatif (lazim 0% hingga setengah suku bunga pasar uang) agar strategi tetap tahan saat suku bunga jangka pendek turun tajam. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kupon tahun ke-1 melebihi kewajiban sebesar Rp50 juta dan diasumsikan $r_{\text{kas}}=0\%$, tepat Rp50 juta disimpan sebagai kas untuk membantu membayar kewajiban tahun ke-2. Latihan: Hitung pengurangan biaya awal bila $r_{\text{kas}}$ dinaikkan dari 0% ke 3%.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan asumsi $r_{\text{kas}}$ terlalu agresif mengembalikan risiko reinvestasi ke dalam strategi dedication.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan persamaan keseimbangan kas untuk model Linear Programming Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan saldo kas $B_t$ bernilai negatif (mengasumsikan pinjaman tanpa batas).</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan dedication simetris vs. exact cash-flow matching</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan antara pencocokan tepat (tanpa kas mengendap $b_t=0$) dan pencocokan konservatif dengan akumulasi surplus kas ($b_t \ge 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara pencocokan tepat (tanpa kas mengendap $B_t=0$) dan pencocokan konservatif dengan akumulasi surplus kas ($B_t \ge 0$). [S3]</p>
  <h4>Poin bahasan</h4><p>Exact match: hanya mungkin dengan zero-coupon atau struktur khusus. Dedication dengan carryover: jauh lebih realistis di pasar nyata. Syarat kelayakan (feasibility). Optimasi biaya minimum. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan solusi feasible exact match ($B_t=0$) selalu merupakan himpunan bagian dari dedication ($B_t \ge 0$). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Izinkan variabel surplus $B_t \ge 0$ ketika merancang model nyata agar permasalahan selalu memiliki solusi layak dan berbiaya lebih rendah. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengizinkan sisa kupon bergulir ke periode berikutnya sering menurunkan biaya portofolio beberapa persen dibanding memaksakan exact match memakai zero-coupon yang mahal. Latihan: Jelaskan hubungan keduanya dengan struktur kupon obligasi pasar.</p>
  <h4>Batas Cakupan</h4><p>Penambahan variabel $B_t$ akan diformalkan secara penuh pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai pengantar langsung ke optimasi Linear Programming.</p>
  <h4>Kesalahan umum</h4><p>Menutup seluruh solusi layak hanya karena menolak adanya saldo kas sementara di awal periode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Optimasi Linear Programming untuk Pencocokan Arus Kas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan model optimasi Linear Programming (LP) standar untuk membangun portofolio cash-flow matching berbiaya awal minimum.</p>
  <details>
  <summary><h3>A. Formulasi standar masalah biaya minimum (primal LP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun variabel keputusan, fungsi objektif, dan seluruh kendala linear untuk meminimalkan total harga beli obligasi plus kas awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun variabel keputusan, fungsi objektif, dan seluruh kendala linear untuk meminimalkan total harga beli obligasi plus kas awal. [S3]</p>
  <h4>Poin bahasan</h4><p>Variabel keputusan jumlah lembar obligasi $x_i \ge 0$ dan saldo kas $B_t \ge 0$. Harga kotor awal $p_i$. Keseimbangan arus kas di setiap tanggal $t = 1, \dots, T$. Fungsi objektif linear. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\min \; B_0 + \sum_{i=1}^N p_i x_i$ dengan kendala $B_{t-1}(1+r_{\text{kas}}) + \sum_{i=1}^N CF_{i,t} x_i - B_t = L_t$, $x_i \ge 0$, $B_t \ge 0$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan matriks arus kas $\mathbf{C}$ dengan baris menyatakan tanggal $t$ dan kolom menyatakan obligasi $i$, lalu masukkan ke solver LP. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 10 seri obligasi dan 10 periode tahunan, model hanya memiliki 21 variabel kontinu dan 10 kendala kesetaraan sehingga diselesaikan dalam hitungan milidetik. Latihan: Tulis lengkap kendala $t=1$ dan $t=T$ untuk 3 obligasi dan 3 periode.</p>
  <h4>Batas Cakupan</h4><p>Untuk lot pembelian bulat (misal kelipatan Rp1 juta), ubah variabel $x_i$ menjadi bilangan bulat (MILP, Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode standar industri paling efisien dalam pencocokan arus kas.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan variabel kas awal $B_0$ bila ada kewajiban jangka sangat pendek yang tidak memiliki obligasi cocok.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi ekonomi variabel dual (shadow prices)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan arti nilai dual $\lambda_t$ pada setiap kendala arus kas sebagai faktor diskonto implisit internal portofolio dedikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan arti nilai dual $\lambda_t$ pada setiap kendala arus kas sebagai faktor diskonto implisit internal portofolio dedikasi. [S3]</p>
  <h4>Poin bahasan</h4><p>Shadow price $\lambda_t = \frac{\partial \text{Cost}^*}{\partial L_t}$. Kesetaraan dengan faktor diskonto $d_{\text{impl}}(t)$. Deteksi tenor yang langka atau mahal. Prinsip complimentary slackness. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga optimal sama dengan nilai sekarang liabilitas terhadap harga bayangan: $\text{Cost}^* = \sum_{t=1}^T \lambda_t L_t$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai dual dari keluaran solver LP lalu bandingkan dengan faktor diskonto pasar bebas risiko $d(t)$ untuk melihat di mana terjadi kelangkaan instrumen. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\lambda_t$ lebih tinggi daripada $d(t)$ pasar pada tahun ke-7, setiap kenaikan kewajiban di tahun ke-7 lebih mahal didanai sehingga mengindikasikan kurangnya obligasi ideal di tenor tersebut. Latihan: Jelaskan arti ekonomi apabila $B_t > 0$ sehingga $\lambda_t = (1+r_{\text{kas}})\lambda_{t+1}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai dual hanya berlaku lokal sebelum basis solusi optimal berubah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori optimasi matematika dengan kurva faktor diskonto Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keluaran analisis sensitivitas dan shadow price dari solver LP.</p>
  </details>
  <details>
  <summary><h3>C. Kendala batas konsentrasi penerbit dan peringkat kredit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menambahkan kendala linear diversifikasi agar model lp tidak menempatkan seluruh dana pada satu seri obligasi murah berisiko tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kendala linear diversifikasi agar model LP tidak menempatkan seluruh dana pada satu seri obligasi murah berisiko tinggi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Batas maksimum bobot per seri atau penerbit ($p_i x_i \le u_i \cdot \text{Budget}$). Batas minimum bobot obligasi pemerintah. Kendala likuiditas maksimum per seri. Dampak kendala terhadap kenaikan biaya minimum. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala diversifikasi linear: $p_i x_i \le \alpha_{\max} \left(B_0 + \sum_j p_j x_j\right)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan batas konsentrasi langsung ke dalam sistem kendala linear; pantau kenaikan fungsi objektif untuk mengukur biaya diversifikasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa batas konsentrasi, LP cenderung memilih hanya beberapa seri obligasi ber-yield sedikit tertinggi. Menambah batas 10% per emiten menjaga keamanan kredit dengan kenaikan biaya minimal. Latihan: Tulis bentuk linear kendala batas maksimum 15% untuk kombinasi 2 obligasi emiten yang sama.</p>
  <h4>Batas Cakupan</h4><p>Terlalu banyak kendala ketat dapat membuat masalah LP menjadi infeasible (tidak memiliki solusi).</p>
  <h4>Keterkaitan</h4><p>Menyesuaikan model matematika murni dengan kebijakan manajemen risiko dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menerima solusi LP mentah yang menumpuk 80% dana pensiun pada satu seri obligasi kurang likuid.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi batas atas penjualan pendek atau larangan posisi negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan portofolio dedikasi bersifat long-only dan dapat dieksekusi tanpa risiko pemanggilan kembali pinjaman repo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan portofolio dedikasi bersifat long-only dan dapat dieksekusi tanpa risiko pemanggilan kembali pinjaman repo. [S3]</p>
  <h4>Poin bahasan</h4><p>Kendala $x_i \ge 0$. Kendala $B_t \ge 0$. Alasan melarang posisi short pada portofolio buy-and-hold. Dampak terhadap kestabilan nilai awal. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Semua transaksi dilakukan sekali di $t=0$ tanpa kebutuhan margin atau perpanjangan repo. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbedaan biaya jika kendala $x_i \ge 0$ dibuka; selisih kecil menegaskan tidak perlunya leverage pada strategi dedikasi. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membiarkan $x_i$ bebas tanda dapat menemukan peluang arbitrase semu antar-seri yang sebenarnya tidak ekonomis setelah biaya pinjaman repo. Latihan: Jelaskan mengapa kendala $B_t \ge 0$ wajib untuk meniadakan risiko bunga pinjaman di masa depan.</p>
  <h4>Batas Cakupan</h4><p>Mandat institusional pensiun/asuransi hampir selalu mensyaratkan long-only.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kelengkapan model primal LP Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan batas bawah $x_i \ge 0$ pada fungsi solver sehingga muncul saran short-selling.</p>
  </details>
  <details>
  <summary><h3>E. Uji verifikasi arus kas dan sensitivitas terhadap biaya transaksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan spread bid-ask ke dalam harga beli $p_i^{	ext{ask}}$ serta memverifikasi surplus kas akhir setiap periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan spread bid-ask ke dalam harga beli $p_i^{	ext{ask}}$ serta memverifikasi surplus kas akhir setiap periode. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penggunaan harga ask ($p_i^{\text{ask}}$) bukan mid-price. Pemeriksaan surplus akhir $B_T = 0$. Audit tidak adanya defisit di seluruh $t$. Perbandingan terhadap kurva spot. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan untuk semua $t$: $B_t^{\text{aktual}} = B_{t-1}^{\text{aktual}}(1+r_{\text{kas}}) + \sum CF_{i,t} x_i^* - L_t \ge 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan simulasi kas mandiri (out-of-solver verification) memakai harga eksekusi aktual ask sebelum menyetujui daftar pembelian obligasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memakai mid-price alih-alih harga ask untuk portofolio Rp500 miliar dapat meremehkan kebutuhan dana awal sebesar Rp0,5 hingga Rp1,5 miliar. Latihan: Tambahkan kolom `ask_spread` ke dalam tabel input LP.</p>
  <h4>Batas Cakupan</h4><p>Eksekusi pasar bertahap dapat mengalami pergeseran harga (slippage) kecil.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan kesiapan praktis menuju pemodelan integer Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan optimasi dengan mid-price tanpa memperhitungkan biaya transaksi riil.</p>
  </details>
  <details>
  <summary><h3>F. Analisis degenerasi dan solusi alternatif optimal dalam LP dedikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kondisi ketika dua atau lebih portofolio obligasi berbeda menghasilkan biaya awal minimum identik pada masalah pencocokan arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi ketika dua atau lebih portofolio obligasi berbeda menghasilkan biaya awal minimum identik pada masalah pencocokan arus kas. [S3]</p>
  <h4>Poin bahasan</h4><p>Non-uniqueness pada masalah LP. Pemilihan solusi sekunder berdasarkan likuiditas atau konveksitas. Stabilitas nilai objektif $\text{Cost}^*$. Pencegahan konsentrasi berlebih. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Bila terdapat beberapa solusi optimal $\mathcal{X}^*$, pilih $\mathbf{x} \in \mathcal{X}^*$ yang meminimalkan risiko konsentrasi atau memaksimalkan likuiditas. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menemukan biaya minimum $\text{Cost}^*$ di tahap 1, jalankan optimasi tahap 2 dengan kendala $\text{Cost} \le \text{Cost}^* + \epsilon$ untuk mengoptimalkan kriteria kualitas portofolio. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dua seri obligasi pemerintah bertenor 5 tahun memiliki yield hampir sama, solver dapat memilih salah satu secara acak; optimasi tahap 2 memilih seri on-the-run yang jauh lebih likuid. Latihan: Sebutkan 2 kriteria sekunder yang baik untuk tahap 2.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan leksikografis dua tahap menambah satu pemanggilan solver yang tetap sangat cepat pada LP.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kualitas praktis dari model LP Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi pertama yang keluar dari solver LP selalu satu-satunya solusi optimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dedikasi dengan Kendala Praktis: Lot Minimum, Pajak, dan Reinvestasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model LP Bab 11 menuju Mixed-Integer Linear Programming (MILP) dan menyertakan friksi pasar nyata.</p>
  <details>
  <summary><h3>A. Pemodelan lot pembelian minimum dan variabel bilangan bulat (MILP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani kenyataan bahwa obligasi diperdagangkan dalam kelipatan nilai nominal minimum (misal rp1 juta atau usd 1.000).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kenyataan bahwa obligasi diperdagangkan dalam kelipatan nilai nominal minimum (misal Rp1 juta atau USD 1.000). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Variabel integer $x_i \in \mathbb{Z}_{\ge 0}$. Kendala ukuran transaksi minimum (semi-continuous). Perbedaan solusi LP kontinu (pembulatan) vs. MILP eksak. Biaya tambahan akibat pembulatan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk variabel semi-kontinu: $m_{\min} z_i \le x_i \le M_{\max} z_i$ dengan $z_i \in \{0, 1\}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk portofolio besar, pembulatan ke atas solusi LP sering sudah sangat dekat dengan optimal; untuk portofolio kecil, gunakan solver MILP. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dana pensiun hanya mengelola Rp5 miliar, pembulatan lot obligasi bernilai nominal Rp100 juta dapat mengubah saldo kas sisa secara berarti sehingga MILP jauh lebih tepat. Latihan: Tulis kendala logika agar sebuah seri obligasi dipilih hanya jika pembelian minimal 10 lot.</p>
  <h4>Batas Cakupan</h4><p>Waktu komputasi MILP lebih panjang dibanding LP kontinu bila jumlah seri sangat besar.</p>
  <h4>Keterkaitan</h4><p>Membuat keluaran model siap dieksekusi langsung ke pasar modal.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan solusi LP ke bawah sehingga muncul kekurangan pembayaran kewajiban di tahun tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh pajak penghasilan kupon dan keuntungan modal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan arus kas bersih $cf_{i,t}$ dengan tarif pajak lokal atas bunga kupon dan selisih harga diskonto/premium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan arus kas bersih $CF_{i,t}$ dengan tarif pajak lokal atas bunga kupon dan selisih harga diskonto/premium. [S3]</p>
  <h4>Poin bahasan</h4><p>Tarif pajak kupon $\tau_c$. Arus kas kupon setelah pajak $C_i (1 - \tau_c)$. Perlakuan pajak atas nilai nominal jatuh tempo. Efek pajak terhadap pemilihan obligasi diskon vs. premium. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$CF_{i,t}^{\text{net}} = C_i (1 - \tau_c)$ untuk kupon reguler; pada jatuh tempo ditambah pokok setelah penyesuaian pajak diskonto. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan arus kas bersih setelah pajak di sisi kiri kendala LP agar kewajiban setelah pajak tetap tertutup penuh. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi berkupon rendah yang dibeli pada harga diskon dapat menghasilkan imbal hasil setelah pajak berbeda dibanding obligasi berkupon tinggi bagi investor kena pajak. Latihan: Sesuaikan rumus balance kas Bab 11A untuk memasukkan tarif pajak kupon $\tau_c = 10\%$.</p>
  <h4>Batas Cakupan</h4><p>Peraturan perpajakan obligasi sangat bergantung pada yurisdiksi dan status bebas pajak entitas (misalnya dana pensiun).</p>
  <h4>Keterkaitan</h4><p>Menghindari bias overstated arus kas pada entitas kena pajak.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan potongan pajak kupon saat menyusun jadwal dedikasi korporasi kena pajak.</p>
  </details>
  <details>
  <summary><h3>C. Dampak asumsi suku bunga reinvestasi pada kelebihan kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji sensitivitas total biaya awal portofolio terhadap variasi asumsi $r_{\text{kas}}$ dari 0% hingga suku bunga pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sensitivitas total biaya awal portofolio terhadap variasi asumsi $r_{\text{kas}}$ dari 0% hingga suku bunga pasar. [S3]</p>
  <h4>Poin bahasan</h4><p>Analisis sensitivitas $\text{Cost}^*(r_{\text{kas}})$. Nilai $r_{\text{kas}}$ agresif vs. konservatif. Risiko kekurangan dana bila bunga pasar uang jatuh di bawah $r_{\text{kas}}$. Strategi ladder kas jangka pendek. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi asumsi $r_{\text{kas}}$, semakin rendah biaya awal namun semakin besar pula risiko reinvestment yang ditanggung. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan model LP pada tiga tingkat $r_{\text{kas}}$ (misal 0%, 2%, 4%) untuk menyajikan rentang biaya dan profil risiko kepada pengambil keputusan. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skema dedikasi 10 tahun, menaikkan asumsi reinvestasi surplus dari 0% ke 4% dapat menurunkan biaya awal beberapa persen, tetapi menjadi rentan bila suku bunga jatuh ke 1%. Latihan: Tentukan pilihan $r_{\text{kas}}$ konservatif yang sesuai untuk jaminan hukum defeasance.</p>
  <h4>Batas Cakupan</h4><p>Asumsi $r_{\text{kas}}$ terlalu rendah menyebabkan portofolio menyimpan terlalu banyak kas berimbal hasil rendah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan trade-off biaya vs. kepastian kas.</p>
  <h4>Kesalahan umum</h4><p>Memakai suku bunga obligasi 10 tahun sebagai asumsi reinvestasi saldo kas sementara.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan obligasi ber-opsi (callable) dan ketidakpastian arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan alasan obligasi callable tidak ideal untuk dedikasi murni dan cara menerapkan aturan terburuk (worst-case date) bila terpaksa digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan alasan obligasi callable tidak ideal untuk dedikasi murni dan cara menerapkan aturan terburuk (worst-case date) bila terpaksa digunakan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Risiko penarikan dini (call risk). Penurunan tingkat kupon saat di-reinvestasi di era bunga rendah. Analisis yield-to-worst (YTW). Pembatasan alokasi seri callable. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam skenario konservatif, uji kendala arus kas pada kedua ekstrem: jatuh tempo akhir dan tanggal call pertama. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluarkan seluruh obligasi callable dari semesta input LP kecuali tidak ada alternatif non-callable sama sekali. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila obligasi callable 10 tahun ditarik penerbit pada tahun ke-3 saat suku bunga turun, dana wajib di-reinvestasi ke obligasi 7 tahun berkupon jauh lebih rendah sehingga menciptakan defisit pada tahun 4-10. Latihan: Identifikasi fitur kontrak obligasi yang harus diperiksa sebelum masuk semesta input.</p>
  <h4>Batas Cakupan</h4><p>Untuk obligasi beropsi, strategi KRD dinamis dengan model OAS lebih tepat daripada dedikasi statis.</p>
  <h4>Keterkaitan</h4><p>Menjaga kemurnian arus kas dalam strategi buy-and-hold.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tanggal jatuh tempo terjauh obligasi callable pasti tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Biaya transaksi jual-beli saat memperbarui portofolio dedikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur bagaimana mengganti sebagian obligasi lama dengan seri baru (bond swap) dapat menghemat biaya ketika struktur kewajiban berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur bagaimana mengganti sebagian obligasi lama dengan seri baru (bond swap) dapat menghemat biaya ketika struktur kewajiban berubah. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penambahan variabel jual $x_i^-$ dan beli $x_i^+$. Harga jual bid vs. harga beli ask. Fungsi objektif selisih biaya bersih. Pertimbangan pajak realisasi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$x_i = x_i^0 + x_i^+ - x_i^-$, dengan biaya transaksi tercakup dalam koefisien $(p_i^{\text{ask}} x_i^+ - p_i^{\text{bid}} x_i^-)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perumusan re-dedikasi ketika ada perubahan jadwal kewajiban (misalnya penambahan peserta pensiun baru) tanpa menjual seluruh portofolio lama. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjual seluruh obligasi lama lalu membeli baru dari nol akan membayar spread bid-ask dua kali lipat dibanding melakukan penyesuaian marjinal $x_i^+, x_i^-$. Latihan: Jelaskan mengapa fungsi objektif LP otomatis mencegah pembelian dan penjualan serentak pada seri yang sama.</p>
  <h4>Batas Cakupan</h4><p>Bila spread bid-ask nol, model re-dedikasi menyusut menjadi model LP awal Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan kesiapan operasional penuh.</p>
  <h4>Kesalahan umum</h4><p>Melikuidasi total portofolio dedikasi setiap kali jadwal liabilitas berubah sedikit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Horizon Matching (Kombinasi Dedikasi dan Imunisasi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi hibrida horizon matching yang menggabungkan kepastian cash-flow matching jangka pendek dan efisiensi imunisasi jangka panjang.</p>
  <details>
  <summary><h3>A. Struktur arsitektur dua zona: dedikasi (0-H) dan imunisasi (H-T)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan pembagian kewajiban menjadi zona awal (biasanya 0-5 tahun) yang dicocokkan kas penuh dan zona panjang yang diimunisasi durasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembagian kewajiban menjadi zona awal (biasanya 0-5 tahun) yang dicocokkan kas penuh dan zona panjang yang diimunisasi durasinya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Batas horizon pemisah $H$ (lazim 3-5 tahun). Zona 1 ($t \le H$): cash-flow matching eksak. Zona 2 ($t > H$): imunisasi durasi dan konveksitas. Penggabungan manfaat kedua pendekatan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Total portofolio $P = P_{\text{dedikasi}}(0 \le t \le H) + P_{\text{imunisasi}}(t > H)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan horizon $H$ berdasarkan ketersediaan likuiditas obligasi jangka pendek dan toleransi biaya rebalancing manajemen. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dana pensiun membagi kewajiban 25 tahun menjadi 5 tahun pertama (cash-flow matched untuk membayar pensiunan saat ini tanpa perlu jual aset) dan tahun ke-6 hingga ke-25 (diimunisasi). Latihan: Sebutkan alasan praktis memilih $H=5$ tahun dibanding $H=1$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Mengharuskan pembaruan bergulir (rolling horizon) setiap tahun agar zona dedikasi selalu terjaga.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan blok imunisasi (Bab 1-9) dan blok dedikasi (Bab 10-12).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan imunisasi murni untuk kewajiban bulan depan yang rawan risiko likuiditas penjualan paksa.</p>
  </details>
  <details>
  <summary><h3>B. Eliminasi risiko likuiditas dan forced selling di jangka pendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan mengapa dedikasi pada tahun-tahun awal mencegah institusi terpaksa menjual obligasi jangka panjang saat harga pasar sedang jatuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa dedikasi pada tahun-tahun awal mencegah institusi terpaksa menjual obligasi jangka panjang saat harga pasar sedang jatuh. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kebutuhan kas pasti untuk pembayaran manfaat pensiun. Bahaya sequence of returns risk pada penjualan paksa. Fungsi penyangga obligasi jangka pendek. Stabilitas arus kas masuk. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $CF_{\text{aset}, t} \ge L_t$ untuk seluruh $t \le H$, volume penjualan paksa obligasi panjang saat krisis bernilai tepat nol. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh pembayaran kewajiban dalam 3-5 tahun ke depan tertutup sepenuhnya oleh kupon dan pokok obligasi yang jatuh tempo alami. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat suku bunga melonjak tajam sehingga harga obligasi 20 tahun anjlok 25%, dana pensiun berstrategi horizon matching tetap membayar manfaat tahun berjalan dari pokok obligasi pendek yang jatuh tempo pada par. Latihan: Jelaskan dampak sebaliknya bila dana pensiun harus melikuidasi obligasi 20 tahun saat itu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghilangkan risiko perubahan nilai mark-to-market pada bagian portofolio di atas $H$.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa konsultan dana pensiun menyukai horizon matching.</p>
  <h4>Kesalahan umum</h4><p>Mengira zona dedikasi 5 tahun melindungi seluruh neraca 30 tahun dari fluktuasi akuntansi.</p>
  </details>
  <details>
  <summary><h3>C. Rolling horizon matching: pergeseran tahunan batas $H$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun prosedur pemeliharaan tahunan untuk menggeser satu tahun tambahan dari zona imunisasi ke zona dedikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur pemeliharaan tahunan untuk menggeser satu tahun tambahan dari zona imunisasi ke zona dedikasi. [S3]</p>
  <h4>Poin bahasan</h4><p>Pada akhir tahun 1, kewajiban tahun $H+1$ masuk ke zona dedikasi. Pencocokan ulang kas untuk tahun ke-$(H+1)$. Pengelolaan ulang durasi zona sisa. Efisiensi perputaran rendah. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap periode $t$, dedikasi ulang hanya satu tahun terdepan di perbatasan $H$ tanpa mengganggu tahun-tahun yang sudah terkunci. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan evaluasi tahunan guna memastikan kupon dari portofolio panjang cukup mendanai kebutuhan penambahan di batas horizon baru. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada struktur 5 tahun, setiap awal tahun cukup memastikan kewajiban tahun ke-5 yang baru tertutup dengan arus kas matang dari portofolio. Latihan: Bandingkan tingkat turnover tahunan rolling horizon matching terhadap rebalancing penuh imunisasi bulanan.</p>
  <h4>Batas Cakupan</h4><p>Pergerakan suku bunga pada zona imunisasi dapat membuat biaya pembelian tahun ke-$(H+1)$ berfluktuasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dinamika jangka panjang dari strategi hibrida.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan zona dedikasi menyusut dari 5 tahun menjadi 0 tanpa pernah digulirkan kembali.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan biaya dan risiko: Imunisasi vs. Horizon Matching vs. Dedication</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun matriks pembandingan terukur pada lima dimensi: biaya awal, risiko non-paralel, risiko likuiditas, biaya rebalancing, dan kemudahan pengelolaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks pembandingan terukur pada lima dimensi: biaya awal, risiko non-paralel, risiko likuiditas, biaya rebalancing, dan kemudahan pengelolaan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Biaya awal: Imunisasi $\le$ Horizon $\le$ Dedication. Risiko non-paralel: Dedication (0) $\lt$ Horizon $\lt$ Imunisasi. Risiko likuiditas: rendah pada Horizon dan Dedication. Kebutuhan rebalancing berkala. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih strategi yang meminimalkan fungsi kerugian total: $\text{Biaya Awal} + \text{Biaya Rebalancing} + \lambda \cdot \text{Risiko Residual}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks perbandingan ini saat mempresentasikan rekomendasi kebijakan aset-liabilitas kepada komite investasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dana pensiun berumur 30 tahun, horizon matching 5 tahun biasanya menawarkan titik keseimbangan biaya-risiko terbaik antara dua ekstrem murni. Latihan: Tentukan strategi paling tepat bagi perusahaan yang wajib menyelesaikan seluruh utang dalam 3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Nilai parameter preferensi risiko $\lambda$ bergantung pada toleransi sponsor dana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh materi Bab 1-13 dalam satu kerangka keputusan jernih.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan biaya awal saja tanpa memasukkan potensi kerugian risiko non-paralel.</p>
  </details>
  <details>
  <summary><h3>E. Contoh numerik penyusunan portofolio Horizon Matching 5 tahun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun satu ilustrasi terpadu berupa jadwal liabilitas 10 tahun yang dibagi menjadi zona dedikasi 1-3 tahun dan zona imunisasi 4-10 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun satu ilustrasi terpadu berupa jadwal liabilitas 10 tahun yang dibagi menjadi zona dedikasi 1-3 tahun dan zona imunisasi 4-10 tahun. [S3]</p>
  <h4>Poin bahasan</h4><p>Kewajiban tahun 1-3 dicocokkan kas penuh. Kewajiban tahun 4-10 dihitung $PV, D_{\text{FW}}, C_{\text{FW}}$. Aset untuk zona 2 dipadankan dengan bobot barbell/KRD. Verifikasi agregat seluruh neraca. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan kupon dari obligasi zona imunisasi ikut diperhitungkan sebagai arus kas masuk pada zona dedikasi 1-3 tahun. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan optimasi gabungan (joint optimization) agar kupon panjang tidak terbuang sia-sia dan justru menurunkan biaya pendanaan zona pendek. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 10 tahun di zona imunisasi tetap membayar kupon setiap tahun selama tahun ke-1 hingga ke-3, sehingga mengurangi nominal obligasi pendek yang wajib dibeli untuk zona dedikasi. Latihan: Hitung penghematan pembelian aset pendek bila zona 2 menyumbang kupon Rp30 juta per tahun.</p>
  <h4>Batas Cakupan</h4><p>Joint optimization menghasilkan efisiensi biaya lebih baik daripada optimasi terpisah dua kantong.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 menuju strategi dedikasi korporasi (defeasance) di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi kupon awal dari obligasi zona imunisasi saat mendanai zona dedikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Defeasance Utang Korporasi dan Bond Ladder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua aplikasi praktis pencocokan arus kas paling populer di dunia nyata: in-substance defeasance korporasi dan strategi bond ladder investor.</p>
  <details>
  <summary><h3>A. In-substance defeasance: pelunasan utang di neraca memakai portofolio pemerintah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mekanisme menempatkan portofolio obligasi pemerintah berarus kas cocok ke dalam trust khusus untuk melunasi utang korporasi tanpa menariknya dari pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme menempatkan portofolio obligasi pemerintah berarus kas cocok ke dalam trust khusus untuk melunasi utang korporasi tanpa menariknya dari pasar. [S3]</p>
  <h4>Poin bahasan</h4><p>Trust tidak dapat dibatalkan (irrevocable trust). Arus kas obligasi pemerintah persis mencocokkan kupon dan pokok utang. Kondisi akuntansi dan hukum yurisdiksi. Keuntungan penghematan biaya saat yield pemerintah lebih tinggi dari kupon utang lama. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Keuntungan ekonomi terjadi bila nilai beli portofolio pemerintah lebih kecil dari nilai nominal atau harga beli kembali utang lama di pasar. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun model LP pencocokan arus kas Bab 11 memakai hanya surat utang pemerintah bebas risiko sesuai jadwal kupon dan pokok obligasi korporasi. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perusahaan memiliki utang kupon 4% jatuh tempo 5 tahun saat yield pemerintah naik ke 6%; biaya mendirikan portofolio dedikasi pemerintah jauh lebih murah dibanding melunasi pada nilai par. Latihan: Jelaskan mengapa risiko gagal bayar penerbit harus dikeluarkan saat memakai trust bebas risiko.</p>
  <h4>Batas Cakupan</h4><p>Perlakuan akuntansi penghapusan utang dari neraca diatur ketat oleh standar akuntansi lokal (PSAK/IFRS/US GAAP).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi korporasi nyata dari dedication Bab 10-12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efek akuntansi otomatis sama di seluruh yurisdiksi tanpa verifikasi auditor independen.</p>
  </details>
  <details>
  <summary><h3>B. Strategi Bond Ladder (tangga obligasi) untuk investor dan rumah tangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan konstruksi portofolio obligasi berjatuh tempo terpisah merata (misal 1, 2, 3, 4, 5 tahun) guna meredam risiko reinvestasi sekaligus menjaga likuiditas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan konstruksi portofolio obligasi berjatuh tempo terpisah merata (misal 1, 2, 3, 4, 5 tahun) guna meredam risiko reinvestasi sekaligus menjaga likuiditas. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Alokasi bobot merata pada setiap anak tangga tenor. Pengguliran tahunan (reinvestasi obligasi jatuh tempo ke tenor terpanjang). Rata-rata imbal hasil halus sepanjang siklus suku bunga. Kemudahan manajemen mandiri. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ladder $N$ tahun: setiap tahun porsi $1/N$ jatuh tempo dan dibelikan kembali obligasi baru bertenor $N$ tahun. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rentang tenor ladder sesuai kebutuhan likuiditas dan toleransi fluktuasi harga rata-rata (durasi rata-rata $\approx (N+1)/2$ untuk zero-coupon). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ladder 5 tahun senilai Rp500 juta menempatkan Rp100 juta pada masing-masing tenor 1, 2, 3, 4, dan 5 tahun; setiap tahun tersedia Rp100 juta likuiditas par. Latihan: Hitung durasi rata-rata aproksimasi untuk ladder 10 tahun zero-coupon.</p>
  <h4>Batas Cakupan</h4><p>Bond ladder tidak mencocokkan tanggal spesifik kewajiban besar tunggal (seperti biaya kuliah satu kali), namun sangat efisien untuk arus kas berulang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kompleks institusi ke aplikasi praktis investor ritel.</p>
  <h4>Kesalahan umum</h4><p>Mengganti tangga dengan satu obligasi tunggal tenor terpanjang sehingga kehilangan likuiditas tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan kinerja Bond Ladder vs. Barbell vs. Bullet</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi perbedaan profil durasi, konveksitas, distribusi krd, dan sensitivitas roll-down ketiga struktur klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi perbedaan profil durasi, konveksitas, distribusi KRD, dan sensitivitas roll-down ketiga struktur klasik. [S2]</p>
  <h4>Poin bahasan</h4><p>Ladder: KRD merata, roll-down stabil, reinvestasi mulus. Bullet: konveksitas kecil, risiko twist rendah di satu titik. Barbell: konveksitas tinggi, unggul saat flattening. Kesesuaian dengan rezim suku bunga. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan ketiga struktur pada total nilai pasar dan durasi modifikasi yang identik. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketiga portofolio terhadap skenario pergeseran paralel, steepening, flattening, dan kenaikan bertahap suku bunga selama 3 tahun. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada skenario suku bunga naik bertahap setiap tahun, ladder secara konsisten menginvestasikan ulang obligasi jatuh tempo ke kupon lebih tinggi dibanding bullet yang terkunci di tenor menengah. Latihan: Sebutkan kapan barbell paling unggul dibanding ladder.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan tergantung pada pandangan bentuk kurva dan kebutuhan arus kas investor.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan kembali ke analisis Blueprint Buku 22 Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap salah satu dari ketiga struktur secara mutlak selalu mengalahkan dua lainnya di semua kondisi pasar.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan STRIPS dan Treasury zero-coupon dalam pencocokan presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan peran obligasi nol-kupon pemerintah untuk mengisi titik arus kas yang sulit dicapai oleh obligasi kupon biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan peran obligasi nol-kupon pemerintah untuk mengisi titik arus kas yang sulit dicapai oleh obligasi kupon biasa. [S2]</p>
  <h4>Poin bahasan</h4><p>Ketiadaan risiko reinvestasi internal. Ketepatan waktu pembayaran tunggal. Likuiditas STRIPS kupon vs. STRIPS pokok. Isu pajak phantom income pada akun kena pajak. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk arus kas target $L_t$ pada tanggal $t$, jumlah nominal STRIPS yang dibeli tepat $F_t = L_t$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan STRIPS khususnya pada tanggal kewajiban besar yang tidak seragam (lump-sum liability) atau di tenor sangat panjang. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membayar kewajiban tunggal Rp10 miliar tepat 12 tahun lagi, membeli STRIPS 12 tahun nominal Rp10 miliar langsung menyelesaikan seluruh masalah imunisasi tanpa rebalancing. Latihan: Mengapa investor ritel kena pajak sering menghindari STRIPS di luar akun pensiun?</p>
  <h4>Batas Cakupan</h4><p>Spread bid-ask STRIPS cenderung lebih lebar dibanding Treasury Notes on-the-run.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan instrumen ideal untuk dedikasi eksak.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek pajak atas bunga akrual tahunan yang tidak diterima tunai (phantom income).</p>
  </details>
  <details>
  <summary><h3>E. Peran bond ladder dalam mengantisipasi transisi menuju pensiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang jadwal jembatan obligasi (retirement income bridge) untuk menutup kebutuhan hidup 5-10 tahun pertama masa pensiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jadwal jembatan obligasi (retirement income bridge) untuk menutup kebutuhan hidup 5-10 tahun pertama masa pensiun. [S2]</p>
  <h4>Poin bahasan</h4><p>Keseimbangan dengan portofolio saham pertumbuhan. Pengurangan risiko urutan pengembalian (sequence risk). Penyesuaian inflasi melalui TIPS ladder. Rencana penarikan berkala. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Besarnya anak tangga tahun $t$ disesuaikan dengan proyeksi pengeluaran bersih riil setelah dikurangi pendapatan pensiun tetap. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun TIPS ladder untuk menjaga daya beli pengeluaran dasar masa pensiun dari risiko inflasi tak terduga. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan 10-year TIPS ladder untuk menutupi selisih kebutuhan hidup tahunan sebesar Rp120 juta riil per tahun memberi kepastian daya beli sembari membiarkan portofolio saham bertumbuh jangka panjang. Latihan: Bedakan perlindungan inflasi antara nominal bond ladder dan TIPS ladder.</p>
  <h4>Batas Cakupan</h4><p>Bukan nasihat keuangan pribadi; parameter pengeluaran harus disesuaikan kondisi masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum memasuki konteks institusional LDI Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan seluruh biaya hidup tahun pertama bergantung pada fluktuasi harga pasar saham.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Liability-Driven Investing (LDI) dan Risiko Inflasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan modern imunisasi pada dana pensiun manfaat pasti (DB pension) dan asuransi melalui kerangka LDI.</p>
  <details>
  <summary><h3>A. Struktur portofolio LDI: hedging portfolio vs. return-seeking portfolio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan aset menjadi dua bagian fungsional: pelindung liabilitas (obligasi/swap) dan penghasil imbal hasil (ekuitas/alternatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan aset menjadi dua bagian fungsional: pelindung liabilitas (obligasi/swap) dan penghasil imbal hasil (ekuitas/alternatif). [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Liability-hedging portfolio (LHP). Return-seeking portfolio (RSP). Hedge ratio durasi terhadap liabilitas. Pengelolaan funding ratio. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Hedge Ratio} = \frac{DV01_{\text{aset}}}{DV01_{\text{liabilitas}}}$. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan hedge ratio secara bertahap seiring membaiknya funding ratio (glidepath de-risking) guna mengunci surplus yang telah diraih. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika funding ratio meningkat dari 85% menjadi 100%, dana pensiun menurunkan alokasi saham dan meningkatkan porsi obligasi panjang/swap hingga hedge ratio mencapai 80%-100%. Latihan: Jelaskan mengapa mengejar imbal hasil tinggi saat sudah surplus 105% menciptakan risiko asimetris.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan regulasi lokal memengaruhi batas minimum alokasi obligasi pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan wajah industri kontemporer dari teori imunisasi Redington.</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan LHP hanya berdasarkan return nominal absolut tanpa membandingkannya dengan perubahan nilai liabilitas.</p>
  </details>
  <details>
  <summary><h3>B. Imunisasi kewajiban terkait inflasi memakai obligasi TIPS/indeks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengganti durasi nominal dengan durasi riil ketika manfaat pensiun disesuaikan secara otomatis terhadap inflasi cpi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti durasi nominal dengan durasi riil ketika manfaat pensiun disesuaikan secara otomatis terhadap inflasi CPI. [S2]</p>
  <h4>Poin bahasan</h4><p>Kewajiban riil (inflation-indexed liabilities). Real duration $D_{\text{real}}$. Lindung nilai dengan TIPS atau inflation swap. Gap antara inflasi upah dan inflasi CPI. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Real Gap} = D_{\text{real}, A} - \frac{L}{A} D_{\text{real}, L}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kewajiban tetap (nominal) dari kewajiban berindeks inflasi (riil) sebelum mencocokkan asetnya. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skema pensiun yang menjanjikan kenaikan manfaat sesuai inflasi tahunan memerlukan obligasi terkait inflasi; memakai obligasi nominal saja tetap rentan terhadap lonjakan inflasi. Latihan: Identifikasi risiko dasar bila kenaikan upah melampaui inflasi CPI sebesar 1% per tahun.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan pasokan obligasi terkait inflasi jangka panjang kerap menuntut penggunaan inflation swap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke materi kurva riil pada Blueprint Buku 23 Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan obligasi nominal berdurasi sama untuk melindungi kewajiban berindeks inflasi.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi risiko suku bunga vs. risiko spread kredit dalam LDI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa akuntansi liabilitas pensiun (sering didiskonto dengan yield obligasi korporasi aa) menimbulkan kebutuhan manajemen spread duration.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa akuntansi liabilitas pensiun (sering didiskonto dengan yield obligasi korporasi AA) menimbulkan kebutuhan manajemen spread duration. [S2]</p>
  <h4>Poin bahasan</h4><p>Diskonto liabilitas berbasis kurva korporasi AA (misal IFRS/IAS 19). Risiko pelebaran/penyempitan credit spread. Penggunaan obligasi korporasi berkualitas tinggi dalam LHP. Korelasi negatif antara ekuitas dan spread kredit. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta S \approx -(DV01_A - DV01_L)\Delta r - (CS01_A - CS01_L)\Delta Z$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak hanya $DV01$ suku bunga acuan yang seimbang, tetapi juga pertimbangkan seberapa besar $CS01$ obligasi korporasi untuk menutup sensitivitas akuntansi AA. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat krisis kredit, spread korporasi AA melebar +100 bps sehingga nilai sekarang liabilitas akuntansi turun; jika LHP hanya berisi Treasury tanpa obligasi korporasi, surplus melambung saat krisis lalu jatuh saat spread menyempit. Latihan: Analisis trade-off risiko gagal bayar saat menambah obligasi korporasi ke LHP.</p>
  <h4>Batas Cakupan</h4><p>Batas toleransi risiko gagal bayar penerbit tetap berlaku ketat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pandangan kurva kredit Buku 23 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan basis spread antara kurva diskonto liabilitas akuntansi dan instrumen LHP.</p>
  </details>
  <details>
  <summary><h3>D. Risiko likuiditas agunan (collateral risk) pada leverage LDI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkaji bahaya margin call mendadak pada strategi ldi yang memakai overlay swap atau repo saat suku bunga melonjak tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkaji bahaya margin call mendadak pada strategi LDI yang memakai overlay swap atau repo saat suku bunga melonjak tajam. [S2]</p>
  <h4>Poin bahasan</h4><p>Variation margin pada kenaikan yield cepat. Batas ketahanan likuiditas (yield buffer). Bahaya penjualan paksa aset (fire sale). Pelajaran krisis pasar obligasi Inggris 2022. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan kas margin $\approx DV01_{\text{swap}} \times \Delta y(\text{bps})$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji stres kenaikan suku bunga cepat +200 hingga +400 bps dalam hitungan hari guna memastikan kas likuid dan instrumen pasar uang selalu memadai. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dana pensiun memiliki overlay swap dengan DV01 Rp10 miliar per bps, lonjakan yield +200 bps memicu kewajiban setor agunan tunai Rp2 triliun dalam waktu singkat. Latihan: Hitung buffer kas minimum yang diperlukan untuk menahan kenaikan +300 bps.</p>
  <h4>Batas Cakupan</h4><p>Manajemen krisis likuiditas merupakan aspek tata kelola risiko di luar cakupan matematika durasi murni.</p>
  <h4>Keterkaitan</h4><p>Memberikan peringatan nyata paling krusial dalam aplikasi modern imunisasi.</p>
  <h4>Kesalahan umum</h4><p>Memaksimalkan leverage LDI tanpa melakukan stress test likuiditas agunan harian.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan risiko umur panjang (longevity risk) di luar cakupan bunga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengakui secara tegas batas imunisasi keuangan bahwa risiko perubahan angka harapan hidup peserta tidak dapat ditutup oleh obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengakui secara tegas batas imunisasi keuangan bahwa risiko perubahan angka harapan hidup peserta tidak dapat ditutup oleh obligasi. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian arus kas keluar pensiun. Pergeseran usia harapan hidup. Peran reasuransi, longevity swap, atau annuity buyout. Pemisahan tanggung jawab aktuaris vs. manajer obligasi. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Total risiko liabilitas = Risiko Keuangan (Suku Bunga & Inflasi) + Risiko Aktuarial (Mortalitas/Longevity). [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembaruan proyeksi arus kas liabilitas bersama aktuaris secara berkala sebelum menjalankan penyesuaian ulang LHP. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan rata-rata harapan hidup pensiunan sebesar 1 tahun memperpanjang jadwal pembayaran manfaat di ujung panjang yang memerlukan penambahan durasi aset tambahan. Latihan: Sebutkan 2 cara institusi memitigasi risiko longevity.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tabel mortalitas berada di luar cakupan Matematika Keuangan Cabang 07.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan antara risiko pasar dan risiko aktuaria.</p>
  <h4>Kesalahan umum</h4><p>Mengira imunisasi obligasi menghapus seluruh ketidakpastian neraca dana pensiun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perbandingan Komprehensif Strategi ALM dan Pemilihan Metode</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesiskan seluruh strategi dari Bab 1 hingga Bab 15 ke dalam kerangka pemilihan kuantitatif yang terukur.</p>
  <details>
  <summary><h3>A. Matriks perbandingan enam strategi manajemen liabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan secara berdampingan: buy-and-hold tak cocok, single-liability immunization, redington, fisher-weil, krd/ldi, horizon matching, dan dedication.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara berdampingan: Buy-and-Hold Tak Cocok, Single-Liability Immunization, Redington, Fisher-Weil, KRD/LDI, Horizon Matching, dan Dedication. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Sensitivitas terhadap pergeseran paralel. Sensitivitas terhadap twist/non-paralel. Kebutuhan rebalancing dan biaya transaksi. Kesesuaian untuk arus kas pasti vs. tak pasti. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi skor kelayakan berdasarkan empat sumbu: Keamanan Paralel, Keamanan Kurva, Efisiensi Biaya, dan Fleksibilitas Operasional. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks perbandingan untuk mengeliminasi strategi yang melanggar kendala likuiditas, regulasi, atau kepastian arus kas institusi. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dana defeasance utang hukum 5 tahun otomatis terarah ke Dedication; dana pensiun terbuka 30 tahun terarah ke Horizon Matching atau KRD/LDI. Latihan: Tentukan pilihan terbaik bagi perusahaan asuransi jiwa dengan portofolio anuitas 15 tahun.</p>
  <h4>Batas Cakupan</h4><p>Bukan daftar kaku; beberapa institusi menggabungkan dua strategi lintas blok produk.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti seluruh buku ke dalam satu panduan strategis.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode paling rumit secara matematis walau masalah liabilitasnya sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria kelayakan data, instrumen, dan infrastruktur risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai apakah ketersediaan obligasi di pasar lokal dan kapasitas sistem mendukung strategi pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah ketersediaan obligasi di pasar lokal dan kapasitas sistem mendukung strategi pilihan. [S2]</p>
  <h4>Poin bahasan</h4><p>Panjang tenor obligasi pemerintah yang likuid. Ketersediaan pasar swap/futures lokal. Kualitas sistem valuasi harian. Biaya transaksi dan pajak. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tenor maksimum obligasi likuid $T_{\max} \lt D_L$, imunisasi penuh tanpa derivatif tidak mungkin tercapai. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit ketersediaan pasar terlebih dahulu sebelum mengadopsi mandat KRD matching atau dedication penuh. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di pasar obligasi berkembang yang tenor terjauhnya 15 tahun, liabilitas 25 tahun menghadapi duration gap struktural kecuali tersedia derivatif lintas mata uang ter-hedge. Latihan: Identifikasi 3 prasyarat pasar bagi strategi KRD matching.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan pasar lokal memerlukan penyesuaian kebijakan manajemen risiko.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori buku teks dengan realitas pasar keuangan di berbagai negara.</p>
  <h4>Kesalahan umum</h4><p>Menulis kebijakan investasi KRD ketat padahal hanya tersedia 4 seri obligasi cair di pasar.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran kinerja pasca-implementasi (attribution analysis)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan perubahan surplus aktual menjadi lima komponen penyebab: carry/spread, pergeseran paralel, pergeseran non-paralel, konveksitas, dan biaya transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan perubahan surplus aktual menjadi lima komponen penyebab: carry/spread, pergeseran paralel, pergeseran non-paralel, konveksitas, dan biaya transaksi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Surplus attribution $\Delta S = \Delta S_{\text{carry}} + \Delta S_{\text{par}} + \Delta S_{\text{non-par}} + \Delta S_{\text{conv}} - \text{Cost}$. Identifikasi sumber deviasi (tracking error). Umpan balik ke proses rebalancing. Pelaporan transparan ke komite risiko. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Tracking error surplus: $\text{TE}_S = \text{Std}(\Delta S_t / L_t)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan rekonsiliasi atribusi setiap kuartal agar penyimpangan kinerja dapat dijelaskan secara objektif tanpa spekulasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika surplus turun $-0,4\%$ dalam satu kuartal padahal durasi sudah cocok, atribusi dapat membuktikan bahwa $-0,35\%$ berasal dari twist kurva dan $-0,05\%$ dari biaya transaksi rebalancing. Latihan: Hitung persentase variasi yang dijelaskan oleh masing-masing komponen.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan data kurva harian yang bersih dan konsisten antara aset dan liabilitas.</p>
  <h4>Keterkaitan</h4><p>Menjamin akuntabilitas kuantitatif pengelolaan aset-liabilitas.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan laba/rugi portofolio aset tanpa mengaitkannya dengan pergerakan nilai liabilitas.</p>
  </details>
  <details>
  <summary><h3>D. Uji stres dan backtesting historis perbandingan antar-strategi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan metodologi uji balik menggunakan siklus suku bunga historis guna membandingkan ketahanan surplus berbagai strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metodologi uji balik menggunakan siklus suku bunga historis guna membandingkan ketahanan surplus berbagai strategi. [S2]</p>
  <h4>Poin bahasan</h4><p>Skenario kenaikan tajam (tightening cycle). Skenario penurunan tajam (easing cycle). Skenario pembalikan kurva (inversion). Distribusi surplus akhir. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi metrik: Mean Surplus, Worst-Case Deficit, Surplus Volatility, dan Total Turnover. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan simulasi pada minimal tiga rezim historis berbeda menggunakan aturan rebalancing yang sama dan biaya transaksi realistis. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama siklus kenaikan suku bunga cepat, portofolio tak terlindung mengalami defisit tajam, sedangkan Redington, KRD, dan Dedication berhasil menjaga funding ratio di atas atau dekat 100%. Latihan: Bandingkan total turnover antara Redington bulanan vs. Horizon Matching tahunan.</p>
  <h4>Batas Cakupan</h4><p>Hasil backtest historis tidak menjamin kejadian ekstrem masa depan akan memiliki pola sama persis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat validasi empiris sebelum implementasi dana nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji strategi pada satu periode pasar tenang yang menguntungkan.</p>
  </details>
  <details>
  <summary><h3>E. Tata kelola investasi dan dokumentasi mandat ALM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan elemen wajib dalam investment policy statement (ips) untuk program imunisasi atau pencocokan arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan elemen wajib dalam Investment Policy Statement (IPS) untuk program imunisasi atau pencocokan arus kas. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Tujuan surplus dan batas minimum funding ratio. Definisi kurva diskonto liabilitas resmi. Batas gap durasi, KRD, dan konsentrasi kredit. Jadwal pelaporan dan prosedur eskalasi pelanggaran. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist mandat: `(Target Metric, Tolerance Band, Rebalancing Rule, Approved Instruments, Collateral Limit)`. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh pihak (aktuaris, manajer investasi, kustodian, komite risiko) menyetujui definisi matematis yang sama sebelum transaksi pertama dijalankan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: IPS menetapkan toleransi gap durasi $\pm 0,25$ tahun, batas konsentrasi emiten korporasi 5%, dan cadangan kas likuid minimum untuk menutup lonjakan yield +200 bps. Latihan: Tulis 3 butir aturan eskalasi jika hedge ratio jatuh di bawah batas bawah.</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum mandat disesuaikan dengan regulasi perwalian dan dana pensiun setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum memasuki implementasi komputasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan mandat imunisasi tanpa batas toleransi eksplisit tertulis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Implementasi Komputasi Imunisasi dan Solver LP Dedikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci arsitektur komputasi modular untuk menjalankan imunisasi Redington/Fisher-Weil, KRD matching, dan solver LP dedikasi secara reproducible.</p>
  <details>
  <summary><h3>A. Struktur data standar untuk jadwal aset, liabilitas, dan kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang skema tabel input bersih untuk menghindari ketidaksinkronan tanggal, satuan mata uang, dan konvensi hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema tabel input bersih untuk menghindari ketidaksinkronan tanggal, satuan mata uang, dan konvensi hari. [S2]</p>
  <h4>Poin bahasan</h4><p>Tabel `liabilities`: `(date, amount, type)`. Tabel `bonds`: `(id, maturity, coupon, freq, dirty_ask, dirty_bid, rating)`. Objek `yield_curve` (dari Buku 23). Validasi satuan ribuan/jutaan/miliaran. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Standarisasi seluruh arus kas ke tanggal relatif tahun pecahan $t_k > 0$ berbasis hari kalender yang seragam. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan assertion otomatis untuk memastikan tidak ada tanggal jatuh tempo di masa lalu dan tidak ada nilai negatif yang tidak disengaja. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu kesalahan skala (memasukkan nominal kewajiban dalam ribuan sementara harga obligasi dalam satuan penuh) akan merusak hasil optimasi 1.000 kali lipat. Latihan: Rancang fungsi validasi skema input 4 baris.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada rancangan data agnostik bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi bersih bagi seluruh modul solver Bab 17B-17D.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data kuotasi clean price dengan nominal kewajiban tanpa menambahkan bunga berjalan.</p>
  </details>
  <details>
  <summary><h3>B. Modul imunisasi analitik Redington dan Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun fungsi komputasi yang menyelesaikan bobot $(w_1, w_2)$ dan secara otomatis memverifikasi ketiga syarat nilai, durasi, dan konveksitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi komputasi yang menyelesaikan bobot $(w_1, w_2)$ dan secara otomatis memverifikasi ketiga syarat nilai, durasi, dan konveksitas. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Perhitungan $PV_L, D_L, C_L$. Pembentukan sistem linear $2 \times 2$ untuk dua obligasi kandidat. Pemeriksaan tanda $w_1, w_2 \ge 0$. Pemeriksaan syarat $C_A > C_L$. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan $\begin{pmatrix} P_1 & P_2 \\ P_1 D_1 & P_2 D_2 \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} PV_L \\ PV_L D_L \end{pmatrix}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan keluaran tabel uji surplus $S(\Delta r)$ otomatis pada $\Delta r \in \{-200, -100, -50, 0, +50, +100, +200\}$ bps. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kasus kewajiban tunggal 5 tahun dengan pasangan $(t_1=2, t_2=8)$, modul mengembalikan bobot $(0,50; 0,50)$, konveksitas aset lebih tinggi $+8,01$ th$^2$, serta status `LULUS IMUNISASI`. Latihan: Tambahkan pesan peringatan jika salah satu $x_i \lt 0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk lebih dari 2 obligasi, beralih ke solver optimasi terkendala (Bab 17C).</p>
  <h4>Keterkaitan</h4><p>Membuat seluruh contoh perhitungan Bab 2-6 dapat diverifikasi dalam sekejap.</p>
  <h4>Kesalahan umum</h4><p>Tidak melakukan uji balik $S(\Delta r)$ pasca-penyelesaian bobot.</p>
  </details>
  <details>
  <summary><h3>C. Modul optimasi LP/MILP pencocokan arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang pemanggilan solver linear programming terstandar untuk model biaya minimum bab 11-12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pemanggilan solver Linear Programming terstandar untuk model biaya minimum Bab 11-12. [S3]</p>
  <h4>Poin bahasan</h4><p>Konstruksi matriks kendala kesetaraan arus kas $\mathbf{A}_{eq} \mathbf{z} = \mathbf{L}$. Vektor biaya objektif $\mathbf{c}$ (harga ask + kas awal). Batas bawah $0$ (long-only). Ekstraksi solusi $\mathbf{x}^*$, $\mathbf{B}^*$, dan nilai dual $\boldsymbol{\lambda}^*$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor keputusan gabungan $\mathbf{z} = [x_1, \dots, x_N, B_0, B_1, \dots, B_T]^T$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun fungsi yang mencetak laporan status solver (`Optimal`, `Infeasible`, `Unbounded`), total biaya awal, saldo kas sisa per tahun, dan shadow price tiap periode. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jadwal 5 tahun dengan 5 obligasi, matriks $\mathbf{A}_{eq}$ berdimensi $5 \times 11$ dan langsung menghasilkan alokasi biaya minimum unik beserta vektor surplus kas $B_t$. Latihan: Tambahkan kendala batas maksimum bobot 30% per seri ke dalam matriks $\mathbf{A}_{ub}$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan memeriksa `status == Optimal` sebelum membaca nilai variabel keluaran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan formulasi teoretis Bab 11 langsung ke mesin komputasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan status kelayakan solver sehingga memakai angka sisa memori saat masalah infeasible.</p>
  </details>
  <details>
  <summary><h3>D. Modul pengujian stres multi-skenario dan plotting surplus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang suite uji otomatis yang membandingkan kinerja portofolio pada skenario paralel, steepening, flattening, dan twist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang suite uji otomatis yang membandingkan kinerja portofolio pada skenario paralel, steepening, flattening, dan twist. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisikan kamus skenario $\Delta r_s(t)$. Hitung revaluasi penuh $A_s - L_s$ (bukan hanya aproksimasi Taylor). Catat defisit terburuk dan rasio pendanaan terendah. Output tabel ringkasan siap presentasi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap skenario $s$: $FR_s = \frac{\sum A_t e^{-(r(t)+\Delta r_s(t))t}}{\sum L_t e^{-(r(t)+\Delta r_s(t))t}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan suite uji stres yang sama pada seluruh kandidat portofolio (Redington, KRD, Horizon, Dedication) guna perbandingan adil apel-ke-apel. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel akhir dengan mudah memperlihatkan bahwa Dedication menjaga $FR_s = 100\%$ di seluruh skenario sedangkan Redington tetap di atas 100% pada paralel namun bisa turun ke 98,8% pada twist ekstrem. Latihan: Tambahkan skenario butterfly positif $+30$ bps di tenor 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Skenario deterministik tidak menggantikan simulasi Monte Carlo probabilistik jika diperlukan distribusi penuh.</p>
  <h4>Keterkaitan</h4><p>Menjamin validasi menyeluruh sebelum rekomendasi portofolio disetujui.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji stres dengan rumus Taylor linear yang justru menyembunyikan risiko kelengkungan negatif.</p>
  </details>
  <details>
  <summary><h3>E. Reproduksibilitas dan jejak audit hasil alokasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan standar arsip keluaran optimasi termasuk versi data harga, asumsi $r_{\text{kas}}$, dan konfigurasi kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar arsip keluaran optimasi termasuk versi data harga, asumsi $r_{\text{kas}}$, dan konfigurasi kendala. [S2]</p>
  <h4>Poin bahasan</h4><p>Snapshot data input bertanggal. Log parameter solver dan toleransi numerik. Hash/ID versi konfigurasi. Laporan ringkas CSV/Markdown. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap eksekusi mencatat `(run_date, curve_id, r_cash, cost_total, max_deficit, solver_status)`. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan hasil sebelum dan sesudah penyesuaian kendala agar seluruh keputusan alokasi dapat diaudit di kemudian hari. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika komite risiko menanyakan mengapa obligasi X dipilih lebih besar bulan ini dibanding bulan lalu, log input menunjukkan perubahan harga ask dan pergeseran shadow price pada tahun ke-4. Latihan: Tulis daftar 5 bidang metadata wajib pada berkas keluaran optimasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata kelola TI skala perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 menuju studi kasus utuh Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menimpa berkas hasil optimasi sebelumnya tanpa mencatat perubahan asumsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 1: Imunisasi Portofolio Kewajiban Ganda (Redington vs. Fisher-Weil vs. KRD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadu tiga pendekatan imunisasi pada satu jadwal liabilitas multi-periode yang sama untuk memperlihatkan perbedaan hasil dan ketahanannya secara nyata.</p>
  <details>
  <summary><h3>A. Profil liabilitas kasus dan kondisi kurva spot awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan jadwal kewajiban tetap 4 pembayaran berbeda waktu pada kurva spot menanjak normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jadwal kewajiban tetap 4 pembayaran berbeda waktu pada kurva spot menanjak normal. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Liabilitas: Rp200 jt (th 2), Rp300 jt (th 4), Rp400 jt (th 6), Rp500 jt (th 9). Kurva spot menanjak (s1=4,0% hingga s10=6,5%). Daftar 4 obligasi pemerintah cair sebagai instrumen aset. Hitung nilai sekarang awal, durasi, dan konveksitas liabilitas. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>$PV_L = \sum_{t} L_t (1+s_t)^{-t}$. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua cara penilaian awal: memakai satu YTM rata-rata (untuk Redington) dan memakai kurva spot penuh (untuk Fisher-Weil & KRD). [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perbedaan antara YTM tunggal dan kurva spot menanjak langsung terlihat pada nilai sekarang liabilitas tahun ke-2 dan tahun ke-9. Latihan: Hitung durasi Macaulay dan Fisher-Weil dari keempat arus kas liabilitas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Data bersifat ilustratif terstruktur untuk latihan perbandingan metode.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan prasyarat Bab 3, Bab 6, dan Bab 9 dalam satu kasus.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan tiga strategi dengan modal awal yang berbeda tanpa menyamakannya.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian portofolio Redington dan uji kelemahan non-paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun alokasi dua obligasi memakai asumsi suku bunga datar, lalu mengujinya pada kurva spot nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun alokasi dua obligasi memakai asumsi suku bunga datar, lalu mengujinya pada kurva spot nyata. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Pilih obligasi pendek (2 th) dan panjang (10 th). Selesaikan bobot Redington. Verifikasi syarat $C_A > C_L$. Uji terhadap skenario paralel dan steepening. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung selisih $S_{\text{baru}} = A_{\text{baru}} - L_{\text{baru}}$ dalam rupiah dan persen. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kinerja Redington pada guncangan paralel $\pm 100$ bps terhadap guncangan twist ($\Delta s_2=-30, \Delta s_{10}=+30$ bps). [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio Redington berhasil menjaga surplus sedikit positif pada pergeseran paralel $\pm 100$ bps, tetapi mengalami defisit pada skenario flattening/steepening akibat lebar jarak tenor 2 dan 10 tahun. Latihan: Hitung nilai $M_A^2 - M_L^2$ dari solusi Redington tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan batas nyata metode klasik ketika dipakai pada kurva menanjak tajam.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur dasar untuk dibandingkan dengan Fisher-Weil dan KRD.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan metode Redington gagal total hanya karena defisit kecil saat diuji pada twist ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Penyelesaian portofolio Fisher-Weil berbasis kurva spot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelesaikan ulang alokasi dua obligasi dengan memakai faktor diskonto spesifik tenor $s_t$ dari buku 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ulang alokasi dua obligasi dengan memakai faktor diskonto spesifik tenor $s_t$ dari Buku 23. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penggunaan $d(t) = (1+s_t)^{-t}$. Penyesuaian bobot aset terhadap $D_{\text{FW}, L}$. Perbandingan selisih alokasi terhadap Redington. Evaluasi surplus pada pergeseran paralel kurva spot. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(\Delta s) = \sum (A_t - L_t)(1+s_t+\Delta s)^{-t}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan persentase perubahan surplus Fisher-Weil dan Redington tepat pada skenario pergeseran paralel $\Delta s = +100$ bps. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solusi Fisher-Weil menghilangkan bias nilai awal dan menjaga titik minimum surplus tepat jatuh di $\Delta s = 0$. Latihan: Tunjukkan mengapa galat sisa Fisher-Weil saat twist tetap muncul bila hanya memakai dua aset.</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan dua obligasi sehingga belum bisa menetralkan slope dan curvature sekaligus.</p>
  <h4>Keterkaitan</h4><p>Memperjelas nilai tambah peralihan ke kurva spot.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai kurva spot yang sama saat menghitung $C_{\text{FW}}$ sisi aset dan liabilitas.</p>
  </details>
  <details>
  <summary><h3>D. Penyelesaian portofolio KRD Matching 4-instrumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan keempat obligasi cair untuk menyamakan profil key-rate duration aset dan liabilitas di titik kunci 2, 4, 6, dan 9 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan keempat obligasi cair untuk menyamakan profil Key-Rate Duration aset dan liabilitas di titik kunci 2, 4, 6, dan 9 tahun. [S2]</p>
  <h4>Poin bahasan</h4><p>Matriks KR01 $4 \times 4$. Solusi vektor nominal aset. Verifikasi residual KR01 gap mendekati nol. Uji stres terhadap seluruh skenario non-paralel. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{K}_A \mathbf{x} = \mathbf{k}_L$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan skenario steepening, flattening, dan butterfly yang sama pada portofolio KRD untuk melihat penurunan drastis varians surplus. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat Redington dan Fisher-Weil mengalami defisit pada skenario twist ekstrem, portofolio KRD matching mempertahankan surplus mendekati nol di seluruh skenario non-paralel. Latihan: Identifikasi biaya tambahan atau kerumitan pengelolaan 4 instrumen vs. 2 instrumen.</p>
  <h4>Batas Cakupan</h4><p>Dalam praktik, perubahan kecil pada nilai pasar antar-waktu tetap memerlukan rebalancing berkala.</p>
  <h4>Keterkaitan</h4><p>Membuktikan keunggulan proteksi multi-faktor pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah instrumen kurang dari jumlah titik kunci lalu mengharapkan gap KRD nol mutlak.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan hasil dan pelajaran keputusan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan tabel akhir hasil uji ketiga strategi berdampingan beserta rekomendasi pemilihan berdasarkan konteks biaya dan risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tabel akhir hasil uji ketiga strategi berdampingan beserta rekomendasi pemilihan berdasarkan konteks biaya dan risiko. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Modal awal dibutuhkan. Surplus terburuk paralel. Surplus terburuk non-paralel. Rekomendasi operasional. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi = Pengurangan varians risiko per kenaikan kompleksitas/biaya transaksi. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskusikan apakah kenaikan kompleksitas dari 2 aset (Fisher-Weil) ke 4 aset (KRD) sepadan dengan profil risiko sponsor dana. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dana memiliki kewajiban tetap besar dan volatilitas kurva tinggi, KRD matching layak penuh; bila portofolio kecil dengan keterbatasan transaksi, Fisher-Weil dapat memadai. Latihan: Susun paragraf rekomendasi singkat 4 kalimat untuk komite investasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya pajak penghasilan dalam studi kasus perbandingan ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1 menuju Studi Kasus 2 (Cash-Flow Matching LP) di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menilai ketiga strategi hanya pada skenario paralel tempat ketiganya sama-sama terlihat baik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 2: Pencocokan Arus Kas Penuh dengan Linear Programming</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah pendanaan liabilitas tetap 5 tahun menggunakan optimasi Linear Programming dari awal hingga audit saldo kas akhir.</p>
  <details>
  <summary><h3>A. Definisi jadwal liabilitas tetap dan semesta obligasi tersedia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan lima kewajiban tahunan dan tujuh seri obligasi pemerintah non-callable beserta harga ask pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lima kewajiban tahunan dan tujuh seri obligasi pemerintah non-callable beserta harga ask pasar. [S3]</p>
  <h4>Poin bahasan</h4><p>Liabilitas: Rp100 jt (th 1), Rp150 jt (th 2), Rp200 jt (th 3), Rp150 jt (th 4), Rp300 jt (th 5). Tujuh seri obligasi kupon tetap 1-5 tahun. Harga ask realistis dan tarif kupon. Asumsi konservatif $r_{\text{kas}} = 2\%$. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Total nilai nominal kewajiban tak terdiskonto = Rp900 juta. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks arus kas $5 \times 7$ dan periksa apakah setiap periode memiliki minimal satu sumber arus kas masuk positif. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketersediaan beberapa seri berbeda kupon di tenor 3 dan 5 tahun memberi ruang bagi solver LP untuk memilih kombinasi berbiaya paling murah. Latihan: Hitung nilai sekarang liabilitas pada kurva spot acuan sebagai batas bawah teoritis biaya.</p>
  <h4>Batas Cakupan</h4><p>Seluruh obligasi diasumsikan bebas gagal bayar dan non-callable.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan seluruh input Studi Kasus 2 secara transparan.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan LP tanpa memeriksa ketersediaan obligasi yang jatuh tempo di tahun ke-5.</p>
  </details>
  <details>
  <summary><h3>B. Eksekusi solver LP dan analisis alokasi obligasi terpilih</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjalankan formulasi bab 11 untuk memperoleh jumlah lembar optimal tiap seri obligasi dan total dana awal minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan formulasi Bab 11 untuk memperoleh jumlah lembar optimal tiap seri obligasi dan total dana awal minimum. [S3]</p>
  <h4>Poin bahasan</h4><p>Daftar seri yang terpilih dan seri yang bernilai nol. Total biaya awal minimum (kas + obligasi). Premi biaya dibanding $PV_L$ pasar. Analisis sifat solusi basis LP. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi dasar layak (basic feasible solution) LP umumnya memilih paling banyak jumlah seri sama dengan jumlah kendala periode (5 seri). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa mengapa solver menolak beberapa seri obligasi berharga mahal dan lebih memilih kombinasi kupon yang tepat menutup jadwal kewajiban. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 7 seri kandidat, solusi LP memilih maksimal 5 seri aktif dengan biaya awal sedikit di atas nilai sekarang teoretis akibat kendala non-negatif dan perbedaan $r_{\text{kas}}$. Latihan: Jelaskan arti ekonomi selisih biaya awal terhadap $PV_L$ spot.</p>
  <h4>Batas Cakupan</h4><p>Jika kendala konsentrasi ditambahkan, jumlah seri aktif akan meningkat di atas 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori optimasi basis LP dengan hasil investasi konkret.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh 7 seri kandidat pasti mendapat porsi bobot positif.</p>
  </details>
  <details>
  <summary><h3>C. Audit tabel arus kas tahun demi tahun dan saldo kas sisa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memverifikasi secara manual bahwa kas masuk kupon + jatuh tempo pokok + sisa kas tahun sebelumnya tepat melunasi kewajiban setiap tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi secara manual bahwa kas masuk kupon + jatuh tempo pokok + sisa kas tahun sebelumnya tepat melunasi kewajiban setiap tahun. [S3]</p>
  <h4>Poin bahasan</h4><p>Tabel 6 kolom: Tahun, Kas Awal + Bunga, Kupon+Pokok Masuk, Total Tersedia, Kewajiban, Kas Akhir. Verifikasi $B_t \ge 0$ untuk seluruh $t=1..5$. Verifikasi saldo akhir $B_5 = 0$. Zero-deficit guarantee. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$B_t = B_{t-1}(1,02) + \text{Arus Kas Obligasi}_t - L_t \ge 0$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit independen di luar solver untuk memastikan tidak ada kesalahan indeks baris atau salah satuan. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saldo kas akhir tahun ke-5 yang tepat bernilai Rp0,00 membuktikan bahwa tidak ada dana awal yang terbuang percuma. Latihan: Apa yang terjadi pada saldo $B_1$ hingga $B_5$ apabila seluruh kupon tidak dapat diinvestasikan ($r_{\text{kas}}=0\%$)?</p>
  <h4>Batas Cakupan</h4><p>Audit mengasumsikan pembayaran kupon dan pokok tepat waktu tanpa gagal bayar.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti konkret ketiadaan risiko suku bunga pada dedication.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bunga $r_{\text{kas}}$ pada $B_{t-1}$ ketika memverifikasi saldo kas manual.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi nilai dual (shadow prices) dan uji sensitivitas $r_{\text{kas}}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi harga bayangan tiap tahun kewajiban dan menguji perubahan biaya awal saat $r_{\text{kas}}$ digeser dari 0% ke 4%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi harga bayangan tiap tahun kewajiban dan menguji perubahan biaya awal saat $r_{\text{kas}}$ digeser dari 0% ke 4%. [S3]</p>
  <h4>Poin bahasan</h4><p>Ekstraksi $\lambda_1$ hingga $\lambda_5$. Perbandingan $\lambda_t$ terhadap faktor diskonto $d(t)$ pasar. Sensitivitas $\text{Cost}^*(0\%, 2\%, 4\%)$. Pengidentifikasian titik bottleneck pendanaan. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi identitas primal-dual: $\text{Cost}^* = \sum_{t=1}^5 \lambda_t L_t$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ulang solver dengan $r_{\text{kas}}=0\%$ dan $r_{\text{kas}}=4\%$ untuk menyajikan pita biaya awal kepada manajemen. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan $r_{\text{kas}}$ dari 0% ke 4% menurunkan biaya awal secara bertahap seiring berkurangnya penalti kas yang mengendap di tahun awal. Latihan: Jelaskan makna bila $\lambda_3 > d(3)$ pasar secara nyata.</p>
  <h4>Batas Cakupan</h4><p>Analisis shadow price berlaku lokal sebelum perubahan $L_t$ menggeser seri obligasi terpilih.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan daya guna analisis sensitivitas LP bagi keputusan keuangan.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan shadow price per rupiah kewajiban dengan yield tahunan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan akhir dengan Horizon Matching dan pembulatan lot MILP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji dampak praktis pembulatan jumlah obligasi ke lot bulat (rp1 juta/lembar) dan membandingkannya dengan pendekatan horizon matching 3 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji dampak praktis pembulatan jumlah obligasi ke lot bulat (Rp1 juta/lembar) dan membandingkannya dengan pendekatan Horizon Matching 3 tahun. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Biaya tambahan akibat pembulatan MILP. Dampak kas sisa kecil. Perbandingan biaya terhadap Horizon Matching. Rekomendasi eksekusi perdagangan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>GAP MILP = $\text{Cost}_{\text{MILP}} - \text{Cost}_{\text{LP}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk eksekusi nyata di bursa, jalankan MILP atau pembulatan ke atas agar jaminan $B_t \ge 0$ tetap utuh. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembulatan ke kelipatan lot nominal umumnya hanya menambah kurang dari 0,1%-0,3% biaya awal untuk portofolio berskala ratusan juta hingga miliaran rupiah. Latihan: Hitung selisih biaya jika liabilitas tahun ke-4 dan ke-5 dialihkan ke zona imunisasi.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan lot tidak signifikan pada portofolio institusi di atas ratusan miliar.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 2 secara utuh dan operasional.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan variabel LP secara acak tanpa memeriksa ulang ketiadaan defisit kas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Rumpun 05 dan Jembatan ke Cabang 06 (Derivatif)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perjalanan Rumpun 05 (Buku 19-24) dan memetakan transisi pembaca menuju Cabang 06 (Pengantar Instrumen Derivatif).</p>
  <details>
  <summary><h3>A. Ringkasan terpadu evolusi strategi perlindungan neraca</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatukan hubungan hierarkis antara duration/convexity (buku 22), yield curve (buku 23), dan imunisasi/dedication (buku 24).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan hubungan hierarkis antara Duration/Convexity (Buku 22), Yield Curve (Buku 23), dan Imunisasi/Dedication (Buku 24). [S1] [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Buku 22: alat ukur sensitivitas ($D_{\text{Mac}}, D_{\text{mod}}, C_{\text{mod}}, KRD$). Buku 23: peta struktur jangka suku bunga ($d, s, f, c_{\text{par}}$). Buku 24: strategi proteksi liabilitas (Redington, Fisher-Weil, KRD, Dedication). Penerapan terpadu dalam ALM. [S1] [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai ketergantungan: `Kurva Spot/Forward (B23) -> Sensitivitas/Durasi (B22) -> Strategi Imunisasi/ALM (B24)`. [S1] [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang bagaimana ketiga buku tersebut saling mengisi tanpa tumpang tindih berlebihan dalam Rumpun 05. [S1] [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengeksekusi imunisasi Fisher-Weil pada Buku 24, Anda wajib memakai kurva spot hasil bootstrapping Buku 23 dan rumus sensitivitas Bab 13 Buku 22. Latihan: Petakan keterkaitan Buku 19 (NPV/IRR), Buku 20 (MWR/TWR), dan Buku 21 (CAPM) terhadap strategi portofolio akhir.</p>
  <h4>Batas Cakupan</h4><p>Menyelesaikan seluruh 6 buku pada Rumpun 05 (Blueprint Buku 19-24).</p>
  <h4>Keterkaitan</h4><p>Mengikat kohesi seluruh Rumpun 05 Cabang 07 Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari imunisasi secara terpisah tanpa memahami konstruksi kurva diskonto di baliknya.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa mutu sebelum menerapkan strategi imunisasi nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun delapan pemeriksaan wajib sebelum modal institusi dialokasikan ke dalam program imunisasi atau pencocokan arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun delapan pemeriksaan wajib sebelum modal institusi dialokasikan ke dalam program imunisasi atau pencocokan arus kas. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Validasi data dirty price dan day count. Konsistensi kurva diskonto aset dan liabilitas. Pengecekan non-negatif bobot $x_i \ge 0$. Uji stres paralel, non-paralel, dan likuiditas agunan. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 8 poin pra-eksekusi untuk komite risiko dan tim aktuaria. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh 8 poin lolos dengan bukti numerik terdokumentasi sebelum transaksi pertama dieksekusi. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemeriksaan likuiditas agunan memastikan portofolio overlay swap mampu menahan lonjakan suku bunga mendadak tanpa memicu penjualan paksa. Latihan: Tentukan dua poin checklist paling penting bagi strategi dedication murni vs. LDI dengan swap.</p>
  <h4>Batas Cakupan</h4><p>Standar audit internal dapat menambahkan persyaratan kepatuhan regulasi spesifik lokal.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat praktis siap pakai dari keseluruhan buku.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke eksekusi perdagangan tanpa uji stres non-paralel dan biaya transaksi.</p>
  </details>
  <details>
  <summary><h3>C. Daftar kesalahan konseptual tersering dalam imunisasi dan ALM</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengoreksi kesalahan klasik yang paling sering ditemukan pada ujian aktuaria maupun laporan risiko industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kesalahan klasik yang paling sering ditemukan pada ujian aktuaria maupun laporan risiko industri. [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Mengira cocok durasi saja sudah cukup (melupakan konveksitas). Mengira Redington kebal terhadap perubahan kemiringan kurva. Mengabaikan duration drift dan kebutuhan rebalancing. Memakai obligasi callable pada dedikasi murni. [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip koreksi: setiap klaim 'terimunisasi' wajib menyebut secara eksplisit terhadap jenis pergeseran kurva apa dan pada horizon waktu berapa. [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau laporan kebijakan investasi untuk mendeteksi klaim perlindungan berlebihan yang tidak didukung oleh uji skenario. [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyatakan portofolio 'bebas risiko suku bunga' hanya karena $D_A = D_L$ merupakan kesalahan serius jika $M_A^2$ sangat besar dan risiko twist tidak ditutup. Latihan: Tulis koreksi ilmiah satu kalimat untuk tiga klaim keliru di atas.</p>
  <h4>Batas Cakupan</h4><p>Merangkum kendali mutu lintas bab pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Mempertajam daya kritis pembaca terhadap klaim manajemen risiko.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan istilah 'immunized' dengan 'cash-flow matched'.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan model deterministik dan pengantar risiko stokastik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara ringkas kapan diperlukan perluasan ke simulasi stokastik suku bunga dan aset berisiko (economic scenario generator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara ringkas kapan diperlukan perluasan ke simulasi stokastik suku bunga dan aset berisiko (Economic Scenario Generator). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Risiko pergeseran kurva acak kontinu. Integrasi ekuitas, inflasi, dan properti dalam ALM. Pengantar Value-at-Risk (VaR) surplus. Simulasi Monte Carlo terpadu. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas gagal bayar pendanaan: $\mathbb{P}(S_T \lt 0)$ dievaluasi melalui ribuan lintasan simulasi stokastik. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami batas model imunisasi deterministik sebelum beralih ke pemodelan stokastik dan derivatif pada Cabang 06. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dana pensiun yang tetap mempertahankan 40% alokasi saham, imunisasi obligasi saja tidak dapat menghitung probabilitas defisit gabungan sehingga diperlukan ESG stokastik. Latihan: Bedakan tujuan stress testing deterministik vs. simulasi Monte Carlo.</p>
  <h4>Batas Cakupan</h4><p>Model stokastik mendalam dan kalkulus Ito berada di luar cakupan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Memberi pandangan cakrawala ke disiplin matematika aktuaria dan keuangan lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh ketidakpastian portofolio campuran saham-obligasi bisa diselesaikan hanya dengan rumus durasi.</p>
  </details>
  <details>
  <summary><h3>E. Transisi ke Cabang 06: Pengantar Instrumen Derivatif (Buku 25)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana kontrak forward, futures, swap, dan opsi menjadi alat lindung nilai alami lanjutan setelah imunisasi obligasi fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kontrak forward, futures, swap, dan opsi menjadi alat lindung nilai alami lanjutan setelah imunisasi obligasi fisik. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Peran swap/futures dalam overlay LDI. Kontrak forward dan futures (Buku 25). Prinsip lindung nilai dinamis (delta-gamma hedging). Persiapan menuju penetapan harga opsi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Payoff lindung nilai derivatif melengkapi keterbatasan ketersediaan tenor dan likuiditas obligasi fisik. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kembali konsep par swap rate (Buku 23 Bab 13) dan overlay swap (Buku 24 Bab 9D) sebagai jembatan langsung menuju Cabang 06. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang manajer LDI yang tidak dapat membeli obligasi 30 tahun fisik cukup beralih ke Interest Rate Swap 30 tahun atau Treasury Futures, yang teori dasarnya dikaji sistematis pada Blueprint Buku 25. Latihan: Sebutkan 2 alasan utama derivatif suku bunga melengkapi strategi imunisasi fisik.</p>
  <h4>Batas Cakupan</h4><p>Materi derivatif lengkap dimulai pada Cabang 06 (Blueprint Buku 25-29).</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Rumpun 05 secara tuntas dan membuka jalan ke Cabang 06.</p>
  <h4>Kesalahan umum</h4><p>Memakai derivatif untuk lindung nilai tanpa memahami konvensi harga dan margin dasarnya.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Primer dan Otoritatif</h2></summary>
<p>Seluruh teori, definisi, rumus, dan prosedur dalam blueprint ini merujuk pada sumber primer dan buku rujukan akademik berikut:</p>
<ul>
  <li><strong>[S1]</strong> Macaulay, F. R. (1938). <em>Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States since 1856</em>. National Bureau of Economic Research (NBER). URL: https://www.nber.org/books-and-chapters/some-theoretical-problems-suggested-movements-interest-rates-bond-yields-and-stock-prices-united</li>
  <li><strong>[S2]</strong> Tuckman, B., &amp; Serrat, A. (2022). <em>Fixed Income Securities: Tools for Today's Markets</em> (4th ed.). Wiley Finance. ISBN 978-1-119-83555-4 (Bab 2: Swap, Spot, and Forward Rates; Bab 4: DV01, Duration, and Convexity; Bab 5: Key-Rate Durations).</li>
  <li><strong>[S3]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6 (Bab 6: The Term Structure of Interest Rates; Bab 7: Interest Rate Sensitivity, hlm. 413-436).</li>
  <li><strong>[S4]</strong> Redington, F. M. (1952). Review of the Principles of Life-Office Valuations. <em>Journal of the Institute of Actuaries</em>, 78(3), 286-340. DOI: https://doi.org/10.1017/S0020268100052811</li>
</ul>
</details>
