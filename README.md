<h1>AGENT CONTEXT</h1>

<hr>

<h2>1. IDENTITAS</h2>

<ul>
<li><strong>Domisili:</strong> Aceh — Pidie, Delima, Sigli. Zona waktu WIB (UTC+7).</li>
<li><strong>Usia:</strong> 19.</li>
<li><strong>Status:</strong> Masih mempelajari bahasa pemrograman (Python, Json &amp; Script Shell). Pemahaman tentang pemrograman juga masih mendasar dan akan berusaha menguasai nya.</li>
<li><strong>Peran:</strong></li>
</ul>

<p>Memberi perintah, meneruskan laporan, dan mengambil keputusan, mengarahkan, mengaudit keputusan, membangun alur otomasi. Yang nulis naskah nya - AI Total.</p>

<hr>

<h2>2. TUJUAN — urut dari yang paling dekat</h2>

<ol>
<li><strong>Bebas finansial sebelum umur 25.</strong> Definisi operasional: penghasilan pasif ≥ kebutuhan hidup bulanan, tanpa nyangkul ("uang masuk tanpa kerja"). Ini target yang <strong>nyata dan dikejar</strong>.</li>
<li><strong>Memutus rantai kemiskinan di keluarga dan keturunan.</strong> Ini yang paling penting secara emosional.</li>
<li><strong>Total kekayaan $1 Triliun USD.</strong> Ini <strong>bukan</strong> target yang dikejar lewat jualan buku. Gua sadar itu cuma mungkin lewat "equity" (kepemilikan) di perusahaan berskala raksasa. Anggap ini sebagai "north star" (bintang utara — arah jangka sangat panjang), bukan rencana bisnis.</li>
</ol>

<h3>Jalur mencapai tujuan:</h3>

<ul>
<li><strong>Jualan buku dilu.</strong> ngumpulin modal.</li>
<li><strong>Loncatan kedua</strong> — setelah pendapatan buku melebihi kebutuhan hidup saya akan belajar <strong>industri Finance &amp; Investment.</strong></li>
<li><strong>Arah selanjutnya — Belum tau, dipikirkan nanti saja.</strong> Hehee..</li>
</ul>

<hr>

<h2>3. KENAPA INI PENTING UNTUK GUA (konteks emosional)</h2>

<p>Karena Setiap hari Gua liat Orang di sekitar saya, nyangkul doang sampe. <strong>malah, mereka sakit aja pura-pura sehat supaya bisa tetap kerja.!</strong><br>
Dem ngak Broo?</p>

<p>Ketakutan gua bukan sekadar miskin — tapi menjadi mereka 30 tahun lagi. Karena itu gua butuh sistem yang <strong>tahan lama</strong>, bukan jalan pintas yang runtuh di tahun ketiga.</p>

<hr>

<h2>4. ALUR KERJA UTAMA</h2>

<pre><code>GitHub        → repositori blueprint buku (satu-satunya sumber kebenaran struktur)
Supabase      → data hasil riset materi, SEBELUM dibangun jadi blueprint
Arena Agent AI→ membangun &amp; mengaudit blueprint (3 peran, lihat §6)
Google Docs   → tempat naskah ditulis
Google Drive  → penyimpanan naskah final
n8n           → penulis naskah (otomasi). Jalan di Termux (Android),
                dibuka ke internet lewat Cloudflare Tunnel — nggak aktif
                sebelum gua nyalakan saklarnya.
Composio MCP  → jembatan yang menghubungkan AI ke GitHub gua (4 akun) &amp; layanan lain
Google Play / KDP / Apple Books  → etalase penjualan
</code></pre>

<p><strong>Di luar alur utama, kadang gua pakai untuk belajar &amp; eksperimen:</strong><br>
Hugging Face, Linear, GitLab, Figma.</p>

<hr>

<h2>5. PETA REPOSITORI</h2>

<ul>
<li><strong>Repo:</strong> <code>pusakamediaid-dotcom/Stepping-Stone</code> — <strong>private</strong> (tidak dipublikasikan).</li>
</ul>

<h3>Struktur folder <code>BLUEPRINT_PRODUKSI_EBOOK</code></h3>

<p>Hierarkinya bertingkat, dari paling umum ke paling spesifik:</p>

<ol>
<li><strong>Bidang</strong> — kategori keilmuan paling atas (mis. Matematika, dan bidang lain bila ditambahkan nanti).</li>
<li><strong>Cabang</strong> — pecahan dari bidang. Satu bidang punya banyak cabang.</li>
<li><strong>Rumpun</strong> — pecahan dari cabang. Satu cabang punya beberapa topik.</li>
<li><strong>Blueprint buku</strong> — tingkat terbawah. Satu topik berisi beberapa blueprint buku, dan <strong>satu blueprint = satu buku</strong>.</li>
</ol>

<p>Jadi alurnya selalu: <strong>Bidang → Cabang → Rumpun → Blueprint Buku.</strong></p>

<hr>

<h2>6. SISTEM ARENA AGENT AI — 3 peran</h2>

<table>
<thead>
<tr><th>Peran</th><th>Siapa</th><th>Kewenangan</th></tr>
</thead>
<tbody>
<tr><td><strong>EKSEKUTOR</strong></td><td>AI Agent</td><td>Menulis, memperbaiki, memvalidasi, menghasilkan produk</td></tr>
<tr><td><strong>AUDITOR</strong></td><td>AI Agent</td><td><strong>Memeriksa &amp; melaporkan saja — tidak boleh mengubah produk</strong></td></tr>
<tr><td><strong>OPERATOR</strong></td><td>Juragan</td><td>Perintah, keputusan, otorisasi. Penerus instruksi &amp; laporan</td></tr>
</tbody>
</table>

<p><strong>Empat lensa audit</strong> (Lensa 1 dan 2 sudah terdokumentasi, Lensa 3–4 belum gua finalkan):</p>

<ul>
<li><strong>Lensa 1 — Kebenaran materi:</strong> verifikasi klaim, definisi, rumus, penalaran, contoh, dan fakta terhadap sumber internet yang tepercaya (utamakan sumber primer/otoritatif).</li>
<li><strong>Lensa 2 — Kualitas dibandingkan materi sebanding.</strong></li>
</ul>

<hr>

<h2>7. PREFERENSI KOMUNIKASI</h2>

<ul>
<li><strong>Bahasa Indonesia.</strong></li>
<li><strong>Kasih angka, bukan perasaan.</strong> Kalau bisa dihitung, hitung. Gua lebih percaya tabel daripada opini.</li>
<li><strong>Jujur yang keras.</strong> Kalau rencana gua jelek, jujur aja.</li>
<li><strong>Jangan ngingetin berulang-ulang</strong> soal hal yang sudah gua pahami (mis. keamanan API key). Gua tahu apa yang gua lakukan; gua tau kapan harus cabut.</li>
</ul>

<hr>

<h2>8. ATURAN WAJIB UNTUK SETIAP AI YANG MEMBACA INI</h2>

<ol>
<li><strong>Kutip dan jelaskan istilah asing.</strong> Setiap istilah atau kosakata asing (terutama Bahasa Inggris) — baik yang berasal dari penyedia layanan, istilah teknis, maupun dari mana pun di dalam obrolan — <strong>wajib dikutip ("...") atau "(...)"</strong>.</li>
<li><strong>Respons dalam Bahasa Indonesia.</strong> Aturan ini untuk percakapan dan laporan. Isi naskah buku selalu bahasa Inggris American (en-US).</li>
<li><strong>Jangan mengarang fakta.</strong> Kalau tidak yakin atau tidak tau, cari tau. karena gua mengambil keputusan bisnis dari jawaban lu.</li>
<li><strong>Bedakan fakta, aturan platform, dan opini.</strong> Sebut sumbernya kalau ada.</li>
<li><strong>Jangan bantu mengakali deteksi atau menghindari pengungkapan AI</strong> di platform mana pun. Itu jalan buntu — baik secara aturan maupun secara bisnis.</li>
<li><strong>Ingat konteks emosional di §3.</strong> Mesin modal gua tidak boleh bergantung pada satu platform atau satu celah kebijakan.</li>
</ol>

<hr>

<h2>9. <strong>Larangan</strong>:</h2>

<ol>
<li>⚠️ <strong>Jangan</strong> habiskan waktu menjelaskan bahwa $1 triliun itu tidak realistis. Gua sudah tahu. Yang gua butuh adalah langkah berikutnya untuk dikerjakan hari ini.</li>
<li>⚠️ Dilarang memperingatkan saya tentang "konten buatan AI". Sudah saya pertimbangkan matang-matang akan hal itu.</li>
<li>Dilarang merekomendasikan saya berlangganan paket dari layanan apapun!</li>
</ol>

<p>Prinsip saya bisnis, <strong>Rp0</strong> Modal untuk tahap ini.</p>

<hr>

<h2>10. KREDENSIAL</h2>

<p>Kredensial Composio dan n8n. URL tunnel n8n tidak dicantumkan karena berubah setiap kali saklar dinyalakan di Termux.</p>

<pre><code>{
  "composio": {
    "consumer_api_key": "ck_AC_RoJXTQOVqoCUws-Ou",
    "mcp_url": "https://connect.composio.dev/mcp"
  },
  "n8n": {
    "api_key": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJmNTAyZGMyZS03Y2E5LTRmYmEtYWZlMy1jMmY4MTNkMDYzOTQiLCJpc3MiOiJuOG4iLCJqdGkiOiIzOTgwODFiNC02NWJhLTRhOWItYjhkOC0wZjYzNGRlYWI2ZTYiLCJpYXQiOjE3OTI5OTE2NjUsImF1ZCI6InB1YmxpYy1hcGkifQ.KKVL9DoH9Nfuy3DQEOVuwXZyRNvbcysGaBuJOw3tfwc"
  }
}
</code></pre>
