<p align="center"><img src="assets/banner.svg" width="900" alt="AGENT CONTEXT — Stepping Stone"></p>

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

```mermaid
flowchart LR
    A["Umur 19<br/>sekarang"] --> B["Tahap 1<br/>Jualan buku<br/>kumpulkan modal"]
    B -->|"pendapatan buku melebihi kebutuhan hidup"| C["Tahap 2 — Loncatan kedua<br/>belajar industri<br/>Finance dan Investment"]
    C --> D["Tahap 3<br/>Belum tau, dipikirkan nanti saja<br/>Hehee.."]
    D -.-> E["North star<br/>Total kekayaan 1 triliun USD<br/>bukan rencana bisnis"]
```

<hr>

<h2>3. KENAPA INI PENTING UNTUK GUA (konteks emosional)</h2>

<p>Karena Setiap hari Gua liat Orang di sekitar saya, nyangkul doang sampe. <strong>malah, mereka sakit aja pura-pura sehat supaya bisa tetap kerja.!</strong><br>
Dem ngak Broo?</p>

<p>Ketakutan gua bukan sekadar miskin — tapi menjadi mereka 30 tahun lagi. Karena itu gua butuh sistem yang <strong>tahan lama</strong>, bukan jalan pintas yang runtuh di tahun ketiga.</p>

<hr>

<h2>4. ALUR KERJA UTAMA</h2>

```mermaid
flowchart TD
    SB["Supabase<br/>data hasil riset materi<br/>sebelum dibangun jadi blueprint"]
    GH["GitHub<br/>repositori blueprint buku<br/>satu-satunya sumber kebenaran struktur"]
    AA["Arena Agent AI<br/>membangun dan mengaudit blueprint<br/>3 peran, lihat bagian 6"]
    GD["Google Docs<br/>tempat naskah ditulis"]
    N8["n8n<br/>penulis naskah otomasi<br/>jalan di Termux Android<br/>dibuka ke internet lewat Cloudflare Tunnel<br/>nggak aktif sebelum gua nyalakan saklarnya"]
    GDR["Google Drive<br/>penyimpanan naskah final"]
    ET["Google Play / KDP / Apple Books<br/>etalase penjualan"]
    CM["Composio MCP<br/>jembatan yang menghubungkan AI<br/>ke 4 akun GitHub dan layanan lain"]

    SB --> GH
    GH --> AA
    AA --> GD
    GD --> GDR
    GDR --> ET
    N8 --> GD
    CM --> AA
```

<p><strong>Di luar alur utama, kadang gua pakai untuk belajar &amp; eksperimen:</strong><br>
Hugging Face, Linear, GitLab, Figma.</p>

<hr>

<h2>5. PETA REPOSITORI</h2>

<ul>
<li><strong>Repo:</strong> <code>pusakamediaid-dotcom/Stepping-Stone</code> — <strong>private</strong> (tidak dipublikasikan).</li>
</ul>

<h3>Struktur folder <code>BLUEPRINT_PRODUKSI_EBOOK</code></h3>

<p>Hierarkinya bertingkat, dari paling umum ke paling spesifik:</p>

```mermaid
flowchart TD
    B["Bidang<br/>kategori keilmuan paling atas<br/>mis. Matematika, dan bidang lain bila ditambahkan nanti"] --> C["Cabang<br/>pecahan dari bidang<br/>satu bidang punya banyak cabang"]
    C --> R["Rumpun<br/>pecahan dari cabang<br/>satu cabang punya beberapa topik"]
    R -->|"satu topik berisi beberapa blueprint"| BP["Blueprint Buku<br/>tingkat terbawah<br/>satu blueprint sama dengan satu buku"]
```

<p>Jadi alurnya selalu: <strong>Bidang → Cabang → Rumpun → Blueprint Buku.</strong></p>

<hr>

<h2>6. SISTEM ARENA AGENT AI — 3 peran</h2>

```mermaid
flowchart LR
    OP["OPERATOR<br/>Juragan<br/>perintah, keputusan, otorisasi<br/>penerus instruksi dan laporan"]
    EK["EKSEKUTOR<br/>AI Agent<br/>menulis, memperbaiki, memvalidasi<br/>menghasilkan produk"]
    AU["AUDITOR<br/>AI Agent<br/>memeriksa dan melaporkan saja<br/>tidak boleh mengubah produk"]

    OP -->|"mengarahkan"| EK
    EK -->|"produk diperiksa"| AU
    AU -->|"laporan"| OP
```

<p><strong>Empat lensa audit</strong> (Lensa 1 dan 2 sudah terdokumentasi, Lensa 3–4 belum gua finalkan):</p>

```mermaid
flowchart LR
    L1["Lensa 1 — Kebenaran materi<br/>sudah terdokumentasi<br/>verifikasi klaim, definisi, rumus,<br/>penalaran, contoh, dan fakta<br/>terhadap sumber internet tepercaya<br/>utamakan sumber primer dan otoritatif"] --> L2["Lensa 2 — Kualitas<br/>dibandingkan materi sebanding<br/>sudah terdokumentasi"]
    L2 --> L3["Lensa 3<br/>belum difinalkan"]
    L3 --> L4["Lensa 4<br/>belum difinalkan"]
```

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

```json
{
  "composio": {
    "consumer_api_key": "ck_AC_RoJXTQOVqoCUws-Ou",
    "mcp_url": "https://connect.composio.dev/mcp"
  },
  "n8n": {
    "api_key": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJmNTAyZGMyZS03Y2E5LTRmYmEtYWZlMy1jMmY4MTNkMDYzOTQiLCJpc3MiOiJuOG4iLCJqdGkiOiIzOTgwODFiNC02NWJhLTRhOWItYjhkOC0wZjYzNGRlYWI2ZTYiLCJpYXQiOjE3OTI5OTE2NjUsImF1ZCI6InB1YmxpYy1hcGkifQ.KKVL9DoH9Nfuy3DQEOVuwXZyRNvbcysGaBuJOw3tfwc"
  }
}
```
