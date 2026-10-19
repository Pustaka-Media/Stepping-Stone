"""Pipeline produksi R04 yang berdiri sendiri; ronde Buku17–18.
Tidak mengubah validator R02/R03 atau menulis workspace Auditor.
"""
import argparse
from copy import deepcopy
import hashlib
import html
import json
from pathlib import Path
import re

W=Path(__file__).resolve().parent
ROOT=W.parents[2]
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS'
BOOKS=(17,18)
LABELS=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan','Batas & asumsi','Keterkaitan']
PREREQ={17:'Bilangan, fungsi dan pembuktian dasar; grup aditif Buku12; matriks Buku08; koefisien polinomial Buku05.',18:'Buku17: konvensi ring/subring dan satuan, distributivitas, matriks, produk serta polinomial; koset dan isomorfisme grup Buku12/14; pembagian polinomial Buku05.'}
CONVENTION='Ring umum boleh tanpa1; ring nol diizinkan. Subring umum tidak harus memuat1 ambient; unital berarti berbagi1. Homomorfisme umum menjaga tambah/kali; pelestarian1 disebut unital. Field/domain komutatif ber-1 nonnol. Ideal berarti dua sisi kecuali label kiri/kanan eksplisit.'

def dump(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def fields(n):
    assert n in BOOKS
    old=json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
    original=json.loads((D/'baseline_pembangunan_r04.json').read_text())['buku'][str(n)]
    assert original['sha256']==old['sha_target_sebelum']
    chapters=[]
    for line_no,line in enumerate((D/f'field_brief_buku_{n}.txt').read_text().splitlines(),1):
        if not line.strip():continue
        a=[s.strip() for s in line.split('|')]
        if line.startswith('@ '):
            assert len(a)==2,(n,line_no)
            title,note=a
            chapters.append({'title':title[2:],'note':note,'metadata':{'fokus':title[2:],'capaian':[],'batas':old['batas_asli']},'subchapters':[]})
        else:
            assert len(a)==9,(n,line_no,len(a))
            title,goal,points,definition,procedure,example,bounds,links,note=a
            assert goal and goal[0].islower(),(n,line_no,goal)
            c=len(chapters);j=len(chapters[-1]['subchapters'])
            sources=['R04-S01']
            if (n==17 and c==14) or (n==18 and c in [6,12,13,15,19]):sources.append('R04-S03')
            points='• '+'; • '.join(points.split('; '))+'. Rujukan: '+', '.join(sources)+'.'
            brief=dict(zip(LABELS,['Pembaca mampu '+goal+'.',points,definition,procedure,example,bounds,links]))
            chapters[-1]['subchapters'].append({'id':f'B{n}-{c:02}{chr(65+j)}','title':title,'note':note,'research_ids':sources,'source_line':line_no,'brief':brief})
    for c in chapters:c['metadata']['capaian']=[s['brief']['Tujuan'] for s in c['subchapters']]
    return {'number':n,'title':old['judul_asli'],'target':old['target'],'baseline':original,'metadata':{'fokus':old['judul_asli'],'level':'S1 GLOBAL','posisi':f'Aljabar — Rumpun04, Buku{n}','prasyarat':PREREQ[n],'konvensi':CONVENTION,'jalur_inti':'Urutan Bab; seluruh tujuh label setiap Brief wajib dipenuhi.','pengayaan':'Contoh matriks/fungsi memperluas objek; tidak membuka Noetherian, spektrum atau aplikasi kripto.','tujuan':[c['note'] for c in chapters],'cakupan':[c['title'] for c in chapters],'batas_cakupan':old['batas_asli'],'hasil_belajar':[c['metadata']['capaian'] for c in chapters],'pola_evaluasi':'Bukti dengan kuantor, perhitungan exact, saksi kegagalan dan sertifikat peta/ideal. Contoh finite tidak menggantikan proof umum.'},'kartu_riset_dasar':[t['id'] for t in old['topik']],'chapters':chapters}

def check(s):
    n=s['number'];assert n in BOOKS
    old=json.loads((D/f'bekal_riset_buku_{n}.json').read_text())
    assert s['title']==old['judul_asli'] and s['target']==old['target']
    assert s['metadata']['batas_cakupan']==old['batas_asli']
    assert s['baseline']['sha256']==old['sha_target_sebelum']
    assert 18<=len(s['chapters'])<=24
    assert len({len(c['subchapters']) for c in s['chapters']})>1
    known={x['id'] for x in json.loads((D/'sumber_riset_r04.json').read_text())['sumber']}
    seen={k:set() for k in ['titles','goals','notes','links','ids']}
    assert len({c['title'] for c in s['chapters']})==len(s['chapters'])
    for i,c in enumerate(s['chapters'],1):
        assert c['note'].strip() and 5<=len(c['subchapters'])<=7
        assert c['metadata']['capaian']==[u['brief']['Tujuan'] for u in c['subchapters']]
        for j,u in enumerate(c['subchapters']):
            assert u['id']==f'B{n}-{i:02}{chr(65+j)}'
            assert u['research_ids'] and set(u['research_ids'])<=known
            b=u['brief'];assert list(b)==LABELS or list(b)==LABELS+['Kesalahan umum']
            for k,v in [('titles',u['title']),('goals',b['Tujuan']),('notes',u['note']),('links',b['Keterkaitan']),('ids',u['id'])]:
                assert v.strip() and v not in seen[k],(n,k,v)
                seen[k].add(v)
            p=b['Poin bahasan'].split('. Rujukan:')[0].split('; • ')
            assert 3<=len(p)<=5 and len(p)==len(set(p)),u['id']
            assert p[0].removeprefix('• ')!=u['title']
            assert 'pada pembahasan' not in b['Tujuan']
            assert u['note'] not in b.values()
            for text in [c['note'],u['title'],u['note'],*b.values()]:
                assert isinstance(text,str) and text.strip() and '\n' not in text and text!='—'
                assert not re.search(r'(?i)\b(TODO|TBD|placeholder|DIISI_DARI_URUTAN|v2)\b|\d{4}-\d{2}-\d{2}|ledger|struct\.xml|source awal',text),u['id']
                assert not any(bad in text for bad in ['Jelaskan konsep dasar.','Bahas materi secara lengkap.','Berikan contoh yang relevan.'])
    assert s['metadata']['hasil_belajar']==[c['metadata']['capaian'] for c in s['chapters']]
    return len(seen['ids'])

def check_all(specs):
    assert [s['number'] for s in specs]==list(BOOKS)
    assert len({len(s['chapters']) for s in specs})>1
    units={u['id']:u for s in specs for c in s['chapters'] for u in c['subchapters']}
    for s in specs:
        check(s)
        for c in s['chapters']:
            for u in c['subchapters']:
                for ref in re.findall(r'B(?:17|18)-\d{2}[A-G]',u['brief']['Keterkaitan']):assert ref in units,(u['id'],ref)
    return units

def render(s):
    check(s);esc=lambda x:html.escape(x,quote=False)
    lines=[f'# {s["title"]}','','## Daftar Bab Buku '+str(s['number']),'']
    for i,c in enumerate(s['chapters'],1):
        lines+=['<details>',f'<summary><strong>Bab {i}: {esc(c["title"])}</strong></summary>','','**Catatan:** '+esc(c['note']),'']
        for j,u in enumerate(c['subchapters']):
            lines+=['<details>',f'<summary><strong>{chr(65+j)}. {esc(u["title"])}</strong></summary>','','**Catatan:** '+esc(u['note']),'','**Brief:**']
            lines += [f'- **{k}:** {esc(v)}' for k,v in u['brief'].items()]
            lines+=['','</details>','']
        lines+=['</details>','']
    return '\n'.join(lines)

def parse(text,seed):
    s=deepcopy(seed);s['chapters']=[];depth=0
    lines=text.splitlines();assert lines[:4]==[f'# {seed["title"]}','','## Daftar Bab Buku '+str(seed['number']),'']
    for line in lines[4:]:
        if line=='<details>':
            depth+=1;assert depth in [1,2]
        elif line=='</details>':
            assert depth in [1,2];depth-=1
        elif line.startswith('<summary>'):
            if depth==1:
                m=re.fullmatch(r'<summary><strong>Bab (\d+): (.*?)</strong></summary>',line)
                assert m and int(m[1])==len(s['chapters'])+1
                c=deepcopy(seed['chapters'][len(s['chapters'])]);c['title']=html.unescape(m[2]);c['subchapters']=[];s['chapters'].append(c)
            else:
                assert depth==2
                m=re.fullmatch(r'<summary><strong>([A-G])\. (.*?)</strong></summary>',line)
                assert m and m[1]==chr(65+len(c['subchapters']))
                u=deepcopy(seed['chapters'][len(s['chapters'])-1]['subchapters'][len(c['subchapters'])]);u['title']=html.unescape(m[2]);u['brief']={};c['subchapters'].append(u)
        elif line.startswith('**Catatan:** '):
            assert depth in [1,2];(c if depth==1 else u)['note']=html.unescape(line[len('**Catatan:** '):])
        elif line=='**Brief:**':assert depth==2 and not u['brief']
        elif line.startswith('- **'):
            assert depth==2
            m=re.fullmatch(r'- \*\*(.*?):\*\* (.+)',line);assert m and m[1] not in u['brief']
            u['brief'][m[1]]=html.unescape(m[2])
        else:assert not line.strip(),line
    assert depth==0
    check(s);assert render(s)==text
    return s

def build():
    specs=[fields(n) for n in BOOKS];check_all(specs)
    for s in specs:
        n=s['number'];target=ROOT/s['target']
        dump(D/f'spec_buku_{n}.json',s);target.write_text(render(s));export=parse(target.read_text(),s);assert export==s
        dump(D/f'export_buku_{n}.json',export)
        print(n,'Bab',len(s['chapters']),'Brief',check(s),'pola',[len(c['subchapters']) for c in s['chapters']],sha(target))

def validate():
    specs=[fields(n) for n in BOOKS];check_all(specs)
    for s in specs:
        n=s['number'];saved=json.loads((D/f'spec_buku_{n}.json').read_text())
        assert saved==s
        assert parse((ROOT/s['target']).read_text(),s)==s
        assert json.loads((D/f'export_buku_{n}.json').read_text())==s
        print('VALID',n,check(s))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args()
    (build if a.command=='build' else validate)()
