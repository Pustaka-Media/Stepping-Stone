"""Injector idempoten Buku 08 dari field authoring; target hanya ditulis blueprint_tools run."""
import json
import re
import subprocess
from pathlib import Path
from blueprint_tools.__main__ import LABELS

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[2]
DATA = WORK / 'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'

def build():
    chapters = []
    for lineno, line in enumerate((DATA/'field_brief_buku_08.txt').read_text().splitlines(), 1):
        if not line or line.startswith('#'):
            continue
        if line.startswith('@ '):
            title,note,sources = line[2:].split(' ~ ')
            chapters.append({'title':title,'note':note,'sources':sources.split(','),'subchapters':[]})
            continue
        fields=line.split(' ~ ')
        assert len(fields)==9,(lineno,len(fields))
        title,goal,points,notation,procedure,example,bounds,note,link=fields
        c=chapters[-1]
        ref=f"{len(chapters)}{chr(65+len(c['subchapters']))}"
        brief=dict(zip(LABELS,[f'Pembaca mampu {goal}.',points+'.',notation+'.',procedure+'.',example+'.',bounds,link]))
        c['subchapters'].append({'title':title,'note':note,'brief':brief,'research_ids':c['sources'],
          'research_use':'Konsep/metode dari bagian sumber yang dicatat dalam ledger; pengembangan bukti elementer dan contoh disusun lokal, bukan kutipan soal sumber.',
          'numeric_ref':ref})
    target=ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 08.md'
    original=subprocess.check_output(['git','show','9526434:'+str(target.relative_to(ROOT))],cwd=ROOT).decode()
    spec={'number':8,'title':re.search(r'<h1>(.*?)</h1>',original)[1],
      'metadata':{'fokus':'Aljabar matriks real eksak, invers dan determinan beserta domain penerapan pada sistem.',
       'level':'S1 pengantar, pengayaan blok dan faktorisasi eksak pada ukuran kecil.',
       'posisi_dalam_seri':'Sesudah SPL Buku 07, sebelum ruang vektor abstrak Buku 09.',
       'prasyarat':'Operasi aljabar dan pecahan Buku 01; SPL, Gauss–Jordan, rank dan parameterisasi Buku 07; tidak memerlukan kalkulus.',
       'jalur_inti_dan_pengayaan':'Inti Bab 1–5 dan 8–16; struktur/blok Bab 6–7; pengayaan eksak Bab 17–18; kasus parameter dan integrasi Bab 19–20.',
       'tujuan_buku':'Mengoperasikan matriks dengan ukuran dan urutan benar, menguji/menghitung invers serta determinan, dan memilih metode penyelesaian yang sah.',
       'cakupan':'Operasi, transpose, trace, pangkat/struktur konkret, blok, matriks elementer, invers, persamaan matriks, determinan, kofaktor, adjugat, Cramer, LU/PA=LU eksak kecil, Schur bersyarat, parameter dan aplikasi.',
       'batas_cakupan':re.search(r'\*\*Catatan:\*\* (.*)',original)[1],
       'hasil_belajar':'Memberi hasil lengkap disertai ukuran, domain parameter, bukti identitas atau contoh tandingan, serta pemeriksaan terhadap persamaan asal.',
       'pola_evaluasi':'Latihan operasi, bukti per entri, cek dua sisi, lintasan determinan independen, kasus singular, dan tugas model kecil.',
       'tidak_dibahas':['aksioma ruang vektor, basis/koordinat abstrak dan teori transformasi Buku 09','eigen, bentuk Jordan, Cayley–Hamilton dan teorema spektral Buku 11','SVD, pseudoinvers, analisis kondisi/norma dan implementasi numerik produksi','proyeksi/least squares dan kalkulus perubahan variabel','teori geometri luas/volume di luar interpretasi singkat det']},
      'chapters':chapters}
    for filename,obj in [('brief_buku_08.json',{'number':8,'chapters':chapters}),('spec_buku_08.json',spec)]:
        (DATA/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print('Buku 08:',len(chapters),'Bab;',sum(len(c['subchapters']) for c in chapters),'Brief')
    return spec

if __name__=='__main__':
    build()
