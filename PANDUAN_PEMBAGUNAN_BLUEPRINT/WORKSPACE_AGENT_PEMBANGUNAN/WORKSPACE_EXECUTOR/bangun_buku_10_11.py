"""Authoring lokal Buku 10/11 → brief/spec; hanya blueprint_tools run menulis target."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from blueprint_tools.__main__ import LABELS, check_spec, TARGET

WORK=Path(__file__).resolve().parent
ROOT=WORK.parents[2]
DATA=WORK/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'
BASE='dbfc82d'
TOPICS={10:[[1],[1],[1,3],[2],[3,4],[3],[4],[2,5],[5],[5],[6],[6,7],[7],[8],[8],[8],[9],[9,10],[10,11],[12],[12],[4,5,8,11,12]],
        11:[[1],[1,4],[1,2],[2],[3,7],[2,3],[4],[5],[7],[8,9],[8],[8],[9],[9,10],[10],[6],[6,10],[5,6],[11],[11],[11],[12],[1,2,9,10,11,12]]}
META={10:dict(fokus='Aljabar dan analisis kompleks dasar hingga Möbius, sesuai batas asli.',
 level='S1; jalur aljabar lalu jalur analitik dengan prasyarat Calculus.',
 posisi_dalam_seri='Sesudah Buku 09; skalar dan konjugasi untuk Buku 11.',
 prasyarat='Aljabar real, trigonometri dasar; matriks Buku 08 untuk Möbius. Sebelum Bab 11–19: limit, turunan, partial, integral parametrik dan deret dari Calculus.',
 jalur_inti_dan_pengayaan='Aljabar Bab 1–10; analitik Bab 11–19; Möbius Bab 20–21; integrasi Bab 22. Filter koefisien sebagai pengayaan aljabar.',
 tujuan_buku='Menghitung kompleks secara lengkap, menjaga cabang/domain, memakai teorema analitik dengan hipotesis, serta membangun dan memeriksa Möbius.',
 cakupan='Aritmetika, polar, de Moivre, akar persatuan, eksponensial/Log/pangkat, holomorfi/CR, kontur/Cauchy, Taylor/Laurent, singularitas/residu dan Möbius.',
 hasil_belajar='Memberi semua akar, menetapkan cabang, membedakan sifat titik/domain, memeriksa orientasi/interior, dan memverifikasi peta serta invers.',
 pola_evaluasi='Hitungan eksak, bukti elementer, penyangkal domain, pemilihan teorema dan tugas peta tiga titik.',
 tidak_dibahas=['teori geometri kompleks mendalam milik Geometri','Calculus real sebagai kursus ulang','Riemann mapping, Picard, Dirichlet, fluida dan Laplace sebagai inti','FFT dan numerik produksi','eigen/Jordan/teorema spektral Buku 11']),
11:dict(fokus='Spektrum, eigenbasis, Jordan dan teorema spektral hingga dengan medan dinyatakan.',
 level='S1; Jordan dan Hermitian sebagai pengayaan terstruktur, bukan algoritme numerik.',
 posisi_dalam_seri='Penutup Rumpun 02; memakai Buku 07–10 tanpa mengulang teori peta umum.',
 prasyarat='SPL Buku 07, matriks/determinan Buku 08, basis/kernel/peta/inner product real Buku 09, aljabar kompleks dan konjugasi Buku 10; tidak memerlukan analisis kompleks untuk inti.',
 jalur_inti_dan_pengayaan='Eigen/diagonalization Bab 1–8; invariant/nilpoten/generalized/Jordan Bab 9–15; CH/minimal/polinomial Bab 16–18; inner product kompleks dan spektral Bab 19–22; integrasi Bab 23.',
 tujuan_buku='Menghasilkan sertifikat eigenbasis atau Jordan yang sah, membaca invariant blok dan memakai spektral pada kelas matriks yang tepat.',
 cakupan='Karakteristik, multiplisitas, similarity, medan real/kompleks, pangkat/rekursi, invariant, nilpoten, generalized eigenspaces, Jordan split, CH, minimal polynomial, simetris/Hermitian dan bentuk kuadrat kecil.',
 hasil_belajar='Memeriksa AP=PD atau AP=PJ dengan P invertibel, merekonstruksi ukuran blok dari nullitas, membedakan transpose/adjoint dan membatasi klaim tanda bentuk.',
 pola_evaluasi='Perhitungan kernel eksak, bukti iff, cek kolom, grid identitas, data blok sah/tidak sah dan penyangkal lintas medan.',
 tidak_dibahas=['teori transformasi umum Buku 09','analisis fungsi kompleks Buku 10','SVD, pseudoinverse, QR numerik, conditioning dan implementasi produksi','kursus Markov, ODE, PCA atau optimisasi penuh','bentuk rasional dan invariant factors sebagai kewajiban'])}

def build(n):
    assert n in [10,11]
    topics=json.loads((DATA/f'bekal_riset_buku_{n}.json').read_text())['topik']
    topic_by_id={x['id']:x for x in topics}
    chapters=[]
    fixtures=json.loads((DATA/f'contoh_angka_{n}.json').read_text())['kasus'] if (DATA/f'contoh_angka_{n}.json').exists() else []
    covered={ref for case in fixtures for ref in case['lokasi']}
    for lineno,line in enumerate((DATA/f'field_brief_buku_{n}.txt').read_text().splitlines(),1):
        if not line or line.startswith('#'):continue
        if line.startswith('@ '):
            title,note,refs=line[2:].split(' ~ ')
            chapters.append(dict(title=title,note=note,sources=refs.split(','),subchapters=[]))
            continue
        fields=line.split(' ~ ');assert len(fields)==9,(n,lineno,len(fields))
        title,goal,points,notation,procedure,example,bounds,note,link=fields
        chapter=chapters[-1];ref=f'{len(chapters)}{chr(65+len(chapter["subchapters"]))}'
        tids=[f'B{n}-T{j:02}' for j in TOPICS[n][len(chapters)-1]]
        assert all(t in topic_by_id for t in tids)
        brief=dict(zip(LABELS,[f'Pembaca mampu {goal}.',points+'.',notation+'.',procedure+'.',example+'.',bounds,link]))
        sub=dict(title=title,note=note,brief=brief,research_ids=chapter['sources'],research_topics=tids,
          research_use='Bekal lokal '+', '.join(tids)+'. Konsep/metode sesuai bagian terbaca dalam ledger; bukti elementer, rincian syarat dan contoh dikembangkan lokal, bukan klaim seluruh PDF/soal sumber telah diverifikasi. Koreksi sumber mengikuti catatan riset tersimpan; tidak ada riset internet ulang saat authoring.')
        if ref in covered:sub['numeric_ref']=ref
        chapter['subchapters'].append(sub)
    assert len(chapters)==len(TOPICS[n])
    target=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
    original=subprocess.check_output(['git','show',BASE+':'+str(target.relative_to(ROOT))],cwd=ROOT).decode()
    metadata=dict(META[n]);metadata['batas_cakupan']=re.search(r'\*\*Catatan:\*\* (.*)',original)[1]
    metadata['asal_bekal']=f'catatan_riset_buku_{n}.md dan bekal_riset_buku_{n}.json; izin pembangunan terbaru Operator menggantikan gerbang menunggu putaran riset.'
    spec=dict(number=n,title=re.search(r'<h1>(.*?)</h1>',original)[1],metadata=metadata,chapters=chapters)
    count=check_spec(spec)
    for name,obj in [(f'brief_buku_{n}.json',dict(number=n,chapters=chapters)),(f'spec_buku_{n}.json',spec)]:
        (DATA/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print(f'Buku {n}: {len(chapters)} Bab, {count} Brief')
    return spec

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('buku',type=int,choices=[10,11]);build(p.parse_args().buku)
