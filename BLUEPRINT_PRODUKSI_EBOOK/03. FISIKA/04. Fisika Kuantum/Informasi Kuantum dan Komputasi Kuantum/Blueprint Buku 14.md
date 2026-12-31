<h1>Hardware Kuantum: Superkonduktor, Ion Terjebak, dan Foton</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas platform hardware komputer kuantum: kriteria DiVincenzo, Josephson junction dan transmon (Google/IBM), kontrol gelombang mikro dan kriogenik, perangkap ion (Ca+, Yb+), qubit fotonik (KLM/MBQC), quantum dot silikon, atom netral dan pusat NV berlian, benchmarking (QV/CLOPS/XEB), serta tantangan penskalaan. Koreksi kesalahan dibahas pada Buku 11 dan model noise rinci pada Buku 15.</p>

<details>
<summary><h2>Bab 1: Kriteria DiVincenzo dan Lanskap Hardware Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kriteria fisik komputasi dan komunikasi kuantum dengan kemampuan platform utama, tanpa menguraikan implementasi koreksi kesalahan Buku 11 atau model kanal noise rinci Buku 15.</p>
  <details>
  <summary><h3>A. Lima kriteria fisik DiVincenzo untuk komputer kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada lima syarat perangkat untuk komputasi: sistem penskalaan, inisialisasi, waktu koherensi, gerbang universal, dan pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyebutkan kelima kriteria dan mencocokkan tiap kriteria dengan fungsi fisik perangkat yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kriteria DiVincenzo untuk komputasi ialah sistem qubit yang dapat diskalakan dengan keadaan awal yang dapat ditetapkan, waktu koherensi jauh lebih panjang daripada waktu operasi, himpunan gerbang universal, serta pengukuran qubit yang spesifik. Kriteria tersebut adalah persyaratan desain, bukan klaim bahwa satu perangkat tertentu telah memenuhinya seluruhnya (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Qubit adalah sistem dua tingkat; inisialisasi menyiapkan keadaan awal, koherensi mempertahankan relasi fase, gerbang universal memungkinkan aproksimasi operasi uniter, dan pengukuran menghasilkan keluaran klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kelayakan waktu operasi didefinisikan R = T_coh/T_gate, dengan T_coh dan T_gate dalam sekon. Langkah 1: ubah kedua waktu ke sekon; Langkah 2: bagi T_coh dengan T_gate untuk memperoleh jumlah relatif waktu gerbang dalam satu waktu koherensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_coh = 100 µs = 1,00 × 10⁻⁴ s dan T_gate = 10 ns = 1,00 × 10⁻⁸ s, maka R = 10⁴. Latihan: untuk T_coh = 50 µs dan T_gate = 5 ns, hitung R (Jawaban: 10⁴).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada rumusan persyaratan perangkat dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan konsep pada 1A dan menjadi landasan daftar komunikasi pada 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu koherensi yang panjang saja cukup memenuhi kriteria, padahal inisialisasi, gerbang universal, pengukuran, dan skalabilitas juga disyaratkan.</p>
  </details>
  <details>
  <summary><h3>B. Dua kriteria tambahan komunikasi kuantum antar node</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada antarmuka antara qubit stasioner di node dan qubit terbang yang membawa informasi antarlokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan konversi keadaan stasioner-ke-terbang dari transmisi qubit terbang yang andal.</p>
  <h4>Poin bahasan</h4><p>Dua kriteria komunikasi tambahan ialah kemampuan mengubah keadaan qubit stasioner menjadi qubit terbang dan sebaliknya, serta kemampuan mengirim qubit terbang di antara lokasi yang ditentukan dengan fidelitas memadai. Keduanya melengkapi kriteria komputasi lokal karena komunikasi jaringan memerlukan antarmuka dan saluran antarnode (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Qubit stasioner adalah qubit yang disimpan dan diproses pada node; qubit terbang adalah pembawa keadaan kuantum yang berpindah antarlokasi, misalnya foton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keadaan murni, fidelitas didefinisikan F = |⟨ψ|φ⟩|², dengan 0 ≤ F ≤ 1. Langkah 1: hitung amplitudo tumpang tindih ⟨ψ|φ⟩; Langkah 2: ambil kuadrat nilai mutlak amplitudo itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |ψ⟩ = |0⟩ dan |φ⟩ = (|0⟩ + |1⟩)/√2, diperoleh ⟨ψ|φ⟩ = 1/√2 dan F = 1/2 = 0,5. Latihan: hitung F untuk |φ⟩ = (|0⟩ + i|1⟩)/√2 terhadap |0⟩ (Jawaban: 0,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi antarmuka dan transmisi secara konseptual, bukan desain perangkat optik terperinci, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B menerapkan kerangka 1A pada jaringan dan mendahului perbandingan platform pada 1C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konversi antara qubit stasioner dan terbang dengan transmisi antarnode, padahal keduanya merupakan kriteria yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan kandidat utama: superkonduktor, ion, foton, spin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan empat keluarga platform berdasarkan medium fisik qubit, ciri operasi, serta kendala integrasi yang relevan dengan kriteria DiVincenzo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan empat platform menurut pembawa qubit dan menyebutkan satu keunggulan serta satu tantangan khas tiap kelompok.</p>
  <h4>Poin bahasan</h4><p>Qubit superkonduktor dan spin diwujudkan pada derajat kebebasan dalam perangkat padat, ion terjebak memakai tingkat energi ion yang dikendalikan elektromagnetik, sedangkan foton membawa informasi melalui keadaan cahaya. Perbedaan pembawa dan mekanisme kendali menghasilkan pertukaran antara kendali lokal, konektivitas, penyimpanan koheren, dan kemudahan komunikasi, bukan pemenang tunggal pada semua aspek (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Platform adalah keluarga perangkat fisik untuk merealisasikan qubit; spin adalah momentum sudut intrinsik, ion terjebak adalah ion bermuatan yang dikurung medan, dan qubit fotonik mengodekan informasi pada derajat kebebasan cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perbandingan berbobot, skor ilustratif S = Σᵢ wᵢsᵢ, dengan bobot wᵢ tak berdimensi yang jumlahnya 1 dan skor aspek sᵢ pada skala 0 sampai 1. Langkah 1: tetapkan bobot dan skor berdasarkan tujuan yang sama; Langkah 2: kalikan setiap skor dengan bobotnya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh hipotetis, bobot kendali, koherensi, dan komunikasi masing-masing 0,4; 0,3; 0,3, sementara skor suatu platform 0,8; 0,6; 0,5, sehingga S = 0,4(0,8) + 0,3(0,6) + 0,3(0,5) = 0,65. Latihan: dengan skor aspek 0,7; 0,8; 0,4 dan bobot sama, hitung S (Jawaban: 0,6333… atau 0,63 jika dibulatkan dua desimal).</p>
  <h4>Batas Cakupan</h4><p>Skor pada contoh hanya ilustrasi metode pembobotan dan bukan hasil pengukuran platform; subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C mengoperasionalkan kriteria 1A dan menyiapkan metrik kuantitatif pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap foton sebagai media penyimpanan stasioner yang identik dengan ion atau qubit padat, padahal foton terutama berperan sebagai pembawa keadaan terbang.</p>
  </details>
  <details>
  <summary><h3>D. Parameter kinerja kunci: fidelity, waktu koherensi, waktu gerbang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan tiga besaran yang lazim dipakai untuk mengukur ketepatan operasi dan skala waktu perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fidelitas untuk keadaan murni dan rasio waktu koherensi terhadap waktu gerbang dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Fidelitas membandingkan keadaan keluaran dengan keadaan sasaran, sedangkan waktu koherensi dan waktu gerbang masing-masing mengukur skala pelestarian fase dan durasi operasi. Rasio T_coh/T_gate memberi ukuran jumlah relatif operasi yang muat dalam skala koherensi, tetapi tidak dengan sendirinya menyatakan fidelitas gerbang (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fidelitas tak berdimensi; T_coh adalah waktu koherensi dalam sekon; T_gate adalah durasi gerbang dalam sekon; untuk keadaan murni, F = |⟨ψ_target|ψ_out⟩|².</p>
  <h4>Rumus &amp; prosedur</h4><p>F = |⟨ψ_target|ψ_out⟩|² dan R = T_coh/T_gate. Langkah 1: hitung tumpang tindih untuk memperoleh F; Langkah 2: samakan satuan kedua waktu lalu bagi T_coh dengan T_gate untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ⟨ψ_target|ψ_out⟩ = 0,99, maka F = 0,99² = 0,9801; jika T_coh = 80 µs dan T_gate = 20 ns, maka R = (80 × 10⁻⁶)/(20 × 10⁻⁹) = 4000. Latihan: untuk amplitudo tumpang tindih 0,98, hitung F (Jawaban: 0,9604).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi metrik pada definisi dan perhitungan dasar, bukan rincian model kanal noise Buku 15 atau implementasi kode koreksi kesalahan Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D memberi dasar pengukuran bagi perbandingan platform 1C dan alasan trade-off pada 1E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rasio waktu koherensi terhadap waktu gerbang dengan fidelitas, padahal rasio waktu tidak mengukur langsung kesesuaian keadaan keluaran.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa belum ada satu platform unggul di semua metrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan trade-off antarmetrik dan ketergantungan penilaian platform pada kebutuhan komputasi atau komunikasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan kriteria berbobot untuk menunjukkan bahwa perubahan prioritas dapat mengubah peringkat platform.</p>
  <h4>Poin bahasan</h4><p>Platform berbeda dalam cara menjalankan kendali, menyimpan keadaan, menghubungkan qubit, dan membawa informasi, sehingga peningkatan satu sifat tidak otomatis meningkatkan sifat lain. Karena itu, perbandingan harus menyatakan metrik, kondisi pengukuran, dan tujuan aplikasi yang digunakan, bukan menyimpulkan keunggulan universal dari satu angka (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off adalah pertukaran antar sasaran kinerja; bobot wᵢ menyatakan kepentingan relatif metrik i dan skor agregat bergantung pada pilihan bobot tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor tertimbang S = Σᵢ wᵢsᵢ, dengan Σᵢwᵢ = 1. Langkah 1: pilih bobot sesuai aplikasi; Langkah 2: hitung jumlah hasil kali bobot dan skor untuk tiap platform.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan dua metrik dan skor hipotetis A = (0,9; 0,4) serta B = (0,6; 0,8), bobot (0,7; 0,3) memberi S_A = 0,75 dan S_B = 0,66, sedangkan bobot (0,3; 0,7) memberi S_A = 0,55 dan S_B = 0,74. Latihan: dengan bobot (0,5; 0,5), hitung kedua skor (Jawaban: S_A = 0,65 dan S_B = 0,70).</p>
  <h4>Batas Cakupan</h4><p>Angka contoh bersifat ilustratif dan tidak mewakili hasil eksperimen; subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menafsirkan metrik 1D dan mengantar batas cakupan antarbuku pada 1F.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan satu platform terbaik secara universal dari skor gabungan tanpa menyatakan bobot, metrik, dan aplikasi yang dinilai.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 14 terhadap Buku 11 (QEC) dan Buku 15 (noise)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial: Buku 14 membahas perangkat fisik, Buku 11 membahas koreksi kesalahan kuantum, dan Buku 15 membahas noise secara terperinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengarahkan pertanyaan tentang perangkat, koreksi kesalahan, dan kanal noise ke buku yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Buku 14 membahas cara platform fisik menyediakan qubit, operasi, pengukuran, dan antarmuka komunikasi, sedangkan Buku 11 menangani prinsip serta implementasi koreksi kesalahan kuantum. Buku 15 menjadi rujukan untuk model kanal noise dan analisis rinci pengaruhnya, sehingga penyebutan noise di sini hanya berfungsi sebagai konteks kinerja perangkat (Nielsen &amp; Chuang, 2010, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>QEC adalah koreksi kesalahan kuantum; kanal noise adalah pemetaan yang menggambarkan perubahan keadaan akibat gangguan; cakupan editorial adalah pembagian materi antarbuku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks rujukan topik dapat ditulis B(t) ∈ {14, 11, 15}, dengan t sebagai topik dan angka sebagai nomor buku. Langkah 1: tentukan apakah pertanyaan berfokus pada perangkat, QEC, atau kanal noise; Langkah 2: tetapkan B(t) masing-masing 14, 11, atau 15.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga pertanyaan, yaitu cara ion dikurung, cara kode permukaan mengoreksi kesalahan, dan bentuk kanal depolarisasi, pemetaan cakupannya berturut-turut ialah B = (14, 11, 15). Latihan: tentukan buku untuk pembahasan fidelitas gerbang pada perangkat superkonduktor (Jawaban: Buku 14).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memetakan batas topik dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 1F menutup rangkaian 1A sampai 1E dengan menetapkan batas rujukan untuk seluruh bab.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pembahasan rinci kode koreksi kesalahan atau kanal noise sebagai materi inti Buku 14, bukan sebagai cakupan Buku 11 atau Buku 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fisika Josephson Junction dan Osilator Tak Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada hubungan arus, fase, tegangan, energi, dan kuantisasi rangkaian superkonduktor, tanpa menguraikan fabrikasi perangkat atau dinamika noise.</p>
  <details>
  <summary><h3>A. Efek Josephson arus-fasa dan tegangan-fasa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan relasi konstitutif junction Josephson ideal antara arus super, beda fase, dan tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung arus junction dari fase serta tegangan dari laju perubahan fase dengan satuan SI yang benar.</p>
  <h4>Poin bahasan</h4><p>Arus Josephson DC memenuhi I=I_c sin φ, dengan I_c arus kritis dan φ beda fase tak berdimensi. Relasi Josephson AC adalah V=(ℏ/2e)dφ/dt, sehingga tegangan konstan menghasilkan perubahan fase linear terhadap waktu (Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>I adalah arus dalam ampere (A), I_c arus kritis dalam A, V tegangan dalam volt (V), φ beda fase dalam radian, t waktu dalam sekon (s), e muatan elementer dalam coulomb (C), dan ℏ konstanta Planck tereduksi dalam joule-sekon (J·s).</p>
  <h4>Rumus &amp; prosedur</h4><p>I=I_c sin φ; V=(ℏ/2e)dφ/dt. Langkah 1: substitusikan φ ke persamaan arus. Langkah 2: untuk tegangan konstan, hitung dφ/dt=2eV/ℏ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I_c=100 μA dan φ=π/6, I=100 μA×sin(π/6)=50 μA; untuk V=1 μV, dφ/dt=2eV/ℏ≈3,0385×10⁹ rad/s. Latihan: tentukan I saat φ=π/2 untuk I_c=80 μA (Jawaban: 80 μA).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas dinamika junction berperedam, rangkaian bias rinci, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 2A membuka urutan bahasan dan menjadi dasar relasi energi pada 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan I=I_cφ untuk semua fase adalah keliru karena relasi arus Josephson bersifat sinusoidal, bukan linear.</p>
  </details>
  <details>
  <summary><h3>B. Induktansi non-linear L_J dan energi Josephson E_J</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan induktansi diferensial junction dari kurva arus-fase dan menghubungkannya dengan skala energi Josephson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung L_J pada fase tertentu dan E_J dari arus kritis serta mengenali ketergantungan L_J pada fase.</p>
  <h4>Poin bahasan</h4><p>Induktansi diferensial junction ideal adalah L_J=(ℏ/2e)/(I_c cos φ), yang bergantung pada titik kerja fase dan meningkat saat |cos φ| mengecil. Energi Josephson adalah E_J=ℏI_c/(2e), dan potensial fasenya U(φ)=−E_J cos φ (Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>L_J adalah induktansi diferensial dalam henry (H), E_J energi Josephson dalam joule (J), I_c arus kritis dalam A, φ fase dalam radian, dan Φ₀=h/(2e) kuantum fluks dalam weber (Wb).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_J=Φ₀/(2πI_c cos φ); E_J=ℏI_c/(2e). Langkah 1: tentukan cos φ dan hitung L_J pada fase kerja. Langkah 2: masukkan I_c ke rumus E_J dan ubah joule ke frekuensi dengan membagi h bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk I_c=100 nA dan φ=0, Φ₀≈2,067833848×10⁻¹⁵ Wb memberi L_J≈3,291×10⁻⁹ H=3,291 nH, sedangkan E_J≈3,291×10⁻²³ J. Latihan: tentukan L_J pada arus kritis sama dan φ=π/3 (Jawaban: ≈6,582 nH).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada junction ideal dan induktansi diferensial, bukan model material, fabrikasi, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 2B memakai relasi fase dari 2A dan menyiapkan perbandingan energi rangkaian pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap L_J konstan terhadap fase mengabaikan faktor cos φ dan tidak berlaku di luar pendekatan fase kecil sekitar φ=0.</p>
  </details>
  <details>
  <summary><h3>C. Energi kapasitif E_C dan perbandingan osilator LC linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan energi kapasitor dan junction dengan spektrum osilator LC harmonik sebagai acuan sebelum membahas anharmonisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung E_C dari kapasitansi dan membedakan jarak tingkat energi osilator LC linear dari rangkaian Josephson.</p>
  <h4>Poin bahasan</h4><p>Energi pengisian satu pasangan Cooper pada kapasitor adalah E_C=e²/(2C), sedangkan Hamiltonian osilator LC linear adalah H=Q²/(2C)+Φ²/(2L). Spektrum LC ideal berjarak sama, E_n=ℏω(n+1/2), dengan ω=1/√(LC), berbeda dari spektrum rangkaian Josephson non-linear (Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E_C adalah energi pengisian dalam J, C kapasitansi dalam farad (F), Q muatan dalam C, Φ fluks rangkaian dalam Wb, L induktansi dalam H, ω frekuensi sudut dalam rad/s, dan n bilangan kuantum tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_C=e²/(2C); ω=1/√(LC); E_n=ℏω(n+1/2). Langkah 1: hitung E_C dari e dan C. Langkah 2: hitung ω dari L dan C, lalu gunakan E_n untuk memperoleh tingkat energi LC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C=100 fF, E_C=(1,602176634×10⁻¹⁹ C)²/(2×10⁻¹³ F)≈1,2835×10⁻²⁵ J, atau E_C/h≈193,7 MHz. Latihan: hitung E_C/h untuk C=200 fF (Jawaban: ≈96,85 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kapasitor dan osilator LC ideal sebagai pembanding, bukan rancangan rangkaian lengkap, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 2C menggunakan E_J dari 2B dan menyediakan pembanding linear untuk anharmonisasi pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan E_C=e²/(2C) dengan energi elektrostatik Q²/(2C) untuk muatan sembarang mengabaikan bahwa E_C merujuk pada pengisian satu pasangan Cooper.</p>
  </details>
  <details>
  <summary><h3>D. Anharmonisasitas tingkat energi |0⟩ , |1⟩ , |2⟩ </h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pergeseran tingkat energi terendah akibat potensial kosinus junction dan dampaknya pada pemisahan transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan frekuensi transisi 0→1 dan anharmonisasitas transmon dari E_J dan E_C.</p>
  <h4>Poin bahasan</h4><p>Untuk transmon pada batas E_J/E_C besar, frekuensi transisi terendah mendekati (√(8E_JE_C)−E_C)/ℏ, sedangkan anharmonisasitas frekuensi α mendekati −E_C/ℏ. Karena itu transisi |1⟩ →|2⟩ memiliki frekuensi lebih rendah daripada |0⟩ →|1⟩ , sehingga osilator tidak lagi memiliki jarak tingkat seragam (Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>|0⟩ , |1⟩ , dan |2⟩ adalah keadaan energi terendah; E_J dan E_C adalah energi dalam J; f₀₁=(E₁−E₀)/h dan f₁₂=(E₂−E₁)/h adalah frekuensi dalam Hz; α=f₁₂−f₀₁ adalah anharmonisasitas dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₀₁≈(√(8E_JE_C)−E_C)/h; α≈−E_C/h; f₁₂≈f₀₁+α. Langkah 1: gunakan E_J/h dan E_C/h dalam Hz pada bentuk frekuensi. Langkah 2: hitung f₀₁, lalu tambahkan α untuk memperoleh f₁₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_J/h=20 GHz dan E_C/h=0,25 GHz, f₀₁≈√(8×20×0,25)−0,25=√40−0,25≈6,0746 GHz dan α≈−0,2500 GHz, sehingga f₁₂≈5,8246 GHz. Latihan: untuk E_C/h=0,30 GHz, tentukan α (Jawaban: ≈−0,30 GHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pendekatan pada spektrum transmon dengan E_J/E_C besar dan tiga tingkat terendah, bukan kendali pulsa, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 2D memakai E_J dari 2B dan E_C dari 2C, lalu mengantar kuantisasi rangkaian pada 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil α=+E_C/h membalik tanda anharmonisasitas transmon dan keliru memprediksi tingkat |1⟩ →|2⟩ lebih tinggi daripada |0⟩ →|1⟩ .</p>
  </details>
  <details>
  <summary><h3>E. Kuantisasi fluks dan muatan pada rangkaian superkonduktor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pasangan variabel kanonik fase dan jumlah pasangan Cooper serta kuantisasi fluks pada loop superkonduktor ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan Hamiltonian rangkaian satu junction dalam variabel fase dan muatan serta menghitung fluks untuk bilangan kuantum yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Fase φ dan jumlah pasangan Cooper n merupakan variabel kanonik dengan [φ,n]=i, dan Hamiltonian satu junction berkapasitansi C adalah H=4E_C(n−n_g)²−E_J cos φ. Pada loop superkonduktor ideal tanpa fluks terperangkap selain yang dinyatakan, kuantisasi fluks memberi Φ=mΦ₀ dengan bilangan bulat m dan Φ₀=h/(2e) (Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>φ adalah fase tak berdimensi, n jumlah pasangan Cooper dalam satuan pasangan, n_g muatan offset dalam satuan muatan pasangan, [φ,n] komutator, H energi dalam J, m bilangan bulat, dan Φ₀ kuantum fluks dalam Wb.</p>
  <h4>Rumus &amp; prosedur</h4><p>[φ,n]=i; H=4E_C(n−n_g)²−E_J cos φ; Φ=mΦ₀. Langkah 1: tetapkan n, n_g, φ, E_C, dan E_J untuk mengevaluasi H. Langkah 2: kalikan bilangan bulat m dengan Φ₀ untuk memperoleh fluks loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=3, Φ=3×2,067833848×10⁻¹⁵ Wb=6,203501544×10⁻¹⁵ Wb. Latihan: hitung fluks untuk m=2 (Jawaban: 4,135667696×10⁻¹⁵ Wb).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kuantisasi ideal variabel rangkaian dan fluks loop, bukan geometri loop rinci, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 2E merangkum parameter energi dari 2B dan 2C serta variabel yang mendasari tingkat energi pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kuantisasi fluks Φ=mΦ₀ sebagai aturan universal untuk semua fluks eksternal mengabaikan bahwa relasi itu memerlukan asumsi loop ideal dan kondisi batas yang sesuai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Qubit Transmon (Google dan IBM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada prinsip fisika, parameter rangkaian, kopling, dan skala perangkat planar transmon, tanpa mengulas kendali eksperimen terperinci.</p>
  <details>
  <summary><h3>A. Rasio E_J/E_C besar untuk menekan derau muatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana rasio energi Josephson terhadap energi pengisian yang besar mengurangi kepekaan frekuensi transmon terhadap offset muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio E_J/E_C dan menjelaskan kaitannya dengan berkurangnya dispersi muatan, sekaligus mengenali biaya berupa penurunan anharmonisitas.</p>
  <h4>Poin bahasan</h4><p>Hamiltonian transmon memuat energi pengisian dan energi Josephson, sedangkan rezim transmon dicirikan oleh E_J/E_C jauh lebih besar dari satu sehingga energi tingkatnya kurang peka terhadap muatan offset. Peningkatan rasio ini tidak menghapus derau muatan dan membuat tingkat transmon lebih mendekati osilator harmonik, sehingga anharmonisitasnya mengecil (Koch et al., 2007; Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E_J adalah energi Josephson dalam joule, E_C=e²/(2CΣ) adalah energi pengisian dalam joule, e=1,602176634×10⁻¹⁹ C, dan CΣ adalah kapasitansi total dalam farad; rasio E_J/E_C tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>H=4E_C(n−n_g)²−E_J cos φ dan r=E_J/E_C. Langkah 1: ubah E_J dan E_C ke satuan yang sama. Langkah 2: hitung r dengan membagi E_J oleh E_C.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_J/h=16 GHz dan E_C/h=0,2 GHz, maka r=16/0,2=80. Jawaban: rasio 80 menempatkan perangkat pada rezim transmon; latihan: jika E_J/h=12 GHz dan E_C/h=0,2 GHz, tentukan r (Jawaban: 60).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sensitivitas terhadap muatan dan kompromi anharmonisitas, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar parameter energi bagi subbab B yang menghitung frekuensi transisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyatakan bahwa E_J/E_C besar menghilangkan seluruh derau muatan, padahal yang ditekan terutama sensitivitas spektrumnya.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi transisi qubit khas 4-6 GHz</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pendekatan frekuensi transisi dasar transmon dan rentang operasi beberapa gigahertz yang umum dijumpai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi transisi pendekatan dari E_J/h dan E_C/h serta menyatakan keterbatasan pendekatan tersebut.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan transmon dengan E_J/E_C besar, frekuensi transisi 0 ke 1 diperkirakan dari jarak energi osilator plasma setelah dikurangi koreksi anharmonisitas. Nilai perangkat nyata bergantung pada parameter desain dan penyetelan, sehingga 4-6 GHz merupakan rentang khas, bukan batas universal (Koch et al., 2007; Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>f₀₁ adalah frekuensi transisi dari keadaan dasar ke keadaan tereksitasi pertama dalam hertz; E_J/h dan E_C/h dapat dinyatakan dalam gigahertz; h=6,62607015×10⁻³⁴ J s.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₀₁≈(√(8E_JE_C)−E_C)/h. Langkah 1: nyatakan E_J/h dan E_C/h dalam satuan GHz, lalu hitung √[8(E_J/h)(E_C/h)]. Langkah 2: kurangi hasilnya dengan E_C/h untuk memperoleh f₀₁ dalam GHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_J/h=16 GHz dan E_C/h=0,2 GHz, f₀₁≈√(8×16×0,2)−0,2=√25,6−0,2=4,8596442568 GHz. Jawaban: sekitar 4,860 GHz; latihan: hitung pendekatan f₀₁ untuk E_J/h=12 GHz dan E_C/h=0,2 GHz (Jawaban: √19,2−0,2≈4,182576 GHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan pendekatan spektrum transmon, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan parameter energi dari subbab A dan menyiapkan pembahasan kopling pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menganggap frekuensi transisi sama persis dengan √(8E_JE_C)/h tanpa mengurangkan koreksi E_C/h.</p>
  </details>
  <details>
  <summary><h3>C. Keterhubungan kapasitif antar transmon dan resonator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bahwa kapasitor kopling menghubungkan mode transmon dengan transmon lain atau dengan resonator untuk pertukaran eksitasi dan pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan pendekatan dispersif dua tingkat untuk menghitung skala pergeseran frekuensi akibat kopling, serta memeriksa syarat detuningnya.</p>
  <h4>Poin bahasan</h4><p>Kopling kapasitif menghasilkan interaksi antara mode rangkaian, dengan kekuatan yang ditentukan oleh geometri kapasitansi dan parameter mode. Dalam batas dispersif dua tingkat, ketika |Δ| jauh lebih besar daripada g, pergeseran skala frekuensi dapat diperkirakan dengan g²/Δ (Koch et al., 2007; Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah laju kopling sudut dalam rad s⁻¹, Δ=ω_q−ω_r adalah detuning sudut dalam rad s⁻¹, dan χ adalah pergeseran frekuensi sudut; rasio g/2π, Δ/2π, dan χ/2π lazim dilaporkan dalam hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>χ≈g²/Δ. Langkah 1: hitung Δ dari frekuensi transmon dan resonator dengan satuan yang sama. Langkah 2: hitung g²/Δ dan, bila memakai frekuensi biasa, gunakan χ/2π≈(g/2π)²/(Δ/2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika g/2π=100 MHz dan Δ/2π=1.000 MHz, maka χ/2π≈(100 MHz)²/(1.000 MHz)=10 MHz; syarat dispersif terpenuhi secara perkiraan karena |Δ|/g=10. Jawaban: pergeseran skala sekitar 10 MHz; latihan: untuk g/2π=80 MHz dan Δ/2π=800 MHz, hitung χ/2π (Jawaban: 8 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada kopling kapasitif dan pendekatan dispersif sederhana, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab C menerapkan frekuensi yang dibahas di subbab B dan menjadi dasar perbandingan rancangan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menerapkan pendekatan χ≈g²/Δ ketika detuning tidak jauh lebih besar daripada kekuatan kopling.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan transmon frekuensi tetap vs tunable (flux)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan frekuensi tetap dengan frekuensi transmon yang dapat diubah menggunakan fluks magnetik pada sambungan Josephson berbentuk SQUID.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan manfaat dan kompromi kedua rancangan serta menghitung perubahan E_J efektif SQUID simetris pada fluks tertentu.</p>
  <h4>Poin bahasan</h4><p>Transmon frekuensi tetap memakai parameter sambungan yang dirancang untuk menghasilkan frekuensi tertentu, sedangkan transmon tunable memakai SQUID agar E_J efektif berubah terhadap fluks magnetik. Penalaan memberi fleksibilitas frekuensi, tetapi dapat menambah kerentanan terhadap fluktuasi fluks ketika perangkat beroperasi di titik yang peka terhadap fluks (Koch et al., 2007; Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ adalah fluks magnetik dalam weber, Φ₀=h/(2e) adalah kuantum fluks dalam weber, dan E_J,max adalah energi Josephson maksimum SQUID simetris dalam joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_J(Φ)=E_J,max|cos(πΦ/Φ₀)| untuk SQUID simetris dengan induktansi diri yang diabaikan. Langkah 1: bagi Φ dengan Φ₀. Langkah 2: hitung nilai mutlak kosinus π kali rasio itu dan kalikan dengan E_J,max.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Φ=Φ₀/3, E_J(Φ)/E_J,max=|cos(π/3)|=0,5. Jawaban: energi Josephson efektif setengah nilai maksimumnya; latihan: tentukan rasio pada Φ=Φ₀/4 (Jawaban: |cos(π/4)|=√2/2≈0,7071).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip penalaan fluks dan kompromi desain, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggunakan prinsip kopling subbab C dan mengantar pembahasan skala arsitektur pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menggunakan bentuk kosinus SQUID simetris tanpa menyebut asumsi induktansi diri yang diabaikan.</p>
  </details>
  <details>
  <summary><h3>E. Pencapaian arsitektur planar skala puluhan hingga ratusan qubit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini meninjau tonggak skala perangkat planar berbasis transmon dan membedakan jumlah qubit terpasang dari kinerja perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan contoh perangkat Google dan IBM berdasarkan jumlah qubit serta menjelaskan mengapa jumlah qubit saja tidak cukup untuk menilai mutu sistem.</p>
  <h4>Poin bahasan</h4><p>Arsitektur planar menempatkan transmon, resonator, dan jalur kopling pada chip, sehingga memungkinkan integrasi puluhan hingga ratusan qubit. Contoh tonggak yang dilaporkan adalah Google Sycamore dengan 53 qubit pada 2019 dan IBM Eagle dengan 127 qubit pada 2021; jumlah qubit tidak dengan sendirinya menyatakan fidelitas atau kegunaan komputasi (Koch et al., 2007; Krantz et al., 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah qubit fisik pada perangkat, berupa bilangan cacah tanpa satuan; skala puluhan berarti N berorde 10¹ dan skala ratusan berarti N berorde 10².</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔN=N₂−N₁ dan faktor skala=N₂/N₁. Langkah 1: kurangi jumlah qubit perangkat awal dari perangkat berikutnya. Langkah 2: bagi jumlah perangkat berikutnya dengan jumlah perangkat awal untuk memperoleh faktor skala.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Sycamore 53 qubit ke Eagle 127 qubit, ΔN=127−53=74 dan faktor skala=127/53≈2,396226. Jawaban: pertambahan 74 qubit atau sekitar 2,396 kali; latihan: hitung selisih terhadap perangkat 100 qubit (Jawaban: 27 qubit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi cakupan pada skala dan contoh arsitektur planar, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab E merangkum konsekuensi pilihan kopling dan penalaan yang dibahas pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyimpulkan bahwa perangkat dengan jumlah qubit lebih besar otomatis memiliki fidelitas atau kemampuan komputasi lebih baik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gerbang Gelombang Mikro dan Kontrol Superkonduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengendalikan qubit superkonduktor dengan pulsa gelombang mikro dan fluks, dari rotasi satu qubit hingga gerbang dua qubit, tanpa membahas desain fabrikasi perangkat.</p>
  <details>
  <summary><h3>A. Pulsa gelombang mikro Rabi untuk rotasi satu qubit (Rx, Ry)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan amplitudo dan durasi penggerak resonan dengan sudut rotasi Bloch di sekitar sumbu x atau y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung durasi pulsa untuk rotasi π/2 dan π dari frekuensi Rabi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Penggerak resonan dengan fase yang sesuai menghasilkan rotasi Rx atau Ry, sedangkan luas pulsa menentukan sudut rotasinya. Untuk penggerak konstan, sudut rotasi adalah Ωt, dengan Ω frekuensi sudut Rabi dalam rad/s dan t waktu dalam s. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Ω adalah frekuensi sudut Rabi dalam rad/s, fR = Ω/(2π) adalah frekuensi Rabi dalam Hz, t adalah durasi pulsa dalam s, dan θ adalah sudut rotasi dalam rad; Rx(θ) dan Ry(θ) adalah rotasi terhadap sumbu x dan y pada bola Bloch.</p>
  <h4>Rumus &amp; prosedur</h4><p>θ = Ωt = 2πfR t. Langkah 1: tentukan θ dan fR, lalu ubah fR ke Hz. Langkah 2: hitung t = θ/(2πfR), dengan θ dalam rad dan hasil t dalam s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fR = 20 MHz dan rotasi π/2, t = (π/2)/(2π × 20 × 10^6 Hz) = 12,5 ns. Jawaban: durasi pulsa π/2 adalah 12,5 ns. Latihan: berapa durasi pulsa π pada fR = 20 MHz? (Jawaban: 25 ns.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada model rotasi resonan ideal dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep rotasi qubit dari Bab 3 dan menyiapkan pembahasan kompensasi pulsa pada subbab 4B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan fR dalam Hz ke rumus θ = Ωt tanpa mengalikan frekuensi tersebut dengan 2π.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk pulsa DRAG untuk menekan kebocoran ke tingkat |2⟩ </h3></summary>
  <p><strong>Catatan:</strong> Fokus pada komponen kuadratur turunan yang mengompensasi eksitasi tak diinginkan dari tingkat komputasi ke tingkat |2⟩ pada qubit transmon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan skala koefisien DRAG dan tanda komponen kuadratur untuk konvensi pulsa yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Qubit transmon bersifat anharmonik secara terbatas, sehingga pulsa resonan yang terlalu lebar spektrumnya dapat mengeksitasi tingkat |2⟩ . Dalam satu konvensi tanda, komponen kuadratur DRAG sebanding dengan turunan waktu amplop utama dan koefisiennya memiliki dimensi waktu. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>I(t) adalah amplop pulsa utama dalam satuan amplitudo penggerak, Q(t) adalah komponen kuadratur dalam satuan yang sama, β adalah koefisien DRAG dalam s, dan Δ = ω12 − ω01 adalah anharmonisasi sudut dalam rad/s; tanda β bergantung pada konvensi fase penggerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q(t) = −β dI(t)/dt, dengan skala β ≈ 1/|Δ| untuk konvensi kompensasi sederhana. Langkah 1: hitung Δ dalam rad/s dari frekuensi transisi. Langkah 2: tetapkan skala β dan hitung Q(t) dari turunan amplop I(t), dengan tanda disesuaikan terhadap konvensi fase.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |Δ|/(2π) = 200 MHz, maka |Δ| = 2π × 200 × 10^6 rad/s dan skala |β| ≈ 1/|Δ| = 0,795774715 ns, atau 0,796 ns pada tiga angka penting. Untuk I(t) = A exp(−t²/(2σ²)), pada t = σ berlaku dI/dt = −I(σ)/σ, sehingga Q(σ) = βI(σ)/σ untuk β positif dalam konvensi rumus. Latihan: berapa skala |β| jika |Δ|/(2π) = 100 MHz? (Jawaban: 1,591549431 ns, atau 1,59 ns pada tiga angka penting.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada bentuk pulsa DRAG ideal dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyempurnakan pulsa rotasi pada subbab 4A dan menjadi dasar pulsa satu qubit sebelum gerbang dua qubit pada subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyatakan β tak berdimensi, padahal dari Q(t) = −β dI/dt satuannya adalah sekon.</p>
  </details>
  <details>
  <summary><h3>C. Gerbang dua qubit CZ berbasis flux tuning (arsitektur Google)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada akumulasi fase bersyarat saat frekuensi transmon yang dapat diatur fluks didekatkan ke kondisi interaksi untuk merealisasikan CZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah interaksi bersyarat selama suatu durasi menghasilkan fase CZ sebesar π.</p>
  <h4>Poin bahasan</h4><p>Pengaturan fluks mengubah frekuensi transmon dan dapat membawa sistem ke kondisi interaksi yang menghasilkan fase bersyarat antara keadaan dua qubit. Gerbang CZ setara dengan operasi diagonal yang memberi fase −1 pada |11⟩ relatif terhadap tiga keadaan komputasi lainnya. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Φ adalah fase bersyarat dalam rad, t adalah durasi interaksi dalam s, Δfcond adalah frekuensi bersyarat dalam Hz, dan CZ = diag(1, 1, 1, −1) pada basis komputasi {|00⟩, |01⟩, |10⟩, |11⟩}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Φ = 2π ∫₀ᵗ Δfcond(τ)dτ; CZ ideal tercapai ketika Φ = π modulo 2π. Langkah 1: tentukan Δfcond selama lintasan fluks. Langkah 2: integralkan frekuensi bersyarat terhadap waktu dan periksa apakah hasil fasenya sama dengan π modulo 2π.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δfcond konstan 25 MHz selama 20 ns, Φ = 2π × 25 × 10^6 Hz × 20 × 10^−9 s = 2π × 0,5 = π rad. Jawaban: interaksi ideal itu menghasilkan fase bersyarat CZ sebesar π. Latihan: berapa durasi untuk memperoleh Φ = π pada Δfcond = 10 MHz? (Jawaban: 50 ns.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada mekanisme fase bersyarat berbasis pengaturan fluks dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini beralih dari rotasi satu qubit pada subbab 4B ke gerbang dua qubit dan dapat dibandingkan dengan pendekatan CR pada subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap Φ = π sebagai fase global, padahal fase tersebut harus bersifat bersyarat pada keadaan |11⟩ relatif terhadap keadaan komputasi lain.</p>
  </details>
  <details>
  <summary><h3>D. Gerbang Cross-Resonance (CR) untuk CNOT (arsitektur IBM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggerak satu transmon pada frekuensi transmon tetangganya untuk menghasilkan interaksi bersyarat yang menjadi dasar CNOT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung durasi interaksi CR ideal yang menghasilkan rotasi bersyarat π dari frekuensi efektif ZX.</p>
  <h4>Poin bahasan</h4><p>Pada CR, penggerak yang diterapkan pada qubit kontrol bekerja mendekati frekuensi qubit target dan menghasilkan interaksi efektif yang memuat komponen ZX. Rotasi bersyarat tersebut dapat dipadukan dengan rotasi lokal untuk membentuk CNOT. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>ZX berarti operator Pauli Z pada qubit kontrol dan X pada qubit target; fZX adalah frekuensi efektif rotasi bersyarat dalam Hz, ΩZX = 2πfZX dalam rad/s, dan t adalah durasi pulsa dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>H_eff = ℏΩZX(Z⊗X)/2 dan θZX = ΩZX t; rotasi bersyarat π memerlukan t = π/ΩZX = 1/(2fZX). Langkah 1: tentukan fZX efektif dalam Hz. Langkah 2: hitung t = 1/(2fZX), lalu tambahkan rotasi lokal jika yang diminta adalah urutan gerbang CNOT lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fZX = 5 MHz, durasi rotasi bersyarat π adalah t = 1/(2 × 5 × 10^6 Hz) = 100 ns. Jawaban: interaksi ideal memerlukan 100 ns, belum termasuk pulsa rotasi lokal. Latihan: berapa durasinya pada fZX = 2,5 MHz? (Jawaban: 200 ns.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada model interaksi CR efektif untuk CNOT dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membandingkan gerbang dua qubit pada subbab 4C dengan pendekatan CR dan menyiapkan perbandingan waktu gerbang pada subbab 4E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan pulsa rotasi bersyarat ZX dengan CNOT lengkap tanpa memperhitungkan rotasi lokal yang diperlukan.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi waktu gerbang satu dan dua qubit (ns)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kisaran durasi representatif dan perhitungan waktu urutan gerbang tanpa menyamakan kisaran tersebut dengan spesifikasi universal setiap perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengestimasi total durasi urutan gerbang dari jumlah gerbang satu dan dua qubit serta kisaran durasi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Durasi gerbang bergantung pada perangkat dan kalibrasi, tetapi pulsa satu qubit umumnya berada pada skala puluhan nanosekon dan gerbang dua qubit pada skala puluhan hingga ratusan nanosekon. Perbandingan waktu harus menyebutkan jenis gerbang dan asumsi durasi yang digunakan. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>t1 adalah durasi satu gerbang satu qubit dalam ns, t2 adalah durasi satu gerbang dua qubit dalam ns, n1 dan n2 adalah jumlah gerbang masing-masing, dan T adalah total durasi serial dalam ns.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = n1t1 + n2t2 untuk gerbang serial tanpa tumpang tindih. Langkah 1: hitung jumlah setiap jenis gerbang dan tetapkan durasi representatifnya. Langkah 2: kalikan jumlah dengan durasi masing-masing, lalu jumlahkan hasilnya dalam ns.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan asumsi representatif t1 = 30 ns dan t2 = 200 ns, dalam kisaran ilustratif satu qubit 20-50 ns dan dua qubit 100-300 ns. Untuk 4 gerbang satu qubit dan 2 gerbang dua qubit secara serial, T = 4 × 30 ns + 2 × 200 ns = 520 ns. Jawaban: estimasi durasi total adalah 520 ns. Latihan: berapa T untuk 3 gerbang satu qubit dan 1 gerbang dua qubit dengan durasi yang sama? (Jawaban: 290 ns.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada estimasi waktu pulsa dan urutan serial, tidak mencakup optimasi penjadwalan, serta tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum skala waktu gerbang 4A hingga 4D dan menutup Bab 4 sebelum pembahasan perangkat keras pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menjumlahkan durasi gerbang yang berjalan tumpang tindih seolah-olah semuanya berlangsung serial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Readout Dispersif dan Infrastruktur Kriogenik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran keadaan qubit superkonduktor melalui respons resonator, penguatan sinyal, dan kendali suhu kriogenik, tanpa menguraikan implementasi perangkat keras di luar rantai readout tersebut.</p>
  <details>
  <summary><h3>A. Interaksi Jaynes-Cummings dalam rezim dispersif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pendekatan dispersif pada kopling qubit dua tingkat dengan satu mode resonator ketika detuning jauh lebih besar daripada kekuatan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran dispersif orde kedua dari nilai kopling dan detuning yang diberikan serta menyatakan syarat berlakunya pendekatan.</p>
  <h4>Poin bahasan</h4><p>Untuk Hamiltonian Jaynes-Cummings dengan kopling g dan detuning Δ = ωq − ωr, rezim dispersif mensyaratkan |Δ| jauh lebih besar daripada g, sehingga pertukaran eksitasi ditekan. Pada orde kedua, besar pergeseran dispersif adalah χ = g²/Δ dan tanda χ mengikuti tanda Δ. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah laju kopling sudut dalam rad s⁻¹, Δ adalah detuning sudut dalam rad s⁻¹, χ adalah pergeseran frekuensi sudut dalam rad s⁻¹, dan ωq serta ωr masing-masing adalah frekuensi sudut qubit dan resonator.</p>
  <h4>Rumus &amp; prosedur</h4><p>χ = g²/Δ. Langkah 1: samakan satuan g dan Δ, misalnya keduanya dinyatakan sebagai frekuensi biasa setelah dibagi 2π. Langkah 2: hitung χ = g²/Δ dan pertahankan tanda Δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil g/2π = 100 MHz dan Δ/2π = 1.000 MHz, sehingga χ/2π = (100 MHz)²/(1.000 MHz) = 10 MHz. Latihan: jika g/2π = 80 MHz dan Δ/2π = 800 MHz, tentukan χ/2π (Jawaban: 8 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada model Jaynes-Cummings dan pendekatan dispersif, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi pergeseran resonator yang dibahas pada 5B dan penguatan sinyal yang dibahas pada 5C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus χ = g²/Δ ketika |Δ| tidak jauh lebih besar daripada g mengabaikan kegagalan pendekatan dispersif.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran frekuensi resonator chi sebagai penanda |0⟩ atau |1⟩ </h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan keadaan qubit dengan dua frekuensi resonator bersyarat yang menjadi dasar klasifikasi hasil readout dispersif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan selisih frekuensi resonator antara keadaan |0⟩ dan |1⟩ dari nilai χ serta menjelaskan peran pengukuran frekuensi dalam membedakan kedua keadaan.</p>
  <h4>Poin bahasan</h4><p>Dalam konvensi Hamiltonian efektif H/ℏ = (ωr + χσz)a†a + (ωq + χ)σz/2, frekuensi resonator bersyarat adalah ωr + χ untuk σz = +1 dan ωr − χ untuk σz = −1. Selisih kedua frekuensi itu adalah 2χ, sehingga penetapan keadaan bergantung pada kalibrasi pemetaan tanda σz ke |0⟩ atau |1⟩. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>ωr adalah frekuensi sudut resonator tanpa pergeseran, χ adalah pergeseran dispersif dalam rad s⁻¹, a† dan a adalah operator penciptaan dan pemusnahan foton, serta σz memiliki nilai eigen +1 atau −1.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωr,± = ωr ± χ dan |ωr,+ − ωr,−| = 2|χ|. Langkah 1: masukkan χ dengan satuan yang sama dengan ωr. Langkah 2: hitung kedua frekuensi bersyarat lalu ambil nilai mutlak selisihnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk χ/2π = 2 MHz dan ωr/2π = 6.000 MHz, frekuensi bersyarat adalah 6.002 MHz dan 5.998 MHz, dengan jarak 4 MHz. Latihan: jika χ/2π = 1,5 MHz, tentukan jarak kedua frekuensi (Jawaban: 3 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada hubungan keadaan qubit dan frekuensi resonator, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 5A menyediakan nilai χ untuk subbab ini, sedangkan 5C membahas penguatan sinyal yang membawa informasi pergeseran tersebut.</p>
  <h4>Kesalahan umum</h4><p>Menyebut jarak kedua frekuensi bersyarat sebesar χ, padahal dalam konvensi ωr ± χ jaraknya adalah 2|χ|.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan sinyal lemah dengan amplifier Josephson (JPA/TWPA)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi JPA dan TWPA dalam memperbesar sinyal microwave lemah dari resonator sebelum sinyal mencapai rantai pengukuran berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah penguatan daya dalam desibel menjadi faktor daya dan, untuk impedansi yang sama, faktor amplitudo tegangan.</p>
  <h4>Poin bahasan</h4><p>JPA dan TWPA memanfaatkan elemen Josephson nonlinear untuk menghasilkan penguatan microwave, sehingga sinyal readout yang lemah dapat diukur dengan lebih mudah. Penguatan daya G dalam desibel didefinisikan sebagai 10 log₁₀(Pkeluar/Pin), sedangkan penguatan amplitudo tegangan untuk impedansi sama adalah akar kuadrat faktor penguatan daya. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>JPA adalah penguat parametrik Josephson, TWPA adalah penguat parametrik gelombang berjalan, G adalah faktor penguatan daya tanpa satuan, dan Pin serta Pkeluar adalah daya dalam watt.</p>
  <h4>Rumus &amp; prosedur</h4><p>GdB = 10 log₁₀(G) dan G = Pkeluar/Pin. Langkah 1: hitung G = 10^(GdB/10). Langkah 2: untuk impedansi sama, hitung rasio amplitudo tegangan sebagai √G.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penguatan 20 dB, G = 10^(20/10) = 100 kali daya dan rasio amplitudo tegangan = √100 = 10 kali, dengan asumsi impedansi sama. Latihan: berapa faktor daya untuk penguatan 10 dB (Jawaban: 10 kali).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada fungsi dan konversi penguatan JPA/TWPA, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 5B menjelaskan informasi frekuensi yang dibawa sinyal, dan subbab 5D menjelaskan lingkungan kriogenik tempat rantai pengukuran beroperasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 20 log₁₀ untuk mengubah rasio daya menjadi desibel, padahal definisi penguatan daya memakai 10 log₁₀.</p>
  </details>
  <details>
  <summary><h3>D. Dilution refrigerator bertingkat hingga suhu 10-20 mK</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan fungsi refrigerator pengenceran bertingkat dalam menyediakan lingkungan sangat dingin bagi chip dan komponen readout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio suhu dua tahap yang diberikan dan mengidentifikasi bahwa suhu chip 10-20 mK berada pada kisaran milikelvin.</p>
  <h4>Poin bahasan</h4><p>Dilution refrigerator memakai tahapan pendinginan untuk membawa perangkat dari suhu ruang menuju tahap dasar yang lazimnya berada pada kisaran 10-20 mK. Penempatan chip pada tahap dasar membantu menekan eksitasi termal, tetapi suhu aktual chip perlu dibedakan dari suhu yang ditunjukkan sensor pada tahap lain. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu termodinamik dalam kelvin (K), mK adalah milikelvin dengan 1 mK = 10⁻³ K, dan rasio suhu dua tahap adalah hasil bagi suhu yang lebih tinggi dengan suhu yang lebih rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = Th/Tl. Langkah 1: ubah kedua suhu ke satuan K. Langkah 2: bagi suhu tahap lebih tinggi Th dengan suhu tahap lebih rendah Tl.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: pendinginan dari tahap still 4 K menuju pelat mixing chamber 20 mK (0,020 K) memberikan rasio suhu R = 4 / 0,020 = 200 kali lipat. Latihan: hitung rasio suhu jika suhu dasar ditingkatkan ke 25 mK (Jawaban: 160 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada tahapan suhu dan rasio suhu, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 5C membahas penguat pada rantai readout, sedangkan 5E mengaitkan suhu tahap dasar dengan energi foton microwave.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu sensor pada tahap antara dengan suhu chip tanpa memastikan tahap pemasangan dan kondisi termalnya.</p>
  </details>
  <details>
  <summary><h3>E. Rasio energi termal k_B T terhadap energi foton h nu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan perbandingan energi termal dan energi foton untuk menilai skala populasi termal pada frekuensi readout tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung hν/(kBT) dan okupansi Bose-Einstein rata-rata untuk frekuensi serta suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Energi satu foton pada frekuensi ν adalah hν, sedangkan skala energi termal adalah kBT, sehingga rasio tak berdimensi x = hν/(kBT) menunjukkan perbandingan kedua skala energi. Untuk mode bosonik dalam kesetimbangan termal, okupansi rata-rata adalah n̄ = 1/[exp(x) − 1], sehingga x besar menghasilkan okupansi termal kecil. (Krantz et al., 2019, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah konstanta Planck, 6,62607015 × 10⁻³⁴ J s; kB adalah konstanta Boltzmann, 1,380649 × 10⁻²³ J K⁻¹; ν adalah frekuensi dalam Hz; T adalah suhu dalam K; dan n̄ adalah jumlah foton rata-rata tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>x = hν/(kBT) dan n̄ = 1/[exp(x) − 1]. Langkah 1: hitung x dengan ν dalam Hz dan T dalam K. Langkah 2: masukkan x ke persamaan n̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ν = 5,00 GHz dan T = 15,0 mK, x = (6,62607015 × 10⁻³⁴ × 5,00 × 10⁹)/(1,380649 × 10⁻²³ × 0,0150) = 16,0000 dan n̄ = 1/[exp(16) − 1] ≈ 1,125 × 10⁻⁷. Latihan: hitung x pada 5,00 GHz dan 20,0 mK (Jawaban: 12,0000).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada perbandingan energi dan okupansi termal ideal, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 5D memberikan suhu tahap dasar yang digunakan dalam perhitungan rasio energi pada subbab ini.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio hν/(kBT) dengan frekuensi dalam GHz tanpa mengubahnya ke Hz menyebabkan hasil meleset dengan faktor 10⁹.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Fisika Perangkap Ion (Paul Trap dan Penning Trap)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas pengurungan oleh medan elektrostatik statis, prinsip perangkap Paul dan Penning, gerak sekuler ion, serta perbandingan ion Ca+ dan Yb+ sebagai qubit tanpa menguraikan desain perangkat atau kendali eksperimen.</p>
  <details>
  <summary><h3>A. Teorema Earnshaw dan mengapa medan statis saja tidak cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada larangan pengurungan stabil muatan bebas oleh medan elektrostatik statis di ruang tanpa muatan dan pada cara perangkap dinamis atau medan magnet mengatasi batas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dengan teorema Earnshaw mengapa titik setimbang elektrostatik tidak dapat menjadi minimum stabil dalam tiga dimensi dan menyebut satu prinsip pengurungan alternatif.</p>
  <h4>Poin bahasan</h4><p>Di daerah tanpa muatan, potensial elektrostatik memenuhi persamaan Laplace, sehingga tidak memiliki maksimum atau minimum lokal ketat di bagian dalam daerah tersebut. Perangkap Paul memakai medan listrik berubah terhadap waktu, sedangkan perangkap Penning memadukan potensial elektrostatik dengan medan magnet statis untuk pengurungan radial; keduanya berada di luar asumsi pengurungan elektrostatik statis saja (Bruzewicz et al., 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>V adalah potensial listrik dalam volt (V), E adalah medan listrik dalam volt per meter (V/m), rho adalah rapat muatan dalam coulomb per meter kubik (C/m^3), dan epsilon_0 adalah permitivitas vakum dalam farad per meter (F/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Poisson ialah ∇²V = -rho/epsilon_0; di daerah bebas muatan, ∇²V = 0. Langkah 1: tetapkan rho = 0 di wilayah pengurungan. Langkah 2: gunakan ketiadaan minimum lokal ketat V untuk menyimpulkan bahwa medan elektrostatik statis saja tidak memberi pengurungan stabil tiga dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk potensial kuadrupol V(x,y,z) = alpha(x²+y²-2z²), dengan alpha = 1,00 × 10^6 V/m², turunan keduanya adalah V_xx = 2,00 × 10^6 V/m², V_yy = 2,00 × 10^6 V/m², dan V_zz = -4,00 × 10^6 V/m²; jumlahnya nol, sesuai persamaan Laplace, tetapi kelengkungan positif pada x dan y disertai kelengkungan negatif pada z sehingga titik asal bukan minimum stabil. Latihan: jika alpha digandakan, apakah tanda kelengkungan berubah? (Jawaban: Tidak, tanda tetap positif pada x dan y serta negatif pada z.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada alasan teoretis kegagalan pengurungan elektrostatik statis dan prinsip umum alternatif, bukan perhitungan lintasan ion di perangkap Penning.</p>
  <h4>Keterkaitan</h4><p>Subbab A membuka dasar fisika untuk subbab B tentang pengurungan dinamis pada perangkap Paul.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik dengan medan listrik nol otomatis merupakan titik minimum stabil, padahal kelengkungan potensial dapat memiliki tanda berbeda pada arah yang berlainan.</p>
  </details>
  <details>
  <summary><h3>B. Perangkap Paul: kombinasi medan RF dan DC kuadrupol</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada potensial kuadrupol gabungan RF dan DC serta parameter Mathieu yang menentukan kestabilan gerak ion dalam perangkap Paul ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter Mathieu q dari muatan ion, tegangan RF, frekuensi penggerak, massa ion, dan skala geometri perangkap.</p>
  <h4>Poin bahasan</h4><p>Dalam model kuadrupol ideal, tegangan RF menghasilkan potensial periodik yang dapat memberi pengurungan efektif meskipun medan sesaat berubah terhadap waktu. Tegangan DC mengubah parameter kestabilan, dan pendekatan gerak sekuler berlaku hanya pada wilayah parameter Mathieu yang stabil serta ketika pendekatan adiabatiknya sesuai (Bruzewicz et al., 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah muatan ion dalam coulomb (C), m adalah massa ion dalam kilogram (kg), V_RF adalah amplitudo tegangan RF dalam volt (V), U adalah tegangan DC dalam volt (V), r_0 adalah skala jarak elektroda dalam meter (m), dan Ω adalah frekuensi sudut penggerak dalam radian per detik (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model kuadrupol ideal, q = 2 Q V_RF/(m r_0² Ω²) dan a = 4 Q U/(m r_0² Ω²). Langkah 1: ubah frekuensi penggerak f menjadi Ω = 2πf dan masukkan semua besaran dalam SI. Langkah 2: hitung q dan a, lalu bandingkan pasangan parameter itu dengan wilayah kestabilan Mathieu untuk geometri yang digunakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 40Ca+ dengan m = 39,9625909 u = 6,636 × 10^-26 kg, Q = e = 1,602176634 × 10^-19 C, V_RF = 100 V, f = 20,0 MHz, r_0 = 0,500 mm, dan U = 0 V, diperoleh Ω = 1,25663706 × 10^8 rad/s dan q = 0,122; a = 0. Latihan: jika V_RF menjadi 200 V sementara besaran lain tetap, berapa q? (Jawaban: q = 0,244.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada model kuadrupol ideal dan parameter kestabilan dasar, bukan bentuk elektroda nyata atau prosedur penyetelan perangkat.</p>
  <h4>Keterkaitan</h4><p>Subbab B menerapkan batas teoretis pada subbab A dan menyiapkan perhitungan gerak sekuler pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi dalam hertz langsung sebagai Ω tanpa faktor 2π menyebabkan nilai q salah sebesar faktor 4π².</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi sekuler aksial dan radial ion dalam potensial efektif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara pseudopotensial RF, kelengkungan potensial DC, dan frekuensi osilasi sekuler ion pada arah aksial serta radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi sekuler dari koefisien potensial harmonik efektif dan membedakan frekuensi sudut dari frekuensi dalam hertz.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan q kecil, medan RF dapat dirata-ratakan menjadi pseudopotensial yang menimbulkan gerak sekuler lambat, disertai gerak mikroskopik pada frekuensi RF. Frekuensi sekuler ditentukan oleh kelengkungan total potensial efektif di sekitar titik setimbang dan dapat berbeda antara arah aksial dan radial (Bruzewicz et al., 2019, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>U_eff adalah energi potensial efektif dalam joule (J), m adalah massa ion dalam kilogram (kg), ω_s adalah frekuensi sudut sekuler dalam radian per detik (rad/s), dan f_s = ω_s/(2π) adalah frekuensi sekuler dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk U_eff(x) = (1/2)mω_s²x², berlaku ω_s = sqrt[(1/m)(d²U_eff/dx²)] dan f_s = ω_s/(2π). Langkah 1: tentukan turunan kedua U_eff terhadap koordinat aksial atau radial pada titik setimbang. Langkah 2: bagi kelengkungan tersebut dengan m, ambil akar kuadrat untuk memperoleh ω_s, lalu bagi dengan 2π untuk memperoleh f_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 40Ca+ bermassa 6,636 × 10^-26 kg dan kelengkungan potensial aksial d²U_eff/dz² = 2,618 × 10^-12 J/m², diperoleh ω_z = sqrt[(2,618 × 10^-12)/(6,636 × 10^-26)] = 6,283 × 10^6 rad/s dan f_z = 1,000 × 10^6 Hz. Latihan: jika kelengkungan menjadi empat kali lebih besar, berapa frekuensi aksialnya? (Jawaban: 2,000 MHz.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pendekatan harmonik lokal dan frekuensi sekuler, bukan pemanasan ion, kopling antarmode, atau dinamika banyak ion.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti parameter perangkap pada subbab B dan menjadi dasar memahami pilihan spesies ion pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut ω_s dalam rad/s sebagai frekuensi dalam Hz tanpa membaginya dengan 2π.</p>
  </details>
  <details>
  <summary><h3>D. Ion populer: Ca+ (40Ca+) dan Yb+ (171Yb+) sebagai qubit</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sifat isotop 40Ca+ dan 171Yb+ yang membuat keduanya berguna untuk merealisasikan tingkat energi qubit ion terjebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan massa dan struktur tingkat energi dasar kedua isotop serta menghubungkan perbedaan itu dengan pilihan transisi qubit.</p>
  <h4>Poin bahasan</h4><p>40Ca+ memiliki elektron valensi tunggal dan dapat memakai tingkat metastabil D5/2 untuk qubit optik, sedangkan 171Yb+ memiliki keadaan hyperfine pada tingkat dasar yang sesuai untuk qubit dengan transisi gelombang mikro. Pemilihan isotop dan transisinya menentukan skala frekuensi, sensitivitas terhadap medan luar, serta kebutuhan kendali qubit (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol 40Ca+ menyatakan ion kalsium dengan nomor massa 40 dan muatan +e; 171Yb+ menyatakan ion iterbium dengan nomor massa 171 dan muatan +e; D5/2 adalah tingkat elektronik dengan momentum sudut total J = 5/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Massa ion dapat diperkirakan sebagai m ≈ A u, dengan A nomor massa dan u = 1,66053906660 × 10^-27 kg. Langkah 1: kalikan A dengan u untuk memperoleh perkiraan massa dalam kg. Langkah 2: gunakan massa tersebut dalam perhitungan frekuensi sekuler atau parameter perangkap, sambil memakai massa isotop lebih presisi bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pendekatan massa bilangan massa, 40Ca+ memiliki m ≈ 40u = 6,6421562664 × 10^-26 kg, sedangkan 171Yb+ memiliki m ≈ 171u = 2,8395218019 × 10^-25 kg; rasio perkiraan massanya adalah 171/40 = 4,275. Latihan: berapa perkiraan massa 171Yb+ dalam satuan u? (Jawaban: 171 u.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan perbedaan spesies dan tingkat qubit, bukan skema laser, pembacaan keadaan, atau implementasi rangkaian kuantum.</p>
  <h4>Keterkaitan</h4><p>Subbab D memakai gerak ion dari subbab C dan mengantar pembahasan transisi qubit pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 40Ca+ dan 171Yb+ memiliki struktur hyperfine yang sama, padahal inti 40Ca memiliki spin nol sedangkan inti 171Yb memiliki spin bukan nol.</p>
  </details>
  <details>
  <summary><h3>E. Transisi hyperfine vs optik dan keunggulan waktu hidup lama</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan frekuensi dan kerentanan transisi hyperfine serta optik, dengan perhatian pada waktu hidup tingkat metastabil sebagai sumber koherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton dari frekuensi transisi hyperfine atau panjang gelombang optik dan menjelaskan hubungan waktu hidup panjang dengan pelebaran alami sempit.</p>
  <h4>Poin bahasan</h4><p>Transisi hyperfine 171Yb+ pada sekitar 12,642821 GHz menghubungkan dua keadaan spin inti dan elektronik di tingkat dasar, sedangkan transisi optik 40Ca+ pada sekitar 729 nm menghubungkan tingkat dasar dengan tingkat metastabil D5/2. Untuk tingkat eksitasi dengan waktu hidup lebih panjang, laju peluruhan dan lebar garis alami lebih kecil, tetapi hal itu tidak dengan sendirinya menghilangkan seluruh sumber dekoherensi (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah konstanta Planck, 6,62607015 × 10^-34 J s; c adalah laju cahaya vakum, 299792458 m/s; f adalah frekuensi dalam hertz (Hz), λ adalah panjang gelombang dalam meter (m), τ adalah waktu hidup dalam sekon (s), dan Δf adalah lebar garis alami dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi foton ialah E = hf = hc/λ; untuk pelebaran alami Lorentzian, Δf = 1/(2πτ). Langkah 1: gunakan E = hf untuk transisi yang frekuensinya diketahui atau E = hc/λ untuk transisi yang panjang gelombangnya diketahui. Langkah 2: masukkan τ dalam sekon ke persamaan lebar garis untuk memperoleh Δf dalam hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk transisi hyperfine 171Yb+ dengan f = 12,642821 × 10^9 Hz, energi fotonnya E = hf = 8,377 × 10^-24 J setelah pembulatan tiga angka penting. Latihan: untuk tingkat dengan τ = 1,17 s, hitung lebar garis alami Δf = 1/(2πτ). (Jawaban: Δf ≈ 0,136 Hz.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan sifat dasar transisi dan waktu hidup, bukan membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup Bab 6 dengan menghubungkan spesies ion pada subbab D dengan pilihan transisi qubit.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan waktu hidup panjang dengan koherensi sempurna, padahal derau medan, laser, dan proses lain tetap dapat membatasi koherensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pendinginan Laser dan Inisialisasi Keadaan Ion</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendinginan, penyiapan, dan pembacaan keadaan ion terjebak, dari batas Doppler hingga evaluasi kuantitatif fidelitas fluoresensi, tanpa menguraikan rancangan perangkat keras secara menyeluruh.</p>
  <details>
  <summary><h3>A. Doppler cooling untuk menurunkan suhu ke batas milikelvin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas suhu Doppler untuk ion dua tingkat dan pengaruh lebar garis transisi terhadap batas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas Doppler ion Ca⁺ dari laju peluruhan transisi dan membulatkan hasilnya dengan benar ke milikelvin.</p>
  <h4>Poin bahasan</h4><p>Pada model dua tingkat dengan hamburan foton mendekati batas Doppler, suhu batas ditentukan oleh lebar garis transisi dalam satuan sudut per detik. Untuk transisi Ca⁺ dengan Γ = 2π × 20,7 MHz, batas ini sekitar 0,497 mK, bukan suhu keadaan dasar gerak. (Bruzewicz et al., 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>T_D adalah suhu Doppler dalam kelvin (K), ħ = 1,054571817 × 10⁻³⁴ J·s adalah konstanta Planck tereduksi, Γ adalah lebar garis dalam rad·s⁻¹, dan k_B = 1,380649 × 10⁻²³ J·K⁻¹ adalah konstanta Boltzmann.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_D = ħΓ/(2k_B). Langkah 1: ubah Γ = 2π × 20,7 × 10⁶ s⁻¹. Langkah 2: substitusikan nilai tersebut sehingga T_D = 4,967 × 10⁻⁴ K = 0,497 mK.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Γ = 2π × 20,7 MHz, T_D = ħΓ/(2k_B) = 4,967 × 10⁻⁴ K = 0,497 mK. Jawaban: batas Doppler sekitar 0,497 mK. Latihan: jika Γ = 2π × 10,0 MHz, berapakah T_D? (Jawaban: 2,400 × 10⁻⁴ K = 0,240 mK.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada batas Doppler ideal dan tidak membahas pendinginan di bawah batas tersebut, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 7A menjadi dasar termal bagi 7B, yang membahas pendinginan sideband lebih lanjut menuju keadaan dasar vibrasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan lebar garis Γ dalam Hz langsung ke rumus yang mensyaratkan Γ dalam rad·s⁻¹.</p>
  </details>
  <details>
  <summary><h3>B. Sideband cooling menuju keadaan dasar vibrasi (n = 0)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan rasio sideband merah dan biru untuk mengukur okupansi vibrasi rata-rata setelah pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung okupansi rata-rata vibrasi dan peluang berada pada n = 0 dari rasio laju sideband yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pendinginan sideband merah mengurangi satu kuanta vibrasi per siklus transisi, sedangkan sideband biru mengukur kontribusi termal yang tersisa. Dalam pendekatan osilator harmonik dan rezim Lamb-Dicke, rasio laju sideband merah terhadap biru memberi akses pada okupansi rata-rata n̄. (Griffiths &amp; Schroeter, 2018, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah bilangan kuantum vibrasi tanpa satuan, n̄ adalah okupansi rata-rata tanpa satuan, dan R = Γ_red/Γ_blue adalah rasio laju sideband tanpa satuan; Γ_red dan Γ_blue diukur dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = n̄/(n̄ + 1), sehingga n̄ = R/(1 − R), dan untuk distribusi termal P(n = 0) = 1/(1 + n̄). Langkah 1: hitung R dari laju sideband merah dan biru. Langkah 2: substitusikan R untuk memperoleh n̄, lalu hitung P(n = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Γ_red = 10 s⁻¹ dan Γ_blue = 1.000 s⁻¹, maka R = 0,0100, n̄ = 0,0100/0,9900 = 0,010101..., dan P(n = 0) = 1/(1 + n̄) = 0,9900. Jawaban: okupansi rata-rata sekitar 0,0101 dan peluang n = 0 sebesar 99,00%. Latihan: jika R = 0,0200, tentukan n̄. (Jawaban: 0,020408...).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada interpretasi rasio sideband dalam model osilator harmonik dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 7B berangkat dari pendinginan Doppler pada 7A dan menyiapkan konteks bagi inisialisasi internal melalui pemompaan optik pada 7C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap n̄ = 0,0101 berarti peluang n = 0 tepat 99,99% keliru karena peluang termal yang sesuai adalah 1/(1 + n̄), yaitu sekitar 99,00%.</p>
  </details>
  <details>
  <summary><h3>C. Pemompaan optik (optical pumping) untuk reset ke |0⟩ </h3></summary>
  <p><strong>Catatan:</strong> Fokus pada reset keadaan internal ke |0⟩ melalui siklus eksitasi dan peluruhan yang memindahkan populasi dari keadaan lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang sisa berada di luar |0⟩ setelah sejumlah siklus pemompaan dengan peluang transfer per siklus yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Pemompaan optik mengarahkan populasi ke keadaan gelap yang ditetapkan sebagai |0⟩ , dengan seleksi transisi dan polarisasi cahaya yang sesuai. Jika setiap siklus independen memindahkan peluang tetap dari keadaan yang belum ter-reset, peluang sisa mengikuti peluruhan geometrik. (Bruzewicz et al., 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>|0⟩ adalah keadaan internal target tanpa satuan; p adalah peluang transfer ke |0⟩ per siklus tanpa satuan; N adalah jumlah siklus tanpa satuan; P_sisa adalah peluang belum berada di |0⟩ tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_sisa = (1 − p)^N dan P_reset = 1 − P_sisa. Langkah 1: hitung peluang tetap di luar |0⟩ per siklus, yaitu 1 − p. Langkah 2: pangkatkan hasil itu dengan N untuk memperoleh P_sisa, lalu ambil komplemennya untuk P_reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan p = 0,99 dan N = 5, P_sisa = (0,01)⁵ = 1 × 10⁻¹⁰ dan P_reset = 1 − 10⁻¹⁰ = 0,9999999999. Jawaban: peluang reset adalah 99,99999999% menurut model siklus independen. Latihan: untuk p = 0,90 dan N = 3, berapa P_reset? (Jawaban: 0,999 atau 99,9%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada model probabilitas reset internal dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 7C menggunakan kesiapan gerak yang dibahas pada 7B dan menyediakan keadaan awal untuk pembacaan fluoresensi pada 7D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lima siklus dengan p = 0,99 menghasilkan peluang sisa 0,01 adalah keliru karena peluang sisa harus dipangkatkan menjadi (0,01)⁵.</p>
  </details>
  <details>
  <summary><h3>D. Pendeteksian fluoresensi bergantung keadaan (state-dependent)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan keadaan terang dan gelap dengan mengumpulkan foton fluoresensi selama jendela deteksi yang ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju hitungan foton dari jumlah foton terdeteksi dan durasi pengukuran serta menjelaskan ambang klasifikasi berbasis hitungan.</p>
  <h4>Poin bahasan</h4><p>Dalam pembacaan fluoresensi bergantung keadaan, salah satu keadaan menghasilkan fluoresensi lebih kuat daripada keadaan pembanding sehingga jumlah foton menjadi sinyal klasifikasi. Laju hitungan sampel diperoleh dengan membagi jumlah foton terdeteksi dengan waktu integrasi, tetapi nilai ambang keputusan harus dinilai terhadap distribusi hitungan kedua keadaan. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>N_γ adalah jumlah foton terdeteksi sebagai bilangan hitungan tanpa satuan, t adalah waktu integrasi dalam sekon (s), dan r = N_γ/t adalah laju hitungan dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = N_γ/t. Langkah 1: catat jumlah foton N_γ selama jendela deteksi t. Langkah 2: bagi N_γ dengan t untuk memperoleh laju hitungan yang dapat dibandingkan dengan nilai ambang kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 120 foton terdeteksi selama 1,00 ms = 1,00 × 10⁻³ s, maka r = 120/(1,00 × 10⁻³) = 1,20 × 10⁵ s⁻¹. Jawaban: laju hitungan sampel adalah 120.000 s⁻¹. Latihan: 45 foton terdeteksi dalam 0,50 ms; berapa lajunya? (Jawaban: 9,00 × 10⁴ s⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip klasifikasi fluoresensi dan laju hitungan sampel, bukan model statistik lengkap atau kanal noise rinci Buku 15, serta tidak membahas implementasi kode koreksi kesalahan Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 7D menerapkan keadaan yang disiapkan pada 7C dan menyediakan ukuran hitungan untuk evaluasi fidelitas pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju hitungan rata-rata satu sampel dengan ambang optimal adalah keliru karena ambang bergantung pada distribusi hitungan kedua keadaan.</p>
  </details>
  <details>
  <summary><h3>E. Fidelity pembacaan sangat tinggi di atas 99,9%</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi fidelitas pembacaan empiris dan pembuktian numerik klaim bahwa hasil pembacaan melampaui 99,9%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fidelitas pembacaan dari jumlah klasifikasi benar dan menentukan apakah hasilnya lebih besar dari 99,9%.</p>
  <h4>Poin bahasan</h4><p>Fidelitas pembacaan empiris adalah proporsi hasil klasifikasi yang sesuai dengan keadaan acuan pada kumpulan pengujian yang didefinisikan. Nilai sampel di atas 99,9% menunjukkan tingkat keberhasilan teramati pada data tersebut, tetapi tidak dengan sendirinya menetapkan batas bawah kepercayaan statistik. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fidelitas pembacaan tanpa satuan, N_benar adalah jumlah hasil klasifikasi benar sebagai bilangan hitungan, dan N_total adalah jumlah seluruh percobaan sebagai bilangan hitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = N_benar/N_total × 100%. Langkah 1: bagi jumlah hasil klasifikasi benar dengan jumlah seluruh percobaan. Langkah 2: kalikan hasilnya dengan 100% dan bandingkan dengan 99,9%.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 9.999 dari 10.000 percobaan diklasifikasikan benar, F = (9.999/10.000) × 100% = 99,99%, yang lebih besar daripada 99,9%. Jawaban: fidelitas empiris adalah 99,99%. Latihan: berapa fidelitas jika 9.990 dari 10.000 hasil benar? (Jawaban: 99,90%, tepat sama dengan 99,9%, bukan lebih besar.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi klaim pada fidelitas empiris sampel dan tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 7E menutup rangkaian dengan mengevaluasi hasil deteksi 7D setelah persiapan keadaan internal pada 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan 9.990 hasil benar dari 10.000 percobaan melampaui 99,9% adalah keliru karena nilainya tepat 99,90%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gerbang Kuantum Ion Terjebak dan Mode Vibrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan antara mode vibrasi ion, operasi gerbang dua-ku-bit yang memediasi interaksi melalui gerak, konektivitas rantai ion, dan pemindahan ion dalam QCCD, tanpa menguraikan pengendalian elektronik secara rinci.</p>
  <details>
  <summary><h3>A. Mode gerak kolektif ion: center-of-mass dan stretch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada dua mode aksial ion identik dalam perangkap harmonik, yaitu mode center-of-mass dan stretch untuk dua ion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi kedua mode dari frekuensi aksial satu ion serta membedakan gerak sefase dari gerak berlawanan fase.</p>
  <h4>Poin bahasan</h4><p>Untuk dua ion bermassa sama dengan frekuensi aksial satu ion ω_z, mode center-of-mass memiliki frekuensi ω_COM = ω_z dan kedua ion bergerak sefase. Mode stretch memiliki frekuensi ω_st = √3 ω_z dan kedua ion bergerak berlawanan fase; ini berlaku dalam pendekatan perangkap harmonik ideal (Bruzewicz et al., 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>ω_z, ω_COM, dan ω_st adalah frekuensi sudut dalam rad s⁻¹; f = ω/(2π) adalah frekuensi dalam hertz; mode center-of-mass berarti perpindahan ion sefase, sedangkan mode stretch berarti perpindahan berlawanan fase.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_COM = ω_z; ω_st = √3ω_z. Langkah 1: masukkan frekuensi aksial satu ion ke ω_z. Langkah 2: kalikan ω_z dengan 1 untuk memperoleh ω_COM dan dengan √3 untuk memperoleh ω_st.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_z = 1,000 MHz, maka f_COM = 1,000 MHz dan f_st = √3 × 1,000 MHz = 1,73205 MHz. Latihan: tentukan f_st bila f_z = 2,000 MHz (Jawaban: 3,46410 MHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas mode transversal, rantai dengan lebih dari dua ion, maupun implementasi kode koreksi kesalahan Buku 11 dan kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 8B dan 8C, yang menggunakan mode kolektif sebagai perantara gerbang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi stretch sama dengan √2ω_z merupakan kekeliruan untuk dua ion identik dalam perangkap harmonik Coulomb ideal.</p>
  </details>
  <details>
  <summary><h3>B. Gerbang Cirac-Zoller klasik dan keterbatasan suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan skema gerbang Cirac-Zoller dua ion yang memakai eksitasi sideband dan satu kuanta gerak bersama sebagai perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang osilator termal berada pada keadaan dasar dan menjelaskan mengapa okupansi termal menghambat skema Cirac-Zoller klasik.</p>
  <h4>Poin bahasan</h4><p>Skema Cirac-Zoller klasik memetakan informasi kuantum antara ion dan mode gerak melalui pulsa sideband, sehingga protokol ideal mensyaratkan mode bus disiapkan mendekati keadaan Fock n = 0. Untuk distribusi termal osilator dengan okupansi rata-rata n̄, peluang keadaan dasar adalah P₀ = 1/(1+n̄), sehingga kenaikan n̄ mengurangi peluang mode berada pada keadaan yang dibutuhkan (Bruzewicz et al., 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah bilangan okupansi vibrasi tanpa satuan; n̄ adalah okupansi rata-rata termal tanpa satuan; P₀ adalah peluang keadaan dasar tanpa satuan; sideband adalah transisi ion yang mengubah keadaan internal sekaligus bilangan okupansi mode gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>P₀ = 1/(1+n̄). Langkah 1: masukkan nilai n̄ terukur ke penyebut 1+n̄. Langkah 2: ambil kebalikan penyebut untuk memperoleh peluang keadaan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n̄ = 0,10, P₀ = 1/1,10 = 10/11 = 0,90909, atau 90,909%. Latihan: hitung P₀ untuk n̄ = 0,25 (Jawaban: 0,80 atau 80%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kebutuhan pendinginan mode bus dan dampak okupansi termal, bukan rancangan laser atau implementasi kode koreksi kesalahan Buku 11 dan kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 8A memperkenalkan mode yang dipakai di sini, sedangkan 8C membahas pendekatan gerbang yang lebih toleran terhadap keadaan termal awal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan termal dengan n̄ bukan nol selalu berarti mode pasti berada pada n = 1 adalah keliru karena keadaan termal merupakan distribusi atas beberapa bilangan okupansi.</p>
  </details>
  <details>
  <summary><h3>C. Gerbang Mølmer-Sørensen (MS) yang tahan panas termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas gerbang MS sebagai interaksi efektif antarku-bit yang diperoleh dengan menggerakkan mode bersama secara bersyarat dan menutup lintasan ruang fasenya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan sudut fase gerbang MS dengan operator XX untuk dua ion dan menjelaskan syarat ideal yang membuat operasi tidak bergantung pada okupansi vibrasi awal.</p>
  <h4>Poin bahasan</h4><p>Dalam konvensi Sₓ = (X₁+X₂)/2, evolusi MS ideal U = exp(−iχSₓ²) menghasilkan interaksi XX selain fase global, karena Sₓ² = (I+X₁X₂)/2. Jika lintasan ruang fase mode tertutup pada akhir pulsa, gerbang ideal bergantung pada fase geometris dan bukan pada keadaan gerak awal, sehingga lebih toleran terhadap okupansi termal daripada skema yang memerlukan n = 0 (Bruzewicz et al., 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>X₁ dan X₂ adalah operator Pauli-X tanpa satuan pada ion pertama dan kedua; Sₓ adalah spin kolektif tak berdimensi; χ adalah sudut fase gerbang dalam radian; I adalah operator identitas; lintasan ruang fase tertutup berarti simpangan gerak bersyarat kembali ke nilai awal pada akhir pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>U = exp(−iχSₓ²) = exp(−iχ/2)exp(−iχX₁X₂/2). Langkah 1: substitusikan Sₓ = (X₁+X₂)/2 dan gunakan X₁² = X₂² = I. Langkah 2: untuk χ = π/2, bagian interaksi menjadi exp(−iπX₁X₂/4), dengan faktor exp(−iπ/4) sebagai fase global.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk χ = π/2, sudut koefisien interaksi XX adalah χ/2 = π/4 = 0,785398 rad, sehingga U = exp(−iπ/4)exp(−iπX₁X₂/4); faktor pertama adalah fase global. Latihan: berapa χ yang menghasilkan koefisien interaksi π/8? (Jawaban: χ = π/4 = 0,785398 rad).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada gerbang MS ideal dan penutupan lintasan ruang fase, bukan kalibrasi pulsa atau implementasi kode koreksi kesalahan Buku 11 dan kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 8B membahas kebutuhan keadaan gerak dasar pada Cirac-Zoller, sedangkan 8D membahas manfaat konektivitas ion yang dapat dioperasikan dengan gerbang dua-ku-bit.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa gerbang MS tidak dipengaruhi suhu dalam perangkat nyata adalah keliru karena toleransi ideal terhadap keadaan gerak awal tetap bergantung pada lintasan fase yang tertutup dan asumsi model gerbang.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan konektivitas all-to-all dalam satu rantai ion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas akses gerbang dua-ku-bit antara pasangan ion mana pun dalam satu rantai sebagai keunggulan konektivitas, sekaligus batas idealisasi tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah operasi SWAP tambahan pada pembanding rantai nearest-neighbor untuk menghubungkan pasangan ion yang berjauhan.</p>
  <h4>Poin bahasan</h4><p>Dalam model ideal satu rantai ion, mode gerak bersama dapat memediasi gerbang dua-ku-bit antara pasangan ion yang tidak bertetangga, sehingga konektivitas logisnya all-to-all. Sebagai pembanding, arsitektur nearest-neighbor linear memerlukan pemindahan keadaan melalui SWAP untuk menjangkau pasangan yang terpisah, walaupun konektivitas ion nyata tetap dibatasi oleh kontrol mode dan pulsa (Bruzewicz et al., 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>All-to-all berarti setiap pasangan dari N ku-bit dapat menjadi pasangan gerbang tanpa SWAP perutean dalam model konektivitas; nearest-neighbor berarti gerbang langsung hanya pada pasangan bertetangga; SWAP menukar keadaan dua ku-bit dan hitungan operasi adalah bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pasangan yang berjarak d sisi pada rantai nearest-neighbor, jumlah SWAP untuk membawa keadaan berdekatan lalu mengembalikannya adalah N_SWAP = 2(d−1). Langkah 1: hitung d sebagai selisih indeks posisi pasangan. Langkah 2: kurangi satu lalu kalikan dua untuk pertukaran pergi dan kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ion pada posisi 1 dan 10, d = 9, sehingga N_SWAP = 2(9−1) = 16 SWAP pada skema perutean pergi-kembali tersebut; konektivitas all-to-all ideal tidak memerlukan SWAP perutean itu. Latihan: hitung jumlah SWAP untuk posisi 3 dan 7 (Jawaban: 6 SWAP).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan konektivitas dan biaya perutean ideal, bukan kinerja fidelitas gerbang atau implementasi kode koreksi kesalahan Buku 11 dan kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 8C memperkenalkan gerbang MS yang dapat menghubungkan ion melalui gerak bersama, sedangkan 8E membahas pemindahan ion untuk memperluas arsitektur.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konektivitas all-to-all dengan ketiadaan kendala fisik adalah keliru karena mode bersama, selektivitas pulsa, dan kontrol tetap menentukan gerbang yang dapat dijalankan.</p>
  </details>
  <details>
  <summary><h3>E. Shuttle ion dalam arsitektur QCCD untuk penskalaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemindahan ion antarzona perangkap dalam QCCD sebagai cara mengatur interaksi dan memperluas sistem melampaui satu rantai yang seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu tempuh ideal pemindahan ion dari jarak dan kecepatan rata-rata serta menyebutkan fungsi pemindahan antarzona.</p>
  <h4>Poin bahasan</h4><p>QCCD membagi perangkat menjadi zona penyimpanan, gerbang, dan pengukuran, lalu memindahkan ion di antara zona tersebut dengan mengubah potensial elektroda perangkap. Strategi ini memungkinkan operasi lokal dan pengelompokan ion tanpa mensyaratkan seluruh ion selalu berada dalam satu rantai panjang, tetapi waktu pemindahan sendiri menjadi bagian dari jadwal operasi (Bruzewicz et al., 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>QCCD adalah Quantum Charge-Coupled Device, arsitektur ion terjebak dengan zona-zona fungsional; L adalah jarak tempuh dalam meter; v adalah kecepatan rata-rata dalam m s⁻¹; t adalah waktu tempuh dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>t = L/v. Langkah 1: nyatakan L dalam meter dan v dalam m s⁻¹. Langkah 2: bagi L dengan v untuk memperoleh t dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: ion dipindahkan sejauh L = 100 mikrometer (10^-4 m) dengan kecepatan rata-rata v = 10 m/s sehingga waktu tempuh t = L / v = 10 mikrodetik. Latihan: hitung waktu tempuh bila jarak perpindahan L = 250 mikrometer pada kecepatan 10 m/s (Jawaban: 25 mikrodetik).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pemindahan dan hitungan waktu kinematik sederhana, bukan desain elektroda atau implementasi kode koreksi kesalahan Buku 11 dan kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 8D membahas konektivitas dalam satu rantai, sedangkan subbab ini menjelaskan pemindahan antarzona sebagai strategi penskalaan QCCD.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu pemindahan L/v sebagai waktu operasi QCCD lengkap adalah keliru karena rumus itu hanya menghitung perjalanan pada kecepatan rata-rata dan tidak memasukkan akselerasi maupun waktu kontrol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Qubit Fotonik dan Pengkodean Keadaan Cahaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara merepresentasikan qubit dengan keadaan cahaya, transformasi optika linear, keunggulan foton terhadap eksitasi termal, dan batas interaksi antarfoton tanpa menguraikan rancangan perangkat atau protokol koreksi kesalahan.</p>
  <details>
  <summary><h3>A. Pengkodean polarisasi dan dual-rail</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pengkodean qubit melalui dua polarisasi dalam satu lintasan dari pengkodean melalui satu foton pada salah satu dari dua lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang hasil ukur polarisasi dan peluang deteksi pada tiap rel untuk keadaan qubit yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk pengkodean polarisasi, keadaan basis |H⟩ dan |V⟩ menyatakan polarisasi horizontal dan vertikal, sedangkan keadaan α|H⟩+β|V⟩ memiliki peluang ukur |α|² dan |β|² jika |α|²+|β|²=1. Pada dual-rail, keadaan basisnya |1,0⟩ dan |0,1⟩, yang masing-masing berarti satu foton berada di rel pertama atau rel kedua, bukan dua foton yang terpisah. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>|H⟩ dan |V⟩ adalah basis polarisasi; |1,0⟩ dan |0,1⟩ adalah basis dua rel; α dan β adalah amplitudo kompleks tak berdimensi; peluang deteksi dinyatakan sebagai bilangan antara 0 dan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_H=|α|² dan P_V=|β|², dengan |α|²+|β|²=1; untuk |ψ⟩=(|H⟩+i|V⟩)/√2, langkah 1: hitung |α|²=|1/√2|²=1/2; langkah 2: hitung |β|²=|i/√2|²=1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: foton berada pada keadaan (√3/2)|H⟩+(1/2)|V⟩, sehingga peluang mengukur H adalah 3/4=0,75 dan V adalah 1/4=0,25; latihan: pada keadaan dual-rail (|1,0⟩+|0,1⟩)/√2, berapa peluang deteksi di rel kedua? (Jawaban: 1/2=0,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada representasi basis dan peluang ukur, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 9B yang membahas pemisahan waktu kedatangan, lalu menggunakan transformasi optika pada 9C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap fase relatif antara α dan β selalu dapat diabaikan, padahal fase itu memengaruhi hasil pengukuran pada basis lain.</p>
  </details>
  <details>
  <summary><h3>B. Pengkodean time-bin untuk transmisi serat optik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan qubit yang dibedakan oleh dua waktu kedatangan, yaitu bin awal dan bin akhir, serta kaitannya dengan waktu tempuh di serat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selang waktu tempuh cahaya dalam serat dari panjang serat dan indeks bias grup.</p>
  <h4>Poin bahasan</h4><p>Pada pengkodean time-bin, |E⟩ dan |L⟩ menyatakan satu foton pada bin waktu awal dan akhir, sedangkan superposisinya dapat ditulis α|E⟩+β|L⟩. Waktu tempuh pulsa sepanjang serat bergantung pada indeks bias grup n_g, sehingga panjang lintasan dan selang waktu antarbin perlu diperhitungkan dalam rancangan transmisi. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>|E⟩ adalah bin awal dan |L⟩ adalah bin akhir; L adalah panjang serat dalam meter (m); n_g adalah indeks bias grup tak berdimensi; c=299.792.458 m/s adalah laju cahaya di vakum; Δt adalah waktu tempuh dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt=n_gL/c; untuk L=50.000 m dan n_g=1,468, langkah 1: kalikan n_gL=73.400 m; langkah 2: bagi 73.400 m dengan 299.792.458 m/s sehingga Δt=0,00024484 s=244,84 µs.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pulsa menempuh serat sepanjang 50 km dengan n_g=1,468, sehingga waktu tempuh satu arah adalah 244,84 µs; latihan: berapa waktu tempuh satu arah pada 10 km dengan indeks yang sama? (Jawaban: 48,97 µs).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada representasi time-bin dan estimasi waktu tempuh, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A memperkenalkan basis keadaan foton yang menjadi analogi bagi |E⟩ dan |L⟩, sedangkan 9C membahas elemen optik untuk mentransformasikan keadaan tersebut.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai indeks bias fase sebagai pengganti indeks bias grup saat menghitung waktu tempuh pulsa.</p>
  </details>
  <details>
  <summary><h3>C. Elemen optika linear</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan peran beam splitter, penggeser fase, dan wave plate sebagai transformasi linear atas mode lintasan atau polarisasi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan peluang keluaran beam splitter seimbang dan perubahan fase akibat beda panjang lintasan tertentu.</p>
  <h4>Poin bahasan</h4><p>Beam splitter seimbang mencampurkan dua mode dengan amplitudo kompleks dan mempertahankan normalisasi keadaan, sedangkan penggeser fase memberi faktor e^{iφ} pada mode yang dilewatinya. Wave plate mengubah polarisasi melalui beda fase antara sumbu cepat dan lambat, sehingga efeknya bergantung pada sudut orientasi pelat terhadap basis polarisasi. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Beam splitter adalah pembagi amplitudo optik; phase shifter adalah penggeser fase φ dalam radian; wave plate adalah pelat penunda fase; λ adalah panjang gelombang dalam meter; ΔL adalah beda lintasan optik dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ=2πΔL/λ; untuk ΔL=λ/4, langkah 1: masukkan rasio ΔL/λ=1/4; langkah 2: hitung φ=2π(1/4)=π/2 rad.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: beda lintasan ΔL=387,5 nm untuk cahaya λ=1.550 nm menghasilkan φ=2π(387,5/1.550)=π/2 rad; pada beam splitter seimbang dengan satu foton masuk dari satu port, peluang tiap keluaran adalah 1/2; latihan: berapa fase jika ΔL=λ/2? (Jawaban: π rad).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada transformasi ideal elemen optika linear, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B memperkenalkan mode waktu yang dapat dicampurkan oleh elemen optik, sedangkan 9D membahas alasan keadaan foton optik relatif tidak peka terhadap eksitasi termal suhu ruang.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan fase amplitudo dengan peluang, karena peluang ditentukan oleh kuadrat modulus amplitudo.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan foton terhadap dekoherensi termal suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa energi foton optik jauh lebih besar daripada energi termal suhu ruang sehingga okupansi termal mode optik sangat kecil, tanpa menyamakan hal itu dengan kekebalan total terhadap gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan okupansi termal mode optik pada panjang gelombang tertentu menggunakan suhu dan konstanta fisika.</p>
  <h4>Poin bahasan</h4><p>Okupansi rata-rata termal mode bosonik pada frekuensi ν adalah 1/(e^{hν/(k_BT)}−1), sehingga mode optik pada suhu ruang memiliki okupansi termal amat rendah karena energi fotonnya besar dibandingkan k_BT. Rendahnya okupansi termal bukan berarti foton bebas dari dekoherensi, sebab kehilangan, hamburan, dan gangguan fase tetap dapat mengubah keadaan yang ditransmisikan. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>ν adalah frekuensi dalam hertz (Hz); h=6,62607015×10⁻³⁴ J·s adalah konstanta Planck; k_B=1,380649×10⁻²³ J/K adalah konstanta Boltzmann; T adalah suhu termodinamik dalam kelvin (K); n̄ adalah okupansi rata-rata tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>n̄=1/(e^{hν/(k_BT)}−1), dengan ν=c/λ; untuk λ=1.550 nm dan T=300 K, langkah 1: hitung x=hc/(λk_BT)≈30,96; langkah 2: hitung n̄=1/(e^{30,96}−1)≈3,6×10⁻¹⁴.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: mode pada λ=1.550 nm dan T=300 K memiliki okupansi termal rata-rata sekitar 3,6×10⁻¹⁴ foton per mode; latihan: jika eksponen hν/(k_BT)=20, berapa pendekatan n̄ untuk eksponen besar? (Jawaban: e⁻²⁰≈2,06×10⁻⁹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada okupansi termal mode optik, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C menjelaskan transformasi optik ideal, sedangkan 9E membahas keterbatasan lain yang tidak diatasi oleh rendahnya okupansi termal, yaitu lemahnya interaksi antarfoton.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyimpulkan bahwa okupansi termal yang rendah membuat foton kebal terhadap kehilangan atau hamburan.</p>
  </details>
  <details>
  <summary><h3>E. Lemahnya interaksi foton-foton</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bahwa foton umumnya tidak saling berinteraksi kuat secara langsung dalam medium optik biasa, sehingga operasi dua-foton deterministik sulit dicapai hanya dengan optika linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang transisi pada model kopling dua-keadaan sederhana dan menjelaskan dampak kopling lemah terhadap operasi fotonik.</p>
  <h4>Poin bahasan</h4><p>Dalam optika linear, beam splitter dan penggeser fase mentransformasikan mode tanpa menyediakan interaksi langsung yang kuat antara dua foton. Model kopling sederhana menunjukkan bahwa peluang transfer bergantung pada kekuatan kopling dan durasi interaksi, sehingga nilai kopling kecil menghasilkan peluang transfer yang kecil untuk waktu interaksi tetap. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>g adalah laju kopling dalam radian per sekon (rad/s); t adalah waktu interaksi dalam sekon (s); P adalah peluang transisi tak berdimensi; model Rabi dua-keadaan di sini mengasumsikan kopling konstan dan keadaan awal berada pada salah satu keadaan basis.</p>
  <h4>Rumus &amp; prosedur</h4><p>P=sin²(gt); untuk g=1,00×10⁶ rad/s dan t=1,00×10⁻⁹ s, langkah 1: hitung gt=1,00×10⁻³ rad; langkah 2: hitung P=sin²(0,001)≈9,9999967×10⁻⁷.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada model kopling dengan g=1,00×10⁶ rad/s selama 1,00 ns, peluang transisi sekitar 1,00×10⁻⁶; latihan: jika gt=0,010 rad, berapa pendekatan P untuk sudut kecil? (Jawaban: P≈(0,010)²=1,00×10⁻⁴).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada konsekuensi kualitatif dan model kopling sederhana, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D menunjukkan bahwa okupansi termal yang rendah tidak mengatasi kelemahan interaksi, dan pembahasan ini merangkum batas operasi dua-foton setelah 9A sampai 9D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menganggap interferensi dua foton pada beam splitter sebagai bukti adanya interaksi langsung antarfoton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Komputasi Kuantum Optika Linear (KLM dan MBQC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber, manipulasi, pengukuran, dan rugi foton dalam komputasi optika linear, tanpa menguraikan implementasi kode koreksi kesalahan Buku 11 atau kanal noise rinci Buku 15.</p>
  <details>
  <summary><h3>A. Sumber foton tunggal berbasis SPDC dan quantum dot</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan SPDC yang menghasilkan pasangan foton probabilistik dengan quantum dot yang dapat menghasilkan foton tunggal melalui emisi terpicu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah pasangan SPDC yang diharapkan dari probabilitas per pulsa dan jumlah pulsa yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Pada SPDC, pemompaan kristal nonlinier menghasilkan pasangan foton signal-idler, dan deteksi salah satunya dapat menandai keberadaan foton pasangannya; proses ini probabilistik serta dapat menghasilkan lebih dari satu pasangan. Quantum dot dapat dipacu untuk memancarkan foton satu per satu, dengan kemurnian sumber yang antara lain dinilai melalui korelasi intensitas orde kedua pada jeda nol. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>SPDC adalah spontaneous parametric down-conversion; quantum dot adalah titik kuantum semikonduktor; p ialah peluang menghasilkan satu pasangan per pulsa, N ialah jumlah pulsa, dan E[n] ialah jumlah pasangan harapan, semuanya tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E[n]=Np. Langkah 1: tentukan p dan N dalam satuan yang konsisten; langkah 2: kalikan N dengan p untuk memperoleh jumlah pasangan harapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=0,01 dan N=100.000 pulsa, E[n]=100.000×0,01=1.000 pasangan. Latihan: jika p=0,02 dan N=5.000, berapa pasangan yang diharapkan? (Jawaban: 100 pasangan.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada prinsip sumber dan statistik dasar emisi, bukan rancangan rinci rongga optik atau integrasi fabrikasi sumber.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mendahului 10B, yang menggunakan foton sebagai sumber daya dalam skema KLM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap pulsa SPDC menghasilkan tepat satu pasangan mengabaikan sifat probabilistik proses dan kemungkinan kejadian multipasangan.</p>
  </details>
  <details>
  <summary><h3>B. Skema KLM menggunakan pengukuran dan feed-forward</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana interferensi, ancilla, pengukuran, dan koreksi bersyarat memungkinkan gerbang efektif dalam skema KLM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah keberhasilan yang diharapkan untuk operasi nonlinear-sign kanonik dari jumlah percobaan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Skema Knill-Laflamme-Milburn (KLM) memanfaatkan foton ancilla, elemen optika linear, pengukuran jumlah foton, dan operasi feed-forward bersyarat pada hasil ukur. Pada operasi nonlinear-sign kanonik, peluang keberhasilan bersyarat adalah 1/4, sehingga hasil ukur yang gagal harus ditangani sebagai kegagalan heralded, bukan dianggap sebagai gerbang berhasil. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>KLM adalah skema komputasi kuantum optika linear; ancilla ialah sistem bantu; feed-forward ialah pemilihan operasi berikutnya berdasarkan hasil ukur; P_s ialah peluang keberhasilan dan N_s ialah jumlah keberhasilan harapan.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_s=N_trial P_s, dengan P_s=1/4 untuk operasi nonlinear-sign kanonik. Langkah 1: identifikasi N_trial dan P_s; langkah 2: kalikan keduanya untuk memperoleh N_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 1.000 percobaan independen dengan P_s=1/4, N_s=1.000×1/4=250 keberhasilan yang diharapkan. Latihan: berapa keberhasilan harapan dari 80 percobaan? (Jawaban: 20.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip KLM dan feed-forward, bukan optimasi rangkaian atau kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 10A dan mendahului 10C, yang menggunakan pengukuran sebagai dasar komputasi pada cluster state.</p>
  <h4>Kesalahan umum</h4><p>Menyebut KLM sepenuhnya deterministik mengabaikan bahwa operasi nonlinear-sign kanonik hanya berhasil pada sebagian hasil pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Cluster state dan komputasi kuantum berbasis pengukuran (MBQC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan cluster state sebagai keadaan terjerat dan pengukuran adaptif sebagai mekanisme pelaksanaan komputasi MBQC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan operator stabilizer sebuah simpul cluster dari simpul tetangganya pada graf yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Cluster state pada graf memiliki stabilizer simpul K_i=X_i∏_{j∈N(i)}Z_j, dengan N(i) himpunan tetangga simpul i. Dalam MBQC, pengukuran pada basis yang dipilih mengonsumsi keadaan terjerat dan hasilnya dapat menentukan basis pengukuran berikutnya serta koreksi Pauli keluaran. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>MBQC adalah measurement-based quantum computation; X_i dan Z_i ialah operator Pauli pada qubit i; N(i) ialah himpunan simpul yang bertetangga dengan i; K_i ialah operator stabilizer, semuanya tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>K_i=X_i∏_{j∈N(i)}Z_j. Langkah 1: catat semua tetangga i pada graf; langkah 2: tulis X pada i dan Z pada setiap tetangganya, lalu kalikan operator tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika simpul 2 bertetangga hanya dengan simpul 1 dan 3, maka K_2=X_2Z_1Z_3. Latihan: jika simpul 4 bertetangga hanya dengan simpul 3, tuliskan K_4. (Jawaban: K_4=X_4Z_3.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada struktur cluster dan prinsip pengukuran MBQC, bukan sintesis cluster besar atau implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 10B dan mendahului 10D, yang membahas deteksi foton untuk pembacaan hasil eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor Z pada tetangga simpul dari K_i menghasilkan operator stabilizer yang tidak sesuai dengan graf cluster.</p>
  </details>
  <details>
  <summary><h3>D. Detektor foton tunggal superkonduktor (SNSPD)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip deteksi SNSPD dan besaran kinerja yang relevan bagi pembacaan foton dalam eksperimen optika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah klik terdeteksi yang diharapkan dari efisiensi deteksi dan jumlah foton datang.</p>
  <h4>Poin bahasan</h4><p>SNSPD adalah superconducting nanowire single-photon detector; foton yang diserap kawat superkonduktor dapat memicu pulsa resistif yang dibaca sebagai klik. Efisiensi deteksi, laju hitung gelap, dan waktu pemulihan merupakan besaran penting, sedangkan efisiensi sendiri adalah rasio jumlah foton terdeteksi terhadap jumlah foton datang. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>SNSPD ialah detektor foton tunggal berbasis nanokawat superkonduktor; η ialah efisiensi deteksi tanpa satuan; N_in ialah jumlah foton datang dan N_det ialah jumlah deteksi, keduanya berupa cacah.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_det=ηN_in. Langkah 1: ubah efisiensi persen menjadi pecahan desimal; langkah 2: kalikan pecahan itu dengan N_in untuk memperoleh cacah deteksi harapan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika η=0,80 dan 500 foton datang, N_det=0,80×500=400 deteksi harapan. Latihan: berapa deteksi harapan untuk 250 foton dan η=0,60? (Jawaban: 150 deteksi.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip kerja dan metrik dasar SNSPD, bukan desain fabrikasi nanokawat atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 10C dan mendahului 10E, yang membahas akibat rugi foton pada keseluruhan rangkaian optik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan efisiensi deteksi dengan probabilitas klik per pulsa tanpa memperhitungkan jumlah foton yang datang dapat menghasilkan estimasi cacah yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan rugi optik (photon loss) sebagai sumber error utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah bagaimana atenuasi optik menurunkan peluang foton tiba dan memengaruhi peluang deteksi pada rangkaian fotonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang deteksi setelah atenuasi dalam desibel dan efisiensi detektor diketahui.</p>
  <h4>Poin bahasan</h4><p>Rugi optik mengurangi peluang foton mencapai tahap berikutnya dan dapat menyebabkan kehilangan informasi atau kegagalan heralded dalam pemrosesan fotonik. Untuk rugi L desibel, transmisi intensitas adalah T=10^{-L/10}; jika efisiensi detektor η dan peluang foton awal p_0 diketahui, peluang deteksi adalah p_det=p_0Tη. (Nielsen &amp; Chuang, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>L ialah rugi optik dalam desibel (dB); T ialah transmisi tanpa satuan; p_0 ialah peluang foton tersedia sebelum rugi; η ialah efisiensi detektor; p_det ialah peluang deteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_det=p_0η10^{-L/10}. Langkah 1: hitung T=10^{-L/10}; langkah 2: kalikan p_0, η, dan T untuk memperoleh p_det.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan p_0=0,90, η=0,80, dan L=3 dB, T=10^{-0,3}=0,5011872336 dan p_det=0,90×0,80×0,5011872336=0,3608548082, atau sekitar 36,09%. Latihan: untuk p_0=1, η=0,50, dan L=10 dB, berapa p_det? (Jawaban: 0,05 atau 5%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penanganan rugi pada transmisi dan peluang deteksi, bukan implementasi kode koreksi kesalahan Buku 11 atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 10D dengan menggabungkan efisiensi detektor dan rugi sepanjang lintasan optik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 10^{-L/20} untuk rugi daya atau intensitas, alih-alih 10^{-L/10}, menghasilkan transmisi yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Qubit Spin pada Quantum Dot Silikon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan, pengendalian, pembacaan, dan prospek integrasi qubit spin elektron pada quantum dot silikon, tanpa menguraikan detail desain fabrikasi atau kinerja perangkat tertentu.</p>
  <details>
  <summary><h3>A. Kurungan elektron tunggal pada antarmuka Si/SiGe atau Si-MOS</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan quantum dot yang menahan satu elektron melalui gerbang elektrostatik pada antarmuka Si/SiGe atau Si-MOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi pengisian dari kapasitansi dot dan menjelaskan syarat kualitatif agar dot berisi satu elektron.</p>
  <h4>Poin bahasan</h4><p>Tegangan pada gerbang membentuk sumur potensial elektrostatik yang membatasi elektron dekat antarmuka Si/SiGe atau Si-MOS. Dalam model energi pengisian sederhana, biaya energi untuk menambah satu elektron ditentukan oleh kapasitansi total dot, sedangkan jumlah elektron aktual juga bergantung pada tegangan gerbang dan lingkungan perangkat (Sakurai &amp; Napolitano, 2020, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Quantum dot adalah daerah berukuran nanometer yang membatasi pembawa muatan; Si/SiGe adalah antarmuka silikon dan silikon-germanium; MOS adalah metal-oxide-semiconductor; e = 1,602176634 × 10⁻¹⁹ C; C adalah kapasitansi total dalam farad; E_C adalah energi pengisian dalam joule atau elektronvolt.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_C = e²/(2C). Langkah 1: masukkan kapasitansi C dalam farad dan muatan elementer e dalam coulomb. Langkah 2: hitung E_C dalam joule, lalu bagi dengan 1,602176634 × 10⁻¹⁹ J/eV untuk memperoleh elektronvolt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk C = 10 aF = 1,0 × 10⁻¹⁷ F, E_C = (1,602176634 × 10⁻¹⁹ C)²/[2(1,0 × 10⁻¹⁷ F)] = 1,2835 × 10⁻²¹ J = 0,00801 eV = 8,01 meV. Latihan: jika C = 20 aF, berapa E_C? (Jawaban: 4,00 meV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas simulasi profil potensial atomistik, proses fabrikasi rinci, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab A mengenalkan elektron yang dikurung sebagai dasar subbab B tentang pemisahan tingkat spin oleh medan magnet.</p>
  <h4>Kesalahan umum</h4><p>Energi pengisian E_C bukan otomatis sama dengan energi orbital, sehingga keduanya tidak boleh dipertukarkan saat menafsirkan spektrum dot.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Zeeman tingkat spin |up⟩ dan |down⟩ dalam medan B</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan energi dua orientasi spin elektron akibat medan magnet eksternal pada quantum dot silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pemisahan Zeeman dalam elektronvolt dan mengidentifikasi parameter yang menentukan besar pemisahannya.</p>
  <h4>Poin bahasan</h4><p>Untuk spin elektron dengan faktor-g efektif g, medan magnet B menghasilkan pemisahan energi Zeeman sebesar |g|μ_BB. Nilai faktor-g efektif silikon dapat bergantung pada orientasi medan dan lingkungan perangkat, sehingga perhitungan harus menyatakan nilai g yang diasumsikan (Sakurai &amp; Napolitano, 2020, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>|up⟩ dan |down⟩ menyatakan dua proyeksi spin pada sumbu kuantisasi; B adalah besar medan magnet dalam tesla (T); g adalah faktor-g tak berdimensi; μ_B = 9,2740100783 × 10⁻²⁴ J/T = 5,7883818060 × 10⁻⁵ eV/T adalah magneton Bohr; ΔE_Z adalah pemisahan Zeeman dalam joule atau elektronvolt.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔE_Z = |g|μ_BB. Langkah 1: kalikan |g|, μ_B dalam J/T, dan B dalam T untuk memperoleh joule. Langkah 2: bagi hasilnya dengan 1,602176634 × 10⁻¹⁹ J/eV untuk mengubahnya menjadi elektronvolt.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan |g| = 2,00 dan B = 0,500 T, ΔE_Z = 2,00 × 5,7883818060 × 10⁻⁵ eV/T × 0,500 T = 5,7883818060 × 10⁻⁵ eV = 57,8838 μeV. Latihan: untuk nilai g dan B yang sama, berapa ΔE_Z jika B = 1,00 T? (Jawaban: 115,768 μeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemisahan energi Zeeman saja, bukan dinamika kontrol pulsa, waktu relaksasi spin, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab B menetapkan dua tingkat spin yang menjadi dasar pembacaan spin pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Untuk elektron, pemisahan Zeeman adalah besar positif |g|μ_BB, sedangkan tanda energi masing-masing keadaan bergantung pada konvensi Hamiltonian dan sumbu kuantisasi.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran singlet-triplet melalui Pauli spin blockade</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara konfigurasi singlet dan triplet menghasilkan perbedaan arus yang dapat digunakan untuk membaca keadaan spin dua elektron bertetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan keadaan singlet dan triplet serta menentukan konfigurasi yang terhalang oleh aturan seleksi Pauli dalam skenario pengukuran dasar.</p>
  <h4>Poin bahasan</h4><p>Keadaan singlet dua spin adalah kombinasi antisimetri, sedangkan keadaan triplet memiliki simetri spin yang berbeda dan dapat menghambat transisi ke konfigurasi dua elektron pada dot yang sama. Pauli spin blockade memanfaatkan perbedaan laju transisi tersebut untuk mengubah informasi spin menjadi sinyal transport listrik, dengan hasil yang bergantung pada diagram energi dan kondisi detuning perangkat (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan singlet S = (|up down⟩ − |down up⟩ )/√2 memiliki spin total S = 0; keadaan triplet mencakup T₀ = (|up down⟩ + |down up⟩ )/√2 dan T± = |up up di atas , |down down di atas  dengan S = 1; detuning ε adalah perbedaan energi konfigurasi dalam joule atau elektronvolt; Pauli spin blockade adalah penekanan transisi transport akibat aturan seleksi spin dan prinsip eksklusi Pauli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua spin 1/2, S² = S(S+1)ℏ². Langkah 1: masukkan S = 0 untuk singlet sehingga S² = 0. Langkah 2: masukkan S = 1 untuk triplet sehingga S² = 2ℏ² dan bedakan kanal transisi berdasarkan spin total serta okupansi orbital.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk singlet, S² = 0(0+1)ℏ² = 0; untuk triplet, S² = 1(1+1)ℏ² = 2ℏ². Jadi, bila konfigurasi triplet tidak dapat bertransisi ke keadaan dua elektron pada orbital yang sama karena larangan Pauli, arus terhambat. Latihan: berapa nilai S² untuk triplet? (Jawaban: 2ℏ²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pembacaan melalui blockade, bukan rangkaian penguat arus, kalibrasi perangkat, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab C menggunakan tingkat spin dari subbab B dan mengantar pembahasan integrasi perangkat pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Pauli spin blockade bukan berarti semua keadaan triplet selalu terblokir, sebab transisi yang diizinkan bergantung pada konfigurasi orbital, detuning, dan jalur transport.</p>
  </details>
  <details>
  <summary><h3>D. Kompatibilitas dengan teknologi fabrikasi CMOS industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alasan proses silikon dan konsep gerbang elektrostatik berpotensi memanfaatkan infrastruktur fabrikasi yang beririsan dengan CMOS, tanpa menyamakan perangkat riset dengan produksi CMOS siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kompatibilitas material dan proses secara konseptual dari bukti bahwa suatu teknologi telah memenuhi kualifikasi produksi industri.</p>
  <h4>Poin bahasan</h4><p>Silikon merupakan material utama dalam industri CMOS, dan gerbang elektrostatik pada dot silikon memakai konsep pengendalian muatan yang sejalan secara umum dengan teknologi semikonduktor. Namun, kesesuaian bahan dasar tidak dengan sendirinya membuktikan kompatibilitas penuh dengan alur proses, toleransi, yield, atau kualifikasi produksi industri (Shankar, 1994, Ch. 14).</p>
  <h4>Definisi &amp; notasi</h4><p>CMOS adalah complementary metal-oxide-semiconductor; yield adalah fraksi perangkat yang memenuhi kriteria fungsi dari seluruh perangkat yang diproduksi; pitch adalah jarak pusat-ke-pusat elemen berulang dalam meter atau nanometer; kompatibilitas proses berarti kesesuaian material, suhu, kontaminasi, dan langkah proses dengan alur fabrikasi yang dituju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Y = N_lulus/N_total. Langkah 1: hitung perangkat yang memenuhi kriteria fungsi, N_lulus, dan jumlah perangkat yang diuji, N_total. Langkah 2: bagi N_lulus dengan N_total dan kalikan 100% untuk memperoleh yield persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 920 dari 1.000 perangkat uji memenuhi kriteria yang ditetapkan, Y = 920/1.000 = 0,92 = 92%. Latihan: jika 475 dari 500 perangkat lulus, berapa yield? (Jawaban: 95%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kompatibilitas secara konseptual dan metrik yield, bukan resep proses fabrikasi, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab D menilai kemungkinan integrasi manufaktur yang menjadi konteks bagi estimasi kepadatan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan silikon sebagai bahan dasar tidak cukup untuk menyebut perangkat quantum dot kompatibel penuh dengan CMOS industri tanpa bukti kesesuaian seluruh alur proses dan kualifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Potensi kepadatan jutaan qubit dalam ukuran chip kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi geometris ideal jumlah situs qubit dalam area chip dan pembatasan klaim kepadatan oleh kebutuhan perangkat pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas atas jumlah situs dari luas chip dan luas rata-rata per situs serta menjelaskan mengapa angka itu bukan jumlah qubit operasional terjamin.</p>
  <h4>Poin bahasan</h4><p>Dimensi dot yang kecil memungkinkan estimasi geometris jumlah situs yang besar dalam area chip terbatas. Estimasi berbasis luas hanya merupakan batas ideal karena tidak otomatis memasukkan jalur gerbang, pembacaan, kontrol, pemisahan komponen, atau batasan manufaktur (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>A_chip adalah luas chip dalam m²; a_situs adalah luas rata-rata yang dialokasikan per situs dalam m² per situs; N_ideal adalah jumlah situs geometris tak berdimensi; qubit operasional adalah situs yang dapat dikendalikan dan dibaca sesuai kriteria sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_ideal = A_chip/a_situs. Langkah 1: ubah luas chip dan luas per situs ke satuan yang sama. Langkah 2: bagi luas chip dengan luas per situs dan tafsirkan hasil sebagai batas geometris ideal, bukan jumlah qubit operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk chip 1 cm² = 1 × 10⁻⁴ m² dan alokasi ideal 100 μm² = 1 × 10⁻¹⁰ m² per situs, N_ideal = (1 × 10⁻⁴ m²)/(1 × 10⁻¹⁰ m²/situs) = 1.000.000 situs. Latihan: berapa situs ideal pada 0,5 cm² dengan alokasi yang sama? (Jawaban: 500.000 situs).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi estimasi geometris kepadatan, bukan rancangan tata letak atau hitungan qubit yang berfungsi setelah overhead, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab E merangkum konsekuensi skala dari kurungan elektron pada subbab A dan kompatibilitas integrasi yang dibahas pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah situs geometris dengan jumlah qubit operasional mengabaikan luas dan sumber daya yang dibutuhkan untuk kontrol, pembacaan, serta komponen pendukung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Platform Alternatif: Atom Netral dan Pusat NV Berlian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan susunan atom netral yang dikendalikan cahaya, gerbang berbasis interaksi Rydberg, dan pusat NV sebagai platform komputasi atau sensor, tanpa menguraikan rancangan perangkat eksperimen secara lengkap.</p>
  <details>
  <summary><h3>A. Susunan atom netral Rubidium/Stronsium dalam optical tweezers</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penjebakan dan pengaturan posisi atom Rb atau Sr secara individual dengan berkas laser terfokus, serta perbedaan tingkat energi yang relevan bagi kendali kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang bentangan susunan linear dari jumlah atom dan jarak antartweezer serta membedakan satuan panjang dari frekuensi transisi.</p>
  <h4>Poin bahasan</h4><p>Optical tweezers membentuk perangkap dipol optik yang posisinya dapat diatur untuk menyusun atom tunggal dalam geometri tertentu. Rubidium-87 memiliki pemisahan hiperhalus keadaan dasar sekitar 6,835 GHz, sedangkan stronsium memiliki transisi optik jam pada panjang gelombang sekitar 698 nm; keduanya tidak boleh dianggap sebagai tingkat energi yang sama. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah atom tanpa satuan; a adalah jarak antartweezer dalam meter (m); L adalah bentangan antara pusat tweezer pertama dan terakhir dalam meter (m); optical tweezer berarti perangkap atom yang dibentuk berkas laser terfokus.</p>
  <h4>Rumus &amp; prosedur</h4><p>L=(N−1)a. Langkah 1: hitung sela antartweezer, N−1; langkah 2: kalikan jumlah sela dengan a untuk memperoleh L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N=10 atom dengan jarak antartweezer a=5,0 µm, L=(10−1)(5,0 µm)=45 µm. Latihan: berapa bentangan 8 atom dengan jarak 4,0 µm? (Jawaban: 28 µm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada geometri susunan dan perbedaan tingkat energi dasar Rb/Sr, bukan prosedur pemuatan atom, desain perangkap rinci, atau implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar bagi subbab B karena posisi atom menentukan jarak yang memengaruhi interaksi Rydberg.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan jumlah atom dengan jarak antartweezer, alih-alih jumlah sela N−1, menghasilkan bentangan yang terlalu besar satu jarak.</p>
  </details>
  <details>
  <summary><h3>B. Gerbang dua qubit berbasis interaksi blokade Rydberg</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara interaksi kuat antara atom tereksitasi ke keadaan Rydberg mencegah eksitasi serentak dan memungkinkan gerbang dua qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai rasio frekuensi Rabi terhadap frekuensi blokade untuk memperkirakan skala kebocoran dalam pendekatan perturbatif.</p>
  <h4>Poin bahasan</h4><p>Dalam rejim blokade, energi interaksi dua atom Rydberg membuat eksitasi atom kedua tidak resonan ketika atom pertama telah tereksitasi. Untuk rasio kecil, peluang eksitasi ganda dapat diperkirakan berskala kuadrat terhadap rasio frekuensi Rabi dan frekuensi blokade; pendekatan ini bukan model lengkap galat gerbang. (Nielsen &amp; Chuang, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Ω adalah frekuensi Rabi sudut dalam rad s⁻¹; B=V/ℏ adalah frekuensi blokade sudut dalam rad s⁻¹, dengan V energi interaksi dalam joule dan ℏ konstanta Planck tereduksi dalam J s; P₂ adalah peluang eksitasi ganda tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P₂≈(Ω/B)² untuk Ω≪B. Langkah 1: samakan jenis frekuensi, misalnya keduanya dinyatakan sebagai Ω/2π dan B/2π; langkah 2: hitung rasionya lalu kuadratkan untuk memperoleh perkiraan P₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Ω/2π=1 MHz dan B/2π=100 MHz, maka P₂≈(1/100)²=0,0001=0,01%. Latihan: jika rasionya 1/20, berapa P₂ menurut pendekatan ini? (Jawaban: 0,0025=0,25%.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya mencakup mekanisme blokade dan perkiraan perturbatif, bukan urutan pulsa gerbang tertentu, optimasi kendali, implementasi kode koreksi kesalahan Buku 11, maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab B menerapkan susunan atom pada subbab A, sedangkan subbab C beralih dari atom netral ke cacat spin dalam berlian.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan frekuensi Rabi dalam Hz langsung dengan frekuensi blokade dalam rad s⁻¹ tanpa mengubah konvensi satuannya membuat rasio tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>C. Pusat warna NV (Nitrogen-Vacancy) berlian pada suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pusat NV sebagai cacat kisi berlian yang memiliki spin elektronik terukur secara optik dan resonansi gelombang mikro pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran frekuensi resonansi akibat medan magnet sepanjang sumbu NV menggunakan faktor giromagnetik yang dinyatakan dalam Hz per tesla.</p>
  <h4>Poin bahasan</h4><p>Keadaan dasar spin elektronik pusat NV memiliki pemisahan medan nol sekitar 2,87 GHz pada suhu ruang. Medan magnet menggeser frekuensi transisi spin secara Zeeman, dengan respons bergantung pada orientasi medan terhadap sumbu NV. (Sakurai &amp; Napolitano, 2020, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Pusat NV adalah cacat berlian yang terdiri atas atom nitrogen dan kekosongan kisi bersebelahan; f adalah frekuensi dalam hertz (Hz); B∥ adalah komponen medan magnet sepanjang sumbu NV dalam tesla (T); γf≈28,024 GHz/T adalah faktor giromagnetik elektron dalam konvensi frekuensi biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δf=γf B∥. Langkah 1: nyatakan B∥ dalam tesla; langkah 2: kalikan dengan γf untuk memperoleh pergeseran dalam hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk B∥=1,00 µT=1,00×10⁻⁶ T, Δf=(28,024×10⁹ Hz/T)(1,00×10⁻⁶ T)=28,024 kHz. Latihan: berapa pergeseran untuk 2,00 µT sepanjang sumbu NV? (Jawaban: 56,048 kHz.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada struktur spin dan pergeseran Zeeman dasar pusat NV suhu ruang, bukan fabrikasi berlian, pembacaan optik terperinci, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab C memperkenalkan platform sensor yang dianalisis untuk magnetometri pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai 2,87 GHz sebagai faktor giromagnetik keliru karena angka itu adalah pemisahan medan nol, bukan perubahan frekuensi per satuan medan magnet.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan NV untuk sensor kuantum magnetometri presisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara koherensi spin, jumlah pusat NV, dan batas sensitivitas magnetometri pada model ideal berbatas derau tembakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sensitivitas ideal dari waktu koherensi dan faktor giromagnetik serta menyatakan hasil dalam T/√Hz.</p>
  <h4>Poin bahasan</h4><p>Pusat NV memungkinkan pengukuran medan magnet melalui perubahan fase spin yang dibaca secara optik, dan dapat beroperasi pada suhu ruang. Dalam model ideal satu pusat dengan derau tembakan, sensitivitas membaik ketika faktor giromagnetik atau akar waktu koherensi meningkat, tetapi sensitivitas praktis juga dipengaruhi kontras, efisiensi pembacaan, dan derau eksperimen. (Sakurai &amp; Napolitano, 2020, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>η adalah sensitivitas medan magnet dalam T/√Hz; γf adalah faktor giromagnetik dalam Hz/T; T₂ adalah waktu koherensi efektif dalam sekon (s); model ideal memakai η≈1/(γf√T₂) untuk satu NV dan protokol pengukuran yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>η≈1/(γf√T₂). Langkah 1: ubah T₂ ke sekon dan hitung √T₂; langkah 2: kalikan γf dengan √T₂ lalu ambil kebalikannya untuk memperoleh η.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan γf=28,024×10⁹ Hz/T dan T₂=1,00 ms=1,00×10⁻³ s, η≈1/[28,024×10⁹×√(1,00×10⁻³)]=1,128×10⁻⁹ T/√Hz, atau 1,128 nT/√Hz. Latihan: jika T₂=4,00 ms dengan γf tetap, berapa sensitivitas idealnya? (Jawaban: 0,564 nT/√Hz.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya membahas skala sensitivitas ideal dan alasan NV berguna untuk magnetometri, bukan rancangan sensor lengkap, rekayasa derau, implementasi kode koreksi kesalahan Buku 11, atau kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab D menilai manfaat sensor yang diperkenalkan pada subbab C sebelum perbandingan lintas platform pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai η ideal sebagai sensitivitas terjamin perangkat nyata mengabaikan kontras pembacaan, efisiensi deteksi, dan waktu koherensi efektif.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kematangan teknologi tiap platform</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan kematangan atom netral Rb/Sr, gerbang Rydberg, dan pusat NV berdasarkan fungsi utama, kendali, serta jenis tolok ukur yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan tiga platform menurut sasaran utama komputasi atau sensor dan membedakan tolok ukur yang tidak dapat dibandingkan langsung.</p>
  <h4>Poin bahasan</h4><p>Atom netral dan gerbang Rydberg ditelaah terutama sebagai kandidat pemrosesan kuantum yang memerlukan kendali keadaan serta operasi dua qubit, sedangkan pusat NV telah dikenal luas sebagai sistem spin yang juga digunakan untuk penginderaan magnetik. Kematangan harus dinilai menurut sasaran pemakaian dan tolok ukur masing-masing, misalnya keterulangan operasi gerbang untuk komputasi atau sensitivitas medan untuk sensor, bukan dengan satu angka tunggal yang mencampur fungsi berbeda. (Nielsen &amp; Chuang, 2010, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fidelitas operasi tanpa satuan; η adalah sensitivitas sensor dalam T/√Hz; kematangan teknologi di sini berarti tingkat kesiapan terhadap fungsi sasaran yang dinilai melalui tolok ukur relevan, bukan satuan SI atau peringkat universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>F̄=(ΣᵢFᵢ)/n untuk rerata fidelitas n operasi yang sejenis dan diukur dengan protokol sebanding. Langkah 1: pilih operasi sejenis dan data dengan protokol sebanding; langkah 2: jumlahkan fidelitas lalu bagi dengan n, tanpa mencampur hasil itu dengan η sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tiga pengukuran fidelitas gerbang dua qubit sejenis menghasilkan 0,990; 0,992; dan 0,994, maka F̄=(0,990+0,992+0,994)/3=0,992 atau 99,2%. Latihan: jika hasilnya 0,980; 0,990; dan 1,000, berapa F̄? (Jawaban: 0,990 atau 99,0%.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan membandingkan tujuan dan tolok ukur secara konseptual, bukan menetapkan peringkat universal atau membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab E merangkum platform pada subbab A dan B serta sensor pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan fidelitas gerbang komputasi secara langsung dengan sensitivitas magnetometri tanpa membedakan besaran, satuan, dan sasaran teknologinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Benchmarking dan Metrik Perbandingan Hardware</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kinerja hardware kuantum melalui metrik benchmark, batas kedalaman akibat koherensi, serta biaya yang ditimbulkan oleh topologi konektivitas.</p>
  <details>
  <summary><h3>A. Quantum Volume (QV) dan faktor kedalaman sirkuit efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan QV sebagai ukuran gabungan lebar dan kedalaman sirkuit yang dapat dijalankan dengan keberhasilan memadai, bukan sebagai ukuran kecepatan prosesor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan QV dari ukuran sirkuit persegi terbesar yang memenuhi ambang keluaran heavy-output lebih dari dua pertiga.</p>
  <h4>Poin bahasan</h4><p>Benchmark QV menjalankan sirkuit acak dengan lebar dan kedalaman sama, lalu memeriksa proporsi keluaran yang probabilitas idealnya berada di atas median distribusi ideal. Faktor kedalaman efektif membatasi penilaian pada sirkuit yang masih dapat dieksekusi dengan fidelitas memadai, sehingga lebar saja tidak menentukan QV (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>QV adalah 2^m, dengan m lebar terbesar dalam jumlah qubit pada sirkuit persegi berukuran m × m yang lolos kriteria heavy-output; proporsi keluaran dan m tidak berdimensi, sedangkan kedalaman dinyatakan dalam lapisan gerbang.</p>
  <h4>Rumus &amp; prosedur</h4><p>QV = 2^m, dengan m = maksimum lebar sirkuit persegi yang proporsi heavy-output-nya lebih besar dari 2/3. Langkah 1: tentukan m dan ukur proporsi heavy-output untuk sirkuit m × m. Langkah 2: jika ambang terpenuhi, hitung 2^m dan bandingkan dengan kandidat ukuran yang lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sirkuit 4 × 4 menghasilkan proporsi heavy-output 0,70, sehingga 0,70 lebih besar dari 2/3 dan QV = 2^4 = 16. Jawaban: QV yang dilaporkan adalah 16 jika ukuran 4 merupakan ukuran terbesar yang lolos. Latihan: jika ukuran terbesar yang lolos adalah 5, berapa QV? (Jawaban: 2^5 = 32.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada definisi dan interpretasi QV, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar perbandingan throughput pada 13B dan mengantar pembaca dari kapasitas sirkuit ke kecepatan eksekusi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan QV dengan jumlah qubit fisik, padahal nilainya ditentukan oleh ukuran sirkuit persegi terbesar yang lolos kriteria benchmark.</p>
  </details>
  <details>
  <summary><h3>B. CLOPS (Circuit Layer Operations Per Second) untuk kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas CLOPS sebagai laju pemrosesan lapisan sirkuit dalam benchmark yang melibatkan rangkaian sirkuit terparameterisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung CLOPS dari jumlah lapisan yang dieksekusi dan waktu benchmark dalam satuan detik.</p>
  <h4>Poin bahasan</h4><p>CLOPS menyatakan jumlah circuit layer operations yang diproses per detik dalam beban benchmark yang ditentukan, sehingga nilainya bergantung pada definisi beban dan prosedur pengukuran. CLOPS mengukur throughput eksekusi, bukan fidelitas hasil atau ukuran sirkuit terbesar yang berhasil, sehingga harus dibaca bersama metrik kualitas seperti QV (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>CLOPS adalah circuit layer operations per second; L adalah jumlah lapisan sirkuit yang dihitung, N adalah jumlah sirkuit, dan t adalah waktu eksekusi dalam sekon (s), sehingga CLOPS = NL/t dengan satuan lapisan per sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>CLOPS = NL/t. Langkah 1: hitung total lapisan sebagai NL. Langkah 2: bagi total lapisan itu dengan waktu t dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1.000 sirkuit masing-masing memiliki 20 lapisan dan seluruh beban selesai dalam 2 s; totalnya 1.000 × 20 = 20.000 lapisan, sehingga CLOPS = 20.000/2 = 10.000 lapisan per sekon. Jawaban: laju benchmark adalah 10.000 CLOPS. Latihan: 500 sirkuit berlapis 10 selesai dalam 1 s, berapa CLOPS? (Jawaban: 500 × 10/1 = 5.000 CLOPS.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada throughput lapisan sesuai beban yang dinyatakan, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 13A memperkenalkan kapasitas sirkuit, sedangkan subbab ini mengukur kecepatannya dan 13C membahas mutu hasil benchmark.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah membandingkan angka CLOPS tanpa memastikan beban sirkuit dan aturan penghitungan lapisannya sama.</p>
  </details>
  <details>
  <summary><h3>C. Cross-Entropy Benchmarking (XEB) dan Randomized Benchmarking</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan XEB yang menguji kesesuaian sampel dengan probabilitas ideal dari randomized benchmarking yang mengestimasi peluruhan fidelitas rangkaian gerbang acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung linear XEB dari probabilitas ideal rata-rata dan estimasi galat per Clifford dari parameter peluruhan RB untuk qubit tunggal.</p>
  <h4>Poin bahasan</h4><p>Linear XEB untuk n qubit dihitung dari probabilitas ideal keluaran yang benar-benar tersampel, sedangkan randomized benchmarking mengukur perubahan probabilitas survival terhadap panjang rangkaian acak. Untuk model RB P(m) = A p^m + B, p adalah parameter peluruhan dan untuk qubit tunggal galat per Clifford terestimasi sebagai (1 − p)/2, dengan asumsi model RB yang sesuai (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah qubit; x_i adalah keluaran sampel; p_U(x_i) adalah probabilitas ideal keluaran tersebut; m adalah jumlah Clifford; A dan B adalah parameter SPAM pada model; p adalah parameter peluruhan tak berdimensi; linear XEB dan galat per Clifford juga tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_XEB = 2^n (rata-rata p_U(x_i)) − 1; untuk RB, P(m) = A p^m + B dan r_C = (1 − p)/2 untuk qubit tunggal. Langkah 1: hitung rata-rata probabilitas ideal sampel, lalu substitusikan n dan rata-rata itu ke rumus XEB. Langkah 2: ambil p dari peluruhan RB, lalu substitusikan ke rumus r_C dengan dimensi sistem yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus XEB: untuk n = 2 dan probabilitas ideal rata-rata sampel 0,40, F_XEB = 2^2 × 0,40 − 1 = 0,60. Kasus RB qubit tunggal: jika p = 0,99, r_C = (1 − 0,99)/2 = 0,005 atau 0,5%. Jawaban: linear XEB 0,60 dan estimasi galat per Clifford 0,005. Latihan: untuk n = 1 dan probabilitas ideal rata-rata 0,70, berapa linear XEB? (Jawaban: 2 × 0,70 − 1 = 0,40.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada rumus dan interpretasi dasar XEB serta RB, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 13B mengukur throughput, subbab ini mengukur kualitas hasil, dan 13D menggunakan waktu koherensi untuk membatasi kedalaman.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah melaporkan parameter peluruhan RB p sebagai galat per Clifford tanpa mengubahnya melalui faktor dimensi sistem.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan kedalaman sirkuit maksimum dari rasio T2 / t_gate</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkirakan jumlah lapisan gerbang yang muat dalam skala waktu dekoherensi dengan asumsi sederhana bahwa setiap lapisan berlangsung selama satu waktu gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kedalaman batas satu-skala-koherensi dari T2 dan waktu gerbang, serta menyatakan asumsi yang diperlukan untuk menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Jika waktu gerbang per lapisan adalah t_gate dan skala koherensi yang dipakai adalah T2, rasio T2/t_gate memberi perkiraan jumlah lapisan dalam satu waktu T2. Nilai tersebut bukan batas fidelitas universal karena durasi lapisan, gerbang paralel, operasi pengukuran, dan ambang keberhasilan dapat mengubah kedalaman yang praktis (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2 adalah waktu koherensi transversal dalam sekon (s), t_gate adalah waktu gerbang atau lapisan dalam sekon (s), dan D_1/e adalah kedalaman tak berdimensi untuk total durasi sama dengan T2.</p>
  <h4>Rumus &amp; prosedur</h4><p>D_1/e = T2/t_gate. Langkah 1: ubah T2 dan t_gate ke satuan sekon yang sama. Langkah 2: bagi T2 dengan t_gate; hasilnya adalah jumlah lapisan untuk durasi T2, bukan jaminan kedalaman operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: T2 = 100 μs = 100.000 ns dan t_gate = 50 ns, maka D_1/e = 100.000/50 = 2.000 lapisan. Jawaban: estimasi satu-skala-koherensi adalah 2.000 lapisan. Latihan: jika T2 = 80 μs dan t_gate = 40 ns, berapa D_1/e? (Jawaban: 80.000/40 = 2.000 lapisan.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas perkiraan dari rasio waktu koherensi terhadap waktu gerbang, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 13C memberi metrik mutu empiris, sedangkan subbab ini memperkirakan batas waktu dan 13E mengaitkan kinerja dengan konektivitas.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyebut T2/t_gate sebagai kedalaman maksimum pasti tanpa menyatakan asumsi durasi lapisan dan ambang fidelitas.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off konektivitas rendah (planar) vs tinggi (ion)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan biaya routing gerbang pada topologi planar dengan keuntungan potensial konektivitas tinggi pada perangkap ion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah gerbang dua-qubit ekuivalen untuk satu operasi nonlokal pada jalur planar dan membandingkannya dengan satu gerbang jarak jauh yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Pada graf planar berjaringan lokal, dua qubit yang terpisah oleh beberapa sisi dapat memerlukan operasi SWAP untuk membawa keadaan ke lokasi bersebelahan, sedangkan konektivitas lebih tinggi dapat mengurangi routing. Sebagai hitungan ideal, SWAP yang diuraikan menjadi tiga CNOT membuat biaya koneksi jalur bergantung pada jarak graf, tetapi biaya fisik gerbang dan ketersediaan pasangan tetap perlu diperhitungkan (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah jarak graf dalam jumlah sisi antara dua qubit, SWAP adalah pertukaran keadaan dua qubit, dan CNOT adalah gerbang dua-qubit; jumlah gerbang adalah bilangan tak berdimensi, sedangkan t_gate dinyatakan dalam sekon bila biaya waktu dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu CNOT logis antara ujung jalur dengan jarak d ≥ 1, jumlah CNOT ekuivalen ideal adalah N_CNOT = 3(d − 1) + 1. Langkah 1: hitung d − 1 SWAP untuk mendekatkan qubit. Langkah 2: uraikan tiap SWAP menjadi 3 CNOT, lalu tambahkan 1 CNOT target.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dua qubit di ujung jalur dengan d = 3 memerlukan 2 SWAP untuk menjadi bersebelahan, sehingga N_CNOT = 3(3 − 1) + 1 = 7 CNOT ekuivalen; jika pasangan tersebut dapat langsung dihubungkan, operasi target memerlukan 1 CNOT. Jawaban: hitungan ideal menunjukkan 7 berbanding 1, atau tujuh kali jumlah CNOT ekuivalen. Latihan: pada jalur dengan d = 2, berapa CNOT ekuivalen? (Jawaban: 3(2 − 1) + 1 = 4.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perbandingan pada routing ideal dan jumlah gerbang ekuivalen, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 13D membahas batas kedalaman akibat waktu, sedangkan subbab ini menunjukkan bagaimana topologi dapat menambah jumlah gerbang dan menurunkan kedalaman efektif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap konektivitas ion yang tinggi berarti setiap pasangan gerbang memiliki biaya waktu dan fidelitas yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Tantangan Penskalaan (Scaling) Menuju Jutaan Qubit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan kendala fisik, kendali, interkoneksi, dan infrastruktur yang membatasi peningkatan jumlah qubit hingga skala jutaan tanpa mengasumsikan bahwa satu arsitektur tertentu telah mencapai skala tersebut.</p>
  <details>
  <summary><h3>A. Hambatan pengkabelan RF dan beban panas di dilution fridge</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah bagaimana banyaknya jalur RF menambah beban panas pada tahap kriogenik dan membatasi jumlah jalur yang dapat ditangani.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beban panas total dari jumlah jalur dan beban panas terukur per jalur, lalu menilai kebutuhan pengurangannya.</p>
  <h4>Poin bahasan</h4><p>Setiap jalur RF yang membawa panas ke tahap dingin menambah beban yang harus dibuang sistem pendingin, sehingga kapasitas pendinginan membatasi jumlah jalur langsung. Nilai beban per jalur bergantung pada rancangan dan pemasangan, sehingga harus dinyatakan sebagai data pengukuran atau asumsi, bukan konstanta universal (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah jalur RF (tak berdimensi), q adalah beban panas per jalur (W), dan P_total adalah beban panas total pada tahap yang ditinjau (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_total = Nq. Langkah 1: tentukan N dan q untuk tahap kriogenik yang sama. Langkah 2: kalikan keduanya untuk memperoleh P_total dalam W.</p>
  <h4>Contoh &amp; latihan</h4><p>Asumsikan 100 jalur masing-masing menambah 10 µW pada tahap yang ditinjau: P_total = 100 × 10 µW = 1.000 µW = 1 mW. Jawaban: beban panas total asumsi tersebut adalah 1 mW; latihan: berapa bebannya untuk 250 jalur dengan q yang sama? (Jawaban: 2,5 mW)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada jumlah jalur dan beban panas agregat, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan untuk 14B, yang membahas keterbatasan spektrum kendali pada kisi qubit padat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka beban panas per jalur berlaku universal adalah keliru karena nilai itu bergantung pada kabel, filter, tahap termal, dan kondisi pengukuran.</p>
  </details>
  <details>
  <summary><h3>B. Crosstalk frekuensi pada kisi qubit padat (frequency crowding)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keterbatasan penempatan frekuensi qubit ketika rentang spektrum terbatas dan jarak pemisah frekuensi minimum diperlukan untuk mengurangi konflik kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas jumlah slot frekuensi berdasarkan rentang frekuensi tersedia dan jarak minimum antarslot.</p>
  <h4>Poin bahasan</h4><p>Jika setiap pasangan frekuensi berdekatan harus dipisahkan setidaknya sebesar δf, rentang frekuensi B hanya menyediakan sejumlah slot terbatas. Hitungan slot ini merupakan batas penempatan ideal dan tidak dengan sendirinya mengukur crosstalk aktual pada perangkat (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>B adalah rentang frekuensi tersedia (Hz), δf adalah jarak minimum antarfrekuesi (Hz), dan N_max adalah jumlah slot maksimum (tak berdimensi); 1 GHz = 10⁹ Hz dan 1 MHz = 10⁶ Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_max = ⌊B/δf⌋ + 1. Langkah 1: nyatakan B dan δf dalam satuan yang sama. Langkah 2: hitung rasio, ambil bilangan bulat ke bawah, lalu tambahkan satu slot.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk B = 4 GHz dan δf = 20 MHz, N_max = ⌊4.000 MHz/20 MHz⌋ + 1 = 200 + 1 = 201 slot. Jawaban: batas idealnya 201 slot; latihan: berapa slot untuk B = 2 GHz dan δf = 25 MHz? (Jawaban: 81 slot)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kepadatan penempatan frekuensi, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 14A dan mengantar ke 14C, yang membahas pengurangan beban kendali melalui multiplexing kriogenik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan B/δf tanpa menambahkan satu slot mengabaikan bahwa kedua ujung rentang frekuensi dapat ditempati.</p>
  </details>
  <details>
  <summary><h3>C. Multiplexing kendali kriogenik berbasis Cryo-CMOS</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana rangkaian Cryo-CMOS pada suhu kriogenik dapat menggabungkan fungsi kendali untuk mengurangi jumlah jalur dari suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah kanal kendali yang diperlukan setelah multiplexing dan membedakan penghematan jalur dari konsumsi daya elektronik kriogenik.</p>
  <h4>Poin bahasan</h4><p>Jika satu kanal multiplexing melayani m qubit, jumlah kanal minimum untuk N_q qubit adalah pembulatan ke atas dari N_q/m. Multiplexing mengurangi jumlah koneksi yang diperlukan, tetapi daya yang terdisipasi oleh elektronik kriogenik tetap perlu dihitung dan dibatasi (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N_q adalah jumlah qubit (tak berdimensi), m adalah jumlah qubit yang dilayani tiap kanal (tak berdimensi), N_k adalah jumlah kanal (tak berdimensi), dan p adalah daya per kanal elektronik (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_k = ⌈N_q/m⌉ dan P = N_k p. Langkah 1: hitung N_k dengan pembulatan ke atas. Langkah 2: kalikan N_k dengan p untuk memperoleh daya total dalam W.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_q = 1.000.000 dan m = 1.024, N_k = ⌈1.000.000/1.024⌉ = ⌈976,5625⌉ = 977 kanal; jika tiap kanal memakai p = 1 mW, P = 977 mW = 0,977 W. Jawaban: diperlukan 977 kanal dengan daya asumsi 0,977 W; latihan: hitung N_k untuk 10.000 qubit dengan m = 256. (Jawaban: 40 kanal)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penghitungan kanal dan daya agregat, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 14B dan mendahului 14D, yang beralih dari multiplexing lokal ke interkoneksi antarprosesor.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan jumlah kanal ke bawah dapat membuat kapasitas total kanal kurang dari jumlah qubit yang harus dilayani.</p>
  </details>
  <details>
  <summary><h3>D. Modularisasi dan tautan optik antarprosesor kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembagian sistem menjadi modul dan penggunaan tautan optik untuk menghubungkan modul tanpa menganggap tautan tersebut bebas rugi atau bebas batas kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah modul dari kapasitas modul yang ditetapkan serta mengonversi rugi tautan optik dalam desibel menjadi rasio daya.</p>
  <h4>Poin bahasan</h4><p>Modularisasi membagi sistem menjadi unit yang dapat dihubungkan, sedangkan tautan optik tetap memiliki rugi transmisi yang memengaruhi daya yang sampai ke penerima. Rugi dalam desibel menyatakan rasio daya dan tidak langsung menyatakan probabilitas keberhasilan operasi kuantum (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N_q adalah jumlah qubit (tak berdimensi), Q adalah kapasitas qubit per modul (qubit/modul), M adalah jumlah modul (tak berdimensi), L adalah rugi tautan (dB), dan P_out/P_in adalah rasio daya (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>M = ⌈N_q/Q⌉ dan P_out/P_in = 10^(−L/10). Langkah 1: bagi N_q dengan Q dan bulatkan ke atas untuk memperoleh M. Langkah 2: masukkan L dalam dB ke persamaan rasio daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_q = 1.000.000 qubit dan Q = 10.000 qubit/modul, M = ⌈1.000.000/10.000⌉ = 100 modul; untuk rugi tautan L = 3 dB, P_out/P_in = 10^(−3/10) ≈ 0,501187, atau sekitar 50,1187%. Jawaban: diperlukan 100 modul dan tautan meneruskan sekitar 50,1187% daya masukan; latihan: berapa rasio daya untuk rugi 10 dB? (Jawaban: 0,1 atau 10%)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penghitungan modular dan rugi daya optik, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 14C dan mengantar ke 14E, yang menilai konsekuensi kebutuhan infrastruktur sistem.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan rugi 3 dB sebagai daya keluaran tepat 50% adalah pembulatan, bukan nilai eksak; rasio eksaknya adalah 10^(−3/10).</p>
  </details>
  <details>
  <summary><h3>E. Kebutuhan ruang lantai, daya listrik, dan biaya sistem</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum konsekuensi skala sistem terhadap luas ruang, konsumsi listrik tahunan, dan biaya energi dengan asumsi operasi yang dinyatakan secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luas lantai dan biaya listrik tahunan dari jumlah rak, luas per rak, daya sistem, lama operasi, dan tarif energi.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan luas bertambah seiring jumlah rak dan ruang akses yang dialokasikan, sementara konsumsi energi bergantung pada daya sistem dan durasi operasi. Perkiraan biaya energi harus menyebut tarif dan jam operasi karena keduanya bukan sifat tetap perangkat kuantum (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jumlah rak (tak berdimensi), a adalah luas lantai per rak (m²/rak), A adalah luas lantai (m²), P adalah daya (W), t adalah waktu operasi (h), E adalah energi (kWh), dan c adalah tarif energi (mata uang/kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = Ra dan E = (P/1.000)t; biaya = Ec. Langkah 1: hitung luas dari jumlah rak dan luas per rak, serta energi dari daya dalam kW dan waktu dalam jam. Langkah 2: kalikan energi dengan tarif untuk memperoleh biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 100 rak dengan alokasi 0,8 m²/rak, A = 100 × 0,8 = 80 m²; untuk daya 1 MW yang beroperasi 8.760 h/tahun, E = (1.000.000 W/1.000) × 8.760 h = 8.760.000 kWh/tahun, sehingga pada tarif 0,15 satuan mata uang/kWh biayanya 1.314.000 satuan mata uang/tahun. Jawaban: luas 80 m² dan biaya energi tahunan 1.314.000 satuan mata uang; latihan: hitung biaya tahunan pada daya 500 kW dengan tarif dan jam operasi yang sama. (Jawaban: 657.000 satuan mata uang)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada estimasi luas dan biaya energi berdasarkan asumsi yang diberikan, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 14D dan menutup Bab 14 dengan tolok ukur infrastruktur sistem.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan daya dalam W langsung dengan jam operasi dan menyebut hasilnya kWh tanpa membaginya dengan 1.000 menghasilkan konversi energi yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Perbandingan: Superkonduktor vs Ion vs Foton</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan superkonduktor, ion terjebak, dan foton pada skenario kerja serta enam metrik terukur, tanpa menetapkan satu platform sebagai pilihan universal.</p>
  <details>
  <summary><h3>A. Skenario algoritma sirkuit dalam dengan qubit sedikit</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah waktu eksekusi sirkuit berlapis banyak pada register kecil dengan asumsi waktu gerbang yang dinyatakan secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan membandingkan waktu gerbang ideal untuk kedalaman sirkuit yang sama pada dua platform.</p>
  <h4>Poin bahasan</h4><p>Untuk kedalaman sirkuit D, perkiraan waktu serial ideal ialah D kali waktu gerbang yang dominan, dengan asumsi tidak ada jeda kendali atau pengukuran. Sirkuit dalam dapat memperbesar dampak gerbang lambat, tetapi waktu aktual juga bergantung pada operasi dua qubit dan penjadwalan (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah kedalaman sirkuit dalam lapisan gerbang tanpa satuan; t_g adalah waktu gerbang dalam sekon (s); T adalah perkiraan waktu eksekusi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>T = D t_g. Langkah 1: tentukan D dan t_g dalam sekon; langkah 2: kalikan keduanya untuk memperoleh T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 100, t_g = 20 ns = 2 × 10⁻⁸ s pada asumsi perangkat superkonduktor, T = 100 × 2 × 10⁻⁸ = 2 × 10⁻⁶ s = 2 μs. Latihan: hitung T jika t_g = 100 μs pada D yang sama (Jawaban: 0,01 s).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar perbandingan laju pada subbab B dan tidak memiliki subbab sebelumnya dalam rangkaian ini.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kedalaman dengan waktu satu gerbang satu qubit saja dapat meremehkan waktu eksekusi jika gerbang dua qubit yang dominan lebih lambat.</p>
  </details>
  <details>
  <summary><h3>B. Skenario laju eksekusi tinggi dengan toleransi kesalahan</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah laju percobaan yang lolos pada model sederhana dengan peluang keberhasilan gerbang independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju eksekusi berhasil dari frekuensi percobaan dan jumlah gerbang pada asumsi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Jika setiap gerbang memiliki peluang berhasil p yang sama dan galat antargerbang dianggap independen, peluang seluruh G gerbang berhasil adalah p pangkat G. Laju hasil berhasil ialah frekuensi percobaan dikalikan peluang tersebut, sedangkan toleransi kesalahan pada komputasi terkoreksi memerlukan analisis tambahan (Nielsen &amp; Chuang, 2010, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah peluang keberhasilan satu gerbang tanpa satuan; G adalah jumlah gerbang tanpa satuan; f adalah frekuensi percobaan dalam hertz (Hz); R adalah laju percobaan berhasil dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = f pᴳ. Langkah 1: hitung pᴳ dari p dan G; langkah 2: kalikan hasilnya dengan f untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan p = 0,999, G = 1.000, dan f = 100.000 Hz, pᴳ = 0,999¹⁰⁰⁰ ≈ 0,3676954248, sehingga R ≈ 36.769,54248 Hz. Latihan: hitung R untuk f = 10.000 Hz dengan p dan G yang sama (Jawaban: ≈ 3.676,954248 Hz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab B memakai waktu eksekusi dari subbab A dan menyiapkan ukuran laju untuk matriks pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pᴳ sebagai peluang keberhasilan nyata tanpa memeriksa asumsi independensi mengabaikan korelasi galat dan kegagalan selain gerbang.</p>
  </details>
  <details>
  <summary><h3>C. Skenario jaringan komunikasi kuantum antar gedung</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah anggaran transmisi foton melalui serat optik antargedung berdasarkan redaman yang dinyatakan per kilometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi transmisi dan laju foton terdeteksi dari panjang serat serta redamannya.</p>
  <h4>Poin bahasan</h4><p>Untuk redaman serat α dalam dB/km dan panjang L dalam km, fraksi transmisi ideal dapat diperkirakan dengan 10 pangkat negatif αL per 10. Perhitungan ini hanya mencakup redaman serat dan tidak memasukkan efisiensi sumber, sambungan, atau detektor (Nielsen &amp; Chuang, 2010, Ch. 12).</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah redaman dalam desibel per kilometer (dB/km); L adalah panjang serat dalam kilometer (km); η adalah fraksi transmisi tanpa satuan; f₀ adalah laju foton masuk dalam hertz (Hz); R_d adalah laju foton tertransmisi dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>η = 10⁻ᵅᴸ⸍¹⁰ dan R_d = f₀η. Langkah 1: hitung αL dalam dB lalu ubah menjadi η; langkah 2: kalikan η dengan f₀ untuk memperoleh R_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 0,5 km, α = 0,2 dB/km, dan f₀ = 1.000.000 Hz, αL = 0,1 dB, η = 10⁻⁰·⁰¹ ≈ 0,97723722096, sehingga R_d ≈ 977.237,22096 Hz. Latihan: hitung η untuk L = 1 km dengan α yang sama (Jawaban: ≈ 0,95499258602).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab C menerapkan metrik kehilangan foton yang masuk ke matriks perbandingan subbab D; subbab B mendahuluinya.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan redaman 0,1 dB dengan kehilangan 10 persen keliru karena desibel berskala logaritmik.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi matriks 6 metrik (fidelity, speed, connectivity, temp, scale, loss)</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah membandingkan platform dengan enam metrik yang definisi, satuan, dan arah preferensinya dibuat seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menormalisasi enam metrik dan menghitung skor berbobot untuk satu kumpulan data ilustratif.</p>
  <h4>Poin bahasan</h4><p>Fidelity dan speed umumnya diutamakan tinggi, begitu pula connectivity dan scale jika masing-masing berarti jumlah koneksi langsung dan jumlah qubit yang tersedia; temp dan loss umumnya diutamakan rendah. Skor berbobot hanya bermakna jika nilai acuan, arah preferensi, bobot, dan konteks tugas diumumkan (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fidelity tanpa satuan; S adalah speed dalam operasi per sekon (s⁻¹); C adalah jumlah koneksi langsung tanpa satuan; T adalah suhu operasi dalam kelvin (K); Q adalah jumlah qubit tanpa satuan; L adalah loss sebagai fraksi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik yang diutamakan tinggi, x′ = x/x_acuan; untuk metrik yang diutamakan rendah, x′ = x_acuan/x; skor = Σwᵢx′ᵢ dengan Σwᵢ = 1. Langkah 1: tetapkan nilai acuan dan arah preferensi tiap metrik; langkah 2: normalisasi nilai lalu jumlahkan hasil kali dengan bobotnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks ilustratif memakai nilai acuan F = 0,99, S = 1.000.000 s⁻¹, C = 4, T = 0,020 K, Q = 100, dan L = 0,01, dengan bobot sama 1/6. Untuk satu platform hipotetis dengan F = 0,99, S = 1.000.000 s⁻¹, C = 4, T = 0,020 K, Q = 100, dan L = 0,01, seluruh nilai ternormalisasi adalah 1 dan skor = 1; latihan: jika loss menjadi 0,02, hitung skor baru dengan lima nilai lain tetap (Jawaban: 11/12 ≈ 0,9166666667).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggabungkan laju dari subbab B dan loss dari subbab C, lalu menyediakan dasar keputusan untuk subbab E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan fidelity proses dan fidelity keadaan seolah-olah definisinya identik menghasilkan peringkat yang tidak sah.</p>
  </details>
  <details>
  <summary><h3>E. Kapan industri memilih solusi berbasis cloud hibrida</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah keputusan memakai komputasi lokal untuk kendali atau prapemrosesan dan layanan kuantum cloud untuk akses perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan waktu penyelesaian lokal dengan waktu cloud yang mencakup antrean, transfer, dan eksekusi.</p>
  <h4>Poin bahasan</h4><p>Cloud hibrida layak dipertimbangkan ketika akses perangkat khusus, kapasitas lokal, atau jadwal pemakaian membuat layanan jarak jauh lebih sesuai, asalkan waktu antrean dan pemindahan data ikut dihitung. Pilihan tersebut tetap harus mempertimbangkan batas data, kebutuhan latensi, serta apakah antarmuka layanan mendukung eksperimen yang diperlukan (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>T_l adalah waktu lokal dalam jam (h); T_a adalah waktu antrean cloud dalam jam (h); T_t adalah waktu transfer dalam jam (h); T_e adalah waktu eksekusi cloud dalam jam (h); ΔT adalah selisih waktu dalam jam (h).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_cloud = T_a + T_t + T_e dan ΔT = T_l − T_cloud. Langkah 1: jumlahkan antrean, transfer, dan eksekusi cloud; langkah 2: kurangi jumlah tersebut dari waktu lokal untuk memperoleh penghematan waktu bertanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T_l = 1 h, T_a = 0,10 h, T_t = 0,05 h, dan T_e = 0,10 h, maka T_cloud = 0,25 h dan ΔT = 1 − 0,25 = 0,75 h = 45 menit. Latihan: jika waktu antrean naik menjadi 0,80 h dengan komponen lain tetap, hitung ΔT (Jawaban: 0,05 h = 3 menit).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab E memakai hasil matriks subbab D untuk keputusan operasional dan menjadi penutup rangkaian setelah subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu eksekusi cloud sebagai seluruh waktu penyelesaian tanpa memasukkan antrean dan transfer dapat membalik keputusan biaya waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Memahami Hardware Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan ukuran dan metrik hardware kuantum yang sering disalahartikan, tanpa menguraikan desain kode koreksi kesalahan atau model kanal noise secara rinci.</p>
  <details>
  <summary><h3>A. Menyamakan jumlah qubit fisik dengan daya komputasi efektif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan jumlah qubit perangkat dari banyaknya qubit logis yang dapat dipakai secara andal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi kapasitas logis dari jumlah qubit fisik menggunakan rasio asumsi yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Qubit fisik adalah elemen perangkat, sedangkan qubit logis adalah unit komputasi yang direpresentasikan secara redundan agar lebih tahan terhadap kesalahan. Karena kebutuhan qubit fisik per qubit logis bergantung pada tingkat kesalahan dan sasaran keandalan, jumlah fisik saja tidak menentukan kapasitas efektif (Nielsen &amp; Chuang, 2010, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>N_p adalah jumlah qubit fisik (tak berdimensi), N_L adalah estimasi jumlah qubit logis (tak berdimensi), dan r adalah asumsi jumlah qubit fisik per qubit logis (qubit fisik/qubit logis).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_L = floor(N_p/r). Langkah 1: tetapkan N_p dan r sebagai asumsi untuk perangkat yang sedang dibandingkan. Langkah 2: hitung N_p/r lalu ambil bilangan bulat ke bawah karena qubit logis yang tidak lengkap tidak dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan N_p = 1.000 qubit fisik dan asumsi ilustratif r = 100 qubit fisik per qubit logis, N_L = floor(1.000/100) = 10 qubit logis. Jawaban: estimasi kapasitasnya 10 qubit logis berdasarkan asumsi tersebut, bukan klaim universal tentang perangkat. Latihan: jika N_p = 850 dan r = 100, berapa N_L? (Jawaban: 8 qubit logis.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi pijakan untuk 16B, yang membahas bahwa keterbatasan konektivitas juga mengurangi kerja komputasi yang dapat dijalankan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1.000 qubit fisik otomatis setara dengan 1.000 qubit logis mengabaikan kebutuhan redundansi dan sasaran keandalan.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan overhead konektivitas (SWAP gate) pada chip planar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa jarak antarkubit pada konektivitas lokal dapat menambah gerbang saat operasi dua qubit diperlukan antara lokasi yang berjauhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah SWAP dan ekuivalen CNOT untuk satu operasi dua qubit pada rantai linear dengan jarak yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada rantai linear, dua qubit yang berjarak d sisi tidak bersebelahan memerlukan d−1 SWAP untuk memindahkan salah satunya hingga bertetangga, jika strategi pemetaan sederhana itu digunakan. Satu SWAP dapat direalisasikan dengan tiga CNOT, sehingga operasi target juga menanggung overhead gerbang tambahan (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah jarak antarkubit dalam jumlah sisi konektivitas (tak berdimensi), N_SWAP adalah jumlah gerbang SWAP (tak berdimensi), dan N_CNOT,ekuiv adalah jumlah CNOT ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_SWAP = d−1 dan N_CNOT,ekuiv = 3N_SWAP + 1 untuk satu CNOT target setelah pemindahan. Langkah 1: hitung d−1 untuk memperoleh jumlah SWAP. Langkah 2: kalikan jumlah SWAP dengan 3 lalu tambahkan 1 CNOT target.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rantai linear dengan d = 4 sisi antara qubit sasaran, N_SWAP = 4−1 = 3 dan N_CNOT,ekuiv = 3(3)+1 = 10. Jawaban: operasi tersebut setara dengan 10 CNOT pada strategi pemindahan yang dinyatakan. Latihan: untuk d = 3, berapa jumlah SWAP dan CNOT ekuivalen? (Jawaban: 2 SWAP dan 7 CNOT.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16A dan mendahului 16C, yang beralih dari konektivitas chip ke kebutuhan pendinginan detektor fotonik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya satu CNOT target pada qubit yang tidak bertetangga mengabaikan tiga CNOT ekuivalen untuk setiap SWAP.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap suhu ruang pada fotonik berarti tanpa pendinginan detektor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penggunaan foton pada suhu ruang dari kondisi operasi detektor yang mungkin memerlukan suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan suhu lingkungan optik dari suhu operasi detektor dan menghitung selisih suhu untuk contoh yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Foton dapat merambat melalui komponen optik yang berada pada suhu ruang, tetapi hal itu tidak menetapkan suhu operasi detektornya. Sebagai contoh, detektor foton tunggal jenis superconducting nanowire dapat memerlukan pendinginan kriogenik, sedangkan kebutuhan suhu bergantung pada jenis detektor yang dipilih (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>T_ruang adalah suhu lingkungan dalam kelvin (K), T_det adalah suhu operasi detektor dalam kelvin (K), dan ΔT = T_ruang−T_det adalah selisih suhu dalam kelvin (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔT = T_ruang−T_det. Langkah 1: nyatakan kedua suhu dalam kelvin. Langkah 2: kurangkan suhu operasi detektor dari suhu lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lingkungan optik berada pada T_ruang = 293 K dan detektor superkonduktor beroperasi pada T_det = 2 K, maka ΔT = 293−2 = 291 K. Jawaban: detektor itu beroperasi 291 K di bawah lingkungan, walaupun jalur fotonnya dapat berada pada suhu ruang. Latihan: untuk T_ruang = 300 K dan T_det = 4 K, berapa ΔT? (Jawaban: 296 K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16B dan mendahului 16D, yang membedakan metrik kualitas gerbang satu dan dua qubit.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan detektor tidak perlu didinginkan hanya karena foton dapat melewati komponen optik pada suhu ruang adalah generalisasi yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Mencampuradukkan fidelity satu qubit dengan fidelity dua qubit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa fidelity gerbang harus diukur dan dilaporkan menurut operasi yang diuji, bukan disatukan menjadi satu angka perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi fidelity gabungan dalam model independen sederhana dan mengenali bahwa nilainya bergantung pada jenis gerbang.</p>
  <h4>Poin bahasan</h4><p>Fidelity gerbang satu qubit dan fidelity gerbang dua qubit menilai operasi yang berbeda, sehingga angka yang tinggi untuk jenis pertama tidak membuktikan kualitas jenis kedua. Untuk rangkaian dengan kesalahan gerbang yang diasumsikan independen, fidelity rangkaian dapat diperkirakan dengan mengalikan fidelity tiap operasi, tetapi model ini bukan pengganti pengukuran perangkat (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>F_1 adalah fidelity satu gerbang satu qubit, F_2 adalah fidelity satu gerbang dua qubit, dan F_rangkaian adalah estimasi fidelity rangkaian; semuanya tak berdimensi dan bernilai antara 0 dan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_rangkaian ≈ F_1^n1 × F_2^n2 dalam asumsi kesalahan gerbang independen, dengan n1 dan n2 sebagai jumlah gerbang masing-masing. Langkah 1: masukkan fidelity tiap jenis gerbang dan jumlahnya. Langkah 2: hitung kedua pangkat lalu kalikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n1 = 100, F_1 = 0,999, n2 = 20, dan F_2 = 0,98, F_rangkaian ≈ 0,999^100 × 0,98^20 ≈ 0,6040 atau 60,40%. Jawaban: estimasi model independen adalah sekitar 60,40%, meskipun fidelity satu qubitnya 99,9%. Latihan: jika satu gerbang dua qubit memiliki F_2 = 0,95, berapa fidelity gerbang itu dalam persen? (Jawaban: 95%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16C dan mendahului 16E, yang membahas keterbatasan menafsirkan T1 dan T2 untuk operasi paralel.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fidelity satu qubit sebagai nilai fidelity gerbang dua qubit tanpa pengukuran terpisah mencampuradukkan dua metrik operasi.</p>
  </details>
  <details>
  <summary><h3>E. Mengira T1/T2 otomatis sama pada semua operasi paralel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi interpretasi T1 dan T2 sebagai waktu relaksasi energi dan waktu koherensi, bukan jaminan kinerja seragam saat operasi berlangsung bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor peluruhan ideal sederhana dari T1 dan T2 serta membedakannya dari kinerja aktual operasi paralel.</p>
  <h4>Poin bahasan</h4><p>T1 mengukur skala waktu relaksasi energi dan T2 mengukur skala waktu koherensi fase; untuk model dekoherensi standar, T2 tidak melebihi 2T1. Nilai tersebut tidak otomatis merangkum pengaruh operasi serentak atau interaksi antarkubit, sehingga kinerja paralel perlu dinilai dengan pengukuran yang sesuai (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T1 dan T2 adalah waktu dalam sekon (s), t adalah durasi dalam sekon (s), P_e(t)/P_e(0) adalah rasio populasi tereksitasi, dan C(t)/C(0) adalah rasio koherensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_e(t)/P_e(0) = exp(−t/T1) dan C(t)/C(0) = exp(−t/T2) untuk model peluruhan eksponensial sederhana. Langkah 1: samakan satuan t, T1, dan T2. Langkah 2: hitung eksponen negatifnya lalu evaluasi fungsi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T1 = 100 µs, T2 = 80 µs, dan t = 20 µs, rasio populasi adalah exp(−20/100) = exp(−0,2) ≈ 0,8187, sedangkan rasio koherensi adalah exp(−20/80) = exp(−0,25) ≈ 0,7788. Jawaban: rasio idealnya masing-masing 81,87% dan 77,88%; angka ini tidak menetapkan fidelity operasi paralel. Latihan: jika t = 10 µs dan T1 = 100 µs, berapa rasio populasi? (Jawaban: exp(−0,1) ≈ 0,9048 atau 90,48%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian 16A sampai 16D dengan membatasi penafsiran metrik waktu terhadap operasi perangkat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap T1 dan T2 yang diukur pada kondisi tertentu menjamin nilai serta fidelity yang sama ketika beberapa operasi dijalankan serentak adalah keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Parameter Fisik Lintas Platform</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan parameter fisik dan spesifikasi perangkat superkonduktor, ion terjebak, dan fotonik tanpa menyamakan metrik yang secara fisik tidak sebanding.</p>
  <details>
  <summary><h3>A. Tabel angka khas: frekuensi, suhu, T1/T2, waktu gerbang, fidelity</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan rentang orde-besar yang lazim dilaporkan untuk perangkat tiga platform dan menandai metrik yang tidak dapat dibandingkan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi sedikitnya empat parameter perangkat, menyebut satuan bakunya, dan menjelaskan satu batas perbandingan ant platform.</p>
  <h4>Poin bahasan</h4><p>Qubit superkonduktor lazim berfrekuensi beberapa GHz dan beroperasi pada suhu kriogenik sekitar 10 sampai 20 mK, sedangkan qubit ion memakai transisi internal atom yang frekuensinya bergantung pada spesies dan pilihan transisi. Waktu koherensi, waktu gerbang, dan fidelity sangat bergantung pada perangkat serta protokol, sementara T1 foton tidak sepadan langsung dengan T1 qubit penyimpan karena foton sering menjadi pembawa informasi, bukan memori; angka lembar data harus dibaca bersama definisi dan kondisi pengukurannya (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah frekuensi transisi dalam Hz; T adalah suhu termodinamik dalam K; T1 adalah waktu relaksasi energi dalam s; T2 adalah waktu koherensi fase dalam s; t_g adalah waktu gerbang dalam s; fidelity F adalah ukuran kesesuaian keadaan atau operasi, tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio durasi gerbang terhadap relaksasi energi: r=t_g/T1. Langkah 1: samakan satuan t_g dan T1; langkah 2: hitung pembagian dan laporkan r tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: t_g=50 ns dan T1=100 μs, maka r=(50×10^-9 s)/(100×10^-6 s)=0,0005. Jawaban: durasi gerbang adalah 0,05% dari T1; latihan: hitung r untuk t_g=100 ns dan T1=200 μs (Jawaban: 0,0005).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas rentang parameter dan keterbandingan metrik saja, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A membuka ringkasan parameter, dan 17B sesudahnya memberikan rumus yang menjelaskan sebagian skala energi dan frekuensi tersebut.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu kriogenik chip superkonduktor dengan suhu lingkungan perangkat ion atau fotonik menghasilkan perbandingan fisik yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Kumpulan rumus cepat: energi Josephson, anharmonisitas, Zeeman, k_B T</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hubungan energi dan frekuensi yang membantu menafsirkan skala transmon serta qubit spin tanpa menggantikan model perangkat lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi transmon pendekatan, pemisahan Zeeman, dan rasio energi termal terhadap frekuensi dari parameter yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Energi Josephson adalah E_J=ℏI_c/(2e), dan untuk transmon dengan E_J/E_C besar frekuensi transisi pendekatan ialah f_01≈(√(8E_JE_C)−E_C)/h dengan anharmonisitas α≈−E_C/h. Untuk spin dengan faktor Landé g, pemisahan Zeeman adalah ΔE=|g|μ_BB, sedangkan skala termal ditentukan oleh k_BT; hasil pendekatan harus dibedakan dari nilai terukur (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E_J adalah energi Josephson dalam J; I_c adalah arus kritis dalam A; E_C adalah energi pengisian dalam J; ℏ=h/(2π); e adalah muatan elementer dalam C; α adalah anharmonisitas dalam Hz bila dibagi h; μ_B adalah magneton Bohr dalam J/T; B dalam T; k_B dalam J/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_J=ℏI_c/(2e), f_01≈(√(8E_JE_C)−E_C)/h, α≈−E_C/h, ΔE=|g|μ_BB, dan E_T=k_BT. Langkah 1: ubah parameter menjadi satuan konsisten dan hitung energi; langkah 2: bagi energi dengan h untuk memperoleh frekuensi atau dengan k_B untuk memperoleh suhu ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: E_J/h=20 GHz dan E_C/h=0,25 GHz, maka f_01≈√(8×20×0,25)−0,25=√40−0,25=6,074555320336759 GHz. Jawaban: frekuensi pendekatan sekitar 6,0746 GHz dan α≈−0,25 GHz; latihan: untuk E_J/h=18 GHz dan E_C/h=0,20 GHz, hitung f_01 (Jawaban: √28,8−0,20≈5,16619037897 GHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada rumus energi dan pendekatan tingkat rendah, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B mengikuti tabel parameter 17A dan menyiapkan konversi satuan lintas platform pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor h saat mengubah energi menjadi frekuensi membuat hasil berdimensi energi, bukan Hz.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa evaluasi lembar data (datasheet) komputer kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan terstruktur agar klaim lembar data dibaca bersama kondisi pengukuran, definisi metrik, dan batas agregasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai lembar data dengan memeriksa sedikitnya enam unsur: platform, kondisi operasi, frekuensi, koherensi, waktu gerbang, dan definisi fidelity.</p>
  <h4>Poin bahasan</h4><p>Catat apakah angka berlaku untuk satu qubit, pasangan qubit, atau agregat, serta apakah fidelity merupakan hasil gerbang, pembacaan, atau keadaan dan bagaimana ketidakpastiannya dilaporkan. Periksa suhu, medan, konfigurasi perangkat, tanggal pengukuran, kalibrasi, dan metode estimasi sebelum membandingkan hasil ant perangkat (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Datasheet adalah dokumen spesifikasi perangkat; F adalah fidelity tak berdimensi; t_g, T1, dan T2 dinyatakan dalam s; ketidakpastian pengukuran sebaiknya dinyatakan bersama satuan dan metode estimasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan skala waktu gunakan r=t_g/T1. Langkah 1: verifikasi bahwa kedua angka merujuk pada perangkat dan konfigurasi yang sama; langkah 2: samakan satuan, hitung r, lalu catat bahwa rasio itu bukan fidelity gerbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: lembar data menyebut t_g=50 ns dan T1=100 μs untuk konfigurasi yang sama, sehingga r=0,0005. Jawaban: rasio waktu tersebut bernilai 0,0005 dan tidak dengan sendirinya menyatakan fidelity; latihan: hitung r untuk t_g=20 ns dan T1=80 μs (Jawaban: 0,00025).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini menilai kelengkapan dan keterbandingan spesifikasi, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C menggunakan parameter dan definisi dari 17A serta rumus dari 17B, lalu beralih ke produsen pada 17D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan fidelity pembacaan dengan fidelity gerbang seolah-olah keduanya mengukur operasi yang sama adalah kesalahan kategori.</p>
  </details>
  <details>
  <summary><h3>D. Peta ekosistem produsen global (IBM, Google, IonQ, PsiQuantum)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan empat perusahaan menurut pendekatan perangkat keras yang diumumkan secara publik, bukan menurut peringkat kinerja atau kapasitas komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasangkan IBM dan Google dengan pendekatan superkonduktor, IonQ dengan ion terjebak, serta PsiQuantum dengan fotonik.</p>
  <h4>Poin bahasan</h4><p>IBM dan Google mengembangkan prosesor kuantum berbasis rangkaian superkonduktor, sedangkan IonQ berfokus pada komputer kuantum ion terjebak. PsiQuantum menempuh pendekatan fotonik yang ditujukan untuk komputasi skala besar, sehingga metrik perangkat dan tahap pengembangan ant perusahaan perlu dibandingkan dengan kehati-hatian (Nielsen &amp; Chuang, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Superkonduktor adalah pendekatan rangkaian kuantum kriogenik; ion terjebak memakai keadaan internal ion yang dikendalikan dan ditangkap dalam perangkap; fotonik memakai keadaan kuantum cahaya; ekosistem produsen mencakup perusahaan pengembang, perangkat, dan layanan terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan platform dapat ditulis sebagai P(IBM)=superkonduktor, P(Google)=superkonduktor, P(IonQ)=ion terjebak, dan P(PsiQuantum)=fotonik. Langkah 1: identifikasi perusahaan; langkah 2: cocokkan pendekatan perangkat keras yang dinyatakan perusahaan, tanpa menyimpulkan kesetaraan kematangan atau kinerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dari empat perusahaan, dua memakai pendekatan superkonduktor, satu ion terjebak, dan satu fotonik. Jawaban: IBM dan Google adalah kelompok superkonduktor, IonQ ion terjebak, serta PsiQuantum fotonik; latihan: perusahaan mana pada daftar ini yang dipetakan ke ion terjebak? (Jawaban: IonQ).</p>
  <h4>Batas Cakupan</h4><p>Pemetaan ini hanya mencakup pendekatan perangkat keras empat perusahaan yang disebut, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D menerapkan perbandingan parameter 17A sampai 17C pada peta produsen dan mendahului konversi satuan di 17E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh perusahaan dalam satu kategori platform menggunakan arsitektur perangkat, spesifikasi, atau tahap pengembangan yang identik adalah keliru.</p>
  </details>
  <details>
  <summary><h3>E. Konversi satuan energi (GHz, meV, mK, J)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan numerik antara frekuensi, energi, dan suhu ekuivalen agar skala perangkat dapat dibandingkan dengan satuan yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi energi h f antara GHz, meV, J, dan suhu ekuivalen h f/k_B dalam mK dengan faktor konversi yang benar.</p>
  <h4>Poin bahasan</h4><p>Dengan konstanta SI eksak h=6,62607015×10^-34 J s dan k_B=1,380649×10^-23 J/K, 1 GHz setara dengan 6,62607015×10^-25 J, 0,004135667696 meV, dan 47,99243073 mK sebagai suhu ekuivalen h f/k_B. Suhu ekuivalen ini menyatakan skala energi, bukan otomatis suhu operasi aktual perangkat (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah konstanta Planck dalam J s; k_B adalah konstanta Boltzmann dalam J/K; 1 eV=1,602176634×10^-19 J; GHz=10^9 Hz; meV=10^-3 eV; mK=10^-3 K; J adalah joule.</p>
  <h4>Rumus &amp; prosedur</h4><p>E=hf, E(meV)=4,135667696×10^-3 f(GHz), E(J)=6,62607015×10^-25 f(GHz), dan T_eq(mK)=0,04799243073 f(GHz). Langkah 1: masukkan frekuensi dalam GHz pada faktor konversi yang sesuai; langkah 2: tulis hasil dengan satuan dan pembulatan yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk f=5 GHz, E=3,313035075×10^-24 J, E=0,02067833848 meV, dan T_eq=239,9621537 mK. Jawaban: ketiga nilai tersebut menyatakan energi hf yang sama dalam satuan berbeda serta suhu ekuivalennya; latihan: ubah 2 GHz menjadi meV (Jawaban: 0,008271335392 meV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas konversi energi dan suhu ekuivalen saja, tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 17E menutup bab dengan alat konversi untuk rumus 17B dan angka lembar data pada 17C.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan suhu ekuivalen hf/k_B sebagai suhu fisik perangkat tanpa memeriksa kondisi operasi mencampur skala energi dengan suhu aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Dekoherensi dan Noise (Buku 15)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada hubungan durasi gerbang, dekoherensi, dan kebutuhan arsitektur toleran kesalahan, tanpa menguraikan detail kanal noise atau prosedur implementasi kode koreksi kesalahan.</p>
  <details>
  <summary><h3>A. Kaitan batas waktu gerbang fisik dengan model error Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan durasi gerbang dengan peluruhan populasi dan koherensi sebagai ukuran awal kontribusi dekoherensi pada satu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang relaksasi selama gerbang dan faktor pelestarian koherensi untuk parameter waktu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk relaksasi dengan waktu karakteristik T₁, peluang relaksasi selama gerbang berdurasi t_g adalah p₁ = 1 − exp(−t_g/T₁), dengan asumsi waktu karakteristik konstan. Untuk koherensi transversal dengan waktu T₂, faktor amplitudo koherensi yang tersisa adalah exp(−t_g/T₂), bukan peluang error gerbang total. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>t_g adalah durasi gerbang dalam sekon (s), T₁ adalah waktu relaksasi energi dalam sekon (s), T₂ adalah waktu koherensi transversal dalam sekon (s), dan p₁ adalah peluang tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>p₁ = 1 − exp(−t_g/T₁). Langkah 1: hitung rasio tak berdimensi r = t_g/T₁. Langkah 2: hitung p₁ = 1 − exp(−r).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk t_g = 40 ns dan T₁ = 80 μs, r = (40 × 10⁻⁹ s)/(80 × 10⁻⁶ s) = 0,0005 dan p₁ = 1 − exp(−0,0005) = 0,000499875 atau sekitar 0,0500%. Latihan: jika t_g = 20 ns dan T₁ = 40 μs, hitung p₁ (Jawaban: 1 − exp(−0,0005) = 0,000499875, sekitar 0,0500%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar kuantitatif bagi 18B yang membahas alasan koreksi kesalahan tetap diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap t_g/T₁ sebagai peluang relaksasi eksak mengabaikan bentuk eksponensial, meskipun pendekatan itu mendekati benar hanya ketika r jauh lebih kecil daripada satu.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa hardware terbaik tetap butuh koreksi kesalahan (Buku 11)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa error fisik kecil tetap terakumulasi ketika banyak operasi dijalankan pada banyak qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang setidaknya satu error pada rangkaian idealisasi dan menjelaskan mengapa fidelitas gerbang tunggal yang tinggi belum menjamin komputasi panjang yang andal.</p>
  <h4>Poin bahasan</h4><p>Jika setiap gerbang secara independen memiliki peluang error p, peluang tidak terjadi error pada N gerbang adalah (1 − p)ᴺ. Maka peluang sedikitnya satu error adalah 1 − (1 − p)ᴺ, sehingga reliabilitas rangkaian bergantung pada jumlah operasi, bukan hanya kualitas satu gerbang. (Nielsen &amp; Chuang, 2010, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah peluang error per gerbang tanpa satuan, N adalah jumlah gerbang, dan P≥1 adalah peluang sedikitnya satu error tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P≥1 = 1 − (1 − p)ᴺ. Langkah 1: hitung q = (1 − p)ᴺ sebagai peluang seluruh gerbang bebas error. Langkah 2: hitung P≥1 = 1 − q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,001 dan N = 1.000, P≥1 = 1 − 0,999¹⁰⁰⁰ ≈ 1 − 0,367695 = 0,632305, atau sekitar 63,23%. Latihan: untuk p = 0,001 dan N = 100, hitung P≥1 (Jawaban: 1 − 0,999¹⁰⁰ ≈ 0,095208, atau sekitar 9,52%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 18A menyediakan ukuran error terkait waktu, sedangkan subbab ini mengantar ke 18C tentang sasaran sistem toleran kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa p = 0,001 berarti seluruh rangkaian memiliki error 0,1% mengabaikan akumulasi peluang sepanjang N gerbang.</p>
  </details>
  <details>
  <summary><h3>C. Peta jalan menuju komputasi kuantum toleran kesalahan (FTQC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun tahapan konseptual dari karakterisasi gerbang fisik menuju operasi logis yang dapat diskalakan dengan ambang error yang memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan model skala error logis sederhana untuk membandingkan dua jarak kode pada parameter ilustratif yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Dalam model ilustratif di bawah ambang, peluang error logis dapat ditaksir sebagai p_L ≈ A(p/p_th)^((d+1)/2), dengan A sebagai prefaktor dan d sebagai jarak kode ganjil. Hubungan ini merupakan pendekatan pedagogis, bukan jaminan kinerja universal, karena nilai ambang dan prefaktor bergantung pada kode serta model perangkat. (Nielsen &amp; Chuang, 2010, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah peluang error fisik per operasi, p_th adalah ambang error dalam model yang sama, d adalah jarak kode tak berdimensi, A adalah prefaktor tak berdimensi, dan p_L adalah peluang error logis tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_L ≈ A(p/p_th)^((d+1)/2). Langkah 1: hitung rasio x = p/p_th. Langkah 2: hitung p_L ≈ A x^((d+1)/2) untuk nilai d yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil parameter ilustratif p = 10⁻³, p_th = 10⁻², A = 0,1, dan d = 5; maka x = 0,1 dan p_L ≈ 0,1 × 0,1³ = 0,0001 = 10⁻⁴. Latihan: dengan parameter sama tetapi d = 3, hitung p_L (Jawaban: 0,1 × 0,1² = 0,001 = 10⁻³).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 18B menjelaskan motivasi koreksi kesalahan, sedangkan 18D menerapkan pertimbangan sumber daya pada rancangan 100-qubit sederhana.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan p_th sebagai batas universal yang berlaku untuk semua perangkat, kode, dan model noise merupakan generalisasi yang tidak sah.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sintesis desain arsitektur 100-qubit sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini meminta pembaca menyusun rancangan sumber daya 100 qubit yang membedakan peran qubit data dan qubit pengukuran tanpa mengklaimnya sebagai prosesor toleran kesalahan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung alokasi qubit, proporsi tiap kelompok, dan jumlah pasangan interaksi yang diperlukan dalam contoh kisi berukuran 10 × 10.</p>
  <h4>Poin bahasan</h4><p>Kisi persegi 10 × 10 memuat 100 posisi qubit, sehingga pembagian hipotetis 80 qubit data dan 20 qubit pengukuran memenuhi batas jumlah fisik yang ditetapkan. Pembagian tersebut hanya latihan akuntansi arsitektur dan tidak dengan sendirinya memenuhi kebutuhan pengukuran sindrom suatu kode tertentu. (Nielsen &amp; Chuang, 2010, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah qubit fisik, N_d adalah jumlah qubit data, N_m adalah jumlah qubit pengukuran, f_d adalah fraksi qubit data tanpa satuan, dan E adalah jumlah sisi interaksi kisi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>N = N_d + N_m dan f_d = N_d/N. Langkah 1: jumlahkan N_d dan N_m untuk memeriksa batas N = 100. Langkah 2: bagi N_d dengan N untuk memperoleh f_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_d = 80 dan N_m = 20, N = 80 + 20 = 100 dan f_d = 80/100 = 0,8 = 80%. Latihan: jika N_d = 72 dan N_m = 28, hitung f_d (Jawaban: 72/100 = 0,72 = 72%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 18C memberi konteks sasaran toleransi kesalahan, sedangkan 18E menguji penguasaan materi melalui evaluasi terukur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alokasi 80 qubit data dan 20 qubit pengukuran otomatis cukup untuk suatu kode koreksi tertentu mengabaikan kebutuhan struktur pengukuran dan konektivitas kode tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 14</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merancang pemeriksaan ringkas yang mengukur cakupan materi 18 bab Buku 14 dengan satu butir representatif untuk setiap bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung persentase jawaban benar dari 18 butir dan mengidentifikasi jumlah butir yang perlu ditinjau ulang.</p>
  <h4>Poin bahasan</h4><p>Dengan satu butir bernilai sama untuk tiap bab, skor proporsi adalah S = c/18, dengan c sebagai jumlah jawaban benar. Persentase penguasaan deskriptif adalah 100S%, tetapi hasil tersebut tidak membuktikan penguasaan setiap konsep secara mendalam. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>c adalah jumlah jawaban benar dalam butir, S adalah proporsi skor tanpa satuan, dan 18 adalah jumlah butir serta bab yang dicakup.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = c/18 dan persentase = 100c/18%. Langkah 1: hitung jumlah jawaban benar c. Langkah 2: bagi c dengan 18, lalu kalikan hasilnya dengan 100 untuk memperoleh persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c = 15, persentase = 100 × 15/18 = 83,333…%, atau 83,33% jika dibulatkan ke dua angka desimal; jumlah butir salah adalah 18 − 15 = 3. Latihan: jika benar 16 butir, hitung persentase sampai dua angka desimal (Jawaban: 100 × 16/18 = 88,89%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas implementasi kode koreksi kesalahan Buku 11 maupun kanal noise rinci Buku 15.</p>
  <h4>Keterkaitan</h4><p>Subbab 18D menjadi latihan sintesis desain sebelum evaluasi penutup yang mengukur cakupan 18 bab Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung skor 15 dari 18 sebagai 15% keliru karena persentase harus membagi jumlah benar dengan jumlah seluruh butir.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Nielsen, M. A., &amp; Chuang, I. L. (2010). Quantum Computation and Quantum Information (10th Anniversary ed.). Cambridge University Press. ISBN 978-1-107-00217-3.</li>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (2nd ed.). Plenum Press. ISBN 978-0-306-44790-7.</li>
<li>Koch, J., Yu, T. M., Gambetta, J., Houck, A. A., Schuster, D. I., Majer, J., Blais, A., Devoret, M. H., Girvin, S. M., &amp; Schoelkopf, R. J. (2007). Charge-insensitive qubit design derived from the Cooper pair box. Physical Review A, 76, 042319. DOI: 10.1103/PhysRevA.76.042319.</li>
<li>Krantz, P., Kjaergaard, M., Yan, F., Orlando, T. P., Gustavsson, S., &amp; Oliver, W. D. (2019). A quantum engineer's guide to superconducting qubits. Applied Physics Reviews, 6, 021318. DOI: 10.1063/1.5089550.</li>
<li>Bruzewicz, C. D., Chiaverini, J., McConnell, R., &amp; Sage, J. M. (2019). Trapped-ion quantum computing: Progress and challenges. Applied Physics Reviews, 6, 021314. DOI: 10.1063/1.5088164.</li>
</ul>