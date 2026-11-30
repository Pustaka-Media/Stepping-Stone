<h1>Panduan Pembangunan Blueprint</h1>

<h2>Tujuan</h2>

<p>Dokumen ini adalah pegangan kerja tunggal untuk membangun <strong>Blueprint</strong> di repositori ini — yaitu cetak biru struktur buku, bukan naskah jadi. Isinya mengikat siapa pun yang mengerjakan pembangunan: agen, n8n, maupun operator.</p>

<ul>
  <li><strong>Sasaran.</strong> Menyediakan Blueprint lengkap dan lolos audit untuk 3.663 slot buku yang tersebar di 12 bidang, 95 cabang, dan 578 rumpun.</li>
  <li><strong>Ruang lingkup.</strong> Yang dibangun adalah kerangka: judul buku, daftar bab, subbab, dan <strong>Brief</strong> per subbab. Naskah utuh, gambar, dan tata letak buku tidak termasuk di sini.</li>
  <li><strong>Dasar mutu.</strong> Kelayakan berkas ditentukan mesin lewat <code>.github/workflows/audit_blueprint.py</code> dengan aturan pada <code>.github/workflows/audit_rules.json</code>. Berkas yang gagal tidak boleh dianggap selesai.</li>
  <li><strong>Dasar bahan.</strong> Isi Blueprint harus bertumpu pada bahan yang tercatat di <code>SUMBER_MATERI/</code>, bukan pada karangan. Bahan yang tidak tercatat dianggap tidak ada.</li>
  <li><strong>Pembagian kerja.</strong> n8n mengerjakan borongan yang sifatnya mekanis (panen bahan, penulisan massal); agen mengerjakan penilaian, penajaman, dan pemeriksaan mutu hasil n8n.</li>
  <li><strong>Urutan kerja.</strong> Bahan lebih dulu, baru penulisan. Satu buku ditahan bila bahannya belum cukup, sekalipun slotnya kosong.</li>
  <li><strong>Bahasa.</strong> Seluruh isi Blueprint ditulis dalam Bahasa Indonesia baku; istilah asing dipakai hanya bila belum ada padanan yang lazim.</li>
</ul>

<h2>Aturan</h2>

<ol>
  <li>Setiap 1 Blueprint wajib mencapai <strong>18–24 bab</strong>.</li>
  <li>Setiap bab wajib punya <strong>5–7 subbab</strong>.</li>
  <li>Setiap subbab wajib punya <strong>1 Brief berisi 8 label</strong> — tujuh wajib dan satu opsional — dengan urutan tetap:
    <ol type="a">
      <li><strong>Tujuan</strong> — hasil yang dicapai pembaca pada subbab itu, bukan harapan umum.</li>
      <li><strong>Poin bahasan</strong> — butir isi yang benar-benar dibahas pada subbab itu.</li>
      <li><strong>Definisi &amp; notasi</strong> — istilah dan simbol baku yang dipakai.</li>
      <li><strong>Rumus &amp; prosedur</strong> — langkah kerja berurutan, bukan sekadar sebut nama rumus.</li>
      <li><strong>Contoh &amp; latihan</strong> — kasus terhitung dengan angka nyata dan soal untuk pembaca.</li>
      <li><strong>Batas Cakupan</strong> — sampai mana subbab ini berlaku dan apa yang diserahkan ke subbab, bab, atau buku lain.</li>
      <li><strong>Keterkaitan</strong> — sambungan ke subbab sebelumnya serta ke subbab/buku sesudahnya.</li>
      <li><strong>Kesalahan umum</strong> <em>(opsional)</em> — jebakan yang lazim terjadi, ditulis sebagai peringatan yang bisa dikenali.</li>
    </ol>
    Label <strong>Batas Cakupan</strong> menggantikan penamaan lama <strong>Batas &amp; asumsi</strong>; keduanya dianggap sama oleh penjaga gerbang. Tujuh label pertama wajib ada dan wajib terisi nyata (bukan tanda “—” atau “kosong”). Label kedelapan, <strong>Kesalahan umum</strong>, <strong>tetap opsional</strong>: boleh tidak ada, tetapi bila dipakai wajib diletakkan pada urutan terakhir.
  </li>
  <li>Setiap bab dan setiap subbab wajib ditampilkan dalam <em>toggle</em> — dibungkus <code>&lt;details&gt;</code> dengan judul pada <code>&lt;summary&gt;</code>.</li>
  <li>Wajib memakai tulisan <em>markup</em> HTML, walaupun ekstensi berkasnya Markdown (<code>.md</code>).</li>
  <li>Jenjang judul: <strong>Bab = H2</strong> (<code>&lt;h2&gt;</code>), <strong>Subbab = H3</strong> (<code>&lt;h3&gt;</code>), <strong>Label Brief = H4</strong> (<code>&lt;h4&gt;</code>).</li>
</ol>

<p>Bentuk wajib satu bab beserta satu subbab — perhatikan jenjang judul dan penempatan label:</p>

<pre>
&lt;details&gt;
&lt;summary&gt;&lt;h2&gt;Bab 1: Judul bab&lt;/h2&gt;&lt;/summary&gt;

&lt;p&gt;&lt;strong&gt;Catatan:&lt;/strong&gt; satu paragraf tentang batas bab ini.&lt;/p&gt;

  &lt;details&gt;
  &lt;summary&gt;&lt;h3&gt;A. Judul subbab&lt;/h3&gt;&lt;/summary&gt;

  &lt;p&gt;&lt;strong&gt;Catatan:&lt;/strong&gt; satu paragraf tentang apa yang diperiksa subbab ini.&lt;/p&gt;

  &lt;p&gt;&lt;strong&gt;Brief:&lt;/strong&gt;&lt;/p&gt;

  &lt;h4&gt;Tujuan&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Poin bahasan&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Definisi &amp;amp; notasi&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Rumus &amp;amp; prosedur&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Contoh &amp;amp; latihan&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Batas Cakupan&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Keterkaitan&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;
  &lt;h4&gt;Kesalahan umum&lt;/h4&gt;
  &lt;p&gt;…&lt;/p&gt;

  &lt;/details&gt;

&lt;/details&gt;
</pre>

<h2>Larangan</h2>

<ol>
  <li><strong>Tumpang tindih.</strong> Isi satu subbab tidak boleh mengulang isi subbab, bab, atau buku lain. Setiap subbab wajib menyebut batas cakupannya, dan hal yang sudah dibahas di tempat lain diserahkan ke tempat itu — bukan dibahas ulang dengan kalimat berbeda.</li>
  <li><strong>Duplikat.</strong> Satu gagasan, satu rumus, satu contoh, atau satu sumber tidak boleh muncul dua kali dengan kalimat berbeda. Larangan ini berlaku di dalam satu berkas, antar-berkas dalam satu rumpun, dan antar-rumpun dalam satu cabang.</li>
  <li><strong>Generik.</strong> Kalimat yang tetap benar bila nama topiknya ditukar dengan topik lain adalah kalimat terlarang. Ciri penerapnya: tidak ada angka, tidak ada nama, tidak ada langkah kerja, dan tidak ada sumber yang disebut.</li>
</ol>

<p>Ketiga larangan ini diuji mesin, bukan dinilai perasaan: <strong>tumpang tindih</strong> lewat kemiripan himpunan sumber antar-buku (ambang 0,30) dan kemiripan teks antar-Brief (ambang 0,20 di dalam buku, 0,15 antar-buku); <strong>duplikat</strong> lewat kunci unik DOI → ISBN → sidik judul+tahun+penulis dan lewat pemeriksaan judul buku ganda seluruh repositori; <strong>generik</strong> lewat daftar frasa terlarang dan syarat setiap Brief menyebut sumbernya. Ambang dan daftar frasanya disimpan di <code>SUMBER_MATERI/00_registry/gerbang_kualitas.json</code> agar hanya ada satu sumber kebenaran.</p>
