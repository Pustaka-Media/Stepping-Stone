# -*- coding: utf-8 -*-
"""cek_sendiri.py - penegak metrik kedalaman Q8 Auditor + aturan Pasal 4.

Dipakai: python3 cek_sendiri.py <spec.json> [nomor_buku]
Alasan keberadaan: validate.py hanya menegakkan keunikan PER FIELD dan tidak
menegakkan Q8. Auditor menetapkan (Q8, cara penegakan) bahwa pemeriksaan mandiri
Eksekutor adalah bagian dari definisi "lulus", dan (S-2) bahwa skrip ini permanen.

Keluaran: daftar temuan per kelas + baris ringkasan. Kode keluar 0 = bersih,
1 = ada temuan kelas WAJIB (memblokir), 2 = berkas tidak dapat dibaca.

Dipulihkan byte-per-byte dari konteks percakapan setelah sandbox di-re-clone
(2026-10-15) dan dipindahkan ke dalam repo sesuai aturan baru Operator.
"""
import json
import os
import re
import sys
from collections import defaultdict

LABELS = ("Tujuan", "Cakupan", "Kedalaman", "Istilah dan definisi", "Notasi",
          "Persamaan atau metode", "Asumsi dan batas", "Contoh penerapan",
          "Kesalahan umum", "Keterkaitan")

# --- ambang Q8 -------------------------------------------------------------
MIN_CHAR = 60                 # Q8 a: tiap field Brief
MIN_CHAR_KECUALI = ("Keterkaitan", "Persamaan atau metode")
MIN_CHAR_PERSAMAAN = 90       # Q8 b
MIN_BUTIR_KESALAHAN = 2       # Q8 c
MIN_LANGKAH_METODE = 3        # Q8 e
AMBANG_UNIK = 30              # Q8 h: keunikan per kalimat, >30 karakter
MIN_RUJUK = 2                 # Q8 i: 1 internal + 1 keluar

RELASI_MATH = re.compile(r"[=≤≥∈⊂≠]|\b[A-Za-z][A-Za-z0-9_]*\(")   # Q8b: relasi ATAU notasi fungsi
RELASI_HITUNG = re.compile(r"[=≤≥]")                              # Q8e final (i): tiga tanda relasi
RELASI_DEFINISI = re.compile(r"[=∈⊂]")                            # Q8e pengecualian subbab konseptual
FRASA_KONSEPTUAL = "subbab konseptual tanpa penurunan"
KANONIK_LANGKAH = ("pertama", "lalu", "kemudian", "selanjutnya", "substitusikan", "kalikan",
                   "bagilah", "kurangkan", "tambahkan", "faktorkan", "rasionalkan", "nyatakan",
                   "uraikan", "sederhanakan", "uji", "simpulkan")
MIN_LANGKAH = 3                                                   # Q8e final (ii)
KATA_KERJA_TURUNAN = ("substitusikan", "kalikan", "bagi", "faktorkan", "kuadratkan",
                      "kurangkan", "jumlahkan", "selesaikan", "sederhanakan", "ambil",
                      "pindahkan", "keluarkan", "samakan", "hilangkan", "coret",
                      "tukar", "hitung", "terapkan", "gunakan", "misalkan", "andaikan",
                      "ulis", "baca", "periksa", "bandingkan", "kalikan kedua ruas")
LARANGAN = (("LaTeX", re.compile(r"\$|\\frac|\\sqrt|\\theta|\\cdot|\\le\b|\\ge\b|\\neq")),
            ("pranala Markdown", re.compile(r"\[[^\]]*\]\([^)]*\)")),
            ("elipsis", re.compile(r"\.\.\.|…")))
RUJUK_INTERNAL = re.compile(r"Bab (\d+) buku ini|Subbab ([A-Z]) di bab ini")
RUJUK_MAJU = re.compile(r"Bab (\d+) buku ini")
RUJUK_SWA_SUB = re.compile(r"Subbab ([A-Z]) di bab ini")
RUJUK_LINTAS = re.compile(r"Buku (\d+) Bab (\d+)")
FRASA_R1 = "didefinisikan pada"
MAKS_RUJUK_MAJU = 3         # R1: maksimal tiga rujukan internal bernomor lebih besar per bab
RUJUK_KELUAR = re.compile(r"Buku (\d+) Bab (\d+)|berkas [A-Za-z]+ buku \d+|[A-Za-z]+ buku \d+ Bab \d+")
DELEGASI = re.compile(r"tidak dibahas di sini karena tuntas di:|tidak ada materi yang didelegasikan")

# --- empat periksa universal atas field `catatan` (amar A-12, laporan audit ronde 12 T2-3) ---
# Sebelum ronde 12 skrip ini tidak membaca field `catatan` sama sekali, sehingga 246 Catatan
# (B01 24 bab + 120 subbab, B03 17 + 85) tidak terperiksa mesin mana pun. Empat periksa di
# bawah memakai ambang dan larangan yang sama dengan Brief. Q8i SENGAJA tidak diteruskan ke
# Catatan: Q8i adalah aturan label `Keterkaitan`, dan meneruskannya akan menciptakan ambang
# baru yang bukan wewenang Eksekutor (putusan sadar Auditor di T2-3).
MIN_CHAR_CATATAN = 60
CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
DESIMAL_TITIK = re.compile(r"\d\.\d")
PRANALA = re.compile(r"\[[^\]]*\]\([^)]*\)")
LATEX = re.compile(r"\$|\\frac|\\sqrt|\\theta|\\cdot")
ELIPSIS = re.compile(r"\.\.\.|\u2026")

# --- Q8g: cakupan kelompok topik wajib oleh bab sintesis (amar A-12, T2-2) ---
# Daftarnya TIDAK dikarang: sidecar dibangun `bangun_topik_sintesis.py` dari
# `META[Cakupan]` spec ("Daftar kelompok konsep wajib buku ini"). Panduan tidak memuat
# daftar itu (diukur dengan grep), dan selisih alamat sumber tersebut sudah dilaporkan.
SIDECAR_TOPIK = "topik_sintesis_b{n:02d}.json"
MIN_KATA_TOPIK = 2          # kata kunci topik yang harus muncul di bab sintesis
KATA_HENTI = {"dengan", "untuk", "dalam", "pada", "dari", "yang", "dan", "atau", "serta",
              "sebagai", "adalah", "lewat", "atas", "bukan", "saja", "agar", "bila", "jika",
              "suatu", "sebuah", "satu", "dua", "tiga", "empat", "lima", "tanpa", "sampai",
              "setiap", "semua", "seluruh", "antara", "menuju", "kembali", "lalu", "kemudian"}


def kata_kunci(teks):
    """Kata bermakna (>=5 huruf, bukan kata henti) untuk laporan cakupan Q8g."""
    return {w for w in re.findall(r"[A-Za-z]{5,}", teks.lower()) if w not in KATA_HENTI}


def muat_topik(nomor_buku):
    """Sidecar topik wajib untuk satu buku; (None, alasan) bila tidak ada."""
    jalur = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         SIDECAR_TOPIK.format(n=nomor_buku))
    if not os.path.exists(jalur):
        return None, f"sidecar {os.path.basename(jalur)} tidak ada"
    with open(jalur, encoding="utf-8") as fh:
        return json.load(fh), None


def laporan_q8g(spec, nomor_buku=None):
    """Q8g sebagai DAFTAR CETAKAN, bukan vonis (kaidah K-2 menolak ambang leksikal).

    Mengembalikan (baris laporan, daftar topik yang tidak terliput). Baris laporan dicetak
    apa adanya dan TIDAK dihitung sebagai temuan, supaya angka `cek_sendiri.py` tetap dapat
    dibandingkan antar ronde; yang menjadi temuan hanya topik wajib yang tidak terliput.
    """
    baris, tidak_terliput = [], []
    buku_list = spec.get("books", [])
    if nomor_buku is not None:
        buku_list = [b for b in buku_list if b.get("number") == nomor_buku]
    for buku in buku_list:
        bn = buku.get("number")
        sidecar, alasan = muat_topik(bn)
        if sidecar is None:
            baris.append(f"B{bn}: Q8g TIDAK DIPERIKSA - {alasan}; "
                         f"jalankan `python3 bangun_topik_sintesis.py {bn}`")
            continue
        nb = sidecar.get("bab_sintesis")
        if not nb:
            baris.append(f"B{bn}: Q8g TIDAK BERLAKU - buku ini tidak punya bab berjudul "
                         f"'Sintesis...' (sidecar mencatat null, {sidecar.get('jumlah_topik')} topik terdaftar)")
            continue
        bab = next((b for b in buku.get("bab", []) if b.get("number") == nb), None)
        if bab is None:
            baris.append(f"B{bn}: Q8g TIDAK DIPERIKSA - bab sintesis {nb} tidak ada di spec")
            continue
        teks = [bab.get("title", ""), bab.get("catatan", "")]
        for sub in bab.get("subbab", []):
            teks += [sub.get("title", ""), sub.get("catatan", "")]
            teks += list(sub.get("brief", {}).values())
        kunci_korpus = kata_kunci(" ".join(teks))
        baris.append(f"B{bn} bab sintesis {nb} '{bab.get('title','')}' - sumber topik: "
                     f"{sidecar.get('bentuk_daftar')}")
        terliput = 0
        for tp in sidecar.get("topik", []):
            cocok = sorted(kata_kunci(tp["teks"]) & kunci_korpus)
            if len(cocok) >= MIN_KATA_TOPIK:
                terliput += 1
                baris.append(f"   topik {tp['nomor']:>2} TERLIPUT  ({len(cocok)} kata: "
                             f"{', '.join(cocok[:5])}) :: {tp['teks'][:70]}")
            else:
                baris.append(f"   topik {tp['nomor']:>2} TIDAK     ({len(cocok)} kata) "
                             f":: {tp['teks'][:70]}")
                tidak_terliput.append(f"B{bn}/{nb} topik {tp['nomor']} :: {tp['teks'][:80]}")
        baris.append(f"   cakupan: {terliput} dari {sidecar.get('jumlah_topik')} topik wajib "
                     f"terliput bab sintesis (daftar cetakan; penilaian akhir milik Auditor)")
    return baris, tidak_terliput


def kalimat(v):
    """Pecah nilai field menjadi kalimat/klausa untuk uji keunikan Q8 h."""
    for s in re.split(r"[;.]\s*", v):
        s = s.strip()
        if len(s) > AMBANG_UNIK:
            yield s


def periksa(spec, nomor_buku=None):
    temuan = defaultdict(list)
    unik = defaultdict(list)
    # Peta seluruh buku pada spec, dipakai uji R3: rujukan lintas buku harus menunjuk bab yang ada.
    peta_bab = {bb.get("number"): {x.get("number") for x in bb.get("bab", [])}
                for bb in spec.get("books", [])}
    buku_list = spec.get("books", [])
    if nomor_buku is not None:
        buku_list = [b for b in buku_list if b.get("number") == nomor_buku]

    for buku in buku_list:
        bn = buku.get("number")
        nomor_bab = {x.get("number") for x in buku.get("bab", [])}
        for bab in buku.get("bab", []):
            nb = bab.get("number")
            for w, v in (("fokus", bab.get("fokus", "")), ("capaian", bab.get("capaian", "")),
                         ("batas", bab.get("batas", "")), ("title", bab.get("title", ""))):
                for s in kalimat(v):
                    unik[s].append(f"B{bn}/{nb} {w}")
            # Indeks §5: fokus, capaian, dan batas wajib satu baris dan >=60 karakter.
            # Judul bab dan judul subbab dikecualikan karena judul memang frasa pendek.
            for w in ("fokus", "capaian", "batas"):
                v = bab.get(w, "")
                if len(v) < MIN_CHAR:
                    temuan[f"indeks {w} <{MIN_CHAR} karakter"].append(f"B{bn}/{nb} ({len(v)})")
            subs = bab.get("subbab", [])
            judul_e = None
            for i, sub in enumerate(subs):
                huruf = chr(65 + i)
                lokasi = f"B{bn}/{nb}{huruf}"
                for s in kalimat(sub.get("title", "")):
                    unik[s].append(f"{lokasi} title")
                brief = sub.get("brief", {})
                for L in LABELS:
                    v = brief.get(L, "")
                    if not v:
                        temuan["label kosong"].append(f"{lokasi} [{L}]")
                        continue
                    for nama, pola in LARANGAN:
                        if pola.search(v):
                            temuan[f"larangan {nama}"].append(f"{lokasi} [{L}]")
                    if "\n" in v:
                        temuan["lebih dari satu baris"].append(f"{lokasi} [{L}]")
                    # R3: rujukan lintas buku ke bab yang tidak ada pada buku tujuan
                    for m in RUJUK_LINTAS.finditer(v):
                        bm, cb = int(m.group(1)), int(m.group(2))
                        if bm in peta_bab and cb not in peta_bab[bm]:
                            temuan["R3 rujukan lintas buku ke bab yang tidak ada"].append(
                                f"{lokasi} [{L}] -> Buku {bm:02d} Bab {cb} (buku itu punya bab {min(peta_bab[bm])}-{max(peta_bab[bm])})")
                    for s in kalimat(v):
                        unik[s].append(f"{lokasi} [{L}]")

                    panjang = len(v)
                    if L == "Persamaan atau metode":
                        if panjang < MIN_CHAR_PERSAMAAN:
                            temuan["Q8b Persamaan <90 karakter"].append(f"{lokasi} ({panjang})")
                        if not RELASI_MATH.search(v):
                            temuan["Q8b tanpa relasi matematis"].append(lokasi)
                        # Q8e final (putusan F-7): patuh bila (i) >=3 tanda relasi =,<=,>=
                        # ATAU (ii) >=3 penanda langkah kanonik. Subbab konseptual dikecualikan
                        # bila Istilah dan definisi >=90 karakter, memuat =, masuk-himpunan atau
                        # himpunan-bagian, dan Kedalaman menyebut frasa pengecualian resmi.
                        ked = brief.get("Kedalaman", "")
                        if FRASA_KONSEPTUAL in ked:
                            idef = brief.get("Istilah dan definisi", "")
                            if len(idef) < MIN_CHAR_PERSAMAAN or not RELASI_DEFINISI.search(idef):
                                temuan["Q8e pengecualian konseptual tidak sah"].append(
                                    f"{lokasi} (Istilah {len(idef)} karakter)")
                        else:
                            nrel = len(RELASI_HITUNG.findall(v))
                            nlang = sum(v.lower().count(k) for k in KANONIK_LANGKAH)
                            if nrel < MIN_LANGKAH and nlang < MIN_LANGKAH:
                                temuan["Q8e final: relasi <3 dan penanda langkah <3"].append(
                                    f"{lokasi} (relasi={nrel}, langkah={nlang})")
                    elif L not in MIN_CHAR_KECUALI:
                        if panjang < MIN_CHAR:
                            temuan[f"Q8a field <{MIN_CHAR} karakter"].append(f"{lokasi} [{L}] ({panjang})")

                    if L == "Kesalahan umum":
                        butir = [x.strip() for x in v.split(";") if x.strip()]
                        if len(butir) < MIN_BUTIR_KESALAHAN:
                            temuan["Q8c butir Kesalahan umum <2"].append(f"{lokasi} ({len(butir)})")
                    if L == "Contoh penerapan":
                        angka = re.findall(r"\d", v)
                        if len(angka) < 2:
                            temuan["Q8d contoh berangka kurang"].append(lokasi)
                        if not re.search(r"domain|untuk|dengan syarat|berlaku|pada selang|pada interval", v.lower()):
                            temuan["Q8k contoh tanpa domain keberlakuan"].append(lokasi)
                    if L == "Asumsi dan batas" and not DELEGASI.search(v):
                        temuan["Q8j tanpa kalimat delegasi"].append(lokasi)
                    if L == "Keterkaitan":
                        if panjang < MIN_CHAR:
                            temuan[f"Q8a Keterkaitan <{MIN_CHAR} karakter"].append(f"{lokasi} ({panjang})")
                        internal = [m for m in RUJUK_INTERNAL.finditer(v)]
                        sah = [m for m in internal
                               if (m.group(1) and int(m.group(1)) != nb and int(m.group(1)) in nomor_bab)
                               or (m.group(2) and m.group(2) != huruf)]
                        keluar = RUJUK_KELUAR.findall(v)
                        if len(sah) + (1 if keluar else 0) < MIN_RUJUK:
                            temuan["Q8i rujukan <2 (internal+keluar)"].append(
                                f"{lokasi} internal={len(sah)} keluar={len(keluar)}")
                        if not sah:
                            temuan["Q8i tanpa rujukan internal sah"].append(lokasi)
                        if not keluar:
                            temuan["Q8i tanpa rujukan keluar"].append(lokasi)
                # Q8 f: subbab E = kasus batas berobjek spesifik, unik antarbab
                if huruf == "E":
                    judul_e = sub.get("title", "")
                    if not judul_e.lower().startswith("kasus batas"):
                        temuan["Q8f subbab E bukan kasus batas"].append(f"{lokasi}: {judul_e}")
            # Empat periksa universal atas `catatan` (amar A-12). Kekosongan Catatan tidak
            # diperiksa di sini: itu WARN milik validate.py pada masa migrasi layout.
            daftar_catatan = [(f"B{bn}/{nb} [catatan bab]", bab.get("catatan", ""), None)]
            for i_cat, sub_cat in enumerate(subs):
                daftar_catatan.append((f"B{bn}/{nb}{chr(65 + i_cat)} [catatan subbab]",
                                       sub_cat.get("catatan", ""), chr(65 + i_cat)))
            for lokasi_c, nilai_c, huruf_c in daftar_catatan:
                if not nilai_c or not nilai_c.strip():
                    continue
                if len(nilai_c.strip()) < MIN_CHAR_CATATAN:
                    temuan[f"catatan <{MIN_CHAR_CATATAN} karakter"].append(
                        f"{lokasi_c} ({len(nilai_c.strip())})")
                if "\n" in nilai_c:
                    temuan["catatan lebih dari satu baris"].append(lokasi_c)
                for nama_c, pola_c in (("elipsis", ELIPSIS), ("LaTeX", LATEX),
                                       ("pranala Markdown", PRANALA), ("CJK", CJK),
                                       ("desimal bertitik", DESIMAL_TITIK)):
                    if pola_c.search(nilai_c):
                        temuan[f"catatan fragmen terlarang {nama_c}"].append(lokasi_c)
                for m in RUJUK_MAJU.finditer(nilai_c):
                    if int(m.group(1)) == nb:
                        temuan["catatan swa-rujuk ke bab sendiri"].append(lokasi_c)
                for m in RUJUK_SWA_SUB.finditer(nilai_c):
                    if huruf_c is not None and m.group(1) == huruf_c:
                        temuan["catatan swa-rujuk ke subbab sendiri"].append(lokasi_c)

            # R1: arah rujukan internal. N wajib lebih kecil dari nomor bab, kecuali maksimal
            # tiga per bab dan wajib memakai frasa "didefinisikan pada".
            # Sejak amar A-12 teks `catatan` ikut dipindai, supaya kuota R1 tidak dapat
            # diselundupkan lewat Catatan (sebelumnya Catatan buta terhadap R1).
            teks_bab = [bab.get(f, "") for f in ("title", "fokus", "capaian", "batas", "catatan")]
            for sub in subs:
                teks_bab.append(sub.get("title", ""))
                teks_bab.append(sub.get("catatan", ""))
                teks_bab.extend(sub.get("brief", {}).values())
            maju = []
            for v in teks_bab:
                for m in RUJUK_MAJU.finditer(v):
                    if int(m.group(1)) > nb:
                        maju.append((int(m.group(1)), v[max(0, m.start() - 70):m.end() + 25]))
            if len(maju) > MAKS_RUJUK_MAJU:
                temuan["R1 rujukan internal maju melebihi tiga per bab"].append(
                    f"B{bn}/{nb} ({len(maju)} rujukan maju)")
            for n_maju, konteks in maju:
                if FRASA_R1 not in konteks:
                    temuan["R1 rujukan maju tanpa frasa 'didefinisikan pada'"].append(
                        f"B{bn}/{nb} -> Bab {n_maju} | ...{konteks.strip()[:90]}")
            if judul_e:
                kunci = judul_e.lower().replace("kasus batas:", "").strip()
                unik[f"E::{kunci}"].append(f"B{bn}/{nb}")

    # Q8g: topik wajib yang tidak terliput bab sintesis menjadi temuan (tidak memblokir);
    # laporan cakupan lengkapnya dicetak terpisah oleh utama() dan tidak dihitung di sini.
    _, tidak_terliput = laporan_q8g(spec, nomor_buku)
    for butir in tidak_terliput:
        temuan["Q8g topik wajib tidak terliput bab sintesis"].append(butir)

    dup = {k: v for k, v in unik.items() if len(v) > 1 and not k.startswith("E::")}
    dup_e = {k: v for k, v in unik.items() if len(v) > 1 and k.startswith("E::")}
    for k, v in dup.items():
        temuan["Q8h kalimat duplikat >30 karakter"].append(f"{v} :: {k[:70]}")
    for k, v in dup_e.items():
        temuan["Q8f topik subbab E dipakai dua bab"].append(f"{v} :: {k[:70]}")
    return temuan


MEMBLOKIR = ("label kosong", "larangan", "lebih dari satu baris", "Q8h", "Q8f topik", "R1", "R3",
           "catatan")   # "catatan" ditambah amar A-12: empat periksa universal atas Catatan


def utama():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    try:
        spec = json.load(open(sys.argv[1], encoding="utf-8"))
    except OSError as e:
        print("gagal membaca spec:", e)
        return 2
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else None
    temuan = periksa(spec, nb)
    total = 0
    for kelas in sorted(temuan):
        items = temuan[kelas]
        total += len(items)
        penanda = "BLOKIR" if any(kelas.startswith(m) for m in MEMBLOKIR) else "catatan"
        print(f"[{penanda}] {kelas}: {len(items)}")
        batas_cetak = len(items) if kelas.startswith("Q8g") else 6
        for it in items[:batas_cetak]:
            print(f"    - {it}")
        if len(items) > batas_cetak:
            print(f"    ... dan {len(items) - batas_cetak} lainnya")
    baris_q8g, _ = laporan_q8g(spec, nb)
    if baris_q8g:
        print("-" * 70)
        print("LAPORAN Q8g (daftar cetakan, TIDAK dihitung sebagai temuan):")
        for b in baris_q8g:
            print(b)
    blokir = sum(len(v) for k, v in temuan.items() if any(k.startswith(m) for m in MEMBLOKIR))
    print(f"Ringkasan cek_sendiri: {total} temuan, {blokir} memblokir")
    return 1 if blokir else 0


if __name__ == "__main__":
    sys.exit(utama())
