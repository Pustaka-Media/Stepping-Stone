"""Injector idempoten Buku 09 dari field authoring; target hanya ditulis blueprint_tools run."""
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
    for lineno, line in enumerate((DATA/'field_brief_buku_09.txt').read_text().splitlines(), 1):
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
    uses=[
      'S16 §1.1 aksioma dan contoh; S25 chunk 0 medan. Pembedaan medan serta contoh lokal.',
      'S16 §1.1 uji subruang; S25 chunk 3 jumlah/subruang. Kendala dan penyangkal dirancang lokal.',
      'S16 chunk 1 span berhingga dan minimalitas; S25 chunk 5 relasi. Contoh koefisien lokal.',
      'S16 chunk 1 independensi dan keunikan; S25 chunk 5 dipakai setelah koreksi typo. Bukti dan contoh lokal.',
      'S16 chunk 1,4 basis; S20 chunk 0 ekspansi unik; S25 chunk 5 awal basis. Model matriks/fungsi lokal.',
      'S16 chunk 1 pernyataan Steinitz dan chunk 4 basis; S25 awal basis saja. Bukti pertukaran, ekstraksi dan perluasan disusun lokal, tidak diklaim dibaca pada chunk gagal.',
      'S20 chunk 0 basis sebagai koordinat; S16 chunk 4 peta koordinat. Perhitungan basis bergeser lokal.',
      'S16 chunk 0,3 dan S25 chunk 3 jumlah/irisan. Bukti rumus dimensi via basis diperluas disusun lokal.',
      'S16 chunk 3 dan S25 chunk 3 direct sum/complements. Dekomposisi matriks dan proyeksi aljabar dikembangkan lokal.',
      'S16 chunk 3,4 peta linear dan ekstensi dari basis. Evaluasi, nonlinearitas dan pembedaan medan lokal.',
      'S16 chunk 4 citra pembangkit; S21 chunk 0 ruang kolom/nol matriks. Bukti subruang abstrak serta serat disusun lokal.',
      'S21 chunk 0 rank matriks via pivot, S17 chunk 0 dimensi quotient, S16 basis/peta. Bukti rank–nullity via basis kernel dan batas komposisi disusun lokal.',
      'S16 chunk 4 kolom citra basis; S20 chunk 0 koordinat. Contoh dua basis dan dimensi L(V,W) lokal.',
      'S16 chunk 4 representasi dan S20 chunk 0 koordinat. Rumus transisi serta S⁻¹MR diturunkan lokal; tidak mengklaim bagian change basis Wadsley terbaca.',
      'S16 chunk 3,4 linearitas dan bijeksi; S8 perkalian matriks. Bukti komposisi, restriksi dan invers linear disusun lokal.',
      'S16 chunk 3,4 isomorfisme, basis dan dimensi; S20 koordinat. Peta eksplisit polinomial/matriks dirancang lokal.',
      'S17 chunk 0 quotient, syarat turun dan first isomorphism; S16 chunk 1 quotient. Salah label coset S17 tidak diikuti; contoh lokal.',
      'S18 chunk 0 basis dual, bidual dan transpose; S19 pernyataan annihilator dan dimensinya. Proof placeholder S19 tidak dianggap bukti; bukti annihilator via perluasan basis disusun lokal.',
      'S23 chunk 0 dot/norma real dan S22 chunk 0,1 ortogonal, Gram–Schmidt. Inner product berbobot serta bukti Cauchy–Schwarz dikembangkan lokal.',
      'S22 chunk 0,1 formula proyeksi dan residual ortogonal; S23 dot real. Bukti dekomposisi hingga dan dimensi komplemen disusun lokal.',
      'Sintesis lokal basis/peta S16, quotient S17, dual S19 dan proyeksi S22; soal bukan kutipan sumber.'
    ]
    for chapter,use in zip(chapters,uses):
        for sub in chapter['subchapters']:sub['research_use']=use
    # Only explicitly tested examples carry a fixture reference.
    from angka_buku_09 import fixtures
    covered={ref for case in fixtures() for ref in case['lokasi']}
    for chapter in chapters:
        for sub in chapter['subchapters']:
            if sub['numeric_ref'] not in covered:sub.pop('numeric_ref')
    target=ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/02. Aljabar Linier/Blueprint Buku 09.md'
    original=subprocess.check_output(['git','show','9526434:'+str(target.relative_to(ROOT))],cwd=ROOT).decode()
    spec={'number':9,'title':re.search(r'<h1>(.*?)</h1>',original)[1],
      'metadata':{'fokus':'Ruang vektor dan peta linear dengan medan serta basis dinyatakan eksplisit.',
       'level':'S1 pengantar; quotient dan dual sebagai pengayaan hingga.',
       'posisi_dalam_seri':'Sesudah Buku 07–08; bekal struktur untuk Buku 11.',
       'prasyarat':'SPL, rank dan parameterisasi Buku 07; operasi/invers matriks Buku 08; tidak memerlukan kalkulus.',
       'jalur_inti_dan_pengayaan':'Inti Bab 1–16; pengayaan quotient/dual Bab 17–18; hasil kali dalam real Bab 19–20; integrasi Bab 21.',
       'tujuan_buku':'Membuktikan struktur ruang, memilih basis, menghitung kernel/image dan menjelaskan representasi serta isomorfisme.',
       'cakupan':'Aksioma, subruang, span, independensi, dimensi, koordinat, jumlah langsung, peta, rank–nullity, perubahan basis, quotient, dual dan proyeksi struktural real.',
       'batas_cakupan':re.search(r'\*\*Catatan:\*\* (.*)',original)[1],
       'hasil_belajar':'Menyatakan ruang/medan, membuktikan klaim atau memberi penyangkal, dan memeriksa contoh dengan rekonstruksi.',
       'pola_evaluasi':'Bukti elementer, koefisien eksak, peta eksplisit, contoh tandingan dan diagram koordinat.',
       'tidak_dibahas':['eigen, diagonalisasi, bentuk kanonik dan teori spektral Buku 11','analisis kompleks dan Möbius Buku 10','turunan/integral vektor milik Calculus','least squares, SVD dan implementasi numerik produksi','teori basis tak hingga dan ruang topologis']},
      'chapters':chapters}
    for filename,obj in [('brief_buku_09.json',{'number':9,'chapters':chapters}),('spec_buku_09.json',spec)]:
        (DATA/filename).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print('Buku 09:',len(chapters),'Bab;',sum(len(c['subchapters']) for c in chapters),'Brief')
    return spec

if __name__=='__main__':
    build()
