<h1>Model Mekanika: Pendulum, Pegas, dan Getaran Teredam</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> pendulum sederhana serta tak-linear, massa-pegas teredam-terpaksa, resonansi mekanis, energi osilator, dan reduksi model orde dua ke sistem orde satu; teori stabilitas serta analisis nonliniernya menjadi milik rumpun 06, dan penyelesaian numeriknya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan pemodelan mekanika</h2></summary>
<p><strong>Catatan:</strong> Menurunkan hukum Newton, gaya pegas Hooke, dan gaya redam viskos ke PDB orde dua.</p>

  <details>
  <summary><h3>A. Penerapan hukum II Newton pada gerak satu dimensi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan penerapan hukum ii newton pada gerak satu dimensi dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip penerapan hukum ii newton pada gerak satu dimensi pada gagasan pemodelan mekanika dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal penerapan hukum ii newton pada gerak satu dimensi mengacu pada standar baku gagasan pemodelan mekanika dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi penerapan hukum ii newton pada gerak satu dimensi: bentuk ketaksamaan pengapit untuk besaran di gagasan pemodelan mekanika sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.1: Menjumlahkan gaya pegas F_s = −kx, redam F_d = −cx′, dan luar F(t) memberi m x″ + c x′ + k x = F(t). (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus penerapan hukum ii newton pada gerak satu dimensi terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman penerapan hukum ii newton pada gerak satu dimensi menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi penerapan hukum ii newton pada gerak satu dimensi ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Hooke dan konstanta kekakuan pegas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hukum hooke dan konstanta kekakuan pegas dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip hukum hooke dan konstanta kekakuan pegas pada gagasan pemodelan mekanika dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik hukum hooke dan konstanta kekakuan pegas, besaran utama didefinisikan eksplisit sesuai konteks gagasan pemodelan mekanika beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik hukum hooke dan konstanta kekakuan pegas: tuliskan persamaan pengatur gagasan pemodelan mekanika, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.2: Beban 20 N yang meregangkan pegas sejauh 0,1 m menentukan konstanta kekakuan k = 200 N/m. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja hukum hooke dan konstanta kekakuan pegas menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Pemahaman hukum hooke dan konstanta kekakuan pegas menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada hukum hooke dan konstanta kekakuan pegas: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Gaya redam viskos sebanding kecepatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis gaya redam viskos sebanding kecepatan dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip gaya redam viskos sebanding kecepatan pada gagasan pemodelan mekanika dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja gaya redam viskos sebanding kecepatan membedakan pernyataan lokal maupun global agar langkah verifikasi pada gagasan pemodelan mekanika tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa gaya redam viskos sebanding kecepatan: substitusikan balik solusi ke persamaan gagasan pemodelan mekanika dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.3: Peredam fluida memberi gaya lawan −c x′ dengan satuan konstanta c berupa N·s/m. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Fokus gaya redam viskos sebanding kecepatan terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Temuan gaya redam viskos sebanding kecepatan memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi gaya redam viskos sebanding kecepatan ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Keseimbangan statis dan penghilangan gravitasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan keseimbangan statis dan penghilangan gravitasi dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip keseimbangan statis dan penghilangan gravitasi pada gagasan pemodelan mekanika dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis keseimbangan statis dan penghilangan gravitasi dikunci di lingkungan gagasan pemodelan mekanika menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik keseimbangan statis dan penghilangan gravitasi: tuliskan persamaan pengatur gagasan pemodelan mekanika, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.4: Peregangan awal x_st = mg/k saling meniadakan dengan berat mg sehingga koordinat dari setimbang bebas gravitasi. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Uraian keseimbangan statis dan penghilangan gravitasi dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman keseimbangan statis dan penghilangan gravitasi menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi keseimbangan statis dan penghilangan gravitasi ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>E. Syarat awal posisi dan kecepatan sistem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan syarat awal posisi dan kecepatan sistem dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip syarat awal posisi dan kecepatan sistem pada gagasan pemodelan mekanika dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi syarat awal posisi dan kecepatan sistem mengikuti konvensi gagasan pemodelan mekanika, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa syarat awal posisi dan kecepatan sistem: substitusikan balik solusi ke persamaan gagasan pemodelan mekanika dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.5: Menentukan lintasan gerak unik menuntut pasangan posisi x(0) dan kecepatan awal x′(0). (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian syarat awal posisi dan kecepatan sistem dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman syarat awal posisi dan kecepatan sistem menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik syarat awal posisi dan kecepatan sistem, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi satuan SI seluruh suku persamaan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan verifikasi satuan si seluruh suku persamaan dalam konteks gagasan pemodelan mekanika secara sahih (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip verifikasi satuan si seluruh suku persamaan pada gagasan pemodelan mekanika dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal verifikasi satuan si seluruh suku persamaan mengacu pada standar baku gagasan pemodelan mekanika dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa verifikasi satuan si seluruh suku persamaan: substitusikan balik solusi ke persamaan gagasan pemodelan mekanika dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 1.6: Setiap suku m x″, c x′, dan k x harus sama-sama bersatuan newton (kg·m/s²). (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan verifikasi satuan si seluruh suku persamaan tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan verifikasi satuan si seluruh suku persamaan memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam verifikasi satuan si seluruh suku persamaan, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Massa pegas tanpa redaman</h2></summary>
<p><strong>Catatan:</strong> Membahas osilasi harmonik bebas, frekuensi sudut alami, amplitudo, dan fase awal.</p>

  <details>
  <summary><h3>A. Persamaan harmonik bebas m x″ + k x = 0</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi persamaan harmonik bebas m x″ + k x = 0 dalam konteks massa pegas tanpa redaman secara sahih (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip persamaan harmonik bebas m x″ + k x = 0 pada massa pegas tanpa redaman dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi persamaan harmonik bebas m x″ + k x = 0 dalam massa pegas tanpa redaman memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja persamaan harmonik bebas m x″ + k x = 0: (1) identifikasi parameter diketahui, (2) pilih rumus inti massa pegas tanpa redaman, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.1: Untuk m = 2 kg dan k = 18 N/m, diperoleh x″ + 9x = 0 dengan solusi c₁ cos(3t) + c₂ sin(3t). (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian persamaan harmonik bebas m x″ + k x = 0 menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman persamaan harmonik bebas m x″ + k x = 0 menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada persamaan harmonik bebas m x″ + k x = 0: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung frekuensi sudut alami dan periode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menghitung frekuensi sudut alami dan periode dalam konteks massa pegas tanpa redaman secara sahih (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menghitung frekuensi sudut alami dan periode pada massa pegas tanpa redaman dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis menghitung frekuensi sudut alami dan periode dikunci di lingkungan massa pegas tanpa redaman menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menghitung frekuensi sudut alami dan periode pada massa pegas tanpa redaman: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.2: Nilai ω₀ = √(k/m) = 3 rad/s memberi periode gerak T = 2π/3 ≈ 2,0944 detik. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung frekuensi sudut alami dan periode tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep menghitung frekuensi sudut alami dan periode memperkuat materi Bab 1 dan langsung dipakai sebagai pijakan pengerjaan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam menghitung frekuensi sudut alami dan periode, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk amplitudo-fase R cos(ω₀t − δ)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji bentuk amplitudo-fase r cos(ω₀t − δ) dalam konteks massa pegas tanpa redaman secara sahih (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip bentuk amplitudo-fase r cos(ω₀t − δ) pada massa pegas tanpa redaman dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis bentuk amplitudo-fase r cos(ω₀t − δ) dikunci di lingkungan massa pegas tanpa redaman menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja bentuk amplitudo-fase r cos(ω₀t − δ): (1) identifikasi parameter diketahui, (2) pilih rumus inti massa pegas tanpa redaman, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.3: Jika x(0) = 0,2 m dan x′(0) = 0, amplitudo gerak R = 0,2 m dengan sudut fasa δ = 0. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian bentuk amplitudo-fase r cos(ω₀t − δ) dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Hasil pada bentuk amplitudo-fase r cos(ω₀t − δ) membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada bentuk amplitudo-fase r cos(ω₀t − δ): mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh kenaikan massa atau kekakuan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pengaruh kenaikan massa atau kekakuan dalam konteks massa pegas tanpa redaman secara sahih (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip pengaruh kenaikan massa atau kekakuan pada massa pegas tanpa redaman dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal pengaruh kenaikan massa atau kekakuan mengacu pada standar baku massa pegas tanpa redaman dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik pengaruh kenaikan massa atau kekakuan: tuliskan persamaan pengatur massa pegas tanpa redaman, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.4: Memperbesar kekakuan k empat kali lipat menggandakan frekuensi sudut ω₀ dan memotong periode setengah. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus pengaruh kenaikan massa atau kekakuan terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis pengaruh kenaikan massa atau kekakuan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pengaruh kenaikan massa atau kekakuan adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Kemandirian periode terhadap amplitudo awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kemandirian periode terhadap amplitudo awal dalam konteks massa pegas tanpa redaman secara sahih (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip kemandirian periode terhadap amplitudo awal pada massa pegas tanpa redaman dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis kemandirian periode terhadap amplitudo awal dikunci di lingkungan massa pegas tanpa redaman menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik kemandirian periode terhadap amplitudo awal: tuliskan persamaan pengatur massa pegas tanpa redaman, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 2.5: Pada sistem linear tanpa redaman, simpangan awal 0,1 m maupun 0,5 m tetap memiliki periode T yang sama. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kemandirian periode terhadap amplitudo awal tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan kemandirian periode terhadap amplitudo awal menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kemandirian periode terhadap amplitudo awal: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Massa pegas teredam</h2></summary>
<p><strong>Catatan:</strong> Menambahkan gaya redaman viskos dan menganalisis persamaan karakteristik.</p>

  <details>
  <summary><h3>A. Penyusunan persamaan karakteristik kuadrat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi penyusunan persamaan karakteristik kuadrat dalam konteks massa pegas teredam secara sahih (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip penyusunan persamaan karakteristik kuadrat pada massa pegas teredam dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi penyusunan persamaan karakteristik kuadrat mengikuti konvensi massa pegas teredam, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa penyusunan persamaan karakteristik kuadrat: substitusikan balik solusi ke persamaan massa pegas teredam dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.1: Substitusi x = eʳᵗ ke m x″ + c x′ + k x = 0 menghasilkan m r² + c r + k = 0. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup penyusunan persamaan karakteristik kuadrat mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan penyusunan persamaan karakteristik kuadrat memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada penyusunan persamaan karakteristik kuadrat: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Makna fisis bagian real negatif akar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan makna fisis bagian real negatif akar dalam konteks massa pegas teredam secara sahih (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip makna fisis bagian real negatif akar pada massa pegas teredam dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik makna fisis bagian real negatif akar, besaran utama didefinisikan eksplisit sesuai konteks massa pegas teredam beserta syarat domain dan satuan konsisten (Simmons, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur makna fisis bagian real negatif akar pada massa pegas teredam: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.2: Suku e⁻ᶜᵗ/⁽²ᵐ⁾ bertindak sebagai selubung peluruhan eksponensial yang menghentikan gerak seiring waktu. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian makna fisis bagian real negatif akar dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Temuan makna fisis bagian real negatif akar memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di makna fisis bagian real negatif akar adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung rasio redaman takberdimensi ζ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menghitung rasio redaman takberdimensi ζ dalam konteks massa pegas teredam secara sahih (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menghitung rasio redaman takberdimensi ζ pada massa pegas teredam dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menghitung rasio redaman takberdimensi ζ mengacu pada standar baku massa pegas teredam dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik menghitung rasio redaman takberdimensi ζ: tuliskan persamaan pengatur massa pegas teredam, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.3: Dengan ζ = c/(2√(mk)), sistem m=1, k=9, c=3 memiliki ζ = 0,5 (teredam kurang kritis). (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menghitung rasio redaman takberdimensi ζ tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep menghitung rasio redaman takberdimensi ζ memperkuat materi Bab 2 dan langsung dipakai sebagai pijakan pengerjaan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam menghitung rasio redaman takberdimensi ζ, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>D. Waktu relaksasi peluruhan amplitudo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir waktu relaksasi peluruhan amplitudo dalam konteks massa pegas teredam secara sahih (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip waktu relaksasi peluruhan amplitudo pada massa pegas teredam dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal waktu relaksasi peluruhan amplitudo mengacu pada standar baku massa pegas teredam dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung waktu relaksasi peluruhan amplitudo: gunakan substitusi baku massa pegas teredam, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.4: Untuk x″ + 2x′ + 5x = 0, faktor e⁻ᵗ menyusut menjadi e⁻¹ ≈ 0,3679 setelah 1 detik. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup waktu relaksasi peluruhan amplitudo mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Hasil pada waktu relaksasi peluruhan amplitudo membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di waktu relaksasi peluruhan amplitudo adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan posisi dan kecepatan dari syarat awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan menentukan posisi dan kecepatan dari syarat awal dalam konteks massa pegas teredam secara sahih (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip menentukan posisi dan kecepatan dari syarat awal pada massa pegas teredam dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi menentukan posisi dan kecepatan dari syarat awal dalam massa pegas teredam memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa menentukan posisi dan kecepatan dari syarat awal: substitusikan balik solusi ke persamaan massa pegas teredam dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 3.5: Konstanta integrasi diperoleh langsung dari substitusi t = 0 pada x(t) dan turunannya x′(t). (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus menentukan posisi dan kecepatan dari syarat awal terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Hasil pada menentukan posisi dan kecepatan dari syarat awal membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di menentukan posisi dan kecepatan dari syarat awal adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Peredaman kurang kritis dan lebih kritis</h2></summary>
<p><strong>Catatan:</strong> Membandingkan ketiga rezim redaman berdasarkan tanda diskriminan Δ = c² − 4mk.</p>

  <details>
  <summary><h3>A. Gerak kurang kritis (Δ negatif, ζ kurang dari 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan gerak kurang kritis (δ negatif, ζ kurang dari 1) dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip gerak kurang kritis (δ negatif, ζ kurang dari 1) pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi gerak kurang kritis (δ negatif, ζ kurang dari 1) mengikuti konvensi peredaman kurang kritis dan lebih kritis, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa gerak kurang kritis (δ negatif, ζ kurang dari 1): substitusikan balik solusi ke persamaan peredaman kurang kritis dan lebih kritis dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.1: Pada x″ + 2x′ + 5x = 0, akar r = −1 ± 2i menghasilkan osilasi teredam berfrekuensi kuasi ω_d = 2 rad/s. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Uraian gerak kurang kritis (δ negatif, ζ kurang dari 1) dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman gerak kurang kritis (δ negatif, ζ kurang dari 1) menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada gerak kurang kritis (δ negatif, ζ kurang dari 1): melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>B. Gerak redaman kritis (Δ = 0, ζ = 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji gerak redaman kritis (δ = 0, ζ = 1) dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip gerak redaman kritis (δ = 0, ζ = 1) pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi gerak redaman kritis (δ = 0, ζ = 1) mengikuti konvensi peredaman kurang kritis dan lebih kritis, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gerak redaman kritis (δ = 0, ζ = 1) pada peredaman kurang kritis dan lebih kritis: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.2: Untuk m = 1 kg dan k = 9 N/m, c_crit = 2√(mk) = 6 N·s/m memberi solusi (A + Bt)e⁻³ᵗ. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Uraian gerak redaman kritis (δ = 0, ζ = 1) dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep gerak redaman kritis (δ = 0, ζ = 1) memperkuat materi Bab 3 dan langsung dipakai sebagai pijakan pengerjaan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi gerak redaman kritis (δ = 0, ζ = 1) ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Gerak lebih kritis (Δ positif, ζ lebih dari 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi gerak lebih kritis (δ positif, ζ lebih dari 1) dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip gerak lebih kritis (δ positif, ζ lebih dari 1) pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja gerak lebih kritis (δ positif, ζ lebih dari 1) membedakan pernyataan lokal maupun global agar langkah verifikasi pada peredaman kurang kritis dan lebih kritis tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi gerak lebih kritis (δ positif, ζ lebih dari 1): bentuk ketaksamaan pengapit untuk besaran di peredaman kurang kritis dan lebih kritis sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.3: Pada x″ + 10x′ + 9x = 0, akar real −1 dan −9 menghasilkan A e⁻ᵗ + B e⁻⁹ᵗ tanpa osilasi. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup gerak lebih kritis (δ positif, ζ lebih dari 1) mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Keterampilan gerak lebih kritis (δ positif, ζ lebih dari 1) menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada gerak lebih kritis (δ positif, ζ lebih dari 1): mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan kecepatan kembali ke setimbang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis membandingkan kecepatan kembali ke setimbang dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip membandingkan kecepatan kembali ke setimbang pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik membandingkan kecepatan kembali ke setimbang, besaran utama didefinisikan eksplisit sesuai konteks peredaman kurang kritis dan lebih kritis beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi membandingkan kecepatan kembali ke setimbang: bentuk ketaksamaan pengapit untuk besaran di peredaman kurang kritis dan lebih kritis sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.4: Redaman kritis kembali ke kesetimbangan lebih cepat daripada lebih kritis karena tidak tertahan akar lambat −1. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup membandingkan kecepatan kembali ke setimbang mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Pemahaman membandingkan kecepatan kembali ke setimbang menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik membandingkan kecepatan kembali ke setimbang, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Pengurangan logaritmik pada osilasi kurang kritis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi pengurangan logaritmik pada osilasi kurang kritis dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip pengurangan logaritmik pada osilasi kurang kritis pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis pengurangan logaritmik pada osilasi kurang kritis dikunci di lingkungan peredaman kurang kritis dan lebih kritis menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa pengurangan logaritmik pada osilasi kurang kritis: substitusikan balik solusi ke persamaan peredaman kurang kritis dan lebih kritis dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.5: Rasio dua puncak berurutan e^(−α T_d) memudahkan pengukuran konstanta redaman c di laboratorium. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja pengurangan logaritmik pada osilasi kurang kritis menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Alur analisis pengurangan logaritmik pada osilasi kurang kritis melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik pengurangan logaritmik pada osilasi kurang kritis, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan syarat ketiga rezim redaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir ringkasan syarat ketiga rezim redaman dalam konteks peredaman kurang kritis dan lebih kritis secara sahih (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip ringkasan syarat ketiga rezim redaman pada peredaman kurang kritis dan lebih kritis dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis ringkasan syarat ketiga rezim redaman dikunci di lingkungan peredaman kurang kritis dan lebih kritis menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung ringkasan syarat ketiga rezim redaman: gunakan substitusi baku peredaman kurang kritis dan lebih kritis, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 4.6: Cukup periksa apakah c lebih kecil, sama dengan, atau lebih besar dari nilai kritis 2√(mk). (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja ringkasan syarat ketiga rezim redaman menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep ringkasan syarat ketiga rezim redaman memperkuat materi Bab 3 dan langsung dipakai sebagai pijakan pengerjaan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada ringkasan syarat ketiga rezim redaman: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Massa pegas terpaksa</h2></summary>
<p><strong>Catatan:</strong> Menganalisis getaran yang didorong gaya sinusoid beserta respons transien dan tunak.</p>

  <details>
  <summary><h3>A. Persamaan gerak dengan gaya luar F₀ cos(ωt)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir persamaan gerak dengan gaya luar f₀ cos(ωt) dalam konteks massa pegas terpaksa secara sahih (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip persamaan gerak dengan gaya luar f₀ cos(ωt) pada massa pegas terpaksa dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis persamaan gerak dengan gaya luar f₀ cos(ωt) dikunci di lingkungan massa pegas terpaksa menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa persamaan gerak dengan gaya luar f₀ cos(ωt): substitusikan balik solusi ke persamaan massa pegas terpaksa dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.1: Solusi umum terpecah menjadi x_h(t) (transien akibat syarat awal) ditambah x_p(t) (tunak akibat gaya luar). (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Uraian persamaan gerak dengan gaya luar f₀ cos(ωt) dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep persamaan gerak dengan gaya luar f₀ cos(ωt) memperkuat materi Bab 4 dan langsung dipakai sebagai pijakan pengerjaan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi persamaan gerak dengan gaya luar f₀ cos(ωt) ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>B. Mencari respons tunak lewat koefisien tak tentu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mencari respons tunak lewat koefisien tak tentu dalam konteks massa pegas terpaksa secara sahih (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip mencari respons tunak lewat koefisien tak tentu pada massa pegas terpaksa dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi mencari respons tunak lewat koefisien tak tentu mengikuti konvensi massa pegas terpaksa, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa mencari respons tunak lewat koefisien tak tentu: substitusikan balik solusi ke persamaan massa pegas terpaksa dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.2: Tebakan x_p = A cos(ωt) + B sin(ωt) disubstitusikan langsung ke persamaan untuk menyamakan koefisien. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus mencari respons tunak lewat koefisien tak tentu terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mencari respons tunak lewat koefisien tak tentu menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi mencari respons tunak lewat koefisien tak tentu ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Rumus amplitudo respons tunak A(ω)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis rumus amplitudo respons tunak a(ω) dalam konteks massa pegas terpaksa secara sahih (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip rumus amplitudo respons tunak a(ω) pada massa pegas terpaksa dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal rumus amplitudo respons tunak a(ω) mengacu pada standar baku massa pegas terpaksa dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi rumus amplitudo respons tunak a(ω): bentuk ketaksamaan pengapit untuk besaran di massa pegas terpaksa sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.3: Diperoleh A(ω) = F₀ / √((k − mω²)² + c²ω²) yang bergantung pada frekuensi dorong ω. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja rumus amplitudo respons tunak a(ω) menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan rumus amplitudo respons tunak a(ω) menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada rumus amplitudo respons tunak a(ω): mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Sudut ketinggalan fase respons terhadap gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sudut ketinggalan fase respons terhadap gaya dalam konteks massa pegas terpaksa secara sahih (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip sudut ketinggalan fase respons terhadap gaya pada massa pegas terpaksa dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja sudut ketinggalan fase respons terhadap gaya membedakan pernyataan lokal maupun global agar langkah verifikasi pada massa pegas terpaksa tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi sudut ketinggalan fase respons terhadap gaya: bentuk ketaksamaan pengapit untuk besaran di massa pegas terpaksa sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.4: Pada frekuensi ω sangat besar melampaui ω₀, fase gerak tertinggal mendekati π radian terhadap gaya dorong. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Fokus sudut ketinggalan fase respons terhadap gaya terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Temuan sudut ketinggalan fase respons terhadap gaya memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada sudut ketinggalan fase respons terhadap gaya: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Dominasi respons tunak setelah waktu cukup lama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi dominasi respons tunak setelah waktu cukup lama dalam konteks massa pegas terpaksa secara sahih (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip dominasi respons tunak setelah waktu cukup lama pada massa pegas terpaksa dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja dominasi respons tunak setelah waktu cukup lama membedakan pernyataan lokal maupun global agar langkah verifikasi pada massa pegas terpaksa tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung dominasi respons tunak setelah waktu cukup lama: gunakan substitusi baku massa pegas terpaksa, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 5.5: Bila c positif, suku homogen x_h(t) meluruh menuju nol sehingga gerak akhir mengikuti gaya luar. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian dominasi respons tunak setelah waktu cukup lama dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Alur analisis dominasi respons tunak setelah waktu cukup lama melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik dominasi respons tunak setelah waktu cukup lama, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Resonansi mekanis</h2></summary>
<p><strong>Catatan:</strong> Mengkaji resonansi murni tanpa redaman, pelayangan, dan puncak resonansi teredam.</p>

  <details>
  <summary><h3>A. Resonansi murni pada sistem tanpa redaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir resonansi murni pada sistem tanpa redaman dalam konteks resonansi mekanis secara sahih (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip resonansi murni pada sistem tanpa redaman pada resonansi mekanis dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis resonansi murni pada sistem tanpa redaman dikunci di lingkungan resonansi mekanis menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung resonansi murni pada sistem tanpa redaman: gunakan substitusi baku resonansi mekanis, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.1: Persamaan x″ + 9x = 6 cos(3t) memiliki solusi partikular t sin(3t) yang amplitudonya tumbuh linear. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian resonansi murni pada sistem tanpa redaman menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Temuan resonansi murni pada sistem tanpa redaman memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik resonansi murni pada sistem tanpa redaman, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Fenomena pelayangan (beat) dekat resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan fenomena pelayangan (beat) dekat resonansi dalam konteks resonansi mekanis secara sahih (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip fenomena pelayangan (beat) dekat resonansi pada resonansi mekanis dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik fenomena pelayangan (beat) dekat resonansi, besaran utama didefinisikan eksplisit sesuai konteks resonansi mekanis beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja fenomena pelayangan (beat) dekat resonansi: (1) identifikasi parameter diketahui, (2) pilih rumus inti resonansi mekanis, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.2: Saat ω mendekati ω₀ tanpa redaman, superposisi dua kosinus membentuk selubung amplitudo lambat |ω − ω₀|/2. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup fenomena pelayangan (beat) dekat resonansi mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan fenomena pelayangan (beat) dekat resonansi memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam fenomena pelayangan (beat) dekat resonansi, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Frekuensi puncak resonansi sistem teredam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji frekuensi puncak resonansi sistem teredam dalam konteks resonansi mekanis secara sahih (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip frekuensi puncak resonansi sistem teredam pada resonansi mekanis dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi frekuensi puncak resonansi sistem teredam mengikuti konvensi resonansi mekanis, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung frekuensi puncak resonansi sistem teredam: gunakan substitusi baku resonansi mekanis, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.3: Turunan penyebut A(ω) nol di ω_r = √(ω₀² − c²/(2m²)), selalu sedikit di bawah ω₀. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan frekuensi puncak resonansi sistem teredam tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep frekuensi puncak resonansi sistem teredam memperkuat materi Bab 5 dan langsung dipakai sebagai pijakan pengerjaan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di frekuensi puncak resonansi sistem teredam adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>D. Syarat lenyapnya puncak resonansi pada redaman besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan syarat lenyapnya puncak resonansi pada redaman besar dalam konteks resonansi mekanis secara sahih (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip syarat lenyapnya puncak resonansi pada redaman besar pada resonansi mekanis dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi syarat lenyapnya puncak resonansi pada redaman besar dalam resonansi mekanis memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa syarat lenyapnya puncak resonansi pada redaman besar: substitusikan balik solusi ke persamaan resonansi mekanis dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.4: Jika c² ≥ 2mk (yaitu ζ ≥ 1/√2 ≈ 0,7071), puncak resonansi menghilang dan A(ω) turun monoton. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian syarat lenyapnya puncak resonansi pada redaman besar menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis syarat lenyapnya puncak resonansi pada redaman besar melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik syarat lenyapnya puncak resonansi pada redaman besar, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Contoh praktis bahaya resonansi struktur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan contoh praktis bahaya resonansi struktur dalam konteks resonansi mekanis secara sahih (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip contoh praktis bahaya resonansi struktur pada resonansi mekanis dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal contoh praktis bahaya resonansi struktur mengacu pada standar baku resonansi mekanis dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik contoh praktis bahaya resonansi struktur: tuliskan persamaan pengatur resonansi mekanis, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 6.5: Penyesuaian frekuensi langkah atau angin dengan ω₀ jembatan menuntut redaman memadai agar amplitudo terkendali. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan contoh praktis bahaya resonansi struktur tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh praktis bahaya resonansi struktur memperkuat materi Bab 5 dan langsung dipakai sebagai pijakan pengerjaan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik contoh praktis bahaya resonansi struktur, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pendulum sederhana linearisasi</h2></summary>
<p><strong>Catatan:</strong> Menurunkan model pendulum kecil menggunakan aproksimasi sin θ ≈ θ.</p>

  <details>
  <summary><h3>A. Penurunan persamaan momen sudut pendulum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi penurunan persamaan momen sudut pendulum dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip penurunan persamaan momen sudut pendulum pada pendulum sederhana linearisasi dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja penurunan persamaan momen sudut pendulum membedakan pernyataan lokal maupun global agar langkah verifikasi pada pendulum sederhana linearisasi tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penurunan persamaan momen sudut pendulum pada pendulum sederhana linearisasi: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.1: Torsi gravitasi −mgL sin θ disamakan dengan I θ″ = mL² θ″ menghasilkan θ″ + (g/L) sin θ = 0. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Fokus penurunan persamaan momen sudut pendulum terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman penurunan persamaan momen sudut pendulum menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik penurunan persamaan momen sudut pendulum, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi sudut kecil sin θ ≈ θ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi aproksimasi sudut kecil sin θ ≈ θ dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip aproksimasi sudut kecil sin θ ≈ θ pada pendulum sederhana linearisasi dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi aproksimasi sudut kecil sin θ ≈ θ dalam pendulum sederhana linearisasi memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik aproksimasi sudut kecil sin θ ≈ θ: tuliskan persamaan pengatur pendulum sederhana linearisasi, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.2: Pada θ = 0,2 rad (11,5°), galat relatif sin θ dibanding θ hanya sekitar 0,67%. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja aproksimasi sudut kecil sin θ ≈ θ menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan aproksimasi sudut kecil sin θ ≈ θ menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di aproksimasi sudut kecil sin θ ≈ θ adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Frekuensi sudut dan periode pendulum linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis frekuensi sudut dan periode pendulum linear dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip frekuensi sudut dan periode pendulum linear pada pendulum sederhana linearisasi dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik frekuensi sudut dan periode pendulum linear, besaran utama didefinisikan eksplisit sesuai konteks pendulum sederhana linearisasi beserta syarat domain dan satuan konsisten (Simmons, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi frekuensi sudut dan periode pendulum linear: bentuk ketaksamaan pengapit untuk besaran di pendulum sederhana linearisasi sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.3: Dengan L = 0,98 m dan g = 9,8 m/s², diperoleh ω₀ = √10 ≈ 3,1623 rad/s dan T₀ ≈ 1,9869 detik. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian frekuensi sudut dan periode pendulum linear menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil pada frekuensi sudut dan periode pendulum linear membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada frekuensi sudut dan periode pendulum linear: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Kemandirian periode terhadap massa bandul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kemandirian periode terhadap massa bandul dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip kemandirian periode terhadap massa bandul pada pendulum sederhana linearisasi dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal kemandirian periode terhadap massa bandul mengacu pada standar baku pendulum sederhana linearisasi dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa kemandirian periode terhadap massa bandul: substitusikan balik solusi ke persamaan pendulum sederhana linearisasi dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.4: Faktor massa m saling mencoret di kedua ruas sehingga bandul ringan dan berat berayun seirama. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Kajian kemandirian periode terhadap massa bandul menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kemandirian periode terhadap massa bandul menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kemandirian periode terhadap massa bandul: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Solusi posisi sudut untuk simpangan kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir solusi posisi sudut untuk simpangan kecil dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip solusi posisi sudut untuk simpangan kecil pada pendulum sederhana linearisasi dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi solusi posisi sudut untuk simpangan kecil dalam pendulum sederhana linearisasi memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur solusi posisi sudut untuk simpangan kecil pada pendulum sederhana linearisasi: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.5: Dengan θ(0) = θ₀ dan θ′(0) = 0, gerak sudut memenuhi θ(t) = θ₀ cos(ω₀ t). (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup solusi posisi sudut untuk simpangan kecil mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Pemahaman solusi posisi sudut untuk simpangan kecil menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di solusi posisi sudut untuk simpangan kecil adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>F. Batas aman penerapan model pendulum linear</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan batas aman penerapan model pendulum linear dalam konteks pendulum sederhana linearisasi secara sahih (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip batas aman penerapan model pendulum linear pada pendulum sederhana linearisasi dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja batas aman penerapan model pendulum linear membedakan pernyataan lokal maupun global agar langkah verifikasi pada pendulum sederhana linearisasi tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik batas aman penerapan model pendulum linear: tuliskan persamaan pengatur pendulum sederhana linearisasi, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 7.6: Gunakan model linear hanya selama simpangan maksimum tidak melampaui kisaran 15° (0,26 rad). (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan batas aman penerapan model pendulum linear tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep batas aman penerapan model pendulum linear memperkuat materi Bab 6 dan langsung dipakai sebagai pijakan pengerjaan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik batas aman penerapan model pendulum linear, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pendulum tak linear</h2></summary>
<p><strong>Catatan:</strong> Mempertahankan suku sin θ penuh dan menguji perilaku gerak simpangan besar.</p>

  <details>
  <summary><h3>A. Perbedaan struktur linear dan taklinear θ″ + (g/L) sin θ = 0</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0 dalam konteks pendulum tak linear secara sahih (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0 pada pendulum tak linear dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0 dikunci di lingkungan pendulum tak linear menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0: bentuk ketaksamaan pengapit untuk besaran di pendulum tak linear sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.1: Suku sin θ membatasi gaya pemulih maksimum sehingga gerak tidak lagi berbentuk sinusoid murni. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0 menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Pemahaman perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0 menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada perbedaan struktur linear dan taklinear θ″ + (g/l) sin θ = 0: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Galat aproksimasi linear pada simpangan besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir galat aproksimasi linear pada simpangan besar dalam konteks pendulum tak linear secara sahih (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip galat aproksimasi linear pada simpangan besar pada pendulum tak linear dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis galat aproksimasi linear pada simpangan besar dikunci di lingkungan pendulum tak linear menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur galat aproksimasi linear pada simpangan besar pada pendulum tak linear: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.2: Pada sudut 1 rad (57,3°), aproksimasi sin θ ≈ θ meleset sebesar 18,8% dari nilai sebenarnya. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja galat aproksimasi linear pada simpangan besar menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan galat aproksimasi linear pada simpangan besar menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada galat aproksimasi linear pada simpangan besar: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Kesetimbangan bawah dan kesetimbangan terbalik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetimbangan bawah dan kesetimbangan terbalik dalam konteks pendulum tak linear secara sahih (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip kesetimbangan bawah dan kesetimbangan terbalik pada pendulum tak linear dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kesetimbangan bawah dan kesetimbangan terbalik dalam pendulum tak linear memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kesetimbangan bawah dan kesetimbangan terbalik pada pendulum tak linear: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.3: Sudut θ = 0 merupakan kesetimbangan stabil, sedangkan θ = π (berdiri tegak lurus) tak stabil. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kesetimbangan bawah dan kesetimbangan terbalik tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan kesetimbangan bawah dan kesetimbangan terbalik memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada kesetimbangan bawah dan kesetimbangan terbalik: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Gerak berayun (librasi) vs berputar penuh (rotasi)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan gerak berayun (librasi) vs berputar penuh (rotasi) dalam konteks pendulum tak linear secara sahih (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip gerak berayun (librasi) vs berputar penuh (rotasi) pada pendulum tak linear dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik gerak berayun (librasi) vs berputar penuh (rotasi), besaran utama didefinisikan eksplisit sesuai konteks pendulum tak linear beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa gerak berayun (librasi) vs berputar penuh (rotasi): substitusikan balik solusi ke persamaan pendulum tak linear dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.4: Jika energi awal melampaui 2mgL, pendulum berputar penuh melewati puncak alih-alih berayun bolak-balik. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja gerak berayun (librasi) vs berputar penuh (rotasi) menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Temuan gerak berayun (librasi) vs berputar penuh (rotasi) memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam gerak berayun (librasi) vs berputar penuh (rotasi), kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa periode tidak lagi tetap pada simpangan besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mengapa periode tidak lagi tetap pada simpangan besar dalam konteks pendulum tak linear secara sahih (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mengapa periode tidak lagi tetap pada simpangan besar pada pendulum tak linear dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi mengapa periode tidak lagi tetap pada simpangan besar dalam pendulum tak linear memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja mengapa periode tidak lagi tetap pada simpangan besar: (1) identifikasi parameter diketahui, (2) pilih rumus inti pendulum tak linear, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 8.5: Gaya pemulih aktual lebih lemah dari aproksimasi linear sehingga bandul butuh waktu lebih lama kembali. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja mengapa periode tidak lagi tetap pada simpangan besar menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada mengapa periode tidak lagi tetap pada simpangan besar membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Pada praktik mengapa periode tidak lagi tetap pada simpangan besar, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Periode pendulum untuk simpangan besar</h2></summary>
<p><strong>Catatan:</strong> Menghitung koreksi periode pendulum taklinear melalui deret integral eliptik.</p>

  <details>
  <summary><h3>A. Rumus integral energi untuk seperempat periode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus integral energi untuk seperempat periode dalam konteks periode pendulum untuk simpangan besar secara sahih (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip rumus integral energi untuk seperempat periode pada periode pendulum untuk simpangan besar dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis rumus integral energi untuk seperempat periode dikunci di lingkungan periode pendulum untuk simpangan besar menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi rumus integral energi untuk seperempat periode: bentuk ketaksamaan pengapit untuk besaran di periode pendulum untuk simpangan besar sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.1: Dari kekekalan energi ½L(θ′)² − g cos θ = −g cos θ₀ diperoleh integral waktu menuju puncak θ₀. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rumus integral energi untuk seperempat periode tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan rumus integral energi untuk seperempat periode menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam rumus integral energi untuk seperempat periode, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi orde kedua T/T₀ ≈ 1 + θ₀²/16</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 dalam konteks periode pendulum untuk simpangan besar secara sahih (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 pada periode pendulum untuk simpangan besar dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 dikunci di lingkungan periode pendulum untuk simpangan besar menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16: substitusikan balik solusi ke persamaan periode pendulum untuk simpangan besar dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.2: Pada θ₀ = 0,5 rad (28,6°), periode aktual memanjang sekitar 1,56% di atas T₀. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Uraian aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi aproksimasi orde kedua t/t₀ ≈ 1 + θ₀²/16 ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Aproksimasi orde keempat untuk sudut 60°</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan aproksimasi orde keempat untuk sudut 60° dalam konteks periode pendulum untuk simpangan besar secara sahih (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip aproksimasi orde keempat untuk sudut 60° pada periode pendulum untuk simpangan besar dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi aproksimasi orde keempat untuk sudut 60° dalam periode pendulum untuk simpangan besar memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja aproksimasi orde keempat untuk sudut 60°: (1) identifikasi parameter diketahui, (2) pilih rumus inti periode pendulum untuk simpangan besar, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.3: Untuk θ₀ = 60°, rumus 1 + ¼ sin²(30°) + (9/64) sin⁴(30°) memberi T/T₀ ≈ 1,0713. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian aproksimasi orde keempat untuk sudut 60° menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis aproksimasi orde keempat untuk sudut 60° melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada aproksimasi orde keempat untuk sudut 60°: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku periode saat sudut mendekati 180°</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan perilaku periode saat sudut mendekati 180° dalam konteks periode pendulum untuk simpangan besar secara sahih (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip perilaku periode saat sudut mendekati 180° pada periode pendulum untuk simpangan besar dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi perilaku periode saat sudut mendekati 180° dalam periode pendulum untuk simpangan besar memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik perilaku periode saat sudut mendekati 180°: tuliskan persamaan pengatur periode pendulum untuk simpangan besar, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.4: Ketika θ₀ menuju π, waktu ayunan menuju takterhingga karena kecepatan di dekat puncak mendekati nol. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus perilaku periode saat sudut mendekati 180° terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman perilaku periode saat sudut mendekati 180° menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di perilaku periode saat sudut mendekati 180° adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Pentingnya koreksi periode pada jam bandul presisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pentingnya koreksi periode pada jam bandul presisi dalam konteks periode pendulum untuk simpangan besar secara sahih (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip pentingnya koreksi periode pada jam bandul presisi pada periode pendulum untuk simpangan besar dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal pentingnya koreksi periode pada jam bandul presisi mengacu pada standar baku periode pendulum untuk simpangan besar dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja pentingnya koreksi periode pada jam bandul presisi: (1) identifikasi parameter diketahui, (2) pilih rumus inti periode pendulum untuk simpangan besar, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 9.5: Simpangan berlebih 10° sudah menggeser waktu jam beberapa menit dalam satu hari. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Fokus pentingnya koreksi periode pada jam bandul presisi terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep pentingnya koreksi periode pada jam bandul presisi memperkuat materi Bab 8 dan langsung dipakai sebagai pijakan pengerjaan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di pentingnya koreksi periode pada jam bandul presisi adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Mengubah model orde dua ke sistem orde satu</h2></summary>
<p><strong>Catatan:</strong> Mengonversi persamaan mekanika orde dua menjadi sistem vektor keadaan dua dimensi.</p>

  <details>
  <summary><h3>A. Definisi vektor keadaan posisi dan kecepatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi definisi vektor keadaan posisi dan kecepatan dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip definisi vektor keadaan posisi dan kecepatan pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja definisi vektor keadaan posisi dan kecepatan membedakan pernyataan lokal maupun global agar langkah verifikasi pada mengubah model orde dua ke sistem orde satu tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik definisi vektor keadaan posisi dan kecepatan: tuliskan persamaan pengatur mengubah model orde dua ke sistem orde satu, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.1: Tetapkan x₁ = x dan x₂ = x′ sehingga percepatan menjadi x₂′. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Kajian definisi vektor keadaan posisi dan kecepatan menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis definisi vektor keadaan posisi dan kecepatan melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam definisi vektor keadaan posisi dan kecepatan, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk matriks sistem massa-pegas teredam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi bentuk matriks sistem massa-pegas teredam dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip bentuk matriks sistem massa-pegas teredam pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal bentuk matriks sistem massa-pegas teredam mengacu pada standar baku mengubah model orde dua ke sistem orde satu dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja bentuk matriks sistem massa-pegas teredam: (1) identifikasi parameter diketahui, (2) pilih rumus inti mengubah model orde dua ke sistem orde satu, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.2: Diperoleh x₁′ = x₂ dan x₂′ = −(k/m)x₁ − (c/m)x₂ dengan matriks koefisien 2×2. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus bentuk matriks sistem massa-pegas teredam terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Hasil pada bentuk matriks sistem massa-pegas teredam membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di bentuk matriks sistem massa-pegas teredam adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah pendulum taklinear ke sistem bidang fase</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan mengubah pendulum taklinear ke sistem bidang fase dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip mengubah pendulum taklinear ke sistem bidang fase pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik mengubah pendulum taklinear ke sistem bidang fase, besaran utama didefinisikan eksplisit sesuai konteks mengubah model orde dua ke sistem orde satu beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung mengubah pendulum taklinear ke sistem bidang fase: gunakan substitusi baku mengubah model orde dua ke sistem orde satu, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.3: Model θ″ + (g/L) sin θ = 0 menjadi θ′ = ω dan ω′ = −(g/L) sin θ. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus mengubah pendulum taklinear ke sistem bidang fase terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep mengubah pendulum taklinear ke sistem bidang fase memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada mengubah pendulum taklinear ke sistem bidang fase: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Kesesuaian nilai eigen matriks dan akar karakteristik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis kesesuaian nilai eigen matriks dan akar karakteristik dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip kesesuaian nilai eigen matriks dan akar karakteristik pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja kesesuaian nilai eigen matriks dan akar karakteristik membedakan pernyataan lokal maupun global agar langkah verifikasi pada mengubah model orde dua ke sistem orde satu tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kesesuaian nilai eigen matriks dan akar karakteristik: bentuk ketaksamaan pengapit untuk besaran di mengubah model orde dua ke sistem orde satu sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.4: Polinomial karakteristik matriks 2×2 persis sama dengan persamaan karakteristik m r² + c r + k = 0. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Uraian kesesuaian nilai eigen matriks dan akar karakteristik dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Temuan kesesuaian nilai eigen matriks dan akar karakteristik memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di kesesuaian nilai eigen matriks dan akar karakteristik adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi lintasan bidang fase (x, v)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan interpretasi lintasan bidang fase (x, v) dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip interpretasi lintasan bidang fase (x, v) pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik interpretasi lintasan bidang fase (x, v), besaran utama didefinisikan eksplisit sesuai konteks mengubah model orde dua ke sistem orde satu beserta syarat domain dan satuan konsisten (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja interpretasi lintasan bidang fase (x, v): (1) identifikasi parameter diketahui, (2) pilih rumus inti mengubah model orde dua ke sistem orde satu, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.5: Gerak tanpa redaman membentuk elips tertutup; gerak teredam membentuk spiral menuju titik asal. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup interpretasi lintasan bidang fase (x, v) mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Konsep interpretasi lintasan bidang fase (x, v) memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam interpretasi lintasan bidang fase (x, v), kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>F. Kesiapan model untuk integrasi numerik standar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kesiapan model untuk integrasi numerik standar dalam konteks mengubah model orde dua ke sistem orde satu secara sahih (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip kesiapan model untuk integrasi numerik standar pada mengubah model orde dua ke sistem orde satu dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi kesiapan model untuk integrasi numerik standar mengikuti konvensi mengubah model orde dua ke sistem orde satu, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kesiapan model untuk integrasi numerik standar pada mengubah model orde dua ke sistem orde satu: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 10.6: Sistem orde satu langsung kompatibel dengan algoritma Runge–Kutta maupun solver komputer. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kesiapan model untuk integrasi numerik standar menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep kesiapan model untuk integrasi numerik standar memperkuat materi Bab 9 dan langsung dipakai sebagai pijakan pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam kesiapan model untuk integrasi numerik standar, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Energi pada osilator</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kekekalan energi bebas dan laju disipasi daya pada sistem teredam.</p>

  <details>
  <summary><h3>A. Energi mekanik total massa-pegas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis energi mekanik total massa-pegas dalam konteks energi pada osilator secara sahih (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip energi mekanik total massa-pegas pada energi pada osilator dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja energi mekanik total massa-pegas membedakan pernyataan lokal maupun global agar langkah verifikasi pada energi pada osilator tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung energi mekanik total massa-pegas: gunakan substitusi baku energi pada osilator, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.1: Energi E = ½mv² + ½kx² bernilai 0,16 J bila m=1, k=8, x=0,2 m, dan v=0. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan energi mekanik total massa-pegas tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan energi mekanik total massa-pegas memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam energi mekanik total massa-pegas, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>B. Bukti kekekalan energi saat redaman nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bukti kekekalan energi saat redaman nol dalam konteks energi pada osilator secara sahih (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip bukti kekekalan energi saat redaman nol pada energi pada osilator dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi bukti kekekalan energi saat redaman nol dalam energi pada osilator memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik bukti kekekalan energi saat redaman nol: tuliskan persamaan pengatur energi pada osilator, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.2: Turunan dE/dt = v(m v′ + k x) = 0 menjamin energi tetap konstan di sepanjang lintasan. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian bukti kekekalan energi saat redaman nol dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman bukti kekekalan energi saat redaman nol menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada bukti kekekalan energi saat redaman nol: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Laju disipasi energi akibat gaya redam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir laju disipasi energi akibat gaya redam dalam konteks energi pada osilator secara sahih (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip laju disipasi energi akibat gaya redam pada energi pada osilator dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi laju disipasi energi akibat gaya redam dalam energi pada osilator memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur laju disipasi energi akibat gaya redam pada energi pada osilator: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.3: Untuk c positif, dE/dt = −c v² ≤ 0 membuktikan energi terus berubah menjadi kalor hingga diam. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian laju disipasi energi akibat gaya redam menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis laju disipasi energi akibat gaya redam melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi laju disipasi energi akibat gaya redam ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Energi potensial gravitasi pendulum penuh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis energi potensial gravitasi pendulum penuh dalam konteks energi pada osilator secara sahih (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip energi potensial gravitasi pendulum penuh pada energi pada osilator dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik energi potensial gravitasi pendulum penuh, besaran utama didefinisikan eksplisit sesuai konteks energi pada osilator beserta syarat domain dan satuan konsisten (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi energi potensial gravitasi pendulum penuh: bentuk ketaksamaan pengapit untuk besaran di energi pada osilator sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.4: Gunakan U(θ) = mgL(1 − cos θ) yang terukur nol di posisi terendah θ = 0. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan energi potensial gravitasi pendulum penuh tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan energi potensial gravitasi pendulum penuh menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada energi potensial gravitasi pendulum penuh: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan kurva energi konstan dengan bidang fase</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kaitan kurva energi konstan dengan bidang fase dalam konteks energi pada osilator secara sahih (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip kaitan kurva energi konstan dengan bidang fase pada energi pada osilator dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis kaitan kurva energi konstan dengan bidang fase dikunci di lingkungan energi pada osilator menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kaitan kurva energi konstan dengan bidang fase: bentuk ketaksamaan pengapit untuk besaran di energi pada osilator sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 11.5: Setiap kurva tingkat E(x, v) = C membentuk orbit tertutup pada sistem konservatif. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja kaitan kurva energi konstan dengan bidang fase menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kaitan kurva energi konstan dengan bidang fase menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi kaitan kurva energi konstan dengan bidang fase ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel parameter getaran</h2></summary>
<p><strong>Catatan:</strong> Merangkum konstanta massa, kekakuan, redaman, dan rasio ζ ke tabel rujukan.</p>

  <details>
  <summary><h3>A. Kolom parameter fisik m, c, dan k</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kolom parameter fisik m, c, dan k dalam konteks tabel parameter getaran secara sahih (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip kolom parameter fisik m, c, dan k pada tabel parameter getaran dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis kolom parameter fisik m, c, dan k dikunci di lingkungan tabel parameter getaran menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung kolom parameter fisik m, c, dan k: gunakan substitusi baku tabel parameter getaran, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.1: Catat nilai dasar massa (kg), redaman (N·s/m), dan kekakuan (N/m) dalam satuan SI. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kolom parameter fisik m, c, dan k tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Temuan kolom parameter fisik m, c, dan k memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik kolom parameter fisik m, c, dan k, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>B. Kolom frekuensi alami ω₀ dan redaman kritis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan kolom frekuensi alami ω₀ dan redaman kritis dalam konteks tabel parameter getaran secara sahih (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip kolom frekuensi alami ω₀ dan redaman kritis pada tabel parameter getaran dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik kolom frekuensi alami ω₀ dan redaman kritis, besaran utama didefinisikan eksplisit sesuai konteks tabel parameter getaran beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung kolom frekuensi alami ω₀ dan redaman kritis: gunakan substitusi baku tabel parameter getaran, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.2: Hitung ω₀ = √(k/m) dan c_crit = 2√(mk) sebagai tolok ukur setiap konfigurasi. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Uraian kolom frekuensi alami ω₀ dan redaman kritis dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan kolom frekuensi alami ω₀ dan redaman kritis menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi kolom frekuensi alami ω₀ dan redaman kritis ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Kolom klasifikasi rasio redaman ζ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kolom klasifikasi rasio redaman ζ dalam konteks tabel parameter getaran secara sahih (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip kolom klasifikasi rasio redaman ζ pada tabel parameter getaran dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi kolom klasifikasi rasio redaman ζ mengikuti konvensi tabel parameter getaran, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja kolom klasifikasi rasio redaman ζ: (1) identifikasi parameter diketahui, (2) pilih rumus inti tabel parameter getaran, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.3: Tentukan kategori kurang kritis (ζ kurang dari 1), kritis (=1), atau lebih kritis (lebih dari 1). (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Uraian kolom klasifikasi rasio redaman ζ dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman kolom klasifikasi rasio redaman ζ menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kolom klasifikasi rasio redaman ζ: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>D. Kolom periode kuasi T_d dan puncak resonansi ω_r</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kolom periode kuasi t_d dan puncak resonansi ω_r dalam konteks tabel parameter getaran secara sahih (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip kolom periode kuasi t_d dan puncak resonansi ω_r pada tabel parameter getaran dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis kolom periode kuasi t_d dan puncak resonansi ω_r dikunci di lingkungan tabel parameter getaran menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi kolom periode kuasi t_d dan puncak resonansi ω_r: bentuk ketaksamaan pengapit untuk besaran di tabel parameter getaran sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.4: Isi T_d = 2π/ω_d bagi sistem kurang kritis dan ω_r bila ζ kurang dari 0,7071. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kolom periode kuasi t_d dan puncak resonansi ω_r tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Alur analisis kolom periode kuasi t_d dan puncak resonansi ω_r melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada kolom periode kuasi t_d dan puncak resonansi ω_r: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Contoh baris tabel untuk suspensi mobil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan contoh baris tabel untuk suspensi mobil dalam konteks tabel parameter getaran secara sahih (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip contoh baris tabel untuk suspensi mobil pada tabel parameter getaran dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis contoh baris tabel untuk suspensi mobil dikunci di lingkungan tabel parameter getaran menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik contoh baris tabel untuk suspensi mobil: tuliskan persamaan pengatur tabel parameter getaran, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 12.5: Pada m = 400 kg dan k = 16.000 N/m: ω₀ = 6,325 rad/s dan c_crit ≈ 5.059,6 N·s/m. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja contoh baris tabel untuk suspensi mobil menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh baris tabel untuk suspensi mobil menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam contoh baris tabel untuk suspensi mobil, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum model mekanika</h2></summary>
<p><strong>Catatan:</strong> Membedah kesalahan satuan, tanda gaya, dan batas aproksimasi yang sering terjadi.</p>

  <details>
  <summary><h3>A. Mencampur berat newton dengan massa kilogram</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencampur berat newton dengan massa kilogram dalam konteks kesalahan umum model mekanika secara sahih (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip mencampur berat newton dengan massa kilogram pada kesalahan umum model mekanika dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis mencampur berat newton dengan massa kilogram dikunci di lingkungan kesalahan umum model mekanika menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja mencampur berat newton dengan massa kilogram: (1) identifikasi parameter diketahui, (2) pilih rumus inti kesalahan umum model mekanika, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.1: Jika beban ditulis 98 N, ubah terlebih dahulu menjadi m = 10 kg sebelum menghitung ω₀ = √(k/m). (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Uraian mencampur berat newton dengan massa kilogram dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Keterampilan mencampur berat newton dengan massa kilogram menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam mencampur berat newton dengan massa kilogram, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>B. Lupa tanda negatif pada gaya pemulih Hooke</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan lupa tanda negatif pada gaya pemulih hooke dalam konteks kesalahan umum model mekanika secara sahih (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip lupa tanda negatif pada gaya pemulih hooke pada kesalahan umum model mekanika dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lupa tanda negatif pada gaya pemulih hooke dalam kesalahan umum model mekanika memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik lupa tanda negatif pada gaya pemulih hooke: tuliskan persamaan pengatur kesalahan umum model mekanika, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.2: Menulis m x″ = +kx menghasilkan pertumbuhan eksponensial yang melanggar sifat pegas. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja lupa tanda negatif pada gaya pemulih hooke menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada lupa tanda negatif pada gaya pemulih hooke membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada lupa tanda negatif pada gaya pemulih hooke: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>C. Memakai rumus periode linear pada simpangan 60°</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan memakai rumus periode linear pada simpangan 60° dalam konteks kesalahan umum model mekanika secara sahih (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip memakai rumus periode linear pada simpangan 60° pada kesalahan umum model mekanika dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis memakai rumus periode linear pada simpangan 60° dikunci di lingkungan kesalahan umum model mekanika menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik memakai rumus periode linear pada simpangan 60°: tuliskan persamaan pengatur kesalahan umum model mekanika, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.3: Aproksimasi T₀ meleset lebih dari 7% pada sudut besar 60° sehingga wajib memakai koreksi. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus memakai rumus periode linear pada simpangan 60° terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memakai rumus periode linear pada simpangan 60° menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam memakai rumus periode linear pada simpangan 60°, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan perkalian t pada resonansi murni</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mengabaikan perkalian t pada resonansi murni dalam konteks kesalahan umum model mekanika secara sahih (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip mengabaikan perkalian t pada resonansi murni pada kesalahan umum model mekanika dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik mengabaikan perkalian t pada resonansi murni, besaran utama didefinisikan eksplisit sesuai konteks kesalahan umum model mekanika beserta syarat domain dan satuan konsisten (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa mengabaikan perkalian t pada resonansi murni: substitusikan balik solusi ke persamaan kesalahan umum model mekanika dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.4: Tebakan x_p = A cos(ω₀t) selalu gagal menghasilkan solusi saat gaya dorong berimpit frekuensi alami. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Uraian mengabaikan perkalian t pada resonansi murni dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep mengabaikan perkalian t pada resonansi murni memperkuat materi Bab 12 dan langsung dipakai sebagai pijakan pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada mengabaikan perkalian t pada resonansi murni: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Menyamakan ω_r teredam dengan ω₀ alami</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan menyamakan ω_r teredam dengan ω₀ alami dalam konteks kesalahan umum model mekanika secara sahih (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menjelaskan prinsip menyamakan ω_r teredam dengan ω₀ alami pada kesalahan umum model mekanika dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menyamakan ω_r teredam dengan ω₀ alami mengacu pada standar baku kesalahan umum model mekanika dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menyamakan ω_r teredam dengan ω₀ alami pada kesalahan umum model mekanika: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.5: Redaman selalu menggeser puncak resonansi ke kiri (lebih rendah dari ω₀). (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyamakan ω_r teredam dengan ω₀ alami menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil pada menyamakan ω_r teredam dengan ω₀ alami membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menyamakan ω_r teredam dengan ω₀ alami: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>F. Mengira lebih kritis selalu paling cepat berhenti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mengira lebih kritis selalu paling cepat berhenti dalam konteks kesalahan umum model mekanika secara sahih (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip mengira lebih kritis selalu paling cepat berhenti pada kesalahan umum model mekanika dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja mengira lebih kritis selalu paling cepat berhenti membedakan pernyataan lokal maupun global agar langkah verifikasi pada kesalahan umum model mekanika tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa mengira lebih kritis selalu paling cepat berhenti: substitusikan balik solusi ke persamaan kesalahan umum model mekanika dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 13.6: Redaman lebih kritis terlalu lambat meluruh karena didominasi akar eksponensial negatif kecil. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian mengira lebih kritis selalu paling cepat berhenti menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman mengira lebih kritis selalu paling cepat berhenti menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada mengira lebih kritis selalu paling cepat berhenti: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan getaran bebas</h2></summary>
<p><strong>Catatan:</strong> Paket latihan massa-pegas tanpa redaman, kurang kritis, kritis, dan lebih kritis.</p>

  <details>
  <summary><h3>A. Soal getaran bebas tanpa redaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal getaran bebas tanpa redaman dalam konteks latihan getaran bebas secara sahih (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip soal getaran bebas tanpa redaman pada latihan getaran bebas dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik soal getaran bebas tanpa redaman, besaran utama didefinisikan eksplisit sesuai konteks latihan getaran bebas beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur soal getaran bebas tanpa redaman pada latihan getaran bebas: isolasi peubah utama, evaluasi ekspresi karakteristik atau energi, dan periksa kecocokan hasil dengan data awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.1: Selesaikan x″ + 16x = 0 dengan x(0)=0,2, x′(0)=0; diperoleh x(t) = 0,2 cos(4t) dan T = π/2 s. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja soal getaran bebas tanpa redaman menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan soal getaran bebas tanpa redaman menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi soal getaran bebas tanpa redaman ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>B. Soal kurang kritis dengan syarat awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi soal kurang kritis dengan syarat awal dalam konteks latihan getaran bebas secara sahih (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip soal kurang kritis dengan syarat awal pada latihan getaran bebas dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal soal kurang kritis dengan syarat awal mengacu pada standar baku latihan getaran bebas dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa soal kurang kritis dengan syarat awal: substitusikan balik solusi ke persamaan latihan getaran bebas dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.2: Untuk x″ + 2x′ + 5x = 0, x(0)=1, x′(0)=0, diperoleh e⁻ᵗ (cos 2t + 0,5 sin 2t). (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup soal kurang kritis dengan syarat awal mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal kurang kritis dengan syarat awal melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik soal kurang kritis dengan syarat awal, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>C. Soal redaman kritis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi soal redaman kritis dalam konteks latihan getaran bebas secara sahih (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip soal redaman kritis pada latihan getaran bebas dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja soal redaman kritis membedakan pernyataan lokal maupun global agar langkah verifikasi pada latihan getaran bebas tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal redaman kritis: (1) identifikasi parameter diketahui, (2) pilih rumus inti latihan getaran bebas, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.3: Pada x″ + 6x′ + 9x = 0, x(0)=1, x′(0)=0, diperoleh solusi (1 + 3t) e⁻³ᵗ. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja soal redaman kritis menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan soal redaman kritis menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal redaman kritis: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Soal lebih kritis dua akar real</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan soal lebih kritis dua akar real dalam konteks latihan getaran bebas secara sahih (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip soal lebih kritis dua akar real pada latihan getaran bebas dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal soal lebih kritis dua akar real mengacu pada standar baku latihan getaran bebas dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung soal lebih kritis dua akar real: gunakan substitusi baku latihan getaran bebas, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.4: Pada x″ + 10x′ + 9x = 0, x(0)=0, x′(0)=8, diperoleh x(t) = e⁻ᵗ − e⁻⁹ᵗ. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian soal lebih kritis dua akar real menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal lebih kritis dua akar real melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal lebih kritis dua akar real: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik verifikasi substitusi syarat awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis rubrik verifikasi substitusi syarat awal dalam konteks latihan getaran bebas secara sahih (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip rubrik verifikasi substitusi syarat awal pada latihan getaran bebas dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi rubrik verifikasi substitusi syarat awal mengikuti konvensi latihan getaran bebas, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja rubrik verifikasi substitusi syarat awal: (1) identifikasi parameter diketahui, (2) pilih rumus inti latihan getaran bebas, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 14.5: Periksa bahwa setiap solusi akhir memenuhi nilai x(0), x′(0), dan persamaan karakteristik. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Fokus rubrik verifikasi substitusi syarat awal terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis rubrik verifikasi substitusi syarat awal melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi rubrik verifikasi substitusi syarat awal ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan getaran terpaksa</h2></summary>
<p><strong>Catatan:</strong> Latihan menentukan respons tunak, amplitudo, dan sudut fase getaran terpaksa.</p>

  <details>
  <summary><h3>A. Soal amplitudo tunak sistem teredam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan soal amplitudo tunak sistem teredam dalam konteks latihan getaran terpaksa secara sahih (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip soal amplitudo tunak sistem teredam pada latihan getaran terpaksa dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja soal amplitudo tunak sistem teredam membedakan pernyataan lokal maupun global agar langkah verifikasi pada latihan getaran terpaksa tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung soal amplitudo tunak sistem teredam: gunakan substitusi baku latihan getaran terpaksa, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.1: Untuk x″ + 2x′ + 10x = 20 cos(2t), hitung penyebut √((10 − 4)² + 4²) = √52 ≈ 7,211 sehingga A ≈ 2,773. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup soal amplitudo tunak sistem teredam mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Keterampilan soal amplitudo tunak sistem teredam menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal amplitudo tunak sistem teredam adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Soal identifikasi resonansi murni</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan soal identifikasi resonansi murni dalam konteks latihan getaran terpaksa secara sahih (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip soal identifikasi resonansi murni pada latihan getaran terpaksa dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis soal identifikasi resonansi murni dikunci di lingkungan latihan getaran terpaksa menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi soal identifikasi resonansi murni: bentuk ketaksamaan pengapit untuk besaran di latihan getaran terpaksa sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.2: Pada x″ + 25x = 10 cos(5t), solusi partikularnya x_p(t) = t sin(5t) dengan amplitudo tumbuh linear. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja soal identifikasi resonansi murni menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep soal identifikasi resonansi murni memperkuat materi Bab 14 dan langsung dipakai sebagai pijakan pengerjaan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi soal identifikasi resonansi murni ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>C. Soal respons frekuensi dorong tinggi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan soal respons frekuensi dorong tinggi dalam konteks latihan getaran terpaksa secara sahih (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal respons frekuensi dorong tinggi pada latihan getaran terpaksa dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal soal respons frekuensi dorong tinggi mengacu pada standar baku latihan getaran terpaksa dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung soal respons frekuensi dorong tinggi: gunakan substitusi baku latihan getaran terpaksa, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.3: Saat ω = 20 rad/s jauh di atas ω₀ = 3 rad/s, amplitudo tunak mendekati F₀/(mω²) = F₀/400. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup soal respons frekuensi dorong tinggi mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Temuan soal respons frekuensi dorong tinggi memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada soal respons frekuensi dorong tinggi: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>D. Soal sudut keterlambatan fase</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi soal sudut keterlambatan fase dalam konteks latihan getaran terpaksa secara sahih (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip soal sudut keterlambatan fase pada latihan getaran terpaksa dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi soal sudut keterlambatan fase dalam latihan getaran terpaksa memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja soal sudut keterlambatan fase: (1) identifikasi parameter diketahui, (2) pilih rumus inti latihan getaran terpaksa, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.4: Evaluasi tan δ = cω / (k − mω²) dan perhatikan kuadran agar δ bernilai antara 0 sampai π. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan soal sudut keterlambatan fase tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Alur analisis soal sudut keterlambatan fase melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di soal sudut keterlambatan fase adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Pembahasan perbedaan transien dan tunak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan pembahasan perbedaan transien dan tunak dalam konteks latihan getaran terpaksa secara sahih (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip pembahasan perbedaan transien dan tunak pada latihan getaran terpaksa dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pembahasan perbedaan transien dan tunak dalam latihan getaran terpaksa memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pembahasan perbedaan transien dan tunak: bentuk ketaksamaan pengapit untuk besaran di latihan getaran terpaksa sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 15.5: Tunjukkan suku homogen meluruh eksponensial sehingga hanya x_p yang tersisa di waktu panjang. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pembahasan perbedaan transien dan tunak tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Hasil pada pembahasan perbedaan transien dan tunak membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada pembahasan perbedaan transien dan tunak: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita ayunan taman</h2></summary>
<p><strong>Catatan:</strong> Memodelkan ayunan taman berantai panjang sebagai pendulum teredam.</p>

  <details>
  <summary><h3>A. Pengukuran panjang tali dan massa anak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pengukuran panjang tali dan massa anak dalam konteks soal cerita ayunan taman secara sahih (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memeriksa prinsip pengukuran panjang tali dan massa anak pada soal cerita ayunan taman dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi pengukuran panjang tali dan massa anak dalam soal cerita ayunan taman memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pengukuran panjang tali dan massa anak: bentuk ketaksamaan pengapit untuk besaran di soal cerita ayunan taman sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.1: Dengan panjang L = 2,5 m dan g = 9,8 m/s², frekuensi sudut kecil ω₀ = √(9,8/2,5) ≈ 1,980 rad/s. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup pengukuran panjang tali dan massa anak mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Konsep pengukuran panjang tali dan massa anak memperkuat materi Bab 15 dan langsung dipakai sebagai pijakan pengerjaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada pengukuran panjang tali dan massa anak: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Taksiran periode ayunan sudut kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan taksiran periode ayunan sudut kecil dalam konteks soal cerita ayunan taman secara sahih (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip taksiran periode ayunan sudut kecil pada soal cerita ayunan taman dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal taksiran periode ayunan sudut kecil mengacu pada standar baku soal cerita ayunan taman dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa taksiran periode ayunan sudut kecil: substitusikan balik solusi ke persamaan soal cerita ayunan taman dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.2: Periode ideal T₀ = 2π/1,980 ≈ 3,173 detik tidak dipengaruhi berat anak yang naik. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Kajian taksiran periode ayunan sudut kecil menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Temuan taksiran periode ayunan sudut kecil memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada taksiran periode ayunan sudut kecil: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi periode saat ayunan diangkat tinggi 60°</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan koreksi periode saat ayunan diangkat tinggi 60° dalam konteks soal cerita ayunan taman secara sahih (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip koreksi periode saat ayunan diangkat tinggi 60° pada soal cerita ayunan taman dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis koreksi periode saat ayunan diangkat tinggi 60° dikunci di lingkungan soal cerita ayunan taman menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analitik koreksi periode saat ayunan diangkat tinggi 60°: tuliskan persamaan pengatur soal cerita ayunan taman, tetapkan syarat batas-awal, lalu terapkan uji tanda atau estimasi norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.3: Simpangan besar 60° memperpanjang periode sekitar 7,1% menjadi T ≈ 3,399 detik. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja koreksi periode saat ayunan diangkat tinggi 60° menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Temuan koreksi periode saat ayunan diangkat tinggi 60° memperjelas keterkaitan antara teori dasar dan estimasi kuantitatif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi koreksi periode saat ayunan diangkat tinggi 60° ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Memodelkan hambatan udara sebagai redaman kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji memodelkan hambatan udara sebagai redaman kecil dalam konteks soal cerita ayunan taman secara sahih (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memodelkan hambatan udara sebagai redaman kecil pada soal cerita ayunan taman dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi memodelkan hambatan udara sebagai redaman kecil mengikuti konvensi soal cerita ayunan taman, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi memodelkan hambatan udara sebagai redaman kecil: bentuk ketaksamaan pengapit untuk besaran di soal cerita ayunan taman sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.4: Tambahan suku 0,1 θ′ meredam amplitudo puncak secara perlahan tiap beberapa kali ayun. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Fokus memodelkan hambatan udara sebagai redaman kecil terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis memodelkan hambatan udara sebagai redaman kecil melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim pada memodelkan hambatan udara sebagai redaman kecil: melupakan syarat tanda parameter atau mengabaikan nilai batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi energi pada titik terendah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan interpretasi energi pada titik terendah dalam konteks soal cerita ayunan taman secara sahih (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip interpretasi energi pada titik terendah pada soal cerita ayunan taman dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis interpretasi energi pada titik terendah dikunci di lingkungan soal cerita ayunan taman menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung interpretasi energi pada titik terendah: gunakan substitusi baku soal cerita ayunan taman, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.5: Kecepatan tangensial maksimum terjadi tepat ketika ayunan melewati posisi vertikal θ = 0. (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Fokus interpretasi energi pada titik terendah terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Keterampilan interpretasi energi pada titik terendah menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik interpretasi energi pada titik terendah, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi kewajaran hasil terhadap pengamatan nyata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan evaluasi kewajaran hasil terhadap pengamatan nyata dalam konteks soal cerita ayunan taman secara sahih (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip evaluasi kewajaran hasil terhadap pengamatan nyata pada soal cerita ayunan taman dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi evaluasi kewajaran hasil terhadap pengamatan nyata dalam soal cerita ayunan taman memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung evaluasi kewajaran hasil terhadap pengamatan nyata: gunakan substitusi baku soal cerita ayunan taman, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 16.6: Waktu satu ayunan pulang-pergi sekitar 3,2–3,4 detik cocok dengan ukuran ayunan taman standar. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja evaluasi kewajaran hasil terhadap pengamatan nyata menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Konsep evaluasi kewajaran hasil terhadap pengamatan nyata memperkuat materi Bab 15 dan langsung dipakai sebagai pijakan pengerjaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik evaluasi kewajaran hasil terhadap pengamatan nyata, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir amplitudo dan periode</h2></summary>
<p><strong>Catatan:</strong> Estimasi cepat parameter osilasi dari data pengukuran lapangan.</p>

  <details>
  <summary><h3>A. Menaksir periode dari grafik simpangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi menaksir periode dari grafik simpangan dalam konteks menaksir amplitudo dan periode secara sahih (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip menaksir periode dari grafik simpangan pada menaksir amplitudo dan periode dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi kerja menaksir periode dari grafik simpangan membedakan pernyataan lokal maupun global agar langkah verifikasi pada menaksir amplitudo dan periode tetap sahih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja menaksir periode dari grafik simpangan: (1) identifikasi parameter diketahui, (2) pilih rumus inti menaksir amplitudo dan periode, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.1: Ukur selang waktu lima siklus penuh lalu bagi lima agar galat baca berkurang. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja menaksir periode dari grafik simpangan menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Hasil pada menaksir periode dari grafik simpangan membantu menyusun tabel referensi (Bab 12) sekaligus mencegah kesalahan umum (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan berulang pada menaksir periode dari grafik simpangan: mencampur kasus stabil dan tak stabil tanpa menghitung norma atau diskriminan.</p>
  </details>

  <details>
  <summary><h3>B. Menaksir amplitudo puncak terpaksa dari ζ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi menaksir amplitudo puncak terpaksa dari ζ dalam konteks menaksir amplitudo dan periode secara sahih (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menaksir amplitudo puncak terpaksa dari ζ pada menaksir amplitudo dan periode dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengertian formal menaksir amplitudo puncak terpaksa dari ζ mengacu pada standar baku menaksir amplitudo dan periode dengan penekanan pada keteraturan fungsi dan kejelasan tanda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung menaksir amplitudo puncak terpaksa dari ζ: gunakan substitusi baku menaksir amplitudo dan periode, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.2: Pada resonansi, faktor perbesaran dinamik mendekati 1/(2ζ) untuk redaman kecil. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Asumsi kerja menaksir amplitudo puncak terpaksa dari ζ menjaga kesederhanaan fisik; gangguan eksternal acak maupun friksi kering berada di luar target.</p>
  <h4>Keterkaitan</h4><p>Keterampilan menaksir amplitudo puncak terpaksa dari ζ menjadi bekal langsung bagi paket soal latihan Bab 14–15 serta kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati dalam menaksir amplitudo puncak terpaksa dari ζ, kesalahan satuan atau tanda negatif sering membalik tafsir fisis akhir.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa konsistensi ω₀ terhadap regangan statis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan memeriksa konsistensi ω₀ terhadap regangan statis dalam konteks menaksir amplitudo dan periode secara sahih (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memeriksa konsistensi ω₀ terhadap regangan statis pada menaksir amplitudo dan periode dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Istilah teknis memeriksa konsistensi ω₀ terhadap regangan statis dikunci di lingkungan menaksir amplitudo dan periode menggunakan peubah ruang, waktu, atau energi secara terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung memeriksa konsistensi ω₀ terhadap regangan statis: gunakan substitusi baku menaksir amplitudo dan periode, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.3: Hubungan ω₀ = √(g / x_st) memungkinkan perhitungan frekuensi tanpa menimbang massa atau k. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Uraian memeriksa konsistensi ω₀ terhadap regangan statis dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa konsistensi ω₀ terhadap regangan statis menjembatani syarat teoretis menuju penerapan nyata pada model di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik memeriksa konsistensi ω₀ terhadap regangan statis, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung rentang galat akibat ketidakpastian L</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menghitung rentang galat akibat ketidakpastian l dalam konteks menaksir amplitudo dan periode secara sahih (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelaah prinsip menghitung rentang galat akibat ketidakpastian l pada menaksir amplitudo dan periode dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik menghitung rentang galat akibat ketidakpastian l, besaran utama didefinisikan eksplisit sesuai konteks menaksir amplitudo dan periode beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi menghitung rentang galat akibat ketidakpastian l: bentuk ketaksamaan pengapit untuk besaran di menaksir amplitudo dan periode sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.4: Galat panjang tali 2% menghasilkan galat periode sekitar 1% karena T sebanding √L. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus menghitung rentang galat akibat ketidakpastian l terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Alur analisis menghitung rentang galat akibat ketidakpastian l melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi menghitung rentang galat akibat ketidakpastian l ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>E. Format ringkas laporan estimasi getaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi format ringkas laporan estimasi getaran dalam konteks menaksir amplitudo dan periode secara sahih (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaitkan prinsip format ringkas laporan estimasi getaran pada menaksir amplitudo dan periode dengan bukti terukur (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik format ringkas laporan estimasi getaran, besaran utama didefinisikan eksplisit sesuai konteks menaksir amplitudo dan periode beserta syarat domain dan satuan konsisten (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hitung format ringkas laporan estimasi getaran: gunakan substitusi baku menaksir amplitudo dan periode, sederhanakan koefisien eksak, serta verifikasi dimensi kedua ruas persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 17.5: Tuliskan nilai nominal beserta batas atas-bawah berdasarkan toleransi pegas dan sensor. (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan format ringkas laporan estimasi getaran tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Konsep format ringkas laporan estimasi getaran memperkuat materi Bab 16 dan langsung dipakai sebagai pijakan pengerjaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi format ringkas laporan estimasi getaran ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus suspensi kendaraan</h2></summary>
<p><strong>Catatan:</strong> Perancangan sistem suspensi seperempat mobil terhadap guncangan jalan.</p>

  <details>
  <summary><h3>A. Spesifikasi model seperempat mobil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi spesifikasi model seperempat mobil dalam konteks kajian kasus suspensi kendaraan secara sahih (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip spesifikasi model seperempat mobil pada kajian kasus suspensi kendaraan dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi spesifikasi model seperempat mobil dalam kajian kasus suspensi kendaraan memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa spesifikasi model seperempat mobil: substitusikan balik solusi ke persamaan kajian kasus suspensi kendaraan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.1: Gunakan massa m = 400 kg dan kekakuan pegas k = 16.000 N/m untuk satu roda kendaraan. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan spesifikasi model seperempat mobil tidak mencakup perluasan pascasarjana berbasis distribusi atau geometri manifold umum.</p>
  <h4>Keterkaitan</h4><p>Alur analisis spesifikasi model seperempat mobil melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di spesifikasi model seperempat mobil adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan frekuensi alami dan redaman kritis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan perhitungan frekuensi alami dan redaman kritis dalam konteks kajian kasus suspensi kendaraan secara sahih (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip perhitungan frekuensi alami dan redaman kritis pada kajian kasus suspensi kendaraan dengan bukti terukur (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi perhitungan frekuensi alami dan redaman kritis dalam kajian kasus suspensi kendaraan memisahkan variabel bebas, peubah keadaan, dan parameter fisik agar tidak terjadi pergeseran arti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi perhitungan frekuensi alami dan redaman kritis: bentuk ketaksamaan pengapit untuk besaran di kajian kasus suspensi kendaraan sehingga batas aman maupun anomali langsung terlihat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.2: Diperoleh ω₀ = √40 ≈ 6,325 rad/s (1,01 Hz) dan redaman kritis c_crit ≈ 5.059,6 N·s/m. (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian perhitungan frekuensi alami dan redaman kritis menekankan penalaran analitik eksak; simulasi komputasi numerik ditangani cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep perhitungan frekuensi alami dan redaman kritis memperkuat materi Bab 17 dan langsung dipakai sebagai pijakan pengerjaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum di perhitungan frekuensi alami dan redaman kritis adalah langsung memakai rumus khusus tanpa memeriksa apakah hipotesis awalnya terpenuhi.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi tiga pilihan rasio redaman ζ</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan evaluasi tiga pilihan rasio redaman ζ dalam konteks kajian kasus suspensi kendaraan secara sahih (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip evaluasi tiga pilihan rasio redaman ζ pada kajian kasus suspensi kendaraan dengan bukti terukur (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi evaluasi tiga pilihan rasio redaman ζ mengikuti konvensi kajian kasus suspensi kendaraan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode periksa evaluasi tiga pilihan rasio redaman ζ: substitusikan balik solusi ke persamaan kajian kasus suspensi kendaraan dan pastikan selisih di batas maupun kondisi awal bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.3: Bandingkan ζ = 0,2 (terlalu memantul), ζ = 0,7 (nyaman dan tanpa resonansi), serta ζ = 1,2 (kaku). (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Uraian evaluasi tiga pilihan rasio redaman ζ dipusatkan pada verifikasi syarat utama, bukan pembuktian kelengkapan ruang fungsi abstrak.</p>
  <h4>Keterkaitan</h4><p>Konsep evaluasi tiga pilihan rasio redaman ζ memperkuat materi Bab 17 dan langsung dipakai sebagai pijakan pengerjaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi hasil aproksimasi evaluasi tiga pilihan rasio redaman ζ ke rentang simpangan atau waktu di luar asumsi kecilnya.</p>
  </details>

  <details>
  <summary><h3>D. Respons kenyamanan terhadap profil jalan bergelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji respons kenyamanan terhadap profil jalan bergelombang dalam konteks kajian kasus suspensi kendaraan secara sahih (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menjabarkan prinsip respons kenyamanan terhadap profil jalan bergelombang pada kajian kasus suspensi kendaraan dengan bukti terukur (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Lambang matematis bagi respons kenyamanan terhadap profil jalan bergelombang mengikuti konvensi kajian kasus suspensi kendaraan, dilengkapi rentang parameter yang menjamin keabsahan teorema.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja respons kenyamanan terhadap profil jalan bergelombang: (1) identifikasi parameter diketahui, (2) pilih rumus inti kajian kasus suspensi kendaraan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.4: Pilih ζ ≈ 0,707 agar puncak resonansi hilang dan guncangan segera reda dalam satu osilasi. (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Fokus respons kenyamanan terhadap profil jalan bergelombang terbatas pada model linear klasik sesuai cakupan Buku 38; kasus nonlinier lanjut dirujuk ke bab atau rumpun terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep respons kenyamanan terhadap profil jalan bergelombang memperkuat materi Bab 17 dan langsung dipakai sebagai pijakan pengerjaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik respons kenyamanan terhadap profil jalan bergelombang, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan keputusan desain suspensi terukur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis ringkasan keputusan desain suspensi terukur dalam konteks kajian kasus suspensi kendaraan secara sahih (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian memperkuat prinsip ringkasan keputusan desain suspensi terukur pada kajian kasus suspensi kendaraan dengan bukti terukur (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada topik ringkasan keputusan desain suspensi terukur, besaran utama didefinisikan eksplisit sesuai konteks kajian kasus suspensi kendaraan beserta syarat domain dan satuan konsisten (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja ringkasan keputusan desain suspensi terukur: (1) identifikasi parameter diketahui, (2) pilih rumus inti kajian kasus suspensi kendaraan, (3) hitung nilai numerik, (4) tafsirkan secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 18.5: Konstanta peredam c ≈ 0,7 × 5.059,6 ≈ 3.542 N·s/m menyeimbangkan kenyamanan dan kestabilan ban. (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup ringkasan keputusan desain suspensi terukur mengasumsikan koefisien fisik konstan dan domain beraturan agar sifat dasar mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Alur analisis ringkasan keputusan desain suspensi terukur melengkapi keseluruhan kerangka buku sebelum melangkah ke buku estafet berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Pada praktik ringkasan keputusan desain suspensi terukur, melewatkan suku batas saat integrasi parsial dapat menghasilkan kesimpulan palsu.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (Edisi ke-3). New York: Springer.</li>
<li>Simmons, G. F. (2017). <em>Differential Equations with Applications and Historical Notes</em> (Edisi ke-3). Boca Raton, FL: CRC Press.</li>
<li>Strogatz, S. H. (2018). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
</ul>
