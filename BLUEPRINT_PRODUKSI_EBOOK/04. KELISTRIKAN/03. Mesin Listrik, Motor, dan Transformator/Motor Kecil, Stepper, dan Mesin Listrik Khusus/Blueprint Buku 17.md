<h1>Motor Servo: Closed-Loop Control</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Servo motor (DC/AC); encoder feedback; PID control; position/speed/torque mode; aplikasi robot dan automation; tuning. TIDAK membahas servo drive setup (dibahas di bidang 02 TEKNIK MESIN, rumpun Sensor dan Aktuator), motor DC kecil mainan/pompa/kipas (Buku 15), motor stepper bipolar/unipolar (Buku 16), motor AC universal (Buku 18), komutasi ESC motor BLDC (Buku 19), motor linear maglev (Buku 20), maupun konversi synchro/resolver (Buku 21).</p>

<p><strong>Identitas Buku:</strong> Bidang 04. KELISTRIKAN &bull; Cabang 03. Mesin Listrik, Motor, dan Transformator &bull; Rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus &bull; Buku 17.</p>

<p><strong>Ringkasan Arsitektur:</strong> Cetak biru standar produksi yang mencakup arsitektur kendali kalang tertutup servo DC dan AC PMSM, pemodelan elektromekanis domain waktu dan Laplace, sensor encoder inkremental/absolut beserta pemrosesan sinyal kecepatan (M, T, M/T, pengamat), struktur kaskade arus–kecepatan–posisi, komutasi FOC/SVPWM, PID digital, anti-windup, umpan maju, mode operasi CiA 402 (PP/PV/PT/CSP/CSV/CST/Homing), analisis kestabilan Bode, penalaan sistematis, kepatuhan mekanis dan filter notch, generasi profil gerak, keselamatan fungsional IEC 61800-5-2:2016/AMD1:2026 serta regenerasi energi, rating termal IEC 60034-1:2022 S1–S10, aplikasi robotika dan otomasi, hingga diagnostik bangku.</p>

<ul>
<li>Bab 1: Peta Sistem Motor Servo dan Arsitektur Umpan Balik Tertutup (5 subbab)</li>
<li>Bab 2: Motor Servo DC Bersikat vs Motor Servo AC Sinkron Magnet Permanen (5 subbab)</li>
<li>Bab 3: Model Dinamis Elektromekanis Motor Servo di Domain Waktu dan Laplace (6 subbab)</li>
<li>Bab 4: Sensor Encoder Inkremental dan Absolut untuk Umpan Balik Servo (5 subbab)</li>
<li>Bab 5: Pemrosesan Sinyal Encoder, Resolusi, dan Estimasi Kecepatan (5 subbab)</li>
<li>Bab 6: Arsitektur Pengendali Kaskade: Kalang Arus, Kecepatan, dan Posisi (5 subbab)</li>
<li>Bab 7: Pengendali Kalang Arus/Torsi dan Komutasi Berorientasi Medan (FOC) (6 subbab)</li>
<li>Bab 8: Pengendali PID Digital, Waktu Cuplik, dan Keterlambatan Sistem (5 subbab)</li>
<li>Bab 9: Anti-Windup, Filter Turunan, dan Modifikasi Struktur PID Praktis (5 subbab)</li>
<li>Bab 10: Umpan Maju (Feed-Forward) untuk Kecepatan, Percepatan, dan Gravitasi (5 subbab)</li>
<li>Bab 11: Mode Operasi Servo: Posisi, Kecepatan, Torsi, dan Profil CiA 402 (5 subbab)</li>
<li>Bab 12: Respons Transien, Kestabilan Kalang Tertutup, dan Analisis Frekuensi (6 subbab)</li>
<li>Bab 13: Penalaan (Tuning) Kalang Arus, Kecepatan, dan Posisi (5 subbab)</li>
<li>Bab 14: Rasio Inersia, Kepatuhan Mekanis, dan Peredaman Resonansi (5 subbab)</li>
<li>Bab 15: Generasi Profil Gerak: Trapesium, S-Curve, dan Batas Dinamis (5 subbab)</li>
<li>Bab 16: Keselamatan Fungsional dan Manajemen Energi Regeneratif Servo (5 subbab)</li>
<li>Bab 17: Perhitungan Rating, Siklus Tugas S1–S10, dan Termodinamika Servo (5 subbab)</li>
<li>Bab 18: Aplikasi Servo pada Robotika Artikulasi dan Otomasi Presisi (5 subbab)</li>
<li>Bab 19: Diagnostik Gangguan, Pengukuran Bangku, dan Evaluasi Kinerja Servo (5 subbab)</li>
</ul>

<h2>Daftar Sumber Primer Terverifikasi</h2>
<ul>
<li><strong>[S1]</strong> IEC 61800-2:2021 (Edition 3.0) — <em>Adjustable speed electrical power drive systems — Part 2: General requirements — Rating specifications for adjustable speed AC power drive systems</em> (termasuk rujukan lintas ke IEC 61800-7 untuk profil antarmuka CiA 402). ISBN 9782832294505. <a href="https://webstore.iec.ch/en/publication/62105">https://webstore.iec.ch/en/publication/62105</a></li>
<li><strong>[S2]</strong> IEC 61800-5-2:2016/AMD1:2026 — <em>Adjustable speed electrical power drive systems — Part 5-2: Safety requirements — Functional</em> (sub-fungsi STO, SBC, SS1-t/SS1-r, SLS, SOS, SLP, anggaran PFH komunikasi Klausul 6.4, dan <em>fault exclusion</em> encoder Annex D). Ringkasan teknis klausul: <a href="https://servorotary.com/blog/iec-61800-5-2-amd1-2026-servo-rotary-drive-safety-pfh-encoder-brakes">https://servorotary.com/blog/iec-61800-5-2-amd1-2026-servo-rotary-drive-safety-pfh-encoder-brakes</a></li>
<li><strong>[S3]</strong> IEC 60034-1:2022 (Edition 14.0) — <em>Rotating electrical machines — Part 1: Rating and performance</em> (siklus tugas S1–S10, batas kenaikan suhu kelas isolasi, dan kinerja termal mesin listrik berputar; pembaruan katalog terbaru IEC 60034-1:2026 RLV juga tercantum pada halaman IEC). <a href="https://webstore.iec.ch/en/publication/65446">https://webstore.iec.ch/en/publication/65446</a></li>
<li><strong>[S4]</strong> George H. Ellis (2012) — <em>Control System Design Guide: Using Your Computer to Understand and Diagnose Feedback Controllers</em>, 4th Edition. Amsterdam/Boston: Elsevier/Butterworth-Heinemann. ISBN 978-0-12-385920-4. <a href="https://shop.elsevier.com/books/control-system-design-guide/ellis/978-0-12-385920-4">https://shop.elsevier.com/books/control-system-design-guide/ellis/978-0-12-385920-4</a></li>
<li><strong>[S5]</strong> Austin Hughes &amp; Bill Drury (2019) — <em>Electric Motors and Drives: Fundamentals, Types and Applications</em>, 5th Edition. Oxford: Newnes/Elsevier. ISBN 978-0-08-102615-1. <a href="https://shop.elsevier.com/books/electric-motors-and-drives/hughes/978-0-08-102615-1">https://shop.elsevier.com/books/electric-motors-and-drives/hughes/978-0-08-102615-1</a></li>
<li><strong>[S6]</strong> Katsuhiko Ogata (2010) — <em>Modern Control Engineering</em>, 5th Edition. Upper Saddle River, NJ: Prentice Hall/Pearson. ISBN 978-0-13-615673-4. <a href="https://repository.unikom.ac.id/50540/1/Modern%20Control%20Engineering-Katsuhiko%20Ogata%20(Prentice%20Hall%202010)(904s).pdf">https://repository.unikom.ac.id/50540/1/Modern%20Control%20Engineering-Katsuhiko%20Ogata%20(Prentice%20Hall%202010)(904s).pdf</a></li>
</ul>

<details>
<summary><h2>Bab 1: Peta Sistem Motor Servo dan Arsitektur Umpan Balik Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan posisi motor servo dalam ekosistem otomasi dan kelistrikan, membedakan kendali kalang terbuka terhadap kalang tertutup, serta memetakan batas terhadap motor DC kecil, stepper, BLDC, dan synchro/resolver.</p>

  <details>
  <summary><h3>A. Definisi Operasional Motor Servo dan Tiga Komponen Inti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kriteria sistem servo berbasis umpan balik dan memetakan peran motor, sensor, serta pengendali.</p>
  <h4>Poin bahasan</h4>
  <p>Motor servo sebagai aktuator terkendali yang selalu bekerja bersama sensor umpan balik dan penguat daya; pembedaan terhadap motor penggerak konvensional tanpa sensor; aliran sinyal perintah, galat, torsi, dan umpan balik.</p>
  <h4>Definisi & notasi</h4>
  <p><em>r(t)</em> sinyal referensi (posisi rad atau kecepatan rad/s); <em>y(t)</em> keluaran terukur; galat <em>e(t) = r(t) − y(t)</em>; penggerak daya (<em>power drive system</em>, PDS) menurut IEC 61800-2 [S1].</p>
  <h4>Rumus & prosedur</h4>
  <p>Hitung galat posisi relatif: jika <em>r = 90,0°</em> dan <em>y = 89,64°</em>, maka <em>e = 0,36°</em> (0,4% terhadap referensi). Petakan rantai blok referensi → komparator → pengendali → konverter daya → motor → beban → sensor.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika <em>r = 1.800 pulse</em> dan encoder melaporkan <em>y = 1.791 pulse</em> pada resolusi 2.000 pulse/putaran, hitung <em>e</em> dalam derajat (1,62°). Latihan: bandingkan topologi tertutup dengan motor induksi V/f terbuka pada beban kejut 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi menu parameter drive pabrikan tertentu (dibahas di Bidang 02 Teknik Mesin, rumpun Sensor dan Aktuator) maupun motor DC mainan (Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi untuk seluruh bab pemodelan (Bab 3), umpan balik (Bab 4–5), dan kendali kaskade (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua motor bertenaga magnet permanen otomatis disebut servo meski dioperasikan tanpa umpan balik posisi atau kecepatan.</p>
  </details>

  <details>
  <summary><h3>B. Kendali Kalang Terbuka vs Kalang Tertutup pada Perubahan Beban</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai sensitivitas gangguan beban serta alasan teknis mengapa stepper terbuka kehilangan langkah sedangkan servo mempertahankan posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi sensitivitas terhadap gangguan torsi <em>T_L</em>; kompensasi galat dinamis melalui penguatan kalang terbuka; trade-off biaya sensor, kompleksitas algoritma, dan risiko osilasi akibat keterlambatan fasa.</p>
  <h4>Definisi & notasi</h4>
  <p>Sensitivitas <em>S(s) = 1 / [1 + G(s)H(s)]</em>; rasio penolakan gangguan <em>Y(s)/T_L(s)</em> pada kalang tertutup lebih kecil sebesar faktor <em>1 + G(s)H(s)</em> dibanding terbuka [S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan penguatan kalang statis <em>K_ol = 49</em>, gangguan torsi yang semula menyebabkan deviasi 10° di kalang terbuka turun menjadi <em>10° / (1 + 49) = 0,2°</em> pada kalang tertutup. Verifikasi bahwa syarat <em>|1 + G(jω)H(jω)| &gt; 1</em> berlaku pada pita frekuensi gangguan.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika penguatan kalang kecepatan adalah <em>K_ol = 19</em> dan simpangan terbuka 80 rpm, hitung simpangan tertutup (4 rpm). Latihan: analisis pita frekuensi ketika sensitivitas justru melampaui 1 (efek <em>waterbed</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan motor stepper bipolar/unipolar (Buku 16); perbandingan hanya pada prinsip umpan balik tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan Bab 8 (PID digital) dan Bab 12 (analisis margin kestabilan Nyquist/Bode).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penutupan kalang selalu menurunkan galat di semua frekuensi tanpa memperhitungkan penguatan puncak resonansi.</p>
  </details>

  <details>
  <summary><h3>C. Taksonomi Servo DC Bersikat, Servo AC Sinkron, dan Servo Induksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan keluarga motor servo berdasarkan jenis eksitasi, metode komutasi, serta rentang daya industri.</p>
  <h4>Poin bahasan</h4>
  <p>Servo DC magnet permanen bersikat (PMDC servo) untuk aplikasi tegangan rendah dan warisan; servo AC magnet permanen sinkron (PMSM) berinersia rendah; servo induksi asinkron berdaya besar dengan kendali vektor.</p>
  <h4>Definisi & notasi</h4>
  <p>Rapat torsi <em>τ = T / V</em> (N·m/m³); konstanta torsi <em>K_t</em> (N·m/A); batas komutasi mekanis sikat vs komutasi elektronik inverter tiga fasa menurut kategori PDS IEC 61800-2:2021 [S1][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Bandingkan tiga kandidat 1,5 kW pada 3.000 rpm (<em>T = P / ω = 1.500 / 314,16 = 4,77 N·m</em>). Susun tabel matriks berdasar perawatan sikat, disipasi rotor, dan kebutuhan arus puncak sesaat 300%.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung torsi nominal motor servo 750 W pada 3.000 rpm (<em>T = 750 / 314,16 = 2,39 N·m</em>). Latihan: pilih keluarga servo untuk ruang bersih semikonduktor bebas debu karbon sikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Komutasi ESC BLDC trapesium dan aplikasi drone/EV tidak diulas (Buku 19); fokus pada motor servo industri dan robotika.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar perbandingan konstruksi mendetail di Bab 2 serta pengendali FOC pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan servo AC dengan motor induksi standar 50 Hz tanpa melihat perbedaan kurva inersia, magnet rotor, dan rating puncak.</p>
  </details>

  <details>
  <summary><h3>D. Spesifikasi Kinerja Utama: Akurasi, Resolusi, Pengulangan, dan Bandwidth</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan empat metrik kinerja servo yang sering tertukar saat membaca lembar data teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan akurasi absolut terhadap kemampuan pengulangan (<em>repeatability</em>); pengaruh resolusi encoder terhadap kuantisasi; arti <em>bandwidth</em> −3 dB pada kalang posisi dan kecepatan terhadap waktu penetapan.</p>
  <h4>Definisi & notasi</h4>
  <p>Resolusi sudut <em>Δθ = 360° / N_cpr</em>; bandwidth <em>f_bw</em> (Hz) dengan hubungan perkiraan waktu naik <em>t_r ≈ 0,35 / f_bw</em> untuk respons orde satu teredam baik [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Encoder 20-bit menghasilkan <em>N_cpr = 2^20 = 1.048.576</em> hitungan/putaran sehingga <em>Δθ = 360° / 1.048.576 = 0,000343°</em>. Jika <em>f_bw = 100 Hz</em>, perkirakan waktu naik langkah kecil <em>t_r ≈ 3,5 ms</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung resolusi linier sekrup bola berulir 5 mm/putaran dengan encoder 16-bit (<em>5 / 65.536 = 0,0763 μm</em>). Latihan: jelaskan mengapa sistem dapat berulang ±2 μm namun hanya akurat ±25 μm akibat galat <em>lead</em> ulir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kalibrasi laser interferometer CNC di tingkat mesin perkakas lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali pada Bab 5 (kuantisasi sinyal encoder) dan Bab 12 (evaluasi bandwidth kalang tertutup).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan resolusi encoder mentah sebagai klaim akurasi absolut sumbu mekanis.</p>
  </details>

  <details>
  <summary><h3>E. Peta Keterkaitan Standar IEC 61800, IEC 60034-1, dan Batas Cakupan Buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan acuan standar internasional bagi rating motor, sistem drive, keselamatan fungsional, dan batas lintas buku.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian tanggung jawab antara IEC 60034-1 (rating dan kinerja mesin listrik berputar), IEC 61800-2 (rating PDS AC), IEC 61800-5-2 (keselamatan fungsional), serta IEC 61800-7 (profil antarmuka CiA 402).</p>
  <h4>Definisi & notasi</h4>
  <p>Notasi PDS (<em>Power Drive System</em>) = BDM/CDM + motor; siklus tugas S1–S10 menurut IEC 60034-1:2022 [S3]; kategori henti darurat dan sub-fungsi aman STO/SS1/SLS [S1][S2].</p>
  <h4>Rumus & prosedur</h4>
  <p>Petakan empat pertanyaan rekayasa (kenaikan suhu isolasi Kelas F, ketahanan tegangan puncak PWM, PFH rantai STO, dan mode kontrol CSP) masing-masing ke klausul standar IEC yang berwenang.</p>
  <h4>Contoh & latihan</h4>
  <p>Latihan identifikasi: dari empat spesifikasi lembaran data (<em>S1 400 V</em>, <em>STO SIL 3</em>, <em>Objek 0x6060</em>, <em>ΔT 105 K</em>), tetapkan nomor standar IEC rujukan masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi instalasi panel listrik gedung PUIL/NEC (Cabang 02) maupun konversi synchro/resolver (Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan standar untuk Bab 11 (CiA 402), Bab 16 (keselamatan fungsional), dan Bab 17 (rating termal S1–S10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas kenaikan suhu IEC 60034-1 dengan batas arus lebih konverter daya IEC 61800-2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Motor Servo DC Bersikat vs Motor Servo AC Sinkron Magnet Permanen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi fisik, sumber fluks, karakteristik torsi–kecepatan, serta alasan transisi industri dari servo DC bersikat menuju servo AC PMSM.</p>

  <details>
  <summary><h3>A. Anatomi Motor Servo DC Bersikat Berinersia Rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan desain rotor berinersia rendah (<em>hollow-cup</em> dan <em>moving-coil</em>) pada servo DC serta konsekuensi mekanisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan rotor silinder baja konvensional terhadap jangkar tanpa inti besi (<em>ironless coreless</em>); peran magnet permanen ferit/rare-earth; sistem sikat grafit–perak dan segmen komutator tembaga.</p>
  <h4>Definisi & notasi</h4>
  <p>Rasio torsi terhadap inersia <em>α_max = T_peak / J_m</em> (rad/s²); konstanta tegangan balik <em>K_e</em> (V·s/rad) sama secara numerik dengan <em>K_t</em> (N·m/A) dalam satuan SI murni [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Servo DC <em>coreless</em> dengan <em>T_peak = 0,45 N·m</em> dan <em>J_m = 4,5 × 10⁻⁶ kg·m²</em> mencapai percepatan tanpa beban <em>α_max = 100.000 rad/s²</em>. Bandingkan dengan rotor berslot baja yang <em>J_m</em>-nya 8 kali lebih besar.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika <em>K_t = 0,085 N·m/A</em> dan kecepatan sudut <em>ω = 200 rad/s</em>, hitung ggl balik ideal <em>E_b = 17,0 V</em>. Latihan: taksir penurunan umur sikat saat lonjakan arus 3× nominal berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi PMDC mainan/pompa berbiaya rendah (Buku 15); fokus pada servo DC presisi.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 3 untuk penurunan persamaan diferensial jangkar listrik dan mekanis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan <em>K_t</em> dan <em>K_e</em> dengan faktor pengali acak tanpa memeriksa satuan rpm vs rad/s.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Stator dan Rotor Motor Servo AC PMSM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rotor magnet permukaan (SPM) dan magnet tanam (IPM) beserta distribusi ggl balik sinusoidalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Lilitan stator tiga fasa terdistribusi untuk ggl balik sinusoidal (<em>back-EMF</em>); topologi magnet permukaan (SPM) dengan <em>L_d = L_q</em> vs magnet tanam (IPM) dengan salensi <em>L_q &gt; L_d</em>; perlindungan lilitan dan sensor suhu NTC/PTC.</p>
  <h4>Definisi & notasi</h4>
  <p>Fluks magnet permanen <em>ψ_f</em> (Wb); jumlah pasang kutub <em>p</em>; relasi kecepatan elektrik <em>ω_e = p · ω_m</em>; rasio salensi <em>ξ = L_q / L_d</em> [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Motor 8 kutub (<em>p = 4</em>) berputar pada <em>3.000 rpm</em> (<em>ω_m = 314,16 rad/s</em>) menghasilkan frekuensi listrik stator <em>f_e = (4 × 3.000) / 60 = 200 Hz</em>. Hitung tegangan puncak fasa jika <em>ψ_f = 0,08 Wb</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi listrik stator motor 10 kutub (<em>p = 5</em>) pada 1.500 rpm (125 Hz). Latihan: bandingkan risiko demagnetisasi pada rotor SPM tanpa selubung baja saat arus sumbu <em>d</em> negatif tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komutasi trapesium enam langkah ESC pada motor BLDC (Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan sumbu <em>d-q</em> dan kontrol FOC di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh motor AC sinkron servo memiliki induktansi sama rata tanpa memeriksa apakah rotornya bertipe SPM atau IPM.</p>
  </details>

  <details>
  <summary><h3>C. Kurva Torsi–Kecepatan Berkelanjutan (S1) dan Puncak Sesaat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca amplop kerja dua zona (torsi konstan dan daya konstan/batas tegangan bus DC) dari grafik kinerja motor servo.</p>
  <h4>Poin bahasan</h4>
  <p>Zona kerja kontinu S1 dibatasi pemanasan rugi tembaga dan besi; zona puncak sesaat (S2/intermiten) dibatasi arus maksimum inverter dan demagnetisasi magnet; efek penurunan tegangan bus terhadap kecepatan sudut sudut siku (<em>corner speed</em>).</p>
  <h4>Definisi & notasi</h4>
  <p>Tegangan jepit ideal pada SPM <em>V_s = √[(R_s I_q)² + (ω_e L_s I_q + ω_e ψ_f)²] ≤ V_dc / √3</em> (SVPWM linier); daya mekanis <em>P = T · ω_m</em> [S1][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada motor 400 V AC (<em>V_dc ≈ 565 V</em>), tegangan fasa puncak SVPWM sekitar 326 V. Torsi kontinu 6 N·m dapat dijaga hingga 3.000 rpm (1.885 W) sebelum kurva melandai ke arah batas kecepatan 4.500 rpm akibat ggl balik.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika torsi puncak 18 N·m hanya diizinkan selama 1 detik dari rating kontinu 6 N·m, hitung rasio beban lebih termal sesaat <em>(18/6)² = 9</em> kali rugi tembaga nominal. Latihan: sketsa pergeseran kurva saat tegangan jala turun 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pelemahan fluks lanjutan traksi kendaraan listrik di luar konteks batas servo industri.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk pemilihan ukuran motor dan perhitungan siklus tugas pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih motor servo hanya dari angka torsi puncak tanpa memeriksa kecukupan torsi RMS kontinu S1.</p>
  </details>

  <details>
  <summary><h3>D. Rugi Daya, Efek Termal, dan Pergeseran Konstanta Magnet</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan resistansi lilitan dan penurunan fluks magnet permanen akibat kenaikan suhu operasi.</p>
  <h4>Poin bahasan</h4>
  <p>Rugi tembaga stator <em>I²R</em>, rugi besi histeresis/arus eddy, dan rugi gesekan bantalan; koefisien suhu tembaga positif vs koefisien suhu negatif magnet NdFeB (<em>Br</em> turun saat panas); implikasi pada penguatan kalang arus.</p>
  <h4>Definisi & notasi</h4>
  <p><em>R(T) = R_20 [1 + 0,00393 (T − 20)]</em>; <em>B_r(T) = B_r20 [1 + α_Br (T − 20)]</em> dengan <em>α_Br ≈ −0,0011 /K</em> untuk NdFeB standar [S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Saat suhu belitan naik dari 20°C ke 120°C (<em>ΔT = 100 K</em>), resistansi tembaga naik 39,3% (dari 1,00 Ω menjadi 1,393 Ω). Pada saat sama, fluks NdFeB menyusut sekitar 11%, sehingga arus yang dibutuhkan untuk torsi sama meningkat 12,4%.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung rugi tembaga 3-fasa pada <em>I_rms = 5 A</em> di suhu 20°C (<em>R_phase = 0,8 Ω</em> → 60 W) dibanding di suhu 110°C (<em>R = 1,083 Ω</em> → 81,2 W). Latihan: jelaskan efek penurunan <em>K_t</em> pada ketelitian kontrol torsi terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi CFD pendinginan jaket air motor traksi megawatt.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat fisik material ke pemodelan perubahan parameter di Bab 3 dan termal S1–S10 di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung arus servo pada kondisi panas memakai resistansi 20°C dari katalog tanpa koreksi kenaikan suhu.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Pemilihan Servo DC vs Servo AC PMSM dalam Rekayasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keputusan pemilihan teknologi motor servo berdasarkan tegangan pasokan, perawatan, dinamika, dan lingkungan.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi keunggulan kesederhanaan kontrol DC tegangan 24–48 V pada AGV/robot baterai portabel vs keunggulan densitas daya, bebas sikat, dan pembuangan panas stator di PMSM 200–480 V AC; pertimbangan biaya total kepemilikan.</p>
  <h4>Definisi & notasi</h4>
  <p>Faktor perbandingan: <em>P_rated</em>, tegangan bus <em>V_dc</em>, kelas proteksi IP (IEC 60034-5), rasio inersia beban/motor, dan keandalan interval perawatan (MTBF) [S3][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Susun matriks bobot sederhana untuk dua kasus: (a) aktuator medis portabel 24 V DC 60 W (servo DC <em>coreless</em> atau PMSM mini); (b) sumbu mesin kemasan 2 kW 24/7 (servo AC PMSM 400 V lebih unggul karena tanpa penggantian sikat).</p>
  <h4>Contoh & latihan</h4>
  <p>Latihan evaluasi: buat skor 1–5 untuk tiga kriteria (perawatan, keamanan tegangan ekstra rendah, dan percepatan sudut) bagi aplikasi lengan robot kolaboratif meja 48 V DC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan merek/katalog vendor spesifik atau negosiasi harga komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan arsitektur sebelum masuk ke pemodelan matematis di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih servo DC bersikat untuk lingkungan berdebu mudah menyala atau operasi 24 jam nonstop di pabrik berdebu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Model Dinamis Elektromekanis Motor Servo di Domain Waktu dan Laplace</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan diferensial listrik dan mekanis motor servo, merangkainya ke fungsi alih domain Laplace, serta memeriksa sifat stabilitas terbuka dan validitas linierisasi.</p>

  <details>
  <summary><h3>A. Persamaan Tegangan Rangkaian Jangkar dan Torsi Elektromagnetik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun hukum tegangan Kirchhoff untuk rangkaian jangkar/ekuivalen servo serta kopel elektromagnetiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemodelan tegangan terminal sebagai jumlah jatuh resistif, tegangan induktansi, dan ggl balik; hubungan linier arus ke torsi elektromagnetik dengan asumsi fluks magnet tetap konstan; arah tanda arus saat mode motor vs regenerasi.</p>
  <h4>Definisi & notasi</h4>
  <p><em>v(t) = R i(t) + L di/dt + K_e ω(t)</em>; <em>T_e(t) = K_t i(t)</em>; konstanta waktu listrik <em>τ_e = L / R</em> (s) [S5][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>R = 2,0 Ω</em>, <em>L = 4,0 mH</em>, <em>K_e = 0,5 V·s/rad</em>, maka <em>τ_e = 2,0 ms</em>. Saat <em>v = 48 V</em> dan <em>ω = 40 rad/s</em> pada kondisi tunak (<em>di/dt = 0</em>), arus tunak adalah <em>i = (48 − 20) / 2 = 14 A</em> dan torsi <em>T_e = 7,0 N·m</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung arus mula sesaat (<em>ω = 0</em>, tunak) pada motor <em>R = 1,5 Ω</em>, <em>v = 24 V</em> (16 A) dan konstanta waktu listrik bila <em>L = 3 mH</em> (2 ms). Latihan: tentukan nilai <em>di/dt</em> pada <em>t = 0⁺</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan difokuskan pada model jangkar DC / sumbu-q PMSM SPM ekivalen; interaksi sumbu-d dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan persamaan keadaan dan fungsi alih pada Subbab B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan ggl balik <em>K_e ω</em> saat menghitung arus kerja kecepatan tinggi sehingga menghasilkan daya prediksi berlebih.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Dinamika Rotasi Mekanis dan Redaman Kental</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan neraca torsi Newton–Euler satu sumbu termasuk inersia, gesekan kental, dan torsi beban eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi inersia total dari rotor, kopling, transmisi, dan beban tereduksi ke poros motor; model gesekan kental linier vs gesekan Coulomb non-linier; pemisahan torsi percepatan dari torsi gangguan.</p>
  <h4>Definisi & notasi</h4>
  <p><em>J dω/dt + B ω = T_e(t) − T_L(t)</em>; <em>θ(t) = ∫ ω(t) dt</em>; konstanta waktu mekanis murni <em>τ_m = J / B</em> atau elektromekanis <em>τ_em = J R / (K_t K_e)</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>J = 2,0 × 10⁻⁴ kg·m²</em>, <em>R = 1,2 Ω</em>, <em>K_t = K_e = 0,4</em>, maka <em>τ_em = (2 × 10⁻⁴ × 1,2) / 0,16 = 1,5 ms</em>. Bandingkan nilai <em>τ_em</em> ini terhadap <em>τ_e</em> untuk melihat apakah kutub listrik dan mekanis terpisah jauh.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung percepatan sudut awal bila <em>T_e = 5 N·m</em>, <em>T_L = 1 N·m</em>, <em>J = 0,004 kg·m²</em>, dan <em>ω = 0</em> (1.000 rad/s²). Latihan: tuliskan syarat agar <em>τ_m</em> diabaikan untuk pendekatan beban berinersia dominan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kepatuhan elastis poros (<em>two-mass resonant system</em>) ditangguhkan hingga Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke desain pengendali kecepatan Bab 6 dan analisis rasio inersia Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan inersia kopling dan rotor saat hanya menjumlahkan inersia beban luar.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi Alih Orde Dua (Tegangan → Kecepatan) dan Orde Tiga (→ Posisi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan diagram blok tertutup internal ggl balik dan mendapatkan bentuk fungsi alih kanonis domain Laplace.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi Laplace dengan kondisi awal nol; penyederhanaan umpan balik internal ggl balik; posisi satu integrator murni <em>1/s</em> di depan keluaran kecepatan; identifikasi rasio redaman dan frekuensi alami.</p>
  <h4>Definisi & notasi</h4>
  <p><em>G_ω(s) = Ω(s)/V(s) = K_t / [(Js + B)(Ls + R) + K_t K_e]</em>; <em>G_θ(s) = Θ(s)/V(s) = G_ω(s) / s</em> [S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Substitusi <em>R = 1 Ω, L = 2 mH, J = 10⁻⁴ kg·m², B = 10⁻⁴ N·m·s, K_t = K_e = 0,2</em> menghasilkan penyebut <em>2×10⁻⁷ s² + 1,002×10⁻⁴ s + 0,0401</em>; frekuensi alami <em>ω_n ≈ 447,8 rad/s</em> dan <em>ζ ≈ 0,56</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Uji teorema nilai akhir untuk masukan tangga <em>V(s) = 10/s</em> dengan parameter di atas untuk memperoleh kecepatan tunak (<em>ω_ss = 10 × 0,2 / 0,0401 ≈ 49,9 rad/s</em>). Latihan: cek unit fisik semua suku penyebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan <em>flexible joint</em> multi-derajat kebebasan robot 6-DOF penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai model plant acuan dalam Bab 8, Bab 10, dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku <em>K_t K_e</em> pada penyebut sehingga model motor dianggap terlepas dari ggl balik.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan Orde Pertama Ketika Induktansi Kecil (τ_e ≪ τ_em)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan suku induktansi <em>Ls</em> boleh diabaikan untuk menyederhanakan perhitungan penalaan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan skala waktu cepat (arus) dan lambat (kecepatan); syarat rasio <em>τ_em / τ_e ≥ 10</em>; dampaknya pada akurasi prediksi fasa di dekat bandwidth frekuensi tinggi kalang arus.</p>
  <h4>Definisi & notasi</h4>
  <p>Jika <em>L → 0</em>, maka <em>G_ω(s) ≈ K_m / (τ_m' s + 1)</em> dengan <em>K_m = K_t / (BR + K_t K_e)</em> dan <em>τ_m' = JR / (BR + K_t K_e)</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Bila <em>τ_e = 0,5 ms</em> dan <em>τ_em = 15 ms</em> (rasio 30), model orde satu memberi selisih fasa &lt; 6° di bawah frekuensi 30 Hz. Namun pada frekuensi 318 Hz (<em>f = 1/2πτ_e</em>), model orde satu gagal karena kehilangan keterlambatan 45°.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung rasio <em>τ_em / τ_e</em> untuk motor <em>R = 2 Ω, L = 10 mH, J = 5×10⁻⁴, K_t = K_e = 0,5</em> (<em>τ_e = 5 ms, τ_em = 4 ms</em> → rasio 0,8; induktansi TIDAK boleh diabaikan). Latihan: jelaskan konsekuensi penalaan bila dipaksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Model orde satu tidak dipakai untuk merancang kalang arus PWM kHz.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kriteria praktis saat menyusun penguatan awal PID pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>τ_e</em> pada motor servo berinduktansi tinggi sehingga kalang arus nyata berosilasi tak terduga.</p>
  </details>

  <details>
  <summary><h3>E. Representasi Ruang Keadaan (State-Space) dan Pengaruh Gangguan T_L</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dinamika servo dalam bentuk matriks <em>ẋ = Ax + Bu + Ed</em> untuk keperluan simulasi dan pengamat keadaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan vektor keadaan <em>x = [θ, ω, i]ᵀ</em>; matriks sistem <em>A</em>, matriks input tegangan <em>B</em>, serta jalur masuk torsi beban <em>E</em>; pengujian keterkendalian (<em>controllability</em>) dan keteramatan (<em>observability</em>) dari posisi.</p>
  <h4>Definisi & notasi</h4>
  <p><em>d/dt [θ, ω, i]ᵀ = [[0,1,0],[0,−B/J,K_t/J],[0,−K_e/L,−R/L]] [θ,ω,i]ᵀ + [0,0,1/L]ᵀ v + [0,−1/J,0]ᵀ T_L</em> [S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Untuk pengukur posisi saja <em>C = [1, 0, 0]</em>, matriks keteramatan <em>O = [C; CA; CA²]</em> memiliki determinan tak nol karena elemen posisi → kecepatan → percepatan/arus terhubung penuh, sehingga arus dapat diamati oleh pengamat Luenberger.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung elemen <em>A_32 = −K_e/L</em> dan <em>A_23 = K_t/J</em> untuk <em>K_e = K_t = 0,3, L = 3 mH, J = 3×10⁻⁴ kg·m²</em> (<em>−100</em> dan <em>+1.000</em>). Latihan: verifikasi dimensi masing-masing suku matriks <em>A</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kontrol optimal LQR/MPC multi-input tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman pengamat kecepatan dan estimasi torsi gangguan pada Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda negatif pada entri gangguan torsi beban <em>T_L</em> saat melakukan simulasi numerik.</p>
  </details>

  <details>
  <summary><h3>F. Non-Linearitas Nyata: Saturasi Tegangan/Arus, Zona Mati, dan Gesekan Stribeck</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fenomena non-linier yang menyebabkan selisih antara simulasi linier dan perilaku servo di lapangan.</p>
  <h4>Poin bahasan</h4>
  <p>Batas tegangan bus DC dan batas arus puncak drive; gesekan statis (<em>stiction</em>) yang menimbulkan gerak tersendat pada kecepatan sangat rendah (<em>stick-slip</em>); jeda mekanis roda gigi (<em>backlash</em>) yang memicu osilasi siklus batas.</p>
  <h4>Definisi & notasi</h4>
  <p><em>T_fric(ω) = T_c sgn(ω) + (T_s − T_c) e^(−(ω/ω_s)²) sgn(ω) + B ω</em>; saturasi <em>sat(u) = max(−u_max, min(u_max, u))</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Motor dengan <em>T_c = 0,15 N·m</em> dan <em>T_s = 0,35 N·m</em> membutuhkan lonjakan torsi awal lebih dari dua kali torsi Coulomb untuk mulai bergerak dari diam, sehingga gerak sangat lambat di bawah 5 rpm terlihat tersendat jika integral lambat.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung lebar zona mati sudut bila girboks memiliki <em>backlash</em> 5 arcmin pada lengan sepanjang 0,5 m (<em>0,5 × 5/60 × π/180 = 0,727 mm</em>). Latihan: rancang cara meminimalkan efek <em>stick-slip</em> pada gerak presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi parameter non-linier lanjutan berbasis jaringan saraf tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari kebutuhan anti-windup di Bab 9 dan kompensasi gesekan pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel penguatan proporsional secara agresif untuk melawan <em>backlash</em>, yang justru memperparah bunyi ketukan mekanis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sensor Encoder Inkremental dan Absolut untuk Umpan Balik Servo</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jenis sensor umpan balik posisi digital yang paling lazim pada motor servo, prinsip pembangkitan pulsa/kode absolut, antarmuka listrik, serta pemilihan resolusi.</p>

  <details>
  <summary><h3>A. Prinsip Kerja Encoder Optik dan Magnetik Inkremental (A, B, Z)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara piringan celah/magnetik menghasilkan gelombang kuadratur untuk arah putar dan indeks referensi.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi piringan kode optik vs cincin magnetik multipol; pergeseran fasa 90° elektrik antara kanal A dan B untuk deteksi arah; fungsi pulsa indeks Z satu kali per putaran untuk prosedur <em>homing</em>.</p>
  <h4>Definisi & notasi</h4>
  <p>Keluaran kuadratur 4× decoding: <em>N_count = 4 × PPR</em> (pulsa per putaran); beda fasa ideal <em>φ_AB = 90° ± 10°</em> [S4][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Encoder 2.500 PPR dibaca dengan penghitung kuadratur 4× menghasilkan <em>10.000</em> hitungan/putaran (resolusi sudut <em>0,036°</em>). Jika pulsa A mendahului B sebesar 90°, konvensi arah maju positif bertambah naik.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi pulsa kanal A pada kecepatan 3.000 rpm untuk encoder 5.000 PPR (<em>5.000 × 3.000 / 60 = 250 kHz</em>). Latihan: periksa apakah pencacah 200 kHz dapat menerima sinyal ini tanpa kehilangan pulsa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas synchro/resolver analog (Buku 21) maupun sensor Hall komutasi BLDC (Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisik sensor ke pengolahan sinyal digital di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap PPR sama dengan CPR (hitungan setelah dekode 4×) sehingga faktor skala meleset tepat 4 kali.</p>
  </details>

  <details>
  <summary><h3>B. Encoder Absolut Single-Turn dan Multi-Turn (Kode Gray & Biner)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan encoder absolut satu putaran vs banyak putaran serta alasan pemakaian kode Gray.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan kehilangan referensi posisi nol saat daya mati pada sistem absolut; mekanisme penghitung putaran berbasis roda gigi mikro atau pemanen energi Wiegand/baterai; proteksi transisi bit tunggal pada kode Gray.</p>
  <h4>Definisi & notasi</h4>
  <p>Resolusi single-turn <em>2^n</em>; konversi kode Gray ke biner <em>b_k = b_{k+1} ⊕ g_k</em>; rentang multi-turn <em>2^m</em> putaran (umumnya 12–16 bit, mis. 4.096–65.536 putaran) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada encoder 23-bit single-turn (<em>8.388.608</em> hitungan/putaran) + 16-bit multi-turn, posisi tetap unik hingga 65.536 putaran penuh tanpa baterai jika memakai sistem gear/Wiegand. Pada transisi biner 0111→1000 ada 4 bit berubah, sedangkan Gray hanya 1 bit.</p>
  <h4>Contoh & latihan</h4>
  <p>Konversikan kode Gray 4-bit <em>1101</em> ke nilai biner (<em>1001</em> = 9). Latihan: tentukan apakah aplikasi konveyor panjang menerus memerlukan encoder <em>multi-turn</em> atau mode modulo <em>single-turn</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol manajemen baterai internal vendor drive.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan prosedur <em>homing</em> CiA 402 pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kode biner alami tanpa sinkronisasi tepi jam pada baca paralel sehingga memicu lonjakan posisi palsu saat transisi bit.</p>
  </details>

  <details>
  <summary><h3>C. Antarmuka Listrik Diferensial RS-422 vs Open-Collector & Kabel Terlindung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antarmuka transmisi sinyal encoder agar kebal terhadap derau PWM inverter motor servo.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan sinyal <em>open-collector</em> 5/24 V berjarak pendek terhadap sinyal diferensial RS-422 (<em>A/A̅, B/B̅, Z/Z̅</em>); impedansi karakteristik 120 Ω; pemisahan rute kabel daya PWM dan kabel umpan balik.</p>
  <h4>Definisi & notasi</h4>
  <p>Penolakan mode bersama (<em>CMRR</em>) RS-422 efektif hingga <em>f &gt; 1 MHz</em> pada kabel pasangan terpilin (<em>twisted pair</em>) berpelindung; terminasi <em>R_T = 120 Ω</em> di sisi penerima [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika derau induksi kapasitif dari kabel motor PWM menambahkan lonjakan +3 V sama besar pada jalur <em>A</em> dan <em>A̅</em>, penerima diferensial menghitung <em>(V_A + 3) − (V_A̅ + 3) = V_A − V_A̅</em> sehingga derau saling meniadakan.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung arus beban pada terminasi 120 Ω jika selisih tegangan diferensial RS-422 adalah 2,4 V (20 mA). Latihan: tentukan titik pembumian pelindung (<em>shield</em>) 360° untuk meminimalkan <em>ground loop</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain PCB transceiver RS-422 atau isolasi optocoupler tingkat komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman gangguan sinyal pada diagnostik Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan kabel encoder dengan kabel daya motor 3-fasa PWM dalam satu saluran plastik tanpa pelindung atau jarak pisah.</p>
  </details>

  <details>
  <summary><h3>D. Protokol Komunikasi Encoder Serial: BiSS-C, EnDat, dan SSI</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan karakteristik utama tiga protokol serial sinkron industri pada servo modern.</p>
  <h4>Poin bahasan</h4>
  <p>Alur transfer data berbasis jam (<em>clock–data</em>) pada SSI searah; dukungan kompensasi tunda kabel serta parameter diagnostik/suhu dua arah pada EnDat dan BiSS-C; pengaruh <em>clock rate</em> terhadap latensi kalang posisi.</p>
  <h4>Definisi & notasi</h4>
  <p>Waktu transmisi rangka <em>t_frame = N_bits / f_clk</em>; latensi umpan balik menyumbang pergeseran fasa <em>Δφ = −ω · t_frame</em> pada batas frekuensi silang kalang [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Rangka 32-bit pada jam SSI 1 MHz memerlukan <em>t_frame = 32 μs</em>. Pada siklus kalang arus 62,5 μs (16 kHz), latensi transmisi ini hampir menyita separuh siklus bila tidak dipicu secara sinkron di awal siklus.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung waktu transmisi data 48-bit pada jam BiSS-C 4 MHz (12 μs) dan cek margin terhadap siklus kendali 100 μs. Latihan: bandingkan risiko kerusakan tanpa CRC pada SSI polos terhadap CRC-6 pada BiSS-C.</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol eksklusif berlisensi tertutup tidak dibedah sampai tingkat paket bit rahasia.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung berdampak pada anggaran keterlambatan waktu digital di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan <em>clock rate</em> untuk kabel panjang tanpa menghitung dampak penambahan keterlambatan fasa terhadap kestabilan kecepatan.</p>
  </details>

  <details>
  <summary><h3>E. Sensor Sisi Motor vs Sisi Beban (Full Closed-Loop) dan Risiko Keandalan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arsitektur <em>semi-closed-loop</em> (encoder motor) terhadap <em>full closed-loop</em> (encoder linear/rotary beban).</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh celah roda gigi dan elasti poros yang tidak terlihat oleh encoder motor; kombinasi dua encoder untuk akurasi posisi beban tinggi namun tetap menjaga stabilitas kecepatan rotor; persyaratan <em>fault exclusion</em> keselamatan fungsional.</p>
  <h4>Definisi & notasi</h4>
  <p>Galat posisi mekanis <em>e_mech = θ_m / N − θ_L</em>; menurut IEC 61800-5-2:2016/AMD1:2026 Annex D, sub-fungsi SLS/SLP memerlukan kopling bebas selip atau arsitektur sensor ganda [S2].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada meja putar dengan girboks 1:10 dan <em>backlash</em> 3 arcmin, encoder motor mengira beban tepat sasaran padahal sudut meja bisa meleset 0,05°. Penambahan encoder cincin beban menutup galat ini, tetapi penguatan posisi harus diturunkan bila celah cukup lebar.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan apakah mesin <em>pick-and-place</em> optik dengan toleransi ±2 μm memerlukan skala linear sisi beban dibanding hanya mengandalkan encoder sekrup bola. Latihan: petakan tugas keamanan untuk sumbu vertikal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata cara pemasangan mekanis skala kaca atau toleransi kesejajaran CNC.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 14 (kepatuhan mekanis) dan Bab 16 (keselamatan fungsional IEC 61800-5-2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup kalang posisi langsung dari skala linear tanpa mengendalikan kecepatan dari motor, sehingga sistem mudah bergetar akibat jeda mekanis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pemrosesan Sinyal Encoder, Resolusi, dan Estimasi Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana pulsa dan kode sudut digital diubah menjadi sinyal kecepatan yang bersih tanpa menambah keterlambatan fasa berlebih.</p>

  <details>
  <summary><h3>A. Metode M (Hitung Pulsa per Periode Tetap) pada Kecepatan Tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat kuantisasi kecepatan metode M serta memahami mengapa metode ini buruk saat motor melambat.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pencacahan jumlah pulsa <em>ΔN</em> selama jendela waktu cuplik tetap <em>T_s</em>; lonjakan riak diskrit ±1 pulsa; hubungan linear resolusi terhadap kecepatan putar.</p>
  <h4>Definisi & notasi</h4>
  <p><em>ω_M = (2π · ΔN) / (N_cpr · T_s)</em>; galat kuantisasi maksimum <em>Δω_min = 2π / (N_cpr · T_s)</em> (rad/s) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>N_cpr = 10.000</em> dan <em>T_s = 1 ms</em>, setiap perubahan 1 hitungan bernilai <em>Δn = 60 / (10.000 × 0,001) = 6 rpm</em>. Pada 3.000 rpm galatnya hanya 0,2%, tetapi pada 30 rpm galat melompat menjadi 20%.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung resolusi kecepatan metode M pada <em>N_cpr = 4.096</em> dan <em>T_s = 2 ms</em> (7,32 rpm/hitungan). Latihan: berapa <em>N_cpr</em> minimum agar resolusi pada <em>T_s = 1 ms</em> mencapai ≤ 1 rpm (60.000 hitungan/putaran)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik demodulasi analog sinus/kosinus 1 Vpp berbasis DSP khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan utama terhadap metode T pada Subbab B dan metode M/T pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memendekkan <em>T_s</em> untuk respons cepat tanpa menyadari resolusi kecepatan metode M langsung memburuk sebanding 1/<em>T_s</em>.</p>
  </details>

  <details>
  <summary><h3>B. Metode T (Pengukuran Periode antar Pulsa) pada Kecepatan Rendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai keunggulan metode T di kecepatan rendah dan risiko waktu tunggu berlebih saat motor hampir berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran jumlah detak jam berfrekuensi tinggi <em>f_clk</em> di antara dua tepi pulsa encoder berturutan; perbaikan presisi di kecepatan lambat; gejala <em>timeout</em> ketika kecepatan mendekati nol.</p>
  <h4>Definisi & notasi</h4>
  <p><em>ω_T = (2π · f_clk) / (N_cpr · m_clk)</em>; ketidakpastian ±1 detak jam berbanding terbalik terhadap <em>m_clk</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada <em>f_clk = 10 MHz</em>, <em>N_cpr = 10.000</em>, dan kecepatan 30 rpm (5.000 pulsa/s → periode 200 μs), terukur <em>m_clk = 2.000</em> detak. Galat kuantisasi turun ke ±0,05% — 400 kali lebih halus daripada metode M.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung waktu antara dua pulsa pada <em>1 rpm</em> dengan <em>N_cpr = 4.000</em> (15 ms). Latihan: jelaskan efek <em>zero-speed timeout</em> jika pengendali kecepatan butuh pembaruan setiap 1 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma interpolasi polinomial orde tinggi pada FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan ke metode hibrida M/T dan filter pengamat kecepatan pada Subbab C–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode T murni di kecepatan tinggi hingga terjadi <em>aliasing</em> atau saturasi penghitung.</p>
  </details>

  <details>
  <summary><h3>C. Metode Hibrida M/T dan Rentang Dinamis Kecepatan Lebar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema M/T untuk menggabungkan presisi tinggi di seluruh rentang kecepatan servo.</p>
  <h4>Poin bahasan</h4>
  <p>Sinkronisasi pembukaan dan penutupan jendela waktu terhadap tepi pulsa encoder sebenarnya menggunakan pencacah ganda (jumlah pulsa <em>ΔN</em> dan detak jam presisi <em>m_clk</em>); peniadaan lompatan transisi antar metode.</p>
  <h4>Definisi & notasi</h4>
  <p><em>ω_MT = (2π · ΔN · f_clk) / (N_cpr · m_clk)</em>; resolusi relatif hampir konstan baik saat kecepatan rendah maupun nominal [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada jendela target 1 ms dengan <em>f_clk = 20 MHz</em> dan <em>N_cpr = 10.000</em>: pada 60 rpm terbaca <em>ΔN = 10</em> dan <em>m_clk = 20.000</em>, memberi resolusi ±0,005% hanya dalam 1 ms pembaruan.</p>
  <h4>Contoh & latihan</h4>
  <p>Verifikasi bahwa saat motor diam, nilai <em>ω_MT</em> dipaksa ke 0 bila <em>m_clk</em> melampaui ambang batas <em>T_timeout</em> (mis. 50 ms). Latihan: bandingkan jumlah register mikrokontroler untuk M, T, dan M/T.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi detail driver timer DMA mikrokontroler berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mutu sinyal umpan balik sebelum masuk ke kalang kecepatan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penanganan kondisi <em>ΔN = 0</em> pada pembagian sehingga memicu lonjakan tak terhingga saat motor berhenti.</p>
  </details>

  <details>
  <summary><h3>D. Penyaringan Derau Kuantisasi: Filter Low-Pass dan Keterlambatan Fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan kehalusan sinyal kecepatan terhadap keterlambatan fasa yang menggerus margin stabilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Rela antara frekuensi potong filter <em>f_c</em> orde satu dengan redaman riak kuantisasi; dampak pergeseran fasa pada frekuensi silang kalang kecepatan; perbandingan filter RC digital IIR vs <em>moving average</em>.</p>
  <h4>Definisi & notasi</h4>
  <p><em>H_lpf(s) = ω_c / (s + ω_c)</em>; keterlambatan fasa <em>φ(ω) = −arctan(ω / ω_c)</em>; aturan praktis <em>f_c ≥ 5 × f_bw_vel</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika bandwidth kalang kecepatan target adalah 50 Hz dan dipasang filter <em>f_c = 100 Hz</em>, pergeseran fasa filter tepat di 50 Hz adalah <em>−arctan(0,5) = −26,6°</em> — menguras hampir setengah margin fasa 60° yang sehat.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi potong minimum jika anggaran keterlambatan fasa filter di 80 Hz dibatasi maksimal 15° (<em>80 / tan(15°) ≈ 299 Hz</em>). Latihan: bandingkan fasa filter <em>moving average</em> 4-titik pada <em>T_s = 1 ms</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sintesis filter Butterworth/Chebyshev orde tinggi untuk pemrosesan audio/sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat memengaruhi strategi penalaan di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter kecepatan terlalu agresif (<em>f_c</em> rendah) hanya agar grafik terlihat halus sambil membiarkan respons motor jadi lambat dan goyah.</p>
  </details>

  <details>
  <summary><h3>E. Pengamat Kecepatan Luenberger untuk Umpan Balik Tanpa Tunda Berlebih</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana pengamat keadaan (<em>velocity observer</em>) memanfaatkan sinyal torsi perintah dan posisi untuk memuluskan estimasi kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep fusi model mekanis <em>J dω/dt = T_e</em> dengan koreksi galat posisi terukur <em>θ − θ̂</em>; kemampuan melacak perubahan kecepatan seketika tanpa menunggu fasa filter rendah; sensitivitas terhadap kesalahan nilai inersia <em>J</em>.</p>
  <h4>Definisi & notasi</h4>
  <p>Pengamat orde dua/tiga: <em>dθ̂/dt = ω̂ + L_1(θ − θ̂)</em>; <em>dω̂/dt = (K_t i_cmd)/J + L_2(θ − θ̂)</em>; <em>dT̂_L/dt = −L_3(θ − θ̂)</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Ketika arus perintah <em>i_cmd</em> berubah tiba-tiba pada beban inersia diketahui, pengamat memprediksi percepatan <em>K_t i_cmd / J</em> secara seketika sehingga estimasi kecepatan bebas keterlambatan dan tetap bebas derau kuantisasi.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika estimasi inersia <em>Ĵ</em> terlalu kecil 20% dari <em>J</em> nyata, jelaskan mengapa koreksi <em>L_2(θ − θ̂)</em> harus memikul torsi koreksi lebih besar. Latihan: sketsa respons terhadap beban kejut mendadak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter Kalman diperluas (EKF) non-linier untuk motor tanpa sensor.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 3.E (ruang keadaan) dan Bab 10 (umpan maju).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penalaan <em>bandwidth</em> pengamat sehingga galat model inersia memicu osilasi internal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Arsitektur Pengendali Kaskade: Kalang Arus, Kecepatan, dan Posisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur standar industri tiga kalang bersarang (<em>cascaded control</em>), pembagian skala waktu antar kalang, serta fungsi pengaman batas sinyal internal.</p>

  <details>
  <summary><h3>A. Prinsip Pemisahan Skala Waktu Tiga Kalang Bersarang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan hierarki kalang arus (terdalam/tercepat), kalang kecepatan (tengah), dan kalang posisi (terluar/terlambat).</p>
  <h4>Poin bahasan</h4>
  <p>Alasan dekomposisi kontrol berorde tinggi menjadi tiga kontroler sederhana; rasio pemisahan bandwidth antar kalang yang direkomendasikan; arah aliran referensi dari luar ke dalam serta umpan balik dari motor ke luar.</p>
  <h4>Definisi & notasi</h4>
  <p>Aturan desain kaskade: <em>f_bw,curr ≥ (5–10) × f_bw,vel</em> dan <em>f_bw,vel ≥ (4–8) × f_bw,pos</em>; contoh tipikal 1.000 Hz → 150 Hz → 30 Hz [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika laju PWM inverter 16 kHz (siklus 62,5 μs), kalang arus mampu mencapai bandwidth ~1.000–1.500 Hz. Dengan faktor 6–8, kalang kecepatan dirancang ~180 Hz dan kalang posisi ~30 Hz agar masing-masing kalang dalam terlihat seperti penguatan satu di mata kalang luar.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung bandwidth posisi maksimum yang aman jika kalang arus hanya mencapai 400 Hz dengan rasio pemisahan minimum 5× (<em>f_vel ≤ 80 Hz → f_pos ≤ 16 Hz</em>). Latihan: gambarkan akibat bila <em>f_pos</em> dipaksa sama dengan <em>f_vel</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol penuh ruang keadaan tunggal (LQR/MIMO) tidak digunakan menggantikan arsitektur kaskade.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka utama bagi Bab 7 (arus), Bab 8–9 (PID), Bab 11 (mode), dan Bab 13 (tuning).</p>
  <h4>Kesalahan umum</h4>
  <p>Menala kalang posisi terlebih dahulu sebelum kalang arus dan kalang kecepatan stabil.</p>
  </details>

  <details>
  <summary><h3>B. Keuntungan Pembatasan Arus dan Kecepatan Internal (Saturation Clamping)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana struktur kaskade melindungi motor dan beban mekanis secara alami dari kelebihan torsi maupun kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Keluaran kalang posisi adalah referensi kecepatan yang langsung dipangkas pada batas aman mekanis; keluaran kalang kecepatan adalah referensi arus/torsi yang dipangkas sesuai rating termal inverter dan motor.</p>
  <h4>Definisi & notasi</h4>
  <p><em>ω_ref = clamp(u_pos, −ω_max, +ω_max)</em>; <em>I_ref = clamp(u_vel, −I_peak, +I_peak)</em>; perlindungan arus puncak sesuai batas PDS IEC 61800-2 [S1][S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Saat terjadi perintah langkah posisi besar 10 putaran, kalang posisi langsung meminta kecepatan maksimum yang diizinkan (mis. 3.000 rpm). Kalang kecepatan pada awalnya juga meminta arus puncak (mis. 15 A) hingga kecepatan tercapai, lalu melandai sendiri.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika <em>I_peak = 12 A</em> dan <em>K_t = 0,6 N·m/A</em>, berapa torsi maksimum yang dapat terjadi walau poros terkunci macet? (7,2 N·m). Latihan: jelaskan keunggulan metode ini dibanding kontrol PID tunggal tanpa pembatas internal.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas keselamatan perangkat keras (<em>hardware overcurrent trip</em>) tetap diperlukan di luar batas perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 9 (anti-windup saat pemangkasan aktif) dan Bab 11 (mode torsi/kecepatan).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka batas arus ke nilai tertinggi demi respons cepat sambil membiarkan torsi melebihi batas tahan girboks.</p>
  </details>

  <details>
  <summary><h3>C. Struktur PI pada Kalang Kecepatan dan P pada Kalang Posisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa mayoritas drive servo industri cukup memakai pengendali P (bukan PID penuh) di kalang posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat integrator alami dari proses kecepatan ke posisi (<em>1/s</em>); kemampuan pengendali P memberi nol galat posisi tunak terhadap referensi langkah tanpa memerlukan integrator posisi; risiko <em>overshoot</em> berlebih jika I posisi diaktifkan tanpa keperluan.</p>
  <h4>Definisi & notasi</h4>
  <p><em>u_pos = K_pp (θ_ref − θ)</em>; <em>u_vel = K_pv (ω_ref − ω) + K_iv ∫ (ω_ref − ω) dt</em>; galat mengikuti (<em>following error</em>) pada kecepatan konstan <em>v</em> adalah <em>e_ss = v / K_pp</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada kalang posisi P dengan <em>K_pp = 50 s⁻¹</em> dan kecepatan gerak konstan <em>v = 100 mm/s</em>, galat mengikuti tetap sebesar <em>e_ss = 100 / 50 = 2,0 mm</em>. Angka ini bisa ditekan hingga mendekati nol dengan umpan maju kecepatan di Bab 10, bukan dengan menaikkan I.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung nilai <em>K_pp</em> untuk mendapatkan galat mengikuti ≤ 0,5 mm pada laju 50 mm/s tanpa umpan maju (<em>100 s⁻¹</em>). Latihan: analisis mengapa keberadaan <em>1/s</em> ganda jika menambah integrator posisi menurunkan margin fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi tertentu dengan gangguan gesekan statis sangat besar dapat memakai PI posisi secara terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar modifikasi umpan maju (Bab 10) dan penalaan P/PI di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengaktifkan suku I dan D di kalang posisi secara otomatis hanya karena terbiasa mendengar istilah PID.</p>
  </details>

  <details>
  <summary><h3>D. Diagram Blok Lengkap dan Jalur Sinyal Lintas Kalang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri jalur referensi, penjumlahan, penguatan, batas jenuh, serta konversi satuan dari perintah luar hingga torsi poros.</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi satuan di setiap sambungan blok (rad, rad/s, A, N·m, V); lokasi masuknya sinyal gangguan torsi <em>T_L</em>; pemisahan domain waktu diskrit mikroprosesor dari domain kontinu plant motor.</p>
  <h4>Definisi & notasi</h4>
  <p>Konversi umum: <em>K_pp</em> bersatuan s⁻¹ (Hz·2π); <em>K_pv</em> bersatuan A/(rad/s) atau N·m/(rad/s); <em>K_pc</em> bersatuan V/A [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Cek dimensi: galat posisi 0,02 rad × <em>K_pp = 40 s⁻¹</em> → 0,8 rad/s referensi kecepatan; galat kecepatan 0,8 rad/s × <em>K_pv = 2 A·s/rad</em> → 1,6 A referensi arus; kalikan <em>K_t = 0,5 N·m/A</em> → 0,8 N·m torsi.</p>
  <h4>Contoh & latihan</h4>
  <p>Lengkapi pengecekan dimensi bila masukan posisi berupa pulsa encoder dan keluaran arus berupa angka DAC 16-bit. Latihan: gambar urutan penekanan gangguan torsi <em>T_L</em> oleh kalang kecepatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema pengkabelan terminal fisik pengendali PLC.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan verifikasi perhitungan untuk semua contoh numerik Bab 7–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan derajat, putaran, dan radian dalam satu perhitungan penguatan tanpa faktor konversi <em>2π</em>.</p>
  </details>

  <details>
  <summary><h3>E. Peralihan Antar Mode: Posisi, Kecepatan, dan Torsi dalam Satu Arsitektur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagian kalang kaskade mana yang aktif maupun dilewati saat mode operasi berubah.</p>
  <h4>Poin bahasan</h4>
  <p>Mode posisi mengaktifkan ketiga kalang; mode kecepatan melewati kalang posisi; mode torsi/arus melewati kalang posisi dan kecepatan; keharusan inisialisasi <em>bumpless transfer</em> agar motor tidak menyentak saat berpindah mode.</p>
  <h4>Definisi & notasi</h4>
  <p>Posisi aktif: P+V+C; Kecepatan aktif: V+C; Torsi aktif: C saja. Syarat <em>bumpless</em>: nilai integrator <em>I_vel(t_0) = T_cmd − K_pv · e_vel(t_0)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Sebuah lengan robot mengambil benda di mode posisi (CSP), lalu beralih ke mode torsi (CST) saat menekan permukaan agar gaya tekan konstan 10 N. Sebelum beralih, target torsi disamakan dengan arus nyata saat itu agar tidak terjadi lonjakan.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan urutan perpindahan aman dari mode torsi menuju mode posisi setelah proses penekanan selesai. Latihan: identifikasi bahaya motor melaju tak terkendali (<em>runaway</em>) di mode torsi saat beban lepas tiba-tiba.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi detail register <em>Controlword</em> CiA 402 dibahas khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur kontrol Bab 6 ke protokol mode operasi industri Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mode torsi memiliki pembatas kecepatan bawaan tanpa memeriksa apakahDrive menyetel batas kecepatan pengaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pengendali Kalang Arus/Torsi dan Komutasi Berorientasi Medan (FOC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pengaturan arus pada motor servo DC maupun transformasi koordinat Clarke/Park dan Space Vector PWM (SVPWM) pada motor servo AC PMSM.</p>

  <details>
  <summary><h3>A. Kalang Arus Servo DC dan Modulasi Lebar Pulsa (PWM) H-Bridge</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip pengendalian arus DC dengan jembatan H bipolar/unipolar dan pembatasan riak arus induktor.</p>
  <h4>Poin bahasan</h4>
  <p>Peran PWM frekuensi tinggi untuk memotong tegangan bus DC menjadi tegangan rata-rata yang presisi; penyaringan oleh induktansi jangkar motor; sinkronisasi pencuplikan ADC tepat di tengah pulsa PWM untuk menghindari derau pensaklaran.</p>
  <h4>Definisi & notasi</h4>
  <p>Riak arus puncak-ke-puncak <em>ΔI_pp = V_dc / (4 L f_pwm)</em> pada PWM bipolar siklus kerja 50%; kompensasi <em>dead-time</em> inverter [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>V_dc = 48 V</em>, <em>L = 1,2 mH</em>, dan <em>f_pwm = 20 kHz</em>, riak arus terburuk adalah <em>48 / (4 × 0,0012 × 20.000) = 0,50 A</em>. Jika rating arus motor 2 A, riak ini mencapai 25% sehingga sebaiknya frekuensi dinaikkan atau induktor ditambahkan.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi PWM minimum agar <em>ΔI_pp ≤ 0,25 A</em> pada motor <em>V_dc = 24 V</em> dan <em>L = 0,8 mH</em> (30 kHz). Latihan: gambarkan pengaruh <em>dead-time</em> terhadap distorsi arus di sekitar nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rangkaian driver transistor diskrit motor mainan (Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konverter daya sebelum masuk ke kontrol arus tiga fasa AC FOC pada Subbab B–F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuplik arus ADC secara acak di luar titik sinkron PWM sehingga sinyal tercemar lonjakan transien pensaklaran MOSFET/IGBT.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi Clarke dan Park untuk Dekopling Arus Tiga Fasa PMSM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan perubahan arus AC tiga fasa sinusoidal menjadi dua besaran arus searah <em>i_d</em> dan <em>i_q</em> yang berputar bersama rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Proyeksi sumbu tiga fasa stasioner (<em>a, b, c</em>) ke kerangka dua sumbu diam (<em>α, β</em>) melalui Clarke; rotasi kerangka mengikuti sudut listrik rotor <em>θ_e = p·θ_m</em> menuju kerangka putar sinkron (<em>d, q</em>) melalui Park; kesetaraan invarian amplitudo vs daya.</p>
  <h4>Definisi & notasi</h4>
  <p>Clarke (invarian amplitudo): <em>i_α = i_a</em>, <em>i_β = (i_a + 2i_b) / √3</em>; Park: <em>i_d = i_α cos θ_e + i_β sin θ_e</em>, <em>i_q = −i_α sin θ_e + i_β cos θ_e</em> [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Ketika <em>i_a = 10 A</em>, <em>i_b = −5 A</em>, <em>i_c = −5 A</em> pada <em>θ_e = 90°</em>: didapat <em>i_α = 10 A</em>, <em>i_β = 0 A</em>, lalu <em>i_d = 0 A</em> dan <em>i_q = −10 A</em> (torsi negatif maksimum, tanpa komponen fluks sumbu <em>d</em>).</p>
  <h4>Contoh & latihan</h4>
  <p>Uji kebalikan (invers Park) untuk <em>i_d = 0</em>, <em>i_q = 6 A</em> pada sudut listrik <em>θ_e = 30°</em> (<em>i_α = −3,0 A</em>, <em>i_β = 5,196 A</em>). Latihan: verifikasi alasan syarat sensor posisi akurat pada operasi FOC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator posisi tanpa sensor (<em>sensorless sliding mode</em>) karena motor servo memakai encoder fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai sudut listrik akurat dari Bab 4 dan diteruskan ke kontroler PI arus pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru memasukkan sudut mekanis <em>θ_m</em> langsung ke fungsi trigonometri Park tanpa mengalikannya dengan jumlah pasang kutub <em>p</em>.</p>
  </details>

  <details>
  <summary><h3>C. Pengendali PI Arus Sumbu d-q dan Dekopling Ggl Silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dua pengendali PI independen untuk <em>i_d</em> (tujuan nol pada SPM) dan <em>i_q</em> (penghasil torsi) lengkap dengan kompensasi kopling silang.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan tegangan motor PMSM dalam kerangka <em>d-q</em>; suku kopling kecepatan <em>ω_e L_q i_q</em> dan <em>ω_e (L_d i_d + ψ_f)</em>; penambahan suku umpan maju dekopling untuk memisahkan dinamika kedua sumbu.</p>
  <h4>Definisi & notasi</h4>
  <p><em>v_d = R_s i_d + L_d di_d/dt − ω_e L_q i_q</em>; <em>v_q = R_s i_q + L_q di_q/dt + ω_e (L_d i_d + ψ_f)</em>; torsi <em>T_e = (3/2) p [ψ_f i_q + (L_d − L_q) i_d i_q]</em> [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada motor SPM <em>L_d = L_q = 2 mH</em>, <em>R_s = 1 Ω</em>, dengan bandwidth target <em>ω_c = 2π × 800 = 5.027 rad/s</em>, penguatan <em>Internal Model Control</em> (IMC) memberi <em>K_pc = L·ω_c = 10,05 V/A</em> dan <em>K_ic = R_s·ω_c = 5.027 V/(A·s)</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung suku dekopling tegangan <em>ω_e L_q i_q</em> pada <em>ω_e = 1.000 rad/s</em>, <em>L_q = 3 mH</em>, <em>i_q = 8 A</em> (24 V). Latihan: bandingkan hasil bila kopling silang diabaikan pada kecepatan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan rasio MTPA (<em>Maximum Torque Per Ampere</em>) penuh untuk traksi IPM berdaya besar disinggung ringan saja.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari konsep bandwidth kalang dalam bagi arsitektur kaskade Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur penguatan <em>K_pc</em> dan <em>K_ic</em> sama tanpa membedakan <em>L_d</em> dan <em>L_q</em> pada motor IPM yang memiliki salensi besar.</p>
  </details>

  <details>
  <summary><h3>D. Space Vector PWM (SVPWM) dan Pemanfaatan Tegangan Bus DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas tegangan fasa maksimum yang dapat dihasilkan inverter tiga fasa menggunakan SVPWM dibandingkan SPWM sinusoidal murni.</p>
  <h4>Poin bahasan</h4>
  <p>Enam vektor tegangan aktif dan dua vektor nol pada bidang heksagon <em>α-β</em>; sintesis vektor referensi dari dua vektor tetangga; penambahan injeksi harmonik ketiga implisit yang memperluas lingkup linier sebesar 15,47%.</p>
  <h4>Definisi & notasi</h4>
  <p>Batas linier SPWM: <em>V_phase,pk ≤ V_dc / 2</em>; batas linier SVPWM: <em>V_phase,pk ≤ V_dc / √3 ≈ 0,577 V_dc</em> [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada penyearah 3-fasa 400 V AC (<em>V_dc = 565,7 V</em>), SPWM hanya memberi tegangan fasa puncak 282,8 V (200 V RMS), sedangkan SVPWM mencapai 326,6 V (230,9 V RMS) — setara penuh dengan tegangan fasa jala-jala.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung tegangan fasa puncak linier maksimum SVPWM pada bus 48 V DC (27,7 V). Latihan: jelaskan efek <em>overmodulation</em> terhadap distorsi harmonik arus dan bunyi akustik motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas topologi inverter multilevel tegangan menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas fisik kurva torsi–kecepatan motor AC servo pada Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan perintah <em>v_d</em> dan <em>v_q</em> melampaui lingkaran tegangan tanpa vektor pembatas melingkar sehingga arah vektor torsi bergeser.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Sudut Nol Encoder terhadap Sumbu-d Rotor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prosedur penyelarasan sudut offset encoder terhadap kutub magnet utara rotor agar torsi per ampere optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Akibat galat offset sudut <em>Δθ_e</em> terhadap efisiensi torsi (berkurang sebesar <em>cos Δθ_e</em>); metode penginjeksian arus DC sumbu <em>d</em> pada posisi bebas beban vs deteksi sudut balik; pencatatan offset di memori drive.</p>
  <h4>Definisi & notasi</h4>
  <p>Torsi nyata <em>T_actual = T_ideal cos(Δθ_e)</em>; komponen fluks parasit <em>i_d,err = i_q sin(Δθ_e)</em> [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Galat offset sudut listrik sebesar 30° memangkas torsi menjadi 86,6% dan menyuntikkan 50% arus sebagai fluks pengganggu yang hanya memanaskan stator. Jika offset mencapai 90°, torsi jatuh ke nol dan motor bisa lari tak terkendali (<em>runaway</em>).</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung persentase kehilangan torsi saat offset sudut listrik meleset 15° (<em>1 − cos 15° = 3,4%</em>). Latihan: jelaskan risiko bila kalibrasi injeksi DC dilakukan saat rem mekanis masih mengunci.</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan tombol menu penyejajaran drive merek spesifik masuk ke Bidang 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sensor absolut Bab 4 dengan kinerja aktual kalang arus FOC.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi offset encoder setelah melepas atau mengganti kopling encoder servis motor.</p>
  </details>

  <details>
  <summary><h3>F. Riak Torsi, Cogging Torque, dan Kompensasi Harmonik Arus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali sumber riak torsi periodik pada motor servo dan cara meredamnya secara elektrik maupun desain magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <em>cogging torque</em> (interaksi magnet–slot tanpa arus) terhadap riak torsi komutasi harmonik ke-5/ke-7; pengaruhnya terhadap akurasi kecepatan rendah (pemindai, optik); teknik <em>harmonic current injection</em> atau <em>lookup table</em> kompensasi.</p>
  <h4>Definisi & notasi</h4>
  <p>Frekuensi dasar <em>cogging</em> <em>f_cog = LCM(N_slot, 2p) · (n / 60)</em> (Hz) dengan <em>LCM</em> kelipatan persekutuan terkecil [S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Motor 12 slot dan 8 kutub (<em>LCM = 24</em>) mengalami 24 riak <em>cogging</em> per putaran mekanis. Pada 60 rpm (1 rev/s), riak terjadi pada 24 Hz — masih berada di dalam bandwidth kalang kecepatan sehingga bisa memicu getaran halus.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi <em>cogging</em> motor 9 slot, 8 kutub (<em>LCM = 72</em>) pada 30 rpm (36 Hz). Latihan: bandingkan efektivitas <em>skewing</em> magnet rotor terhadap kompensasi arus tabel pencarian.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi geometri elemen hingga magnet (FEA) stator tidak menjadi inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengujian kelancaran kecepatan rendah pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan kalang kecepatan secara ekstrem untuk melawan <em>cogging</em> frekuensi tinggi di luar bandwidth kalang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pengendali PID Digital, Waktu Cuplik, dan Keterlambatan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan kendali PID kontinu ke ranah diskrit mikrokontroler/DSP, menganalisis pengaruh waktu cuplik <em>T_s</em>, dan menghitung batas anggaran keterlambatan fasa.</p>

  <details>
  <summary><h3>A. Bentuk Paralel, Seri, dan Standar ISA Pengendali PID Kontinu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi parameter PID antar tiga konvensi penulisan yang lazim di buku teks maupun perangkat lunak industri.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk paralel (<em>K_p, K_i, K_d</em>), bentuk standar ISA (<em>K_c, T_i, T_d</em>), dan bentuk seri berinteraksi; kesalahan fatal bila angka gain disalin antar platform dengan rumus berbeda tanpa konversi.</p>
  <h4>Definisi & notasi</h4>
  <p>Paralel: <em>u = K_p e + K_i ∫e dt + K_d de/dt</em>; ISA: <em>u = K_c (e + (1/T_i) ∫e dt + T_d de/dt)</em>; konversi <em>K_i = K_p / T_i</em>, <em>K_d = K_p · T_d</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>K_c = 4,0</em> dan <em>T_i = 0,02 s</em>, <em>T_d = 0,002 s</em> dalam format ISA, nilai paralel ekuivalennya adalah <em>K_p = 4,0</em>, <em>K_i = 200 s⁻¹</em>, dan <em>K_d = 0,008 s</em>. Menukar <em>T_i = 0,02</em> sebagai <em>K_i</em> akan menurunkan aksi integral 10.000 kali lipat.</p>
  <h4>Contoh & latihan</h4>
  <p>Konversikan PID paralel <em>K_p = 2,5, K_i = 50, K_d = 0,005</em> ke bentuk ISA (<em>K_c = 2,5, T_i = 50 ms, T_d = 2 ms</em>). Latihan: verifikasi satuan fisik masing-masing suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema penulisan eksklusif vendor PLC tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi rumus diskrit Subbab B dan penalaan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan konstanta waktu integral <em>T_i</em> langsung ke register penguatan integral <em>K_i</em>.</p>
  </details>

  <details>
  <summary><h3>B. Diskretisasi PID: Euler Maju, Euler Mundur, dan Transformasi Tustin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode diskretisasi yang mempertahankan kestabilan kutub saat dituliskan ke dalam kode siklus waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan bidang-<em>s</em> ke bidang-<em>z</em>; risiko pemetaan Euler maju keluar lingkaran satuan untuk nilai <em>T_s</em> besar; keunggulan Tustin (bilinear) dalam menjaga kestabilan dan respons frekuensi tanpa pergeseran berlebih.</p>
  <h4>Definisi & notasi</h4>
  <p>Tustin: <em>s ≈ (2/T_s)(z−1)/(z+1)</em>; Euler mundur: <em>s ≈ (z−1)/(z·T_s)</em>; akumulator integral trapesium <em>I[k] = I[k−1] + (K_i T_s / 2)(e[k] + e[k−1])</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>K_i = 100</em> dan <em>T_s = 1 ms</em>, galat tetap <em>e = 0,5</em> selama 10 siklus menaikkan nilai integral tepat <em>10 × 100 × 0,001 × 0,5 = 0,5</em>. Bentuk inkremental (<em>velocity form</em>) juga mudah diinisialisasi untuk transisi mulus.</p>
  <h4>Contoh & latihan</h4>
  <p>Tuliskan persamaan beda untuk suku turunan terfilter menggunakan Euler mundur dengan filter <em>τ_f = 2 ms</em> dan <em>T_s = 0,5 ms</em>. Latihan: bandingkan akurasi fasa Tustin vs Euler pada <em>f = f_s / 10</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan tabel lengkap transformasi-<em>z</em> tidak diulang secara teoritis panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk implementasi anti-windup Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor pengali <em>T_s</em> pada suku integral atau pembagi <em>T_s</em> pada suku turunan saat mengganti frekuensi pencuplikan.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan Frekuensi Cuplik dan Hubungannya terhadap Bandwidth</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan laju cuplik <em>f_s</em> yang memadai untuk tiap kalang servo tanpa membebani prosesor secara sia-sia.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Nyquist sebagai batas mutlak sinyal vs aturan kontrol waktu nyata yang jauh lebih ketat; akibat mencuplik terlalu lambat terhadap penggerusan margin fasa oleh <em>Zero-Order Hold</em> (ZOH).</p>
  <h4>Definisi & notasi</h4>
  <p>Aturan desain servo: <em>f_s ≥ (10–20) × f_bw</em> (Ellis: 10× minimum, 20–30× ideal untuk respons tajam) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Agar kalang kecepatan berbandwidth 100 Hz memiliki respons mulus dengan keterlambatan minimal, laju cuplik yang dianjurkan adalah 1–2 kHz (<em>T_s = 0,5–1,0 ms</em>). Kalang arus 1 kHz umumnya dicuplik 10–20 kHz.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika DSP menjalankan kalang posisi pada <em>T_s = 2 ms</em> (500 Hz), berapa batas atas praktis bandwidth posisi menurut aturan 10×–20×? (25–50 Hz). Latihan: evaluasi beban CPU bila <em>f_s</em> digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi instruksi assembly atau DMA prosesor spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan angka pemisahan skala waktu kaskade di Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan aturan Nyquist 2× bandwidth sehingga sistem tampak tidak stabil meski tidak terjadi <em>aliasing</em> murni.</p>
  </details>

  <details>
  <summary><h3>D. Sumber Keterlambatan Digital (ZOH, Komputasi, Encoder) dan Margin Fasa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan seluruh keterlambatan waktu dalam satu siklus kendali dan mengonversinya menjadi kehilangan margin fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Kontribusi <em>Zero-Order Hold</em> sebesar <em>0,5 T_s</em>; waktu komputasi prosesor antara pembacaan sensor dan pembaruan PWM (<em>0,5–1,0 T_s</em>); latensi komunikasi encoder serial dan filter masukan.</p>
  <h4>Definisi & notasi</h4>
  <p>Total tunda <em>t_d = t_enc + t_comp + 0,5 T_s + t_pwm</em>; kehilangan fasa pada frekuensi silang <em>ω_gc</em> adalah <em>Δφ = −ω_gc · t_d × (180°/π)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika total tunda <em>t_d = 1,2 ms</em> dan frekuensi silang kalang kecepatan <em>f_gc = 80 Hz</em> (<em>ω_gc = 502,7 rad/s</em>), margin fasa yang hilang adalah <em>502,7 × 0,0012 × 57,3° = 34,6°</em> — sangat signifikan!</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung batas maksimum tunda <em>t_d</em> bila kehilangan fasa di <em>f_gc = 120 Hz</em> tidak boleh melebihi 15° (<em>347 μs</em>). Latihan: identifikasi bagian mana yang paling mudah dipangkas pada sistem nyata.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterlambatan jaringan EtherCAT multi-sumbu disinggung di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan utama analisis diagram Bode pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penundaan satu siklus penuh PWM dan komputasi saat menyusun simulasi PID ideal kontinu.</p>
  </details>

  <details>
  <summary><h3>E. Resolusi Numerik: Fixed-Point vs Floating-Point dan Deadband Kuantisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi galat pembulatan aritmetika serta efek <em>limit cycle</em> akibat keterbatasan bit register.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan presisi <em>Q15/Q31 fixed-point</em> berkecepatan tinggi terhadap <em>IEEE 754 float32</em>; masalah <em>truncation</em> pada akumulator integral ketika <em>K_i · T_s · e</em> lebih kecil dari 1 LSB.</p>
  <h4>Definisi & notasi</h4>
  <p>Resolusi <em>Q15</em> adalah <em>2⁻¹⁵ ≈ 3,05 × 10⁻⁵</em>; batas bawah integral berhenti tumbuh jika <em>|K_i T_s e| &lt; 0,5 LSB</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika sinyal galat <em>e = 0,001</em> dikalikan <em>K_i T_s = 0,02</em>, nilainya <em>2 × 10⁻⁵</em> — terpotong menjadi nol pada register Q15 tanpa akumulator ganda (Q31), menimbulkan galat tunak permanen (<em>deadband numerik</em>).</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung ukuran langkah terkecil pada representasi <em>float32</em> sekitar nilai 1,0 (~1,19×10⁻⁷) dibanding Q15. Latihan: rancang perlindungan <em>overflow</em> saat perkalian penguatan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail arsitektur pipeline ALU mikrokontroler tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman keterbatasan sensor digital Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan register 16-bit tunggal untuk akumulator integral tanpa menyimpan sisa pecahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Anti-Windup, Filter Turunan, dan Modifikasi Struktur PID Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup celah antara rumus PID buku teks dan kinerja industri dengan menangani jenuh aktuator, lonjakan turunan, dan respons referensi langkah.</p>

  <details>
  <summary><h3>A. Fenomena Integrator Windup dan Dampaknya pada Overshoot</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengendali PI/PID menghasilkan lonjakan posisi dan waktu pulih panjang setelah aktuator mengalami saturasi.</p>
  <h4>Poin bahasan</h4>
  <p>Terus bertambahnya nilai akumulator integral saat motor sudah mentok di batas arus puncak atau tegangan bus; kebutuhan galat berlawanan tanda yang lama untuk menguras integral yang meluap.</p>
  <h4>Definisi & notasi</h4>
  <p>Saat <em>u_unsat &gt; u_max</em>, galat <em>e &gt; 0</em> terus menambah <em>∫ e dt</em> sehingga keluaran nyata tetap <em>u_max</em> namun memori internal membesar melampaui kemampuan motor [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika motor diberi perintah langkah 1.000 rpm dan dibatasi torsi 5 N·m (arus puncak), motor butuh 0,2 s untuk mencapai 1.000 rpm. Tanpa anti-windup, integral yang terkumpul selama 0,2 s tetap mendorong torsi penuh bahkan setelah kecepatan melampaui 1.000 rpm, memicu <em>overshoot</em> hingga 1.350 rpm.</p>
  <h4>Contoh & latihan</h4>
  <p>Sketsa kurva waktu <em>e(t)</em>, <em>I(t)</em>, dan <em>u(t)</em> pada sistem bersaturasi tanpa anti-windup. Latihan: jelaskan mengapa masalah ini makin parah pada mesin berinersia besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan batas arus fisik motor dari Bab 2 dan 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi teknik penjepitan dan perhitungan balik di Subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan nilai <em>K_p</em> atau <em>K_i</em> untuk mengurangi <em>overshoot</em> saturasi padahal solusinya adalah anti-windup.</p>
  </details>

  <details>
  <summary><h3>B. Teknik Conditional Integration (Clamping) dan Back-Calculation</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan dua metode anti-windup paling teruji dalam kendali servo waktu nyata.</p>
  <h4>Poin bahasan</h4>
  <p><em>Conditional integration</em> menghentikan pembaruan integral hanya ketika keluaran jenuh dan tanda galat sama dengan tanda jenuh; <em>back-calculation</em> mengumpankan balik selisih <em>u_sat − u_unsat</em> dengan penguatan <em>K_aw = 1/T_t</em> untuk meluruhkan integral secara halus.</p>
  <h4>Definisi & notasi</h4>
  <p><em>dI/dt = K_i e + (1/T_t)(u_sat − u_unsat)</em>; waktu pelacakan praktis <em>T_t ≈ √(T_i T_d)</em> (PID) atau <em>T_t ≈ T_i</em> (PI) [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>u_unsat = 18 A</em>, <em>u_sat = 12 A</em> (selisih −6 A), dan <em>T_t = 10 ms</em>, laju pengurasan akumulator seketika adalah <em>−6 / 0,01 = −600 A/s</em>, menjaga kendali tetap siap melepas saturasi begitu galat berbalik arah.</p>
  <h4>Contoh & latihan</h4>
  <p>Tuliskan logika kondisional <em>if/else</em> untuk <em>clamping</em> agar motor tetap bisa keluar dari saturasi seketika ketika tanda galat berbalik. Latihan: bandingkan kehalusan kedua metode pada gangguan sesaat.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode anti-windup kompleks berbasis optimasi kendala tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan bersama struktur batas kaskade pada Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membekukan integral setiap kali keluaran jenuh tanpa memeriksa tanda galat, sehingga sistem lambat mundur dari batas.</p>
  </details>

  <details>
  <summary><h3>C. Penguatan Turunan (D), Filter Low-Pass, dan Pencegahan Derivative Kick</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah lonjakan sinyal kontrol akibat turunan perubahan langkah referensi dan membatasi penguatan derau frekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Penyebab <em>derivative kick</em> saat nilai referensi <em>r(t)</em> melompat mendadak; arsitektur <em>derivative-on-measurement</em> (hanya menurunkan <em>−y(t)</em>); penambahan filter orde satu <em>1 / (τ_d s + 1)</em> dengan faktor <em>N = T_d / τ_d</em>.</p>
  <h4>Definisi & notasi</h4>
  <p><em>U_d(s) = −K_p · [T_d s / (1 + (T_d/N) s)] · Y(s)</em>; rentang tipikal industri <em>N = 8–20</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada <em>T_d = 4 ms</em> dan <em>N = 10</em>, penguatan turunan dibatasi pada frekuensi tinggi sebesar 10× dibanding frekuensi sudut <em>1/T_d</em>, mencegah amplifikasi derau kuantisasi encoder yang bisa memanaskan motor dan menimbulkan bunyi desis.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung frekuensi sudut kutub filter turunan bila <em>T_d = 5 ms</em> dan <em>N = 10</em> (<em>f_c = 1 / (2π × 0,0005) ≈ 318 Hz</em>). Latihan: bandingkan arus puncak sesaat antara D-pada-galat vs D-pada-pengukuran untuk langkah 10°.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator turunan non-linier berbasis <em>high-gain observer</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan filter kecepatan Bab 5.D dan modifikasi struktur PI-D/I-PD pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan mentah <em>(e[k] − e[k−1]) / T_s</em> tanpa filter sehingga keluaran arus servo bergetar keras.</p>
  </details>

  <details>
  <summary><h3>D. Struktur Dua Derajat Kebebasan (2-DOF): PI-D, I-PD, dan Setpoint Weighting</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan respons pelacakan perintah (<em>setpoint tracking</em>) dari respons penolakan gangguan (<em>disturbance rejection</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan PID 1-DOF yang memberi <em>overshoot</em> tinggi saat disetel agresif untuk gangguan; penggunaan bobot referensi <em>b</em> pada suku proporsional dan <em>c = 0</em> pada turunan untuk memuluskan respons tangga.</p>
  <h4>Definisi & notasi</h4>
  <p><em>U(s) = K_p [ (b R(s) − Y(s)) + (1/(T_i s))(R(s) − Y(s)) + (T_d s / (1 + T_d s/N))(c R(s) − Y(s)) ]</em>; I-PD diperoleh saat <em>b = 0, c = 0</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan menurunkan bobot <em>b</em> dari 1,0 ke 0,4, lonjakan arus awal saat terjadi perintah langkah turun 60%, sementara kemampuan kalang menahan perubahan torsi gangguan beban tetap utuh 100%.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan nilai <em>b</em> dan <em>c</em> untuk menghasilkan topologi klasik PI-D (<em>b = 1, c = 0</em>). Latihan: kapan I-PD lebih dipilih daripada PI standar pada penggerak kecepatan berinersia tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis H-infinity 2-DOF berada di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan pada penambahan umpan maju di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan bobot referensi <em>b</em> turut mengubah kestabilan kutub kalang tertutup (padahal hanya menggeser <em>zero</em>).</p>
  </details>

  <details>
  <summary><h3>E. Batas Praktis Pemakaian Pengendali PID dan Kapan Perlu Struktur Tambahan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kondisi plant servo di mana PID sederhana tidak lagi memadai dan diperlukan filter tambahan atau umpan maju.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala keterbatasan PID pada beban dengan resonansi mekanis kuat, jeda waktu transportasi besar, perubahan inersia ekstrem (mis. lengan robot memanjang), atau kebutuhan sinkronisasi tanpa galat fasa.</p>
  <h4>Definisi & notasi</h4>
  <p>Indikator: rasio <em>f_res / f_bw &lt; 3</em> membutuhkan <em>notch filter</em>; variasi inersia <em>&gt; 3:1</em> membutuhkan <em>gain scheduling</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Lengan robot <em>SCARA</em> saat terlipat memiliki inersia poros pangkal 0,04 kg·m², namun saat lurus penuh melonjak ke 0,20 kg·m² (rasio 5:1). Satu set gain PID tetap akan terasa lamban saat lurus atau berosilasi saat terlipat.</p>
  <h4>Contoh & latihan</h4>
  <p>Sebutkan tiga opsi tambahan di luar PID standar untuk mengatasi: (a) resonansi 240 Hz, (b) beban gesekan berat di awal gerak, (c) jalur multi-sumbu serentak. Latihan: evaluasi masing-masing dampaknya pada waktu komputasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol adaptif penuh (MRAC) tidak dirinci implementasinya.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan umpan maju (Bab 10) serta penangan resonansi mekanis (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus mencari kombinasi angka PID ajaib untuk memaksa sistem beresonansi keras menjadi tenang tanpa filter atau perbaikan mekanis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Umpan Maju (Feed-Forward) untuk Kecepatan, Percepatan, dan Gravitasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara memangkas galat pelacakan dinamis mendekati nol tanpa menaikkan penguatan umpan balik yang dapat merusak margin kestabilan.</p>

  <details>
  <summary><h3>A. Prinsip Umpan Maju Berbasis Model Invers dan Sifat Kestabilannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peran umpan maju terhadap umpan balik serta mengapa umpan maju tidak mengubah kutub kalang tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Umpan maju bertindak proaktif berdasarkan perintah referensi sebelum galat sempat muncul; umpan balik hanya merespons sisa galat model dan gangguan eksternal; keunggulan bebas risiko ketidakstabilan internal selama model terukur baik.</p>
  <h4>Definisi & notasi</h4>
  <p><em>U(s) = C(s)(R(s) − Y(s)) + F(s) R(s)</em>; jika <em>F(s) = G⁻¹(s)</em> ideal, maka <em>Y(s)/R(s) = 1</em> terlepas dari nilai <em>C(s)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Bila umpan maju kecepatan disetel 90% akurat, umpan balik hanya perlu mengoreksi sisa galat 10%. Akibatnya <em>following error</em> turun menjadi sepersepuluh tanpa mendorong frekuensi silang kalang lebih dekat ke batas ketidakstabilan.</p>
  <h4>Contoh & latihan</h4>
  <p>Buktikan secara aljabar bahwa fungsi penyebut <em>1 + C(s)G(s)</em> pada respons tertutup tidak berubah ketika blok paralel <em>F(s)</em> ditambahkan. Latihan: jelaskan bahaya saat perintah referensi mengandung lonjakan diskrit ke dalam <em>F(s)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pembelajaran iteratif berulang (ILC) lintas siklus penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung memanfaatkan profil gerak halus dari Bab 15 agar sinyal turunan tidak berisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap umpan maju bisa menggantikan seluruh umpan balik sehingga gangguan torsi tak terduga tetap bisa ditahan.</p>
  </details>

  <details>
  <summary><h3>B. Umpan Maju Kecepatan (Velocity Feed-Forward) pada Kalang Posisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar pengurangan galat mengikuti pada gerak kecepatan konstan akibat <em>VFF</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Injeksi langsung turunan posisi referensi <em>ω_ff = K_vff · dθ_ref/dt</em> ke masukan kalang kecepatan; kalibrasi rentang aman <em>K_vff = 0,85–1,00</em> untuk mencegah <em>overshoot</em> berlebih saat referensi mendadak melambat.</p>
  <h4>Definisi & notasi</h4>
  <p>Dengan <em>VFF</em>, galat mengikuti kecepatan konstan <em>e_ss = (1 − K_vff) · v / K_pp</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada <em>v = 200 mm/s</em> dan <em>K_pp = 50 s⁻¹</em>, tanpa VFF galat mengikuti adalah 4,0 mm. Dengan <em>K_vff = 0,95</em>, galat langsung menyusut menjadi <em>0,05 × 4,0 = 0,20 mm</em> tanpa menyentuh penguatan <em>K_pp</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung penguatan posisi <em>K_pp</em> yang diperlukan tanpa VFF agar menyamai galat 0,20 mm pada contoh di atas (<em>1.000 s⁻¹</em> — hampir mustahil stabil!). Latihan: dampak VFF 1,05 pada respons deselerasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi spline CNC multi-sumbu tingkat perangkat lunak CAM.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke kalang posisi P di Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan <em>VFF = 100%</em> pada perintah posisi langkah mentah yang belum dilewatkan ke generator profil gerak.</p>
  </details>

  <details>
  <summary><h3>C. Umpan Maju Percepatan/Torsi (Acceleration Feed-Forward)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung torsi dan arus perintah awal yang harus diinjeksikan untuk mempercepat inersia rotor dan beban tanpa menunggu galat kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan hubungan dinamika <em>T_ff = J_total · α_ref</em> sehingga arus sudah tersedia tepat saat fase akselerasi dimulai; pentingnya penalaan <em>J_total</em> yang realistis agar tidak memicu sentakan.</p>
  <h4>Definisi & notasi</h4>
  <p><em>i_ff = K_aff · (J_total / K_t) · (d²θ_ref / dt²)</em>; satuan <em>J_total</em> dalam kg·m² dan <em>α_ref</em> dalam rad/s² [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>J_total = 0,002 kg·m²</em>, <em>K_t = 0,5 N·m/A</em>, dan percepatan profil <em>α_ref = 500 rad/s²</em>, maka arus umpan maju instan adalah <em>(0,002 / 0,5) × 500 = 2,0 A</em> (torsi 1,0 N·m). Seluruh akselerasi tertangani sebelum galat kecepatan muncul.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>i_ff</em> bila percepatan profil naik menjadi 1.200 rad/s² (4,8 A) dan cek margin terhadap arus puncak drive 10 A. Latihan: efek kesalahan nilai <em>J_total</em> sebesar +30% pada lonjakan akhir akselerasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dinamika gaya sentrifugal/Coriolis robot multi-lengan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci penyetelan lintasan sinkron multi-sumbu pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan inersia girboks dan beban saat memasukkan nilai <em>J_total</em> ke blok umpan maju percepatan.</p>
  </details>

  <details>
  <summary><h3>D. Kompensasi Torsi Gravitasi dan Gesekan Statis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang suku bias statis untuk sumbu vertikal dan lengan berputar serta kompensasi gesekan Coulomb.</p>
  <h4>Poin bahasan</h4>
  <p>Torsi beban konstan pada sumbu Z vertikal (<em>T_g = m·g·lead / 2π·η</em>); beban berubah sinusoidal pada lengan artikulasi (<em>T_g(θ) = m·g·L_cm cos θ</em>); kompensasi gesekan arah gerak untuk menekan jeda pembalikan kuadran.</p>
  <h4>Definisi & notasi</h4>
  <p><em>T_bias = T_g(θ) + T_c · tanh(ω_ref / ω_0)</em>; fungsi <em>tanh</em> menghaluskan perpindahan tanda di dekat kecepatan nol [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Sumbu Z sekrup bola berulir 10 mm/putaran, efisiensi 0,9, mengangkat massa 20 kg membutuhkan torsi penahan gravitasi <em>T_g = (20 × 9,81 × 0,01) / (2π × 0,9) = 0,347 N·m</em>. Tanpa bias ini, sumbu akan melorot sesaat setiap kali rem mekanis dilepas.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung torsi gravitasi maksimum pada lengan robot sepanjang 0,6 m dengan massa ujung 5 kg di posisi mendatar (29,43 N·m). Latihan: gambarkan akibat pemakaian fungsi <em>sgn(ω)</em> kasar vs <em>tanh</em> di kecepatan rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Rem penahan mekanis darurat saat daya mati dibahas terpisah di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Meredam masalah <em>stick-slip</em> yang diidentifikasi pada Bab 3.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan integral PID semata untuk menahan beban vertikal saat pelepas rem sehingga sumbu melorot puluhan milimeter.</p>
  </details>

  <details>
  <summary><h3>E. Penyelarasan Waktu (Command Delay Matching) pada Umpan Maju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan tunda waktu antara jalur umpan maju dan respons aktual plant untuk menghindari lonjakan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Karena konverter daya dan filter membutuhkan beberapa siklus tunda untuk merespons, injeksi umpan maju yang terlalu awal menyebabkan respons mendahului referensi; teknik penambahan tunda penyesuaian pada jalur referensi posisi utama.</p>
  <h4>Definisi & notasi</h4>
  <p>Waktu tunda referensi <em>t_match ≈ t_delay,curr + 0,5 T_s</em> sehingga galat <em>e(t) = r(t − t_match) − y(t)</em> tetap nol selama transien [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Bila kalang arus berbandwidth 500 Hz (tunda ekivalen ~0,32 ms), menunda perbandingan referensi utama sebesar 1–2 siklus kendali 250 μs menyamakan fasa antara arus aktual dan lintasan perintah sehingga osilasi transisi berkurang drastis.</p>
  <h4>Contoh & latihan</h4>
  <p>Latihan analisis: jelaskan tanda galat posisi (positif atau negatif) pada awal akselerasi apabila <em>VFF</em> melaju lebih cepat 1 ms dibanding respons nyata motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi detail antrean buffer FIFO tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori tunda Bab 8.D dengan kinerja presisi Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat lonjakan awal akibat ketidakcocokan tunda lalu menaikkan filter derau yang justru memperbesar keterlambatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Mode Operasi Servo: Posisi, Kecepatan, Torsi, dan Profil CiA 402</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mode kerja fundamental motor servo beserta standarisasi profil gerak dan mesin keadaan menurut IEC 61800-7-201 (CiA 402).</p>

  <details>
  <summary><h3>A. Mode Posisi (Position Mode): Step-Dir vs Profil Internal (PP) vs CSP</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan antarmuka pulsa arah konvensional, mode posisi profil internal, dan mode sinkron siklik EtherCAT.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal pulsa dan arah (<em>Step/Dir</em>) untuk penggantian sistem lama tanpa umpan balik status kaya; <em>Profile Position</em> (PP, objek 0x6060 = 1) di mana drive membangkitkan lintasan sendiri; <em>Cyclic Synchronous Position</em> (CSP, 0x6060 = 8) di mana kontroler induk mengirim titik lintasan per siklus.</p>
  <h4>Definisi & notasi</h4>
  <p>Rujukan standar IEC 61800-7 (CiA 402): objek <em>Modes of Operation</em> 0x6060 dan <em>Display</em> 0x6061 [S1].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada sistem <em>pick-and-place</em> tiga sumbu terkoordinasi, mode CSP memungkinkan kontroler utama menghitung lintasan lengkung bersama setiap 1 ms sehingga interpolasi melengkung tidak meleset meski terjadi perubahan kecepatan.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan mode paling tepat untuk dua kasus: (a) pengindeks satu sumbu point-to-point sederhana (PP); (b) lengan robot 6-DOF sinkron (CSP). Latihan: sebutkan kerugian ketiadaan pembacaan torsi nyata pada sinyal <em>Step/Dir</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas instalasi kabel RJ45/IP address EtherCAT pabrikan (Bidang 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan industri langsung bagi struktur kaskade Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai mode PP tanpa sinkronisasi untuk tugas pemotongan kontur dua sumbu yang mensyaratkan lintasan lengkung serempak.</p>
  </details>

  <details>
  <summary><h3>B. Mode Kecepatan (Velocity Mode): Analog ±10 V vs PV vs CSV</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan karakteristik kendali kecepatan servo dan kegunaannya pada konveyor, penggulung, atau spindel.</p>
  <h4>Poin bahasan</h4>
  <p>Perintah tegangan analog ±10 V yang rentan pergeseran offset nol dan derau kabel; <em>Profile Velocity</em> (PV, 0x6060 = 3) dengan tanjakan internal; <em>Cyclic Synchronous Velocity</em> (CSV, 0x6060 = 9) dengan target kecepatan 0x60FF tiap siklus.</p>
  <h4>Definisi & notasi</h4>
  <p>Pada analog ±10 V: <em>ω_ref = (V_in / 10) × ω_max</em>; galat offset 5 mV menyumbang drift <em>0,05% × ω_max</em> (mis. 1,5 rpm pada motor 3.000 rpm) [S1][S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Sebuah konveyor pemindai optik membutuhkan kestabilan kecepatan 0,1% tanpa fluktuasi offset tegangan; penggunaan mode CSV digital via fieldbus meniadakan masalah pergeseran suhu penguat analog dan memudahkan pemantauan arus.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung simpangan kecepatan akibat derau 20 mV pada perintah ±10 V untuk rentang 0–4.000 rpm (8 rpm). Latihan: kapan mode PV cukup dibandingkan CSV?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian penguat operasional analog eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman penalaan kalang kecepatan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi <em>analog offset</em> sehingga poros terus merayap lambat meski perintah bernilai nol.</p>
  </details>

  <details>
  <summary><h3>C. Mode Torsi/Arus (Torque Mode): PT vs CST dan Risiko Laju Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan mode kendali torsi untuk aplikasi penggulung tegangan, penekan gaya, dan kepatuhan robot.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan langsung target torsi 0x6071 terhadap arus <em>i_q</em>; <em>Profile Torque</em> (PT) vs <em>Cyclic Synchronous Torque</em> (CST, 0x6060 = 10); bahaya percepatan tak terkendali (<em>runaway</em>) saat material putus atau beban mendadak hilang.</p>
  <h4>Definisi & notasi</h4>
  <p><em>T_cmd = (target_permille / 1.000) × T_rated</em>; wajib menyetel batas kecepatan pengaman <em>|ω| ≤ ω_limit</em> [S1][S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada mesin penggulung film plastik dengan diameter gulungan 0,2 m yang menuntut tegangan tarik 50 N, torsi target adalah <em>50 × 0,1 = 5,0 N·m</em>. Batas kecepatan diaktifkan di 110% kecepatan lini agar gulungan tidak meledak saat film putus.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung torsi target jika gaya tekan 120 N bekerja lewat sekrup bola berulir 5 mm/putaran efisiensi 0,85 (<em>0,112 N·m</em>). Latihan: rancang strategi pemantauan kesalahan jika beban tiba-tiba hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol impedansi penuh multi-sendi robotika kolaboratif disinggung di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan perlindungan batas arus pada Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan mode torsi tanpa menetapkan batas kecepatan atas di dalam pengendali servo.</p>
  </details>

  <details>
  <summary><h3>D. Mesin Keadaan (State Machine) CiA 402: Controlword dan Statusword</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri urutan transisi keadaan yang aman sebelum motor diizinkan menghasilkan torsi aktif.</p>
  <h4>Poin bahasan</h4>
  <p>Tahapan keadaan baku: <em>Not Ready to Switch On → Switch On Disabled → Ready to Switch On → Switched On → Operation Enabled</em> serta kondisi <em>Quick Stop Active</em> dan <em>Fault</em>; kendali lewat bit <em>Controlword</em> (0x6040) dan pemantauan lewat <em>Statusword</em> (0x6041).</p>
  <h4>Definisi & notasi</h4>
  <p>Transisi standar: 0x06 (Shutdown) → 0x07 (Switch On) → 0x0F (Enable Operation); perlambatan <em>Quick Stop</em> diatur di objek 0x6085 [S1].</p>
  <h4>Rumus & prosedur</h4>
  <p>Untuk membangkitkan gerak pada penggerak yang baru menyala (<em>Switch On Disabled</em>), pengendali induk harus mengirim 0x06, memverifikasi bit status <em>Ready to Switch On</em>, mengirim 0x07, lalu 0x0F. Mengirim 0x0F langsung dari awal akan ditolak mesin keadaan.</p>
  <h4>Contoh & latihan</h4>
  <p>Tuliskan langkah pemulihan setelah terjadi <em>Fault</em> menggunakan bit <em>Fault Reset</em> (transisi 0→1 pada bit 7 Controlword) sebelum kembali ke <em>Operation Enabled</em>. Latihan: bedakan <em>Disable Voltage</em> vs <em>Quick Stop</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kode pemrograman stack EtherCAT SOEM/TwinCAT tidak disertakan baris demi baris.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani sinyal izin gerak dengan sistem keselamatan STO di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal <em>Fault Reset</em> tertahan di logika 1 terus-menerus sehingga proteksi tidak dapat melakukan reset pada gangguan baru.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur Homing (Objek 0x6060 = 6) dan Referensi Koordinat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode <em>homing</em> standar sesuai jenis sensor batas, pulsa indeks encoder, atau deteksi torsi batas mekanis.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan pencarian titik nol setiap daya menyala pada encoder inkremental vs hanya sekali pada encoder absolut; 35 metode baku CiA 402 (objek 0x6098) serta kecepatan cari cepat dan pelan (0x6099); keamanan torsi saat <em>homing</em> ke stopper keras.</p>
  <h4>Definisi & notasi</h4>
  <p>Objek 0x6098 (<em>Homing Method</em> 1–35), 0x6099:01 (<em>search speed</em>), 0x6099:02 (<em>zero speed</em>) [S1].</p>
  <h4>Rumus & prosedur</h4>
  <p>Metode berbasis sakelar <em>home</em> lalu melacak pulsa indeks Z encoder menghasilkan akurasi nol jauh lebih baik (~±0,01°) dibanding hanya menghentikan motor di tepi sakelar induktif yang bisa bergeser ±0,5 mm akibat variasi suhu.</p>
  <h4>Contoh & latihan</h4>
  <p>Bandingkan risiko keausan mekanis <em>homing</em> ke <em>hard stop</em> berbatas torsi 25% terhadap metode sensor optik non-kontak. Latihan: tentukan urutan <em>homing</em> sumbu Z dan X/Y agar alat tidak bertabrakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi kinematic frame lengan robot di ruang kerja 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat fisik encoder inkremental dan absolut dari Bab 4.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaksanakan <em>homing</em> berkecepatan tinggi langsung menuju sakelar ujung sehingga sumbu menabrak batas mekanis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Respons Transien, Kestabilan Kalang Tertutup, dan Analisis Frekuensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan alat ukur kuantitatif domain waktu dan frekuensi untuk memastikan motor servo bergerak cepat, teredam baik, dan tahan terhadap perubahan parameter.</p>

  <details>
  <summary><h3>A. Metrik Domain Waktu: Waktu Naik, Overshoot, Waktu Penetapan, dan Galat Tunak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca respons langkah servo dan mengaitkan bentuk gelombangnya dengan rasio redaman <em>ζ</em> dan frekuensi alami <em>ω_n</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi baku waktu naik <em>t_r</em> (10%→90%), lonjakan maksimum <em>%OS</em>, waktu penetapan <em>t_s</em> (pita ±2%), serta galat keadaan tunak <em>e_ss</em>; kompromi alami antara kecepatan tanggap dan ketenangan gerak.</p>
  <h4>Definisi & notasi</h4>
  <p>Orde dua standar: <em>%OS = 100 · exp(−ζπ / √(1−ζ²))</em>; <em>t_s(2%) ≈ 4 / (ζ ω_n)</em> [S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Untuk target lonjakan <em>%OS ≤ 5%</em>, nilai <em>ζ</em> minimal sekitar 0,69. Pada <em>ω_n = 100 rad/s</em>, waktu penetapan 2% adalah <em>t_s ≈ 4 / 69 ≈ 58 ms</em>. Jika <em>ζ</em> diturunkan ke 0,4 agar terasa lebih cepat, <em>%OS</em> melompat ke 25,4%.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>%OS</em> jika sistem memiliki <em>ζ = 0,707</em> (4,33%) dan tentukan <em>ω_n</em> yang dibutuhkan agar <em>t_s(2%) ≤ 40 ms</em> (141,4 rad/s). Latihan: mengapa servo presisi pemotong laser lebih memilih <em>ζ ≥ 0,85</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan aljabar lengkap respons impuls sistem orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi target terukur bagi prosedur penalaan di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai mutu servo hanya dari seberapa cepat waktu naik tanpa membatasi <em>overshoot</em> dan dering sisa.</p>
  </details>

  <details>
  <summary><h3>B. Uji Kestabilan Routh–Hurwitz dan Peta Kutub–Nol (Pole-Zero)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kestabilan mutlak sistem servo dari letak kutub persamaan karakteristik di bidang kompleks-<em>s</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat semua kutub berada di setengah bidang kiri (<em>Re(s) &lt; 0</em>); pengaruh jarak kutub dari sumbu imajiner terhadap laju peluruhan; dampak penambahan integrator atau kutub filter terhadap gerak lokus akar (<em>root locus</em>).</p>
  <h4>Definisi & notasi</h4>
  <p>Polinom orde tiga <em>a_3 s³ + a_2 s² + a_1 s + a_0 = 0</em> stabil bila seluruh koefisien positif dan <em>a_2 a_1 &gt; a_3 a_0</em> [S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada kalang posisi orde tiga dengan <em>a_3 = 1, a_2 = 100, a_1 = 2.000</em>, batas penguatan maksimum <em>a_0 = K_max</em> agar tidak berosilasi tak teredam adalah <em>100 × 2.000 = 200.000</em>. Menempatkan operasi di 20–30% nilai ini memberi margin stabilitas lega.</p>
  <h4>Contoh & latihan</h4>
  <p>Periksa apakah sistem dengan penyebut <em>s³ + 12s² + 40s + 600</em> stabil (<em>12 × 40 = 480 &lt; 600</em> → TIDAK STABIL). Latihan: identifikasi lokasi kutub pasangan imajiner saat berada di batas kestabilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria Jury diskrit kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar analitis sebelum analisis grafis diagram Bode di Subbab C–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa tanda positif semua koefisien polinom orde tiga tanpa menguji syarat perkalian silang Routh.</p>
  </details>

  <details>
  <summary><h3>C. Diagram Bode Kalang Terbuka dan Pengukuran Gain/Phase Margin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva magnitudo dan fasa kalang terbuka untuk mengukur jarak sistem dari ketidakstabilan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi frekuensi silang penguatan <em>f_gc</em> (saat <em>|L(jω)| = 0 dB</em>) dan frekuensi silang fasa <em>f_pc</em> (saat <em>∠L(jω) = −180°</em>); arti fisik <em>Gain Margin</em> (GM) dan <em>Phase Margin</em> (PM) pada ketahanan terhadap keterlambatan dan variasi beban.</p>
  <h4>Definisi & notasi</h4>
  <p><em>PM = 180° + ∠L(jω_gc)</em>; <em>GM = −20 log₁₀ |L(jω_pc)|</em> dB; standar aman industri servo: <em>PM = 45°–65°</em>, <em>GM ≥ 6–12 dB</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika pada <em>f_gc = 100 Hz</em> fasa kalang terbuka adalah −125°, maka <em>PM = 55°</em> (kokoh dan teredam baik). Bila ada tunda tambahan 0,5 ms (mengurangi fasa 18° pada 100 Hz), <em>PM</em> menyusut menjadi 37° dan mulai tampak <em>overshoot</em> nyata.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung batas atas penambahan tunda waktu (dalam ms) agar sistem dengan <em>f_gc = 150 Hz</em> dan <em>PM = 60°</em> masih mempertahankan <em>PM ≥ 40°</em> (<em>20° / (360° × 150) ≈ 0,37 ms</em>). Latihan: tafsirkan kondisi <em>GM = 3 dB</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuatan kurva Nyquist multi-lingkar tidak menjadi prioritas utama.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan anggaran keterlambatan digital Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai <em>GM</em> yang tinggi sebagai jaminan stabilitas penuh meski <em>PM</em> jatuh di bawah 25°.</p>
  </details>

  <details>
  <summary><h3>D. Bandwidth Kalang Tertutup, Puncak Resonansi M_p, dan Hubungannya ke PM</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan grafik respons frekuensi kalang tertutup untuk mengetahui seberapa cepat sistem mengikuti perintah dan seberapa tinggi puncak deringnya.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi potong −3 dB sebagai ukuran bandwidth; puncak magnitudo <em>M_p</em> yang muncul saat <em>PM</em> terlalu kecil; korelasi praktis antara <em>M_p</em> dB dan <em>%OS</em> domain waktu.</p>
  <h4>Definisi & notasi</h4>
  <p>Perkiraan praktis: <em>PM ≈ 100 ζ</em> (untuk <em>ζ ≤ 0,6</em>); puncak tertutup aman <em>M_p ≤ 1,5–3 dB</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Ketika <em>PM = 30°</em>, puncak resonansi tertutup <em>M_p</em> dapat melonjak hingga +6 dB (penguatan 2×) tepat di dekat frekuensi silang, membuat suara motor berdengung tajam pada perubahan perintah periodik.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika target <em>M_p ≤ 2 dB</em>, berapa kisaran target minimum <em>PM</em> yang disarankan? (~50°–55°). Latihan: bedakan frekuensi silang terbuka <em>f_gc</em> terhadap bandwidth tertutup <em>f_bw</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas integral Bode dalam analisis kontrol optimal kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengevaluasi hasil uji <em>chirp/sine sweep</em> bangku pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka frekuensi potong terbuka dengan bandwidth tertutup pada sistem berredaman rendah.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi Sensitivitas Gangguan dan Ketahanan Terhadap Variasi Beban</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi seberapa cepat sistem memulihkan kecepatan/posisi saat mendapat tumbukan beban tiba-tiba.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi sensitivitas <em>S(s)</em> untuk penolakan gangguan dan <em>T(s)</em> untuk penolakan derau sensor; hubungan komplementer <em>S(s) + T(s) = 1</em>; batas puncak sensitivitas <em>M_s</em> sebagai indikator kekokohan menyeluruh.</p>
  <h4>Definisi & notasi</h4>
  <p><em>S(s) = 1 / [1 + L(s)]</em>; <em>T(s) = L(s) / [1 + L(s)]</em>; nilai desain aman <em>M_s = max |S(jω)| ≤ 1,6–2,0</em> (4–6 dB) [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Bila <em>M_s = 1,4</em> (sekitar 3 dB), perubahan inersia beban ±30% biasanya masih aman tanpa menggeser sistem ke ambang osilasi. Sebaliknya, bila <em>M_s = 3,5</em>, variasi kecil atau pemanasan magnet sudah cukup memicu ketidakstabilan.</p>
  <h4>Contoh & latihan</h4>
  <p>Tunjukkan bahwa <em>S(jω) + T(jω) = 1</em> mengharuskan kompromi: menekan derau sensor di frekuensi tinggi berarti membiarkan gangguan di pita tersebut kurang teredam. Latihan: kaitkan <em>M_s</em> dengan jarak minimum kurva Nyquist ke titik (−1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis μ-analysis dan H-infinity tingkat pascasarjana tidak diulas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kekokohan saat beban robot berubah posisi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha memaksa <em>|S|</em> dan <em>|T|</em> bernilai nol di frekuensi yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Identifikasi Respons Frekuensi dengan Injeksi Sinyal Chirp/PRBS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara mengukur diagram Bode plant servo nyata langsung di mesin tanpa membuka seluruh spesifikasi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip penyuntikan sinyal eksitasi kecil (<em>sine sweep</em> atau <em>PRBS</em>) ke masukan arus sementara kalang tetap tertutup demi keselamatan; pengambilan FFT pada arus perintah dan kecepatan encoder untuk memetakan resonansi mekanis tersembunyi.</p>
  <h4>Definisi & notasi</h4>
  <p>Estimasi fungsi alih empiris: <em>Ĝ(jω) = Y(jω) / U(jω)</em> atau kerapatan spektrum silang <em>S_yu(ω) / S_uu(ω)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Hasil penyapuan frekuensi 10–1.000 Hz pada sebuah meja XY sering menyingkap puncak anti-resonansi di 185 Hz dan puncak resonansi di 240 Hz akibat kelenturan kopling karet — fakta yang tidak tertera pada lembar data motor.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan syarat amplitudo injeksi sinyal uji agar cukup besar mengatasi gesekan statis namun tidak merusak girboks atau membahayakan operator. Latihan: baca sketsa puncak resonansi tajam untuk memilih frekuensi filter <em>notch</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengoperasian menu <em>auto-FFT analyzer</em> pada merek drive tertentu masuk ke Bidang 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar identifikasi frekuensi resonansi untuk Bab 14 dan pengujian Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji injeksi arus besar pada mesin tanpa pengawasan batas langkah atau tanpa menyalakan batas arus pengaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Penalaan (Tuning) Kalang Arus, Kecepatan, dan Posisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun prosedur sistematis dari kalang terdalam ke terluar, baik secara analitis berbasis parameter motor maupun penalaan manual berbasis pengamatan osiloskop.</p>

  <details>
  <summary><h3>A. Penalaan Analitis Kalang Arus Berbasis Pole-Zero Cancellation (IMC)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai awal <em>K_pc</em> dan <em>K_ic</em> kalang arus dari resistansi, induktansi, dan target bandwidth.</p>
  <h4>Poin bahasan</h4>
  <p>Penempatan <em>zero</em> pengendali PI tepat untuk meniadakan kutub listrik motor <em>−R/L</em>; konversi ke fungsi alih tertutup orde satu murni berkonstanta waktu <em>1/ω_c</em>; batas atas bandwidth akibat keterlambatan PWM.</p>
  <h4>Definisi & notasi</h4>
  <p><em>K_pc = L · ω_c</em>; <em>K_ic = R · ω_c</em>; target aman <em>f_c ≤ f_pwm / 15</em> (sehingga <em>ω_c = 2π f_c</em>) [S4][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Motor dengan <em>R = 1,5 Ω</em>, <em>L = 3,0 mH</em> pada <em>f_pwm = 16 kHz</em> ditargetkan <em>f_c = 800 Hz</em> (<em>ω_c = 5.027 rad/s</em>). Didapat <em>K_pc = 15,08 V/A</em> dan <em>K_ic = 7.540 V/(A·s)</em>, menghasilkan waktu naik arus ~0,44 ms.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>K_pc</em> dan <em>K_ic</em> untuk target <em>f_c = 500 Hz</em> pada motor <em>R = 2,0 Ω, L = 5,0 mH</em> (<em>15,71 V/A</em> dan <em>6.283 V/(A·s)</em>). Latihan: mengapa induktansi aktual yang turun saat jenuh magnetik sedikit mempercepat atau merusak margin?</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi saturasi induktansi pada motor berbeban berat ekstrem ditangani lewat tabel karakteristik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama sebelum menala kalang kecepatan di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendorong target <em>f_c</em> terlalu dekat dengan <em>f_pwm</em> tanpa memperhitungkan tunda 1–1,5 siklus inverter.</p>
  </details>

  <details>
  <summary><h3>B. Penalaan Kalang Kecepatan PI Berdasarkan Bandwidth dan Faktor Redaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai <em>K_pv</em> dan <em>K_iv</em> yang seimbang antara kecepatan tanggap dan ketahanan gangguan torsi.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan penguatan proporsional kecepatan terhadap inersia total dan bandwidth target; pemilihan waktu integral <em>T_i</em> menggunakan aturan rasio redaman (mis. <em>4 / ω_bw</em>) atau metode <em>symmetrical optimum</em>; efek <em>K_iv</em> berlebih terhadap ayunan kecepatan.</p>
  <h4>Definisi & notasi</h4>
  <p><em>K_pv = (J_total · ω_bw,v) / K_t</em> (satuan A·s/rad); <em>T_i = 4 / ω_bw,v</em> → <em>K_iv = K_pv / T_i</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>J_total = 0,001 kg·m²</em>, <em>K_t = 0,5 N·m/A</em>, dan target <em>f_bw,v = 80 Hz</em> (<em>ω_bw,v = 502,7 rad/s</em>): didapat <em>K_pv = 1,005 A·s/rad</em>, <em>T_i = 7,96 ms</em>, dan <em>K_iv = 126,3 A/rad</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>K_pv</em> dan <em>T_i</em> apabila beban inersia berlipat menjadi <em>J_total = 0,003 kg·m²</em> pada target <em>f_bw,v = 60 Hz</em> (<em>K_pv = 2,26 A·s/rad, T_i = 10,6 ms</em>). Latihan: verifikasi apakah rasio <em>f_curr / f_vel</em> tetap ≥ 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tombol <em>one-touch auto-tune</em> vendor drive tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Didasarkan pada model inersia Bab 3 dan rasio kaskade Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan <em>K_iv</em> terlalu tinggi pada mesin berinersia ringan hingga muncul osilasi lambat 2–5 Hz.</p>
  </details>

  <details>
  <summary><h3>C. Penalaan Kalang Posisi P dan Penambahan Umpan Maju</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai penguatan posisi <em>K_pp</em> secara aman tanpa memicu <em>overshoot</em> berulang atau dering mekanis.</p>
  <h4>Poin bahasan</h4>
  <p>Rela penguatan <em>K_pp</em> terhadap bandwidth kalang kecepatan; aturan praktis agar kalang posisi teredam kritis tanpa <em>overshoot</em> (<em>K_pp ≤ ω_bw,v / 4</em>); integrasi bertahap umpan maju kecepatan setelah <em>K_pp</em> stabil.</p>
  <h4>Definisi & notasi</h4>
  <p>Target tanpa overshoot: <em>K_pp ≈ ω_bw,v / 4</em> (atau dalam Hz, <em>f_pos ≈ f_vel / 4</em>) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika kalang kecepatan sudah stabil di <em>f_bw,v = 80 Hz</em> (<em>502,7 rad/s</em>), nilai awal aman <em>K_pp</em> adalah ~<em>125 s⁻¹</em> (setara <em>f_pos ≈ 20 Hz</em>). Pada laju 100 mm/s, galat mengikuti awal 0,8 mm lalu langsung ditekan ke &lt; 0,05 mm oleh <em>VFF</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan <em>K_pp</em> maksimum yang direkomendasikan bila bandwidth kecepatan hanya 32 Hz (<em>50,3 s⁻¹</em>). Latihan: catat dampak visual ketika <em>K_pp</em> dinaikkan melampaui <em>ω_bw,v / 2</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penalaan sistem <em>dual-loop</em> (skala linear) memerlukan kehati-hatian ekstra pada <em>backlash</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai penalaan tiga kalang Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengompensasi galat lintasan murni dengan menaikkan <em>K_pp</em> tanpa mengaktifkan umpan maju.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur Penalaan Manual Langkah-demi-Langkah di Bangku Uji</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan urutan penalaan manual aman memakai sinyal uji persegi kecil dan pemantauan grafik arus/kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah 1: verifikasi arah umpan balik dan batas arus aman; Langkah 2: aktifkan <em>K_pv</em> saja dengan <em>K_iv = 0</em> lalu naikkan sampai muncul dering ringan, lalu turunkan ke 60–70%; Langkah 3: aktifkan <em>K_iv</em>; Langkah 4: aktifkan <em>K_pp</em> dan umpan maju.</p>
  <h4>Definisi & notasi</h4>
  <p>Aturan uji aman: amplitudo langkah kecepatan uji awal ≤ 5–10% kecepatan nominal dengan batas torsi ≤ 50% [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pengujian langkah kecil ±100 rpm menghindari kejenuhan arus sehingga bentuk gelombang yang tampil pada osiloskop/scope perangkat lunak benar-benar mencerminkan dinamika linier sistem, bukan sifat saturasi drive.</p>
  <h4>Contoh & latihan</h4>
  <p>Susun daftar periksa 5 poin keselamatan sebelum mulai memutus mode pasif ke <em>Operation Enabled</em> pada penalaan pertama kali. Latihan: gejala apa yang harus membuat Anda langsung mematikan tombol <em>enable</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan manual keselamatan mesin pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke prosedur evaluasi bangku pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan uji langkah 0 → 3.000 rpm tanpa melihat stabilitas sistem pada sinyal uji kecil terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Auto-Tuning vs Penalaan Manual dan Evaluasi Kriteria Ziegler–Nichols</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelebihan dan kelemahan metode penalaan otomatis serta alasan mengapa Ziegler–Nichols klasik terlalu agresif bagi servo presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>auto-tuning</em> berbasis identifikasi inersia (<em>inertia estimation</em>); keterbatasan aturan klasik Ziegler–Nichols (redaman 1/4 yang memberi <em>%OS</em> ~40%–50%); kapan insinyur wajib mengambil alih penalaan manual.</p>
  <h4>Definisi & notasi</h4>
  <p>Ziegler–Nichols menghasilkan <em>overshoot</em> tinggi; penalaan servo presisi mengutamakan <em>SIMC/IMC</em> atau penempatan kutub <em>ζ ≥ 0,7</em> [S4][S6].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada mesin pemotong kertas atau lengan robot yang tidak boleh menabrak produk, <em>overshoot</em> 40% dari aturan Ziegler–Nichols tidak dapat diterima; target harus diubah ke <em>%OS ≤ 2–5%</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Bandingkan estimasi <em>K_pv</em> antara sistem dengan auto-tune pada beban tanpa gesekan vs mesin berpenggerak sabuk karet yang melentur. Latihan: mengapa auto-tuning gagal jika beban bergoyang di tengah proses identifikasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma <em>deep reinforcement learning tuning</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju analisis kepatuhan mekanis dan peredaman resonansi di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan hasil <em>auto-tuning</em> dioperasikan penuh pada produksi tanpa mengevaluasi suara getaran dan lonjakan arus di osiloskop.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Rasio Inersia, Kepatuhan Mekanis, dan Peredaman Resonansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas interaksi mekanis antara motor servo dan beban nyata termasuk rasio inersia, model dua massa elastis, frekuensi resonansi–antiresonansi, serta penyetelan filter <em>notch</em>.</p>

  <details>
  <summary><h3>A. Inersia Tereduksi (Reflected Inertia) dan Rasio Inersia Mekanis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung inersia beban yang dirasakan poros motor melewati girboks, sabuk, atau sekrup bola serta menilai tingkat kekakuannya.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi inersia kuadratik terhadap rasio reduksi transmisi <em>N</em>; peran rasio <em>R_J = J_load,ref / J_motor</em> terhadap kemudahan penalaan dan kepekaan gangguan; alasan tidak memutlakkan angka 1:1 untuk semua mesin.</p>
  <h4>Definisi & notasi</h4>
  <p>Girboks: <em>J_ref = J_load / N² + J_gb</em>; sekrup bola: <em>J_ref = m · (lead / 2π)²</em>; batas praktis presisi tinggi <em>R_J ≤ 5:1</em>, otomasi umum <em>≤ 10:1</em>, dengan kekakuan tinggi bisa <em>≤ 30:1</em> [S4][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Massa 50 kg pada sekrup bola berulir 10 mm/putaran menghasilkan inersia tereduksi <em>50 × (0,01 / 2π)² = 1,267 × 10⁻⁴ kg·m²</em>. Bila inersia rotor motor <em>2,5 × 10⁻⁵ kg·m²</em>, maka rasio inersia <em>R_J ≈ 5,07:1</em> — sangat ideal untuk otomasi cepat.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung inersia tereduksi beban 0,20 kg·m² yang dihubungkan melalui girboks planet 10:1 (<em>0,002 kg·m²</em>). Latihan: mengapa menaikkan rasio girboks menurunkan torsi beban dan memperkecil rasio inersia sekaligus?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan umur bantalan L10 atau analisis tegangan roda gigi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk perhitungan kebutuhan torsi percepatan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan rasio reduksi <em>N</em> saat memindahkan inersia beban ke sisi poros motor.</p>
  </details>

  <details>
  <summary><h3>B. Model Sistem Dua Massa Elastis: Anti-Resonansi dan Resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dua frekuensi khas pada sistem motor–kopling lentur–beban dan membaca jejaknya pada diagram Bode.</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi inersia motor <em>J_m</em>, kekakuan puntir kopling <em>K_s</em>, dan inersia beban <em>J_L</em>; munculnya lembah tajam (<em>anti-resonance</em> <em>ω_a</em>) tepat sebelum puncak tajam (<em>resonance</em> <em>ω_r</em>); risiko destabilisasi ketika <em>f_r</em> terlalu dekat dengan <em>f_bw</em>.</p>
  <h4>Definisi & notasi</h4>
  <p><em>ω_a = √(K_s / J_L)</em>; <em>ω_r = √[K_s (1/J_m + 1/J_L)] = ω_a √(1 + R_J)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dengan <em>J_m = 0,0002</em>, <em>J_L = 0,0010 kg·m²</em> (<em>R_J = 5</em>), dan <em>K_s = 1.000 N·m/rad</em>: didapat <em>f_a = 159,2 Hz</em> dan <em>f_r = 159,2 × √6 = 389,8 Hz</em>. Pada sistem elastis ini, kalang kecepatan aman dirancang di bawah <em>f_a / 2 ≈ 80 Hz</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>f_a</em> dan <em>f_r</em> jika kekakuan kopling berkurang separuh menjadi <em>500 N·m/rad</em> (112,5 Hz dan 275,6 Hz). Latihan: mengapa <em>R_J</em> makin tinggi selalu memperlebar jurang antara <em>f_a</em> dan <em>f_r</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan elemen hingga batang panjang tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan temuan identifikasi <em>sine sweep</em> Bab 12.F dengan desain filter <em>notch</em> pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa penggantian motor lebih besar saat masalah utama sebenarnya adalah kopling karet yang terlalu lentur.</p>
  </details>

  <details>
  <summary><h3>C. Desain dan Penalaan Filter Notch (Band-Stop) Peredam Resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih frekuensi tengah, kedalaman, dan lebar pita filter <em>notch</em> untuk membungkam puncak resonansi tanpa menggerus margin fasa.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi alih <em>biquad</em> filter <em>notch</em> digital yang dipasang di jalur keluaran kalang kecepatan sebelum referensi arus; kompromi kedalaman redaman terhadap lebar pita (faktor <em>Q</em>); aturan penempatan hanya pada pita resonansi sempit.</p>
  <h4>Definisi & notasi</h4>
  <p><em>H_notch(s) = (s² + 2 ζ_z ω_n s + ω_n²) / (s² + 2 ζ_p ω_n s + ω_n²)</em> dengan <em>ζ_z ≪ ζ_p</em>; kedalaman redaman <em>20 log₁₀(ζ_z / ζ_p)</em> dB [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Untuk meredam puncak resonansi +18 dB di 390 Hz, dipilih <em>ω_n = 2π × 390</em>, <em>ζ_p = 0,4</em>, dan <em>ζ_z = 0,05</em> → kedalaman <em>20 log₁₀(0,125) = −18,06 dB</em>. Puncak resonansi langsung datar kembali tanpa mematikan respons di 60 Hz.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan rasio <em>ζ_z / ζ_p</em> yang dibutuhkan untuk redaman −20 dB (0,10). Latihan: bahaya memasang filter <em>notch</em> sangat lebar (<em>ζ_p</em> besar) di dekat frekuensi silang kalang kecepatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma <em>adaptive notch</em> pelacak frekuensi otomatis pabrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi obat utama bagi keterbatasan PID pada Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang filter <em>notch</em> di frekuensi <em>anti-resonance</em> alih-alih di puncak <em>resonance</em> mekanis.</p>
  </details>

  <details>
  <summary><h3>D. Dampak Celah Roda Gigi (Backlash) dan Elastisitas Sabuk Penggerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala getaran siklus batas dan kehilangan akurasi arah balik akibat <em>backlash</em> serta regangan sabuk.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh celah mekanis bebas torsi pada girboks taji vs planet presisi tinggi; munculnya ketukan halus ketika beban berbalik tanda; pelenturan sabuk <em>timing</em> karet berbanding transmisi langsung (<em>direct drive</em>).</p>
  <h4>Definisi & notasi</h4>
  <p>Galat linier akibat sudut celah <em>Δθ_bl</em> pada jari-jari puli <em>r</em> adalah <em>Δx = r · Δθ_bl</em> (rad) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Girboks murah dengan <em>backlash</em> 15 arcmin (0,00436 rad) yang memutar puli berjari-jari 40 mm menimbulkan zona mati gerak bolak-balik sebesar <em>0,175 mm</em>. Mengganti ke girboks planet presisi ≤ 3 arcmin menekan zona mati ke 0,035 mm.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung zona mati linier sabuk pada lengan tuas 0,3 m bila celah sudut total adalah 6 arcmin (0,524 mm). Latihan: mengapa menaikkan penguatan posisi pada sumbu ber-<em>backlash</em> memicu bunyi getaran terus-menerus?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuatan profil gigi involute tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis non-linieritas Bab 3.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghilangkan celah mekanis <em>backlash</em> sepenuhnya lewat algoritma PID perangkat lunak saja.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Pengurangan Getaran dengan Input Shaping (Pengantar)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan peredaman aktif berbasis sensor terhadap teknik pembentukan sinyal perintah (<em>input shaping</em>) untuk meredam goyangan beban lentur.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep menumpuk dua pulsa perintah terpisah setengah periode getaran alami agar gelombang goyangan saling meniadakan (<em>ZV shaper</em>); manfaatnya pada derek, lengan lentur panjang, dan pembawa wafer.</p>
  <h4>Definisi & notasi</h4>
  <p>Tunda pulsa kedua <em>t_2 = π / ω_d</em> dengan <em>ω_d = ω_n √(1−ζ²)</em>; amplitudo <em>A_1 = 1/(1+K)</em>, <em>A_2 = K/(1+K)</em>, <em>K = exp(−ζπ/√(1−ζ²))</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada lengan robot ringan berfrekuensi goyang 5 Hz tanpa redaman berarti (<em>ζ ≈ 0</em>), menunda setengah perintah gerak sebesar <em>0,1 s</em> meniadakan ayunan sisa hampir seketika saat berhenti, tanpa mengubah gain kontroler.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>K</em> dan bobot <em>A_1, A_2</em> untuk <em>ζ = 0,1</em> (<em>K = 0,729; A_1 = 0,578; A_2 = 0,422</em>). Latihan: sebutkan kerugian kecil dari <em>input shaping</em> berupa penambahan tunda total gerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>input shaper</em> multi-mode <em>ZVD/EI</em> tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan generasi profil gerak halus di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>input shaping</em> hanya bekerja pada gangguan eksternal mendadak, padahal sasarannya adalah eksitasi dari perintah gerak sendiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Generasi Profil Gerak: Trapesium, S-Curve, dan Batas Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara merancang lintasan referensi posisi, kecepatan, dan percepatan agar tetap berada dalam batas torsi puncak, tegangan, serta kekangan hentakan mekanis.</p>

  <details>
  <summary><h3>A. Profil Kecepatan Trapesium dan Segitiga untuk Gerak Point-to-Point</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tempuh total, jarak akselerasi, serta membedakan profil trapesium penuh vs segitiga pada langkah pendek.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga fase gerak trapesium (akselerasi konstan, jelajah kecepatan konstan, deselerasi konstan); syarat profil berubah menjadi segitiga saat jarak tempuh total lebih pendek daripada <em>v_max² / a_max</em>.</p>
  <h4>Definisi & notasi</h4>
  <p>Waktu akselerasi <em>t_a = v_max / a_max</em>; jarak minimum trapesium <em>d_min = v_max² / a_max</em>; jika <em>d &lt; d_min</em>, maka <em>v_peak = √(d · a_max)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Target gerak <em>d = 0,4 m</em> dengan batas <em>v_max = 1,0 m/s</em> dan <em>a_max = 4,0 m/s²</em> memberi <em>d_min = 0,25 m</em> (&lt; 0,4 m → trapesium). Waktu tempuh adalah <em>t_a + t_c + t_d = 0,25 + 0,15 + 0,25 = 0,65 s</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung kecepatan puncak dan waktu total bila target jarak diperpendek menjadi <em>d = 0,16 m</em> dengan batas sama (<em>v_peak = 0,8 m/s</em> → segitiga, <em>t_tot = 0,40 s</em>). Latihan: cek dampak bila <em>a_dec ≠ a_acc</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi waktu lintasan polinomial orde lima untuk jalur robotik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan referensi posisi dan kecepatan bagi umpan maju Bab 10.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan waktu tempuh terlalu pendek dengan memaksa <em>a_max</em> melampaui torsi puncak motor.</p>
  </details>

  <details>
  <summary><h3>B. Profil S-Curve dengan Pembatasan Jerk (Turunan Ketiga Posisi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang profil gerak tujuh segmen berbatas <em>jerk</em> untuk mencegah getaran, tumpahan cairan, dan aus komponen transmisi.</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan lonjakan percepatan seketika pada trapesium yang mengeksitasi resonansi struktur; pembatasan laju perubahan percepatan (<em>jerk</em>, <em>j = da/dt</em>) agar arus motor naik–turun secara landai.</p>
  <h4>Definisi & notasi</h4>
  <p>Waktu ramp percepatan <em>t_j = a_max / j_max</em>; waktu tempuh <em>S-curve</em> sedikit lebih panjang kira-kira <em>+t_j</em> dibanding trapesium ekuivalen [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>a_max = 5 m/s²</em> dan <em>j_max = 100 m/s³</em>, percepatan naik halus dari 0 ke 5 m/s² selama <em>t_j = 50 ms</em> (bukan 0 ms). Lonjakan torsi awal melunak sehingga bunyi hentakan girboks dan guncangan bingkai aluminium berkurang drastis.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>t_j</em> bila <em>a_max = 4 m/s²</em> dan <em>j_max = 40 m/s³</em> (100 ms). Latihan: kapan profil trapesium masih cukup dibanding S-curve pada mesin berwaktu siklus sangat ketat?</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan bentuk tertutup ketujuh segmen asimetris disingkat agar tetap terfokus.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kerja peredaman getaran alami di Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai profil trapesium tajam untuk memindahkan wadah cairan terbuka atau wafer kaca tipis.</p>
  </details>

  <details>
  <summary><h3>C. Koordinasi Multi-Sumbu: Interpolasi Linier dan Rasio Kecepatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan gerak dua atau lebih sumbu servo agar mulai dan tiba di titik akhir secara bersamaan dalam lintasan lurus.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan sumbu dominan berdurasi paling panjang; penskalaan <em>v_max</em> dan <em>a_max</em> sumbu lain agar rasio jarak terjaga tetap di setiap titik waktu; pencegahan tabrakan akibat satu sumbu selesai lebih dulu.</p>
  <h4>Definisi & notasi</h4>
  <p>Untuk <em>Δx, Δy</em>: panjang lintasan <em>L = √(Δx² + Δy²)</em>; penskalaan <em>v_x = v_path · (Δx/L)</em>, <em>v_y = v_path · (Δy/L)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Untuk pindah <em>Δx = 300 mm</em> dan <em>Δy = 400 mm</em> (<em>L = 500 mm</em>) pada laju jalur 500 mm/s, sumbu X harus bergerak 300 mm/s dan sumbu Y 400 mm/s. Kedua sumbu juga menggunakan waktu akselerasi identik agar garis tetap lurus sempurna.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung kecepatan tiap sumbu untuk gerak 3D <em>(Δx=100, Δy=200, Δz=200) mm</em> pada laju lintasan 600 mm/s (200, 400, 400 mm/s). Latihan: cek batas apabila salah satu sumbu terlampaui <em>v_max</em> fisiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interpolasi NURBS/G-code kompleks mesin CNC 5-sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengandalkan mode CSP sinkron CiA 402 pada Bab 11.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim perintah gerak PP mandiri terpisah ke sumbu X dan Y sambil berharap keduanya otomatis membentuk garis diagonal lurus.</p>
  </details>

  <details>
  <summary><h3>D. Electronic Gearing dan Electronic Camming (Sinkronisasi Fase)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan penggantian poros mekanis, roda gigi, dan bubungan (<em>cam</em>) fisik dengan sinkronisasi elektronik berbasis encoder induk.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan posisi linier <em>θ_slave = (m/n) · θ_master</em> pada <em>electronic gearing</em>; pemetaan tabel kurva non-linier <em>θ_slave = f(θ_master)</em> pada mesin pemotong terbang (<em>flying shear</em>) dan pengemas vertikal.</p>
  <h4>Definisi & notasi</h4>
  <p>Rasio gir elektronik <em>K_g = N_num / N_den</em>; posisi sinkron mengikuti fase <em>master</em> secara kontinu dengan tunda jaringan minimum [S1][S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada mesin pengisi botol, <em>master</em> berupa encoder konveyor dan <em>slave</em> berupa nozel pengisi. Ketika konveyor melambat akibat pasokan botol berkurang, profil <em>cam</em> elektronik nozel ikut melambat seketika tanpa kehilangan penyelarasan sudut.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan rasio <em>K_g</em> bila sumbu <em>slave</em> harus berputar tepat 2,5 putaran setiap kali <em>master</em> berputar 1 putaran dan keduanya memakai encoder 10.000 CPR (<em>5/2</em>). Latihan: risiko lonjakan torsi saat <em>slave</em> tiba-tiba disambungkan (<em>engage</em>) pada kecepatan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuatan editor kurva <em>cam</em> perangkat lunak PLC vendor berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan fleksibilitas otomasi berkecepatan tinggi pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio pembulatan desimal mengambang (mis. 0,3333) alih-alih pecahan eksak <em>1/3</em> sehingga muncul pergeseran posisi jangka panjang.</p>
  </details>

  <details>
  <summary><h3>E. Pengecekan Amplop Torsi, Arus, dan Tegangan Saat Eksekusi Profil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa profil gerak yang dirancang tidak melanggar batas kurva torsi–kecepatan motor pada setiap segmen waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi torsi percepatan, torsi gesekan, dan torsi beban eksternal sepanjang siklus; perbandingan titik paling kritis (<em>v_max</em> saat akhir akselerasi) terhadap batas arus inverter dan ggl balik bus DC.</p>
  <h4>Definisi & notasi</h4>
  <p>Torsi total segmen: <em>T_tot(t) = J_total α(t) + B ω(t) + T_L(t)</em>; syarat <em>|T_tot(t)| ≤ T_peak(ω(t))</em> [S4][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika motor membutuhkan 4,5 N·m selama akselerasi dan 0,8 N·m untuk gesekan beban pada 3.000 rpm, maka titik puncak 5,3 N·m pada 3.000 rpm wajib diperiksa berada di bawah amplop batas tegangan bus DC kurva servo.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung torsi puncak akhir akselerasi bila <em>J_total = 0,004 kg·m²</em>, <em>α = 600 rad/s²</em>, <em>T_L = 1,2 N·m</em>, dan <em>B = 0,002 N·m·s</em> pada 200 rad/s (4,0 N·m). Latihan: modifikasi profil jika titik ini melampaui kurva <em>corner speed</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pemanasan jangka panjang RMS dibahas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi verifikasi praktis sebelum pengujian lintasan nyata pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kecukupan torsi di kecepatan nol tanpa mengecek titik akhir akselerasi ketika ggl balik paling tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Keselamatan Fungsional dan Manajemen Energi Regeneratif Servo</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas standar keselamatan fungsional modern IEC 61800-5-2:2016/AMD1:2026 untuk penggerak servo serta penanganan energi pengereman regeneratif pada bus DC.</p>

  <details>
  <summary><h3>A. Sub-Fungsi Keselamatan Penggerak: STO, SBC, SS1, SLS, dan SOS</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi keselamatan penghenti daya dan pemantau kecepatan servo sesuai IEC 61800-5-2.</p>
  <h4>Poin bahasan</h4>
  <p><em>Safe Torque Off</em> (STO) yang memutus sinyal gerbang IGBT tanpa mematikan logika; <em>Safe Brake Control</em> (SBC) untuk sumbu bergravitasi; <em>Safe Stop 1</em> (SS1-t berbasis waktu vs SS1-r berbasis ramp); <em>Safely Limited Speed</em> (SLS) dan <em>Safe Operating Stop</em> (SOS) untuk mode ajar robot.</p>
  <h4>Definisi & notasi</h4>
  <p>Rujukan IEC 61800-5-2:2016/AMD1:2026: Kategori henti 0 (STO) vs Kategori 1 (SS1 lalu STO) [S2].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada meja putar berinersia besar, pemakaian STO murni (Kategori 0) membiarkan meja berputar bebas hingga rem mencengkeram keras. Menggunakan SS1-t membuat motor mengerem secara elektrik terkendali selama 1,2 s baru kemudian memicu STO dan mengunci rem.</p>
  <h4>Contoh & latihan</h4>
  <p>Pilih kombinasi sub-fungsi keselamatan paling tepat untuk: (a) sumbu Z vertikal dengan beban 80 kg (SS1 + SBC + STO); (b) pintu sel robot saat operator masuk mengajar posisi (SLS). Latihan: bedakan SOS terhadap STO pada kemampuan menahan beban diam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi SIL/PL tingkat sistem pabrik lengkap atau wiring panel keselamatan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan kontrol mesin keadaan Bab 11.D dan keamanan mekanis Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal digital <em>Disable/Enable</em> biasa setara secara keselamatan fungsional dengan input STO kanal ganda bersertifikat.</p>
  </details>

  <details>
  <summary><h3>B. Pembaruan AMD1:2026: Anggaran PFH Komunikasi dan Fault Exclusion Encoder</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami dua persyaratan kritis pembaruan IEC 61800-5-2:2016/AMD1:2026 terkait data keselamatan jaringan dan keandalan sensor posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban menjumlahkan <em>PFH</em> komunikasi fieldbus keselamatan (mis. FSoE/PROFIsafe) ke dalam anggaran <em>PFH</em> sub-fungsi PDS(SR) berdasarkan Klausul 6.4; beban pembuktian <em>fault exclusion</em> kopling/encoder anti-selip (Annex D) untuk fungsi berumpan balik seperti SLS/SS1-r/SLP.</p>
  <h4>Definisi & notasi</h4>
  <p><em>PFH_total = PFH_PLC + PFH_comm + PFH_PDS(SR) + PFH_encoder ≤ target SIL/PL</em> (contoh PL e / SIL 3 &lt; 10⁻⁷ /jam) [S2].</p>
  <h4>Rumus & prosedur</h4>
  <p>Arsitektur STO berkabel 24 V kanal ganda tidak menanggung penalti PFH komunikasi jaringan, sedangkan sumbu SLS/SS1-r melalui fieldbus wajib memasukkan PFH link komunikasi plus bukti penguncian poros bebas selip atau arsitektur sensor ganda.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan tiga dokumen bukti teknis wajib saat memesan drive/meja putar servo bersertifikat AMD1:2026 untuk proyek ekspor UE (terkait Regulasi Mesin 2023/1230 berlaku 2027-01-20). Latihan: bandingkan Path A vs Path B1 vs Path B2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan statistik Markov rinci untuk sertifikasi laboratorium pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan sensor sisi motor vs sisi beban di Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan encoder standar tunggal cukup untuk mencapai PL e pada fungsi SLS tanpa pembuktian <em>fault exclusion</em> mekanis.</p>
  </details>

  <details>
  <summary><h3>C. Mekanisme Regenerasi Energi Pengereman dan Kenaikan Tegangan Bus DC</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi kinetik dan potensial yang dikembalikan motor ke kapasitor bus DC saat deselerasi atau menurunkan beban.</p>
  <h4>Poin bahasan</h4>
  <p>Aliran daya balik saat torsi berlawanan arah dengan kecepatan (kuadran II dan IV); penyerapan sementara oleh kapasitor bus DC internal <em>C_dc</em>; bahaya trip <em>overvoltage</em> apabila tegangan melampaui ambang aman (mis. 400 V DC pada sistem 230 V atau 780–820 V pada 400 V).</p>
  <h4>Definisi & notasi</h4>
  <p>Energi kinetik <em>E_k = ½ J_total (ω_1² − ω_2²)</em>; kenaikan kapasitor <em>E_cap = ½ C_dc (V_max² − V_nom²)</em> [S1][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Beban berinersia <em>J_total = 0,04 kg·m²</em> diperlambat dari 3.000 rpm (314,16 rad/s) ke nol menyimpan energi <em>1.974 J</em>. Jika kapasitor bus <em>1.000 μF</em> mulai di 565 V dan batas trip 780 V, kapasitas serapnya hanya <em>½ × 0,001 × (780² − 565²) = 144,6 J</em> — sisa 1.829 J wajib dibuang!</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung energi pengereman jika kecepatan hanya turun dari 1.500 rpm ke 500 rpm untuk inersia sama (438,6 J). Latihan: tentukan berapa porsi energi yang habis terserap rugi tembaga dan gesekan saat deselerasi lambat.</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi penyearah aktif regeneratif balik ke jala-jala AC 4-kuadran diuraikan secara ringkas di Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan resistor pengereman di Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira motor servo berdaya kecil tidak pernah mengalami trip <em>overvoltage</em> saat memperlambat beban roda gila besar dengan cepat.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Resistor Pengereman Eksternal (Dynamic Braking Resistor)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai resistansi minimum/maksimum dan rating daya rata-rata resistor pengereman (<em>chopper resistor</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip sakelar transistor <em>brake chopper</em> yang aktif saat tegangan bus mencapai ambang <em>V_on</em>; batas bawah resistansi ditentukan arus maksimum IGBT chopper; batas atas resistansi ditentukan daya puncak yang harus didisipasi; perhitungan daya rata-rata dari siklus kerja.</p>
  <h4>Definisi & notasi</h4>
  <p><em>R_min = V_on / I_chopper,max</em>; <em>R_max = V_on² / P_peak</em>; daya rata-rata <em>P_avg = E_regen,excess / T_cycle</em> [S1][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Dari contoh sebelumnya, bila energi sisa 1.829 J dibuang setiap siklus 10 s, daya rata-ratanya <em>182,9 W</em> (pilih resistor minimal 250–300 W). Jika waktu pengereman 0,5 s (daya puncak ~3,66 kW) pada <em>V_on = 750 V</em>, maka <em>R_max = 750² / 3.660 = 153 Ω</em>; umumnya dipilih 50–100 Ω sesuai batas drive.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>P_avg</em> bila pengereman 600 J terjadi tiap 4 s (150 W) dan hitung arus puncak <em>chopper</em> jika dipakai resistor 50 Ω pada <em>V_on = 750 V</em> (15 A). Latihan: jelaskan pentingnya proteksi termal bi-metal pada bodi resistor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain termal lemari panel ventilasi resistor luar.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan siklus tugas berulang pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor berdaya puncak besar namun berdaya rata-rata kecil pada sumbu Z vertikal yang turun berulang terus-menerus.</p>
  </details>

  <details>
  <summary><h3>E. Berbagi Bus DC (Common DC Bus) dan Unit Regeneratif Aktif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan penggabungan bus DC multi-sumbu atau pengumpan balik ke jala (AFE) lebih efisien daripada resistor pengereman.</p>
  <h4>Poin bahasan</h4>
  <p>Transfer energi langsung dari sumbu yang mengerem ke sumbu yang sedang berakselerasi dalam satu bus DC bersama; keuntungan pengurangan panas panel dan biaya listrik; proteksi sekering DC semikonduktor cepat.</p>
  <h4>Definisi & notasi</h4>
  <p>Penghematan <em>η_share = E_transferred / E_regen,total</em>; AFE (<em>Active Front End</em>) menjaga faktor daya mendekati 1,0 dan harmonik rendah [S1].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada mesin penggulung–pembuka (<em>unwinder–rewinder</em>), sumbu pembuka terus-menerus mengerem sementara sumbu penggulung menarik daya. Dengan <em>common DC bus</em>, lebih dari 70% energi pengereman langsung terpakai tanpa dibuang jadi panas di resistor.</p>
  <h4>Contoh & latihan</h4>
  <p>Sebutkan satu syarat wajib saat menghubungkan dua drive ke bus DC bersama (kesamaan level tegangan nominal dan koordinasi <em>pre-charge</em>). Latihan: bandingkan biaya awal vs penghematan jangka panjang AFE untuk lini robot otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema pengkabelan sekering paralel multi-drive masuk ranah instalasi panel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup manajemen energi sebelum perhitungan rating termal total Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan bus DC dari drive berkapasitas berbeda jauh tanpa memperhitungkan arus lonjakan pengisian awal kapasitor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perhitungan Rating, Siklus Tugas S1–S10, dan Termodinamika Servo</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metodologi kuantitatif pemilihan ukuran motor servo berdasarkan torsi RMS, beban puncak, siklus tugas IEC 60034-1:2022, dan kondisi lingkungan instalasi.</p>

  <details>
  <summary><h3>A. Perhitungan Torsi RMS (Root Mean Square) dan Kecepatan Rata-Rata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengolah profil torsi berubah-ubah dalam satu siklus kerja menjadi nilai torsi ekuivalen pemanasan kontinu S1.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan rugi tembaga sebanding dengan kuadrat arus (dan kuadrat torsi); pengintegrasian diskrit sepanjang segmen akselerasi, jelajah, deselerasi, dan waktu diam (<em>dwell</em>); perhitungan kecepatan RMS untuk taksiran rugi besi.</p>
  <h4>Definisi & notasi</h4>
  <p><em>T_rms = √[ Σ (T_i² · t_i) / Σ t_i ]</em>; <em>ω_avg = Σ (|ω_i| · t_i) / Σ t_i</em>; syarat <em>T_rms ≤ T_rated,S1</em> (dengan margin 15–20%) [S3][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Siklus 2,0 s terdiri atas akselerasi (4 N·m selama 0,3 s), jelajah (1 N·m, 0,5 s), deselerasi (3 N·m, 0,3 s), dan diam menahan beban (0,5 N·m, 0,9 s). Hasilnya: <em>T_rms = √[(4,8 + 0,5 + 2,7 + 0,225) / 2,0] = √4,1125 = 2,03 N·m</em>.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung <em>T_rms</em> bila waktu diam diperpanjang dari 0,9 s menjadi 1,9 s (total siklus 3,0 s, torsi diam 0,5 N·m → <em>1,67 N·m</em>). Latihan: mengapa motor boleh memakai torsi puncak 4 N·m padahal rating S1 hanya 2,5 N·m?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan medan magnet termal 3D internal motor.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan data torsi profil gerak Bab 15 dengan kemampuan motor Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung torsi rata-rata aritmetika biasa alih-alih torsi RMS sehingga beban pemanasan aktual jauh diremehkan.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Siklus Tugas S1–S10 menurut IEC 60034-1:2022</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pola kerja nyata mesin otomasi ke kode tugas resmi IEC 60034-1 untuk pemilihan rating motor yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Tugas kontinu S1, waktu singkat S2 (10/30/60 menit), intermiten periodik S3 (mis. S3 40%), intermiten dengan awal berat S4, pengereman elektrik S5, hingga beban diskrit tak periodik S10; hubungan pemanasan dan pendinginan selama waktu istirahat.</p>
  <h4>Definisi & notasi</h4>
  <p>Faktor durasi siklus S3: <em>CDF = t_load / (t_load + t_rest) × 100%</em>; standar acuan IEC 60034-1:2022 (dan pembaruan katalog RLV) [S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Aktuator press yang bekerja 1,5 s lalu istirahat penuh 8,5 s memiliki faktor <em>CDF = 15%</em> — sesuai untuk klasifikasi S3 dengan motor lebih ringkas dibanding mesin konveyor 24 jam nonstop (S1).</p>
  <h4>Contoh & latihan</h4>
  <p>Cocokkan tiga aplikasi berikut ke kode tugas IEC: (a) pompa sirkulasi nonstop (S1); (b) pengindeks dengan pengereman balik cepat berulang (S5); (c) lengan penarik darurat aktif 10 menit sesekali (S2). Latihan: sebutkan syarat agar siklus S1 dianggap valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kenaikan suhu laboratorium bersertifikat pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan spesifikasi pengadaan teknis motor servo.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai motor berating S2 10 menit pada aplikasi S1 kontinu dengan alasan angka kW pada pelat nama terlihat sama.</p>
  </details>

  <details>
  <summary><h3>C. Faktor Derating Suhu Ambien, Ketinggian, dan Pendinginan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan kemampuan torsi kontinu motor servo ketika dipasang di ruang mesin panas atau dataran tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh kenaikan suhu ambien di atas rujukan 40°C terhadap sisa margin kenaikan suhu isolasi Kelas B/F/H; berkurangnya kerapatan udara di atas 1.000 m dpl yang menurunkan kapasitas pelepasan panas konveksi; peran kipas bantu dan permukaan dudukan flens aluminium.</p>
  <h4>Definisi & notasi</h4>
  <p>Batas kenaikan suhu isolasi Kelas F (<em>155°C</em>) di ambien 40°C adalah <em>ΔT = 105 K</em> (metode resistansi, IEC 60034-1); di atas 1.000 m umumnya dilakukan <em>derating</em> ~1% per 100 m [S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Motor servo tanpa kipas (<em>IC410</em>) terpasang di ruang oven suhu 55°C kehilangan margin kenaikan suhu 15 K (14,3%). Kemampuan daya S1 harus diturunkan agar suhu belitan tidak melampaui kelas F dan memangkas umur isolasi hingga separuh tiap +10 K.</p>
  <h4>Contoh & latihan</h4>
  <p>Jika motor bersertifikat S1 3,0 N·m dipasang di ketinggian 2.500 m dpl (<em>derating</em> perkiraan 15% dari 1.500 m lebihan), hitung torsi kontinu aman (2,55 N·m). Latihan: cek pentingnya konduktivitas flens baja/aluminium tempat motor dibaut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian insulasi dielektrik tegangan tinggi pasca-banjir tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman efek termal magnet Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji ukuran motor pada suhu ruang ber-AC 22°C di laboratorium tanpa memperhitungkan panas 50°C di dalam lemari tertutup pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Pemanasan Konverter Drive dan Pertimbangan Arus Lebih I²t</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan model termal pelindung perangkat lunak <em>I²t</em> pada penggerak servo agar motor dan IGBT terlindungi dari beban lebih berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi pelindung beban lebih elektronik berbasis integrasi kuadrat arus terhadap waktu; perlindungan khusus inverter pada kecepatan sangat rendah saat arus tertumpu di satu fasa saja; batas pemanasan lilitan vs batas pemanasan sambungan semikonduktor.</p>
  <h4>Definisi & notasi</h4>
  <p><em>∫ [I(t)² − I_rated²] dt ≤ K_thermal</em>; bila batas terlampaui, drive mengeluarkan peringatan atau trip <em>Overload</em> [S1][S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika motor berarus nominal 5 A menahan beban macet pada 15 A (3× nominal), rasio rugi panas melonjak menjadi <em>(15/5)² = 9×</em>. Pelindung <em>I²t</em> dengan konstanta pendek akan memutus daya dalam hitungan beberapa detik sebelum lilitan terbakar.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan selang waktu aman relatif jika arus naik dari 1,5× nominal ke 2,5× nominal (beban panas berbanding <em>(2,5²−1)/(1,5²−1) = 4,2×</em> lebih cepat menuju trip). Latihan: bedakan trip <em>Overload motor</em> vs <em>Overload inverter</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggantian modul IGBT atau kurva SOA semikonduktor pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas torsi puncak Bab 2.C dengan perlindungan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan batas waktu trip <em>I²t</em> berulang kali ketika terjadi peringatan panas tanpa mencari penyebab gesekan atau macet mekanis.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Lengkap Pemilihan Ukuran Motor Servo dan Transmisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan seluruh kriteria (torsi puncak, torsi RMS, kecepatan maks, rasio inersia, dan regenerasi) dalam satu keputusan sizing utuh.</p>
  <h4>Poin bahasan</h4>
  <p>Alur enam langkah: (1) definisi profil gerak, (2) pemilihan rasio transmisi, (3) perhitungan inersia tereduksi dan torsi tiap segmen, (4) cek <em>T_rms</em> dan <em>T_peak</em>, (5) cek amplop <em>ω_max</em> dan tegangan bus, (6) verifikasi termal dan resistor rem.</p>
  <h4>Definisi & notasi</h4>
  <p>Margin standar industri: <em>T_rms ≤ 0,80 T_S1</em>, <em>T_peak ≤ 0,85 T_max</em>, <em>ω_max ≤ 0,90 ω_rated</em> (dengan faktor keamanan 15–20%) [S3][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Pada meja penggeser 15 kg berlangkah 0,5 m dalam 0,6 s (sekrup bola 10 mm, girboks 2:1), perhitungan memperlihatkan motor 400 W gagal karena <em>T_peak</em> dan <em>R_J = 14:1</em>; motor 750 W memenuhi seluruh ambang margin termasuk energi pengereman di bawah 120 J.</p>
  <h4>Contoh & latihan</h4>
  <p>Lakukan pemeriksaan ulang kasus di atas apabila beban massa naik menjadi 30 kg dengan waktu siklus sama (<em>T_rms</em> dan <em>R_J</em> berlipat mendekati 2×). Latihan: susun daftar periksa keputusan akhir satu halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis biaya pengadaan vendor merek tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak sintesis rekayasa sebelum bab aplikasi (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran motor hanya berdasarkan angka watt (daya nominal) tanpa memeriksa kecocokan torsi, kecepatan, dan inersia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Servo pada Robotika Artikulasi dan Otomasi Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengilustrasikan penerapan prinsip kendali tertutup motor servo pada arsitektur nyata: lengan robot industri, robot kolaboratif, mesin kemas, serta sumbu presisi optik.</p>

  <details>
  <summary><h3>A. Aktuator Sendi Robot Artikulasi 6-DOF dan Reduksi Harmonik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tuntutan khusus motor servo pada sendi robot (kerapatan torsi tinggi, bebas <em>backlash</em>, dan inersia berubah).</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan servo <em>frameless</em> berongga bersama <em>harmonic drive</em> rasio 50:1–160:1 untuk menghasilkan torsi besar dalam volume ramping; perubahan inersia sendi pangkal seiring gerak siku; perlunya <em>gain scheduling</em> berbasis sudut sendi.</p>
  <h4>Definisi & notasi</h4>
  <p>Torsi sendi <em>T_joint = η · N · T_motor</em>; inersia tereduksi berubah terhadap konfigurasi sudut <em>J(θ)</em> [S4][S5].</p>
  <h4>Rumus & prosedur</h4>
  <p>Robot 6-DOF berbeban 10 kg menggunakan motor servo 2 N·m + <em>harmonic drive</em> 100:1 (efisiensi 0,8) untuk menghasilkan torsi sendi 160 N·m dengan celah mendekati nol (&lt; 1 arcmin).</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung inersia beban <em>J_joint = 20 kg·m²</em> jika diteruskan lewat reduksi 100:1 ke poros motor (<em>0,002 kg·m²</em>). Latihan: mengapa sendi pergelangan robot tidak boleh menggunakan girboks taji ber-<em>backlash</em> besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Kinematika invers matriks Denavit–Hartenberg penuh robot 6-DOF berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan analisis variasi inersia Bab 9.E dan rasio inersia Bab 14.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel satu set penguatan PID statis pada sendi bahu robot untuk posisi terlipat saja lalu gagal diuji pada posisi terentang penuh.</p>
  </details>

  <details>
  <summary><h3>B. Kendali Gaya dan Kepatuhan (Impedance Control) pada Robot Kolaboratif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kendali posisi kaku terhadap kendali kepatuhan berbasis mode torsi untuk keselamatan manusia dan perakitan halus.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan mode CST (Bab 11.C) dikombinasikan dengan sensor torsi sendi atau estimasi arus motor untuk mewujudkan pegas–peredam virtual; aplikasi pemasangan pin presisi dan pemoles permukaan berlekuk.</p>
  <h4>Definisi & notasi</h4>
  <p>Hukum kendali impedansi sederhana: <em>T_cmd = K_virt (θ_d − θ) + B_virt (ω_d − ω) + T_g(θ)</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Saat lengan robot menekan pintu atau menyisipkan konektor, nilai <em>K_virt</em> diatur rendah (mis. 5 N·m/rad). Apabila terjadi kontak tak terduga dengan tangan operator, lengan mengalah lembut dan memicu batas gaya aman.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung torsi pegas virtual jika selisih sudut 0,1 rad dengan <em>K_virt = 12 N·m/rad</em> (1,2 N·m). Latihan: sebutkan mengapa gesekan girboks tinggi menyulitkan estimasi gaya hanya dari arus motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi biomekanika tabrakan ISO/TS 15066 tidak dirinci prosedurnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan mode CST Bab 11.C dan kompensasi gravitasi Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan mode posisi kaku murni untuk pekerjaan perakitan dengan toleransi celah ketat tanpa kepatuhan gaya.</p>
  </details>

  <details>
  <summary><h3>C. Mesin Pick-and-Place Kecepatan Tinggi dan Manajemen Waktu Penetapan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan penghematan waktu siklus mesin otomasi dengan mengoptimalkan profil S-curve dan pita jendela tiba (<em>in-position window</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Peran pita toleransi tiba (<em>in-position band</em>) dan waktu tunggu (<em>dwell</em>) terhadap total waktu siklus; keseimbangan antara <em>overshoot</em> kecil vs lama pemulihan getaran; strategi pengurangan inersia komponen bergerak.</p>
  <h4>Definisi & notasi</h4>
  <p>Waktu siklus total: <em>T_cycle = T_move + T_settle + T_actuate</em> [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika <em>T_move = 120 ms</em> namun dering sisa memaksa <em>T_settle = 45 ms</em>, menurunkan rasio inersia dan menambahkan <em>notch filter</em> untuk memangkas <em>T_settle</em> menjadi 10 ms langsung menaikkan laju produksi hampir 20% tanpa membeli motor lebih besar.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung kenaikan output per jam jika waktu siklus turun dari 0,40 s menjadi 0,34 s (dari 9.000 menjadi 10.588 siklus/jam, naik 17,6%). Latihan: tentukan ukuran jendela <em>in-position</em> yang sesuai untuk pengisap vakum karet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanisme vakum atau kamera visi industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan profil gerak Bab 15 dan waktu penetapan Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil pita <em>in-position</em> sampai 1 hitungan encoder padahal getaran lingkungan saja sudah mencapai ±5 hitungan.</p>
  </details>

  <details>
  <summary><h3>D. Otomasi Kemas, Flying Shear, dan Sinkronisasi Kontinu Multi-Sumbu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep <em>electronic camming</em> dan kompensasi fase pada mesin pemotong berjalan dan pengemas vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga zona profil <em>flying shear</em>: sinkronisasi kecepatan dengan bahan berjalan, pemotongan presisi, lalu pengembalian cepat (<em>flyback</em>); koreksi pergeseran tanda potong melalui sensor registrasi warna (<em>registration mark</em>).</p>
  <h4>Definisi & notasi</h4>
  <p>Syarat zona potong: <em>v_knife(t) = v_web(t)</em> sehingga selisih kecepatan relatif <em>Δv = 0</em> sepanjang durasi pisaunya menyentuh bahan [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika film plastik melaju 1,2 m/s dan panjang kantong 200 mm, siklus pisau terjadi setiap 166,7 ms (6 potongan/detik). Koreksi fasa berbasis sensor optik menambal selip kecil bahan sebelum pisau kembali memotong.</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung kecepatan sudut drum pisau berdiameter 150 mm agar kecepatan keliling tepat 1,2 m/s (16 rad/s = 152,8 rpm). Latihan: gambarkan fase gerak <em>flyback</em> untuk meminimalkan torsi puncak motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi blok fungsi PLCopen Motion Control tidak disalin penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan <em>electronic camming</em> Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan torsi puncak saat fase pengembalian cepat (<em>flyback</em>) sehingga motor sering mengalami trip <em>overcurrent</em>.</p>
  </details>

  <details>
  <summary><h3>E. Tahapan Posisi Presisi Tinggi (Wafer, Optik, dan Mikro-Assembly)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan persyaratan kontrol servo ketika akurasi yang ditargetkan berada di kisaran sub-mikrometer hingga nanometer.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan encoder resolusi sangat tinggi (23–26 bit / skala linear interferometrik), pengurangan getaran meja isolasi, penekanan <em>cogging torque</em> dan derau arus, serta pengelolaan panas lokal yang memicu pemuaian baja.</p>
  <h4>Definisi & notasi</h4>
  <p>Ekspansi termal baja: <em>ΔL = α · L · ΔT</em> dengan <em>α ≈ 11,5 × 10⁻⁶ /K</em> [S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Batang baja sepanjang 0,5 m yang mengalami pemanasan +2 K akibat rugi motor servo di dekatnya akan memuai <em>11,5 μm</em> — lima kali lebih besar daripada anggaran akurasi mesin optik ±2 μm!</p>
  <h4>Contoh & latihan</h4>
  <p>Hitung pemuaian rel aluminium (<em>α ≈ 23 × 10⁻⁶ /K</em>) sepanjang 0,4 m saat suhu naik 3 K (27,6 μm). Latihan: sebutkan tiga langkah menekan sumber panas motor pada posisi diam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tahapan motor linear maglev dan levitasi udara dibahas terpisah pada Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas arus FOC (Bab 7.F) dengan presisi termal Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya berfokus menambah resolusi encoder menjadi 26-bit tanpa mengendalikan pemuaian termal dan getaran lantai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Diagnostik Gangguan, Pengukuran Bangku, dan Evaluasi Kinerja Servo</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyediakan panduan sistematis untuk mengukur kinerja aktual motor servo di bangku uji, menafsirkan kode gangguan umum, serta melakukan verifikasi akhir.</p>

  <details>
  <summary><h3>A. Alat Ukur dan Pengaturan Pengujian Bangku (Oscilloscope & Scope Internal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan pengukuran gelombang waktu nyata untuk mengevaluasi respons arus, kecepatan, dan galat mengikuti tanpa merusak perangkat.</p>
  <h4>Poin bahasan</h4>
  <p>Peran <em>software oscilloscope</em> internal drive untuk merekam variabel digital tersinkronisasi (<em>i_q, ω, e_pos</em>); peran osiloskop eksternal dengan probe diferensial bertegangan tinggi untuk mengukur PWM dan derau kabel encoder; prinsip isolasi pengukuran.</p>
  <h4>Definisi & notasi</h4>
  <p>Laju cuplik tampilan rekaman harus <em>≥ 10 × f_signal</em> yang diamati; probe arus klem Hall minimal berlebar pita 10× frekuensi PWM [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Saat menguji <em>overshoot</em> kecepatan pada langkah 50 ms, rekaman dengan waktu cuplik 0,5 ms/titik menampilkan bentuk transien yang tajam, sedangkan log PLC 20 ms/titik menyembunyikan lonjakan puncak sebenarnya.</p>
  <h4>Contoh & latihan</h4>
  <p>Susun daftar empat sinyal minimal yang selalu diplot bersamaan saat mengevaluasi gangguan lonjakan posisi (referensi kecepatan, kecepatan aktual, galat posisi, arus <em>i_q</em>). Latihan: mengapa probe tanah osiloskop biasa berbahaya pada pengukuran bus DC 565 V?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kalibrasi ruang anekoik EMC.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan sarana verifikasi langsung bagi seluruh metrik Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan penalaan hanya berdasarkan gerak kasat mata tanpa pernah melihat grafik arus dan galat mengikuti.</p>
  </details>

  <details>
  <summary><h3>B. Diagnostik Gejala Mekanis vs Kelistrikan: Getaran, Dering, dan Bunyi Kasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan akar masalah gangguan getaran berdasarkan frekuensi dominan serta kondisinya (diam vs bergerak).</p>
  <h4>Poin bahasan</h4>
  <p>Matriks pembeda: desis tinggi 500–2.000 Hz saat diam (penguatan proporsional/derau encoder terlalu tinggi); raungan 100–400 Hz saat bergerak (resonansi kopling mekanis); ayunan lambat 1–5 Hz (integral terlalu tinggi atau <em>backlash</em>); bunyi ketukan periodik (bantalan aus atau <em>cogging</em>).</p>
  <h4>Definisi & notasi</h4>
  <p>Analisis spektrum FFT kecepatan menunjukkan puncak tetap di <em>f_res</em> (mekanis) vs puncak berpindah mengikuti <em>n / 60</em> (ketidakseimbangan/bantalan/<em>cogging</em>) [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Jika motor bergetar tajam di 260 Hz bahkan saat beban dilepas dan diputar pelan, kemungkinan besar bukan resonansi beban melainkan filter kecepatan atau gain arus terlalu agresif. Bila getaran muncul hanya saat kopling terpasang, arahkan pemeriksaan ke kekakuan mekanis.</p>
  <h4>Contoh & latihan</h4>
  <p>Klasifikasikan tiga gejala berikut: (a) osilasi pelan 2 Hz saat diam di posisi; (b) lengkingan 1,2 kHz berubah seiring kenaikan kecepatan; (c) hentakan hanya saat berbalik arah. Latihan: tuliskan tindakan uji cepat untuk membuktikannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis getaran spektrometer akustik bantalan tingkat ahli pemeliharaan tidak dibahas detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pengetahuan frekuensi resonansi Bab 14.B dan <em>cogging</em> Bab 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti motor servo baru ketika akar masalah sebenarnya adalah baut flens kendur atau <em>gain</em> terlalu tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Penelusuran Kode Gangguan Utama: Overcurrent, Overvoltage, dan Following Error</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri penyebab tercepat dari empat gangguan penggerak servo paling sering muncul di lapangan.</p>
  <h4>Poin bahasan</h4>
  <p><em>Overcurrent / Short-circuit</em> (korslet kabel, parameter lilitan salah, offset encoder meleset); <em>Overvoltage</em> (resistor pengereman putus/kecil, deselerasi terlalu cepat); <em>Following Error</em> (beban macet, batas arus terlalu rendah, salah arah umpan balik); <em>Encoder Loss</em> (kabel putus, derau EMI).</p>
  <h4>Definisi & notasi</h4>
  <p>Pohon keputusan terurut: periksa daya/bus → periksa kabel/konektor → uji putar bebas tanpa beban → verifikasi parameter batas arus/offset [S1][S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Gangguan <em>Following Error</em> yang langsung muncul sepersekian detik setelah <em>enable</em> aktif hampir selalu menandakan polaritas umpan balik encoder terbalik (umpan balik positif alih-alih negatif) atau rem mekanis gagal terbuka.</p>
  <h4>Contoh & latihan</h4>
  <p>Tentukan tiga pemeriksaan berurutan saat drive menampilkan <em>Overvoltage</em> hanya pada saat menurunkan sumbu Z vertikal (cek resistor pengereman, tegangan jala, serta waktu deselerasi). Latihan: rancang langkah uji aman saat <em>Overcurrent</em> berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan papan PCB daya inverter tingkat komponen bukan cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perlindungan fisik Bab 16 dan antarmuka encoder Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>reset</em> paksa berulang kali pada gangguan <em>Overcurrent</em> tanpa melepas kabel motor untuk mengisolasi korsleting.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Kinerja Akhir: Repeatability, Suhu Stabil, dan Uji Ketahanan Siklus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol penerimaan teknis (<em>Factory Acceptance Test</em>) motor servo dengan tolok ukur kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ketepatan posisi berulang 30–100 siklus dua arah (evaluasi celah arah balik); uji jalan beban penuh hingga suhu motor stabil (<em>ΔT &lt; 2 K/jam</em>); perekaman nilai arus RMS aktual dibanding rating S1 dan tegangan puncak bus DC.</p>
  <h4>Definisi & notasi</h4>
  <p>Batas aman terima: <em>T_rms,actual ≤ 0,85 T_S1</em>; <em>V_dc,max ≤ 0,92 V_trip</em>; suhu belitan &lt; kelas isolasi (IEC 60034-1) [S3] dan kriteria kalang tertutup [S4].</p>
  <h4>Rumus & prosedur</h4>
  <p>Selama uji jalan penuh 4 jam pada lini pengemasan, pengukuran suhu casing stator stabil di 68°C pada ambien 32°C dan arus RMS aktual terbaca 3,8 A dari rating 5,0 A — memastikan margin keandalan jangka panjang memadai [S3][S4].</p>
  <h4>Contoh & latihan</h4>
  <p>Buat tabel kriteria lulus/gagal (5 baris) untuk penerimaan sistem sumbu X/Y baru: waktu penetapan, <em>overshoot</em>, <em>following error</em> puncak, <em>T_rms</em>, dan uji fungsi STO. Latihan: sebutkan alasan uji dilakukan dua arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sertifikasi keselamatan pabrik eksternal pihak ketiga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi rating termal Bab 17 dan keselamatan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan mesin segera setelah satu kali uji gerak berhasil 5 menit tanpa memeriksa kenaikan suhu tunak dan arus RMS.</p>
  </details>

  <details>
  <summary><h3>E. Checklist Pemeliharaan Preventif dan Evaluasi Umur Pakai Servo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal pemeliharaan berkala agar keandalan sistem servo tetap tinggi sepanjang masa operasi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeriksaan berkala kekencangan kopling dan baut motor; pembersihan sirip pendingin dan filter kipas drive; pengujian kapasitas baterai encoder absolut multi-turn bila ada; pengecekan kondisi sikat (khusus servo DC) serta verifikasi respons fungsi keselamatan tahunan.</p>
  <h4>Definisi & notasi</h4>
  <p>Indikator kesehatan tren: kenaikan arus RMS diam &gt; 15% menandakan peningkatan gesekan bantalan/rel; perubahan riak suhu resistor rem menandakan penuaan atau beban berlebih [S2][S3].</p>
  <h4>Rumus & prosedur</h4>
  <p>Mencatat baseline arus tanpa beban dan suhu bantalan saat mesin baru diterima memungkinkan tim pemeliharaan mendeteksi kerusakan rel linear beberapa minggu lebih awal sebelum motor mengalami trip mendadak di jam sibuk produksi.</p>
  <h4>Contoh & latihan</h4>
  <p>Susun jadwal perawatan 3 lapis (bulanan, per 6 bulan, tahunan) untuk sel robotika 3-sumbu servo AC lengkap dengan parameter yang dicatat. Latihan: kapan baterai encoder absolut wajib diganti secara preventif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrak layanan purna jual vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup siklus hidup rekayasa motor servo dalam buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap motor servo AC bebas perawatan berarti tidak perlu membersihkan kipas pendingin atau memeriksa koneksi kabel dan bantalan.</p>
  </details>

</details>
