"""Koreksi authoring tujuh temuan audit R04; tidak menulis target/Auditor.
Jalankan script ini lalu bangun_r04.py build. Sumber patch idempoten.
"""
import json
from pathlib import Path
import re
W=Path(__file__).resolve().parent
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_04_GELANGGANG_LAPANGAN_GALOIS'
# Kolom0 judul,1 tujuan,2 poin,3 definisi,4 prosedur,5 contoh,6 batas,7 kaitan,8 catatan.
patch={
'B18-13F':{4:'Tuliskan d=uf+vg dan bagi f=qd+r; maka r=f−qd=(1−qu)f−qvg tetap kombinasi, dengan r=0 atau deg r<deg d. Jika r≠0, kalikan r oleh invers leading coefficient agar monik tanpa mengubah derajat atau sifat kombinasi; ini menyalahi pilihan d minimum, jadi r=0, dan argumen sama untuk g menunjukkan d membagi keduanya. Karena f irreducible dan g∉(f), d tidak associate f sehingga d monik harus1.'},
'B18-19G':{4:'Untuk setiap k<n, comaximalitas I_k+I_n=R memberi u_k∈I_k dan v_k∈I_n dengan u_k+v_k=1, sehingga u_k≡1 mod I_n. Produk e=∏_(k<n)u_k berada di ∩_(k<n)I_k dan kongruen1 mod I_n; maka e+(1−e)=1 membuktikan intersection itu comaximal dengan I_n dan mengesahkan langkah induksi dari dua faktor. Untuk ideal linear berbeda, selisih konstanta nonzero memberi witness setelah dinormalisasi oleh inversnya.',7:'Prasyarat: B18-12D untuk evaluasi pada titik berbeda dan B18-19D untuk CRT dua faktor. B18-12E memberi tandingan bila titik berimpit; konstruksi field irreducible tetap Buku20/22.'},
'B18-17B':{6:'R komutatif ber-1 nonnol dan P ideal proper; domain berarti komutatif ber-1 nonnol tanpa nol-pembagi. Definisi ini mengikat Buku19; pengembangan ED/PID/UFD dan teori faktorisasi tetap milik Buku19.'},
'B18-03D':{7:'Gunakan B18-02C untuk pola dua absorpsi dan B18-01A untuk memetakan product. Surjektivitas menyediakan preimage multiplier codomain; hasil ini dipakai B18-14C ketika projection onto.'},
'B18-11A':{7:'Kernel dua sisi dari B18-02C menjamin quotient sah menurut B18-09A; B18-03A menyediakan subring image sebagai target efektif. Ketiga objek ini disatukan sebelum formula kelas B18-11B.'},
'B18-09A':{7:'Syarat dua absorpsi berasal B18-04A, sedangkan ekspansi pergantian wakil memakai B17-03D. Setelah setiap suku koreksi masuk ideal, operasi kelas B18-09B dapat didefinisikan.'},
'B18-15A':{7:'Closure internal S memakai criterion B17-15A; absorpsi I dari B18-04A menangani tiga suku silang. Hasil S+I menyediakan domain target pembatasan projection B18-15C.'},
'B18-18E':{7:'Bandingkan B18-05B tentang ideal kanan dengan B18-05E tentang ideal dua sisi M2(Q); keduanya menunjukkan jenis ideal tidak dapat dipertukarkan. B17-10E menolak quotient sebagai field dan menguji hipotesis commutative B18-18B.'},
'B18-09C':{7:'Grup tambah quotient sudah dibuktikan B18-08C; asosiativitas dan distribusi di ambient memakai B17-01C dan B17-01D. Operasi kali B18-09B memungkinkan semua hukum diterjemahkan ke kelas.'},
'B18-11E':{7:'Product segitiga B17-11A dan kernel segitiga ketat B17-11D memasok map konkret untuk B18-11A–D. B18-09D menjelaskan komutativitas quotient meski ambient tidak; hasil menjadi contoh quotient terhitung.'},
'B18-11D':{7:'B18-10E memberi criterion injektif saat ideal quotient tepat kernel; B18-11B dan B18-11C telah memeriksa wakil dan dua operasi. Onto diperoleh dari definisi image; hasil diterapkan B18-11E.'},
'B18-18C':{7:'Rangkai B18-17B dan B18-18B; B17-09E memberi langkah finite domain menjadi field. Tandingan B18-17D membatasi converse tanpa syarat finite, sebelum contoh polynomial B18-18D.'},
'B17-18D':{7:'Identitas internal D ditetapkan B17-18B; formula product B17-18A dan criterion nol-pembagi B17-18C mendukung solusi dua koordinat. Verifikasi inverse memakai B17-05A; contoh quotient terkait ada di Buku18.'},
'B18-13E':{7:'Gunakan konstruksi B17-18A dan invers B17-18D untuk map ke D, lalu B18-11D untuk identifikasi quotient. Bandingkan unit nonkonstan B17-14G; ini bukan pengulangan konstruksi pasangan.'}
}
# Terminal pedagogis tidak diberi pemakai rekaan. Rujukan ke buku mendatang adalah
# batas ownership, bukan bukti bahwa hasil sudah dipakai produk yang belum ada.
terminal={
'B17-06E':'Latihan mandiri diagnosis singular memakai B17-06A dan perkalian matriks Buku08; unit ini tidak dijadikan prasyarat wajib subring segitiga.',
'B17-08E':'Menutup Bab karakteristik dengan hambatan komposit, memakai B17-08A–B dan B17-06A. Pengembangan domain adalah ownership Buku19 yang belum dibangun.',
'B17-09A':'Contoh pembanding mandiri unit Z dan Q memakai B17-05A/E serta bilangan dasar; criterion modular berikutnya memiliki proof tersendiri, bukan bergantung klasifikasi dua ambient ini.',
'B17-09F':'Menutup Bab residu sebagai latihan mandiri klasifikasi sifat unsur, memakai B17-07E dan B17-09D. Tidak menjadi prasyarat theorem CRT Buku18.',
'B17-13C':'Latihan mandiri unit pointwise memakai B17-05A dan B17-13A; diagnosis komposisi B17-13E menguji operasi berbeda, bukan memakai hasil ini sebagai lemma.',
'B17-13D':'Latihan mandiri indikator memakai B17-07C/D dan B17-13A. Bandingkan idempoten koordinat B17-12C sebagai analogi, bukan pemakai hasil yang sudah diajarkan sebelumnya.',
'B17-15C':'Latihan mandiri sertifikat bentuk a+b√2 memakai B17-15A dan B17-03D. Ekstensi field adalah ownership Buku20 yang belum dibangun, bukan klaim pemakai hasil ini.',
'B17-17E':'Menutup Bab pusat dengan uji formula beda kuadrat, memakai B17-03B/D dan B17-17A; ini latihan mandiri komutasi, bukan lemma wajib evaluasi di Buku18.',
'B18-01E':'Menutup Bab homomorfisme sebagai uji mandiri dua pelestarian, memakai B18-01A dan B17-10B. Tidak menjadi lemma pembuktian first iso.',
'B18-06C':'Latihan mandiri formula generator dua sisi memakai B18-05E dan B18-04A; operasi product ideal B18-07D mempunyai proof closure sendiri, bukan memakai formula principal ini.',
'B18-06E':'Menutup Bab pembangkitan dengan perbandingan mandiri subring dan ideal, memakai B17-16C/D dan B18-04D. Kegagalan quotient B18-09F memiliki saksi tersendiri.',
'B18-07C':'Uji mandiri syarat berantai memakai B18-04A dan B17-16B. Tidak menjadi lemma existence maximal; theorem tersebut tidak dibuktikan pada ronde ini.',
'B18-12E':'Menutup Bab evaluasi dengan tandingan titik berimpit, memakai B17-12D dan B18-12B/D. Perbandingan kasus berbeda dan berimpit dirujuk eksplisit B18-19G.',
'B18-14E':'Menutup Bab correspondence dengan versi subring umum, memakai B18-03A/B dan B17-04F. Proof theorem kedua berikutnya dibangun langsung dari projection, bukan mengasumsikan versi ini sebagai lemma wajib.',
'B18-16E':'Menutup Bab quotient bertingkat melalui latihan mandiri arah containment, memakai B18-16A dan B18-08A; teori kisi ideal lanjut tetap di Buku24.',
'B18-17C':'Latihan mandiri mengenali nilpoten quotient sebagai saksi gagal prima, memakai B17-07A dan B18-13E. Criterion maksimal polynomial berikutnya mempunyai proof field sendiri.',
'B18-17E':'Menutup Bab prima melalui latihan mandiri lift dan turun, memakai B18-14C dan B18-17A. Contoh maksimal polynomial B18-18D memakai criterion field, bukan hasil lift ini.',
'B18-19E':'Uji mandiri kegagalan onto memakai B18-19B dan congruence integer. Bandingkan dengan syarat theorem B18-19D; tidak diklaim sebagai lemma theorem yang sudah mendahuluinya.'
}
for ref,text in terminal.items():patch.setdefault(ref,{})[7]=text
# Tambahan cakupan konkret, dipilih karena tugasnya membutuhkan empat/lima tahap.
extra={
'B17-01A':['Saksi operasi yang keluar domain'],
'B17-03A':['Peran pembatalan aditif, bukan invers kali'],
'B17-04F':['Membedakan satuan sendiri dari satuan ambient'],
'B17-05D':['Mengisolasi langkah injektif menjadi onto'],
'B17-07B':['Menolak kebutuhan konvergensi deret infinite'],
'B17-09F':['Bukti kelengkapan daftar seluruh18 kelas','Overlap unsur nol antar sifat'],
'B17-10B':['Saksi indeks tengah tidak cocok'],
'B17-11C':['Keanggotaan inverse dalam subring segitiga'],
'B17-14D':['Keabsahan reindex karena jumlah finite'],
'B17-15A':['Nonempty sebagai gerbang memperoleh identitas aditif'],
'B17-16D':['Perbedaan koefisien integer dan koefisien Q'],
'B17-18D':['Converse dari persamaan koefisien konstan'],
'B18-02E':['Kasus fiber kosong di luar image'],
'B18-03D':['Ideal image relatif subring imφ'],
'B18-05E':['Normalisasi entri dengan scalar inverse','Kontras dengan ideal satu sisi proper'],
'B18-07E':['Syarat tambahan equality product dan intersection'],
'B18-09A':['Kegagalan bila hanya satu absorpsi tersedia'],
'B18-10D':['Peran onto projection pada uniqueness'],
'B18-11D':['Menolak perbandingan ukuran sebagai pengganti proof'],
'B18-13F':['Closure kombinasi saat mengambil remainder','Normalisasi remainder nonzero untuk kontradiksi minimum'],
'B18-15C':['Menghapus komponen ideal pada target kelas'],
'B18-16D':['Batas bahwa equality ukuran bukan isomorfisme'],
'B18-18B':['Properness menjamin kelas nonzero berbeda'],
'B18-19G':['Witness dari comaximalitas berpasangan','Intersection comaximal sebagai gerbang induksi']
}
def explicit(t):
    def f(m):
        pre,a,s=m.groups()
        chars=[chr(i) for i in range(ord(a)+1,ord(s[-1])+1)] if s.startswith('–') else re.findall('[A-G]',s)
        return ', '.join([pre+a]+[pre+c for c in chars])
    return re.sub(r'(B(?:17|18)-\d{2})([A-G])((?:/[A-G])+|–[A-G])',f,t)
seen=set()
for n in [17,18]:
    path=D/f'field_brief_buku_{n}.txt';out=[];c=0;j=0
    for line in path.read_text().splitlines():
        if line.startswith('@ '):c+=1;j=0;out.append(line);continue
        if not line.strip():out.append(line);continue
        ref=f'B{n}-{c:02}{chr(65+j)}';j+=1;a=line.split('|');assert len(a)==9
        for k,v in patch.get(ref,{}).items():a[k]=v
        p=a[2].split('; ')
        for v in extra.get(ref,[]):
            if v not in p:p.append(v)
        assert 3<=len(p)<=5
        a[2]='; '.join(p);a[7]=explicit(a[7]);seen.add(ref);out.append('|'.join(a))
    path.write_text('\n'.join(out)+'\n')
assert (set(patch)|set(extra))<=seen
historical=D/'hasil_validasi_riset_r04.json';obj=json.loads(historical.read_text())
obj['konteks_snapshot']={'fase':'PRA_PEMBANGUNAN','commit_berlaku':'63ae16a95ee40f0e0763d22830d0cbe4637118c9','arti_field_historis':'sha_target_tetap dan blueprint_tidak_diubah hanya memeriksa kerangka sebelum pembangunan, bukan target produk sekarang. Nilai historis dipertahankan; hasil produksi ada di hasil_pembangunan_r04.json.'}
historical.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print('Koreksi field:',len(patch),'variasi cakupan:',len(extra))
