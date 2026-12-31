<h1>Algoritma Shor dan Algoritma Grover</h1>

<h2>Daftar Bab Buku 10</h2>
<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> 04. Fisika Kuantum | <strong>Rumpun:</strong> Informasi Kuantum dan Komputasi Kuantum | <strong>Identitas:</strong> Blueprint Buku 10.md (No. 161)</p>
<p><strong>Ringkasan Cakupan:</strong> Blueprint ini memetakan 20 bab (106 subbab) yang membahas algoritma Shor (QFT, QPE, pencarian orde, faktorisasi, logaritma diskret, estimasi sumber daya fisik, dan implikasi kriptografi pasca-kuantum NIST) serta algoritma Grover (superposisi, oracle fase, difusi, rotasi bidang 2D, BBHT, amplifikasi dan estimasi amplitudo, batas bawah BBBV, dan implikasi terhadap kriptografi simetris). Materi dasar qubit dan matriks densitas berada pada Buku 08, gerbang dan sirkuit dasar berada pada Buku 09, koreksi kesalahan kuantum pada Buku 11, dan protokol QKD pada Buku 12.</p>
<ol>
  <li>Bab 1: Landasan Kompleksitas Kuantum dan Masalah Struktur Tersembunyi (6 subbab)</li>
  <li>Bab 2: Transformasi Fourier Kuantum (QFT) dan Sifat Uniter (5 subbab)</li>
  <li>Bab 3: Estimasi Fase Kuantum (QPE) sebagai Mesin Pencari Periode (5 subbab)</li>
  <li>Bab 4: Teori Bilangan Modular untuk Algoritma Shor (6 subbab)</li>
  <li>Bab 5: Arsitektur Lengkap Algoritma Shor untuk Faktorisasi Integer (5 subbab)</li>
  <li>Bab 6: Desain Sirkuit Aritmetika Modular dan Optimasi Register Shor (5 subbab)</li>
  <li>Bab 7: Logaritma Diskret Kuantum dan Perluasan ke Kurva Eliptik (6 subbab)</li>
  <li>Bab 8: Estimasi Sumber Daya Fisik Shor pada Komputer Kuantum Toleran-Salah (5 subbab)</li>
  <li>Bab 9: Implikasi Kriptografi Algoritma Shor dan Migrasi Pasca-Kuantum (5 subbab)</li>
  <li>Bab 10: Fondasi Algoritma Grover: Pencarian Tak Terstruktur O(sqrt(N)) (6 subbab)</li>
  <li>Bab 11: Interpretasi Geometri Dua Dimensi dan Jumlah Iterasi Optimal (5 subbab)</li>
  <li>Bab 12: Pencarian Multi-Solusi dan Jumlah Solusi M Tidak Diketahui (5 subbab)</li>
  <li>Bab 13: Amplifikasi Amplitudo dan Estimasi Amplitudo Kuantum (QAE) (6 subbab)</li>
  <li>Bab 14: Optimalitas Grover dan Batas Bawah Kompleksitas Kueri (BBBV) (5 subbab)</li>
  <li>Bab 15: Konstruksi Oracle Praktis dan Arsitektur Sirkuit Grover (5 subbab)</li>
  <li>Bab 16: Implikasi Grover terhadap Kriptografi Simetris dan Fungsi Hash (6 subbab)</li>
  <li>Bab 17: Aplikasi Algoritma Grover di Luar Pencarian Basis Data (5 subbab)</li>
  <li>Bab 18: Sensitivitas Noise dan Dekoherensi pada Shor dan Grover (5 subbab)</li>
  <li>Bab 19: Perbandingan Komprehensif dan Peta Jalan Rekayasa Algoritma (5 subbab)</li>
  <li>Bab 20: Sintesis Kasus Studi, Latihan Integratif, dan Persiapan Naskah (5 subbab)</li>
</ol>

<details><summary><h2>Bab 1: Landasan Kompleksitas Kuantum dan Masalah Struktur Tersembunyi</h2></summary><p><strong>Catatan:</strong> Bab ini membandingkan kompleksitas, interferensi, kueri oracle, biaya klasik, Shor, dan Grover. Berbekal qubit dan gerbang dari Buku 08 dan 09, pembaca menilai percepatan dari struktur matematis versus pencarian tak terstruktur; QFT dan sifat uniter dibahas di Bab 2.</p><details><summary><h3>A. Taksonomi Kelas Kompleksitas BPP, BQP, dan NP</h3></summary><p><strong>Catatan:</strong> Kelas kompleksitas mengukur sumber daya berdasarkan panjang masukan, bukan waktu pada satu perangkat.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Bedakan BPP, BQP, dan NP menurut model komputasi, galat, dan waktu polinomial terhadap panjang masukan n. BQP memuat masalah keputusan yang diselesaikan komputer kuantum seragam dengan galat terbatas; BPP memakai komputasi probabilistik klasik, dan relasi inklusi yang diketahui tidak menyamakan kelas-kelas ini. [S-3], [S-7]</p><h4>Poin bahasan</h4><p>BPP dan BQP menuntut peluang jawaban benar yang menjauhi 1/2 dalam waktu O(poly(n)). NP memuat masalah dengan sertifikat yang dapat diverifikasi klasik dalam waktu polinomial; ini tidak berarti semua masalah NP sulit atau BQP = NP. Periodisitas dapat memberi pola yang tak tersedia dalam pencarian tanpa struktur. [S-3], [S-7]</p><h4>Definisi &amp; notasi</h4><p>n ialah panjang masukan bit. BPP adalah kelas masalah keputusan dengan algoritma probabilistik klasik waktu polinomial dan galat terbatas; BQP padanannya pada model kuantum; NP memuat masalah dengan sertifikat klasik berverifikasi polinomial. O(poly(n)) ialah batas asimtotik oleh suatu polinom. [S-3], [S-7]</p><h4>Rumus &amp; prosedur</h4><p>Modelkan algoritma sebagai pemetaan masukan x sepanjang n bit ke bit keluaran b, dengan Pr[b benar] ≥ 2/3 untuk tiap masukan. Pengulangan independen dan suara mayoritas menurunkan galat dengan biaya polinomial; bandingkan pertumbuhan sumber daya saat n membesar. [S-3], [S-7]</p><h4>Contoh &amp; latihan</h4><p>Untuk n = 100, O(n³) memberi skala 1.000.000 operasi menurut model biaya; O(2ⁿ) tumbuh jauh lebih cepat. Latihan: klasifikasikan pengujian sertifikat faktor prima sebagai verifikasi polinomial klasik dan jelaskan mengapa ini tidak membuktikan faktorisasi berada di BPP. [S-1], [S-3]</p><h4>Batas Cakupan</h4><p>Bagian ini tidak membuktikan pemisahan BPP, BQP, dan NP; relasi tepatnya belum ditetapkan. “Masalah berstruktur” ialah panduan algoritmik, bukan kelas formal berd definisi tunggal. [S-3], [S-7]</p><h4>Keterkaitan</h4><p>Shor menyelesaikan faktorisasi dan logaritma diskret dalam waktu polinomial kuantum; Grover dianalisis dengan biaya kueri. Bab 2 membahas QFT untuk struktur periodik. [S-1], [S-2]</p><h4>Kesalahan umum</h4><p>Jangan simpulkan NP ⊆ BQP atau BQP ⊆ NP dari algoritma kuantum bagi beberapa masalah. Waktu polinomial belum tentu praktis: perhitungkan konstanta, memori, galat, dan biaya perangkat. [S-3], [S-7]</p></details><details><summary><h3>B. Peran Interferensi Konstruktif dan Destruktif dalam Algoritma</h3></summary><p><strong>Catatan:</strong> Kuadrat modulus amplitudo menentukan hasil ukur; interferensi mengatur amplitudo yang menguat.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Hubungkan superposisi, amplitudo probabilitas, fase relatif, dan peluang ukur. Bedakan fase global dari fase relatif yang memengaruhi interferensi. [S-7]</p><h4>Poin bahasan</h4><p>Keadaan n-qubit |ψ⟩ = ∑ₓ αₓ|x⟩ memiliki basis komputasi |x⟩ dan amplitudo kompleks αₓ. Lintasan menuju hasil sama menguat bila sefase, meniadakan bila berbeda π, sedangkan peluang ukur ialah |αₓ|². [S-7]</p><h4>Definisi &amp; notasi</h4><p>ψ ialah vektor keadaan, αₓ ∈ ℂ amplitudo basis x, dan e^(iφ) faktor fase dengan φ ∈ ℝ. Normalisasi: ∑ₓ|αₓ|² = 1; fase global e^(iγ) tak mengubah peluang ukur, tetapi fase relatif dapat mengubahnya. [S-7]</p><h4>Rumus &amp; prosedur</h4><p>Untuk kontribusi a dan b menuju y, amplitudo total a + b dan peluang |a + b|² = |a|² + |b|² + 2 Re(a*b). Jika a = b sefase, peluang 4|a|²; jika b = −a, peluang nol. [S-7]</p><h4>Contoh &amp; latihan</h4><p>(|0⟩ + e^(iφ)|1⟩)/√2 ternormalisasi untuk semua φ. Setelah Hadamard, peluang mengukur 0 ialah (1 + cos φ)/2: φ = 0 memberi 1 dan φ = π memberi 0; latihan: hitung peluang φ = π/2 dan jelaskan bahwa normalisasi tidak berubah. [S-7]</p><h4>Batas Cakupan</h4><p>Contoh satu qubit menerangkan amplitudo, tetapi tidak membuktikan percepatan. Algoritma harus merancang gerbang yang mengarahkan interferensi ke keluaran berguna sambil mempertahankan unitaritas. [S-7]</p><h4>Keterkaitan</h4><p>Grover membalik fase sasaran lalu merefleksikan superposisi awal untuk menaikkan amplitudonya. Algoritma periodik memakai fase dan interferensi untuk memusatkan hasil ukur pada struktur tersembunyi. [S-1], [S-2], [S-7]</p><h4>Kesalahan umum</h4><p>Jangan jumlahkan peluang sebelum menggabungkan amplitudo pada lintasan koheren. Fase global bukan informasi terukur tanpa lintasan pembanding. [S-7]</p></details><details><summary><h3>C. Model Komputasi Kueri dan Kotak Hitam Uniter</h3></summary><p><strong>Catatan:</strong> Kompleksitas kueri menghitung pemanggilan oracle, bukan seluruh biaya implementasi.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Rumuskan oracle klasik sebagai operasi kuantum reversibel, bedakan oracle bit-flip dan fase, serta jelaskan peran ancilla dalam unitaritas. [S-3], [S-7]</p><h4>Poin bahasan</h4><p>Untuk fungsi Boolean f, oracle bit-flip memetakan |x⟩|y⟩ ke |x⟩|y ⊕ f(x)⟩. XOR mempertahankan x dan membuat operasi dapat dibalik; ancilla |−⟩ mengubah masukan dengan f(x) = 1 menjadi bertanda fase. [S-3], [S-7]</p><h4>Definisi &amp; notasi</h4><p>Oracle fase O_f|x⟩ = (−1)^{f(x)}|x⟩; oracle bit-flip U_f|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩. x masukan, y target, dan ancilla register tambahan untuk transformasi reversibel. [S-3], [S-7]</p><h4>Rumus &amp; prosedur</h4><p>Siapkan target |−⟩ = (|0⟩ − |1⟩)/√2. Maka U_f|x⟩|−⟩ = (−1)^{f(x)}|x⟩|−⟩: fase berubah tanpa mengubah ancilla. Kompleksitas kueri menghitung pemanggilan U_f atau O_f; gerbang lain dihitung terpisah. [S-3], [S-7]</p><h4>Contoh &amp; latihan</h4><p>Jika f(x) = 1 hanya pada satu dari N masukan, satu kueri pada superposisi N basis memberi tanda negatif pada satu komponen. Latihan: untuk x = 3, y = 0, f(3) = 1, tulis aksi U_f dan verifikasi pemanggilan kedua memulihkan y. [S-2], [S-7]</p><h4>Batas Cakupan</h4><p>Batas kueri bukan batas waktu gerbang nyata: pembuatan, penyimpanan, dan koreksi oracle dapat mendominasi. Model kotak hitam tidak menjelaskan cara memperoleh deskripsi f dari implementasi fisik. [S-3], [S-7]</p><h4>Keterkaitan</h4><p>Grover memakai oracle penanda sasaran dalam amplifikasi amplitudo; batas bawah pencarian menghitung kueri tanpa struktur tambahan. Model ini memungkinkan perbandingan kueri klasik dan kuantum. [S-2], [S-3], [S-5]</p><h4>Kesalahan umum</h4><p>Jangan samakan oracle fase dan bit-flip tanpa transformasi ancilla. Satu kueri bukan seluruh biaya algoritma jika biaya sirkuit lain belum dihitung. [S-3], [S-7]</p></details><details><summary><h3>D. Reduksi Klasik Pra-Pemrosesan dan Pasca-Pemrosesan</h3></summary><p><strong>Catatan:</strong> Petunjuk kuantum dapat memerlukan reduksi klasik sebelum menjadi jawaban.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Jelaskan pembagian kerja hibrida pada faktorisasi: klasik menyiapkan parameter, subrutin kuantum mengungkap periode, lalu klasik memeriksa kandidat. [S-1], [S-7]</p><h4>Poin bahasan</h4><p>Pada Shor, pilih basis a relatif prima terhadap N, lalu cari orde r modulo N. Pengukuran periode diproses dengan pecahan berlanjut untuk mengusulkan r; setelah verifikasi, GCD Euclid mencari faktor melalui gcd(a^(r/2) − 1, N) atau gcd(a^(r/2) + 1, N), jika syarat terpenuhi. [S-1]</p><h4>Definisi &amp; notasi</h4><p>gcd(a,N) ialah pembagi positif terbesar bersama a dan N; p/q pendekatan rasional bagi hasil ukur terskala. Waktu klasik polinomial berarti biaya O(poly(n)) terhadap panjang masukan n, bergantung pada representasi bilangan dan algoritma aritmetika. [S-1], [S-7]</p><h4>Rumus &amp; prosedur</h4><p>Untuk N ganjil dan gcd(a,N) = 1, cari orde terkecil r dengan aʳ ≡ 1 (mod N). Jika r genap dan a^(r/2) ≠ −1 (mod N), hitung gcd(a^(r/2) − 1,N) dan gcd(a^(r/2) + 1,N) untuk memperoleh faktor nontrivial; jika syarat gagal, pilih a lain atau ulangi. [S-1]</p><h4>Contoh &amp; latihan</h4><p>Untuk N = 15 dan a = 2, 2⁴ ≡ 1 (mod 15), jadi r = 4. Karena 2^(r/2) = 4, gcd(4 − 1,15) = 3 dan gcd(4 + 1,15) = 5; latihan: cek gcd(2,15) dan verifikasi kedua faktor. [S-1]</p><h4>Batas Cakupan</h4><p>Contoh ini menunjukkan aritmetika, bukan kecepatan perangkat atau keberhasilan setiap a. Pecahan berlanjut dibahas sebagai pascapemrosesan; QFT dan distribusi pengukuran dibahas di Bab 2. [S-1]</p><h4>Keterkaitan</h4><p>Pengukuran tidak langsung menghasilkan faktor prima. Penilaian sistem harus mencakup biaya klasik dan sirkuit kuantum. [S-1], [S-7]</p><h4>Kesalahan umum</h4><p>Jangan gunakan GCD tanpa memeriksa r genap dan a^(r/2) ≠ −1 (mod N). Kandidat p/q dari pengukuran bukan orde r sebelum validasi modular. [S-1]</p></details><details><summary><h3>E. Ambang Keunggulan Kuantum Asimtotik versus Konstanta Praktis</h3></summary><p><strong>Catatan:</strong> Keunggulan asimtotik tidak menjamin waktu lebih singkat pada ukuran masukan yang tersedia.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Bedakan laju pertumbuhan kompleksitas dari waktu eksekusi dengan memperhitungkan overhead fisik, koreksi galat, dan ukuran sirkuit. [S-6], [S-7]</p><h4>Poin bahasan</h4><p>T_total dipengaruhi jumlah dan jenis gerbang, siklus gerbang, kedalaman, komunikasi, dan koreksi galat. N_qubit fisik dapat jauh melampaui qubit logis karena redundansi; kompleksitas polinomial tetap harus diterjemahkan menjadi kebutuhan perangkat dan jadwal operasi. [S-6], [S-7]</p><h4>Definisi &amp; notasi</h4><p>T_total ialah perkiraan durasi keseluruhan; N_qubit jumlah qubit fisik atau logis; kedalaman ialah jumlah lapisan gerbang berurutan. Laju koreksi galat mencakup frekuensi koreksi dan kemampuan skema menjaga informasi logis, bukan faktor universal. [S-6], [S-7]</p><h4>Rumus &amp; prosedur</h4><p>Perkiraan sederhana: T_total ≈ D × τ + T_koreksi + T_komunikasi, dengan D kedalaman dan τ waktu siklus gerbang rata-rata. Ini model pembukuan; perhitungkan paralelisme, variasi gerbang, kegagalan, dan pengukuran sebelum dipakai sebagai estimasi rekayasa. [S-6], [S-7]</p><h4>Contoh &amp; latihan</h4><p>Jika D = 10⁹ lapisan dan τ = 1 mikrodetik, Dτ = 10³ detik sebelum biaya koreksi, komunikasi, dan pengukuran. Latihan: jelaskan mengapa ini belum memprediksi T_total perangkat tertentu dan sebutkan dua parameter tambahan. [S-6], [S-7]</p><h4>Batas Cakupan</h4><p>Estimasi Gidney dan Ekerå untuk pemfaktoran RSA 2048 bit bergantung pada asumsi perangkat dan protokol koreksi tertentu. Angka 20 juta qubit bising dan delapan jam berlaku pada skenario itu, bukan jaminan umum. [S-6]</p><h4>Keterkaitan</h4><p>Biaya asimtotik dan konstanta praktis menjawab pertanyaan berbeda, melengkapi klaim waktu polinomial Shor. Dampak kriptografis bergantung pada perangkat toleran galat dan parameter implementasi, bukan hanya O(·). [S-1], [S-6]</p><h4>Kesalahan umum</h4><p>Jangan samakan qubit fisik dan logis, abaikan koreksi galat, atau baca O(n³) sebagai ramalan waktu pasti. Perbandingan durasi tanpa model biaya dan asumsi perangkat tidak sahih. [S-6], [S-7]</p></details><details><summary><h3>F. Perbandingan Awal Algoritma Shor dan Grover sebagai Paradigma</h3></summary><p><strong>Catatan:</strong> Shor mengeksploitasi struktur aljabar; Grover mempercepat pencarian yang hanya menyediakan penanda sasaran.</p><p><strong>Brief:</strong></p><h4>Tujuan</h4><p>Bandingkan struktur tersembunyi abelian pada Shor dengan amplifikasi amplitudo Grover. Bedakan percepatan eksponensial terhadap algoritma klasik terbaik yang diketahui dari percepatan kuadratik pencarian. [S-1], [S-2], [S-5]</p><h4>Poin bahasan</h4><p>Shor memakai periodisitas terkait subgrup tersembunyi abelian untuk faktorisasi dan logaritma diskret; biaya gerbang polinomial terhadap panjang bit n, dengan O(n³) sebagai skala ilustratif bagi aritmetika tertentu. Grover memakai penanda dan refleksi untuk menaikkan peluang sasaran, dengan √N kueri untuk satu dari N kandidat. [S-1], [S-2], [S-5]</p><h4>Definisi &amp; notasi</h4><p>N ialah jumlah kandidat dan n panjang representasi. Untuk N = 2ⁿ, √N = 2^(n/2); O(n³) bukan batas universal bagi Shor, sedangkan batas bawah optimal Grover berlaku bagi kompleksitas kueri pencarian tak terstruktur dengan oracle sesuai. [S-1], [S-3], [S-4]</p><h4>Rumus &amp; prosedur</h4><p>Untuk M sasaran dari N kandidat, sin²θ = M/N; setelah k iterasi, peluang ukur sasaran sin²((2k + 1)θ). Jika M = 1 dan N besar, k sekitar (π/4)√N memberi peluang tinggi; batas bawah Ω(√N) menunjukkan skala ini optimal asimtotik. [S-2], [S-4], [S-5]</p><h4>Contoh &amp; latihan</h4><p>Untuk N = 1.000.000 dan satu sasaran, √N = 1.000 kueri, dibanding orde N = 1.000.000 pemeriksaan klasik tanpa informasi tambahan. Latihan: untuk N = 2²⁰, hitung √N dan jelaskan mengapa ini bukan percepatan eksponensial terhadap panjang bit n = 20. [S-2], [S-4]</p><h4>Batas Cakupan</h4><p>Label percepatan eksponensial Shor membandingkan algoritma kuantum polinomial dengan algoritma klasik yang diketahui superpolinomial untuk masalah terkait; bukan klaim bagi semua masalah berstruktur. Grover tidak membuat pencarian berukuran N = 2ⁿ menjadi polinomial dalam n. [S-1], [S-3]</p><h4>Keterkaitan</h4><p>Shor mengekstrak periode melalui interferensi dan alat Fourier kuantum Bab 2; Grover menjadi konteks amplifikasi amplitudo. Percepatan berasal dari relasi matematis pada Shor dan peningkatan peluang sasaran pada Grover. [S-1], [S-2], [S-5]</p><h4>Kesalahan umum</h4><p>√N ialah percepatan kuadratik terhadap jumlah kandidat, bukan eksponensial terhadap N. O(n³) bukan biaya tepat bagi setiap Shor atau bukti keunggulan praktis tanpa analisis perangkat. [S-1], [S-2], [S-4]</p></details></details>

<details>
<summary><h2>Bab 2: Transformasi Fourier Kuantum (QFT) dan Sifat Uniter</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan QFT pada register N = 2ⁿ, bentuk keluaran, dan rangkaiannya, lalu membandingkan implementasi eksak, hampiran, dan semiklasik. Fokusnya sifat matematis dan biaya sirkuit untuk mengubah fase menjadi distribusi pengukuran. Pemakaian hasil ukur untuk menemukan periode dibahas pada Bab 3.</p>
<details>
<summary><h3>A. Definisi Matriks Transformasi Fourier Diskret pada Ruang Hilbert</h3></summary>
<p><strong>Catatan:</strong> QFT memetakan basis komputasi menjadi superposisi dengan fase akar satuan ke-N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan konvensi transformasi pada ruang Hilbert berdimensi N = 2ⁿ agar amplitudo dan tanda fase tidak ambigu saat QFT dipakai untuk penggalian periodisitas [S-7].</p>
<h4>Poin bahasan</h4><p>Basis komputasi register n qubit ialah {|x⟩ : x = 0, …, N−1}; basis Fourier merupakan kombinasi fase seluruh vektor basis. Konvensi ini memakai tanda positif pada eksponen [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan ω_N = e^(2πi/N), akar satuan ke-N. Matriks Fourier F_N memiliki elemen (F_N)_{y,x} = ω_N^(xy)/√N dan aksi F_N|x⟩ = (1/√N)∑_{y=0}^{N−1}ω_N^(xy)|y⟩. Basis Fourier dapat ditulis |y⟩ = F_N|y⟩; tanda negatif pada konvensi lain biasanya menandai transformasi invers [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Ortogonalitas kolom memberi ⟨x|F_N†F_N|z⟩ = (1/N)∑_{y=0}^{N−1}ω_N^{y(z−x)} = 1 bila x = z dan 0 bila x ≠ z. Jadi F_N†F_N = I_N, norma terjaga, dan F_N⁻¹ = F_N†; hasil ini memakai penjumlahan lengkap atas N akar satuan [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 2, N = 4 dan ω₄ = i: F₄|1⟩ = (|0⟩ + i|1⟩ − |2⟩ − i|3⟩)/2. Jumlah kuadrat magnitudo amplitudonya 4 × 1/4 = 1. Latihan: buktikan jumlah akar satuan untuk x ≠ z dengan deret geometri [S-7].</p>
<h4>Batas Cakupan</h4><p>Definisi berlaku pada N = 2ⁿ untuk register n qubit. Pengukuran keluaran tidak langsung mengungkap periode; diperlukan analisis distribusi dan pascapemrosesan [S-1], [S-7].</p>
<h4>Keterkaitan</h4><p>Dalam algoritma Shor, QFT mengubah pola fase periodik menjadi peluang pengukuran terkonsentrasi. Bab 3 mengaitkannya dengan estimasi fase kuantum [S-1], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan hilangkan faktor 1/√N atau campur tanda eksponen tanpa membalik arah transformasi: hal itu mengubah normalisasi atau menukar F_N dengan F_N†, meski keduanya uniter bila konsisten [S-7].</p>
</details>
<details>
<summary><h3>B. Representasi Produk Tensor Keadaan Keluaran QFT</h3></summary>
<p><strong>Catatan:</strong> Ekspansi pecahan biner memecah amplitudo keluaran menjadi faktor qubit berfase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan bentuk produk tensor F_N|j⟩ agar fase keluaran terbaca per qubit, bukan hanya sebagai jumlah atas N basis [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk masukan berbit j₁j₂…jₙ, fase ω_N^(jy) dipecah menurut bit keluaran y. Tiap bit menghasilkan faktor satu-qubit seimbang dengan fase pecahan biner [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>0.j₁j₂…jₙ berarti j₁/2 + j₂/2² + … + jₙ/2ⁿ. Untuk r = 1,…,n, tetapkan α_r = 0.j_{n−r+1}…jₙ; urutan faktor r = 1 sampai n membalik urutan keluaran. H_r menyatakan gerbang Hadamard satu qubit [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan urutan faktor keluaran terbalik, F_N|j₁…jₙ⟩ = ⊗_{r=1}^{n} (|0⟩ + e^(2πiα_r)|1⟩)/√2. Faktor dibuat dari H|j_{n−r+1}⟩ lalu rotasi fase yang sesuai; n faktor merangkum N amplitudo [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3 dan j = 5 = (101)₂, pecahan 0.101, 0.01, dan 0.1 memberi fase 2π(5/8), 2π(1/4), dan 2π(1/2), berurutan terbalik. Latihan: tuliskan ketiga faktor ternormalisasi dan periksa bahwa hasil kali tensor menghasilkan delapan amplitudo bermagnitudo 1/√8 [S-7].</p>
<h4>Batas Cakupan</h4><p>Faktorisasi berlaku untuk masukan basis |j⟩. Untuk superposisi, linearitas tetap berlaku, tetapi keluaran umumnya bukan satu produk tensor karena kontribusi beberapa j bertumpuk [S-7].</p>
<h4>Keterkaitan</h4><p>Bentuk per qubit menjelaskan susunan QFT dari Hadamard dan rotasi fase terkendali, serta pembalikan bit yang perlu diperhitungkan saat mencocokkan rangkaian dengan definisi matriks [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan baca 0.j₁j₂…jₙ sebagai desimal biasa atau abaikan pembalikan faktor; fase dapat meleset satu pangkat dua atau jatuh pada qubit yang salah [S-7].</p>
</details>
<details>
<summary><h3>C. Dekomposisi Sirkuit QFT dengan Gerbang Hadamard dan Rotasi Fase</h3></summary>
<p><strong>Catatan:</strong> QFT eksak merakit fase biner lewat rotasi terkendali, lalu membetulkan urutan bit dengan SWAP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan realisasi F_N sebagai sirkuit n qubit dengan Hadamard, rotasi fase terkendali, dan pertukaran register [S-7].</p>
<h4>Poin bahasan</h4><p>R_k memberi fase 2π/2ᵏ pada |1⟩; versi terkendali menerapkannya hanya saat kontrol bernilai 1. Tahapan ini membentuk pecahan biner pada keluaran, dengan jumlah gerbang dua-qubit berorde kuadrat [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>R_k = diag(1, e^(2πi/2ᵏ)), untuk k ≥ 2; R₁ = diag(1, −1) dapat diperlakukan sebagai fase Z. CR_k ialah R_k terkendali qubit lain. SWAP menukar keadaan dua qubit tanpa mengubah amplitudo [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari qubit paling signifikan: terapkan H, lalu CR₂, CR₃, … pada qubit tersisa untuk menyisipkan fase bit. Ulangi pada sasaran berikutnya dengan satu rotasi terkendali lebih sedikit tiap tahap. Akhiri dengan ⌊n/2⌋ SWAP untuk membalik keluaran. Jumlah rotasi terkendali n(n−1)/2; hitungan gerbang dan kedalaman serial dasar berorde O(n²) [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3, rangkaian memakai 3 Hadamard, 3 rotasi terkendali (CR₂ dan dua CR₃), serta satu SWAP. Latihan: telusuri |101⟩ dan cocokkan fase keluaran dengan pecahan biner pada subbab B [S-7].</p>
<h4>Batas Cakupan</h4><p>Hitungan O(n²) mengacu pada dekomposisi langsung dengan semua rotasi terkendali dan penjadwalan serial sederhana. Konektivitas terbatas dapat menambah gerbang untuk menghubungkan qubit berjauhan [S-7].</p>
<h4>Keterkaitan</h4><p>Dekomposisi menghubungkan F_N uniter dengan implementasi sirkuit. Pemangkasan rotasi terkecil pada subbab berikutnya mengurangi biaya dengan mengorbankan ketepatan eksak [S-7].</p>
<h4>Kesalahan umum</h4><p>CR_k bukan rotasi lokal tanpa syarat: fase e^(2πi/2ᵏ) hanya muncul saat kontrol aktif. Tanpa SWAP, konvensi urutan bit berubah meski pola fase tampak benar [S-7].</p>
</details>
<details>
<summary><h3>D. QFT Hampiran (AQFT) dan Pemotongan Rotasi Sudut Kecil</h3></summary>
<p><strong>Catatan:</strong> AQFT membuang rotasi berpenyebut besar dengan mengendalikan galat operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan kompromi ketepatan dan ukuran rangkaian dengan membuang rotasi kecil serta menyatakan parameter galat [S-1], [S-7].</p>
<h4>Poin bahasan</h4><p>Sudut R_k ialah 2π/2ᵏ dan mengecil saat k membesar. Pemotongan pada m mempertahankan indeks hingga m dan membuang rotasi lebih kecil; jumlah gerbang dapat turun dari kuadratik menuju O(nm) [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>F_N^approx ialah sirkuit terpotong dan ε_AQFT = ‖F_N − F_N^approx‖_op galat norma operator. m adalah indeks maksimum rotasi yang dipertahankan, bukan jumlah qubit; pilih berdasarkan toleransi galat [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Hapus semua CR_k dengan k &gt; m. Batas konservatif penjumlahan galat rotasi ialah ε_AQFT ≤ Cn·2^(−m), dengan C bergantung pada konvensi dan hitungan gerbang. Untuk ε tetap, m = O(log n) memberi kompleksitas O(n log n); untuk batas ε eksplisit, pilih m sebanding dengan log(n/ε) [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 8, mempertahankan rotasi hingga m = 3 menghapus rotasi k ≥ 4. Dengan C = 2, estimasi konservatif memberi ε_AQFT ≤ 16/8 = 2. Latihan: naikkan m menjadi 5, hitung batas atas yang sama, lalu jelaskan mengapa batas normatif dapat melebihi galat aktual [S-7].</p>
<h4>Batas Cakupan</h4><p>Batas ini kendali worst-case norma operator, bukan penyimpangan pasti setiap keluaran terukur. m = O(log n) mengandaikan galat tetap; toleransi makin ketat menambah ketergantungan logaritmik pada 1/ε [S-7].</p>
<h4>Keterkaitan</h4><p>Dalam Shor, QFT menjadi bagian prosedur periodisitas; versi hampiran menghemat gerbang saat rotasi kecil tak perlu dipertahankan eksak [S-1], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan membuang semua gerbang berfase kecil tanpa menghitung akumulasi galat: hingga O(nm) pasangan kendali dapat berkontribusi. Pilih m dari batas galat total, bukan besar satu sudut saja [S-7].</p>
</details>
<details>
<summary><h3>E. QFT Semiklasik dan Daur Ulang Qubit Pengukuran</h3></summary>
<p><strong>Catatan:</strong> Pengukuran berurutan dan umpan balik klasik dapat menggantikan sebagian register kontrol koheren.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkenalkan transformasi Fourier semiklasik: ukur qubit kontrol berurutan, lalu gunakan hasil klasik untuk mengatur fase qubit berikutnya [S-6], [S-7].</p>
<h4>Poin bahasan</h4><p>Rancangan ini mengukur qubit setelah langkah Fourier dan mengondisikan rotasi fase berikutnya pada bit hasil ukur, alih-alih mempertahankan semua kontrol kuantum. Qubit terukur dapat digunakan kembali [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan b_t ∈ {0,1} hasil ukur tahap t. Besar sudut fase terkondisi dipilih secara klasik dari b_t; pengukuran berurutan memastikan hasil terdahulu tersedia sebelum koreksi berikutnya [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Pada inverse-QFT semiklasik yang lazim dalam estimasi fase, ukur kontrol paling signifikan dan catat b_t; terapkan pada kontrol berikutnya rotasi koreksi bertanda sesuai b_t dan posisi bit. Ulangi hingga semua bit terukur. Pengukuran dan koreksi bersyarat menggantikan keterikatan koheren yang tak perlu dipertahankan setelah bit tersedia [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Jika bit terdahulu b = 1 memerlukan koreksi −π/2 pada tahap berikutnya, terapkan fase e^(−iπ/2) pada cabang yang ditentukan rangkaian; bila b = 0, koreksi bersyarat tidak diterapkan. Latihan: buat tabel dua tahap untuk b₁,b₂ ∈ {0,1} dan tunjukkan kapan umpan balik mengaktifkan koreksi [S-7].</p>
<h4>Batas Cakupan</h4><p>Penggantian berlaku bila keluaran yang dicari ialah bit hasil ukur dan koreksi adaptif mempertahankan distribusi relevan; bukan kesetaraan untuk mempertahankan keadaan koheren penuh. Penghematan terutama pada register kontrol, bukan seluruh biaya rotasi [S-7].</p>
<h4>Keterkaitan</h4><p>Faktorisasi dan daur ulang register pada arsitektur faktorisasi skala besar menunjukkan relevansi pengelolaan qubit. Bab 3 menempatkan pengukuran fase dalam pencarian periode [S-6], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan tukar urutan pengukuran atau gunakan bit sebelum tersedia: umpan balik klasik adaptif, dan urutan fase menentukan terjaganya interferensi pada distribusi akhir [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Estimasi Fase Kuantum (QPE) sebagai Mesin Pencari Periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan QPE dari transformasi Fourier kuantum invers, distribusi pengukuran dan batas presisinya, lalu menghubungkan fase eigen operator perkalian modular dengan orde. Analisis terbatas pada rangkaian ideal dan hubungan matematis; aritmetika modular untuk memperoleh faktor dibahas di Bab 4.</p>
<details>
<summary><h3>A. Persamaan Nilai Eigen Uniter dan Pengodean Fase Biner</h3></summary>
<p><strong>Catatan:</strong> Fase adalah bilangan riil modulo satu; register terbatas hanya memberi resolusi biner hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hubungan nilai eigen uniter dengan fase yang diestimasi QPE serta membedakan fase kontinu dari representasi biner berhingga [S-7].</p>
<h4>Poin bahasan</h4><p>Operator uniter U mempertahankan norma dan memiliki nilai eigen bermodulus satu. Untuk vektor eigen ternormalisasi |u⟩, U|u⟩ = e^(2πiφ)|u⟩, dengan 0 ≤ φ &lt; 1. Register t-qubit mewakili 2ᵗ keadaan basis; fase tepat terwakili bila φ = b/2ᵗ, dengan bilangan bulat 0 ≤ b &lt; 2ᵗ [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Register fase t-qubit berdimensi 2ᵗ, dengan basis |0⟩ hingga |2ᵗ−1⟩. Pengodean φ = 0.φ₁φ₂…φₜ berarti φ = ∑ⱼ₌₁ᵗ φⱼ2⁻ʲ bila ekspansi berakhir pada digit ke-t; fase lain memerlukan pembulatan atau estimasi probabilistik [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Dari U|u⟩ = e^(2πiφ)|u⟩ diperoleh Uʲ|u⟩ = e^(2πijφ)|u⟩ untuk setiap bilangan bulat j ≥ 0. Pangkat operator menjadi pengali fase bagi interaksi register kontrol dengan register eigen [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t = 3 dan φ = 5/8 = 0.101₂, nilai tepat tersimpan sebagai |101⟩. Latihan: tentukan fase |011⟩ dan nilai eigennya e^(2πiφ) [S-7].</p>
<h4>Batas Cakupan</h4><p>Diandaikan U uniter dan |u⟩ tersedia sebagai vektor eigen; persiapan eigenstate efisien dan galat perangkat tidak dibahas [S-7].</p>
<h4>Keterkaitan</h4><p>Pengodean ini menjadi sasaran register kontrol di Subbab B dan masukan pencarian orde modular di Subbab E [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan hilangkan faktor 2π: fase dinyatakan dalam siklus, sehingga nilai eigennya e^(2πiφ), bukan e^(iφ) [S-7].</p>
</details>
<details>
<summary><h3>B. Konstruksi Superposisi dan Perpangkatan Terkontrol U^(2^k)</h3></summary>
<p><strong>Catatan:</strong> Kickback fase memindahkan informasi fase ke register kontrol tanpa mengubah vektor eigen sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun superposisi register fase dan menerapkan pangkat terkontrol U untuk memperoleh keadaan sebelum QFT invers [S-7].</p>
<h4>Poin bahasan</h4><p>Mulai dari |0⟩⊗ᵗ|u⟩, terapkan Hadamard pada tiap qubit kontrol untuk superposisi seragam, lalu gerbang C-U^(2ᵏ) pada kontrol ke-k. Interferensi fase antarbasis kontrol mengodekan digit biner fase [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>C-U^(2ᵏ) menerapkan U^(2ᵏ) pada sasaran hanya saat kontrol bernilai satu. Untuk k = 0,…,t−1, tiap kontrol menyumbang pangkat dua berbeda [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Sesudah Hadamard, keadaan 2⁻ᵗ/²∑ₓ₌₀²ᵗ⁻¹|x⟩|u⟩. Semua kontrol menghasilkan 2⁻ᵗ/²∑ₓ₌₀²ᵗ⁻¹e^(2πixφ)|x⟩|u⟩, karena gabungannya menerapkan Uˣ dan Uˣ|u⟩ = e^(2πixφ)|u⟩ [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t = 3, kontrol-k menerapkan U, U², dan U⁴. Jika φ = 1/8, fase relatif |x⟩ ialah e^(2πix/8). Latihan: hitung fase |5⟩ dan kontribusi tiap kontrol [S-7].</p>
<h4>Batas Cakupan</h4><p>Gerbang terkontrol dan pangkat U dianggap tersedia secara ideal; biaya implementasi U^(2ᵏ) bergantung pada struktur U dan tidak selalu setara satu gerbang elementer [S-7].</p>
<h4>Keterkaitan</h4><p>Keadaan berfase pada kontrol menjadi masukan QFT invers Subbab C; sasaran tetap eigen U [S-7].</p>
<h4>Kesalahan umum</h4><p>Kickback fase tidak mengubah |u⟩ menjadi eigenvektor baru. Faktor e^(2πixφ) muncul pada amplitudo kontrol karena sasaran adalah eigenvektor U [S-7].</p>
</details>
<details>
<summary><h3>C. Aplikasi QFT Invers dan Distribusi Probabilitas Pengukuran</h3></summary>
<p><strong>Catatan:</strong> Jika fase tidak tepat pada kisi 2⁻ᵗ, amplitudo hasil ukur tersebar di sekitar bilangan bulat terdekat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan perubahan fase relatif oleh QFT invers menjadi distribusi P(m), termasuk puncak Dirichlet saat φ tidak terwakili tepat [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk φ = b/2ᵗ, seluruh probabilitas terpusat pada m = b. Di antara titik kisi, jumlah geometri kompleks menghasilkan interferensi dengan puncak sekitar 2ᵗφ dan ekor [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan δ = φ − b/2ᵗ, dengan b bilangan bulat terdekat ke 2ᵗφ. Probabilitas mengukur m ialah P(m) = 2⁻²ᵗ|∑ₓ₌₀²ᵗ⁻¹e^(2πix(φ−m/2ᵗ))|²; untuk selisih bukan kelipatan kisi, P(m) = sin²(π2ᵗ(φ−m/2ᵗ))/(2²ᵗ sin²(π(φ−m/2ᵗ))) [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan QFT invers pada 2⁻ᵗ/²∑ₓe^(2πixφ)|x⟩, ukur m, lalu gunakan m/2ᵗ sebagai tebakan fase. Untuk fase tepat, interferensi konstruktif terjadi pada m = b dan keluaran lain saling meniadakan [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk t = 3 dan φ = 1/3, 2ᵗφ = 8/3; bilangan bulat terdekat b = 3 dan tebakan binernya 3/8. Latihan: hitung δ = 1/3 − 3/8 dan identifikasi keluaran terdekat berikutnya [S-7].</p>
<h4>Batas Cakupan</h4><p>Rasio sinus ditafsirkan melalui limit saat penyebut nol. Distribusi mengasumsikan register bersih, QFT invers ideal, dan pengukuran komputasional [S-7].</p>
<h4>Keterkaitan</h4><p>Lebar puncak dan probabilitas ekor menentukan kebutuhan qubit presisi pada Subbab D [S-7].</p>
<h4>Kesalahan umum</h4><p>Pembulatan 2ᵗφ bukan keluaran deterministik: untuk fase di luar kisi, itu hanya tebakan pusat distribusi [S-7].</p>
</details>
<details>
<summary><h3>D. Batas Ketelitian dan Probabilitas Kegagalan Ekor</h3></summary>
<p><strong>Catatan:</strong> Qubit presisi tambahan memperhalus kisi fase dan menekan peluang hasil ukur jauh dari sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan banyaknya qubit kontrol dengan ketelitian fase dan peluang keberhasilan sekurang-kurangnya 1−ε [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk n digit fase, sediakan t qubit dengan digit tambahan guna memperkecil ekor distribusi. Resolusi kisi 2⁻ᵗ; sasaran ketelitian n digit biner ialah galat paling banyak sekitar 2⁻ⁿ [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>n ialah jumlah digit presisi, ε peluang kegagalan maksimum, dan t jumlah qubit kontrol. Batas desain: t = n + ceil(log₂(2 + 1/(2ε))) [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih 0 &lt; ε &lt; 1, hitung digit tambahan ceil(log₂(2 + 1/(2ε))), lalu tambahkan ke n. Pada QPE ideal, batas ini memberi peluang keberhasilan ≥ 1−ε untuk estimasi n digit [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 8 dan ε = 0,01, 2 + 1/(2ε) = 52, ceil(log₂52) = 6, sehingga t = 14. Latihan: ulangi untuk ε = 0,05 dan bandingkan digit tambahan [S-7].</p>
<h4>Batas Cakupan</h4><p>Jumlah qubit ini batas presisi probabilistik pada model ideal, bukan biaya gerbang, qubit kerja, kesalahan koherensi, atau koreksi galat [S-7].</p>
<h4>Keterkaitan</h4><p>Ketelitian menentukan informasi pecahan hasil ukur untuk fase s/r operator modular di Subbab E [S-1], [S-7].</p>
<h4>Kesalahan umum</h4><p>t bukan jumlah digit fase yang dijamin tepat. Digit tambahan mengendalikan peluang ekor; bila φ bukan titik kisi, estimasi tetap probabilistik [S-7].</p>
</details>
<details>
<summary><h3>E. Hubungan QPE terhadap Masalah Pencarian Orde Modular</h3></summary>
<p><strong>Catatan:</strong> Dalam pencarian orde, fase eigen memiliki penyebut yang memuat periode perkalian modular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan QPE dengan pencarian orde r perkalian modular oleh a modulo N dalam kerangka pemfaktoran Shor [S-1], [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk a relatif prima terhadap N, U_a memetakan |y⟩ ke |a y mod N⟩ pada ruang keadaan sesuai. Jika r adalah orde a modulo N, orbit perkalian periodik; superposisi orbit terurai menjadi eigenstate dengan fase φ = s/r [S-1], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan U_a|y⟩ = |a y mod N⟩, N bilangan bulat positif, dan gcd(a,N) = 1. Orde r adalah bilangan bulat positif terkecil dengan aʳ ≡ 1 (mod N); indeks s menelusuri fase s/r dalam dekomposisi eigen [S-1], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Jika U_a|u_s⟩ = e^(2πis/r)|u_s⟩, QPE menghasilkan pendekatan m/2ᵗ ≈ s/r. Hasil ukur menjadi masukan rekonstruksi pecahan untuk memperoleh kandidat penyebut r, bila ketelitian dan nilai s memungkinkan [S-1], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk a = 2 dan N = 7, orde r = 3 karena 2³ ≡ 1 (mod 7); 2 dan 4 membentuk orbit nonnol. Fase yang mungkin mencakup 0, 1/3, dan 2/3. Latihan: tentukan perkiraan keluaran pusat m untuk t = 6 pada fase 1/3 [S-1], [S-7].</p>
<h4>Batas Cakupan</h4><p>QPE menghasilkan fase secara probabilistik. Keberhasilan menemukan orde juga bergantung pada pemilihan a, rekonstruksi pecahan, dan kondisi aritmetika; penguraian orde menjadi faktor dibahas di Bab 4 [S-1].</p>
<h4>Keterkaitan</h4><p>Subbab ini menyatukan eigenfase, perkalian modular, dan resolusi QPE; Bab 4 melanjutkan dari kandidat orde ke konsekuensi teori bilangan modular bagi faktorisasi [S-1], [S-7].</p>
<h4>Kesalahan umum</h4><p>Satu hasil ukur tidak selalu mengungkap r langsung: keluaran mengaproksimasi s/r, dan s yang tidak relatif prima terhadap r dapat memberi penyebut pecahan tereduksi lebih kecil [S-1], [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Teori Bilangan Modular untuk Algoritma Shor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan estimasi fase kuantum Bab 3 dengan pencarian orde untuk faktorisasi Shor melalui kongruensi, pemilihan basis, penyaringan klasik, dan pecahan berlanjut. Rangkaian kuantum serta analisis sumber daya dibahas pada Bab 5.</p>
<details>
<summary><h3>A. Aritmetika Kongruensi, Fungsi Totient Euler, dan Orde Elemen</h3></summary>
<p><strong>Catatan:</strong> Orde adalah periode perkalian modular, bukan besar nilai pangkat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan grup perkalian modulo N untuk menyatakan pencarian periode pada estimasi fase sebagai pencarian orde, khususnya untuk N=pq dengan p dan q prima berbeda. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>x dan y kongruen modulo N jika N membagi x−y. Kelas yang memiliki invers perkalian membentuk grup Z<sub>N</sub><sup>*</sup>; untuk N=pq, ukurannya φ(N)=(p−1)(q−1). Teorema Euler menyatakan a<sup>φ(N)</sup> ≡ 1 (mod N) jika gcd(a,N)=1. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Jika gcd(a,N)=1, orde r dari a modulo N ialah bilangan bulat positif terkecil dengan a<sup>r</sup> mod N = 1. Barisan a<sup>0</sup>, a<sup>1</sup>, a<sup>2</sup>, … modulo N berperiode r; r membagi φ(N). [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung gcd(a,N); jika hasilnya 1, cari r terkecil dengan a<sup>r</sup> ≡ 1 (mod N). Teorema Euler memberi batas r ≤ φ(N), tetapi pencarian periode Shor tidak memerlukan perhitungan φ(N). [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk a=2 dan N=15, perpangkatan modular memberi 2, 4, 8, 1, sehingga r=4. Verifikasi bahwa 4 membagi φ(15)=8 dan tidak ada pangkat positif lebih kecil yang kongruen dengan 1. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Rumus φ(N)=(p−1)(q−1) berlaku untuk N hasil kali dua prima berbeda; totient untuk bentuk faktorisasi lain tidak dibahas. [S-7]</p>
<h4>Keterkaitan</h4><p>Bab 3 menunjukkan cara estimasi fase memberi pecahan berpenyebut terkait r. Subbab ini mendefinisikan r sebagai besaran aritmetika yang dipulihkan. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Tidak setiap a memiliki orde di Z<sub>N</sub><sup>*</sup>: jika gcd(a,N) ≠ 1, a bukan unsur grup dan gcd itu mungkin langsung mengungkap faktor N. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>B. Reduksi Faktorisasi ke Pencarian Orde Melalui Akar Non-Trivial</h3></summary>
<p><strong>Catatan:</strong> Orde genap berguna hanya jika akar modular yang dihasilkan bukan akar trivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan cara orde genap memberi kandidat faktor melalui dua GCD dan syarat agar kandidat itu non-trivial. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Jika r genap, tetapkan x=a<sup>r/2</sup> mod N. Karena a<sup>r</sup> ≡ 1 (mod N), x² ≡ 1 (mod N). Jika x ≠ 1 dan x ≠ −1 modulo N, cari faktor dari gcd(x−1,N) dan gcd(x+1,N). [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Akar kuadrat non-trivial dari 1 modulo N ialah kelas x dengan x² ≡ 1 (mod N), tetapi x ≠ ±1 (mod N). Untuk N=pq dengan p dan q prima berbeda, akar ini memisahkan kongruensi di antara faktor prima. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh r, tolak percobaan jika r ganjil atau a<sup>r/2</sup> ≡ −1 (mod N). Jika lolos, hitung gcd(a<sup>r/2</sup>−1,N) dan gcd(a<sup>r/2</sup>+1,N); faktor non-trivial memenuhi 1 &lt; d &lt; N. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=15, a=7, r=4, dan 7² mod 15 = 4. Maka gcd(4−1,15)=gcd(3,15)=3 serta gcd(4+1,15)=gcd(5,15)=5; keduanya faktor non-trivial. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Reduksi menghasilkan faktor jika syarat orde dan akar non-trivial terpenuhi. Gagal pada satu percobaan bukan bukti bahwa N prima atau pencarian orde tidak dapat digunakan. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Subbab A mendefinisikan orde; subbab ini memetakan orde genap ke GCD klasik untuk mengubah informasi periode menjadi faktor integer. [S-1]</p>
<h4>Kesalahan umum</h4><p>Orde genap saja tidak cukup: jika a<sup>r/2</sup> ≡ −1 (mod N), satu GCD dapat bernilai N dan yang lain 1, sehingga tidak ada faktor non-trivial. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>C. Probabilitas Keberhasilan Pemilihan Basis Acak a</h3></summary>
<p><strong>Catatan:</strong> Batas peluang berlaku untuk pemilihan basis, bukan jaminan bagi setiap basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peluang pengulangan dengan basis acak menemukan orde yang berguna, setelah memeriksa faktor persekutuan basis dengan N. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Misalkan N memiliki m faktor prima berbeda. Untuk basis yang sesuai dalam analisis pencarian orde, peluang berhasil sekurang-kurangnya 1−1/2<sup>m−1</sup>; untuk N=pq, batasnya sekurang-kurangnya 1/2 per percobaan. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Basis a dipilih modulo N, lalu diperiksa dengan gcd(a,N). Jika gcd(a,N) faktor non-trivial, faktorisasi diperoleh tanpa estimasi fase. Jika gcd(a,N)=1, a berada di Z<sub>N</sub><sup>*</sup> dan dapat digunakan untuk mencari orde r. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih a dan hitung gcd(a,N); cari orde hanya jika gcd(a,N)=1. Berikutnya, uji orde genap dan akar non-trivial. Untuk N=pq, peluang berhasil sekurang-kurangnya 1/2 per percobaan dalam batas yang dinyatakan; percobaan independen dapat diulang setelah gagal. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=15, a=5 langsung memberi gcd(5,15)=5, sedangkan a=2 relatif prima terhadap 15 dan dapat diteruskan ke pencarian orde. Hitung gcd untuk a=3 dan jelaskan mengapa pencarian periode tidak diperlukan. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Batas 1−1/2<sup>m−1</sup> menyatakan peluang basis menghasilkan kondisi reduksi yang berhasil dalam kerangka teorema terkait, bukan peluang setiap pengukuran fase mengembalikan r dengan tepat. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Setelah subbab B, peluang ini menaksir keberhasilan reduksi klasik; kualitas estimasi fase dan pemulihan pecahan dibahas pada subbab E. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap peluang sekurang-kurangnya 1/2 berlaku untuk faktor dari sembarang basis tanpa syarat. Basis dengan gcd(a,N) ≠ 1 ditangani langsung; basis relatif prima tetap dapat gagal pada uji orde. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>D. Penyingkiran Kasus Trivial: Bilangan Genap dan Pangkat Prima</h3></summary>
<p><strong>Catatan:</strong> Penyaringan klasik mencegah pencarian kuantum dipakai pada kasus yang sudah mudah ditangani.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan awal bilangan genap dan pangkat sempurna agar pencarian orde hanya diterapkan pada masukan yang belum terselesaikan secara klasik. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Jika N genap, 2 adalah faktor. Jika N=a<sup>b</sup> dengan bilangan bulat a&gt;1 dan b&gt;1, uji pangkat menemukan faktorisasi non-trivial. Uji akar pangkat-k klasik dapat dilakukan dalam kompleksitas O(log³ N) menurut penghitungan operasi bit yang lazim. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Bilangan pangkat sempurna ialah N=a<sup>b</sup> untuk bilangan bulat b≥2. Uji paritas memeriksa sisa pembagian N oleh 2; uji pangkat mencari akar bulat a dengan a<sup>b</sup>=N secara tepat. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa N mod 2; jika hasilnya 0, keluarkan faktor 2. Jika N ganjil, uji eksponen b yang relevan dengan pencarian akar bulat dan verifikasi a<sup>b</sup>=N menggunakan aritmetika integer. Lanjutkan ke pemilihan basis hanya jika kedua saringan gagal. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>N=21 lolos uji genap dan bukan pangkat sempurna, sedangkan N=81=3⁴ tersaring oleh uji pangkat. Periksa N=27 dan nyatakan faktor yang tersedia tanpa pencarian orde. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>O(log³ N) mengacu pada uji klasik pangkat sempurna dengan aritmetika bilangan bulat, bukan biaya seluruh algoritma Shor atau biaya fisik perangkat kuantum. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Penyaringan mendahului subbab C: hanya masukan yang belum terfaktorkan lewat paritas atau pengenalan pangkat sempurna memerlukan percobaan basis acak. [S-1]</p>
<h4>Kesalahan umum</h4><p>N ganjil belum tentu bukan pangkat sempurna: 81 ganjil, tetapi 81=3⁴, sehingga uji pangkat tetap diperlukan. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>E. Algoritma Pecahan Berlanjut (Continued Fractions) untuk Ekstraksi r</h3></summary>
<p><strong>Catatan:</strong> Pecahan berlanjut menafsirkan sampel fase sebagai pendekatan rasional, bukan pembacaan langsung periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah hasil estimasi fase berketelitian terbatas menjadi kandidat pecahan berpenyebut terkait orde r, lalu memverifikasinya secara modular. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Jika sampel fase mendekati s/r, pecahan berlanjut menghasilkan konvergen p<sub>k</sub>/q<sub>k</sub> yang mengaproksimasi nilai terukur. Syarat klasik |s/r−m/2<sup>L</sup>| ≤ 1/(2r²) menjamin s/r muncul sebagai konvergen, dengan asumsi s/r sudah disederhanakan. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>s adalah pembilang fase, r penyebut periode, m bilangan bulat yang mewakili sampel, dan L jumlah bit presisi sehingga penyebut sampel 2<sup>L</sup>. Konvergen p<sub>k</sub>/q<sub>k</sub> ialah pecahan antara dari pemotongan ekspansi pecahan berlanjut. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan L≥2n+1 untuk masukan n bit sesuai rancangan presisi. Hitung pecahan berlanjut m/2<sup>L</sup>, uji penyebut q<sub>k</sub> sebagai kandidat r, lalu verifikasi a<sup>q<sub>k</sub></sup> mod N=1 dan, bila perlu, cari kelipatan atau orde terkecil. Komputasi pecahan berlanjut berlangsung dalam O(n³) operasi bit pada batas yang lazim dipakai. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r=4, fase s/r=1/4 dapat memberi sampel m/2<sup>L</sup> dekat dengan 1/4; konvergen 1/4 menawarkan penyebut kandidat 4. Penyebut kandidat 8 harus diuji, bukan langsung dinyatakan sebagai orde terkecil. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Jika s dan r memiliki faktor persekutuan, pecahan tereduksi menampilkan penyebut r/gcd(s,r), bukan selalu r. Konvergen dapat memberi pembagi orde sehingga mungkin perlu pemeriksaan tambahan. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Bab 3 menyediakan sampel melalui estimasi fase; prosedur ini mengubahnya menjadi kandidat aritmetika untuk uji faktor pada subbab B. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan penyebut konvergen dengan orde tanpa verifikasi: penyebut tereduksi dapat lebih kecil daripada r, sementara kelipatannya mungkin memenuhi a<sup>r</sup> ≡ 1 (mod N). [S-1] [S-7]</p>
</details>
<details>
<summary><h3>F. Contoh Penuh Faktorisasi N=15 dengan Basis a=7 dan a=2</h3></summary>
<p><strong>Catatan:</strong> Dua basis untuk N yang sama memperlihatkan jalur dari tabel modular ke faktor, serta kemungkinan sampel fase hanya memberi kandidat pecahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan pemeriksaan gcd, tabel perpangkatan modular, kandidat pecahan dari fase, dan ekstraksi faktor untuk N=15 dengan dua basis berorde 4. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk a=7 maupun a=2, pangkat modulo 15 berulang setelah empat langkah. Akar tengahnya 4; kedua basis memberi gcd(3,15)=3 dan gcd(5,15)=5. Tabel membedakan peran pencarian fase dan GCD. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Tabel mencatat j, a<sup>j</sup> mod 15, dan sisanya; kandidat fase ditulis m/2<sup>L</sup>, dengan konvergen relevan seperti 1/4. Untuk contoh ini N=15 memiliki n=4 bit dan a relatif prima terhadap N. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Basis 7: j=0,1,2,3,4 memberi sisa 1,7,4,13,1. Basis 2: j=0,1,2,3,4 memberi sisa 1,2,4,8,1. Pada kedua tabel r=4 dan a<sup>r/2</sup> mod 15=4. Hitung gcd(4−1,15)=gcd(3,15)=3 serta gcd(4+1,15)=gcd(5,15)=5. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Ambil L=9, sehingga penyebut sampel 512. Sampel m=128 tepat sama dengan 1/4; pecahan berlanjutnya memuat konvergen 1/4 dan kandidat berpenyebut 4. Verifikasi 7⁴ mod 15=1 atau 2⁴ mod 15=1, lalu gunakan akar tengah untuk memperoleh 3 dan 5. Ulangi reduksi GCD untuk tiap basis dan pastikan hasil kalinya 15. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Sampel m=128 mengilustrasikan keluaran fase yang tepat, bukan hasil setiap pengukuran. Hasil berbeda perlu dianalisis melalui konvergen dan verifikasi kandidat. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Contoh ini merangkum orde pada subbab A, syarat akar non-trivial pada subbab B, dan hubungan pecahan berlanjut dengan fase pada subbab E. Arsitektur lengkap rangkaian Shor dibahas pada Bab 5. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan menulis 7² mod 15=49; nilai kongruennya 4. Selain itu, r=4 baru dapat dipakai dalam reduksi faktor setelah dikonfirmasi, bukan hanya karena satu kandidat pecahan tampak cocok. [S-1] [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Arsitektur Lengkap Algoritma Shor untuk Faktorisasi Integer</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum period-finding Shor: inisialisasi register, eksponensiasi modular reversibel, pengukuran spektral, dan pemulihan faktor klasik. Diasumsikan N komposit ganjil dan 1 ≤ a &lt; N; rincian rangkaian aritmetika, optimasi qubit, perangkat keras, dan galat dibahas pada Bab 6. [S-1], [S-7]</p>
<details>
<summary><h3>A. Inisialisasi Register Kerja dan Register Kontrol Berdimensi L</h3></summary>
<p><strong>Catatan:</strong> Dimensi kontrol menentukan resolusi fase untuk menaksir periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siapkan kontrol t = 2n + 1 qubit dan target n qubit untuk menghitung aˣ mod N secara koheren, dengan n = ⌈log₂ N⌉. Dari |0⟩ᵗ|1⟩, Hadamard pada kontrol menghasilkan superposisi atas L = 2ᵗ nilai x. [S-1], [S-7]</p>
<h4>Poin bahasan</h4><p>Kontrol menyimpan eksponen, target menampung residu dalam 2ⁿ keadaan. Setelah Hadamard, keadaan gabungan L⁻¹ᐟ²∑ₓ₌₀ᴸ⁻¹|x⟩|1⟩; pemetaan berikutnya mengaitkan tiap x dengan aˣ mod N. [S-1], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>|0⟩ᵗ|1⟩ menyatakan kontrol nol dan target satu; |+⟩ᵗ = L⁻¹ᐟ²∑ₓ₌₀ᴸ⁻¹|x⟩ ialah superposisi seragam. Dimensi kontrol L = 2ᵗ, bukan t; dimensi target 2ⁿ, dengan N ≤ 2ⁿ. [S-1], [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan n = ⌈log₂ N⌉, t = 2n + 1; siapkan |0⟩ᵗ|1⟩ dan terapkan H⊗ᵗ ⊗ I. Hasilnya L⁻¹ᐟ²∑ₓ₌₀ᴸ⁻¹|x⟩|1⟩; eksponensiasi target dilakukan pada subbab B. [S-1], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15, n = 4, t = 9, L = 512; kontrol memiliki 512 suku beramplitudo 1/√512 dan target memakai empat qubit. Latihan: hitung n, t, L untuk N = 21 dan amplitudo tiap basis kontrol. [S-1], [S-7]</p>
<h4>Batas Cakupan</h4><p>Register dianggap ideal tanpa galat; biaya Hadamard, pembacaan, dan koreksi kesalahan tidak dirinci. t = 2n + 1 memberi resolusi memadai dalam formulasi standar, bukan jaminan paling hemat untuk setiap implementasi. [S-1], [S-7]</p>
<h4>Keterkaitan</h4><p>|+⟩ᵗ|1⟩ menjadi masukan perkalian modular terkendali; L menentukan kisi Fourier hasil ukur. Konstruksi gerbang dan pengurangan ancilla dibahas pada Bab 6. [S-1], [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan L dengan t: L = 2ᵗ. Target harus dimulai pada |1⟩, bukan |0⟩, agar fungsi periodik yang dianalisis tidak berubah. [S-1], [S-7]</p>
</details>
<details>
<summary><h3>B. Perkalian Modular Reversibel dan Eksponensiasi Kuadrat Berulang</h3></summary>
<p><strong>Catatan:</strong> Rangkaian terkendali menghitung residu tanpa membuang informasi yang diperlukan untuk evolusi uniter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Korelasikan eksponen x dengan residu aˣ mod N melalui perkalian modular reversibel. Penguraian biner x menyediakan konstanta pengali lewat kuadrat berulang. [S-1], [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk x = ∑ⱼ₌₀ᵗ⁻¹ xⱼ2ʲ, aˣ mod N = ∏ⱼ₌₀ᵗ⁻¹(a²ʲ mod N)ˣʲ mod N. Hitung a²ʲ mod N secara klasik; gerbang terkendali menerapkan pengali saat xⱼ = 1. [S-1], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Jika gcd(a,N) = 1, y → ay mod N adalah permutasi residu dan dapat direalisasikan reversibel pada target. Ancilla menyimpan hasil sementara; uncomputation mengembalikannya ke |0⟩ tanpa meninggalkan keterikatan dengan register utama. [S-1], [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai c₀ = a mod N dan hitung cⱼ₊₁ = cⱼ² mod N, sehingga cⱼ = a²ʲ mod N. Untuk tiap j, kendalikan perkalian target dengan cⱼ oleh xⱼ; balikkan operasi sementara untuk membersihkan ancilla tanpa menghapus residu. [S-1], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15, a = 2, kuadrat modularnya 2, 4, 1, 1, … karena 2² mod 15 = 4 dan 4² mod 15 = 1. x = 5 = 1 + 4 memberi 2¹·4¹ mod 15 = 8; latihan, verifikasi 2⁵ mod 15. [S-1], [S-7]</p>
<h4>Batas Cakupan</h4><p>Perkalian konstanta modulo N dipandang sebagai permutasi reversibel pada ruang valid; keadaan di luar rentang residu dan biaya gerbang tidak dirinci. Uncomputation mengandaikan rangkaian pembalik diterapkan tepat, bukan ancilla diabaikan. [S-1], [S-7]</p>
<h4>Keterkaitan</h4><p>Setelah semua bit diproses, keadaan ideal L⁻¹ᐟ²∑ₓ|x⟩|aˣ mod N⟩. Pengukuran target memilih kelas x yang dianalisis secara spektral pada subbab C. [S-1], [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan hitung aˣ terpisah untuk setiap x; itu bukan rangkaian superposisi efisien. Jangan ukur atau buang ancilla saat masih berkorelasi dengan register utama. [S-1], [S-7]</p>
</details>
<details>
<summary><h3>C. Analisis Spektral Keadaan Setelah Pengukuran Register Target</h3></summary>
<p><strong>Catatan:</strong> Pengukuran target mengungkap kelas residu eksponen; Fourier memusatkan peluang di sekitar kelipatan fase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengukuran target menghasilkan keadaan kontrol periodik; transformasi Fourier kuantum (QFT) pada kontrol mengubah periodisitas menjadi puncak spektral. Letaknya mendekati s/r untuk pemulihan periode. [S-1], [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk f(x) = aˣ mod N berperiode r, hasil target tertentu berkaitan dengan eksponen yang berbeda kelipatan r. Jika hasilnya berkaitan dengan x₀, kontrol terkondisi proporsional terhadap ∑ₖ|x₀ + kr⟩, dengan x₀ + kr &lt; L; batas ujung dapat membuat jumlah suku berbeda. [S-1], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>r ialah bilangan bulat positif terkecil dengan aʳ ≡ 1 (mod N), jika gcd(a,N) = 1. Setelah QFT atas L keadaan, indeks puncak ideal s = 0, 1, …, r−1 memberi y dekat sL/r; untuk L terbatas, peluang menyebar ke tetangga. [S-1], [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk barisan periodik ideal dengan panjang kelipatan r, amplitudo Fourier pada y memuat ∑ₖ exp(2πi kr y/L), yang menguat saat y dekat sL/r. Ukur target, terapkan QFT pada kontrol, lalu ukur y untuk pemrosesan klasik. [S-1], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15 dan a = 2, r = 4. Dengan t = 9, L = 512, puncak ideal dekat y = s·128 untuk s = 0, 1, 2, 3. Latihan: tentukan lokasinya dan jelaskan mengapa hasil eksperimen dapat menyimpang. [S-1], [S-7]</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan QFT ideal dan mengabaikan derau gerbang serta pembacaan. Karena L umumnya bukan kelipatan r, jumlah suku keadaan terkondisi dapat berbeda satu; distribusinya berpuncak, bukan deret delta sempurna. [S-1], [S-7]</p>
<h4>Keterkaitan</h4><p>Rasio y/L menjadi masukan pecahan berlanjut untuk menguji penyebut periode. Jika s dan r tidak koprima, penyebut teramati dapat lebih kecil daripada r; lihat subbab D. [S-1], [S-7]</p>
<h4>Kesalahan umum</h4><p>y bukan periode r, melainkan keluaran spektral dekat sL/r. Pengukuran juga tidak selalu tepat pada sL/r. [S-1], [S-7]</p>
</details>
<details>
<summary><h3>D. Penanganan Kasus s dan r Tidak Koprima (gcd(s,r) &gt; 1)</h3></summary>
<p><strong>Catatan:</strong> Penyebut pecahan tereduksi dapat menyembunyikan periode penuh tanpa menjadikan sampel tidak berguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jika pembilang puncak s dan periode r punya faktor bersama, pecahan s/r hanya mengungkap divisor periode. Sampel berulang dan penggabungan penyebut dapat memulihkan r secara probabilistik. [S-1], [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk d = gcd(s,r) &gt; 1, s/r tereduksi menjadi (s/d)/(r/d), sehingga penyebutnya r′ = r/d. Jika s seragam dari 0 sampai r−1, peluang gcd(s,r) = 1 ialah φ(r)/r; batas bawah asimtotiknya berorde Ω(1/log log r) untuk r cukup besar. [S-1], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>φ(r) ialah fungsi totient Euler, banyaknya bilangan dalam satu sistem residu modulo r yang koprima dengan r. r′ ialah penyebut pecahan tereduksi dan membagi r, tetapi belum tentu sama dengannya. [S-1], [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan pecahan berlanjut pada y/L untuk memperoleh u/v, lalu uji v sebagai divisor periode lewat aritmetika modular. Jika v &lt; r atau verifikasi gagal, ambil sampel lain; gabungkan penyebut konsisten, misalnya dengan kelipatan persekutuan terkecil, lalu uji aʳ mod N = 1. [S-1], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Jika r = 12 dan s = 8, gcd(8,12) = 4 dan s/r = 2/3; penyebut tereduksi r′ = 3. Latihan: untuk s = 5 dan r = 12, tentukan gcd, pecahan tereduksi, dan apakah penyebut mengungkap r penuh. [S-1], [S-7]</p>
<h4>Batas Cakupan</h4><p>φ(r)/r berlaku untuk indeks puncak s seragam; pembulatan fase dan L terbatas dapat mengubah distribusi nyata. Ω(1/log log r) ialah batas asimtotik, bukan probabilitas numerik seragam untuk semua r kecil. [S-1], [S-7]</p>
<h4>Keterkaitan</h4><p>Satu keluaran Fourier belum tentu menentukan r. Subbab E mengulang sampel atau mengganti basis bila kandidat periode tidak memadai. [S-1], [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan r′ dengan r hanya karena pecahan berlanjut menemukan penyebut; r′ dapat menjadi divisor sejati. Uji aʳ ≡ 1 (mod N) sebelum menerima kandidat periode. [S-1], [S-7]</p>
</details>
<details>
<summary><h3>E. Prosedur Iterasi Kuantum-Klasik hingga Faktorisasi Tuntas</h3></summary>
<p><strong>Catatan:</strong> Verifikasi klasik atas periode menentukan keberhasilan faktorisasi; pengukuran kuantum saja tidak cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Ulangi percobaan kuantum dan pemrosesan klasik sampai faktor prima N diperoleh. Verifikasi kandidat dengan p·q = N; divisor komposit perlu difaktorkan lagi. [S-1], [S-7]</p>
<h4>Poin bahasan</h4><p>Pilih acak 1 &lt; a &lt; N dan hitung gcd(a,N); jika bukan satu, diperoleh faktor nontrivial. Jika tidak, jalankan period-finding dan estimasikan r. Bila r genap dan aʳᐟ² ≢ −1 (mod N), hitung gcd(aʳᐟ² − 1,N) dan gcd(aʳᐟ² + 1,N). [S-1], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Faktor nontrivial d memenuhi 1 &lt; d &lt; N dan membagi N. Untuk r genap, (aʳᐟ² − 1)(aʳᐟ² + 1) ≡ 0 (mod N) memberi calon pembagi. Faktorisasi penuh mencakup semua faktor prima, termasuk pengulangan. [S-1], [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Uji gcd(a,N), ambil y, peroleh kandidat r dengan pecahan berlanjut, verifikasi aʳ ≡ 1 (mod N), lalu ekstrak gcd(aʳᐟ² ± 1,N). Jika r ganjil, aʳᐟ² ≡ −1 (mod N), atau gcd trivial, ulangi dengan sampel atau basis baru; akhirinya dengan verifikasi p·q = N. [S-1], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15 dan a = 2, r = 4; aʳᐟ² = 4, maka gcd(4−1,15) = 3 dan gcd(4+1,15) = 5. Keduanya prima dan 3·5 = 15. Latihan: ulangi gcd untuk basis sama dan jelaskan mengapa percobaan tidak selalu menghasilkan faktor. [S-1], [S-7]</p>
<h4>Batas Cakupan</h4><p>Jumlah percobaan bergantung pada peluang memperoleh periode berguna, estimasi pecahan yang berhasil, dan basis yang memisahkan faktor. Shor berjalan dalam waktu polinomial terhadap panjang masukan dengan pengulangan berpeluang berhasil; ini tidak menetapkan waktu perangkat atau biaya fisik tertentu. [S-1], [S-7]</p>
<h4>Keterkaitan</h4><p>Bab ini menutup alur dari register awal hingga pemeriksaan faktor. Bab 6 membahas sirkuit perkalian dan eksponensiasi modular serta strategi pengurangan biaya register dan gerbang. [S-1], [S-7]</p>
<h4>Kesalahan umum</h4><p>Perolehan r belum menuntaskan proses: r mungkin ganjil dan gcd dapat 1 atau N. Jangan menerima pasangan faktor dari hasil ukur saja; p·q = N dan primalitas faktor perlu diperiksa terpisah. [S-1], [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Desain Sirkuit Aritmetika Modular dan Optimasi Register Shor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aritmetika modular yang mendominasi biaya sirkuit Shor: penjumlahan Fourier, QFT semiklasik, pengelompokan operasi, ancilla, dan estimasi gerbang. Fokus pada kompromi jumlah qubit, kedalaman, dan koreksi galat; derivasi faktorisasi, probabilitas pengukuran, dan logaritma diskret dibahas di bab lain. [S-1] [S-6] [S-7]</p>
<details>
<summary><h3>A. Penjumlah Kuantum Draper dalam Basis Fourier (QFT Adder)</h3></summary>
<p><strong>Catatan:</strong> Rotasi fase terkontrol menambahkan bilangan tanpa register carry, tetapi ketelitian sudut dan QFT invers tetap berbiaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan perubahan penambahan biner menjadi rotasi fase terkontrol di basis Fourier, tanpa ancilla carry, serta kaitannya dengan aritmetika modular pada eksponensiasi Shor. [S-7]</p>
<h4>Poin bahasan</h4><p>QFT memetakan register sasaran n qubit ke frekuensi; bit penjumlah mengendalikan rotasi fase pada qubit Fourier. Konstruksi tepat memakai rotasi bertingkat, termasuk fase terkontrol, dengan urutan QFT, rotasi, QFT invers. Penghematan ancilla dibayar oleh gerbang fase dan ketergantungan yang dapat menambah kedalaman. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Adder mod N: U_add: |x⟩|y⟩ → |x⟩|x+y mod N⟩ untuk 0 ≤ x,y &lt; N; implementasi harus koheren pada superposisi. Pada dimensi 2ⁿ, QFT memakai fase exp(2πi xy/2ⁿ); penambahan konstanta a memberi faktor exp(2πi ay/2ⁿ) pada komponen Fourier berindeks y. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menambahkan a pada register n qubit, lakukan QFT, rotasi terkontrol yang merepresentasikan bit a, lalu QFT invers. QFT penuh memakai rotasi terkontrol berjumlah kuadratik terhadap n; pemotongan rotasi kecil mengurangi gerbang dengan galat fase yang harus dinilai. Adder mod N juga memerlukan pengurangan N atau koreksi bersyarat agar hasil berada pada rentang residu. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3, a = 3, dan x = 5, adder modulo 8 menghasilkan (5+3) mod 8 = 0. Telusuri fase setelah QFT dan pastikan QFT invers menghasilkan |000⟩. Bandingkan jumlah rotasi terkontrol untuk n = 3 dan n = 6; jelaskan mengapa sedikit ancilla tidak otomatis memberi kedalaman kecil. [S-7]</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan seluruh identitas matriks QFT atau menetapkan adder modular terbaik untuk semua arsitektur. Perbandingan perlu memperhitungkan konektivitas, presisi rotasi, dan sintesis gerbang fase. [S-7]</p>
<h4>Keterkaitan</h4><p>Adder Fourier membangun penggandaan modular terkontrol; Subbab B memakai pengukuran dan umpan balik untuk mengurangi qubit pada sebagian transformasi Fourier. Penghematan register berbeda dari pengurangan operasi aritmetika. [S-6] [S-7]</p>
<h4>Kesalahan umum</h4><p>Penjumlahan Fourier bukan adder modular lengkap: reduksi modulo N perlu koreksi, dan QFT berdimensi 2ⁿ tidak otomatis modulo N jika N bukan pangkat dua. Membuang rotasi kecil tanpa analisis galat dapat mengubah interferensi algoritma. [S-7]</p>
</details>
<details>
<summary><h3>B. Skema Beauregard 2n+3 Qubit dan Trade-Off Kedalaman</h3></summary>
<p><strong>Catatan:</strong> Register logis yang ramping dicapai dengan serialisasi, bukan perkalian modular serentak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Uraikan skema Beauregard dengan 2n+3 qubit logis dan kedalaman aritmetika yang meningkat akibat penghematan ruang. Angka itu ukuran register logis, bukan taksiran lengkap perangkat bising. [S-6]</p>
<h4>Poin bahasan</h4><p>Skema memakai register kontrol estimasi fase, register kerja residu modular, dan bit kendali serta keluaran. QFT semiklasik mengganti sebagian register Fourier dengan pengukuran bertahap dan rotasi umpan balik. Perkalian modular terkontrol dijalankan sekuensial, bukan diparalelkan seperti pada rancangan ber-ruang lebih besar. [S-6] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan n = ⌈log₂N⌉ untuk lebar modulus N dan 2n+3 untuk ukuran qubit logis. Kedalaman ialah jumlah lapisan berurutan; skala O(n³) di sini menyatakan kedalaman aritmetika, bukan jumlah qubit fisik setelah koreksi galat. [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap bit eksponen, kendalikan perkalian residu dengan konstanta yang sesuai modulo N pada register kerja, lalu lanjutkan ke bit berikutnya. Pada QFT semiklasik, ukur bit Fourier dan gunakan hasilnya untuk rotasi koreksi tahap selanjutnya. Serialisasi penjumlahan dan perkalian modular memungkinkan 2n+3 qubit, dengan kedalaman hingga O(n³). [S-6] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15, n = 4; ukuran register ialah 2(4)+3 = 11 qubit logis. Angka 11 bukan jumlah qubit fisik termasuk koreksi galat. Bandingkan secara kualitatif penyimpanan seluruh register fase dengan pengukuran bertahap. [S-6]</p>
<h4>Batas Cakupan</h4><p>2n+3 dan skala kedalaman berlaku bagi rancangan ini, bukan batas universal implementasi Shor. Tidak dihitung siklus koreksi galat, waktu umpan balik, atau overhead distilasi keadaan ajaib. [S-6]</p>
<h4>Keterkaitan</h4><p>Skema ini menunjukkan bahwa sedikit ancilla dapat membuat Fourier dan aritmetika lebih berurutan. Subbab E membedakan kedalaman dari hitungan gerbang. [S-6] [S-7]</p>
<h4>Kesalahan umum</h4><p>2n+3 qubit logis bukan kebutuhan total qubit fisik; galat gerbang, pengukuran, dan koreksi galat menambah sumber daya. QFT semiklasik juga tidak menghapus umpan balik klasik atau kedalaman perkalian modular. [S-6] [S-7]</p>
</details>
<details>
<summary><h3>C. Windowed Arithmetic dan Lookup Table untuk Pengurangan Gerbang T</h3></summary>
<p><strong>Catatan:</strong> Pengelompokan bit mengurangi aritmetika berulang, tetapi tabel lebar menuntut ruang kerja dan biaya akses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan windowing: bit kontrol diproses berkelompok untuk memilih operasi atau konstanta aritmetika. Lookup table terkuantisasi dapat mengurangi gerbang non-Clifford, terutama T, pada blok aritmetika mahal. [S-6]</p>
<h4>Poin bahasan</h4><p>Jendela w bit memiliki 2ʷ pola kontrol; tabel dapat menyimpan konstanta pengali atau residu modulo N. Bandingkan perhitungan berulang dengan pemilihan tabel, termasuk biaya decoder, ancilla, kedalaman akses, dan uncomputation. Nilai volume ruang-waktu, bukan jumlah T saja. [S-6]</p>
<h4>Definisi &amp; notasi</h4><p>w ialah lebar jendela kontrol dan 2ʷ banyak pola indeks. Biaya Toffoli menghitung operasi logis kendali multipel; biaya T menghitung gerbang T setelah dekomposisi. Keduanya terkait, tetapi tidak identik tanpa konvensi dekomposisi. [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Partisi L bit kontrol menjadi kira-kira ⌈L/w⌉ jendela. Indeks kuantum tiap jendela memilih entri tabel klasik terkuantisasi untuk mengendalikan operasi modular; bersihkan register sementara sebelum melanjutkan. Menaikkan w mengurangi tahap, tetapi tabel bertumbuh 2ʷ; pilih w dengan menyeimbangkan gerbang, kedalaman, dan ancilla. [S-6]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk w = 3, tabel berisi delapan pola, dari 000 hingga 111. Konstanta pengali tiap pola dihitung klasik sebagai residu modulo N. Bandingkan w = 2 dan w = 4 dari jumlah entri; jelaskan mengapa lebih sedikit jendela belum tentu menurunkan biaya total setelah decoder dan pembersihan dihitung. [S-6]</p>
<h4>Batas Cakupan</h4><p>Lookup table adalah strategi sirkuit, bukan tabel kuantum tanpa biaya baca. Nilai w optimal bergantung pada modulus, konstanta, arsitektur, model gerbang, dan sintesis kendali. [S-6]</p>
<h4>Keterkaitan</h4><p>Windowing menukar ruang tambahan untuk pemrosesan kelompok yang efisien, melengkapi pengurangan register Subbab B. Nilai bersama pemulihan ancilla pada Subbab D dan T-depth pada Subbab E. [S-6]</p>
<h4>Kesalahan umum</h4><p>Jangan menghitung hanya gerbang T operasi tabel: pemilihan entri, penyimpanan hasil, dan pemulihan ruang juga berbiaya. Tabel klasik yang diketahui sebelumnya tidak menghapus kewajiban menjaga linearitas unitary pada indeks kuantum. [S-6] [S-7]</p>
</details>
<details>
<summary><h3>D. Uncomputation Ancilla untuk Menjaga Koherensi Interferensi</h3></summary>
<p><strong>Catatan:</strong> Ancilla yang berkorelasi dengan hasil dapat membawa informasi yang merusak interferensi saat jalur digabungkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan mengapa register sementara aritmetika kuantum harus dibersihkan dan bagaimana operasi balik memulihkan ancilla tanpa menghapus keluaran yang diperlukan. [S-7]</p>
<h4>Poin bahasan</h4><p>Operasi yang menghasilkan |x⟩|f(x)⟩ dapat menjerat f(x) dengan x. Setelah f(x) tidak diperlukan, gunakan keluaran relevan lalu balikkan rangkaian pembangkit untuk memulihkan register sementara. “Sampah kuantum” bukan data yang boleh diabaikan: korelasinya dapat mengurangi koherensi antarjalur. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Ancilla bersih |0⟩ᵐ ialah m qubit yang mula-mula |0⟩. Pembersihan harus mengembalikan register ke |0⟩ᵐ sambil mempertahankan keluaran, bukan sekadar memberi peluang tinggi membaca nol pada satu masukan basis. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk U_f: |x⟩|0⟩ → |x⟩|f(x)⟩, simpan atau gunakan f(x), lalu terapkan U_f† pada masukan dan hasil sementara. Pastikan ancilla pulih ke |0⟩ᵐ. Pada ∑ₓ αₓ|x⟩, pemulihan harus koheren untuk semua x; memeriksa keadaan basis satu per satu tidak cukup. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan U_f: |a⟩|b⟩|0⟩ → |a⟩|b⟩|a+b mod N⟩. Setelah jumlah memperbarui sasaran, jalankan U_f† dengan operand yang sama untuk memulihkan ancilla ke |0⟩. Untuk (|a₀⟩+|a₁⟩)/√2, tuliskan keluaran dan tunjukkan bagaimana ancilla tak dibersihkan mengaitkan cabang dengan residu berbeda. [S-7]</p>
<h4>Batas Cakupan</h4><p>Uncomputation ideal mengasumsikan invers akurat dan operand masih tersedia. Kebisingan, kebocoran tingkat energi, dan biaya koreksi galat gerbang invers tidak dimodelkan. [S-7]</p>
<h4>Keterkaitan</h4><p>Lookup table Subbab C harus menghapus register indeks dan hasil sementara sebelum digunakan ulang. Pembersihan ancilla juga menjaga blok perkalian modular kompatibel dengan interferensi sirkuit Shor. [S-6] [S-7]</p>
<h4>Kesalahan umum</h4><p>Pengukuran ancilla bukan pengganti uncomputation jika membocorkan informasi jalur. Membalik rangkaian setelah operand berubah juga dapat menggagalkan pembatalan fungsi semula. [S-7]</p>
</details>
<details>
<summary><h3>E. Estimasi Kompleksitas Gerbang Toffoli, CNOT, dan Kedalaman T</h3></summary>
<p><strong>Catatan:</strong> Notasi asimtotik menunjukkan tren; ukuran nyata juga ditentukan konstanta, dekomposisi, dan paralelisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pisahkan jumlah gerbang logis, T-count, T-depth, dan kedalaman keseluruhan saat mengestimasi sumber daya aritmetika modular. Aritmetika menjadi bottleneck karena operasi modular berulang dalam eksponensiasi Shor. [S-6] [S-7]</p>
<h4>Poin bahasan</h4><p>Toffoli ialah gerbang kendali nonlinear reversibel; CNOT operasi linear; T sumber biaya non-Clifford pada model fault-tolerant lazim. T-count menghitung gerbang T, sedangkan T-depth menghitung lapisan T serial setelah penjadwalan. Laporkan juga ancilla, kedalaman, dan asumsi sintesis. [S-6] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan n = ⌈log₂N⌉, T-count untuk jumlah gerbang T, dan T-depth untuk lapisan T serial. O(n² log n log log n) ialah bentuk estimasi kompleksitas aritmetika dalam konteks optimasi, bukan angka eksak universal; konstanta dan biaya bergantung pada konstruksi serta model gerbang. [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung operasi penjumlahan dan perkalian modular dalam eksponensiasi, kalikan dengan biaya tiap blok dalam Toffoli, CNOT, T-count, dan kedalaman, lalu tambahkan kontrol, koreksi modular, dan uncomputation. Jumlah gerbang berbeda dari kedalaman bila operasi paralel. Bottleneck ialah kontribusi terbesar pada serialisasi dan biaya non-Clifford, bukan sekadar blok dengan register terlebar. [S-6] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 15, n = 4; faktor polinomial n² menghasilkan 16. Faktor logaritmik perlu definisi basis dan rentang valid sebelum dihitung. Buat tabel kualitatif T-count, T-depth, Toffoli, CNOT, dan ancilla bagi dua rancangan hipotetis; tandai metrik yang membedakan serialisasi Beauregard dari windowing. [S-6]</p>
<h4>Batas Cakupan</h4><p>O(n² log n log log n) tidak memuat faktor konstan, overhead koreksi galat, waktu pengukuran, atau konektivitas. Tanpa model perangkat dan kode koreksi, skala ini bukan prediksi langsung durasi atau qubit fisik. [S-6]</p>
<h4>Keterkaitan</h4><p>Subbab A memberi sumber gerbang fase, B menunjukkan dampak serialisasi, C menukar ruang untuk mengurangi operasi, dan D menjaga koherensi. Estimasi harus menggabungkan semuanya karena perbaikan satu metrik dapat memperburuk metrik lain. [S-6] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan O(n² log n log log n) dengan T-count universal atau kedalaman O(n³) dengan hitungan gerbang. Konstanta besar, biaya Toffoli setelah dekomposisi, dan lapisan T yang dapat diparalelkan dapat mengubah perbandingan antararsitektur. [S-6] [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Logaritma Diskret Kuantum dan Perluasan ke Kurva Eliptik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas periodisitas Shor dari faktorisasi ke logaritma diskret pada grup siklik dan grup titik kurva eliptik, lalu merangkumnya sebagai masalah subgrup tersembunyi. Cakupan: perumusan matematis, struktur sirkuit tingkat tinggi, estimasi qubit logis, dan batas Fourier untuk grup non-Abelian. Optimasi aritmetika modular ada di Bab 6; sumber daya fisik toleran-salah dibahas di Bab 8. [S-1] [S-7]</p>
<details>
<summary><h3>A. Perumusan Masalah Logaritma Diskret dalam Grup Siklik Z_p^*</h3></summary>
<p><strong>Catatan:</strong> Periodisitas fungsi dua variabel mengubah pencarian eksponen menjadi pencarian relasi kisi pada indeks superposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Rumuskan DLP untuk prima p, generator g grup perkalian Z_p^* berorde r, dan h∈⟨g⟩: tentukan s modulo r sehingga g^s ≡ h mod p. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Ambil f(a,b)=g^a h^b mod p. Karena h=g^s, f bergantung pada a+sb modulo r. Pergeseran (r,0) dan (−s,1) berperiode; mengalikan periode kedua dengan r memberi periode (r,−sr), tetapi bukan basis periode terkecil. [S-1]</p>
<h4>Definisi &amp; notasi</h4><p>Z_p^* berisi p−1 elemen; orde r dari g membagi p−1. Eksponen a,b∈Z_r; periode ialah pergeseran yang tidak mengubah f. Jika h∉⟨g⟩, s tidak ada. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>f(a+u,b+v)=f(a,b) tepat bila u+sv ≡ 0 mod r. Setelah memperoleh s, verifikasi klasik g^s mod p=h. Kompleksitas kuantum polinomial terhadap panjang bit p; biaya bergantung pada implementasi aritmetika. [S-1]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p=23, g=2 berorde 11, dan h=8=2^3 mod 23, s=3. Fungsi f(a,b)=2^(a+3b) mod 23 tetap di bawah (−3,1), sebab −3+3·1 ≡ 0 mod 11. Latihan: tentukan periode bebas lain dan verifikasi pada (a,b)=(1,2). [S-1]</p>
<h4>Batas Cakupan</h4><p>Asumsikan grup siklik berhingga dan operasi grup reversibel. Parameter kriptografis, serangan implementasi, serta rincian gerbang modular tidak dibahas. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Relasi u+sv ≡ 0 mod r menentukan dukungan Fourier pada subbab B; subbab C mengganti grup siklik dengan grup titik kurva eliptik. [S-1]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan p dengan r: p−1 adalah orde Z_p^*, sedangkan r membaginya. Periode (r,−sr) bukan satu-satunya dan belum tentu basis minimal kisi periode. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>B. Sirkuit Dua Register Kontrol dan QFT 2D pada Algoritma Shor DLP</h3></summary>
<p><strong>Catatan:</strong> Interferensi dua dimensi mengungkap persamaan linear modular yang menyandikan s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tunjukkan bagaimana dua register kontrol bersuperposisi dan QFT dua dimensi menghasilkan pasangan indeks yang membawa informasi s. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Siapkan ∑_{a,b}|a⟩|b⟩, hitung f(a,b) secara reversibel ke register keluaran, lalu manfaatkan interferensi indeks bernilai fungsi sama. QFT pada kedua register kontrol menghasilkan sampel yang memenuhi relasi modular. [S-1]</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan c berpasangan dengan b dan d dengan a. Dengan urutan ini, dukungan hasil pengukuran memenuhi d+sc ≡ 0 mod r; pertukaran label register Fourier mengubah penulisan relasi. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Dari d+sc ≡ 0 mod r, bila c^−1 ada modulo r, hitung s ≡ −d c^−1 mod r. Untuk r komposit, invers ada hanya jika gcd(c,r)=1. Sampel tak invertibel bukan solusi paksa; gabungkan relasi atau gunakan metode klasik yang sesuai. [S-1]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r=11, s=3, pasangan c=2,d=5 memenuhi 5+3·2=11 ≡ 0 mod 11. Karena 2^−1 ≡ 6 mod 11, s ≡ −5·6 ≡ 3 mod 11. Latihan: uji c=4,d=10 dan pulihkan s dengan invers modular. [S-1]</p>
<h4>Batas Cakupan</h4><p>Diandaikan QFT dan oracle aritmetika cukup akurat serta register cukup besar untuk resolusi periode. Galat gerbang, koreksi kesalahan, dan qubit fisik dibahas pada Bab 8. [S-1] [S-7]</p>
<h4>Keterkaitan</h4><p>Ini menerapkan fase estimasi dan interferensi pada fungsi periodik. Dua kontrol memberi pola bagi penggantian pangkat modular dengan penjumlahan titik pada ECDLP. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan membalik tanda relasi tanpa mengubah konvensi indeks, menganggap setiap c invertibel modulo r, atau menarik s dari sampel yang melanggar syarat aritmetika. [S-1]</p>
</details>
<details>
<summary><h3>C. Logaritma Diskret pada Grup Kurva Eliptik (ECDLP)</h3></summary>
<p><strong>Catatan:</strong> Pada ECDLP, pangkat diganti perkalian skalar titik dalam grup Abel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pindahkan kerangka Shor ke grup titik kurva eliptik untuk mencari s dari sP=Q. [S-1] [S-6]</p>
<h4>Poin bahasan</h4><p>Titik kurva eliptik di medan berhingga, termasuk titik identitas, membentuk grup Abel. sP berarti menjumlahkan P sebanyak s kali. Algoritma memakai fungsi dua variabel (a,b)↦aP+bQ. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>ECDLP mencari s modulo orde P dengan Q=sP. Koordinat afin memakai pasangan (x,y); koordinat proyektif memakai beberapa komponen untuk menghindari pembagian medan berulang. Keduanya mewakili titik sama setelah normalisasi tepat. [S-1] [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Q=sP, F(a,b)=aP+bQ bergantung pada a+sb modulo orde P. Sirkuit menghitung penjumlahan titik secara reversibel dan koheren, lalu melakukan sampling Fourier untuk memperoleh relasi yang menyelesaikan s. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Jika P berorde 19 dan Q=7P, untuk a=4,b=3 diperoleh aP+bQ=(4+3·7)P=25P=6P karena 25 ≡ 6 mod 19. Latihan: cari indeks lain yang menghasilkan titik sama melalui relasi periodik. [S-1]</p>
<h4>Batas Cakupan</h4><p>Perbandingan koordinat afin dan proyektif bersifat konseptual. Rumus penjumlahan untuk identitas, titik berlawanan, dan titik gandaan khusus serta optimasi lapangan tidak diturunkan. [S-1] [S-6]</p>
<h4>Keterkaitan</h4><p>ECDLP mempertahankan periodisitas subbab A dan dua register subbab B, tetapi biaya dominan beralih ke aritmetika medan dan penjumlahan titik koheren yang dapat dibalikkan. [S-1] [S-6]</p>
<h4>Kesalahan umum</h4><p>Jangan menulis sP sebagai perkalian koordinat biasa: itu operasi grup berulang. Koordinat proyektif juga tidak menjadikan setiap tripel titik afin berbeda. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>D. Perbandingan Kebutuhan Qubit: RSA-2048 versus ECC-256</h3></summary>
<p><strong>Catatan:</strong> Parameter ECC yang lebih kecil tidak menetapkan biaya fisik tanpa model sirkuit dan koreksi kesalahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan skala qubit logis bagi Shor pada RSA-2048 dan ECDLP 256 bit, dengan membedakan qubit logis dari fisik. [S-6]</p>
<h4>Poin bahasan</h4><p>Estimasi ilustratif: ECC-256 sekitar 2330 qubit logis; RSA-2048 berorde 4096 atau lebih. Perbedaan parameter 256 bit dan 2048 bit berkaitan dengan operasi aritmetika berbeda; panjang kunci saja tidak menentukan rasio biaya. [S-6] [S-1]</p>
<h4>Definisi &amp; notasi</h4><p>Qubit logis ialah unit informasi kuantum yang dilindungi koreksi kesalahan; qubit fisik ialah perangkat keras untuk mewujudkannya. RSA-2048 merujuk modulus 2048 bit, ECC-256 parameter kurva sekitar 256 bit. [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi menghitung register data, ancilla, dan aritmetika reversibel pada sirkuit terpilih. Konversi qubit logis ke fisik memerlukan asumsi kode koreksi, galat gerbang, laju siklus, dan arsitektur. Estimasi RSA Gidney–Ekerå menyatakan skenario fisik spesifik, bukan aturan universal. [S-6]</p>
<h4>Contoh &amp; latihan</h4><p>ECC-256 memakai sekitar 2330 qubit logis; RSA-2048 memerlukan 4096+ pada taksiran ini. Latihan: hitung rasio nominal 4096/2330 ≈ 1,76 dan jelaskan mengapa bukan prediksi waktu serangan atau rasio qubit fisik. [S-6]</p>
<h4>Batas Cakupan</h4><p>Angka ilustratif bergantung pada sirkuit dan konvensi penghitungan; bukan batas bawah universal atau estimasi perangkat keras tanpa parameter galat dan kode koreksi. [S-6]</p>
<h4>Keterkaitan</h4><p>Perbandingan ini menunjukkan konsekuensi perluasan Shor ke ECDLP dan mengantar estimasi sumber daya fisik toleran-salah pada Bab 8. [S-6]</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut 2330 atau 4096+ sebagai qubit fisik, atau menganggap kunci ECC yang lebih pendek membuktikan biaya serangan turun sebanding dengan panjang kunci. [S-6]</p>
</details>
<details>
<summary><h3>E. Keterbatasan Algoritma Shor terhadap Masalah Subgrup Non-Abelian</h3></summary>
<p><strong>Catatan:</strong> Keberhasilan Fourier pada struktur Abel tidak otomatis berlaku pada grup non-Abelian, yang representasinya lebih rumit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan DLP pada grup Abel dari masalah seperti isomorfisme graf, terkait grup simetrik S_n, yang tidak langsung memperoleh algoritma polinomial dari Shor. [S-7]</p>
<h4>Poin bahasan</h4><p>Pada grup non-Abelian, urutan perkalian berpengaruh dan Fourier memakai representasi irreduksibel, termasuk matriks berdimensi lebih dari satu. Pada keluarga seperti S_n, representasi berdimensi tinggi menyulitkan ekstraksi informasi Fourier. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>S_n memuat semua permutasi n objek dan berukuran n!. Representasi memetakan elemen grup ke transformasi linear; dimensinya dapat meningkat tajam, tidak seperti karakter satu dimensi yang cukup untuk banyak analisis Fourier Abel. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam HSP, fungsi konstan pada koset menyimpan subgrup tersembunyi. Pada grup non-Abel, pengukuran Fourier tidak langsung memberi relasi skalar seperti d+sc ≡ 0 mod r; algoritma perlu mengolah label representasi dan informasi matriksnya. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>S_3 memiliki enam permutasi dan representasi irreduksibel berdimensi 1, 1, dan 2. Latihan: bandingkan 1²+1²+2²=6 dengan ukuran grup, lalu jelaskan mengapa ini belum menyelesaikan isomorfisme graf untuk n besar. [S-7]</p>
<h4>Batas Cakupan</h4><p>Bagian ini menguraikan hambatan konseptual, bukan membuktikan mustahilnya algoritma kuantum polinomial untuk isomorfisme graf atau seluruh HSP non-Abelian. [S-7]</p>
<h4>Keterkaitan</h4><p>Subbab F memakai HSP sebagai bahasa pemersatu; efisiensi tetap bergantung pada struktur grup dan cara informasi koset muncul dalam pengukuran. [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan simpulkan setiap masalah yang dapat ditulis sebagai HSP otomatis memiliki algoritma kuantum efisien. Fourier saja tidak menjamin sampel dapat ditafsirkan efisien. [S-7]</p>
</details>
<details>
<summary><h3>F. Pengantar Masalah Subgrup Tersembunyi (HSP) sebagai Payung Umum</h3></summary>
<p><strong>Catatan:</strong> HSP merangkum periodisitas lintas algoritma, tetapi struktur grup menentukan informasi yang dapat diekstrak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Perkenalkan HSP sebagai kerangka penghubung faktorisasi, logaritma diskret, dan algoritma kuantum lain melalui fungsi yang menyembunyikan subgrup. [S-1] [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk grup Abel berhingga G dan H≤G, oracle HSP memberi nilai sama pada setiap koset g+H dan nilai berbeda pada koset berbeda. Superposisi dan pengukuran keluaran menghasilkan keadaan koset seragam untuk dianalisis dengan Fourier. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>H≤G berarti H subgrup G. Dalam notasi aditif, f(g+h)=f(g) untuk h∈H; pemisahan koset berarti f(g₁)=f(g₂) tepat bila keduanya pada koset sama. Keadaan koset: |g+H⟩=|H|^−1/2∑_{h∈H}|g+h⟩. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi G, hitung f koheren, ukur keluaran untuk memproyeksikan masukan ke koset seragam, terapkan Fourier, lalu kumpulkan sampel untuk mengidentifikasi H. Shor memakai strategi ini pada grup Abel. [S-1] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Pada Simon, G=Z₂ⁿ dan masukan x,y memberi keluaran sama bila x⊕y=s atau 0; sampel Fourier memenuhi z·s=0 mod 2. Deutsch–Jozsa menguji fungsi Boolean konstan atau seimbang dengan interferensi satu langkah, tetapi bukan contoh HSP standar dengan struktur koset tersembunyi yang sama persis. Latihan: untuk n=3 dan s=101₂, verifikasi z=010₂ memenuhi z·s=0 mod 2. [S-7]</p>
<h4>Batas Cakupan</h4><p>Fokus pada grup Abel berhingga dan koset. Varian non-Abel memerlukan representasi lebih kaya; kompleksitas oracle dan jumlah sampel bergantung pada masalah. [S-7]</p>
<h4>Keterkaitan</h4><p>HSP merangkum periodisitas DLP pada subbab A–B dan menunjukkan ECDLP mengikuti pola Abel; batas non-Abel pada subbab E membatasi generalisasi. [S-1] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan Deutsch–Jozsa dengan pemecah HSP. Syarat f(g+h)=f(g) saja tidak menjamin identifikasi H tanpa asumsi bahwa f membedakan koset berlainan. [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Estimasi Sumber Daya Fisik Shor pada Komputer Kuantum Toleran-Salah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kebutuhan algoritmik Shor menjadi estimasi perangkat keras toleran-salah melalui surface code, pabrik keadaan ajaib, dan analisis Gidney–Ekerå untuk RSA-2048. Sekitar 20 juta qubit fisik dan delapan jam adalah hasil rancangan bersyarat, bukan mesin yang telah dibangun atau jaminan waktu universal. NISQ dibahas hanya untuk faktorisasi kecil; kompilasi khusus bukan Shor yang dapat diskalakan.</p>
<details>
<summary><h3>A. Arsitektur Surface Code dan Hubungan Jarak Kode d terhadap Error</h3></summary>
<p><strong>Catatan:</strong> Jarak kode menekan galat logis dengan ongkos kisi dan siklus koreksi yang lebih besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Estimasi RSA menghitung qubit logis beserta qubit fisik pelindungnya; jarak d mengendalikan galat logis. Ambang toleransi bukan galat aktual: di bawah ambang, kode lebih besar dapat menekan galat, tetapi tidak menghapusnya [S-6], [S-7].</p>
<h4>Poin bahasan</h4><p>Surface code memakai kisi dan pengukuran sindrom berulang; satu qubit logis memerlukan kira-kira d² qubit fisik, dengan konstanta bergantung pada tata letak dan operasi. Gunakan p = 10⁻³ sebagai model perkiraan, bukan ambang universal; jarak ganjil lazim dipilih agar konstruksi kode dan batas galat konsisten [S-6], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>p ialah peluang galat fisik per operasi relevan, d jarak kode, dan p_L peluang galat logis per siklus. Rumus p_L ≈ 0,1 (100p)^((d+1)/2) ialah perkiraan, bukan hukum eksak: untuk p = 10⁻³, 100p = 0,1; d = 15 memberi p_L ≈ 0,1 × 0,1⁸ = 10⁻⁹ per siklus [S-6].</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan p dan d ke p_L ≈ 0,1 (100p)^((d+1)/2), lalu bandingkan dengan anggaran galat komputasi. Untuk M kesempatan galat logis yang kecil dan kira-kira independen, peluang sedikitnya satu kegagalan dihampiri M p_L; pilih d sesuai risiko kumulatif dan hitung qubit fisik dari geometri kode [S-6].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p = 10⁻³ dan d = 15, p_L = 10⁻⁹. Pada 10⁸ kesempatan galat logis sebanding, union bound memberi batas kasar 10⁻¹ bagi peluang kegagalan; latihan: ulangi pada d = 17 dan timbang penurunan galat terhadap luas kisi serta siklus koreksi [S-6].</p>
<h4>Batas Cakupan</h4><p>Rumus p_L ialah model ringkas, bukan pengganti simulasi decoder, model galat perangkat, atau analisis terpisah gerbang dan pengukuran. Ambang bergantung pada kode, decoder, konektivitas, dan noise; p = 10⁻³ tidak membuktikan semua galat fisik berada pada tingkat itu [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Jarak kode menjadi masukan estimasi ruang-waktu pabrik keadaan ajaib di B dan kebutuhan RSA-2048 di C. Bab 7 memberi konteks algoritmik Shor; bab ini mengubah kebutuhan logis menjadi estimasi fisik [S-1], [S-6].</p>
<h4>Kesalahan umum</h4><p>Jangan menafsirkan d sebagai jumlah qubit logis atau menyamakan p_L dengan p. Jangan menerapkan rumus di luar asumsi model atau menyebut p “di bawah ambang” tanpa menyatakan noise dan kode [S-6], [S-7].</p>
</details>
<details>
<summary><h3>B. Pabrik Distilasi Keadaan Ajaib (Magic State Factories)</h3></summary>
<p><strong>Catatan:</strong> Pabrik menentukan apakah pasokan gerbang non-Clifford mengimbangi laju konsumsinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Surface code tidak otomatis menyediakan gerbang non-Clifford berakurasi tinggi; distilasi memasok keadaan untuk operasi T atau CCZ. Kapasitas pabrik menentukan waktu jalan dan luas perangkat, bukan sekadar jumlah gerbang [S-6], [S-7].</p>
<h4>Poin bahasan</h4><p>Gerbang Clifford relatif langsung dalam kerangka kode, sedangkan non-Clifford memerlukan keadaan khusus. Distilasi membersihkan keadaan masukan berisik dengan biaya qubit dan siklus surface code; pabrik paralel menaikkan throughput sekaligus jejak fisik dan kebutuhan kendali [S-6], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>T ialah gerbang π/8 non-Clifford; CCZ ialah gerbang terkendali-terkendali-Z. Throughput dapat dinyatakan sebagai keadaan CCZ siap pakai per siklus surface code; biaya ruang-waktu CCZ ialah hasil kali ruang dan lama produksi atau konsumsi, bergantung pada rancangan dan asumsi galat [S-6].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N_CCZ keadaan dan satu pabrik berkapasitas r_CCZ per siklus, waktu pasokan ideal sekurang-kurangnya N_CCZ/r_CCZ siklus sebelum latensi dan penjadwalan. Tentukan throughput, jumlah pabrik paralel, lalu tambahkan ruang pabrik ke ruang data dan pastikan galat keluaran sesuai anggaran algoritme [S-6].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 12.000 keadaan CCZ dan pabrik yang memasok 3 keadaan per 10 siklus kode, produksi memerlukan sedikitnya 40.000 siklus jika latensi lain diabaikan. Latihan: hitung dampak penggandaan pabrik pada waktu pasokan dan jejak ruang; waktu Shor keseluruhan tidak otomatis terbelah dua [S-6].</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan rancangan universal, keluaran pabrik untuk semua noise, atau biaya implementasi T dan CCZ yang selalu identik. Perbandingan kuantitatif harus memakai rancangan pabrik dan konvensi siklus yang sama [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Kebutuhan non-Clifford menghubungkan biaya gerbang algoritmik dengan sumber daya fisik. Anggaran pabrik masuk ke volume ruang-waktu RSA-2048 di C; jumlah qubit tidak dapat dihitung hanya dari register logis [S-6].</p>
<h4>Kesalahan umum</h4><p>Jangan samakan jumlah keadaan ajaib dengan jumlah pabrik atau nyatakan throughput tanpa satuan siklus kode. Mengabaikan keluaran berisik, kegagalan distilasi, dan penyimpanan keadaan siap pakai mengoptimistiskan waktu serta luas perangkat [S-6].</p>
</details>
<details>
<summary><h3>C. Analisis Volume Ruang-Waktu Gidney-Ekerå (2021) untuk RSA-2048</h3></summary>
<p><strong>Catatan:</strong> Sekitar 20 juta qubit fisik dan delapan jam merangkum rancangan toleran-salah tertentu, bukan perkiraan universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Estimasi Gidney–Ekerå memasangkan sumber daya ruang dan waktu untuk memfaktor RSA-2048; ini bukan sekadar klaim kompleksitas polinomial Shor. Bedakan keuntungan algoritmik dari rincian rekayasa yang menentukan jadwal [S-1], [S-6].</p>
<h4>Poin bahasan</h4><p>Skenario yang dilaporkan memakai sekitar 20 juta qubit fisik bising dan waktu sekitar delapan jam. Optimasi aritmetika modular dan exponentiation coset menurunkan volume ruang-waktu sekitar 100× dibanding pendekatan pembanding, tetapi bukan berarti qubit dan waktu masing-masing turun 100× [S-6].</p>
<h4>Definisi &amp; notasi</h4><p>RSA-2048 memakai modulus publik sepanjang 2.048 bit. Volume ruang-waktu dapat berupa qubit fisik dikalikan siklus atau durasi komputasi; nyatakan satuannya. Exponentiation coset ialah teknik representasi dan komputasi aritmetika modular dalam rancangan itu, dengan hasil yang bergantung pada asumsi perangkat dan kode [S-6].</p>
<h4>Rumus &amp; prosedur</h4><p>Catat Q, T, d, waktu siklus, dan asumsi galat; hitung Q × T hanya dengan satuan konsisten. Bandingkan volume rancangan dasar dan teroptimasi, laporkan Q dan T terpisah, lalu periksa register data, pabrik keadaan ajaib, dan jadwal operasi [S-6].</p>
<h4>Contoh &amp; latihan</h4><p>Titik acuan ialah sekitar 20.000.000 qubit fisik dan 8 jam; produknya 160.000.000 qubit-jam. Ini ukuran ilustratif, bukan pengganti volume dalam siklus kode pada analisis teknis; pengurangan volume 100× tidak berarti waktu turun 100× jika jumlah qubit juga berubah [S-6].</p>
<h4>Batas Cakupan</h4><p>Angka tersebut bukan hasil eksperimen RSA-2048 atau kebutuhan universal semua arsitektur. Galat fisik, siklus, decoder, rancangan pabrik, dan pemetaan algoritme dapat mengubah estimasi; bacalah sebagai analisis rekayasa dengan asumsi sumber [S-6].</p>
<h4>Keterkaitan</h4><p>A menjelaskan biaya koreksi galat dan B sumber daya non-Clifford. D membahas sensitivitas waktu siklus; implikasi keamanan dan migrasi kriptografi diteruskan pada Bab 9 [S-6].</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut 20 juta sebagai qubit logis, delapan jam sebagai waktu universal, atau pengurangan volume 100× sebagai pengurangan sama pada tiap komponen. Keberhasilan asimtotik Shor tidak berarti perangkat fisiknya telah tersedia [S-1], [S-6].</p>
</details>
<details>
<summary><h3>D. Sensitivitas Estimasi terhadap Waktu Siklus Gerbang dan Error Fisik</h3></summary>
<p><strong>Catatan:</strong> Siklus lebih panjang memperlama eksekusi tanpa mengubah operasi logis; galat fisik dapat mengubah jarak kode dan jumlah qubit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan pengaruh waktu siklus dan galat fisik; satu angka waktu gerbang tidak cukup untuk menilai arsitektur. Gunakan 1 μs untuk superkonduktor dan 100 μs untuk ion sebagai skenario ilustratif yang bergantung pada implementasi [S-6].</p>
<h4>Poin bahasan</h4><p>Dengan jumlah siklus dan jadwal tetap, durasi berbanding lurus dengan lama siklus: 1 μs versus 100 μs memberi faktor 100. Waktu gerbang fisik saja tidak menentukan siklus kode, paralelisme, pengukuran, atau komunikasi; galat fisik memengaruhi d dan kebutuhan qubit [S-6].</p>
<h4>Definisi &amp; notasi</h4><p>T_total ialah waktu komputasi, N_cyc jumlah siklus kode, τ_cyc lama satu siklus, dan Q_phys kebutuhan qubit fisik. Model sederhana memberi T_total ≈ N_cyc τ_cyc; rasio τ_cyc = 1 μs terhadap 100 μs memberi durasi 1:100 hanya jika N_cyc dan penjadwalan setara [S-6].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap skenario, tentukan p, d, τ_cyc, N_cyc, throughput pabrik, dan Q_phys. Kalikan siklus lintasan kritis dengan τ_cyc, periksa waktu tambahan untuk keadaan ajaib dan operasi lain, lalu ubah p dan hitung ulang d melalui model galat [S-6].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 10⁹ siklus kode, 1 μs memberi 10³ detik; 100 μs memberi 10⁵ detik, kira-kira 16,7 menit dan 27,8 jam. Ini skala sederhana, bukan prediksi RSA-2048; jadwal nyata mencakup paralelisme, latensi, keadaan ajaib, dan batas sumber daya. Latihan: sebutkan dua penyebab penyimpangan dari rasio 100 [S-6].</p>
<h4>Batas Cakupan</h4><p>1 μs dan 100 μs ialah skenario, bukan nilai pasti semua mesin superkonduktor atau ion. Model tidak mencakup seluruh perbedaan konektivitas, fidelitas, pengukuran, dan kendali; waktu siklus saja tidak menentukan jumlah qubit [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Analisis ini melengkapi estimasi RSA-2048 di C dengan memisahkan durasi dan kapasitas. p dan d terkait dengan surface code di A, sedangkan pasokan non-Clifford menghubungkannya dengan B [S-6].</p>
<h4>Kesalahan umum</h4><p>Jangan samakan waktu gerbang satu qubit dengan siklus surface code atau simpulkan siklus lebih cepat selalu mengurangi qubit. Jika p berubah, hitung ulang d terhadap target galat logis [S-6].</p>
</details>
<details>
<summary><h3>E. Keterbatasan Eksperimen NISQ Faktorisasi Bilangan Kecil (N=15, 21)</h3></summary>
<p><strong>Catatan:</strong> Faktorisasi kecil pada NISQ menunjukkan operasi kuantum yang dapat dijalankan, bukan skala sumber daya Shor untuk RSA-2048.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan demonstrasi N = 15 atau N = 21 dari Shor umum yang toleran-salah dan skalabel. Nilai kompilasi khusus, dekoherensi, dan noise gerbang dua-qubit saat menafsirkan eksperimen [S-6], [S-7].</p>
<h4>Poin bahasan</h4><p>Bilangan kecil memungkinkan penyederhanaan sirkuit dengan struktur aritmetika yang diketahui; demonstrasi dapat menunjukkan sebagian prosedur kuantum tanpa rangkaian umum untuk modulus kriptografis. NISQ tanpa koreksi galat skala penuh berbeda dari estimasi toleran-salah yang mencakup redundansi kode dan pabrik keadaan ajaib; noise dua-qubit dan dekoherensi membatasi kedalaman [S-6], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>N ialah bilangan yang difaktorkan; N = 15 dan N = 21 adalah contoh kecil. NISQ ialah perangkat kuantum skala menengah bising tanpa koreksi galat toleran-salah penuh; dekoherensi ialah hilangnya koherensi akibat interaksi lingkungan, sedangkan noise dua-qubit terkait operasi pasangan qubit dan dapat terakumulasi [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam Shor, pilih a yang relatif prima terhadap N, cari periode fungsi modular, lalu gunakan informasi periode untuk memperoleh faktor jika syarat terpenuhi. Pada demonstrasi kecil, periksa apakah sirkuit menjalankan langkah umum atau dekomposisi khusus yang memakai pengetahuan tentang N; catat kedalaman, gerbang dua-qubit, waktu koherensi, dan ekstraksi faktor [S-1], [S-6], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Faktor N = 15 adalah 3 × 5; N = 21 adalah 3 × 7. Latihan: daftar informasi yang diketahui saat merancang sirkuit khusus, lalu bandingkan dengan algoritme bermodulus umum; mengetahui faktor jawaban saat evaluasi merusak klaim penemuan independen [S-1], [S-7].</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menilai setiap demonstrasi atau menafikan nilai ilmiah sirkuit kecil khusus. Namun, keberhasilan pada N kecil—terutama dengan kompilasi yang memakai struktur diketahui—tidak menetapkan skalabilitas qubit, kedalaman, atau galat hingga RSA-2048 [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Demonstrasi NISQ menguji komponen kecil; estimasi toleran-salah memodelkan sumber daya sasaran kriptografis besar. Implikasi Shor dan migrasi pasca-kuantum dibahas pada Bab 9 [S-6], [S-8].</p>
<h4>Kesalahan umum</h4><p>Jangan simpulkan faktorisasi N = 15 atau N = 21 membuktikan kemampuan memfaktor RSA-2048. Jangan abaikan kompilasi khusus, samakan noise dua-qubit dengan noise satu-qubit, atau anggap faktor yang dipakai dalam desain sebagai hasil temuan algoritme [S-1], [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Implikasi Kriptografi Algoritma Shor dan Migrasi Pasca-Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan Shor dan estimasi sumber daya Bab 8 dengan risiko kunci publik, migrasi, dan standar pasca-kuantum NIST 2024. Cakupan meliputi RSA, Diffie–Hellman, ECDSA, HNDL, ML-KEM, ML-DSA, SLH-DSA, serta penerapan hibrida TLS dan PKI; bukan rancangan protokol baru atau klaim ketersediaan komputer kuantum kriptografis. Bab 10 membahas percepatan pencarian tak terstruktur oleh Grover.</p>
<details>
<summary><h3>A. Kerentanan Skema Kunci Publik RSA, Diffie-Hellman, dan ECDSA</h3></summary>
<p><strong>Catatan:</strong> Ancaman kuantum pada ketiga skema berasal dari reduksi masalah kunci publik ke faktorisasi atau logaritma diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan bahwa RSA, Diffie–Hellman (DH), dan ECDSA klasik tidak tahan terhadap komputer kuantum toleran-salah berskala memadai: Shor menyelesaikan faktorisasi dan logaritma diskret dalam waktu polinomial, bukan dengan percepatan kuadrat [S-1].</p>
<h4>Poin bahasan</h4><p>RSA-2048 bergantung pada sulitnya memfaktorkan modulus 2048 bit; DH-2048 pada logaritma diskret grup; ECC P-256 dan ECDSA pada logaritma diskret kurva eliptik. Estimasi Gidney–Ekerå untuk RSA-2048 bergantung pada model perangkat dan asumsi koreksi galat, bukan bukti serangan praktis [S-1] [S-6].</p>
<h4>Definisi &amp; notasi</h4><p>RSA-2048 menyatakan modulus 2048 bit; DH-2048 menamai parameter DH berukuran 2048 bit, bukan kekuatan identik semua implementasi; ECC P-256 memakai parameter medan 256 bit. “Polinomial” menyatakan pertumbuhan biaya Shor terhadap ukuran masukan; keamanan klasik dinilai dari biaya serangan terbaik dalam model klasik [S-1] [S-6].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk RSA, Shor mencari faktor prima p dan q dari N = pq; penyerang menghitung φ(N) = (p − 1)(q − 1) untuk memperoleh kunci privat. Untuk DH dan ECDSA, Shor mencari logaritma diskret, yakni x dari gˣ = h atau skalar privat dari Q = xG; bedakan kompleksitas asimtotik dari estimasi sumber daya fisik [S-1].</p>
<h4>Contoh &amp; latihan</h4><p>Klasifikasikan RSA-2048 sebagai faktorisasi, DH-2048 sebagai logaritma diskret grup, dan ECDSA pada ECC P-256 sebagai logaritma diskret kurva eliptik; sebutkan rahasia yang dicari. Jelaskan mengapa “20 juta qubit bising dalam 8 jam” dari Gidney–Ekerå merupakan estimasi bersyarat, bukan tenggat universal [S-1] [S-6].</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas konsekuensi algoritmik, bukan kerentanan perangkat lunak, side-channel, atau waktu hadirnya komputer kuantum relevan. Kompleksitas polinomial tidak menetapkan biaya fisik, tingkat galat, ataupun kelayakan operasional [S-1] [S-6].</p>
<h4>Keterkaitan</h4><p>Shor memberi alasan matematis menilai ulang algoritma kunci publik; Bab 8 memberi konteks sumber daya fisik, sedangkan Subbab B menghubungkan ancaman dengan umur data dan tenggat migrasi [S-1] [S-6].</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut Shor sebagai algoritma kuadrat untuk faktorisasi: percepatan kuadrat terkait pencarian Grover, sedangkan Shor menyelesaikan faktorisasi dan logaritma diskret dalam waktu polinomial kuantum. Panjang kunci 2048 bit bukan jumlah qubit yang diperlukan [S-1] [S-2] [S-3].</p>
</details>
<details>
<summary><h3>B. Model Ancaman Panen-Sekarang Dekripsi-Nanti (HNDL)</h3></summary>
<p><strong>Catatan:</strong> Risiko HNDL ditentukan oleh umur rahasia, waktu menuju kemampuan dekripsi, dan durasi migrasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Nilai paparan data yang direkam sekarang dan mungkin didekripsi kelak jika komputer kuantum mampu mematahkan pertukaran kunci klasik [S-8].</p>
<h4>Poin bahasan</h4><p>Bandingkan masa simpan rahasia, umur nilai data, dan tenggat migrasi. Risiko muncul sebelum komputer kuantum tersedia karena ciphertext yang disimpan kini dapat dimanfaatkan kelak, terutama bila kerahasiaan data melampaui masa transisi [S-8].</p>
<h4>Definisi &amp; notasi</h4><p>HNDL (“panen-sekarang, dekripsi-nanti”) ialah pengumpulan ciphertext kini untuk memperoleh plaintext saat pemecahan kunci tersedia. Misalkan X waktu sampai kemampuan kuantum relevan, Y waktu migrasi, dan Z umur kerahasiaan data; uji Mosca X + Y ≥ Z menandakan risiko yang perlu ditangani, dengan semua waktu dihitung dari titik awal sama [S-8].</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan X, Y, Z dalam satuan konsisten; hitung W = X + Y − Z dan prioritaskan aset dengan W ≤ 0 atau mendekati nol. Jika X = 8 tahun, Y = 5 tahun, Z = 20 tahun, maka X + Y = 13 tahun < Z; kurangi paparan karena migrasi tak mendahului berakhirnya umur rahasia [S-8].</p>
<h4>Contoh &amp; latihan</h4><p>Arsip diplomatik harus rahasia 18 tahun; kemampuan kuantum relevan diperkirakan 10 tahun lagi dan migrasi memerlukan 6 tahun. Hitung X + Y = 16 tahun, bandingkan dengan Z = 18 tahun, lalu urutkan inventarisasi, pengurangan pengumpulan ciphertext, dan penggantian protokol menurut risiko [S-8].</p>
<h4>Batas Cakupan</h4><p>Ketaksamaan ini alat penyaringan, bukan prediksi tanggal hadirnya komputer kuantum atau probabilitas serangan. Perbarui penilaian saat asumsi umur data, jadwal migrasi, atau estimasi ancaman berubah [S-8].</p>
<h4>Keterkaitan</h4><p>HNDL mengubah ancaman Shor terhadap kunci publik menjadi keputusan berjangka; Subbab C–E membahas standar dan transisi untuk mengurangi jendela paparan [S-1] [S-8].</p>
<h4>Kesalahan umum</h4><p>Jangan menilai HNDL hanya dari perkiraan waktu komputer kuantum: penggantian sertifikat, perangkat, protokol, dan sistem lama turut menentukan Y. Nilai Z berbeda antara kontrak dagang, arsip medis, dan arsip diplomatik [S-8].</p>
</details>
<details>
<summary><h3>C. Standar NIST FIPS 203 (ML-KEM) untuk Enkapsulasi Kunci</h3></summary>
<p><strong>Catatan:</strong> ML-KEM mengganti pembentukan rahasia bersama, bukan mengenkripsi langsung seluruh berkas aplikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenalkan FIPS 203, standar NIST untuk ML-KEM berbasis kisi modul, yang membentuk rahasia bersama melalui enkapsulasi dan dekapsulasi [S-8].</p>
<h4>Poin bahasan</h4><p>ML-KEM berasal dari CRYSTALS-Kyber dengan parameter ML-KEM-512, ML-KEM-768, ML-KEM-1024; angka tersebut kategori parameter, bukan ukuran kunci bit. Ukuran kunci publik dan ciphertext: ML-KEM-512 800 dan 768 byte; ML-KEM-768 1184 dan 1088 byte; ML-KEM-1024 1568 dan 1568 byte [S-8].</p>
<h4>Definisi &amp; notasi</h4><p>ML-KEM berarti Module-Lattice-Based Key-Encapsulation Mechanism; MLWE ialah masalah pembelajaran dengan galat pada kisi modul yang menjadi landasan keamanan. Kunci publik dipakai untuk enkapsulasi, ciphertext KEM dikirim ke penerima, dan rahasia hasil dekapsulasi menjadi bahan kunci simetris protokol berikutnya [S-8].</p>
<h4>Rumus &amp; prosedur</h4><p>Penerima menjalankan KeyGen untuk memperoleh kunci publik ek dan kunci rahasia dk; pengirim menjalankan Encaps(ek) untuk memperoleh ciphertext c dan rahasia K; penerima menjalankan Decaps(dk, c) untuk memulihkan rahasia yang cocok. Ukur ek dan c terpisah: ML-KEM-768 membawa 1184 + 1088 = 2272 byte, di luar sertifikat, metadata, dan overhead protokol [S-8].</p>
<h4>Contoh &amp; latihan</h4><p>Jumlah kunci publik dan ciphertext ialah 1568 byte untuk ML-KEM-512, 2272 byte untuk ML-KEM-768, dan 3136 byte untuk ML-KEM-1024. Jelaskan mengapa ukuran saja tak cukup memilih parameter tanpa mempertimbangkan keamanan, profil protokol, dan batas implementasi [S-8].</p>
<h4>Batas Cakupan</h4><p>FIPS 203 menetapkan ML-KEM untuk pembentukan kunci, bukan tanda tangan atau enkripsi berkas besar. Ukuran tersebut hanya mencakup kunci publik dan ciphertext, bukan sertifikat atau seluruh pesan jabat tangan [S-8].</p>
<h4>Keterkaitan</h4><p>ML-KEM dapat mengganti komponen pertukaran kunci klasik yang rentan terhadap Shor; Subbab E membahas transisi protokol dan Subbab D autentikasi tanda tangan [S-1] [S-8].</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut ML-KEM enkripsi simetris atau menganggap MLWE bukti keamanan tanpa asumsi. Angka 768 pada ML-KEM-768 bukan ukuran ciphertext: ciphertext-nya 1088 byte [S-8].</p>
</details>
<details>
<summary><h3>D. Standar NIST FIPS 204 (ML-DSA) dan FIPS 205 (SLH-DSA)</h3></summary>
<p><strong>Catatan:</strong> Kedua standar tanda tangan berbeda dalam landasan matematis, ukuran, dan profil implementasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan ML-DSA berbasis kisi dari SLH-DSA berbasis fungsi hash; keduanya standar tanda tangan pasca-kuantum NIST yang disahkan pada 2024 [S-8].</p>
<h4>Poin bahasan</h4><p>ML-DSA berasal dari CRYSTALS-Dilithium dengan parameter ML-DSA-44, ML-DSA-65, ML-DSA-87. Ukuran tanda tangan berturut-turut 2420, 3309, 4627 byte dan kunci publik 1312, 1952, 2592 byte; SLH-DSA berasal dari SPHINCS+ dan memakai konstruksi hash stateless, dengan ukuran tanda tangan bergantung pada parameter standar [S-8].</p>
<h4>Definisi &amp; notasi</h4><p>ML-DSA berarti Module-Lattice-Based Digital Signature Algorithm; SLH-DSA berarti Stateless Hash-Based Digital Signature Algorithm. “Stateless” berarti penandatangan tak perlu menjaga dan memperbarui keadaan rahasia tiap kali menandatangani, berbeda dari skema hash berbasis keadaan yang berisiko bila keadaan dipakai ulang [S-8].</p>
<h4>Rumus &amp; prosedur</h4><p>Prosedur: KeyGen, Sign(sk, m) → σ, Verify(pk, m, σ) → hasil validasi. Verifier memeriksa hubungan m, pk, dan σ; ukuran pesan berbeda dari ukuran σ. Tanda tangan ML-DSA-65 berukuran 3309 byte dan kunci publiknya 1952 byte; sediakan ruang bagi keduanya serta enkapsulasi sertifikat [S-8].</p>
<h4>Contoh &amp; latihan</h4><p>1000 tanda tangan ML-DSA-44 memerlukan 1000 × 2420 = 2.420.000 byte tanpa kunci atau metadata; ML-DSA-87 memerlukan 4.627.000 byte. Jelaskan pertukaran ukuran tanda tangan, pemilihan parameter, dan kapasitas penyimpanan [S-8].</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini mencakup jenis konstruksi dan ukuran objek, bukan tolok ukur lintas perangkat atau rekomendasi parameter universal. Ketahanan bergantung pada parameter standar dan implementasi benar; “berbasis hash” tidak berarti tanda tangan selalu kecil [S-8].</p>
<h4>Keterkaitan</h4><p>ML-DSA dan SLH-DSA menangani autentikasi serta integritas, sedangkan ML-KEM pada Subbab C membentuk kunci. Keduanya relevan bagi rantai kepercayaan PKI dan transisi Subbab E [S-8].</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan tanda tangan dengan enkripsi atau menganggap ML-DSA-44/65/87 panjang kunci dalam bit. SLH-DSA bersifat stateless, sesuai namanya [S-8].</p>
</details>
<details>
<summary><h3>E. Strategi Penerapan Hibrida Klasik-Pasca-Kuantum pada TLS dan PKI</h3></summary>
<p><strong>Catatan:</strong> Migrasi yang dapat diaudit memerlukan interoperabilitas teruji dan jalur pemulihan bila komponen belum siap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Susun transisi bertahap yang menggabungkan mekanisme klasik dan pasca-kuantum di TLS serta PKI, dengan kompatibilitas, validasi konfigurasi, dan kemampuan mengganti algoritma [S-8].</p>
<h4>Poin bahasan</h4><p>Contoh hibrida rahasia bersama: X25519 + ML-KEM-768; X25519 memberi komponen kurva eliptik klasik dan ML-KEM-768 komponen pasca-kuantum. Hibrida memerlukan aturan konsisten untuk penggabungan rahasia, negosiasi parameter, penanganan kegagalan, dan representasi pesan [S-8].</p>
<h4>Definisi &amp; notasi</h4><p>Hibrida menggabungkan kontribusi kunci klasik dan pasca-kuantum agar transisi tak bergantung pada satu keluarga algoritma. Agilitas kriptografi ialah kemampuan mengganti algoritma, parameter, format sertifikat, dan kebijakan tanpa membangun ulang seluruh layanan [S-8].</p>
<h4>Rumus &amp; prosedur</h4><p>Inventarisasi kriptografi dan dependensi; pilih profil hibrida yang didukung; uji negosiasi serta validasi sertifikat; ukur ukuran pesan dan kegagalan interoperabilitas; luncurkan bertahap dengan pemantauan dan prosedur penggantian parameter. Untuk ML-KEM-768, sediakan sedikitnya 1184 byte bagi kunci publik dan 1088 byte bagi ciphertext, di luar overhead TLS; periksa dukungan algoritma, batas ukuran objek, pembaruan firmware, dan kepatuhan HSM sebelum produksi [S-8].</p>
<h4>Contoh &amp; latihan</h4><p>Uji layanan TLS internal dengan X25519 + ML-KEM-768; catat negosiasi klien-server, ukuran jabat tangan, penanganan klien lama, dan hasil uji kunci pada HSM. Hentikan uji coba jika validasi sertifikat gagal atau interoperabilitas belum terpenuhi [S-8].</p>
<h4>Batas Cakupan</h4><p>X25519 + ML-KEM-768 ialah contoh transisi, bukan profil universal untuk setiap versi TLS atau produk. Ikuti spesifikasi dan implementasi terkait untuk pengodean, negosiasi, dan sertifikasi; FIPS 203–205 menetapkan algoritma, bukan seluruh desain TLS atau PKI [S-8].</p>
<h4>Keterkaitan</h4><p>Subbab A menjelaskan alasan mengganti kunci publik klasik, B menentukan urgensi menurut umur data, dan C–D menyediakan keluarga algoritma untuk rencana PKI serta TLS [S-1] [S-8].</p>
<h4>Kesalahan umum</h4><p>Penambahan ML-KEM tidak otomatis mengamankan TLS hibrida jika negosiasi atau penggabungan rahasia keliru. Uji perangkat lunak bukan validasi HSM; perhitungkan pula pertambahan ukuran pesan akibat sertifikat dan tanda tangan pasca-kuantum [S-8].</p>
</details>
</details>

<details><summary><h2>Bab 10: Fondasi Algoritma Grover: Pencarian Tak Terstruktur O(sqrt(N))</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pencarian kuantum untuk fungsi Boolean f:{0,1}ⁿ → {0,1} dengan tepat satu masukan bertanda, w, pada ruang N = 2ⁿ. Dibahas keadaan seragam, oracle fase, difusi, satu siklus iterasi, dan interferensi yang memberi kebutuhan kueri berorde √N. Diasumsikan oracle ideal dan satu solusi; banyak solusi, batas bawah, serta jumlah iterasi optimal dibahas kemudian. Prasyarat: Bab 9 tentang implikasi kriptografi Shor dan migrasi pasca-kuantum; lanjutan: Bab 11 tentang geometri dua dimensi dan iterasi optimal. [S-2] [S-7]</p>
<details><summary><h3>A. Perumusan Masalah Pencarian Basis Data Tak Terstruktur</h3></summary>
<p><strong>Catatan:</strong> Tanpa struktur tambahan, pencarian bergantung pada akses ke penanda biner, bukan urutan atau kedekatan nilai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Rumuskan pencarian satu masukan w dengan f(w)=1 dan f(x)=0 untuk x ≠ w. Percepatan yang dibahas mengukur biaya kueri oracle, bukan waktu seluruh sistem tanpa syarat. [S-2] [S-7]</p>
<h4>Poin bahasan</h4><p>Masukan n bit memberi N=2ⁿ kandidat. Jika posisi w seragam, pencarian klasik berurutan memerlukan sekitar N/2 pemeriksaan rata-rata dan hingga N pada kasus terburuk. [S-2]</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi f:{0,1}ⁿ → {0,1} memberi label 1 hanya pada w. Keadaan basis |x⟩ mewakili kandidat x, dengan x,w ∈ {0,1}ⁿ; satu solusi berarti ∑ₓ f(x)=1. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Kueri klasik memilih x, memperoleh bit f(x), lalu berhenti jika hasilnya 1. Algoritma kuantum dapat memakai superposisi, tetapi kompleksitas yang dibandingkan tetap jumlah kueri oracle. [S-2] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n=3, N=8 dan, misalnya, w=101. Latihan: tuliskan f untuk semua string selain 101 dan hitung pemeriksaan jika 101 berada di posisi keenam dalam urutan klasik. [S-2]</p>
<h4>Batas Cakupan</h4><p>Tidak diasumsikan daftar tersusun, indeks yang dapat dihitung, atau petunjuk untuk mengurangi kandidat; struktur semacam itu dapat mengubah biaya pencarian. [S-2] [S-7]</p>
<h4>Keterkaitan</h4><p>Fungsi f menjadi antarmuka oracle fase pada subbab C; N menentukan amplitudo awal dan skala iterasi berikutnya. [S-2] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan rata-rata klasik sekitar N/2 dengan batas terburuk N, atau anggap superposisi mengungkap seluruh f(x) lewat satu pengukuran. [S-2] [S-7]</p>
</details>
<details><summary><h3>B. Konstruksi Superposisi Awal Seragam dengan Transformasi Hadamard</h3></summary>
<p><strong>Catatan:</strong> Hadamard menyiapkan amplitudo sama dan sefase pada N kandidat, tanpa memilih kandidat istimewa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bangun amplitudo seragam untuk setiap string n-bit agar oracle memengaruhi kandidat bertanda tanpa seleksi awal. [S-2] [S-7]</p>
<h4>Poin bahasan</h4><p>Hadamard satu qubit memetakan |0⟩ ke (|0⟩+|1⟩)/√2. Penerapan pada n qubit menghasilkan 2ⁿ komponen, masing-masing beramplitudo positif 1/√N. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Nyatakan H^{⊗n} sebagai produk tensor n gerbang Hadamard dan |s⟩ = H^{⊗n}|0⟩ⁿ. Maka |s⟩=(1/√N)∑ₓ|x⟩; seragam fase berarti semua amplitudo real awal sefase. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Dari |0⟩ⁿ, terapkan H pada tiap register: H^{⊗n}|0⟩ⁿ=(1/√N)∑ₓ|x⟩. Normalisasi: N|1/√N|²=1. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n=2, N=4 dan |s⟩=(|00⟩+|01⟩+|10⟩+|11⟩)/2; sebelum oracle, peluang tiap hasil ukur 1/4. Latihan: verifikasi jumlah kuadrat amplitudo sama dengan satu. [S-7]</p>
<h4>Batas Cakupan</h4><p>Register diasumsikan dapat diinisialisasi pada |0⟩ⁿ dan Hadamard ideal; galat gerbang serta biaya perangkat keras tidak dihitung dalam analisis kueri abstrak. [S-7]</p>
<h4>Keterkaitan</h4><p>|s⟩ menjadi sumbu refleksi operator difusi U_s dan memberi amplitudo awal 1/√N pada w sebelum penandaan. [S-2] [S-7]</p>
<h4>Kesalahan umum</h4><p>Keseragaman peluang bukan alasan mengabaikan amplitudo: fase relatif sama memungkinkan interferensi terarah setelah oracle dan difusi. [S-7]</p>
</details>
<details><summary><h3>C. Oracle Fase U_w dan Teknik Phase Kickback dari Ancilla |−⟩</h3></summary>
<p><strong>Catatan:</strong> Penandaan fase mengubah tanda satu komponen tanpa mengubah besar amplitudo kandidat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan realisasi oracle Boolean yang memberi faktor −1 pada |w⟩, memasukkan informasi penanda ke fase relatif register pencarian. [S-2] [S-7]</p>
<h4>Poin bahasan</h4><p>Oracle bit-flip bekerja sebagai |x⟩|y⟩ → |x⟩|y ⊕ f(x)⟩. Dengan ancilla |−⟩=(|0⟩−|1⟩)/√2, pembalikan ancilla saat f(x)=1 menghasilkan phase kickback pada |x⟩. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Untuk satu solusi w, oracle fase register pencarian ialah U_w=I−2|w⟩⟨w|. Jadi U_w|w⟩=−|w⟩ dan U_w|x⟩=|x⟩ jika x ≠ w. [S-2] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan ancilla, U_f(|x⟩|−⟩)=|x⟩(−1)^{f(x)}|−⟩. Ancilla tetap |−⟩ dan hanya komponen bertanda pada register pencarian mendapat tanda negatif. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=4 dan w=10, (|00⟩+|01⟩+|10⟩+|11⟩)/2 menjadi (|00⟩+|01⟩−|10⟩+|11⟩)/2. Latihan: tunjukkan peluang tiap hasil ukur tetap 1/4 sesaat setelah oracle. [S-2] [S-7]</p>
<h4>Batas Cakupan</h4><p>U_w merangkum oracle satu solusi; biaya rangkaian implementasi f bergantung pada persoalan dan tidak otomatis tercakup dalam notasi satu kueri. [S-2] [S-7]</p>
<h4>Keterkaitan</h4><p>Perubahan tanda belum menaikkan peluang ukur. Difusi pada subbab D mengubah interferensi fase menjadi penguatan amplitudo |w⟩. [S-2] [S-7]</p>
<h4>Kesalahan umum</h4><p>Phase kickback bukan pembacaan f(x): tidak ada bit hasil yang diukur dan peluang kandidat belum berubah hanya karena tandanya dibalik. [S-7]</p>
</details>
<details><summary><h3>D. Operator Difusi Grover (Inversi terhadap Rata-Rata Amplitudo)</h3></summary>
<p><strong>Catatan:</strong> Difusi memantulkan amplitudo terhadap rata-rata, mengubah tanda negatif dari oracle menjadi amplitudo positif lebih besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Definisikan refleksi terhadap keadaan seragam dan hubungkan operatornya dengan Hadamard pada n qubit. [S-2] [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk amplitudo a_x dan rata-rata ā=(1/N)∑ₓa_x, difusi memberi a′_x=2ā−a_x. Operasi ini refleksi uniter dan mempertahankan norma. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>D=2|s⟩⟨s|−I dan U_s=H^{⊗n}(2|0⟩⟨0|−I)H^{⊗n}. Kesetaraan mengikuti |s⟩=H^{⊗n}|0⟩ⁿ dan sifat Hermitian serta uniter H^{⊗n} (H^{⊗n}† = H^{⊗n}). [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Matriks D pada basis komputasi: D_{xy}=2/N−δ_{xy}. Terapkan U_s setelah oracle; tiap amplitudo baru a′_x=2ā−a_x. [S-2] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Jika N=4, tiga amplitudo 1/2 dan amplitudo w −1/2, maka ā=1/4. Difusi memberi 0 bagi kandidat bukan w dan 1 bagi w. Latihan: hitung peluang ukur w. [S-7]</p>
<h4>Batas Cakupan</h4><p>Inversi terhadap rata-rata berlaku juga untuk amplitudo kompleks dengan rata-rata kompleks; penguatan satu solusi bergantung pada komposisi refleksi oracle dan keadaan awal. [S-7]</p>
<h4>Keterkaitan</h4><p>U_s ialah langkah kedua dalam G=U_sU_w; operator paling kanan U_w bekerja lebih dahulu. [S-2] [S-7]</p>
<h4>Kesalahan umum</h4><p>Operator 2|0⟩⟨0|−I memberi +1 pada |0⟩ dan −1 pada semua keadaan ortogonal, bukan membalik tanda semua basis. [S-7]</p>
</details>
<details><summary><h3>E. Siklus Iterasi Grover G = U_s U_w dan Evolusi Probabilitas</h3></summary>
<p><strong>Catatan:</strong> Iterasi menggabungkan penandaan dan difusi; keberhasilan tidak terus meningkat jika iterasi terlalu lama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Gabungkan dua refleksi menjadi siklus Grover dan hitung contoh empat kandidat yang mencapai peluang sukses satu setelah satu iterasi. [S-2] [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk G=U_sU_w, keadaan setelah k iterasi Gᵏ|s⟩. Dengan satu solusi, peluang w berosilasi; jumlah iterasi harus dipilih. [S-2] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>p_k=|⟨w|Gᵏ|s⟩|² ialah peluang sukses setelah k siklus ideal. Untuk N=4 dan satu w, p₀=1/4 serta p₁=1. [S-2] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu solusi, sin θ=1/√N; amplitudo w selepas k iterasi sin((2k+1)θ), sehingga p_k=sin²((2k+1)θ). [S-2] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=4, θ=π/6. Maka p₀=sin²(π/6)=1/4 dan p₁=sin²(3π/6)=1, sesuai subbab D. Latihan: hitung p₂ dan jelaskan mengapa iterasi tambahan tidak mempertahankan puncak. [S-2] [S-7]</p>
<h4>Batas Cakupan</h4><p>Persamaan mengandaikan satu solusi, oracle dan difusi ideal, serta pengukuran setelah k iterasi; galat implementasi dan ketidakpastian jumlah solusi tidak dimodelkan. [S-2] [S-4]</p>
<h4>Keterkaitan</h4><p>Subbab F menafsirkan kenaikan p_k melalui interferensi; Bab 11 mengembangkan geometri dua dimensi dan pemilihan iterasi. [S-2] [S-5]</p>
<h4>Kesalahan umum</h4><p>Baca perkalian dari kanan ke kiri: G=U_sU_w berarti oracle fase mendahului difusi. [S-7]</p>
</details>
<details><summary><h3>F. Asal Fisik Percepatan Kuadratik dari Interferensi Amplitudo</h3></summary>
<p><strong>Catatan:</strong> Interferensi menjumlahkan amplitudo secara koheren sebelum peluang diperoleh dari kuadrat modulus, menghasilkan keunggulan kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan penjumlahan amplitudo kuantum dari peluang klasik dan hubungkan penguatan amplitudo dengan kompleksitas kueri O(√N). [S-2] [S-5]</p>
<h4>Poin bahasan</h4><p>Amplitudo bertanda dapat saling menguatkan atau meniadakan; peluang ukur ialah kuadrat modulusnya. Pada tahap awal, amplitudo solusi berorde k/√N dan peluangnya k²/N sebelum mendekati satu. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>Untuk satu solusi, sin θ=1/√N dan amplitudo sukses tepatnya sin((2k+1)θ). Saat (2k+1)θ kecil, sin u≈u, sehingga P≈(2k+1)²/N; konstanta tidak mengubah orde kueri. [S-2] [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Amplitudo awal solusi 1/√N; oracle membalik tandanya, lalu difusi membuat komponen berinterferensi kembali. Pengulangan koheren memberi amplitudo berorde k/√N; k berorde √N membawa peluang ke orde satu. [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=100, amplitudo awal solusi 0,1. Perkiraan awal P≈k²/100 memberi 0,25 saat k=5, sebelum pendekatan kecil-sudut kehilangan ketelitian; dekat puncak gunakan rumus sinus tepat. Latihan: bandingkan dengan P=sin²((2k+1)arcsin(0,1)). [S-5]</p>
<h4>Batas Cakupan</h4><p>Skala k²/N berlaku saat sudut akumulasi cukup kecil dan peluang belum jenuh, bukan tanpa batas. Keunggulan terhadap pencarian klasik tak terstruktur bersifat kuadratik, bukan eksponensial. [S-3] [S-5]</p>
<h4>Keterkaitan</h4><p>Interferensi menghubungkan oracle fase subbab C dengan inversi rata-rata subbab D; geometri Bab 11 memperjelas rotasi amplitudo yang mendasarinya. [S-5]</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut peluang bertambah linier sebesar k/√N: itu skala amplitudo, sedangkan peluang berskala kuadrat dan dibatasi satu. [S-5]</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Interpretasi Geometri Dua Dimensi dan Jumlah Iterasi Optimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan representasi planar operator Grover, memilih jumlah iterasi yang mendekati keberhasilan maksimum, dan menjelaskan penurunan peluang akibat iterasi berlebih. Model ideal memuat M elemen bertanda dari N elemen.</p>
<details>
<summary><h3>A. Subruang Invarian Dua Dimensi yang Direntang |α⟩ dan |β⟩</h3></summary>
<p><strong>Catatan:</strong> Keadaan awal seragam terurai pada subruang keadaan buruk dan baik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan analisis evolusi Grover dalam subruang dua dimensi, meski ruang keadaan berdimensi N; dekomposisi ini mendasari pembuktian rotasi dan peluang sukses [S-4], [S-7].</p>
<h4>Poin bahasan</h4><p>Dari M keadaan bertanda dan N−M tidak bertanda, |α⟩ adalah superposisi seragam keadaan tidak bertanda, sedangkan |β⟩ superposisi seragam keadaan bertanda. Keduanya ortogonal karena dukungan basisnya terpisah. Keadaan seragam |s⟩ hanya memiliki komponen pada kedua arah tersebut. Oracle membalik tanda komponen |β⟩, sedangkan refleksi difusi mempertahankan bidang yang direntang keduanya [S-4], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan keadaan baik W berukuran M, tetapkan |β⟩ = 1/√M ∑<sub>x∈W</sub>|x⟩ dan |α⟩ = 1/√(N−M) ∑<sub>x∉W</sub>|x⟩, dengan 0&lt;M&lt;N. Definisikan sin(θ/2) = √(M/N), 0&lt;θ&lt;π. Maka |s⟩ = √((N−M)/N)|α⟩ + √(M/N)|β⟩ = cos(θ/2)|α⟩ + sin(θ/2)|β⟩. Kasus M=0 atau M=N perlu ditangani terpisah karena salah satu vektor tidak terdefinisi [S-4], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam basis (|α⟩, |β⟩), oracle U<sub>w</sub> = diag(1,−1). Refleksi difusi U<sub>s</sub> = 2|s⟩⟨s|−I mempertahankan bidang tersebut. Jadi G = U<sub>s</sub>U<sub>w</sub> juga mempertahankan span{|α⟩, |β⟩}; amplitudo tiap basis tidak perlu dilacak terpisah [S-4], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=8 dan M=1, hitung sin(θ/2)=1/√8 dan tulis |s⟩ dalam |α⟩ dan |β⟩. Periksa jumlah kuadrat koefisiennya satu, ⟨α|β⟩=0, dan oracle tidak mencampur kedua komponen [S-4], [S-7].</p>
<h4>Batas Cakupan</h4><p>Oracle diasumsikan menandai tepat M keadaan dan refleksi berlangsung ideal. Biaya oracle, derau, dan cara menemukan M tidak dibahas [S-4], [S-7].</p>
<h4>Keterkaitan</h4><p>Dekomposisi ini memperjelas Bab 10: amplitudo awal pada arah baik √(M/N). Subbab B membuktikan rotasi dengan basis yang sama; Bab 12 membahas M yang tidak diketahui [S-4], [S-7].</p>
<h4>Kesalahan umum</h4><p>|α⟩ bukan satu keadaan buruk, melainkan superposisi ternormalisasi atas N−M keadaan buruk. |β⟩ mewakili kelompok keadaan baik, bukan satu indeks kecuali M=1 [S-4], [S-7].</p>
</details>
<details>
<summary><h3>B. Refleksi Ganda sebagai Rotasi Planar Bersudut θ</h3></summary>
<p><strong>Catatan:</strong> Urutan refleksi dan konvensi tanda menentukan orientasi matriks, bukan peluang pengukuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan matriks operator Grover pada bidang invarian dan amplitudo setelah k iterasi, dengan menghubungkan dua refleksi ke rotasi θ [S-4], [S-7].</p>
<h4>Poin bahasan</h4><p>Dalam basis (|α⟩, |β⟩), refleksi terhadap |s⟩ bermatriks 2|s⟩⟨s|−I, sementara oracle membalik tanda komponen baik. Komposisinya merotasi vektor awal dari sumbu |α⟩ menuju |β⟩; tiap iterasi menambah sudut θ, dari sudut awal θ/2 [S-4], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan G = U<sub>s</sub>U<sub>w</sub>, dengan U<sub>w</sub>|α⟩=|α⟩ dan U<sub>w</sub>|β⟩=−|β⟩. Untuk c=cos(θ/2), t=sin(θ/2), matriks U<sub>s</sub> ialah [[cos θ, sin θ],[sin θ, −cos θ]]. Urutan ini menetapkan orientasi positif dari |α⟩ menuju |β⟩ [S-4], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Perkalian U<sub>s</sub>U<sub>w</sub> memberi G = [[cos θ, −sin θ],[sin θ, cos θ]], matriks rotasi bersudut θ. Karena koordinat |s⟩ ialah (cos(θ/2), sin(θ/2)), G<sup>k</sup>|s⟩ = cos((2k+1)θ/2)|α⟩ + sin((2k+1)θ/2)|β⟩. Maka P<sub>sukses</sub>(k)=sin²((2k+1)θ/2) [S-4], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k=0, rumus memberi amplitudo awal dan peluang M/N; untuk k=1, sudutnya 3θ/2. Verifikasi dengan satu perkalian G dan periksa jumlah kuadrat amplitudo tetap satu [S-4], [S-7].</p>
<h4>Batas Cakupan</h4><p>Rotasi berlaku untuk U<sub>s</sub>=2|s⟩⟨s|−I dan oracle fase di atas. Konvensi operator lain dapat membalik arah rotasi atau menambah fase global, tanpa mengubah prediksi pengukuran [S-4], [S-7].</p>
<h4>Keterkaitan</h4><p>Rumus tertutup ini memilih iterasi pada subbab C dan menguji over-rotation pada subbab D. Penguatan amplitudo merupakan gerak geometris, bukan peningkatan terus-menerus [S-4], [S-7].</p>
<h4>Kesalahan umum</h4><p>Satu G memutar sebesar θ, bukan 2θ. Faktor 2 muncul karena sudut awal θ/2 dan sudut setelah k iterasi (2k+1)θ/2 [S-4], [S-7].</p>
</details>
<details>
<summary><h3>C. Rumus Tertutup Jumlah Iterasi Optimal k* untuk Sukses Maksimal</h3></summary>
<p><strong>Catatan:</strong> Iterasi bulat terbaik menempatkan keadaan sedekat mungkin dengan arah |β⟩.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan k* yang memaksimalkan peluang di antara bilangan iterasi bulat taknegatif dan membedakan rumus eksak dari pendekatan asimtotik [S-4], [S-7].</p>
<h4>Poin bahasan</h4><p>Sukses maksimum terjadi saat (2k+1)θ/2 mendekati π/2. Karena k bulat, nilai riil ideal dibulatkan ke bilangan terdekat dengan batas bawah nol. Pendekatan √(N/M) menunjukkan skala kompleksitas; arcsin lebih tepat untuk memilih k dan membatasi galat [S-4], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan φ=θ/2=arcsin√(M/N). Maka P<sub>sukses</sub>(k)=sin²((2k+1)φ), dan nilai riil untuk sudut π/2 ialah k<sub>riil</sub>=π/(4φ)−1/2. Ambil k*=max(0, round(k<sub>riil</sub>)) [S-4], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Pembulatan terdekat membatasi galat sudut hingga φ, sehingga P<sub>sukses</sub>(k*) ≥ cos²φ = 1−M/N. Untuk M/N kecil, φ≈√(M/N), jadi skala iterasi mendekati (π/4)√(N/M). floor(π/4·√(N/M)) adalah pendekatan praktis, bukan rumus eksak untuk semua rasio; jaminan galat di atas memakai pilihan berbasis φ [S-4], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=4 dan M=1, φ=π/6 dan k<sub>riil</sub>=1, sehingga k*=1 dan peluang satu. Untuk N=8, M=1, hitung φ=arcsin(1/√8), bandingkan k* eksak dengan floor(π/4·√8), lalu hitung peluang dari sinus kuadrat [S-4], [S-7].</p>
<h4>Batas Cakupan</h4><p>Jaminan P<sub>sukses</sub> ≥ 1−M/N mengasumsikan model ideal dan pembulatan terdekat k<sub>riil</sub>. Aturan floor berbasis pendekatan akar tidak dijamin memberi batas sama untuk semua N dan M [S-4], [S-7].</p>
<h4>Keterkaitan</h4><p>Hasil ini melengkapi kompleksitas O(√(N/M)) dengan pilihan iterasi konkret. Jika M tidak diketahui, strategi adaptif dibahas di Bab 12, bukan dalam optimasi deterministik ini [S-4], [S-7].</p>
<h4>Kesalahan umum</h4><p>Nyatakan aturan pembulatan k<sub>riil</sub>; pendekatan akar bukan identitas eksak. k* memaksimalkan peluang di antara iterasi bulat, tetapi peluangnya tidak selalu satu [S-4], [S-7].</p>
</details>
<details>
<summary><h3>D. Fenomena Over-Rotation dan Osilasi Periodik Probabilitas Sukses</h3></summary>
<p><strong>Catatan:</strong> Penguatan amplitudo Grover bersifat osilatori; iterasi tambahan tidak selalu memperbaiki hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan penurunan peluang secara geometris dan kuantitatif setelah iterasi melewati daerah maksimum. Penurunan bukan monoton untuk semua k&gt;k* [S-4], [S-7].</p>
<h4>Poin bahasan</h4><p>Sudut setelah k iterasi ialah (2k+1)φ. Setelah melewati π/2, proyeksi pada |β⟩ mengecil. Keadaan terus berotasi: peluang dapat turun, mendekati nol, lalu naik kembali secara periodik [S-4], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Over-rotation terjadi ketika iterasi membawa keadaan melewati wilayah dengan proyeksi terbesar pada |β⟩. P<sub>sukses</sub>(k)=sin²((2k+1)φ), φ=arcsin√(M/N). Karena sinus kuadrat berosilasi, “k&gt;k* menurunkan P<sub>sukses</sub> menuju 0” hanya menggambarkan tren pada sebagian rentang, bukan hukum monoton [S-4], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (2k+1)φ untuk k berurutan, lalu evaluasi sin² sudutnya. Grafik ideal merupakan sampel diskret sinus kuadrat: naik menuju puncak, turun, lalu berosilasi. Peluang nol terjadi bila (2k+1)φ kelipatan π; hal ini tidak selalu tercapai tepat [S-4], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=8 dan M=1, gunakan φ=arcsin(1/√8); bandingkan P<sub>sukses</sub>(0), P<sub>sukses</sub>(1), dan P<sub>sukses</sub>(2). Gambarkan titik pada kurva sinus kuadrat dan tentukan apakah iterasi kedua masih meningkatkan peluang [S-4], [S-7].</p>
<h4>Batas Cakupan</h4><p>Kurva mengasumsikan jumlah solusi tetap dan operasi ideal. Jika M tidak diketahui, k* subbab C tidak menentukan kapan berhenti; strategi lain dibahas di Bab 12 [S-4], [S-7].</p>
<h4>Keterkaitan</h4><p>Over-rotation mengikuti langsung dari rotasi subbab B dan menjelaskan pentingnya memilih k pada subbab C. Percepatan kuantum memerlukan pengaturan iterasi, bukan pengulangan oracle sebanyak mungkin [S-4], [S-7].</p>
<h4>Kesalahan umum</h4><p>Tidak setiap iterasi setelah k* terus menurunkan peluang. Peluang turun setelah puncak lokal, tetapi dapat naik kembali pada osilasi berikutnya [S-4], [S-7].</p>
</details>
<details>
<summary><h3>E. Analisis Khusus Kasus N=4, N=8, dan M=N/4 (Rotasi Eksak)</h3></summary>
<p><strong>Catatan:</strong> Contoh kecil memperlihatkan penguatan tepat dan kasus yang tidak mencapai peluang satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji rumus rotasi pada contoh, termasuk N=4, M=1 yang sukses sempurna dalam satu iterasi, dan membandingkannya dengan N=8 [S-2], [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk N=4, M=1, M/N=1/4, sin(θ/2)=1/2 dan θ=π/3. Keadaan awal bersudut π/6; satu iterasi menambah π/3 hingga sejajar dengan |β⟩. Rasio sama berlaku untuk M=N/4. N=8, M=1 memiliki rasio berbeda sehingga rotasinya tidak sama [S-2], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan φ=θ/2 dan P<sub>sukses</sub>(k)=sin²((2k+1)φ). Untuk N=4, M=1, φ=π/6; untuk N=8, M=1, φ=arcsin(1/√8); untuk N=8, M=N/4=2, φ=π/6 [S-2], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N=4, M=1, satu iterasi memberi 3φ=π/2 dan P<sub>sukses</sub>(1)=1. Secara umum, M=N/4 memberi θ=π/3 dan peluang satu setelah satu iterasi. Namun N=8, M=1 memberi P<sub>sukses</sub>(1)=sin²(3 arcsin(1/√8)), sekitar 0,781, bukan satu. Ini membedakan peluang tinggi dari rotasi eksak [S-2], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N=4, M=1, periksa G=[[1/2,−√3/2],[√3/2,1/2]] dan vektor awal (√3/2,1/2); hasil perkaliannya (0,1). Evaluasi pula peluang N=8, M=2 dan bandingkan dengan N=8, M=1 [S-2], [S-7].</p>
<h4>Batas Cakupan</h4><p>M=N/4 mengandaikan N habis dibagi empat dan M bilangan bulat. Peluang satu berlaku pada model ideal; derau fisik dapat mengubah hasil pengukuran [S-2], [S-7].</p>
<h4>Keterkaitan</h4><p>Contoh ini menguji rumus subbab B dan pilihan iterasi subbab C. Perbandingan N=8, M=1 dengan M=2 menunjukkan sudut ditentukan rasio M/N, bukan ukuran ruang saja [S-2], [S-7].</p>
<h4>Kesalahan umum</h4><p>N=8 tidak selalu memberi rotasi eksak satu iterasi: benar untuk M=N/4, yaitu M=2, bukan M=1. Bedakan θ=π/3 dari sudut awal θ/2=π/6 [S-2], [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Pencarian Multi-Solusi dan Jumlah Solusi M Tidak Diketahui</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencarian kuantum dengan banyak keadaan solusi, tetapi M tidak diketahui. Fokusnya strategi adaptif BBHT: memilih iterasi acak, memperbesar rentang, dan memverifikasi hasil ukur. Prasyarat: Bab 11, Interpretasi Geometri Dua Dimensi dan Jumlah Iterasi Optimal. Lanjutan: Bab 13, Amplifikasi Amplitudo dan Estimasi Amplitudo Kuantum.</p>
<details>
<summary><h3>A. Skala Iterasi Saat Terdapat M Solusi dalam Ruang N</h3></summary>
<p><strong>Catatan:</strong> Hubungkan jumlah solusi dengan putaran amplifikasi, termasuk saat solusi mencakup sebagian besar ruang pencarian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan bahwa pencarian multi-solusi memerlukan skala iterasi √(N/M), bukan √N, berdasarkan geometri dua dimensi bab sebelumnya. [S-4]</p>
<h4>Poin bahasan</h4><p>N adalah jumlah kandidat dan M jumlah kandidat yang memenuhi predikat. M yang lebih besar meningkatkan bobot awal subruang solusi sehingga iterasi yang diperlukan berkurang. Jika M ≥ N/2, pengukuran seragam saja memberi peluang solusi sekurang-kurangnya 1/2; amplifikasi panjang tidak diperlukan. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>|G⟩ ialah superposisi seragam keadaan solusi dan |B⟩ superposisi seragam keadaan bukan solusi. Untuk 0 &lt; M &lt; N, sin² θ = M/N. Rotasi Grover berlangsung pada bidang yang direntang |G⟩ dan |B⟩. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk M diketahui dan bukan kasus degenerat, iterasi mendekati optimum ialah k* ≈ (π/4)√(N/M). Ini skala pendekatan, bukan aturan pembulatan tanpa memperhatikan fase rotasi. Jika M ≥ N/2, pertimbangkan pengukuran langsung sebelum iterasi. [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 10.000 dan M = 100, √(N/M) = 10 dan k* ≈ 7,85. Latihan: bandingkan skalanya dengan M = 1 dan jelaskan dampak M ≥ N/2 terhadap strategi. [S-4]</p>
<h4>Batas Cakupan</h4><p>Rumus menggambarkan biaya kueri model pencarian, bukan jaminan peluang sukses tinggi untuk satu nilai iterasi pada setiap M. Rincian rotasi dan variasi oracle di luar cakupan. [S-4]</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan geometri dan iterasi optimal Bab 11, serta menjelaskan mengapa BBHT tidak dapat memilih putaran berdasarkan M yang tak diketahui. [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan anggap percepatan √(N/M) sebagai biaya yang selalu persis sama dengan angka tersebut, atau gunakan iterasi panjang saat sebagian besar kandidat sudah solusi. [S-4]</p>
</details>
<details>
<summary><h3>B. Algoritma Pencarian Eksponensial Acak BBHT (1998)</h3></summary>
<p><strong>Catatan:</strong> Uraikan pemilihan iterasi acak dan pelebaran rentang bertahap tanpa mengandaikan M diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Terangkan cara BBHT mengatasi ketidakpastian M melalui percobaan berulang dengan rentang iterasi yang meningkat geometris. [S-4]</p>
<h4>Poin bahasan</h4><p>Mulai dengan m = 1. Pilih j seragam dari bilangan bulat [0, m−1], lakukan j iterasi Grover, lalu ukur kandidat. Jika lolos verifikasi, keluarkan; jika gagal, naikkan m dengan faktor λ = 6/5. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>m ialah batas rentang iterasi per percobaan dan j jumlah iterasi yang dilakukan. λ = 6/5 mengatur kenaikan m; pengacakan j menghindari kebutuhan mengetahui fase rotasi tepat. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai m = 1; pilih j ∈ {0, …, m−1} seragam; jalankan j iterasi; ukur dan uji f(x) = 1. Jika gagal, perbarui m ← min(λm, √N) dan ulangi. Batas √N menahan pertumbuhan rentang pada skema standar. Untuk M ≥ 1, kompleksitas kueri O(√(N/M)). [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Saat m = 6, j dapat bernilai 0 hingga 5 dengan peluang sama. Latihan: tuliskan tiga nilai m berikutnya sebelum pembatas √N dan jelaskan fungsi pengacakan j. [S-4]</p>
<h4>Batas Cakupan</h4><p>Ini kerangka pencarian BBHT, bukan spesifikasi perangkat keras atau biaya implementasi oracle. Kompleksitas mengukur kueri terhadap predikat pencarian. [S-4]</p>
<h4>Keterkaitan</h4><p>Prosedur ini mencapai skala subbab A secara adaptif; ekspektasi keberhasilan dibahas pada subbab C. [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan pilih j = m: rentang berakhir pada m−1. Kenaikan m tidak mengungkap M, tetapi memperluas peluang mencoba skala yang sesuai. [S-4]</p>
</details>
<details>
<summary><h3>C. Pembuktian Kompleksitas Ekspektasi Kueri BBHT Tanpa Tahu M</h3></summary>
<p><strong>Catatan:</strong> Bangun intuisi batas ekspektasi dari rata-rata pengukuran saat rentang iterasi melampaui skala rotasi yang relevan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan bagaimana pengacakan iterasi memberi peluang sukses memadai tanpa mengetahui θ, lalu hubungkan peluang tiap tahap dengan kompleksitas kueri total. [S-4]</p>
<h4>Poin bahasan</h4><p>Untuk M solusi, sin² θ = M/N. Iterasi Grover mengubah amplitudo solusi menurut sudut rotasi; j seragam merata-ratakan efek fase. Saat m melampaui skala 1/sin θ, peluang sukses rata-rata tahap itu sekurang-kurangnya 1/2 dalam analisis BBHT. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>θ memenuhi sin² θ = M/N; 1/sin θ berskala √(N/M) bila M jauh lebih kecil daripada N. “Ekspektasi kueri” ialah rata-rata kueri oracle sampai solusi ditemukan dan diverifikasi, dengan pengacakan tahap diperhitungkan. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Karena m meningkat dengan faktor tetap λ = 6/5, algoritma mencapai rentang sebanding dengan 1/sin θ setelah biaya kumulatif berskala √(N/M). Kegagalan memicu tahap berikutnya; peluang sukses memadai membatasi biaya pengulangan dalam ekspektasi. Batas atas analisis ini ialah 4,5√(N/M) iterasi; konstanta dan konvensi hitung mengikuti hasil BBHT. [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk M/N = 1/100, sin θ = 1/10 sehingga 1/sin θ = 10. Latihan: jelaskan mengapa m yang melampaui skala ini mendukung penghentian pelebaran, bukan kenaikan tanpa batas. [S-4]</p>
<h4>Batas Cakupan</h4><p>4,5√(N/M) adalah batas analisis kueri BBHT, bukan waktu dinding universal. Biaya persiapan keadaan, pengukuran, dan verifikasi perlu dihitung terpisah bila relevan. [S-4]</p>
<h4>Keterkaitan</h4><p>Hasil ini membenarkan jadwal adaptif subbab B. Bab 13 memperluas pembahasan ke amplifikasi dan estimasi amplitudo. [S-4] [S-5]</p>
<h4>Kesalahan umum</h4><p>Peluang rata-rata sekurang-kurangnya 1/2 bukan jaminan sukses untuk setiap j. Jangan hilangkan kata “ekspektasi” saat menyatakan batas kueri. [S-4]</p>
</details>
<details>
<summary><h3>D. Deteksi Kasus Tanpa Solusi (M=0) dan Kriteria Penghentian</h3></summary>
<p><strong>Catatan:</strong> Bedakan pencarian bersolusi dari kasus tanpa solusi, serta tetapkan batas waktu dan pemeriksaan kandidat terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Rancang penghentian agar algoritma tidak berulang tanpa akhir saat M = 0 dan keluaran yang diterima benar-benar solusi. [S-4]</p>
<h4>Poin bahasan</h4><p>Tanpa solusi, amplifikasi tak dapat menghasilkan keadaan yang memenuhi predikat. Karena itu diperlukan batas waktu berorde O(√N). Uji setiap kandidat terukur dengan predikat klasik f(x) = 1 sebelum diterima. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>M = 0 berarti tidak ada x dalam ruang pencarian yang memenuhi f(x) = 1. False positive ialah kandidat keluaran yang gagal verifikasi; pemeriksaan f(x) mencegahnya dilaporkan sebagai solusi. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan ambang percobaan atau kueri berskala O(√N) untuk menghentikan pencarian tanpa solusi dalam kerangka BBHT. Terima x hanya jika f(x) = 1. Jika ambang tercapai tanpa kandidat terverifikasi, laporkan penghentian tanpa solusi ditemukan; satu kegagalan acak bukan bukti mutlak bahwa solusi tidak ada. [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Kandidat terukur x menghasilkan f(x) = 0. Latihan: tentukan tindakan berikutnya dan jelaskan mengapa hasil itu bukan solusi, meski berasal dari percobaan Grover. [S-4]</p>
<h4>Batas Cakupan</h4><p>O(√N) menyatakan skala penghentian algoritmik, bukan uji deterministik yang memastikan M = 0 dalam semua keadaan. Jaminan bergantung pada aturan penghentian dan probabilitas kegagalan. [S-4]</p>
<h4>Keterkaitan</h4><p>Verifikasi melengkapi pengacakan j pada subbab B: pengacakan mengatur pencarian, sedangkan f(x) menentukan validitas jawaban. [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan “belum menemukan solusi” dengan “tidak ada solusi” tanpa menyebut batas dan jaminan. Jangan hilangkan verifikasi klasik setelah pengukuran. [S-4]</p>
</details>
<details>
<summary><h3>E. Perbandingan Strategi Pengukuran Acak versus Pengulangan Tetap</h3></summary>
<p><strong>Catatan:</strong> Bandingkan BBHT dengan iterasi tetap dan tempatkan fixed-point search sebagai pendekatan terkait, bukan identik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan peluang sukses satu percobaan dan kinerja rata-rata beberapa percobaan saat M tak diketahui dan osilasi berisiko. [S-4] [S-5]</p>
<h4>Poin bahasan</h4><p>Iterasi tetap efektif bila M dan fase sesuai diketahui, tetapi ketidakcocokan putaran dapat mengosilasikan amplitudo dan menurunkan peluang ukur. BBHT menukar kepastian skala satu percobaan dengan j acak dan biaya ekspektasi yang baik. Fixed-point search, dalam kerangka sesuai, mengurangi risiko penurunan monotonik peluang sukses, tetapi memiliki rancangan dan asumsi sendiri. [S-4] [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>Strategi tetap mengulang satu k; strategi acak mengambil j dari rentang yang berubah; fixed-point ialah keluarga amplifikasi yang dirancang meningkatkan peluang keberhasilan secara terkendali pada kondisi tertentu. Ketiganya tidak menjanjikan ukuran kinerja sama. [S-4] [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Jika M diketahui, pilih iterasi mendekati k* ≈ (π/4)√(N/M), lalu verifikasi kandidat. Jika tidak diketahui, gunakan j acak dan kenaikan m BBHT, dengan mempertimbangkan biaya ekspektasi serta batas penghentian. Pilih fixed-point setelah memeriksa model dan sasaran keberhasilan; metode ini bukan pengulangan tetap biasa. [S-4] [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Jika iterasi tepat tidak diketahui, bandingkan pengulangan k yang sama dengan pengambilan j acak dari rentang yang meningkat. Latihan: uraikan untung-rugi tiap rancangan terkait osilasi, peluang sukses per percobaan, dan ekspektasi kueri. [S-4] [S-5]</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini konseptual; peluang dan biaya fixed-point bergantung pada konstruksi. Turunan lengkap semua varian amplifikasi tidak disajikan. [S-5]</p>
<h4>Keterkaitan</h4><p>Perbandingan ini menjembatani Bab 13 tentang amplifikasi amplitudo dan estimasi amplitudo kuantum. [S-5]</p>
<h4>Kesalahan umum</h4><p>Strategi acak tidak selalu unggul; bila M diketahui, iterasi tersetel tepat dapat lebih sesuai. Fixed-point juga bukan metode bebas asumsi atau identik dengan BBHT. [S-4] [S-5]</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Amplifikasi Amplitudo dan Estimasi Amplitudo Kuantum (QAE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi pencarian Grover menjadi kerangka Brassard–Høyer–Mosca–Tapp (BHMT) untuk memperkuat dan mengestimasi amplitudo keadaan baik. Prasyarat: Bab 12, Pencarian Multi-Solusi dan Jumlah Solusi M Tidak Diketahui; lanjutan: Bab 14, Optimalitas Grover dan Batas Bawah Kompleksitas Kueri (BBBV).</p>
<details>
<summary><h3>A. Generalisasi Operator Grover untuk Algoritma Persiapan Keadaan A</h3></summary>
<p><strong>Catatan:</strong> Transformasi Grover dapat memakai sirkuit uniter A untuk menyiapkan keadaan yang amplitudonya hendak diperkuat; keadaan awal tidak harus hasil gerbang Hadamard. [S-5]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan refleksi terhadap keadaan awal yang disiapkan A, subruang dua dimensi tempat iterasi bekerja, dan peran invers A. [S-5]</p>
<h4>Poin bahasan</h4><p>Misalkan A menyiapkan |ψ⟩ = A|0⟩, termasuk register kerja atau ancila; amplitudo basisnya tidak harus seragam. Oracle fase Sχ menentukan keadaan baik dan buruk, sedangkan konjugasi refleksi S₀ terhadap |0⟩ oleh A menghasilkan refleksi terhadap |ψ⟩. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>Proyektor Πχ memilih subruang baik, dengan Sχ = I − 2Πχ dan S₀ = I − 2|0⟩⟨0| merefleksikan keadaan dasar. Dengan konvensi ini, Q = −A S₀ A⁻¹ Sχ; untuk A uniter, A⁻¹ = A†, dan tanda − hanya memberi fase global. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan |ψ⟩ = A|0⟩, terapkan Sχ, lalu A S₀ A⁻¹ sesuai Q. Jika a = ⟨ψ|Πχ|ψ⟩, tulis |ψ⟩ = cos θ |ψ_buruk⟩ + sin θ |ψ_baik⟩, dengan a = sin²θ; Q merotasi bentang kedua komponen, sehingga setelah k iterasi peluang baik ialah sin²((2k+1)θ). [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Jika A menyiapkan amplitudo baik 1/√5, maka a = 1/5. Tentukan θ dari sin²θ = 1/5 dan peluang setelah satu iterasi, sin²(3θ); jelaskan mengapa mengganti A mengubah refleksi yang dibutuhkan, bukan predikat baik. [S-5]</p>
<h4>Batas Cakupan</h4><p>Analisis menganggap A dan A⁻¹ dapat dijalankan koheren serta oracle fase bebas galat. Biaya mencakup seluruh sirkuit, bukan hanya pemanggilan Q. [S-5]</p>
<h4>Keterkaitan</h4><p>Untuk A = H⊗n, konstruksi menjadi pencarian Grover pada basis seragam. Bentuk umum ini mendasari percepatan Monte Carlo dan QAE. [S-2] [S-5]</p>
<h4>Kesalahan umum</h4><p>S₀ bukan refleksi terhadap semua keadaan buruk, melainkan hanya terhadap |0⟩. Refleksi terhadap keadaan yang disiapkan muncul setelah konjugasi oleh A dan A⁻¹. [S-5]</p>
</details>
<details>
<summary><h3>B. Percepatan Kuadratik atas Algoritma Monte Carlo Klasik</h3></summary>
<p><strong>Catatan:</strong> Amplifikasi amplitudo menaikkan peluang sukses awal p dengan iterasi berorde 1/√p, dibanding pengulangan klasik berorde 1/p. [S-5]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan peluang sukses prosedur acak dengan jumlah kueri untuk memperoleh keluaran baik, dengan biaya pemanggilan prosedur dihitung setara. [S-5]</p>
<h4>Poin bahasan</h4><p>Setelah r percobaan klasik independen, peluang gagal ialah (1 − p)ʳ; peluang sukses konstan memerlukan r = O(1/p). Versi kuantum mengemas prosedur dalam A, menandai hasil baik secara koheren, lalu memakai Q untuk memutar amplitudo ke subruang baik. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>p ialah probabilitas keadaan baik pada satu pemanggilan awal, sehingga p = sin²θ; sukses berarti pengukuran berada di subruang bertanda. Biaya iterasi meliputi A, A⁻¹, dan oracle penanda, bukan otomatis satu operasi elementer. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk p kecil, θ ≈ √p; setelah k iterasi, peluang baik sin²((2k+1)θ). Memilih k berorde 1/√p memberi peluang sukses konstan dan kompleksitas kueri O(1/√p), dibanding O(1/p) klasik; jika p tak diketahui, jadwal iterasi atau estimasi mencegah pemilihan k yang melewati daerah rotasi menguntungkan. [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p = 1/10.000, pengulangan klasik memerlukan sekitar sepuluh ribu percobaan untuk peluang sukses konstan, sedangkan skala iterasi kuantum berorde seratus. Ini perbandingan skala asimtotik, bukan jaminan waktu dinding setara; tentukan θ ≈ √p dan iterasi yang mendekati sudut π/4. [S-5]</p>
<h4>Batas Cakupan</h4><p>Keuntungan kuadratik berlaku pada kompleksitas kueri dengan akses koheren ke prosedur dan penanda. Biaya membangun A, membaliknya, koreksi galat, dan membaca keluaran tetap ada. [S-5]</p>
<h4>Keterkaitan</h4><p>Grover meluas dari pencarian seragam ke algoritma acak yang dikemas sebagai persiapan keadaan dan pengujian sukses. Penghitungan solusi memakai hubungan p dengan fraksi solusi. [S-2] [S-5]</p>
<h4>Kesalahan umum</h4><p>Percepatan tidak otomatis mempercepat waktu praktik setiap algoritma Monte Carlo. Hitung biaya oracle kuantum koheren, A, dan inversnya. [S-5]</p>
</details>
<details>
<summary><h3>C. Estimasi Amplitudo Kuantum (QAE) Menggunakan QPE atas Operator Q</h3></summary>
<p><strong>Catatan:</strong> QAE menerapkan estimasi fase kuantum pada Q untuk menyimpulkan probabilitas a dari nilai eigen rotasi amplifikasi. [S-5]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan estimasi probabilitas melalui sudut eigen, membedakan galat amplitudo dan fase, serta mengaitkannya dengan jumlah pemanggilan operator. [S-5]</p>
<h4>Poin bahasan</h4><p>Keadaan awal memiliki peluang baik a = sin²θₐ; pada subruang relevan, nilai eigen Q ialah e^(±i2θₐ). QPE mengestimasi fase, lalu sinus kuadrat memetakan hasil menjadi a; karena fase melingkar dan ada dua tanda eigen, keluaran ditafsirkan menurut konvensi algoritma, bukan sebagai amplitudo bertanda. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>M menyatakan resolusi atau skala sumber daya QPE dalam QAE dasar, ã estimasi a, dan θₐ dipilih konsisten dengan a = sin²θₐ. Galatnya |ã − a|. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan A|0⟩ dan register fase, jalankan Q terkendali berpangkat sesuai QPE, ukur fase, lalu konversikan menjadi ã. Batas galat bentuk dasar: |ã − a| ≤ 2π√(a(1−a))/M + π²/M², dengan peluang sukses ditentukan skema pengukuran dan analisisnya; implementasi standar memakai kueri Q sebanding dengan M. [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk a = 1/4, sudut pada rentang utama ialah θₐ = π/6. Masukkan a dan nilai M tertentu ke suku galat untuk memperoleh batas |ã − a|; mengapa suku π²/M² tetap ada saat a mendekati 0 atau 1? [S-5]</p>
<h4>Batas Cakupan</h4><p>Batas galat bergantung pada peluang sukses dan konvensi QAE. Perangkat terbatas, galat gerbang, dan Q terkendali memerlukan analisis tambahan. [S-5]</p>
<h4>Keterkaitan</h4><p>QAE menjadikan amplifikasi alat untuk mengukur bobot keadaan baik. Penghitungan solusi dan estimasi ekspektasi memakai interpretasi probabilitas yang sama. [S-5]</p>
<h4>Kesalahan umum</h4><p>Nilai eigen e^(±i2θₐ) bukan probabilitas. Ubah fase menjadi sudut, lalu hitung sin²θₐ. [S-5]</p>
</details>
<details>
<summary><h3>D. Penghitungan Kuantum Perkiraan (Quantum Approximate Counting)</h3></summary>
<p><strong>Catatan:</strong> Estimasi amplitudo menaksir jumlah solusi tanpa memeriksa satu per satu seluruh ruang kandidat. [S-5] [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan fraksi solusi dengan jumlah solusi dalam ruang berukuran N. “Tanpa enumerasi” tetap memerlukan oracle pengenal solusi. [S-5]</p>
<h4>Poin bahasan</h4><p>Untuk M solusi dari N kandidat, superposisi seragam memberi p = M/N; QAE menaksir p, lalu hasilnya dikalikan dengan N untuk menaksir M. Ini menghindari enumerasi, bukan biaya evaluasi koheren predikat solusi. [S-5] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>N ialah ukuran ruang, M jumlah elemen yang memenuhi predikat, p = M/N fraksi solusi, dan T skala kueri amplifikasi atau estimasi. Galat jumlah berbeda dari galat fraksi dengan faktor N. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi seragam, tandai solusi dengan oracle fase, lalu estimasi p. Skala presisi fraksi ialah O(√(M/N)/T) pada rezim relevan; kalikan hasil dengan N untuk menaksir jumlah, dengan galat lengkap yang dapat memuat suku berorde 1/T², terutama saat M kecil. [S-5] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 1.000.000 dan M = 100, p = 10⁻⁴. QAE menaksir M tanpa menguji sejuta kandidat berurutan; jelaskan perubahan skala presisi jika T digandakan, dengan mengabaikan suku galat orde lebih tinggi. [S-5]</p>
<h4>Batas Cakupan</h4><p>Kinerja bergantung pada oracle predikat dan model biaya kueri. Evaluasi mahal atau akses klasik saja tidak menjamin keuntungan waktu keseluruhan. [S-5] [S-7]</p>
<h4>Keterkaitan</h4><p>Penghitungan perkiraan menerapkan QAE; Grover memakai fraksi solusi untuk memilih iterasi. Bab 12 membahas pencarian saat jumlah solusi tak diketahui. [S-4] [S-5]</p>
<h4>Kesalahan umum</h4><p>Untuk memperoleh taksiran jumlah, kalikan fraksi dengan N. Presisi fraksi baik belum tentu menghasilkan galat absolut jumlah kecil jika ruang sangat besar. [S-5]</p>
</details>
<details>
<summary><h3>E. Varian Pencarian Fixed-Point untuk Menghindari Over-Rotation</h3></summary>
<p><strong>Catatan:</strong> Pencarian fixed-point mengganti refleksi bertanda π dengan rotasi fase selektif, sehingga keberhasilan dapat meningkat monoton tanpa memilih iterasi tepat untuk satu nilai p. [S-5]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan penanganan over-rotation saat peluang awal tidak diketahui presisi dan membedakan Grover standar dari rangkaian fase terpilih yang menjamin batas bawah sukses. [S-5]</p>
<h4>Poin bahasan</h4><p>Iterasi standar merotasi keadaan pada bidang baik-buruk; setelah maksimum, iterasi tambahan menurunkan peluang sukses. Fixed-point memakai fase terpilih pada refleksi keadaan awal dan subruang baik agar peluang mencapai sasaran tidak berosilasi turun pada rentang terjamin. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>Q(φ, ϕ) menyatakan iterasi dengan fase selektif φ dan ϕ pada dua refleksi terkait, sedangkan P ialah ambang bawah peluang sukses. Fase dan panjang rangkaian ditentukan dari batas informasi awal. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan batas bawah peluang awal, pilih urutan fase selektif, lalu terapkan Q(φ, ϕ) sesuai konstruksi fixed-point. Pada rentang asumsi algoritma, peluang sukses sekurang-kurangnya P dan meningkat monoton terhadap tingkat rangkaian; jaminan bergantung pada urutan fase yang dirancang. [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Jika p diketahui melampaui ambang positif tetapi nilai tepatnya tak tersedia, bandingkan pemilihan iterasi Grover berdasarkan tebakan p dengan fixed-point yang menargetkan P. Mengapa batas bawah p tetap diperlukan untuk menentukan sumber daya? [S-5]</p>
<h4>Batas Cakupan</h4><p>Metode ini tidak selalu optimal dan rangkaian fase dapat lebih mahal daripada iterasi Grover yang tepat. Monotonisitas berlaku pada kondisi dan konstruksi yang dinyatakan, bukan semua urutan fase. [S-5]</p>
<h4>Keterkaitan</h4><p>Fixed-point melengkapi pencarian dengan jumlah solusi tak diketahui. Tujuannya menghindari penurunan peluang akibat over-rotation, bukan selalu menaksir jumlah solusi. [S-4] [S-5]</p>
<h4>Kesalahan umum</h4><p>“Fixed-point” bukan berarti tanpa parameter atau biaya. Metode memerlukan batas informasi awal dan fase yang mengikuti konstruksi matematis. [S-5]</p>
</details>
<details>
<summary><h3>F. Aplikasi Amplifikasi Amplitudo pada Keuangan dan Integrasi Numerik</h3></summary>
<p><strong>Catatan:</strong> Estimasi amplitudo dapat mempercepat pengukuran ekspektasi yang biasanya dihitung dengan Monte Carlo, jika sampel dan fungsi nilai dapat disiapkan serta dievaluasi koheren. [S-5]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan estimasi ekspektasi, pengodean nilai sebagai amplitudo, dan presisi pada integrasi numerik serta estimasi besaran finansial berupa nilai harapan. [S-5]</p>
<h4>Poin bahasan</h4><p>Monte Carlo klasik memperkirakan ekspektasi dengan rerata sampel; untuk galat aditif ε dan varians terkendali, diperlukan O(1/ε²) sampel. QAE mengodekan nilai atau peristiwa sebagai amplitudo dan mengestimasinya dengan O(1/ε) kueri; ini perbandingan kompleksitas kueri, bukan jaminan percepatan seluruh alur finansial. [S-5]</p>
<h4>Definisi &amp; notasi</h4><p>ε ialah toleransi galat aditif ekspektasi. Fungsi nilai harus diskalakan ke rentang yang dapat direpresentasikan sebagai probabilitas atau amplitudo melalui transformasi yang diketahui; biaya oracle mencakup persiapan distribusi, evaluasi fungsi, dan operasi invers. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi variabel acak, hitung fungsi nilai koheren, lalu kodekan ekspektasi ternormalisasi sebagai amplitudo. Jalankan QAE dan kembalikan estimasi ke satuan sasaran; dengan model dan galat sebanding, biaya kueri kuantum O(1/ε), dibanding O(1/ε²) sampel klasik. [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk integrasi fungsi terbatas terhadap distribusi yang dapat disiapkan, anggap nilai fungsi dinormalisasi ke rentang sah pengodean amplitudo. Susun oracle untuk menyiapkan sampel dan mengodekan nilai; identifikasi biaya yang dapat membuat pemanggilan kuantum lebih mahal daripada sampel klasik. [S-5]</p>
<h4>Batas Cakupan</h4><p>Perbandingan mengasumsikan akses koheren efisien dan model galat sesuai. Normalisasi, kedalaman sirkuit, koreksi galat, pemuatan data, serta validasi model risiko dan interpretasi dapat mengubah manfaat praktis. [S-5]</p>
<h4>Keterkaitan</h4><p>QAE di sini ialah mesin estimasi, bukan faktorisasi. Bedakan percepatan estimasi ekspektasi dari konsekuensi Shor bagi kriptografi dan pencarian Grover atas ruang kandidat. [S-1] [S-5]</p>
<h4>Kesalahan umum</h4><p>O(1/ε) tidak menjamin waktu eksekusi selalu lebih pendek. Skala itu berlaku untuk kueri dalam asumsi tertentu; perhitungkan persiapan data, evaluasi fungsi, dan galat implementasi. [S-5]</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Optimalitas Grover dan Batas Bawah Kompleksitas Kueri (BBBV)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan batas bawah Ω(√N) kueri untuk pencarian tanpa struktur tambahan: Grover optimal secara asimtotik dalam model oracle, tetapi batas ini tidak berlaku otomatis bagi pencarian berstruktur. Prasyarat: Bab 13, Amplifikasi Amplitudo dan Estimasi Amplitudo Kuantum (QAE). Lanjutan: Bab 15, Konstruksi Oracle Praktis dan Arsitektur Sirkuit Grover. [S-2] [S-3] [S-4]</p>
<details>
<summary><h3>A. Metode Hibrida Bennett-Bernstein-Brassard-Vazirani (BBBV 1997)</h3></summary>
<p><strong>Catatan:</strong> Metode hibrida membandingkan evolusi dengan oracle tanpa solusi dan oracle yang menandai indeks y. Perubahannya dibatasi oleh bobot kueri pada y, bukan jumlah basis dalam superposisi. [S-3]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur pengaruh satu indeks bertanda pada keadaan setelah T kueri. Bedakan keadaan acuan |ψ_t⟩ dan keadaan |ψ_t^y⟩; bobot kueri kecil pada y membatasi perubahan keadaan. [S-3]</p>
<h4>Poin bahasan</h4><p>Kedua evolusi memakai operasi uniter sama di antara kueri dan berbeda pada oracle. Jika q_y(t) ialah probabilitas kueri pada y dalam evolusi acuan sebelum kueri ke-t, perubahan norma L2 tiap langkah paling besar 2√q_y(t). Menjumlahkan batas langkah menghasilkan batas hibrida. [S-3]</p>
<h4>Definisi &amp; notasi</h4><p>|ψ_t⟩ ialah keadaan tepat sebelum kueri ke-t pada evolusi acuan; |ψ_t^y⟩ ialah keadaan saat itu dengan oracle yang menandai y. q_y(t) ialah massa probabilitas register kueri bernilai y dalam |ψ_t⟩. Untuk oracle fase, ‖|ψ_T⟩ − |ψ_T^y⟩‖₂ ≤ ∑_{t=1}^{T} 2√q_y(t). Konvensi kueri dapat mengubah faktor konstan, bukan orde batas bawah. [S-3]</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari keadaan awal sama. Sisipkan dan kurangi evolusi yang berbeda hanya pada kueri ke-t. Uniter bersama mempertahankan norma; selisih oracle bekerja hanya pada komponen register kueri y, bernorma √q_y(t), sehingga kontribusinya paling besar 2√q_y(t). Terapkan ketaksamaan segitiga hingga T untuk memperoleh batas hibrida. [S-3]</p>
<h4>Contoh &amp; latihan</h4><p>Jika q_y(t)=1/N tiap langkah, turunkan ‖|ψ_T⟩ − |ψ_T^y⟩‖₂ ≤ 2T/√N. Jelaskan mengapa batas informatif saat T jauh lebih kecil daripada √N dan belum menetapkan peluang keluaran tanpa mengaitkannya dengan pengukuran akhir. [S-3]</p>
<h4>Batas Cakupan</h4><p>Batas ini berlaku dalam model kueri dan bergantung pada definisi oracle, waktu pengukuran, serta normalisasi keadaan. Ia tidak menghitung biaya membangun oracle atau memberi batas sama pada masalah berstruktur. [S-3]</p>
<h4>Keterkaitan</h4><p>Metode hibrida membatasi pencarian oracle pada Subbab B. Berbeda dari analisis rotasi Grover, metode ini membandingkan komputasi dengan oracle berbeda. [S-2] [S-3]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan |ψ_t⟩ dan |ψ_t^y⟩ karena oracle-nya berbeda. Jangan tetapkan q_y(t)=1/N tanpa alasan; itu hanya berlaku pada keadaan atau algoritma tertentu. Batas L2 menyangkut keadaan, bukan langsung peluang sukses. [S-3]</p>
</details>
<details>
<summary><h3>B. Pembuktian Batas Bawah Ω(√N) untuk Pencarian Oracle</h3></summary>
<p><strong>Catatan:</strong> Pigeonhole pada bobot kueri menunjukkan algoritma jarang menanyakan banyak pilihan y. Namun, jika harus berhasil untuk setiap y, keadaan akhir mesti berbeda secara konstan dari keadaan tanpa solusi. Kedua syarat memaksa jumlah kueri berskala √N. [S-3] [S-4]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buktikan pencarian satu item bertanda di antara N kemungkinan memerlukan T ≥ c√N kueri, untuk konstanta positif c dalam model galat terbatas. Karena itu, O(log N) kueri tidak cukup pada kasus terburuk. [S-3]</p>
<h4>Poin bahasan</h4><p>Untuk setiap t, ∑_y q_y(t)=1 karena distribusi register kueri ternormalisasi. Bobot kueri sepanjang T langkah, dirata-ratakan atas y, ialah T/N. Batas hibrida dan Cauchy–Schwarz memberi perubahan keadaan berorde T/√N; keberhasilan bounded-error memerlukan pemisahan konstan dari kasus tanpa solusi. [S-3]</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan ada N lokasi, tepat satu y bertanda, dan algoritma memakai T kueri. q_y(t) ialah bobot kueri pada y dalam evolusi acuan. Maka ∑_{y=0}^{N−1}q_y(t)=1 dan ∑_y∑_{t=1}^{T}q_y(t)=T. Batasnya T ≥ c√N; c bergantung pada ambang galat dan konvensi model. [S-3] [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>(1/N)∑_y∑_t q_y(t)=T/N. Dari Cauchy–Schwarz, (1/N)∑_y∑_t√q_y(t) ≤ √(T/N · T)=T/√N. Batas hibrida memberi jarak keadaan rata-rata ≤2T/√N. Pemisahan peluang sukses konstan antara kasus tanpa solusi dan solusi y mengharuskan T sekurang-kurangnya c√N. [S-3]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk T=log N, perubahan keadaan berskala 2 log N/√N dan menuju nol saat N membesar, bertentangan dengan pemisahan konstan. Tunjukkan bagaimana c berubah jika ambang galat diperketat, tanpa mengubah orde asimtotik terhadap N. [S-3]</p>
<h4>Batas Cakupan</h4><p>Kesimpulan berlaku bagi pencarian oracle buta satu solusi dengan kueri sebagai satuan biaya. Untuk M solusi, skala kueri bergantung pada N/M; kasus tanpa solusi atau jumlah solusi tak diketahui memerlukan analisis tersendiri. [S-4]</p>
<h4>Keterkaitan</h4><p>Batas bawah Ω(√N) dan batas atas Grover O(√N) memberi Θ(√N) kueri untuk satu solusi. Subbab C memperhalus perbandingan hingga konstanta dan peluang sukses tertentu. [S-2] [S-3] [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan nyatakan T ≥ √N dengan konstanta universal tanpa menetapkan model dan galat. O(log N) mustahil bagi pencarian oracle tak berstruktur bergalat terbatas, bukan bagi semua tugas dengan N kemungkinan. [S-3]</p>
</details>
<details>
<summary><h3>C. Ketatnya Konstanta Optimal (π/4)√N oleh Zalka dan BBHT</h3></summary>
<p><strong>Catatan:</strong> Untuk satu solusi dan N besar, sekitar (π/4)√N iterasi Grover memberi peluang sukses tinggi; optimalitas menunjukkan konstanta utama ini tak dapat diperbaiki dalam model kueri yang sesuai. Selisih sekitar 2,62% bermakna hanya dengan kasus, peluang sukses, dan metrik pembanding yang jelas. [S-4]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan optimalitas konstanta utama Grover dan bedakan jumlah solusi diketahui dari strategi saat jumlahnya tak diketahui. Jangan tafsirkan 2,62% sebagai keunggulan universal tanpa konvensi pembanding. [S-4]</p>
<h4>Poin bahasan</h4><p>Dalam bidang yang dibentang komponen bertanda dan tak bertanda, keadaan awal membentuk sudut θ dengan komponen bertanda, sin²θ=1/N untuk satu solusi. Tiap iterasi memutar 2θ; mencapai sasaran perlu sekitar π/(4θ)≈(π/4)√N. Zalka membuktikan optimalitas konstanta untuk model dan sasaran keberhasilan tertentu; BBHT mengembangkan pencarian, termasuk saat jumlah solusi tak diketahui. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>N ialah ukuran ruang pencarian, M jumlah solusi, sin²θ=M/N, dan k jumlah iterasi. Untuk M=1, θ≈1/√N dan k≈π/(4θ)≈(π/4)√N. “Optimalitas asimtotik eksak” merujuk pada konstanta utama jumlah kueri dalam model yang dianalisis, bukan setiap hitungan hingga atau implementasi sirkuit. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Peluang sukses setelah k iterasi ialah sin²((2k+1)θ). Pilih k agar (2k+1)θ mendekati π/2; untuk satu solusi, k≈(π/4)√N, dengan pembulatan bilangan bulat dan koreksi orde lebih rendah. Jika M tak diketahui, BBHT memilih jumlah iterasi bertahap dan mengulang pengujian; biaya ekspektasinya berskala √(N/M) saat ada M solusi. [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N besar dan satu solusi, hitung k≈(π/4)√N dan bandingkan dengan pemeriksaan lokasi klasik acak. Bahas selisih efisiensi sekitar 2,62% hanya untuk kasus dan metrik tertentu; angka itu bukan perubahan konstanta Grover atau nilai universal bagi semua N dan M. [S-4]</p>
<h4>Batas Cakupan</h4><p>Formula sudut mengasumsikan oracle ideal dan refleksi sesuai model. Biaya persiapan keadaan, evaluasi fungsi, koreksi galat, dan pembulatan iterasi tidak tercakup dalam konstanta kueri. [S-4] [S-7]</p>
<h4>Keterkaitan</h4><p>Subbab B memberi Ω(√N); analisis ini menunjukkan kecocokan konstanta utama untuk satu solusi. Bab 13 menggeneralisasi gagasan rotasi melalui amplifikasi amplitudo. [S-4] [S-5]</p>
<h4>Kesalahan umum</h4><p>Jangan anggap k≈(π/4)√N selalu memberi peluang sukses satu untuk N berhingga. Batas kueri Zalka bukan biaya waktu total atau kinerja strategi untuk semua jumlah solusi tak diketahui. [S-4] [S-7]</p>
</details>
<details>
<summary><h3>D. Mengapa Grover Tidak Membuktikan NP berada di dalam BQP</h3></summary>
<p><strong>Catatan:</strong> Grover memberi percepatan kuadratik pencarian kandidat melalui oracle, bukan algoritma polinomial bagi setiap masalah NP. Relativisasi BBBV menunjukkan pemisahan relatif terhadap oracle acak, bukan pemisahan tak bersyarat kelas kompleksitas biasa. [S-3]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan pencarian buta dari pemanfaatan struktur masalah dan jelaskan mengapa Grover tidak membuktikan NP ⊆ BQP. Baca notasi relativisasi tanpa mengubahnya menjadi klaim tak bersyarat. [S-3]</p>
<h4>Poin bahasan</h4><p>Untuk keputusan dengan sertifikat, pencarian kuantum menurunkan evaluasi kandidat dari N menjadi √N, tetapi √N tetap eksponensial jika N eksponensial terhadap masukan. Oracle pencarian juga tidak menyediakan cara efisien membangun atau mengevaluasi predikat. Dalam formulasi lazim, NP^A tidak terkandung dalam BQP^A untuk oracle acak A dengan probabilitas satu. [S-3]</p>
<h4>Definisi &amp; notasi</h4><p>BQP ialah bahasa yang diputuskan algoritma kuantum waktu polinomial bergalat terbatas; NP ialah bahasa dengan sertifikat yang dapat diverifikasi klasik dalam waktu polinomial. A menandai oracle; BQP^A dan NP^A relatif terhadap oracle yang sama. Pemisahan relatif menggagalkan pembuktian relativisasi tertentu, bukan menyatakan BQP ≠ NP tanpa syarat. [S-3]</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ruang sertifikat berukuran 2^{p(n)}, pencarian kuantum generik memerlukan 2^{p(n)/2} kueri, tetap bukan polinomial dalam n untuk p(n) positif. Nilai ukuran ruang, biaya verifikasi, akses struktur, lalu periksa apakah argumen tetap berlaku saat semua mesin diberi oracle A. Pemisahan oracle menghalangi argumen relativistik saja, bukan pembuktian nonrelativistik. [S-3]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sertifikat p(n) bit dan satu kueri pemeriksa predikat, bandingkan 2^{p(n)} pemeriksaan klasik dengan 2^{p(n)/2} kueri kuantum. Jelaskan mengapa percepatan ini bukan polinomial dan nyatakan makna NP^A ⊄ BQP^A relatif terhadap oracle acak. [S-3]</p>
<h4>Batas Cakupan</h4><p>Argumen oracle tidak menetapkan hubungan BQP dan NP tanpa relativisasi, atau menilai algoritma yang mengeksploitasi struktur matematis spesifik di luar pencarian buta. [S-3]</p>
<h4>Keterkaitan</h4><p>Optimalitas Grover berlaku untuk pencarian oracle, bukan penyelesaian seluruh NP. Biaya oracle pada Subbab E juga membedakan kompleksitas kueri dari biaya komputasi nyata. [S-3]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan NP^A ⊄ BQP^A dengan NP ⊄ BQP tanpa oracle. Penurunan kueri secara kuadratik juga tidak berarti Grover menyelesaikan NP dalam waktu polinomial. [S-3]</p>
</details>
<details>
<summary><h3>E. Batas Percepatan Ketika Biaya Oracle f(x) Tidak Konstan</h3></summary>
<p><strong>Catatan:</strong> Model kueri menghitung oracle sebagai satu langkah; sirkuit nyata harus menghitung f(x), mengodekan hasil secara reversibel, dan biasanya membalikkan komputasi sementara. Oracle mahal berarti pengurangan kueri bukan pengurangan biaya total sebesar faktor sama. [S-3] [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Masukkan biaya evaluasi fungsi ke penilaian percepatan Grover. Bandingkan kompleksitas kueri dan kedalaman rangkaian; tentukan kapan percepatan kuadratik bermakna pada biaya riil. [S-3] [S-7]</p>
<h4>Poin bahasan</h4><p>Oracle reversibel menandai kandidat menurut f(x), misalnya melalui fase (−1)^{f(x)}. Implementasinya menghitung f, memakai hasil, lalu membersihkan register kerja. Jika kedalaman oracle D_f dan Grover memakai k kueri, kontribusi kedalaman oracle kira-kira kD_f, di luar refleksi, persiapan, dan overhead perangkat keras. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>D_f ialah kedalaman sirkuit reversibel untuk evaluasi f; k jumlah kueri. Biaya oracle sederhana adalah k × depth(O_f), dengan depth(O_f) mencakup komputasi f dan operasi terkait. Jika rangkaian lain berkedalaman D_lain, kedalaman total kira-kira kD_f + D_lain; ukuran gerbang dan ancilla metrik tambahan. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Pencarian klasik memerlukan sekitar N evaluasi f, Grover sekitar √N. Jika tiap evaluasi berbiaya D_f sama dan overhead lain tidak dominan, biaya dominan turun dari ND_f menjadi √N D_f. Jika D_f bertambah terhadap ukuran masukan atau refleksi dan kontrol mendominasi, hitung semua suku biaya, bukan hanya k. [S-3] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk fungsi verifikasi berkedalaman D_f(n), perkiraan kedalaman pencarian ialah (π/4)√N · D_f(n) + D_lain(n), dibanding pemindaian klasik sekitar N·D_f(n). Jelaskan mengapa faktor D_f yang sama tidak menghapus percepatan relatif, tetapi dapat membuat kedua metode mahal bila D_f tumbuh cepat. [S-7]</p>
<h4>Batas Cakupan</h4><p>Model kedalaman mengabaikan konektivitas, waktu gerbang, koreksi galat, paralelisme, dan biaya memori. Perbandingan fisik harus memasukkan semuanya; jumlah kueri bukan ukuran lengkap sumber daya. [S-7]</p>
<h4>Keterkaitan</h4><p>Bab 15 menerjemahkan model k kueri menjadi gerbang dan kedalaman melalui oracle praktis dan sirkuit Grover. Analisis oracle melengkapi BBBV dengan membedakan batas informasi dari biaya pelaksanaan. [S-3] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan anggap satu kueri berbiaya nol pada perangkat nyata atau menyimpulkan percepatan total √N tanpa menghitung evaluasi reversibel f, pembalikan komputasi, refleksi, dan sumber daya lain. [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Konstruksi Oracle Praktis dan Arsitektur Sirkuit Grover</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah predikat Boolean menjadi oracle fase reversibel dan menilai kebutuhan qubit kerja, gerbang, serta kedalaman. Biaya bergantung pada sintesis, dekomposisi gerbang, dan ancilla. Prasyarat: Bab 14, Optimalitas Grover dan Batas Bawah Kompleksitas Kueri (BBBV). Lanjutan: Bab 16, Implikasi Grover terhadap Kriptografi Simetris dan Fungsi Hash.</p>
<details>
<summary><h3>A. Sintesis Oracle Boolean ke Gerbang Toffoli, CNOT, dan X</h3></summary>
<p><strong>Catatan:</strong> Predikat harus direalisasikan tanpa kehilangan informasi yang diperlukan untuk membalik komputasi. Polaritas literal menentukan letak gerbang X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fungsi Boolean f(x) ke rangkaian reversibel U<sub>f</sub>|x⟩|y⟩ = |x⟩|y ⊕ f(x)⟩. Dengan ancilla fase |−⟩ = (|0⟩ − |1⟩)/√2, kickback memberi faktor (−1)<sup>f(x)</sup> pada |x⟩ [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk CNF, hitung klausa ke register kerja, gabungkan penandanya, ubah qubit target, lalu balikkan komputasi kerja. Untuk DNF, hitung tiap suku konjungtif dan gabungkan penanda dengan OR reversibel. Gerbang X membalik polaritas literal, CNOT menyalin bit terkendali ke target, dan Toffoli merealisasikan AND terkendali [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Komplemen literal x<sub>i</sub>, ¬x<sub>i</sub>, direpresentasikan dengan X sebelum dan sesudah pemakaian kontrol. Klausa C<sub>j</sub> ialah disjungsi literal; CNF f(x) = ∧<sub>j</sub>C<sub>j</sub>. Ancilla bersih berawal dan harus berakhir pada |0⟩. Target y memuat hasil XOR, bukan salinan masukan yang dihapus [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung klausa ke ancilla dengan U<sub>compute</sub>, gabungkan penandanya menjadi f(x), lalu balikkan y dengan CNOT atau operasi terkendali bila f(x)=1. Jalankan U<sub>compute</sub><sup>†</sup> untuk membersihkan ancilla: U<sub>compute</sub> → U<sub>target</sub> → U<sub>compute</sub><sup>†</sup>. Untuk oracle fase, siapkan y dalam |−⟩ dan verifikasi tanda (−1)<sup>f(x)</sup> [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(a,b,c)=(a∨¬b)∧c, balikkan b sementara, hitung OR reversibel, lalu gabungkan penandanya dengan c melalui AND terkendali. Latihan: tulis urutan compute–target–uncompute dan pulihkan semua ancilla ke |0⟩ untuk setiap masukan komputasional [S-7].</p>
<h4>Batas Cakupan</h4><p>Biaya minimum tidak ditetapkan: jumlah Toffoli dan ancilla bergantung pada faktorisasi, penggabungan subekspresi, dan himpunan gerbang dasar [S-7].</p>
<h4>Keterkaitan</h4><p>Oracle reversibel menjadi penanda dalam iterasi Grover. Dekomposisi operasi banyak kontrol dibahas pada Subbab B; pengujian klausa SAT, pada Subbab C [S-2], [S-7].</p>
<h4>Kesalahan umum</h4><p>Tanpa uncomputation, informasi masukan tertinggal di ancilla dan mengganggu interferensi. Gerbang AND klasik tidak dapat langsung menjadi operasi reversibel tanpa target atau ruang kerja tambahan [S-7].</p>
</details>
<details>
<summary><h3>B. Dekomposisi Multi-Controlled Z (MCZ) Tanpa dan Dengan Ancilla</h3></summary>
<p><strong>Catatan:</strong> MCZ memberi fase −1 hanya saat semua kontrol bernilai 1. Nyatakan apakah dekomposisi memakai ancilla bersih atau kotor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan konstruksi MCZ dari gerbang elementer dan pengaruh ruang kerja terhadap jumlah gerbang serta kedalaman. Estimasi asimtotik bukan spesifikasi biaya untuk pustaka gerbang dan perangkat tertentu [S-7].</p>
<h4>Poin bahasan</h4><p>MCZ ekuivalen dengan Toffoli bertarget fase setelah perubahan basis yang sesuai pada target. Jaringan tangga menghitung AND parsial, menerapkan fase, lalu dibalik untuk memulihkan ancilla bersih. Tanpa ancilla, biaya gerbang atau kedalaman dapat meningkat; ruang kerja memungkinkan sebagian komputasi paralel [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>n kontrol berarti fase diterapkan saat semua n bit bernilai 1. Ancilla bersih berawal pada |0⟩; ancilla kotor boleh berisi keadaan tak diketahui, tetapi rangkaian harus memulihkannya tanpa merusak korelasi dengan register lain [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan ancilla bersih, jaringan tangga menyusun AND berpasangan hingga penanda semua-kontrol tersedia, menerapkan fase, lalu membalik komputasi. Dalam model tertentu, jumlah gerbang dapat tumbuh O(n) dengan ancilla cukup, sedangkan konstruksi tanpa ancilla dapat berbiaya O(n²). Ini bukan batas universal; hasil bergantung pada model gerbang dan ancilla [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tiga kontrol, hitung AND dua kontrol pertama ke ancilla bersih, gabungkan dengan kontrol ketiga, terapkan fase, lalu balik kedua langkah. Latihan: bandingkan qubit kerja dan kedalaman untuk empat kontrol pada skema bertangga [S-7].</p>
<h4>Batas Cakupan</h4><p>Estimasi tidak mencakup penempatan fisik, konektivitas, koreksi galat, atau dekomposisi ke gerbang universal. Perbandingan harus menetapkan asumsi tersebut [S-7].</p>
<h4>Keterkaitan</h4><p>MCZ menjadi bagian refleksi terhadap keadaan tertentu dan penanda solusi. Oracle SAT pada Subbab C dapat memakai pola serupa untuk menandai terpenuhinya semua klausa [S-2], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap ancilla kotor bernilai nol. Jangan melaporkan O(n) tanpa menyebut ruang kerja atau mengabaikan uncomputation dalam biaya dan kedalaman [S-7].</p>
</details>
<details>
<summary><h3>C. Implementasi Oracle Pemecah Masalah 3-SAT dengan Grover</h3></summary>
<p><strong>Catatan:</strong> Oracle 3-SAT menandai penugasan yang memenuhi semua klausa. Iterasi Grover ditentukan jumlah solusi, bukan hanya jumlah variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun oracle fase dari penugasan n variabel dan membedakan biaya kueri algoritmik dari biaya sirkuit per kueri [S-2], [S-7].</p>
<h4>Poin bahasan</h4><p>Satu qubit mewakili tiap variabel; literal positif benar pada 1 dan literal negatif pada 0. Hitung tiap klausa tiga literal ke penandanya, gabungkan semua penanda menjadi bit kepuasan, lalu ubah fase penugasan valid [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk CNF dengan n variabel dan M penugasan pemenuh, ruang pencarian N=2<sup>n</sup>. Bit z<sub>j</sub> menandai klausa ke-j; oracle menandai x bila ∧<sub>j</sub>z<sub>j</sub>=1. Jika M tidak diketahui, n saja tidak menentukan jumlah iterasi tepat [S-2], [S-4].</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi seragam atas 2<sup>n</sup> penugasan, hitung dan gabungkan klausa, lakukan kickback fase pada hasil benar, lalu uncompute register kerja. Untuk M solusi, iterasi ideal sekitar (π/4)√(N/M) saat M kecil dibanding N; satu solusi memberi k<sub>total</sub>=O(√(2<sup>n</sup>)). Tiap langkah Grover mencakup oracle dan refleksi difusi [S-2], [S-4], [S-5].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk (x₁∨¬x₂∨x₃)∧(¬x₁∨x₂∨x₃), hitung penanda tiap klausa dan tandai penugasan yang memenuhi keduanya. Latihan: enumerasikan M secara klasik, lalu perkirakan iterasi Grover ideal dari N dan M [S-2], [S-7].</p>
<h4>Batas Cakupan</h4><p>Jumlah kueri tidak menyatakan biaya keseluruhan sirkuit: oracle, ukuran formula, uncomputation, galat, dan pemetaan perangkat keras dapat mendominasi. Grover memberi percepatan kueri kuadratik, bukan jaminan tiap instance praktis menjadi mudah [S-2], [S-3], [S-4].</p>
<h4>Keterkaitan</h4><p>Subbab A memberi pola komposisi klausa; Subbab B membantu dekomposisi penanda semua-klausa. Batas bawah pencarian Bab 14 menjelaskan relevansi skala akar kuadrat [S-3], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan samakan banyak variabel dengan banyak solusi. k<sub>total</sub>=O(√(2<sup>n</sup>)) mengandaikan satu atau jumlah solusi konstan; untuk M solusi skalanya idealnya √(2<sup>n</sup>/M) [S-2], [S-4].</p>
</details>
<details>
<summary><h3>D. Implementasi Oracle Pencarian Kunci AES-128 dalam Mode Known-Plaintext</h3></summary>
<p><strong>Catatan:</strong> Konstruksi ini menjelaskan model pencarian kunci simetris, bukan klaim biaya sumber daya. [S-8] membahas standar kriptografi pascakuantum NIST, bukan batas kedalaman sirkuit AES.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan oracle yang menandai kandidat kunci saat enkripsi plaintext diketahui menghasilkan ciphertext sasaran, dengan fokus pada reversibilitas dan faktor kedalaman [S-2], [S-7].</p>
<h4>Poin bahasan</h4><p>Register memuat 128 bit kunci kandidat. Sirkuit AES reversibel menerapkan jadwal kunci dan transformasi ronde pada plaintext tetap, lalu membandingkan hasil dengan ciphertext sasaran. S-box harus reversibel, biasanya memakai register sementara atau pemetaan permutasi yang mempertahankan informasi. Gunakan kecocokan untuk kickback fase, lalu balikkan komputasi AES dan pembanding [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan P plaintext, C ciphertext sasaran, dan E<sub>K</sub>(P) enkripsi dengan kunci kandidat K. f(K)=1 bila E<sub>K</sub>(P)=C. MAXDEPTH dapat menjadi parameter desain atau batas proyek, tetapi bukan nilai baku NIST yang diberikan [S-8] [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jadwal kunci dan E<sub>K</sub>(P) secara reversibel; hitung kesamaan bit demi bit dengan C; gunakan hasilnya untuk mengubah fase; lalu balikkan transformasi untuk membersihkan register kerja. Kedalaman dipengaruhi dekomposisi S-box, paralelisme ronde, ancilla, dan MAXDEPTH. Total kerja Grover juga mencakup refleksi difusi dan pengulangan oracle; satu pemanggilan bukan sekadar operasi AES abstrak [S-2], [S-5], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Diagram blok untuk P tetap: register K → jadwal kunci → AES reversibel → pembanding C → penanda fase → rangkaian balik. Latihan: tandai blok yang dapat diparalelkan dan jelaskan dampak pembatasan ancilla terhadap kedalaman [S-7].</p>
<h4>Batas Cakupan</h4><p>Angka gerbang atau kedalaman AES tertentu tidak diberikan karena sumber tidak menetapkan sintesis S-box maupun model perangkat. [S-8] mengumumkan standar FIPS 203, FIPS 204, dan FIPS 205; sumber itu bukan spesifikasi biaya serangan Grover terhadap AES [S-8].</p>
<h4>Keterkaitan</h4><p>Oracle ini menerapkan phase marking Subbab A dan menjadi konteks implikasi pencarian kuantum terhadap kriptografi simetris pada Bab 16 [S-2], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut MAXDEPTH batas resmi NIST berdasarkan [S-8]. Jangan abaikan jadwal kunci, uncomputation, pembanding keluaran, atau biaya refleksi dalam kedalaman total [S-5], [S-8].</p>
</details>
<details>
<summary><h3>E. Validasi Kebenaran Oracle dan Strategi Debugging Sirkuit Kecil</h3></summary>
<p><strong>Catatan:</strong> Pengujian menyeluruh pada contoh kecil dapat menemukan kesalahan polaritas, urutan kontrol, dan pembersihan ancilla sebelum sirkuit diperbesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan semantik dan aljabar agar oracle merealisasikan fungsi yang dimaksud dan mempertahankan unitaritas [S-7].</p>
<h4>Poin bahasan</h4><p>Untuk ukuran kecil, bandingkan sirkuit dengan tabel kebenaran pada semua masukan. Uji keadaan basis dengan ancilla awal bersih, pastikan ancilla kembali ke |0⟩, lalu validasi fase pada superposisi. Oracle fase ideal diagonal dengan entri (−1)<sup>f(x)</sup> [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks sirkuit U, unitaritas berarti U†U=I. Oracle fase memenuhi D<sub>f</sub>|x⟩=(−1)<sup>f(x)</sup>|x⟩ dan diagonal dalam basis komputasional. Dalam simulasi, norma keadaan harus tetap satu dalam toleransi numerik yang dipilih [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Enumerasikan semua x pada contoh kecil; jalankan U<sub>f</sub>|x⟩|0…0⟩ dan cocokkan dengan f(x). Untuk fase, siapkan superposisi berbobot c<sub>x</sub> dan verifikasi amplitudo (−1)<sup>f(x)</sup>c<sub>x</sub>. Periksa U†U−I dengan norma numerik yang dinyatakan; bila hasil berbeda, telusuri gerbang X dan urutan uncompute [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(a,b)=a∧¬b, uji keempat pasangan basis; hanya |10⟩ menerima tanda negatif pada oracle fase. Latihan: rancang uji yang membedakan kesalahan polaritas literal dari kegagalan membersihkan ancilla [S-7].</p>
<h4>Batas Cakupan</h4><p>Simulasi keadaan penuh memerlukan memori eksponensial terhadap jumlah qubit; pengujian lengkap cocok untuk sirkuit kecil, sedangkan sirkuit besar memerlukan sampel terpilih dan analisis struktural. Lolos uji numerik tidak membuktikan perangkat keras bebas galat [S-7].</p>
<h4>Keterkaitan</h4><p>Validasi ini menutup alur dari sintesis Subbab A hingga oracle pencarian Subbab C dan D. Grover bergantung pada interferensi, bukan hanya keluaran Boolean yang benar [S-2], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan hanya menguji bit keluaran dan mengabaikan fase relatif. Norma tetap satu tidak membuktikan oracle benar, sebab sirkuit uniter yang keliru juga mempertahankan norma. Cocokkan fungsi, fase, dan keadaan ancilla secara terpisah [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Implikasi Grover terhadap Kriptografi Simetris dan Fungsi Hash</h2></summary>
<p><strong>Catatan:</strong> Percepatan kuadratik pencarian kuantum mengubah estimasi keamanan kunci dan preimage; perangkat keras serta memori turut menentukan kelayakan. Kueri asimtotik bukan prediksi waktu serangan: biaya oracle, kedalaman, koreksi galat, dan perangkat keras juga berpengaruh. [S-2] [S-4] [S-7]</p>
<p><strong>Prasyarat:</strong> Bab 15, Konstruksi Oracle Praktis dan Arsitektur Sirkuit Grover. <strong>Lanjutan:</strong> Bab 17, Aplikasi Algoritma Grover di Luar Pencarian Basis Data.</p>
<details>
<summary><h3>A. Pengurangan Keamanan Kunci Simetris dari 2<sup>k</sup> menjadi 2<sup>k/2</sup></h3></summary>
<p><strong>Catatan:</strong> Perbandingan memakai kueri oracle ideal untuk exhaustive search, bukan waktu nyata memecahkan cipher. [S-2] [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan bahwa pencarian kuantum pada ruang 2<sup>k</sup> memerlukan orde 2<sup>k/2</sup> kueri, bukan biaya sirkuit total atau percepatan tanpa batas. [S-2] [S-4]</p>
<h4>Poin bahasan</h4><p>Pencarian klasik kunci k-bit memeriksa hingga orde 2<sup>k</sup> kandidat; Grover memerlukan orde √(2<sup>k</sup>) = 2<sup>k/2</sup> iterasi oracle. Skala ideal AES-128 sekitar 2<sup>64</sup>, AES-192 sekitar 2<sup>96</sup>, dan AES-256 sekitar 2<sup>128</sup> kueri. Ini kompleksitas kueri, bukan jumlah gerbang atau durasi serangan. [S-2] [S-4] [S-8]</p>
<h4>Definisi &amp; notasi</h4><p>k ialah panjang kunci bit, N = 2<sup>k</sup> jumlah kunci, dan Q jumlah kueri oracle. Oracle menandai kunci yang cocok dengan pasangan teks-terang/teks-sandi. Q = O(√N) menyatakan skala asimtotik; pangkat tidak mencakup konstanta, konstruksi oracle, atau peluang keberhasilan. [S-2] [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu solusi pada ruang besar, Q ≈ (π/4)√(N) ≈ (π/4)2<sup>k/2</sup>. Tentukan kondisi verifikasi, bangun oracle reversibel, lalu hitung biaya seluruh iterasi. Oracle harus mengimplementasikan cipher dan pemeriksaan hasil secara kuantum; biayanya tak tercermin oleh 2<sup>k/2</sup> saja. [S-2] [S-5] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>AES-128: N = 2<sup>128</sup>, skala kueri 2<sup>64</sup>; AES-256: N = 2<sup>256</sup>, skala 2<sup>128</sup>. Latihan: jelaskan mengapa angka itu bukan operasi fisik dan sebutkan dua biaya tambahan. [S-2] [S-4]</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan oracle benar, solusi dapat dikenali, dan pencarian sesuai Grover. Data, jumlah kunci yang lolos, kesalahan implementasi, serta koreksi galat dapat memengaruhi serangan. Bab ini tidak merancang sirkuit AES atau mengestimasi qubit serangan spesifik. [S-4] [S-7]</p>
<h4>Keterkaitan</h4><p>Bab 15 mengembangkan oracle dan iterasi; Bab 17 memperluas pencarian di luar enumerasi kunci. [S-2] [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan 2<sup>k/2</sup> kueri dengan keamanan efektif atau percepatan eksponensial: percepatan kueri kuadratik, sedangkan oracle bisa mahal. [S-3] [S-4]</p>
</details>
<details>
<summary><h3>B. Kategori Keamanan NIST (1 hingga 5) Berbasis Biaya Sirkuit Grover</h3></summary>
<p><strong>Catatan:</strong> MAXDEPTH di sini skenario biaya, bukan definisi kategori NIST. FIPS 203, 204, dan 205 menetapkan standar PQC, bukan pemetaan kategori AES ke kedalaman Grover. [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan pencarian kunci dengan batas kedalaman tanpa menyamakan asumsi sumber daya dengan kategori keamanan formal. [S-4] [S-8]</p>
<h4>Poin bahasan</h4><p>MAXDEPTH ialah kedalaman maksimum pada suatu model. Ambang 2<sup>40</sup>, 2<sup>64</sup>, dan 2<sup>96</sup> dapat menjadi titik uji, bukan kategori NIST 1–5. Kedalaman bergantung pada oracle, paralelisme sirkuit, gerbang, dan koreksi galat. [S-4] [S-7] [S-8]</p>
<h4>Definisi &amp; notasi</h4><p>MAXDEPTH = D<sub>max</sub> membatasi lapisan operasi berurutan; Q ialah kueri/iterasi Grover dan d<sub>O</sub> kedalaman oracle. Untuk oracle serial, D ≈ Q × d<sub>O</sub>, ditambah difusi dan operasi pendukung. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Q ≈ (π/4)2<sup>k/2</sup>, estimasi d<sub>O</sub>, hitung D termasuk difusi, lalu bandingkan dengan MAXDEPTH yang dinyatakan. Q saja tidak cukup untuk menyimpulkan D. Labeli ambang 2<sup>40</sup>, 2<sup>64</sup>, dan 2<sup>96</sup> sebagai skenario/asumsi, bukan ukuran NIST. [S-2] [S-4] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Jika Q sekitar 2<sup>64</sup> dan oracle berkedalaman d<sub>O</sub>, bandingkan D ≈ Q × d<sub>O</sub> dengan ambang 2<sup>40</sup>, 2<sup>64</sup>, dan 2<sup>96</sup>. Latihan: sebutkan data tambahan untuk menilai AES-128 terhadap MAXDEPTH. [S-4] [S-7]</p>
<h4>Batas Cakupan</h4><p>Sumber bab ini tidak memetakan AES-128/192/256 ke kategori NIST 1–5. FIPS yang disebut mengumumkan ML-KEM, ML-DSA, dan SLH-DSA, bukan ambang MAXDEPTH untuk Grover terhadap AES. [S-8]</p>
<h4>Keterkaitan</h4><p>Subbab A memberi skala kueri; C mengulas pembagian ke prosesor. Penilaian formal perlu membedakan standar dari ilustrasi analitis. [S-4] [S-8]</p>
<h4>Kesalahan umum</h4><p>Jangan sebut ambang tersebut resmi NIST tanpa rujukan, atau simpulkan kategori dari kueri saja: kedalaman, oracle, dan model komputasi juga diperlukan. [S-7] [S-8]</p>
</details>
<details>
<summary><h3>C. Batasan Paralelisasi Algoritma Grover Secara Fisik</h3></summary>
<p><strong>Catatan:</strong> Diasumsikan ruang pencarian dibagi seimbang ke S prosesor kuantum independen; keuntungan tidak menghapus biaya perangkat keras dan koordinasi. [S-4] [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bedakan paralelisasi Grover dari pembagian linear klasik: dalam model ideal, S prosesor memberi percepatan sekitar √S. [S-4]</p>
<h4>Poin bahasan</h4><p>Satu prosesor memerlukan orde √N. Pembagian ke S bagian memberi tiap prosesor sekitar N/S kandidat dan orde √(N/S) iterasi; pengurangan waktu ideal √S, bukan S seperti exhaustive search klasik. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>N ialah jumlah kandidat, S jumlah prosesor, Q<sub>1</sub> iterasi satu prosesor, dan Q<sub>S</sub> iterasi per prosesor setelah pembagian. Dengan satu solusi tersebar merata, Q<sub>S</sub> ≈ √(N/S), sehingga Q<sub>1</sub>/Q<sub>S</sub> ≈ √S. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Q<sub>1</sub> ≈ √N; Q<sub>S</sub> ≈ √(N/S); rasio = √N / √(N/S) = √S. Periksa keberadaan solusi pada tiap bagian, penggabungan hasil, komunikasi, persiapan, dan verifikasi. Ini mengukur iterasi, bukan waktu operasional total. [S-4] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>S = 2<sup>20</sup> prosesor ideal memberi percepatan iterasi √(2<sup>20</sup>) = 2<sup>10</sup>, bukan 2<sup>20</sup>. Latihan: mengapa menggandakan prosesor tidak otomatis membagi iterasi dua? [S-4]</p>
<h4>Batas Cakupan</h4><p>Rumus mengabaikan kegagalan gerbang, pembagian tak merata, latensi komunikasi, batas qubit, dan koreksi galat. Kinerja fisik memerlukan model serta sumber daya aktual. [S-7] [S-8]</p>
<h4>Keterkaitan</h4><p>Paralelisasi mengubah estimasi A dan kedalaman B. Batas pencarian kuantum menjelaskan keuntungan sublinear dalam model ini. [S-3] [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan gunakan faktor S untuk kecepatan Grover; itu pembagian kerja klasik ideal. Prosesor tambahan juga memerlukan sinkronisasi dan validasi. [S-4]</p>
</details>
<details>
<summary><h3>D. Dampak pada Pencarian Preimage dan Kolisi Fungsi Hash</h3></summary>
<p><strong>Catatan:</strong> Eksponen menunjukkan kueri dalam model abstrak; memori dan biaya sirkuit memengaruhi kelayakan. Preimage berbeda dari kolisi. [S-4] [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan preimage kuantum dengan kolisi BHT dan terapkan secara hati-hati pada SHA-256 serta SHA3-256. [S-4] [S-7]</p>
<h4>Poin bahasan</h4><p>Fungsi hash m-bit memiliki 2<sup>m</sup> keluaran. Grover mencari preimage dengan skala O(2<sup>m/2</sup>); Brassard–Høyer–Tapp (BHT) mencari kolisi dengan O(2<sup>m/3</sup>) kueri dalam model bermemori kuantum. Eksponen kueri saja tidak mewakili biaya total. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>Preimage y ialah x sehingga H(x) = y; kolisi ialah x ≠ x′ dengan H(x) = H(x′). m panjang digest; SHA-256 dan SHA3-256 menghasilkan 256 bit. BHT menukar kueri dengan memori. [S-4] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Preimage: O(2<sup>m/2</sup>), atau O(2<sup>128</sup>) untuk m = 256. BHT: O(2<sup>m/3</sup>) kueri dan memori kuantum yang juga berskala eksponensial terhadap m/3 dalam formulasi tersebut; untuk m = 256, eksponen kueri 256/3. Catat panjang digest, kueri, memori, kedalaman, dan akses hash secara terpisah. [S-4] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>SHA-256 dan SHA3-256 (m = 256) memberi preimage Grover O(2<sup>128</sup>) kueri. Latihan: bedakan mencari x bagi digest tertentu dari mencari pasangan kolisi, dan jelaskan mengapa O(2<sup>m/2</sup>) ≠ O(2<sup>m/3</sup>). [S-4]</p>
<h4>Batas Cakupan</h4><p>Asimtotik tidak mengestimasi gerbang reversibel SHA-2/SHA-3. Memori BHT, koreksi galat, batas sirkuit, dan struktur masukan dapat menentukan kelayakan; batas kueri generik bukan klaim serangan praktis. [S-4] [S-7]</p>
<h4>Keterkaitan</h4><p>A menerapkan Grover pada kunci, bagian ini pada masukan hash; B dan C menambahkan kedalaman serta paralelisme. [S-4] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan preimage dengan kolisi, abaikan memori BHT, atau ubah kueri menjadi waktu nyata tanpa model implementasi. [S-4]</p>
</details>
<details>
<summary><h3>E. Perbandingan Daya Tahan Kripto Simetris versus Asimetris</h3></summary>
<p><strong>Catatan:</strong> Grover dan Shor berdampak berbeda; perbandingan ini konseptual dan bukan klaim bahwa semua sistem asimetris memiliki serangan implementasi yang sama. [S-1] [S-2] [S-6]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan penambahan panjang kunci simetris untuk menghadapi Grover, berbeda dari migrasi RSA/ECC yang bergantung pada faktorisasi atau logaritma diskret karena Shor. [S-1] [S-2]</p>
<h4>Poin bahasan</h4><p>Grover menurunkan pencarian kunci k-bit dari orde 2<sup>k</sup> ke 2<sup>k/2</sup>; penambahan panjang dapat mengimbangi pengurangan eksponen dalam model kueri. Shor memberi algoritma waktu polinomial untuk faktorisasi dan logaritma diskret kuantum, sehingga menggandakan kunci RSA/ECC tidak memulihkan fondasinya. [S-1] [S-2] [S-6]</p>
<h4>Definisi &amp; notasi</h4><p>Kripto simetris memakai rahasia bersama; RSA bergantung pada faktorisasi, banyak skema ECC pada logaritma diskret kurva eliptik. “Menggandakan panjang kunci” ialah aturan praktis untuk skala eksponen Grover, bukan hukum universal. [S-1] [S-2]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sasaran klasik 2<sup>n</sup>, kunci simetris sekitar 2n bit memberi Grover sekitar 2<sup>n</sup> kueri ideal. Migrasi RSA/ECC memerlukan identifikasi skema dan protokol terdampak, lalu penggantian dengan mekanisme tahan kuantum, bukan sekadar memperbesar parameter. FIPS 203–205 mencakup ML-KEM, ML-DSA, dan SLH-DSA, disetujui NIST pada 2024. [S-1] [S-6] [S-8]</p>
<h4>Contoh &amp; latihan</h4><p>AES-256 memerlukan sekitar 2<sup>128</sup> kueri Grover ideal. Gidney dan Ekerå membahas sumber daya kuantum untuk faktorisasi RSA-2048, bukan penambahan ukuran RSA sebagai solusi permanen. Latihan: jelaskan perbedaan tanggapan migrasinya. [S-6]</p>
<h4>Batas Cakupan</h4><p>Shor tidak berarti komputer kuantum penyerang skala besar telah tersedia. Estimasi RSA-2048 memakai model tertentu, bukan kapasitas perangkat aktual. Bab ini tidak menetapkan jadwal migrasi atau menilai semua protokol asimetris. [S-1] [S-6]</p>
<h4>Keterkaitan</h4><p>A dan F membahas penyesuaian simetris; standar FIPS memberi konteks migrasi asimetris. Bab 10–14 dan 17 memperluas cakupan algoritma kuantum. [S-1] [S-8]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan dampak Grover pada AES dengan Shor pada RSA/ECC, atau anggap penggandaan kunci RSA/ECC mengatasi Shor. [S-1] [S-2]</p>
</details>
<details>
<summary><h3>F. Rekomendasi Panjang Kunci Simetris dan Hash pada Standar Modern</h3></summary>
<p><strong>Catatan:</strong> AES-256 dan digest 384 bit dapat memberi margin jangka panjang, tetapi pilihan harus mengikuti profil, kebijakan, dan risiko. Sumber bab ini tidak memuat dokumen CNSA 2.0 untuk rekomendasi AES/hash; FIPS 203–205 adalah standar PQC, bukan pedoman tersebut. [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Ulas margin kuantum kunci dan digest serta AES-256, SHA-384, dan SHA3-384 tanpa mengatribusikan rekomendasi kelembagaan di luar sumber. [S-2] [S-4] [S-8]</p>
<h4>Poin bahasan</h4><p>Grover untuk AES-256 sekitar 2<sup>128</sup> kueri ideal, AES-128 sekitar 2<sup>64</sup>. Preimage digest 384 bit: O(2<sup>192</sup>); kolisi BHT: O(2<sup>128</sup>) kueri dengan memori kuantum. Biaya sirkuit dan batas perangkat keras belum tercakup. [S-2] [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>Margin keamanan kuantum ialah jarak antara biaya serangan perkiraan dan sumber daya penyerang yang dianggap masuk akal dalam model. SHA-384 dan SHA3-384 menghasilkan 384 bit; eksponen preimage dan kolisi berbeda. [S-4] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci k-bit: Q ≈ 2<sup>k/2</sup>. Hash m-bit: preimage O(2<sup>m/2</sup>), kolisi BHT O(2<sup>m/3</sup>) dengan memori. Masukkan biaya oracle, kedalaman, koreksi galat, memori, paralelisme, dan horizon perlindungan sebelum memilih parameter. Pangkat asimtotik bukan ambang universal. [S-2] [S-4] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Secara teoretis, AES-256: 2<sup>128</sup> kueri pencarian kunci; preimage digest 384 bit: 2<sup>192</sup>; kolisi BHT: 2<sup>128</sup> kueri dengan memori. Latihan: jelaskan perbedaan masalah dan sumber dayanya. [S-2] [S-4]</p>
<h4>Batas Cakupan</h4><p>[S-8] mengidentifikasi FIPS 203, 204, dan 205 sebagai standar PQC yang disetujui pada 2024, bukan bukti bahwa CNSA 2.0 menetapkan AES-256 atau SHA-384/SHA3-384. Verifikasi anjuran melalui dokumen kebijakan primer sebelum penerapan. [S-8]</p>
<h4>Keterkaitan</h4><p>Panjang kunci merujuk pada A; pilihan digest pada perbedaan preimage/kolisi di D. Migrasi asimetris dibahas di E; bedakan standar PQC dari panduan parameter simetris. [S-2] [S-4] [S-8]</p>
<h4>Kesalahan umum</h4><p>Jangan klaim AES-256 atau digest 384 bit memberi keamanan tertentu tanpa model serangan; kueri bukan memori atau kedalaman. FIPS 203–205 bukan sumber rekomendasi CNSA 2.0 untuk AES/hash. [S-4] [S-8]</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Algoritma Grover di Luar Pencarian Basis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan pencarian kuantum dan amplifikasi amplitudo pada optimasi kombinatorial, graf, pencocokan pola, dan masalah statistik dasar. Fokusnya membedakan percepatan kueri dari biaya membentuk serta menjalankan oracle. Prasyarat: Bab 16, “Implikasi Grover terhadap Kriptografi Simetris dan Fungsi Hash”. Lanjutan: Bab 18, “Sensitivitas Noise dan Dekoherensi pada Shor dan Grover”.</p>
<details>
<summary><h3>A. Pencarian Nilai Minimum Eksak (Algoritma Dürr–Høyer)</h3></summary>
<p><strong>Catatan:</strong> Oracle adaptif menandai kandidat yang lebih baik daripada ambang sementara. “Eksak” berarti sasaran keluarannya indeks minimum, bukan jaminan berhasil tanpa pengulangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pencarian nilai minimum dari N kandidat dengan jumlah pembandingan berorde O(√N), ketika ambang oracle berubah. [S-4]</p>
<h4>Poin bahasan</h4><p>Mulai dengan ambang dari kandidat acak; temuan bernilai lebih kecil memperbaruinya. Pengulangan mempersempit kandidat bertanda. Pembandingan yang diharapkan berorde O(√N), tetapi biaya menghitung atau membalik oracle dihitung terpisah. [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan f(i) nilai kandidat i ∈ {0, …, N−1}. Penanda χτ(i)=1 jika f(i) &lt; τ, dan 0 selainnya; oracle fase Uχτ membalik tanda amplitudo kandidat bertanda. Perbarui nilai terbaik sementara setelah mengidentifikasi kandidat tersebut. [S-4]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi indeks, cari dengan Grover menggunakan χτ, ukur kandidat, lalu bandingkan nilainya dengan τ. Jika f(i) &lt; τ, tetapkan τ ← f(i) dan lanjutkan. Dürr–Høyer memerlukan O(√N) pembandingan yang diharapkan; bila jumlah kandidat bertanda belum diketahui, pencarian memerlukan penanganan probabilistik yang sesuai. [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f(i) = {12, 5, 9, 2, 8}, telusuri perubahan ambang setelah menemukan 5 lalu 2. Latihan: jelaskan mengapa oracle perlu dibangun ulang atau dikonfigurasi ulang saat ambang berubah, serta biaya klasik evaluasi f(i). [S-4]</p>
<h4>Batas Cakupan</h4><p>O(√N) menghitung pembandingan atau kueri dengan asumsi oracle tersedia; tidak otomatis mencakup biaya memperoleh data, menghitung f, atau membuat oracle reversibel. Ini bukan jaminan percepatan bagi setiap prosedur optimasi lengkap. [S-4]</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan pencarian kuantum pada optimasi dan menjadi landasan pencarian konfigurasi graf. Amplifikasi amplitudo memperbesar peluang keluaran yang memenuhi kriteria oracle. [S-5]</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap ambang tetap, menyamakan kueri dengan waktu total, atau mengira minimum selalu diperoleh deterministik dalam satu pelaksanaan. [S-4]</p>
</details>
<details>
<summary><h3>B. Pencarian Jalur, Siklus, dan Pelemahan Graf dengan Grover</h3></summary>
<p><strong>Catatan:</strong> Grover menyaring kandidat graf bila konfigurasi dapat dikodekan dan validitasnya diperiksa oracle. Percepatan bergantung pada jumlah kandidat yang diperiksa, bukan ukuran gambar graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan pemeriksaan pewarnaan graf dan pencarian rute TSP brute-force sebagai pencarian kandidat bertanda. N adalah jumlah kandidat dalam ruang terpilih. [S-2], [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk pewarnaan, kandidat memetakan warna ke simpul; oracle memeriksa apakah ujung setiap sisi berbeda warna. Untuk TSP, kandidat berupa urutan kota; pemeriksa menguji kendala rute dan, bila perlu, panjang terhadap ambang. Dengan kandidat bertanda, Grover mengurangi kueri dari N menjadi berorde √N. [S-2], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Graf G=(V,E) memiliki simpul V dan sisi E. Pewarnaan c:V→{1,…,k} valid bila c(u) ≠ c(v) untuk setiap (u,v) ∈ E. Pada pencarian rute, N ialah jumlah urutan atau konfigurasi yang dikodekan, bukan jumlah kota; oracle bernilai satu bagi kandidat yang memenuhi syarat. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi atas N konfigurasi, terapkan oracle validitas, lalu lakukan iterasi Grover sesuai jumlah M solusi bertanda. Idealnya kueri berorde O(√(N/M)) bila M diketahui; untuk satu solusi, O(√N). Pemeriksaan kendala, pembuatan kandidat reversibel, dan pengodean tetap berbiaya. [S-2], [S-5]</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf kecil, enumerasikan pewarnaan tiga warna dan tandai yang memenuhi kendala sisi. Untuk TSP dengan sedikit kota, tentukan ruang urutan rute dan kondisi oracle yang menerima rute di bawah ambang yang diberikan. [S-2], [S-7]</p>
<h4>Batas Cakupan</h4><p>Grover tidak membuat ruang kandidat besar otomatis murah: ukuran oracle dan pemuatan graf dapat mendominasi. “Pelemahan graf” di sini berarti penyaringan kandidat dan pemeriksaan kendala, bukan penyelesaian efisien semua persoalan graf. [S-7]</p>
<h4>Keterkaitan</h4><p>Contoh ini memakai pencarian tak terstruktur untuk masalah kombinatorial. Untuk rute berbiaya minimum, ambang adaptif subbab A dapat mengatur kriteria oracle. [S-2], [S-4]</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut percepatan kueri eksponensial, mengabaikan jumlah solusi, atau menganggap validasi graf gratis karena dirumuskan sebagai oracle. [S-2], [S-7]</p>
</details>
<details>
<summary><h3>C. Masalah Element Distinctness dan Collision Finding Dasar</h3></summary>
<p><strong>Catatan:</strong> Masalah ini mencari dua posisi berbeda bernilai sama. Oracle dapat menguji pasangan langsung, tetapi ruang pasangan harus dibedakan dari metode kuantum yang memanfaatkan struktur atau penyimpanan tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memformalkan pencarian pasangan identik dalam array tak terurut dan menilai trade-off ruang-waktu tanpa menyamakan pencarian naif dengan batas terbaik semua algoritma. [S-4], [S-7]</p>
<h4>Poin bahasan</h4><p>Untuk a[0],…,a[N−1], cari i ≠ j dengan a[i]=a[j]. Oracle pasangan menguji kesamaan nilai. Enumerasi memiliki N² kandidat; pencarian Grover langsung memerlukan O(N) kueri untuk satu pasangan. Penyimpanan dan akses terstruktur dapat mengubah trade-off, tetapi tetap berbiaya. [S-4], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Element distinctness menanyakan apakah semua nilai berbeda; collision finding mencari dua masukan berbeda dengan keluaran sama. Ruang pasangan ialah {(i,j): 0 ≤ i &lt; j &lt; N}. Memori atau tabel antara dapat memengaruhi kueri, tetapi tidak menghapus biaya akses dan persiapan. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Oracle menandai (i,j) bila a[i]=a[j]. Dengan sekitar N(N−1)/2 pasangan dan satu solusi, pencarian Grover langsung berorde O(√(N²)) = O(N) kueri, dengan asumsi oracle perbandingan tersedia. Hitung terpisah biaya membangun, menyimpan, dan mengakses tabel antara. [S-4], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Dalam [4, 7, 2, 7, 9], pasangan bertabrakan ialah dua posisi bernilai 7. Latihan: bandingkan pengujian klasik dengan kueri Grover langsung dan jelaskan informasi yang perlu disimpan bila pasangan pertama menjadi tabel sementara. [S-7]</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada collision finding dasar dan pencarian pasangan. Batas kompleksitas element distinctness tidak semuanya diturunkan dari Grover biasa; model algoritma lebih canggih memerlukan asumsi dan analisis tersendiri. [S-4], [S-7]</p>
<h4>Keterkaitan</h4><p>Oracle di sini menerima pasangan indeks, bukan satu kandidat. Representasi data dan memori merupakan bagian model komputasi, sejalan dengan qRAM pada subbab E. [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut pencarian N² pasangan berbiaya O(√N): akar jumlah pasangan berorde N² adalah O(N). Jangan abaikan biaya penyimpanan dalam trade-off ruang-waktu. [S-4]</p>
</details>
<details>
<summary><h3>D. Masalah Pencocokan Pola String dalam Teks Panjang</h3></summary>
<p><strong>Catatan:</strong> Pencocokan substring mencari posisi awal yang memenuhi predikat kecocokan. Kompleksitas kueri bergantung pada model oracle jendela karakter dan biaya pemeriksaan pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan pencarian pola panjang m dalam teks panjang n sebagai Grover atas posisi jendela, dengan notasi O(√n + √m) pada model ringkas bab ini. [S-7]</p>
<h4>Poin bahasan</h4><p>Setiap posisi awal sah menjadi kandidat. Oracle membaca atau menguji jendela sepanjang pola dan menandai kecocokan. Grover mengurangi jumlah posisi yang diuji, tetapi biaya pemeriksaan jendela dan akses teks harus dinyatakan. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Teks T panjang n dan pola P panjang m. Posisi awal i memenuhi 0 ≤ i ≤ n−m. Predikat bernilai satu jika T[i+j]=P[j] untuk setiap j dari 0 sampai m−1. Oracle jendela karakter mengimplementasikannya secara reversibel. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Siapkan superposisi posisi awal sah, tandai dengan oracle kecocokan, lakukan amplifikasi amplitudo, lalu ukur. Model biaya ringkas yang menggabungkan pencarian posisi dan penanganan pola memakai O(√n + √m). Jika satu evaluasi oracle memeriksa m karakter, biaya gerbang dapat berbeda dari jumlah kueri; model akses menentukan faktornya. [S-5], [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk teks “KOMPUTASI KUANTUM” dan pola “KUANTUM”, cari posisi awal dengan spasi sebagai karakter. Latihan: tulis predikat oracle untuk i dan bedakan jumlah posisi kandidat dari operasi karakter per pemeriksaan. [S-7]</p>
<h4>Batas Cakupan</h4><p>O(√n + √m) bukan klaim bebas model atas seluruh biaya pencocokan. Pembacaan karakter satu per satu, akses acak, penyimpanan teks, dan pencarian semua kemunculan dapat mengubah kompleksitas. [S-7]</p>
<h4>Keterkaitan</h4><p>Seperti pencarian konfigurasi graf, masalah ini memakai oracle untuk memeriksa kandidat. Oracle string bergantung pada jendela data berurutan dan biaya pemeriksaan pola. [S-2], [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan mengira satu posisi cocok berarti semua kemunculan ditemukan, mengabaikan posisi akhir yang sah, atau menyamakan kueri dengan operasi karakter oracle. [S-7]</p>
</details>
<details>
<summary><h3>E. Batas Nyata Keunggulan Basis Data Fisik dan Masalah qRAM</h3></summary>
<p><strong>Catatan:</strong> Pencarian kuantum kerap menganggap data tersedia sebagai oracle. Memasukkan data klasik ke keadaan yang dapat diakses koheren dapat menjadi biaya dominan; nilai keunggulan harus dinilai bersama arsitektur input-output.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan percepatan pencarian dari biaya pemuatan basis data dan menjelaskan peran asumsi qRAM dalam penilaian aplikasi Grover. [S-3], [S-7]</p>
<h4>Poin bahasan</h4><p>Model oracle menganggap operasi indeks-ke-data atau penanda solusi tersedia. Namun, pemuatan langsung N entri klasik ke superposisi dapat berbiaya O(N). Pemindahan data klasik pada setiap permintaan dapat menjadikan input-output bottleneck, bukan pencarian kuantum. [S-3], [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>qRAM ialah model akses memori yang menerima superposisi alamat dan menghasilkan data terkait secara koheren. N menyatakan jumlah entri. Bedakan jumlah kueri setelah data tersedia dari biaya menyiapkan dan mempertahankan akses tersebut. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu solusi dari N, kueri ideal Grover berorde O(√N). Jika pemuatan klasik memerlukan O(N), persiapan dapat mendominasi: Ctotal = Cmuat + Cpencarian, dengan Cmuat berorde O(N) pada pemuatan langsung dan Cpencarian berorde O(√N) kueri oracle. [S-2], [S-3]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N catatan klasik dengan satu catatan yang memenuhi kriteria, bandingkan oracle yang tersedia koheren dengan pemuatan seluruh daftar sebelum pencarian. Latihan: tunjukkan biaya yang berkurang melalui kueri Grover dan yang tidak. [S-3], [S-7]</p>
<h4>Batas Cakupan</h4><p>O(N) menggambarkan pemuatan klasik langsung, bukan hukum universal setiap memori kuantum. qRAM adalah asumsi arsitektural yang perlu dinilai dari biaya konstruksi, akses, kendali, dan skalabilitas; percepatan kueri tidak membuktikan seluruh sistem lebih cepat. [S-3], [S-7]</p>
<h4>Keterkaitan</h4><p>Kerangka ini membantu menilai biaya oracle adaptif, validasi graf, perbandingan pasangan, dan pemeriksaan jendela string: semuanya memerlukan akses data. [S-3], [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan basis data fisik otomatis mendapat percepatan kuadrat dari jumlah kueri atau menganggap qRAM tanpa biaya. Bedakan pemuatan satu kali dari biaya berulang pada banyak kueri. [S-3], [S-7]</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sensitivitas Noise dan Dekoherensi pada Shor dan Grover</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji dampak noise gerbang, dekoherensi, dan kesalahan pengukuran terhadap fidelitas serta distribusi keluaran Shor dan Grover pada perangkat tanpa koreksi kesalahan penuh. Pembahasan melanjutkan Grover pada Bab 17 dan menyiapkan perbandingan algoritma pada Bab 19. Hubungan jumlah operasi dan kinerja merupakan model pendekatan; hasil aktual bergantung pada perangkat, rangkaian, dan model noise.</p>
<details>
<summary><h3>A. Dampak Error Fase dan Depolarisasi pada Akurasi QFT Shor</h3></summary>
<p><strong>Catatan:</strong> Informasi periode Shor diperoleh melalui interferensi; noise dapat mengaburkan pola keluaran tanpa langsung menghapus seluruh sinyal. Rujukan utama: [S-1], [S-6], [S-7].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan bagaimana error fase dan depolarisasi menurunkan ketajaman puncak distribusi transformasi Fourier kuantum (QFT) dan memengaruhi estimasi periode. Kaitkan penghitungan periode Shor dengan kerentanan rangkaian nyata [S-1], [S-7].</p>
<h4>Poin bahasan</h4><p>Dalam estimasi fase, QFT mengubah relasi fase menjadi puncak probabilitas yang menaksir pecahan terkait periode. Error fase acak mengganggu interferensi yang menguatkan puncak; depolarisasi mencampurkan keadaan dan mengurangi kontras. Akibatnya, puncak dapat turun, spektrum melebar, atau distribusi merata. Dampak bergantung pada lokasi error, rangkaian, dan korelasi noise, bukan jumlah gerbang saja [S-1], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Model depolarisasi satu-qubit: 𝓔(ρ) = (1 − p)ρ + pI/2, dengan ρ keadaan, I identitas, dan p peluang pencampuran. Error fase dinyatakan sebagai galat sudut δφ pada gerbang ideal. Untuk L lokasi gerbang dengan peluang error kecil p, peluang lintasan tanpa error diperkirakan (1 − p)<sup>L</sup>; pada orde pertama, akumulasi error sebanding Lp. Ini model ilustratif, bukan hukum universal [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan P<sub>ideal</sub>(y) dan P<sub>noise</sub>(y) berdasarkan tinggi serta lebar puncak dan peluang keluaran yang mendukung pecahan periode. Untuk error kecil, F ≈ (1 − p)<sup>L</sup> ≈ 1 − Lp jika Lp kecil. Tetapkan rangkaian dan model noise, hitung atau ukur distribusi ideal, ukur distribusi bernoise, lalu bandingkan indikator puncak dan keberhasilan pascapemrosesan. Jangan samakan pelebaran spektrum dengan satu nilai fidelitas tanpa menyebut metrik [S-1], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Jika puncak dominan turun dan puncak tetangga naik setelah error fase ditambahkan, jelaskan perubahan melalui interferensi dan uji apakah pecahan berlanjut masih mengarah pada kandidat periode. Bandingkan noise fase dan depolarisasi dengan jumlah lokasi gerbang sama; keduanya tidak harus menghasilkan distribusi identik [S-1], [S-7].</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak menetapkan ambang toleransi universal, menganggap satu kanal mewakili semua perangkat, atau merinci simulasi sirkuit modular skala besar. Shor praktis memerlukan sumber daya dan mitigasi noise jauh melampaui ilustrasi QFT ini [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan interferensi Shor dengan pengukuran pada Subbab C. Kedalaman dan koreksi kesalahan pada Subbab D memperluas pembahasan paparan noise akibat operasi berurutan [S-1], [S-6], [S-7].</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap setiap error fase menggeser semua puncak seragam; dampaknya bergantung pada posisi dan sifat error. Puncak yang masih tampak juga tidak membuktikan estimasi periode andal: evaluasi distribusi dan keberhasilan pascapemrosesan secara terpisah [S-1], [S-7].</p>
</details>
<details>
<summary><h3>B. Penurunan Amplitudo Puncak Grover akibat Gate Error per Iterasi</h3></summary>
<p><strong>Catatan:</strong> Fokus pada akumulasi noise sepanjang iterasi Grover dan bedakan penurunan fidelitas dari peluang keberhasilan ideal. Rujukan utama: [S-2], [S-4], [S-5], [S-7].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Terangkan bagaimana terlalu banyak pengulangan operator Grover dapat menghapus manfaat amplifikasi saat terjadi gate error. Definisikan iterasi efektif sebagai kompromi amplifikasi dan noise [S-2], [S-4], [S-5].</p>
<h4>Poin bahasan</h4><p>Dalam kondisi ideal, iterasi Grover memutar keadaan awal menuju subruang solusi; jumlah iterasi sesuai bergantung pada banyaknya solusi. Pada perangkat bernoise, setiap siklus G menambah peluang error. Peluang solusi dapat naik lalu turun saat degradasi mengalahkan manfaat iterasi tambahan. Laju penurunan bergantung pada gerbang penyusun G, konektivitas, dan karakter noise [S-2], [S-4], [S-5], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Nyatakan ε sebagai laju error efektif per siklus G dan k sebagai jumlah iterasi. Dengan asumsi error independen dan seragam, fidelitas lintasan ideal diperkirakan F(k) ≈ (1 − ε)<sup>k</sup>, atau F(k) ≈ 1 − kε jika kε kecil. Ini bukan rumus universal peluang solusi, yang juga dipengaruhi geometri amplifikasi ideal dan jenis error [S-4], [S-5], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu solusi dari N kandidat, peluang ideal setelah k iterasi ialah sin²((2k + 1)θ), dengan sin²θ = 1/N. Jadikan acuan ideal, lalu ukur peluang solusi pada beberapa k dalam rangkaian bernoise. Bandingkan dengan acuan dan tentukan kapan iterasi tambahan tak lagi meningkatkan hasil. Pilih k efektif dari data dan tujuan, bukan optimum ideal saja [S-2], [S-4], [S-5].</p>
<h4>Contoh &amp; latihan</h4><p>Tingkatkan k bertahap, catat peluang keluaran benar dan estimasi fidelitas, lalu tentukan apakah puncak keberhasilan bergeser atau menurun. Jelaskan mengapa perangkat dengan ε efektif berbeda dapat memerlukan jumlah iterasi praktis berbeda untuk pencarian ideal yang sama [S-4], [S-5], [S-7].</p>
<h4>Batas Cakupan</h4><p>Model F(k) ≈ (1 − ε)<sup>k</sup> menyederhanakan keadaan dan tidak sepenuhnya mewakili korelasi antargerbang, error bergantung keadaan, atau mitigasi noise. Batas iterasi efektif bersifat empiris untuk rangkaian dan perangkat yang diuji [S-5], [S-7].</p>
<h4>Keterkaitan</h4><p>Bab 17 memperluas penggunaan Grover; subbab ini menambahkan kendala implementasi pengulangan operator pencarian. Perbandingan dengan kedalaman Shor pada Subbab D membantu menilai pengaruh iterasi dan biaya perangkat [S-2], [S-4], [S-5].</p>
<h4>Kesalahan umum</h4><p>ε bukan peluang gagal menemukan solusi setelah algoritma, melainkan parameter model error per siklus. Lebih banyak iterasi tidak selalu memperbaiki hasil: amplifikasi ideal berosilasi dan noise mengubah kinerja terukur [S-4], [S-5], [S-7].</p>
</details>
<details>
<summary><h3>C. Pengaruh Kesalahan Pengukuran pada Pasca-Pemrosesan</h3></summary>
<p><strong>Catatan:</strong> Bedakan error readout dari noise selama evolusi kuantum. Bahas dampak bit keluaran keliru pada rekonstruksi periode Shor serta manfaat pengulangan dan kalibrasi readout. Rujukan utama: [S-1], [S-6], [S-7].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Uraikan rantai pengukuran register Shor hingga pecahan berlanjut dan tunjukkan bahwa kesalahan bit pada nilai terukur s/r dapat mengubah pecahan kandidat atau membuatnya tak berguna. Kenalkan pengulangan eksperimen dan koreksi readout sebagai evaluasi, bukan pengganti koreksi kesalahan kuantum [S-1], [S-7].</p>
<h4>Poin bahasan</h4><p>Setelah register fase diukur, integer m bersama dimensi register 2^t membentuk rasio m/2^t yang mendekati s/r (r periode, s indeks puncak), yakni kelipatan tertentu dari kebalikan periode. Kesalahan bit s dapat mengubah rasio sehingga konvergen pecahan berlanjut berbeda atau gagal menghasilkan kandidat periode. Pengulangan memberi peluang memperoleh keluaran informatif; kalibrasi readout menaksir kecenderungan salah klasifikasi. Keduanya tidak menjamin pemulihan setiap hasil [S-1], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan s sebagai bilangan bulat hasil pengukuran register fase dan r sebagai ukuran register atau penyebut normalisasi estimasi fase, sesuai rangkaian. Nyatakan peluang salah baca bit ke-i sebagai q<sub>i</sub>. Matriks readout C memetakan distribusi ideal ke distribusi teramati, P<sub>obs</sub> = C P<sub>true</sub>, dengan konvensi vektor dinyatakan eksplisit. Koreksi readout mengestimasi distribusi sebelum pembacaan bernoise [S-1], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Kumpulkan sampel berulang, perkirakan C melalui kalibrasi, terapkan mitigasi readout, jalankan pecahan berlanjut pada s/r, lalu verifikasi kandidat periode secara klasik. Untuk readout bit independen, peluang seluruh n bit terbaca benar ialah ∏<sub>i=1</sub><sup>n</sup>(1 − q<sub>i</sub>). Ini menunjukkan perlunya pengulangan, tetapi tidak memodelkan korelasi error [S-1], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan konvergen pecahan berlanjut dari beberapa nilai s sebelum dan sesudah mitigasi readout. Tandai kandidat periode yang lolos pemeriksaan klasik dan hitung sampel informatif. Jelaskan mengapa koreksi model readout tidak menghilangkan error fase yang telah mengubah keadaan sebelum pengukuran [S-1], [S-7].</p>
<h4>Batas Cakupan</h4><p>Kalibrasi readout bergantung pada kestabilan perangkat dan ukuran ruang bit; pembalikan matriks dapat memperbesar ketidakpastian. Bagian ini tidak menjanjikan pemulihan distribusi sempurna atau membahas decoder koreksi kesalahan penuh [S-7].</p>
<h4>Keterkaitan</h4><p>Subbab A membahas noise sebelum pengukuran yang merusak puncak QFT; bagian ini mengisolasi pembacaan dan pemrosesan klasik. Pengukuran terkalibrasi juga menjadi unsur tolok ukur pada Subbab E [S-1], [S-7].</p>
<h4>Kesalahan umum</h4><p>Sampel berulang tidak otomatis memperbaiki bias sistematis readout. Jangan anggap setiap s sebagai estimasi periode benar: uji kandidat pecahan berlanjut secara klasik dan, jika perlu, gunakan pengukuran tambahan [S-1], [S-7].</p>
</details>
<details>
<summary><h3>D. Perbedaan Toleransi Noise antara Algoritma Dalam dan Dangkal</h3></summary>
<p><strong>Catatan:</strong> Bandingkan akumulasi operasi dan sumber daya tanpa menyamakan kompleksitas kueri dengan kedalaman fisik. Shor berbiaya polinomial terhadap ukuran input dalam model algoritmik, tetapi aritmetikanya dapat sangat dalam; Grover memerlukan iterasi sebanding √N untuk ruang pencarian N. Rujukan utama: [S-1], [S-2], [S-3], [S-6], [S-7].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Terangkan kerentanan rangkaian panjang terhadap noise tanpa koreksi penuh, serta bedakan kedalaman sirkuit, jumlah kueri, dan kompleksitas terhadap panjang representasi masukan. Kaitkan kebutuhan skala dengan koreksi kesalahan kuantum (QEC) untuk reliabilitas tinggi [S-1], [S-2], [S-3], [S-6].</p>
<h4>Poin bahasan</h4><p>Shor memberi algoritma waktu polinomial untuk faktorisasi dalam model komputasi kuantum, tetapi aritmetika dan estimasi fase dapat memerlukan rangkaian besar serta presisi memadai. Grover memerlukan sekitar √N kueri; jika N tumbuh eksponensial terhadap panjang deskripsi masalah, iterasinya juga tumbuh demikian. Keduanya memakai ukuran biaya berbeda dan tidak menetapkan kedalaman fisik tanpa rincian kompilasi [S-1], [S-2], [S-3], [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan D kedalaman setelah kompilasi, g jumlah lokasi gerbang, dan p peluang error rata-rata per lokasi dalam model sederhana. Peluang lintasan tanpa error diperkirakan (1 − p)<sup>g</sup>; fidelitas aktual bergantung pada struktur noise dan metrik. QEC melindungi informasi melalui pengodean, pengukuran sindrom, dan pemulihan, dengan overhead qubit serta operasi [S-6], [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tiap algoritma, catat D, jumlah gerbang dua-qubit, jumlah pengukuran, dan fidelitas komponen relevan. Gunakan (1 − p)<sup>g</sup> hanya sebagai perkiraan paparan error independen, lalu ukur keluaran. Jika reliabilitas tak tercapai saat tugas membesar, kaji QEC dan biayanya, bukan sekadar mengurangi pengulangan algoritma [S-6], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan demonstrasi Shor dengan Grover pada ruang pencarian dalam anggaran gerbang terbatas. Catat ukuran masalah, D, g, dan peluang keberhasilan; jelaskan mengapa jumlah iterasi saja menyesatkan. Uraikan bagaimana kompilasi dan konektivitas mengubah kedalaman fisik tanpa mengubah algoritma abstrak [S-1], [S-2], [S-6], [S-7].</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak menetapkan ambang noise universal. Kebutuhan QEC skala besar harus dinilai bersama kode, perangkat, jadwal operasi, dan overhead. Estimasi faktorisasi besar oleh Gidney dan Ekerå adalah analisis sumber daya, bukan klaim bahwa komputer bernoise tanpa QEC penuh telah menjalankannya [S-6], [S-7].</p>
<h4>Keterkaitan</h4><p>Subbab B mengkaji pengulangan G pada Grover; bagian ini menempatkannya dalam skala rangkaian dan perlindungan informasi. Bab 19 dapat membandingkan kedalaman, jumlah kueri, dan overhead QEC [S-2], [S-6], [S-7].</p>
<h4>Kesalahan umum</h4><p>Grover tidak selalu berkedalaman eksponensial: iterasinya sebanding √N; pertumbuhan eksponensial muncul jika N eksponensial terhadap ukuran deskripsi. Kompleksitas polinomial Shor juga tidak berarti rangkaian dangkal atau bebas noise [S-1], [S-2], [S-3], [S-7].</p>
</details>
<details>
<summary><h3>E. Tolok Ukur Eksperimental untuk Menguji Integritas Kedua Algoritma</h3></summary>
<p><strong>Catatan:</strong> Tolok ukur adalah alat diagnosis, bukan pengganti pengujian algoritma pada tugasnya. Hubungkan eksperimen dengan karakterisasi perangkat dan kode koreksi kesalahan dalam Buku 11. Rujukan utama: [S-6], [S-7].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Kenalkan quantum volume, fidelitas distribusi keluaran, dan cross-entropy benchmarking (XEB) untuk menilai perangkat; integritas Shor dan Grover tetap perlu diuji dengan metrik khusus keluarannya [S-7].</p>
<h4>Poin bahasan</h4><p>Quantum volume merangkum kemampuan menjalankan rangkaian acak pada ukuran dan kedalaman tertentu menurut prosedur yang ditetapkan. Fidelitas distribusi membandingkan distribusi eksperimen dengan rujukan. XEB memakai skor berbasis probabilitas ideal keluaran sampel. Ketiganya memberi informasi berbeda; skor baik tidak menjamin keberhasilan Shor atau Grover yang struktur dan kebutuhannya berbeda [S-7].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk distribusi terukur P dan rujukan Q, salah satu definisi fidelitas distribusi ialah F<sub>cl</sub>(P,Q) = (∑<sub>x</sub>√(P(x)Q(x)))²; nyatakan definisi yang dipakai. XEB memiliki beberapa konvensi; laporkan rumus, distribusi ideal, dan prosedur sampling. Quantum volume adalah tolok ukur perangkat, bukan peluang keberhasilan universal algoritma [S-7].</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan rangkaian dan ukuran masalah, distribusi rujukan yang dapat dihitung, jumlah sampel memadai, serta prosedur pengolahan; laporkan fidelitas distribusi, skor XEB bila relevan, keberhasilan tugas, dan ketidakpastian statistik. Untuk Grover, sertakan peluang mengukur solusi bertanda. Untuk Shor, laporkan mutu keluaran register fase dan keberhasilan kandidat periode setelah verifikasi klasik. Catat quantum volume secara terpisah [S-1], [S-2], [S-7].</p>
<h4>Contoh &amp; latihan</h4><p>Susun laporan mini kedua algoritma pada perangkat sama: jumlah qubit, kedalaman, konfigurasi pengukuran, distribusi keluaran, dan metrik. Berikan contoh XEB baik tetapi keberhasilan tugas rendah; jelaskan bagaimana struktur rangkaian atau pascapemrosesan dapat menyebabkannya tanpa menyamakan metrik [S-7].</p>
<h4>Batas Cakupan</h4><p>Tolok ukur tidak membuktikan komputasi fault-tolerant. Perbandingan antarprotokol memerlukan definisi dan kondisi eksperimen konsisten; XEB dan quantum volume tidak menggantikan validasi keluaran algoritma [S-7].</p>
<h4>Keterkaitan</h4><p>Bab 19 dapat memakai tolok ukur untuk membandingkan kebutuhan perangkat, sambil mempertahankan metrik khusus algoritma. Buku 11 melanjutkan ke kode koreksi kesalahan kuantum; tolok ukur menjembatani karakterisasi perangkat dan evaluasi perlindungan logis [S-6], [S-7].</p>
<h4>Kesalahan umum</h4><p>Quantum volume bukan ukuran langsung fidelitas algoritma tertentu. Jangan bandingkan XEB tanpa menyatakan konvensi dan rangkaian uji, atau anggap fidelitas distribusi tinggi membuktikan kandidat periode Shor maupun solusi Grover selalu benar [S-7].</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Perbandingan Komprehensif dan Peta Jalan Rekayasa Algoritma</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur, percepatan, dan sumber daya Shor serta Grover sebagai dasar pemilihan metode. Bab 18 memberi konteks noise dan dekoherensi; Bab 20 menerapkan kerangka melalui studi kasus dan latihan. Tafsir kompleksitas bergantung pada ukuran masukan dan model komputasi. [S-1] [S-2] [S-3] [S-6]</p>
<details>
<summary><h3>A. Matriks Perbandingan Asimtotik, Struktur, dan Jenis Percepatan</h3></summary>
<p><strong>Catatan:</strong> Shor mengeksploitasi struktur aljabar untuk faktorisasi dan logaritma diskret; Grover mempercepat pencarian pada ruang kandidat yang dirumuskan sebagai oracle. Perbandingan harus menyamakan ukuran masukan. [S-1] [S-2] [S-3]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bandingkan biaya dengan membedakan panjang representasi bilangan dan jumlah kandidat. Untuk bilangan bulat n bit, Shor berjalan polinomial terhadap n pada model kuantum; kompleksitas polinomial tidak diketahui bagi algoritma klasik terbaik untuk faktorisasi umum. Grover memakai O(√N) kueri untuk satu solusi dari N kandidat tak terstruktur, dibandingkan hingga O(N) pemeriksaan klasik. [S-1] [S-2] [S-3]</p>
<h4>Poin bahasan</h4><p>Shor memperoleh percepatan melalui reduksi faktorisasi ke pencarian periode dan transformasi Fourier kuantum, bukan pemeriksaan kandidat lebih cepat. Grover meningkatkan peluang mengukur solusi melalui iterasi oracle dan difusi. Keunggulan Shor yang disebut “eksponensial” merujuk pada perbandingan dengan algoritma klasik terbaik yang diketahui untuk faktorisasi, bukan semua masalah. [S-1] [S-2] [S-3]</p>
<h4>Definisi &amp; notasi</h4><p>n ialah panjang masukan bit, N jumlah kandidat, dan Q jumlah kueri oracle. O(n³) mengilustrasikan biaya polinomial suatu implementasi aritmetika modular, bukan batas universal rangkaian Shor. O(√N) ialah kompleksitas kueri Grover, bukan otomatis jumlah gerbang atau waktu fisik. [S-1] [S-2] [S-3]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk M solusi bertanda, iterasi Grover berskala Θ(√(N/M)) pada kondisi yang sesuai. Perbandingan: (1) nyatakan ukuran masukan; (2) tetapkan biaya kueri, gerbang, atau waktu; (3) uraikan struktur; (4) pilih algoritma klasik pembanding. Jangan samakan O(n³) dengan O(√N) tanpa memetakan n ke N. [S-2] [S-3] [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 2²⁰ kandidat dan satu item, kueri Grover berskala √N = 2¹⁰, sedangkan pencarian klasik tak terstruktur memerlukan hingga orde N pemeriksaan. Latihan: jelaskan mengapa ini tidak membuktikan percepatan Grover yang sama untuk faktorisasi, lalu nyatakan ukuran masukan analisis Shor. [S-1] [S-2] [S-4]</p>
<h4>Batas Cakupan</h4><p>Perbandingan tidak menetapkan waktu perangkat nyata dan belum memasukkan koreksi galat, kompilasi, atau akses memori. Kompleksitas kueri Grover mengandaikan oracle koheren yang biayanya dihitung terpisah. [S-2] [S-3] [S-6]</p>
<h4>Keterkaitan</h4><p>Kerangka ini mendasari penilaian sumber daya pada subbab B dan pemilihan metode pada C. Batas pencarian merujuk pada hasil batas ketat pencarian kuantum. [S-3] [S-4]</p>
<h4>Kesalahan umum</h4><p>Hindari menyebut Grover eksponensial, menganggap biaya semua rangkaian Shor tepat O(n³), atau menyamakan kueri dengan biaya total. Nyatakan model dan variabel kompleksitas. [S-1] [S-2] [S-3]</p>
</details>
<details>
<summary><h3>B. Perbandingan Profil Qubit Logis, Kedalaman, dan Rasio T-Gate</h3></summary>
<p><strong>Catatan:</strong> Biaya perangkat terkoreksi-galat mencakup qubit logis, kedalaman, operasi non-Clifford, dan realisasi qubit logis. Shor memerlukan aritmetika modular besar; Grover mengulang oracle dan difusi, sehingga biaya oracle menentukan kelayakan. [S-6] [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Ubah notasi asimtotik menjadi anggaran qubit logis, kedalaman, T-gate, dan overhead koreksi galat. Estimasi Gidney dan Ekerå menunjukkan bagaimana rancangan faktorisasi RSA-2048 diterjemahkan menjadi skenario sumber daya fisik dengan asumsi perangkat dan kode tertentu. [S-6]</p>
<h4>Poin bahasan</h4><p>Shor memerlukan register dan operasi eksponensiasi modular reversibel, kendali, serta transformasi untuk estimasi periode. Grover memerlukan oracle penanda dan difusi; perhitungan reversibel dalam oracle dapat mendominasi iterasi. Pada surface code, jarak kode dan galat fisik memengaruhi jumlah qubit fisik serta waktu siklus qubit logis. [S-6] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Q<sub>L</sub> ialah jumlah qubit logis, D kedalaman logis, T jumlah T-gate, dan Q<sub>P</sub> jumlah qubit fisik. Rasio T-gate dapat berupa bagian operasi non-Clifford atau T per keluaran; nyatakan definisinya. Trade-off ruang-waktu berarti pengurangan satu biaya dapat menaikkan biaya lain, misalnya melalui paralelisasi atau jadwal distilasi keadaan ajaib. [S-6] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Susun anggaran (Q<sub>L</sub>, D, T, Q<sub>P</sub>, waktu). Hitung biaya satu blok aritmetika atau oracle, kalikan jumlah pemanggilan, lalu tambahkan kendali dan koreksi galat. Pada pendekatan permukaan, Q<sub>P</sub> terhadap Q<sub>L</sub> bergantung pada jarak kode, tata letak, galat, dan pabrik keadaan ajaib; tidak ada faktor universal. [S-6] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan oracle Grover yang memakai sedikit qubit tetapi berkedalaman besar dengan oracle yang memakai lebih banyak ancilla untuk paralelisasi. Latihan: catat empat besaran sebelum menyebut rancangan kedua “lebih cepat”, dan jelaskan pengaruh galat fisik pada Q<sub>P</sub>. [S-6] [S-7]</p>
<h4>Batas Cakupan</h4><p>Angka studi kasus bukan spesifikasi universal. Estimasi bergantung pada rangkaian, kode koreksi galat, perangkat, target keberhasilan, dan waktu operasi; nyatakan asumsi perbandingan. [S-6]</p>
<h4>Keterkaitan</h4><p>Analisis noise dan dekoherensi Bab 18 menjelaskan pentingnya kedalaman dan koreksi galat. Anggaran ini menjadi masukan pohon keputusan subbab C. [S-6] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan qubit fisik dengan qubit algoritmik, abaikan biaya oracle, atau bandingkan jumlah T dengan jumlah seluruh gerbang. Bedakan besaran logis, fisik, dan asumsi galat. [S-6] [S-7]</p>
</details>
<details>
<summary><h3>C. Kapan Memilih Metode Klasik, Hibrida, Shor, atau Grover</h3></summary>
<p><strong>Catatan:</strong> Pilih metode berdasarkan struktur dan sumber daya, bukan label “kuantum”. Struktur aljabar dapat sesuai untuk Shor; pencarian tak terstruktur dengan oracle efisien dapat sesuai untuk Grover. Biaya oracle dan koherensi dapat mengubah kelayakan. [S-3] [S-6]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Gunakan alur keputusan yang menguji asumsi algoritma: ukuran masukan, struktur, biaya oracle atau qRAM, serta anggaran galat dan sumber daya. [S-3] [S-6]</p>
<h4>Poin bahasan</h4><p>Pilih metode klasik jika sudah efisien, data tak dapat diakses koheren, atau biaya kuantum melampaui batas perangkat. Metode hibrida membagi persiapan atau verifikasi klasik dengan subrutin kuantum yang memberi keuntungan terukur. Telaah Shor untuk faktorisasi atau logaritma diskret; Grover untuk kandidat yang dapat dinyatakan melalui oracle reversibel. [S-1] [S-2] [S-3]</p>
<h4>Definisi &amp; notasi</h4><p>N ialah ukuran ruang pencarian, n panjang deskripsi masukan, C<sub>O</sub> biaya satu pemanggilan oracle, dan E anggaran galat keseluruhan. qRAM mendukung akses memori kuantum koheren, tetapi modelnya tidak menjamin implementasi murah. [S-2] [S-3] [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Pohon keputusan: (1) periksa kecukupan metode klasik; (2) identifikasi struktur aljabar atau pencarian; (3) telaah Shor untuk faktorisasi/periode; (4) untuk pencarian, estimasi Θ(√(N/M)) pemanggilan oracle; (5) kalikan dengan C<sub>O</sub>; (6) uji qRAM, qubit, kedalaman, dan galat terhadap anggaran; (7) pilih hibrida jika pembagian kerja menurunkan biaya total. [S-1] [S-2] [S-3] [S-6]</p>
<h4>Contoh &amp; latihan</h4><p>Pencarian memiliki N kandidat, tetapi oracle memerlukan perhitungan besar dan akses koheren ke basis data yang belum tersedia. Latihan: susun tiga pertanyaan kelayakan sebelum memilih Grover. Bandingkan dengan faktorisasi, yang kelayakan Shor didasari struktur periode. [S-1] [S-2] [S-3]</p>
<h4>Batas Cakupan</h4><p>Pohon ini panduan konseptual, bukan kalkulator performa. Ambang kelayakan bergantung pada perangkat, biaya data, target keberhasilan, model oracle, dan pembanding klasik. [S-3] [S-6]</p>
<h4>Keterkaitan</h4><p>Estimasi subbab B mengisi pemeriksaan sumber daya; subbab D memperluas pilihan ke subrutin lain. Transisi kriptografi dibahas terbatas melalui standar pascakuantum NIST. [S-6] [S-8]</p>
<h4>Kesalahan umum</h4><p>Keberadaan oracle tidak membuktikan biayanya murah; jangan menghitung √N tanpa biaya pemanggilan dan pembalikan oracle. Bedakan ancaman algoritmik kuantum dari kesiapan perangkat praktis. [S-2] [S-3] [S-6]</p>
</details>
<details>
<summary><h3>D. Sinergi dengan Subrutin Kuantum Lain: Walk Kuantum, QSVT, dan QAOA</h3></summary>
<p><strong>Catatan:</strong> Amplifikasi amplitudo dapat memperkuat peluang keluaran bertanda, tetapi bukan algoritma universal. Komposisi modular menuntut perhitungan biaya implementasi, presisi, dan syarat sukses tiap blok. [S-5] [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tempatkan Grover dan amplifikasi amplitudo dalam komposisi algoritmik serta bedakan penggunaannya dari walk kuantum, transformasi singular-value kuantum (QSVT), dan algoritma optimasi aproksimatif kuantum (QAOA). [S-5] [S-7]</p>
<h4>Poin bahasan</h4><p>Amplifikasi meningkatkan peluang subrutin dengan persiapan dan penandaan koheren. Walk kuantum mengeksploitasi graf atau rantai transisi; QSVT memproses spektrum melalui polinomial; QAOA memakai lapisan operator bergantian untuk optimasi. Teknik dapat disusun modular, tetapi tidak saling menggantikan tanpa syarat. [S-5] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Jika amplitudo sukses awal sin θ, amplifikasi ideal menghasilkan sin((2k + 1)θ) setelah k iterasi. Komposisi modular menjadikan keluaran satu blok masukan blok lain, dengan antarmuka, ketepatan, dan biaya yang dinyatakan. [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai amplifikasi: (1) ukur peluang sukses awal; (2) identifikasi operator persiapan dan refleksi; (3) hitung biaya iterasi lengkap, termasuk pembalikan subrutin; (4) tetapkan jumlah iterasi dan dampak galat fase; (5) bandingkan dengan pengulangan langsung. Untuk QSVT atau QAOA, gunakan amplifikasi hanya jika asumsi dan manfaatnya terbukti. [S-5] [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Subrutin memiliki peluang sukses p dan dapat dibalik koheren. Latihan: nyatakan θ melalui sin²θ = p, lalu jelaskan mengapa pengurangan pengulangan belum tentu menurunkan biaya total bila refleksi mahal. [S-5]</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak menurunkan teori lengkap walk kuantum, QSVT, atau QAOA, juga tidak mengklaim semua algoritma keluarga tersebut memperoleh percepatan melalui amplifikasi. Fokusnya prinsip komposisi dan biaya. [S-5] [S-7]</p>
<h4>Keterkaitan</h4><p>Subbab A membedakan pencarian tak terstruktur dari algoritma yang mengeksploitasi struktur; di sini teknik pencarian ditempatkan sebagai subrutin rancangan lebih luas. [S-5] [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan mengabaikan invers subrutin, refleksi, dan presisi saat menghitung amplifikasi. Grover juga tidak sama dengan seluruh metode walk atau optimasi kuantum. [S-5] [S-7]</p>
</details>
<details>
<summary><h3>E. Arah Riset Terkini: Reduksi Overhead dan Algoritma Tahan-Noise</h3></summary>
<p><strong>Catatan:</strong> Pengurangan biaya Shor dan Grover meliputi optimasi rangkaian, jadwal komputasi, dan toleransi galat. Gidney dan Ekerå menganalisis sumber daya faktorisasi skala besar pada rancangan tertentu, bukan menetapkan batas akhir. Standar kriptografi pascakuantum NIST terbit pada 2024 sebagai respons keamanan, bukan bukti tersedianya Shor skala besar. [S-6] [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Petakan rekayasa pengurangan sumber daya dengan asumsi jelas, serta bedakan optimasi algoritmik dari mitigasi risiko kriptografi. Fokus: aritmetika modular windowed, pengelolaan ancilla, amplifikasi fixed-point, dan komputasi tahan-galat. [S-5] [S-6] [S-8]</p>
<h4>Poin bahasan</h4><p>Optimasi windowed mengelompokkan operasi atau tabel konstanta, menukar memori, jumlah operasi, dan paralelisme aritmetika modular. Fixed-point dapat mengurangi sensitivitas pemilihan jumlah iterasi pada kondisi tertentu, dengan biaya tambahan. Perkembangan pasca-2021 perlu diverifikasi melalui publikasi dan model sumber daya; rujukan di sini mendasari rancangan 2021 dan konteks standar pascakuantum 2024. [S-5] [S-6] [S-8]</p>
<h4>Definisi &amp; notasi</h4><p>Window w ialah jumlah bit atau operasi yang diproses bersama; pemilihannya mengubah biaya ruang dan waktu. Amplifikasi fixed-point meningkatkan keberhasilan bertahap tanpa jumlah iterasi optimal yang sangat sensitif pada parameter awal; kinerjanya bergantung pada konstruksi. [S-5] [S-6]</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi optimasi: (1) tetapkan baseline; (2) pilih window dan hitung biaya tabel serta operasi; (3) hitung perubahan Q<sub>L</sub>, D, dan T; (4) masukkan galat dan overhead koreksi; (5) uji sukses dan biaya pengulangan; (6) laporkan asumsi perangkat. Untuk kebijakan kriptografi, pisahkan risiko kuantum dari penerapan NIST FIPS 203, 204, dan 205. [S-5] [S-6] [S-8]</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel dua rancangan aritmetika modular dengan window berbeda; catat ancilla, kedalaman, dan jumlah operasi, lalu tentukan data tambahan untuk memperkirakan biaya fisik. Latihan: mengapa adopsi standar pascakuantum dapat dimulai sebelum tersedia komputer kuantum relevan secara kriptografis? [S-6] [S-8]</p>
<h4>Batas Cakupan</h4><p>Rujukan tidak mencakup seluruh literatur pasca-2021 tentang optimasi windowed, fixed-point, atau rancangan tahan-noise. Bagian ini memberi kerangka evaluasi, bukan daftar lengkap riset terkini. [S-5] [S-6] [S-8]</p>
<h4>Keterkaitan</h4><p>Subbab ini menghubungkan perbandingan algoritma, anggaran sumber daya, dan keamanan. Bab 20 menerapkan kerangka pada studi kasus dan latihan terpadu. [S-6] [S-8]</p>
<h4>Kesalahan umum</h4><p>Jangan simpulkan optimasi menurunkan semua biaya sekaligus atau standar pascakuantum memperbaiki algoritma kuantum. Laporkan pertukaran biaya dan bedakan kesiapan rekayasa dari migrasi kriptografi. [S-6] [S-8]</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Kasus Studi, Latihan Integratif, dan Persiapan Naskah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup Buku 10 menyatukan penelusuran matematis Shor dan Grover, audit dampak kriptografi, serta validasi simulasi untuk naskah siap diperiksa. Prasyarat: Bab 19, “Perbandingan Komprehensif dan Peta Jalan Rekayasa Algoritma”. Cakupan meliputi algoritma, contoh, validasi, dan batas materi; koreksi kesalahan kuantum serta QKD menjadi jembatan ke buku berikutnya. [S-1] [S-2] [S-7]</p>
<details>
<summary><h3>A. Studi Kasus Lengkap Faktorisasi N=21 dari Register hingga GCD</h3></summary>
<p><strong>Catatan:</strong> Kasus faktorisasi 21 dengan basis a=2 menelusuri pemilihan register hingga pemeriksaan GCD. Periode enam menghasilkan faktor tak trivial; kasus gagal menunjukkan bahwa pengukuran periode belum menjamin keberhasilan. [S-1] [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Jelaskan reduksi faktorisasi ke pencarian periode, hubungan pengukuran register dengan pecahan, dan ekstraksi faktor via algoritma Euclid. Bedakan hasil berguna dari pengulangan yang ditolak. [S-1]</p>
<h4>Poin bahasan</h4><p>Untuk N=21, a=2 memenuhi gcd(2,21)=1. Residu berurutan: 2⁰ mod 21=1, 2¹ mod 21=2, 2² mod 21=4, 2³ mod 21=8, 2⁴ mod 21=16, 2⁵ mod 21=11, lalu 2⁶ mod 21=1; periode terkecil r=6. Register fase Q=2ᵐ dengan N²≤Q<2N² dapat memakai Q=512. Estimasi fase memberi sampel dekat kelipatan Q/r, dianalisis melalui pecahan berlanjut. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>N ialah bilangan yang difaktorkan, a basis relatif prima terhadap N, r periode terkecil dengan aʳ ≡ 1 (mod N), dan Q ukuran register fase. Sampel c mendekati c/Q ≈ s/r untuk bilangan bulat s. Pecahan berlanjut perlu memulihkan penyebut r; satu sampel belum tentu cukup. [S-1] [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Karena r=6 genap, aʳᐟ² mod N = 2³ mod 21 = 8. Maka gcd(x−1,N)=gcd(7,21)=7 dan gcd(x+1,N)=gcd(9,21)=3, dengan x=8. Keduanya faktor tak trivial dan 7×3=21. Cara ini berguna bila r genap dan aʳᐟ² ≠ −1 (mod N); hitung kedua GCD dengan algoritma Euclid. [S-1]</p>
<h4>Contoh &amp; latihan</h4><p>Periksa residu 2⁰ hingga 2⁶ dan tunjukkan bahwa eksponen positif lebih kecil dari enam tidak memberi residu 1. Jika r ganjil, rumus ekstraksi tak berlaku; ulangi pengukuran atau pilih basis lain. Jika r genap tetapi aʳᐟ² ≡ −1 (mod N), GCD dapat menghasilkan N dan 1 sehingga N tidak terfaktor. [S-1] [S-7]</p>
<h4>Batas Cakupan</h4><p>Contoh register menggambarkan alur dan pemulihan periode, bukan jaminan satu sampel memberi r=6. Peluang pengukuran, biaya implementasi, dan koreksi kesalahan tidak dihitung untuk perangkat berskala besar. [S-1] [S-6]</p>
<h4>Keterkaitan</h4><p>Kasus ini menerapkan peta rekayasa Bab 19: rangkaian memberi data, analisis klasik menyaring periode, lalu GCD menghasilkan faktor. Skalabilitas faktorisasi kuantum dibahas dalam kajian sumber tentang RSA. [S-1] [S-6]</p>
<h4>Kesalahan umum</h4><p>Jangan samakan c dengan r, menerima penyebut pecahan berlanjut tanpa pemeriksaan, atau menganggap setiap r genap menghasilkan faktor. Verifikasi 2ʳ mod 21=1, minimalitas r, kedua GCD, dan hasil kali faktor. [S-1] [S-7]</p>
</details>
<details>
<summary><h3>B. Studi Kasus Lengkap Grover pada Pencarian 3-Bit dengan Dua Solusi</h3></summary>
<p><strong>Catatan:</strong> Contoh ini menelusuri keadaan tiap iterasi Grover pada ruang tiga bit dengan dua keadaan bertanda. Formulasi sudut memungkinkan probabilitas keberhasilan diperiksa langsung. [S-2] [S-4]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bangun keadaan awal seragam, terapkan oracle dan difusi, lalu buktikan satu iterasi menempatkan seluruh amplitudo pada dua solusi. Jumlah iterasi optimal bergantung pada banyaknya solusi. [S-2] [S-4]</p>
<h4>Poin bahasan</h4><p>Ambil solusi |101⟩ dan |110⟩, sehingga M=2 dan N=8. Definisikan |good⟩=(|101⟩+|110⟩)/√2 dan |bad⟩ sebagai superposisi ternormalisasi enam keadaan lain. Keadaan awal |s⟩=1/√8 ∑ₓ|x⟩=cos θ |bad⟩ + sin θ |good⟩, dengan sin²(θ/2)=M/N=1/4 dan θ=π/3. [S-2] [S-4]</p>
<h4>Definisi &amp; notasi</h4><p>Oracle membalik tanda amplitudo solusi; difusi mencerminkan keadaan terhadap |s⟩. Pada bidang |good⟩, |bad⟩, iterasi Grover memutar keadaan sebesar 2θ. Dengan konvensi ini, probabilitas sukses setelah k iterasi ialah sin²((2k+1)θ). [S-2] [S-4] [S-5]</p>
<h4>Rumus &amp; prosedur</h4><p>Awalnya setiap basis komputasi beramplitudo 1/√8. Setelah oracle, amplitudo |101⟩ dan |110⟩ menjadi −1/√8; enam lainnya tetap 1/√8. Setelah difusi, amplitudo tiap solusi 3/√8 dan tiap bukan solusi 1/√8. Keadaan akhir √(3/4)|good⟩ + 1/2|bad⟩ setara dengan amplitudo 1/√2 pada tiap solusi dan nol pada enam keadaan lain. Karena θ=π/3, P(k=1)=sin²(3θ)=1. [S-2] [S-4]</p>
<h4>Contoh &amp; latihan</h4><p>Setelah oracle, rata-rata amplitudo ialah 1/(2√8). Refleksi 2 kali rata-rata dikurangi amplitudo lama memberi 3/√8 pada tiap solusi dan 1/√8 pada keadaan lain. Periksa normalisasi dengan jumlah kuadrat amplitudo, lalu hitung k=0 memakai P(0)=M/N=1/4. [S-2] [S-4]</p>
<h4>Batas Cakupan</h4><p>Keberhasilan tepat pada k=1 berlaku untuk M=2 dan N=8, bukan jaminan satu iterasi selalu optimal atau peluang satu bertahan pada rangkaian bising dan implementasi fisik. [S-4] [S-5]</p>
<h4>Keterkaitan</h4><p>Pembuktian ini melengkapi pengantar Grover dengan vektor keadaan eksplisit. Batas dan variasi iterasi dibahas bersama analisis pencarian kuantum dan amplifikasi amplitudo. [S-2] [S-4] [S-5]</p>
<h4>Kesalahan umum</h4><p>Jangan campur definisi sudut: di sini sin²(θ/2)=M/N, sehingga θ=π/3. Mengubah definisi tanpa mengubah rumus iterasi mengacaukan hasil. Pastikan P=1 berasal dari dua amplitudo solusi, bukan satu keadaan saja. [S-4] [S-5]</p>
</details>
<details>
<summary><h3>C. Audit Dampak Kriptografi untuk Organisasi Berbasis Inventaris Kunci</h3></summary>
<p><strong>Catatan:</strong> Audit ini menerjemahkan dampak algoritma kuantum menjadi inventaris dan prioritas migrasi. Bedakan primitive rentan Shor dari simetris dan hash; petakan fungsi standar pascakuantum NIST tanpa menganggap satu algoritma mengganti seluruh sistem. [S-1] [S-6] [S-8]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Inventarisasi kunci dan dependensi, tandai risiko komputasi kuantum, lalu prioritaskan transisi. Kaitkan penggantian kunci-berbagi dan tanda tangan dengan FIPS 203, FIPS 204, dan FIPS 205. [S-8]</p>
<h4>Poin bahasan</h4><p>Kelompokkan aset menurut penggunaan RSA, ECC, AES, SHA: sertifikat, tanda tangan, pertukaran kunci, penyimpanan, perangkat, protokol, dan masa berlaku data. Shor mengancam faktorisasi RSA serta logaritma diskret ECC. AES dan SHA bukan pengganti mekanisme itu; audit tetap menilai ukuran parameter dan kebijakan keamanan, bukan menganggap keduanya kebal tanpa syarat. [S-1] [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>HNDL (“harvest now, decrypt later”) ialah pengumpulan ciphertext sekarang dengan harapan membukanya kelak. Prioritasnya naik untuk data bernilai tinggi yang harus lama dirahasiakan dan memakai pertukaran kunci rentan. FIPS 203 menetapkan ML-KEM untuk enkapsulasi kunci; FIPS 204 menetapkan ML-DSA dan FIPS 205 menetapkan SLH-DSA untuk tanda tangan digital. [S-8]</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel aset berisi pemilik, fungsi kriptografi, algoritma, ukuran dan lokasi kunci, pihak komunikasi, umur data, serta kedaluwarsa sertifikat. Prioritaskan RSA/ECC untuk pertukaran kunci atau data rahasia jangka panjang; rencanakan ML-KEM sesuai konteks. Petakan tanda tangan RSA/ECC ke evaluasi ML-DSA atau SLH-DSA. Nilai AES dan SHA secara terpisah untuk parameter dan interoperabilitas; ketiga FIPS itu bukan pengganti otomatisnya. [S-6] [S-8]</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tiap alur data, catat lama kebutuhan kerahasiaan, kemungkinan rotasi kunci, dan kemampuan semua pihak memperbarui perangkat lunak. Pisahkan uji interoperabilitas, inventaris dependensi tersembunyi, uji pemulihan, dan pemantauan pascamigrasi. Jelaskan mengapa arsip rahasia jangka panjang lebih mendesak daripada data publik yang segera kedaluwarsa. [S-6] [S-8]</p>
<h4>Batas Cakupan</h4><p>Bab ini bukan panduan konfigurasi produk, rekomendasi ukuran parameter, atau jadwal migrasi universal. FIPS 203–205 mencakup ML-KEM, ML-DSA, dan SLH-DSA, bukan AES atau SHA. [S-8]</p>
<h4>Keterkaitan</h4><p>Estimasi sumber daya faktorisasi memberi konteks teknis; keputusan organisasi tetap memerlukan inventaris dan tata kelola. Standar NIST menjadi titik pemetaan fungsi kriptografi pascakuantum. [S-6] [S-8]</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut ML-KEM sebagai tanda tangan atau ML-DSA dan SLH-DSA sebagai enkapsulasi kunci. Jangan samakan risiko RSA/ECC dengan AES/SHA atau abaikan umur kerahasiaan data dalam prioritas HNDL. [S-1] [S-8]</p>
</details>
<details>
<summary><h3>D. Daftar Periksa Validasi Matematis dan Reprodusibilitas Kode Simulasi</h3></summary>
<p><strong>Catatan:</strong> Daftar ini memeriksa kesesuaian persamaan, sirkuit, hasil simulator, dan klaim naskah. Contoh mandiri dapat dibuat di Qiskit atau Cirq; hasil simulasi harus disertai batas sumber daya dan asumsi perangkat lunak. [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pastikan operasi benar secara matematis, sirkuit dapat direproduksi, dan distribusi ukur sesuai prediksi. Bedakan simulasi ideal dari perangkat fisik. [S-7]</p>
<h4>Poin bahasan</h4><p>Arsipkan versi pustaka dan Python, seed acak, urutan gerbang, endianness, jumlah shot, serta cara memperoleh keadaan atau probabilitas. Buat sirkuit kecil mandiri di Qiskit atau Cirq dan bandingkan vektor keadaan simulator dengan perhitungan analitis. Batas qubit bergantung pada memori, jenis simulasi, dan perangkat keras; tidak ada satu angka universal. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Gerbang ideal ialah matriks uniter U dengan U†U=I. Keadaan ternormalisasi memenuhi ⟨ψ|ψ⟩=1. Probabilitas ukur dalam suatu basis ialah kuadrat modulus amplitudo; frekuensi shot terbatas dapat berbeda dari probabilitas teoretis. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung U†U dan bandingkan dengan I dalam toleransi numerik yang dinyatakan. Periksa normalisasi sebelum ukur, hitung p(x)=|⟨x|ψ⟩|², dan verifikasi ∑ₓp(x)=1. Jalankan sirkuit dengan konfigurasi terdokumentasi; bandingkan distribusi empiris dan teoretis, serta laporkan jumlah shot dan ukuran selisih. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Implementasikan satu iterasi Grover untuk delapan keadaan dan dua solusi. Cocokkan amplitudo analitis: 1/√2 pada tiap solusi dan nol pada lainnya. Ulangi dengan seed atau jumlah shot berbeda; jelaskan perubahan hitungan sampel saat probabilitas ideal tetap. [S-2] [S-7]</p>
<h4>Batas Cakupan</h4><p>Validasi simulator tidak membuktikan ketahanan terhadap noise, kesalahan kalibrasi, atau batas perangkat nyata. Ukuran simulasi bukan kapasitas universal karena representasi keadaan, operator, dan perangkat berbeda. [S-7]</p>
<h4>Keterkaitan</h4><p>Praktik ini menyatukan bukti matematis Shor dan Grover dengan reproduksibilitas naskah teknis. Dokumentasi membedakan klaim teori, hasil kode, dan batas simulasi. [S-7]</p>
<h4>Kesalahan umum</h4><p>Hindari mengabaikan urutan bit, hanya menguji normalisasi tanpa distribusi, atau menganggap banyak shot membuktikan sirkuit benar. Catat apakah simulator menghasilkan keadaan ideal, sampling, atau model noise. [S-7]</p>
</details>
<details>
<summary><h3>E. Batas Akhir Cakupan Buku 10 dan Jembatan ke Buku 11 serta 12</h3></summary>
<p><strong>Catatan:</strong> Penutup menandai cakupan Buku 10 dan menyerahkan topik berdekatan kepada buku lain. Peta kesinambungan menghubungkan komputasi, koreksi kesalahan, dan komunikasi kuantum tanpa mengulang materi inti. [S-7]</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tegaskan batas Algoritma Shor dan Grover, bahan untuk Buku 11 tentang Koreksi Kesalahan Kuantum, serta posisi QKD sebagai jembatan ke Buku 12. [S-7]</p>
<h4>Poin bahasan</h4><p>Buku 10 mencakup prinsip, analisis, contoh, dan evaluasi Shor serta Grover, termasuk dampak kriptografi dan validasi simulasi. Buku 11 membahas perlindungan informasi kuantum dari kesalahan selama komputasi; Buku 12 membahas protokol dan penggunaan QKD dalam komunikasi kuantum. [S-7]</p>
<h4>Definisi &amp; notasi</h4><p>Peta kesinambungan: algoritma dan komputasi → koreksi kesalahan kuantum → komunikasi kuantum dan QKD. Panah menunjukkan arah pengembangan materi, bukan kesamaan algoritma atau prosedur. [S-7]</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Buku 11, dokumentasikan asumsi rangkaian, sumber kesalahan yang belum dimodelkan, dan klaim yang memerlukan bahasan koreksi kesalahan; jangan masukkan uraian kode koreksi di bab ini. Untuk Buku 12, tandai komunikasi dan QKD sebagai rujukan silang, terpisah dari faktorisasi Shor dan pencarian Grover. [S-7]</p>
<h4>Contoh &amp; latihan</h4><p>Buat ringkasan satu halaman berisi hasil N=21, amplitudo Grover untuk M=2 dan N=8, serta status validasi simulasi. Catat terpisah pertanyaan terbuka Buku 11 tentang reliabilitas operasi dan Buku 12 tentang QKD; jangan jawab dengan materi yang belum dibahas. [S-7]</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak mengajarkan konstruksi kode koreksi, ambang toleransi kesalahan, atau protokol QKD. Rujukan itu merupakan batas editorial dan jalur bacaan, bukan isi teknis Buku 10. [S-7]</p>
<h4>Keterkaitan</h4><p>Buku 11 memperluas perhatian dari algoritma ideal ke keandalan komputasi kuantum; Buku 12 dari pemrosesan informasi ke komunikasi kuantum dan QKD. Keduanya menjaga kesinambungan tanpa mengaburkan tujuan buku ini. [S-7]</p>
<h4>Kesalahan umum</h4><p>Jangan anggap simulasi ideal menggantikan koreksi kesalahan, menyebut QKD algoritma pencarian, atau menyajikan materi buku lanjutan seolah telah dibuktikan di sini. Jaga rujukan silang dan batas topik. [S-7]</p>
</details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S-1]</strong> Shor, P. W. (1997). Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer. SIAM Journal on Computing, 26(5), 1484–1509. DOI: 10.1137/S0097539795293172. https://epubs.siam.org/doi/10.1137/S0097539795293172</li>
  <li><strong>[S-2]</strong> Grover, L. K. (1996). A fast quantum mechanical algorithm for database search. Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC), hlm. 212–219. DOI: 10.1145/237814.237866. https://arxiv.org/abs/quant-ph/9605043</li>
  <li><strong>[S-3]</strong> Bennett, C. H., Bernstein, E., Brassard, G., dan Vazirani, U. (1997). Strengths and Weaknesses of Quantum Computing. SIAM Journal on Computing, 26(5), 1510–1523. DOI: 10.1137/S0097539796300933. https://epubs.siam.org/doi/10.1137/S0097539796300933</li>
  <li><strong>[S-4]</strong> Boyer, M., Brassard, G., Høyer, P., dan Tapp, A. (1998). Tight Bounds on Quantum Searching. Fortschritte der Physik, 46(4–5), 493–505. arXiv:quant-ph/9605034. https://arxiv.org/abs/quant-ph/9605034</li>
  <li><strong>[S-5]</strong> Brassard, G., Høyer, P., Mosca, M., dan Tapp, A. (2002). Quantum Amplitude Amplification and Estimation. AMS Contemporary Mathematics, 305, 53–74. DOI: 10.1090/conm/305/05215. https://arxiv.org/abs/quant-ph/0005055</li>
  <li><strong>[S-6]</strong> Gidney, C., dan Ekerå, M. (2021). How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits. Quantum, 5, 433. DOI: 10.22331/q-2021-04-15-433. https://quantum-journal.org/papers/q-2021-04-15-433/</li>
  <li><strong>[S-7]</strong> Nielsen, M. A., dan Chuang, I. L. (2010). Quantum Computation and Quantum Information (10th Anniversary Edition). Cambridge University Press. ISBN 978-1-107-00217-3. DOI: 10.1017/CBO9780511976667. https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE</li>
  <li><strong>[S-8]</strong> NIST (2024). Post-Quantum Cryptography FIPS Approved: FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), dan FIPS 205 (SLH-DSA). National Institute of Standards and Technology, 13 Agustus 2024. https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved</li>
</ul>
