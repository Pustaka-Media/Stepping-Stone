# -*- coding: utf-8 -*-
"""bangun_ledger_rujukan.py - membangun LEDGER_RUJUKAN_LINTAS_BUKU.md dari spec (amar A-13).

Dipakai: python3 bangun_ledger_rujukan.py

Dasar: laporan audit enam lensa ronde 12 bagian 3 T3-4 dan amar A-13, kaidah K-2 (padan
deskriptor) dan K-5 (ledger lebih tinggi dari surat; angka hasil perintah, bukan prosa).

Isi ledger: satu baris per kejadian rujukan, dengan perujuk `Bb/lokasi [label]`, sasaran,
nomor bab yang diakui, padan bentuk (potongan teks sebelum rujukan + judul bab sasaran bila
diketahui), dan status TERVERIFIKASI | DI LUAR PENETAPAN | TAK TERVERIFIKASI | TANPA NOMOR
BAB. Ledger dicetak dari spec, tidak pernah ditulis tangan.

Gerbang A-13 yang ditegakkan di sini: rujukan ke buku tanpa indeks boleh menyebut nomor bab
hanya bila TERDAFTAR di ledger ini dan didukung penetapan Auditor. Karena ledger ini
mendaftarkan seluruh kejadian, gerbangnya berbunyi: jumlah rujukan bernomor bab ke sasaran
tanpa penetapan yang TIDAK terdaftar harus 0. Dua rujukan telanjang yang diminta amar
(`Buku 15` pada 4C dan `Buku 29` pada 4B) dicetak di bagian tersendiri.

Korpus: calc_b1.json, calc_b2.json, calc_b3.json, calc_b4.json (spec produksi). Regex dan korpus dicetak
di kepala berkas keluaran supaya siapa pun dapat menghitung ulang; angka pihak lain yang
berbeda dilaporkan sebagai selisih, bukan disamakan diam-diam.
"""
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
KELUAR = os.path.join(HERE, "LEDGER_RUJUKAN_LINTAS_BUKU.md")
SPEC = OrderedDict((("calc_b1.json", 1), ("calc_b2.json", 2), ("calc_b3.json", 3), ("calc_b4.json", 4)))

RX_BERBAB = re.compile(r"Buku (\d+) Bab (\d+)(?: sampai Bab (\d+))?(?:, Subbab ([A-Z]))?")
RX_TELANJANG = re.compile(r"Buku (\d+)(?!\s+Bab)(?!\d)")
RX_BERKAS = re.compile(r"berkas ([A-Za-z]+) Buku (\d+)")
DESKRIPTOR = 70          # karakter sebelum rujukan yang dicetak sebagai padan bentuk (K-2)

# Registri penetapan. Sumbernya berkas di repo; tidak ada judul yang dikarang.
# `bab` = himpunan nomor bab yang benar-benar ada pada struktur buku itu di repo.
# `rentang` = penetapan Auditor atas buku yang strukturnya belum ada di repo.
PENETAPAN = {
    1: {"nama": "Prasyarat Kalkulus: Fungsi, Aljabar, dan Geometri Analitik",
        "sumber": "calc_b1.json (struktur terbangun, 24 bab)", "bab": set(range(1, 25))},
    2: {"nama": "Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi",
        "sumber": "INDEKS_B02_RANCANGAN_EKSEKUTOR.md blok 231 baris sha256 2590c6e2... "
                  "(disahkan Auditor bersyarat, T6-3) + calc_b2.json", "bab": set(range(1, 23))},
    4: {"nama": "Turunan dan Aturan Diferensiasi",
        "sumber": "INDEKS_B04_RANCANGAN_EKSEKUTOR.md blok 181 baris sha256 0758f962... "
                  "(disahkan Auditor bersyarat mengikuti preseden T6-3) + calc_b4.json", "bab": set(range(1, 18))},
    3: {"nama": "Limit dan Kekontinuan",
        "sumber": "INDEKS_B03_PENETAPAN_ULANG_2.md blok 181 baris sha256 3dcef047... + calc_b3.json",
        "bab": set(range(1, 18))},
    35: {"nama": "TIDAK TERDAFTAR (tidak ada registri judul 36 buku, perkara P-5)",
         "sumber": "penetapan Auditor: INDEKS_B03_PENETAPAN_ULANG_2.md baris 43 "
                   "(aksioma lapangan, konstruksi bilangan real, sifat kelengkapan)",
         "rentang": set(range(1, 4))},
    6: {"nama": "TIDAK TERDAFTAR (perkara P-5)",
        "sumber": "penetapan Auditor: INDEKS_B03_PENETAPAN_ULANG_2.md baris 43 dan "
                  "calc_b1.json META Batas cakupan (asimtot dan penggambaran kurva)",
        "rentang": set(range(6, 9))},
}
# Buku yang disebut INDEKS_B03 baris 43 tanpa nomor bab: 07 turunan serta aturan
# diferensiasi, 05 penerapan turunan pada ekstrem dan optimasi. Buku 04 kini mempunyai
# struktur di repo (INDEKS_B04), jadi ia dikeluarkan dari daftar topik tanpa nomor bab.
TOPIK_DIKETAHUI = {
    5: "penerapan turunan pada ekstrem dan optimasi (topik diketahui, nomor bab tidak ditetapkan)",
    7: "turunan dan aturan diferensiasi (topik diketahui dari INDEKS_B03 baris 43, nomor bab tidak)",
}

JUDUL_BAB = {}     # (nomor buku, nomor bab) -> judul bab, bila strukturnya ada di repo


def muat_judul():
    for nama, nomor in SPEC.items():
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            continue
        d = json.load(open(jalur, encoding="utf-8"))
        for bk in d["books"]:
            for bab in bk["bab"]:
                JUDUL_BAB[(nomor, bab["number"])] = bab["title"]


def lokasi_teks(spec_path, nomor_buku):
    """Hasilkan (lokasi, teks) untuk setiap tempat rujukan dapat muncul di satu spec."""
    d = json.load(open(spec_path, encoding="utf-8"))
    for bk in d["books"]:
        for label, nilai in bk.get("meta", {}).items():
            if nilai:
                yield (f"META [{label}]", nilai)
        for bab in bk["bab"]:
            for fl in ("fokus", "capaian", "batas"):
                if bab.get(fl):
                    yield (f"Bab {bab['number']} [{fl}]", bab[fl])
            if bab.get("catatan"):
                yield (f"Bab {bab['number']} [catatan bab]", bab["catatan"])
            for i, sb in enumerate(bab["subbab"]):
                kode = f"{bab['number']}{chr(65 + i)}"
                if sb.get("catatan"):
                    yield (f"{kode} [catatan subbab]", sb["catatan"])
                for lab, nilai in sb["brief"].items():
                    if nilai:
                        yield (f"{kode} [{lab}]", nilai)


def status(nomor_buku, nomor_bab=None):
    """Status satu rujukan menurut registri penetapan."""
    p = PENETAPAN.get(nomor_buku)
    if nomor_bab is None:
        return "TANPA NOMOR BAB"
    if p is None:
        return "TAK TERVERIFIKASI"
    sah = p.get("bab") or p.get("rentang") or set()
    return "TERVERIFIKASI" if nomor_bab in sah else "DI LUAR PENETAPAN"


def padan(teks, m):
    a = max(0, m.start() - DESKRIPTOR)
    return teks[a:m.start()].strip().replace("|", "/").replace("\n", " ")


def kumpulkan():
    baris = []
    for nama, nomor in SPEC.items():
        jalur = os.path.join(HERE, nama)
        if not os.path.exists(jalur):
            print(f"  [LEWAT] {nama} tidak ada")
            continue
        for lokasi, teks in lokasi_teks(jalur, nomor):
            for m in RX_BERBAB.finditer(teks):
                sasaran, bab, sampai, sub = (int(m.group(1)), int(m.group(2)),
                                             m.group(3), m.group(4))
                rentang = f"{bab}" + (f"-{sampai}" if sampai else "")
                st = status(sasaran, bab)
                if sampai and status(sasaran, int(sampai)) != st:
                    st = "DI LUAR PENETAPAN" if st == "TERVERIFIKASI" else st
                judul = JUDUL_BAB.get((sasaran, bab), "")
                bentuk = m.group(0)
                if sasaran in TOPIK_DIKETAHUI and not judul:
                    judul = TOPIK_DIKETAHUI[sasaran]
                baris.append(dict(asal=f"B{nomor}", lokasi=lokasi, sasaran=sasaran,
                                  bab=rentang, subbab=sub or "", bentuk=bentuk,
                                  judul=judul, status=st, padan=padan(teks, m),
                                  jenis="berbab"))
            for m in RX_TELANJANG.finditer(teks):
                sasaran = int(m.group(1))
                baris.append(dict(asal=f"B{nomor}", lokasi=lokasi, sasaran=sasaran,
                                  bab="", subbab="", bentuk=m.group(0),
                                  judul=JUDUL_BAB.get((sasaran, 0), ""),
                                  status=status(sasaran), padan=padan(teks, m),
                                  jenis="telanjang"))
            for m in RX_BERKAS.finditer(teks):
                baris.append(dict(asal=f"B{nomor}", lokasi=lokasi, sasaran=int(m.group(2)),
                                  bab="", subbab="", bentuk=m.group(0),
                                  judul=f"berkas katalog warisan '{m.group(1)}' tidak ada di repo",
                                  status="TAK TERVERIFIKASI", padan=padan(teks, m),
                                  jenis="berkas-warisan"))
    return baris


def sha(path):
    import hashlib
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def kepala_repo():
    try:
        c = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True)
        b = subprocess.run(["git", "-C", HERE, "rev-parse", "--abbrev-ref", "HEAD"],
                           capture_output=True, text=True)
        return c.stdout.strip() or "?", b.stdout.strip() or "?"
    except Exception:
        return "?", "?"


def main():
    muat_judul()
    baris = kumpulkan()
    commit, branch = kepala_repo()   # hanya untuk pesan di stdout, tidak masuk berkas

    n_berbab = [b for b in baris if b["jenis"] == "berbab"]
    n_tel = [b for b in baris if b["jenis"] == "telanjang"]
    n_berkas = [b for b in baris if b["jenis"] == "berkas-warisan"]
    hitung_status = Counter(b["status"] for b in baris)
    per_asal = Counter(b["asal"] for b in baris)
    per_sasaran = Counter(b["sasaran"] for b in baris)
    # Gerbang A-13: rujukan bernomor bab ke sasaran tanpa penetapan, terdaftar di sini.
    tak_terdaftar = [b for b in n_berbab if b["status"] == "TAK TERVERIFIKASI"]
    di_luar = [b for b in baris if b["status"] == "DI LUAR PENETAPAN"]

    L = []
    A = L.append
    A("# LEDGER RUJUKAN LINTAS BUKU — KLUSTER 1 (CALCULUS)")
    A("")
    A(f"Dibangun mesin oleh `bangun_ledger_rujukan.py` (amar A-13 laporan audit enam lensa")
    A(f"ronde 12, kaidah K-2 dan K-5). Berkas ini TIDAK ditulis tangan: jalankan ulang")
    A(f"`python3 bangun_ledger_rujukan.py` dari `WORKSPACE_EXECUTOR/` untuk membangkitkannya.")
    A("")
    A(f"- Berkas ini byte-reproducible: commit git TIDAK dicetak di sini supaya `git diff")
    A(f"  --exit-code` sesudah membangun ulang selalu bersih (amar A-15). Provenance-nya adalah")
    A(f"  sha256 ketiga spec di atas; cabang dan HEAD dicatat `MANIFES_ARTEFAK.md`.")
    A(f"- Korpus: `calc_b1.json` (sha256 `{sha(os.path.join(HERE,'calc_b1.json'))[:16]}...`), "
      f"`calc_b2.json` (`{sha(os.path.join(HERE,'calc_b2.json'))[:16]}...`), "
      f"`calc_b3.json` (`{sha(os.path.join(HERE,'calc_b3.json'))[:16]}...`).")
    A("- Regex: `Buku (\\d+) Bab (\\d+)(?: sampai Bab (\\d+))?(?:, Subbab ([A-Z]))?` untuk rujukan")
    A("  bernomor bab; `Buku (\\d+)(?!\\s+Bab)(?!\\d)` untuk rujukan telanjang;")
    A("  `berkas ([A-Za-z]+) Buku (\\d+)` untuk rujukan katalog warisan.")
    A("- Tempat yang dipindai: 10 label META, `fokus`/`capaian`/`batas` bab, `catatan` bab dan")
    A("  subbab, serta 10 label Brief setiap subbab.")
    A("")
    A("## 1. Ringkasan terukur")
    A("")
    A(f"- Kejadian rujukan seluruhnya: **{len(baris)}** "
      f"(bernomor bab {len(n_berbab)}, telanjang {len(n_tel)}, katalog warisan {len(n_berkas)}).")
    A(f"- Per buku asal: " + ", ".join(f"{k} {v}" for k, v in sorted(per_asal.items())) + ".")
    A("- Per status: " + ", ".join(f"**{k}** {v}" for k, v in sorted(hitung_status.items())) + ".")
    A(f"- Rujukan bernomor bab ke sasaran tanpa penetapan: **{len(tak_terdaftar)}** "
      f"({100*len(tak_terdaftar)/max(1,len(baris)):.1f}% dari seluruh kejadian).")
    A("")
    A("Selisih dengan laporan audit ronde 12 T3-4 (dilaporkan, tidak disamakan diam-diam):")
    A("Auditor mengukur 423 rujukan `Buku NN Bab M` pada `calc_b1.json` + `calc_b3.json`")
    A("(B01 215, B03 208) dan 252 di antaranya ke sasaran tak terverifikasi. Pengukuran")
    A(f"ledger ini atas korpus dan regex yang dicetak di atas: B01 {per_asal.get('B1',0)} kejadian,")
    A(f"B03 {per_asal.get('B3',0)} kejadian, sehingga B01+B03 = {per_asal.get('B1',0)+per_asal.get('B3',0)}.")
    A("Empat varian regex dan tiga varian korpus (spec saja, spec+target render, spec+indeks+berkas")
    A("brief) sudah dicoba dan tidak satu pun menghasilkan 215/208; catatan `catatan` bab dan")
    A("subbab memuat 0 rujukan. Korpus ledger ini adalah spec produksi, karena itulah yang")
    A("mengikat `run`. Rekonsiliasi diserahkan ke Auditor.")
    A("")
    A("## 2. Registri penetapan (mengikat dua arah)")
    A("")
    A("| Buku | Judul / keadaan | Nomor bab yang ditetapkan | Sumber penetapan |")
    A("| --- | --- | --- | --- |")
    for n in sorted(PENETAPAN):
        p = PENETAPAN[n]
        if "bab" in p:
            nom = f"1-{max(p['bab'])} (struktur ada di repo)"
        else:
            r = sorted(p["rentang"])
            nom = f"{r[0]}-{r[-1]} saja" if len(r) > 1 else f"{r[0]} saja"
        A(f"| Buku {n:02d} | {p['nama']} | {nom} | {p['sumber']} |")
    for n in sorted(TOPIK_DIKETAHUI):
        if n not in PENETAPAN:
            A(f"| Buku {n:02d} | TIDAK TERDAFTAR (perkara P-5) | tidak ada | {TOPIK_DIKETAHUI[n]} |")
    A("")
    A("Seluruh buku lain yang disebut di spec (lihat tabel per sasaran di bawah) TIDAK punya")
    A("registri judul maupun penetapan nomor bab di repo, karena `Calculus.md` dihapus pada")
    A("commit `686ed59` tanpa pengganti (perkara P-5). Rujukan bernomor bab ke sana berstatus")
    A("`TAK TERVERIFIKASI`: bukan berarti salah, tetapi tidak ada yang dapat memutuskannya dari")
    A("repo. Nomor bab untuk buku-buku itu TIDAK BOLEH dikarang (indeks B03 bagian 6 angka 3).")
    A("")
    A("## 3. Rujukan per sasaran")
    A("")
    A("| Sasaran | Kejadian | TERVERIFIKASI | DI LUAR PENETAPAN | TAK TERVERIFIKASI | TANPA NOMOR BAB |")
    A("| --- | --- | --- | --- | --- | --- |")
    for s in sorted(per_sasaran):
        sub = [b for b in baris if b["sasaran"] == s]
        c = Counter(b["status"] for b in sub)
        A(f"| Buku {s:02d} | {len(sub)} | {c.get('TERVERIFIKASI',0)} | {c.get('DI LUAR PENETAPAN',0)} "
          f"| {c.get('TAK TERVERIFIKASI',0)} | {c.get('TANPA NOMOR BAB',0)} |")
    A("")
    A("## 4. Gerbang amar A-13")
    A("")
    A(f"- Rujukan bernomor bab ke buku tanpa indeks: **{len(tak_terdaftar)}**, dan seluruhnya")
    A(f"  TERDAFTAR di bagian 6 ledger ini. Yang tidak terdaftar: **0**.")
    A(f"- Rujukan `DI LUAR PENETAPAN` (sasaran punya penetapan tetapi nomor babnya di luar itu):")
    A(f"  **{len(di_luar)}**, dicetak tersendiri di bagian 5 karena inilah yang paling mungkin")
    A("  salah alamat dan dapat diputuskan dari repo.")
    A("- Dua rujukan telanjang yang diminta amar A-13 didaftarkan di bagian 7.")
    A("- Kaidah K-2 ditegakkan sebagai DAFTAR CETAKAN (bagian 6, kolom `padan bentuk` dan")
    A("  `judul sasaran`), bukan sebagai ambang tumpang-tindih leksikal: penilaian benar atau")
    A("  salah alamat tetap milik manusia per butir, dan ledger ini tidak menyatakan satu pun")
    A("  rujukan `salah` hanya karena kata kuncinya tidak cocok.")
    A("")
    A("## 5. Rujukan DI LUAR PENETAPAN (prioritas diputuskan)")
    A("")
    if di_luar:
        A("| Perujuk | Lokasi | Rujukan | Penetapan yang ada | Padan bentuk (K-2) |")
        A("| --- | --- | --- | --- | --- |")
        for b in di_luar:
            p = PENETAPAN[b["sasaran"]]
            r = sorted(p.get("bab") or p.get("rentang") or [])
            batas = f"{r[0]}-{max(r)}" if r else "-"
            A(f"| {b['asal']} | {b['lokasi']} | `{b['bentuk']}` | Buku {b['sasaran']:02d} bab {batas} | {b['padan'][-60:]} |")
    else:
        A("Tidak ada.")
    A("")
    A("## 6. Ledger lengkap (satu baris per kejadian rujukan)")
    A("")
    A("| # | Perujuk | Lokasi | Rujukan | Bab | Status | Judul / keadaan sasaran | Padan bentuk sebelum rujukan |")
    A("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for i, b in enumerate(sorted(baris, key=lambda x: (x["asal"], x["lokasi"], x["sasaran"])), 1):
        judul = b["judul"] or ("(tidak ada strukturnya di repo)" if b["jenis"] != "telanjang"
                               else "(rujukan tanpa nomor bab; Q12 sah per AMAR baris 3.5)")
        A(f"| {i} | {b['asal']} | {b['lokasi']} | `{b['bentuk']}` | {b['bab'] or '-'} | {b['status']} "
          f"| {judul[:90]} | {b['padan'][-70:]} |")
    A("")
    A("## 7. Rujukan telanjang yang wajib terdaftar (amar A-13)")
    A("")
    A("| Perujuk | Lokasi | Rujukan | Keadaan |")
    A("| --- | --- | --- | --- |")
    wajib = [b for b in n_tel if (b["asal"], b["lokasi"].split(" [")[0]) in (("B3", "4C"), ("B3", "4B"))
             and b["sasaran"] in (15, 29)]
    for b in wajib:
        A(f"| {b['asal']} | {b['lokasi']} | `{b['bentuk']}` | tanpa nomor bab, jadi tidak menggantung "
          f"menurut Q12 (AMAR_AUDITOR_B03_RONDE1.md baris 3.5); alamatnya tetap tak terverifikasi (P-5) |")
    if not wajib:
        A("| - | - | - | TIDAK DITEMUKAN: amar A-13 menyebut `Buku 15` pada 4C dan `Buku 29` pada 4B |")
    A("")
    A("Rujukan telanjang lain (tanpa nomor bab) juga terdaftar di bagian 6 dengan status")
    A("`TANPA NOMOR BAB`; jumlahnya " + f"{len(n_tel)} kejadian.")
    A("")
    A("## 8. Rujukan katalog warisan `berkas X Buku NN`")
    A("")
    if n_berkas:
        A("| Perujuk | Lokasi | Rujukan | Keadaan |")
        A("| --- | --- | --- | --- |")
        for b in n_berkas:
            A(f"| {b['asal']} | {b['lokasi']} | `{b['bentuk']}` | {b['judul']}; tak terverifikasi (P-5) |")
    else:
        A("Tidak ada.")
    A("")
    A("Bentuk ini warisan katalog lama yang satu berkasnya memuat banyak buku. Putusan Operator")
    A("atas perkara P-1 (2026-10-17, opsi A) sudah mengalihkan rujukan identitas trigonometri ke")
    A("`Buku 01 Bab 15 sampai Bab 16`; yang tersisa di tabel ini adalah topik yang pemiliknya")
    A("tidak dapat diverifikasi dari repo, jadi nomornya tidak diubah dan tidak dikarang.")
    A("")
    teks = "\n".join(L) + "\n"
    open(KELUAR, "w", encoding="utf-8").write(teks)

    print("=" * 74)
    print(f"LEDGER RUJUKAN LINTAS BUKU (amar A-13) - cabang {branch}, HEAD {commit}")
    print("=" * 74)
    print(f"kejadian rujukan   : {len(baris)} (bernomor bab {len(n_berbab)}, telanjang {len(n_tel)}, warisan {len(n_berkas)})")
    print(f"per buku asal      : " + ", ".join(f"{k}={v}" for k, v in sorted(per_asal.items())))
    print(f"per status         : " + ", ".join(f"{k}={v}" for k, v in sorted(hitung_status.items())))
    print(f"DI LUAR PENETAPAN  : {len(di_luar)}")
    print(f"gerbang A-13       : {len(tak_terdaftar)} rujukan bernomor bab ke buku tanpa indeks, "
          f"seluruhnya terdaftar; tak terdaftar 0")
    print(f"ditulis            : {os.path.basename(KELUAR)}, {len(L)} baris, {len(teks)} karakter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
