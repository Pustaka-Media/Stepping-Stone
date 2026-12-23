<h1>Firmware di Jaringan: WiFi, MQTT, dan Pembaruan Jarak Jauh</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 02. Kontrol Mekatronika dan Robotika<br>
<strong>Rumpun:</strong> Sistem Tertanam dan Mikrokontroler<br>
<strong>Buku:</strong> 67</p>

<h2>Daftar Bab Buku 67</h2>

<p><strong>Batas Cakupan:</strong> Konektivitas mikrokontroler (MCU) ke jaringan IP dan pembaruan jarak jauh sisi perangkat: pemilihan media fisik (Wi-Fi pada ESP32, Ethernet W5500 ber-TCP/IP keras, dan pengantar modem seluler LTE-M/NB-IoT), arsitektur antarmuka perangkat lunak jaringan (socket, DNS, NTP, DHCP, IP statis), protokol MQTT v5.0 (publish/subscribe, QoS 0/1/2, keep-alive, retained message, LWT, session expiry), klien REST/HTTP sesuai RFC 9110, pengamanan transpor TLS 1.3 (RFC 8446) beserta manajemen sertifikat X.509, arsitektur OTA dengan partisi A/B dan mekanisme rollback (ESP-IDF serta RFC 9019), prinsip ketahanan firmware NIST SP 800-193 (Protection, Detection, Recovery), Secure Boot v2 RSA-PSS, penyimpanan kredensial di NVS terenkripsi, dan arsitektur ujung-ke-ujung sisi perangkat (sensor → MCU → broker → dasbor). Lanskap protokol IIoT tingkat pabrik, edge/gateway, dan integrasi MES–ERP dibahas pada Buku 24; buku ini membatasi diri pada implementasi sisi perangkat. TIDAK membahas keamanan jaringan umum dan kriptografi mendalam (milik cabang Jaringan Komputer dan Keamanan Siber di Bidang 08 ILMU KOMPUTER), TIDAK membahas arsitektur cloud backend dan basis data produksi penuh, serta TIDAK membahas verifikasi pengujian otomatis dan CI/CD firmware (milik Buku 68).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Banks, A., Briggs, E., Borgendale, K., &amp; Gupta, R. (Ed.). (2019). <em>MQTT Version 5.0</em> (OASIS Standard, 7 Maret 2019). <a href="https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html">OASIS Standard</a>.<br>
2. Espressif Systems. (2026). <em>ESP-IDF Programming Guide: Over The Air Updates (OTA) &amp; Secure Boot v2</em>. <a href="https://documentation.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/system/ota.html">ESP-IDF OTA</a>; <a href="https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/secure-boot-v2.html">ESP-IDF Secure Boot v2</a>.<br>
3. WIZnet. (2013). <em>W5500 Datasheet Version 1.1.0: Hardwired TCP/IP Embedded Ethernet Controller</em>. <a href="https://docs.wiznet.io/img/products/w5500/W5500_ds_v110e.pdf">WIZnet W5500 v1.1.0</a>.<br>
4. Rescorla, E. (2018). <em>RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3</em>. IETF. <a href="https://www.rfc-editor.org/info/rfc8446/">RFC 8446</a>.<br>
5. Fielding, R., Nottingham, M., &amp; Reschke, J. (Ed.). (2022). <em>RFC 9110: HTTP Semantics (STD 97)</em>. IETF. <a href="https://datatracker.ietf.org/doc/html/rfc9110">RFC 9110</a>.<br>
6. Moran, B., Tschofenig, H., Brown, D., &amp; Meriac, M. (2021). <em>RFC 9019: A Firmware Update Architecture for Internet of Things</em>. IETF. <a href="https://datatracker.ietf.org/doc/html/rfc9019">RFC 9019</a>.<br>
7. Regenscheid, A. (2018). <em>NIST Special Publication 800-193: Platform Firmware Resiliency Guidelines</em>. National Institute of Standards and Technology (DOI: 10.6028/NIST.SP.800-193). <a href="https://csrc.nist.gov/pubs/sp/800/193/final">NIST SP 800-193</a>.</p>


<details>
<summary><h2>Bab 1: Peta Arsitektur Perangkat Tertanam Terhubung</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan peta posisi firmware berjaringan pada sistem mekatronika, memisahkan tanggung jawab lapisan perangkat keras, stack jaringan, protokol aplikasi, keamanan transpor, dan pembaruan jarak jauh.</p>
  <details>
  <summary><h3>A. Lapisan perangkat ke broker dan batas tanggung jawab firmware</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan alur data telemetri dan perintah dari sensor hingga dasbor di sisi MCU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar arsitektur empat lapis sisi perangkat (sensor, MCU/driver, stack jaringan/TLS, klien protokol) dan mengidentifikasi titik kegagalan tiap lapis.</p>
  <h4>Poin bahasan</h4><p>Alur sensor–MCU–broker–dasbor; pemisahan tugas real-time dari I/O jaringan; antarmuka antrean non-blokir; titik buffer ketika tautan terputus; identifikasi antarmuka dengan Buku 24 dan cloud backend.</p>
  <h4>Definisi &amp; notasi</h4><p>Telemetri $y(t)$ (data periodik naik); perintah kendali $u(t)$ (data turun); latensi ujung-ke-ujung $L_{e2e}$ dalam ms; kapasitas buffer lokal $B_{\text{buf}}$ dalam byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas buffer offline minimum: $B_{\text{buf}} = R_{\text{msg}} \cdot S_{\text{msg}} \cdot T_{\text{out}}$, dengan $R_{\text{msg}}$ laju pesan (pesan/s), $S_{\text{msg}}$ ukuran rata-rata (byte), dan $T_{\text{out}}$ durasi putus tautan (s). Pisahkan task pembacaan sensor dari task socket.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: node getaran pompa mengirim 2 pesan/s masing-masing 120 byte. Untuk bertahan saat Wi-Fi putus 30 menit (1800 s), diperlukan buffer $2 \times 120 \times 1800 = 432.000$ byte (421,9 KiB). Latihan: hitung ulang jika interval pengiriman 1 pesan tiap 5 s selama 2 jam (jawaban: 172.800 byte).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan basis data deret waktu atau dashboard cloud produksi; hanya sisi perangkat hingga paket keluar dari antarmuka jaringan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 62 (komunikasi serial) dan Buku 64 (RTOS). Menjadi kerangka bagi Bab 2 hingga Bab 20. Rujukan: (Banks et al., 2019; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan koneksi jaringan dan retry sinkron di dalam task pembacaan sensor sehingga jitter sampling melebihi batas kendali.</p>
  </details>
  <details>
  <summary><h3>B. Profil trafik telemetri, alarm, dan perintah aktuator</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi beban jaringan berdasarkan ukuran payload, frekuensi, dan toleransi kehilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tiga kelas trafik perangkat (telemetri periodik, event/alarm, perintah kendali) serta menetapkan prioritas dan kebijakan pengiriman ulangnya.</p>
  <h4>Poin bahasan</h4><p>Telemetri berkala vs pelaporan berbasis perubahan (report-by-exception); alarm prioritas tinggi; perintah kendali idempoten; trade-off latensi, daya, dan kuota data; dampak retransmisi pada RAM MCU.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode kirim $T_s$ (s); ukuran payload bersih $P$ (byte); overhead header $H$ (byte); efisiensi bingkai $\eta = P / (P + H)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan laju data kotor $D_{\text{gross}} = (P + H) / T_s$ untuk tiga kelas trafik. Terapkan deadband: kirim lebih awal hanya jika $|x(t) - x_{\text{last}}| \ge \Delta_{\text{db}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sensor suhu 32 byte payload JSON dengan overhead MQTT+TCP+IP 90 byte memiliki efisiensi $\eta = 32 / 122 = 26,2\%$. Payload biner 8 byte dengan overhead sama memiliki laju kotor turun dari 122 B menjadi 98 B/pesan. Latihan: hitung byte per hari untuk kirim tiap 60 s (jawaban biner: 141.120 B/hari).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresi statistik deret waktu tingkat lanjut pada server pusat.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Bab 1A. Dipakai untuk memilih QoS MQTT di Bab 8 dan paket REST di Bab 10. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh event alarm dan telemetri dalam satu antrean FIFO sehingga alarm tertahan oleh tumpukan data periodik lama.</p>
  </details>
  <details>
  <summary><h3>C. Anggaran daya, RAM, dan Flash untuk stack jaringan</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan sumber daya minimum agar firmware tetap stabil saat menambahkan TCP/IP, TLS, dan OTA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tabel anggaran RAM, Flash, dan arus rata-rata sebelum memilih MCU dan stack protokol.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan RAM heap untuk buffer TCP dan konteks TLS; alokasi Flash untuk dua slot OTA; puncak arus transmisi Wi-Fi dan seluler; profil arus rata-rata baterai; margin keamanan memori minimal 20%.</p>
  <h4>Definisi &amp; notasi</h4><p>RAM total $M_{\text{RAM}}$ (KiB); heap bebas minimum $M_{\text{free}}$ (KiB); kapasitas Flash $M_{\text{flash}}$ (MiB); arus rata-rata $I_{\text{avg}} = (I_{\text{tx}} t_{\text{tx}} + I_{\text{idle}} t_{\text{idle}} + I_{\text{sleep}} t_{\text{sleep}}) / T_{\text{cycle}}$ (mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi aturan kapasitas Flash OTA A/B: $M_{\text{flash}} \ge M_{\text{boot}} + M_{\text{pt}} + M_{\text{nvs}} + 2 \cdot M_{\text{app}} + M_{\text{fs}}$. Pastikan heap bebas saat handshake TLS puncak tetap di atas 32 KiB pada ESP32.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: node ESP32 dengan Flash 4 MiB mengalokasikan bootloader 32 KiB, partisi 4 KiB, NVS 24 KiB, otadata 8 KiB, spiffs 512 KiB. Sisa untuk dua slot OTA sekitar $(4096 - 580) / 2 = 1758$ KiB per slot (praktis 1,5 MiB selaras batas 64 KiB). Latihan: hitung umur baterai 2400 mAh jika $I_{\text{avg}} = 1,2$ mA (jawaban: 2000 jam atau 83,3 hari).</p>
  <h4>Batas Cakupan</h4><p>Batas regulator LDO/switching dan decoupling PCB dibahas pada Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 66 (catu daya embedded). Menjadi dasar pemilihan partisi OTA di Bab 13. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Merancang fitur JSON besar dan TLS penuh pada MCU dengan RAM 64 KiB tanpa mengukur puncak alokasi heap saat negosiasi sertifikat.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Wi-Fi, Ethernet W5500, dan seluler LTE-M/NB-IoT</h3></summary>
  <p><strong>Catatan:</strong> Kerangka keputusan objektif memilih media konektivitas untuk lingkungan industri dan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kelayakan Wi-Fi, Ethernet berkabel W5500, dan modem seluler berdasarkan jangkauan, latensi, daya, biaya, dan gangguan elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Wi-Fi 2,4 GHz pada ESP32; Ethernet 10/100 Mbps via W5500 SPI; LTE-M dan NB-IoT untuk area terpencil; ketahanan terhadap interferensi RF pabrik; implikasi konfigurasi provisioning di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Latensi RTT $t_{\text{RTT}}$ (ms); throughput efektif $TH$ (Mbps); ketersediaan tautan $A = \text{MTBF} / (\text{MTBF} + \text{MTTR})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks skor berbobot lima kriteria (keandalan tautan, daya, instalasi kabel, throughput, keamanan fisik). Pilih Ethernet W5500 bila mesin stasioner di panel logam dengan noise RF tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 20 sensor suhu di ruang ketel berdinding baja dengan switch industri. Wi-Fi mengalami packet loss 12%, sedangkan Ethernet W5500 100BaseTX mencatat packet loss di bawah 0,1%. Latihan: tentukan media terbaik untuk pompa irigasi 3 km dari jaringan gedung tanpa daya PLN (jawaban: seluler LTE-M/NB-IoT dengan panel surya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol LoRaWAN atau Zigbee secara rinci karena fokus buku pada konektivitas IP langsung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A–1C. Menjadi jembatan ke Bab 2 (Wi-Fi), Bab 3 (W5500), dan Bab 4 (seluler). Rujukan: (WIZnet, 2013; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Memasang antena Wi-Fi internal di dalam lemari panel baja tertutup sehingga RSSI jatuh di bawah -85 dBm dan koneksi terus putus.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan risiko konektivitas dan mode gagal dasar</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi dini kegagalan tautan, broker tidak responsif, dan perangkat macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar mode gagal jaringan sisi perangkat beserta mekanisme deteksi dan pemulihan otomatisnya.</p>
  <h4>Poin bahasan</h4><p>AP mati atau berubah kata sandi; IP DHCP habis masa sewa; DNS gagal meresolusi; broker reboot; soket setengah terbuka; reset watchdog saat pemulihan jaringan gagal terus-menerus.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas waktu tunggu $t_{\text{timeout}}$ (s); jeda backoff eksponensial $t_k = \min(t_{\text{max}}, t_0 \cdot 2^k) + J$ dengan jitter acak $J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Implementasikan mesin status koneksi (INIT, LINK_UP, IP_READY, BROKER_UP, DEGRADED, BACKOFF). Terapkan backoff eksponensial ber-jitter agar ribuan node tidak membanjiri broker serentak saat pemulihan listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: backoff $t_0 = 2$ s, $t_{\text{max}} = 60$ s, jitter 0–1 s. Percobaan ke-0 hingga ke-5 menghasilkan rentang 2–3 s, 4–5 s, 8–9 s, 16–17 s, 32–33 s, dan 60–61 s. Latihan: hitung total waktu tunggu minimum sebelum percobaan ke-4 dimulai (4 jeda pertama: ke-0 s.d. ke-3) (jawaban: $2 + 4 + 8 + 16 = 30$ s).</p>
  <h4>Batas Cakupan</h4><p>Analisis keandalan tingkat armada pabrik (HA broker) berada di luar cakupan sisi perangkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan penanganan error di Bab 7 (MQTT), Bab 10 (HTTP), dan Bab 15 (OTA). Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Melakukan retry koneksi tiap 100 ms tanpa backoff sehingga menghabiskan arus baterai dan memicu banjir koneksi ke broker lokal.</p>
  </details>
  <details>
  <summary><h3>F. Pemisahan cakupan dengan Buku 24, Buku 68, dan Bidang 08</h3></summary>
  <p><strong>Catatan:</strong> Kejelasan batas kurikulum agar proyek dan naskah tidak tumpang tindih dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan apakah suatu kebutuhan sistem termasuk cakupan Buku 67, Buku 24, Buku 68, atau Bidang 08 Ilmu Komputer.</p>
  <h4>Poin bahasan</h4><p>Buku 67: driver konektivitas MCU, MQTT client, REST client, TLS transpor, OTA A/B, Secure Boot sisi perangkat. Buku 24: lanskap IIoT pabrik, gateway, OPC UA/MES–ERP. Buku 68: unit test, CI/CD, HIL, SIL. Bidang 08: keamanan siber dan cloud backend.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kepemilikan artefak firmware: antarmuka perangkat (ICD) vs arsitektur pabrik vs pipeline pengujian otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit daftar fitur proyek terhadap batas bab sebelum implementasi: jika fitur membutuhkan orkestrasi klaster cloud atau IDS jaringan, serahkan ke tim backend/Bidang 08.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: fitur meliputi pembaruan firmware ESP32 via HTTPS A/B (Buku 67), integrasi hasil pembacaan ke SAP ERP (Buku 24), dan skrip pytest otomatis di GitHub Actions (Buku 68). Latihan: klasifikasikan parser JSON di MCU dan desain sharding basis data cloud (jawaban: MCU ke Buku 67, sharding ke Bidang 08).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori dasar OSI 7 lapis atau detail pemrograman RTOS dari Buku 64.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh rumpun Sistem Tertanam dan Mikrokontroler serta referensi silang ke Buku 24. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang broker MQTT terdistribusi dan dashboard analitik penuh di dalam ruang lingkup firmware MCU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konektivitas Wi-Fi pada ESP32</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi, manajemen siklus koneksi, kualitas sinyal RF praktis, dan provisioning Wi-Fi pada mikrokontroler ESP32 menggunakan kerangka kerja ESP-IDF.</p>
  <details>
  <summary><h3>A. Mode STA, SoftAP, dan transisi peristiwa Wi-Fi ESP-IDF</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur event-driven driver Wi-Fi pada ESP32 dari inisialisasi NVS hingga memperoleh alamat IP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfigurasi mode station (STA), SoftAP, dan STA+AP dengan penanganan peristiwa resmi melalui esp_event.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi esp_netif dan default event loop; event WIFI_EVENT_STA_START, CONNECTED, DISCONNECTED, dan IP_EVENT_STA_GOT_IP; perbedaan mode hemat daya WIFI_PS_MIN_MODEM dan WIFI_PS_NONE.</p>
  <h4>Definisi &amp; notasi</h4><p>RSSI dalam dBm; kode alasan putus koneksi wifi_err_reason_t; waktu asosiasi $t_{\text{assoc}}$ (ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan inisialisasi: nvs_flash_init() → esp_netif_init() → esp_event_loop_create_default() → esp_netif_create_default_wifi_sta() → esp_wifi_init() → registrasi handler → esp_wifi_set_mode() → esp_wifi_start().</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: saat AP reboot, ESP32 menerima WIFI_EVENT_STA_DISCONNECTED alasan 201 (NO_AP_FOUND). Handler menyalakan timer backoff 5 s sebelum reconnect. Latihan: sebutkan perbedaan peristiwa L2 selesai vs alamat IP L3 siap (jawaban: WIFI_EVENT_STA_CONNECTED untuk L2, IP_EVENT_STA_GOT_IP untuk L3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail fisik modulasi OFDM 802.11n atau desain PCB antena mikrostrip (Buku 66).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D. Melanjutkan ke Bab 2B untuk keamanan WPA2/WPA3. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Membuka socket TCP tepat setelah WIFI_EVENT_STA_CONNECTED sebelum event IP_EVENT_STA_GOT_IP diterima sehingga bind gagal.</p>
  </details>
  <details>
  <summary><h3>B. Keamanan asosiasi WPA2-PSK, WPA3-SAE, dan WPA2-Enterprise</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan mode autentikasi Wi-Fi sesuai risiko lingkungan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih dan mengonfigurasi ambang autentikasi minimum (threshold.authmode) pada struktur wifi_config_t ESP32.</p>
  <h4>Poin bahasan</h4><p>Perbedaan PSK vs SAE; transisi WPA2/WPA3; pengenalan EAP-TLS/PEAP untuk jaringan pabrik; bahaya mode OPEN atau WEP; pengamanan kunci PSK agar tidak tertanam polos di repositori kode.</p>
  <h4>Definisi &amp; notasi</h4><p>PMF (Protected Management Frames) untuk mencegah serangan deauthentication; WIFI_AUTH_WPA2_PSK dan WIFI_AUTH_WPA3_PSK.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel wifi_config.sta.threshold.authmode = WIFI_AUTH_WPA2_PSK (atau WPA3) dan aktifkan pmf_cfg.capable = true. Untuk Enterprise, siapkan sertifikat CA dan klien dalam partisi aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada jaringan pabrik mendukung WPA3, node diatur required PMF dan hanya menerima WPA3-SAE. Latihan: jelaskan risiko meninggalkan threshold.authmode pada WIFI_AUTH_OPEN (jawaban: rentan downgrade ke rogue AP tanpa enkripsi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi server RADIUS atau pengelolaan VLAN enterprise.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan penyimpanan kredensial aman di Bab 17. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis SSID dan kata sandi pabrik secara hard-coded di berkas header yang di-commit ke repositori Git bersama.</p>
  </details>
  <details>
  <summary><h3>C. Pemindaian kanal, RSSI, dan anggaran tautan RF praktis</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi mutu sinyal Wi-Fi di lingkungan mesin dengan gangguan logam dan motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung margin sinyal (link margin) praktis dari RSSI terukur dan menentukan kanal 2,4 GHz yang minim tumpang tindih.</p>
  <h4>Poin bahasan</h4><p>Tiga kanal non-overlapping 2,4 GHz (1, 6, 11); rugi redaman dinding beton/panel logam; interpretasi RSSI (-50 dBm sangat baik, -67 dBm layak telemetri, di bawah -80 dBm rawan putus); roaming manual ke AP terkuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pancar $P_{\text{tx}}$ (dBm); $\text{FSPL}(d, f) = 20\log_{10}(d) + 20\log_{10}(f) - 27,55$ ($d$ dalam m, $f$ dalam MHz); sensitivitas penerima $S_{\text{rx}}$ (dBm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung margin tautan: $M_{\text{link}} = \text{RSSI} - S_{\text{rx}}$. Jaga $M_{\text{link}} \ge 15$ dB agar tetap stabil saat interferensi sesaat dari inverter motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada jarak $d = 20$ m dan frekuensi $f = 2437$ MHz (kanal 6), $\text{FSPL} = 66,21$ dB. Dengan $P_{\text{tx}} = 18$ dBm, sinyal ideal $-48,2$ dBm; dinding bata 12 dB menurunkannya ke $-60,2$ dBm. Latihan: hitung margin terhadap sensitivitas $-82$ dBm (jawaban: $21,8$ dB).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan survei RF spektrum penuh menggunakan spectrum analyzer komersial.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2A. Membantu penempatan antena di Buku 66. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kanal 3 atau 8 pada area pabrik sehingga terkena interferensi kanal samping dari kanal 1, 6, dan 11 sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Strategi provisioning kredensial di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme memasukkan SSID dan kata sandi tanpa mem-flash ulang firmware tiap kali perangkat berpindah lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan SoftAP captive portal, BLE provisioning, dan SmartConfig serta merancang alur reset pabrik yang aman.</p>
  <h4>Poin bahasan</h4><p>SoftAP sementara dengan halaman HTTP lokal; BLE provisioning terenkripsi (PoP/Security 1–2); timeout kembali ke mode normal; tombol fisik factory reset (tahan 5 s); penghapusan kredensial lama saat reset.</p>
  <h4>Definisi &amp; notasi</h4><p>PoP (Proof of Possession) sebagai kode verifikasi sesi provisioning; jendela waktu aktif $T_{\text{prov}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan mode provisioning hanya jika NVS kosong atau tombol tahan $\ge 5$ s terdeteksi saat boot. Tutup SoftAP/BLE otomatis jika tidak ada koneksi dalam $T_{\text{prov}} = 300$ s.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: teknisi memasang 15 sensor ruang dingin dengan BLE provisioning dan PoP unik dari stiker QR pada bodi unit untuk mencegah salah konfigurasi perangkat sebelah. Latihan: rancang langkah pemulihan saat kata sandi Wi-Fi salah (jawaban: batasi 3 percobaan gagal, laporkan status gagal tanpa menghapus konfigurasi cadangan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol Matter provisioning penuh di luar pengantar konsep Wi-Fi.</p>
  <h4>Keterkaitan</h4><p>Berinteraksi langsung dengan NVS terenkripsi di Bab 17. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan SoftAP provisioning tetap menyala selamanya setelah perangkat berhasil terhubung sehingga membuka akses tanpa izin.</p>
  </details>
  <details>
  <summary><h3>E. Hemat daya Modem-Sleep, Light-Sleep, dan Deep-Sleep</h3></summary>
  <p><strong>Catatan:</strong> Optimasi konsumsi energi Wi-Fi pada node sensor bertenaga baterai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih mode tidur ESP32 dan menghitung arus rata-rata siklus bangun–kirim–tidur.</p>
  <h4>Poin bahasan</h4><p>DTIM interval dan beacon listening; perbedaan waktu bangun Light-Sleep vs Deep-Sleep; penyimpanan state di RTC RAM saat Deep-Sleep; trade-off waktu asosiasi ulang Wi-Fi dengan arus tidur.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja $D = t_{\text{aktif}} / T_{\text{cycle}}$; arus tidur dalam $I_{\text{ds}}$ ($\mu$A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konsumsi per siklus (mAs): $Q_{\text{cycle}} = I_{\text{wake}} t_{\text{wake}} + I_{\text{tx}} t_{\text{tx}} + I_{\text{ds}} t_{\text{ds}}$. Untuk interval kirim lebih dari 60 s, Deep-Sleep jauh lebih hemat daripada Modem-Sleep.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: node 3,3 V bangun 0,2 s (30 mA), kirim Wi-Fi+MQTT 1,8 s (120 mA), lalu Deep-Sleep 58 s (0,02 mA). Muatan per siklus 60 s adalah $6 + 216 + 1,16 = 223,16$ mAs ($I_{\text{avg}} = 3,72$ mA). Latihan: hitung arus rata-rata bila tidur diperpanjang menjadi 598 s (jawaban: $0,39$ mA).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan efisiensi DC-DC buck dan pemilihan sel baterai berada di Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C. Berkaitan dengan MQTT persistent session di Bab 8. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan Deep-Sleep tanpa menyimpan IP statis atau BSSID/kanal sehingga waktu koneksi ulang membengkak lebih dari 4 s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ethernet Terkabel dengan Pengendali W5500</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan integrasi mikrokontroler dengan pengendali Ethernet WIZnet W5500 ber-stack TCP/IP keras melalui bus SPI untuk aplikasi mesin stasioner yang menuntut stabilitas tinggi.</p>
  <details>
  <summary><h3>A. Arsitektur hardwired TCP/IP W5500 dan alokasi buffer 32 KB</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan blok internal W5500 menurut lembar data W5500 v1.1.0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan keunggulan stack TCP/IP keras pada W5500 dibanding stack lunak lwIP dan mengalokasikan 32 KiB memori TX/RX untuk 8 socket.</p>
  <h4>Poin bahasan</h4><p>Protokol keras didukung: TCP, UDP, ICMP, IPv4, ARP, IGMP, PPPoE; PHY 10BaseT/100BaseTX internal; 8 socket independen; pembagian buffer internal total 32 KiB (default 2 KiB TX + 2 KiB RX per socket); ketiadaan dukungan IPv6 dan fragmentasi IP.</p>
  <h4>Definisi &amp; notasi</h4><p>Register ukuran buffer Sn_TXBUF_SIZE dan Sn_RXBUF_SIZE (0, 1, 2, 4, 8, atau 16 KiB); jumlah socket aktif $N_s \le 8$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan jumlah seluruh buffer TX tidak melebihi 16 KiB dan jumlah seluruh buffer RX tidak melebihi 16 KiB. Matikan socket tak terpakai (0 KiB) untuk memperbesar socket MQTT/OTA.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Socket 0 (MQTT: 4 KiB TX / 4 KiB RX), Socket 1 (OTA HTTP: 2 KiB TX / 8 KiB RX), Socket 2 (DNS/NTP: 2 KiB TX / 2 KiB RX), Socket 3–7 diatur 0 KiB. Total TX = 8 KiB, Total RX = 14 KiB. Latihan: verifikasi apakah 8 KiB RX pada 3 socket sah (jawaban: tidak, total 24 KiB melebihi 16 KiB).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain transformator magnetik RJ45 dan layout pasangan diferensial TX/RX pada PCB (Buku 66).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D dan komunikasi SPI pada Buku 62. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira W5500 mendukung TLS 1.3 secara perangkat keras; enkripsi TLS tetap dijalankan di CPU MCU.</p>
  </details>
  <details>
  <summary><h3>B. Protokol bingkai SPI W5500 (VDM dan FDM) hingga 80 MHz</h3></summary>
  <p><strong>Catatan:</strong> Struktur transaksi SPI Mode 0/3 untuk mengakses register umum, register socket, dan buffer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menulis register W5500 menggunakan format bingkai Address (16-bit) + Control (8-bit) + Data.</p>
  <h4>Poin bahasan</h4><p>Mode data panjang variabel (VDM) vs panjang tetap (FDM); bit Control Phase (BSB 5-bit, RWB 1-bit, OM 2-bit); register common block vs socket TX/RX buffer; SPI Mode 0 dan Mode 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead bingkai VDM: $H_{\text{SPI}} = 3$ byte; laju transfer efektif $R_{\text{eff}} = f_{\text{SCK}} \cdot L / (L + 3)$ bps.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik CS rendah, kirim 2 byte offset alamat big-endian, kirim 1 byte control (`(block << 3) | (rw << 2) | 0x00`), kirim/baca $L$ byte payload, lalu tarik CS tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada $f_{\text{SCK}} = 20$ MHz dengan chunk $L = 1024$ byte, efisiensi bingkai adalah $1024/1027 = 99,7\%$ (laju efektif 19,94 Mbps). Membaca 1 byte per transaksi hanya efisien 25%. Latihan: hitung total byte SPI untuk menulis 512 byte ke Socket 0 TX (jawaban: 515 byte).</p>
  <h4>Batas Cakupan</h4><p>Pengaturan DMA SPI level register MCU mengikuti Buku 62.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3A. Dipakai oleh driver socket di Bab 3D. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan CS permanen rendah dengan mode VDM atau lupa melakukan masking alamat modulo ukuran buffer ring socket.</p>
  </details>
  <details>
  <summary><h3>C. Inisialisasi link fisik, DHCP, dan pemulihan kabel terlepas</h3></summary>
  <p><strong>Catatan:</strong> Penanganan status kabel Ethernet dan pembaruan alamat jaringan secara otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memantau bit PHYCFGR untuk mendeteksi kabel RJ45 tercabut/terpasang dan menjalankan DHCP atau IP statis darurat.</p>
  <h4>Poin bahasan</h4><p>Register PHYCFGR (bit LNK, SPD, DPX); auto-negotiation 10/100 full/half duplex; durasi lease DHCP; fallback ke IP statis; reset perangkat keras via pin RSTn.</p>
  <h4>Definisi &amp; notasi</h4><p>Mask bit link: `PHYCFGR & 0x01` (1 = link up, 0 = link down); batas waktu tunggu DHCP $T_{\text{DHCP}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Polling PHYCFGR tiap 500 ms: saat transisi 1→0 tutup seluruh socket aktif; saat 0→1 jalankan ulang DHCP sebelum membuka koneksi MQTT.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kabel patch dicabut 15 s saat pembersihan panel. Firmware mendeteksi LNK = 0 dalam 500 ms, menahan telemetri di ring buffer, lalu saat LNK kembali 1 memperoleh IP baru. Latihan: mengapa bit LNK diperiksa sebelum menyalahkan broker MQTT (jawaban: memisahkan gangguan kabel fisik L1 dari gangguan server L7).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas PoE IEEE 802.3af/at secara perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menganggap konfigurasi IP sekali saat boot cukup selamanya sehingga saat switch restart, node gagal memulihkan koneksi.</p>
  </details>
  <details>
  <summary><h3>D. Menjalankan TLS di MCU bersama socket mentah W5500</h3></summary>
  <p><strong>Catatan:</strong> Integrasi mbedTLS dengan callback send/recv berbasis socket SPI W5500.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan antarmuka jaringan mbedTLS (`mbedtls_ssl_set_bio`) ke fungsi baca/tulis socket TCP W5500.</p>
  <h4>Poin bahasan</h4><p>Arsitektur TCP offload (W5500) + TLS software (MCU); pembatasan buffer RX/TX mbedTLS; latensi transaksi SPI selama handshake; manajemen socket timeout non-blokir.</p>
  <h4>Definisi &amp; notasi</h4><p>Callback `f_send` dan `f_recv`; nilai kembali `MBEDTLS_ERR_SSL_WANT_READ` ketika buffer RX W5500 kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bungkus `send()`/`recv()` W5500 dalam adaptor BIO non-blokir: kembalikan jumlah byte dipindah atau kode `WANT_READ`/`WANT_WRITE` tanpa busy-wait tak terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: MCU Cortex-M4 RAM 128 KiB memakai mbedTLS ukuran konten maksimum 4096 byte (MFLN). Memori per sesi TLS turun dari 32 KiB menjadi sekitar 8–10 KiB. Latihan: jelaskan risiko tanpa timeout pada `f_recv` (jawaban: CPU membeku saat paket TCP hilang saat handshake).</p>
  <h4>Batas Cakupan</h4><p>Rincian struktur pesan TLS 1.3 dijelaskan di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B ke Bab 11 (TLS) dan Bab 8 (MQTT over TLS). Rujukan: (WIZnet, 2013; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Membuka lebih dari dua koneksi TLS paralel pada MCU ber-RAM kecil sehingga terjadi fragmentasi heap.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik SPI, konflik pin, dan gangguan kabel industri</h3></summary>
  <p><strong>Catatan:</strong> Teknik penelusuran masalah pada implementasi W5500 di lingkungan mesin berderau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kesehatan komunikasi W5500 melalui pembacaan register VERSIONR serta menangani reset bus SPI.</p>
  <h4>Poin bahasan</h4><p>Nilai identitas register VERSIONR (`0x04`); operasi 3,3 V dengan toleransi I/O 5 V; panjang jalur SPI pendek; watchdog reset bila VERSIONR gagal terbaca 3 kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Register `VERSIONR` di offset `0x0039` bernilai konstan `0x04`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat startup baca `0x0039`; jika bukan `0x04`, catat galat SPI dan toggle pin `RSTn` minimal 500 $\mu$s sebelum mencoba ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: papan baru gagal DHCP karena VERSIONR mengembalikan `0xFF` akibat kabel jumper panjang 25 cm. Setelah diperpendek ke 5 cm, VERSIONR terbaca `0x04`. Latihan: sebutkan nilai VERSIONR valid yang harus diuji (jawaban: `0x04`).</p>
  <h4>Batas Cakupan</h4><p>Analisis emisi teradiasi EMC kabel CAT5e/CAT6 berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3B dan teknik logic analyzer di Buku 62. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kode DHCP atau router saat komunikasi SPI belum pernah diverifikasi dengan pembacaan VERSIONR.</p>
  </details>
  <details>
  <summary><h3>F. Uji throughput dan batas laju Ethernet vs beban MCU</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran bottleneck nyata antara jam SPI, ukuran buffer W5500, dan pemrosesan aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan throughput maksimum TCP yang realistis ketika W5500 dijalankan dari MCU 32-bit.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kecepatan fisik 100 Mbps dengan throughput aplikasi melalui SPI; efek chunk size (256 B vs 1024 B); dampak CPU saat enkripsi TLS aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput efektif $TH_{\text{eff}} = \text{total byte payload} / \Delta t$ (KB/s atau Mbps).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur waktu transfer 1 MiB data dummy ke server lokal dengan tiga ukuran chunk berbeda guna mengidentifikasi bottleneck pada clock SPI atau CPU.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: clock SPI 16 MHz chunk 1024 byte tanpa TLS mencapai 1,2 MB/s (9,6 Mbps); saat AES-GCM perangkat lunak aktif di Cortex-M4 80 MHz, laju turun ke 0,35 MB/s (2,8 Mbps). Latihan: hitung lama unduh firmware OTA 1,05 MB pada laju 0,35 MB/s (jawaban: 3,0 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan parameter TCP window tingkat kernel Linux.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan estimasi waktu unduh OTA di Bab 13. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan throughput penuh 100 Mbps pada W5500 padahal antarmuka SPI host dibatasi 8 MHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengantar Konektivitas Seluler LTE-M dan NB-IoT</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan integrasi modem seluler hemat daya melalui perintah AT untuk mesin atau sensor lapangan di luar jangkauan Wi-Fi maupun Ethernet.</p>
  <details>
  <summary><h3>A. Arsitektur modem seluler, kartu SIM/eSIM, dan antarmuka UART</h3></summary>
  <p><strong>Catatan:</strong> Pola koneksi MCU host dengan modul modem eksternal melalui UART AT dan pin kontrol daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang antarmuka fisik dan logis antara MCU dan modem LTE-M/NB-IoT termasuk urutan penyalaan dan pemadaman aman.</p>
  <h4>Poin bahasan</h4><p>Pin TX/RX/RTS/CTS untuk flow control; pin PWRKEY dan STATUS; lonjakan arus transmisi hingga 2 A sesaat; perbedaan SIM fisik vs eSIM industri tahan getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Baud rate UART 115200 bps; kendali aliran RTS/CTS; waktu respons maksimum perintah AT $t_{\text{AT}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan boot: nyalakan rel daya → pulsa PWRKEY → tunggu URC `RDY` → kirim `AT` → cek `AT+CPIN?` → cek `AT+CEREG?` hingga status `1` (home) atau `5` (roaming).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: modem gagal mendaftar jaringan tiap memancar penuh karena tegangan baterai turun di bawah 3,2 V. Penambahan kapasitor bulk dekat pin VCC modem menghilangkan reset mendadak. Latihan: sebutkan arti status `AT+CEREG?` bernilai `5` (jawaban: terdaftar di jaringan roaming).</p>
  <h4>Batas Cakupan</h4><p>Desain PCB antena seluler dan sertifikasi operator di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 62 (UART/DMA) serta Buku 66 (catu daya puncak). Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Memutus catu daya modem secara paksa tanpa perintah power-down sehingga berkas sistem internal modem berisiko rusak.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan teknis LTE-M vs NB-IoT untuk telemetri mesin</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknologi LPWAN seluler berdasarkan mobilitas, latensi, dan ukuran firmware OTA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan menggunakan LTE-M atau NB-IoT berdasarkan laju data, mobilitas, dan kebutuhan pembaruan OTA.</p>
  <h4>Poin bahasan</h4><p>Bandwidth kanal (1,4 MHz pada LTE-M vs 180–200 kHz pada NB-IoT); mobilitas handover antar-cell; latensi paket; dampak ukuran file OTA 1 MiB pada waktu transmisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju data uplink/downlink $R_{\text{ul}}, R_{\text{dl}}$ (kbps); waktu unduh $t_{\text{ota}} = 8 \cdot S_{\text{bin}} / (R_{\text{dl}} \cdot 1000)$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu unduh OTA untuk citra biner 1 MiB (1.048.576 B) dan bandingkan apakah durasi bangun radio aman terhadap batas kuota daya baterai.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: NB-IoT 25 kbps membutuhkan $335,5$ s (5,6 menit) untuk 1 MiB, sedangkan LTE-M 200 kbps hanya 41,9 s. Latihan: hitung byte telemetri per bulan jika kirim 120 B tiap 15 menit (jawaban: 345.600 B/bulan).</p>
  <h4>Batas Cakupan</h4><p>Rincian negosiasi roaming antar-operator telekomunikasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1D. Menjadi masukan rancangan delta OTA di Bab 14. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Memilih NB-IoT untuk unit bergerak di kendaraan tanpa mempertimbangkan keterbatasan handover antar-sel.</p>
  </details>
  <details>
  <summary><h3>C. Mesin status perintah AT dan parsing respons asinkron (URC)</h3></summary>
  <p><strong>Catatan:</strong> Pola pemrograman driver modem AT yang tahan terhadap pesan URC mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun parser AT non-blokir yang memisahkan respons sinkron (`OK`/`ERROR`) dari pesan asinkron (URC).</p>
  <h4>Poin bahasan</h4><p>Klasifikasi perintah AT (test, read, write, execute); timeout berbeda per perintah; pemisahan antrean URC seperti `+CEREG:`.</p>
  <h4>Definisi &amp; notasi</h4><p>Buffer baris RX $B_{\text{line}}$ (byte); batas timeout perintah $t_{\text{cmd}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca aliran byte UART ke ring buffer baris demi baris; cocokkan prefix URC terlebih dulu ke antrean event, baru evaluasi respons akhir perintah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: saat menunggu `OK` dari `AT+CGACT=1,1`, muncul `+CEREG: 1` di tengah aliran. Parser state-machine meneruskan URC dan tetap menunggu `OK`. Latihan: sebutkan mengapa `delay()` tidak cocok untuk driver AT (jawaban: membuang waktu tunggu saat berhasil cepat dan gagal memproses URC masuk).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol PPP penuh untuk OS Linux embedded.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4A dan ring buffer di Buku 62. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim perintah AT baru sebelum respons `OK`/`ERROR` atau timeout perintah sebelumnya selesai sehingga status modem tidak sinkron.</p>
  </details>
  <details>
  <summary><h3>D. Mode hemat daya PSM dan eDRX pada perangkat lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tidur panjang modem seluler agar baterai bertahan bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbedaan PSM dan eDRX beserta implikasinya pada penerimaan perintah turun.</p>
  <h4>Poin bahasan</h4><p>Timer T3324 (active time) dan T3412 (periodic TAU) pada PSM; siklus paging eDRX; pola polling pesan perintah saat bangun.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi active window $T_{3324}$ (s); periode TAU $T_{3412}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan PSM untuk sensor telemetri satu arah (bangun → kirim → cek flag perintah → tidur). Gunakan eDRX bila perangkat wajib dijangkau sewaktu-waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sensor level tangki air dengan $T_{3412} = 1$ jam dan $T_{3324} = 10$ s mengambil perintah kalibrasi yang tertunda di broker pada jendela aktif 10 s. Latihan: sebutkan risiko $T_{3324}$ terlalu kecil seperti 1 s (jawaban: modem kembali tidur sebelum balasan ACK/perintah tiba).</p>
  <h4>Batas Cakupan</h4><p>Kesepakatan parameter jaringan operator bergantung wilayah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B. Selaras dengan MQTT Session Expiry di Bab 8. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan respons perintah seketika dari perangkat yang sedang berada dalam mode PSM 24 jam.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik kualitas sinyal CSQ, RSRP, dan RSRQ</h3></summary>
  <p><strong>Catatan:</strong> Membaca metrik radio seluler untuk pemeliharaan dan pelaporan kesehatan armada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan nilai RSSI, RSRP, RSRQ, dan SNR dari perintah AT menjadi kondisi sinyal lapangan.</p>
  <h4>Poin bahasan</h4><p>Indikator RSRP (dBm); RSRQ (dB); nilai tak diketahui (99) pada `AT+CSQ`; pencatatan metrik sinyal bersama payload telemetri berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>RSRP (baik $\ge -85$ dBm, lemah $-105$ hingga $-115$ dBm, sangat buruk di bawah $-115$ dBm); RSRQ (baik $\ge -10$ dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kueri `AT+CESQ` sekali sebelum sesi pengiriman data; lampirkan RSRP ke paket diagnostik untuk mendeteksi degradasi antena sejak dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: unit di ruang bawah tanah mencatat RSRP $-112$ dBm dengan retransmisi 4 kali lipat; setelah antena eksternal dinaikkan 2 m, RSRP membaik ke $-94$ dBm. Latihan: sebutkan arti nilai `99` pada `+CSQ: 99,99` (jawaban: kekuatan sinyal belum terdeteksi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan parameter RF tingkat BTS.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar media fisik sebelum masuk ke stack IP di Bab 5. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau status terdaftar jaringan tanpa mencatat RSRP/RSRQ sehingga penurunan sinyal tidak terdeteksi hingga baterai habis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Lapisan Jaringan IP: Socket, DHCP, DNS, dan Sinkronisasi Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas layanan inti TCP/IP yang dibutuhkan setiap firmware berjaringan sebelum menjalankan protokol aplikasi MQTT, HTTP, atau TLS.</p>
  <details>
  <summary><h3>A. Pengalamatan IPv4, DHCP, IP statis, dan tabel subnet</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi alamat jaringan lokal yang rapi untuk lingkungan pabrik maupun rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung alamat jaringan, broadcast, dan host yang sah pada subnet CIDR serta memilih kapan memakai DHCP atau IP statis.</p>
  <h4>Poin bahasan</h4><p>Alamat IP, subnet mask, default gateway, DNS; IP publik vs privat RFC 1918; DHCP lease renewal (T1/T2); DHCP reservation vs IP statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi CIDR `/n`; jumlah host valid $N_{\text{host}} = 2^{32 - n} - 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung mask biner dari prefiks `/n`, tentukan rentang alamat valid, dan pastikan default gateway berada dalam subnet yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: subnet mesin `192.168.40.0/26` memiliki $62$ host valid (`192.168.40.1` sampai `.62`, broadcast `.63`). Latihan: apakah `192.168.40.65` satu subnet dengan `192.168.40.10/26` (jawaban: tidak).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas routing OSPF/BGP atau VLAN lintas gedung (Bidang 08).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2–3. Digunakan saat konfigurasi broker dan endpoint di Bab 7–10. Rujukan: (Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan IP statis acak di dalam rentang pool DHCP aktif sehingga terjadi konflik alamat ganda.</p>
  </details>
  <details>
  <summary><h3>B. Resolusi DNS, caching lokal, dan kegagalan nama host</h3></summary>
  <p><strong>Catatan:</strong> Cara firmware mengubah nama domain menjadi alamat IP tanpa bergantung pada alamat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang mekanisme resolusi DNS dengan menghormati TTL dan memiliki perilaku cadangan saat server DNS bermasalah.</p>
  <h4>Poin bahasan</h4><p>Mengapa nama domain wajib digunakan untuk sertifikat TLS; konsep TTL; caching IP sementara di RAM; batas timeout DNS; fallback DNS sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>TTL dalam detik; kode galat resolusi (host tidak ditemukan vs timeout).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan resolusi ulang DNS hanya ketika koneksi gagal atau umur cache melebihi TTL; jangan memanggil `getaddrinfo()` pada setiap pesan telemetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: endpoint OTA di balik load balancer memiliki TTL = 300 s; firmware yang menghormati TTL otomatis berpindah ke IP baru. Latihan: sebutkan dampak memasang IP mentah sebagai tujuan HTTPS (jawaban: validasi nama domain SAN sertifikat TLS gagal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi server DNS otoritatif atau DNSSEC penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat validasi sertifikat di Bab 11. Rujukan: (Fielding et al., 2022; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Melakukan kueri DNS berulang tiap detik saat mengirim telemetri sehingga menambah latensi tanpa guna.</p>
  </details>
  <details>
  <summary><h3>C. Pemrograman socket TCP dan UDP non-blokir</h3></summary>
  <p><strong>Catatan:</strong> Pola pemakaian API socket agar task RTOS tidak macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengatur socket TCP berorientasi koneksi dan UDP tanpa koneksi dengan timeout baca/tulis eksplisit.</p>
  <h4>Poin bahasan</h4><p>Perbedaan TCP (andal, berbasis aliran) vs UDP (datagram, ringan); fragmentasi aliran TCP; `SO_RCVTIMEO` dan `SO_SNDTIMEO`; `select()`/`poll()`.</p>
  <h4>Definisi &amp; notasi</h4><p>MSS umumnya 1460 byte di atas MTU 1500 byte; return `0` (ditutup peer) vs `-1` (`EAGAIN`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu panggil `recv()` di dalam loop sampai panjang frame protokol terpenuhi; tangani return `0` sebagai penutupan bersih dan bebaskan socket dengan `close()`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: payload JSON 600 byte tiba dalam dua potongan `recv()` 250 B dan 350 B; parser aliran menggabungkan keduanya sebelum parsing. Latihan: hitung overhead TCP+IPv4 minimum per segmen (jawaban: 40 B).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman eBPF atau kernel bypass.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5A–5B. Dasar klien MQTT dan HTTP di Bab 7 dan 10. Rujukan: (Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Lupa menutup socket (`close()`) pada jalur error sehingga deskriptor socket habis (resource leak).</p>
  </details>
  <details>
  <summary><h3>D. Sinkronisasi waktu SNTP dan dampaknya pada TLS</h3></summary>
  <p><strong>Catatan:</strong> Pentingnya jam sistem akurat untuk validasi sertifikat X.509 dan stempel waktu data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengintegrasikan klien SNTP saat startup, menghitung kompensasi drift RTC, dan menangani jaringan terisolasi.</p>
  <h4>Poin bahasan</h4><p>Masa berlaku sertifikat TLS (`NotBefore`/`NotAfter`); waktu Epoch UNIX; SNTP (UDP port 123); server NTP lokal pabrik; drift osilator RC vs kristal.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift jam $\Delta t = t_{\text{osc}} - t_{\text{ref}}$; 1 ppm $\approx 0,0864$ s/hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan SNTP segera setelah `IP_EVENT_STA_GOT_IP`; tunda handshake TLS hingga tahun sistem $\ge 2025$ agar sertifikat tidak ditolak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kristal 32,768 kHz dengan toleransi 20 ppm drift maksimum $1,73$ s/hari (52 s/bulan); SNTP harian menjaga deviasi di bawah 2 s. Latihan: mengapa handshake TLS gagal bila jam sistem masih 1970 (jawaban: di luar rentang `NotBefore` sertifikat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sinkronisasi presisi nanodetik IEEE 1588 PTP.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C. Wajib selesai sebelum validasi sertifikat X.509 di Bab 11. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengirim data ke broker TLS sebelum SNTP selesai lalu mematikan verifikasi tanggal sertifikat.</p>
  </details>
  <details>
  <summary><h3>E. Alat diagnostik jaringan dasar untuk teknisi firmware</h3></summary>
  <p><strong>Catatan:</strong> Pola pengujian terstruktur menggunakan ping, traceroute, netcat, dan Wireshark.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengisolasi gangguan jaringan lapis demi lapis menggunakan capture paket dan utilitas CLI standar.</p>
  <h4>Poin bahasan</h4><p>Urutan uji: link fisik → IP/gateway → DNS → port TCP → Wireshark; filter `mqtt`, `tls`, `dns`, dan `tcp.flags.reset == 1`.</p>
  <h4>Definisi &amp; notasi</h4><p>RTT dalam ms; flag TCP `SYN`, `ACK`, `FIN`, `RST`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tangkapan paket apakah `SYN` dibalas `SYN-ACK` (jaringan L3/L4 baik) atau `RST` (port ditutup/firewall).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: uji `ping` berhasil (RTT 24 ms), tetapi `SYN` ke port 8883 tidak pernah dibalas sehingga disimpulkan firewall memblokir port keluar. Latihan: beda makna `RST` dibanding tanpa balasan (jawaban: `RST` ditolak aktif oleh host/port tertutup; tanpa balasan dibuang diam-diam).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji penetrasi atau audit keamanan ofensif.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi IP sebelum masuk ke publish/subscribe di Bab 6. Rujukan: (Fielding et al., 2022; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kode JSON aplikasi saat port TCP tujuan diblokir firewall jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Paradigma Publish/Subscribe dan Arsitektur MQTT v5.0</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan spesifikasi OASIS MQTT Version 5.0 (7 Maret 2019) sebagai protokol pesan ringan utama untuk telemetri dan kendali perangkat tertanam.</p>
  <details>
  <summary><h3>A. Broker, client, dan perbandingan publish/subscribe vs request/response</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik arsitektur terdekopel yang membuat MQTT unggul untuk jaringan tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbedaan aliran komunikasi publish/subscribe MQTT dibanding client/server HTTP untuk armada sensor.</p>
  <h4>Poin bahasan</h4><p>Pemisahan pengirim dan penerima melalui broker; koneksi persisten; fan-out; header kecil minimal 2 byte dibanding HTTP.</p>
  <h4>Definisi &amp; notasi</h4><p>Fixed header MQTT minimal $H_{\text{min}} = 2$ byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pub/sub untuk telemetri asinkron dan distribusi perintah; simpan REST/HTTP untuk unduhan file biner OTA atau transaksi permintaan-balasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 50 sensor mengirim data 20 byte tiap 10 s. Koneksi TCP+MQTT persisten hanya memerlukan sekitar 25 byte overhead topik pendek per pesan. Latihan: sebutkan tiga peran utama MQTT (jawaban: publisher, broker, subscriber).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur internal klaster broker seperti EMQX/HiveMQ.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan broker MQTT seperti basis data penyimpanan jangka panjang untuk riwayat telemetri tahunan.</p>
  </details>
  <details>
  <summary><h3>B. Struktur paket kontrol MQTT v5.0 dan properti</h3></summary>
  <p><strong>Catatan:</strong> Bedah bingkai paket biner CONNECT, CONNACK, PUBLISH, SUBSCRIBE, dan DISCONNECT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menyusun komponen paket MQTT v5.0 beserta Remaining Length dan Properties.</p>
  <h4>Poin bahasan</h4><p>Fixed Header, Variable Header, Payload; Variable Byte Integer (1–4 byte); tipe paket (1–15); Properties dan Reason Codes MQTT v5.0.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Remaining Length: maksimal 268.435.455 byte (4 byte).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung byte Remaining Length $X$: ulangi ambil $X \bmod 128$, bagi $X = \lfloor X / 128 \rfloor$; jika $X > 0$, setel bit ke-7 (`0x80`).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Remaining Length $X = 321$ menghasilkan `[0xC1, 0x02]`. Latihan: kodekan $X = 128$ (jawaban: `[0x80, 0x01]`).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail ekstensi SCRAM-SHA pada Enhanced Authentication.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim properti MQTT v5.0 ke broker yang hanya mendukung MQTT 3.1.1 tanpa menangani negosiasi versi.</p>
  </details>
  <details>
  <summary><h3>C. Desain hierarki topik, wildcard, dan aturan penamaan</h3></summary>
  <p><strong>Catatan:</strong> Struktur topik yang mudah diskalakan, diamankan dengan ACL, dan hemat byte.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang skema topik berjenjang yang jelas memisahkan telemetri, status, diagnostik, dan perintah.</p>
  <h4>Poin bahasan</h4><p>Pemisah `/` peka huruf besar-kecil; wildcard `+` dan `#`; larangan topik dimulai `$`; keselarasan dengan aturan ACL per `client_id`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola baku: `pabrik/{lokasi}/{jenis}/{id_perangkat}/{arah}`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan akhiran arah eksplisit (`telemetri`, `status`, `cmd`, `ack`) dan batasi kedalaman 5–6 tingkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `pabrik/aceh/pompa/+/telemetri` menangkap semua pompa tanpa menangkap `.../cmd`. Latihan: tulis filter untuk seluruh status perangkat di semua lokasi (jawaban: `pabrik/+/+/+/status`).</p>
  <h4>Batas Cakupan</h4><p>Konvensi Sparkplug B tingkat pabrik dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6A. Dipakai oleh ACL broker dan parser topik di Bab 7. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu topik tunggal untuk semua jenis pesan sehingga klien wajib mem-parse seluruh payload untuk membedakan perintah dari telemetri.</p>
  </details>
  <details>
  <summary><h3>D. Migrasi praktis dari MQTT 3.1.1 ke MQTT v5.0</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan operasional MQTT v5.0 bagi armada perangkat tertanam modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi lima fitur utama MQTT v5.0 yang menyelesaikan masalah nyata pada firmware lapangan.</p>
  <h4>Poin bahasan</h4><p>Reason Codes pada semua ACK; Session Expiry Interval; Message Expiry Interval; Topic Alias; Maximum Packet Size.</p>
  <h4>Definisi &amp; notasi</h4><p>Topic Alias ID integer 16-bit ($\ge 1$); `Maximum Packet Size` dalam byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan `Maximum Packet Size` sesuai buffer RX MCU (mis. 4096 byte) dan gunakan Topic Alias untuk topik telemetri berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: topik panjang 46 byte dengan Topic Alias 2 byte menghemat 44 byte per pesan (sekitar 3,8 MB/hari pada 1 Hz). Latihan: hitung penghematan untuk 100 motor selama 30 hari (jawaban: sekitar 11,4 GB/bulan).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi dukungan fitur opsional di `CONNACK` properties masing-masing broker.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim Topic Alias tanpa terlebih dulu mendaftarkan string topik setelah setiap rekoneksi.</p>
  </details>
  <details>
  <summary><h3>E. Format payload JSON, CBOR, dan biner ringkas</h3></summary>
  <p><strong>Catatan:</strong> Memilih serialisasi payload berdasarkan kemudahan debug, interoperabilitas, dan efisiensi byte.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan JSON, CBOR, dan struct biner tetap untuk payload telemetri MCU.</p>
  <h4>Poin bahasan</h4><p>Kelebihan/kekurangan JSON; CBOR (RFC 8949); pengemasan biner endianness eksplisit dengan versi skema.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio efisiensi serialisasi $R_c = S_{\text{bin}} / S_{\text{json}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari `malloc` berulang saat membentuk JSON di MCU; gunakan buffer statis terformat (`snprintf`). Sertakan `v` (versi skema) dan `ts` (UTC Epoch).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `{"v":1,"ts":1766500000,"t":28.4,"p":3.12}` (42 B JSON) dipadatkan menjadi struct biner 9 B (hemat 78,6%). Latihan: sebutkan dua risiko mengirim struct C mentah antar arsitektur (jawaban: endianness dan padding compiler).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Protobuf penuh dengan generator kode besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim float string 12 desimal padahal resolusi sensor hanya 0,1 satuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Implementasi Klien MQTT pada Perangkat Tertanam</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembangunan klien MQTT tahan banting di MCU menggunakan ESP-MQTT (ESP-IDF) maupun klien ringan.</p>
  <details>
  <summary><h3>A. Siklus hidup koneksi: CONNECT, CONNACK, dan Client ID unik</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan identitas perangkat unik dan menangani kode alasan penolakan broker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfigurasi parameter CONNECT secara tepat dan mencegah tabrakan sesi ganda akibat Client ID kembar.</p>
  <h4>Poin bahasan</h4><p>Derivasi Client ID unik dari alamat MAC/eFuse; kode alasan CONNACK MQTT v5.0 (`0x00`, `0x87`, `0x84`); penutupan sesi bersih via DISCONNECT.</p>
  <h4>Definisi &amp; notasi</h4><p>Format Client ID aman: `dev-<6 byte MAC hex>`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun Client ID saat boot dari `esp_efuse_mac_get_default()`; jangan gunakan string tetap bersama di seluruh armada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dua sensor memakai `sensor-suhu-01` saling menendang koneksi tiap 2 s; mengganti ke berbasis MAC langsung menstabilkan keduanya. Latihan: apa yang dilakukan broker saat Client ID sama melakukan CONNECT baru (jawaban: memutus koneksi lama).</p>
  <h4>Batas Cakupan</h4><p>Manajemen kredensial dibahas di Bab 11 dan 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B–6C. Rujukan: (Banks et al., 2019; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyetel `client_id` statis di kode sumber lalu mem-flash kode identik ke banyak unit produksi.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan event ESP-MQTT dan antrean kirim asinkron</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur task klien MQTT terpisah agar tidak memblokir pembacaan sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendaftarkan callback event MQTT dan menghubungkannya dengan antrean FreeRTOS.</p>
  <h4>Poin bahasan</h4><p>Event `CONNECTED`, `DISCONNECTED`, `SUBSCRIBED`, `PUBLISHED`, `DATA`, `ERROR`; fragmentasi pesan masuk; `esp_mqtt_client_enqueue()`.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas outbox maksimum `outbox.limit` (byte).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan `subscribe()` hanya di dalam handler `MQTT_EVENT_CONNECTED`. Di handler `MQTT_EVENT_DATA`, salin payload cepat dan serahkan ke task aplikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: batas `outbox.limit = 65536` mencegah RAM habis saat putus 60 s. Latihan: risiko memanggil fungsi kontrol motor lambat di callback `MQTT_EVENT_DATA` (jawaban: menghambat pembacaan jaringan dan memicu timeout keep-alive).</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar queue dan task FreeRTOS mengacu pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7A dan Buku 64. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan `total_data_len > data_len` pada event `MQTT_EVENT_DATA` sehingga payload besar terpotong diam-diam.</p>
  </details>
  <details>
  <summary><h3>C. Antrean offline (store-and-forward) di RAM dan Flash</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kehilangan data kritikal saat koneksi broker terputus sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kebijakan ring buffer lokal dan penyinkronan ulang bertahap setelah koneksi pulih.</p>
  <h4>Poin bahasan</h4><p>Penyimpanan RAM vs Flash/LittleFS; wear leveling; throttling flush saat rekoneksi; stempel waktu asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas simpan $N_{\text{rec}} = \lfloor B_{\text{partisi}} / S_{\text{rec}} \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis data offline ke Flash per blok (4 KiB); saat `MQTT_EVENT_CONNECTED`, kirim ulang maksimal $K$ pesan/s agar tidak membanjiri broker.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: partisi Flash 1 MiB (100.000 siklus erase/sektor) menampung 500 KB/hari data offline dengan wear leveling merata bertahan sangat lama. Latihan: mengapa stempel waktu Epoch asli wajib disimpan (jawaban: agar urutan waktu historis akurat saat flush).</p>
  <h4>Batas Cakupan</h4><p>Detail internal filesystem LittleFS/SPIFFS tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A dan Bab 5D. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis 1 byte per sampel langsung ke sektor NOR Flash tiap detik sehingga merusak daya tahan blok Flash.</p>
  </details>
  <details>
  <summary><h3>D. Validasi payload perintah dan eksekusi idempoten</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perintah jarak jauh aman terhadap pesan rusak atau duplikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun parser perintah ketat dengan verifikasi skema, rentang nilai, dan `cmd_id` idempoten.</p>
  <h4>Poin bahasan</h4><p>Batas fisika aktuator; penolakan perintah kedaluwarsa (`exp_ts`); pelacakan `cmd_id` untuk QoS 1; pengiriman balasan `ack`.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur perintah: `{cmd_id, action, value, exp_ts}`; rentang aman $[u_{\text{min}}, u_{\text{max}}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi 4 lapis sebelum menggerakkan aktuator: parse valid, `cmd_id` baru, `now <= exp_ts`, dan `value` dalam rentang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: perintah buka katup `value: 150` ditolak di luar batas `[0, 100]` dengan balasan `ack` status `rejected`. Latihan: mengapa perintah relatif (`add: +10`) berbahaya di QoS 1 (jawaban: pengiriman ulang akibat PUBACK hilang menambah +20).</p>
  <h4>Batas Cakupan</h4><p>Standar interlock fisik SIL/PL mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6E. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Langsung meneruskan integer dari topik MQTT ke register PWM aktuator tanpa cek batas fisik lokal.</p>
  </details>
  <details>
  <summary><h3>E. Rekoneksi terkelola, watchdog tugas, dan metrik kesehatan klien</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perangkat mampu pulih otomatis dari kebuntuan stack jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasang task watchdog (TWDT) dan mengumpulkan penghitung diagnostik koneksi MQTT.</p>
  <h4>Poin bahasan</h4><p>Penghitung `connect_ok`, `connect_fail`, `reconnect_count`, `pub_drop`; reset jaringan bertingkat; pemicuan watchdog bila macet.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sehat maksimum tanpa ACK broker $T_{\text{stall}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gagal 3× → reset klien MQTT; gagal 6× → reset Wi-Fi/W5500; gagal 12× → simpan log alasan ke NVS dan reboot terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: watchdog mendeteksi tidak ada pengiriman sehat selama 15 menit lalu memicu restart bersih dan mencatat kode alasan. Latihan: mengapa reboot pada gagal pertama buruk (jawaban: memicu boot-loop saat router mati).</p>
  <h4>Batas Cakupan</h4><p>Watchdog eksternal berbasis IC supervisor dibahas di Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1E dan Bab 7B. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Memberi makan hardware watchdog di timer interrupt tanpa memeriksa kesehatan task MQTT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keandalan Pesan MQTT: QoS 0/1/2, Keep-Alive, LWT, dan Sesi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami mekanisme jaminan pengiriman dan deteksi keberadaan perangkat menurut spesifikasi resmi OASIS MQTT Version 5.0.</p>
  <details>
  <summary><h3>A. Mekanisme QoS 0, QoS 1, dan QoS 2 serta jabat tangannya</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan teknis alur paket dan konsekuensi latensi serta memori tiap tingkat QoS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih tingkat QoS tepat untuk tiap topik berdasarkan risiko duplikasi, kehilangan pesan, dan biaya jaringan.</p>
  <h4>Poin bahasan</h4><p>QoS 0 (1 paket); QoS 1 (`PUBLISH`, `PUBACK`); QoS 2 (`PUBLISH`, `PUBREC`, `PUBREL`, `PUBCOMP`); overhead `packet_id` 16-bit.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya paket jaringan: QoS 0 = 1 paket; QoS 1 = 2 paket; QoS 2 = 4 paket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih QoS 0 untuk telemetri cepat yang tergantikan; QoS 1 untuk alarm dan perintah idempoten; hindari QoS 2 pada MCU terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1 pesan/s = 86.400 paket/hari (QoS 0), 172.800 (QoS 1), atau 345.600 (QoS 2). Latihan: aksi pengirim jika `PUBACK` hilang pada QoS 1 (jawaban: kirim ulang dengan flag `DUP=1`).</p>
  <h4>Batas Cakupan</h4><p>Jaminan di belakang broker menuju database backend berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6B dan Bab 7D. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Memakai QoS 2 pada semua topik telemetri rutin sehingga latensi dan baterai melonjak tanpa guna.</p>
  </details>
  <details>
  <summary><h3>B. Keep-alive, PINGREQ/PINGRESP, dan deteksi koneksi setengah terbuka</h3></summary>
  <p><strong>Catatan:</strong> Cara broker dan klien mendeteksi perangkat mati listrik tanpa `DISCONNECT`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan nilai interval keep-alive yang seimbang antara kecepatan deteksi mati dan penghematan daya.</p>
  <h4>Poin bahasan</h4><p>Keep-alive 16-bit (detik); toleransi broker $1,5 \times K$; `PINGREQ`/`PINGRESP`; `Server Keep Alive` override.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pemutusan broker: $T_{\text{drop}} = 1,5 \cdot K$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel $K$ = 30–60 s pada catu PLN; naikkan ke 120–300 s pada seluler berkuota.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: $K = 60$ s mendeteksi mati listrik paling lambat 90 s. Latihan: jumlah paket ping per hari saat diam total dengan $K = 60$ s (jawaban: 2880 paket/hari).</p>
  <h4>Batas Cakupan</h4><p>Interaksi NAT timeout router seluler wajib diuji di lapangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8A. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Menyetel keep-alive 5 s pada ribuan sensor baterai sehingga ping mendominasi konsumsi daya.</p>
  </details>
  <details>
  <summary><h3>C. Retained message dan pola status online/offline (LWT)</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan Last Will and Testament (LWT) dan bendera Retain untuk status armada instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfigurasi pesan LWT dan birth message agar dasbor selalu menampilkan kondisi terbaru.</p>
  <h4>Poin bahasan</h4><p>Syarat LWT diterbitkan (putus abnormal); `Will Delay Interval` MQTT v5.0; penghapusan retained message dengan payload 0 byte.</p>
  <h4>Definisi &amp; notasi</h4><p>Topik status: `.../status` (`online` / `offline`, retained).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel LWT ke `.../status` = `offline` (`retain=true`, `Will Delay = 30` s). Kirim `online` (`retain=true`) setelah `CONNACK`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Wi-Fi berkedip 8 s tidak memicu alarm palsu berkat `Will Delay = 30` s. Latihan: cara menghapus retained message salah (jawaban: publish payload 0 byte dengan `retain=true`).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan watchdog keselamatan lokal pada mesin fisik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8B. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Menandai perintah aktuator dengan `retain=true` sehingga perangkat langsung mengulangnya setiap kali restart.</p>
  </details>
  <details>
  <summary><h3>D. Session Expiry Interval dan persistent session</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan langganan dan antrean pesan QoS 1/2 saat perangkat offline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan efek `Clean Start` dan `Session Expiry Interval` di MQTT v5.0.</p>
  <h4>Poin bahasan</h4><p>`Session Expiry = 0` vs `0xFFFFFFFF`; risiko penumpukan pesan di broker; `Message Expiry Interval` untuk perintah basi.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter CONNECT: `Clean Start` (bool), `Session Expiry Interval` (uint32 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `Clean Start = false` + `Session Expiry = 3600` untuk node baterai tidur singkat yang harus menerima perintah penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sensor tidur 30 menit dengan `Session Expiry = 7200` menerima 1 perintah tertunda langsung saat bangun tanpa `SUBSCRIBE` ulang. Latihan: efek `Clean Start = true` dan `Session Expiry = 0` (jawaban: sesi lama dan baru tidak disimpan).</p>
  <h4>Batas Cakupan</h4><p>Batas kuota antrean offline tiap broker berbeda.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6D dan Bab 8A. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan sesi persisten tak terbatas tanpa membersihkan klien yang sudah dipensiunkan.</p>
  </details>
  <details>
  <summary><h3>E. Flow control (Receive Maximum) dan perlindungan buffer MCU</h3></summary>
  <p><strong>Catatan:</strong> Mencegah broker membanjiri RAM MCU dengan terlalu banyak paket QoS 1/2 serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyetel properti `Receive Maximum` dan `Maximum Packet Size` sesuai kapasitas perangkat.</p>
  <h4>Poin bahasan</h4><p>Batas jumlah pesan in-flight; perlindungan dari *thundering herd* saat rekoneksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Default MQTT v5.0 = 65.535; rekomendasi MCU terbatas: 4–16 pesan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung `Receive Maximum` = $\lfloor M_{\text{rx\_budget}} / S_{\text{max\_msg}} \rfloor$ dan kirim di paket `CONNECT`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: alokasi 8 KiB untuk pesan maks 1 KiB menetapkan `Receive Maximum = 8`. Latihan: risiko default 65.535 pada ESP32 saat ada 500 pesan antre (jawaban: kehabisan heap atau macet).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan rate limiting di sisi broker.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C dan Bab 8D. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 1 pesan/menit tanpa menguji lonjakan puluhan pesan tertunda sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pengiriman Telemetri Terstruktur dan Manajemen Topik Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan praktik baik untuk mengemas, memvalidasi, dan mengirim data telemetri mesin secara efisien di atas MQTT.</p>
  <details>
  <summary><h3>A. Skema metadata perangkat dan pengenalan otomatis</h3></summary>
  <p><strong>Catatan:</strong> Mempublikasikan identitas statis perangkat sekali saat boot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pesan metadata boot (`.../info`) terpisah dari paket telemetri berkala.</p>
  <h4>Poin bahasan</h4><p>Field wajib: `device_id`, `fw_version`, `hw_rev`, `boot_reason`, `ip`, `mac`; pengiriman retained saat `CONNECTED`.</p>
  <h4>Definisi &amp; notasi</h4><p>Alasan reset: `POWERON`, `SW`, `PANIC`, `WDT`, `BROWNOUT`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kirim `.../info` sekali saat startup/rekoneksi; pantau perubahan `boot_reason` untuk mendeteksi crash atau brownout diam-diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 2 dari 40 mesin melaporkan `BROWNOUT` tiap pukul 10.00 saat kompresor menyala. Latihan: mengapa `fw_version` tidak perlu diulang tiap 1 Hz (jawaban: membuang puluhan byte/s untuk nilai yang jarang berubah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katalog aset ERP atau AAS.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C dan Bab 8C. Rujukan: (Banks et al., 2019; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh metadata konfigurasi statis berulang di setiap sampel telemetri cepat.</p>
  </details>
  <details>
  <summary><h3>B. Batching dan agregasi statistik di sisi tepi (edge MCU)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan jumlah paket jaringan dengan mengirim ringkasan jendela waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengimplementasikan ringkasan min, rata-rata, maks, dan RMS di MCU.</p>
  <h4>Poin bahasan</h4><p>Buffer jendela tetap/geser; pengurangan rasio paket; pelaporan anomali instan di luar jadwal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata $\bar{x} = \frac{1}{N}\sum x_i$; RMS $x_{\text{rms}} = \sqrt{\frac{1}{N}\sum x_i^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sampel 10 Hz, hitung `[min, avg, max]` tiap 60 s ($N = 600$), kirim 1 pesan; potong lebih awal jika melampaui ambang alarm.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: getaran 100 Hz (6000 data/menit) diringkas menjadi 6 pesan RMS/puncak per menit. Latihan: rasio pengurangan pesan untuk 1 Hz yang di-batch 5 menit (jawaban: 300:1).</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum FFT lengkap dibahas pada Buku 51/58.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan nilai puncak (`max`) saat merata-ratakan sehingga lonjakan beban tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan sinkronisasi waktu dan deteksi data terlambat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan urutan grafik tetap akurat meski koneksi perangkat tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyematkan stempel waktu UTC Epoch dan menandai data hasil buffer offline.</p>
  <h4>Poin bahasan</h4><p>Integer UTC detik/ms; flag `buffered: true`; rekonstruksi waktu mundur dari uptime relatif sebelum SNTP selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi retroaktif: $t_{\text{real}} = t_{\text{ntp}} - (u_{\text{ntp}} - u_{\text{sample}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan `(uptime_ms, nilai)` bila SNTP belum siap lalu hitung ulang `ts` saat SNTP pertama kali sinkron.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sampel diambil pada `uptime = 12 s`, SNTP selesai pada `uptime = 32 s` dengan UTC `1766500032` → waktu sampel `1766500012`. Latihan: mengapa UTC wajib (jawaban: menghindari ambigu lintas zona waktu/DST).</p>
  <h4>Batas Cakupan</h4><p>Sinkronisasi presisi mikrodetik untuk kontrol gerak tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D dan Bab 7C. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai string tanggal bebas lokal seperti `"24/12/26 5:01"`.</p>
  </details>
  <details>
  <summary><h3>D. Pelaporan alarm berbasis deadband dan hysteresis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah badai notifikasi (alarm flapping) di sekitar ambang batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang logika alarm dengan ambang aktif (`high`), pulih (`clear`), dan `debounce`.</p>
  <h4>Poin bahasan</h4><p>Hysteresis; hold-off timer; pengiriman alarm QoS 1; transisi status edge-triggered.</p>
  <h4>Definisi &amp; notasi</h4><p>Hysteresis $H = T_{\text{high}} - T_{\text{clear}}$; tunda konfirmasi $t_{\text{debounce}}$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan alarm jika $x(t) > T_{\text{high}}$ bertahan $t_{\text{debounce}}$; pulihkan jika $x(t) < T_{\text{clear}}$ bertahan $t_{\text{debounce}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: suhu bantalan berosilasi 79,6–80,4 °C; dengan $T_{\text{high}} = 80^\circ$C, $T_{\text{clear}} = 75^\circ$C, dan $t_{\text{debounce}} = 5$ s hanya 1 alarm terkirim. Latihan: hitung lebar hysteresis untuk 6,0 bar aktif dan 5,4 bar pulih (jawaban: 0,6 bar).</p>
  <h4>Batas Cakupan</h4><p>Manajemen alarm ISA-18.2 dibahas di konteks pabrik (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1B. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim alarm terus-menerus selama nilai di atas ambang tanpa melacak transisi status.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan lingkungan dev, staging, dan produksi pada topik/broker</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan pengiriman perintah uji ke mesin produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun strategi pemisahan broker, kredensial, dan prefiks topik antar lingkungan.</p>
  <h4>Poin bahasan</h4><p>Broker terpisah vs prefiks topik (`staging/...` vs `prod/...`); CA berbeda; build flag Kconfig.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi lewat `CONFIG_APP_MQTT_URI`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan kredensial dan CA root staging vs produksi pada berkas konfigurasi build terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: teknisi salah mengetik wildcard di broker produksi membuat 3 mesin ikut restart; pemisahan CA dan kredensial menutup risiko tersebut. Latihan: kontrol teknis terbaik pencegah salah target (jawaban: kredensial dan CA terpisah).</p>
  <h4>Batas Cakupan</h4><p>Otomasi CI/CD multi-lingkungan dibahas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C dan Bab 7A. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu broker dan kata sandi bersama untuk laboratorium sekaligus produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Klien REST API dan HTTP Semantics (RFC 9110) di MCU</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pembangunan klien HTTP/HTTPS patuh standar RFC 9110 (STD 97, Juni 2022) untuk interaksi permintaan-balasan dan unduhan OTA.</p>
  <details>
  <summary><h3>A. Metode HTTP, idempotensi, dan kode status kunci (RFC 9110)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan semantik metode dan status HTTP yang benar pada klien tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih metode HTTP (`GET`, `POST`, `PUT`, `HEAD`) dan menginterpretasi kode status respons.</p>
  <h4>Poin bahasan</h4><p>Metode aman/idempoten (`GET`, `HEAD`, `PUT`) vs non-idempoten (`POST`); status `200`, `204`, `206`, `304`, `400`, `401`, `403`, `404`, `429`, `5xx`; `Retry-After`.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas status: 2xx (sukses), 3xx (pengalihan/cache), 4xx (klien), 5xx (server).</p>
  <h4>Rumus &amp; prosedur</h4><p>Retry otomatis hanya pada galat jaringan, `429` (hormati `Retry-After`), atau `5xx` untuk metode idempoten.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: server membalas `429` dengan `Retry-After: 120` → klien menjadwalkan ulang 120 s kemudian. Latihan: metode tepat untuk mengambil ukuran file OTA tanpa mengunduh isi (jawaban: `HEAD`).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan server REST API atau GraphQL.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5C. Rujukan: (Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua status selain `200` sama atau lupa memeriksa kode status sebelum mem-parse body.</p>
  </details>
  <details>
  <summary><h3>B. Header esensial, Content-Length, dan Transfer-Encoding chunked</h3></summary>
  <p><strong>Catatan:</strong> Membaca aliran respons HTTP secara aman di RAM terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mem-parse respons besar menggunakan streaming chunk dan memvalidasi kelengkapan data.</p>
  <h4>Poin bahasan</h4><p>Header `Host`, `Content-Type`, `Content-Length`, `User-Agent`; `chunked`; `ETag`/`If-None-Match`.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi kelengkapan: $L_{\text{rx}} == L_{\text{hdr}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total byte diterima dengan `Content-Length`; untuk streaming OTA tulis potongan 4 KiB langsung ke Flash.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `GET` konfigurasi memakai `If-None-Match` menerima `304 Not Modified` (0 byte body). Latihan: alasan streaming lebih aman dari buffer RAM penuh untuk file 1 MiB (jawaban: RAM MCU tidak cukup menampung 1 MiB).</p>
  <h4>Batas Cakupan</h4><p>HTTP/2 multiplexing dan HTTP/3 QUIC di luar fokus MCU kelas ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A. Dipakai di Bab 13. Rujukan: (Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Membaca respons ke buffer RAM tetap tanpa memeriksa batas ukuran sehingga terjadi buffer overflow.</p>
  </details>
  <details>
  <summary><h3>C. Permintaan rentang byte (Range Requests) untuk unduhan berlanjut</h3></summary>
  <p><strong>Catatan:</strong> Melanjutkan unduhan file besar yang terputus di tengah jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan header `Range: bytes=start-end` dan memproses status `206 Partial Content`.</p>
  <h4>Poin bahasan</h4><p>Validasi `ETag`/`If-Range`; penyimpanan offset byte aman; batas percobaan ulang per blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Header `Range: bytes=offset-`; respons `206 Partial Content`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila putus di byte $N$, kirim `Range: bytes=N-` dengan `If-Range: <ETag>`. Jika server membalas `200`, mulai ulang dari byte 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: unduhan 1 MB putus di byte 720.000 hanya perlu mengunduh sisa 280.000 byte (hemat 72%). Latihan: bahaya tidak mengirim `If-Range` saat file server berubah (jawaban: menggabungkan potongan versi lama dan baru).</p>
  <h4>Batas Cakupan</h4><p>Server harus mendukung `Accept-Ranges: bytes`.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10B. Rujukan: (Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan unduhan `Range` tanpa memverifikasi `ETag` atau hash SHA-256 berkas utuh.</p>
  </details>
  <details>
  <summary><h3>D. Autentikasi HTTP ringan dan perlindungan redirect</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme identitas klien aman di atas HTTPS tanpa membocorkan token.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonfigurasi `Bearer Token` atau mTLS dan membatasi redirect lintas domain.</p>
  <h4>Poin bahasan</h4><p>Header `Authorization: Bearer <token>`; bahaya redirect `302` lintas origin; larangan HTTP polos.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedaluwarsa token $T_{\text{exp}}$; batas redirect $\le 3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan klien HTTP tidak meneruskan header `Authorization` saat redirect lintas domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: URL OTA mengalihkan `302 Found` ke bucket penyimpanan; token internal tidak diteruskan ke domain bucket. Latihan: mengapa Basic Auth tanpa TLS dilarang (jawaban: hanya Base64 terbaca polos).</p>
  <h4>Batas Cakupan</h4><p>OAuth 2.0 penuh berbasis browser berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10A. Terhubung dengan TLS di Bab 11. Rujukan: (Fielding et al., 2022; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan token akses hak penuh berlaku selamanya di kode sumber firmware.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memilih MQTT vs REST/HTTP pada firmware tertanam</h3></summary>
  <p><strong>Catatan:</strong> Panduan desain arsitektur campuran (hybrid) pada produk nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kombinasi MQTT dan HTTPS REST dalam satu perangkat.</p>
  <h4>Poin bahasan</h4><p>MQTT untuk telemetri, status, dan perintah; HTTPS REST untuk unduhan biner OTA dan unggah log besar; manajemen beban RAM TLS.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan memori: 1 sesi TLS aktif vs 2 sesi paralel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadwalkan unduhan OTA HTTPS dengan menahan trafik telemetri MQTT sementara bila RAM terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: monitoring pompa memakai MQTTS terus-menerus dan membuka HTTPS sementara hanya saat menerima notifikasi OTA. Latihan: dua keuntungan pola hybrid (jawaban: notifikasi cepat MQTT dan streaming/Range HTTP).</p>
  <h4>Batas Cakupan</h4><p>CoAP/LwM2M berbasis UDP hanya diakui eksistensinya.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Bab 11. Rujukan: (Banks et al., 2019; Fielding et al., 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengirim file biner firmware 1 MiB melalui potongan pesan MQTT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Keamanan Transpor TLS 1.3 (RFC 8446) dan Sertifikat X.509</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep operasional dan implementasi pengamanan komunikasi TLS pada perangkat tertanam mengacu pada IETF RFC 8446 (Agustus 2018).</p>
  <details>
  <summary><h3>A. Tujuan keamanan TLS: kerahasiaan, integritas, dan autentikasi</h3></summary>
  <p><strong>Catatan:</strong> Peran kriptografi dalam mencegah penyadapan dan pemalsuan server.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbedaan TLS 1.2 dan TLS 1.3 (RFC 8446) serta tiga jaminan keamanannya.</p>
  <h4>Poin bahasan</h4><p>Enkripsi simetris AEAD (AES-GCM, ChaCha20-Poly1305); penghapusan cipher lemah di TLS 1.3; handshake 1-RTT; autentikasi server X.509.</p>
  <h4>Definisi &amp; notasi</h4><p>Port standar: MQTTS `8883`, HTTPS `443`; *Perfect Forward Secrecy* lewat (EC)DHE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cipher suite AEAD modern (`TLS_AES_128_GCM_SHA256`) dan nonaktifkan protokol usang SSLv3, TLS 1.0, serta TLS 1.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: beralih dari TLS 1.2 (2-RTT) ke TLS 1.3 (1-RTT) pada link seluler RTT 180 ms memangkas waktu negosiasi sekitar 180 ms per sesi baru. Latihan: mengapa RC4 dan SHA-1 dilarang di TLS 1.3 (jawaban: kelemahan kriptografi).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian matematika kurva eliptik berada di Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan TLS tetapi mematikan verifikasi sertifikat server sehingga rentan *man-in-the-middle*.</p>
  </details>
  <details>
  <summary><h3>B. Rantai kepercayaan X.509, CA Bundle, dan verifikasi hostname</h3></summary>
  <p><strong>Catatan:</strong> Cara firmware memverifikasi bahwa broker/server yang dihubungi sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelola bundel sertifikat root CA di ESP-IDF dan memverifikasi SAN.</p>
  <h4>Poin bahasan</h4><p>Root CA → Intermediate CA → Leaf; `esp_crt_bundle` vs satu Root CA spesifik; bahaya pinning leaf cert; verifikasi tanggal via SNTP.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi 3 lapis: tanda tangan rantai CA, kecocokan hostname/SAN, serta rentang `NotBefore`–`NotAfter`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sematkan Root CA berumur panjang (bukan leaf cert berumur 90 hari) dan aktifkan verifikasi SAN domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pinning leaf cert 90 hari memutus 200 unit pada hari ke-91; beralih ke Root CA 10–20 tahun menghilangkan gangguan rotasi. Latihan: syarat wajib sebelum cek tanggal sertifikat lulus (jawaban: SNTP tersinkron).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan PKI enterprise/HSM CA tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5D dan Bab 11A. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyalin `setInsecure()` dari tutorial internet ke firmware produksi.</p>
  </details>
  <details>
  <summary><h3>C. Mutual TLS (mTLS) untuk autentikasi perangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengganti kata sandi bersama dengan sertifikat klien unik per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alur autentikasi dua arah (mTLS) dan pemisahan kunci privat dari citra firmware.</p>
  <h4>Poin bahasan</h4><p>TLS satu arah vs mTLS; pemetaan CN ke `client_id`; kunci ECDSA P-256 vs RSA-2048 di MCU.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan kredensial unik: `device_cert.pem` + `device_key.pem`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat atau suntikkan kunci privat unik tiap unit pada partisi pabrik terpisah; jangan tanam di biner aplikasi bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1 sensor dicuri → admin cukup mencabut 1 sertifikat unit tanpa memengaruhi 499 unit lain. Latihan: keuntungan ECDSA P-256 atas RSA-2048 di MCU (jawaban: kunci lebih kecil dan komputasi tanda tangan lebih cepat).</p>
  <h4>Batas Cakupan</h4><p>Secure Element eksternal dibahas pengantar di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Membagikan satu berkas `client.key` identik ke seluruh unit produksi.</p>
  </details>
  <details>
  <summary><h3>D. Overhead RAM, waktu CPU, dan akselerasi perangkat keras TLS</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak praktis TLS terhadap sumber daya mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan konsumsi RAM dan waktu handshake TLS serta memakai akselerator perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Buffer record TLS; akselerasi AES/SHA/ECC ESP32; dampak ukuran kunci; bahaya fragmentasi heap.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu handshake $t_{\text{hs}}$ (ms); sisa heap minimum $M_{\text{free,min}}$ (KiB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau `esp_get_minimum_free_heap_size()` saat handshake dan aktifkan akselerator kriptografi perangkat keras di `menuconfig`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: handshake ECDSA P-256 di ESP32 240 MHz memakai sekitar 35–45 KiB RAM puncak selama 120–250 ms. Latihan: risiko tidak memantau minimum heap (jawaban: kegagalan alokasi memori mendadak saat dua tugas aktif).</p>
  <h4>Batas Cakupan</h4><p>Angka pasti bergantung versi SDK dan clock CPU.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C dan Bab 3D. Rujukan: (Espressif Systems, 2026; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mematikan akselerator kriptografi perangkat keras sehingga handshake memicu reset watchdog.</p>
  </details>
  <details>
  <summary><h3>E. Strategi rotasi dan pencabutan sertifikat tanpa memutus armada</h3></summary>
  <p><strong>Catatan:</strong> Memastikan koneksi tetap hidup ketika Root CA mendekati kedaluwarsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rencana dual-CA bundle dan jadwal penggantian sebelum `NotAfter`.</p>
  <h4>Poin bahasan</h4><p>Dual-trust CA lama + CA baru; OTA darurat untuk pembaruan CA bundle; CRL/OCSP di sisi broker.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan dini rotasi: minimal 60–90 hari sebelum `NotAfter`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rilis OTA berisi CA lama dan CA baru terlebih dulu; alihkan server ke CA baru hanya setelah mayoritas armada melapor versi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 120 hari sebelum CA kedaluwarsa, OTA v2.4 menyertakan CA-2026 dan CA-2036 sehingga transisi broker nol downtime. Latihan: mengapa OTA setelah CA kedaluwarsa gagal (jawaban: verifikasi TLS menolak koneksi ke server OTA).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme ACME/Let's Encrypt di server web tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B. Dasar ketahanan di Bab 13. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyematkan hanya satu CA tanpa jalur pembaruan maupun pengingat kedaluwarsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kerangka Kerja Keamanan dan Ketahanan Firmware (NIST SP 800-193 & RFC 9019)</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi standar untuk pembaruan jarak jauh yang aman dan tahan gangguan mengacu pada NIST SP 800-193 (2018) dan IETF RFC 9019.</p>
  <details>
  <summary><h3>A. Tiga prinsip ketahanan firmware NIST SP 800-193</h3></summary>
  <p><strong>Catatan:</strong> Penerapan prinsip Protection, Detection, dan Recovery pada MCU berjaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan mekanisme firmware ke tiga pilar NIST SP 800-193 beserta akar kepercayaannya.</p>
  <h4>Poin bahasan</h4><p>Protection (RTU — pembaruan terautentikasi); Detection (RTD — cek integritas boot & watchdog); Recovery (RTRec — rollback otomatis).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga akar kepercayaan: RTU, RTD, RTRec.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tiap komponen kode/perangkat keras produk ke kolom RTU, RTD, dan RTRec sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pada ESP32, RTU = RSA-PSS Secure Boot v2, RTD = verifikasi hash/signature & `PENDING_VERIFY`, RTRec = rollback bootloader otomatis. Latihan: pilar mana yang gagal bila unit brick saat mati listrik (jawaban: Recovery / RTRec).</p>
  <h4>Batas Cakupan</h4><p>Adaptasi prinsip inti NIST SP 800-193 untuk MCU terbatas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan enkripsi jalur TLS dengan tanda tangan digital firmware.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur pembaruan IoT menurut IETF RFC 9019 (SUIT)</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan peran pembuat firmware, layanan distribusi, dan perangkat target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggambar tiga komponen RFC 9019 dan isi metadata manifest (RFC 9124).</p>
  <h4>Poin bahasan</h4><p>Build & signing pipeline offline; update service; device bootloader; metadata manifest.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifest bertanda tangan: `{target_hw, fw_ver, sec_ver, size, sha256, url, sig}`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa `target_hw` dan `sec_ver` di manifest bertanda tangan **sebelum** mengunduh file biner besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: cek `target_hw` mencegah model `PMP-A` mengunduh firmware `PMP-B` akibat salah kirim topik OTA. Latihan: mengapa kunci privat signing dipisah dari server distribusi (jawaban: peretasan server tidak memungkinkan pembuatan firmware jahat).</p>
  <h4>Batas Cakupan</h4><p>Parser biner penuh CBOR COSE SUIT tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Mengirim URL biner `.bin` telanjang melalui MQTT tanpa manifest bertanda tangan.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan ancaman (threat modeling) untuk OTA</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi risiko serangan paling umum terhadap jalur pembaruan jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi lima ancaman utama OTA (spoofing, tampering, downgrade, replay, bricking).</p>
  <h4>Poin bahasan</h4><p>Spoofing server; tampering biner; downgrade versi rentan; power-loss bricking; DoS kuota unduhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks: Ancaman → Dampak → Kontrol mitigasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada jalur eksekusi biner yang melewati cek tanda tangan dan `sec_ver`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: tanpa anti-rollback, penyerang mengembalikan v1.2 bertanda tangan resmi yang masih rentan. Latihan: kontrol pencegah downgrade (jawaban: penghitung `secure_version` monotonik di eFuse).</p>
  <h4>Batas Cakupan</h4><p>Metodologi STRIDE enterprise berada di Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12B. Rujukan: (Regenscheid, 2018; Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan versi anti-rollback hanya di NVS biasa yang mudah dihapus.</p>
  </details>
  <details>
  <summary><h3>D. Strategi keamanan: penandatanganan vs enkripsi citra biner</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan keaslian dan kerahasiaan kode firmware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kapan firmware wajib ditandatangani dan kapan ditambah enkripsi biner.</p>
  <h4>Poin bahasan</h4><p>Tanda tangan digital (integritas & autentisitas); enkripsi Flash/biner (kerahasiaan IP).</p>
  <h4>Definisi &amp; notasi</h4><p>Keaslian = SHA-256 + RSA-PSS/ECDSA; Kerahasiaan = AES-XTS/GCM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan tanda tangan digital di semua produk OTA; tambahkan enkripsi Flash bila unit berisiko dicuri fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: enkripsi AES-CBC tanpa tanda tangan tetap rentan *bit-flipping*; penambahan RSA-PSS menutup celah tersebut. Latihan: mana lebih mendesak cegah malware (jawaban: tanda tangan digital).</p>
  <h4>Batas Cakupan</h4><p>Proteksi fisik anti-decapping chip berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap enkripsi biner otomatis membuktikan keaslian pembuat berkas.</p>
  </details>
  <details>
  <summary><h3>E. Kebijakan rilis bertahap (canary/staged rollout) sisi perangkat</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan risiko kegagalan massal memakai kelompok perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dukungan metadata `cohort`/`ring` di firmware.</p>
  <h4>Poin bahasan</h4><p>Cincin uji 1% / 10% / 100%; henti otomatis bila tingkat rollback melewati ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju sukses $S_{\text{ota}} = N_{\text{valid}} / N_{\text{attempted}}$; ambang henti misalnya di bawah 98%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berlangganan topik OTA sesuai ring dan laporkan `ota_fail_reason` segera saat rollback terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: bug driver I2C di revisi PCB lama tertangkap di Ring 1 (5% armada), melindungi 95% unit lainnya. Latihan: jumlah unit terdampak di armada 1.200 jika canary 2% (jawaban: 24 unit).</p>
  <h4>Batas Cakupan</h4><p>Orkestrasi backend cloud armada juta unit tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12B. Menghubungkan ke Bab 13. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Merilis firmware baru serentak ke 100% armada tanpa uji canary.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Mekanisme Pembaruan OTA dan Partisi A/B</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan rancangan tabel partisi Flash, proses pengunduhan streaming, verifikasi integritas, dan mekanisme rollback otomatis pada ESP-IDF.</p>
  <details>
  <summary><h3>A. Tata letak partisi Flash A/B (ota_0, ota_1, dan otadata)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta memori Flash agar citra aktif tidak pernah tertimpa saat unduhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang `partitions.csv` ESP-IDF dengan dua slot setara, `otadata`, dan NVS.</p>
  <h4>Poin bahasan</h4><p>`bootloader`, `nvs`, `otadata` (8 KiB ping-pong), `ota_0`, `ota_1`; menghapus `factory` saat anti-rollback.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran slot: $M_{\text{slot}} \ge 1,2 \cdot M_{\text{app,aktual}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan offset berurutan tanpa tumpang tindih, ukuran `ota_0` == `ota_1`, dan `otadata` tepat `0x2000` (8 KiB).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Flash 4 MiB dengan biner 950 KiB memakai `ota_0` dan `ota_1` masing-masing 1536 KiB (`0x180000`, margin 61,7%). Latihan: mengapa `otadata` berukuran 8 KiB (jawaban: dua sektor 4 KiB agar pembaruan indeks atomik tahan mati listrik).</p>
  <h4>Batas Cakupan</h4><p>Anti-rollback ESP-IDF tidak mendukung partisi `factory` atau `test`.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C dan Bab 12A. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis firmware baru langsung ke partisi yang sedang dieksekusi CPU.</p>
  </details>
  <details>
  <summary><h3>B. Siklus hidup API OTA streaming pada ESP-IDF</h3></summary>
  <p><strong>Catatan:</strong> Urutan pemanggilan API untuk menulis citra baru ke slot pasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan alur `esp_ota_begin()` → `esp_ota_write()` → `esp_ota_end()` → `esp_ota_set_boot_partition()`.</p>
  <h4>Poin bahasan</h4><p>Pemilihan partisi tujuan; penulisan chunk 1–4 KiB; cek checksum; pembaruan `otadata` di akhir saja.</p>
  <h4>Definisi &amp; notasi</h4><p>State: `ESP_OTA_IMG_NEW`, `ESP_OTA_IMG_PENDING_VERIFY`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panggil `esp_ota_set_boot_partition()` hanya setelah `esp_ota_end()` sukses dan SHA-256 cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kabel putus di 63% unduhan → `otadata` tidak diubah sehingga slot lama tetap aman. Latihan: kode galat saat citra tidak valid/melebihi partisi (jawaban: `ESP_ERR_OTA_VALIDATE_FAILED` atau error ukuran).</p>
  <h4>Batas Cakupan</h4><p>Pembaruan bootloader kedua jarak jauh berisiko tinggi dan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10B dan Bab 13A. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Memanggil `esp_restart()` sebelum `esp_ota_end()` dan cek hash lulus.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme uji mandiri (self-test) dan rollback otomatis</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perangkat kembali ke versi lama bila firmware baru gagal boot atau hilang jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan `esp_ota_mark_app_valid_cancel_rollback()` setelah uji mandiri lulus.</p>
  <h4>Poin bahasan</h4><p>`CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE`; state `NEW` → `PENDING_VERIFY` → `VALID`/`ABORTED`/`INVALID`.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas waktu uji mandiri $T_{\text{selftest}}$ = 60–120 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji sensor, heap, dan koneksi broker pada boot pertama; panggil `mark_app_valid` hanya bila semuanya lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: salah alamat broker → gagal konek dalam 90 s → panggil `esp_ota_mark_app_invalid_rollback_and_reboot()` kembali ke versi lama. Latihan: bahaya memanggil `mark_app_valid` di baris pertama `app_main()` (jawaban: melumpuhkan proteksi rollback).</p>
  <h4>Batas Cakupan</h4><p>Rollback hanya berlaku untuk partisi OTA (`ota_0`/`ota_1`).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13B. Rujukan: (Espressif Systems, 2026; Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Batas waktu uji mandiri terlalu pendek (5 s) memicu rollback palsu saat DHCP lambat.</p>
  </details>
  <details>
  <summary><h3>D. Anti-rollback perangkat keras berbasis eFuse</h3></summary>
  <p><strong>Catatan:</strong> Mencegah serangan downgrade ke firmware lama yang rentan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan `secure_version` 32-bit di eFuse ESP32 dan batas permanennya.</p>
  <h4>Poin bahasan</h4><p>Kenaikan monotonik; batas maksimum 32 kali (encoding `NONE`); pemisahan semver produk vs `secure_version`.</p>
  <h4>Definisi &amp; notasi</h4><p>Field eFuse `secure_version` maksimum 32 bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan `secure_version` hanya untuk perbaikan kerentanan keamanan kritis yang telah lulus uji penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 120 rilis fitur tetapi hanya 4 patch keamanan kritis → masih tersisa 28 slot anti-rollback. Latihan: mengapa dilarang menaikkan `secure_version` di build harian (jawaban: bit eFuse permanen).</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan encoding eFuse `NONE` tanpa partisi `factory`/`test`.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12C dan Bab 13C. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan `secure_version` pada build uji eksperimen sehingga papan terkunci tidak bisa turun versi.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi OTA dengan proses fisik mesin (safe state)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan restart pembaruan tidak membahayakan operator atau merusak benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang syarat interlock operasional sebelum reboot OTA.</p>
  <h4>Poin bahasan</h4><p>Status mesin `IDLE`/`STOPPED`; batas tegangan catu baterai minimum; penundaan restart saat siklus aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>`ota_allowed = (machine_state == IDLE) && (v_supply >= v_min)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Izinkan unduhan di latar belakang tetapi tahan `esp_restart()` sampai syarat `ota_allowed` terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: oven industri 210 °C menahan restart OTA hingga suhu turun di bawah 60 °C dan status `IDLE`. Latihan: alasan cek tegangan minimum sebelum OTA baterai (jawaban: mencegah mati listrik saat menulis Flash/`otadata`).</p>
  <h4>Batas Cakupan</h4><p>Interlock darurat perangkat keras mengacu pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13B–13C. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memanggil `esp_restart()` seketika di tengah operasi aktif mesin mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Strategi OTA Lanjutan: Delta Update dan Jaringan Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik pembaruan firmware pada perangkat ber-bandwidth sangat rendah (NB-IoT/LTE-M) atau jaringan tidak menentu.</p>
  <details>
  <summary><h3>A. Konsep delta/differential OTA (bsdiff dan heatshrink)</h3></summary>
  <p><strong>Catatan:</strong> Mengirim perbedaan biner untuk memangkas ukuran unduhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan bandwidth dan memahami syarat patch biner.</p>
  <h4>Poin bahasan</h4><p>Citra penuh vs patch delta; `bsdiff`/`detools`/`esp_delta_ota`; kebutuhan tahu hash sumber persis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio hemat: $R_\Delta = 1 - (S_{\text{patch}} / S_{\text{full}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi SHA-256 sumber cocok dengan pasangan patch sebelum merekonstruksi ke slot pasif `ota_1`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: patch 95 KiB dari citra penuh 1.050 KiB menghemat 90,95%. Latihan: hemat total untuk 500 node (jawaban: 466,3 MiB).</p>
  <h4>Batas Cakupan</h4><p>Optimasi assembly kompresi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4B dan Bab 13A. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Mengirim satu patch dari v1.2 ke armada yang masih sebagian di v1.0.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi hash SHA-256 ganda: patch dan hasil rekonstruksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bebas korupsi bit pada patch maupun hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan dua tahap cek integritas dan tanda tangan digital pada delta OTA.</p>
  <h4>Poin bahasan</h4><p>Cek hash patch, cek sumber, rekonstruksi ke slot pasif, cek hash & signature hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga hash: $H_{\text{src}}$, $H_{\text{patch}}$, $H_{\text{dst}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus slot pasif dan catat `DELTA_VERIFY_FAIL` bila salah satu hash atau tanda tangan gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1 bit corrupt di Flash sumber terdeteksi oleh ketidakcocokan `H_dst`, otomatis beralih meminta citra penuh. Latihan: mengapa patch tidak boleh menimpa slot sumber (jawaban: risiko brick permanen jika daya putus).</p>
  <h4>Batas Cakupan</h4><p>Tanda tangan akhir tetap dicek Secure Boot v2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14A dan Bab 12B. Rujukan: (Espressif Systems, 2026; Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek CRC-32 patch tanpa memeriksa tanda tangan kriptografi citra akhir.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan aset data dan konfigurasi terpisah dari firmware</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan tabel kalibrasi, CA, dan aset web dari kode aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang skema versi independen untuk partisi data dan kode.</p>
  <h4>Poin bahasan</h4><p>Siklus hidup terpisah kode vs data; migrasi skema data forward/backward compatible.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuple versi: `(fw_ver, cfg_ver, fs_ver)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan konfigurasi di partisi terpisah dari `ota_0`/`ota_1` agar rollback kode tidak merusak data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: ubah jadwal baca sensor cukup kirim konfigurasi JSON 120 B, bukan OTA 1 MiB. Latihan: risiko migrasi destruktif NVS sebelum uji mandiri lulus (jawaban: firmware lama gagal membaca saat rollback).</p>
  <h4>Batas Cakupan</h4><p>Basis data SQLite penuh di MCU tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13A. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan aset web statis besar di biner aplikasi utama.</p>
  </details>
  <details>
  <summary><h3>D. Strategi fallback ke citra penuh dan pemulihan gagal berulang</h3></summary>
  <p><strong>Catatan:</strong> Logika eskalasi otomatis bila patch delta gagal di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan batas percobaan delta dan beralih mulus ke citra penuh via `Range`.</p>
  <h4>Poin bahasan</h4><p>`delta_fail_count`; fallback otomatis setelah 2 kegagalan; pencatatan alasan gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas percobaan: $K_{\text{delta}} = 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika `delta_fail_count >= 2`, beralih ke URL citra penuh di manifest dan reset penghitung setelah sukses.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: unit servis manual berbeda hash sumber otomatis meminta citra penuh setelah 2× `HASH_SRC_MISMATCH`. Latihan: mengapa penghitung disimpan di NVS (jawaban: tidak hilang saat reboot).</p>
  <h4>Batas Cakupan</h4><p>Dasbor metrik cloud di luar cakupan firmware.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10C dan Bab 14B. Rujukan: (Moran et al., 2021).</p>
  <h4>Kesalahan umum</h4><p>Mengulang patch gagal tanpa batas sehingga menghabiskan kuota seluler.</p>
  </details>
  <details>
  <summary><h3>E. Simulasi gangguan daya dan jaringan pada pengujian OTA</h3></summary>
  <p><strong>Catatan:</strong> Daftar uji wajib sebelum mengaktifkan OTA di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang lima skenario uji destruktif terkendali untuk validasi A/B dan rollback.</p>
  <h4>Poin bahasan</h4><p>Cabut daya pada 10%/50%/99%; putus jaringan; injeksi 1 bit rusak; tanda tangan salah; broker gagal pada boot pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus 100%: pulih otomatis tanpa kabel USB/JTAG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan setiap skenario secara berulang dengan log serial otomatis sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: cabut daya di 99% sebelum `mark_app_valid` membuktikan bootloader mengembalikan slot lama. Latihan: mengapa uji jalur sukses lab saja kurang (jawaban: tidak pernah menguji jalur error/rollback).</p>
  <h4>Batas Cakupan</h4><p>Otomasi HIL dibahas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13C dan Bab 14D. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengirim OTA ke pelanggan tanpa satu kali pun menguji rollback nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Integrasi Layanan Cloud & Manajemen Armada Sisi Perangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pola antarmuka perangkat dengan backend IoT secara netral vendor.</p>
  <details>
  <summary><h3>A. Pola Device Shadow / Digital Twin berbasis MQTT</h3></summary>
  <p><strong>Catatan:</strong> Sinkronisasi `desired` dan `reported` saat perangkat sering offline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengimplementasikan rekonsiliasi `delta` tanpa loop tak berujung.</p>
  <h4>Poin bahasan</h4><p>Dokumen shadow (`reported`, `desired`, `delta`); kirim `reported` hanya setelah eksekusi sukses.</p>
  <h4>Definisi &amp; notasi</h4><p>Topik umum: `.../shadow/update`, `.../update/delta`, `.../get`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi `delta` terhadap batas fisik; jika gagal, laporkan alasan di `last_reject`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `desired.sample_interval_s = 10` diterapkan saat sensor bangun lalu dibalas `reported`. Latihan: bahaya melaporkan `reported` sebelum hardware berubah (jawaban: status dasbor palsu).</p>
  <h4>Batas Cakupan</h4><p>Vendor cloud spesifik (AWS/Azure/GCP) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8D dan Bab 9A. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh dokumen konfigurasi 2 KiB saat mengubah satu field tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Fleet Provisioning (just-in-time dan claim certificate)</h3></summary>
  <p><strong>Catatan:</strong> Otomasi pendaftaran identitas unik saat perangkat pertama menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan penukaran sertifikat klaim terbatas menjadi sertifikat unik produksi.</p>
  <h4>Poin bahasan</h4><p>Claim certificate hak sempit; CSR; kunci privat dibuat di perangkat; nonaktifkan klaim pasca-registrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Status: `UNPROVISIONED` → `PROVISIONED` → `ACTIVE` / `REVOKED`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batasi sertifikat klaim hanya pada topik provisioning resmi, bukan topik data produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1.000 sensor identik menukar klaim menjadi sertifikat mTLS unik saat pemasangan pertama. Latihan: keuntungan membuat kunci privat di perangkat (jawaban: kunci privat tidak pernah melewati jaringan).</p>
  <h4>Batas Cakupan</h4><p>API IAM cloud di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu sertifikat produksi penuh untuk seluruh armada tanpa identitas unik.</p>
  </details>
  <details>
  <summary><h3>C. Topologi pengumpulan telemetri dan diagnostik jarak jauh</h3></summary>
  <p><strong>Catatan:</strong> Mengirim log kesehatan ringkas tanpa kabel serial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun paket diagnostik berkala yang ringan.</p>
  <h4>Poin bahasan</h4><p>`uptime_s`, `free_heap`, `min_free_heap`, `rssi`, `mqtt_recon`, `ota_ver`, `err_flags`.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran diagnostik seluler $\le 256$ B/jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau tren penurunan `min_free_heap` untuk menangkap memory leak sebelum reset keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kebocoran 1,2 KiB/hari pada heap bebas 36 KiB terdeteksi sebelum crash pada hari ke-30. Latihan: sisa waktu sampai habis (jawaban: 30 hari).</p>
  <h4>Batas Cakupan</h4><p>Stack pemantauan Prometheus/Grafana tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7E dan Bab 9A. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim seluruh baris `printf` debug ke MQTT setiap detik.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol akses topik (ACL) dan prinsip hak minimum</h3></summary>
  <p><strong>Catatan:</strong> Membatasi hak publikasi dan langganan tiap perangkat berdasarkan identitasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan aturan ACL berbasis `%c` (`client_id`).</p>
  <h4>Poin bahasan</h4><p>*Least privilege*; larangan wildcard `#` pada klien; pisah tulis telemetri dari baca perintah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola: `allow publish pabrik/%c/telemetri`, `allow subscribe pabrik/%c/cmd`, `deny all`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji negatif: pastikan `dev-A` ditolak saat publish ke `dev-B/cmd` atau subscribe `pabrik/#`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: kompromi 1 sensor dengan ACL `%c` tidak dapat mengirim `reset` ke mesin lain. Latihan: ACL minimum untuk LWT `dev-01` (jawaban: hanya `publish` di `pabrik/dev-01/status`).</p>
  <h4>Batas Cakupan</h4><p>Sintaks ACL spesifik broker merujuk dokumentasi vendor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6C dan Bab 11C. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan seluruh klien terautentikasi membaca dan menulis semua topik.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi darurat dan mode operasi otonom saat cloud mati</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mesin tetap aman saat internet pabrik putus berjam-jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kebijakan *graceful degradation* lokal.</p>
  <h4>Poin bahasan</h4><p>Prinsip *local-first*; kontrol loop & interlock di MCU; buffer offline.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode: `CONNECTED_NORMAL`, `OFFLINE_AUTONOMOUS`, `OFFLINE_SAFE_STOP`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan per jenis mesin apakah putus internet berarti lanjut otonom atau berhenti aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: serat optik putus 6 jam, pemanas tangki tetap diatur PID lokal dan menyinkronkan log saat pulih. Latihan: mengapa PID di atas cloud MQTT tidak layak (jawaban: latensi variabel dan risiko putus).</p>
  <h4>Batas Cakupan</h4><p>Strategi PID dibahas di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1A dan Bab 7C. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan batas keselamatan suhu kritis hanya di server cloud.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Secure Boot v2 dan Rantai Kepercayaan Perangkat Keras</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan Secure Boot v2 berbasis RSA-PSS pada ESP32 sesuai panduan resmi ESP-IDF.</p>
  <details>
  <summary><h3>A. Arsitektur rantai kepercayaan dari ROM ke aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Urutan verifikasi kriptografi berlapis sejak daya dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri verifikasi Secure Boot v2 dari ROM bootloader ke aplikasi.</p>
  <h4>Poin bahasan</h4><p>Digest kunci publik di eFuse; verifikasi bootloader kedua; verifikasi partisi aplikasi (`ota_0`/`ota_1`).</p>
  <h4>Definisi &amp; notasi</h4><p>Skema ESP32 Secure Boot v2: RSA-PSS (revisi v3.0+).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan di `menuconfig`, hasilkan kunci, flash bootloader, dan kunci eFuse pada tahap final produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1 byte kode Flash diubah → gagal verifikasi RSA-PSS → boot dihentikan. Latihan: komponen pertama tak terubah di silikon (jawaban: ROM bootloader).</p>
  <h4>Batas Cakupan</h4><p>Detail nama eFuse berbeda antar varian ESP32/S3/C3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12A dan Bab 12D. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Membakar eFuse Secure Boot di papan pengembangan tanpa memahami sifat permanennya.</p>
  </details>
  <details>
  <summary><h3>B. Blok tanda tangan, digest kunci publik, dan multi-key</h3></summary>
  <p><strong>Catatan:</strong> Struktur blok tanda tangan dan strategi cadangan kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan isi signature block 4 KiB dan rotasi multi-key.</p>
  <h4>Poin bahasan</h4><p>Magic byte, versi, kunci publik, tanda tangan RSA-PSS; hingga 3 slot digest pada chip baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran signature block standar: 4096 byte.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan kunci utama `prod_key_v1.pem` offline dengan cadangan terenkripsi dan pisahkan dari kunci dev.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pisahkan kunci lab dari kunci produksi di brankas HSM. Latihan: dampak kehilangan kunci privat produksi (jawaban: unit lapangan tidak bisa menerima OTA lagi selamanya).</p>
  <h4>Batas Cakupan</h4><p>Matematika padding PSS PKCS#1 v2.1 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16A. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan kunci privat produksi hanya di laptop seorang engineer tanpa cadangan.</p>
  </details>
  <details>
  <summary><h3>C. Flash Encryption dan proteksi pembacaan kode fisik</h3></summary>
  <p><strong>Catatan:</strong> Enkripsi transparan isi chip SPI Flash eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan mode `Development` dan `Release` pada Flash Encryption.</p>
  <h4>Poin bahasan</h4><p>Hardware SPI cache decryption; `Development` vs `Release`; interaksi dengan `NVS Encryption`.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma enkripsi Flash ESP32: AES-256 / AES-XTS.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan `Development` di lab; aktifkan `Release` hanya pada citra akhir produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: dump chip Flash fisik hanya berisi byte acak tanpa kunci eFuse. Latihan: mengapa NVS butuh `NVS Encryption` terpisah (jawaban: aman untuk penulisan runtime berulang).</p>
  <h4>Batas Cakupan</h4><p>Skema kunci per-unit mengikuti SOP pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16B. Terhubung ke Bab 17. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan mode `Release` terlalu dini di unit lab sehingga memblokir debug UART/JTAG.</p>
  </details>
  <details>
  <summary><h3>D. Menonaktifkan antarmuka debug (UART ROM download dan JTAG)</h3></summary>
  <p><strong>Catatan:</strong> Menutup celah akses fisik setelah produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kebijakan penutupan antarmuka debug dengan aman.</p>
  <h4>Poin bahasan</h4><p>UART ROM download mode; JTAG via eFuse; dampak pada servis garansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Status: `OPEN` → `SECURE_DL_ONLY` → `DISABLED`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan diagnostik jarak jauh (Bab 15C) dan OTA rollback (Bab 13C) lulus penuh sebelum menutup JTAG permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pembatasan download mode menutup celah baca memori melalui pin GPIO0. Latihan: prasyarat sebelum JTAG dinonaktifkan permanen (jawaban: OTA dan logging jarak jauh tervalidasi penuh).</p>
  <h4>Batas Cakupan</h4><p>Prosedur RMA chip pabrikan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16C. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menutup seluruh port debug pada perangkat tanpa sistem logging maupun OTA stabil.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja penandatanganan firmware aman di lingkungan build</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kompilasi harian dari kunci privat produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang alur *build unsigned → sign offline/HSM → distribute*.</p>
  <h4>Poin bahasan</h4><p>CI hanya membangun `unsigned`; signing lewat `espsecure.py`; verifikasi tanda tangan sebelum unggah.</p>
  <h4>Definisi &amp; notasi</h4><p>Perintah: `espsecure.py verify_signature --version 2 --keyfile pub.pem app.bin`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ulang signature memakai kunci publik sebelum rilis ke bucket OTA.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pipeline CI tidak pernah menyimpan kunci privat; stasiun signing memerlukan persetujuan dua orang. Latihan: fungsi `verify_signature` (jawaban: cek keabsahan tanda tangan memakai kunci publik).</p>
  <h4>Batas Cakupan</h4><p>Detail PKI enterprise di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12B dan Bab 16B. Rujukan: (Espressif Systems, 2026; Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan `signing_key.pem` di folder repositori proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penyimpanan Kredensial, NVS Terenkripsi, dan Identitas Perangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menyimpan kredensial dan kunci privat secara aman di memori non-volatil MCU.</p>
  <details>
  <summary><h3>A. Bahaya kredensial tertanam (hard-coded) di kode sumber</h3></summary>
  <p><strong>Catatan:</strong> Kemudahan ekstraksi string rahasia dari biner kompilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi rahasia yang dilarang tertanam di repositori kode.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi via `strings firmware.bin`; risiko Git history; *secret* vs *public* (Root CA).</p>
  <h4>Definisi &amp; notasi</h4><p>Rahasia: password, private key, bearer token; Publik: Root CA, URL endpoint.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pemeriksaan `strings` otomatis pada `.bin` rilis untuk memastikan bebas password atau header `PRIVATE KEY`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: password broker polos langsung terbaca dari `.bin` dalam 1 detik via `strings`. Latihan: apakah Root CA rahasia (jawaban: tidak, yang rahasia adalah kunci privat).</p>
  <h4>Batas Cakupan</h4><p>Pemindai secret Git enterprise berada di Bidang 08/Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengira Base64 atau XOR sederhana menyembunyikan kata sandi produksi.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi NVS terenkripsi (NVS Encryption) pada ESP-IDF</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan key-value konfigurasi dan token terenkripsi di Flash.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyiapkan partisi `nvs_keys` dan mengaktifkan `CONFIG_NVS_ENCRYPTION`.</p>
  <h4>Poin bahasan</h4><p>Partisi `nvs_keys` 4 KiB (`0x1000`); enkripsi AES-XTS; pemanggilan `nvs_flash_secure_init()`.</p>
  <h4>Definisi &amp; notasi</h4><p>Subtype partisi kunci: `nvs_keys` (`0x1000`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan `CONFIG_NVS_ENCRYPTION` dan lindungi `nvs_keys` dengan Flash Encryption.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: pencuri membaca Flash mentah tetapi gagal mendekripsi token MQTT di NVS tanpa kunci eFuse. Latihan: syarat agar `nvs_keys` tidak terbaca balik (jawaban: Flash Encryption aktif).</p>
  <h4>Batas Cakupan</h4><p>Skema kunci HMAC berbasis eFuse bergantung generasi chip.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13A dan Bab 16C. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menghapus partisi `nvs_keys` saat *factory reset* sehingga kunci dekripsi hilang.</p>
  </details>
  <details>
  <summary><h3>C. Partisi manufaktur khusus untuk injeksi identitas per unit</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan biner firmware identik dari data identitas unik pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang pemrograman lini produksi memakai `nvs_partition_gen.py`.</p>
  <h4>Poin bahasan</h4><p>1 biner aplikasi bersama + partisi `mfg_nvs` unik per unit; pencatatan serial vs sertifikat.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur pabrik: `{serial_no, hw_rev, mfg_date, client_cert, client_key}`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi hash baca-kembali `mfg_nvs` di stasiun uji akhir dan catat di basis data produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 500 unit di-flash biner sama lalu `mfg_nvs` 16 KiB unik dalam 2 s per unit. Latihan: untungnya memisahkan `mfg_nvs` dari `nvs` pengguna (jawaban: reset Wi-Fi pengguna tidak menghapus sertifikat mTLS).</p>
  <h4>Batas Cakupan</h4><p>Desain jig pogo-pin uji pabrik dibahas di Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17B. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan sertifikat mTLS di partisi NVS pengguna yang ikut terhapus saat factory reset.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Secure Element eksternal (TPM / ATECC)</h3></summary>
  <p><strong>Catatan:</strong> Kapan penyimpanan kunci berbasis silikon eksternal diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan konsep kunci privat non-ekstraktable berbasis I2C/SPI.</p>
  <h4>Poin bahasan</h4><p>Offloading tanda tangan ECDSA P-256; proteksi *glitching* fisik; trade-off BOM.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka umum: I2C/SPI terisolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertimbangkan Secure Element untuk perangkat risiko fisik tinggi atau MCU tanpa eFuse keamanan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: MCU Cortex-M4 lama memakai Secure Element I2C untuk tanda tangan handshake mTLS tanpa kunci privat keluar ke RAM. Latihan: operasi utama yang diminta ke Secure Element saat mTLS (jawaban: penandatanganan hash handshake).</p>
  <h4>Batas Cakupan</h4><p>Protokol APDU chip komersial spesifik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11C dan Bab 16A. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Memasang Secure Element tetapi tetap menyimpan password admin polos di luar chip.</p>
  </details>
  <details>
  <summary><h3>E. Penghapusan data aman dan prosedur dekomisioning perangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengelola akhir masa pakai perangkat agar kredensial tidak disalahgunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun checklist dekomisioning dua sisi (server dan perangkat).</p>
  <h4>Poin bahasan</h4><p>Cabut sertifikat (`REVOKE`); hapus kredensial NVS (`ZEROIZE`); bersihkan buffer kunci RAM.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah dua sisi: `REVOKE` (server) + `ZEROIZE` (perangkat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cabut sertifikat di broker sebelum membuang atau menyerahkan unit ke pihak ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 10 modul pompa ke bengkel eksternal dicabut sertifikatnya dan dihapus NVS Wi-Fi-nya lebih dulu. Latihan: mengapa hapus di perangkat saja tidak cukup bila dicuri (jawaban: tetap bisa konek sebelum server mencabut sertifikat).</p>
  <h4>Batas Cakupan</h4><p>Regulasi e-waste di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15B dan Bab 17C. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Melelang atau membuang unit bekas dengan sertifikat produksi masih aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 1: Node Telemetri Motor Industri via Wi-Fi & MQTT-TLS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan konsep Bab 1–17 pada perancangan node pemantau getaran dan suhu motor listrik berbasis ESP32.</p>
  <details>
  <summary><h3>A. Spesifikasi kebutuhan, anggaran memori, dan pemilihan media</h3></summary>
  <p><strong>Catatan:</strong> Target fungsional dan non-fungsional node pemantau motor 3 fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun spesifikasi lengkap dengan anggaran Flash dan RAM.</p>
  <h4>Poin bahasan</h4><p>Sensor suhu bantalan + akselerometer; kirim 10 s; Wi-Fi WPA2-PSK; Flash 4 MiB A/B; buffer offline 30 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Payload: 120 B/10 s (1.012,5 KiB/hari atau 1.036,8 KB/hari); target heap minimum $\ge 40$ KiB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi Flash 4 MiB ke `bootloader`, `nvs`, `nvs_keys`, `mfg_nvs`, `otadata`, `ota_0` (1,5 MiB), `ota_1` (1,5 MiB), dan `storage` (~800 KiB).</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: motor 15 kW RSSI $-58$ dBm; `storage` cukup menampung buffer lebih dari 18 jam. Latihan: total pesan per bulan 30 hari pada 10 s (jawaban: 259.200 pesan).</p>
  <h4>Batas Cakupan</h4><p>Desain mekanik braket sensor dibahas di Buku 58/66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1, 2, dan 13. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Menulis kode tanpa menetapkan batas partisi dan buffer offline terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Desain struktur topik, LWT, QoS, dan skema JSON</h3></summary>
  <p><strong>Catatan:</strong> Kontrak komunikasi (ICD) node motor dan broker MQTT v5.0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendokumentasikan daftar topik lengkap dengan arah, QoS, retain, dan payload.</p>
  <h4>Poin bahasan</h4><p>`info`, `status` (LWT `offline`/birth `online`), `telemetry` (QoS 0), `alarm` (QoS 1), `cmd`, `ota/cmd`.</p>
  <h4>Definisi &amp; notasi</h4><p>Prefiks: `plantA/motor/{client_id}/...`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan tabel ICD empat kolom: Topik, Arah, QoS/Retain, dan Skema Payload.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `telemetry` 58 B QoS 0; `alarm` QoS 1 dengan hysteresis $5^\circ$C dan debounce 5 s. Latihan: alasan `telemetry` QoS 0 sedangkan `alarm` QoS 1 (jawaban: sampel periodik tergantikan, alarm tidak boleh hilang).</p>
  <h4>Batas Cakupan</h4><p>Pemrosesan alarm lanjut di dasbor di luar cakupan firmware.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6, 8, dan 9. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Tidak menuliskan kontrak topik tertulis sehingga nama field tidak cocok dengan backend.</p>
  </details>
  <details>
  <summary><h3>C. Alur task FreeRTOS dan manajemen koneksi tahan gangguan</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur perangkat lunak non-blokir pemisah sampling dan jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prioritas task dan antrean FreeRTOS pada ESP32.</p>
  <h4>Poin bahasan</h4><p>Task sensor 100 Hz (tinggi); task agregasi (sedang); task MQTT-TLS (sedang-rendah); task OTA terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Antrean: `q_samples`, `q_telemetry`, `q_cmd`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang task sensor memanggil fungsi jaringan; gunakan antrean non-blokir.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: AP restart 40 s → task sensor tetap akurat 100 Hz dan 4 ringkasan tersimpan lalu dikirim saat pulih. Latihan: bahaya menyatukan sensor dan TLS dalam 1 task (jawaban: jitter/macet ratusan ms saat handshake).</p>
  <h4>Batas Cakupan</h4><p>Detail kernel scheduler FreeRTOS mengacu pada Buku 64.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7 dan Buku 64. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Berbagi struct sensor antar-task memakai variabel global tanpa mutex/antrean.</p>
  </details>
  <details>
  <summary><h3>D. Alur pembaruan OTA HTTPS bertanda tangan dan uji mandiri</h3></summary>
  <p><strong>Catatan:</strong> Integrasi penuh Secure Boot v2, manifest, streaming HTTPS, dan rollback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri alur `ota/cmd` sampai konfirmasi versi baru valid.</p>
  <h4>Poin bahasan</h4><p>Cek manifest; tunda bila motor transien; streaming TLS 1.3 ke `ota_1`; reboot ke `PENDING_VERIFY`; uji mandiri 4 syarat.</p>
  <h4>Definisi &amp; notasi</h4><p>4 syarat: sensor I2C ok, IP siap, SNTP sinkron, MQTT `CONNECTED` + kirim `info`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panggil `mark_app_valid` hanya setelah 4 syarat lulus dalam 120 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: v1.4 lupa CA baru → syarat ke-4 gagal → rollback otomatis ke v1.3 dan lapor `BROKER_TLS_TIMEOUT`. Latihan: alasan cek broker sebelum konfirmasi (jawaban: mencegah armada terkunci tanpa jalur perbaikan jarak jauh).</p>
  <h4>Batas Cakupan</h4><p>Penyiapan CDN backend tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11, 13, dan 16. Rujukan: (Espressif Systems, 2026; Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan OTA via HTTP polos tanpa tanda tangan.</p>
  </details>
  <details>
  <summary><h3>E. Checklist kesiapan lapangan dan pengujian penerimaan (FAT)</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi menyeluruh satu unit sebelum dikirim ke lokasi pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan protokol uji penerimaan pabrik.</p>
  <h4>Poin bahasan</h4><p>Uji RSSI panel; uji cabut daya normal & OTA; uji putus AP 10 menit; cek `strings .bin`; uji Secure Boot.</p>
  <h4>Definisi &amp; notasi</h4><p>Lulus FAT: 100% item terdokumentasi log serial/broker.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib laksanakan 1 siklus OTA naik versi dan 1 simulasi rollback sengaja sebelum pengemasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: uji putus AP 10 menit mengungkap bug konstanta buffer offline hanya 5 menit. Latihan: uji negatif verifikasi TLS aktif (jawaban: arahkan ke broker self-signed tak tepercaya dan pastikan ditolak).</p>
  <h4>Batas Cakupan</h4><p>Otomasi CI/CD panjang dibahas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Wi-Fi menuju W5500 di Bab 19. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim unit ke lapangan tanpa uji putus koneksi maupun rollback.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 2: Gateway Sensor Panel Listrik via Ethernet W5500</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konektivitas berkabel deterministik pada panel mesin industri memakai MCU eksternal dan W5500.</p>
  <details>
  <summary><h3>A. Arsitektur perangkat keras dan pemetaan sumber daya SPI</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan MCU host, alokasi socket W5500, dan peta jalur SPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang integrasi pin dan alokasi buffer 32 KiB untuk panel industri.</p>
  <h4>Poin bahasan</h4><p>Cortex-M4 (RAM 192 KiB, Flash 1 MiB); 3 socket; SPI 16 MHz; interupsi `INTn`.</p>
  <h4>Definisi &amp; notasi</h4><p>Socket 0 = 4/4 KiB, Socket 1 = 2/8 KiB, Socket 2 = 2/2 KiB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi total TX $\le 16$ KiB, RX $\le 16$ KiB, dan baca `VERSIONR` (`0x04`) di setiap boot.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: panel listrik ber-inverter tinggi mencatat packet loss 0,02% selama 72 jam. Latihan: alasan RX Socket 1 lebih besar (jawaban: trafik OTA didominasi unduhan).</p>
  <h4>Batas Cakupan</h4><p>Isolasi transformator RJ45 mengikuti panduan PCB Buku 66.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3 dan Buku 66. Rujukan: (WIZnet, 2013).</p>
  <h4>Kesalahan umum</h4><p>Memakai clock SPI tinggi di kabel jumper panjang tanpa cek integritas sinyal.</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan TLS bersama antarmuka Modbus lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga polling register lokal tetap teratur saat TLS aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelola RAM dan prioritas CPU antara Modbus RTU dan mbedTLS.</p>
  <h4>Poin bahasan</h4><p>Prioritas RS-485 di atas TCP/TLS; batas MFLN mbedTLS; OTA berurutan; pantau stack watermark.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas heap TLS $\le 24$ KiB pada MCU 192 KiB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan task Modbus lebih tinggi prioritasnya dibanding task TLS dan batasi timeout jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: saat handshake TLS 400 ms di 80 MHz, task Modbus tetap mem-preempt tiap 200 ms tanpa timeout. Latihan: risiko bare-metal tanpa RTOS (jawaban: timeout frame Modbus saat handshake).</p>
  <h4>Batas Cakupan</h4><p>Protokol Modbus RTU berada pada Buku 62.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3D dan Bab 11D. Rujukan: (WIZnet, 2013; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Membuka dua koneksi TLS simultan pada MCU ber-RAM kecil.</p>
  </details>
  <details>
  <summary><h3>C. Pemulihan kabel putus, DHCP failover, dan NTP lokal</h3></summary>
  <p><strong>Catatan:</strong> Mempertahankan waktu akurat di jaringan OT pabrik tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengatur NTP lokal, IP statis darurat, dan deteksi `PHYCFGR`.</p>
  <h4>Poin bahasan</h4><p>Bit link `PHYCFGR`; DHCP timeout 15 s lalu IP cadangan; NTP lokal `10.10.0.1`.</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi cabut kabel $\le 500$ ms; DHCP timeout 15 s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cabut kabel 2 menit lalu sambung lagi; pastikan kembali online di bawah 10 s.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: jaringan OT tertutup tetap lulus validasi X.509 berkat server NTP lokal `10.10.0.1`. Latihan: akibat hardcoded `pool.ntp.org` di OT terisolasi (jawaban: jam tidak tersinkron, TLS gagal).</p>
  <h4>Batas Cakupan</h4><p>Server NTP GPS stratum 1 tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3C dan Bab 5D. Rujukan: (WIZnet, 2013; Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konfigurasi NTP dan DNS lokal pada ruang kontrol tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Strategi OTA jarak jauh pada Flash 1 MiB internal atau eksternal</h3></summary>
  <p><strong>Catatan:</strong> Dual-bank internal vs SPI NOR Flash eksternal 4 MiB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan tata letak Flash internal 1 MiB dan eksternal 4 MiB.</p>
  <h4>Poin bahasan</h4><p>Ukuran biner mbedTLS (~350–450 KiB); staging slot eksternal; cek CRC/ECDSA sebelum salin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan minimum slot: 512 KiB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan SPI Flash eksternal bila biner aplikasi meninggalkan margin pertumbuhan di bawah 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: aplikasi 390 KiB pada 2 slot 480 KiB menyisakan 90 KiB (23%). Latihan: hitung margin 90/390 (jawaban: sekitar 23%).</p>
  <h4>Batas Cakupan</h4><p>Penulisan bootloader kustom assembly tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13A–13C. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan margin slot di bawah 5% sehingga pembaruan library tidak muat.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen sertifikat pada jaringan pabrik lokal (private CA)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rantai kepercayaan PKI internal pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyematkan 1 Root CA privat dan menjadwalkan pembaruannya.</p>
  <h4>Poin bahasan</h4><p>Hemat Flash (~1,2 KiB vs 60–100 KiB bundel publik); cek SAN `broker.ot.local`; audit tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan ruang Flash sekitar 60–98 KiB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi `CA:TRUE` dan tanggal `NotAfter` panjang memakai `openssl x509 -text -noout`.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 1 Root CA privat memangkas Flash 70 KiB sekaligus menolak sertifikat publik tak relevan. Latihan: bahaya tanpa cek SAN di CA privat (jawaban: sertifikat lain dari CA sama bisa menyamar).</p>
  <h4>Batas Cakupan</h4><p>Operasi harian server CA privat berada di Bidang 08.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11B dan Bab 11E. Rujukan: (Rescorla, 2018).</p>
  <h4>Kesalahan umum</h4><p>Mematikan TLS di jaringan pabrik dengan alasan tanpa akses internet.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan perbandingan hasil Studi Kasus 1 vs Studi Kasus 2</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi komparatif Wi-Fi SoC terpadu vs Ethernet W5500.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih arsitektur ESP32 Wi-Fi dibanding MCU + W5500 Ethernet.</p>
  <h4>Poin bahasan</h4><p>BOM; kompleksitas PCB; kekebalan noise RF; daya; kecepatan pasang; OTA.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan 6 kriteria terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lokasi fisik, sumber daya, kerapatan RF, jumlah unit, dan BOM sebelum mengunci desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 12 sensor ruang kantor → Wi-Fi; 4 gateway panel inverter → Ethernet W5500. Latihan: faktor pembalik utama ke W5500 (jawaban: panel logam/RF berat dengan kabel LAN).</p>
  <h4>Batas Cakupan</h4><p>TCO 10 tahun bergantung biaya instalasi kabel tiap lokasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18 dan Bab 19A–19E. Rujukan: (WIZnet, 2013; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu arsitektur tunggal untuk semua lingkungan fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Evaluasi Terpadu, Kesiapan Produksi, dan Transisi ke Buku 68</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyajikan evaluasi lintas bab, checklist audit pra-rilis, dan jembatan menuju pengujian otomatis Buku 68.</p>
  <details>
  <summary><h3>A. Evaluasi anggaran memori, daya, dan bandwidth</h3></summary>
  <p><strong>Catatan:</strong> Soal hitungan terpadu dari Bab 1–4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Flash OTA, arus rata-rata baterai, dan efisiensi payload.</p>
  <h4>Poin bahasan</h4><p>Flash A/B; arus siklus bangun–kirim–tidur; buffer offline 24 jam; JSON vs biner.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus gabungan Bab 1A, 1C, 2E, 4B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan satuan tiap langkah dan verifikasi margin keamanan $\ge 20\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: baterai 3000 mAh, bangun 3 s (90 mA), tidur 297 s (0,05 mA) → $I_{\text{avg}} = 0,95$ mA (131,6 hari). Latihan: jika bangun turun 1,5 s (jawaban: sekitar 250 hari).</p>
  <h4>Batas Cakupan</h4><p>Kapasitas aktual dipengaruhi self-discharge dan suhu.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang Bab 1–4. Rujukan: (Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arus puncak transmisi maupun arus tidur regulator.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi desain MQTT v5.0, topik, QoS, dan pemulihan</h3></summary>
  <p><strong>Catatan:</strong> Skenario perancangan arsitektur komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang hierarki topik, ACL, QoS, LWT, dan backoff armada baru.</p>
  <h4>Poin bahasan</h4><p>Wildcard `+`/`#`; QoS 0/1/2; `Will Delay`; `Session Expiry`; `cmd_id` idempoten.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan standar: OASIS MQTT v5.0 (2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiap topik: boleh hilang? boleh duplikat? apa terjadi saat putus 20 menit?</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: 200 pengering biji-bijian → telemetri QoS 0, alarm/perintah QoS 1 dengan `cmd_id`, LWT `Will Delay = 45` s, ACL `%c`. Latihan: bahaya `toggle_relay` QoS 1 (jawaban: retry membalik dua kali).</p>
  <h4>Batas Cakupan</h4><p>Klaster broker multi-region tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang Bab 6–9 dan Bab 15. Rujukan: (Banks et al., 2019).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan QoS 2 dan `retain=true` pada semua topik.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi keamanan TLS 1.3, Secure Boot v2, dan OTA A/B</h3></summary>
  <p><strong>Catatan:</strong> Analisis insiden keamanan dan potensi *bricking*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis celah keamanan pada rancangan firmware pihak ketiga.</p>
  <h4>Poin bahasan</h4><p>Rantai X.509; efek SNTP belum sinkron; tanda tangan vs enkripsi; anti-rollback; *premature mark_app_valid*.</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan: RFC 8446, RFC 9019, NIST SP 800-193.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga cek utama: bisa menyamar broker? bisa kirim biner jahat/lama? bisa mati listrik bikin brick?</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `setInsecure()` + tanpa Secure Boot + `mark_app_valid` sebelum Wi-Fi adalah 3 cacat kritis. Latihan: urutan perbaikan prioritas tertinggi (jawaban: verifikasi TLS/CA & tanda tangan dulu, lalu perbaiki titik konfirmasi OTA).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti uji penetrasi eksternal.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang Bab 11–14, 16, dan 17. Rujukan: (Rescorla, 2018; Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap HTTPS saja sudah menggantikan tanda tangan digital firmware.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa (checklist) audit pra-rilis firmware jaringan</h3></summary>
  <p><strong>Catatan:</strong> Instrumen siap pakai sebelum merilis firmware produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi kelayakan menyeluruh memakai checklist empat kategori.</p>
  <h4>Poin bahasan</h4><p>Jaringan, Protokol, Keamanan, OTA; status biner `PASS`/`FAIL` dengan tautan bukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Status wajib biner beserta bukti log uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap `FAIL` pada Keamanan atau OTA memblokir rilis produksi hingga diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: audit pra-rilis `v1.0.0` menangkap `client_id` tetap di mode debug dan memblokir rilis sampai diperbaiki. Latihan: 2 cek tambahan khusus NB-IoT (jawaban: ukuran patch delta/waktu bangun dan parameter PSM `T3324`/`T3412`).</p>
  <h4>Batas Cakupan</h4><p>Integrasi otomatis ke CI dibahas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: seluruh bab sebelumnya. Rujukan: (Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menandai `PASS` berdasarkan asumsi tanpa bukti uji aktual.</p>
  </details>
  <details>
  <summary><h3>E. Rencana pemeliharaan armada jangka panjang (1–5 tahun)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga perangkat tetap aman dan terhubung selama siklus hidupnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun jadwal rotasi CA, pembaruan CVE, dan evaluasi sisa eFuse.</p>
  <h4>Poin bahasan</h4><p>SBOM (ESP-IDF/mbedTLS); audit kuartalan CVE; audit tahunan CA; EOL.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus: kuartalan (CVE dependensi), tahunan (CA & kesehatan armada).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan SBOM dan tag Git setiap rilis produksi untuk mempercepat analisis dampak CVE.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: SBOM membantu mengidentifikasi 320 unit v1.x yang terdampak CVE mbedTLS dalam 10 menit. Latihan: mengapa tag Git tiap rilis wajib disimpan (jawaban: reproduksi bug dan pembuatan patch delta).</p>
  <h4>Batas Cakupan</h4><p>Aspek hukum/SLA komersial di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11E, 13D, dan 17E. Rujukan: (Moran et al., 2021; Regenscheid, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap proyek firmware selesai permanen saat pengiriman pertama.</p>
  </details>
  <details>
  <summary><h3>F. Jembatan ke Buku 68: Verifikasi Firmware dan Rilis Sistem Tertanam</h3></summary>
  <p><strong>Catatan:</strong> Transisi ruang lingkup dari konektivitas runtime ke pengujian otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan komponen Buku 67 ke unit test host, CI, dan HIL di Buku 68.</p>
  <h4>Poin bahasan</h4><p>Pemisahan `network_hal` (mock) vs `protocol_logic` (parser JSON, validator perintah, backoff, Remaining Length MQTT).</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka pemisahan: `network_hal` vs `protocol_logic`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan logika murni dari panggilan driver SDK agar ratusan unit test berjalan otomatis tanpa papan fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: `validate_command()` dan `compute_backoff_ms()` diuji otomatis di host CI Buku 68. Latihan: 2 komponen wajib uji target/HIL (jawaban: SPI/PHY W5500 dan reboot rollback fisik OTA).</p>
  <h4>Batas Cakupan</h4><p>Detail GitHub Actions, gcov, dan SIL keselamatan penuh milik Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 67 dan menghubungkan langsung ke Buku 68. Rujukan: (Banks et al., 2019; Espressif Systems, 2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampur logika validasi dengan SDK perangkat keras sehingga mustahil diuji otomatis di host.</p>
  </details>
</details>
