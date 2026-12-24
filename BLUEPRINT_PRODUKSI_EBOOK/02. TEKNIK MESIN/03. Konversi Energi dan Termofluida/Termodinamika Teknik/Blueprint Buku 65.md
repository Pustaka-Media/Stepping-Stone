<h1>Aliran Tunak: Nosel, Diffuser, Turbin, dan Kompresor</h1>

<h2>Daftar Bab Buku 65</h2>

<p><strong>Batas Cakupan:</strong> Termodinamika aliran tunak (Steady-Flow Energy Equation / SFEE) pada volume atur: konservasi massa, kerja aliran (flow work), entalpi total, aplikasi pada nosel dan diffuser (kecepatan subsonik/pengantar akselerasi), turbin uap dan gas (kerja poros), kompresor dan pompa (kerja masuk), perangkat pencekikan (throttling / efek Joule–Thomson), penukar kalor, ruang pencampur, serta aliran pipa bertekanan tetap. Buku ini memuat efisiensi isentropik perangkat nyata sebagai jembatan menuju siklus termal penuh pada Buku 66–68 (Konversi Energi dan Termofluida). Buku ini TIDAK membahas perancangan mekanis sudu/bantalan mesin turbin, pompa, dan kompresor (milik rumpun Turbin, Pompa, dan Kompresor), tidak membahas analisis siklus termal penuh (milik Buku 66–68), dan tidak membahas dinamika aliran kompresibel/gelombang kejut (milik Buku 11).</p>

<details>
<summary><h2>Bab 1: Konsep Volume Atur dan Konservasi Massa</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun kerangka volume atur (control volume) untuk sistem terbuka aliran tunak sebelum memasukkan suku energi dan kerja poros.</p>

  <details>
  <summary><h3>A. Sistem Tertutup vs Volume Atur (Sistem Terbuka)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1A mengulas sistem tertutup vs volume atur (sistem terbuka) dalam kerangka konsep volume atur dan konservasi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas analisis massa tetap (tertutup) dari batas ruang tetap yang dilalui aliran massa (volume atur).</p>
  <h4>Poin bahasan</h4><p>Contoh sistem tertutup (piston-silinder) vs volume atur (turbin, nosel, pompa); pemilihan batas permukaan atur (control surface) yang memudahkan perhitungan; sifat tetap (steady) terhadap waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>CV = volume atur (control volume); CS = permukaan atur (control surface); ṁ = laju aliran massa (kg/s); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar batas CS memotong pipa masuk/keluar secara tegak lurus, 2) pastikan apakah ada massa menembus CS, 3) klasifikasikan proses sebagai tunak atau tak tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin uap stasioner dianalisis sebagai volume atur karena uap terus mengalir masuk dan keluar sementara bentuk batas tetap. Latihan: klasifikasikan 4 perangkat berikut (tangki udara tertutup, nosel roket, kompresor sentrifugal, katup pengurang tekanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi integral tensor Reynolds Transport Theorem penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual untuk seluruh persamaan SFEE pada Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus kerja batas ∫P dV sistem tertutup secara langsung pada turbin aliran tunak.</p>
  </details>

  <details>
  <summary><h3>B. Laju Aliran Massa, Volume, dan Kecepatan Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1B mengulas laju aliran massa, volume, dan kecepatan rata-rata dalam kerangka konsep volume atur dan konservasi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung laju aliran massa dari rapat massa fluida, luas penampang pipa, dan kecepatan aliran.</p>
  <h4>Poin bahasan</h4><p>Hubungan ṁ = ρ·V̇ = ρ·A_c·V_rata; definisi kecepatan rata-rata karena profil kecepatan nyata tidak seragam di dinding pipa; perbedaan fluida tak termampatkan vs gas.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ = rapat massa (kg/m^3); v = volume spesifik = 1/ρ (m^3/kg); A_c = luas penampang tegak lurus (m^2); V = kecepatan rata-rata (m/s); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>ṁ = ρ·A_c·V = (A_c·V) / v; langkah 1) hitung A_c = πD^2/4, 2) konversi satuan diameter ke meter, 3) gunakan ρ sesuai suhu dan tekanan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air (ρ = 1.000 kg/m^3) mengalir melalui pipa D_1 = 0,10 m (A_1 = 0,00785 m^2) pada V_1 = 2,0 m/s menghasilkan ṁ = 15,71 kg/s. Latihan: hitung ṁ untuk pipa D = 0,20 m pada V = 1,5 m/s (kunci: 47,12 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan profil kecepatan laminar/turbulen pipa secara hidrodinamika.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada persamaan kontinuitas subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rapat massa atmosfer untuk gas bertekanan tinggi atau uap panas lanjut.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Konservasi Massa untuk Aliran Tunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1C mengulas prinsip konservasi massa untuk aliran tunak dalam kerangka konsep volume atur dan konservasi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan neraca massa masuk sama dengan massa keluar pada perangkat satu jalur maupun multi-jalur.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum Σṁ_in = Σṁ_out; kondisi aliran tunggal (ṁ_1 = ṁ_2); penyederhanaan fluida tak termampatkan (V̇_1 = V̇_2).</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_in = laju massa masuk; ṁ_out = laju massa keluar; persamaan kontinuitas; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftar seluruh lubang masuk dan keluar pada CS, 2) tulis Σṁ_in = Σṁ_out, 3) selesaikan variabel kecepatan atau luas penampang yang belum diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air 15,71 kg/s dari pipa D_1 = 0,10 m (V_1 = 2,0 m/s) masuk ke penyempitan D_2 = 0,05 m (rasio luas 4:1) sehingga kecepatan naik menjadi V_2 = 8,0 m/s. Latihan: hitung V_2 bila D_2 diperkecil menjadi 0,025 m (kunci: 32,0 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas neraca massa reaksi kimia multi-spesies.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat awal sebelum menulis neraca energi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan laju aliran volume V̇_1 = V̇_2 pada aliran gas/uap yang mengalami perubahan tekanan besar.</p>
  </details>

  <details>
  <summary><h3>D. Ciri Fisik Kondisi Aliran Tunak (Steady-Flow)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1D mengulas ciri fisik kondisi aliran tunak (steady-flow) dalam kerangka konsep volume atur dan konservasi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan operasi tunak dari kondisi transien seperti penyalaan awal (start-up) atau pengisian tangki.</p>
  <h4>Poin bahasan</h4><p>Kriteria ∂m_CV/∂t = 0 dan ∂E_CV/∂t = 0; properti titik tetap terhadap waktu tetapi boleh berubah terhadap ruang; contoh industri yang dapat didekati sebagai aliran tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>dm_CV/dt = laju akumulasi massa di dalam volume atur; dE_CV/dt = laju akumulasi energi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah tekanan/suhu pada titik yang sama berubah seiring waktu, 2) periksa tidak ada penumpukan fluida, 3) terapkan model tunak bila fluktuasi kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembangkit listrik uap yang beroperasi pada beban dasar konstan 100 MW dianalisis sebagai aliran tunak, sedangkan proses start-up boiler tidak termasuk. Latihan: sebutkan 2 kondisi lapangan yang melanggar asumsi tunak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan diferensial sistem tak tunak (uniform-flow transient).</p>
  <h4>Keterkaitan</h4><p>Menegaskan domain berlakunya seluruh rumus Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran tunak berarti suhu dan tekanan di seluruh titik dalam pipa bernilai seragam.</p>
  </details>

  <details>
  <summary><h3>E. Strategi Pembacaan Tabel Properti untuk Fluida Mengalir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1E mengulas strategi pembacaan tabel properti untuk fluida mengalir dalam kerangka konsep volume atur dan konservasi massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil nilai entalpi spesifik h dan volume spesifik v secara akurat dari tabel uap dan gas ideal.</p>
  <h4>Poin bahasan</h4><p>Identifikasi fasa fluida (cairan terkompresi, campuran jenuh, uap panas lanjut); interpolasi linier; pendekatan gas ideal (h = c_p·T atau Δh = c_p·ΔT).</p>
  <h4>Definisi &amp; notasi</h4><p>h = u + Pv (kJ/kg); x = kualitas uap jenuh; c_p = kalor jenis tekanan konstan; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan dua properti independen (mis. P dan T), 2) cek fasa pada tabel jenuh, 3) baca h, s, dan v dengan interpolasi bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk udara sebagai gas ideal dengan c_p = 1,005 kJ/(kg·K), penurunan suhu dari 600 K ke 450 K menghasilkan Δh = −150,75 kJ/kg. Latihan: sebutkan alasan mengapa properti cairan terkompresi sering didekati oleh nilai cairan jenuh pada suhu sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan keadaan gas nyata virial maupun Peng-Robinson.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memasok input h, v, s ke SFEE Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai energi dalam u sebagai pengganti entalpi h pada persamaan aliran tunak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kerja Aliran, Entalpi, dan Persamaan Energi Aliran Tunak (SFEE)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan bentuk lengkap Steady-Flow Energy Equation (SFEE) dari Hukum I Termodinamika dan menjelaskan arti fisik setiap sukunya.</p>

  <details>
  <summary><h3>A. Kerja Aliran (Flow Work) dan Lahirnya Entalpi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2A mengulas kerja aliran (flow work) dan lahirnya entalpi dalam kerangka kerja aliran, entalpi, dan persamaan energi aliran tunak (sfee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan energi yang diperlukan untuk mendorong fluida masuk dan keluar volume atur.</p>
  <h4>Poin bahasan</h4><p>Derivasi kerja dorong W_flow = P·V_m; energi total fluida mengalir θ = u + Pv + V^2/2 + gz = h + V^2/2 + gz; arti fisik mengapa entalpi muncul alami pada sistem terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Pv = kerja aliran spesifik (kJ/kg); θ = energi total fluida mengalir (kJ/kg); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bedakan energi dalam (u) dengan kerja dorong (Pv), 2) jumlahkan menjadi entalpi h = u + Pv, 3) gunakan h hanya pada batas masuk/keluar aliran massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air dengan v = 0,001 m^3/kg pada P = 2.000 kPa memiliki suku kerja aliran Pv = 2,00 kJ/kg. Latihan: hitung kerja aliran spesifik uap panas lanjut jika P = 1.000 kPa dan v = 0,258 m^3/kg (kunci: 258,0 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang definisi dasar entalpi dari sistem tertutup.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep volume atur Bab 1 untuk menurunkan SFEE di subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung suku Pv secara terpisah padahal sudah memakai nilai entalpi h dalam neraca energi (penghitungan ganda).</p>
  </details>

  <details>
  <summary><h3>B. Bentuk Lengkap SFEE (Laju dan Per Satuan Massa)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2B mengulas bentuk lengkap sfee (laju dan per satuan massa) dalam kerangka kerja aliran, entalpi, dan persamaan energi aliran tunak (sfee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan neraca energi aliran tunak dalam bentuk daya (kW) dan energi spesifik (kJ/kg).</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda kalor masuk (Q̇_in) dan kerja keluar (Ẇ_out); bentuk umum multi-aliran dan bentuk satu masuk–satu keluar (single-stream); faktor konversi 1.000 pada energi kinetik dan potensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇ − Ẇ = Σṁ_out(h + V^2/2 + gz) − Σṁ_in(h + V^2/2 + gz); satuan konsisten kJ/kg dan kW; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) samakan seluruh suku ke kJ/kg (bagi V^2 dan gz dengan 1.000), 2) masukkan konvensi tanda Q̇_in positif dan Ẇ_out positif, 3) coret suku yang bernilai nol atau sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan kecepatan dari 0 ke 100 m/s menghasilkan energi kinetik 100^2/2.000 = 5,0 kJ/kg; perubahan elevasi 100 m menghasilkan 9,81×100/1.000 = 0,981 kJ/kg. Latihan: hitung energi kinetik spesifik pada V = 500 m/s (kunci: 125,0 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan suku kerja listrik maupun medan magnet.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan induk bagi seluruh perangkat pada Bab 3–13.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi suku V^2/2 dan gz dengan angka 1.000 sehingga satuan J/kg dijumlahkan langsung ke kJ/kg.</p>
  </details>

  <details>
  <summary><h3>C. Kapan Energi Kinetik dan Potensial Boleh Diabaikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2C mengulas kapan energi kinetik dan potensial boleh diabaikan dalam kerangka kerja aliran, entalpi, dan persamaan energi aliran tunak (sfee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai besarnya suku Δke dan Δpe secara kuantitatif sebelum menyederhanakan SFEE.</p>
  <h4>Poin bahasan</h4><p>Perbandingan orde besaran: Δh turbin/boiler ratusan–ribuan kJ/kg vs Δpe beberapa kJ/kg; kasus pengecualian wajib (nosel, diffuser, turbin air/PLTA).</p>
  <h4>Definisi &amp; notasi</h4><p>Δke = (V_2^2 − V_1^2)/2.000 (kJ/kg); Δpe = g(z_2 − z_1)/1.000 (kJ/kg); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung estimasi Δh, Δke, dan Δpe, 2) abaikan suku bila &lt; 1% dari perubahan entalpi utama, 3) selalu pertahankan Δke pada nosel dan diffuser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada turbin uap dengan Δh = 850 kJ/kg dan V_1 ≈ 50 m/s, V_2 ≈ 80 m/s, nilai Δke hanya 1,95 kJ/kg (0,23% dari Δh) sehingga wajar diabaikan. Latihan: cek apakah Δke boleh diabaikan pada nosel dengan V_1 = 50 m/s dan V_2 = 551,4 m/s (kunci: tidak, Δke = 150,75 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi faktor energi kinetik α untuk aliran laminar.</p>
  <h4>Keterkaitan</h4><p>Memandu penyederhanaan SFEE yang dipakai di Bab 3 (nosel) dan Bab 5 (turbin).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan kecepatan secara otomatis pada soal nosel atau diffuser.</p>
  </details>

  <details>
  <summary><h3>D. Konvensi Tanda dan Diagram Alir Energi Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2D mengulas konvensi tanda dan diagram alir energi perangkat dalam kerangka kerja aliran, entalpi, dan persamaan energi aliran tunak (sfee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan tanda positif/negatif antara kerja poros keluar (turbin) dan masuk (kompresor/pompa).</p>
  <h4>Poin bahasan</h4><p>Pemisahan Q̇_in − Ẇ_out = ΔĖ vs bentuk masuk-keluar Q̇_in + Ẇ_in + Σṁh_in = Q̇_out + Ẇ_out + Σṁh_out; sketsa panah energi eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_turbin &gt; 0 (keluar); Ẇ_kompresor &gt; 0 (masuk pada bentuk eksplisit); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selalu nyatakan konvensi tanda di baris pertama penyelesaian, 2) gambar panah masuk/keluar pada kotak volume atur, 3) cek kewajaran fisik jawaban (turbin wajib menghasilkan daya positif).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa adiabatik, bentuk masuk-keluar Ẇ_in = ṁ(h_2 − h_1) langsung menghasilkan daya positif tanpa membingungkan tanda minus. Latihan: tulis ulang SFEE eksplisit untuk kompresor berpendingin (dengan Q̇_out dan Ẇ_in).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvensi tanda termokimia pembentukan senyawa.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat tanda berulang pada perhitungan Bab 5–8.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan dua konvensi tanda berbeda di dalam satu persamaan panjang.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Penyederhanaan SFEE untuk 7 Perangkat Utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2E mengulas ringkasan penyederhanaan sfee untuk 7 perangkat utama dalam kerangka kerja aliran, entalpi, dan persamaan energi aliran tunak (sfee).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bentuk khusus SFEE pada nosel, diffuser, turbin, kompresor, pompa, katup cekik, dan penukar kalor.</p>
  <h4>Poin bahasan</h4><p>Tabel pemetaan suku nol (Q̇=0, Ẇ=0, Δke≈0, Δpe≈0) untuk ketujuh perangkat aliran tunak; kesadaran bahwa asumsi tersebut harus selalu diverifikasi ulang di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>h_1 = h_2 (throttling); w = h_1 − h_2 (turbin adiabatik); V_2^2/2 = V_1^2/2 + (h_1 − h_2) (nosel); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kenali fungsi fisik perangkat, 2) coret suku yang tidak relevan secara beralasan, 3) konfirmasikan syarat batas adiabatik/tunak terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu-satunya kesamaan antara nosel, diffuser, dan katup cekik adalah ketiganya tidak memiliki kerja poros (Ẇ = 0). Latihan: sebutkan perbedaan utama SFEE pada pompa air dibandingkan turbin uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas integrasi ketujuh perangkat menjadi siklus Rankine/Brayton (lihat Buku 66–68).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menjadi peta navigasi Bab 3–11.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus akhir tiap perangkat tanpa memahami asumsi apa yang membuat suku tertentu nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Nosel: Konversi Entalpi Menjadi Energi Kinetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perangkat pemercepat aliran (nosel) menggunakan SFEE adiabatik, meliputi perbandingan kasus ideal, efisiensi isentropik, dan batas fisik kecepatannya.</p>

  <details>
  <summary><h3>A. Persamaan Energi Nosel Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3A mengulas persamaan energi nosel adiabatik dalam kerangka nosel: konversi entalpi menjadi energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kecepatan keluar nosel dari penurunan entalpi fluida.</p>
  <h4>Poin bahasan</h4><p>Asumsi Ẇ = 0, Q̇ ≈ 0 (waktu tinggal sangat singkat), Δpe ≈ 0; percepatan aliran mengorbankan tekanan dan entalpi statis.</p>
  <h4>Definisi &amp; notasi</h4><p>V_2 = √(V_1^2 + 2.000(h_1 − h_2)) (m/s); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konfirmasi Q̇ ≈ 0 dan Ẇ = 0, 2) tentukan h_1 − h_2 dari tabel properti atau c_p(T_1 − T_2), 3) hitung V_2 dan pastikan satuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara masuk nosel adiabatik (c_p = 1,005 kJ/(kg·K)) pada T_1 = 600 K, V_1 = 50 m/s dan keluar pada T_2 = 450 K mencapai kecepatan V_2 = 551,4 m/s. Latihan: hitung V_2 bila kecepatan masuk diabaikan (V_1 = 0) (kunci: 549,1 m/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rancangan geometri nosel konvergen-divergen supersonik (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung SFEE Bab 2B dengan mempertahankan Δke.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan V_1^2 saat V_1 sudah cukup besar (&gt; 100 m/s) sehingga mengurangi akurasi V_2.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Isentropik Nosel Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3B mengulas efisiensi isentropik nosel nyata dalam kerangka nosel: konversi entalpi menjadi energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kerugian gesekan aliran dalam nosel nyata dengan membandingkannya terhadap nosel isentropik ideal.</p>
  <h4>Poin bahasan</h4><p>Definisi η_N sebagai rasio energi kinetik keluar aktual terhadap isentropik; efek gesekan dinding mengubah sebagian energi kinetik kembali menjadi entalpi (kenaikan suhu keluar aktual).</p>
  <h4>Definisi &amp; notasi</h4><p>η_N = (h_1 − h_2a) / (h_1 − h_2s) ≈ V_2a^2 / V_2s^2 (bila V_1 ≈ 0); nilai tipikal 0,90–0,98; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan keadaan isentropik 2s pada P_2, 2) kalikan penurunan entalpi ideal (h_1 − h_2s) dengan η_N, 3) hitung V_2a dan T_2a aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data subbab 3A dengan η_N = 0,90, kecepatan keluar aktual turun dari 551,4 m/s menjadi V_2a = 523,3 m/s dan suhu keluar aktual naik menjadi T_2a = 465,0 K. Latihan: hitung rugi energi kinetik akibat gesekan dalam kJ/kg (kunci: 15,08 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan lapis batas (boundary layer) maupun kekasaran dinding nosel.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan konsep efisiensi isentropik yang diperdalam pada Bab 5, 6, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung kecepatan V_2s dengan η_N alih-alih mengalikan energi kinetik (Δh) dengan η_N.</p>
  </details>

  <details>
  <summary><h3>C. Luas Penampang Keluar Nosel dari Kontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3C mengulas luas penampang keluar nosel dari kontinuitas dalam kerangka nosel: konversi entalpi menjadi energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter atau luas keluar nosel yang diperlukan untuk laju massa tertentu.</p>
  <h4>Poin bahasan</h4><p>Hubungan ṁ = ρ_2·A_2·V_2 = A_2·V_2 / v_2; perhatikan bahwa volume spesifik gas meningkat tajam saat tekanan turun.</p>
  <h4>Definisi &amp; notasi</h4><p>A_2 = (ṁ · v_2) / V_2 (m^2); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan P_2 dan T_2 untuk memperoleh ρ_2 atau v_2, 2) ambil V_2 dari SFEE, 3) hitung A_2 dan diameter keluar D_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada aliran uap atau udara berkecepatan tinggi, naiknya V_2 menyebabkan penampang subsonik menyempit (konvergen). Latihan: hitung luas keluar nosel udara 1,0 kg/s bila V_2 = 523,3 m/s dan ρ_2 = 0,75 kg/m^3 (kunci: 0,00255 m^2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hubungan luas terhadap bilangan Mach (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan SFEE Bab 3A dengan kontinuitas Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rapat massa masuk ρ_1 untuk menghitung luas keluar nosel gas.</p>
  </details>

  <details>
  <summary><h3>D. Peran Nosel pada Tahap Awal Turbin dan Propulsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3D mengulas peran nosel pada tahap awal turbin dan propulsi dalam kerangka nosel: konversi entalpi menjadi energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi nosel (stator/guide vane) mengarahkan fluida berkecepatan tinggi ke sudu turbin.</p>
  <h4>Poin bahasan</h4><p>Konversi tekanan menjadi kecepatan sebelum menumbuk rotor; perbedaan nosel uap pembangkit listrik vs nosel pemadam kebakaran; keterbatasan energi tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh_avail = entalpi tersedia untuk akselerasi (kJ/kg); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi sumber penurunan tekanan, 2) evaluasi besarnya kenaikan energi kinetik, 3) teruskan kecepatan keluar nosel sebagai data masuk perhitungan gaya sudu (rumpun Turbin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada turbin impuls, hampir seluruh penurunan tekanan berlangsung di baris nosel tetap sehingga rotor hanya mengubah arah momentum fluida. Latihan: sebutkan mengapa nosel selalu dirancang sangat pendek dan terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan segitiga kecepatan sudu turbin (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4><p>Menjembatani fungsi nosel dengan kerja poros turbin di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira nosel mampu menghasilkan kerja poros sendiri (Ẇ selalu nol pada nosel).</p>
  </details>

  <details>
  <summary><h3>E. Contoh Terpadu Analisis Nosel Gas dan Uap</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3E mengulas contoh terpadu analisis nosel gas dan uap dalam kerangka nosel: konversi entalpi menjadi energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan prosedur tabel uap (interpolasi) dengan prosedur gas ideal (c_p·ΔT).</p>
  <h4>Poin bahasan</h4><p>Perbandingan sumber data properti; konsistensi pengecekan fasa (munculnya tetesan air saat uap ekspansi terlalu jauh); verifikasi η_N.</p>
  <h4>Definisi &amp; notasi</h4><p>h_2s = h_f + x_2s·h_fg (bila di daerah campuran uap jenuh); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi jenis fluida, 2) untuk uap cek apakah keadaan 2s jatuh di daerah dua-fasa, 3) hitung V_2s dan koreksi dengan η_N.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada nosel udara 600 K → 450 K, pendekatan c_p konstan memberi Δh_s = 150,75 kJ/kg (V_2a = 523,3 m/s pada η_N = 0,90). Latihan: jelaskan kapan asumsi c_p konstan mulai kurang akurat pada gas panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kondensasi non-ekuilibrium (supersaturated steam) dalam nosel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan menjadi cerminan terbalik bagi diffuser di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus gas ideal P·v = R·T untuk menghitung ekspansi uap basah di dalam nosel turbin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Diffuser: Konversi Energi Kinetik Menjadi Tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prinsip kerja diffuser sebagai kebalikan fungsional nosel yang memperlambat fluida untuk menaikkan entalpi dan tekanan statis.</p>

  <details>
  <summary><h3>A. Persamaan Energi Diffuser Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4A mengulas persamaan energi diffuser adiabatik dalam kerangka diffuser: konversi energi kinetik menjadi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan suhu dan entalpi saat fluida diperlambat di dalam diffuser.</p>
  <h4>Poin bahasan</h4><p>Asumsi Ẇ = 0, Q̇ ≈ 0, Δpe ≈ 0; perubahan energi kinetik masuk menjadi kenaikan entalpi statis; kenaikan suhu tanpa penambahan kalor luar.</p>
  <h4>Definisi &amp; notasi</h4><p>h_2 = h_1 + (V_1^2 − V_2^2) / 2.000 (kJ/kg); untuk gas ideal T_2 = T_1 + (V_1^2 − V_2^2)/(2.000·c_p); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung selisih energi kinetik spesifik, 2) tambahkan ke entalpi masuk h_1, 3) cari T_2 dan tekanan naik P_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara masuk diffuser pada V_1 = 250 m/s, T_1 = 280 K dan diperlambat ke V_2 = 40 m/s mengalami kenaikan suhu ΔT = 30,3 K menjadi T_2 = 310,3 K. Latihan: hitung T_2 bila V_2 = 0 m/s (kondisi stagnasi) (kunci: 311,1 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemisahan aliran (flow separation) akibat sudut divergensi terlalu lebar secara CFD.</p>
  <h4>Keterkaitan</h4><p>Membalik fungsi akselerasi Bab 3 menjadi deselerasi dan pemulihan tekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan suhu pada diffuser hanya dapat terjadi jika dinding diffuser dipanaskan.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Properti Stagnasi (Total) pada Diffuser</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4B mengulas konsep properti stagnasi (total) pada diffuser dalam kerangka diffuser: konversi energi kinetik menjadi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan keadaan keluar diffuser kecepatan rendah dengan definisi entalpi dan suhu stagnasi.</p>
  <h4>Poin bahasan</h4><p>Definisi entalpi stagnasi h_0 = h + V^2/2.000; suhu stagnasi T_0 tetap konstan sepanjang aliran adiabatik tanpa kerja poros.</p>
  <h4>Definisi &amp; notasi</h4><p>T_0 = T + V^2 / (2.000·c_p); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung T_0 dari kondisi masuk, 2) periksa bahwa T_0 keluar sama dengan T_0 masuk (adiabatik, Ẇ=0), 3) pisahkan komponen suhu statis dan kinetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara pada subbab 4A (280 K, 250 m/s) memiliki suhu stagnasi T_0 = 311,1 K; hampir seluruhnya pulih sebagai suhu statis 310,3 K saat melambat ke 40 m/s. Latihan: hitung sisa energi kinetik pada V_2 = 40 m/s (kunci: 0,80 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran probe Pitot-statik supersonik (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Mempermudah analisis perbandingan tekanan keluar ideal vs aktual.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tekanan stagnasi P_0 keluar sama dengan P_0 masuk pada diffuser nyata yang bergesekan.</p>
  </details>

  <details>
  <summary><h3>C. Efisiensi Pemulihan Tekanan Diffuser Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4C mengulas efisiensi pemulihan tekanan diffuser nyata dalam kerangka diffuser: konversi energi kinetik menjadi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kerugian gesekan dan turbulensi pada diffuser melalui efisiensi isentropik atau koefisien pemulihan tekanan.</p>
  <h4>Poin bahasan</h4><p>Mengapa pemperlambatan aliran (gradien tekanan balik / adverse pressure gradient) jauh lebih rentan rugi gesekan dibanding percepatan nosel; perbandingan η_D vs η_N.</p>
  <h4>Definisi &amp; notasi</h4><p>η_D = (h_2s − h_1) / (h_2a − h_1); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung h_2a aktual dari SFEE, 2) gunakan P_2 terukur untuk mencari h_2s, 3) hitung η_D untuk mengevaluasi kehilangan tekanan akibat gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara masuk diffuser memiliki h_1 = 280,5 kJ/kg, entalpi keluar aktual h_2a = 310,9 kJ/kg, dan entalpi isentropik pada tekanan keluar P_2 terukur h_2s = 304,8 kJ/kg, sehingga efisiensi pemulihan tekanan η_D = (304,8 − 280,5) / (310,9 − 280,5) = 0,80 (80%). Latihan: jelaskan mengapa sudut divergensi diffuser subsonik biasanya dibatasi kecil (≈ 7°–10°).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain geometris vane diffuser kompresor sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efisiensi isentropik nosel (Bab 3B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi diffuser dapat dihitung dengan rumus persis sama seperti nosel (terbalik pembilang dan penyebutnya).</p>
  </details>

  <details>
  <summary><h3>D. Aplikasi Diffuser pada Mesin Jet dan Sistem Pompa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4D mengulas aplikasi diffuser pada mesin jet dan sistem pompa dalam kerangka diffuser: konversi energi kinetik menjadi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan peran praktis diffuser menaikkan tekanan sebelum fluida masuk ke ruang bakar atau pipa keluar.</p>
  <h4>Poin bahasan</h4><p>Inlet diffuser pesawat subsonik; volute/diffuser pada pompa dan kompresor sentrifugal; pengurangan kerugian gesekan pipa buang.</p>
  <h4>Definisi &amp; notasi</h4><p>P_2 lebih besar dari P_1 dengan V_2 lebih kecil dari V_1; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi posisi diffuser dalam rangkaian mesin, 2) catat target penurunan kecepatan, 3) periksa kenaikan tekanan statis yang dibutuhkan tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diffuser masuk mesin turbofan memperlambat udara cepat agar tekanan meningkat sebelum masuk ke tahap kompresor aksial pertama. Latihan: jelaskan fungsi pipa keluar melebar (diffuser) pada turbin air kaplan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis siklus Brayton pesawat (lihat Buku 67).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman pra-kompresi menuju Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penampang melebar selalu menaikkan tekanan pada semua kecepatan (berlaku hanya di subsonik).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Simetris Nosel vs Diffuser</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4E mengulas ringkasan perbandingan simetris nosel vs diffuser dalam kerangka diffuser: konversi energi kinetik menjadi tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan pemahaman pasangan nosel–diffuser dalam satu kerangka komparatif.</p>
  <h4>Poin bahasan</h4><p>Perbandingan arah perubahan luas penampang (subsonik), tekanan, kecepatan, suhu statis, dan risiko separasi aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel matriks komparasi (ΔP, ΔV, ΔT, η_isentropik); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa tanda ΔV (+ pada nosel, − pada diffuser), 2) pastikan tanda ΔP berlawanan dengan ΔV, 3) verifikasi bahwa pada keduanya Ẇ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan masuk 250 m/s, nosel mendorong fluida makin kencang dengan tekanan turun, sedangkan diffuser mengerem ke 40 m/s untuk menaikkan suhu +30,3 K dan tekanan. Latihan: lengkapi tabel perbandingan untuk kondisi subsonik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas tabel ke rezim supersonik (lihat Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok perangkat tanpa kerja poros dan membuka kelompok kerja poros (Turbin) di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tanda perubahan entalpi positif diffuser pada persamaan nosel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Turbin Uap dan Gas: Ekspansi dan Kerja Poros</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perangkat penghasil kerja poros utama (turbin) dari sisi termodinamika volume atur, mencakup kerja spesifik, daya MW, efisiensi isentropik, dan rugi kalor.</p>

  <details>
  <summary><h3>A. Persamaan Energi Turbin Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5A mengulas persamaan energi turbin adiabatik dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja poros spesifik dan daya keluaran turbin dari penurunan entalpi fluida.</p>
  <h4>Poin bahasan</h4><p>Asumsi tunak, Δke dan Δpe dapat diabaikan terhadap Δh, isolasi termal baik (Q̇_loss ≈ 0); aliran uap/gas berekspansi dari tekanan tinggi ke tekanan rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>w_T = h_1 − h_2 (kJ/kg); Ẇ_T = ṁ(h_1 − h_2) (kW); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan h_1 masuk dari P_1, T_1, 2) tentukan h_2 keluar dari P_2 dan s_2 (atau T_2), 3) kalikan dengan laju massa ṁ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin uap dengan ṁ = 12 kg/s, h_1 = 3.350 kJ/kg, dan h_2s = 2.350 kJ/kg menghasilkan kerja spesifik ideal w_s = 1.000 kJ/kg (daya ideal 12,00 MW). Latihan: hitung daya ideal jika laju massa uap naik menjadi 15 kg/s (kunci: 15,00 MW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika getaran poros maupun desain sudu turbin (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kerangka SFEE Bab 2 untuk perangkat penghasil daya.</p>
  <h4>Kesalahan umum</h4><p>Melupakan konversi satuan kW ke MW saat melaporkan daya turbin pembangkit besar.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Isentropik Turbin Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5B mengulas efisiensi isentropik turbin nyata dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja poros aktual dan kondisi keluar nyata menggunakan efisiensi isentropik η_T.</p>
  <h4>Poin bahasan</h4><p>Peran gesekan fluida dan turbulensi internal yang menaikkan entropi keluar (s_2a &gt; s_1) dan menyisakan entalpi keluar lebih tinggi (h_2a &gt; h_2s); rentang η_T tipikal 0,70–0,92.</p>
  <h4>Definisi &amp; notasi</h4><p>η_T = (h_1 − h_2a) / (h_1 − h_2s); h_2a = h_1 − η_T(h_1 − h_2s); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cari keadaan ideal 2s dengan s_2s = s_1 pada tekanan P_2, 2) hitung w_s = h_1 − h_2s, 3) hitung w_a = η_T · w_s dan h_2a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data subbab 5A dengan η_T = 0,85, kerja aktual turun menjadi w_a = 850 kJ/kg, entalpi keluar naik ke h_2a = 2.500 kJ/kg, dan daya poros aktual menjadi Ẇ_a = 10,20 MW. Latihan: hitung daya aktual jika η_T = 0,80 (kunci: 9,60 MW).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan efisiensi tahap per tahap (stage efficiency) turbin multi-tingkat.</p>
  <h4>Keterkaitan</h4><p>Memakai efisiensi isentropik yang dikenalkan di Bab 3B untuk perangkat berdaya poros.</p>
  <h4>Kesalahan umum</h4><p>Membagi w_s dengan η_T (membuat kerja turbin nyata justru lebih besar daripada ideal).</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh Rugi Kalor (Heat Loss) pada Turbin</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5C mengulas pengaruh rugi kalor (heat loss) pada turbin dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan suku Q̇_out pada neraca energi turbin berukuran kecil atau berisolasi kurang baik.</p>
  <h4>Poin bahasan</h4><p>Perbedaan turbin pembangkit besar (hampir adiabatik) dengan turbin gas mikro atau turbocharger yang memancarkan panas ke lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_T = ṁ(h_1 − h_2) − Q̇_out; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah Q̇_out diberikan atau dapat dihitung per kg (q_out), 2) kurangkan Q̇_out dari penurunan entalpi aliran, 3) bandingkan pengaruhnya terhadap daya bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila turbin pada subbab 5B (10,20 MW) mengalami kehilangan kalor 120 kW akibat isolasi casing rusak, daya poros bersih turun menjadi 10,08 MW. Latihan: hitung rugi daya spesifik q_out dalam kJ/kg pada ṁ = 12 kg/s (kunci: 10,0 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung koefisien konveksi casing turbin ke udara luar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus adiabatik (5A–5B) dengan kondisi nyata non-adiabatik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan Q̇_out dengan penurunan entalpi seolah panas yang bocor menambah daya poros.</p>
  </details>

  <details>
  <summary><h3>D. Turbin Gas dengan Pendekatan Gas Ideal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5D mengulas turbin gas dengan pendekatan gas ideal dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan ekspansi turbin gas memakai kalor jenis c_p dan rasio kalor jenis k.</p>
  <h4>Poin bahasan</h4><p>Hubungan isentropik T_2s/T_1 = (P_2/P_1)^((k−1)/k); perubahan nilai c_p pada suhu tinggi (1.000–1.500 K); perbandingan metode c_p konstan vs tabel udara.</p>
  <h4>Definisi &amp; notasi</h4><p>w_a = η_T · c_p · T_1 · [1 − (P_2/P_1)^((k−1)/k)]; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek tekanan masuk/keluar dan suhu T_1 (wajib Kelvin!), 2) hitung T_2s dengan eksponen (k−1)/k, 3) hitung kerja aktual dengan η_T.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gas buang (c_p = 1,15 kJ/(kg·K), k = 1,33) berekspansi dari T_1 = 1.200 K pada rasio tekanan 1/8 menghasilkan T_2s = 1.200 × (1/8)^(0,33/1,33) = 716,3 K dan kerja ideal w_s = 1,15 × (1.200 − 716,3) = 556,2 kJ/kg; untuk η_T = 0,88 kerja aktualnya w_a = 489,5 kJ/kg. Latihan: sebutkan mengapa suhu T_1 dalam rumus isentropik tidak boleh memakai °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pendinginan film internal sudu turbin gas modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ekspansi uap (5A–5B) dengan aplikasi gas pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai suhu dalam °C ke dalam persamaan rasio T_2s/T_1 = (P_2/P_1)^((k−1)/k).</p>
  </details>

  <details>
  <summary><h3>E. Ekstraksi Uap dan Turbin Multi-Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5E mengulas ekstraksi uap dan turbin multi-tekanan dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan SFEE multi-keluaran pada turbin yang memiliki cabang ekstraksi (bleeding).</p>
  <h4>Poin bahasan</h4><p>Neraca massa ṁ_1 = ṁ_2 + ṁ_3; neraca energi Ẇ_T = ṁ_1·h_1 − ṁ_2·h_2 − ṁ_3·h_3; alasan ekstraksi uap untuk pemanas air umpan (pengantar siklus regeneratif Buku 66).</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_1 = Σṁ_out; Ẇ_T = ṁ_1·h_1 − Σ(ṁ_i·h_i); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi fraksi massa ekstraksi y = ṁ_2 / ṁ_1, 2) pastikan massa keluar sama dengan masuk, 3) hitung daya total sebagai penjumlahan suku entalpi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin dengan ṁ_1 = 12 kg/s (h_1 = 3.350 kJ/kg) mengekstrak 2 kg/s pada h_2 = 2.800 kJ/kg dan sisanya 10 kg/s keluar di h_3 = 2.500 kJ/kg menghasilkan Ẇ_T = 9,60 MW. Latihan: hitung selisih daya dibanding tanpa ekstraksi (10,20 MW) (kunci: 0,60 MW).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoptimalkan fraksi ekstraksi siklus Rankine regeneratif penuh (lihat Buku 66).</p>
  <h4>Keterkaitan</h4><p>Memperluas SFEE tunggal menjadi sistem bercabang yang siap dipakai di Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh ṁ_1 dengan (h_1 − h_3) saat sebagian uap sebenarnya sudah keluar lebih dulu di tengah turbin.</p>
  </details>

  <details>
  <summary><h3>F. Batas Kualitas Uap Keluar dan Diagram h–s (Mollier)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5F mengulas batas kualitas uap keluar dan diagram h–s (mollier) dalam kerangka turbin uap dan gas: ekspansi dan kerja poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan ekspansi turbin nyata dan memeriksa batas fraksi uap kering keluar.</p>
  <h4>Poin bahasan</h4><p>Pembacaan garis vertikal isentropik (s konstan) vs garis miring ke kanan aktual pada diagram h–s; bahaya erosi tetesan air jika kualitas uap x_2a &lt; 0,88–0,90.</p>
  <h4>Definisi &amp; notasi</h4><p>s_2a &gt; s_1; x_2a = kualitas uap keluar aktual; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik 1 pada diagram h–s/T–s, 2) tarik garis lurus ke bawah hingga P_2 untuk titik 2s, 3) geser ke kanan sesuai η_T untuk titik 2a dan baca x_2a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: efisiensi isentropik lebih rendah menggeser titik keluar ke kanan (entalpi dan kualitas uap sedikit lebih tinggi dibanding 2s) namun mengorbankan daya listrik. Latihan: jelaskan mengapa turbin pembangkit selalu menghindari daerah kualitas uap sangat basah.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang pengering/moisture separator mekanis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan kebalikan kerjanya pada Kompresor di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik aktual 2a boleh berada di sebelah kiri titik ideal 2s pada diagram T–s adiabatik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kompresor Gas: Kerja Masuk dan Efisiensi Isentropik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kompresor sebagai pemakan kerja poros pada fluida termampatkan, meliputi kompresi adiabatik, pendinginan antar-tahap, dan efisiensi isentropik.</p>

  <details>
  <summary><h3>A. Persamaan Energi Kompresor Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6A mengulas persamaan energi kompresor adiabatik dalam kerangka kompresor gas: kerja masuk dan efisiensi isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya masuk minimum dan aktual yang dibutuhkan untuk menaikkan tekanan gas.</p>
  <h4>Poin bahasan</h4><p>Asumsi tunak, Δke dan Δpe dapat diabaikan, aliran adiabatik (Q̇ ≈ 0); kenaikan entalpi dan suhu gas akibat kerja poros masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>w_C = h_2 − h_1 (kJ/kg); Ẇ_C = ṁ(h_2 − h_1) (kW); PR = P_2 / P_1; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan T_1 (K) dan rasio tekanan PR = P_2/P_1, 2) hitung T_2s = T_1·PR^((k−1)/k) untuk gas ideal, 3) hitung kerja ideal w_cs = c_p(T_2s − T_1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara (ṁ = 0,5 kg/s, c_p = 1,005 kJ/(kg·K), k = 1,4) dikompresi dari P_1 = 100 kPa, T_1 = 300 K dengan PR = 6 mencapai T_2s = 500,6 K dan kerja ideal w_cs = 201,6 kJ/kg. Latihan: hitung T_2s jika PR = 4 (kunci: 445,8 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika katup buluh maupun desain rotor ulir (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan fungsional dari turbin pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan kerja kompresor dengan faktor η_C (seperti turbin) alih-alih membaginya dengan η_C.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Isentropik Kompresor Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6B mengulas efisiensi isentropik kompresor nyata dalam kerangka kompresor gas: kerja masuk dan efisiensi isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja poros aktual dan kenaikan suhu keluar kompresor akibat ireversibilitas internal.</p>
  <h4>Poin bahasan</h4><p>Pengaruh gesekan yang menuntut kerja poros lebih besar dari ideal (w_ca &gt; w_cs) dan menghasilkan suhu keluar lebih tinggi (T_2a &gt; T_2s); rentang η_C tipikal 0,75–0,88.</p>
  <h4>Definisi &amp; notasi</h4><p>η_C = (h_2s − h_1) / (h_2a − h_1); w_ca = w_cs / η_C; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung w_cs dari keadaan ideal 2s, 2) bagi w_cs dengan η_C untuk memperoleh w_ca aktual, 3) hitung suhu keluar aktual T_2a = T_1 + w_ca / c_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data subbab 6A dengan η_C = 0,80, kerja aktual melonjak menjadi w_ca = 251,9 kJ/kg, daya listrik poros Ẇ_a = 126,0 kW, dan suhu keluar naik ke T_2a = 550,7 K (+50,1 K di atas ideal!). Latihan: hitung daya aktual jika η_C membaik menjadi 0,85 (kunci: 118,6 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerugian mekanis motor penggerak listrik eksternal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi efisiensi isentropik turbin Bab 5B dengan arah perbandingan terbalik.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai h_2s sebagai suhu keluar aktual kompresor ketika menghitung beban pendingin setelahnya.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh Pendinginan Casing (Kompresor Non-Adiabatik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6C mengulas pengaruh pendinginan casing (kompresor non-adiabatik) dalam kerangka kompresor gas: kerja masuk dan efisiensi isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan pelepasan kalor Q̇_out pada kompresor torak bersirip atau berjaket air.</p>
  <h4>Poin bahasan</h4><p>Pendinginan selama kompresi menurunkan kerja poros spesifik dibandingkan proses adiabatik murni; persamaan neraca energi lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_C = ṁ(h_2 − h_1) + Q̇_out; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat suhu masuk/keluar gas serta laju pelepasan kalor Q̇_out, 2) jumlahkan Q̇_out dengan laju kenaikan entalpi gas, 3) verifikasi kesesuaian dengan daya poros terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor yang melepaskan kalor 15 kW melalui sirip pendingin sementara entalpi aliran udara naik 95 kW membutuhkan daya poros total 110 kW. Latihan: sebutkan mengapa kompresor isotermal menjadi batas kerja minimum teoretis.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi sirip pendingin maupun jaket air silinder.</p>
  <h4>Keterkaitan</h4><p>Memperluas kasus adiabatik subbab 6A–6B.</p>
  <h4>Kesalahan umum</h4><p>Mengira pelepasan kalor Q̇_out mengurangi nilai total Ẇ_C pada rumus Ẇ_C = ṁ(h_2−h_1) + Q̇_out (tanda berlawanan dari turbin).</p>
  </details>

  <details>
  <summary><h3>D. Kompresi Bertahap dengan Intercooling (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6D mengulas kompresi bertahap dengan intercooling (pengantar) dalam kerangka kompresor gas: kerja masuk dan efisiensi isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penghematan kerja kompresor saat gas didinginkan kembali di antara dua tahap kompresi.</p>
  <h4>Poin bahasan</h4><p>Alasan fisik: kerja kompresi tunak ∫v dP sebanding dengan volume spesifik gas v (semakin dingin, semakin kecil v); rasio tekanan optimum P_x = √(P_1·P_2).</p>
  <h4>Definisi &amp; notasi</h4><p>w_rev_sf = ∫ v dP; P_x = √(P_1 · P_2); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan tekanan antara P_x = √(P_1·P_2), 2) hitung kerja tahap 1, 3) dinginkan ke T_1 lalu hitung kerja tahap 2 dan bandingkan dengan 1 tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk PR total = 6, memakai dua tahap masing-masing PR = √6 ≈ 2,45 dengan intercooling kembali ke 300 K menekan suhu keluar puncak dan menghemat kerja secara nyata. Latihan: hitung rasio tekanan per tahap untuk 2 tahap dari 100 kPa ke 900 kPa (kunci: 3,00).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang penukar kalor intercooler secara geometris.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar untuk siklus Brayton regeneratif/intercooled pada Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan jatuh tekanan di dalam penukar kalor intercooler pada perhitungan nyata.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Kerja Isotermal, Politropik, dan Isentropik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6E mengulas perbandingan kerja isotermal, politropik, dan isentropik dalam kerangka kompresor gas: kerja masuk dan efisiensi isentropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga model lintasan kompresi gas pada diagram P–v untuk menilai rentang kerja poros.</p>
  <h4>Poin bahasan</h4><p>Urutan kerja: W_isotermal &lt; W_politropik (1 &lt; n &lt; k) &lt; W_isentropik (n = k); alasan industri berupaya mendekati kompresi isotermal.</p>
  <h4>Definisi &amp; notasi</h4><p>w_poly = [n/(n−1)]·R·T_1·[(P_2/P_1)^((n−1)/n) − 1]; w_iso = R·T_1·ln(P_2/P_1); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi eksponen proses (n = 1, n = politropik, atau n = k), 2) hitung kerja spesifik tiap model pada PR yang sama, 3) bandingkan efisiensi relatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk udara (R = 0,287 kJ/(kg·K), T_1 = 300 K, PR = 6), kerja kompresi isotermal (n = 1) adalah w_iso = 154,3 kJ/kg, kerja politropik (n = 1,3) adalah w_poly = 191,1 kJ/kg, dan kerja isentropik (k = 1,4) adalah w_s = 201,6 kJ/kg — membuktikan urutan hemat kerja 154,3 lebih kecil dari 191,1 lebih kecil dari 201,6 kJ/kg. Latihan: urutkan ketiga proses dari yang paling boros ke paling hemat kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kompresi cair/injeksi minyak secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar perbedaan fluida tak termampatkan (Pompa) di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kerja sistem tertutup (tanpa faktor n/(n−1)) untuk kompresor aliran tunak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pompa Cairan: Kerja Aliran Tak Termampatkan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkontraskan pompa cairan dengan kompresor gas, menjelaskan mengapa pompa hanya membutuhkan daya jauh lebih kecil untuk kenaikan tekanan yang sama.</p>

  <details>
  <summary><h3>A. Persamaan Kerja Pompa Ideal (v · ΔP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7A mengulas persamaan kerja pompa ideal (v · δp) dalam kerangka pompa cairan: kerja aliran tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerja pompa spesifik dan daya poros fluida tak termampatkan dari kenaikan tekanan.</p>
  <h4>Poin bahasan</h4><p>Sifat v ≈ konstan untuk cairan (air, minyak, refrigeran cair); penyederhanaan w_rev = ∫v dP = v(P_2 − P_1); perbandingan volume spesifik cairan vs gas.</p>
  <h4>Definisi &amp; notasi</h4><p>w_ps = v·(P_2 − P_1) (kJ/kg); Ẇ_ps = V̇·ΔP (kW bila V̇ dalam m^3/s dan ΔP dalam kPa); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan fasa cairan (v ≈ konstan), 2) konversi ΔP ke kPa dan v ke m^3/kg, 3) kalikan untuk memperoleh w_ps (kJ/kg) dan daya kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air umpan (ṁ = 15 kg/s, v = 0,001 m^3/kg) menaikkan tekanan sebesar ΔP = 2.000 kPa hanya membutuhkan kerja ideal w_ps = 2,00 kJ/kg (30,0 kW). Latihan: hitung kerja ideal bila ΔP naik menjadi 5.000 kPa (kunci: 5,00 kJ/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan kurva NPSH dan pencegahan kavitasi mekanis (milik rumpun Turbin, Pompa, dan Kompresor).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa back-work ratio siklus Rankine (Buku 66) sangat kecil.</p>
  <h4>Kesalahan umum</h4><p>Membaca tabel cairan terkompresi kasar yang pembulatannya menghilangkan perubahan entalpi kecil 2 kJ/kg.</p>
  </details>

  <details>
  <summary><h3>B. Efisiensi Isentropik Pompa Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7B mengulas efisiensi isentropik pompa nyata dalam kerangka pompa cairan: kerja aliran tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya listrik poros pompa aktual dengan memasukkan faktor efisiensi η_P.</p>
  <h4>Poin bahasan</h4><p>Gesekan impeller dan kebocoran internal menyebabkan w_pa &gt; w_ps dan menaikkan suhu air secara sangat tipis; rentang η_P tipikal 0,65–0,85.</p>
  <h4>Definisi &amp; notasi</h4><p>η_P = w_ps / w_pa = [v(P_2 − P_1)] / (h_2a − h_1); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung kerja ideal w_ps = v·ΔP, 2) bagi dengan η_P untuk mendapat w_pa, 3) kalikan dengan ṁ untuk daya poros aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data subbab 7A dengan η_P = 0,75, kerja spesifik aktual menjadi w_pa = 2,67 kJ/kg dan daya poros pompa menjadi Ẇ_pa = 40,00 kW. Latihan: estimasi kenaikan suhu air jika seluruh kerugian 0,67 kJ/kg berubah menjadi kalor (c_p = 4,186 kJ/(kg·K), kunci: +0,16 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efisiensi motor listrik penggerak maupun VFD.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pola efisiensi isentropik Bab 5B dan 6B untuk cairan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kenaikan tekanan tinggi pada pompa umpan boiler sehingga h_2 disamakan dengan h_1.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Kerja Pompa Jauh Lebih Kecil dari Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7C mengulas mengapa kerja pompa jauh lebih kecil dari kompresor dalam kerangka pompa cairan: kerja aliran tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara kuantitatif pengaruh rapat massa ρ (atau v) pada kerja aliran tunak.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung air (v ≈ 0,001 m^3/kg) vs udara/uap (v ≈ 0,1–1,0 m^3/kg) pada ΔP sama; alasan utama pembangkit listrik mengondensasikan uap kembali menjadi air sebelum dipompa.</p>
  <h4>Definisi &amp; notasi</h4><p>w_rev = ∫ v dP; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih nilai ΔP yang sama untuk air cair dan uap air, 2) bandingkan nilai v keduanya, 3) hitung rasio kerja pompa terhadap kerja kompresor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan tekanan 2.000 kPa membutuhkan 2,00 kJ/kg pada air cair, namun membutuhkan ratusan kJ/kg bila fluida masih berfasa uap. Latihan: jelaskan konsekuensi bagi efisiensi siklus Rankine jika pompa diganti kompresor uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas siklus Rankine superkritis penuh (lihat Buku 66).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat fasa Bab 1E dengan prinsip desain pembangkit daya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan kerja pompa dan kompresor hanya berasal dari efisiensi mekanis alat.</p>
  </details>

  <details>
  <summary><h3>D. Peran Perubahan Elevasi dan Energi Kinetik pada Pompa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7D mengulas peran perubahan elevasi dan energi kinetik pada pompa dalam kerangka pompa cairan: kerja aliran tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan suku Δpe dan Δke pada analisis pompa distribusi air atau PLTA.</p>
  <h4>Poin bahasan</h4><p>Bentuk SFEE lengkap untuk pompa air: w_pa = v(P_2 − P_1) + g(z_2 − z_1)/1.000 + (V_2^2 − V_1^2)/2.000; kesetaraan dengan konsep head pompa H (meter).</p>
  <h4>Definisi &amp; notasi</h4><p>H = w_rev / g (meter); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa beda tinggi z_2 − z_1 antara tangki isap dan buang, 2) tambahkan suku g·Δz/1.000 ke kerja tekanan, 3) konversi total ke kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memompa air setinggi 50 m memerlukan kerja elevasi 9,81×50/1.000 = 0,491 kJ/kg; setara dengan tambahan ΔP sekitar 491 kPa. Latihan: hitung total head bila pompa menaikkan tekanan 2.000 kPa pada Δz = 0 (kunci: 203,9 m).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerugian gesekan mayor/minor pipa Darcy–Weisbach secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi SFEE lengkap Bab 2B pada sistem perpipaan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda tinggi 50–100 m pada sistem pompa air gedung bertingkat tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Turbin, Kompresor, dan Pompa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7E mengulas ringkasan perbandingan turbin, kompresor, dan pompa dalam kerangka pompa cairan: kerja aliran tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tanda kerja, perubahan entalpi, dan rumus efisiensi isentropik ketiga perangkat poros.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan: fasa fluida, arah kerja (keluar vs masuk), tanda ΔP, arah s_2a vs s_2s, serta letak η pada pembilang vs penyebut.</p>
  <h4>Definisi &amp; notasi</h4><p>η_T = w_a/w_s vs η_C = w_s/w_a vs η_P = w_s/w_a; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan selalu η ≤ 1 sebagai uji kewajaran utama, 2) periksa perubahan fasa dan sifat cairan vs gas, 3) validasi daya akhir dalam kW/MW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa 15 kg/s ΔP = 2.000 kPa (η = 0,75) dibutuhkan 40 kW, sedangkan turbin uap 12 kg/s Δh_s = 1.000 kJ/kg (η = 0,85) menghasilkan 10.200 kW (10,20 MW). Latihan: cek rumus mana yang menghasilkan nilai &gt; 1 bila efisiensi salah diletakkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan biaya listrik operasional (lihat Buku 59).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok perangkat kerja poros dan membuka perangkat tanpa kerja poros (Throttling &amp; HX) di Bab 8–10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung efisiensi pompa menggunakan perbandingan h_2a/h_2s bukan selisih entalpi (h_2s−h_1)/(h_2a−h_1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Perangkat Pencekikan (Throttling) dan Efek Joule–Thomson</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis katup ekspansi, pipa kapiler, dan sumbat berpori sebagai proses isentalpik yang menurunkan tekanan tanpa menghasilkan kerja poros.</p>

  <details>
  <summary><h3>A. Asumsi Isentalpik (h_1 ≈ h_2) pada Throttling</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8A mengulas asumsi isentalpik (h_1 ≈ h_2) pada throttling dalam kerangka perangkat pencekikan (throttling) dan efek joule–thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan SFEE untuk katup pencekikan dan membuktikan bahwa entalpi masuk sama dengan keluar.</p>
  <h4>Poin bahasan</h4><p>Geometri sangat pendek (Q̇ ≈ 0), tidak ada poros bergerak (Ẇ = 0), perubahan energi potensial dan kinetik kecil (V_1 ≈ V_2); mengapa proses berlangsung sangat ireversibel (s_2 &gt; s_1).</p>
  <h4>Definisi &amp; notasi</h4><p>h_2 = h_1 (atau u_2 + P_2·v_2 = u_1 + P_1·v_1); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi tidak ada kerja poros maupun pertukaran panas signifikan, 2) samakan entalpi h_2 = h_1, 3) cari sifat keluar (suhu atau kualitas uap x_2) pada tekanan rendah P_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup ekspansi pada sistem pendingin menurunkan tekanan refrigeran cair jenuh dari tekanan kondensor ke tekanan evaporator pada entalpi tetap sehingga sebagian kecil berubah menjadi uap (flash gas). Latihan: sebutkan mengapa throttling tidak dapat diganti dengan garis isentropik pada diagram P–h.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain lubang orifice maupun pegas TXV (milik Buku 52).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat entalpi Bab 2A dengan proses penurunan tekanan murni.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses throttling yang adiabatik berarti juga reversibel/isentropik.</p>
  </details>

  <details>
  <summary><h3>B. Koefisien Joule–Thomson (μ_JT) dan Perubahan Suhu Gas Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8B mengulas koefisien joule–thomson (μ_jt) dan perubahan suhu gas nyata dalam kerangka perangkat pencekikan (throttling) dan efek joule–thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan pencekikan menurunkan suhu (pendinginan), menaikkan suhu (pemanasan), atau tidak mengubah suhu.</p>
  <h4>Poin bahasan</h4><p>Definisi μ_JT = (∂T/∂P)_h; kurva inversi dan suhu inversi maksimum; tanda μ_JT pada gas ideal (= 0) vs gas nyata di bawah/di atas suhu inversi.</p>
  <h4>Definisi &amp; notasi</h4><p>μ_JT = (∂T/∂P)_h (K/bar atau K/MPa); ΔT ≈ μ_JT · ΔP; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi jenis gas dan posisi suhu terhadap suhu inversi, 2) cek tanda μ_JT (positif = mendingin saat tekanan turun), 3) hitung estimasi ΔT = μ_JT·ΔP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk gas nyata nitrogen dengan μ_JT ≈ +0,25 K/bar yang dicekik turun ΔP = −40 bar, suhu gas turun sekitar ΔT = 0,25 × (−40) = −10,0 K. Latihan: apa yang terjadi pada suhu gas hidrogen di suhu ruang saat dicekik jika μ_JT bernilai negatif?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan relasi Maxwell untuk μ_JT secara penuh (lihat buku Termodinamika Lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas berlakunya asumsi gas ideal pada katup pengurang tekanan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua gas pasti menjadi dingin ketika melewati katup pengurang tekanan.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Throttling Tidak Menghasilkan Kerja Poros</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8C mengulas mengapa throttling tidak menghasilkan kerja poros dalam kerangka perangkat pencekikan (throttling) dan efek joule–thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan tekanan pada katup cekik (ireversibel) dengan turbin (reversibel/hampir reversibel).</p>
  <h4>Poin bahasan</h4><p>Kehilangan potensi kerja poros (eksergi hilang); mengapa katup cekik tetap dipilih secara ekonomis pada kulkas dan AC dibanding memasang turbin mini.</p>
  <h4>Definisi &amp; notasi</h4><p>s_gen = ṁ(s_2 − s_1) &gt; 0; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung keadaan keluar turbin isentropik vs katup isentalpik pada P_2 yang sama, 2) bandingkan produksi entropi keduanya, 3) evaluasi trade-off biaya alat vs energi yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang turbin mikro pada AC rumah tangga untuk menggantikan pipa kapiler terlalu mahal dan rawan rusak dibandingkan penghematan kerja kecil yang diperoleh. Latihan: sebutkan satu kasus industri besar yang justru memakai expander alih-alih katup cekik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan eksergi hancur terperinci (lihat Buku 64).</p>
  <h4>Keterkaitan</h4><p>Mengkontraskan katup cekik Bab 8 dengan turbin ekspansi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira entalpi tetap (h_1 = h_2) berarti tidak ada kerugian energi/kualitas energi di dalam katup cekik.</p>
  </details>

  <details>
  <summary><h3>D. Pembentukan Flash Gas pada Throttling Cairan Jenuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8D mengulas pembentukan flash gas pada throttling cairan jenuh dalam kerangka perangkat pencekikan (throttling) dan efek joule–thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung fraksi uap x_2 yang terbentuk seketika setelah cairan jenuh atau terkompresi dicekik.</p>
  <h4>Poin bahasan</h4><p>Rumus kualitas uap x_2 = (h_1 − h_f2) / h_fg2; hubungan antara suhu cairan sebelum katup (subcooling) dengan turunnya porsi flash gas.</p>
  <h4>Definisi &amp; notasi</h4><p>x_2 = (h_1 − h_f2) / h_fg2; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca h_1 dari tekanan tinggi, 2) pada tekanan rendah P_2 baca h_f2 dan h_fg2, 3) hitung x_2 dan cek 0 ≤ x_2 ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cairan masuk memiliki entalpi h_1 = 250 kJ/kg, sementara pada P_2 diketahui h_f2 = 170 kJ/kg dan h_fg2 = 200 kJ/kg, maka x_2 = (250 − 170)/200 = 0,40 (40% massa berubah jadi uap). Latihan: jelaskan efek menurunkan h_1 menjadi 230 kJ/kg terhadap x_2 (kunci: turun jadi 0,30).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian superheat evaporator (milik Buku 58).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis komponen termodinamika dengan dasar refrigerasi (Buku 49).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh cairan tetap 100% cair setelah melewati katup ekspansi menuju tekanan jauh lebih rendah.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Pengukuran Kualitas Uap (Throttling Calorimeter)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8E mengulas aplikasi pengukuran kualitas uap (throttling calorimeter) dalam kerangka perangkat pencekikan (throttling) dan efek joule–thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara memanfaatkan prinsip h_1 = h_2 untuk mengukur kualitas uap basah pada pipa industri.</p>
  <h4>Poin bahasan</h4><p>Prinsip kerja throttling calorimeter: uap basah (P_1 tinggi) dicekik ke tekanan atmosfer (P_2 rendah) hingga menjadi uap panas lanjut agar T_2 dapat dibaca langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>h_f1 + x_1·h_fg1 = h_2(P_2, T_2); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur P_2 dan T_2 pada ruang kalorimeter panas lanjut, 2) baca h_2 dari tabel uap panas lanjut, 3) hitung x_1 = (h_2 − h_f1) / h_fg1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap basah pada P_1 = 1 MPa (h_f1 = 762,8 kJ/kg, h_fg1 = 2.015,3 kJ/kg) dicekik ke P_2 = 100 kPa dan terukur pada suhu panas lanjut T_2 = 120 °C (h_2 = 2.716,6 kJ/kg), sehingga kualitas uap awalnya x_1 = (2.716,6 − 762,8) / 2.015,3 = 0,969 (96,9%). Latihan: mengapa alat ini gagal bila uap awal terlalu basah?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas SOP keselamatan sampling uap tekanan tinggi pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar menuju perangkat perpindahan kalor (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai h_2 dari tabel jenuh padahal uap setelah dicekik sudah berada di daerah panas lanjut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Ruang Pencampur (Mixing Chamber)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perangkat tempat dua atau lebih aliran fluida bercampur langsung tanpa kerja poros dan secara adiabatik.</p>

  <details>
  <summary><h3>A. Neraca Massa dan Energi Ruang Pencampur</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9A mengulas neraca massa dan energi ruang pencampur dalam kerangka ruang pencampur (mixing chamber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu dan entalpi akhir hasil pencampuran langsung dua aliran fluida.</p>
  <h4>Poin bahasan</h4><p>Asumsi tunak, adiabatik terhadap luar (Q̇ ≈ 0), tanpa kerja poros (Ẇ = 0); contoh keran air mandi panas-dingin, open feedwater heater, dan pencampuran udara.</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_1 + ṁ_2 = ṁ_3; ṁ_1·h_1 + ṁ_2·h_2 = ṁ_3·h_3; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tulis neraca massa total, 2) tulis neraca entalpi tanpa suku kerja atau kalor luar, 3) selesaikan h_3 atau T_3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air panas 2,0 kg/s pada 80 °C dicampur air dingin 5,0 kg/s pada 20 °C menghasilkan suhu campuran T_mix = (2×80 + 5×20)/7 = 37,1 °C. Latihan: hitung T_mix jika laju air panas dinaikkan menjadi 5,0 kg/s (kunci: 50,0 °C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika turbulensi pencampuran fluida CFD.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan aplikasi SFEE multi-aliran dari Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika suhu (80+20)/2 tanpa membobotkan laju aliran massa masing-masing.</p>
  </details>

  <details>
  <summary><h3>B. Pencampuran Fluida Dua Fasa (Open Feedwater Heater)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9B mengulas pencampuran fluida dua fasa (open feedwater heater) dalam kerangka ruang pencampur (mixing chamber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan ruang pencampur pada uap panas yang dicampur air dingin untuk memanaskan air umpan boiler.</p>
  <h4>Poin bahasan</h4><p>Perbedaan entalpi besar antara uap ekstraksi dan air cair; penentuan rasio massa ekstraksi uap y agar campuran keluar tepat sebagai cairan jenuh.</p>
  <h4>Definisi &amp; notasi</h4><p>y·h_uap + (1 − y)·h_air = h_f_keluar; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) samakan tekanan seluruh aliran masuk dan keluar, 2) baca h_uap, h_air, dan h_f_keluar, 3) selesaikan y = (h_f_keluar − h_air)/(h_uap − h_air).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika uap ekstraksi masuk pada h_uap = 2.800 kJ/kg, air umpan dingin pada h_air = 200 kJ/kg, dan campuran keluar jenuh pada h_f_keluar = 700 kJ/kg, maka fraksi ekstraksi uap y = (700 − 200) / (2.800 − 200) = 0,192 (19,2%). Latihan: sebutkan syarat tekanan ketiga pipa yang terhubung pada open feedwater heater.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci siklus regeneratif penuh (milik Buku 66).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ekstraksi turbin Bab 5E dengan pemanas air umpan.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan suhu uap dan suhu air secara langsung tanpa menggunakan entalpi (mengabaikan kalor laten pengembunan).</p>
  </details>

  <details>
  <summary><h3>C. Pencampuran Adiabatik pada Sistem Tata Udara</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9C mengulas pencampuran adiabatik pada sistem tata udara dalam kerangka ruang pencampur (mixing chamber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip pencampuran pada kotak pencampur (mixing box) udara balik dan udara segar.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan laju massa udara kering, entalpi, dan rasio kelembapan ω; perbedaan suhu bola kering dan kelembapan setelah dicampur.</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_a1·h_1 + ṁ_a2·h_2 = ṁ_a3·h_3; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan massa yang dipakai adalah udara kering (ṁ_a), 2) tulis neraca entalpi dan massa uap air, 3) selesaikan sifat titik campuran 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencampur udara balik ruang 24 °C dengan udara luar tropis 34 °C pada proporsi 80%:20% menghasilkan suhu campuran sekitar 26 °C sebelum melewati koil pendingin. Latihan: hitung fraksi udara segar jika laju total 5,0 kg/s dan udara segar 1,0 kg/s (kunci: 0,20).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggambar diagram psikrometrik lengkap (lihat Buku 51).</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi konsep lintas rumpun Tata Udara.</p>
  <h4>Kesalahan umum</h4><p>Menghiraukan perbedaan rapat massa udara dingin dan panas saat menggunakan laju aliran volume V̇.</p>
  </details>

  <details>
  <summary><h3>D. Ireversibilitas Pencampuran dan Produksi Entropi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9D mengulas ireversibilitas pencampuran dan produksi entropi dalam kerangka ruang pencampur (mixing chamber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa pencampuran langsung fluida berbeda suhu selalu menaikkan entropi semesta.</p>
  <h4>Poin bahasan</h4><p>Hukum II pada ruang pencampur adiabatik: s_gen = ṁ_3·s_3 − ṁ_1·s_1 − ṁ_2·s_2 &gt; 0; hilangnya peluang memperoleh kerja termal akibat perbedaan suhu disamakan tanpa mesin kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Ṡ_gen = Σṁ_out·s_out − Σṁ_in·s_in &gt; 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung keadaan campuran akhir, 2) baca s_1, s_2, dan s_3 dari tabel properti, 3) pastikan hasil Ṡ_gen selalu positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencampur air panas 80 °C dan dingin 20 °C menjadi 37,1 °C tidak menghilangkan energi (ΔH = 0), tetapi menghancurkan potensi kerja termal (Ṡ_gen &gt; 0). Latihan: sebutkan syarat tunggal agar pencampuran dua aliran identik memiliki Ṡ_gen = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan rumus entropi pencampuran gas berbeda spesies.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Hukum I (9A) dengan perspektif Hukum II.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses adiabatik pada ruang pencampur berarti entropi tetap (isentropik).</p>
  </details>

  <details>
  <summary><h3>E. Strategi Memilih Volume Atur pada Ruang Pencampur Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9E mengulas strategi memilih volume atur pada ruang pencampur kompleks dalam kerangka ruang pencampur (mixing chamber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah pencampuran tiga cabang atau bertingkat dengan langkah rapi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan antara volume atur lokal (tiap simpangan) dan volume atur global (keseluruhan sistem); verifikasi ganda neraca massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Σṁ_in = Σṁ_out dan Σ(ṁ·h)_in = Σ(ṁ·h)_out; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar batas CS melingkupi seluruh ruang pencampur, 2) beri nomor unik pada setiap pipa, 3) verifikasi neraca massa sebelum memasukkan entalpi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pencampur tiga saluran (uap, air panas, air dingin) cukup diselesaikan dengan satu persamaan massa dan satu persamaan energi bila dua laju massa dan tiga entalpi diketahui. Latihan: identifikasi jumlah maksimum besaran yang belum diketahui agar sistem dapat diselesaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan nozzle pencampur jet/ejector.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan transisi ke Penukar Kalor (aliran tak bercampur) di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan satu saluran masuk saat menjumlahkan ṁ_out.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Penukar Kalor: Aliran Tak Bercampur Bertekanan Tetap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis perpindahan kalor antara dua aliran fluida yang dipisahkan dinding padat pada tekanan hampir konstan tanpa kerja poros.</p>

  <details>
  <summary><h3>A. Pilihan Volume Atur pada Penukar Kalor (Global vs Lokal)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10A mengulas pilihan volume atur pada penukar kalor (global vs lokal) dalam kerangka penukar kalor: aliran tak bercampur bertekanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan laju perpindahan kalor Q̇ antara fluida panas dan dingin dengan dua pilihan volume atur.</p>
  <h4>Poin bahasan</h4><p>CV global mencakup kedua fluida (Q̇_eksternal ≈ 0 sehingga ṁ_h·Δh_h = ṁ_c·Δh_c); CV lokal hanya satu aliran untuk menghitung besarnya Q̇ yang berpindah melalui dinding.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇ = ṁ_h(h_h,in − h_h,out) = ṁ_c(h_c,out − h_c,in) (kW); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pilih CV global untuk menyusun persamaan neraca antar-aliran, 2) pastikan kedua fluida tidak bercampur (neraca massa terpisah), 3) gunakan CV satu sisi untuk menghitung Q̇.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air panas (ṁ = 2,0 kg/s, c_p = 4,186 kJ/(kg·K)) didinginkan dari 90 °C ke 40 °C melepas Q̇ = 418,6 kW. Latihan: hitung suhu keluar udara dingin (ṁ = 10 kg/s, c_p = 1,005 kJ/(kg·K), T_in = 25 °C) (kunci: 66,7 °C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi koefisien konveksi Nusselt atau LMTD geometris (milik Buku 41).</p>
  <h4>Keterkaitan</h4><p>Membandingkan pertukaran kalor tak langsung (Bab 10) dengan pencampuran langsung (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan laju massa fluida panas dan dingin seolah keduanya bercampur menjadi satu aliran keluar.</p>
  </details>

  <details>
  <summary><h3>B. Perpindahan Kalor dengan Perubahan Fasa (Boiler &amp; Kondensor)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10B mengulas perpindahan kalor dengan perubahan fasa (boiler &amp; kondensor) dalam kerangka penukar kalor: aliran tak bercampur bertekanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan SFEE penukar kalor pada proses pendidihan dan pengembunan bertekanan tetap.</p>
  <h4>Poin bahasan</h4><p>Suhu fluida hampir konstan selama perubahan fasa; besarnya entalpi penguapan/pengembunan h_fg; keseimbangan antara air pendingin kondensor dan uap keluar turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇ = ṁ_uap · (h_g − h_f) = ṁ_air · c_p · ΔT_air; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi tekanan fasa jenuh, 2) baca perubahan entalpi besar Δh sisi uap, 3) hitung laju massa air pendingin atau kalor bakar yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengembunkan uap basah dengan Δh = 2.000 kJ/kg pada 10 kg/s melepas 20 MW kalor ke air pendingin kondensor. Latihan: hitung debit air pendingin jika kenaikan suhu air ΔT = 10 K (c_p = 4,186, kunci: 477,8 kg/s).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang dimensi pipa kondensor maupun jumlah baffle.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan komponen boiler dan kondensor untuk siklus Rankine Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus ṁ·c_p·ΔT untuk aliran uap yang sedang mengembun pada suhu konstan.</p>
  </details>

  <details>
  <summary><h3>C. Asumsi Tekanan Konstan dan Pemanasan/Pendinginan Pipa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10C mengulas asumsi tekanan konstan dan pemanasan/pendinginan pipa dalam kerangka penukar kalor: aliran tak bercampur bertekanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan analisis aliran pipa tunggal yang dipanaskan atau didinginkan pada tekanan tetap.</p>
  <h4>Poin bahasan</h4><p>Aplikasi SFEE pada pemanas air elektrik, ruang bakar sederhana, dan pemanas udara duct; kalor masuk q_in = h_2 − h_1 = c_p(T_2 − T_1).</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_in = ṁ(h_2 − h_1) (kW); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konfirmasi tidak ada kerja poros (Ẇ = 0) dan jatuh tekanan kecil, 2) tentukan Δh atau c_p·ΔT, 3) kalikan dengan ṁ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemanas udara listrik mengalirkan 1,0 kg/s udara (c_p = 1,005 kJ/(kg·K)) dari 20 °C ke 50 °C membutuhkan daya pemanas 30,15 kW. Latihan: hitung daya bila laju massa udara 2,5 kg/s (kunci: 75,4 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung reaksi kimia pembakaran bahan bakar (lihat Buku 69).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemanasan tekanan konstan dengan subbab cakupan utama buku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai c_v (bukan c_p) untuk menghitung kalor pemanasan fluida yang mengalir pada tekanan konstan.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Rugi Kalor ke Lingkungan pada Penukar Kalor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10D mengulas pengaruh rugi kalor ke lingkungan pada penukar kalor dalam kerangka penukar kalor: aliran tak bercampur bertekanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui neraca energi ketika selubung penukar kalor tidak terisolasi sempurna.</p>
  <h4>Poin bahasan</h4><p>Bentuk modifikasi: ṁ_h(h_h,in − h_h,out) = ṁ_c(h_c,out − h_c,in) + Q̇_loss; dampak terhadap suhu keluar aktual fluida dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_loss = Q̇_lepas_panas − Q̇_serap_dingin; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur laju energi yang dilepas fluida panas, 2) ukur laju energi yang diterima fluida dingin, 3) selisih keduanya adalah Q̇_loss ke udara luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika air panas melepas 418,6 kW namun udara dingin hanya menyerap 390,0 kW, maka rugi isolasi mencapai 28,6 kW (6,8%). Latihan: sebutkan dampak membiarkan pipa uap/air panas tanpa isolasi pada efisiensi sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konduktivitas isolasi kalsium silikat secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin verifikasi neraca energi nyata di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan Q̇_loss pada audit penukar kalor suhu tinggi (di atas 200 °C).</p>
  </details>

  <details>
  <summary><h3>E. Efektivitas Energi dan Batas Keseimbangan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10E mengulas efektivitas energi dan batas keseimbangan suhu dalam kerangka penukar kalor: aliran tak bercampur bertekanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan batas fisik maksimum perpindahan kalor (pinch point) antara aliran paralel dan berlawanan arah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan aliran searah (parallel flow) vs berlawanan arah (counterflow); mengapa pada counterflow suhu keluar fluida dingin bisa melebihi suhu keluar fluida panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_max = C_min · (T_h,in − T_c,in); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung laju kapasitas termal C = ṁ·c_p kedua aliran, 2) identifikasi nilai terkecil C_min, 3) verifikasi suhu keluar tidak melanggar Hukum II (tidak saling silang secara tidak mungkin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus subbab 10A, air panas memiliki C_h = 8,37 kW/K sedangkan udara dingin C_c = 10,05 kW/K; air panas yang turun 50 K memanaskan udara sebesar 41,7 K (25 → 66,7 °C). Latihan: jelaskan mengapa suhu keluar udara pada kasus tersebut tak mungkin mencapai 95 °C.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hubungan NTU-ε analitis penuh (milik Buku 41).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan melengkapi seluruh 7 perangkat dasar aliran tunak.</p>
  <h4>Kesalahan umum</h4><p>Menulis neraca energi yang secara matematis benar tetapi melanggar Hukum II (panas mengalir dari dingin ke panas).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Aliran dalam Pipa, Saluran (Duct), dan Kerugian Gesekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aliran tunak dalam saluran lurus yang dipengaruhi kerja kipas/pemanas listrik dan gesekan dinding sebagai penurunan tekanan.</p>

  <details>
  <summary><h3>A. SFEE pada Aliran Pipa dan Saluran Udara</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11A mengulas sfee pada aliran pipa dan saluran udara dalam kerangka aliran dalam pipa, saluran (duct), dan kerugian gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan neraca energi saluran udara berisolasi maupun ber-pemanas/kipas internal.</p>
  <h4>Poin bahasan</h4><p>Contoh saluran duct ber-heater listrik dan kipas aksial; peran kecil daya kipas dibanding daya pemanas; keseimbangan suhu keluar udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_in + Ẇ_fan = ṁ(h_2 − h_1) + Q̇_loss; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan batas CS mencakup kipas/pemanas di dalam saluran, 2) jumlahkan semua energi masuk (kalor + daya kipas), 3) hitung kenaikan entalpi dan suhu fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas 0,5 kW di dalam saluran udara terisolasi akan menambah energi internal/entalpi udara sebesar tepat 0,5 kW sebagai panas gesekan akhirnya. Latihan: hitung kenaikan suhu udara 1,0 kg/s akibat daya kipas 1,0 kW (kunci: ≈ 1,0 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerugian gesekan turbulen Colebrook–White (milik Buku 03 Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perangkat industri pada Bab 3–10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan panas buang motor kipas yang berada langsung di dalam jalur aliran udara dingin.</p>
  </details>

  <details>
  <summary><h3>B. Konversi Energi Tekanan Menjadi Energi Dalam akibat Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11B mengulas konversi energi tekanan menjadi energi dalam akibat gesekan dalam kerangka aliran dalam pipa, saluran (duct), dan kerugian gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa cairan yang mengalami jatuh tekanan gesekan di pipa panjang suhunya naik sangat sedikit.</p>
  <h4>Poin bahasan</h4><p>Proses adiabatik tanpa kerja poros (h_1 = h_2): Δu = −Δ(Pv) = v(P_1 − P_2); membuktikan perubahan suhu air sangat kecil namun daya pompa yang terbuang besar.</p>
  <h4>Definisi &amp; notasi</h4><p>c_p · ΔT_gesekan = v · ΔP_gesekan; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung ΔP akibat gesekan pipa, 2) kalikan dengan v cairan, 3) bagi dengan c_p untuk mengetahui kenaikan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jatuh tekanan gesekan 100 kPa pada air (v = 0,001, c_p = 4,186) hanya menaikkan suhu air sebesar 0,024 K, tetapi tetap menyedot daya pompa 1,5 kW pada ṁ = 15 kg/s. Latihan: hitung daya pompa yang terbuang bila ΔP gesekan mencapai 300 kPa pada 15 kg/s (kunci: 4,5 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva Moody maupun faktor kekasaran pipa relatif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kaitan antara rugi gesekan pipa dan konsumsi listrik pompa Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi tekanan yang hilang akibat gesekan &#x27;lenyap&#x27; tanpa berubah menjadi energi termal.</p>
  </details>

  <details>
  <summary><h3>C. Efek Perubahan Elevasi pada Pipa Distribusi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11C mengulas efek perubahan elevasi pada pipa distribusi panjang dalam kerangka aliran dalam pipa, saluran (duct), dan kerugian gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan suku Δpe = g·Δz/1.000 pada pipa air dingin gedung tinggi dan jaringan uap tambang.</p>
  <h4>Poin bahasan</h4><p>Hubungan antara energi tekanan, energi potensial, dan gesekan; batas berlakunya persamaan Bernoulli (tanpa gesekan, tak termampatkan, tanpa kalor/kerja).</p>
  <h4>Definisi &amp; notasi</h4><p>P_1/ρ + V_1^2/2 + gz_1 = P_2/ρ + V_2^2/2 + gz_2 (kasus ideal Bernoulli); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek seluruh syarat Bernoulli sebelum memakainya, 2) untuk aliran nyata ber-gesekan gunakan SFEE lengkap, 3) hitung selisih tekanan statis akibat tinggi kolom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pipa air statis setinggi 20 m, perbedaan tekanan antara dasar dan puncak adalah ρ·g·h = 196,2 kPa. Latihan: sebutkan 3 asumsi wajib agar SFEE mereduksi menjadi persamaan Bernoulli.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian mekanika fluida jaringan perpipaan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Termodinamika Teknik dengan dasar Mekanika Fluida.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan Bernoulli murni pada pipa panjang yang memuat pompa, katup, dan transfer kalor besar.</p>
  </details>

  <details>
  <summary><h3>D. Aliran Fluida dengan Rugi Kalor ke Tanah atau Udara</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11D mengulas aliran fluida dengan rugi kalor ke tanah atau udara dalam kerangka aliran dalam pipa, saluran (duct), dan kerugian gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan suhu sepanjang pipa uap/air panas tak terisolasi sempurna.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rumus Q̇_loss = ṁ·c_p·(T_1 − T_2) untuk cairan atau ṁ·(h_1 − h_2) untuk uap; estimasi penurunan kualitas uap akibat kondensasi di pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>T_2 = T_1 − Q̇_loss / (ṁ·c_p); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur/estimasi Q̇_loss per meter dikali panjang pipa, 2) pastikan apakah uap berubah fasa atau hanya turun suhu, 3) hitung T_2 atau x_2 keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air panas 2,0 kg/s di pipa sepanjang 100 m yang melepas 25 kW ke udara dingin akan mengalami penurunan suhu ΔT = 25/(2×4,186) = 3,0 K sebelum mencapai pengguna. Latihan: hitung Q̇_loss maksimum agar penurunan suhu dibatasi 1,0 K (kunci: 8,37 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan resistansi termal silinder multi-lapis (lihat Buku 38).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kesadaran efisiensi distribusi sebelum menuju integrasi siklus di Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan tekanan dan suhu sepanjang pipa distribusi saat menghubungkan boiler ke turbin.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Pemilihan Asumsi pada Masalah Pipa</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11E mengulas daftar periksa pemilihan asumsi pada masalah pipa dalam kerangka aliran dalam pipa, saluran (duct), dan kerugian gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dengan cepat kasus pipa gesekan murni, pemanasan, ekspansi, dan elevasi.</p>
  <h4>Poin bahasan</h4><p>Bagan alir 4 pertanyaan: ada kalor? ada kerja poros? fasa berubah? Δz atau ΔV signifikan?</p>
  <h4>Definisi &amp; notasi</h4><p>SFEE tereduksi sesuai jawaban 4 pertanyaan; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa keempat kondisi batas secara berurutan, 2) coret hanya suku yang terbukti nol/kecil, 3) tulis persamaan kerja yang tersisa sebelum memasukkan angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pipa udara pendek dengan pemanas listrik, Ẇ = 0, Δpe ≈ 0, namun Q̇ &gt; 0 sehingga berlaku Q̇ = ṁ·c_p·ΔT. Latihan: gunakan bagan alir 4 pertanyaan untuk memeriksa pipa umpan boiler vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan aliran transien water hammer.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok perangkat tunggal dan membuka analisis Hukum II / Efisiensi Isentropik mendalam di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku Q̇_loss pada pipa panjang luar ruang tanpa mengecek orde besarnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Hukum II dan Efisiensi Isentropik Perangkat Nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan dasar Hukum II Termodinamika untuk aliran tunak, menjelaskan arti fisik entropi yang dibangkitkan (Ṡ_gen) dan konsistensi seluruh efisiensi isentropik.</p>

  <details>
  <summary><h3>A. Neraca Entropi untuk Volume Atur Aliran Tunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12A mengulas neraca entropi untuk volume atur aliran tunak dalam kerangka hukum ii dan efisiensi isentropik perangkat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan kesetimbangan entropi tunak untuk menilai apakah sebuah proses mungkin terjadi.</p>
  <h4>Poin bahasan</h4><p>Konsep transfer entropi lewat kalor (Q̇_k/T_k) dan lewat aliran massa (ṁ·s); syarat universal Hukum II bahwa pembangkitan entropi Ṡ_gen ≥ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Ṡ_gen = Σṁ_out·s_out − Σṁ_in·s_in − Σ(Q̇_k / T_k) ≥ 0 (kW/K); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan suhu batas T_k (wajib Kelvin!), 2) baca s masuk/keluar fluida, 3) hitung Ṡ_gen dan pastikan nilainya ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila perhitungan sebuah turbin adiabatik menghasilkan Ṡ_gen negatif, pasti terjadi kesalahan data, pembacaan tabel, atau asumsi proses yang melanggar Hukum II. Latihan: jelaskan arti fisik bila Ṡ_gen = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pertidaksamaan Clausius secara formal (milik Buku 63).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi seluruh efisiensi isentropik pada Bab 3–7.</p>
  <h4>Kesalahan umum</h4><p>Memakai suhu Celsius (°C) pada penyebut suku Q̇_k / T_k.</p>
  </details>

  <details>
  <summary><h3>B. Diagram T–s dan h–s sebagai Peta Efisiensi Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12B mengulas diagram t–s dan h–s sebagai peta efisiensi perangkat dalam kerangka hukum ii dan efisiensi isentropik perangkat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca lintasan ideal (vertikal) vs aktual (miring ke kanan) pada diagram T–s dan h–s.</p>
  <h4>Poin bahasan</h4><p>Arah panah proses turun (ekspansi turbin/nosel) vs naik (kompresi pompa/kompresor); mengapa garis ireversibel adiabatik selalu bergeser ke arah entropi lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Δs_adiabatik = s_2a − s_1 &gt; 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik masuk 1 pada kurva tekanan P_1, 2) tarik garis vertikal menuju P_2 untuk titik 2s, 3) geser ke kanan pada garis P_2 konstan untuk menemukan titik 2a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diagram h–s turbin uap (Bab 5B), titik 2s terletak di h = 2.350 kJ/kg sedangkan titik 2a nyata bergeser ke kanan-atas di h = 2.500 kJ/kg. Latihan: sketsa perbandingan arah geser 2a terhadap 2s untuk kompresor udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat skala grafik Mollier pabrikan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyediakan visualisasi intuitif bagi seluruh perhitungan Bab 3–7.</p>
  <h4>Kesalahan umum</h4><p>Menggambar titik keluar kompresor aktual di sebelah kiri titik isentropiknya.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Kerja Hilang dengan Ṡ_gen (Teorema Gouy–Stodola)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12C mengulas hubungan kerja hilang dengan ṡ_gen (teorema gouy–stodola) dalam kerangka hukum ii dan efisiensi isentropik perangkat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi daya yang terbuang akibat gesekan langsung dari laju pembangkitan entropi.</p>
  <h4>Poin bahasan</h4><p>Definisi kerja hilang (irreversibility / exergy destruction) İ = T_0 · Ṡ_gen; peran suhu lingkungan mati T_0 (mis. 298–300 K).</p>
  <h4>Definisi &amp; notasi</h4><p>İ = T_0 · Ṡ_gen (kW); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung Ṡ_gen dari neraca entropi (12A), 2) tetapkan suhu lingkungan T_0 (K), 3) kalikan untuk mengetahui daya kW yang hilang selamanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah kompresor memiliki laju pembangkitan entropi Ṡ_gen = 0,08 kW/K pada lingkungan T_0 = 300 K, maka daya yang hancur akibat ireversibilitas mencapai İ = 24,0 kW. Latihan: hitung İ bila Ṡ_gen turbin mencapai 2,5 kW/K pada T_0 = 300 K (kunci: 750 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis eksergi kimia maupun termoeconomics penuh (lihat Buku 64).</p>
  <h4>Keterkaitan</h4><p>Menjembatani entropi abstrak ke kerugian daya nyata dalam kW.</p>
  <h4>Kesalahan umum</h4><p>Mengira İ adalah panas yang keluar dari permukaan casing mesin.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari Kekeliruan Rumus Efisiensi Isentropik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12D mengulas menghindari kekeliruan rumus efisiensi isentropik dalam kerangka hukum ii dan efisiensi isentropik perangkat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum dan menguji keempat rumus efisiensi isentropik agar tidak tertukar saat ujian atau kerja lapangan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan tegas: penghasil daya/kecepatan (turbin &amp; nosel: aktual / ideal) vs penyerap kerja/tekanan (kompresor, pompa, diffuser: ideal / aktual).</p>
  <h4>Definisi &amp; notasi</h4><p>η_T = (h_1−h_2a)/(h_1−h_2s); η_C = (h_2s−h_1)/(h_2a−h_1); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi apakah perangkat menghasilkan atau menyerap kerja/kecepatan, 2) susun rumus agar rasio selalu bernilai 0 &lt; η ≤ 1, 3) uji balik dengan memeriksa apakah s_2a ≥ s_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin dengan w_s = 1.000 kJ/kg dan η = 0,85 menghasilkan w_a = 850 kJ/kg (&lt; w_s), sedangkan kompresor dengan w_s = 201,6 kJ/kg dan η = 0,80 membutuhkan w_a = 251,9 kJ/kg (&gt; w_s). Latihan: uji rumus pada data pompa w_s = 2,00 dan η = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efisiensi politropik tahap kecil (infinitesimal stage efficiency).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 3–7 dalam satu lembar aturan emas.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus efisiensi turbin pada kompresor tanpa menyadari hasil daya aktual menjadi lebih kecil dari ideal.</p>
  </details>

  <details>
  <summary><h3>E. Menaksir Rentang Efisiensi Nyata pada Praktik Industri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12E mengulas menaksir rentang efisiensi nyata pada praktik industri dalam kerangka hukum ii dan efisiensi isentropik perangkat nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan acuan orde besaran efisiensi isentropik wajar untuk memvalidasi data spesifikasi vendor.</p>
  <h4>Poin bahasan</h4><p>Rentang umum: nosel (0,90–0,98), turbin uap besar (0,80–0,92), turbin gas (0,82–0,90), kompresor sentrifugal/aksial (0,78–0,88), pompa sentrifugal (0,65–0,85).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan validasi desain awal; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan klaim brosur dengan rentang fisik wajar, 2) curigai klaim efisiensi &gt; 95% pada kompresor kecil tanpa bukti uji, 3) gunakan nilai konservatif saat estimasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengasumsikan pompa air umpan kecil memiliki η_P = 0,95 pada studi awal akan mengecilkan estimasi kebutuhan daya listrik motor secara tidak realistis. Latihan: pilih nilai konservatif wajar untuk turbin uap mini 500 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak menetapkan angka garansi performa kontrak komersial.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan mengantar ke topik Fluida Nyata, Model Gas, dan Aplikasi Sistem di Bab 13–19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan efisiensi isentropik 100% dalam perhitungan penghematan energi proyek nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Model Gas Ideal vs Gas Nyata dalam Aliran Tunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batasan pendekatan gas ideal (c_p konstan vs variabel) dan kapan tabel uap atau faktor kompresibilitas Z wajib digunakan.</p>

  <details>
  <summary><h3>A. Pendekatan Kalor Spesifik Konstan vs Variabel (Tabel Udara)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13A mengulas pendekatan kalor spesifik konstan vs variabel (tabel udara) dalam kerangka model gas ideal vs gas nyata dalam aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan asumsi cold-air-standard (c_p konstan) cukup akurat vs kapan harus memakai entalpi h(T) dan tekanan relatif P_r.</p>
  <h4>Poin bahasan</h4><p>Variasi c_p udara dari 300 K (1,005 kJ/(kg·K)) hingga 1.000 K (1,142 kJ/(kg·K)); metode P_r dan v_r untuk proses isentropik akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh = c_p,avg · (T_2 − T_1) vs Δh = h(T_2) − h(T_1); P_2/P_1 = P_r2 / P_r1; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek rentang suhu kerja, 2) bila ΔT &lt; 150 K gunakan c_p pada suhu rata-rata, 3) bila ΔT besar gunakan tabel gas ideal dengan P_r.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk ekspansi turbin gas dari 1.200 K ke 700 K, memakai c_p = 1,005 (300 K) meremehkan perubahan entalpi lebih dari 10%! Latihan: jelaskan kapan nilai c_p pada suhu rata-rata memberi kompromi terbaik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinom NASA kalor jenis multi-derajat.</p>
  <h4>Keterkaitan</h4><p>Mempertajam ketelitian perhitungan nosel (Bab 3), turbin gas (Bab 5D), dan kompresor (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan c_p = 1,005 kJ/(kg·K) secara kaku pada gas buang turbin bersuhu 1.400 K.</p>
  </details>

  <details>
  <summary><h3>B. Faktor Kompresibilitas Z dan Penyimpangan Gas Nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13B mengulas faktor kompresibilitas z dan penyimpangan gas nyata dalam kerangka model gas ideal vs gas nyata dalam aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi tekanan tinggi atau dekat titik kritis yang menggugurkan persamaan gas ideal Pv = RT.</p>
  <h4>Poin bahasan</h4><p>Penggunaan tekanan tereduksi P_R = P/P_cr dan suhu tereduksi T_R = T/T_cr; baca grafik kompresibilitas umum Nelson–Obert; dampak deviasi terhadap laju massa ṁ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pv = Z · R · T; P_R = P / P_cr; T_R = T / T_cr; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung P_R dan T_R dari data kritis gas, 2) bila Z mendekati 1,00 (±3%) gas ideal aman, 3) bila tidak, koreksi v = Z·R·T/P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pipa transmisi gas alam bertekanan 70 bar (suhu ruang), faktor Z bisa turun ke ≈ 0,85 sehingga gas ideal salah menaksir laju massa sebesar 15%. Latihan: sebutkan dua kondisi yang membuat gas cenderung berperilaku ideal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan keadaan van der Waals maupun Redlich–Kwong.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi asumsi fluida di Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan soal kompresor gas bertekanan 100 bar memakai Pv = RT tanpa memeriksa nilai Z.</p>
  </details>

  <details>
  <summary><h3>C. Uap Basah vs Uap Panas Lanjut dalam Tabel Properti</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13C mengulas uap basah vs uap panas lanjut dalam tabel properti dalam kerangka model gas ideal vs gas nyata dalam aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca tidak salah memakai persamaan gas ideal untuk uap air atau refrigeran di dekat kubah jenuh.</p>
  <h4>Poin bahasan</h4><p>Mengapa uap air di sekitar titik jenuh memiliki Z jauh di bawah 1; ketepatan interpolasi ganda pada tabel uap panas lanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>x = (v − v_f) / v_fg; h = h_f + x·h_fg; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selalu periksa tabel jenuh lebih dulu pada P atau T yang diketahui, 2) bandingkan sifat kedua dengan nilai jenuh, 3) tentukan fasa sebelum membaca h dan s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap keluar turbin pada P_2 = 10 kPa umumnya masih berupa campuran uap basah sehingga wajib dihitung dengan kualitas x_2. Latihan: sebutkan tanda pasti di tabel bahwa fluida berada pada fasa uap panas lanjut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman CoolProp/REFPROP secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur pembacaan tabel Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel uap jenuh untuk suhu di atas suhu jenuh pada tekanan yang diberikan.</p>
  </details>

  <details>
  <summary><h3>D. Pendekatan Cairan Terkompresi untuk Aliran Air dan Minyak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13D mengulas pendekatan cairan terkompresi untuk aliran air dan minyak dalam kerangka model gas ideal vs gas nyata dalam aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi tekanan pada entalpi cairan terkompresi ketika tabel khusus tidak tersedia.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi standar: v ≈ v_f@T, s ≈ s_f@T, dan h(P,T) ≈ h_f@T + v_f@T·(P − P_sat@T); mengapa suku koreksi tekanan menjadi penting di pompa boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>h ≈ h_f@T + v_f@T · (P − P_sat@T); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca v_f, h_f, dan P_sat pada suhu T cairan, 2) tambahkan suku koreksi v_f(P − P_sat), 3) bandingkan dengan tabel cairan terkompresi jika ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air 20 °C pada P = 2.000 kPa memiliki P_sat ≈ 2,3 kPa sehingga koreksi entalpinya sekitar 0,001 × 1.997,7 = 2,00 kJ/kg, tepat sama dengan kerja pompa ideal Bab 7A! Latihan: hitung koreksi bila P = 10.000 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketergantungan kompresibilitas termal air pada tekanan ekstrem &gt; 50 MPa.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar asal rumus pompa w_ps = v·ΔP pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan h(P,T) = h_f@T secara mentah saat menganalisis kerja pompa bertekanan tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pemilihan Model Fluida Kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13E mengulas ringkasan pemilihan model fluida kerja dalam kerangka model gas ideal vs gas nyata dalam aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan aturan keputusan cepat dalam memilih model gas ideal, tabel uap/refrigeran, atau cairan tak termampatkan.</p>
  <h4>Poin bahasan</h4><p>Matriks pemilihan model untuk udara, gas pembakaran, uap air, refrigeran, dan air/minyak; cek konsistensi satuan R dan k.</p>
  <h4>Definisi &amp; notasi</h4><p>R = R_u / M (kJ/(kg·K)); R_u = 8,3145 kJ/(kmol·K); rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi fluida dan fasa, 2) pilih model properti paling tepat, 3) pastikan tidak mencampur satuan mol (kmol) dengan satuan massa (kg).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara memiliki massa molar 28,97 kg/kmol sehingga R = 0,287 kJ/(kg·K), bukan 8,3145. Latihan: sebutkan model terbaik untuk masing-masing: air umpan boiler, uap keluar superheater, udara masuk kompresor, nitrogen 80 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas campuran gas bereaksi (lihat Buku 69).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka integrasi komponen berurutan di Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta gas udara R = 0,287 untuk menghitung aliran gas uap air atau CO2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Volume Atur Gabungan: Rangkaian Perangkat Berurutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembaca menganalisis dua atau lebih perangkat yang dirangkai seri atau paralel (seperti kompresor + aftercooler atau nosel + turbin) dalam satu sistem terpadu.</p>

  <details>
  <summary><h3>A. Prinsip Penyambungan Keadaan Antara (State Coupling)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14A mengulas prinsip penyambungan keadaan antara (state coupling) dalam kerangka volume atur gabungan: rangkaian perangkat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi keluar perangkat 1 secara konsisten sebagai kondisi masuk perangkat 2.</p>
  <h4>Poin bahasan</h4><p>Penomoran titik keadaan berurutan (1 → 2 → 3); pelacakan jatuh tekanan dan rugi panas di pipa penghubung; pilihan batas volume atur per alat vs gabungan.</p>
  <h4>Definisi &amp; notasi</h4><p>ṁ_1 = ṁ_2 = ṁ_3 (seri); keadaan 2_keluar = 2_masuk; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) beri label angka pada setiap titik sambungan, 2) tulis tabel sifat (P, T, h, s, V) untuk semua titik, 3) selesaikan satu perangkat pada satu waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara keluar kompresor Bab 6B pada T_2a = 550,7 K dan 600 kPa masuk ke aftercooler untuk didinginkan ke 310 K; beban kalor Q̇_out = 0,5×1,005×(550,7−310) = 121,0 kW. Latihan: hitung Q̇_out bila udara didinginkan ke 300 K (kunci: 126,0 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis pipa interkoneksi tekanan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perangkat tunggal Bab 3–10 menjadi rangkaian sistem nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu ideal T_2s (500,6 K) alih-alih suhu aktual T_2a (550,7 K) sebagai suhu masuk aftercooler.</p>
  </details>

  <details>
  <summary><h3>B. Rangkaian Turbin dan Penukar Kalor (Cogeneration Mini)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14B mengulas rangkaian turbin dan penukar kalor (cogeneration mini) dalam kerangka volume atur gabungan: rangkaian perangkat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya poros dan kalor buang berguna secara bersamaan pada rangkaian turbin–heat exchanger.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan uap keluar turbin bertekanan menengah untuk pemanas proses pabrik; efisiensi pemanfaatan energi gabungan (EUF).</p>
  <h4>Definisi &amp; notasi</h4><p>EUF = (Ẇ_T + Q̇_proses) / Q̇_in; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya poros turbin Ẇ_T = ṁ(h_1 − h_2a), 2) hitung kalor proses Q̇_proses = ṁ(h_2a − h_3), 3) evaluasi efisiensi total sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uap keluar turbin pada h_2a = 2.500 kJ/kg (12 kg/s) yang dipakai untuk pemanas proses hingga menjadi cairan jenuh melepaskan kalor jauh lebih besar daripada uapnya terbuang ke kondensor. Latihan: sebutkan mengapa kogenerasi meningkatkan EUF melampaui batas siklus daya tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengoptimalkan ekonomi CHP/kogenerasi pabrik (milik Buku 66 dan rumpun Manajemen Energi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Turbin (Bab 5) dan Penukar Kalor (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menghitung Q̇_proses memakai h_2s padahal uap nyata keluar pada h_2a yang lebih panas.</p>
  </details>

  <details>
  <summary><h3>C. Rangkaian Kompresor Dua Tahap dengan Intercooler</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14C mengulas rangkaian kompresor dua tahap dengan intercooler dalam kerangka volume atur gabungan: rangkaian perangkat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan dua kompresor dan satu penukar kalor pendingin dalam satu lembar kerja neraca energi.</p>
  <h4>Poin bahasan</h4><p>Urutan 1→2 (kompresor 1), 2→3 (intercooler ke T_1), 3→4 (kompresor 2); perhitungan kerja total dan kalor intercooler.</p>
  <h4>Definisi &amp; notasi</h4><p>Ẇ_total = Ẇ_C1 + Ẇ_C2; Q̇_IC = ṁ(h_2a − h_3); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bagi rasio tekanan menjadi PR_1 = PR_2 = √PR_total, 2) hitung daya aktual tiap tahap menggunakan η_C, 3) hitung beban pendingin intercooler Q̇_IC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresi udara dari 100 kPa ke 600 kPa (PR = 6) dalam dua tahap (masing-masing PR ≈ 2,45) pada ṁ = 0,5 kg/s dengan intercooling ke 300 K menekan daya dan suhu keluar secara signifikan dibanding satu tahap 126,0 kW. Latihan: hitung beban pendingin intercooler Q̇_IC dan daya dua tahap aktual pada data PR = 6 di atas dengan η_C = 0,80 (kunci: PR tiap tahap 2,45, T_2a = 409,4 K, Q̇_IC = 55,0 kW, dan Ẇ_total = 109,9 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang tangki separator kondensat antar-tahap.</p>
  <h4>Keterkaitan</h4><p>Memperluas pengantar subbab 6D menjadi perhitungan rangkaian lengkap.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efisiensi dua tahap sama dengan 1 tahap dengan hanya mengalikan rasio tekanan.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian Pompa dan Penukar Kalor (Loop Air Tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14D mengulas rangkaian pompa dan penukar kalor (loop air tertutup) dalam kerangka volume atur gabungan: rangkaian perangkat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sirkulasi air dingin atau panas dalam loop tertutup secara aliran tunak.</p>
  <h4>Poin bahasan</h4><p>Neraca energi total: seluruh daya pompa yang masuk ke fluida pada akhirnya muncul sebagai panas yang wajib dibuang penukar kalor (pendingin).</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_out = Q̇_beban + Ẇ_pompa; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar batas global mengelilingi seluruh loop tertutup, 2) cek bahwa perubahan massa neto nol, 3) pastikan ΣQ̇_in + ΣẆ_in = ΣQ̇_out.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada loop air pendingin dengan beban proses 400 kW dan pompa 40 kW, penukar kalor pembuang panas wajib sanggup membuang 440 kW. Latihan: hitung kenaikan suhu air jika laju aliran 15 kg/s dan Q̇_beban = 440 kW (kunci: 7,0 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi termal tangki ekspansi tertutup.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan pompa (Bab 7) dan penukar kalor (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi daya pompa Ẇ_pompa dalam desain kapasitas pembuangan panas menara pendingin.</p>
  </details>

  <details>
  <summary><h3>E. Rangkaian Komponen pada Uji Neraca Energi Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14E mengulas rangkaian komponen pada uji neraca energi pabrik dalam kerangka volume atur gabungan: rangkaian perangkat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Hukum I pada batas global untuk memverifikasi kelengkapan data ukur beberapa perangkat sekaligus.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan penutupan neraca energi (energy balance closure); identifikasi kebocoran atau sensor yang melenceng saat ΣĖ_in ≠ ΣĖ_out.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat (%) = |Ė_in − Ė_out| / Ė_in × 100%; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur seluruh aliran masuk dan keluar di batas luar sistem, 2) jumlahkan energi masuk vs keluar, 3) investigasi jika selisih melebihi ±5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah modul termal menerima 500 kW energi namun seluruh keluaran terukur hanya 430 kW, selisih 70 kW (14%) menandakan adanya rugi isolasi tak terukur atau kesalahan sensor aliran. Latihan: sebutkan 3 sumber umum ketidakseimbangan neraca energi lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol audit energi ISO 50002 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka gerbang menuju pengantar siklus termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan angka agar pas 100% dengan mengubah data pengukuran aliran tanpa memeriksa akar masalah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Jembatan Menuju Siklus Daya dan Refrigerasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan ketujuh perangkat aliran tunak menjadi gambaran awal siklus tertutup (Rankine, Brayton, dan Kompresi Uap) sebagai jembatan langsung ke Buku 66–68 tanpa mengulas siklus penuh.</p>

  <details>
  <summary><h3>A. Merangkai Empat Perangkat Menjadi Siklus Rankine Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15A mengulas merangkai empat perangkat menjadi siklus rankine sederhana dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran pompa, boiler, turbin, dan kondensor dalam pembangkit daya uap.</p>
  <h4>Poin bahasan</h4><p>Alur tertutup 1→2 (pompa), 2→3 (boiler), 3→4 (turbin), 4→1 (kondensor); pemakaian rumus SFEE masing-masing perangkat yang sudah dipelajari.</p>
  <h4>Definisi &amp; notasi</h4><p>η_th = (Ẇ_T − Ẇ_P) / Q̇_in; BWR = Ẇ_P / Ẇ_T; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan keempat komponen pada diagram alir, 2) tulis persamaan SFEE tiap alat, 3) hitung kerja bersih dan efisiensi termal awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan Ẇ_T = 10,20 MW (Bab 5B) dan Ẇ_P = 0,04 MW (Bab 7B), kerja bersih adalah 10,16 MW dan rasio kerja balik (BWR) sangat kecil (&lt; 0,5%). Latihan: sebutkan 2 perangkat yang tidak menghasilkan/memakan kerja poros dalam siklus Rankine.</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis optimasi reheat, regeneratif, dan superkritis penuh (milik Buku 66).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju Buku 66 (Siklus Daya Uap).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kerja bersih siklus dengan kerja turbin tanpa mengurangi kerja pompa.</p>
  </details>

  <details>
  <summary><h3>B. Merangkai Komponen Menjadi Siklus Brayton Dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15B mengulas merangkai komponen menjadi siklus brayton dasar dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan perbedaan utama siklus gas (kompresor + ruang bakar + turbin) dari siklus uap.</p>
  <h4>Poin bahasan</h4><p>Penggunaan kompresor gas (Bab 6) alih-alih pompa (Bab 7); mengapa back-work ratio (BWR) turbin gas jauh lebih tinggi (40%–70%).</p>
  <h4>Definisi &amp; notasi</h4><p>η_th = (Ẇ_T − Ẇ_C) / Q̇_in; BWR = Ẇ_C / Ẇ_T; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan kerja kompresor Bab 6B (251,9 kJ/kg) terhadap kerja pompa Bab 7B (2,67 kJ/kg), 2) pahami akibatnya pada sensitivitas efisiensi komponen, 3) rujuk Buku 67 untuk analisis penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika efisiensi isentropik kompresor dan turbin gas turun beberapa persen saja, kerja bersih siklus Brayton anjlok jauh lebih tajam dibanding siklus Rankine. Latihan: sebutkan perbedaan wujud fluida masuk kompresor vs pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas siklus gabungan CCGT maupun regenerator penuh (milik Buku 67).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dan Bab 6 ke jembatan Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Mengira BWR turbin gas sama kecilnya dengan BWR pembangkit listrik tenaga uap.</p>
  </details>

  <details>
  <summary><h3>C. Merangkai Komponen Menjadi Siklus Kompresi Uap Dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15C mengulas merangkai komponen menjadi siklus kompresi uap dasar dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kompresor, kondensor, katup cekik (throttling), dan evaporator menjadi sistem pendingin.</p>
  <h4>Poin bahasan</h4><p>Fungsi membalik arah kerja untuk memindahkan kalor dari suhu rendah ke tinggi; penggunaan COP sebagai metrik (bukan efisiensi termal).</p>
  <h4>Definisi &amp; notasi</h4><p>COP_R = Q̇_evap / Ẇ_comp; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan 4 alat aliran tunak (Bab 6, 8, 10), 2) cek konservasi energi Q̇_cond = Q̇_evap + Ẇ_comp, 3) rujuk Buku 49 dan Buku 68 untuk pendalaman siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem pendingin dengan Q̇_evap = 10 kW dan Ẇ_comp = 3 kW, kalor yang dilepas kondensor wajib sebesar 13 kW dengan COP = 3,33. Latihan: identifikasi perangkat mana yang bersifat isentalpik dalam siklus ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan refrigeran maupun metrik musiman CSPF (lihat Buku 50 dan 59).</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan lintas siklus menuju Buku 49 dan 68.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan efisiensi siklus refrigerasi tidak boleh melebihi 100% (COP wajar bernilai 2,5–6,0).</p>
  </details>

  <details>
  <summary><h3>D. Keseimbangan Energi Global pada Siklus Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15D mengulas keseimbangan energi global pada siklus tertutup dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dalam satu siklus penuh ΣQ̇_net = ΣẆ_net.</p>
  <h4>Poin bahasan</h4><p>Pembatalan suku Δh saat seluruh proses dijumlahkan mengelilingi siklus tertutup (∮dh = 0); uji konsistensi wajib untuk memvalidasi setiap perhitungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q̇_in − Q̇_out = Ẇ_out − Ẇ_in; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jumlahkan semua kalor masuk dan keluar dari batas global siklus, 2) jumlahkan semua kerja keluar dan masuk, 3) pastikan selisihnya nol (dalam batas pembulatan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila boiler memberi 30 MW dan kondensor membuang 19,84 MW, maka kerja bersih wajib tepat 10,16 MW (turbin 10,20 MW minus pompa 0,04 MW). Latihan: verifikasi apakah siklus dengan Q̇_in = 100 kW, Q̇_out = 60 kW, Ẇ_T = 50 kW, dan Ẇ_C = 15 kW seimbang (kunci: tidak, selisih 5 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus non-ekuilibrium transien.</p>
  <h4>Keterkaitan</h4><p>Memberikan teknik uji silang (sanity check) sebelum memasuki Buku 66–68.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjumlahkan daya turbin tanpa memasukkan komponen daya kompresor/pompa dalam cek neraca siklus.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Peran Efisiensi Isentropik pada Ketiga Siklus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15E mengulas perbandingan peran efisiensi isentropik pada ketiga siklus dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai bagaimana kerugian di satu alat merambat menurunkan kinerja keseluruhan sistem.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tinggi turbin gas terhadap η_C dan η_T; sensitivitas siklus refrigerasi terhadap superheat dan η_C; pengaruh penurunan η_T pada konsumsi bahan bakar boiler.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas kualitatif-kuantitatif; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tandai komponen penyedot/penghasil kerja terbesar, 2) ubah η satu komponen sebesar −5%, 3) amati dampak pada daya bersih atau COP.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turunnya η_T turbin uap sebesar 5% dari 0,85 ke 0,80 memangkas daya keluaran dari 10,20 MW ke 9,60 MW (−0,60 MW). Latihan: urutkan sensitivitas η kompresor dari tertinggi ke terendah antara siklus Brayton, Rankine, dan Kompresi Uap.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan optimasi parametrik perangkat lunak EES penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12 dengan keputusan rekayasa siklus.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan efisiensi pompa sebesar 5% berdampak sama besarnya dengan penurunan efisiensi turbin sebesar 5%.</p>
  </details>

  <details>
  <summary><h3>F. Peta Lanjutan ke Buku 66, 67, dan 68</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15F mengulas peta lanjutan ke buku 66, 67, dan 68 dalam kerangka pengantar jembatan menuju siklus daya dan refrigerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan secara eksplisit bab dan topik mana yang diserahkan ke tiga buku lanjutan dalam rumpun.</p>
  <h4>Poin bahasan</h4><p>Buku 66: Siklus Daya Uap (Rankine, reheat, regeneratif); Buku 67: Siklus Daya Gas (Brayton, Otto, Diesel); Buku 68: Siklus Refrigerasi dan Pompa Kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta batas cakupan seri Termodinamika Teknik; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kuasai seluruh SFEE perangkat tunggal di Buku 65, 2) lanjutkan ke buku siklus sesuai kebutuhan aplikasi (daya uap vs gas vs pendingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemahaman pompa v·ΔP dan ekstraksi turbin Bab 5E/7A adalah prasyarat langsung untuk menyelesaikan soal Rankine regeneratif di Buku 66. Latihan: sebutkan buku tujuan lanjutan bila Anda ingin merancang mesin pesawat jet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menduplikasi uraian siklus penuh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan konseptual Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke buku siklus daya tanpa menguasai pembacaan tabel properti dan konvensi tanda SFEE.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Proses Tak Tunak Singkat: Batas Domain Aliran Tunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar singkat batas luar model aliran tunak (pengisian dan pengosongan tangki) agar pembaca mengenali kapan persamaan SFEE tidak lagi boleh dipakai.</p>

  <details>
  <summary><h3>A. Pengenalan Persamaan Energi Volume Atur Tak Tunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16A mengulas pengenalan persamaan energi volume atur tak tunak dalam kerangka proses tak tunak singkat: batas domain aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kembali suku akumulasi massa dan energi di dalam volume atur.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum dE_CV/dt = Q̇ − Ẇ + Σṁ_in·θ_in − Σṁ_out·θ_out; kapan dm_CV/dt ≠ 0 (mis. pengisian tangki udara kompresor atau pengosongan boiler).</p>
  <h4>Definisi &amp; notasi</h4><p>m_2·u_2 − m_1·u_1 = Q − W + m_in·h_in − m_out·h_out; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa apakah tekanan/massa dalam batas berubah terhadap waktu, 2) jika ya, gunakan bentuk integral waktu (energi dalam u di dalam tangki, entalpi h di jalur pipa!), 3) jangan gunakan SFEE murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tangki kaku adiabatik yang semula berisi udara m_1 = 1,0 kg (u_1 = 214,0 kJ/kg) diisi tambahan m_in = 2,0 kg udara dari saluran berentalpi h_in = 300,0 kJ/kg tanpa kerja poros (W = 0), menghasilkan massa akhir m_2 = 3,0 kg dan energi dalam akhir u_2 = (1,0×214,0 + 2,0×300,0) / 3,0 = 271,3 kJ/kg. Latihan: jelaskan mengapa energi di dalam tangki diwakili oleh u sedangkan aliran pipa diwakili oleh h.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika pengosongan tangki bertahap (ODE numerik).</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas domain dari asumsi tunak Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus SFEE aliran tunak pada kasus pengisian botol oksigen atau kompresor tangki.</p>
  </details>

  <details>
  <summary><h3>B. Indikator Lapangan Proses Tak Tunak vs Quasi-Steady</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16B mengulas indikator lapangan proses tak tunak vs quasi-steady dalam kerangka proses tak tunak singkat: batas domain aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fluktuasi kecil yang masih bisa didekati tunak dari kondisi transien cepat.</p>
  <h4>Poin bahasan</h4><p>Start-up/shutdown boiler dan turbin; perubahan beban mendadak (load rejection); perbedaan konstanta waktu termal pipa vs laju aliran fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>τ = waktu tinggal fluida dalam volume atur; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) amati tren tekanan dan suhu selama beberapa konstanta waktu, 2) gunakan model tunak hanya pada periode stabil (datar), 3) tandai data transien untuk analisis terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengujian efisiensi turbin uap selalu menunggu kondisi stabil minimal 30–60 menit setelah perubahan beban sebelum data dicatat. Latihan: sebutkan dua kejadian pabrik yang wajib diperlakukan sebagai proses tak tunak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol PID transien maupun proteksi surge kompresor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin pengukuran yang diuraikan pada Bab 14E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata suhu selama masa pemanasan awal boiler untuk menghitung efisiensi tunak.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena Kenaikan Suhu saat Pengisian Tangki Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16C mengulas fenomena kenaikan suhu saat pengisian tangki adiabatik dalam kerangka proses tak tunak singkat: batas domain aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan satu contoh intuitif mengapa aliran masuk membawa kerja dorong Pv ke dalam tangki.</p>
  <h4>Poin bahasan</h4><p>Energi masuk = h_in = u_in + P_in·v_in; karena tangki kaku (W = 0) dan adiabatik (Q = 0), seluruh kerja dorong dikonversi menjadi kenaikan energi dalam (u_2 &gt; u_in).</p>
  <h4>Definisi &amp; notasi</h4><p>T_2 = k · T_in (pengisian tangki kosong, gas ideal c_p konstan); rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) nyatakan asumsi tangki kaku, kosong awal, adiabatik, 2) gunakan u_2 = h_in → c_v·T_2 = c_p·T_in, 3) hitung T_2 = (c_p/c_v)·T_in = k·T_in.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: udara ruang 300 K (k = 1,4) yang mengalir mengisi botol kosong terisolasi akan bersuhu ≈ 420 K (147 °C) di akhir pengisian. Latihan: hitung T_2 bila gas argon monoatomik (k = 1,67) pada 300 K (kunci: 501 K).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis keselamatan ledakan bejana tekan secara detail.</p>
  <h4>Keterkaitan</h4><p>Memperjelas arti fisik kerja aliran Pv dari Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengira suhu udara di dalam tangki yang baru diisi tetap sama dengan suhu udara di jalur pipa masuk.</p>
  </details>

  <details>
  <summary><h3>D. Pengosongan Tangki Gas Bertekanan Secara Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16D mengulas pengosongan tangki gas bertekanan secara adiabatik dalam kerangka proses tak tunak singkat: batas domain aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif mengapa tabung gas turun suhunya (berembun) saat dilepas cepat.</p>
  <h4>Poin bahasan</h4><p>Sisa gas di dalam tangki melakukan kerja ekspansi mendorong gas keluar sehingga energi dalamnya turun dan suhu anjlok.</p>
  <h4>Definisi &amp; notasi</h4><p>T_2 / T_1 = (P_2 / P_1)^((k−1)/k) (model isentropik ideal); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi tekanan awal P_1 dan akhir P_2, 2) perhatikan bahwa suhu gas sisa di dalam tabung turun mengikuti hubungan ekspansi adiabatik, 3) waspadai risiko pembekuan katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melepaskan gas nitrogen atau CO2 secara cepat dari tabung bertekanan sering memicu lapisan es di sekitar leher katup akibat penurunan suhu ekstrem. Latihan: sebutkan perbedaan arah perubahan suhu antara pengisian dan pengosongan tangki.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan pelepasan katup pengaman (PSV) standar API 520.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan pengisian (16C) dengan pengosongan (16D).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan proses pengosongan tangki (adiabatik, T turun) dengan throttling isentalpik gas ideal (ΔT = 0).</p>
  </details>

  <details>
  <summary><h3>E. Kesimpulan Batas Validitas SFEE</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16E mengulas kesimpulan batas validitas sfee dalam kerangka proses tak tunak singkat: batas domain aliran tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum syarat mutlak sebelum pembaca memakai seluruh persamaan Buku 65 di dunia kerja.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 4 syarat: massa tetap di CV, energi tetap di CV, aliran masuk/keluar satu dimensi seragam, serta kesetimbangan lokal pada titik ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>SFEE valid ⇔ dm_CV/dt = 0 dan dE_CV/dt = 0; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) verifikasi keempat syarat tunak, 2) jika satu gagal, beralih ke analisis transien atau tunggu sistem stabil, 3) dokumentasikan asumsi dalam laporan teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran uap turbin saat beban penuh 100 MW memenuhi keempat syarat dengan sangat baik sehingga SFEE akurat hingga ±1%–2%. Latihan: tulis satu kalimat peringatan asumsi untuk ditempatkan pada kepala lembar hitung Excel SFEE.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika fluida numerik tak tunak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka analisis ketidakpastian/verifikasi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus aliran tunak secara membuta pada proses batch industri (mis. pengisian autoklaf atau ketel tekanan).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Metodologi Penyelesaian Soal dan Verifikasi Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menanamkan disiplin sistematis insinyur dalam menyelesaikan soal dan proyek termodinamika aliran tunak tanpa kesalahan satuan maupun tanda.</p>

  <details>
  <summary><h3>A. Prosedur Standar 6 Langkah Penyelesaian Masalah SFEE</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17A mengulas prosedur standar 6 langkah penyelesaian masalah sfee dalam kerangka metodologi penyelesaian soal dan verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan alur penyelesaian terstruktur yang mudah diaudit oleh rekan kerja maupun auditor.</p>
  <h4>Poin bahasan</h4><p>6 langkah: 1) gambar skema &amp; batas CV, 2) daftar diketahui &amp; ditanyakan, 3) tulis asumsi eksplisit, 4) pilih persamaan SFEE tereduksi, 5) evaluasi properti (tabel/gas ideal), 6) hitung dan uji kewajaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Format kerja rekayasa baku; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selalu mulai dengan sketsa kotak volume atur berpanah, 2) cantumkan sumber properti (tabel atau nilai c_p, k), 3) beri satuan pada setiap baris hitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menerapkan 6 langkah pada turbin uap 5B langsung mencegah kesalahan tanda minus maupun kelalaian konversi kW ke MW. Latihan: susun ulang satu contoh soal Bab 6 menggunakan template 6 langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan penulisan laporan penelitian akademik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik penyelesaian Bab 2–14.</p>
  <h4>Kesalahan umum</h4><p>Langsung menebak rumus akhir dan memasukkan angka tanpa menggambar skema batas volume atur.</p>
  </details>

  <details>
  <summary><h3>B. Audit Satuan Dimensi dan Konversi Kritis</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17B mengulas audit satuan dimensi dan konversi kritis dalam kerangka metodologi penyelesaian soal dan verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan galat paling umum pada termodinamika teknik akibat faktor 1.000 atau satuan suhu.</p>
  <h4>Poin bahasan</h4><p>Lima jebakan klasik: 1) V^2/2 tanpa ÷1.000 (J/kg vs kJ/kg), 2) gz tanpa ÷1.000, 3) °C vs K pada rasio isentropik, 4) bar vs kPa pada v·ΔP, 5) kW vs MW.</p>
  <h4>Definisi &amp; notasi</h4><p>1 bar = 100 kPa; 1 MPa = 1.000 kPa; K = °C + 273,15; 1 kJ/kg = 1.000 m^2/s^2; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi seluruh data ke basis SI dasar (kPa, K, m, s, kg, kJ) sebelum mulai menghitung, 2) cek kesetaraan dimensi kiri = kanan, 3) verifikasi hasil akhir terhadap satuan yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan lupa membagi V^2/2 dengan 1.000 membuat energi kinetik 100 m/s terlihat sebesar 5.000 kJ/kg (seharusnya 5,0 kJ/kg) — galat seribu kali lipat! Latihan: koreksi kesalahan satuan pada persamaan w = 0,001 m^3/kg × 20 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi lengkap satuan Imperial BTU/lbm/ft·lbf.</p>
  <h4>Keterkaitan</h4><p>Menjadi jaring pengaman numerik bagi seluruh bab.</p>
  <h4>Kesalahan umum</h4><p>Mencampur nilai tekanan bar dan kPa di dalam satu perhitungan kerja pompa.</p>
  </details>

  <details>
  <summary><h3>C. Uji Kewajaran Fisik (Sanity Check) Jawaban Akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17C mengulas uji kewajaran fisik (sanity check) jawaban akhir dalam kerangka metodologi penyelesaian soal dan verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan cara mendeteksi jawaban salah hanya dalam 10 detik melalui intuisi fisis dan batas Hukum II.</p>
  <h4>Poin bahasan</h4><p>Cek batas: 0 &lt; η ≤ 1; T_keluar turbin &lt; T_masuk; T_keluar kompresor &gt; T_masuk; Ṡ_gen ≥ 0; V_nosel &gt; V_masuk; daya pompa &lt;&lt; daya turbin.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 6 tanda fisik; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa tanda positif/negatif sesuai fungsi alat, 2) bandingkan orde besaran dengan rentang industri (Bab 12E), 3) cek kesesuaian posisi titik pada diagram T–s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perhitungan efisiensi kompresor menghasilkan η_C = 1,25 (125%) atau suhu keluar turbin lebih panas dari suhu masuknya, dapat dipastikan 100% ada galat perhitungan. Latihan: tentukan kejanggalan fisik dari klaim &#x27;pompa air 15 kg/s ΔP 2 MPa membutuhkan 4 MW&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi komputasi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keandalan hitungan Bab 3–12.</p>
  <h4>Kesalahan umum</h4><p>Mengumpulkan laporan akhir begitu kalkulator menampilkan angka tanpa memeriksa tanda dan orde besarannya.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Numerik Cepat Menggunakan Skrip Python</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17D mengulas verifikasi numerik cepat menggunakan skrip python dalam kerangka metodologi penyelesaian soal dan verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara membuat kalkulator mini Python untuk memvalidasi perhitungan SFEE secara berulang.</p>
  <h4>Poin bahasan</h4><p>Menulis rumus SFEE, isentropik gas ideal, dan konversi satuan dalam skrip pendek Python; membandingkan hasil manual terhadap skrip untuk menangkap salah pencet kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Pustaka math standar Python 3; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) definisikan konstanta (cp, k, g) dengan komentar satuan, 2) tulis fungsi perangkat (nosel, turbin, kompresor, pompa), 3) cetak output terformat dengan satuan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai Python untuk memvalidasi daya kompresor Bab 6B langsung memberi T_2s = 500,6 K, w_a = 251,9 kJ/kg, dan W_a = 126,0 kW secara presisi dan mudah diulang untuk variasi PR. Latihan: ubah nilai PR dalam skrip untuk memetakan daya pada PR = 4, 6, 8, dan 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pemrograman lanjut atau simulasi CFD.</p>
  <h4>Keterkaitan</h4><p>Membantu otomasi analisis sensitivitas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembulatan angka terlalu dini di langkah antara (mis. membulatkan T_2s ke 500 K sebelum menghitung kerja).</p>
  </details>

  <details>
  <summary><h3>E. Pembulatan dan Angka Penting yang Proporsional</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17E mengulas pembulatan dan angka penting yang proporsional dalam kerangka metodologi penyelesaian soal dan verifikasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar pelaporan jumlah angka desimal yang sesuai dengan ketelitian data masukan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan ketelitian data bacaan tabel (4 angka penting) vs estimasi c_p rata-rata (3 angka penting); menghindari presisi semu seperti melaporkan 10,203847 MW.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan baku 3–4 angka penting; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) simpan seluruh digit penuh selama hitungan antara, 2) bulatkan hanya pada jawaban akhir, 3) laporkan sesuai jumlah angka penting terkecil data masukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila laju massa uap hanya diketahui ±2 angka penting (12 kg/s), melaporkan daya turbin 10,20 MW (atau 10,2 MW) jauh lebih jujur secara ilmiah dibanding 10,20456 MW. Latihan: bulatkan hasil daya 125,963 kW dan kecepatan 523,318 m/s ke 3 dan 4 angka penting.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori propagasi ketidakpastian instrumen laboratorium secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan menyiapkan studi kasus industri Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan hasil di tengah rantai persamaan bertingkat sehingga galat akumulasi membesar di akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Aliran Tunak Skala Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan dua rangkaian analisis terpadu skala pabrik yang menguji penguasaan seluruh perangkat dari Bab 3–14 secara utuh.</p>

  <details>
  <summary><h3>A. Kasus 1: Modul Udara Tekan Industri (Kompresor + Aftercooler + Katup)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18A mengulas kasus 1: modul udara tekan industri (kompresor + aftercooler + katup) dalam kerangka studi kasus terpadu aliran tunak skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jalur pasok udara tekan baru 0,8 kg/s mulai dari isapan atmosfer hingga titik pemakaian.</p>
  <h4>Poin bahasan</h4><p>Titik 1 (100 kPa, 305 K) → kompresor η_C = 0,82 PR = 5 → titik 2a (500 kPa, 522,2 K) → aftercooler ke 315 K → katup pengurang tekanan ke 350 kPa.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan Bab 6B, 8B, dan 14A; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya kompresor Ẇ_C, 2) hitung kalor buang aftercooler Q̇_out, 3) evaluasi perubahan suhu melintasi katup cekik (ideal ΔT ≈ 0 vs gas nyata).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daya kompresor tercatat 174,6 kW (T_2s = 483,1 K, T_2a = 522,2 K) dan beban pendingin aftercooler mencapai 166,6 kW — hampir seluruh daya listrik poros berubah menjadi panas yang wajib dibuang! Latihan: hitung penghematan daya jika rasio tekanan ditekan dari 5 ke 4 pada aliran 0,8 kg/s ini (kunci: daya turun menjadi 145,3 kW sehingga hemat 29,3 kW; catatan: pada data Bab 6B PR 6→4 penghematannya 34,4 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kehilangan tekanan jaringan pipa udara tekan pabrik.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6, 8, dan 14 dalam satu sistem industri nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira udara tekan menyimpan energi panas yang dapat dipakai terus tanpa pendinginan aftercooler.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Evaluasi Unit Daya Uap Mini (Pompa + Boiler + Turbin)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18B mengulas kasus 2: evaluasi unit daya uap mini (pompa + boiler + turbin) dalam kerangka studi kasus terpadu aliran tunak skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kinerja dasar dari sebuah sistem tenaga uap skala 12 kg/s menggunakan data terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Turbin uap (12 kg/s, η_T = 0,85, w_s = 1.000 kJ/kg → 10,20 MW) dipasangkan dengan pompa air umpan (15 kg/s termasuk sirkulasi bantu, ΔP = 2.000 kPa, η_P = 0,75 → 40,0 kW).</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan Bab 5B, 7B, dan 15A; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya aktual turbin dan daya pompa, 2) perhatikan proporsi daya pompa (&lt; 0,4% dari turbin), 3) evaluasi dampak penurunan η_T ke 0,80.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus turbin 12 kg/s, rugi efisiensi isentropik 15% (η_T = 0,85) membuang potensi kerja sebesar 1,80 MW yang jauh lebih besar dibanding seluruh daya pompa 0,04 MW. Latihan: hitung persentase kenaikan daya jika η_T diperbaiki dari 0,85 ke 0,88 (kunci: +3,5% atau +0,36 MW).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung konsumsi bahan bakar boiler maupun efisiensi pembakaran (lihat Buku 66 dan 69).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi angka nyata menuju Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Menghitung daya pompa dan turbin menggunakan laju massa berbeda tanpa mencatat alasan sirkulasi tambahannya.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Pemanfaatan Kalor Buang Air Panas ke Udara Pengering</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18C mengulas kasus 3: pemanfaatan kalor buang air panas ke udara pengering dalam kerangka studi kasus terpadu aliran tunak skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pompa, penukar kalor, dan saluran udara untuk sistem pengeringan industri.</p>
  <h4>Poin bahasan</h4><p>Air panas 1,5 kg/s didinginkan 85→45 °C melepas 251,2 kW untuk memanaskan udara pengering 8,0 kg/s dari 28 °C ke 59,2 °C; evaluasi potensi rugi isolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan Bab 10A, 10D, dan 11D; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung Q̇ lepas sisi air, 2) tentukan T_out udara tanpa rugi isolasi, 3) bandingkan dengan skenario rugi kalor 15,0 kW (6,0%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila rugi isolasi sebesar 15,0 kW terjadi pada casing penukar kalor, suhu udara keluar turun dari 59,2 °C menjadi 57,4 °C. Latihan: hitung laju aliran air panas minimum jika udara wajib mencapai tepat 59,2 °C dengan rugi 15,0 kW tetap ada.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva psikrometrik pengeringan bahan pangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perpindahan kalor tekanan konstan dengan aplikasi proses.</p>
  <h4>Kesalahan umum</h4><p>Melupakan evaluasi rugi isolasi pada suhu air panas 90 °C di lingkungan luar.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Dampak Penurunan Kinerja (Fouling &amp; Kebocoran)</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18D mengulas analisis dampak penurunan kinerja (fouling &amp; kebocoran) dalam kerangka studi kasus terpadu aliran tunak skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan parameter termodinamika aliran tunak dengan degradasi peralatan di lapangan.</p>
  <h4>Poin bahasan</h4><p>Dampak penurunan efisiensi isentropik η_T dan η_C akibat keausan sudu; dampak rugi gesekan pipa (ΔP) terhadap tambahan daya pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔẆ = Ẇ_degradasi − Ẇ_baseline; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tetapkan baseline bersih saat komisioning, 2) hitung tambahan daya saat η_C turun 5% atau ΔP pipa naik 20%, 3) terjemahkan ke biaya tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan η_C kompresor dari 0,80 ke 0,75 menaikkan daya dari 126,0 kW menjadi 134,4 kW (+8,4 kW terus-menerus). Latihan: hitung tambahan energi selama 6.000 jam kerja setahun (kunci: 50.400 kWh/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jadwal pemeliharaan preventif mekanis rinci.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan teori aliran tunak dengan kebutuhan pemantauan kondisi mesin.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan efisiensi isentropik beberapa persen tidak berdampak besar pada biaya energi tahunan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Rekayasa dari Tiga Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18E mengulas ringkasan pelajaran rekayasa dari tiga studi kasus dalam kerangka studi kasus terpadu aliran tunak skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pola desain yang memisahkan sistem efisien dari sistem boros.</p>
  <h4>Poin bahasan</h4><p>Tiga pelajaran: 1) jaga efisiensi isentropik turbin/kompresor tinggi, 2) tekan panas buang tak berguna dan ΔP gesekan, 3) selalu tutup neraca energi dan entropi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip audit energi aliran tunak; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi sumber ireversibilitas terbesar (Ṡ_gen tertinggi), 2) prioritaskan perbaikan pada alat berdaya besar, 3) verifikasi ulang setelah perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ketiga kasus, komponen dengan beda suhu atau gesekan terbesar selalu mendominasi kehilangan potensi kerja. Latihan: pilih satu studi kasus di atas dan identifikasi dua sumber Ṡ_gen utamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas studi kelayakan finansial korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 dan membuka sintesis akhir Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan prioritas perbaikan antara pompa 40 kW dan turbin 10,20 MW tanpa melihat skala daya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis, Peta Rumus Inti, dan Latihan Mandiri</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyajikan peta rumus satu halaman, daftar periksa batas cakupan, dan soal latihan mandiri untuk memastikan penguasaan tuntas Buku 65 sebelum melanjutkan ke Buku 66–68.</p>

  <details>
  <summary><h3>A. Peta Rumus Inti Ketujuh Perangkat Aliran Tunak</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19A mengulas peta rumus inti ketujuh perangkat aliran tunak dalam kerangka sintesis, peta rumus inti, dan latihan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan lembar referensi cepat berisi persamaan massa, energi, dan efisiensi isentropik.</p>
  <h4>Poin bahasan</h4><p>Rangkuman ringkas: Kontinuitas, SFEE penuh, Nosel, Diffuser, Turbin, Kompresor, Pompa, Throttling, Ruang Pencampur, dan Penukar Kalor.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan persamaan Bab 1–12; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan tabel referensi untuk memeriksa suku nol, 2) selalu cek syarat asumsi sebelum menerapkan rumus singkat, 3) pastikan konsistensi satuan kJ/kg dan kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumus paling ringkas w_ps = v·ΔP hanya berlaku bila fluida berfasa cair (v konstan), sedangkan h_1 = h_2 hanya berlaku untuk throttling adiabatik tanpa kerja poros. Latihan: tulis ulang tabel 7 perangkat dari ingatan lalu cocokkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat tabel uap atau udara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi pembaca yang lanjut ke Buku 66–68.</p>
  <h4>Kesalahan umum</h4><p>Menghafal lembar rumus tanpa mengingat konvensi tanda positif/negatif masing-masing.</p>
  </details>

  <details>
  <summary><h3>B. Peta Batas Cakupan dengan Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19B mengulas peta batas cakupan dengan buku tetangga dalam kerangka sintesis, peta rumus inti, dan latihan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara tegas posisi Buku 65 di antara buku-buku lain pada cabang Konversi Energi dan Termofluida.</p>
  <h4>Poin bahasan</h4><p>Bukan desain mekanis mesin (rumpun Turbin, Pompa, dan Kompresor); bukan aliran kompresibel/shock (Buku 11); bukan siklus daya/pendingin penuh (Buku 66–68); bukan eksergi lanjut (Buku 64).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram relasi seri Stepping Stone; rujukan Moran et al. (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan pertanyaan rekayasa spesifik Anda, 2) arahkan pertanyaan desain sudu ke rumpun Turbin dan pertanyaan siklus ke Buku 66–68.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika pembaca sudah mampu menghitung kerja aktual turbin uap 10,20 MW (Buku 65), langkah berikutnya adalah merangkainya ke siklus Rankine reheat penuh di Buku 66. Latihan: identifikasi buku yang tepat untuk menghitung bilangan Mach di tenggorokan nosel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang uraian batas cakupan secara panjang.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian arsitektur seluruh cabang Konversi Energi dan Termofluida.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari jawaban desain profil airfoil sudu turbin di dalam buku pengantar termodinamika aliran tunak.</p>
  </details>

  <details>
  <summary><h3>C. Paket Soal Latihan Campuran Multi-Perangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19C mengulas paket soal latihan campuran multi-perangkat dalam kerangka sintesis, peta rumus inti, dan latihan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan pembaca membedakan dan memilih persamaan yang tepat tanpa petunjuk nama bab.</p>
  <h4>Poin bahasan</h4><p>Lima soal campuran acak: nosel gas, diffuser udara, pompa air umpan, katup cekik nitrogen, dan penukar kalor air-udara dengan data baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci akhir numerik untuk verifikasi mandiri; rujukan Borgnakke &amp; Sonntag (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kerjakan tanpa membuka bab terkait terlebih dahulu, 2) jalankan prosedur 6 langkah Bab 17A, 3) cocokkan angka dan cek kewajaran fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: paket latihan mencampur kasus Δke signifikan (nosel/diffuser) dengan Δke terabaikan (turbin/pompa) untuk melatih kepekaan pemilihan asumsi. Latihan: selesaikan kelima soal dengan batas waktu 45 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan solusi langkah penuh panjang di sini.</p>
  <h4>Keterkaitan</h4><p>Mengevaluasi kesiapan menyeluruh pembaca pasca-Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka kunci jawaban sebelum mencoba menyusun skema CV dan asumsi sendiri.</p>
  </details>

  <details>
  <summary><h3>D. Daftar Periksa Kesiapan Menuju Siklus Daya &amp; Refrigerasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19D mengulas daftar periksa kesiapan menuju siklus daya &amp; refrigerasi dalam kerangka sintesis, peta rumus inti, dan latihan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan instrumen evaluasi diri 5 poin sebelum memulai studi siklus penuh.</p>
  <h4>Poin bahasan</h4><p>Lima kompetensi prasyarat: 1) membaca tabel uap/refrigeran &amp; interpolasi, 2) menghitung kerja &amp; efisiensi isentropik, 3) menerapkan SFEE tanpa galat satuan, 4) memeriksa Ṡ_gen ≥ 0, 5) membedakan aliran tunak vs tak tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala kesiapan mandiri (Belum / Cukup / Mahir); rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) centang kompetensi yang sudah lancar, 2) ulangi bab terkait bagi butir yang masih &#x27;Belum&#x27;, 3) lanjut ke Buku 66/67/68 setelah kelimanya tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pembaca masih sering keliru membedakan letak η_T vs η_C, disarankan mengulas kembali Bab 12D sebelum memulai siklus Brayton (Buku 67). Latihan: nilai skor kesiapan Anda pada kelima poin.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan ujian sertifikasi akademik.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus pembelajaran Buku 65 secara terstruktur.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke siklus daya gabungan tanpa menguasai konversi satuan dasar SFEE.</p>
  </details>

  <details>
  <summary><h3>E. Rujukan Primer dan Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 19E mengulas rujukan primer dan bacaan lanjutan dalam kerangka sintesis, peta rumus inti, dan latihan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum buku teks klasik dan referensi edisi terbaru untuk pendalaman mandiri.</p>
  <h4>Poin bahasan</h4><p>Daftar pustaka inti: Çengel et al. (2019) edisi ke-9, Moran et al. (2018) edisi ke-9, dan Borgnakke &amp; Sonntag (2019) edisi ke-10.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas ISBN resmi terverifikasi; rujukan Cengel et al. (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) rujuk bab &#x27;Control Volume Analysis&#x27; pada ketiga buku teks untuk latihan soal tambahan, 2) gunakan tabel properti lampiran SI pada edisi resmi masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bab 5 dan Bab 7 pada Çengel et al. (2019) menyajikan ratusan soal aliran tunak beserta lampiran tabel uap dan udara yang lengkap. Latihan: pilih satu perangkat favorit dan baca bab terkait pada Moran et al. (2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyalin lampiran tabel properti berhak cipta.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh Blueprint Buku 65 dengan keterlacakan sumber penuh.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tabel properti dari sumber blog tidak resmi tanpa memverifikasi konsistensi nilai referensi h = 0 dan s = 0.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Borgnakke, C., &amp; Sonntag, R. E. (2019). <em>Fundamentals of Thermodynamics</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-49496-6.</li>
<li>Çengel, Y. A., Boles, M. A., &amp; Kanoğlu, M. (2019). <em>Thermodynamics: An Engineering Approach</em> (9th ed.). New York: McGraw-Hill Education. ISBN 978-1-259-82267-4 (edisi SI: ISBN 978-981-315-787-3).</li>
<li>Moran, M. J., Shapiro, H. N., Boettner, D. D., &amp; Bailey, M. B. (2018). <em>Fundamentals of Engineering Thermodynamics</em> (9th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-39138-8.</li>
</ul>
