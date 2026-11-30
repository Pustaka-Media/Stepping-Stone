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

<!-- Sengaja dikosongkan. Diisi pada ronde berikutnya sesuai perintah Operator. -->

<h2>Larangan</h2>

<!-- Sengaja dikosongkan. Diisi pada ronde berikutnya sesuai perintah Operator. -->
