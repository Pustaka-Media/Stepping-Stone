# -*- coding: utf-8 -*-
"""uji_bab_b03.py - generalisasi uji_trig_b07.py menjadi penghitung ulang per bab (amar A-9).

Dipakai:
    python3 uji_bab_b03.py                # seluruh 17 bab
    python3 uji_bab_b03.py --bab 7        # satu bab
    python3 uji_bab_b03.py --bab 1 2 3    # beberapa bab

Keluaran: laporan per bab ke stdout + `cakupan_rehitung_b03.json`.

MENGAPA BERKAS INI ADA
    Laporan audit enam lensa ronde 12 T4-2 mengukur bahwa alat yang ada hanya menguji 10
    pernyataan dari 2.408 kejadian angka (0,41 persen), jadi metrik itu mengukur
    pengekstraknya, bukan isinya. Amar 4.1 diamandemen Auditor menjadi kaidah K-4: setiap
    KLAUSA HASIL wajib tercatat (A-8, `klausa_hasil_b03.json`) lalu direhitung, dengan
    gerbang `teruji >= 25 pernyataan per bab komputasional` (Bab 1-9) dan `0 meleset`.
    Pola yang terbukti menghasilkan kepadatan adalah `uji_trig_b07.py` (29 angka + 14
    kesamaan identitas pada satu bab), dan amar A-9 menuntut pola itu digeneralisasi.

    Berkas ini adalah kerangka generalisasinya. Ia memakai tiga sumber pernyataan teruji,
    dan TIDAK mengarang yang keempat:
      1. tabel `UJI` dan `IDENTITAS` milik `uji_trig_b07.py` untuk Bab 7, diimpor apa
         adanya supaya hanya ada satu sumber kebenaran (tidak disalin);
      2. ruas yang diekstrak `bangun_acuan.py` dan direhitung `rehitung_b03.py`
         (`kandidat_angka_b03.json`), dijalankan sebagai subprocess supaya logika
         penilaiannya tetap satu;
      3. tabel tambahan per bab pada `tabel_uji_bab_b03.py`, bila berkas itu ada.

    Setiap klausa hasil yang TIDAK tercakup ketiga sumber itu tetap bernomor dan berstatus
    `PERLU_EKSPRESI`: tidak boleh hilang, tidak boleh disaring kata kunci, dan tidak boleh
    dihitung sebagai teruji. Gerbang per bab dicetak apa adanya, termasuk bab yang BELUM
    memenuhinya; skrip ini tidak menyatakan buku layak bila gerbangnya gagal.
"""
import importlib.util
import json
import os
import subprocess
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
KLAUSA = os.path.join(HERE, "klausa_hasil_b03.json")
KANDIDAT = os.path.join(HERE, "kandidat_angka_b03.json")
KELUAR = os.path.join(HERE, "cakupan_rehitung_b03.json")
UJI_TRIG = os.path.join(HERE, "uji_trig_b07.py")
TABEL_TAMBAHAN = os.path.join(HERE, "tabel_uji_bab_b03.py")
REHITUNG = os.path.join(HERE, "rehitung_b03.py")

BAB_KOMPUTASIONAL = tuple(range(1, 10))   # amar A-9: gerbang >= 25 pernyataan teruji
GERBAK = 25
JUMLAH_BAB = 17


def muat_modul(jalur, nama):
    spec = importlib.util.spec_from_file_location(nama, jalur)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def muat_brief():
    """Gabungkan seluruh b03_brief_*.py menjadi {bab: {huruf: {label: teks}}}."""
    import glob
    gabung = {}
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        m = muat_modul(p, os.path.basename(p)[:-3])
        for nb, sm in m.BRIEF.items():
            gabung.setdefault(nb, {})
            for h, field in sm.items():
                gabung[nb][h] = field
    return gabung


def pernyataan_bab7():
    """Jalankan ulang tabel Bab 7 di sini; kembalikan (teruji, meleset, nilai_terverifikasi)."""
    if not os.path.exists(UJI_TRIG):
        return 0, 0, []
    m = muat_modul(UJI_TRIG, "uji_trig_b07")
    brief = muat_brief().get(7, {})
    teruji = meleset = 0
    nilai = []
    for huruf, label, rumus, hitung, ndes in m.UJI:
        teks = brief.get(huruf, {}).get(label, "")
        harapan = m.fmt(hitung(), ndes)
        teruji += 1
        if harapan not in teks:
            meleset += 1
        else:
            nilai.append((huruf, label, harapan))
    for huruf, label, nama, kiri, kanan, masukan in m.IDENTITAS:
        for x in masukan:
            teruji += 1
            if abs(kiri(x) - kanan(x)) > m.TOL:
                meleset += 1
            else:
                nilai.append((huruf, label, nama))
    return teruji, meleset, nilai


def pernyataan_ruas():
    """Ruas rehitung_b03.py: jalankan skripnya, lalu atribusikan per bab dari JSON-nya."""
    if not (os.path.exists(REHITUNG) and os.path.exists(KANDIDAT)):
        return {}, 0, 0, "rehitung_b03.py atau kandidat_angka_b03.json tidak ada"
    r = subprocess.run([sys.executable, REHITUNG], cwd=HERE, capture_output=True, text=True)
    keluaran = r.stdout + r.stderr
    lolos = meleset = None
    for baris in keluaran.splitlines():
        if "diuji ulang dan lolos" in baris:
            lolos = int("".join(c for c in baris.split(":")[-1] if c.isdigit()) or 0)
        if "diuji ulang dan meleset" in baris:
            meleset = int("".join(c for c in baris.split(":")[-1] if c.isdigit()) or 0)
    with open(KANDIDAT, encoding="utf-8") as fh:
        ruas = json.load(fh)
    per_bab = OrderedDict()
    nilai = []
    for rec in ruas:
        per_bab[rec["bab"]] = per_bab.get(rec["bab"], 0) + 1
        for t in rec.get("ujung_txt", []) + [rec.get("lebar_txt", "")]:
            if t:
                nilai.append((rec["bab"], rec["subbab"], rec["label"], t))
    putusan = "BERSIH" if "PUTUSAN: BERSIH" in keluaran else "ADA YANG MELESET"
    return per_bab, (lolos or 0), (meleset or 0), f"rehitung_b03.py: {putusan}"


def pernyataan_tambahan():
    """Tabel per bab dari tabel_uji_bab_b03.py bila ada; formatnya sama dengan UJI Bab 7."""
    if not os.path.exists(TABEL_TAMBAHAN):
        return {}, "tabel_uji_bab_b03.py tidak ada (belum ada tabel tambahan per bab)"
    m = muat_modul(TABEL_TAMBAHAN, "tabel_uji_bab_b03")
    return getattr(m, "TABEL", {}), "tabel_uji_bab_b03.py dimuat"


def main():
    args = sys.argv[1:]
    bab_pilih = None
    if "--bab" in args:
        i = args.index("--bab")
        bab_pilih = [int(x) for x in args[i + 1:] if x.isdigit()]

    if not os.path.exists(KLAUSA):
        print(f"MASUKAN TIDAK ADA: {KLAUSA}\nJalankan dulu: python3 bangun_acuan.py")
        return 2
    with open(KLAUSA, encoding="utf-8") as fh:
        klausa = json.load(fh)
    brief = muat_brief()

    teruji7, meleset7, nilai7 = pernyataan_bab7()
    ruas_per_bab, ruas_lolos, ruas_meleset, catatan_ruas = pernyataan_ruas()
    tambahan, catatan_tambahan = pernyataan_tambahan()

    # Nilai terverifikasi per (bab, subbab, label) untuk menandai klausa sebagai TERUJI.
    peta_nilai = {}
    for huruf, label, nilai in nilai7:
        peta_nilai.setdefault((7, huruf, label), []).append(str(nilai))
    with open(KANDIDAT, encoding="utf-8") as fh:
        for rec in json.load(fh):
            kunci = (rec["bab"], rec["subbab"], rec["label"])
            for t in list(rec.get("ujung_txt", [])) + [rec.get("lebar_txt", "")]:
                if t:
                    peta_nilai.setdefault(kunci, []).append(t)

    teruji_per_bab = OrderedDict((n, 0) for n in range(1, JUMLAH_BAB + 1))
    meleset_per_bab = OrderedDict((n, 0) for n in range(1, JUMLAH_BAB + 1))
    teruji_per_bab[7] += teruji7
    meleset_per_bab[7] += meleset7
    for n, c in ruas_per_bab.items():
        teruji_per_bab[n] += c
    for n, tabel in tambahan.items():
        teruji_per_bab.setdefault(n, 0)
        teruji_per_bab[n] += len(tabel)

    status_klausa = []
    for c in klausa["catatan"]:
        kunci = (c["bab"], c["subbab"], c["label"])
        cocok = [v for v in peta_nilai.get(kunci, []) if v and v in c["klausa"]]
        rec = dict(c)
        if cocok:
            rec["status"] = "TERUJI"
            rec["dihitung_oleh"] = "nilai terverifikasi cocok pada klausa: " + ", ".join(cocok[:3])
        else:
            rec["status"] = "PERLU_EKSPRESI"
            rec["dihitung_oleh"] = None
        status_klausa.append(rec)

    per_bab_klausa = OrderedDict()
    for rec in status_klausa:
        d = per_bab_klausa.setdefault(rec["bab"], {"TERUJI": 0, "PERLU_EKSPRESI": 0})
        d[rec["status"]] += 1

    ALASAN = {
        1: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        2: "baru ruas delta/epsilon dari rehitung_b03.py yang teruji; gerbang BELUM terpenuhi",
        3: "baru ruas delta/epsilon dari rehitung_b03.py yang teruji; gerbang BELUM terpenuhi",
        4: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        5: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        6: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        8: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        9: "klausa hasil terdaftar, ekspresi hitungnya belum dienkode; gerbang BELUM terpenuhi",
        10: "bab konseptual (klasifikasi diskontinuitas), angka hanya penanda jenis",
        11: "bab konseptual (hukum aljabar limit), bukti bersifat bentuk umum",
        12: "bab konseptual (perilaku tak hingga), angka hanya ilustrasi arah",
        13: "bab konseptual (kekontinuan hasil operasi), tidak memuat hitungan baru",
        14: "bab konseptual (kriteria kemonotonan), argumen berbentuk syarat cukup",
        15: "bab konseptual (bentuk berulang), angka contoh sudah teruji di ruas Bab 3",
        16: "bab konseptual (teorema nilai ekstrem dan kekontinuan seragam), bukti eksistensi",
        17: "bab sintesis, memakai ulang alat bab lain sehingga tidak menghasilkan angka baru",
    }

    print("=" * 78)
    print("UJI BAB B03 - penghitung ulang pernyataan numerik per bab (amar A-9, kaidah K-4)")
    print("=" * 78)
    print(f"sumber 1 : tabel uji_trig_b07.py (Bab 7) - {teruji7} pernyataan dihitung ulang, "
          f"{meleset7} meleset")
    print(f"sumber 2 : {catatan_ruas} - {ruas_lolos} ruas lolos, {ruas_meleset} meleset "
          f"(per bab: {dict(ruas_per_bab)})")
    print(f"sumber 3 : {catatan_tambahan}")
    print(f"klausa   : {klausa['jumlah']} catatan dari klausa_hasil_b03.json")
    print("-" * 78)
    print(" Bab | teruji | meleset | klausa TERUJI | PERLU_EKSPRESI | gerbang (>=25 komputasional)")
    print(" ----+--------+---------+---------------+----------------+----------------------------")
    gagal_gerbang = []
    for n in range(1, JUMLAH_BAB + 1):
        if bab_pilih and n not in bab_pilih:
            continue
        k = per_bab_klausa.get(n, {"TERUJI": 0, "PERLU_EKSPRESI": 0})
        teruji = teruji_per_bab.get(n, 0)
        if n in BAB_KOMPUTASIONAL:
            ok = teruji >= GERBAK
            vonis = f"TERPENUHI ({teruji})" if ok else f"BELUM ({teruji} dari {GERBAK})"
            if not ok:
                gagal_gerbang.append(n)
        else:
            vonis = f"konseptual ({teruji})"
        print(f" {n:>3} | {teruji:>6} | {meleset_per_bab.get(n,0):>7} | {k['TERUJI']:>13} "
              f"| {k['PERLU_EKSPRESI']:>14} | {vonis}")
    print("-" * 78)
    total_teruji = sum(teruji_per_bab.values())
    total_meleset = sum(meleset_per_bab.values()) + ruas_meleset
    total_perlu = sum(d["PERLU_EKSPRESI"] for d in per_bab_klausa.values())
    print(f"total pernyataan teruji : {total_teruji} | meleset: {total_meleset}")
    print(f"klausa hasil TERUJI     : {sum(d['TERUJI'] for d in per_bab_klausa.values())} "
          f"dari {klausa['jumlah']}")
    print(f"klausa PERLU_EKSPRESI   : {total_perlu} (tetap bernomor, tidak dibuang)")
    print("alasan per bab yang di bawah gerbang atau konseptual:")
    for n in sorted(set(gagal_gerbang) | {k for k in ALASAN if k not in BAB_KOMPUTASIONAL}):
        if bab_pilih and n not in bab_pilih:
            continue
        print(f"   Bab {n:>2}: {ALASAN.get(n, 'tanpa alasan tercatat')}")

    with open(KELUAR, "w", encoding="utf-8") as fh:
        json.dump({"dibangun_oleh": "uji_bab_b03.py (amar A-9, kaidah K-4)",
                   "gerbang": GERBAK, "bab_komputasional": list(BAB_KOMPUTASIONAL),
                   "total_teruji": total_teruji, "total_meleset": total_meleset,
                   "gagal_gerbang": gagal_gerbang,
                   "per_bab": {str(n): {"teruji": teruji_per_bab.get(n, 0),
                                        "meleset": meleset_per_bab.get(n, 0),
                                        "klausa_teruji": per_bab_klausa.get(n, {}).get("TERUJI", 0),
                                        "perlu_ekspresi": per_bab_klausa.get(n, {}).get("PERLU_EKSPRESI", 0),
                                        "alasan": ALASAN.get(n)}
                               for n in range(1, JUMLAH_BAB + 1)},
                   "klausa": status_klausa}, fh, ensure_ascii=False, indent=2)
    print(f"\n{os.path.basename(KELUAR)} ditulis: {len(status_klausa)} klausa bernomor")
    if total_meleset:
        print("PUTUSAN: ADA YANG MELESET - perbaiki sebelum diserahkan ke Auditor")
        return 1
    if gagal_gerbang:
        print(f"PUTUSAN: TIDAK ADA YANG MELESET, tetapi gerbang A-9 BELUM terpenuhi pada "
              f"Bab {gagal_gerbang}")
        return 1
    print("PUTUSAN: BERSIH dan gerbang A-9 terpenuhi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
