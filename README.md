<p align="center"><img src="assets/banner.svg" width="960" alt="AGENT CONTEXT — Stepping Stone"></p>

<hr>

<h2>1. IDENTITAS</h2>

<ul>
<li><strong>Domisili:</strong> Aceh — Pidie, Delima, Sigli. Zona waktu WIB (UTC+7).</li>
<li><strong>Usia:</strong> 19.</li>
<li><strong>Status:</strong> Masih mempelajari bahasa pemrograman (Python, Json &amp; Script Shell). Pemahaman tentang pemrograman juga masih mendasar dan akan berusaha menguasai nya.</li>
<li><strong>Dua jalur usaha:</strong> (1) <strong>Penulis &amp; penjual buku</strong> digital di Amazon KDP dan etalase lain; (2) <strong>Developer</strong> yang membangun <strong>Aplikasi &amp; Game</strong> memanfaatkan <strong>Google AI Studio</strong>. Kode sumbernya ada di <strong>repository sebelah</strong>.</li>
<li><strong>Peran:</strong></li>
</ul>

<p>Memberi perintah, mengambil keputusan, mengarahkan, mengaudit keputusan, membangun alur otomasi. Yang nulis naskah nya - AI Total.</p>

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
    A(["🧑 Umur 19<br/>sekarang"])
    B["📚 Tahap 1<br/>Jualan buku<br/>kumpulkan modal"]
    C["💹 Tahap 2 — Loncatan kedua<br/>belajar industri<br/>Finance dan Investment"]
    D(["❓ Tahap 3<br/>Belum tau, dipikirkan nanti saja<br/>Hehee.."])
    E(["🌟 North star<br/>Total kekayaan 1 triliun USD<br/>bukan rencana bisnis"])

    A --> B
    B -->|"pendapatan buku melebihi<br/>kebutuhan hidup"| C
    C --> D
    D -.-> E
    classDef biru   fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef ungu   fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef hijau  fill:#047857,stroke:#a7f3d0,stroke-width:2px,color:#ffffff
    classDef teal   fill:#0f766e,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    classDef emas   fill:#a16207,stroke:#fde68a,stroke-width:2px,color:#ffffff
    classDef merah  fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    classDef abu    fill:#374151,stroke:#d1d5db,stroke-width:2px,color:#ffffff
    class A abu
    class B hijau
    class C ungu
    class D abu
    class E emas
    linkStyle 3 stroke:#fde68a,stroke-width:2px
```

<hr>

<h2>3. KENAPA INI PENTING UNTUK GUA (konteks emosional)</h2>

<p>Karena Setiap hari Gua liat Orang di sekitar saya, nyangkul doang sampe. <strong>malah, mereka sakit aja pura-pura sehat supaya bisa tetap kerja.!</strong><br>
Dhem ngak Broo?</p>

<p>Ketakutan gua bukan sekadar miskin — tapi menjadi mereka 30 tahun lagi. Karena itu gua butuh sistem yang <strong>tahan lama</strong>, bukan jalan pintas yang runtuh di tahun ketiga.</p>

<hr>

<h2>4. ALUR KERJA UTAMA</h2>

```mermaid
flowchart TD
    SB[("🗄️ Supabase<br/>data hasil riset materi<br/>sebelum dibangun jadi blueprint")]
    GH[("📦 GitHub<br/>repositori blueprint buku<br/>satu-satunya sumber kebenaran struktur")]
    AA{"🤖 Arena Agent AI<br/>membangun dan mengaudit blueprint<br/>3 peran, lihat bagian 6"}
    GD["📝 Google Docs<br/>tempat naskah ditulis"]
    N8["⚙️ n8n — penulis naskah otomasi<br/>jalan di Termux Android<br/>dibuka ke internet lewat Cloudflare Tunnel<br/>nggak aktif sebelum gua nyalakan saklarnya"]
    GDR[("💾 Google Drive<br/>penyimpanan naskah final")]
    ET["🏪 Google Play / KDP / Apple Books<br/>etalase penjualan"]
    CM["🔌 Composio MCP<br/>jembatan yang menghubungkan AI<br/>ke 4 akun GitHub dan layanan lain"]

    SB --> GH
    GH --> AA
    AA --> GD
    GD --> GDR
    GDR --> ET
    N8 --> GD
    CM -.-> AA
    classDef biru   fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef ungu   fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef hijau  fill:#047857,stroke:#a7f3d0,stroke-width:2px,color:#ffffff
    classDef teal   fill:#0f766e,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    classDef emas   fill:#a16207,stroke:#fde68a,stroke-width:2px,color:#ffffff
    classDef merah  fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    classDef abu    fill:#374151,stroke:#d1d5db,stroke-width:2px,color:#ffffff
    class SB teal
    class GH biru
    class AA ungu
    class GD hijau
    class N8 emas
    class GDR teal
    class ET merah
    class CM abu
```

<p><strong>Di luar alur utama, kadang gua pakai untuk belajar &amp; eksperimen:</strong><br>
Hugging Face, Linear, GitLab, Figma.</p>

<h3>Jalur kedua — Aplikasi &amp; Game (Google AI Studio)</h3>

<p>Selain buku, gua juga membangun <strong>Aplikasi &amp; Game</strong> memanfaatkan <strong>Google AI Studio</strong>. Kode sumbernya tersimpan di <strong>repository sebelah</strong>, lalu hasilnya gua publikasikan ke <strong>Google Play Store</strong>, <strong>itch.io</strong>, &amp; <strong>Creative Market</strong>.</p>

```mermaid
flowchart TD
    AIS["🧠 Google AI Studio<br/>membangun Aplikasi dan Game<br/>dibantu AI"]
    REPO[("📦 Repository sebelah<br/>kode sumber<br/>Aplikasi dan Game")]
    ET["🏪 Etalase publikasi<br/>Google Play Store<br/>itch.io<br/>Creative Market"]

    AIS --> REPO
    REPO --> ET
    classDef ungu  fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef biru  fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef merah fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    class AIS ungu
    class REPO biru
    class ET merah
```

<hr>

<h2>5. PETA REPOSITORI</h2>

<ul>
<li><strong>Repo utama (blueprint buku):</strong> <code>Pustaka-Media/Stepping-Stone</code> — <strong>private</strong> (tidak dipublikasikan).</li>
<li><strong>Repository sebelah (kode):</strong> berisi kode sumber <strong>Aplikasi &amp; Game</strong> yang dibangun memanfaatkan <strong>Google AI Studio</strong>, sebelum dipublikasikan ke <strong>Google Play Store</strong>, <strong>itch.io</strong>, &amp; <strong>Creative Market</strong>.</li>
</ul>

<h3>Struktur folder <code>BLUEPRINT_PRODUKSI_EBOOK</code></h3>

<p>Hierarkinya bertingkat, dari paling umum ke paling spesifik:</p>

```mermaid
flowchart TD
    B["🏛️ Bidang<br/>kategori keilmuan paling atas<br/>mis. Matematika, dan bidang lain bila ditambahkan nanti"]
    C["🌿 Cabang<br/>pecahan dari bidang<br/>satu bidang punya banyak cabang"]
    R["🍃 Rumpun<br/>pecahan dari cabang<br/>satu cabang punya beberapa topik"]
    BP["📘 Blueprint Buku<br/>tingkat terbawah<br/>satu blueprint sama dengan satu buku"]

    B --> C
    C --> R
    R -->|"satu topik berisi beberapa blueprint"| BP
    classDef biru   fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef ungu   fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef hijau  fill:#047857,stroke:#a7f3d0,stroke-width:2px,color:#ffffff
    classDef teal   fill:#0f766e,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    classDef emas   fill:#a16207,stroke:#fde68a,stroke-width:2px,color:#ffffff
    classDef merah  fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    classDef abu    fill:#374151,stroke:#d1d5db,stroke-width:2px,color:#ffffff
    class B biru
    class C teal
    class R hijau
    class BP emas
```

<p>Jadi alurnya selalu: <strong>Bidang → Cabang → Rumpun → Blueprint Buku.</strong></p>

<hr>

<h2>6. SISTEM ARENA AGENT AI — 3 peran</h2>

```mermaid
flowchart LR
    OP(["👤 OPERATOR<br/>Juragan<br/>perintah, keputusan, otorisasi"])
    EK["🤖 EKSEKUTOR<br/>AI Agent<br/>menulis, memperbaiki, memvalidasi<br/>membuat 1 issue per berkas<br/>menghasilkan produk"]
    AU["🔍 AUDITOR<br/>AI Agent<br/>memeriksa dan melaporkan saja<br/>menulis Laporan Audit di issue<br/>tidak boleh mengubah produk"]
    IS[("🐛 GitHub Issue<br/>1 berkas = 1 issue<br/>Instruksi Audit & Laporan Audit")]

    OP -->|"mengarahkan"| EK
    EK -->|"Instruksi Audit"| IS
    IS -->|"bahan audit"| AU
    AU -->|"Laporan Audit"| IS
    IS -->|"temuan & instruksi perbaikan"| EK
    AU -.->|"ringkasan chat"| OP
    EK -.->|"ringkasan chat"| OP
    classDef biru   fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef ungu   fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef hijau  fill:#047857,stroke:#a7f3d0,stroke-width:2px,color:#ffffff
    classDef teal   fill:#0f766e,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    classDef emas   fill:#a16207,stroke:#fde68a,stroke-width:2px,color:#ffffff
    classDef merah  fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    classDef abu    fill:#374151,stroke:#d1d5db,stroke-width:2px,color:#ffffff
    class OP emas
    class EK hijau
    class AU merah
    class IS teal
```

<p><strong>Tiga lensa audit</strong> — semuanya <strong>wajib</strong> dijalankan pada setiap audit. Rincian lengkapnya ada di <code>BLUEPRINT_PRODUKSI_EBOOK/README.md</code>.</p>

```mermaid
flowchart TD
    AUD{"🔍 AUDITOR<br/>menjalankan ketiga lensa<br/>pada setiap audit"}

    L1["✅ Lensa 1 — Kebenaran materi dan pembahasan<br/>verifikasi klaim, definisi, rumus, penalaran,<br/>contoh, dan fakta dengan sumber internet<br/>yang relevan dan tepercaya.<br/>Utamakan sumber primer atau otoritatif.<br/>Cantumkan sumbernya."]

    L2["🎨 Lensa 2 — Generik, gaya komunikasi AI,<br/>dan pengulangan<br/>cari pembahasan dangkal, frasa meta,<br/>pola kalimat mekanis, pernyataan berulang,<br/>pengulangan gagasan antarbagian.<br/>Sertakan lokasi dan bukti spesifik."]

    L3["📐 Lensa 3 — Kesesuaian dengan Blueprint dan panduan<br/>cocokkan naskah dengan metadata buku,<br/>urutan dan cakupan bab serta subbab,<br/>setiap Brief, struktur, format,<br/>serta seluruh ketentuan dan larangan."]

    AUD --> L1
    AUD --> L2
    AUD --> L3
    classDef biru   fill:#1e40af,stroke:#bfdbfe,stroke-width:2px,color:#ffffff
    classDef ungu   fill:#5b21b6,stroke:#ddd6fe,stroke-width:2px,color:#ffffff
    classDef hijau  fill:#047857,stroke:#a7f3d0,stroke-width:2px,color:#ffffff
    classDef teal   fill:#0f766e,stroke:#99f6e4,stroke-width:2px,color:#ffffff
    classDef emas   fill:#a16207,stroke:#fde68a,stroke-width:2px,color:#ffffff
    classDef merah  fill:#b91c1c,stroke:#fecaca,stroke-width:2px,color:#ffffff
    classDef abu    fill:#374151,stroke:#d1d5db,stroke-width:2px,color:#ffffff
    class AUD merah
    class L1 hijau
    class L2 ungu
    class L3 biru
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

<p>Gunakan kredensial Composio ketika saya memerintahkan mengelola layanan lain (mis. Google Drive, Supabase, Vercel, Dll.</p>

```json
{
  "mcpServers": {
    "composio": {
      "url": "https://connect.composio.dev/mcp",
      "headers": {
        "x-consumer-api-key": "ck_AC_RoJXTQOVqoCUws-Ou"
      }
    }
  }
}
```
