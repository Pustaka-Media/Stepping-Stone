# Audit Forensik Kerangka Awal Rumpun 01 (`Blueprint Buku 01.md` s.d. `Blueprint Buku 08.md`)

> **Status Berkas Target Saat Audit Riset:** **READ-ONLY (`0` modifikasi)** — seluruh hash `SHA-256` byte eksak di bawah ini dikunci dan diverifikasi otomatis oleh `validasi_riset_calculus_r01.py`.
> **Prinsip Audit Operator:** **Jangan menghapus secara membabi buta**; pertahankan fondasi bab/alur yang sudah tepat cakupan, perbaiki cacat struktur seragam, hapus kebocoran ke buku lain, dan pulihkan seluruh topik wajib cakupan yang hilang.

---

## 1. Ringkasan Hash Baseline & Temuan Struktural Delapan Draf Awal

- **`Blueprint Buku 01.md`** (`SHA256: 7d5bc3d2a436c46aa9f2bd35b87c67a852a6ffe1c4f5318989bac97d578fd8af`, `2501` baris, `24` bab, `120` subbab, `120` brief)
  - **Cacat Struktural:** Seluruh 24 bab memakai pola kaku `5,5,5,...,5` subbab per bab; isi brief generik/templatik tanpa angka/contoh terverifikasi.
  - **Audit Konten:** Cakupan pra-kalkulus aljabar–geometri analitik–trigonometri pada umumnya **tepat sasaran** dan urutannya logis, **kecuali Bab 22 (*Pengantar Kurva Parametrik dan Koordinat Polar*)** yang wajib dibatasi ketat pada pemetaan koordinat dan eliminasi parameter aljabar (`0` garis singgung kalkulus, `0` panjang busur/luas polar yang menjadi milik `Buku 13`).
  - **Keputusan Rekonstruksi Nanti:** Pertahankan kerangka tematik inti aljabar–geometri–trigonometri, padatkan dari 24 menjadi **21 bab** yang tajam dengan variasi alami `5–7` subbab/bab (`121` subbab), dan injeksikan materi aljabar kuosien selisih, lokus fokus-direktriks irisan kerucut (`APEX5` `09_Conic_Sections.tex`), serta trigonometri radian analitik (`CLP1` `clp_highschool.tex`).

- **`Blueprint Buku 02.md`** (`SHA256: b2177581d210511c493778cfe61f83fcc2aa1c50944cd7aa16f7debb56839181`, `2293` baris, `22` bab, `110` subbab, `110` brief)
  - **Cacat Struktural & Konten Fatal:**
    1. Pola subbab kaku `5,5,...,5` dan banyak pengulangan bab pergeseran/pencerminan generik.
    2. **Kehilangan Topik Wajib Cakupan:** Catatan cakupan buku sendiri menjanjikan sifat elementer **fungsi eksponensial dan fungsi logaritmik sebagai fungsi**, tetapi **tidak satu pun dari 22 bab membahas eksponensial, basis alami $e$, logaritma, pendinginan Newton, model logistik, maupun fungsi invers trigonometri (siklometrik)**!
  - **Keputusan Rekonstruksi Nanti:** Pertahankan bab fondasi pemetaan, domain-range, komposisi, keterbalikan, fungsi sepotong-sepotong, dan fungsi rasional; ganti bab pengulangan transformasi generik dengan **20 bab** (`116` subbab, variasi `5–7`) yang memulihkan penuh perubahan beriringan (`Boelkins Prep`), lubang vs tiang ganda fungsi rasional, keluarga eksponensial & basis $e$, fungsi logaritma & skala logaritmik, model pendinginan Newton & logistik, serta fungsi sinusoidal & siklometrik.

- **`Blueprint Buku 03.md`** (`SHA256: c829421bfd3371f6310af08bd70d00f39b8d075f3eeffd1f026730f7b5bfcbf8`, `1773` baris, **`17` bab — MELANGGAR MINIMUM `18` BAB**, `85` subbab, `85` brief)
  - **Cacat Struktural & Konten Fatal:**
    1. Jumlah bab `17 < 18` (melanggar Pasal 8 Master Spec) dan seragam `5` subbab/bab.
    2. **Kontradiksi Cakupan Internal & Kebocoran ke Rumpun Lanjut:** Catatan cakupan Buku 03 menegaskan level **non-bukti analisis real**, namun **Bab 2 & Bab 4** berisi pembuktian formal $\varepsilon$-$\delta$ dan $\varepsilon$-$M$, **Bab 14** membocorkan kekonvergenan barisan monoton (`Buku 29`/`Buku 39`), dan **Bab 16** membocorkan kekontinuan seragam Heine–Cantor (`Buku 39`).
  - **Keputusan Rekonstruksi Nanti:** Pertahankan bab inti limit numerik-grafis, limit sepihak, aljabar limit, limit fungsi aljabar-trigonometri, Teorema Apit, asimtot, kekontinuan titik/selang, dan Teorema Nilai Antara (IVT); buang 4 bab analisis real formal dan bangun **19 bab** (`110` subbab, variasi `5–7`) yang memperkaya limit komposisi tak kontinu, asimtot miring rasional/akar, dan metode bagi dua (*bisection*) berbasis IVT.

- **`Blueprint Buku 04.md`** (`SHA256: ad5facd09a49110d6f11382bb4100744c28c4ea3eb00f70572ecdda99d129839`, `1773` baris, **`17` bab — MELANGGAR MINIMUM `18` BAB**, `85` subbab, `85` brief)
  - **Cacat Struktural & Konten Fatal:**
    1. Jumlah bab `17 < 18` dan seragam `5` subbab/bab.
    2. **Enam Bab Mencuri Materi Buku Lain di Rumpun 01:**
       - **Bab 7** (*Laju Berkaitan*) mencuri inti `Buku 05`;
       - **Bab 9, Bab 10, Bab 11** (*Diferensiasi Implisit, Invers, Logaritmik*) mencuri seluruh isi `Buku 07`;
       - **Bab 13 & Bab 15** (*Linearisasi/Diferensial & Teorema Rolle/MVT*) mencuri inti `Buku 08`!
  - **Keputusan Rekonstruksi Nanti:** Pertahankan definisi kuosien selisih, garis singgung, hubungan keterdiferensialan-kekontinuan, aturan dasar linearitas/hasil kali/hasil bagi, turunan elementer, Aturan Rantai, turunan tingkat tinggi, dan gerak lurus; pindahkan keenam bab curian ke pemilik sahnya (`Buku 05`, `Buku 07`, `Buku 08`), lalu bangun **20 bab** (`115` subbab, variasi `5–7`) yang mendalam pada satuan fisis & beda pusat, bukti geometris aturan hasil kali & trigonometri, patologi $x^2\sin(1/x)$, fungsi hiperbolik dasar, rumus Leibniz $D^n(uv)$, ekstraksi $f^{(n)}(0)$ via aljabar polinomial Jerison, dan kinematika 1D lengkap.

- **`Blueprint Buku 05.md`** (`SHA256: 157146d974002b7c9f26ccf4e144ceb3e98a8e5f86dfca914e1c8f75abbc86cd`, `145` baris, `20` bab, `100` subbab kerangka kosong, **`0` brief**)
  - **Cacat Struktural & Konten Fatal:**
    1. Kerangka kosong tanpa satu pun `**Brief:**` (`0/100`), seragam `5` subbab/bab.
    2. **Kehilangan 100% Laju Berkaitan (*Related Rates*):** Catatan cakupan Buku 05 secara eksplisit menugaskan *optimasi satu variabel dan laju berkaitan*, tetapi **0 dari 20 bab membahas laju berkaitan**!
    3. **Kebocoran Multivariabel & Komputasi:** **Bab 15, Bab 16, Bab 18** membocorkan optimasi dua peubah bebas, Pengali Lagrange (`Buku 18`), dan *gradient descent* multivariabel.
  - **Keputusan Rekonstruksi Nanti:** Pertahankan alur optimasi satu variabel tertutup, geometri, fisika optik, dan ekonomi marginal; buang bab multivariabel/Lagrange; pulihkan penuh blok **Laju Berkaitan (Bab 01–08)** diikuti **Optimasi Satu Variabel (Bab 09–21)** menjadi **21 bab** (`120` subbab penuh dengan `120` brief lengkap, variasi `5–7`).

- **`Blueprint Buku 06.md`** (`SHA256: 97dd13a2d89efdf1e4b7696b0a83a8b39b3cfef8c0bd0ab432811e4f021719ec`, `145` baris, `20` bab, `100` subbab kerangka kosong, **`0` brief**)
  - **Cacat Struktural & Konten Fatal:**
    1. Kerangka kosong (`0` brief), seragam `5` subbab/bab.
    2. **Bab 15** membocorkan analisis kurva implisit (`Buku 07`), dan beberapa bab awal mengulang mentah definisi limit asimtot `Buku 03`.
  - **Keputusan Rekonstruksi Nanti:** Pertahankan alur uji turunan pertama, kecekungan, titik belok, uji turunan kedua, dan protokol sketsa kurva; hapus kurva implisit; perkaya dengan rekonstruksi grafik $f$ dari $f'$ & $f''$, patologi titik kritis cusp/stasioner belok, serta **analisis keluarga fungsi berparameter** (`Boelkins Single` `sec-3-4-families.xml`) dalam **19 bab** (`111` subbab, variasi `5–7`).

- **`Blueprint Buku 07.md`** (`SHA256: d0dc410b869e2b0fb1d346e702dcda177c7e44b88b43777a074f274e958816d4`, `153` baris, `21` bab, `105` subbab kerangka kosong, **`0` brief**)
  - **Cacat Struktural & Konten Fatal:**
    1. Kerangka kosong (`0` brief), seragam `5` subbab/bab.
    2. **Kehilangan 100% Diferensiasi Logaritmik & Fungsi $u(x)^{v(x)}$:** Padahal judul buku sendiri adalah *Turunan Implisit, Logaritmik, dan Invers*!
    3. **Bab 16** membocorkan Teorema Fungsi Implisit dengan turunan parsial $\partial F/\partial x, \partial F/\partial y$ (`Buku 16`).
  - **Keputusan Rekonstruksi Nanti:** Pertahankan alur diferensiasi implisit orde-1/orde-2, kurva aljabar klasik, dan turunan fungsi invers elementer; buang turunan parsial; pulihkan penuh blok **Diferensiasi Logaritmik $\ln|f(x)|$ & Menara Eksponen $u(x)^{v(x)}$**, enam fungsi siklometrik + enam hiperbolik invers, serta studi kasus puncak *Ring on a String* dalam **19 bab** (`112` subbab, variasi `5–7`).

- **`Blueprint Buku 08.md`** (`SHA256: 6b3d0c5b1368fbe5a9b8ef0ac31e07e37d430d79c6c641458c3691dd75652c80`, `138` baris, `19` bab, `95` subbab kerangka kosong, **`0` brief**)
  - **Cacat Struktural & Konten Fatal:**
    1. Kerangka kosong (`0` brief), seragam `5` subbab/bab.
    2. **Kehilangan 100% Bentuk Tak Tentu & Aturan L'Hôpital:** Catatan cakupan Buku 08 secara eksplisit menugaskan Aturan L'Hôpital dan bentuk tak tentu di buku penutup Rumpun 01 ini, tetapi **0 bab membahasnya**!
    3. **Bab 15** membocorkan kekonvergenan deret Taylor tak hingga (`Buku 32`).
  - **Keputusan Rekonstruksi Nanti:** Pertahankan linearisasi, diferensial, perambatan galat, Teorema Rolle, MVT Lagrange & Cauchy, aproksimasi kuadratik lokal, dan Metode Newton; ganti bab deret tak hingga dengan blok tuntas **7 Bentuk Tak Tentu, Aturan L'Hôpital & Tiga Jebakan Fatalnya, serta Hierarki Pertumbuhan Asimtotik Fungsi** dalam **20 bab** (`118` subbab, variasi `5–7`).
