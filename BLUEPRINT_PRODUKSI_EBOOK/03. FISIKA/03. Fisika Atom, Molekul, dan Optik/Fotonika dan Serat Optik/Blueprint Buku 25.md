<h1>Fotonik untuk Lidar dan Pengukuran Jarak</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip penginderaan jarak optik berbasis fotonika: dToF, iToF/phase-shift, FMCW LiDAR, sumber laser 905/1550 nm, persamaan jangkauan LiDAR, detektor PIN/APD/SPAD/SiPM, derau/SNR, pemindaian berkas, TCSPC, kalibrasi, pemrosesan point cloud dasar, keamanan mata IEC 60825-1, serta aplikasi kendaraan otonom dan drone. Interferometri jarak presisi dibahas di rumpun Laser dan Optika Kuantum (Buku 26-27).</p>

<details>
<summary><h2>Bab 1: Fondasi Penginderaan Jarak Berbasis Cahaya (LiDAR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan prinsip pengukuran jarak LiDAR, pilihan arsitektur dan panjang gelombang, serta batas kinerja sistem tanpa menguraikan teknik interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Evolusi pengukuran jarak optik dibanding radar dan ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan cara radar, ultrasonik, dan LiDAR memperoleh jarak dari waktu tempuh gelombang serta konsekuensi panjang gelombangnya terhadap resolusi dan medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak dari waktu tempuh pulang-pergi untuk gelombang elektromagnetik dan gelombang bunyi serta menjelaskan satu perbedaan praktis ketiganya.</p>
  <h4>Poin bahasan</h4><p>Untuk pengukuran waktu tempuh pulang-pergi, jarak target adalah setengah hasil kali kecepatan rambat gelombang dan waktu tempuh, dengan kecepatan rambat bergantung pada medium. LiDAR memakai cahaya dan dapat menghasilkan berkas sempit, sedangkan radar memakai gelombang radio dan ultrasonik memakai gelombang mekanis yang memerlukan medium material (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak satu arah dalam meter (m), Δt adalah waktu tempuh pulang-pergi dalam sekon (s), c = 299 792 458 m/s adalah kecepatan cahaya dalam vakum, dan v_s adalah kecepatan bunyi dalam medium dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = vΔt/2. Langkah 1: tentukan v sesuai medium dan ukur Δt pulang-pergi. Langkah 2: kalikan v dengan Δt lalu bagi dua.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target LiDAR dengan Δt = 1,000 µs di vakum, R = (299 792 458 m/s)(1,000 × 10⁻⁶ s)/2 = 149,896229 m. Latihan: jika gema ultrasonik di udara bersuhu sekitar 20 °C kembali dalam 10,0 ms dan v_s = 343 m/s, berapa jaraknya? (Jawaban: 1,715 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip perbandingan dan waktu tempuh, bukan pemrosesan radar koheren atau akustik bawah air secara mendalam, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 1 dan menjadi dasar bagi klasifikasi metode LiDAR pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengalikan kecepatan rambat dengan waktu pulang-pergi tanpa membagi dua, sehingga jarak terhitung dua kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi LiDAR: pulsed ToF, phase-shift, dan FMCW</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pengukuran waktu pulsa, fase modulasi intensitas, dan frekuensi beat pada LiDAR FMCW beserta batas ambigu jaraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak pulsed ToF dan phase-shift serta menentukan jarak ambigu maksimum untuk satu frekuensi modulasi.</p>
  <h4>Poin bahasan</h4><p>Pada pulsed ToF, jarak diperoleh dari selang waktu antara pulsa pancar dan gema, sedangkan phase-shift mengubah beda fase modulasi menjadi jarak yang periodik terhadap panjang gelombang modulasi. Pada FMCW, pencampuran sinyal pancar yang berubah frekuensi dengan sinyal pantul menghasilkan frekuensi beat yang terkait dengan waktu tunda (Saleh &amp; Teich, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt adalah waktu tunda pulang-pergi dalam sekon (s), Δφ adalah beda fase dalam radian (rad), f_m adalah frekuensi modulasi intensitas dalam hertz (Hz), R adalah jarak dalam meter (m), dan f_b adalah frekuensi beat dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pulsed ToF: R = cΔt/2. Phase-shift: R = cΔφ/(4πf_m), dengan jarak ambigu maksimum R_amb = c/(2f_m). Langkah 1: ukur Δt atau Δφ dan tetapkan c serta f_m. Langkah 2: substitusikan nilai terukur ke persamaan yang sesuai dan periksa apakah R berada dalam rentang tak ambigu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_m = 20,0 MHz dan Δφ = π/2 rad, R = (299 792 458)(π/2)/(4π × 20,0 × 10⁶) = 1,8737028625 m, sedangkan R_amb = 299 792 458/(2 × 20,0 × 10⁶) = 7,49481145 m. Latihan: berapa R_amb pada f_m = 10,0 MHz? (Jawaban: 14,9896229 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip pengukuran dan ambiguitas dasar, bukan rancangan detail laser chirp, pencampur optik, atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan mendahului pembahasan pengaruh panjang gelombang pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Pada phase-shift, penggunaan Δφ tanpa memperhitungkan pengulangan fase 2π dapat menyebabkan jarak di luar R_amb salah ditafsirkan sebagai jarak yang lebih pendek.</p>
  </details>
  <details>
  <summary><h3>C. Peran panjang gelombang 905 nm vs 1550 nm terhadap atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan energi foton pada 905 nm dan 1550 nm serta menjelaskan bahwa transmisi atmosfer dan keselamatan mata bergantung pada panjang gelombang, lintasan, dan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton untuk kedua panjang gelombang dan mengidentifikasi mengapa transmisi atmosfer tidak dapat ditentukan dari panjang gelombang saja.</p>
  <h4>Poin bahasan</h4><p>Energi foton berbanding terbalik dengan panjang gelombang, sehingga foton 905 nm memiliki energi lebih besar daripada foton 1550 nm. Jendela transmisi atmosfer, hamburan, serapan, dan batas keselamatan mata dipengaruhi spektrum sumber, keadaan atmosfer, serta parameter paparan, sehingga angka keselamatan tidak dapat disimpulkan hanya dari panjang gelombang (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi foton dalam joule (J), h = 6,62607015 × 10⁻³⁴ J·s adalah konstanta Planck, c = 299 792 458 m/s, dan λ adalah panjang gelombang dalam meter (m) atau nanometer (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah λ dari nm ke m dengan mengalikan 10⁻⁹. Langkah 2: hitung hc/λ dan, bila diperlukan, ubah joule ke elektronvolt dengan 1 eV = 1,602176634 × 10⁻¹⁹ J.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 905 nm, E = hc/λ = 2,196 × 10⁻¹⁹ J, sekitar 1,370 eV; pada 1550 nm, E = 1,281 × 10⁻¹⁹ J, sekitar 0,800 eV. Latihan: berapa energi foton pada 1000 nm? (Jawaban: 1,986445857 × 10⁻¹⁹ J, sekitar 1,239841984 eV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perbandingan spektral dan prinsip atmosfer secara kualitatif, bukan penilaian kepatuhan keselamatan laser atau model radiatif atmosfer terperinci, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti klasifikasi pada subbab B dan menyediakan dasar pemilihan sumber untuk arsitektur sistem pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah menganggap 1550 nm selalu aman bagi mata atau selalu lebih baik menembus atmosfer tanpa mengevaluasi daya, durasi paparan, spektrum, dan kondisi lintasan.</p>
  </details>
  <details>
  <summary><h3>D. Arsitektur blok sistem: pemancar, pemindai, penerima, DSP</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri aliran sinyal dari sumber laser melalui optik pemindai dan penerima hingga pemrosesan digital yang menghasilkan jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan fungsi empat blok utama dan menghitung jarak dari waktu tunda hasil keluaran DSP.</p>
  <h4>Poin bahasan</h4><p>Pemancar membangkitkan pulsa atau modulasi optik, pemindai mengarahkan berkas, dan penerima mengumpulkan gema lalu mengubahnya menjadi sinyal listrik. DSP mendeteksi waktu atau fase, mengoreksi kalibrasi dan gangguan, kemudian mengubah hasil ukur menjadi jarak (Saleh &amp; Teich, 2019, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>DSP adalah pemrosesan sinyal digital; Δt adalah waktu tunda pulang-pergi dalam sekon (s); c adalah kecepatan cahaya dalam vakum, 299 792 458 m/s; R adalah jarak dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = cΔt/2. Langkah 1: deteksi gema dan estimasi Δt setelah koreksi waktu tunda internal sistem. Langkah 2: kalikan Δt dengan c dan bagi hasilnya dengan dua untuk memperoleh R.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika DSP mengukur Δt = 2,000 µs setelah koreksi tunda internal, R = (299 792 458 m/s)(2,000 × 10⁻⁶ s)/2 = 299,792458 m. Latihan: berapa jarak untuk Δt = 0,500 µs? (Jawaban: 74,9481145 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan fungsi blok dan aliran sinyal, bukan desain rangkaian elektronik, algoritme pelacakan objek, atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pembahasan panjang gelombang pada subbab C dan mendahului analisis batas kinerja pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tunda internal antara pemancar, penerima, dan elektronika akan menimbulkan bias jarak sistematik meskipun pengukuran Δt gema dilakukan dengan presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Batas resolusi spasial dan jangkauan maksimum teoritis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan resolusi jarak dengan lebar pulsa atau lebar pita modulasi serta menjelaskan bahwa jangkauan nyata dibatasi pula oleh anggaran daya dan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resolusi jarak ideal dari lebar pulsa dan lebar pita FMCW serta membedakannya dari jangkauan maksimum praktis.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa berdurasi τ, pemisahan jarak ideal berdasarkan durasi adalah ΔR = cτ/2, sedangkan resolusi rentang FMCW ideal untuk lebar pita sapuan B adalah ΔR = c/(2B). Jangkauan maksimum bukan hanya fungsi resolusi, karena daya pancar, bukaan optik, reflektivitas target, atenuasi, derau, dan ambang deteksi turut menentukan apakah gema dapat diukur (Saleh &amp; Teich, 2019, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔR adalah resolusi jarak dalam meter (m), τ adalah durasi pulsa dalam sekon (s), B adalah lebar pita modulasi dalam hertz (Hz), dan c = 299 792 458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pulsa: ΔR = cτ/2; FMCW: ΔR = c/(2B). Langkah 1: pilih model sesuai bentuk sinyal lalu ubah τ atau B ke satuan SI. Langkah 2: substitusikan nilainya untuk memperoleh resolusi ideal, bukan jangkauan deteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pulsa dengan τ = 10,0 ns, ΔR = (299 792 458)(10,0 × 10⁻⁹)/2 = 1,49896229 m; untuk FMCW dengan B = 1,00 GHz, ΔR = 299 792 458/(2 × 1,00 × 10⁹) = 0,149896229 m. Latihan: tentukan resolusi pulsa untuk τ = 2,00 ns. (Jawaban: 0,299792458 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas ideal resolusi dan faktor jangkauan secara konseptual, bukan perancangan anggaran daya lengkap atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti uraian arsitektur pada subbab D dan menyiapkan pembaca untuk memahami cakupan buku pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan resolusi jarak dengan jangkauan maksimum adalah keliru karena dua target dapat terpisah secara teoretis tetapi gema target jauh tetap berada di bawah ambang deteksi.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 25 terhadap rumpun Laser dan Optika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial Buku 25 sebagai pengantar fotonik LiDAR dan pengukuran jarak, serta memetakan topik lanjut ke Buku 26-27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan topik pengukuran LiDAR dasar ke Buku 25 dan mengenali bahwa interferometri jarak presisi berada di luar cakupan buku ini.</p>
  <h4>Poin bahasan</h4><p>Buku 25 membahas prinsip sumber dan deteksi optik, pengukuran waktu tempuh, pemindaian, pemrosesan sinyal, serta batas kinerja LiDAR pada tingkat sistem. Pembahasan interferometri jarak presisi dan pengembangan lebih lanjut dalam rumpun Laser dan Optika Kuantum ditempatkan pada Buku 26-27 (Saleh &amp; Teich, 2019, Ch. 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 25 adalah ruang lingkup editorial untuk fotonik LiDAR dan pengukuran jarak; Buku 26-27 adalah bagian rumpun Laser dan Optika Kuantum; interferometri jarak presisi adalah pengukuran jarak berbasis informasi fase interferometrik dengan ketelitian tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada persamaan fisika tunggal untuk pembagian cakupan editorial. Langkah 1: klasifikasikan materi berdasarkan tujuan utamanya, yakni prinsip sistem LiDAR atau metode interferometri presisi. Langkah 2: tempatkan materi prinsip sistem LiDAR di Buku 25 dan materi interferometri presisi di Buku 26-27.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus klasifikasi: penghitungan jarak dari waktu pulang-pergi pulsa termasuk Buku 25, sedangkan pembahasan metode interferometrik untuk pengukuran jarak presisi termasuk Buku 26-27. Latihan: ke mana pembahasan arsitektur pemancar, pemindai, penerima, dan DSP ditempatkan? (Jawaban: Buku 25.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan pembagian editorial dan tidak mengembangkan teori interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 1 setelah subbab E dan merangkum batas cakupan yang berlaku untuk bab-bab berikutnya dalam Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan cakupan adalah memasukkan analisis interferometri jarak presisi ke pembahasan dasar LiDAR Buku 25 sehingga batas antara pengukuran sistem dan rumpun Buku 26-27 menjadi kabur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Direct Time-of-Flight (dToF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengukuran jarak berbasis selang waktu pulang-pergi pulsa laser, ketidakpastian pewaktuan, ambiguitas akibat PRF, penentuan waktu tiba, dan pemisahan gema, tanpa membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <details>
  <summary><h3>A. Hubungan dasar jarak R = c t / 2 dan ketepatan pewaktuan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan jarak satu arah dengan waktu pulang-pergi pulsa dan menunjukkan bagaimana galat waktu memengaruhi galat jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak dan ketidakpastiannya dari waktu tempuh terukur beserta ketidakpastian waktu yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk target diam dan lintasan pulang-pergi melalui medium berindeks bias mendekati satu, jarak satu arah ialah R = ct/2, dengan c = 299 792 458 m/s di vakum. Ketidakpastian waktu baku σt memberi ketidakpastian jarak σR = cσt/2; dalam udara, penggunaan c vakum merupakan pendekatan yang perlu dinilai menurut akurasi yang dituju (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak satu arah dalam meter (m), t adalah waktu pulang-pergi dalam sekon (s), c adalah laju cahaya dalam vakum dalam meter per sekon (m/s), dan σt serta σR masing-masing adalah ketidakpastian baku waktu dan jarak.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = ct/2 dan σR = cσt/2. Langkah 1: ukur t dan tentukan σt dalam sekon. Langkah 2: hitung R dan σR dengan mengalikan masing-masing t dan σt dengan c/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: t = 20,0 µs dan σt = 1,0 ns. R = 299 792 458 × 20,0 × 10⁻⁶ / 2 = 2 997,92458 m, sedangkan σR = 299 792 458 × 1,0 × 10⁻⁹ / 2 = 0,149896229 m; jadi R = 2 997,92 m dengan ketidakpastian baku 0,15 m. Latihan: berapa jarak untuk t = 10,0 µs? (Jawaban: 1 498,96229 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan koreksi indeks bias atmosfer secara rinci dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang resolusi jarak dan bagi subbab C tentang batas jarak tak ambigu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai R = ct tanpa membagi dua, sehingga jarak hasil menjadi dua kali jarak pulang-pergi yang benar.</p>
  </details>
  <details>
  <summary><h3>B. Resolusi jarak terhadap lebar pulsa dan jitter TDC</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan resolusi yang dibatasi durasi pulsa dari ketidakpastian jarak yang ditimbulkan jitter pewaktu digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skala resolusi akibat lebar pulsa serta kontribusi jitter TDC terhadap ketidakpastian jarak.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa berdurasi τ, pemisahan waktu antar-gema yang lebih kecil daripada τ umumnya sulit dibedakan pada sistem tanpa pemrosesan bentuk gelombang lanjutan, sehingga skala resolusi jarak nominalnya ΔR ≈ cτ/2. Jitter TDC dengan simpangan baku σTDC berkontribusi σR,TDC = cσTDC/2; bila sumber galat waktu independen, kontribusinya dapat digabungkan dengan jumlah kuadrat (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>τ adalah lebar pulsa dalam sekon (s), ΔR adalah resolusi jarak nominal dalam meter (m), σTDC adalah jitter TDC dalam sekon (s), dan TDC berarti pengubah waktu-ke-digital.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔR ≈ cτ/2 dan σR,TDC = cσTDC/2; untuk jitter independen, σt,total = √(σTDC² + σlain²). Langkah 1: ubah τ dan σTDC ke sekon. Langkah 2: kalikan masing-masing dengan c/2 untuk memperoleh skala jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: τ = 5,00 ns dan σTDC = 100 ps. ΔR ≈ 299 792 458 × 5,00 × 10⁻⁹ / 2 = 0,749481145 m; σR,TDC = 299 792 458 × 100 × 10⁻¹² / 2 = 0,0149896229 m. Latihan: hitung σR,TDC untuk jitter 200 ps. (Jawaban: 0,0299792458 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas resolusi temporal dan kontribusi jitter, bukan pemulihan bentuk pulsa melalui dekonvolusi atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan mendahului subbab C yang menetapkan batas jarak berdasarkan PRF.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan jitter TDC dengan lebar pulsa, padahal keduanya merupakan kontribusi berbeda yang perlu dinilai terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Maximum Unambiguous Range (MUR) dari PRF laser</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan frekuensi pengulangan pulsa dengan jarak maksimum yang dapat dipasangkan tanpa salah identifikasi periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung MUR dari PRF dan menilai apakah gema target kembali sebelum pulsa berikutnya dipancarkan.</p>
  <h4>Poin bahasan</h4><p>Dengan PRF tetap dan tanpa pengodean pulsa atau pemisahan periode lain, waktu pulang-pergi harus lebih kecil daripada periode pengulangan T = 1/PRF agar gema tidak tertukar dengan gema dari pulsa berikutnya. Karena T = 1/PRF, MUR konvensional ialah Rmax = c/(2 PRF), dengan batas praktis dapat lebih kecil akibat waktu blanking dan kebutuhan waktu aman (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>PRF adalah frekuensi pengulangan pulsa dalam hertz (Hz), T adalah periode pulsa dalam sekon (s), dan MUR atau Rmax adalah jarak maksimum tak ambigu dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>T = 1/PRF dan Rmax = cT/2 = c/(2 PRF). Langkah 1: hitung periode T dari kebalikan PRF. Langkah 2: hitung cT/2 untuk memperoleh MUR ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: PRF = 10,0 kHz = 10 000 Hz. T = 1/10 000 = 100 µs dan Rmax = 299 792 458 × 100 × 10⁻⁶ / 2 = 14 989,6229 m. Latihan: tentukan MUR ideal pada PRF 20,0 kHz. (Jawaban: 7 494,81145 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas MUR ideal untuk PRF tetap tanpa pengodean pulsa dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan mendahului subbab D tentang penentuan waktu tiba serta koreksi time-walk.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai c/PRF sebagai MUR dan melupakan faktor dua untuk lintasan pulang-pergi.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi ambang konstan (CFD) dan koreksi time-walk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bias waktu tiba akibat amplitudo gema yang berubah dan penggunaan CFD atau koreksi terkalibrasi untuk menguranginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung time-walk pada model tepi linear dan menerapkan koreksi berdasarkan amplitudo yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Pada deteksi ambang tetap, perubahan amplitudo gema mengubah waktu saat sinyal melintasi ambang dan menimbulkan time-walk; untuk tepi naik linear berdurasi T dan amplitudo A, waktu lintas ambang Vth adalah tth = t0 + T Vth/A. CFD membentuk ambang sebagai fraksi amplitudo pulsa sehingga waktu lintas idealnya lebih tidak bergantung pada amplitudo, sedangkan koreksi time-walk dapat memakai model atau tabel kalibrasi yang sesuai perangkat (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>CFD adalah constant-fraction discriminator atau diskriminator fraksi konstan; Vth dan A adalah tegangan ambang dan amplitudo dalam volt (V), T adalah durasi tepi linear dalam sekon (s), dan t0 adalah waktu awal tepi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>tth = t0 + T Vth/A; koreksi relatif terhadap amplitudo acuan Aref ialah Δt = T Vth(1/A − 1/Aref), sehingga tcorr = tth − Δt. Langkah 1: ukur A dan tth serta tentukan T, Vth, dan Aref melalui kalibrasi. Langkah 2: hitung Δt lalu kurangi dari tth.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: T = 10,0 ns, Vth = 0,20 V, t0 = 0, amplitudo A = 1,00 V, dan amplitudo acuan Aref = 0,50 V. tth = 10,0 × 0,20/1,00 = 2,00 ns; Δt = 10,0 × 0,20 × (1/1,00 − 1/0,50) = −2,00 ns; tcorr = 2,00 − (−2,00) = 4,00 ns, sama dengan waktu lintas pada amplitudo acuan. Latihan: hitung tth untuk A = 0,80 V dengan parameter yang sama. (Jawaban: 2,50 ns.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penentuan waktu pulsa dan koreksi ambang, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C dan mendahului subbab E tentang deteksi beberapa gema.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap ambang tetap menghasilkan waktu tiba bebas amplitudo, padahal amplitudo yang lebih kecil melintasi ambang lebih lambat pada tepi naik.</p>
  </details>
  <details>
  <summary><h3>E. Multi-echo detection untuk menembus daun atau debu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemisahan beberapa gema sepanjang satu garis pandang agar pantulan dari lapisan berbeda tidak direduksi menjadi satu jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah waktu beberapa puncak gema menjadi jarak dan menentukan pemisahan jarak antargema.</p>
  <h4>Poin bahasan</h4><p>Detektor multi-gema merekam beberapa puncak pantulan dalam satu jendela waktu, lalu mengubah setiap waktu tiba menjadi jarak menggunakan Rᵢ = ctᵢ/2; pemisahan yang memadai bergantung pada lebar pulsa, respons detektor, dan jitter waktu. Gema dari celah vegetasi atau partikel debu dapat menunjukkan pantulan dari lapisan berbeda, tetapi deteksi multi-gema tidak menjamin penetrasi atau identifikasi material dan dapat dipengaruhi pantulan lemah serta derau (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-echo detection adalah deteksi lebih dari satu gema dalam satu jendela pengukuran; tᵢ adalah waktu pulang-pergi gema ke-i dalam sekon (s), Rᵢ adalah jarak gema ke-i dalam meter (m), dan ΔRᵢⱼ adalah selisih jarak antargema dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rᵢ = ctᵢ/2 dan ΔRᵢⱼ = c|tᵢ − tⱼ|/2. Langkah 1: deteksi waktu tiba tiap puncak gema terhadap pemicu pulsa. Langkah 2: hitung jarak tiap gema dan selisih jarak dengan persamaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dua gema terdeteksi pada t₁ = 20,0 µs dan t₂ = 22,0 µs. R₁ = 299 792 458 × 20,0 × 10⁻⁶ / 2 = 2 997,92458 m; R₂ = 299 792 458 × 22,0 × 10⁻⁶ / 2 = 3 297,716? m, dan ΔR₁₂ = 299 792 458 × 2,0 × 10⁻⁶ / 2 = 299,792458 m. Latihan: berapa pemisahan jarak untuk selisih waktu 1,0 µs? (Jawaban: 149,896229 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemisahan gema dari lapisan sepanjang garis pandang, bukan klasifikasi material, rekonstruksi tomografi, atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab D dan menutup Bab 2 setelah dasar jarak, resolusi, MUR, serta koreksi waktu tiba.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap setiap puncak tambahan pasti berasal dari lapisan objek berbeda, padahal pantulan multipantul dan derau juga dapat membentuk puncak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Prinsip Indirect ToF (iToF) dan Phase-Shift</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan, pembacaan, pembukaan ambiguitas, dan batas ketelitian jarak pada iToF berbasis modulasi fase, tanpa menguraikan rancangan rangkaian sensor atau metode interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Modulasi amplitudo kontinu dan pengukuran beda fasa</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pengukuran waktu tempuh pulang-pergi sebagai beda fase antara gelombang modulasi cahaya yang dipancarkan dan sinyal pantul yang diterima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak dari frekuensi modulasi dan beda fase terukur untuk kasus tanpa ambiguitas.</p>
  <h4>Poin bahasan</h4><p>Sumber memancarkan intensitas termodulasi sinusoidal pada frekuensi f_m, sedangkan lintasan pulang-pergi menunda sinyal pantul sebesar 2R/c. Detektor membandingkan fase sinyal pantul terhadap referensi pemancar, dengan fase dinyatakan dalam radian. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak satu arah dalam meter (m), c adalah laju cahaya dalam vakum sebesar 299 792 458 m/s, f_m adalah frekuensi modulasi dalam hertz (Hz), dan Δφ adalah beda fase dalam radian (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δφ = 4πf_mR/c dan R = cΔφ/(4πf_m). Langkah 1: ukur Δφ dan tetapkan f_m; langkah 2: substitusikan keduanya ke persamaan jarak dengan fase dalam radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_m = 50 MHz dan Δφ = 0,5 rad, R = (299 792 458 × 0,5)/(4π × 50 000 000) = 0,238732414 m. Jawaban: jarak 0,238732 m; Latihan: hitung jarak untuk Δφ = 1 rad pada frekuensi yang sama (Jawaban: 0,477464829 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip modulasi kontinu dan beda fase dasar, bukan pembukaan ambiguitas atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi perhitungan eksplisit jarak dari Δφ pada Subbab B dan mengikuti pengantar pengukuran jarak iToF dalam bab ini.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor 2π, bukan 4π, pada persamaan jarak mengabaikan lintasan pulang-pergi dan menghasilkan jarak dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan jarak dari pergeseran fasa delta phi</h3></summary>
  <p><strong>Catatan:</strong> Fokuskan perhitungan pada konversi beda fase terukur menjadi jarak satu arah dengan frekuensi modulasi yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh jarak dalam meter dari pasangan nilai f_m dan Δφ serta mempertahankan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Fase perlu dinyatakan dalam radian ketika digunakan langsung pada persamaan R = cΔφ/(4πf_m). Nilai fase hasil pengukuran umumnya terbungkus dalam rentang 0 sampai 2π, sehingga hasil perhitungan merupakan jarak modulo c/(2f_m). (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Δφ adalah beda fase terbungkus dalam radian (rad), f_m adalah frekuensi modulasi dalam hertz (Hz), R adalah jarak satu arah dalam meter (m), dan R_amb adalah periode jarak tak ambigu dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>R = cΔφ/(4πf_m), dengan R_amb = c/(2f_m). Langkah 1: pastikan Δφ dalam radian dan f_m dalam hertz; langkah 2: hitung R menggunakan persamaan pertama dan periksa apakah R di bawah R_amb.</p>
  <h4>Contoh &amp; latihan</h4><p></p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada satu frekuensi dan satu fase terbungkus, bukan estimasi jarak dengan beberapa frekuensi atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prinsip pada Subbab A dan menyediakan besaran fase yang akan digunakan untuk mengatasi ambiguitas pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan fase dalam derajat langsung ke persamaan berbasis radian tanpa konversi menghasilkan nilai jarak yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Ambiguitas pembungkusan fasa dan teknik dual-frequency</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bahwa fase terbungkus berulang terhadap jarak dan bahwa dua frekuensi modulasi dapat memperbesar rentang tak ambigu melalui frekuensi selisihnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rentang tak ambigu dual-frequency dan memulihkan jarak dari beda fase antarfrekuesi pada contoh ideal.</p>
  <h4>Poin bahasan</h4><p>Pada satu frekuensi, jarak tak ambigu adalah c/(2f_m), sehingga beberapa jarak berbeda dapat menghasilkan fase terbungkus yang sama. Untuk dua frekuensi berdekatan, beda fasenya berkaitan dengan selisih frekuensi Δf dan memberikan rentang tak ambigu ideal c/(2|Δf|). (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>f_1 dan f_2 adalah frekuensi modulasi dalam hertz (Hz), Δf = |f_2 − f_1| dalam hertz (Hz), Δφ_1 dan Δφ_2 adalah fase terbungkus dalam radian (rad), dan R adalah jarak dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam kondisi ideal, R = c·wrap(Δφ_2 − Δφ_1)/(4πΔf), dengan rentang tak ambigu c/(2Δf); wrap memilih selisih fase bertanda yang sesuai dengan rentang jarak yang ditetapkan. Langkah 1: ukur kedua fase dan hitung selisih fase terbungkus; langkah 2: bagi selisih fase itu dengan 4πΔf lalu kalikan dengan c.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil f_1 = 20 MHz, f_2 = 21 MHz, dan R = 29,9792458 m. Fase idealnya masing-masing 0 rad dan 1,256637061 rad setelah pembungkusan, sehingga Δf = 1 MHz dan R = (299 792 458 × 1,256637061)/(4π × 1 000 000) = 29,9792458 m; rentang tak ambigu idealnya 149,896229 m. Jawaban: jarak pulih 29,9792458 m; Latihan: hitung rentang tak ambigu jika Δf = 2 MHz (Jawaban: 74,9481145 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembukaan ambiguitas fase secara dual-frequency ideal, bukan algoritme koreksi sistematis atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan persamaan fase pada Subbab B dan mendasari interpretasi sampel fase pada piksel empat-tap di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi pusat sebagai pengganti selisih frekuensi dalam persamaan dual-frequency meremehkan rentang tak ambigu secara drastis.</p>
  </details>
  <details>
  <summary><h3>D. Demodulasi empat-titik (4-tap pixel) pada sensor ToF 3D</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana empat sampel korelasi berfase berbeda pada satu piksel digunakan untuk memperoleh fase dan besaran sinyal pantul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi fase dengan fungsi atan2 dari empat nilai tap dan menjelaskan peran selisih tap berpasangan.</p>
  <h4>Poin bahasan</h4><p>Piksel empat-tap mengumpulkan muatan pada empat keadaan demodulasi yang berselisih seperempat periode untuk membentuk sampel korelasi Q_0 sampai Q_3. Untuk konvensi susunan tap yang dinyatakan di sini, fase diperoleh dari atan2(Q_3 − Q_1, Q_0 − Q_2), sedangkan besar sinyal korelasi sebanding dengan akar jumlah kuadrat kedua selisih tersebut. (Saleh &amp; Teich, 2019, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>Q_0, Q_1, Q_2, dan Q_3 adalah nilai muatan atau hitungan digital per tap dalam satuan sensor; φ adalah fase estimasi dalam radian (rad); atan2(y,x) mempertahankan kuadran tanda kedua argumennya.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ = atan2(Q_3 − Q_1, Q_0 − Q_2), lalu R = c·wrap(φ)/(4πf_m). Langkah 1: hitung X = Q_0 − Q_2 dan Y = Q_3 − Q_1; langkah 2: evaluasi atan2(Y,X), bungkus fase sesuai rentang sensor, lalu hitung jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q_0 = 100, Q_1 = 60, Q_2 = 20, dan Q_3 = 60, diperoleh X = 80 dan Y = 0 sehingga φ = atan2(0,80) = 0 rad; pada f_m = 50 MHz, R = 0 m. Jawaban: estimasi fase 0 rad dan jarak modulo 2,99792458 m adalah 0 m; Latihan: jika X = 0 dan Y = 80, tentukan fase (Jawaban: π/2 rad).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada estimasi fase ideal dari empat tap, bukan desain transistor piksel atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan fase pada Subbab B serta menyiapkan dasar perbandingan ketelitian sensor iToF dengan dToF pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan atan(Y/X) alih-alih atan2(Y,X) dapat menghilangkan informasi kuadran dan memberi fase yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ketelitian jarak dekat iToF vs dToF</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan ketelitian jarak dekat berdasarkan propagasi galat fase pada iToF dan galat waktu penerbangan pada dToF, tanpa menganggap salah satu metode selalu lebih unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakpastian jarak dari ketidakpastian fase atau waktu dan membandingkan kedua hasil dengan asumsi pengukuran yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk iToF, ketidakpastian fase kecil σ_φ menghasilkan ketidakpastian jarak σ_R = cσ_φ/(4πf_m), sedangkan pada dToF ketidakpastian waktu σ_t menghasilkan σ_R = cσ_t/2. Ketelitian aktual kedua metode bergantung pada frekuensi modulasi, rasio sinyal terhadap derau, resolusi waktu, bias kalibrasi, dan kondisi pengukuran, sehingga perbandingan harus menyebut asumsi tersebut. (Saleh &amp; Teich, 2019, Ch. 20)</p>
  <h4>Definisi &amp; notasi</h4><p>σ_R adalah ketidakpastian jarak satu arah dalam meter (m), σ_φ adalah ketidakpastian fase dalam radian (rad), σ_t adalah ketidakpastian waktu penerbangan dalam sekon (s), dan f_m adalah frekuensi modulasi dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_R,iToF = cσ_φ/(4πf_m) dan σ_R,dToF = cσ_t/2. Langkah 1: masukkan σ_φ dan f_m untuk memperoleh ketidakpastian iToF; langkah 2: masukkan σ_t untuk memperoleh ketidakpastian dToF dan bandingkan hasil pada asumsi setara yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan f_m = 50 MHz dan σ_φ = 0,010 rad, σ_R,iToF = (299 792 458 × 0,010)/(4π × 50 000 000) = 0,004771345 m. Dengan σ_t = 100 ps, σ_R,dToF = (299 792 458 × 100 × 10⁻¹²)/2 = 0,014989623 m; menurut asumsi galat ini, iToF memiliki ketidakpastian lebih kecil. Jawaban: 4,771 mm untuk iToF dan 14,990 mm untuk dToF; Latihan: hitung ketidakpastian dToF untuk σ_t = 50 ps (Jawaban: 0,007494811 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan propagasi ketidakpastian jarak dekat secara bersyarat, bukan menyatakan keunggulan universal atau membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai fase hasil demodulasi pada Subbab D dan menutup bab dengan membandingkan konsekuensi pengukuran iToF terhadap dToF.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan iToF selalu lebih teliti pada jarak dekat hanya dari resolusi fase tanpa memasukkan derau, kalibrasi, dan ketidakpastian waktu dToF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: FMCW LiDAR (Frequency-Modulated Continuous-Wave)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran jarak dan kecepatan dengan FMCW LiDAR monostatik berbasis chirp optik koheren, tanpa merinci rancangan pemroses sinyal atau interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Prinsip chirp frekuensi linier dan pencampuran koheren optik</h3></summary>
  <p><strong>Catatan:</strong> Uraian dibatasi pada chirp linier, penundaan pantulan, dan pembentukan sinyal beat saat medan pantul dicampur dengan medan laser lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi beat dari kemiringan chirp dan jarak sasaran diam menggunakan model monostatik.</p>
  <h4>Poin bahasan</h4><p>Laser memancarkan frekuensi yang berubah linier terhadap waktu, sedangkan pantulan tertunda sebesar τ=2R/c untuk sasaran diam pada jarak R. Pencampuran koheren medan pantul dan osilator lokal pada fotodetektor menghasilkan komponen beat yang frekuensinya sebanding dengan τ (Saleh &amp; Teich, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>f(t) adalah frekuensi optik sesaat dalam hertz (Hz); S adalah kemiringan chirp dalam hertz per detik (Hz/s); τ adalah waktu tunda pulang-pergi dalam sekon (s); R adalah jarak dalam meter (m); c=299 792 458 m/s adalah laju cahaya di vakum; f_b adalah frekuensi beat dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>f(t)=f_0+St; τ=2R/c; f_b=Sτ=2SR/c. Langkah 1: tentukan τ=2R/c dari jarak sasaran. Langkah 2: kalikan τ dengan S untuk memperoleh f_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S=1,00×10^12 Hz/s dan R=30,0 m, τ=60,0/299 792 458=2,001 384 571×10^-7 s dan f_b=Sτ=200 138,4571 Hz, sehingga dibulatkan menjadi 200,138 kHz. Latihan: tentukan f_b untuk R=15,0 m pada S yang sama (Jawaban: 100,069 kHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kalibrasi chirp nonlinier atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi B yang mengubah f_b menjadi jarak dan diikuti C yang menambahkan efek Doppler.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan f_b=SR/c pada susunan monostatik menghilangkan faktor dua karena waktu tunda mencakup perjalanan pergi dan pulang.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan jarak dari frekuensi beat (f_b) tanpa pulsa tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah memperoleh jarak dari frekuensi beat FMCW pada satu ramp linier untuk sasaran diam, bukan dari waktu kedatangan pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan R dari nilai f_b dan S, lalu memeriksa hasilnya dengan menghitung ulang frekuensi beat.</p>
  <h4>Poin bahasan</h4><p>Pada ramp linier, frekuensi pantulan tertinggal dari frekuensi osilator lokal sebesar hasil kali kemiringan chirp dan waktu tunda. Karena hubungan f_b=2SR/c berlaku pada sasaran diam, pengukuran jarak tidak mensyaratkan pemancaran pulsa berdaya puncak tinggi (Saleh &amp; Teich, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak monostatik dalam meter (m); f_b adalah frekuensi beat dalam hertz (Hz); S adalah kemiringan frekuensi chirp dalam hertz per detik (Hz/s); c adalah laju cahaya dalam vakum, 299 792 458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>R=cf_b/(2S). Langkah 1: ukur f_b pada ramp dan tetapkan S dalam Hz/s. Langkah 2: hitung R dengan mengalikan cf_b lalu membaginya dengan 2S.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_b=200 138,4571 Hz dan S=1,00×10^12 Hz/s, R=(299 792 458×200 138,4571)/(2×10^12)=30,0000 m. Latihan: hitung R untuk f_b=100 069,2286 Hz dengan S yang sama (Jawaban: 15,0000 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemrosesan banyak sasaran atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prinsip pada A dan menyediakan persamaan jarak yang dipadukan dengan pengukuran kecepatan pada C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f_b sebagai frekuensi optik pantulan, bukan selisih frekuensi setelah pencampuran, menghasilkan penafsiran jarak yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran kecepatan radial simultan melalui efek Doppler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemisahan kontribusi jarak dan Doppler dengan pasangan ramp naik dan ramp turun pada LiDAR monostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak dan kecepatan radial bertanda dari dua frekuensi beat serta menjelaskan konvensi tanda yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Gerak radial menggeser frekuensi pantulan melalui Doppler dengan magnitudo f_D=2|v|/λ pada konfigurasi monostatik, dengan λ panjang gelombang laser dan v kecepatan radial. Untuk konvensi sasaran mendekat positif dan frekuensi beat positif, pasangan ramp menghasilkan f_up=Sτ−f_D dan f_down=Sτ+f_D (Saleh &amp; Teich, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>f_up dan f_down adalah frekuensi beat pada ramp naik dan turun dalam hertz (Hz); τ adalah waktu tunda pulang-pergi dalam sekon (s); S adalah magnitudo kemiringan chirp dalam hertz per detik (Hz/s); λ adalah panjang gelombang dalam meter (m); v adalah kecepatan radial dalam meter per sekon (m/s); R adalah jarak dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>R=c(f_up+f_down)/(4S); v=λ(f_down−f_up)/4 untuk konvensi sasaran mendekat positif yang dinyatakan di atas. Langkah 1: jumlahkan kedua beat untuk memperoleh R. Langkah 2: kurangkan f_up dari f_down untuk memperoleh v dengan λ/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan S=1,00×10^12 Hz/s, λ=1,550×10^-6 m, R=30,0 m, dan sasaran mendekat pada v=10,0 m/s, f_D=2v/λ=12 903,2258 Hz serta Sτ=200 138,4571 Hz; maka f_up=187 235,2313 Hz dan f_down=213 041,6829 Hz. Rumus pasangan memberi R=30,0 m dan v=10,0 m/s. Latihan: bila f_up=190 kHz dan f_down=210 kHz pada S=1,00×10^12 Hz/s serta λ=1,550 μm, tentukan R dan v (Jawaban: R=29,9792 m; v=7,750 m/s mendekat).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas estimasi kecepatan dari rangkaian sasaran banyak atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai hubungan beat-jarak dari B dan diikuti D yang membahas pengaruh cahaya latar serta interferensi.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan pengurangan f_down−f_up tanpa mengubah konvensi tanda akan membalik tanda kecepatan radial.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan alami FMCW terhadap silau matahari dan interferensi</h3></summary>
  <p><strong>Catatan:</strong> Fokusnya adalah alasan pencampuran koheren dan pemilihan pita beat membantu menekan pengaruh cahaya matahari serta sumber optik tak koheren, tanpa menganggap gangguan hilang sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dua mekanisme penolakan gangguan dan mengidentifikasi kondisi ketika cahaya latar tetap meningkatkan derau.</p>
  <h4>Poin bahasan</h4><p>Fotodetektor dan pemroses dapat memilih komponen beat pada pita frekuensi yang ditentukan, sementara cahaya matahari yang tidak koheren dengan osilator lokal umumnya tidak membentuk beat sempit yang stabil. Filter optik sempit dan pemilihan pita listrik membantu menekan gangguan, tetapi foton latar tetap dapat menambah derau tembakan (Saleh &amp; Teich, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>f_b adalah frekuensi beat sasaran dalam hertz (Hz); B adalah lebar pita penerima listrik dalam hertz (Hz); Δλ adalah lebar pita filter optik dalam meter (m); P_bg adalah daya optik latar yang diterima dalam watt (W); derau tembakan adalah fluktuasi arus fotodetektor akibat sifat diskret foton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sasaran diam, f_b=2SR/c dan penerimaan beat dibatasi pada pita yang memuat f_b; untuk cahaya latar dekat λ_0, pita optik Δλ dapat dinyatakan sebagai Δν≈cΔλ/λ_0^2 saat Δλ≪λ_0. Langkah 1: hitung lokasi f_b sasaran dari S dan R. Langkah 2: tetapkan pita listrik yang mencakup beat sasaran dan gunakan filter optik untuk membatasi cahaya di luar pita laser.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ_0=1 550 nm dan filter Δλ=0,10 nm, lebar pita optik pendekatan adalah Δν≈(299 792 458×1,0×10^-10)/(1,550×10^-6)^2=12,48 GHz. Untuk S=1,00×10^12 Hz/s dan R=30,0 m, beat sasaran berada pada 200,138 kHz, sehingga penerima dapat memilih pita listrik di sekitar frekuensi itu; filter tidak menghapus derau tembakan dari foton latar yang lolos. Latihan: hitung beat untuk sasaran diam 15,0 m pada kemiringan yang sama (Jawaban: 100,069 kHz).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas algoritme penolakan gangguan adaptif atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pengukuran Doppler pada C dan diikuti E yang membahas syarat koherensi laser untuk menjaga beat stabil.</p>
  <h4>Kesalahan umum</h4><p>Menyebut FMCW kebal terhadap matahari mengabaikan derau tembakan yang tetap bertambah saat foton latar mencapai detektor.</p>
  </details>
  <details>
  <summary><h3>E. Kebutuhan lebar garis laser sempit dan panjang koherensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan lebar garis laser dengan kestabilan beat dan panjang koherensi yang diperlukan agar pantulan tertunda masih dapat bercampur secara efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu koherensi, panjang koherensi, dan batas jarak terkait untuk lebar garis laser Lorentzian tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk laser dengan profil garis Lorentzian berlebar garis Δν, koherensi medan meluruh terhadap waktu tunda sebagai exp(−πΔν|τ|), sehingga waktu koherensi karakteristiknya sekitar 1/(πΔν). Lebar garis yang sempit memperpanjang koherensi dan membantu mempertahankan kontras beat pada tunda pulang-pergi yang besar (Saleh &amp; Teich, 2019, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Δν adalah lebar garis laser Lorentzian dalam hertz (Hz); τ_c adalah waktu koherensi karakteristik dalam sekon (s); L_c adalah panjang koherensi dalam meter (m); c adalah laju cahaya dalam vakum, 299 792 458 m/s; R adalah jarak monostatik dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_c≈1/(πΔν); L_c=cτ_c=c/(πΔν); syarat karakteristik 2R/c≲τ_c memberi R≲c/(2πΔν). Langkah 1: hitung τ_c dari Δν. Langkah 2: kalikan τ_c dengan c untuk memperoleh L_c, atau gunakan R≲L_c/2 untuk batas jarak monostatik karakteristik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δν=100 kHz=1,00×10^5 Hz, τ_c≈1/(π×1,00×10^5)=3,183098862 μs, L_c≈954,9296586 m, dan batas jarak karakteristik monostatik R≲477,4648293 m. Latihan: tentukan L_c untuk Δν=200 kHz (Jawaban: 477,4648293 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengukuran panjang koherensi melalui interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup urutan setelah pembahasan penolakan gangguan pada D dan menggunakan tunda pulang-pergi yang diperkenalkan pada A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan panjang koherensi L_c dengan jangkauan monostatik mengabaikan bahwa tunda mencakup lintasan pergi dan pulang sehingga batas jarak karakteristiknya sekitar L_c/2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sumber Laser untuk Sistem LiDAR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, karakterisasi, dan pengondisian sumber laser untuk LiDAR berdasarkan panjang gelombang, energi pulsa, laju pengulangan, efisiensi, kolimasi, dan kestabilan termal, tanpa menguraikan pemrosesan sinyal atau pengukuran jarak presisi interferometrik.</p>
  <details>
  <summary><h3>A. Laser dioda berdenyut (EEL dan VCSEL) pada 905 nm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan geometri pancaran EEL dan VCSEL serta konsekuensinya bagi pemancaran pulsa 905 nm pada LiDAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan EEL dari VCSEL berdasarkan arah emisi dan menghitung energi pulsa dari daya puncak serta durasi pulsa.</p>
  <h4>Poin bahasan</h4><p>EEL memancarkan cahaya dari faset tepi rongga, sedangkan VCSEL memancarkannya tegak lurus terhadap permukaan wafer sehingga susunan pemancar dapat dibuat rapat. Pada pulsa persegi berdaya puncak 75 W dan berdurasi 5 ns, energi pulsa adalah 375 nJ, tanpa memperhitungkan bentuk tepi pulsa atau rugi optik. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>EEL: laser pemancar tepi; VCSEL: laser pemancar permukaan rongga vertikal; λ: panjang gelombang dalam meter (m); Pp: daya puncak dalam watt (W); τ: durasi pulsa dalam sekon (s); Ep: energi pulsa dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ep = Ppτ. Langkah 1: ubah τ ke sekon; langkah 2: kalikan Pp dalam watt dengan τ dalam sekon untuk memperoleh Ep dalam joule.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: EEL menghasilkan pulsa persegi dengan Pp = 75 W dan τ = 5 ns = 5 × 10⁻⁹ s. Ep = 75 × 5 × 10⁻⁹ = 3,75 × 10⁻⁷ J = 375 nJ. Latihan: berapa energi pulsa jika Pp = 40 W dan τ = 8 ns? (Jawaban: 320 nJ.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada sumber dioda 905 nm dan karakteristik pancarannya, bukan perancangan penerima atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar pemilihan sumber sebelum Subbab B membahas laser serat erbium 1550 nm.</p>
  <h4>Kesalahan umum</h4><p>Menganggap VCSEL dan EEL memiliki profil divergensi yang identik dapat menyebabkan rancangan optik kolimator tidak sesuai dengan karakteristik berkas masing-masing.</p>
  </details>
  <details>
  <summary><h3>B. Laser serat erbium (Er-fiber) 1550 nm untuk jarak jauh</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan laser serat erbium sekitar 1550 nm dan kaitan panjang gelombangnya dengan keselamatan mata serta rancangan LiDAR jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi pulsa laser serat dari daya rata-rata dan laju pengulangan serta menjelaskan alasan keselamatan mata tidak cukup ditentukan oleh panjang gelombang saja.</p>
  <h4>Poin bahasan</h4><p>Laser serat erbium memperoleh penguatan dari emisi terstimulasi ion Er³⁺ dalam medium serat dan dapat menghasilkan keluaran pada pita sekitar 1,55 µm. Panjang gelombang ini umumnya mendukung batas paparan mata yang berbeda dari 905 nm, tetapi klasifikasi keselamatan tetap bergantung pada energi, durasi, ukuran berkas, dan kondisi paparan. (Svelto, 2010, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Er-fiber: laser serat dengan ion erbium sebagai medium aktif; λ: panjang gelombang dalam meter (m); Pavg: daya optik rata-rata dalam watt (W); frep: laju pengulangan dalam hertz (Hz); Ep: energi pulsa dalam joule (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ep = Pavg/frep. Langkah 1: pastikan Pavg dinyatakan dalam watt dan frep dalam hertz; langkah 2: bagi Pavg dengan frep untuk memperoleh joule per pulsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: laser serat menghasilkan Pavg = 2 W pada frep = 100 kHz = 100.000 Hz. Ep = 2/100.000 = 0,00002 J = 20 µJ. Latihan: hitung energi pulsa untuk Pavg = 1,5 W dan frep = 50 kHz. (Jawaban: 30 µJ.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sumber Er-fiber dan pertimbangan keselamatan mata secara umum, bukan sertifikasi keselamatan produk atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memperluas pilihan panjang gelombang dari Subbab A dan menyiapkan perbandingan kuantitatif pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa laser 1550 nm selalu aman bagi mata tanpa mengevaluasi energi pulsa dan kondisi paparan merupakan kesalahan keselamatan.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan energi pulsa, laju pengulangan, dan efisiensi daya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan energi per pulsa, laju pengulangan, daya optik rata-rata, dan efisiensi konversi listrik ke optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya rata-rata dari energi pulsa dan laju pengulangan serta menentukan efisiensi optik terhadap daya listrik masukan.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa periodik, daya optik rata-rata sama dengan energi tiap pulsa dikalikan laju pengulangan, sehingga kenaikan laju pengulangan pada energi pulsa tetap menaikkan daya rata-rata. Efisiensi dinding-ke-optik didefinisikan sebagai daya optik rata-rata dibagi daya listrik masukan dan tidak sama dengan efisiensi kuantum internal dioda. (Saleh &amp; Teich, 2019, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Ep: energi pulsa (J); frep: laju pengulangan (Hz); Pavg: daya optik rata-rata (W); Pelec: daya listrik masukan (W); η: efisiensi dinding-ke-optik, tanpa satuan atau dalam persen (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pavg = Ep frep; η = Pavg/Pelec. Langkah 1: kalikan Ep dengan frep untuk memperoleh Pavg; langkah 2: bagi Pavg dengan Pelec dan kalikan 100% jika hasil dinyatakan sebagai persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Ep = 20 µJ, frep = 50 kHz, dan Pelec = 25 W. Pavg = 20 × 10⁻⁶ × 50.000 = 1 W; η = 1/25 = 0,04 = 4%. Latihan: Ep = 10 µJ, frep = 100 kHz, Pelec = 20 W. (Jawaban: Pavg = 1 W dan η = 5%.)</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada besaran rata-rata dan efisiensi konversi sumber, bukan optimasi keseluruhan anggaran daya LiDAR atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggabungkan parameter sumber dari Subbab A dan B, lalu menjadi dasar untuk memahami kebutuhan optik pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daya puncak pulsa dengan daya rata-rata mengabaikan durasi dan laju pengulangan sehingga menghasilkan anggaran daya yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian divergensi berkas dengan lensa kolimator</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kolimasi berkas laser dengan lensa dan perhitungan divergensi berkas Gaussian berdasarkan panjang gelombang serta ukuran pinggang berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan setengah sudut divergensi berkas Gaussian dan menentukan perubahan divergensi ketika jari-jari pinggang berkas diubah.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas Gaussian terbatas difraksi, setengah sudut divergensi jauh dari pinggang berkas mendekati λ/(πw₀), dengan w₀ sebagai jari-jari pinggang pada intensitas 1/e². Kolimator mengubah geometri berkas melalui panjang fokus dan ukuran berkas pada lensa, tetapi penyelarasan serta aberasi membuat hasil nyata dapat berbeda dari pendekatan Gaussian ideal. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>θ: setengah sudut divergensi dalam radian (rad); λ: panjang gelombang dalam meter (m); w₀: jari-jari pinggang Gaussian dalam meter (m); f: panjang fokus lensa dalam meter (m); D: diameter berkas pada lensa dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>θ ≈ λ/(πw₀); untuk berkas Gaussian terkolimasi oleh lensa tipis, θ ≈ λ/(πw₀) dan w₀ dapat diperkirakan dari ukuran berkas serta fokus dengan model Gaussian yang sesuai. Langkah 1: nyatakan λ dan w₀ dalam meter; langkah 2: hitung θ dalam radian lalu kalikan 1.000 untuk memperoleh mrad.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: λ = 905 nm = 905 × 10⁻⁹ m dan w₀ = 1,00 mm = 1,00 × 10⁻³ m. θ ≈ (905 × 10⁻⁹)/(π × 1,00 × 10⁻³) = 2,880 × 10⁻⁴ rad = 0,2880 mrad. Latihan: hitung θ untuk λ = 1550 nm dan w₀ = 2,00 mm. (Jawaban: 0,2466 mrad.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada kolimasi dan divergensi berkas sumber, bukan pemodelan lengkap propagasi atmosfer atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan parameter panjang gelombang dari Subbab A dan B, sedangkan Subbab E membahas kestabilan panjang gelombangnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter berkas sebagai pengganti jari-jari pinggang dalam θ ≈ λ/(πw₀) membuat hasil divergensi salah dengan faktor dua.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh suhu kerja terhadap pergeseran panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan panjang gelombang emisi akibat perubahan suhu sumber dan penggunaan koefisien termal terukur untuk memperkirakan pergeseran tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran panjang gelombang dari koefisien termal dalam nm/K dan menentukan panjang gelombang keluaran pada suhu kerja baru.</p>
  <h4>Poin bahasan</h4><p>Di sekitar suhu acuan, pergeseran panjang gelombang dapat diperkirakan secara linear menggunakan koefisien termal yang diperoleh dari lembar data atau pengukuran perangkat tertentu. Nilai koefisien tidak universal karena bergantung pada struktur laser, arus penggerak, dan pengendalian suhu, sehingga estimasi linear tidak boleh diekstrapolasi jauh dari rentang kalibrasinya. (Silfvast, 2004, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>λ₀: panjang gelombang pada suhu acuan T₀ (nm); λ: panjang gelombang pada suhu T (nm); kT: koefisien pergeseran panjang gelombang termal (nm/K); ΔT: perubahan suhu (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δλ = kTΔT; λ = λ₀ + Δλ. Langkah 1: hitung ΔT = T − T₀ dalam kelvin; langkah 2: kalikan ΔT dengan kT dan tambahkan Δλ pada λ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: λ₀ = 905,00 nm pada T₀ = 25 °C, kT = 0,10 nm/K, dan T = 45 °C. ΔT = 20 K; Δλ = 0,10 × 20 = 2,00 nm; λ = 907,00 nm. Latihan: jika kT = 0,08 nm/K dan suhu naik 15 K dari λ₀ = 1550,00 nm, tentukan λ. (Jawaban: 1551,20 nm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pergeseran panjang gelombang sumber akibat suhu, bukan pengendalian suhu perangkat secara rinci atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pembahasan sumber dan optik pada Subbab A sampai D dengan memperhitungkan kestabilan panjang gelombang saat suhu berubah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien termal satu perangkat berlaku universal bagi semua laser dioda dan laser serat dapat menghasilkan prediksi panjang gelombang yang tidak akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan Jangkauan LiDAR (LiDAR Range Equation)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan daya pantul balik dan jangkauan deteksi LiDAR dengan model target Lambertian, rugi optik, dan transmisi atmosfer, tanpa membahas estimasi jarak presisi berbasis fase.</p>
  <details>
  <summary><h3>A. Penurunan daya diterima P_r sebagai fungsi 1/R^2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hukum kuadrat terbalik untuk pantulan balik dari target yang memenuhi bidang pandang penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya terima pada dua jarak berbeda dan menjelaskan asumsi yang menghasilkan ketergantungan 1/R^2.</p>
  <h4>Poin bahasan</h4><p>Untuk target Lambertian yang memenuhi berkas dan bidang pandang penerima, radiansi pantul menyebar sehingga sudut ruang bukaan penerima berbanding A_r/R^2. Dengan parameter lain tetap, menggandakan jarak membagi daya terima menjadi empat; hasil ini tidak berlaku tanpa perubahan ketika target hanya memenuhi sebagian berkas. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>P_r adalah daya optik terima dalam W; P_t adalah daya optik pancar dalam W; A_r adalah luas bukaan penerima dalam m^2; R adalah jarak satu arah dalam m; rho adalah reflektansi Lambertian tanpa satuan; eta_t dan eta_r adalah efisiensi optik pemancar dan penerima tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target normal terhadap garis pandang dan transmisi atmosfer diabaikan: P_r = P_t eta_t eta_r rho A_r/(pi R^2). Langkah 1: hitung C = P_t eta_t eta_r rho A_r/pi. Langkah 2: hitung P_r = C/R^2 atau, untuk perbandingan, P_r2 = P_r1(R_1/R_2)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil P_t = 0,010 W, eta_t = 0,80, eta_r = 0,70, rho = 0,20, A_r = 0,001963495 m^2, dan R = 100 m; C = 6,99718 × 10^-7 W m^2, sehingga P_r = 6,99718 × 10^-11 W = 69,9718 pW. Latihan: berapa P_r pada 200 m dengan parameter sama? (Jawaban: 17,4929 pW.)</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan target memenuhi berkas dan bidang pandang serta tidak menghitung spekel, geometri target yang terpotong, atau pengukuran fase.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar subbab B yang memasukkan orientasi dan reflektansi target, lalu subbab C menambahkan transmisi atmosfer.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai hukum 1/R^2 untuk target kecil yang tidak memenuhi berkas tanpa memasukkan perubahan luas target yang tersinari.</p>
  </details>
  <details>
  <summary><h3>B. Faktor reflektansi target (Lambertian rho) dan sudut datang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan pengaruh reflektansi difus dan proyeksi geometri terhadap daya pantul balik dari bidang datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan daya terima akibat perubahan rho dan sudut datang pada geometri monostatik yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Untuk permukaan Lambertian, radiansi pantul sama dengan rho/pi dikalikan irradiansi datang, sehingga daya terima berbanding lurus dengan rho. Untuk bidang datar dan penerima monostatik yang sejajar dengan arah datang, proyeksi permukaan memberi faktor cos(theta_i), selama target masih memenuhi berkas dan bidang pandang. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah reflektansi difus, tanpa satuan; theta_i adalah sudut antara normal permukaan target dan arah datang, dalam derajat atau radian; P_r adalah daya terima dalam W; semua parameter lain mengikuti subbab A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan asumsi penerima monostatik sejajar arah datang, P_r = P_t eta_t eta_r rho A_r cos(theta_i)/(pi R^2). Langkah 1: ubah sudut ke nilai cosinus dan hitung faktor rho cos(theta_i). Langkah 2: masukkan faktor itu ke persamaan daya terima; jika theta_i = 0 derajat, cos(theta_i) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan C dasar dari subbab A sebelum rho, yaitu P_t eta_t eta_r A_r/(pi R^2) = 1,11198 × 10^-9 W pada 100 m; untuk rho = 0,10 dan theta_i = 60 derajat, P_r = 1,11198 × 10^-9 × 0,10 × 0,5 = 5,5599 × 10^-11 W = 55,599 pW. Latihan: hitung daya untuk rho = 0,20 pada sudut yang sama. (Jawaban: 111,198 pW.)</p>
  <h4>Batas Cakupan</h4><p>Model ini hanya mencakup pantulan difus Lambertian dan tidak memodelkan pantulan spekular atau fungsi distribusi pantulan bidireksional yang terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab B memakai hukum jarak dari subbab A dan menyediakan faktor target untuk subbab C tentang transmisi atmosfer.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengalikan faktor cos(theta_i) dua kali padahal rumus yang digunakan sudah menyatakan proyeksi bidang target.</p>
  </details>
  <details>
  <summary><h3>C. Redaman atmosfer (Beer-Lambert) dan hamburan kabut/hujan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memasukkan transmisi atmosfer pulang-pergi dan membedakan redaman berkas langsung dari hamburan partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya terima setelah redaman Beer-Lambert untuk jarak satu arah tertentu dan menyebut keterbatasan model pada kabut atau hujan.</p>
  <h4>Poin bahasan</h4><p>Hukum Beer-Lambert menyatakan transmisi satu arah T = exp(-alpha R), dengan alpha koefisien ekstingsi dalam m^-1; lintasan pulang-pergi memberi faktor exp(-2 alpha R). Kabut dan hujan dapat meningkatkan ekstingsi serta hamburan, sehingga model lintasan langsung ini tidak menghitung cahaya hambur yang masuk ke penerima. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah transmisi satu arah tanpa satuan; alpha adalah koefisien ekstingsi atmosfer dalam m^-1; R adalah jarak satu arah dalam m; P_r adalah daya terima dalam W; exp adalah fungsi eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target Lambertian normal, P_r = P_t eta_t eta_r rho A_r/(pi R^2) × exp(-2 alpha R). Langkah 1: hitung T_rt = exp(-2 alpha R). Langkah 2: kalikan daya tanpa atmosfer dengan T_rt.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R = 100 m dan alpha = 0,001 m^-1, T_rt = exp(-0,2) = 0,818730753; untuk P_r tanpa atmosfer sebesar 69,9718 pW dari subbab A, daya terima setelah redaman adalah 57,285 pW. Latihan: jika alpha = 0,002 m^-1 pada jarak sama, berapa T_rt? (Jawaban: 0,670320046.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai koefisien ekstingsi homogen sepanjang lintasan dan tidak menghitung distribusi ukuran tetes, hamburan multipel, atau koreksi meteorologis khusus.</p>
  <h4>Keterkaitan</h4><p>Subbab C menerapkan faktor jarak dan target dari subbab A dan B, lalu subbab D menguraikan efisiensi serta bukaan optik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai exp(-alpha R) untuk lintasan pulang-pergi, bukan exp(-2 alpha R).</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi optik pemancar, penerima, dan bukaan lensa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperhitungkan rugi optik di jalur pancar dan terima serta menghubungkan diameter lensa dengan luas pengumpulan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya terima dengan efisiensi terpisah dan luas bukaan yang diperoleh dari diameter lensa.</p>
  <h4>Poin bahasan</h4><p>Efisiensi jalur pemancar dan penerima mengalikan daya yang tersedia pada masing-masing jalur, sehingga faktor gabungannya adalah eta_t eta_r. Untuk bukaan lingkaran berdiameter D, luas pengumpulan geometris adalah A_r = pi D^2/4, sebelum memperhitungkan penghalang atau rugi transmisi. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>eta_t dan eta_r adalah efisiensi optik jalur pemancar dan penerima, masing-masing tanpa satuan; D adalah diameter bukaan dalam m; A_r adalah luas bukaan dalam m^2; P_r dan P_t dalam W.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_r = P_t eta_t eta_r rho A_r/(pi R^2) × exp(-2 alpha R), dengan A_r = pi D^2/4. Langkah 1: hitung A_r dari D dan daya jalur pancar P_t eta_t. Langkah 2: kalikan dengan eta_r, rho, faktor jarak, serta faktor transmisi pulang-pergi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 0,050 m, A_r = pi(0,050)^2/4 = 0,001963495 m^2; dengan P_t = 0,010 W, eta_t = 0,80, eta_r = 0,70, rho = 0,20, R = 100 m, dan alpha = 0,001 m^-1, P_r = 69,9718 pW × 0,818730753 = 57,285 pW. Latihan: bila eta_r turun menjadi 0,35, berapa daya terimanya? (Jawaban: 28,6425 pW.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan memakai efisiensi optik sebagai faktor skalar dan tidak merinci clipping berkas, vignetting, respons spektral, atau transmisi tiap permukaan lensa.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggabungkan faktor atmosfer dari subbab C dan menjadi masukan bagi estimasi ambang jarak maksimum pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap diameter bukaan berbanding lurus dengan daya terima, padahal luas lingkaran dan daya terima berbanding dengan D^2.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi jarak deteksi maksimum untuk target gelap 10%</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkirakan jangkauan berdasarkan ambang daya penerima untuk target dengan reflektansi difus 0,10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jangkauan ambang dari parameter sistem dan menyatakan asumsi atmosfer serta keterbatasan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Jangkauan ambang diperoleh dengan menyamakan persamaan daya terima dengan daya minimum yang dapat dideteksi, P_min. Untuk target rho = 0,10, daya terima lebih rendah daripada target yang lebih reflektif dengan faktor sebanding, sehingga jangkauan ambang turun; jika atmosfer diperhitungkan, persamaan umumnya harus diselesaikan secara numerik. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R_max adalah jarak maksimum satu arah dalam m; P_min adalah ambang daya optik terima dalam W; rho = 0,10 adalah reflektansi target tanpa satuan; P_t dalam W; A_r dalam m^2; eta_t dan eta_r tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk alpha = 0, P_min = P_t eta_t eta_r rho A_r/(pi R_max^2), sehingga R_max = sqrt(P_t eta_t eta_r rho A_r/(pi P_min)). Langkah 1: hitung luas A_r = pi D^2/4 dan pembilang daya. Langkah 2: bagi dengan pi P_min lalu ambil akar kuadrat positif; untuk alpha di atas 0, cari akar persamaan P_min = P_t eta_t eta_r rho A_r exp(-2 alpha R_max)/(pi R_max^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan P_t = 0,010 W, eta_t = 0,80, eta_r = 0,70, D = 0,050 m, rho = 0,10, P_min = 1,0 × 10^-12 W, dan alpha = 0, R_max = sqrt(0,010 × 0,80 × 0,70 × 0,10 × 0,001963495/(pi × 10^-12)) = sqrt(35000) = 187,082869 m. Latihan: bila P_min menjadi 4,0 × 10^-12 W dengan parameter lain sama, berapa R_max? (Jawaban: 93,5414 m.)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini mengasumsikan target memenuhi berkas, ambang penerima tetap, atmosfer tanpa redaman, dan tidak mencakup interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab E menggunakan model optik subbab D dan menutup rantai perhitungan yang dimulai oleh hukum jarak pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengabaikan bahwa persamaan ambang dengan redaman atmosfer bergantung pada R secara eksponensial sekaligus kuadrat, sehingga akar tanpa redaman tidak lagi tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Detektor Fotonik: PIN, APD, dan SPAD</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi cahaya menjadi sinyal listrik pada fotodioda PIN, APD, SPAD, dan SiPM, termasuk penguatan, kinerja deteksi, serta ketergantungan efisiensi pada panjang gelombang tanpa membahas interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Fotodioda PIN: linearitas tinggi namun tanpa penguatan internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada respons arus fotodioda PIN yang sebanding dengan daya optik selama perangkat beroperasi dalam rentang linear dan belum jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung responsivitas dan arus foto PIN dari efisiensi kuantum, panjang gelombang, dan daya optik.</p>
  <h4>Poin bahasan</h4><p>Fotodioda PIN mengubah foton terserap menjadi pasangan elektron-lubang, lalu medan listrik pada daerah deplesi mengumpulkan muatan sebagai arus foto tanpa penguatan avalanche internal. Dalam rentang linear, responsivitasnya meningkat terhadap panjang gelombang pada efisiensi kuantum tetap, sehingga batas linearitas dan arus gelap perlu diperhitungkan. (Saleh &amp; Teich, 2019, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah responsivitas dalam A/W, I_ph adalah arus foto dalam A, P_opt adalah daya optik dalam W, η adalah efisiensi kuantum tanpa satuan, q = 1,602176634 × 10⁻¹⁹ C, h = 6,62607015 × 10⁻³⁴ J·s, c = 299792458 m/s, dan λ adalah panjang gelombang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = ηqλ/(hc); I_ph = RP_opt. Langkah 1: hitung R dengan memasukkan η dan λ dalam SI. Langkah 2: kalikan R dengan P_opt untuk memperoleh I_ph.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk η = 0,75, λ = 800 nm, dan P_opt = 2,00 µW, R = 0,484 A/W dan I_ph = 0,968 µA. Latihan: hitung arus foto jika daya optik dinaikkan menjadi 3,00 µW pada kondisi lain yang sama (Jawaban: 1,45 µA).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada respons PIN dan wilayah linear, tidak membahas rangkaian transimpedansi atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang penguatan avalanche dan mengikuti pengantar deteksi fotonik pada bagian sebelumnya dalam bab.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus foto PIN memiliki penguatan internal, padahal penguatan arus harus berasal dari rangkaian eksternal atau mekanisme avalanche pada jenis detektor lain.</p>
  </details>
  <details>
  <summary><h3>B. Avalanche Photodiode (APD) dan faktor penguatan M optimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penguatan avalanche APD dan penentuan M optimum sebagai kompromi antara kenaikan sinyal dan kenaikan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan M yang memaksimalkan SNR untuk model derau yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pada APD, pembawa yang dipercepat medan listrik memicu ionisasi tumbukan sehingga arus foto dikalikan dengan faktor penguatan M. Penguatan yang lebih besar juga meningkatkan derau avalanche, sehingga M optimum bergantung pada derau penguat, arus masukan, bandwidth, dan model faktor derau berlebih. (Saleh &amp; Teich, 2019, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah faktor penguatan avalanche tanpa satuan, I_p adalah arus foto primer dalam A, σ_a² adalah varians derau penguat dalam A², C adalah koefisien derau avalanche dalam A², dan SNR adalah rasio sinyal terhadap derau tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model ilustratif SNR² = (M I_p)²/(σ_a² + CM³), M_opt = (2σ_a²/C)^(1/3). Langkah 1: gunakan model derau tersebut untuk menetapkan σ_a² dan C pada kondisi operasi. Langkah 2: hitung akar pangkat tiga rasio dan pastikan M_opt berada dalam rentang operasi APD.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ_a² = 9,00 × 10⁻¹⁴ A² dan C = 1,125 × 10⁻¹⁵ A², M_opt = (160)^(1/3) = 5,43. Latihan: jika σ_a² menjadi 4,00 × 10⁻¹⁴ A² sedangkan C tetap, tentukan M_opt (Jawaban: 4,14).</p>
  <h4>Batas Cakupan</h4><p>Model optimum ini dibatasi pada bentuk derau ilustratif yang dituliskan dan tidak membahas optimasi rangkaian APD lengkap atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab B melanjutkan responsivitas PIN pada subbab A dan menjadi pembanding mode Geiger SPAD pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap M maksimum selalu menghasilkan SNR maksimum, meskipun derau avalanche bertambah bersama penguatan.</p>
  </details>
  <details>
  <summary><h3>C. Single-Photon Avalanche Diode (SPAD) mode Geiger dan quenching</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada operasi SPAD di atas tegangan breakdown, pulsa avalanche diskret, dan pemadaman avalanche untuk memulihkan detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju hitungan terkoreksi untuk dead time nonparalisis dari laju hitungan terukur.</p>
  <h4>Poin bahasan</h4><p>SPAD dibias di atas tegangan breakdown sehingga satu pembawa dapat memicu avalanche mandiri yang menghasilkan pulsa terdeteksi. Rangkaian quenching menurunkan bias di bawah breakdown untuk menghentikan avalanche, lalu mengisi ulang bias setelah dead time sebelum detektor siap mendeteksi foton berikutnya. (Saleh &amp; Teich, 2019, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah laju kejadian masuk dalam s⁻¹, n adalah laju hitungan terukur dalam s⁻¹, τ adalah dead time dalam s, dan quenching adalah pemadaman avalanche secara aktif atau pasif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model dead time nonparalisis, n = m/(1 + mτ), sehingga m = n/(1 − nτ). Langkah 1: ubah τ ke sekon dan hitung nτ. Langkah 2: masukkan n dan nτ ke persamaan invers untuk memperoleh m.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika n = 100000 s⁻¹ dan τ = 50 ns = 5,0 × 10⁻⁸ s, maka nτ = 0,005 dan m = 100000/0,995 = 100503 s⁻¹. Latihan: hitung m untuk n = 200000 s⁻¹ pada dead time yang sama (Jawaban: 202020 s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada mode Geiger, quenching, dan koreksi dead time sederhana, tidak membahas rangkaian waktu-ke-digital atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti pembahasan APD linear pada subbab B dan menjadi dasar sel SPAD pada SiPM di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus dead time nonparalisis pada detektor paralisis tanpa menyesuaikan model respons hitungannya.</p>
  </details>
  <details>
  <summary><h3>D. Silicon Photomultiplier (SiPM) sebagai susunan paralel SPAD</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penjumlahan pulsa dari sel SPAD mikro yang bekerja paralel dan saturasi akibat jumlah sel yang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah sel aktif rata-rata dari jumlah foton efektif yang datang pada SiPM.</p>
  <h4>Poin bahasan</h4><p>SiPM menggabungkan banyak sel SPAD mikro dengan resistor quenching, sehingga keluaran total merupakan penjumlahan pulsa sel yang terpicu. Pada iluminasi tinggi, satu sel tidak dapat menghasilkan pulsa berulang sebelum pulih, sehingga respons menyimpang dari linearitas dan mendekati jumlah total sel. (Saleh &amp; Teich, 2019, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah sel SPAD tanpa satuan, μ adalah jumlah rata-rata foton efektif yang mencapai susunan tanpa satuan, N_fired adalah jumlah sel terpicu rata-rata, dan PDE adalah efisiensi deteksi foton tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model okupansi sel: N_fired = N[1 − exp(−μ/N)]. Langkah 1: hitung μ/N sebagai okupansi rata-rata per sel. Langkah 2: hitung eksponensialnya dan kalikan komplemennya dengan N.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 1000 sel dan μ = 500 foton efektif, N_fired = 1000[1 − exp(−0,5)] = 393,469 sel, atau sekitar 393 sel terpicu. Latihan: hitung N_fired jika μ = 1000 dan N tetap (Jawaban: 632,121 sel, atau sekitar 632 sel).</p>
  <h4>Batas Cakupan</h4><p>Model ini dibatasi pada okupansi sel independen tanpa crosstalk, afterpulsing, atau variasi pemulihan, tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerapkan prinsip SPAD dari subbab C dan menyiapkan pembahasan PDE terhadap panjang gelombang pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keluaran SiPM terus linear terhadap fluks foton meskipun jumlah sel yang tersedia terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Efisiensi deteksi foton (PDE) terhadap panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada variasi PDE terhadap panjang gelombang melalui probabilitas penyerapan, efisiensi pengumpulan, dan probabilitas pemicuan avalanche.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung PDE dari faktor pengisian aktif dan probabilitas deteksi internal pada panjang gelombang tertentu.</p>
  <h4>Poin bahasan</h4><p>PDE adalah peluang foton datang menghasilkan hitungan, sehingga nilainya dipengaruhi respons spektral bahan, faktor pengisian area aktif, dan probabilitas pemicuan pembawa. Karena penyerapan dan respons bahan berubah terhadap panjang gelombang, PDE harus dinyatakan pada panjang gelombang operasi dan bukan dianggap konstan di seluruh spektrum. (Saleh &amp; Teich, 2019, Ch. 18)</p>
  <h4>Definisi &amp; notasi</h4><p>PDE(λ) adalah efisiensi deteksi foton tanpa satuan pada panjang gelombang λ, FF adalah faktor pengisian area aktif tanpa satuan, η_int(λ) adalah efisiensi deteksi internal tanpa satuan, dan λ dinyatakan dalam m atau nm sesuai label pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>PDE(λ) = FF × η_int(λ). Langkah 1: ambil FF dan η_int pada panjang gelombang yang sama dari data perangkat. Langkah 2: kalikan kedua nilai dan nyatakan hasil sebagai fraksi atau persentase.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada λ = 450 nm, jika FF = 0,60 dan η_int = 0,70, PDE = 0,60 × 0,70 = 0,42 atau 42%. Latihan: hitung PDE saat η_int = 0,50 pada FF yang sama (Jawaban: 0,30 atau 30%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada definisi dan ketergantungan PDE spektral, tidak membahas kalibrasi spektrometer atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup urutan setelah susunan SiPM pada subbab D dan mengaitkan kinerja detektor dengan panjang gelombang sumber yang dibahas sebelumnya dalam bab.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan PDE dengan efisiensi kuantum internal tanpa memperhitungkan faktor pengisian area aktif dan probabilitas pemicuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Derau, Dark Count, dan Signal-to-Noise Ratio (SNR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada sumber derau foton dan detektor, penekanan cahaya latar, serta peluang deteksi dan alarm palsu pada penerima lidar, tanpa membahas interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Derau tembakan (shot noise) sinyal dan cahaya latar matahari</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fluktuasi statistik hitungan foton sinyal dan foton matahari yang diterima detektor selama jendela pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung varians hitungan foton dan SNR untuk laju sinyal, latar, dan durasi pengamatan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk kedatangan foton Poisson, varians hitungan sama dengan nilai harapan hitungan, sehingga derau RMS adalah akar kuadrat jumlah hitungan sinyal dan latar. Pada penerima yang menghitung foton, cahaya matahari menambah latar statistik dan menurunkan SNR meskipun nilai rata-rata sinyal tetap; (Saleh &amp; Teich, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>R_s adalah laju hitungan sinyal dalam s⁻¹, R_b laju hitungan latar dalam s⁻¹, T waktu integrasi dalam s, N_s=R_sT dan N_b=R_bT adalah hitungan rata-rata, sedangkan SNR adalah rasio tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_s=R_sT; N_b=R_bT; σ=√(N_s+N_b); SNR=N_s/σ. Langkah 1: kalikan setiap laju hitungan dengan T untuk memperoleh hitungan rata-rata. Langkah 2: jumlahkan hitungan sinyal dan latar, ambil akar kuadratnya, lalu bagi N_s dengan hasil tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_s=1,00×10⁵ s⁻¹, R_b=4,00×10⁵ s⁻¹, dan T=1,00 ms, diperoleh N_s=100, N_b=400, σ=√500=22,3607 dan SNR=100/22,3607=4,4721. Jawaban: SNR=4,47. Latihan: hitung SNR bila T=4,00 ms dengan laju yang sama (Jawaban: 8,94).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada derau tembakan untuk hitungan foton dan tidak mencakup derau penguat analog atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B yang menambahkan hitungan gelap detektor ke anggaran derau.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan √N_s sebagai derau total saat latar matahari hadir mengabaikan kontribusi varians N_b.</p>
  </details>
  <details>
  <summary><h3>B. Dark Count Rate (DCR) dan ketergantungannya pada suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hitungan gelap termal pada detektor foton dan cara mengukur perubahan DCR terhadap suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung hitungan gelap rata-rata dan membandingkan rasio DCR pada dua suhu berdasarkan model Arrhenius yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Dark Count Rate (DCR) adalah laju pulsa keluaran tanpa foton masukan yang terdeteksi, lazim dinyatakan dalam s⁻¹. Untuk ilustrasi ketergantungan termal, model Arrhenius DCR(T)=A exp[−E_a/(k_BT)] memberi rasio laju pada dua suhu, tetapi parameter model harus ditentukan dari karakterisasi perangkat; (Saleh &amp; Teich, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>DCR adalah laju hitungan gelap dalam s⁻¹; N_d adalah hitungan gelap rata-rata; T adalah waktu integrasi dalam s; T_K adalah suhu absolut dalam K; E_a adalah energi aktivasi dalam J; k_B=1,380649×10⁻²³ J K⁻¹; A adalah konstanta laju dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_d=DCR·T dan DCR(T₂)/DCR(T₁)=exp[(E_a/k_B)(1/T₁−1/T₂)]. Langkah 1: hitung N_d dengan mengalikan DCR terukur dengan waktu integrasi. Langkah 2: untuk model Arrhenius, masukkan suhu dalam K dan E_a dalam J ke persamaan rasio.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika DCR=2,00×10³ s⁻¹ dan T=5,00 ms, N_d=(2,00×10³)(5,00×10⁻³)=10,0 hitungan. Untuk E_a=0,200 eV=3,20435×10⁻²⁰ J, T₁=300 K, dan T₂=280 K, rasio DCR(T₂)/DCR(T₁)=exp[(3,20435×10⁻²⁰/1,380649×10⁻²³)(1/300−1/280)]=0,571. Jawaban: 10,0 hitungan dan rasio 0,571. Latihan: tentukan hitungan gelap pada 2,00 ms untuk DCR yang sama (Jawaban: 4,00 hitungan).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hitungan gelap dan model suhu secara umum, bukan prosedur fabrikasi SPAD atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan anggaran derau dari subbab A dan menyiapkan pembahasan pulsa palsu pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius ke eksponen Arrhenius menghasilkan rasio DCR yang keliru karena persamaan mensyaratkan suhu Kelvin.</p>
  </details>
  <details>
  <summary><h3>C. Afterpulsing dan optical crosstalk pada array SPAD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pulsa susulan dalam satu SPAD dari pulsa palsu akibat foton yang memicu SPAD tetangga dalam array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan laju pulsa susulan dan crosstalk pada model probabilitas sederhana yang asumsi independensinya dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Afterpulsing terjadi ketika pembawa muatan yang terperangkap setelah avalanche memicu avalanche berikutnya, sedangkan optical crosstalk terjadi saat foton dari avalanche memicu elemen SPAD lain. Pada model sederhana dengan probabilitas pemicu kecil dan independen, laju pulsa turunan dapat diperkirakan dari laju avalanche pemicu dikalikan probabilitas pemicu per avalanche; (Saleh &amp; Teich, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>R_0 adalah laju avalanche primer dalam s⁻¹; p_a adalah probabilitas afterpulse per avalanche; p_c adalah probabilitas crosstalk per avalanche; R_a dan R_c adalah laju pulsa turunan dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_a≈p_aR_0 dan R_c≈p_cR_0. Langkah 1: ubah p_a dan p_c menjadi pecahan desimal. Langkah 2: kalikan masing-masing probabilitas dengan R_0 untuk memperoleh perkiraan laju pulsa turunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_0=1,00×10⁵ s⁻¹, p_a=0,020, dan p_c=0,010, diperoleh R_a≈2,00×10³ s⁻¹ dan R_c≈1,00×10³ s⁻¹; laju total pulsa turunan pada pendekatan penjumlahan adalah 3,00×10³ s⁻¹. Jawaban: afterpulse 2,00×10³ s⁻¹ dan crosstalk 1,00×10³ s⁻¹. Latihan: hitung R_c jika R_0=5,00×10⁴ s⁻¹ dan p_c=0,020 (Jawaban: 1,00×10³ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya mencakup efek pulsa turunan pada hitungan dan tidak mencakup desain rangkaian quenching atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan pembahasan DCR dari subbab B dan mendahului penekanan latar optik pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan laju afterpulse dan crosstalk sebagai hitungan primer tanpa membedakan bahwa keduanya merupakan pulsa turunan dapat menghitung derau secara keliru.</p>
  </details>
  <details>
  <summary><h3>D. Filter optik pita sempit (bandpass filter) penekan latar belakang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai pengurangan foton latar matahari oleh filter pita sempit tanpa menganggap transmisi sinyal sebagai satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju latar setelah filter dari lebar pita, kerapatan spektral latar, dan transmisi filter yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Untuk kerapatan spektral latar yang hampir konstan di dalam pita filter, laju latar tertransmisi sebanding dengan lebar pita efektif dan transmisi optik. Penurunan lebar pita mengurangi latar hanya jika spektrum sinyal tetap berada dalam pita dan rugi transmisi filter diperhitungkan; (Agrawal, 2021, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>R_b,0 adalah laju latar sebelum filter dalam s⁻¹; Δλ adalah lebar pita dalam nm; τ adalah transmisi filter tak berdimensi; R_b,f adalah laju latar sesudah filter dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_b,f=R_b,0τ(Δλ_f/Δλ_0), untuk kerapatan spektral latar konstan dan pita filter berada di dalam pita acuan. Langkah 1: hitung rasio lebar pita Δλ_f/Δλ_0. Langkah 2: kalikan R_b,0 dengan rasio tersebut dan τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika R_b,0=1,00×10⁶ s⁻¹ pada pita acuan Δλ_0=10,0 nm, filter memiliki Δλ_f=1,00 nm dan τ=0,800, maka R_b,f=(1,00×10⁶)(1,00/10,0)(0,800)=8,00×10⁴ s⁻¹. Jawaban: laju latar turun menjadi 8,00×10⁴ s⁻¹. Latihan: hitung R_b,f untuk Δλ_f=0,500 nm dengan parameter lain tetap (Jawaban: 4,00×10⁴ s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada transmisi spektral dan pengurangan latar, bukan penyelarasan spektral sistem atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep latar dari subbab A dan menyediakan laju latar untuk perhitungan deteksi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju latar turun hanya menurut rasio lebar pita sambil mengabaikan transmisi τ melebihkan kinerja filter.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan SNR dan probabilitas deteksi vs false alarm</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan hitungan sinyal dan latar dengan SNR serta peluang melewati ambang keputusan untuk deteksi dan alarm palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung SNR hitungan Poisson dan peluang alarm palsu untuk ambang hitungan yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Untuk hitungan Poisson dengan rerata latar μ_b, peluang alarm palsu pada ambang integer k adalah peluang hitungan latar mencapai atau melampaui k. Peluang deteksi menggunakan rerata μ_b+μ_s, sehingga ambang yang lebih tinggi umumnya menekan alarm palsu sekaligus dapat menurunkan peluang deteksi; (Saleh &amp; Teich, 2019, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>μ_s=R_sT dan μ_b=(R_b+DCR)T adalah hitungan rata-rata sinyal dan latar; k adalah ambang hitungan integer; P_FA adalah probabilitas alarm palsu per jendela; P_D adalah probabilitas deteksi per jendela; SNR=μ_s/√(μ_s+μ_b).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_FA=1−Σ_{n=0}^{k−1}e^(−μ_b)μ_b^n/n!; P_D=1−Σ_{n=0}^{k−1}e^(−(μ_b+μ_s))(μ_b+μ_s)^n/n!. Langkah 1: hitung μ_b dan μ_s dari laju dikali T. Langkah 2: masukkan rerata tersebut dan ambang k ke masing-masing ekor distribusi Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk μ_b=2, μ_s=8, dan k=5, P_FA=1−e⁻²Σ_{n=0}^{4}2ⁿ/n!=0,0526530, sedangkan P_D=1−e⁻¹⁰Σ_{n=0}^{4}10ⁿ/n!=0,970747. SNR=8/√10=2,52982. Jawaban: P_FA=5,27%, P_D=97,1%, dan SNR=2,53. Latihan: hitung P_FA untuk μ_b=1 dan k=3 (Jawaban: 0,0803014 atau 8,03%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi evaluasi pada model hitungan Poisson per jendela dan tidak mencakup interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan laju latar hasil subbab D, DCR subbab B, dan pulsa turunan subbab C ke dalam ukuran kinerja penerima.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan SNR dengan probabilitas deteksi mengabaikan pengaruh ambang dan distribusi statistik hitungan pada P_D serta P_FA.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Mekanisme Pemindaian Berkas (Beam Steering)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada cara mengarahkan atau membentuk cakupan berkas LiDAR, beserta konsekuensi geometris dan laju pemindaiannya, tanpa merinci pemrosesan sinyal atau estimasi jarak presisi.</p>
  <details>
  <summary><h3>A. Cermin berputar mekanis dan polygon mirror 360 derajat</h3></summary>
  <p><strong>Catatan:</strong> Bahas pemindaian azimut oleh cermin berputar dan hubungan antara banyak sisi poligon, kecepatan putar, serta laju sapuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi sapuan dan jarak sudut antarsampel dari kecepatan putar poligon serta laju pengukuran.</p>
  <h4>Poin bahasan</h4><p>Poligon dengan N sisi yang berputar pada f_r putaran per detik menghasilkan laju sapuan f_s=Nf_r sapuan per detik apabila setiap sisi menghasilkan satu sapuan. Untuk laju pengukuran f_p, jarak sudut antarsampel pada satu sapuan seragam adalah Δθ=2πf_s/f_p radian. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah sisi poligon (tanpa satuan), f_r adalah frekuensi putar (Hz), f_s adalah laju sapuan (Hz), f_p adalah laju pengukuran (s⁻¹), dan Δθ adalah jarak sudut antarsampel (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>f_s=Nf_r; Δθ=2πf_s/f_p. Langkah 1: kalikan jumlah sisi dengan frekuensi putar untuk memperoleh f_s. Langkah 2: kalikan f_s dengan 2π lalu bagi dengan f_p untuk memperoleh Δθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Poligon 8 sisi berputar pada 6000 putaran/menit, sehingga f_r=6000/60=100 Hz dan f_s=8×100=800 Hz; pada f_p=80.000 s⁻¹, Δθ=2π×800/80.000=0,062831853 rad=3,6°. Latihan: jika poligon 6 sisi berputar pada 120 Hz, hitung f_s. (Jawaban: 720 Hz)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kendali motor terperinci atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar mekanis sebelum subbab B tentang cermin MEMS dua sumbu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju sapuan sama dengan frekuensi putar akan menghasilkan nilai terlalu kecil sebesar faktor jumlah sisi poligon.</p>
  </details>
  <details>
  <summary><h3>B. MEMS micromirror dua sumbu untuk desain kompak</h3></summary>
  <p><strong>Catatan:</strong> Uraikan pengalihan berkas oleh cermin MEMS yang berosilasi pada dua sumbu serta hubungan antara sudut mekanis dan sudut optis berkas pantul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah sudut mekanis cermin menjadi sudut sapuan optis dan menghitung simpangan lateral berkas pada jarak tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk cermin pantul datar, perubahan orientasi cermin sebesar α mengubah arah berkas pantul sebesar 2α pada bidang pantul. Pada jarak L dalam pendekatan sudut kecil, simpangan lateral satu sumbu adalah x≈L tan(2α), sedangkan dua sumbu memungkinkan pemindaian pada dua koordinat sudut. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah sudut mekanis cermin (rad), 2α adalah perubahan sudut optis pantulan (rad), L adalah jarak ke bidang sasaran (m), dan x adalah simpangan lateral (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>x=L tan(2α). Langkah 1: gandakan sudut mekanis α untuk memperoleh perubahan arah optis. Langkah 2: hitung tangen sudut optis dan kalikan dengan L untuk memperoleh x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α=1,00° dan L=20,0 m, sudut optis 2α=2,00° dan x=20,0 tan(2,00°)=0,6983 m. Latihan: pada L=10,0 m dan α=0,500°, tentukan x. (Jawaban: x=10,0 tan(1,00°)=0,1746 m)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan aktuator MEMS tingkat proses fabrikasi atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti pemindaian poligon pada subbab A dan mendahului pengalihan berkas dengan prisma Risley pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan α sebagai sudut perubahan berkas pantul tanpa faktor dua mengabaikan hukum pemantulan.</p>
  </details>
  <details>
  <summary><h3>C. Risley prism (baji optik berputar) pola pemindaian non-repetitif</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bagaimana dua baji optik yang berputar menghasilkan arah berkas resultan dan pola sapuan yang bergantung pada kecepatan serta fase relatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar defleksi resultan dua baji identik dari sudut defleksi masing-masing dan beda fase azimutnya.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan sudut kecil, dua baji dengan defleksi individual δ dan beda azimut φ menghasilkan besar defleksi resultan ρ=2δ|cos(φ/2)|. Jika kecepatan putar kedua baji tidak memiliki rasio bilangan bulat sederhana, arah resultan dapat menyapu pola yang tidak segera berulang, dengan batas tetap ditentukan oleh defleksi optik baji. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>δ adalah besar defleksi satu baji (rad), φ adalah beda azimut kedua baji (rad), dan ρ adalah besar defleksi resultan (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ=2δ|cos(φ/2)|. Langkah 1: bagi φ dengan 2 dan hitung nilai mutlak cosinusnya. Langkah 2: kalikan hasil itu dengan 2δ untuk memperoleh defleksi resultan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua baji masing-masing memiliki δ=1,00° dan beda azimut φ=120°, sehingga ρ=2×1,00°×|cos 60°|=1,00°. Latihan: untuk δ=0,800° dan φ=180°, hitung ρ. (Jawaban: 0°)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas optimasi jadwal pemindaian untuk aplikasi tertentu atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti MEMS pada subbab B dan mendahului pengarahan berkas tanpa bagian bergerak pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan besar defleksi kedua baji secara skalar tanpa memperhitungkan beda azimut φ memberikan hasil keliru kecuali keduanya searah.</p>
  </details>
  <details>
  <summary><h3>D. Optical Phased Array (OPA) solid-state tanpa bagian bergerak</h3></summary>
  <p><strong>Catatan:</strong> Paparkan pengarahan berkas melalui pengaturan beda fase antarelemen pemancar dan pengaruh jarak antarelemen terhadap sudut sapuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan sudut pengarahan OPA dari panjang gelombang, jarak antarelemen, dan beda fase berdekatan.</p>
  <h4>Poin bahasan</h4><p>Untuk array linear seragam dengan jarak antarelemen d, panjang gelombang λ, dan beda fase berdekatan Δφ, arah maksimum berkas memenuhi sin θ=λΔφ/(2πd) dengan konvensi tanda sesuai arah fase. Pengarahan tanpa lobus kisi pada seluruh rentang sudut bergantung pada geometri dan jarak elemen, sehingga pemindaian elektronik tidak otomatis menjamin pola berkas bebas lobus. (Saleh &amp; Teich, 2019, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah panjang gelombang dalam vakum (m), d adalah jarak antarelemen (m), Δφ adalah beda fase (rad), dan θ adalah sudut berkas terhadap normal array (rad atau °).</p>
  <h4>Rumus &amp; prosedur</h4><p>sin θ=λΔφ/(2πd). Langkah 1: hitung u=λΔφ/(2πd) dan pastikan |u|≤1. Langkah 2: hitung θ=arcsin(u).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1,55 μm, d=0,775 μm, dan Δφ=π/2 rad, diperoleh u=(1,55×10⁻⁶×π/2)/(2π×0,775×10⁻⁶)=0,500, sehingga θ=30,0°. Latihan: jika Δφ=0 dan parameter lain tetap, tentukan θ. (Jawaban: 0°)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pengarahan fase array dan tidak menguraikan fabrikasi semikonduktor atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan pembahasan pemindaian optis subbab C sebelum perbandingan dengan iluminasi bidang lebar pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan beda fase dalam derajat langsung ke rumus yang mensyaratkan radian menghasilkan sudut pengarahan yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Flash LiDAR dengan iluminasi bidang lebar serentak</h3></summary>
  <p><strong>Catatan:</strong> Bahas arsitektur yang menerangi bidang pandang secara serentak dan merekam banyak elemen arah tanpa sapuan berkas titik demi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah titik dalam satu bingkai dari resolusi sudut dan menentukan jarak antarbingkai dari laju bingkai.</p>
  <h4>Poin bahasan</h4><p>Flash LiDAR menyinari bidang pandang dalam satu paparan, sedangkan detektor berpiksel mengukur arah secara paralel sehingga tidak memerlukan sapuan sudut berkas untuk membentuk satu bingkai. Jika bidang pandang horizontal dan vertikal masing-masing dicacah dengan langkah sudut seragam, jumlah arah per bingkai ditentukan oleh banyaknya sampel pada kedua sumbu. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>FOV_h dan FOV_v adalah bidang pandang horizontal dan vertikal (rad atau °), Δθ_h dan Δθ_v adalah langkah sudut sampel (rad atau °), N_h dan N_v adalah jumlah sampel per sumbu, serta f_F adalah laju bingkai (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>N_total=N_hN_v, dengan N_h=FOV_h/Δθ_h dan N_v=FOV_v/Δθ_v apabila rasio merupakan bilangan bulat; T_F=1/f_F. Langkah 1: bagi setiap bidang pandang dengan langkah sudutnya untuk memperoleh jumlah sampel per sumbu. Langkah 2: kalikan kedua jumlah tersebut untuk memperoleh jumlah arah per bingkai dan hitung T_F=1/f_F untuk periode bingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk FOV_h=60°, FOV_v=30°, Δθ_h=1°, Δθ_v=1°, dan f_F=20 Hz, diperoleh N_h=60, N_v=30, N_total=1800 arah per bingkai, serta T_F=1/20=0,050 s. Latihan: jika f_F=10 Hz, tentukan periode bingkai. (Jawaban: 0,100 s)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas iluminasi dan pencacahan arah, bukan rincian sensor jarak per piksel atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah OPA pada subbab D dan menghubungkan pemindaian berkas dengan pembentukan bingkai serentak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu paparan flash menghasilkan satu arah saja mengabaikan fakta bahwa susunan detektor memisahkan banyak arah dalam bidang pandang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Time-Correlated Single-Photon Counting (TCSPC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pembentukan dan interpretasi histogram waktu tiba foton dalam TCSPC, termasuk pengaruh statistik hitungan, detektor SPAD, kuantisasi TDC, dan akumulasi pulsa terhadap estimasi jarak.</p>
  <details>
  <summary><h3>A. Pembentukan histogram waktu tiba foton lintas ribuan pulsa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pengelompokan waktu tiba foton terhadap pemicu laser berulang menjadi histogram untuk mengestimasi distribusi waktu terbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang deteksi per bin waktu dari hitungan histogram dan jumlah pulsa pemicu.</p>
  <h4>Poin bahasan</h4><p>Untuk bin ke-i, hitungan H_i dari N pulsa memberi estimasi peluang deteksi per pulsa p_i = H_i/N, dengan asumsi pencatatan tidak mengalami pile-up yang berarti. Ketidakpastian statistik hitungan Poisson mendekati √H_i, sehingga ketidakpastian peluangnya √H_i/N (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>H_i adalah jumlah foton terdeteksi pada bin ke-i, satuan hitungan; N adalah jumlah pulsa pemicu, satuan pulsa; p_i adalah peluang deteksi per pulsa, tak berdimensi; Δt adalah lebar bin waktu, satuan sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_i = H_i/N. Langkah 1: kelompokkan waktu tiba ke bin selebar Δt lalu hitung H_i. Langkah 2: bagi H_i dengan N untuk memperoleh estimasi p_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu bin berisi H_i = 20 hitungan dari N = 10.000 pulsa, maka p_i = 20/10.000 = 0,002 atau 0,2%; ketidakpastian Poisson pada H_i adalah √20 ≈ 4,47 hitungan. Latihan: berapa p_i jika terdapat 45 hitungan dari 15.000 pulsa? (Jawaban: 0,003 atau 0,3%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas histogram waktu dan statistik hitungan, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab 10.2 tentang ekstraksi puncak dan menggunakan pemicu serta bin waktu yang sama dengan subbab 10.4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hitungan dua histogram dengan jumlah pulsa berbeda tanpa menormalkan hitungan terhadap N menghasilkan estimasi peluang yang bias.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi puncak sinyal lemah dari derau latar belakang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas estimasi kelebihan hitungan di sekitar puncak waktu terbang setelah kontribusi latar belakang diperkirakan pada jendela waktu yang sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung hitungan puncak bersih dan ketidakpastian Poisson gabungan dari pengukuran sinyal dan latar belakang independen dengan paparan sama.</p>
  <h4>Poin bahasan</h4><p>Untuk paparan sama, hitungan puncak bersih diperoleh sebagai S = H_on − H_bg, dengan H_on hitungan pada jendela puncak dan H_bg estimasi latar belakang pada jendela setara. Jika kedua hitungan independen dan berdistribusi Poisson, simpangan baku selisih adalah √(H_on + H_bg) (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>H_on adalah hitungan dalam jendela puncak saat pengukuran aktif, satuan hitungan; H_bg adalah hitungan latar belakang untuk paparan setara, satuan hitungan; S adalah hitungan puncak bersih, satuan hitungan; σ_S adalah simpangan baku S, satuan hitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = H_on − H_bg dan σ_S = √(H_on + H_bg). Langkah 1: samakan paparan atau skala H_bg ke paparan H_on. Langkah 2: hitung selisih dan simpangan bakunya menggunakan persamaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk H_on = 144 hitungan dan H_bg = 100 hitungan pada paparan sama, S = 144 − 100 = 44 hitungan dan σ_S = √244 ≈ 15,62 hitungan; rasio S/σ_S ≈ 2,82. Latihan: jika H_on = 90 dan H_bg = 64, tentukan S. (Jawaban: 26 hitungan).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pengurangan latar belakang berbasis hitungan pada jendela waktu, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai histogram dari subbab 10.1 dan menyiapkan interpretasi puncak yang dapat terdistorsi pada subbab 10.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan √(H_on − H_bg) sebagai simpangan baku selisih mengabaikan variasi Poisson dari hitungan latar belakang.</p>
  </details>
  <details>
  <summary><h3>C. Dampak dead time SPAD dan distorsi pile-up pada jarak dekat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana dead time SPAD dan pencatatan foton pertama dalam satu siklus dapat menekan hitungan pada bin waktu yang lebih akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang pencatatan foton pada bin akhir setelah memperhitungkan peluang deteksi pada bin yang lebih awal.</p>
  <h4>Poin bahasan</h4><p>Dalam model satu deteksi maksimum per pulsa, peluang foton tercatat pada bin k adalah p_k,obs = p_k ∏_{j di bawah k}(1 − p_j), karena deteksi lebih awal menggagalkan pencatatan pada bin berikutnya. Dead time SPAD yang melintasi waktu kedatangan berikutnya memperkuat kehilangan hitungan dan dapat menggeser puncak histogram ke waktu lebih awal (Saleh dan Teich, 2019, Ch. 19). (Saleh, 2019)</p>
  <h4>Definisi dan notasi</h4><p>p_j adalah peluang deteksi pada bin j sebelum efek pencatatan foton pertama, tak berdimensi; p_k,obs adalah peluang foton pada bin k tercatat, tak berdimensi; τ_d adalah dead time SPAD, satuan sekon (s); T_rep adalah periode pulsa, satuan sekon (s).</p>
  <h4>Rumus dan prosedur</h4><p>p_k,obs = p_k∏_{j di bawah k}(1 − p_j). Langkah 1: tentukan peluang deteksi setiap bin sebelum bin k. Langkah 2: kalikan p_k dengan peluang tidak terjadi deteksi pada seluruh bin lebih awal.</p>
  <h4>Contoh dan latihan</h4><p>Jika peluang deteksi pada bin awal adalah 0,10 dan pada bin berikutnya p_k = 0,10, maka p_k,obs = 0,10(1 − 0,10) = 0,09, yaitu 10% lebih rendah daripada peluang awal bin tersebut. Latihan: jika peluang bin awal 0,20 dan peluang bin berikutnya 0,05, hitung p_k,obs. (Jawaban: 0,04).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kehilangan hitungan dan distorsi pile-up pada SPAD, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menafsirkan puncak yang diekstrak pada subbab 10.2 dan perlu dibaca bersama resolusi bin TDC pada subbab 10.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap foton dalam satu pulsa selalu tercatat mengabaikan pencatatan foton pertama dan dead time SPAD.</p>
  </details>
  <details>
  <summary><h3>D. Resolusi bin Time-to-Digital Converter (TDC) dalam pikosekon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan antara lebar bin waktu TDC, kuantisasi waktu tiba, dan lebar interval jarak yang diwakili tiap bin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi resolusi waktu TDC menjadi resolusi jarak satu arah dengan faktor dua untuk perjalanan pulang-pergi.</p>
  <h4>Poin bahasan</h4><p>Untuk pengukuran waktu terbang pulang-pergi, lebar bin waktu Δt memetakan lebar bin jarak ΔR = cΔt/2, dengan c = 299.792.458 m/s di vakum. Kuantisasi TDC menetapkan skala bin waktu, tetapi tidak dengan sendirinya menentukan ketelitian jarak total karena jitter dan sumber ketidakpastian lain juga berkontribusi (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt adalah lebar bin TDC, satuan sekon (s); ΔR adalah lebar bin jarak satu arah, satuan meter (m); c adalah laju cahaya di vakum, satuan meter per sekon (m/s); 1 ps = 10⁻¹² s.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔR = cΔt/2. Langkah 1: ubah Δt dari pikosekon ke sekon. Langkah 2: kalikan dengan c lalu bagi dua untuk memperoleh lebar bin jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δt = 10 ps = 10⁻¹¹ s, ΔR = 299.792.458 × 10⁻¹¹/2 = 0,00149896229 m = 1,49896229 mm. Latihan: hitung ΔR untuk Δt = 20 ps. (Jawaban: 0,00299792458 m = 2,99792458 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kuantisasi waktu TDC dan pemetaan bin ke jarak, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menentukan skala waktu histogram dari subbab 10.1 dan menjadi parameter pembacaan histogram pada subbab 10.5.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor dua pada konversi waktu pulang-pergi menjadi jarak menghasilkan lebar bin jarak dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Keseimbangan frame rate terhadap jumlah akumulasi pulsa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pertukaran antara jumlah pulsa yang diakumulasikan untuk satu histogram dan laju pembaruan frame pada frekuensi pengulangan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung waktu akumulasi dan frame rate ideal dari jumlah pulsa per frame serta frekuensi pulsa pemicu.</p>
  <h4>Poin bahasan</h4><p>Dengan frekuensi pulsa f_rep dan akumulasi N pulsa per frame, waktu akumulasi ideal adalah T_frame = N/f_rep dan frame rate ideal adalah f_frame = f_rep/N. Hubungan ini mengabaikan overhead pembacaan dan pemrosesan, sedangkan penambahan N biasanya meningkatkan jumlah hitungan tetapi menurunkan frame rate (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah pulsa yang diakumulasikan per frame, satuan pulsa; f_rep adalah frekuensi pengulangan pulsa, satuan hertz (Hz); T_frame adalah waktu akumulasi per frame, satuan sekon (s); f_frame adalah frame rate ideal, satuan hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_frame = N/f_rep dan f_frame = 1/T_frame = f_rep/N. Langkah 1: bagi N dengan f_rep untuk mendapatkan waktu per frame. Langkah 2: ambil kebalikan waktu tersebut untuk mendapatkan frame rate ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N = 20.000 pulsa dan f_rep = 10.000.000 Hz, maka T_frame = 20.000/10.000.000 = 0,002 s dan f_frame = 1/0,002 = 500 Hz. Latihan: berapa T_frame untuk 50.000 pulsa pada 10 MHz? (Jawaban: 0,005 s).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas laju akumulasi histogram TCSPC, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dari histogram subbab 10.1 dan menerapkan bin waktu TDC yang dibahas pada subbab 10.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frame rate ideal dengan frame rate aktual tanpa memperhitungkan overhead pembacaan dan pemrosesan melebihkan kinerja sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Optika Penerima dan Kopling Serat Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengumpulan, penyaluran, dan pengendalian cahaya pada jalur optik penerima LIDAR hingga permukaan aktif detektor, tanpa membahas pemrosesan sinyal atau pengukuran jarak presisi.</p>
  <details>
  <summary><h3>A. Bukaan efektif (aperture) dan etendue sistem penerima</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada luas bukaan yang benar-benar menerima cahaya dan kapasitas sistem untuk menerima berkas dari rentang sudut tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung etendue penerima dari luas bukaan dan sudut ruang penerimaan, lalu membandingkannya dengan etendue berkas masuk.</p>
  <h4>Poin bahasan</h4><p>Untuk bukaan lingkaran berdiameter D, luas geometrisnya A = πD²/4, sedangkan luas efektif dapat berkurang akibat penghalang atau transmisi optik kurang dari satu. Etendue dalam medium berindeks bias n adalah G = n²AΩ untuk penerimaan seragam terhadap sudut ruang Ω; etendue tidak berkurang pada sistem optik pasif ideal. (Saleh &amp; Teich, 2019, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah diameter bukaan dalam meter (m), A adalah luas bukaan dalam meter persegi (m²), Ω adalah sudut ruang dalam steradian (sr), n adalah indeks bias tanpa satuan, dan G adalah etendue dalam m² sr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan G = n²AΩ. Langkah 1: hitung A = πD²/4 dari diameter bukaan. Langkah 2: kalikan n², A, dan Ω untuk memperoleh G.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerima di udara memiliki D = 0,020 m dan Ω = 0,010 sr; dengan n = 1, A = π(0,020 m)²/4 = 0,0001π m² dan G = 0,0001π × 0,010 = 3,1415926536 × 10⁻⁶ m² sr. Jawaban: G ≈ 3,14 × 10⁻⁶ m² sr. Latihan: hitung G jika Ω = 0,020 sr dengan D tetap. (Jawaban: 6,28 × 10⁻⁶ m² sr)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada bukaan dan etendue penerima, bukan radiometri sumber atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi Subbab 11.B tentang kopling serat multimode dan Subbab 11.C tentang batas penerimaan berdasarkan NA.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah memakai sudut bidang dalam radian sebagai Ω tanpa mengubahnya menjadi sudut ruang dalam steradian.</p>
  </details>
  <details>
  <summary><h3>B. Penggunaan serat optik multimode untuk kopling ke detektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan serat multimode untuk mengumpulkan cahaya dari sistem penerima dan menyalurkannya ke area detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah diameter inti serat dan ukuran aktif detektor memadai untuk kopling geometris sederhana.</p>
  <h4>Poin bahasan</h4><p>Serat multimode dapat menerima banyak berkas dengan lintasan berbeda, tetapi koplingnya tetap dibatasi oleh ukuran inti, NA, dan kecocokan posisi ujung serat terhadap detektor. Untuk kopling langsung tanpa pembesaran, diameter bercak keluaran serat harus tidak melebihi diameter area aktif detektor agar seluruh bercak secara geometris tertampung. (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>d_f adalah diameter inti serat dalam meter (m), d_d adalah diameter area aktif detektor dalam meter (m), NA adalah numerical aperture tanpa satuan, dan η_geo adalah fraksi daya yang tertampung secara geometris tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bercak keluaran serat seragam dan terpusat, jika d_d ≥ d_f maka η_geo = 1; jika d_d di bawah d_f maka η_geo = (d_d/d_f)². Langkah 1: bandingkan d_d dengan d_f. Langkah 2: gunakan cabang persamaan yang sesuai untuk menghitung η_geo.</p>
  <h4>Contoh &amp; latihan</h4><p>Serat berinti d_f = 0,400 mm dipasangkan langsung ke detektor berdiameter d_d = 0,600 mm; karena 0,600 mm ≥ 0,400 mm, η_geo = 1. Jawaban: seluruh bercak tertampung secara geometris, dengan asumsi kedua sumbu optik sejajar dan tidak ada celah. Latihan: jika d_d = 0,200 mm, hitung η_geo. (Jawaban: (0,200/0,400)² = 0,25 atau 25%)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kopling geometris serat multimode ke detektor dan tidak mencakup penguat optik atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan konsep etendue dari Subbab 11.A dan menyiapkan pembahasan batas sudut penerimaan pada Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menganggap serat berinti besar selalu meningkatkan daya deteksi tanpa memeriksa kesesuaian NA dan ukuran area aktif detektor.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh numerical aperture (NA) terhadap penerimaan cahaya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan NA serat atau sistem penerima dengan sudut penerimaan cahaya di medium tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut penerimaan maksimum dari NA dan indeks bias medium luar.</p>
  <h4>Poin bahasan</h4><p>Dalam medium luar berindeks bias n₀, NA = n₀ sin θ_max, dengan θ_max sebagai setengah sudut penerimaan terhadap sumbu serat. NA yang lebih besar memperluas kerucut penerimaan, tetapi tidak menjamin peningkatan daya terkopel jika bukaan, etendue, atau kesesuaian berkas menjadi pembatas. (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>NA adalah numerical aperture tanpa satuan, n₀ adalah indeks bias medium luar tanpa satuan, dan θ_max adalah setengah sudut penerimaan dalam radian atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan θ_max = arcsin(NA/n₀), dengan syarat NA/n₀ ≤ 1. Langkah 1: bagi NA dengan n₀. Langkah 2: ambil arcsin hasil pembagian untuk memperoleh θ_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Serat dengan NA = 0,22 berada di udara dengan n₀ = 1,00; θ_max = arcsin(0,22) = 12,7097° ≈ 12,71°. Jawaban: setengah sudut penerimaannya 12,71°. Latihan: hitung θ_max untuk NA = 0,50 di udara. (Jawaban: 30,00°)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada penerimaan sudut berdasarkan NA, bukan propagasi pulsa di serat atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan kopling serat pada Subbab 11.B dan menjadi masukan untuk penilaian aberasi pada Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyamakan NA dengan sudut penerimaan, padahal NA merupakan besaran tak berdimensi yang terkait dengan sinus sudut tersebut.</p>
  </details>
  <details>
  <summary><h3>D. Aberasi lensa dan ukuran spot pada permukaan aktif detektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengaruh aberasi dan difraksi terhadap ukuran bercak serta kecocokannya dengan area aktif detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan diameter cakram Airy pada bidang fokus dan membandingkannya dengan diameter aktif detektor.</p>
  <h4>Poin bahasan</h4><p>Untuk lensa bundar ideal yang dibatasi difraksi, diameter cakram Airy hingga cincin gelap pertama adalah d_A = 2,44λN, dengan N = f/D sebagai bilangan-f. Aberasi seperti koma dan aberasi sferis dapat memperbesar atau mengubah bentuk spot, sehingga nilai d_A saja tidak mewakili ukuran spot nyata pada sistem yang teraberasi. (Silfvast, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>d_A adalah diameter cakram Airy dalam meter (m), λ adalah panjang gelombang dalam meter (m), N adalah bilangan-f tanpa satuan, f adalah panjang fokus dalam meter (m), dan D adalah diameter pupil dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan d_A = 2,44λN dan N = f/D. Langkah 1: hitung N dari panjang fokus dibagi diameter pupil. Langkah 2: kalikan 2,44, λ, dan N untuk memperoleh diameter cakram Airy.</p>
  <h4>Contoh &amp; latihan</h4><p>Lensa memiliki f = 0,050 m, D = 0,025 m, dan menerima λ = 905 nm = 905 × 10⁻⁹ m; N = 0,050/0,025 = 2 dan d_A = 2,44 × 905 × 10⁻⁹ × 2 = 4,4164 × 10⁻⁶ m = 4,4164 µm. Jawaban: diameter cakram Airy sekitar 4,42 µm, tanpa memasukkan aberasi. Latihan: hitung d_A jika N = 4 pada λ yang sama. (Jawaban: 8,8328 µm)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada estimasi spot optik di bidang detektor, bukan pemodelan lengkap fungsi sebar titik atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan batas NA dari Subbab 11.C dan mendukung penentuan geometri baffle pada Subbab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyebut diameter cakram Airy sebagai ukuran spot nyata tanpa menyatakan bahwa rumus tersebut mengasumsikan sistem bebas aberasi dan dibatasi difraksi.</p>
  </details>
  <details>
  <summary><h3>E. Desain baffle penekan cahaya liar internal (stray light)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penghalang internal yang mencegah lintasan langsung cahaya liar mencapai detektor tanpa menghalangi berkas berguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas sudut pandang geometris tabung baffle silindris dan menilai apakah berkas berguna dapat melewatinya.</p>
  <h4>Poin bahasan</h4><p>Untuk tabung baffle lurus berjari-jari dalam r dan panjang L, lintasan dari pusat satu ujung ke dinding ujung lainnya membatasi setengah sudut pandang geometris menurut tan θ_max = r/L. Baffle bersekat atau berpermukaan penyerap dapat menekan pantulan berulang, tetapi ukurannya harus diperiksa terhadap kerucut berkas berguna agar tidak menimbulkan vignetting. (Silfvast, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah jari-jari dalam baffle dalam meter (m), L adalah panjang baffle dalam meter (m), θ_max adalah setengah sudut pandang geometris dalam radian atau derajat, dan vignetting adalah pemotongan sebagian berkas berguna oleh apertur sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan θ_max = arctan(r/L). Langkah 1: hitung rasio r/L. Langkah 2: ambil arctan rasio tersebut untuk memperoleh setengah sudut pandang geometris.</p>
  <h4>Contoh &amp; latihan</h4><p>Baffle memiliki r = 0,005 m dan L = 0,050 m; θ_max = arctan(0,005/0,050) = arctan(0,1) = 5,7106° ≈ 5,71°. Jawaban: setengah sudut pandang geometrisnya 5,71°. Latihan: tentukan θ_max untuk r = 0,010 m dan L = 0,050 m. (Jawaban: arctan(0,2) = 11,31°)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada geometri baffle dan pencegahan lintasan cahaya liar internal, bukan analisis hamburan permukaan rinci atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan kebutuhan spot dan berkas dari Subbab 11.D serta menutup alur desain optika penerima yang dimulai pada Subbab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah memperkecil sudut pandang baffle tanpa memeriksa kerucut berkas berguna, karena tindakan itu dapat mengurangi sinyal melalui vignetting.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kalibrasi, Akurasi, dan Pengaruh Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kalibrasi dan evaluasi kesalahan pengukuran jarak lidar akibat karakteristik instrumen, target, atmosfer, gerak kendaraan, dan prosedur uji tertelusur, tanpa membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <details>
  <summary><h3>A. Kalibrasi offset jarak nol dan non-linearitas suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pemisahan offset jarak tetap dari perubahan bias yang bergantung pada suhu sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koreksi jarak pada suhu operasi tertentu dari offset dan koefisien suhu hasil kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Ukur offset terhadap target dengan jarak acuan tertelusur pada suhu acuan, lalu ulangi pengukuran pada beberapa suhu untuk mengestimasi koefisien perubahan bias. Jika residual setelah koreksi linear masih sistematis, model linear tidak memadai dan perlu tabel koreksi terkalibrasi; (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>d_m adalah jarak terukur dalam m, d_t adalah jarak acuan dalam m, b_0 adalah offset pada suhu acuan dalam m, k_T adalah koefisien suhu dalam m/°C, T dan T_0 adalah suhu operasi dan acuan dalam °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>b(T)=b_0+k_T(T-T_0), d_kor=d_m-b(T). Langkah 1: hitung b(T) dari offset, koefisien suhu, dan selisih suhu. Langkah 2: kurangkan b(T) dari jarak terukur untuk memperoleh jarak terkoreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan b_0=0,012 m, k_T=0,0004 m/°C, T_0=20 °C, T=45 °C, dan d_m=4,522 m, diperoleh b(T)=0,012+0,0004×25=0,022 m dan d_kor=4,522-0,022=4,500 m. Latihan: jika d_m=2,032 m pada suhu yang sama, tentukan d_kor (Jawaban: 2,010 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi bias jarak dan suhu, bukan kalibrasi sudut, penyelarasan antarsensor, atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.0 sebagai pengantar bab dan mendahului 12.2 tentang pengaruh sifat optik target.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengurangkan offset pada suhu acuan tanpa menambahkan perubahan bias akibat selisih suhu operasi.</p>
  </details>
  <details>
  <summary><h3>B. Dampak reflektansi rendah, permukaan cermin, dan absorpsi kaca</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penurunan daya pantul, pantulan spekular, dan transmisi dua arah pada kaca sebagai penyebab perubahan deteksi atau pembentukan gema jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan rasio daya pantul dan transmisi dua arah, serta menjelaskan mengapa keduanya tidak langsung sama dengan koreksi jarak.</p>
  <h4>Poin bahasan</h4><p>Untuk geometri dan daya pancar yang sama, target ber-reflektansi rendah menghasilkan daya pantul lebih kecil, sehingga sinyal dapat gagal melewati ambang deteksi dan jarak menjadi hilang atau bias. Permukaan cermin dapat mengarahkan pantulan menjauhi penerima, sedangkan kaca dapat meneruskan sebagian energi dan menghasilkan gema dari permukaan depan maupun objek di belakangnya; (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah reflektansi tanpa satuan, P_r adalah daya pantul terdeteksi dalam W, T_g adalah transmitansi kaca satu arah tanpa satuan, dan P_0 adalah daya acuan dalam W.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_r/P_0=ρ/ρ_0 untuk perbandingan target pada geometri setara; fraksi daya yang melewati kaca dua kali adalah T_g². Langkah 1: hitung rasio ρ/ρ_0 atau T_g² sesuai mekanisme yang diuji. Langkah 2: gunakan rasio daya untuk menilai margin deteksi, bukan menganggapnya sebagai koreksi jarak tanpa kalibrasi empiris.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ρ=0,10 dan ρ_0=0,80, rasio daya pantul ideal adalah 0,10/0,80=0,125, yaitu 12,5% dari acuan. Jika transmitansi kaca satu arah T_g=0,90, fraksi daya setelah lintasan masuk dan keluar kaca adalah 0,90²=0,81 atau 81%; latihan: hitung fraksi dua arah untuk T_g=0,80 (Jawaban: 0,64 atau 64%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas daya pantul dan gema optik pada target, bukan pemodelan rinci lapisan kaca atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.1 tentang kalibrasi instrumen dan mendahului 12.3 tentang hamburan atmosfer.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menganggap permukaan cermin selalu memberikan pantulan balik kuat, padahal arah pantul spekular dapat menjauhi apertur penerima.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh hujan, kabut, dan debu terhadap titik hantu (ghost points)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana hamburan atmosfer dan atenuasi lintasan menghasilkan titik semu atau mengurangi kekuatan gema objek sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah waktu pulang-pergi menjadi jarak dan menghitung transmisi dua arah pada koefisien atenuasi yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Tetes hujan, droplet kabut, dan partikel debu dapat menghamburkan cahaya ke penerima sebelum berkas mencapai objek, sehingga muncul gema pada jarak yang lebih pendek daripada objek sebenarnya. Atenuasi sepanjang lintasan menurunkan daya gema objek, dan intensitas hamburan bergantung pada ukuran partikel, panjang gelombang, serta kondisi atmosfer; (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak dalam m, c adalah laju cahaya dalam vakum sebesar 299 792 458 m/s, t adalah waktu pulang-pergi dalam s, β adalah koefisien atenuasi dalam m⁻¹, dan L adalah panjang lintasan satu arah dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>R=ct/2; fraksi transmisi pulang-pergi pada atenuasi seragam adalah exp(-2βL). Langkah 1: konversi waktu gema menjadi jarak dengan R=ct/2. Langkah 2: hitung exp(-2βL) untuk memperkirakan fraksi daya yang bertahan pada lintasan pergi-pulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Gema atmosfer pada t=30 ns memberi R=(299 792 458 m/s×30×10⁻⁹ s)/2=4,49688687 m, sekitar 4,497 m. Untuk β=0,020 m⁻¹ dan L=20 m, transmisi dua arah adalah exp(-0,8)=0,449329 atau sekitar 44,9%; latihan: hitung jarak gema pada t=20 ns (Jawaban: 2,99792458 m, sekitar 2,998 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hamburan dan atenuasi atmosfer pada pengukuran lidar, bukan identifikasi cuaca otomatis atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.2 tentang interaksi cahaya dengan target dan mendahului 12.4 tentang distorsi akibat gerak kendaraan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah mengklasifikasikan setiap gema dekat sebagai objek padat tanpa memeriksa apakah gema tersebut berasal dari hamburan hujan, kabut, atau debu.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi distorsi gerak (motion distortion) saat kendaraan melaju</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan perubahan pose kendaraan selama pemindaian yang membuat titik-titik satu bingkai lidar merepresentasikan waktu dan posisi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung simpangan translasi selama pemindaian dan menerapkan transformasi pose untuk menyatakan titik dalam kerangka waktu acuan.</p>
  <h4>Poin bahasan</h4><p>Pada kendaraan yang bergerak, setiap titik lidar diperoleh pada waktu akuisisi berbeda; tanpa kompensasi, satu pemindaian dapat tampak melengkung atau bergeser. Koreksi dilakukan dengan mentransformasikan setiap titik dari pose saat akuisisi ke kerangka pose acuan menggunakan estimasi gerak yang tersinkronisasi; (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>p_i adalah koordinat homogen titik pada pose akuisisi i dalam m, T_i adalah transformasi pose kendaraan pada waktu i, T_ref adalah transformasi pose pada waktu acuan, dan Δx adalah perpindahan translasi dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>p_ref=T_ref⁻¹T_i p_i; untuk laju konstan, Δx=vΔt. Langkah 1: hitung pose atau perpindahan kendaraan antara waktu akuisisi titik dan waktu acuan. Langkah 2: transformasikan koordinat titik dengan T_ref⁻¹T_i ke kerangka acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan melaju lurus dengan v=10 m/s selama Δt=0,10 s, sehingga Δx=10×0,10=1,00 m; titik yang diukur 0,10 s sebelum pose acuan harus dikoreksi sebesar 1,00 m sepanjang sumbu gerak menuju kerangka acuan, dengan asumsi gerak lurus dan laju konstan. Latihan: hitung perpindahan pada v=5 m/s selama 0,20 s (Jawaban: 1,00 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kompensasi gerak geometris pada data lidar kendaraan, bukan estimasi navigasi lengkap atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.3 tentang gangguan atmosfer dan mendahului 12.5 tentang protokol uji kinerja.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menerapkan satu pose untuk seluruh pemindaian saat kendaraan bergerak, sehingga titik yang direkam pada waktu berbeda tidak terkoreksi secara konsisten.</p>
  </details>
  <details>
  <summary><h3>E. Protokol uji kinerja jarak terhadap target standar tersertifikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pengukuran berulang terhadap target dengan jarak acuan tersertifikasi dan pelaporan bias serta galat akar kuadrat rerata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bias rerata dan RMSE dari data uji jarak, serta menyusun hasil yang dapat ditelusuri ke standar acuan.</p>
  <h4>Poin bahasan</h4><p>Uji harus mencatat jarak acuan tersertifikasi, identitas target, suhu, konfigurasi instrumen, jumlah pengulangan, dan kondisi permukaan agar hasil dapat diulang. Untuk setiap jarak, hitung galat terhadap nilai acuan dan laporkan bias rerata serta RMSE, disertai ketidakpastian dan kriteria penerimaan yang ditetapkan sebelum pengujian; (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>d_i adalah hasil ukur ke-i dalam m, d_ref adalah jarak standar tersertifikasi dalam m, e_i=d_i-d_ref adalah galat dalam m, N adalah jumlah pengulangan, bias adalah rerata e_i dalam m, dan RMSE adalah akar kuadrat rerata e_i² dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>e_i=d_i-d_ref; bias=(Σe_i)/N; RMSE=√(Σe_i²/N). Langkah 1: hitung e_i untuk setiap pengulangan terhadap jarak tersertifikasi. Langkah 2: hitung bias dan RMSE dari seluruh e_i, lalu bandingkan dengan kriteria penerimaan yang telah ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga galat 0,010 m, -0,020 m, dan 0,010 m, bias=(0,010-0,020+0,010)/3=0,000 m dan RMSE=√((0,010²+(-0,020)²+0,010²)/3)=√0,0002=0,0141421356 m, atau 14,1 mm pada tiga angka penting. Latihan: jika galatnya 0,010 m dan -0,010 m, hitung RMSE (Jawaban: 0,010 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas protokol evaluasi jarak terhadap target tersertifikasi, bukan sertifikasi regulatori menyeluruh atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 12.4 tentang koreksi gerak dan menutup rangkaian subbab Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah melaporkan RMSE tanpa menyatakan jarak acuan tersertifikasi, jumlah pengulangan, dan kondisi pengujian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pemrosesan Sinyal dan Point Cloud Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada geometri, penyaringan, segmentasi, registrasi, dan laju data point cloud untuk pemrosesan dasar, tanpa membahas algoritme persepsi lanjutan atau pengukuran jarak interferometrik presisi.</p>
  <details>
  <summary><h3>A. Konversi koordinat polar (R, theta, phi) ke Kartesian (x, y, z)</h3></summary>
  <p><strong>Catatan:</strong> Konversi menggunakan theta sebagai azimut dari sumbu x pada bidang xy dan phi sebagai elevasi dari bidang xy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koordinat Kartesian dari satu pengukuran jarak dan dua sudut dengan galat pembulatan di bawah 0,01 m.</p>
  <h4>Poin bahasan</h4><p>Gunakan satuan sudut yang konsisten, misalnya radian dalam perangkat lunak atau derajat yang dikonversi sebelum perhitungan. Konvensi sudut harus dicatat karena pertukaran azimut dan elevasi mengubah posisi hasil. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak radial dalam meter (m), theta adalah azimut, phi adalah elevasi, dan x, y, z adalah koordinat Kartesian dalam meter; sudut dinyatakan dalam radian atau derajat sesuai konvensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>x = R cos(phi) cos(theta), y = R cos(phi) sin(theta), z = R sin(phi). Langkah 1: samakan satuan sudut dan hitung nilai sinus-kosinusnya. Langkah 2: substitusikan R, theta, dan phi ke tiga persamaan untuk memperoleh x, y, z.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R = 10 m, theta = 30 derajat, dan phi = 20 derajat, diperoleh x = 8,14 m, y = 4,70 m, z = 3,42 m. Latihan: untuk R = 2 m, theta = 0 derajat, phi = 0 derajat, tentukan x, y, z (Jawaban: x = 2 m, y = 0 m, z = 0 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan konversi koordinat geometris dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar untuk A berikutnya, yang mengolah koordinat Kartesian hasil konversi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan phi sebagai sudut dari sumbu z tanpa mengubah persamaan menghasilkan komponen z yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Filtering titik Pencilan (outlier removal) dan voxel grid</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan memisahkan penghapusan titik pencilan berbasis jarak tetangga dari pengurangan jumlah titik melalui agregasi voxel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung centroid voxel dan menentukan apakah suatu titik melewati ambang jarak tetangga yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada penyaringan statistik, jarak rata-rata ke k tetangga terdekat dibandingkan dengan ambang yang ditentukan dari statistik seluruh cloud. Voxel grid membagi ruang menjadi sel berukuran tetap dan mengganti titik dalam sel terisi dengan centroid, sehingga mengurangi kepadatan data. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Voxel adalah sel kubus dengan panjang sisi l dalam meter (m); centroid adalah rata-rata koordinat titik dalam sel; k adalah jumlah tetangga tanpa satuan; ambang jarak dinyatakan dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk voxel berisi n titik p_i, centroid c = (1/n) sum(p_i), dengan rata-rata diterapkan pada x, y, z; indeks sel tiap sumbu ialah floor(x/l), floor(y/l), floor(z/l). Langkah 1: kelompokkan titik menurut indeks sel. Langkah 2: hitung centroid setiap sel terisi dan, untuk outlier, buang titik jika jarak rata-rata ke k tetangga melampaui ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu voxel terdapat titik (0,00; 0,00; 0,00) m dan (0,02; 0,00; 0,00) m, sehingga centroidnya (0,01; 0,00; 0,00) m; jika ambang jarak outlier 0,50 m dan jarak rata-rata titik uji ke k tetangganya 0,70 m, titik uji dibuang. Latihan: hitung centroid titik (0,00; 0,00; 0,00) m dan (0,04; 0,02; 0,00) m (Jawaban: (0,02; 0,01; 0,00) m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penyaringan geometris dasar dan tidak membahas denoising berbasis model sensor atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan koordinat dari A dan menyiapkan cloud yang lebih ringkas untuk segmentasi pada C.</p>
  <h4>Kesalahan umum</h4><p>Membuang titik berdasarkan jarak ke satu tetangga saja tanpa menetapkan k dan ambang yang konsisten membuat keputusan outlier tidak terdefinisi dengan baik.</p>
  </details>
  <details>
  <summary><h3>C. Segmentasi bidang tanah (RANSAC) untuk navigasi darat</h3></summary>
  <p><strong>Catatan:</strong> RANSAC digunakan untuk mencari bidang kandidat tanah dari sampel titik dan menguji dukungan titik lain terhadap model tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah iterasi minimum RANSAC untuk peluang keberhasilan tertentu dan menguji jarak titik terhadap bidang.</p>
  <h4>Poin bahasan</h4><p>Model bidang dapat ditulis ax + by + cz + d = 0 dengan normalisasi sqrt(a^2 + b^2 + c^2) = 1, sehingga jarak tegak lurus titik mudah dihitung. RANSAC memilih sampel minimal, membentuk model, lalu menghitung inlier berdasarkan ambang jarak yang ditetapkan. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>RANSAC adalah metode estimasi model robust; w adalah proporsi inlier, s adalah ukuran sampel minimal, p adalah peluang keberhasilan, N adalah jumlah iterasi, dan tau adalah ambang jarak dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>N = ceil[ln(1 - p) / ln(1 - w^s)]; jarak titik (x,y,z) ke bidang ialah |ax + by + cz + d| / sqrt(a^2 + b^2 + c^2), dan titik menjadi inlier jika jarak kurang dari atau sama dengan tau. Langkah 1: hitung N dari p, w, s lalu ambil sampel dan bentuk bidang pada tiap iterasi. Langkah 2: hitung inlier tiap model dan pilih model dengan dukungan inlier terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,99, w = 0,50, dan s = 3, N = ceil[ln(0,01) / ln(0,875)] = ceil(34,49) = 35 iterasi. Pada bidang z = 0 dengan tau = 0,10 m, titik (1,0; 2,0; 0,06) m berjarak 0,06 m dan menjadi inlier. Latihan: untuk w = 0,50, s = 3, dan p = 0,90, tentukan N (Jawaban: 18 iterasi).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas deteksi bidang tanah geometris dan tidak membahas klasifikasi semantik medan atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai cloud yang telah disaring pada B dan menyediakan titik tersegmentasi untuk registrasi pada D.</p>
  <h4>Kesalahan umum</h4><p>Menentukan inlier dengan nilai aljabar ax + by + cz + d tanpa membaginya dengan norma vektor normal membuat ambang jarak bergantung pada skala koefisien bidang.</p>
  </details>
  <details>
  <summary><h3>D. Registrasi dua point cloud dasar menggunakan ICP</h3></summary>
  <p><strong>Catatan:</strong> ICP menyelaraskan dua cloud dengan memperbarui pasangan titik terdekat dan transformasi kaku secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan translasi yang menyelaraskan dua cloud sederhana dan memeriksa galat residualnya.</p>
  <h4>Poin bahasan</h4><p>Transformasi kaku mempertahankan jarak antartitik dan terdiri atas matriks rotasi R serta vektor translasi t. ICP meminimalkan jumlah kuadrat jarak antara pasangan titik korespondensi, sehingga hasilnya bergantung pada inisialisasi dan pemilihan pasangan. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Point cloud adalah himpunan titik 3D; R adalah matriks rotasi 3 x 3 tanpa satuan, t adalah vektor translasi dalam meter (m), dan residual adalah selisih posisi dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan E(R,t) = sum_i ||R p_i + t - q_i||^2 dengan syarat R^T R = I dan det(R) = 1. Langkah 1: pasangkan titik cloud sumber p_i dengan titik terdekat q_i pada cloud target. Langkah 2: cari R dan t yang meminimalkan E, transformasikan cloud, lalu ulangi hingga perubahan E kecil atau iterasi maksimum tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Cloud sumber berisi p1 = (0,0,0) m dan p2 = (1,0,0) m, sedangkan target berisi q1 = (2,1,0) m dan q2 = (3,1,0) m; rotasi identitas dan t = (2,1,0) m memberi residual kedua titik nol dan E = 0 m^2. Latihan: jika target bergeser 0,5 m pada sumbu z, tentukan t (Jawaban: t = (0, 0, 0,5) m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi ICP pada transformasi kaku dasar dan tidak membahas pemetaan global atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil segmentasi C sebagai masukan yang dapat mengurangi pengaruh titik non-tanah pada registrasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pasangan titik terdekat selalu benar saat dua cloud memiliki inisialisasi buruk dapat membuat ICP konvergen ke penyelarasan lokal yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi kebutuhan bandwidth data point cloud per detik</h3></summary>
  <p><strong>Catatan:</strong> Estimasi laju data dihitung dari jumlah titik per detik, ukuran rekaman tiap titik, dan overhead transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kebutuhan laju bit dan membedakan laju payload dari laju transmisi setelah overhead.</p>
  <h4>Poin bahasan</h4><p>Ukuran rekaman per titik perlu memasukkan seluruh atribut yang dikirim, seperti koordinat, intensitas, dan waktu jika tersedia. Laju payload dihitung dari jumlah titik per detik dikalikan byte per titik, lalu overhead protokol diterapkan untuk memperkirakan kebutuhan jalur transmisi. (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah laju titik dalam titik/s, B_p adalah ukuran payload per titik dalam byte/titik, eta adalah fraksi overhead tanpa satuan, dan R_b adalah laju transmisi dalam bit/s; 1 byte = 8 bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_b = 8 f B_p (1 + eta). Langkah 1: hitung byte payload per detik sebagai f B_p. Langkah 2: kalikan dengan 8 dan faktor (1 + eta) untuk memperoleh bit/s termasuk overhead.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 100.000 titik/s, B_p = 16 byte/titik, dan eta = 0,25, payload = 1.600.000 byte/s = 1,6 MB/s dan R_b = 8 x 100.000 x 16 x 1,25 = 16.000.000 bit/s = 16 Mbit/s. Latihan: untuk f = 50.000 titik/s, B_p = 12 byte/titik, eta = 0, tentukan R_b (Jawaban: 4.800.000 bit/s atau 4,8 Mbit/s).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengestimasi laju data point cloud dan tidak membahas kompresi lanjutan atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghitung kebutuhan transmisi keluaran cloud yang diproses pada A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan byte per titik dengan laju titik tanpa mengonversi byte menjadi bit menghasilkan kebutuhan bandwidth yang delapan kali terlalu kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Keamanan Mata Laser (Eye Safety IEC 60825-1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penilaian emisi laser untuk keselamatan mata menurut IEC 60825-1, dengan nilai batas dan keputusan kepatuhan ditentukan memakai edisi standar yang berlaku serta pengujian oleh pihak kompeten.</p>
  <details>
  <summary><h3>A. Klasifikasi laser Kelas 1 yang aman untuk ruang publik</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi Kelas 1 ditentukan dari emisi yang dapat diakses dalam kondisi pengukuran dan penggunaan yang ditetapkan standar, bukan dari label daya nominal sumber laser saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan daya keluaran sumber dari emisi yang dapat diakses dan mengidentifikasi data uji yang diperlukan untuk menilai Kelas 1.</p>
  <h4>Poin bahasan</h4><p>Penilaian membandingkan emisi yang dapat diakses dengan batas emisi dapat diakses (AEL) untuk panjang gelombang, durasi, geometri, dan kondisi pengukuran yang berlaku. Sebutan aman untuk ruang publik tidak menggantikan penilaian bahaya lain, seperti risiko listrik, kebakaran, atau paparan akibat servis; (Silfvast, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>AEL adalah batas emisi dapat diakses menurut kelas dan kondisi standar, dinyatakan sebagai daya dalam watt (W), energi dalam joule (J), atau besaran radiometrik terkait; emisi dapat diakses adalah radiasi yang dapat mencapai posisi pengukuran melalui apertur yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penapisan r = E_akses/AEL; r ≤ 1 hanya menunjukkan pemenuhan pada kondisi uji yang dipakai, bukan sertifikasi. Langkah 1: tentukan E_akses dan AEL untuk kondisi standar yang sama. Langkah 2: hitung r dan serahkan penetapan kelas akhir kepada prosedur IEC 60825-1 yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam contoh hipotetis, laporan uji memberi E_akses = 0,20 mW dan AEL yang berlaku untuk konfigurasi uji itu = 0,40 mW; r = 0,20/0,40 = 0,50, sehingga hasil berada di bawah AEL pada kondisi uji tersebut, tetapi belum cukup untuk menyatakan produk tersertifikasi Kelas 1. Latihan: jika E_akses = 0,30 mW dengan AEL yang sama, hitung r (Jawaban: 0,75).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan rancangan sumber laser tertutup atau penilaian bahaya nonoptik, dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B tentang ketergantungan batas paparan pada panjang gelombang dan dilanjutkan subbab C tentang NOHD.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan Kelas 1 hanya dari daya laser internal tanpa mengukur emisi yang dapat diakses pada konfigurasi produk.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan batas MPE 905 nm (fokus retina) vs 1550 nm (kornea)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan risiko pada 905 nm dan 1550 nm berasal dari transmisi optik mata dan lokasi penyerapan, sedangkan nilai MPE aktual tetap bergantung pada durasi, ukuran sumber, pulsa, dan kondisi paparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa MPE untuk 905 nm dan 1550 nm harus diambil terpisah dari tabel standar dan tidak dapat dibandingkan memakai satu nilai tetap.</p>
  <h4>Poin bahasan</h4><p>Radiasi sekitar 905 nm dapat melewati media mata dan difokuskan ke retina, sedangkan pada 1550 nm penyerapan oleh bagian anterior mata, terutama kornea, lebih dominan. MPE harus dipilih dari tabel yang sesuai dengan panjang gelombang dan parameter paparan; perbedaan lokasi penyerapan tidak berarti semua paparan 1550 nm otomatis aman; (Saleh &amp; Teich, 2019, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>MPE (maximum permissible exposure) adalah paparan maksimum yang diizinkan pada kondisi tertentu, dinyatakan sebagai irradiansi W/m² atau paparan radian J/m²; λ adalah panjang gelombang dalam meter (m), dengan 905 nm = 9,05 × 10⁻⁷ m dan 1550 nm = 1,55 × 10⁻⁶ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa tunggal, paparan radian H = Q/A, dengan Q energi pulsa (J) dan A luas apertur (m²); syarat penapisan ialah H ≤ H_MPE(λ, t, kondisi). Langkah 1: ambil H_MPE dari edisi IEC yang berlaku untuk λ dan kondisi paparan yang tepat. Langkah 2: hitung H dari energi dan luas apertur, lalu bandingkan besaran dengan satuan yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan, hanya untuk latihan perbandingan, laporan penilaian yang berlaku memberi H_MPE = 0,10 J/m² pada 905 nm dan 0,40 J/m² pada 1550 nm untuk kondisi paparan tertentu; paparan 0,08 J/m² menghasilkan rasio 0,80 pada 905 nm dan 0,20 pada 1550 nm. Angka MPE ini adalah masukan hipotetis, bukan nilai normatif IEC; latihan: untuk H = 0,20 J/m², hitung rasio pada kedua batas (Jawaban: 2,00 pada 905 nm dan 0,50 pada 1550 nm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan pemilihan MPE menurut panjang gelombang dan tidak menetapkan nilai universal atau menggantikan tabel IEC 60825-1, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A tentang klasifikasi dan menyediakan masukan panjang gelombang untuk perhitungan NOHD pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah memakai MPE 1550 nm untuk emisi 905 nm karena menganggap semua panjang gelombang inframerah memiliki batas paparan yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan jarak bahaya mata nominal (NOHD)</h3></summary>
  <p><strong>Catatan:</strong> NOHD adalah jarak model ketika paparan berkas turun ke batas yang dipilih, dengan hasil yang hanya sah jika geometri berkas, divergensi, dan kondisi atmosfer sesuai asumsi perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung NOHD berkas divergen dari energi pulsa, divergensi sudut, dan batas paparan yang telah ditetapkan secara sah.</p>
  <h4>Poin bahasan</h4><p>Untuk berkas lingkaran yang menyebar di medan jauh, luas penampang pada jarak R dapat diperkirakan dari sudut divergensi penuh θ dan diameter berkas d ≈ θR. Model ini mengabaikan struktur berkas, pantulan, dan faktor koreksi standar, sehingga hasilnya merupakan penapisan dan bukan pengganti evaluasi IEC; (Svelto, 2010, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>NOHD adalah nominal ocular hazard distance dalam meter (m); Q adalah energi pulsa dalam joule (J); θ adalah divergensi sudut penuh dalam radian (rad); H_lim adalah batas paparan radian dalam J/m².</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan H(R) = 4Q/(πθ²R²), NOHD = √[4Q/(πθ²H_lim)]. Langkah 1: samakan satuan Q, θ, dan H_lim serta pastikan θ adalah sudut penuh. Langkah 2: substitusikan nilai ke persamaan untuk memperoleh R dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q = 1,00 µJ = 1,00 × 10⁻⁶ J, θ = 1,00 mrad = 1,00 × 10⁻³ rad, dan H_lim = 0,100 J/m² sebagai masukan hipotetis, NOHD = √[4 × 10⁻⁶/(π × 10⁻⁶ × 0,100)] = √(40/π) = 3,568248 m, atau 3,568 m. Latihan: jika Q menjadi 4,00 µJ dengan nilai lain tetap, hitung NOHD (Jawaban: 7,136496 m, atau 7,136 m).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini terbatas pada model berkas lingkaran divergen di medan jauh dan tidak mencakup pantulan spekular, berkas terstruktur, atau seluruh faktor koreksi standar, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan pemilihan MPE pada subbab B dan menjadi dasar penilaian kendali pulsa pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan divergensi setengah sudut ke persamaan yang mensyaratkan sudut penuh, sehingga NOHD terhitung dua kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>D. Strategi manajemen daya pulsa dan duty cycle agar Kelas 1</h3></summary>
  <p><strong>Catatan:</strong> Pengendalian pulsa perlu mempertimbangkan energi tiap pulsa, laju pengulangan, durasi paparan, dan aturan penjumlahan paparan yang berlaku, bukan hanya daya rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya rata-rata dari energi pulsa dan laju pengulangan serta menyebutkan pemeriksaan tambahan yang diperlukan sebelum menetapkan kepatuhan Kelas 1.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa berulang, daya rata-rata terkait dengan energi pulsa dan frekuensi pengulangan, tetapi batas paparan juga dapat dipengaruhi paparan tiap pulsa, jumlah pulsa, dan aturan grup pulsa dalam standar. Pengurangan energi pulsa, laju pengulangan, atau waktu aktif dapat menjadi kendali desain, tetapi setiap konfigurasi tetap harus diuji terhadap AEL yang berlaku; (Agrawal, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah energi per pulsa (J), f adalah frekuensi pengulangan (Hz), P_avg adalah daya rata-rata (W), T_on adalah waktu aktif (s), dan T adalah periode pengamatan (s); duty cycle D = T_on/T tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_avg = Qf dan, untuk pola hidup-mati ideal, D = T_on/T. Langkah 1: hitung P_avg dari Q dan f, lalu hitung D dari durasi aktif dan periode. Langkah 2: uji emisi pulsa tunggal serta rangkaian pulsa menurut AEL dan aturan paparan standar, bukan hanya membandingkan P_avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Q = 0,50 µJ = 5,0 × 10⁻⁷ J dan f = 20 kHz = 2,0 × 10⁴ Hz, P_avg = 1,0 × 10⁻² W = 10 mW; jika T_on = 2 ms dalam periode T = 10 ms, D = 0,20 = 20%. Latihan: jika frekuensi dinaikkan menjadi 40 kHz dengan Q tetap, hitung daya rata-rata (Jawaban: 20 mW).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hubungan parameter pulsa dan langkah kendali desain, bukan nilai batas universal untuk semua produk atau pengganti pengujian IEC 60825-1, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti model NOHD pada subbab C dan dilanjutkan subbab E tentang rekaman uji yang membuktikan hasil penilaian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyatakan laser patuh Kelas 1 hanya karena daya rata-ratanya rendah tanpa memeriksa energi tiap pulsa dan paparan rangkaian pulsa.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi uji keamanan mata sebelum sertifikasi produk</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi prauji harus membuat konfigurasi, metode, instrumen, dan hasil dapat ditelusuri sehingga pengujian formal dapat mengulang kondisi emisi yang dinilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun daftar rekaman minimum yang menghubungkan konfigurasi produk dengan hasil pengukuran emisi dan keputusan klasifikasi.</p>
  <h4>Poin bahasan</h4><p>Rekaman teknis yang berguna mencakup identitas sampel, revisi perangkat keras dan perangkat lunak, panjang gelombang, parameter pulsa, apertur dan jarak ukur, instrumen beserta status kalibrasi, kondisi operasi terburuk, serta data mentah dan ketidakpastian. Penetapan kelas dan klaim kepatuhan harus merujuk pada edisi IEC 60825-1 serta metode uji yang berlaku bagi produk; (Silfvast, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian pengukuran dinyatakan dalam satuan besaran ukur yang sama atau sebagai ketidakpastian relatif; keterlacakan adalah hubungan terdokumentasi antara hasil ukur dan acuan kalibrasi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil ukur emisi adalah E dan ketidakpastian diperluasnya U, batas konservatif penapisan ialah E + U ≤ AEL. Langkah 1: dokumentasikan E, U, kondisi ukur, alat, dan konfigurasi produk. Langkah 2: bandingkan E + U dengan AEL yang benar dan simpan dasar pemilihan AEL serta keputusan penilai.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam contoh hipotetis, E = 0,32 mW, U = 0,03 mW, dan AEL untuk konfigurasi uji yang sama = 0,40 mW; E + U = 0,35 mW ≤ 0,40 mW, sehingga lolos penapisan konservatif pada data itu saja. Latihan: jika U naik menjadi 0,09 mW, hitung E + U dan putuskan hasil penapisan (Jawaban: 0,41 mW, tidak lolos karena melebihi 0,40 mW).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan unsur rekaman prauji dan tidak mengesahkan produk atau menggantikan pengujian oleh laboratorium yang kompeten, serta tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah subbab D dengan menghubungkan parameter desain dan hasil ukur ke berkas evaluasi produk.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpan angka daya tanpa mencatat apertur, jarak, konfigurasi operasi, dan panjang gelombang sehingga hasil tidak dapat dibandingkan dengan AEL yang tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Nyata 1: Kendaraan Otonom dan Robotika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan, integrasi, pemetaan, dan penggunaan LiDAR pada kendaraan otonom serta robot industri, dengan fokus pada kinerja operasional dan batas rekayasa sistem, bukan pengukuran jarak presisi berbasis interferometri.</p>
  <details>
  <summary><h3>A. Spesifikasi LiDAR otomotif: jarak 200 m pada target 10%</h3></summary>
  <p><strong>Catatan:</strong> Uraian menetapkan arti klaim jangkauan 200 m pada target dengan reflektansi 10% serta kondisi pengujian yang harus menyertainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan SNR dari jarak acuan ke jarak 200 m dan menyebutkan asumsi yang diperlukan untuk menilai klaim jangkauan.</p>
  <h4>Poin bahasan</h4><p>Untuk target dan geometri yang sama, daya pantul LiDAR monostatik dari target luas dapat didekati berbanding terbalik dengan kuadrat jarak, sehingga SNR berubah sebagai rasio kuadrat jarak bila derau penerima tetap. Reflektansi 10% tidak sendirian menentukan jangkauan; ukuran target, transmisi atmosfer, apertur, panjang gelombang, ambang deteksi, dan kondisi uji juga harus dinyatakan (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak target dalam meter (m), ρ adalah reflektansi tanpa satuan, SNR adalah rasio daya sinyal terhadap daya derau tanpa satuan, dan SNR_dB = 10 log10(SNR).</p>
  <h4>Rumus &amp; prosedur</h4><p>SNR₂ = SNR₁(R₁/R₂)² untuk target serta kondisi penerima yang sama. Langkah 1: tetapkan SNR acuan dan jarak R₁; langkah 2: kalikan SNR acuan dengan (R₁/R₂)² untuk memperoleh SNR pada R₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengujian memberi SNR 40 pada target ρ = 0,10 di R₁ = 100 m, maka pada R₂ = 200 m diperoleh SNR₂ = 40(100/200)² = 10, setara 10 log10(10) = 10 dB. Jadi, klaim 200 m memenuhi ambang SNR 10 hanya dalam asumsi model tersebut. Latihan: berapa SNR pada 150 m dengan data acuan yang sama? (Jawaban: 40(100/150)² = 17,777… atau sekitar 17,8.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar spesifikasi sensor sebelum subbab B membahas penggabungan data LiDAR, kamera, dan radar.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyatakan jangkauan 200 m tanpa menyebut reflektansi target, ambang deteksi, dan kondisi pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Fusi data LiDAR dengan kamera dan radar milimeter</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penyelarasan koordinat dan penggabungan pengukuran sensor yang memiliki ketidakpastian berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi jarak gabungan dari tiga sensor independen menggunakan pembobotan berdasarkan varians.</p>
  <h4>Poin bahasan</h4><p>Fusi tingkat pengukuran dapat memakai rata-rata berbobot kebalikan varians jika estimasi sensor tidak bias dan galatnya independen. Sebelum penggabungan, data perlu diselaraskan terhadap waktu dan kerangka koordinat kendaraan agar pengukuran merujuk pada objek serta saat yang sama (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>z_i adalah estimasi jarak sensor ke-i dalam meter (m), σ_i adalah simpangan baku galat dalam meter (m), dan z_f adalah estimasi jarak gabungan dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>z_f = [Σ(z_i/σ_i²)]/[Σ(1/σ_i²)] dan σ_f = [Σ(1/σ_i²)]^(-1/2). Langkah 1: hitung bobot setiap sensor w_i = 1/σ_i²; langkah 2: hitung jumlah w_i z_i lalu bagi dengan jumlah w_i.</p>
  <h4>Contoh &amp; latihan</h4><p>LiDAR mengukur 20,0 m dengan σ = 0,2 m, kamera 20,5 m dengan σ = 0,5 m, dan radar 19,7 m dengan σ = 0,3 m. Bobotnya 25, 4, dan 11,111… m⁻²; z_f = (25×20,0 + 4×20,5 + 11,111…×19,7)/(25+4+11,111…) = 19,967… m, atau 19,97 m. Latihan: jika ketidakpastian kamera turun menjadi 0,25 m, berapa bobot kamera? (Jawaban: 1/0,25² = 16 m⁻².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan spesifikasi sensor pada subbab A dan menyediakan masukan persepsi bagi pemetaan SLAM pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah merata-ratakan jarak sensor tanpa memperhitungkan varians dan tanpa menyelaraskan waktu pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan SLAM dalam ruang menggunakan LiDAR solid-state</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan pembahasan pada estimasi gerak dan peta lokal dari pencocokan pemindaian LiDAR solid-state dalam ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mentransformasikan titik hasil pemindaian ke kerangka peta 2D menggunakan pose robot yang diberikan.</p>
  <h4>Poin bahasan</h4><p>SLAM memperkirakan pose sensor sekaligus peta lingkungan dari pengukuran berulang, sehingga galat pose dapat memengaruhi posisi fitur pada peta. LiDAR solid-state menghindari pemindaian mekanis berputar, tetapi bidang pandang dan pola pemindaian perangkat tetap membatasi cakupan data yang tersedia (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>(x_s,y_s) adalah koordinat titik pada kerangka sensor dalam meter (m), (x_p,y_p) adalah koordinat titik pada kerangka peta dalam meter (m), (t_x,t_y) adalah translasi dalam meter (m), dan θ adalah sudut pose dalam radian (rad).</p>
  <h4>Rumus &amp; prosedur</h4><p>[x_p;y_p] = [t_x;t_y] + [[cos θ, −sin θ],[sin θ, cos θ]][x_s;y_s]. Langkah 1: hitung rotasi titik dengan matriks sudut θ; langkah 2: tambahkan translasi pose untuk memperoleh koordinat peta.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk titik sensor (3 m, 1 m), pose translasi (1 m, 2 m), dan θ = 90° = π/2 rad, rotasi menghasilkan (−1 m, 3 m), lalu translasi menghasilkan titik peta (0 m, 5 m). Latihan: dengan pose yang sama, transformasikan titik sensor (2 m, 0 m). (Jawaban: rotasi (0 m, 2 m), lalu translasi menghasilkan (1 m, 4 m).)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memanfaatkan data sensor yang dibahas pada subbab B dan beralih ke respons gerak robot pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menerapkan translasi sebelum rotasi ketika transformasi yang digunakan mensyaratkan rotasi dilakukan pada kerangka sensor terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Penghindaran rintangan AGV/AMR di gudang industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan laju kendaraan, latensi sistem, dan perlambatan pengereman dengan jarak aman saat mendeteksi rintangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jarak berhenti minimum AGV/AMR dari kecepatan, latensi, dan perlambatan yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Jarak berhenti terdiri atas jarak yang ditempuh selama latensi deteksi dan kendali serta jarak pengereman setelah perlambatan mulai bekerja. Nilai perlambatan harus mewakili kondisi kendaraan dan lantai yang relevan, sedangkan jarak keselamatan tambahan perlu memperhitungkan ketidakpastian deteksi dan respons sistem (Svelto, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah kecepatan kendaraan dalam meter per sekon (m/s), τ adalah latensi total dalam sekon (s), a adalah besar perlambatan dalam meter per sekon kuadrat (m/s²), dan d adalah jarak berhenti dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>d = vτ + v²/(2a), untuk a di atas 0. Langkah 1: hitung jarak selama latensi vτ; langkah 2: hitung jarak pengereman v²/(2a), lalu jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>AGV bergerak pada v = 1,5 m/s, latensi τ = 0,12 s, dan perlambatan a = 0,75 m/s². Jarak latensi = 1,5×0,12 = 0,18 m; jarak pengereman = 1,5²/(2×0,75) = 1,50 m; maka d = 1,68 m. Jika margin keselamatan 0,30 m ditambahkan, ambang deteksi menjadi 1,98 m. Latihan: hitung jarak berhenti tanpa margin pada v = 1,0 m/s dengan τ = 0,10 s dan a = 0,50 m/s². (Jawaban: 0,10 + 1,00 = 1,10 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan hasil persepsi dan pemetaan dari subbab C sebelum subbab E membahas batas rekayasa unit otomotif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menghitung hanya jarak pengereman dan mengabaikan jarak yang ditempuh selama latensi sistem.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off biaya, ukuran, dan konsumsi daya unit otomotif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pilihan unit LiDAR dengan menautkan daya listrik, energi operasi, ukuran kemasan, dan biaya terhadap kebutuhan kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya dan energi operasi unit dari tegangan, arus, serta lama pemakaian, lalu membandingkan hasilnya antarkonfigurasi.</p>
  <h4>Poin bahasan</h4><p>Konsumsi daya listrik unit dapat dihitung dari tegangan dan arus, sedangkan energi operasi bergantung pada daya dan lama pemakaian. Perbandingan biaya dan ukuran perlu dilakukan bersama kinerja ukur serta kebutuhan integrasi, karena angka daya saja tidak menetapkan kelayakan unit (Saleh &amp; Teich, 2019, Ch. 19).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya listrik dalam watt (W), V adalah tegangan dalam volt (V), I adalah arus dalam ampere (A), t adalah waktu operasi dalam jam (h), dan E adalah energi dalam watt-jam (Wh).</p>
  <h4>Rumus &amp; prosedur</h4><p>P = VI dan E = Pt. Langkah 1: kalikan tegangan dengan arus untuk memperoleh daya; langkah 2: kalikan daya dengan waktu operasi untuk memperoleh energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Unit yang beroperasi pada 12 V dan 4 A menggunakan P = 12×4 = 48 W; selama 8 h, energinya E = 48×8 = 384 Wh. Unit pembanding 24 V dan 2,5 A menggunakan 60 W dan 480 Wh selama 8 h, yaitu 96 Wh lebih banyak. Latihan: berapa energi unit 48 W selama 5 h? (Jawaban: 48×5 = 240 Wh.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup bab dengan menimbang kendala implementasi yang mengikuti penghindaran rintangan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan daya dalam watt dengan energi dalam watt-jam tanpa mengalikan daya dengan lama operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Nyata 2: Survei Udara (Drone) dan Pemetaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perencanaan dan georeferensi survei udara berbasis lidar, dari kerapatan titik dan parameter penerbangan hingga cakupan baterai, tanpa mengulas pemrosesan peta di luar kebutuhan survei.</p>
  <details>
  <summary><h3>A. Perhitungan kerapatan titik per meter persegi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan kerapatan titik sebagai jumlah titik lidar yang tercatat dibagi luas area survei, dengan luas dihitung pada bidang horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan titik dalam titik/m² dari jumlah titik dan luas survei serta membedakan hasil hitung dari kerapatan efektif setelah penyaringan data.</p>
  <h4>Poin bahasan</h4><p>Kerapatan nominal untuk satu lintasan dihitung dari jumlah titik yang tercatat dibagi luas cakupan horizontal dalam meter persegi. Tumpang tindih lintasan dapat menaikkan kerapatan pada area bersama, sehingga laporan perlu menyatakan apakah angka yang digunakan nominal atau hasil gabungan lintasan (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah kerapatan titik (titik/m²); N adalah jumlah titik (titik); A adalah luas horizontal (m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>D = N/A. Langkah 1: ubah luas survei ke m² dan tentukan N untuk area yang sama. Langkah 2: bagi N dengan A, lalu bulatkan sesuai ketelitian data masukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah petak seluas 0,12 km² memiliki 180.000 titik. A = 0,12 × 1.000.000 = 120.000 m² dan D = 180.000/120.000 = 1,5 titik/m². Jawaban: 1,5 titik/m². Latihan: 240.000 titik pada 0,16 km² menghasilkan berapa? (Jawaban: 1,5 titik/m².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rekonstruksi permukaan atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar kuantitatif bagi subbab B, yang menghubungkan kerapatan titik dengan tinggi terbang, kecepatan drone, dan PRF.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membagi jumlah titik dengan luas dalam km² tanpa mengubahnya menjadi m², sehingga hasil kerapatan keliru dengan faktor 1.000.000.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh tinggi terbang, kecepatan drone, dan PRF</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan antara jarak antarlintasan, laju pulsa, dan kecepatan maju drone dengan kerapatan titik ideal pada sapuan nadir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan kerapatan titik ideal untuk satu kanal nadir dari PRF, kecepatan drone, tinggi terbang, dan sudut sapuan yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Untuk satu titik per pulsa dan cakupan sapuan penuh, lebar sapuan nadir W = 2h tan(θ/2), dengan h tinggi di atas permukaan dan θ sudut sapuan penuh. Kerapatan ideal D = PRF/(vW) mengasumsikan lintasan bersebelahan tanpa celah, tanpa kehilangan pulsa, dan tanpa penghitungan ganda akibat tumpang tindih (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>h adalah tinggi terbang di atas permukaan (m); θ adalah sudut sapuan penuh (rad atau °); W adalah lebar sapuan (m); v adalah kecepatan maju (m/s); PRF adalah frekuensi pengulangan pulsa (pulsa/s); D adalah kerapatan ideal (titik/m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>W = 2h tan(θ/2); D = PRF/(vW). Langkah 1: hitung W dari h dan θ. Langkah 2: hitung D dengan membagi PRF oleh hasil kali v dan W.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan h = 100 m, θ = 60°, v = 5 m/s, dan PRF = 100.000 pulsa/s, W = 2 × 100 × tan(30°) = 115,4700538 m dan D = 100.000/(5 × 115,4700538) = 173,2050808 titik/m², atau 173 titik/m² jika dibulatkan ke bilangan bulat terdekat. Jawaban: sekitar 173 titik/m². Latihan: untuk h = 80 m, θ = 60°, v = 4 m/s, dan PRF = 80.000 pulsa/s, berapa D? (Jawaban: 216,5063509 titik/m².)</p>
  <h4>Batas Cakupan</h4><p>Perkiraan ini tidak mencakup model pantulan kompleks atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab A dan menyediakan parameter penerbangan yang digunakan untuk menilai cakupan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai sudut setengah sapuan sebagai θ pada rumus W = 2h tan(θ/2), sehingga lebar sapuan terhitung terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>C. Integrasi IMU dan GNSS-RTK untuk georeferensi akurat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan posisi GNSS-RTK, orientasi IMU, lengan tuas, dan jarak ukur untuk mengubah pengamatan lidar menjadi koordinat dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koordinat titik lidar dari posisi sensor, orientasi, lengan tuas, dan vektor jarak pada satu sistem koordinat yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Koordinat titik dalam kerangka dunia diperoleh dengan menambahkan posisi GNSS sensor pada vektor lengan tuas dan vektor jarak yang telah diputar memakai orientasi IMU. Keselarasan waktu GNSS, IMU, dan lidar penting karena galat sinkronisasi menghasilkan pergeseran yang bertambah sebanding dengan kecepatan platform (Saleh &amp; Teich, 2019, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>p_world adalah koordinat titik dalam kerangka dunia (m); p_GNSS adalah posisi antena GNSS (m); R(q) adalah matriks rotasi dari orientasi IMU q (tanpa satuan); l adalah vektor lengan tuas antena-ke-sensor (m); r adalah vektor jarak sensor-ke-titik dalam kerangka sensor (m); Δt adalah galat sinkronisasi waktu (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_world = p_GNSS + R(q)(l + r). Langkah 1: nyatakan p_GNSS, l, dan r pada kerangka koordinat yang ditentukan serta selaraskan cap waktu. Langkah 2: putar vektor l + r dengan R(q), lalu tambahkan hasilnya pada p_GNSS.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kerangka ENU, p_GNSS = (100, 200, 50) m, orientasi tegak tanpa rotasi, l = (0, 0, 0) m, dan vektor jarak ke titik tepat di bawah sensor r = (0, 0, −80) m. Maka p_world = (100, 200, 50) + (0, 0, −80) = (100, 200, −30) m. Jawaban: koordinat titik adalah (100, 200, −30) m dalam kerangka ENU yang dinyatakan. Latihan: jika galat waktu 0,02 s pada kecepatan 5 m/s, berapa besar pergeseran sepanjang lintasan? (Jawaban: 0,10 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada georeferensi langsung dan sinkronisasi sensor, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab B dan menyediakan koordinat georeferensi yang diperlukan untuk analisis penetrasi kanopi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menerapkan matriks orientasi pada koordinat yang sudah berada di kerangka dunia, sehingga vektor jarak terputar dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi topografi hutan: penetrasi multi-echo kanopi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemanfaatan beberapa gema dari satu pulsa untuk membedakan pantulan tajuk, lapisan vegetasi, dan permukaan tanah pada survei hutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi gema tanah dari jumlah gema yang diklasifikasikan sebagai tanah dan jumlah seluruh gema valid dalam petak yang sama.</p>
  <h4>Poin bahasan</h4><p>Satu pulsa lidar dapat menghasilkan beberapa gema ketika energi pantul berasal dari lapisan vegetasi berbeda dan permukaan tanah. Fraksi gema tanah merupakan indikator sederhana penetrasi kanopi, tetapi bukan pengganti validasi klasifikasi tanah atau pengukuran kerapatan vegetasi independen (Silfvast, 2004, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>N_g adalah jumlah gema valid yang diklasifikasikan sebagai pantulan tanah (gema); N_t adalah jumlah seluruh gema valid dalam petak (gema); P_g adalah fraksi gema tanah (tanpa satuan atau %).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_g = N_g/N_t; P_g(%) = 100N_g/N_t. Langkah 1: tetapkan petak dan hitung gema valid serta gema yang diklasifikasikan sebagai tanah. Langkah 2: bagi N_g dengan N_t dan kalikan 100 untuk menyatakan hasil dalam persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu petak, terdapat 1.200 gema valid dan 240 gema diklasifikasikan sebagai gema tanah. P_g = 240/1.200 = 0,20, sehingga P_g = 20%. Jawaban: fraksi gema tanah 20%. Latihan: jika 150 dari 750 gema valid adalah gema tanah, berapa fraksinya? (Jawaban: 20%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rekonstruksi bawah tajuk atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti subbab C, yang menjelaskan georeferensi, dan mendahului subbab E tentang perencanaan cakupan berdasarkan daya baterai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai jumlah pulsa sebagai penyebut, bukan jumlah gema valid, sehingga fraksi gema tanah tidak sesuai dengan definisi yang digunakan.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi luas cakupan survei per satu baterai penerbangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkirakan luas cakupan horizontal berdasarkan kecepatan, waktu terbang yang dapat digunakan, lebar sapuan, dan tumpang tindih lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung luas cakupan per penerbangan dalam m² dan km² serta memasukkan fraksi tumpang tindih yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan paralel dengan lebar sapuan tetap, luas cakupan ideal adalah hasil kali jarak tempuh dan lebar sapuan efektif. Waktu yang dipakai harus merupakan waktu survei yang dapat digunakan setelah alokasi cadangan baterai, sedangkan faktor tumpang tindih mengurangi luas unik yang tercakup (Agrawal, 2021, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah luas unik yang tercakup (m²); v adalah kecepatan maju (m/s); T adalah waktu survei yang dapat digunakan (s); W adalah lebar sapuan (m); o adalah fraksi tumpang tindih lintasan (tanpa satuan, antara 0 dan 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = vTW(1 − o). Langkah 1: ubah T ke detik dan tentukan W serta o sebagai fraksi desimal. Langkah 2: hitung vTW(1 − o), lalu bagi dengan 1.000.000 jika hasil perlu dinyatakan dalam km².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan v = 5 m/s, T = 24 menit = 1.440 s, W = 120 m, dan o = 0,20, A = 5 × 1.440 × 120 × (1 − 0,20) = 691.200 m² = 0,6912 km². Jawaban: 0,6912 km² luas unik ideal. Latihan: untuk v = 4 m/s, T = 1.200 s, W = 100 m, dan o = 0,25, berapa A? (Jawaban: 360.000 m² atau 0,36 km².)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini tidak membahas perencanaan misi adaptif atau interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian dengan menerapkan lebar sapuan dari subbab B dan parameter survei yang mendukung pemetaan pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan 20 sebagai o untuk tumpang tindih 20%, bukan 0,20, sehingga faktor luas unik menjadi negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan dan Matriks Pemilihan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan, perbandingan kinerja, dan pemeriksaan praktis untuk memilih serta menghitung sistem LiDAR pengukur jarak, tanpa mengembangkan teori interferometri jarak presisi.</p>
  <details>
  <summary><h3>A. Matriks perbandingan dToF, iToF, dan FMCW pada lima metrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dToF, iToF, dan FMCW menurut resolusi jarak, jarak tanpa ambiguitas, ketahanan terhadap cahaya latar, pengukuran kecepatan, dan kompleksitas sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengisi matriks lima metrik untuk ketiga metode dan memilih satu metode berdasarkan batas resolusi, jarak, serta kebutuhan pengukuran kecepatan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk dToF, resolusi jarak ideal ditentukan oleh lebar pulsa dan ketelitian waktu, sedangkan iToF memiliki jarak tanpa ambiguitas yang terkait dengan frekuensi modulasi. FMCW memperoleh jarak dan kecepatan dari frekuensi beat, tetapi memerlukan sumber koheren dan pemrosesan sinyal yang lebih kompleks (Saleh &amp; Teich, 2019, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>dToF adalah pengukuran waktu tempuh langsung; iToF adalah pengukuran beda fasa modulasi; FMCW adalah pengukuran frekuensi beat dari chirp kontinu; ΔR adalah resolusi jarak dalam m; R_u adalah jarak tanpa ambiguitas dalam m; f_m adalah frekuensi modulasi dalam Hz; B adalah lebar sapuan frekuensi dalam Hz; c = 299 792 458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metrik ideal: ΔR_dToF = cτ/2, R_u,iToF = c/(2f_m), ΔR_FMCW = c/(2B), dan untuk iToF ΔR_iToF = cΔφ/(4πf_m). Langkah 1: hitung nilai batas dari parameter waktu atau frekuensi yang diketahui; langkah 2: bandingkan batas itu dengan kebutuhan sistem dan tandai keterbatasan cahaya latar, kecepatan, serta kompleksitas secara kualitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ = 10 ns, dToF memberi ΔR = 1,49896229 m; untuk f_m = 20 MHz, iToF memberi R_u = 7,49481145 m; untuk B = 1 GHz, FMCW memberi ΔR = 0,149896229 m. Jawaban: FMCW memberi resolusi ideal terbaik pada parameter tersebut, sedangkan iToF berulang ambigu setelah 7,49481145 m. Latihan: hitung ΔR_FMCW untuk B = 500 MHz (Jawaban: 0,299792458 m).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada perbandingan pengukuran jarak LiDAR dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum konsep metode pengukuran jarak yang menjadi dasar rumus pada subbab B dan mendukung pemilihan detektor pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi jarak ideal sama dengan jarak tanpa ambiguitas, padahal keduanya ditentukan oleh parameter yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Kumpulan rumus cepat: dToF, fasa, FMCW, persamaan jarak, dan SNR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan persamaan dasar untuk menghitung jarak, frekuensi beat, daya terima, dan rasio sinyal terhadap derau pada sistem LiDAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih persamaan yang sesuai dan memperoleh jarak dToF, jarak iToF, jarak FMCW, daya terima, serta SNR dari parameter terukur.</p>
  <h4>Poin bahasan</h4><p>Pada dToF, jarak diperoleh dari setengah hasil kali kecepatan cahaya dan waktu pulang-pergi; pada iToF, beda fasa modulasi menjadi ukuran jarak dalam rentang tak ambigu. Pada FMCW, frekuensi beat berbanding dengan jarak untuk chirp linear, sedangkan SNR harus menyatakan daya sinyal relatif terhadap daya derau pada bandwidth yang ditetapkan (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah jarak dalam m; Δt adalah waktu pulang-pergi dalam s; Δφ adalah beda fasa dalam rad; f_m adalah frekuensi modulasi dalam Hz; f_b adalah frekuensi beat dalam Hz; S adalah daya sinyal dalam W; N adalah daya derau dalam W; SNR adalah rasio tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_dToF = cΔt/2; R_iToF = cΔφ/(4πf_m), untuk fase tak ambigu; R_FMCW = cf_b/(2k), dengan k = B/T dalam Hz/s; SNR = S/N; persamaan LiDAR target difus pada geometri normal adalah P_r = P_tη_tη_rρA_r/(πR²). Langkah 1: masukkan besaran dalam satuan SI dan hitung jarak atau daya terima; langkah 2: hitung SNR dengan membagi daya sinyal oleh daya derau pada bandwidth pengukuran yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dToF dengan Δt = 100 ns, R = (299 792 458 m/s)(100 × 10⁻⁹ s)/2 = 14,9896229 m. Jawaban: jarak target adalah 14,9896229 m. Latihan: tentukan jarak untuk Δt = 20 ns (Jawaban: 2,99792458 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memberi persamaan pengukuran dan pendekatan daya untuk LiDAR, tetapi tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan metode yang dibandingkan pada subbab A dan menyediakan dasar hitung bagi pemeriksaan link budget pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan waktu satu arah ke rumus dToF yang memakai waktu pulang-pergi sehingga hasil jarak menjadi dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan cepat detektor PIN, APD, SPAD, dan SiPM</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan detektor berdasarkan mekanisme penguatan, keluaran, kepekaan, dan kebutuhan rangkaian pembacaan untuk penerima LiDAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencocokkan jenis detektor dengan kebutuhan penerima berupa pengukuran daya analog, penguatan internal, atau pencacahan foton.</p>
  <h4>Poin bahasan</h4><p>PIN menghasilkan arus foto tanpa penguatan avalanche internal, sedangkan APD memberi penguatan internal dengan konsekuensi derau avalanche dan tegangan bias lebih tinggi. SPAD beroperasi di atas tegangan breakdown untuk mendeteksi kejadian foton, sementara SiPM menggabungkan banyak sel SPAD dan memerlukan perhatian pada derau gelap serta crosstalk (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>PIN adalah fotodioda sambungan p-i-n; APD adalah fotodioda avalanche; SPAD adalah dioda avalanche foton tunggal; SiPM adalah susunan banyak sel SPAD; responsivitas ℛ bersatuan A/W; penguatan M tak berdimensi; efisiensi deteksi foton PDE tak berdimensi; arus foto I bersatuan A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk PIN, I = ℛP; untuk APD, I = MℛP; untuk pencacahan foton ideal, laju kejadian terdeteksi r = PDE·Φ, dengan Φ dalam foton/s. Langkah 1: tentukan apakah penerima membutuhkan keluaran arus analog atau kejadian foton; langkah 2: cocokkan pilihan detektor dengan daya optik, bandwidth, derau, dan kebutuhan bias.</p>
  <h4>Contoh &amp; latihan</h4><p>PIN dengan ℛ = 0,60 A/W menerima P = 10 nW, sehingga I = (0,60 A/W)(10 × 10⁻⁹ W) = 6,0 nA. Jawaban: arus foto ideal adalah 6,0 nA. Latihan: hitung arus PIN untuk ℛ = 0,50 A/W dan P = 20 nW (Jawaban: 10 nA).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mencakup sifat detektor yang relevan bagi penerima LiDAR dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai kebutuhan resolusi dan penerima dari subbab A serta melengkapi perhitungan daya dan SNR pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan APD, SPAD, dan SiPM sebagai detektor linear dengan keluaran sebanding terhadap daya optik pada seluruh kondisi operasi.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa perancangan link budget optik LiDAR</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan berurutan terhadap daya pancar, rugi optik, pantulan target, luas bukaan penerima, jarak, dan sensitivitas detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung daya terima untuk target difus dengan asumsi yang dinyatakan dan mengidentifikasi parameter yang perlu diverifikasi sebelum menyatakan margin link.</p>
  <h4>Poin bahasan</h4><p>Untuk target difus dan geometri normal pada daerah jauh, daya terima berkurang sebanding dengan kebalikan kuadrat jarak serta dipengaruhi reflektansi target dan luas bukaan penerima. Perhitungan praktis harus mencatat efisiensi optik, rugi jalur, bandwidth, dan ambang deteksi, bukan hanya daya pancar (Agrawal, 2021, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>P_t dan P_r adalah daya pancar dan terima dalam W; η_t dan η_r adalah efisiensi optik tak berdimensi; ρ adalah reflektansi difus tak berdimensi; A_r adalah luas bukaan penerima dalam m²; R adalah jarak dalam m; margin link adalah selisih daya terima dan sensitivitas dalam dB.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_r = P_tη_tη_rρA_r/(πR²), untuk target difus, normal terhadap berkas, serta rugi atmosfer dan penyaringan tambahan yang belum dimasukkan. Langkah 1: catat P_t, η_t, η_r, ρ, A_r, R, dan rugi tambahan secara terpisah; langkah 2: hitung P_r, ubah ke dBm bila diperlukan, lalu bandingkan dengan sensitivitas penerima untuk memperoleh margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan P_t = 1 W, η_t = 0,5, η_r = 0,5, ρ = 0,2, A_r = 1,0 × 10⁻⁴ m², dan R = 100 m, P_r = 5,0 × 10⁻⁶/(π × 10⁴) W = 1,59154943 × 10⁻¹⁰ W = −67,98 dBm. Jawaban: daya terima ideal sebelum rugi tambahan adalah 1,59154943 × 10⁻¹⁰ W. Latihan: bila R menjadi 200 m dengan parameter lain tetap, hitung P_r (Jawaban: 3,97887358 × 10⁻¹¹ W).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini membatasi analisis pada link budget daya optik LiDAR dan tidak membahas interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan persamaan daya pada subbab B dan menggunakan karakteristik detektor pada subbab C untuk menilai kelayakan penerima.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor π pada model target difus yang digunakan sehingga estimasi daya terima menjadi terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Konversi satuan praktis dBm, W, ns, dan cm</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan konversi cepat antara daya absolut dan dBm serta antara waktu pulang-pergi nanodetik dan jarak sentimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi daya dalam W ke dBm dan menghitung jarak pulang-pergi dari waktu dalam ns tanpa tertukar faktor dua.</p>
  <h4>Poin bahasan</h4><p>Konversi dBm memakai acuan 1 mW dan bersifat logaritmik, sehingga rasio daya harus dikonversi dengan logaritma basis sepuluh. Untuk LiDAR dToF, waktu terukur adalah waktu pulang-pergi, sehingga jarak satu arah diperoleh dengan faktor c/2 (Saleh &amp; Teich, 2019, Ch. 15).</p>
  <h4>Definisi &amp; notasi</h4><p>P adalah daya dalam W; P_mW adalah daya dalam mW; P_dBm adalah daya relatif terhadap 1 mW; t_ns adalah waktu dalam ns; R_cm adalah jarak dalam cm; c = 299 792 458 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_dBm = 10 log₁₀(P_mW), dengan P_mW = 1000P; P_mW = 10^(P_dBm/10); R_cm = c(t_ns × 10⁻⁹)/2 × 100 = 14,9896229t_ns. Langkah 1: untuk daya, ubah W ke mW lalu terapkan logaritma atau inversnya; langkah 2: untuk dToF, masukkan waktu pulang-pergi dalam ns ke rumus jarak sentimeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk P = 1,0 × 10⁻⁶ W = 0,001 mW, P_dBm = 10 log₁₀(0,001) = −30 dBm; untuk waktu pulang-pergi 2 ns, R_cm = 14,9896229 × 2 = 29,9792458 cm. Jawaban: dayanya −30 dBm dan jaraknya 29,9792458 cm. Latihan: konversi 10 mW ke dBm (Jawaban: 10 dBm).</p>
  <h4>Batas Cakupan</h4><p>Konversi ini hanya mencakup satuan daya dan waktu yang dipakai dalam perhitungan LiDAR, bukan interferometri jarak presisi yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup bab dengan konversi yang dipakai dalam seluruh contoh hitung pada subbab A sampai D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma natural atau memasukkan nilai W langsung ke rumus dBm tanpa terlebih dahulu mengacu pada 1 mW.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Interferometri dan Laser Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup pembahasan LiDAR berbasis waktu tempuh dengan membandingkan batas resolusinya terhadap interferometri, menghubungkan pilihan sumber laser dan integrasi FMCW dengan materi lanjutan, serta menilai kesiapan pembaca melalui simulasi dan evaluasi tanpa mengajarkan pengukuran interferometrik jarak presisi nanometer.</p>
  <details>
  <summary><h3>A. Batas ketelitian LiDAR toF dibandingkan interferometri presisi nanometer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan ketidakpastian jarak LiDAR time-of-flight langsung akibat resolusi waktu dengan sensitivitas fase interferometrik, tanpa menyamakan resolusi instrumen dengan akurasi hasil ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas ketidakpastian jarak dari resolusi waktu dan menjelaskan mengapa pengukuran fase dapat mendeteksi perubahan lintasan yang jauh lebih kecil daripada resolusi waktu toF.</p>
  <h4>Poin bahasan</h4><p>Pada toF pulsa, perubahan waktu tempuh pulang-pergi sebesar Δt menghasilkan perubahan jarak ΔR = cΔt/2, sehingga resolusi waktu 100 ps setara dengan resolusi jarak 14,9896 mm di vakum. Interferometri mengubah perubahan lintasan optik menjadi perubahan fase, tetapi ambiguitas fase, stabilitas, dan panjang gelombang menentukan interpretasi hasil ukur (Saleh &amp; Teich, 2019, Ch.  interferometri).</p>
  <h4>Definisi &amp; notasi</h4><p>toF adalah waktu tempuh pulang-pergi pulsa, dalam s; c = 299 792 458 m/s adalah laju cahaya di vakum; Δt adalah resolusi atau ketidakpastian waktu, dalam s; ΔR adalah perubahan atau batas resolusi jarak, dalam m; fase optik dinyatakan dalam rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔR = cΔt/2. Langkah 1: nyatakan Δt dalam sekon dan tetapkan apakah nilainya resolusi atau ketidakpastian waktu; Langkah 2: kalikan dengan c lalu bagi dua untuk memperoleh skala jarak pulang-pergi dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: LiDAR toF memiliki resolusi waktu 100 ps = 1,00 × 10⁻¹⁰ s, sehingga ΔR = (299 792 458 m/s)(1,00 × 10⁻¹⁰ s)/2 = 0,0149896229 m = 14,9896 mm. Jawaban: skala resolusi jaraknya sekitar 15,0 mm. Latihan: hitung ΔR untuk Δt = 20 ps. (Jawaban: 2,9979 mm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan, kalibrasi, atau prosedur interferometri jarak presisi nanometer yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengawali Bab 18 dan menjadi landasan bagi Subbab B yang membahas keterkaitan sumber laser dengan Buku 26 dan Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah memakai ΔR = cΔt tanpa faktor dua untuk pengukuran toF pulang-pergi.</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan sumber laser dengan Buku 26 dan Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan parameter sumber laser LiDAR, terutama panjang gelombang, daya, lebar garis, dan stabilitas frekuensi, ke topik laser dan optika kuantum pada Buku 26 dan Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton dari panjang gelombang laser dan mengidentifikasi tiga parameter sumber yang perlu diperiksa saat menghubungkan rancangan LiDAR dengan materi Buku 26-27.</p>
  <h4>Poin bahasan</h4><p>Energi foton berbanding terbalik dengan panjang gelombang melalui E = hc/λ, sedangkan lebar garis spektral dan stabilitas frekuensi memengaruhi koherensi sumber yang relevan bagi metode berbasis fase atau frekuensi. Parameter sumber harus dinilai sesuai arsitektur LiDAR, bukan dianggap sebagai pengganti analisis keselamatan optik dan anggaran daya (Svelto, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi satu foton, dalam J; h = 6,62607015 × 10⁻³⁴ J·s adalah konstanta Planck; c = 299 792 458 m/s; λ adalah panjang gelombang, dalam m; Δν adalah lebar garis frekuensi, dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = hc/λ. Langkah 1: ubah λ ke meter dan kalikan h dengan c; Langkah 2: bagi hasil kali tersebut dengan λ untuk memperoleh E dalam joule per foton.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: laser berpanjang gelombang 1 550 nm memiliki energi foton E = (6,62607015 × 10⁻³⁴ J·s)(299 792 458 m/s)/(1,550 × 10⁻⁶ m) = 1,2816 × 10⁻¹⁹ J. Jawaban: energi tiap foton sekitar 1,282 × 10⁻¹⁹ J. Latihan: hitung energi foton untuk λ = 1 064 nm. (Jawaban: sekitar 1,868 × 10⁻¹⁹ J.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menjelaskan parameter sumber yang relevan bagi LiDAR dan tidak mengembangkan teori laser kuantum atau rancangan laser yang menjadi materi Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab A dan menyiapkan pembaca untuk Subbab C tentang LiDAR FMCW terintegrasi chip silikon.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menyimpulkan bahwa panjang gelombang saja menentukan koherensi tanpa mempertimbangkan lebar garis spektral dan stabilitas frekuensi.</p>
  </details>
  <details>
  <summary><h3>C. Arah perkembangan LiDAR 4D FMCW terintegrasi chip silikon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana LiDAR FMCW memperoleh jarak, sudut, dan kecepatan radial serta bagaimana integrasi fotonik silikon berpotensi menyatukan komponen pemancar, penerima, dan pembaca sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi ketukan akibat jarak untuk chirp linear dan membedakan empat keluaran ukur LiDAR 4D: jarak, azimut, elevasi, dan kecepatan radial.</p>
  <h4>Poin bahasan</h4><p>Untuk chirp linear dengan kemiringan frekuensi S, frekuensi ketukan jarak ideal memenuhi f_b = 2SR/c, dengan asumsi kontribusi Doppler dipisahkan atau diabaikan. Sistem 4D menggabungkan jarak, dua koordinat sudut, dan kecepatan radial; integrasi chip silikon dapat mengurangi ukuran sistem, tetapi tidak menghapus kebutuhan kalibrasi termal dan optik (Agrawal, 2021, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>FMCW adalah LiDAR gelombang kontinu termodulasi frekuensi; S adalah kemiringan chirp, dalam Hz/s; R adalah jarak, dalam m; f_b adalah frekuensi ketukan, dalam Hz; c adalah laju cahaya di vakum; kecepatan radial dinyatakan dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_b = 2SR/c dan R = cf_b/(2S). Langkah 1: ukur f_b dari sinyal ketukan dan tetapkan S dalam Hz/s; Langkah 2: substitusikan c, f_b, dan S ke persamaan jarak untuk memperoleh R dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: S = 1,00 × 10¹² Hz/s dan R = 15,0 m menghasilkan f_b = 2(1,00 × 10¹² Hz/s)(15,0 m)/(299 792 458 m/s) = 100 069,2 Hz. Jawaban: frekuensi ketukan jarak sekitar 100,1 kHz, dengan asumsi kontribusi Doppler telah dipisahkan. Latihan: untuk S yang sama dan f_b = 200,0 kHz, hitung jaraknya. (Jawaban: sekitar 29,979 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada prinsip FMCW dan integrasi sistem LiDAR, bukan rancangan fabrikasi chip, pemrosesan sinyal tingkat lanjut, atau pengukuran interferometrik jarak presisi nanometer yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab B dan mengantar ke Subbab D yang menerapkan parameter sistem dalam simulasi link budget mandiri.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menafsirkan seluruh frekuensi ketukan FMCW sebagai kontribusi jarak ketika pergeseran Doppler belum dipisahkan.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi proyek simulasi link budget mandiri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan proyek simulasi untuk menghitung daya pantul yang diterima dari target difus dengan asumsi eksplisit tentang reflektivitas, aperture penerima, efisiensi optik, dan transmisi atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun lembar hitung yang menghasilkan daya terima dalam watt dari parameter pemancar dan target serta memeriksa pengaruh perubahan jarak terhadap hasil.</p>
  <h4>Poin bahasan</h4><p>Untuk target Lambertian yang tegak lurus terhadap berkas, model sederhana daya terima adalah P_r = P_t ρ A_r η T²/(πR²), dengan T sebagai transmisi atmosfer satu arah. Model ini mengasumsikan target dan berkas seragam serta tidak mencakup rugi geometri, speckle, derau penerima, atau ambang deteksi (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>P_r adalah daya optik terima, dalam W; P_t adalah daya pancar, dalam W; ρ adalah reflektivitas target tanpa satuan; A_r adalah luas aperture penerima, dalam m²; η adalah efisiensi optik tanpa satuan; T adalah transmisi atmosfer satu arah tanpa satuan; R adalah jarak, dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_r = P_tρA_rηT²/(πR²), dengan A_r = πD²/4 untuk aperture bundar berdiameter D. Langkah 1: hitung A_r dan masukkan semua parameter dalam satuan SI; Langkah 2: hitung pembilang dan bagi dengan πR² untuk memperoleh P_r dalam watt.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: P_t = 0,0100 W, ρ = 0,20, D = 0,0500 m, η = 0,50, T = 0,90, dan R = 100 m. Luas aperture A_r = π(0,0500 m)²/4 = 0,0019634954 m², sehingga P_r = (0,0100)(0,20)(0,0019634954)(0,50)(0,90²)/(π(100)²) = 5,0625 × 10⁻¹¹ W. Jawaban: daya terima model adalah 50,625 pW. Latihan: jika jarak menjadi 200 m dan parameter lain tetap, hitung P_r. (Jawaban: 1,265625 × 10⁻¹¹ W.)</p>
  <h4>Batas Cakupan</h4><p>Proyek hanya mencakup link budget optik ideal untuk target difus dan tidak membahas desain interferometer, pengukuran nanometer, atau model derau penerima secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti Subbab C dan menyediakan latihan kuantitatif sebagai persiapan untuk evaluasi penguasaan pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah memakai T, bukan T², ketika T didefinisikan sebagai transmisi atmosfer satu arah untuk lintasan pergi-pulang.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 25</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan penguasaan konsep, persamaan, satuan, dan penerapan LiDAR yang telah dipelajari sepanjang 18 bab Buku 25 melalui kisi-kisi dan penilaian yang dapat diperiksa ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan evaluasi 18 butir, menghitung persentase skor dengan rumus yang dinyatakan, dan menunjukkan butir yang perlu dipelajari ulang berdasarkan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Kisi-kisi evaluasi perlu mencakup prinsip toF, sumber dan detektor, geometri, anggaran daya, serta pemrosesan dasar agar capaian tidak bergantung pada satu jenis soal. Nilai persentase dihitung sebagai jumlah jawaban benar dibagi jumlah butir lalu dikalikan 100%, dan pelaporan harus menyebut jumlah butir benar agar hasilnya dapat diverifikasi (Saleh &amp; Teich, 2019, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah seluruh butir evaluasi, dalam butir; n adalah jumlah jawaban benar, dalam butir; S adalah skor persentase, dalam %; satu butir bernilai benar atau salah menurut kunci jawaban yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = 100n/N %. Langkah 1: hitung n dari kunci jawaban dan pastikan N = 18; Langkah 2: hitung 100n/18 untuk memperoleh skor persentase dan catat butir yang salah untuk remediasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: peserta menjawab benar 15 dari 18 butir, sehingga S = 100(15)/18 = 83,333333…%. Jawaban: skor tepatnya 83⅓%, atau 83,33% jika dibulatkan ke dua angka desimal. Latihan: hitung skor untuk 16 jawaban benar dari 18 butir. (Jawaban: 88,888888…%, atau 88,89% jika dibulatkan ke dua angka desimal.)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini menilai capaian Buku 25 dan tidak menguji kemampuan merancang interferometri jarak presisi nanometer yang menjadi cakupan rumpun Laser dan Optika Kuantum Buku 26-27.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengakhiri Bab 18 setelah Subbab D dan menutup rangkaian 18 bab Buku 25.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah membagi jumlah jawaban benar dengan 20, bukan 18, sehingga persentase skor menjadi keliru.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Saleh, B. E. A., &amp; Teich, M. C. (2019). Fundamentals of Photonics (3rd ed., 2-vol. set). John Wiley &amp; Sons. ISBN 978-1-119-50687-4.</li>
<li>Svelto, O. (2010). Principles of Lasers (5th ed.). Springer. ISBN 978-1-4419-1301-2.</li>
<li>Agrawal, G. P. (2021). Fiber-Optic Communication Systems (5th ed.). John Wiley &amp; Sons. ISBN 978-1-119-73736-0.</li>
<li>Silfvast, W. T. (2004). Laser Fundamentals (2nd ed.). Cambridge University Press. ISBN 978-0-521-54105-3.</li>
</ul>