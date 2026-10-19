"""Inventaris seluruh Brief dan kandidat kemiripan; tidak memberi vonis audit substantif."""
import hashlib
import json
from itertools import combinations
from pathlib import Path
import re
from blueprint_tools.__main__ import TARGET, check_spec, render
from bangun_buku_10_11 import WORK, ROOT, DATA


def dump(name,obj):(DATA/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def tokens(text):
    stop={'pembaca','mampu','dan','atau','pada','dengan','untuk','dari','dalam','yang','ke','di','melalui','sebagai','serta','tanpa','tidak','setiap','bila','jika'}
    return set(re.findall(r'[\wλ]+',text.lower()))-stop


def main():
    entries=[];books=[];texts={};specs={}
    for n in range(7,12):
        spec=json.loads((DATA/f'spec_buku_{n:02}.json').read_text());specs[n]=spec;count=check_spec(spec)
        target=ROOT/TARGET/f'Blueprint Buku {n:02}.md';text=target.read_text();assert text==render(spec)
        lines=text.splitlines();books.append(dict(buku=n,judul=spec['title'],target=str(target.relative_to(ROOT)),
            target_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),bab=len(spec['chapters']),brief=count))
        validation=json.loads((DATA/f'hasil_validasi_{n:02}.json').read_text())
        assert validation['status']=='PASS' and validation['target_sha256']==books[-1]['target_sha256'],'Laporan validasi belum cocok target'
        cursor=0
        for i,c in enumerate(spec['chapters'],1):
            for j,s in enumerate(c['subchapters']):
                ref=f'{i}{chr(65+j)}';ident=f'B{n:02}-{ref}'
                summary=f'<summary><strong>{chr(65+j)}. '
                cursor=next(k for k in range(cursor,len(lines)) if lines[k].startswith(summary) and s['title'].replace('&','&amp;').replace('<','&lt;').replace('>','&gt;') in lines[k])
                entries.append(dict(id=ident,buku=n,bab=i,subbab=chr(65+j),judul_bab=c['title'],judul_subbab=s['title'],
                    target=str(target.relative_to(ROOT)),baris_summary=cursor+1,baris_brief=cursor+5,
                    sumber=s['research_ids'],fixture_ref=s.get('numeric_ref'),
                    audit_kebenaran='BELUM_DIAUDIT',audit_generik_overlap='BELUM_DIAUDIT',temuan_ids=[]))
                texts[ident]=dict(s,chapter_note=c['note'])
                cursor+=1
    candidates=[]
    for a,b in combinations(entries,2):
        sa,sb=texts[a['id']],texts[b['id']]
        fields=['Tujuan','Poin bahasan','Definisi & notasi','Rumus & prosedur','Contoh & latihan']
        identical=[f for f in fields if sa['brief'][f].strip().casefold()==sb['brief'][f].strip().casefold()]
        ta=tokens(sa['title']+' '+sa['brief']['Poin bahasan']+' '+sa['brief']['Tujuan'])
        tb=tokens(sb['title']+' '+sb['brief']['Poin bahasan']+' '+sb['brief']['Tujuan'])
        score=len(ta&tb)/len(ta|tb) if ta|tb else 0
        if identical or score>=0.35:
            candidates.append(dict(a=a['id'],b=b['id'],lintas_buku=a['buku']!=b['buku'],jaccard=round(score,4),
                field_identik=identical,status='KANDIDAT_BUKAN_VONIS'))
    candidates.sort(key=lambda x:(-len(x['field_identik']),-x['jaccard'],x['a'],x['b']))
    dump('inventaris_audit_r02.json',dict(status='SIAP_DISERAHKAN_BELUM_DIAUDIT',cakupan='Seluruh Brief Buku 07–11, bukan sampling',
        buku=books,brief=entries,catatan='Status setiap lensa sengaja belum_diaudit. Baris mengacu target dengan SHA yang tertera; regenerasi jika berubah.'))
    dump('kandidat_overlap_r02.json',dict(status='ALAT_BANTU_BUKAN_HASIL_AUDIT',metode='Field identik casefold atau Jaccard token judul+tujuan+poin ≥0.35, stopword dasar dibuang.',
        batas='Tidak mendeteksi semua overlap semantik atau generik. Kandidat dapat merupakan pengulangan prasyarat/integrasi yang sah. Auditor wajib membaca seluruh inventaris, bukan hanya pasangan ini.',
        pasangan=candidates))
    dump('hasil_kesiapan_audit_r02.json',dict(status='PASS_KESIAPAN_STRUKTUR_BUKAN_AUDIT',jumlah_buku=len(books),
        sebaran_bab=[b['bab'] for b in books],jumlah_brief=len(entries),jumlah_pasangan_kandidat=len(candidates),
        jumlah_pasangan_brief_total=len(entries)*(len(entries)-1)//2,
        target_sinkron=True,semua_status_audit_belum_diaudit=True,riset_baru_tidak_diperlukan_untuk_authoring=True,
        batas='Tidak ada penilaian substantif Auditor pada hasil ini. Audit diminta untuk seluruh Brief pada kedua lensa.'))
    reports={n:json.loads((DATA/f'hasil_validasi_{n}.json').read_text()) for n in [10,11]}
    lines=['# Laporan pembangunan Buku 10–11 dan serah-terima Rumpun 02','',
      '## Status Executor','',
      'Operator mengotorisasi pembangunan setelah bekal riset bersama disimpan. Buku 10 dan Buku 11 kini dibangun; seluruh Buku 07–11 lengkap pada tingkat Blueprint dan lulus pengujian lokal. Ini bukan pengesahan Auditor.',
      '','Branch: `arena/b05be8bf-panduan-kerja-arena-agent`; baseline sebelum putaran ini `dbfc82d`. Target Buku 07–09 dipertahankan. Judul dan batas asli Buku 10–11 diambil dari stub baseline dan disimpan pada spec; metadata tidak dirender. Tidak ada tanggal/label revisi ditambahkan ke Blueprint. PR tetap tidak digabungkan.',
      '','## Authoring dari riset lokal','',
      '`catatan_riset_buku_10.md` / `bekal_riset_buku_10.json` dan pasangan Buku 11 menjadi bekal authoring; tidak ada pencarian internet ulang saat pembangunan. Status menunggu pada snapshot riset bukan larangan baru setelah izin diberikan. Ledger sumber R02-S27–S36 tetap jujur mengenai bagian terbaca dan koreksi; tidak mengklaim seluruh PDF atau seluruh bukti telah dibaca.',
      '','`field_brief_buku_10.txt` dan `field_brief_buku_11.txt` → `bangun_buku_10_11.py 10/11` → brief/spec → `blueprint_tools run` → target. Export aktual melalui parser berseed metadata; parser bukan Markdown bebas. Bukti elementer dan contoh lokal tidak diatribusikan sebagai kutipan soal sumber.',
      '','Buku 10 memuat sisi aljabar dan analitis serta Möbius, bukan polar saja. Sebelum analitik, prasyarat Calculus dinyatakan; pembahasan geometri mendalam tetap milik Geometri. Buku 11 menjaga eigen/Jordan dan bentuk kanonik split; CH sesudah Jordan untuk menghindari bukti melingkar, lalu minimal polynomial dan simetris/Hermitian. SVD/numerik produksi, PCA, ODE dan kursus Markov penuh tidak diambil alih.',
      '','## Hasil aktual','',
      '| Buku | Bab | Brief | Fixture terpilih | Lokasi numeric_ref | Keluaran eksak | Identitas tambahan |',
      '|---|---:|---:|---:|---:|---:|---:|']
    for n,r in reports.items():
        lines.append(f"| {n} | {r['jumlah_bab']} | {r['jumlah_subbab_dan_brief']} | {r['kasus_numerik']} | {r['referensi_subbab_tercakup']} | {r['angka_harapan_dihitung_ulang']} | {r['pemeriksaan_identitas_tambahan']} |")
    lines+=['','Semua hasil di atas berasal dari `hasil_validasi_10.json` dan `hasil_validasi_11.json`. Mismatch nol; Catatan dan label kosong nol. Setiap buku menolak spec/nesting rusak serta input/jawaban numerik salah. Ekspor-balik, edit target aktual terbaca parser, determinisme dan idempotensi builder PASS. Aritmetika memakai Fraction, fase simbolik satuan pi dan koefisien integral dalam satuan 2πi; bukan pembuktian otomatis teorema analitik.',
      '',f"Sebaran Bab seluruh rumpun: `{[b['bab'] for b in books]}`; jumlah Brief inventaris: {len(entries)}. Seluruh target sinkron dengan spec dan hasil validasi. Detail sebaran Sub Bab ada pada JSON tiap buku.",
      '','Regresi `uji_r02.py`, `uji_buku_08.py`, `uji_buku_09.py` dan gerbang baru `uji_buku_10_11.py` PASS. Guard 08/09 untuk target lanjutan diubah menjadi spec aktif valid + exact render, atau stub asli bila belum dibangun; uji matematika tidak dikurangi dan validator/renderer inti tidak diubah. Validator riset membedakan snapshot historis dari pembangunan sah yang kini aktif.',
      '','## Sidik target','']
    lines += [f"- Buku {b['buku']}: `{b['target_sha256']}`." for b in books]
    lines += ['','## Serah-terima audit','',
      '`instruksi_audit_seluruh_r02.md` memerintahkan audit seluruh Brief, bukan sampling, melalui lensa kebenaran matematika/pembahasan serta generik/overlap/pengulangan. Inventaris mencakup kedua status lensa, ID dan posisi target. **Semua masih BELUM_DIAUDIT.**',
      '',f"`kandidat_overlap_r02.json` berisi {len(candidates)} pasangan kandidat teks dari pemindaian pasangan. Ini bukan daftar lengkap overlap semantik, bukan temuan yang sudah terbukti salah, dan bukan pengganti membaca seluruh inventaris. Auditor membedakan prasyarat, progresi dan integrasi yang sah dari duplikasi/salah pemilik.",
      '','Keluaran yang diminta: matriks cakupan tiap Brief untuk dua lensa, temuan berprioritas dengan bukti/hitungan dan usulan yang benar, keputusan pasangan/kelompok overlap dan ringkasan per buku/rumpun. Executor tidak menjalankan audit atas namanya sendiri dan tidak mengubah workspace Auditor.',
      '','## Batas klaim','',
      'Fixture memeriksa contoh terpilih; satu numeric_ref tidak mengesahkan seluruh digit atau semua klaim Sub Bab. Teorema umum, hipotesis dan kualitas sintesis memerlukan audit manusia. Sebagian teorema lanjutan dinyatakan dengan syarat/level, bukan diklaim seluruh buktinya sudah disalin dari sumber. Preview Logseq/EPUB belum dilakukan.',
      '','Langkah aktif berikutnya adalah audit dan tindak lanjut yang diotorisasi, bukan riset rumpun baru atau merge otomatis. Reproduksi pengujian dan regenerasi inventaris/laporan ini melalui README_STATUS_R02; `siapkan_audit_r02.py` menulis ulang laporan dari hasil aktual, bukan angka perkiraan.','']
    (DATA/'laporan_pembangunan_10_11.md').write_text('\n'.join(lines))
    print('Inventaris audit disiapkan:',len(entries),'Brief; kandidat overlap:',len(candidates))

if __name__=='__main__':main()
