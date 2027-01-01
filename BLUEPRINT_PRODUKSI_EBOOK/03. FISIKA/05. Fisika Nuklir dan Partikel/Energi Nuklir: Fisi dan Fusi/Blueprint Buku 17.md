<h1>Fisi Nuklir: Mekanisme dan Penampang Lintang Neutron</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Penampang lintang fisi U-235, U-238, Pu-239, dan U-233; model tetes cairan Bohr-Wheeler dan compound nucleus; penghalang fisi ganda Strutinsky; resonansi Breit-Wigner dan pelebaran Doppler; pelepasan energi ~200 MeV/fisi; neutron prompt (spektrum Watt) dan neutron tunda (6 grup Keepin, beta = 0,0065); moderasi; produk fisi dan keracunan Xe-135/Sm-149; panas peluruhan; serta persamaan kinetika titik dasar. TIDAK membahas rekayasa termohidrolik dan desain konstruksi reaktor (dibahas di Buku 18, Fisika Nuklir dan Partikel).</p>

<p><strong>Daftar Rujukan Utama:</strong> Lamarsh, J. R., &amp; Baratta, A. J. (2018). <em>Introduction to Nuclear Engineering</em> (ed. ke-4). Pearson. | Wesson, J. (2011). <em>Tokamaks</em> (ed. ke-4). Oxford University Press.</p>

<details>
<summary><h2>Bab 1: Energetika dan Mekanisme Dasar Fisi Nuklir</h2></summary>
<p><strong>Catatan:</strong> Menghitung energi ikat, nilai-Q, dan pembagian energi ~200 MeV per peristiwa fisi.</p>
  <details>
  <summary><h3>A. Energi Ikat per Nukleon dan Motivasi Fisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelepasan energi dari inti berat menuju dua fragmen bermassa sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pelepasan energi total fisi U-235 menggunakan kurva energi ikat semi-empiris Weizsäcker.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan B/A dari ~7,6 MeV/nukleon (U-235) ke ~8,5 MeV/nukleon (fragmen A~118); peran energi Coulomb.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q = sum (B_produk) - sum (B_reaktan) ~ 235 x (8,5 - 7,6) ~ 200 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil energi ikat per nukleon inti berat (~7,6 MeV) dan fragmen (~8,5 MeV); (2) hitung selisihnya (~0,85-0,9 MeV); (3) kalikan dengan jumlah nukleon ~236.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fisi 1 gram U-235 (2,56 x 10^21 inti) melepaskan energi sekitar 2,56 x 10^21 x 200 MeV = 8,2 x 10^10 J ~ 1 MW-hari! Latihan: Berapa banyak reaksi fisi per detik yang diperlukan untuk daya termal 1 GW? Jawaban: 10^9 W / (3,2 x 10^(-11) J/fisi) = 3,1 x 10^19 fisi/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain teras dan pendinginan reaktor dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi fisi berasal dari hilangnya jumlah nukleon (jumlah nukleon A selalu kekal).</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Energi ~200 MeV per Fisi U-235</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan energi langsung (prompt) yang dapat dipulihkan dari energi neutrino yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menginventarisasi keenam komponen energi fisi: kinetik fragmen, neutron, gamma, beta, dan antineutrino.</p>
  <h4>Poin bahasan</h4>
  <p>Fragmen (~168 MeV), neutron prompt (~5 MeV), gamma prompt (~7 MeV), beta fragmen (~8 MeV), gamma tunda (~7 MeV), antineutrino (~12 MeV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_total ~ 207 MeV; E_recoverable (tanpa antineutrino) ~ 195-200 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Daftar tiap produk reaksi fisi; (2) tandai komponen lokal (fragmen/beta/gamma) vs kabur (antineutrino); (3) jumlahkan energi termal efektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sekitar 84% energi yang terpulihkan (~168 MeV dari ~200 MeV) langsung muncul sebagai energi kinetik dua fragmen fisi yang berhenti dalam jarak beberapa mikrometer di bahan bakar. Latihan: Mengapa ~12 MeV energi antineutrino tidak pernah menjadi panas di dalam reaktor? Jawaban: Karena antineutrino menembus seluruh struktur reaktor tanpa berinteraksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan panas peluruhan (decay heat) sesudah shutdown dirinci di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 1.A ke Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan energi antineutrino sebagai daya termal yang memanaskan pendingin.</p>
  </details>
  <details>
  <summary><h3>C. Fisil, Fertile, dan Fissionable: Klasifikasi Isotop</h3></summary>
  <p><strong>Catatan:</strong> Membedakan isotop yang dapat mengalami fisi neutron termal dari yang memerlukan neutron cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan U-235, Pu-239, U-233, U-238, dan Th-232 berdasarkan energi ambang fisi.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat genap-ganjil energi pasangan (pairing term); isotop fisil (U-235, Pu-239, U-233); isotop fertile (U-238, Th-232).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U-235 + n -&gt; U-236* (energi eksitasi &gt; barrier fisi); U-238 + n -&gt; U-239* (memerlukan E_n &gt; ~1 MeV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek jumlah neutron N inti target (genap vs ganjil); (2) bandingkan energi pemisahan neutron S_n inti majemuk terhadap tinggi penghalang fisi E_f; (3) tentukan apakah fisi termal mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada U-235 (Z=92, N=143 ganjil), tangkapan neutron termal menghasilkan energi eksitasi S_n = 6,5 MeV yang melampaui penghalang fisi E_f = 5,7 MeV, sehingga U-235 bersifat fisil. Sebaliknya, pada U-238 (genap-genap), S_n = 4,8 MeV &lt; E_f = 6,2 MeV sehingga butuh neutron cepat &gt;1 MeV. Latihan: Mengapa Pu-239 juga bersifat fisil termal? Jawaban: Karena N=145 ganjil sehingga membentuk Pu-240* genap-genap dengan S_n di atas penghalang fisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Siklus bahan bakar thorium dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 1.B ke Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut U-238 sebagai isotop 'tidak bisa berfisi' (ia dapat berfisi dengan neutron cepat di atas ~1 MeV).</p>
  </details>
  <details>
  <summary><h3>D. Energi Pemisahan Neutron vs Tinggi Penghalang Fisi</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi syarat ambang fisi cepat menggunakan parameter eksitasi inti majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung E_th = E_f - S_n untuk memprediksi isotop ber-ambang rendah vs tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Peran energi pasangan delta_p dalam rumus Weizsäcker; tabel perbandingan U-233, U-235, U-238, Th-232.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_exc = E_n,cm + S_n; syarat fisi: E_exc &gt;= E_f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung S_n = [m(A,Z) + m_n - m(A+1,Z)] c^2; (2) bandingkan dengan penghalang fisi eksperimental E_f; (3) hitung energi ambang neutron cepat jika S_n &lt; E_f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk U-238, selisih E_f - S_n = 6,2 - 4,8 = 1,4 MeV (secara praktis fisi mulai signifikan di sekitar 1,0-1,2 MeV akibat tunneling kuantum menembus puncak penghalang). Latihan: Jika S_n &gt; E_f seperti pada U-235, berapakah ambang energi neutronnya? Jawaban: Nol (dapat berfisi pada neutron termal 0,0253 eV atau lebih rendah).</p>
  <h4>Batas Cakupan</h4>
  <p>Tunneling sub-penghalang isomer fisi dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 1.C ke Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek tunneling kuantum ketika E_n sedikit di bawah ambang klasik E_f - S_n.</p>
  </details>
  <details>
  <summary><h3>E. Fisi Spontan dan Konsekuensinya pada Isotop Berat</h3></summary>
  <p><strong>Catatan:</strong> Memahami peluruhan fisi tanpa pemicu neutron pada nuklida ber-Z sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu paruh fisi spontan sebagai fungsi parameter fisibilitas Z^2/A.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh Cf-252 (sumber neutron laboratorium) dan U-238 (waktu paruh ~8 x 10^15 tahun); batas kestabilan Z &gt; 100.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas klasik Bohr-Wheeler: Z^2 / A ~ 48-50 (penghalang fisi lenyap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Z^2/A inti induk; (2) evaluasi eksponensial penetrasi penghalang Gamow; (3) bandingkan cabang fisi spontan terhadap peluruhan alfa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cf-252 (Z=98, A=252, Z^2/A = 38,1) memiliki cabang fisi spontan ~3,1% yang memancarkan rata-rata 3,76 neutron per fisi, menjadikannya sumber neutron kalibrasi yang kompak. Latihan: Berapa Z^2/A untuk U-235? Jawaban: 92^2 / 235 = 36,0 (fisi spontan sangat jarang dibanding Cf-252).</p>
  <h4>Batas Cakupan</h4>
  <p>Fisi spontan sebagai background detektor WIMP telah dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 1.D ke Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fisi spontan tidak membutuhkan tunneling penghalang potensial.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur 4 blok dari mekanisme Bohr-Wheeler hingga keracunan Xenon-135.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan navigasi 18 bab dan 91 subbab buku Fisi Nuklir.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Energetika &amp; Model Tetes Cairan (Bab 1-5, 26 subbab); Blok II Penampang Lintang &amp; Resonansi (Bab 6-9, 20 subbab); Blok III Emisi Neutron Prompt/Tunda &amp; Fragmen (Bab 10-14, 25 subbab); Blok IV Reaksi Berantai Dasar, Produk Fisi, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 bab total, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kuasai energetika dan barrier Bohr-Wheeler di Blok I; (2) pelajari penampang lintang sigma_f/sigma_c dan Breit-Wigner di Blok II; (3) pahami neutron prompt, delayed (beta = 0,0065), dan distribusi massa fragmen di Blok III; (4) terapkan pada kinetika titik sederhana dan keracunan Xe-135 di Blok IV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang ingin menghitung periode reaktor akibat neutron tunda dapat langsung menuju Blok IV (Bab 15). Latihan: Di blok mana asimetri massa fragmen fisi dikaji? Jawaban: Blok III (Bab 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekayasa termohidrolik, desain pompa, dan keselamatan konstruksi PLTN (dibahas di Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2-3 &amp; 5-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal angka 585 barn tanpa memahami variasi 1/v dan resonansi di Blok II.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Tetes Cairan dan Kriteria Bohr-Wheeler</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kompetisi gaya permukaan nuklir dan tolakan elektrostatik Coulomb.</p>
  <details>
  <summary><h3>A. Deformasi Kuadrupol Inti dan Parameter alpha_2</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bentuk inti memanjang saat menuju pemisahan menjadi dua tetes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan luas permukaan dan energi Coulomb untuk deformasi elipsoidal kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi jari-jari R(theta) = R_0 (1 + alpha_2 P_2(cos theta)); kekekalan volume inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E_s = +(2/5) a_s A^(2/3) alpha_2^2; Delta E_c = -(1/5) a_c Z^2 A^(-1/3) alpha_2^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan deformasi kuadrupol dengan koreksi kekekalan volume; (2) hitung perubahan energi permukaan positif; (3) hitung perubahan energi Coulomb negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi permukaan mencoba menjaga inti tetap bulat (sferis), sedangkan tolakan Coulomb mendorong inti memanjang hingga terbelah dua. Latihan: Mengapa inti ringan seperti karbon tidak mudah berfisi? Jawaban: Karena suku Coulomb (Z^2) jauh lebih lemah daripada tegangan permukaan (A^(2/3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek kulit kuantum Strutinsky dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi permukaan dan Coulomb sama-sama turun saat inti terdeformasi memanjang.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Fisibilitas x dan Penghalang Fisi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat ketidakstabilan Bohr-Wheeler Z^2 / A &gt;= 2 a_s / a_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter fisibilitas x untuk berbagai nuklida berat dan titik lenyapnya barrier.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi x = (Z^2/A) / (Z^2/A)_crit; nilai kritis klasik ~48-50.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E_tot = [ (2/5) a_s A^(2/3) - (1/5) a_c Z^2 A^(-1/3) ] alpha_2^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jumlahkan Delta E_s dan Delta E_c; (2) atur koefisien alpha_2^2 = 0 untuk mendapat (Z^2/A)_crit = 2 a_s / a_c; (3) evaluasi x = (Z^2/A) / (Z^2/A)_crit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan konstanta Weizsäcker a_s = 17,8 MeV dan a_c = 0,711 MeV, (Z^2/A)_crit = 2(17,8)/0,711 = 50,1. Untuk U-236, Z^2/A = 35,9 sehingga x = 0,716 (stabil sementara oleh penghalang ~6 MeV). Latihan: Mengapa tidak ada unsur stabil di alam dengan Z &gt; 120? Jawaban: Karena x &gt; 1 sehingga inti langsung membelah seketika tanpa penghalang klasik.</p>
  <h4>Batas Cakupan</h4>
  <p>Prediksi pulau stabilitas superberat bergantung pada efek kulit kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 2.A ke Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan faktor 2 dalam syarat kritis sehingga memperoleh (Z^2/A)_crit ~ 25.</p>
  </details>
  <details>
  <summary><h3>C. Titik Pelana (Saddle Point) dan Titik Putus (Scission Point)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan profil energi potensial sepanjang koordinat deformasi hingga dua fragmen terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tinggi penghalang di saddle point dari pelepasan energi kinetik Coulomb setelah scission.</p>
  <h4>Poin bahasan</h4>
  <p>Energi aktivasi fisi E_f; tolakan Coulomb fragmen di titik scission (~168 MeV TKE).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TKE ~ Z_1 Z_2 e^2 / (4 pi eps_0 (R_1 + R_2)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi puncak energi potensial (saddle point); (2) lanjutkan elongasi hingga leher inti putus (scission); (3) hitung energi kinetik total dari tolakan Coulomb kedua fragmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pembelahan U-236 menjadi dua fragmen simetris Z_1=Z_2=46 dengan jarak pusat R_1+R_2 ~ 18 fm, TKE ~ (46^2 x 1,44 MeV fm) / 18 fm = 169 MeV, sangat cocok dengan nilai terukur ~168 MeV! Latihan: Dari mana asal energi eksitasi internal fragmen (~30 MeV)? Jawaban: Dari energi deformasi fragmen saat baru terputus dari bentuk lonjong ke bulat.</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi dinamika fision TDHF berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 2.B ke Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi kinetik fragmen muncul sebelum inti melewati titik pelana.</p>
  </details>
  <details>
  <summary><h3>D. Asimetri Deformasi dan Keterbatasan Model Tetes Cairan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena teramati yang gagal dijelaskan model tetes cairan murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan kegagalan model tetes cairan dalam memprediksi pembelahan massa asimetris U-235.</p>
  <h4>Poin bahasan</h4>
  <p>Prediksi klasik: puncak simetris A_1 = A_2 = 118; realitas eksperimen: puncak ganda A ~ 95 dan A ~ 139.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa puncak ~ 139 / 95 ~ 1,46.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan kurva hasil fisi simetris model tetes cairan dengan data eksperimen U-235; (2) amati lembah dalam di A ~ 118; (3) hubungkan puncak berat ke bilangan ajaib kulit N = 82 dan Z = 50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fisi termal U-235, kemungkinan mendapat dua fragmen tepat sama besar (A=118) ratusan kali lebih kecil daripada mendapat pasangan A~95 dan A~139. Latihan: Apa yang memperbaiki kegagalan model tetes cairan ini? Jawaban: Koreksi energi kulit kuantum (shell correction) untuk fragmen ajaib ganda Sn-132.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail distribusi massa dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 2.C ke Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira model tetes cairan klasik sudah memprediksi puncak ganda fragmen fisi U-235.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Model Tetes Cairan untuk Estimasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan model Bohr-Wheeler cukup akurat untuk analisis orde besaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan parameter x dan rumus Coulomb scission untuk memprediksi tren energi dan stabilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Tren Z^2/A; TKE linier terhadap Z^2 / A^(1/3) (sistematika Viola).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TKE (MeV) ~ 0,1189 Z^2 / A^(1/3) + 7,3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Z^2 / A^(1/3) inti majemuk; (2) terapkan rumus sistematika Viola; (3) bandingkan dengan energi total ~200 MeV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk U-236 (Z=92, A=236), Z^2/A^(1/3) = 8464 / 6,180 = 1.370, memberi TKE = 0,1189(1.370) + 7,3 = 170,2 MeV. Latihan: Mengapa Pu-240 menghasilkan TKE sedikit lebih besar daripada U-236? Jawaban: Karena nilai Z^2/A^(1/3) plutonium lebih besar (Z=94).</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi ke koreksi penghalang ganda kuantum dimulai di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sistematika Viola untuk inti ringan A &lt; 200 di luar jangkauan kalibrasinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penghalang Fisi Ganda dan Pembentukan Compound Nucleus</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan konsep inti majemuk Bohr dengan struktur kulit kuantum.</p>
  <details>
  <summary><h3>A. Hipotesis Compound Nucleus (Niels Bohr)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan dua tahap: penangkapan neutron dan peluruhan kompetitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hasil peluruhan inti majemuk tidak mengingat cara pembentukannya (selain E, J, Pi).</p>
  <h4>Poin bahasan</h4>
  <p>Waktu hidup compound nucleus (~10^(-14) - 10^(-16) s); perbandingan waktu lintasan neutron (~10^(-21) s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n + U-235 -&gt; U-236* -&gt; [fisi | gamma | neutron].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk inti majemuk pada energi eksitasi E_exc = S_n + E_n,cm; (2) distribusikan energi ke banyak nukleon; (3) hitung peluang cabang menggunakan rasio lebar peluruhan Gamma_f / Gamma_tot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menangkap neutron termal, U-236* bertahan jutaan kali lebih lama daripada waktu melintas neutron melintasi inti, cukup untuk melupakan arah datang neutron awal. Latihan: Apa arti rasio Gamma_f / Gamma_gamma bagi reaktor? Jawaban: Rasio peluang inti majemuk berfisi dibanding sekadar memancarkan gamma tangkapan (sigma_f / sigma_c).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teori reaksi langsung non-compound tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2-3; lanjut ke Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fisi terjadi seketika sebagai tabrakan biliar dua benda.</p>
  </details>
  <details>
  <summary><h3>B. Kompetisi Kanal Fisi vs Tangkapan Radiatif (alpha = sigma_c/sigma_f)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi rasio capture-to-fission yang menentukan efisiensi pemanfaatan bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung alpha dan parameter reproduksi eta = nu / (1 + alpha) untuk U-235 dan Pu-239.</p>
  <h4>Poin bahasan</h4>
  <p>U-235 termal: sigma_f = 585 b, sigma_c = 99 b; Pu-239 termal: sigma_f = 750 b, sigma_c = 270 b.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>alpha = sigma_c / sigma_f; eta = nu * sigma_f / (sigma_f + sigma_c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil data sigma_f dan sigma_c pada energi termal 0,0253 eV; (2) hitung alpha = sigma_c/sigma_f; (3) hitung eta sebagai neutron baru per neutron yang terserap bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk U-235 termal (sigma_f=585 b, sigma_c=99 b, nu=2,43), alpha = 0,169 (sekitar 15% serapan menjadi U-236 tanpa fisi) dan eta = 2,43 x 585 / 684 = 2,08. Latihan: Hitung eta untuk Pu-239 termal (sigma_f=750 b, sigma_c=270 b, nu=2,87). Jawaban: 2,87 x 750 / 1020 = 2,11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaruh racun moderator terhadap faktor pemanfaatan termal dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 3.A ke Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap neutron yang diserap U-235 selalu menghasilkan reaksi fisi (lupa 15% tangkapan radiatif).</p>
  </details>
  <details>
  <summary><h3>C. Penghalang Fisi Ganda (Double-Humped Barrier) Strutinsky</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya isomer bentuk (shape isomers) dan resonansi sub-penghalang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami sumur potensial kedua akibat superposisi energi kulit kuantum di atas tetes cairan.</p>
  <h4>Poin bahasan</h4>
  <p>Sumur I (deformasi dasar), puncak dalam A, sumur II (superdeformed), puncak luar B; isomer fisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V(alpha_2) = V_LDM(alpha_2) + delta E_shell(alpha_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gambar kurva potensial V_LDM; (2) tambahkan osilasi energi kulit Strutinsky; (3) identifikasi dua puncak (A, B) dan sumur metastabil di antaranya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aktinida seperti U-236 dan Pu-240, sumur kedua muncul sekitar 2-3 MeV di atas keadaan dasar, menjebak inti sebagai isomer bentuk dengan waktu paruh nanodetik hingga milidetik sebelum berfisi. Latihan: Apa tanda eksperimental jelas adanya sumur potensial kedua? Jawaban: Pengelompokan tajam puncak resonansi fisi sub-penghalang (intermediate structure).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mikroskopik Hartree-Fock-Bogoliubov berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 3.B ke Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambarkan penghalang fisi aktinida nyata sebagai satu puncak parabola tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Tingkat Energi dan Paritas di Titik Pelana</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana saluran fisi Bohr menentukan anisotropi sudut fragmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bahwa di atas puncak penghalang, hampir seluruh energi eksitasi berubah menjadi deformasi sehingga inti 'dingin'.</p>
  <h4>Poin bahasan</h4>
  <p>Saluran transisi K (proyeksi momentum sudut pada sumbu simetri); distribusi sudut fragmen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W(theta) ~ 1 + A_2 cos^2(theta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan bilangan kuantum K di atas saddle point; (2) periksa perbedaan energi di atas penghalang; (3) tafsirkan anisotropi sudut fragmen pada fisi neutron cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dekat ambang fisi neutron cepat, hanya sedikit saluran transisi K terbuka sehingga fragmen memancar sangat anisotropik terhadap arah berkas neutron datang. Latihan: Bagaimana distribusi sudut fragmen untuk fisi neutron termal U-235? Jawaban: Isotropik sempurna (karena gelombang-s l=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail koefisien Clebsch-Gordan dirujuk ke fisika nuklir lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 3.C ke Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira inti majemuk selalu tetap sangat panas saat melewati puncak saddle point.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Data Nuklir: ENDF dan JANIS</h3></summary>
  <p><strong>Catatan:</strong> Mengenali basis data resmi untuk penampang lintang fisi dan hasil produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui tempat mengambil data sigma_f(E) terverifikasi dari IAEA/OECD-NEA.</p>
  <h4>Poin bahasan</h4>
  <p>Pustaka ENDF/B-VIII.0, JEFF-3.3, JENDL-5; perangkat lunak penjelajah JANIS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi referensi termal standar: E_0 = 0,0253 eV (v_0 = 2.200 m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Buka basis data JANIS atau IAEA NDS; (2) pilih reaksi MT=18 (fisi) dan MT=102 (tangkapan radiatif); (3) ekspor tabel sigma(E) dari 10^(-5) eV hingga 20 MeV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai sigma_f(U-235) = 585 b dan sigma_c(U-235) = 99 b di 0,0253 eV merupakan angka evaluasi standar yang diverifikasi lintas ribuan pengukuran. Latihan: Apa kode reaksi MT standar dalam format ENDF untuk reaksi fisi? Jawaban: MT = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan kode transportasi MCNP/OpenMC dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil angka penampang lintang tanpa mencantumkan energi acuan (0,0253 eV vs rata-rata spektrum Maxwellian).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penampang Lintang Mikroskopik dan Makroskopik</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan peluang interaksi satu inti dengan jarak bebas rata-rata neutron di bahan.</p>
  <details>
  <summary><h3>A. Definisi Barn dan Penampang Lintang Mikroskopik</h3></summary>
  <p><strong>Catatan:</strong> Mengukur luas target efektif satu inti terhadap jenis interaksi spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sigma_t = sigma_s + sigma_a dan sigma_a = sigma_f + sigma_c.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan 1 barn = 10^(-24) cm^2; pemecahan kanal elastis, inelastis, tangkapan radiatif, dan fisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_t = sigma_e + sigma_i + sigma_f + sigma_c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi jenis reaksi neutron; (2) jumlahkan semua kanal parsial untuk sigma_t; (3) konversi ke cm^2 saat menghitung laju reaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk U-235 termal, sigma_a = 585 + 99 = 684 b = 6,84 x 10^(-22) cm^2, sementara sigma_s hanya sekitar 15 b. Latihan: Berapa fraksi serapan termal U-235 yang berakhir menjadi fisi? Jawaban: 585 / 684 = 85,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penampang lintang struktur dan pendingin dirinci pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sigma_f ke dalam sigma_t tanpa menyadari sigma_f sudah termasuk di dalam sigma_a.</p>
  </details>
  <details>
  <summary><h3>B. Penampang Lintang Makroskopik Sigma = N sigma</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang interaksi per sentimeter lintasan di dalam padatan bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi rapat massa rho dan massa molar M menjadi kerapatan atom N dan nilai Sigma.</p>
  <h4>Poin bahasan</h4>
  <p>N = rho N_A / M; satuan Sigma adalah cm^(-1); sifat aditif Sigma_campuran = sum N_i sigma_i.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sigma = N * sigma; lambda = 1 / Sigma (jarak bebas rata-rata).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kerapatan jumlah atom N dalam cm^(-3); (2) kalikan dengan sigma dalam cm^2; (3) evaluasi jarak bebas rata-rata lambda = 1/Sigma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk logam uranium murni U-235 (rho = 19,1 g/cm^3, M = 235 g/mol), N = 4,89 x 10^22 atom/cm^3, sehingga Sigma_f = 4,89 x 10^22 x 585 x 10^(-24) = 28,6 cm^(-1) dan lambda_f = 0,035 cm (0,35 mm!). Latihan: Apa konsekuensi jarak bebas fisi yang hanya 0,35 mm? Jawaban: Neutron termal langsung terserap di lapisan permukaan tipis bahan bakar (self-shielding spasial).</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi fluks di dalam pin bahan bakar UO_2 dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 4.A ke Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan N (cm^(-3)) langsung dengan sigma (barn) tanpa faktor 10^(-24).</p>
  </details>
  <details>
  <summary><h3>C. Hukum Atenuasi Eksponensial dan Laju Reaksi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung intensitas berkas neutron yang menembus lempeng target setebal x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan I(x) = I_0 exp(-Sigma_t x) dan menghubungkan laju reaksi dengan fluks skalar phi.</p>
  <h4>Poin bahasan</h4>
  <p>Fluks neutron phi = n v (cm^(-2) s^(-1)); laju reaksi R = Sigma phi (reaksi/cm^3/s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I(x) = I_0 e^(-Sigma_t x); R_f = Sigma_f * phi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan fluks neutron phi dan tebal lempeng x; (2) hitung peluang lolos exp(-Sigma_t x); (3) hitung laju reaksi per cm^3 per detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fluks termal phi = 10^13 cm^(-2) s^(-1) dan Sigma_f = 0,1 cm^(-1) (UO_2 diperkaya rendah), laju fisi adalah 10^12 fisi/(cm^3 s), setara kerapatan daya ~32 W/cm^3. Latihan: Berapa tebal lempeng untuk menghentikan 99% berkas jika Sigma_t = 2 cm^(-1)? Jawaban: x = -ln(0,01)/2 = 2,30 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan difusi neutron penuh dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 4.B ke Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketebalan paruh (half-value layer) sama dengan 1/Sigma (sebenarnya ln(2)/Sigma = 0,693/Sigma).</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan Energi: Hukum 1/v pada Energi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa neutron lambat jauh lebih efektif memicu fisi U-235.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sigma_a(E) ~ 1/v ~ 1/sqrt(E) dari waktu singgah neutron di dekat inti target.</p>
  <h4>Poin bahasan</h4>
  <p>Energi termal 0,0253 eV (v = 2.200 m/s); konstansi laju reaksi (n sigma v = konstan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma(E) = sigma(E_0) * sqrt(E_0 / E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan nilai acuan E_0 = 0,0253 eV; (2) periksa apakah E berada di wilayah 1/v (di bawah resonansi); (3) hitung sigma(E).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika neutron didinginkan dari 0,0253 eV ke 0,0063 eV (faktor 4 lebih kecil), sigma_f U-235 naik faktor sqrt(4) = 2 kali lipat (~1.170 barn). Latihan: Mengapa densitas daya dalam hukum 1/v tidak bergantung pada suhu spektrum neutron? Jawaban: Karena perkalian sigma(v) * v bernilai konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi faktor Westcott g(T) untuk penyimpangan dari 1/v disinggung pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 4.C ke Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hukum 1/v tetap berlaku di dalam wilayah resonansi eV-keV.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perbandingan Termal vs Cepat (U-235 vs U-238)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan orde besaran sigma_f di energi 0,0253 eV dan 1 MeV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan perlunya moderator dalam reaktor termal berbasis uranium alam/diperkaya rendah.</p>
  <h4>Poin bahasan</h4>
  <p>U-235: ~585 b (termal) vs ~1,2 b (cepat); U-238: ~0 b (termal) vs ~0,02-0,5 b (cepat di atas 1 MeV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sigma_f(termal)/sigma_f(cepat) untuk U-235 ~ 500x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan energi rata-rata neutron baru fisi (~2 MeV) terhadap energi termal (0,0253 eV); (2) nilai penurunan sigma_f tanpa moderator; (3) perhatikan keuntungan pengayaan U-235.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Neutron hasil fisi lahir pada energi rata-rata 2 MeV (di mana sigma_f U-235 hanya ~1,2 barn). Dengan memperlambatnya ke 0,0253 eV lewat moderator, peluang fisi melonjak hampir 500 kali! Latihan: Mengapa reaktor cepat memerlukan pengayaan bahan bakar lebih tinggi (~20% Pu/U-235)? Jawaban: Karena penampang lintang fisi cepat jauh lebih kecil daripada termal.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses moderasi tumbukan elastis dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka 585 barn saat menghitung laju fisi di teras reaktor neutron cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Wilayah Resonansi dan Rumus Breit-Wigner</h2></summary>
<p><strong>Catatan:</strong> Memahami puncak tajam penampang lintang di rentang eV hingga keV.</p>
  <details>
  <summary><h3>A. Rumus Resonansi Tunggal Breit-Wigner</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bentuk puncak Lorentzian penampang lintang di sekitar tingkat inti majemuk E_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi puncak sigma_c(E) dan lebar penuh setengah maksimum (FWHM = Gamma).</p>
  <h4>Poin bahasan</h4>
  <p>Lebar parsial Gamma_n, Gamma_gamma, Gamma_f; faktor statistik spin g; batas unitaritas puncak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sigma_c(E) = pi lambda_bar^2 g [Gamma_n Gamma_gamma / ((E - E_0)^2 + (Gamma/2)^2)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi energi resonansi E_0 dan lebar total Gamma; (2) evaluasi puncak saat E = E_0; (3) bandingkan tinggi puncak terhadap batas geometri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada U-238, resonansi raksasa pertama muncul pada E_0 = 6,67 eV dengan puncak tangkapan radiatif sigma_c melampaui 20.000 barn! Latihan: Apa arti fisis lebar energi resonansi Gamma terhadap umur keadaan inti majemuk tau? Jawaban: Gamma * tau = hbar (semakin sempit resonansi, semakin lama umur inti majemuk).</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme matriks-R multi-level berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lebar parsial Gamma_f saat menghitung Gamma total pada U-235.</p>
  </details>
  <details>
  <summary><h3>B. Resonansi Raksasa U-238 (6,67 eV) dan Self-Shielding Energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa resonansi tajam menelan sebagian besar neutron di tepi pin bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung efek depresiasi fluks phi(E) tepat di puncak resonansi E_0.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak antar-resonansi U-238 (~20 eV); perisai diri energi (energy self-shielding); pengurangan peluang lolos resonansi p.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>phi(E) ~ 1 / [E (Sigma_s + Sigma_a(E))].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot lonjakan Sigma_a(E) di 6,67 eV; (2) amati penurunan tajam fluks lokal di energi tersebut; (3) nilai manfaat bahan bakar berbentuk batang (lumped) dibanding campuran homogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena resonansi 6,67 eV U-238 begitu tinggi, neutron di energi tersebut hampir seluruhnya diserap oleh lapisan tipis terluar pelet UO_2, melindungi inti pelet bagian dalam sehingga peluang lolos resonansi meningkat tajam! Latihan: Mengapa bahan bakar reaktor dibuat berbentuk batang terpisah, bukan larut merata di air? Jawaban: Untuk memaksimalkan self-shielding resonansi U-238.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema ekuivalensi Wigner dibahas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 5.A ke Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fluks neutron tetap mulus 1/E tepat di dalam puncak resonansi 6,67 eV.</p>
  </details>
  <details>
  <summary><h3>C. Pelebaran Doppler dan Umpan Balik Suhu Negatif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kenaikan suhu bahan bakar secara alami mengerem reaksi fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gerak termal inti U-238 melebarkan puncak resonansi dan meningkatkan serapan parasitik.</p>
  <h4>Poin bahasan</h4>
  <p>Luas di bawah kurva resonansi tetap konstan; tinggi puncak turun tetapi ekor melebar; penurunan fluks depression.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta_D = sqrt(4 E_0 k_B T / A) (lebar Doppler).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Naikkan suhu bahan bakar T; (2) hitung pelebaran lebar Doppler Delta_D ~ sqrt(T); (3) amati bahwa serapan efektif U-238 naik karena self-shielding berkurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk resonansi 6,67 eV pada U-238 (A=238), saat suhu bahan bakar naik dari 300 K ke 1.200 K, lebar Doppler Delta_D berlipat dua dari 0,054 eV ke 0,108 eV, menghasilkan koefisien suhu bahan bakar negatif yang menjaga keselamatan intrinsik reaktor! Latihan: Apakah pelebaran Doppler mengubah luas total di bawah kurva sigma(E) tunggal? Jawaban: Tidak, luasnya konstan; ia hanya mendistribusikan ulang penampang ke sayap resonansi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kinetika kecelakaan reaktivitas dirinci pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 5.B ke Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan suhu meningkatkan serapan karena luas integral resonansi bertambah.</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Termal Rendah Pu-239 (0,296 eV)</h3></summary>
  <p><strong>Catatan:</strong> Memahami konsekuensi keamanan dari puncak resonansi dekat wilayah termal pada bahan bakar MOX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan perilaku non-1/v Pu-239 (resonansi 0,296 eV) terhadap U-235.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan sigma_a dan alpha Pu-239 saat spektrum neutron mengeras (suhu moderator naik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_0(Pu-239) = 0,296 eV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan puncak spektrum Maxwellian (~0,05-0,08 eV pada T operasi) terhadap 0,296 eV; (2) evaluasi perubahan alpha saat T moderator naik; (3) catat efek terhadap margin kontrol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena memiliki resonansi kuat tepat di 0,296 eV dengan rasio alpha lebih besar, pergeseran spektrum neutron panas ke energi lebih tinggi meningkatkan tangkapan non-fisi pada Pu-239. Latihan: Mengapa bahan bakar MOX memerlukan lebih banyak batang kendali atau boron dibanding UO_2? Jawaban: Karena spektrum termalnya lebih keras sehingga efektivitas absorben termal turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan inti MOX dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 5.C ke Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi hukum 1/v murni untuk Pu-239 di sekitar 0,1-0,3 eV.</p>
  </details>
  <details>
  <summary><h3>E. Wilayah Resonansi Tak Terpecahkan (Unresolved Resonances)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan menuju wilayah mulus kontinum di atas beberapa keV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami kapan jarak antar-tingkat D menjadi lebih kecil daripada pelebaran Doppler dan resolusi eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Overlapping resonansi; deskripsi statistik rata-rata (strength function); transisi ke wilayah cepat MeV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D &lt; Delta_D pada E &gt; beberapa keV (untuk nuklida berat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan jarak tingkat rata-rata D dengan lebar Doppler; (2) ganti deskripsi puncak individu dengan penampang rata-rata; (3) gunakan tabel probabilitas multiband.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada U-235, jarak tingkat hanya ~0,5 eV sehingga wilayah unresolved dimulai lebih awal dibanding U-238 (yang jarak tingkatnya ~20 eV). Latihan: Mengapa struktur resonansi U-238 lebih mudah diukur secara terpisah di laboratorium? Jawaban: Karena sebagai inti genap-genap, kerapatan tingkat energinya jauh lebih jarang daripada U-235.</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke spektrum dan emisi neutron pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva mulus di atas 10 keV berarti tidak ada resonansi sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Neutron Prompt: Spektrum Watt dan Multiplisitas nu</h2></summary>
<p><strong>Catatan:</strong> Mengkaji sifat neutron yang lahir langsung dari fragmen panas dalam 10^(-14) detik.</p>
  <details>
  <summary><h3>A. Mekanisme Emisi dan Waktu Lahir Neutron Prompt</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penguapan neutron dari fragmen tereksitasi terhadap emisi scission.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan waktu lahir ~10^(-14) s dan fraksi dominan (&gt;99%) dari seluruh neutron fisi.</p>
  <h4>Poin bahasan</h4>
  <p>Penguapan dari fragmen bergerak penuh; jumlah rata-rata nu_p = 2,42 (U-235 termal); arah isotropik di kerangka fragmen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>nu_total = nu_p + nu_d; U-235: 2,43 = 2,42 + 0,01585 (termal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi eksitasi internal fragmen (~15-30 MeV); (2) lepaskan neutron hingga energi sisa &lt; S_n (~7 MeV); (3) transformasikan energi ke kerangka laboratorium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena hampir seluruh neutron prompt diuapkan setelah fragmen mencapai kecepatan penuh, spektrumnya di laboratorium tampak diperkeras oleh gerak maju fragmen. Latihan: Berapa kira-kira persentase neutron prompt terhadap total neutron fisi U-235? Jawaban: 2,42 / 2,43 ~ 99,35% (hanya 0,65% yang delayed).</p>
  <h4>Batas Cakupan</h4>
  <p>Neutron tunda (delayed) dirinci penuh pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira neutron prompt keluar langsung saat proses pemutusan leher scission berlangsung.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Energi Watt dan Energi Rata-Rata ~2 MeV</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan distribusi semi-empiris Watt untuk memodelkan energi lahir neutron fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi chi(E) untuk energi puncak (~0,7 MeV) dan energi rata-rata (~2,0 MeV).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Watt chi(E) = C exp(-E/a) sinh(sqrt(b E)); perbandingan dengan Maxwellian sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>chi(E) = 0,453 exp(-1,036 E) sinh(sqrt(2,29 E)) (E dalam MeV, U-235 termal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan parameter (a, b) sesuai isotop; (2) periksa normalisasi integral_0^inf chi(E) dE = 1; (3) identifikasi energi rata-rata &lt;E&gt; ~ 1,98 MeV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meskipun energi paling mungkin (modus) neutron fisi U-235 hanya sekitar 0,73 MeV, ekor energi tinggi membuat nilai rata-ratanya menjadi sekitar 2,0 MeV (dengan sebagian kecil melampaui 10 MeV!). Latihan: Mengapa ekor neutron di atas 1,4 MeV sangat penting pada bahan bakar U-238? Jawaban: Karena cukup tinggi untuk memicu fisi cepat U-238 (fast fission factor epsilon).</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi spektrum Madland-Nix lanjutan di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 6.A ke Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan energi puncak spektrum (0,73 MeV) dengan energi rata-rata (2,0 MeV).</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan nu terhadap Energi Neutron Datang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kenaikan linear nu(E) saat energi eksitasi inti majemuk bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peningkatan nu(E) untuk U-235, Pu-239, dan U-238 dari termal hingga cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus linear nu(E) ~ nu_0 + c E; implikasi positif bagi faktor pembiakan (breeding) reaktor cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U-235: nu(0) = 2,43, naik ~0,12 per MeV; Pu-239: nu(0) = 2,87.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan nilai termal nu_0; (2) tambahkan delta E / (~8 MeV) untuk energi yang diperlukan melepaskan satu neutron ekstra; (3) bandingkan Pu-239 vs U-235.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi 2 MeV, nilai nu Pu-239 naik menjadi di atas 3,1 neutron per fisi, menjadikan Plutonium unggul mutlak sebagai bahan bakar reaktor cepat pembiak (fast breeder). Latihan: Mengapa nilai nu meningkat sekitar 1 neutron setiap kenaikan energi eksitasi ~8 MeV? Jawaban: Karena energi pemisahan neutron rata-rata pada fragmen kaya neutron adalah ~6-8 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme pembiakan U-238 -&gt; Pu-239 dirinci di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 6.B ke Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai nu termal 2,43 tanpa koreksi saat menganalisis reaktor cepat.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi Multiplisitas P(nu) dan Korelasi Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa nilai 2,43 adalah rata-rata dari keluaran diskrit 0, 1, 2, 3, 4, 5 neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan distribusi peluang P(nu) dan penerapannya dalam verifikasi non-proliferasi (neutron coincidence counting).</p>
  <h4>Poin bahasan</h4>
  <p>Varian &lt;nu(nu-1)&gt; (momen Diven); deteksi bahan fisil rahasia; beda dengan sumber (alpha, n).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U-235 termal: P(2) ~ 33%, P(3) ~ 34%, P(1) ~ 17%, P(4) ~ 11%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun distribusi diskrit P(nu); (2) verifikasi sum nu P(nu) = 2,43; (3) hitung momen kedua untuk membedakan burst fisi dari sumber acak (alpha, n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber (alpha, n) seperti AmBe selalu memancarkan 1 neutron tunggal per reaksi, sedangkan fisi spontan atau terinduksi memancarkan 2-4 neutron serentak yang mudah terdeteksi lewat koinsidensi waktu. Latihan: Apakah satu peristiwa fisi tunggal mungkin memancarkan tepat 0 neutron? Jawaban: Ya, dengan peluang sekitar 2-3% pada U-235 termal.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi safeguards IAEA dirujuk ke literatur teknis nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 6.C ke Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu reaksi fisi U-235 selalu tepat mengeluarkan 2 atau 3 neutron saja.</p>
  </details>
  <details>
  <summary><h3>E. Sinar Gamma Prompt sebagai Mitra Emisi Neutron</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah dan energi rata-rata ~7 MeV gamma prompt pasca-emisi neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa sisa eksitasi fragmen di bawah ambang neutron dilepaskan sebagai kaskade gamma.</p>
  <h4>Poin bahasan</h4>
  <p>Total ~7-8 foton gamma prompt; total energi ~7 MeV; peran penting dalam desain perisai biologis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_gamma,prompt ~ 7 MeV dalam t &lt; 10^(-12) s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kurangi energi eksitasi fragmen dengan energi yang dibawa neutron prompt; (2) distribusikan sisa ke kaskade transisi E1/E2; (3) sertakan dalam perhitungan pemanasan perisai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika fragmen telah mendingin di bawah energi ikat neutron (~6 MeV), ia tidak dapat lagi menguapkan neutron dan menghabiskan seluruh sisa energinya melalui ~7 foton sinar gamma. Latihan: Material perisai apa yang paling efektif menyerap gamma prompt 7 MeV? Jawaban: Material bernomor atom tinggi dan padat seperti timbal, tungsten, atau baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail gamma tunda produk fisi dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh sinar gamma reaktor berasal dari peluruhan beta lambat produk fisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Neutron Tunda (Delayed Neutrons) dan 6 Grup Prekursor</h2></summary>
<p><strong>Catatan:</strong> Membedah fraksi kecil 0,65% yang membuat reaktor nuklir dapat dikendalikan manusia.</p>
  <details>
  <summary><h3>A. Mekanisme Prekursor Neutron Tunda (Br-87, I-137)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri peluruhan beta produk fisi kaya neutron ke keadaan tereksitasi anak yang memancarkan neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa waktu tunda neutron dikendalikan oleh waktu paruh peluruhan beta prekursor.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik Br-87 (T_1/2 = 55,6 s) -&gt; Kr-87* -&gt; Kr-86 + n; I-137 (T_1/2 = 24,5 s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat energetik: Q_beta &gt; S_n (anak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi produk fisi kaya neutron; (2) periksa apakah peluruhan beta dapat mengisi tingkat di atas S_n inti anak; (3) catat waktu paruh beta sebagai waktu tunda efektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Br-87 (55,6 detik), sebagian peluruhan beta menuju tingkat eksitasi Kr-87 di atas energi pemisahan neutron S_n = 5,5 MeV, sehingga neutron langsung dipancarkan sesaat setelah peluruhan beta terjadi. Latihan: Mengapa neutron tunda jauh lebih sedikit (~0,65%) dibanding neutron prompt (~99,35%)? Jawaban: Karena hanya sedikit fragmen fisi yang memenuhi syarat Q_beta &gt; S_n.</p>
  <h4>Batas Cakupan</h4>
  <p>Data pustaka rinci tiap nuklida prekursor dirujuk ke IAEA.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 7; lanjut ke Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira neutron tunda dikeluarkan langsung oleh U-236* yang sangat lambat meluruh.</p>
  </details>
  <details>
  <summary><h3>B. Fraksi Neutron Tunda beta dan Perbandingan Isotop</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai beta pada U-235 (0,0065), Pu-239 (0,0021), dan U-233 (0,0026).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beta = nu_d / nu_total dan memahami dampak operasional dari beta kecil Pu-239.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan dolar reaktivitas (1$ = rho / beta); margin prompt critical; pengayaan Pu-239.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>beta = nu_d / nu_total; U-235 = 0,0065; Pu-239 = 0,0021; U-238 = 0,0148.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil nu_d dan nu_total tiap isotop; (2) hitung beta = nu_d / nu_total; (3) nyatakan reaktivitas dalam satuan dolar (rho/beta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena beta Pu-239 (0,0021) tiga kali lebih kecil daripada U-235 (0,0065), margin reaktivitas menuju kondisi prompt critical pada reaktor berbahan bakar plutonium jauh lebih sempit! Latihan: Jika suatu reaktor U-235 memiliki reaktivitas rho = 0,00325, berapa nilai reaktivitasnya dalam dolar? Jawaban: 0,00325 / 0,0065 = 0,50 dolar (50 sen).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan beta efektif (beta_eff) akibat kebocoran neutron cepat disinggung pada Bab 7.D.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 7.A ke Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai beta = 0,0065 secara pukul rata untuk bahan bakar Plutonium-239.</p>
  </details>
  <details>
  <summary><h3>C. Model Enam Grup Prekursor Keepin</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan ratusan prekursor neutron tunda ke dalam 6 konstanta peluruhan efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan parameter 6 grup Keepin (beta_i, lambda_i) untuk menghitung waktu hidup generasi efektif.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang T_1/2 dari ~55 s (grup 1) hingga ~0,2 s (grup 6); rata-rata waktu tunda tau_d ~ 13 s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_{i=1}^6 beta_i = beta; lambda_avg^(-1) = (1/beta) sum (beta_i / lambda_i) ~ 13 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Daftarkan keenam grup beserta fraksi beta_i dan lambda_i; (2) hitung rata-rata tertimbang waktu hidup 1/lambda_i; (3) gunakan dalam persamaan inhour.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan menggabungkan 6 grup Keepin untuk U-235, konstanta peluruhan efektif satu-grup adalah lambda ~ 0,08 s^(-1) (waktu hidup rata-rata ~13 detik). Latihan: Grup mana yang memiliki waktu paruh paling panjang (sekitar 55 detik)? Jawaban: Grup 1 (didominasi Br-87).</p>
  <h4>Batas Cakupan</h4>
  <p>Model 8 grup modern (Spriggs) disinggung sebagai penyempurnaan.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 7.B ke Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata lambda menggunakan rata-rata aritmetika biasa alih-alih rata-rata harmonik tertimbang untuk waktu generasi.</p>
  </details>
  <details>
  <summary><h3>D. Energi Neutron Tunda dan Faktor Kepentingan beta_eff</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa energi lahir neutron tunda (~0,4 MeV) membuatnya lebih mudah termal tanpa bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan energi lahir neutron tunda (~0,4-0,5 MeV) dari neutron prompt (~2,0 MeV).</p>
  <h4>Poin bahasan</h4>
  <p>Risiko kebocoran lebih rendah saat moderasi; definisi beta_eff = I * beta (faktor kepentingan I &gt; 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>beta_eff ~ 1,03-1,10 x beta pada reaktor termal kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan energi rata-rata 0,4 MeV vs 2,0 MeV; (2) perhatikan juga bahwa 0,4 MeV di bawah ambang fisi cepat U-238; (3) kalikan beta fisik dengan faktor kepentingan I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena neutron tunda lahir jauh lebih lambat (~0,4 MeV), mereka lebih jarang bocor keluar dari teras kecil daripada neutron prompt (~2,0 MeV), sehingga nilai beta_eff dapat sedikit lebih besar dari beta murni. Latihan: Dapatkah neutron tunda memicu fisi cepat pada U-238? Jawaban: Hampir tidak bisa, karena energinya berada di bawah ambang ~1 MeV.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode perhitungan faktor kepentingan adjoin dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 7.C ke Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan spektrum energi neutron tunda identik dengan spektrum Watt neutron prompt.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Reaktor Tidak Dapat Dikendalikan Tanpa Neutron Tunda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan periode daya reaktor prompt (~0,1 s) terhadap periode terkendali (~70 s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pertumbuhan daya e^(t/T) untuk reaktivitas kecil rho = 0,001 dengan dan tanpa neutron tunda.</p>
  <h4>Poin bahasan</h4>
  <p>Prompt neutron lifetime Lambda ~ 10^(-4) s (termal); T_prompt = Lambda/rho vs T_delayed ~ (beta-rho)/(lambda rho).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_prompt = 10^(-4) / 10^(-3) = 0,1 s; T_delayed = (0,0055)/(0,08 x 0,001) ~ 69 s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung periode daya tanpa neutron tunda; (2) evaluasi pertumbuhan daya setelah 1 detik e^(1/0,1); (3) bandingkan dengan periode ~69 detik saat ada neutron tunda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktivitas rho = 0,001, tanpa neutron tunda daya reaktor melonjak e^10 ~ 22.000 kali dalam 1 detik! Berkat neutron tunda 0,65%, periode daya melambat menjadi ~69 detik sehingga batang kendali mekanik memiliki waktu berlimpah. Latihan: Apa istilah kondisi berbahaya ketika rho &gt;= beta? Jawaban: Prompt critical.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan kinetika titik lengkap dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira reaktor harus berada di kondisi prompt critical untuk menaikkan daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Moderasi dan Perambatan Tumbukan Elastis Neutron</h2></summary>
<p><strong>Catatan:</strong> Menurunkan bagaimana neutron 2 MeV diperlambat ke energi termal 0,0253 eV.</p>
  <details>
  <summary><h3>A. Kinematika Tumbukan Elastis Isotropik di CM</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio energi minimum setelah satu tumbukan pada inti bermassa A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan parameter alpha = ((A-1)/(A+1))^2 dan energi minimum neutron setelah tumbukan.</p>
  <h4>Poin bahasan</h4>
  <p>Batas energi E' in [alpha E, E]; keunggulan inti ringan (Hidrogen alpha = 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>alpha = [(A - 1) / (A + 1)]^2; E'_avg = E (1 + alpha) / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan kekekalan energi dan momentum pada kerangka pusat massa; (2) hitung alpha dari nomor massa A; (3) periksa kehilangan energi maksimum pada hamburan muka (180 derajat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hidrogen (A=1), alpha = 0 sehingga neutron dapat kehilangan hingga 100% energinya dalam satu tumbukan; sebaliknya pada karbon (A=12), alpha = (11/13)^2 = 0,716 sehingga kehilangan maksimum hanya 28,4%. Latihan: Berapa nilai alpha untuk deuterium (A=2)? Jawaban: (1/3)^2 = 0,111.</p>
  <h4>Batas Cakupan</h4>
  <p>Hamburan inelastis pada inti berat disinggung di Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2; lanjut ke Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai A dalam gram alih-alih rasio massa nukleon terhadap massa neutron.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Logaritmik Energi Rata-Rata (xi) dan Jumlah Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa tumbukan yang dibutuhkan untuk memperlambat 2 MeV ke 0,0253 eV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai xi = 1 + [alpha/(1-alpha)] ln(alpha) dan N_coll = ln(E_0/E_th) / xi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan H (xi=1), D (xi=0,725), Be (xi=0,209), C (xi=0,158), U (xi=0,0084).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N_coll = ln(2 x 10^6 / 0,0253) / xi = 18,2 / xi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung xi untuk moderator pilihan; (2) hitung selisih letargi total ln(E_0/E_th) = 18,2; (3) bagi untuk mendapat rata-rata jumlah tumbukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memperlambat neutron dari 2 MeV ke 0,0253 eV, diperlukan sekitar 18 tumbukan pada hidrogen (xi=1), ~25 pada deuterium, dan ~115 tumbukan pada grafit karbon (xi=0,158). Latihan: Mengapa air biasa tetap memerlukan pengayaan U-235 walau H sangat baik memoderasi? Jawaban: Karena hidrogen memiliki penampang tangkapan termal cukup tinggi (0,33 b) dibanding deuterium (0,0005 b).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail perbandingan PWR vs CANDU dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2; dari Bab 8.A ke Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah tumbukan dihitung dengan membagi energi awal E_0 dengan kehilangan energi absolut rata-rata.</p>
  </details>
  <details>
  <summary><h3>C. Daya Perlambatan dan Rasio Moderasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kemampuan memoderasi dengan rendahnya tangkapan parasitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung slowing-down power (xi Sigma_s) dan moderating ratio (xi Sigma_s / Sigma_a).</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan air berat (D_2O) dan grafit pada rasio moderasi; perbandingan H_2O.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SDP = xi * Sigma_s; MR = (xi * Sigma_s) / Sigma_a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil xi, Sigma_s, dan Sigma_a untuk tiap moderator; (2) hitung SDP dan MR; (3) urutkan moderator terbaik untuk reaktor uranium alam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Walaupun air ringan (H_2O) memiliki daya perlambatan tinggi, rasio moderasinya hanya ~71, sedangkan air berat (D_2O) mencapai &gt;5.000 sehingga mampu berjalan dengan uranium alam (0,7% U-235). Latihan: Apa konsekuensi jika moderator memiliki nilai SDP kecil seperti grafit? Jawaban: Jarak perlambatan panjang sehingga ukuran teras reaktor harus jauh lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendinginan logam cair natrium (tidak memoderasi) dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2; dari Bab 8.B ke Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih moderator hanya berdasarkan nilai xi terbesar tanpa memeriksa serapan Sigma_a.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi Spektrum Termal Maxwell-Boltzmann</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan distribusi energi neutron setelah mencapai kesetimbangan termal dengan moderator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi paling mungkin E_p = k_B T dan energi rata-rata &lt;E&gt; = (3/2) k_B T.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu kamar 293 K (0,0253 eV) vs suhu operasi PWR ~600 K (~0,052 eV); penggeseran spektrum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n(E) ~ sqrt(E) * exp(-E / (k_B T)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Konversi suhu moderator T (Kelvin) ke k_B T (eV); (2) catat E_p = k_B T dan &lt;E&gt; = 1,5 k_B T; (3) hitung penampang rata-rata termal sigma_bar = (sqrt(pi)/2) sigma(k_B T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suhu operasi 600 K, energi paling mungkin spektrum neutron adalah 0,052 eV sehingga penampang lintang fisi rata-rata U-235 turun dibanding nilai tabel suhu kamar 0,0253 eV. Latihan: Apa faktor koreksi dari sigma(k_B T) menuju sigma rata-rata Maxwellian untuk absorben 1/v? Jawaban: sqrt(pi)/2 = 0,886.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek ikatan kimia molekul air S(alpha, beta) disinggung singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2; dari Bab 8.C ke Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai energi 0,0253 eV langsung untuk suhu operasi reaktor 600 K.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan Inelastis pada Inti Berat (E &gt; 0,5 MeV)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara neutron cepat kehilangan energi besar pada inti U-238 dan besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan eksitasi tingkat diskrit inti target saat E_n melebihi energi eksitasi pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang E_1 ~ 45 keV pada U-238; tidak efektif di bawah ambang; penurunan energi cepat dari 2 MeV ke 0,5 MeV.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n + U-238 -&gt; n' + U-238* -&gt; U-238 + gamma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa tingkat eksitasi rendah inti target; (2) bandingkan energi neutron dengan ambang; (3) evaluasi perpindahan energi diskrit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meskipun U-238 hampir tidak berguna dalam tumbukan elastis (xi = 0,0084), ia mampu memperlambat neutron 2 MeV secara drastis ke bawah ambang fisi 1 MeV lewat hamburan inelastis! Latihan: Mengapa neutron tidak lagi mengalami hamburan inelastis pada energi termal? Jawaban: Karena energinya jauh di bawah tingkat eksitasi nuklir pertama inti target.</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke distribusi massa fragmen fisi di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2; dari Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan inti berat sama sekali tidak mampu mengurangi energi neutron cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Distribusi Massa, Muatan, dan Energi Fragmen Fisi</h2></summary>
<p><strong>Catatan:</strong> Memetakan ratusan isotop produk fisi yang lahir dari pembelahan U-235 dan Pu-239.</p>
  <details>
  <summary><h3>A. Kurva Hasil Fisi Ganda (Double-Humped Mass Yield)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua puncak asimetris di A ~ 95 (ringan) dan A ~ 139 (berat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total hasil massa sum Y(A) = 200% dan mengenali nuklida penting di tiap puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Puncak ringan (Kr, Sr, Zr, Mo, Tc); puncak berat (I, Xe, Cs, Ba, La, Nd); lembah simetris ~0,01%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_A Y(A) = 2,00 (dua fragmen per satu peristiwa fisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot Y(A) dalam skala logaritma; (2) tandai puncak ~6-7% pada A ~ 95 dan A ~ 139; (3) catat pergeseran puncak berat tetap dekat N = 82.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fisi termal U-235, hasil kumulatif rantai A = 135 (melahirkan Xe-135) sekitar 6,3%, dan Cs-137 sekitar 6,2%, sementara hasil pembelahan simetris A = 118 hanya ~0,01%. Latihan: Mengapa saat beralih dari U-235 ke Pu-239, puncak ringan bergeser naik sementara puncak berat relatif diam? Jawaban: Karena puncak berat terkunci oleh stabilitas kulit ajaib N = 82 dan Z = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar panjang isotop limbah nuklir dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sum Y(A) = 100% alih-alih 200% (lupa setiap fisi menghasilkan dua fragmen).</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan Simetri Massa terhadap Energi Neutron</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana lembah simetris terisi saat energi eksitasi naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kurva hasil fisi U-235 termal vs 14 MeV (fusi D-T).</p>
  <h4>Poin bahasan</h4>
  <p>Melemahnya efek kulit kuantum pada energi eksitasi tinggi; kembalinya prediksi tetes cairan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio puncak/lembah: ~600 (termal) -&gt; ~7 (14 MeV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan tinggi puncak terhadap lembah A=118; (2) amati kenaikan drastis lembah pada E_n = 14 MeV; (3) hubungkan ke memudarnya koreksi kulit Strutinsky.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fisi U-235 oleh neutron 14 MeV, peluang pembelahan simetris naik puluhan kali lipat sehingga lembah tengah hampir terisi rata. Latihan: Apa dampak fisisnya terhadap komposisi limbah radioaktif di sistem fisi-fusi hibrida? Jawaban: Meningkatkan proporsi produk bermassa menengah A ~ 110-125.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem hibrida fusi-fisi tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 9.A ke Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva hasil fisi tetap identik untuk neutron termal maupun cepat 14 MeV.</p>
  </details>
  <details>
  <summary><h3>C. Kelebihan Neutron pada Fragmen dan Rantai Peluruhan Beta</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa produk fisi selalu bersifat radioaktif beta-minus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan perbedaan rasio N/Z inti berat (1,55) terhadap inti sedang stabil (1,3-1,4).</p>
  <h4>Poin bahasan</h4>
  <p>Garis kestabilan beta; urutan 3-4 peluruhan beta berturut-turut; emisi panas peluruhan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U-235: N/Z = 143/92 = 1,55; Sr-90 stabil -&gt; Zr-90 (N/Z = 50/40 = 1,25).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung rasio N/Z inti induk; (2) bandingkan dengan inti stabil bermassa sedang; (3) telusuri rantai isobar beta-minus hingga mencapai stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rantai massa A = 135: Te-135 (19 s) -&gt; I-135 (6,57 jam) -&gt; Xe-135 (9,14 jam) -&gt; Cs-135 (2,3 juta tahun) -&gt; Ba-135 (stabil). Latihan: Mengapa hampir tidak pernah ada produk fisi pemancar beta-plus (positron)? Jawaban: Karena semua fragmen berada di sisi kaya neutron (di atas lembah stabilitas).</p>
  <h4>Batas Cakupan</h4>
  <p>Manajemen limbah jangka panjang dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 9.B ke Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka neutron prompt yang dipancarkan sudah cukup membawa fragmen langsung ke garis stabil.</p>
  </details>
  <details>
  <summary><h3>D. Energi Kinetik Fragmen dan Jangkauan Henti di Bahan Bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa panas fisi terlokalisasi tepat di dalam pelet UO_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan kekekalan momentum untuk membagi TKE ~168 MeV ke fragmen ringan dan berat.</p>
  <h4>Poin bahasan</h4>
  <p>E_light / E_heavy = A_heavy / A_light; fragmen ringan (~100 MeV) vs fragmen berat (~68 MeV); jangkauan ~5-10 um.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_L = TKE * [A_H / (A_L + A_H)]; E_H = TKE * [A_L / (A_L + A_H)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil TKE ~ 168 MeV dan A_L = 95, A_H = 140; (2) hitung E_L dan E_H dari kekekalan momentum; (3) periksa jangkauan henti di oksida uranium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pasangan A_L = 95 dan A_H = 140, fragmen ringan menerima 168 x (140/235) = 100,1 MeV, sedangkan fragmen berat menerima 67,9 MeV. Latihan: Mengapa kerusakan radiasi pelet terjadi sangat padat? Jawaban: Karena kedua ion bermuatan besar (~+20e) berhenti penuh hanya dalam jarak beberapa mikrometer.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis termomekanik pembengkakan pelet bahan bakar dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 9.C ke Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi energi 168 MeV secara merata (84 MeV masing-masing) padahal massa kedua fragmen tidak sama.</p>
  </details>
  <details>
  <summary><h3>E. Isotop Produk Fisi Kunci: I-131, Sr-90, Cs-137, dan Xe-135</h3></summary>
  <p><strong>Catatan:</strong> Mengenali empat produk fisi terpenting dari sisi operasi reaktor dan keselamatan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan produk berumur pendek (I-131, Xe-135) dari berumur panjang (Sr-90, Cs-137).</p>
  <h4>Poin bahasan</h4>
  <p>I-131 (8,02 hari, bahaya tiroid), Xe-135 (9,14 jam, racun neutron), Sr-90 (28,8 tahun), Cs-137 (30,2 tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y(I-131) ~ 2,9%, Y(Xe-135) ~ 6,3%, Y(Sr-90) ~ 5,8%, Y(Cs-137) ~ 6,2%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Klasifikasikan berdasar waktu paruh dan volatilitas kimia; (2) petakan dampak operasional (Xe-135) vs dampak lingkungan (Cs-137/Sr-90).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah kecelakaan reaktor, bahaya utama beberapa minggu pertama berasal dari I-131 (T_1/2 = 8 hari), sedangkan untuk jangka puluhan tahun didominasi oleh Cs-137 (30,2 tahun) dan Sr-90 (28,8 tahun). Latihan: Produk fisi mana yang paling penting secara langsung terhadap kestabilan daya harian reaktor? Jawaban: Xenon-135 karena penampang serap termalnya mencapai ~2,6 juta barn!</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika keracunan Xenon-135 dibahas rinci pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 7; dari Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahaya radiasi jangka panjang ratusan tahun didominasi oleh I-131.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Reaksi Berantai dan Rumus Empat/Enam Faktor</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan penampang lintang mikroskopik ke kondisi kritisitas sistem multiplikasi neutron.</p>
  <details>
  <summary><h3>A. Faktor Multiplikasi Tak Hingga k_inf dan Rumus Empat Faktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kondisi kritisitas pada medium tak terhingga tanpa kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjabarkan arti fisik eta, epsilon, p, dan f dalam rumus k_inf = eta * epsilon * p * f.</p>
  <h4>Poin bahasan</h4>
  <p>eta (reproduksi bahan bakar), epsilon (fisi cepat U-238), p (lolos resonansi), f (pemanfaatan termal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_inf = eta * epsilon * p * f; kritis jika k_inf = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung eta untuk bahan bakar; (2) masukkan epsilon (~1,02-1,04), p (~0,75-0,88), dan f (~0,80-0,95); (3) kalikan keempat faktor untuk memperoleh k_inf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kisi UO_2 diperkaya 3% dengan eta = 1,85, epsilon = 1,03, p = 0,80, dan f = 0,82, diperoleh k_inf = 1,85 x 1,03 x 0,80 x 0,82 = 1,25 (superkritis dalam medium tak terhingga sehingga aman menyisakan ruang untuk kebocoran dan burnup!). Latihan: Apakah uranium alam (0,7% U-235) dalam air biasa dapat mencapai k_inf &gt;= 1? Jawaban: Tidak, karena nilai f terlalu rendah akibat serapan hidrogen.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain termohidrolik kisi bahan bakar dibahas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 5; lanjut ke Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira k_inf = 1,00 sudah cukup untuk membuat reaktor ukuran nyata menjadi kritis (masih ada kebocoran neutron).</p>
  </details>
  <details>
  <summary><h3>B. Faktor Kebocoran dan Rumus Enam Faktor</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan peluang lolos tidak bocor selama perlambatan (P_FNL) dan difusi termal (P_TNL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung k_eff = k_inf * P_FNL * P_TNL untuk geometri teras berukuran terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>P_FNL = exp(-B^2 tau_F) (usia Fermi); P_TNL = 1 / (1 + B^2 L^2) (panjang difusi termal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k_eff = eta * epsilon * p * f * P_FNL * P_TNL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung buckling geometris B^2 dari dimensi teras; (2) evaluasi P_FNL dan P_TNL; (3) kalikan dengan k_inf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k_inf = 1,25, P_FNL = 0,85, dan P_TNL = 0,94, maka k_eff = 1,25 x 0,85 x 0,94 = 0,999 (tepat di ambang subkritis/kritis). Latihan: Bagaimana cara meningkatkan P_FNL dan P_TNL tanpa memperbesar ukuran teras? Jawaban: Memasang reflektor neutron (misalnya air, grafit, atau berilium) di sekeliling teras.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri buckling silinder dan bola dirinci pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 5-6; dari Bab 10.A ke Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kebocoran hanya terjadi pada neutron termal dan mengabaikan kebocoran neutron cepat.</p>
  </details>
  <details>
  <summary><h3>C. Reaktivitas rho dan Hubungannya dengan k_eff</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan simpangan dari kondisi kritis dalam satuan tak berdimensi, pcm, atau dolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi nilai k_eff ke reaktivitas rho = (k_eff - 1) / k_eff.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan 1 pcm = 10^(-5); 1 dolar = beta; kondisi subkritis (rho &lt; 0), kritis (rho = 0), superkritis (rho &gt; 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho = (k_eff - 1) / k_eff = Delta k / k_eff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung selisih k_eff - 1; (2) bagi dengan k_eff; (3) konversi ke pcm (x 10^5) atau dolar (/ beta).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k_eff = 1,005 pada reaktor U-235 (beta = 0,0065), rho = 0,005 / 1,005 = 0,004975 = 497,5 pcm = 0,765 dolar (di bawah prompt critical). Latihan: Berapa nilai k_eff untuk reaktivitas tepat +1 dolar pada U-235? Jawaban: k_eff = 1 / (1 - 0,0065) = 1,00654.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis transien kecelakaan reaktivitas dirinci di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 10.B ke Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rho = k_eff - 1 (hanya aproksimasi saat k_eff sangat dekat 1).</p>
  </details>
  <details>
  <summary><h3>D. Generasi Neutron dan Siklus Hidup Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selang waktu antar-generasi neutron pada teras termal vs cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan prompt neutron lifetime (l) dari mean generation time (Lambda = l / k_eff).</p>
  <h4>Poin bahasan</h4>
  <p>Termal (H_2O): ~10^(-4) s; Grafit/D_2O: ~10^(-3) s; Cepat (Na/Pb): ~10^(-7) s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>l_th ~ 1 / (v Sigma_a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil kecepatan termal rata-rata dan Sigma_a homogen; (2) hitung l_th = 1/(v Sigma_a); (3) perhatikan bahwa neutron cepat hanya menempuh ~10^(-7) s karena v sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktor termal air ringan, waktu hidup generasi prompt hanya ~50-100 mikrodetik; jika k_eff = 1,001 tanpa neutron tunda, fluks naik 22.000 kali per detik. Latihan: Apakah reaktor cepat (Lambda ~ 10^(-7) s) lebih sulit dikendalikan selama kondisi normal (rho &lt; beta)? Jawaban: Tidak selama rho &lt; beta, karena periode daya tetap dikendalikan oleh waktu paruh neutron tunda (~detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Implikasi beta kecil Pu-239 sudah dibahas di Bab 7.B.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 10.C ke Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira reaktor cepat selalu meledak karena Lambda = 10^(-7) s.</p>
  </details>
  <details>
  <summary><h3>E. Kritikalitas Batas Massa Kritis Bola Telanjang</h3></summary>
  <p><strong>Catatan:</strong> Menaksir massa kritis minimum logam U-235 dan Pu-239 tanpa moderator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan massa kritis bola telanjang U-235 (~52 kg) vs Pu-239 (~10 kg) vs bereflektor.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan massa kritis terhadap densitas (M_c ~ 1/rho^2); penurunan oleh reflektor tungsten/berilium.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_c(U-235 metal bare) ~ 52 kg; M_c(Pu-239 alpha-phase bare) ~ 10 kg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan eta * sigma_f dan densitas U-235 vs Pu-239; (2) periksa efek pemampatan densitas (M_c ~ rho^(-2)); (3) nilai pengurangan oleh reflektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika densitas bola logam fisil ditingkatkan 2 kali lipat, massa kritisnya turun menjadi 1/2^2 = 1/4 kali lipat karena jarak bebas rata-rata menyusut sebanding 1/rho. Latihan: Mengapa bahan bakar pembangkit listrik UO_2 pengayaan 3-5% tidak pernah dapat meledak seperti senjata nuklir? Jawaban: Karena terlalu rendah pengayaannya untuk mencapai k_eff &gt;= 1 dengan neutron cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain senjata nuklir di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 6; dari Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap massa kritis murni adalah angka tetap independen dari bentuk geometri dan reflektor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Keracunan Xenon-135 dan Samarium-149</h2></summary>
<p><strong>Catatan:</strong> Mengkaji dua produk fisi penyerap neutron raksasa yang mendominasi dinamika daya reaktor.</p>
  <details>
  <summary><h3>A. Produksi dan Peluruhan Xenon-135</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan dua jalur kelahiran Xe-135: langsung dari fisi (0,3%) dan dari peluruhan I-135 (6,1%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan persamaan kesetimbangan konsentrasi I-135 dan Xe-135 di bawah fluks neutron termal.</p>
  <h4>Poin bahasan</h4>
  <p>T_1/2(I-135) = 6,57 jam; T_1/2(Xe-135) = 9,14 jam; sigma_a(Xe-135) = 2,65 x 10^6 barn!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dI/dt = gamma_I Sigma_f phi - lambda_I I; dX/dt = gamma_X Sigma_f phi + lambda_I I - lambda_X X - sigma_X phi X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung produksi kumulatif gamma_I + gamma_X ~ 0,064; (2) sertakan pembakaran neutron (sigma_X phi X); (3) selesaikan keadaan tunak (dI/dt = dX/dt = 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fluks termal tinggi phi = 10^14 cm^(-2) s^(-1), laju pembakaran neutron sigma_X phi = 2,65 x 10^(-18) x 10^14 = 2,65 x 10^(-4) s^(-1), sekitar 12 kali lebih cepat daripada peluruhan alami lambda_X = 2,11 x 10^(-5) s^(-1)! Latihan: Produk fisi mana yang mendominasi jalur kelahiran Xe-135? Jawaban: Peluruhan beta dari I-135 (sekitar 95% total Xe-135).</p>
  <h4>Batas Cakupan</h4>
  <p>Kompensasi batang kendali dan boron larut dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; lanjut ke Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Xe-135 terutama diproduksi langsung dari peristiwa fisi U-235.</p>
  </details>
  <details>
  <summary><h3>B. Puncak Xenon Pasca-Shutdown (Xenon Dead Time)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan racun Xe-135 beberapa jam setelah daya reaktor diturunkan ke nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu puncak Xenon (~10-11 jam pasca-shutdown) saat I-135 terus meluruh sementara pembakaran neutron berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan T_1/2(I-135) = 6,6 jam &lt; T_1/2(Xe-135) = 9,1 jam; waktu mati operasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X(t) = X_0 e^(-lambda_X t) + [lambda_I I_0 / (lambda_X - lambda_I)] (e^(-lambda_I t) - e^(-lambda_X t)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan phi = 0 sesudah shutdown; (2) masukkan nilai tunak I_0 dan X_0; (3) tentukan t_max ketika dX/dt = 0 (~10 jam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah shutdown dari fluks tinggi phi = 10^14 cm^(-2) s^(-1), konsentrasi Xe-135 melonjak berlipat ganda mencapai puncak sekitar 10-11 jam kemudian, sehingga reaktor ber-cadangan reaktivitas rendah tidak dapat dinyalakan kembali hingga 1-2 hari. Latihan: Mengapa puncak Xenon jauh lebih kecil jika reaktor beroperasi pada fluks rendah 10^12 cm^(-2) s^(-1)? Jawaban: Karena pada fluks rendah, pembakaran neutron saat operasi kecil sehingga Xe-135 sudah dekat kesetimbangan peluruhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaruh lonjakan Xenon pada skenario historis Chernobyl disinggung secara objektif di Bab 11.E.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 11.A ke Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konsentrasi racun Xe-135 langsung turun begitu reaktor dimatikan.</p>
  </details>
  <details>
  <summary><h3>C. Osilasi Spasial Xenon pada Teras Reaktor Besar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa teras PWR besar mengalami pergeseran daya aksial yang berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan umpan balik tunda antara fluks lokal, pembakaran Xenon lokal, dan pergeseran daya.</p>
  <h4>Poin bahasan</h4>
  <p>Periode osilasi khas ~15-30 jam; peran offset aksial daya; peredaman dengan batang kendali abu-abu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala waktu osilasi ditentukan oleh waktu paruh I-135 dan Xe-135.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ganggu daya ke separuh atas teras sehingga Xe atas terbakar habis; (2) daya atas melonjak hingga I-135 atas menumpuk; (3) beberapa jam kemudian Xe atas naik tajam dan mendorong daya ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena teras reaktor modern berdiameter/tinggi &gt; 3,5 m (jauh lebih besar dari panjang migrasi neutron), dua ujung teras dapat berosilasi berlawanan fase setiap ~24 jam bila tidak dikontrol. Latihan: Mengapa osilasi Xenon tidak terjadi pada reaktor riset kecil? Jawaban: Karena seluruh teras terkopel kuat secara spasial.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma kendali daya aksial otomatis dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 11.B ke Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira osilasi Xenon terjadi dalam skala detik atau menit (skala waktunya belasan jam).</p>
  </details>
  <details>
  <summary><h3>D. Keracunan Samarium-149 (Racun Stabil)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku racun stabil Sm-149 dari racun radioaktif Xe-135.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konsentrasi tunak Sm-149 dan lonjakan permanen pasca-shutdown.</p>
  <h4>Poin bahasan</h4>
  <p>Induk Pm-149 (T_1/2 = 53,1 jam); Sm-149 stabil (lambda_S = 0); sigma_a = 41.000 barn.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S_eq = (gamma_P / sigma_S) * Sigma_f (independen terhadap besarnya fluks phi!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan gamma_P ~ 0,011 (1,1%); (2) hitung S_eq bebas fluks saat operasi; (3) hitung kenaikan permanen pasca-shutdown akibat peluruhan sisa Pm-149.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena Sm-149 bersifat stabil, ketika reaktor beroperasi pada daya berapa pun, konsentrasi tunak Sm-149 tetap sama; namun setelah shutdown, seluruh sisa Pm-149 meluruh menjadi Sm-149 yang tidak pernah hilang hingga reaktor dinyalakan lagi! Latihan: Mengapa dampak reaktivitas Sm-149 lebih kecil daripada Xe-135 saat operasi? Jawaban: Karena nilai gamma_P (1,1%) jauh lebih kecil dari gamma_I+X (6,4%).</p>
  <h4>Batas Cakupan</h4>
  <p>Racun terbakar sengaja (burnable poisons seperti Gd/B) dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 11.C ke Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konsentrasi Sm-149 juga meluruh habis beberapa hari setelah shutdown.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Dampak Operasional Racun Produk Fisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pelajaran Xe-135 ke perencanaan start-up dan perubahan beban (load following).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai batas manuver daya cepat pada PLTN komersial akibat lag Xenon-135.</p>
  <h4>Poin bahasan</h4>
  <p>Tantangan pemuatan beban cepat; margin reaktivitas cadangan; pelajaran keselamatan operasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reaktivitas negatif Xe-135 tunak PWR ~ 2.500 - 3.000 pcm (~4 dolar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung reaktivitas negatif Xe-135 tunak dan puncak; (2) periksa cadangan reaktivitas batang kendali; (3) rencanakan jadwal penurunan/kenaikan daya bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena Xenon-135 menyumbang sekitar -2.800 pcm pada kondisi operasi penuh, desain teras harus menyediakan kelebihan reaktivitas awal yang cukup sekaligus memastikan prosedur start-up tidak pernah menonaktifkan fitur keselamatan otomatis. Latihan: Produk fisi mana yang tetap berada di bahan bakar dalam jumlah tetap setelah 1 tahun penyimpanan dingin? Jawaban: Samarium-149 (stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail termohidrolik dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek racun Xe-135 saat menghitung pengayaan awal bahan bakar untuk siklus 18 bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Panas Peluruhan (Decay Heat) dan Proteksi Pasca-Shutdown</h2></summary>
<p><strong>Catatan:</strong> Menghitung sisa daya termal dari peluruhan beta dan gamma produk fisi setelah reaksi berantai berhenti.</p>
  <details>
  <summary><h3>A. Rumus Way-Wigner untuk Panas Peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Menaksir daya sisa P(t)/P_0 sebagai fungsi waktu setelah shutdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus empiris Way-Wigner untuk rentang 10 detik hingga ratusan hari.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan cepat awal (~6-7% pada t=0, ~1% setelah 1 jam, ~0,5% setelah 1 hari); daya sisa absolut tetap puluhan MW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_d(t) / P_0 ~ 0,066 [t^(-0,2) - (t + t_0)^(-0,2)] (t dalam detik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan waktu operasi sebelumnya t_0 dan waktu pendinginan t (s); (2) evaluasi P_d/P_0; (3) kalikan dengan daya termal awal P_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktor 3.000 MW_t yang beroperasi 1 tahun (t_0 = 3,15 x 10^7 s), satu jam pasca-shutdown (t = 3.600 s) daya sisa masih sekitar 1,07% x 3.000 MW = 32 MW_t (setara daya termal kota kecil!). Latihan: Mengapa panas peluruhan tidak turun ke nol seketika saat batang kendali diturunkan penuh? Jawaban: Karena peluruhan radioaktif beta dan gamma produk fisi yang sudah terbentuk tidak bergantung pada fluks neutron.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar akurat ANS-5.1 dibahas singkat di Bab 12.B.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 11; lanjut ke Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap daya reaktor langsung menjadi nol tepat setelah SCRAM.</p>
  </details>
  <details>
  <summary><h3>B. Standar ANS-5.1 dan Kontribusi Aktinida (U-239, Np-239)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sumber panas peluruhan produk fisi dari peluruhan tangkapan U-238.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran U-239 (T_1/2 = 23,5 min) dan Np-239 (T_1/2 = 2,36 hari) pada beberapa hari pertama.</p>
  <h4>Poin bahasan</h4>
  <p>23 eksponensial standar ANS; kontribusi Np-239 yang terus bertahan hingga satu minggu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U-238 + n -&gt; U-239 (23,5 m) -&gt; Np-239 (2,36 d) -&gt; Pu-239.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pisahkan daya sisa produk fisi (U-235, Pu-239) dari aktinida; (2) tambahkan ketidakpastian konservatif (+2 sigma); (3) gunakan untuk desain pendinginan darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beberapa hari pasca-shutdown, peluruhan Np-239 menyumbang fraksi signifikan terhadap total panas peluruhan di bahan bakar oksida uranium diperkaya rendah. Latihan: Mengapa pemisahan kontribusi isotop U-235 vs Pu-239 diperlukan pada akhir siklus bahan bakar? Jawaban: Karena pada akhir siklus hampir separuh fisi berasal dari Pu-239 yang memiliki spektrum produk fisi sedikit berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Desain pipa pendinginan darurat ECCS dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 11; dari Bab 12.A ke Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peluruhan U-239 dan Np-239 dalam analisis panas beberapa hari pasca-shutdown.</p>
  </details>
  <details>
  <summary><h3>C. Aktivitas Produk Fisi dan Perhitungan Curies/Becquerel</h3></summary>
  <p><strong>Catatan:</strong> Menaksir total radioaktivitas teras reaktor sesaat sesudah shutdown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rumus empiris laju peluruhan beta/gamma per fisi untuk estimasi aktivitas total.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan 1 Ci = 3,7 x 10^10 Bq; skala orde miliar Curie pada reaktor 1 GW_e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A(t) ~ 1,4 x 10^6 * P_0(MW_t) * [t^(-0,2) - (t + t_0)^(-0,2)] Ci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Konversi daya termal P_0 ke MW_t; (2) hitung laju aktivitas pada waktu t pasca-shutdown; (3) perhatikan penurunan cepat isotop berumur pendek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reaktor 3.000 MW_t yang baru dimatikan menyimpan radioaktivitas produk fisi orde beberapa miliar Curie (~10^20 Bq) yang mewajibkan beberapa lapisan pengungkung (defense in depth). Latihan: Manakah yang meluruh lebih cepat antara aktivitas produk fisi 1 jam vs 10 tahun pasca-shutdown? Jawaban: 1 jam pertama (didominasi isotop berumur detik-jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Proteksi radiasi dan dosimetri biologis dirujuk ke bidang Fisika Medis/Kesehatan.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 9; dari Bab 12.B ke Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah Curie total sama sepanjang umur penyimpanan bahan bakar bekas.</p>
  </details>
  <details>
  <summary><h3>D. Pendinginan Bahan Bakar Bekas (Spent Fuel Pool)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu pendinginan minimum sebelum pemindahan ke penyimpanan kering (dry cask).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peralihan isotop dominan dari I-131/Xe-135 (hari) ke Cs-137/Sr-90 (puluhan tahun).</p>
  <h4>Poin bahasan</h4>
  <p>Air kolam pendingin sekaligus perisai radiasi; pendinginan selama 3-5 tahun sebelum dry cask.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_d(5 tahun) ~ beberapa kW per ton uranium berat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi daya sisa bahan bakar bekas pada 1, 3, dan 5 tahun; (2) pastikan sirkulasi air memadai untuk mencegah pendidihan; (3) pindahkan ke cask beton kering berpendingin udara alami.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah 5 tahun di kolam pendingin, panas peluruhan turun lebih dari 1.000 kali dibanding saat baru dikeluarkan dari teras sehingga konveksi udara alami pada dry cask sudah mencukupi. Latihan: Dua fungsi utama air di dalam spent fuel pool adalah? Jawaban: Membuang panas peluruhan dan menjadi perisai radiasi gamma/beta.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknologi daur ulang PUREX dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 11; dari Bab 12.C ke Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan bahan bakar bekas langsung ke dry cask udara beberapa hari setelah dikeluarkan dari teras.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Perhitungan Keselamatan Panas Sisa</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan decay heat ke batas desain sistem pasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan siswa mampu menghitung energi panas terintegrasi yang harus diserap air pendingin.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi integral_{t_1}^{t_2} P_d(t) dt; kapasitas penguapan air (h_fg ~ 2,26 MJ/kg).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m_air_menguap = integral P_d(t) dt / h_fg.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Integrasikan daya sisa selama 1 jam atau 24 jam pasca-shutdown; (2) bagi dengan kalor laten uap air 2,26 MJ/kg; (3) nilai kebutuhan pasokan air cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Daya sisa rata-rata 30 MW selama 1 jam menghasilkan 1,08 x 10^11 J, cukup untuk menguapkan sekitar 47,8 ton air pada 100 C! Latihan: Mengapa sistem pendinginan pasif modern mengutamakan konveksi alami dan gravitasi? Jawaban: Agar tetap berfungsi membuang panas peluruhan bahkan saat seluruh daya listrik stasiun padam (station blackout).</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke kinetika titik reaktor dasar di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 11; dari Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas air cadangan memakai daya sesaat di t = 1 jam tanpa mengintegrasikan selama selang waktu penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Persamaan Kinetika Titik dan Respon Reaktivitas</h2></summary>
<p><strong>Catatan:</strong> Memodelkan dinamika populasi neutron dan prekursor terhadap perubahan reaktivitas kecil.</p>
  <details>
  <summary><h3>A. Persamaan Kinetika Titik (Point Kinetics)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem persamaan diferensial terkopel untuk n(t) dan C_i(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis dan memahami arti fisik setiap suku pada model 1-grup maupun 6-grup prekursor.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan faktorisasi ruang-waktu; asumsi bentuk fluks tetap konstan selama transien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dn/dt = [(rho - beta)/Lambda] n + sum lambda_i C_i; dC_i/dt = (beta_i/Lambda) n - lambda_i C_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan kondisi awal tunak n_0 dan C_{i0} = (beta_i / (lambda_i Lambda)) n_0; (2) berikan langkah reaktivitas rho; (3) selesaikan evolusi waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kondisi kritis tunak (rho = 0), suku -beta n/Lambda tepat dibatalkan oleh jumlah sum lambda_i C_i sehingga dn/dt = 0. Latihan: Apa asumsi geometris utama di balik 'point kinetics'? Jawaban: Distribusi spasial fluks neutron di dalam teras dianggap tidak berubah bentuk selama transien.</p>
  <h4>Batas Cakupan</h4>
  <p>Kinetika ruang-waktu penuh (difusi multi-grup) dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; lanjut ke Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku sum lambda_i C_i sehingga memperoleh laju penurunan tak masuk akal saat rho &lt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Inhour dan Akar Stabil</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai reaktivitas rho dengan periode asimtotik reaktor T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi persamaan inhour satu-grup dan enam-grup untuk rho positif maupun negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Akar dominan omega_1 &gt; 0 (saat rho &gt; 0); akar cepat prompt drop omega_2 ~ -(beta-rho)/Lambda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho = Lambda omega + sum [beta_i omega / (omega + lambda_i)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusikan solusi percobaan e^(omega t) ke point kinetics; (2) eliminasi C_i untuk memperoleh persamaan inhour; (3) tentukan akar terbesar omega_1 dan periode T = 1/omega_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada aproksimasi satu-grup dengan beta = 0,0065, lambda = 0,08 s^(-1), Lambda = 10^(-4) s, dan rho = 0,001, akar asimtotik memberi T ~ (beta - rho)/(lambda rho) = 68,8 detik. Latihan: Bagaimana batas periode maksimum penurunan daya setelah SCRAM dalam (rho = -0,05)? Jawaban: Dibatasi oleh grup prekursor terlama (T_1/2 = 55,6 s, sehingga periode ~80 detik!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian grafik 7 akar inhour dirujuk ke Lamarsh &amp; Baratta (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 13.A ke Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setelah SCRAM dalam, daya neutron langsung anjlok ke nol dalam 0,01 detik tanpa ekor 80 detik.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Prompt Jump dan Prompt Drop</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lompatan cepat daya neutron seketika setelah batang kendali digerakkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aproksimasi prompt jump n_1 / n_0 = beta / (beta - rho) untuk |rho| &lt; beta.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetimbangan cepat dn/dt ~ 0 sementara C_i belum sempat berubah; kegagalan saat rho mendekati beta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_1 / n_0 = beta / (beta - rho).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan perubahan reaktivitas bertahap kecil |rho| &lt; beta; (2) anggap C_i tetap konstan pada detik pertama; (3) hitung rasio lompatan awal n_1/n_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika reaktivitas disuntikkan sebesar +0,0013 (0,20 dolar) pada reaktor U-235, daya melompat cepat sebesar 0,0065 / 0,0052 = 1,25 kali (+25%) sebelum merangkak naik lambat sesuai periode asimtotik. Latihan: Berapa nilai prompt drop jika SCRAM menyuntikkan rho = -0,05 (-7,7 dolar)? Jawaban: 0,0065 / 0,0565 = 0,115 (turun instan ke 11,5% lalu meluruh lambat).</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika saat rho &gt;= beta dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 13.B ke Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus prompt jump ketika rho &gt;= beta (menghasilkan pembagian nol atau angka negatif tak fisis).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Reaktivitas: Metode Doubling Time dan Rod Drop</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan laju perubahan daya terukur menjadi nilai reaktivitas batang kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung reaktivitas dari waktu penggandaan daya (t_d = T ln 2) menggunakan persamaan inhour.</p>
  <h4>Poin bahasan</h4>
  <p>Kalibrasi worth batang kendali; metode rod drop dan inverse kinetics.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T = t_d / ln(2); rho dari persamaan inhour.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur selang waktu daya berlipat dua t_d; (2) hitung periode reaktor T = t_d / 0,693; (3) masukkan omega = 1/T ke rumus inhour.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika daya reaktor berlipat ganda setiap t_d = 48 detik, periode reaktor T = 48/0,693 = 69,3 detik, yang sesuai dengan reaktivitas sekitar +0,001 (+100 pcm). Latihan: Mengapa metode rod drop cocok untuk mengukur reaktivitas negatif besar? Jawaban: Karena besarnya prompt drop n_1/n_0 = beta/(beta+|rho|) langsung memberi nilai |rho|.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma digital inverse kinetics tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 13.C ke Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu penggandaan t_d dengan periode eksponensial T.</p>
  </details>
  <details>
  <summary><h3>E. Efek Umpan Balik Reaktivitas Suhu Dasar</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan koefisien Doppler bahan bakar dan koefisien moderator ke kestabilan diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan syarat kestabilan intrinsik: alpha_T &lt; 0.</p>
  <h4>Poin bahasan</h4>
  <p>Umpan balik cepat Doppler (ms-detik) vs umpan balik lambat moderator (detik); stabilitas daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta rho = alpha_fuel * Delta T_f + alpha_mod * Delta T_m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Beri kenaikan daya kecil; (2) hitung kenaikan suhu bahan bakar dan moderator; (3) pastikan Delta rho negatif sehingga daya stabil kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika alpha_fuel = -3 pcm/K dan suhu bahan bakar naik 100 K akibat lonjakan kecil daya, umpan balik Doppler instan menyuntikkan -300 pcm yang segera meredam kenaikan daya. Latihan: Apa bahaya jika suatu desain reaktor memiliki koefisien void moderator bernilai positif besar? Jawaban: Pendidihan pendingin akan menaikkan daya yang semakin memperparah pendidihan (ketidakstabilan).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail desain koefisien void PWR/BWR dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap umpan balik suhu moderator secepat umpan balik Doppler bahan bakar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Bahan Bakar: U-235, Pu-239, dan U-233</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi sifat fisika nuklir ketiga isotop fisil utama untuk aplikasi energi.</p>
  <details>
  <summary><h3>A. Parameter Nuklir Termal U-235, Pu-239, dan U-233</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sigma_f, sigma_c, alpha, eta, nu, dan beta secara simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan kuantitatif ketiga isotop fisil pada energi acuan 0,0253 eV.</p>
  <h4>Poin bahasan</h4>
  <p>U-235 (eta=2,08, beta=0,0065); Pu-239 (eta=2,11, beta=0,0021); U-233 (eta=2,29, beta=0,0026).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pembiakan termal menuntut eta &gt; 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan nilai eta untuk peluang pembiakan termal; (2) bandingkan beta untuk kemudahan kontrol; (3) evaluasi tangkapan parasitik alpha.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U-233 memiliki nilai eta termal tertinggi (2,29) dan alpha terendah (~0,09), menjadikannya satu-satunya isotop yang secara praktis mendukung pembiakan (breeding) di spektrum termal! Latihan: Mengapa U-235 paling mudah dikendalikan secara operasional dibanding Pu-239 dan U-233? Jawaban: Karena memiliki fraksi neutron tunda beta paling besar (0,0065).</p>
  <h4>Batas Cakupan</h4>
  <p>Ekonomi siklus bahan bakar dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Pu-239 selalu lebih unggul daripada U-235 di spektrum termal (nilai alpha-nya tinggi dan beta-nya kecil).</p>
  </details>
  <details>
  <summary><h3>B. Produksi Pu-239 dari Tangkapan Neutron pada U-238</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri rantai transmutasi fertile menjadi fisil di dalam teras reaktor uranium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fraksi daya yang perlahan berpindah dari U-235 ke Pu-239 selama pembakaran (burnup).</p>
  <h4>Poin bahasan</h4>
  <p>U-238 + n -&gt; U-239 (23,5 m) -&gt; Np-239 (2,36 d) -&gt; Pu-239; rasio konversi (CR ~ 0,6 di PWR).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CR = (laju produksi fisil baru) / (laju pemusnahan fisil lama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung serapan U-238 termal dan resonansi; (2) lacak peluruhan beta ganda ke Pu-239; (3) catat peran Pu-239 pada akhir siklus bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktor PWR komersial standar, saat bahan bakar mencapai akhir siklus (~45 GWd/tU), sekitar 40-50% total daya fisi sesungguhnya dihasilkan oleh Pu-239 yang terbentuk di dalam teras! Latihan: Mengapa Pu-239 disebut isotop fisil buatan meski tidak ada di kerak Bumi? Jawaban: Karena diproduksi melalui tangkapan neutron pada U-238.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan kimia Plutonium dari bahan bakar bekas di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 8; dari Bab 14.A ke Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahan bakar UO_2 4% hanya membakar U-235 dari hari pertama hingga akhir siklus.</p>
  </details>
  <details>
  <summary><h3>C. Siklus Thorium-232 dan U-233</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan potensi kelimpahan thorium dan keuntungan pengurangan aktinida minor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri rantai transmutasi Th-232 -&gt; Pa-233 (27 hari) -&gt; U-233.</p>
  <h4>Poin bahasan</h4>
  <p>Kelimpahan Th ~ 3-4x U di kerak Bumi; waktu paruh Pa-233 cukup panjang (27 hari); produksi U-232.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Th-232 + n -&gt; Th-233 (22 m) -&gt; Pa-233 (27 d) -&gt; U-233.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung serapan Th-232; (2) perhatikan risiko Pa-233 menangkap neutron sebelum meluruh menjadi U-233; (3) evaluasi produksi pengotor gamma keras Tl-208 dari rantai U-232.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena U-233 sedikit tercampur U-232 (yang menghasilkan Tl-208 pemancar gamma 2,6 MeV), bahan bakar thorium memiliki ketahanan proliferasi alami namun memerlukan penanganan jarak jauh ber-perisai. Latihan: Mengapa thorium sendiri tidak bisa langsung digunakan tanpa bahan pemicu awal (driver)? Jawaban: Karena Th-232 bersifat fertile (bukan fisil termal).</p>
  <h4>Batas Cakupan</h4>
  <p>Reaktor garam cair thorium (MSR) dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 14.B ke Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut Thorium-232 sebagai bahan bakar fisil yang dapat langsung kritis sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan Isotop Fisil di Spektrum Neutron Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lompatan nilai eta Pu-239 di atas 3,0 pada energi di atas 100 keV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan alpha dan eta Pu-239, U-235, dan U-233 di rentang neutron cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio pembiakan BR &gt; 1 untuk Pu-239/U-238 di spektrum cepat; penurunan tajam capture alpha.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta(Pu-239, 1 MeV) ~ 2,9 - 3,0; BR = eta - 1 - kebocoran/serapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi penurunan alpha pada energi cepat; (2) hitung kelebihan neutron (eta - 2) untuk pembiakan; (3) cek potensi pembakaran aktinida minor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di spektrum neutron cepat (~0,5-1 MeV), rasio tangkapan-ke-fisi (alpha) Pu-239 anjlok dari 0,36 (termal) menjadi &lt; 0,05, melambungkan nilai eta mendekati 3,0 sehingga reaktor pembiak cepat (FBR) mampu memproduksi lebih banyak bahan fisil daripada yang dikonsumsinya. Latihan: Berapa nilai minimum teoritis eta agar pembiakan bahan bakar dimungkinkan? Jawaban: eta &gt; 2 (1 untuk menjaga rantai + 1 untuk membuat bahan fisil baru + margin kebocoran).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknologi pendinginan natrium cair dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 14.C ke Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap reaktor termal berbasis U-235 dapat mencapai rasio pembiakan BR &gt; 1.</p>
  </details>
  <details>
  <summary><h3>E. Aktinida Minor dan Konsekuensi Transmutasi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pembentukan Np-237, Am-241, dan Cm-244 akibat tangkapan radiatif berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri jalur non-fisi di dalam bahan bakar menuju limbah berumur sangat panjang.</p>
  <h4>Poin bahasan</h4>
  <p>U-235 -&gt; U-236 -&gt; Np-237; Pu-239 -&gt; Pu-240 -&gt; Pu-241 -&gt; Am-241 (T_1/2 = 432 tahun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penampang fisi/tangkapan aktinida minor jauh lebih baik di spektrum cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lacak rantai tangkapan radiatif di atas Pu-239; (2) hitung waktu paruh radiotoksisitas panjang; (3) nilai efektivitas transmutasi dalam reaktor cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada reaktor termal, banyak aktinida minor seperti Am-241 lebih cenderung menangkap neutron daripada berfisi; di reaktor cepat, sebagian besar aktinida minor tersebut dapat langsung difisikan menjadi produk fisi berumur jauh lebih pendek. Latihan: Mengapa siklus thorium menghasilkan lebih sedikit aktinida transuranik (Pu/Am/Cm)? Jawaban: Karena dimulai dari nomor massa lebih ringan (A=232), membutuhkan jauh lebih banyak tangkapan berurutan untuk mencapai Plutonium.</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke metode pengukuran eksperimental penampang lintang di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 11; dari Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh limbah radioaktif jangka panjang (&gt;1.000 tahun) berasal dari produk fisi (sebagian besar didominasi aktinida minor).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengukuran Eksperimental dan Detektor Neutron</h2></summary>
<p><strong>Catatan:</strong> Memahami bagaimana data penampang lintang fisi dan fluks neutron diukur di laboratorium.</p>
  <details>
  <summary><h3>A. Pengukuran Time-of-Flight (ToF) untuk Resolusi Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih waktu tempuh sepanjang lintasan terbang untuk memisahkan puncak eV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi neutron nonrelativistik dari panjang lintasan L dan waktu terbang t.</p>
  <h4>Poin bahasan</h4>
  <p>Fasilitas pulsa ToF (n_TOF CERN, GELINA, ORELA); resolusi energi Delta E/E = 2 Delta t/t.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_n = (1/2) m_n (L / t)^2; untuk t dalam us dan L dalam m: E (eV) = [72,3 L / t]^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tembakkan pulsa proton/elektron ke target pemancar neutron; (2) ukur waktu t hingga sinyal fisi terdeteksi pada jarak L; (3) konversi t ke E_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fasilitas n_TOF dengan lintasan L = 185 m, neutron 6,67 eV (resonansi U-238) membutuhkan waktu terbang t = 72,3 x 185 / sqrt(6,67) = 5.180 us (~5,2 ms). Latihan: Bagaimana cara meningkatkan resolusi energi ToF? Jawaban: Memperpanjang jarak terbang L atau mempersempit durasi pulsa awal Delta t.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis koreksi self-indication tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus nonrelativistik untuk neutron berenergi ratusan MeV.</p>
  </details>
  <details>
  <summary><h3>B. Kamar Fisi (Fission Chamber) untuk Pemantauan Fluks</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan lapisan tipis U-235 untuk mendeteksi neutron melalui pulsa raksasa fragmen fisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan diskriminasi gamma alami dari pulsa ~168 MeV fragmen fisi.</p>
  <h4>Poin bahasan</h4>
  <p>Ionisasi gas oleh fragmen bermuatan ganda (~20e); lapisan U-235 (termal) atau U-238 (cepat); mode pulsa vs Campbelling.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pulsa fisi ~ 100 MeV vs pulsa gamma ~ 1 MeV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lapisi elektroda dengan film tipis U-235 (~mg/cm^2); (2) atur ambang diskriminator di atas gangguan gamma; (3) ukur laju fisi sebanding fluks neutron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kamar fisi sangat kebal terhadap medan gamma tinggi di dalam teras reaktor karena pulsa ionisasi fragmen fisi puluhan hingga ratusan kali lebih besar daripada elektron Compton. Latihan: Mengapa lapisan U-235 di kamar fisi harus sangat tipis (&lt; 2 mg/cm^2)? Jawaban: Agar fragmen fisi dapat lolos keluar ke dalam gas pengisi tanpa berhenti di dalam lapisan uranium sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail rangkaian elektronik pra-penguat tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 9; dari Bab 15.A ke Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kamar fisi tebal lebih sensitif (lapisan tebal justru menahan fragmen sendiri).</p>
  </details>
  <details>
  <summary><h3>C. Detektor Proporsional He-3 dan BF_3</h3></summary>
  <p><strong>Catatan:</strong> Mengandalkan reaksi eksotermik neutron termal bernilai-Q tinggi untuk deteksi berefisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sinyal ionisasi dari reaksi n + He-3 -&gt; p + H-3 (Q = 0,764 MeV) dan n + B-10 -&gt; Li-7 + alpha.</p>
  <h4>Poin bahasan</h4>
  <p>He-3: sigma = 5.330 b (termal); B-10: sigma = 3.840 b (termal); prinsip efek dinding (wall effect).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n + He-3 -&gt; p (0,573 MeV) + t (0,191 MeV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Isi tabung proporsional dengan He-3 bertekanan beberapa atm; (2) ukur pulsa ionisasi puncak penuh 0,764 MeV; (3) kenali bahu energi rendah akibat wall effect.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena memiliki penampang lintang 5.330 barn dan hampir buta terhadap gamma, tabung He-3 menjadi standar utama detektor neutron termal laboratorium (meski mahal akibat kelangkaan gas). Latihan: Mengapa kedua produk proton dan triton memancar berlawanan arah 180 derajat? Jawaban: Karena momentum neutron termal hampir nol (kekekalan momentum).</p>
  <h4>Batas Cakupan</h4>
  <p>Detektor alternatif berbasis serat sintilator ZnS/Li-6 disinggung singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 9; dari Bab 15.B ke Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tabung He-3 efisien untuk langsung menangkap neutron cepat 2 MeV tanpa moderator polietilena.</p>
  </details>
  <details>
  <summary><h3>D. Metode Aktivasi Foil untuk Fluks Energi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan lembaran logam tipis (Au, In, Ni, Al) untuk mengukur fluks dari aktivitas terinduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan reaksi ber-ambang seperti In-115(n, n')In-115m atau Al-27(n, alpha)Na-24.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran rasio kadmium (cadmium ratio) untuk memisahkan fluks termal dari epitermal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_sat = Sigma * phi * V; A(t) = A_sat (1 - e^(-lambda t_irr)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Iradiasi foil selama t_irr; (2) hitung aktivitas gamma menggunakan detektor HPGe; (3) koreksi waktu tunggu dan peluruhan selama pengukuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembaran emas (Au-197) memiliki resonansi tajam di 4,9 eV sehingga jika dibungkus kadmium (menyerap neutron &lt; 0,5 eV), aktivitasnya langsung mengukur komponen fluks epitermal. Latihan: Apa keunggulan utama metode aktivasi foil di dalam teras reaktor panas? Jawaban: Tidak membutuhkan kabel listrik maupun komponen elektronik sensitif radiasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma unfolding spektrum neutron multigroup di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 9; dari Bab 15.C ke Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengoreksi peluruhan isotop aktif selama waktu pemindahan dari teras ke detektor HPGe.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ketidakpastian Data Penampang Lintang</h3></summary>
  <p><strong>Catatan:</strong> Memahami sumber error statistik dan sistematis dalam pustaka nuklir modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan koreksi self-shielding sampel, background ruang, dan normalisasi fluks standar.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks kovarians ENDF; propagasi ketidakpastian ke nilai k_eff reaktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar acuan fisi internasional: U-235(n, f) dan H-1(n, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi error statistik cacah; (2) periksa error sistematis ketebalan sampel dan efisiensi kamar fisi; (3) propagasikan ke perhitungan ketidakpastian k_eff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketidakpastian hanya ~0,5% pada data penampang lintang U-235 dan U-238 masih mampu menggeser prediksi k_eff teras sebesar beberapa ratus pcm (~0,5 dolar)! Latihan: Mengapa pengukuran perbandingan rasio sigma_f(Pu-239)/sigma_f(U-235) lebih akurat daripada pengukuran mutlak? Jawaban: Karena ketidakpastian besar pada fluks neutron absolut saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke aplikasi deteksi antineutrino reaktor dan fenomena Oklo di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka pada tabel penampang lintang standar memiliki ketidakpastian nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Fenomena Alam dan Aplikasi Non-Reaktor Fisi</h2></summary>
<p><strong>Catatan:</strong> Mengulas reaktor nuklir alami Oklo, emisi antineutrino reaktor, dan pemantauan global.</p>
  <details>
  <summary><h3>A. Reaktor Nuklir Alami Oklo (Gabon, 1,7 Miliar Tahun Lalu)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana air tanah dan pengayaan alami 3% U-235 memicu fisi berantai alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kelimpahan U-235 di masa lalu menggunakan waktu paruh U-235 (0,704 Ga) vs U-238 (4,47 Ga).</p>
  <h4>Poin bahasan</h4>
  <p>Kelimpahan U-235 ~3,1% pada 1,7 Ga lalu; air tanah sebagai moderator alami; bukti deplesi U-235 dan produk fisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R(t) = [U-235/U-238]_0 * exp((lambda_235 - lambda_238) t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil rasio saat ini 0,00725; (2) hitung mundur ke t = 1,7 miliar tahun; (3) temukan kelimpahan ~3% setara bahan bakar PWR modern!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 1,7 miliar tahun lalu, rasio U-235/U-238 adalah 0,00725 x exp((0,985 - 0,155) x 1,7) ~ 0,030 (3% pengayaan alami!), memungkinkan air hujan memoderasi neutron dan menyalakan reaksi berantai alami di Oklo. Latihan: Apa mekanisme umpan balik alami yang mencegah Oklo meledak? Jawaban: Panas fisi mendidihkan air tanah (moderator hilang) sehingga reaksi otomatis padam hingga dingin kembali.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail geologi tambang uranium Gabon di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kelimpahan U-235 di kerak Bumi selalu 0,72% sejak awal terbentuknya Bumi.</p>
  </details>
  <details>
  <summary><h3>B. Reaktor Fisi sebagai Sumber Antineutrino Terbesar Buatan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ~6 antineutrino per fisi dengan laju ~2 x 10^20 anti-nu_e/s per GW_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung fluks antineutrino di sekitar pembangkit listrik tenaga nuklir untuk fisika partikel dan pemantauan.</p>
  <h4>Poin bahasan</h4>
  <p>6 antineutrino beta per fisi; daya 3 GW_t ~ 6 x 10^20 anti-nu_e/s; penemuan pertama neutrino oleh Cowan-Reines (1956).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N_{anti-nu} ~ 6 / (200 MeV) ~ 1,9 x 10^20 s^(-1) per GW_t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung laju fisi per detik untuk daya P_0 (GW_t); (2) kalikan dengan ~6 antineutrino per fisi; (3) bagi dengan 4 pi L^2 untuk fluks pada jarak L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jarak L = 1 km dari reaktor 3 GW_t, fluks antineutrino mencapai 6 x 10^20 / (4 pi (10^5)^2) = 4,8 x 10^9 cm^(-2) s^(-1). Latihan: Mengapa detektor antineutrino reaktor dapat memantau kandungan Plutonium-239 tanpa membuka teras? Jawaban: Karena spektrum energi antineutrino dari U-235 berbeda terukur daripada dari Pu-239.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail osilasi theta_13 Daya Bay/RENO/Double Chooz dirujuk ke Giunti &amp; Kim (2007).</p>
  <h4>Keterkaitan</h4>
  <p>Giunti dan Kim (2007), Bab 1 &amp; 12; dari Bab 16.A ke Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah antineutrino yang dilepaskan per reaksi fisi hanya 1 atau 2 partikel.</p>
  </details>
  <details>
  <summary><h3>C. Produksi Radioisotop Medis dan Industri dari Fisi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hasil fisi U-235 untuk memproduksi Mo-99/Tc-99m dan Co-60.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rantai Mo-99 (66 jam) -&gt; Tc-99m (6 jam) yang menopang jutaan pencitraan medis setiap tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Yield Mo-99 ~ 6,1%; target pengayaan rendah (LEU); alternatif iradiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y(Mo-99) ~ 6,1% dari fisi U-235 termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Iradiasi target U-235 di reaktor riset berfluks tinggi; (2) ekstraksi kimia Mo-99 dari produk fisi; (3) distribusikan generator Tc-99m ke rumah sakit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lebih dari 80% prosedur kedokteran nuklir diagnostik di dunia bergantung pada isotop Tc-99m yang dipasok dari Mo-99 hasil fisi U-235. Latihan: Mengapa generator Mo-99 harus dipasok terus menerus setiap minggu? Jawaban: Karena waktu paruh Mo-99 hanya 66 jam (~2,75 hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur klinis kedokteran nuklir dirujuk ke bidang Kedokteran.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 9; dari Bab 16.B ke Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Mo-99 dapat disimpan bertahun-tahun seperti sumber Cs-137.</p>
  </details>
  <details>
  <summary><h3>D. Batas Fisi Bintang dan Penghentian Proses r-Process</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan daur ulang fisi (fission cycling) dalam penggabungan bintang neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan batas Bohr-Wheeler (Z^2/A) dengan batas atas massa nukleosintesis alam semesta.</p>
  <h4>Poin bahasan</h4>
  <p>Fisi terinduksi neutron dan fisi spontan di A ~ 260-280; mengembalikan inti ke A ~ 130 (kaitan dengan Buku 16!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z ~ 94-100, A ~ 260-280 menghentikan pertumbuhan r-process.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ikuti penangkapan neutron cepat r-process hingga wilayah aktinida superberat; (2) evaluasi penghalang fisi; (3) belah inti kembali menjadi dua puncak di sekitar A ~ 130-140.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fission cycling dalam kilonova seperti GW170817 menjaga agar puncak kelimpahan unsur berat di sekitar emas dan platinum (A~195) dan unsur A~130 terisi konsisten. Latihan: Buku sebelumnya mana dalam cabang ini yang mengulas observasi kilonova GW170817? Jawaban: Buku 16 (Multimessenger Astronomy).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi jaringan r-process dirujuk ke cabang Astrofisika.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 16.C ke Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira proses r-process dapat membentuk unsur stabil tanpa batas hingga Z = 200.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Batas Cakupan Fisika Fisi vs Rekayasa Reaktor</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas batas tegas antara Buku 17 dan Buku 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan topik fisika inti yang selesai di Buku 17 vs topik rekayasa yang dilanjutkan di Buku 18.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 17: mekanisme, sigma, neutron prompt/delayed, fragmen, racun, point kinetics dasar; Buku 18: termohidrolik, desain PLTN, keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat: Buku 17 -&gt; Buku 18 (Rekayasa Reaktor Fisi &amp; Fusi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan nilai sigma_f, nu, beta, dan Q dari Buku 17; (2) masukkan ke analisis perpindahan panas dan hidrolik di Buku 18; (3) pertahankan konsistensi data ENDF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah mengetahui bahwa 1 fisi menghasilkan ~200 MeV di Buku 17, Buku 18 menjawab bagaimana mengekstrak 3.000 MW_t tersebut dari air bertekanan 155 bar tanpa melelehkan selongsong zirkaloi. Latihan: Mengapa topik termohidrolik pompa pendingin tidak dibahas rinci di sini? Jawaban: Agar fokus fisika nuklir murni tetap tajam dan tidak tumpang tindih dengan Buku 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Pindah ke latihan kuantitatif terpadu dan sintesis akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 1-11; dari Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan mekanisme inti majemuk dengan standar konstruksi sipil bangunan reaktor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu dan Studi Kasus Perhitungan Fisi</h2></summary>
<p><strong>Catatan:</strong> Menguji penguasaan numerik dari penampang lintang hingga periode daya reaktor.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Laju Fisi dan Konsumsi U-235 Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kebutuhan massa U-235 murni untuk PLTN 1.000 MW_e.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi daya listrik (efisiensi 33%) ke daya termal, laju fisi, dan massa bahan bakar per tahun.</p>
  <h4>Poin bahasan</h4>
  <p>E_fisi = 200 MeV = 3,204 x 10^(-11) J; efisiensi termal eta_th ~ 33%; capacity factor ~ 90%.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>m(g/hari) ~ 1,05 * P_th(MW_t) untuk U-235.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung P_th = P_e / 0,33 = 3.000 MW_t; (2) hitung laju fisi R = P_th / E_fisi; (3) kalikan dengan waktu 1 tahun (CF 90%) dan konversi ke kg U-235.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 3.000 MW_t, konsumsi U-235 adalah ~3.150 g/hari ~ 1.035 kg/tahun pada CF 90%. Dengan pengayaan 4%, diperlukan sekitar 26 ton UO_2 segar tiap tahun (bila tanpa kontribusi Pu-239). Latihan: Mengapa angka kebutuhan bahan bakar aktual lebih rendah dari hitungan U-235 murni saja? Jawaban: Karena sebagian besar daya akhir siklus disumbangkan oleh Pu-239 hasil konversi U-238.</p>
  <h4>Batas Cakupan</h4>
  <p>Hitungan ekonomi tambang uranium di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; lanjut ke Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi daya listrik 1.000 MW_e dengan efisiensi termal ~0,33 sehingga meleset faktor 3.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 2: Neraca Neutron dalam Bahan Bakar Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor eta efektif pada bahan bakar oksida uranium diperkaya 3%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan kontribusi serapan U-238 (sigma_c = 2,7 b) bersama U-235 (sigma_f = 585 b, sigma_c = 99 b).</p>
  <h4>Poin bahasan</h4>
  <p>Rasio atom N_238 / N_235 = (97/3) x (235/238) = 31,9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta_fuel = nu_235 * (N_235 sigma_f,235) / [N_235 sigma_a,235 + N_238 sigma_a,238].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung rasio jumlah atom N_238/N_235; (2) evaluasi pembilang (produksi) dan penyebut (serapan total bahan bakar); (3) hitung eta_fuel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengayaan 3%, N_238 sigma_a,238 = 31,9 x 2,7 = 86,1 b, dibanding N_235 sigma_a,235 = 684 b. Maka eta_fuel = 2,43 x 585 / (684 + 86,1) = 1,85! Latihan: Hitung eta_fuel untuk uranium alam (0,7% U-235, N_238/N_235 = 140). Jawaban: 2,43 x 585 / (684 + 378) = 1,34.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi geometri kisi pin bahan bakar dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 5; dari Bab 17.A ke Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung eta bahan bakar UO_2 memakai angka 2,08 (hanya berlaku untuk U-235 murni 100%).</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 3: Evaluasi Rasio Capture vs Fisi Lintas Energi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan margin pembiakan U-235, Pu-239, dan U-233.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji konsistensi hubungan alpha = sigma_c/sigma_f dan eta = nu/(1+alpha).</p>
  <h4>Poin bahasan</h4>
  <p>U-235 (termal: alpha=0,169, eta=2,08); Pu-239 (termal: alpha=0,360, eta=2,11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>eta = nu / (1 + alpha).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil nilai sigma_c dan sigma_f; (2) hitung alpha; (3) periksa kecocokan eta terhadap nilai referensi IAEA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Pu-239 termal, 270 / 750 = 0,360 sehingga eta = 2,87 / 1,360 = 2,11 (hampir sama dengan U-235 meski nu jauh lebih besar!). Latihan: Mengapa nilai eta Pu-239 melonjak saat dipindah ke spektrum neutron cepat? Jawaban: Karena alpha anjlok drastis ke &lt; 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan data ENDF multi-grup.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 17.B ke Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung alpha sebagai sigma_c / (sigma_f + sigma_c) alih-alih sigma_c / sigma_f.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 4: Perhitungan Prompt Jump dan Periode</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi tanggapan daya terhadap penarikan kecil batang kendali +50 pcm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan point kinetics satu-grup pada rho = +50 pcm (+0,0005).</p>
  <h4>Poin bahasan</h4>
  <p>beta = 0,0065, lambda = 0,08 s^(-1), Lambda = 10^(-4) s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_1/n_0 = 0,0065 / 0,0060; T ~ 0,0060 / (0,08 x 0,0005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Konversi 50 pcm ke 0,0005; (2) hitung lompatan cepat prompt jump; (3) hitung periode daya asimtotik T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk rho = +50 pcm, daya langsung melonjak +8,3% (1,083x) lalu naik sangat tenang dengan periode T = 150 detik (waktu penggandaan 104 detik). Latihan: Bandingkan jika rho = +50 pcm disuntikkan ke reaktor Pu-239 (beta = 0,0021). Jawaban: Prompt jump jauh lebih tajam (1,31x atau +31%) dan periode lebih singkat (~40 detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Simulasi numerik Runge-Kutta tidak dirinci.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 7; dari Bab 17.C ke Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi satuan pcm (10^(-5)) menjadi desimal sebelum memasukkan ke rumus.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus 5: Estimasi Jarak Atenuasi Berkas Neutron Termal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketebalan perisai boron dan kadmium untuk menghentikan neutron termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Sigma_a dan HVL untuk B-10, Cd-113, dan Gd-157.</p>
  <h4>Poin bahasan</h4>
  <p>B-10 (3.840 b), Cd (2.450 b alami), Gd (49.000 b alami); HVL = ln(2)/Sigma_a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>I(x) = I_0 e^(-Sigma_a x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kerapatan atom N dari massa jenis dan M; (2) evaluasi Sigma_a = N sigma_a; (3) hitung ketebalan untuk atenuasi 99,9%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lempeng logam kadmium tipis setebal 0,5 mm (Sigma_a ~ 114 cm^(-1)) mampu menyerap 1 - exp(-114 x 0,05) = 99,67% seluruh neutron termal yang datang! Latihan: Mengapa lembaran kadmium sangat lemah menahan neutron epitermal (&gt; 1 eV)? Jawaban: Karena resonansi raksasa kadmium terpotong tajam tepat di sekitar 0,5 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Perisai biologis beton bertulang dan air dirinci di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3 &amp; 9; dari Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketebalan perisai kadmium 0,5 mm efektif menghentikan neutron cepat 2 MeV.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Konsep dan Daftar Periksa Fisika Fisi</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 17 dengan ringkasan menyeluruh dan jembatan menuju Buku 18.</p>
  <details>
  <summary><h3>A. Peta Alur Fisika Fisi dari Inti ke Daya Reaktor</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua besaran kunci mulai dari Z^2/A hingga panas peluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum alur logis 18 bab buku Fisi Nuklir dalam satu peta konsep terintegrasi.</p>
  <h4>Poin bahasan</h4>
  <p>Model tetes cairan -&gt; compound nucleus -&gt; sigma(E) -&gt; prompt/delayed neutron -&gt; fragmen/racun -&gt; point kinetics.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai sebab-akibat fisika fisi nuklir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pahami penyebab energetika fisi (~200 MeV); (2) hitung laju reaksi dengan Sigma phi; (3) pastikan kontrol daya lewat neutron tunda dan Doppler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keselamatan dan kendali sebuah reaktor daya modern ditopang oleh dua hadiah fisika nuklir murni: neutron tunda (beta = 0,0065) yang memperlambat periode daya, dan pelebaran Doppler U-238 yang mengerem lonjakan suhu secara otomatis. Latihan: Dua besaran mana yang paling penting saat membedakan reaktor termal vs reaktor cepat? Jawaban: Perbedaan nilai sigma_f(E) dan nilai alpha(E) (terutama untuk Pu-239).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kajian rekayasa detail di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 2-3 &amp; 5-7; lanjut ke Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kendali daya reaktor bergantung pada kecepatan motor batang kendali semata tanpa fisika neutron tunda.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Mandiri Perhitungan Fisi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pemeriksaan cepat untuk mencegah kesalahan satuan dan asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan umum barn vs cm^2, eV vs MeV, pcm, dan energi termal vs cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist 6 poin: [1] 1 b = 10^(-24) cm^2; [2] 1 fisi = 200 MeV; [3] sum Y = 200%; [4] beta sesuai isotop; [5] T operasi vs 293 K; [6] alpha = sigma_c/sigma_f.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta cepat: 1 MeV = 1,602 x 10^(-13) J; 1 g U-235 ~ 1 MWd.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek konsistensi satuan Sigma = N sigma; (2) pastikan rho &lt; beta pada rumus prompt jump; (3) cek jumlah 6 grup prekursor tepat sama dengan beta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghitung konsumsi U-235, ingat patokan emas ~1 gram U-235 habis per MW-hari energi termal untuk langsung mendeteksi kesalahan orde besaran. Latihan: Jika hasil hitung laju fisi 1 GW_t Anda bernilai 10^15 fisi/s, apakah masuk akal? Jawaban: Tidak, salah 4 orde besaran (seharusnya ~3,1 x 10^19 fisi/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup daftar periksa kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 3; dari Bab 18.A ke Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan energi fisi 200 MeV tanpa memisahkan 12 MeV antineutrino ketika menghitung energi termal presisi.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan Menuju Buku 18 (Rekayasa Reaktor Fisi dan Fusi)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur transisi lancar menuju topik desain reaktor, termohidrolik, dan fusi tokamak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan keluaran fisika Buku 17 ke input rekayasa PWR, BWR, SMR, dan fusi D-T.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 17 (Fisi Inti) -&gt; Buku 18 (Rekayasa Reaktor) &amp; Wesson (2011) untuk fusi tokamak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat: sigma_f, nu, beta, decay heat, Xe-135.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan laju fisi dan decay heat untuk perpindahan panas di Buku 18; (2) gunakan neutron tunda untuk desain sistem kendali; (3) bandingkan kepadatan energi fisi (~200 MeV/fisi) vs fusi D-T (~17,6 MeV/fusi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meski satu reaksi fisi U-235 (200 MeV) melepaskan ~11 kali lebih banyak energi daripada satu reaksi fusi D-T (17,6 MeV), energi per satuan massa bahan bakar fusi jauh lebih besar (3,5 MeV/nukleon vs 0,85 MeV/nukleon)! Latihan: Mengapa buku ini tidak membahas desain dinding selongsong zirkaloi dan pompa pendingin primer? Jawaban: Karena topik tersebut menjadi bahasan inti Buku 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas cakupan tegas mencegah tumpang tindih dengan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018); Wesson (2011); dari Bab 18.B ke Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan energi fusi vs fisi hanya per reaksi tanpa menghitung per nukleon (per gram bahan bakar).</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Radiasi dan Budaya Transparansi Data</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pemahaman objektif tentang manajemen limbah, panas peluruhan, dan risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum alasan mengapa pemahaman fisika fisi yang tepat menghilangkan mitos dan memperkuat desain keselamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan fisi terkendali vs senjata; peran defense-in-depth; manajemen panas peluruhan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga fungsi keselamatan utama: Kendali reaktivitas, Pendinginan, Pengungkungan (3C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Verifikasi umpan balik negatif Doppler dan moderator; (2) jamin pendinginan pasif panas peluruhan; (3) pastikan integritas penghalang ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelajaran dari sejarah operasi PLTN menegaskan bahwa tiga fungsi keselamatan (pengendalian reaksi berantai, pendinginan terus-menerus untuk decay heat, dan pengungkung produk fisi) semuanya berakar langsung pada fisika yang dipelajari dalam buku ini. Latihan: Mengapa pengayaan 4% pada PLTN tidak mungkin mengalami ledakan nuklir seperti bom? Jawaban: Karena tidak cukup cepat dan tinggi untuk mencapai kondisi superkritis prompt dengan neutron cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Regulasi nasional BAPETEN/NRC berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018), Bab 11; dari Bab 18.C ke Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan risiko termal kehilangan pendingin (decay heat) dengan ledakan fisi berantai.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Daftar Rujukan Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sumber primer resmi fisika fisi dan basis data nuklir internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan acuan buku ajar dan pustaka data IAEA/OECD-NEA yang terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Lamarsh &amp; Baratta (2018/2022); Wesson (2011); basis data ENDF/B-VIII.0 dan JANIS IAEA/NEA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan konsisten di seluruh 18 bab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan Lamarsh &amp; Baratta untuk teori fisi, moderasi, dan kinetika titik; (2) gunakan basis data JANIS/IAEA untuk nilai penampang lintang terbaru; (3) gunakan Wesson (2011) sebagai jembatan ke cabang fusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh data penampang lintang termal U-235 (585 b fisi, 99 b tangkapan) dan fraksi neutron tunda (beta = 0,0065) dapat diverifikasi langsung pada perangkat lunak JANIS OECD-NEA dan tabel IAEA. Latihan: Di mana Anda dapat memeriksa hasil fisi kumulatif terbaru untuk rantai massa A = 135? Jawaban: Basis data IAEA Nuclear Data Services / ENDF/B-VIII.0.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh rangkaian Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Lamarsh dan Baratta (2018); Wesson (2011); dari Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka penampang lintang atau waktu paruh tanpa merujuk sumber data resmi IAEA/ENDF.</p>
  </details>
</details>

